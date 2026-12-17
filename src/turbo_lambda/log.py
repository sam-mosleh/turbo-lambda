import annotationlib
import base64
import contextlib
import contextvars
import dataclasses
import datetime
import inspect
import logging
import time
import uuid
from enum import Enum
from functools import wraps
from typing import TYPE_CHECKING, Any, overload

import pydantic

from turbo_lambda.schemas import IS_LAMBDA, DataclassProtocol

if TYPE_CHECKING:
    from collections.abc import Callable, Generator, Iterable
LOGGING_CTX: contextvars.ContextVar[dict[str, Any]] = contextvars.ContextVar(
    "LOGGING_CTX"
)


@contextlib.contextmanager
def logger_bind(**kwargs: Any) -> Generator[None]:
    token = LOGGING_CTX.set(LOGGING_CTX.get({}) | kwargs)
    try:
        yield
    finally:
        LOGGING_CTX.reset(token)


def _context_adder_filter(record: logging.LogRecord) -> bool:
    for k, v in LOGGING_CTX.get({}).items():
        setattr(record, k, v)
    return True


def _json_custom_default(value: Any) -> Any:
    match value:
        case pydantic.BaseModel():
            return value.model_dump(mode="json")
        case DataclassProtocol():
            return dataclasses.asdict(value)
        case datetime.datetime() | datetime.date():
            return value.isoformat()
        case uuid.UUID() | Enum():
            return str(value)
        case set():
            return list(value)
        case bytes():
            return base64.b64encode(value).decode()
        case _:
            raise TypeError(value.__class__.__name__)


def _setup_logger() -> None:  # pragma: no cover
    if IS_LAMBDA:
        from awslambdaric import (  # type: ignore # noqa: PLC0415
            lambda_runtime_log_utils,
        )

        lambda_runtime_log_utils._json_encoder.default = _json_custom_default


def _default_result_extractor[T](res: T) -> dict[str, T]:
    return {"result": res}


@overload
def log_after_call[**P, T](func: Callable[P, T]) -> Callable[P, T]: ...


@overload
def log_after_call[**P, T](
    *,
    log_level: int = logging.INFO,
    log_message: str = "call",
    log_exceptions: bool = False,
    excluded_fields: Iterable[str] = ("self",),
    result_extractor: bool = False,
) -> Callable[[Callable[P, T]], Callable[P, T]]: ...


@overload
def log_after_call[**P, T](
    *,
    log_level: int = logging.INFO,
    log_message: str = "call",
    log_exceptions: bool = False,
    excluded_fields: Iterable[str] = ("self",),
    result_extractor: Callable[[T], dict[str, Any]],
) -> Callable[[Callable[P, T]], Callable[P, T]]: ...


def log_after_call[**P, T](  # noqa: PLR0913 PLR0917
    func: Callable[P, T] | None = None,
    log_level: int = logging.INFO,
    log_message: str = "call",
    log_exceptions: bool = False,
    excluded_fields: Iterable[str] = ("self",),
    result_extractor: Callable[[T], dict[str, Any]] | bool = False,
) -> Callable[P, T] | Callable[[Callable[P, T]], Callable[P, T]]:
    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        sig = inspect.signature(func, annotation_format=annotationlib.Format.STRING)
        result_extractor_func = (
            result_extractor
            if callable(result_extractor)
            else _default_result_extractor
            if result_extractor
            else None
        )

        @wraps(func)
        def wrapper(*f_args: P.args, **f_kwargs: P.kwargs) -> T:
            extra: dict[str, Any] = {
                "function": {
                    "name": func.__qualname__,
                    "module": func.__module__,
                    "pathname": func.__code__.co_filename,
                    "firstlineno": func.__code__.co_firstlineno,
                },
                "arguments": get_arguments(sig, excluded_fields, f_args, f_kwargs),
                "duration": None,
                "exc_str": None,
            }
            st = time.monotonic()
            try:
                result = func(*f_args, **f_kwargs)
                if result_extractor_func:
                    extra.update(result_extractor_func(result))
                return result
            except Exception as e:
                if log_exceptions:
                    extra["exc_str"] = str(e)
                raise
            finally:
                extra["duration"] = time.monotonic() - st
                logger.log(
                    logging.ERROR if extra["exc_str"] is not None else log_level,
                    log_message,
                    exc_info=extra["exc_str"] is not None,
                    extra=extra,
                )

        return wrapper

    return decorator if func is None else decorator(func)


def get_arguments(
    sig: inspect.Signature,
    excluded_fields: Iterable[str],
    args: Iterable[Any],
    kwargs: dict[str, Any],
) -> dict[str, Any]:
    bind = sig.bind(*args, **kwargs)
    bind.apply_defaults()
    for field in excluded_fields:
        bind.arguments.pop(field, None)
    return bind.arguments


logger = logging.getLogger(__name__)
logger.addFilter(_context_adder_filter)
_setup_logger()
