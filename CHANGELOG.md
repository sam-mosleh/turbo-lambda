
# CHANGELOG

## v0.11.0 (2026-12-17)

### Other

* 🧑‍💻 Remove local db credentials ([`01fe3e7`](https://github.com/sam-mosleh/turbo-lambda/commit/01fe3e768fbbe37336323266e6296dc22304e58b))

### Feature

* ✨ Add support for logging dataclasses ([`dce094d`](https://github.com/sam-mosleh/turbo-lambda/commit/dce094da0e9ed45b70c6df7db20e60a3519708cc))

## v0.10.0 (2026-09-03)

### Other

* 🧑‍💻 Improve local db performance ([`d6805e6`](https://github.com/sam-mosleh/turbo-lambda/commit/d6805e610c98d4b9e34700220709b01ee9295881))

* 👔 Return json compatible response in errors ([`9eb4d79`](https://github.com/sam-mosleh/turbo-lambda/commit/9eb4d79ab961a33ec33bbf666c5b90b19f17410c))

### Feature

* ✨ Introduce TL_PRELOAD to automatically preload libraries ([`7173659`](https://github.com/sam-mosleh/turbo-lambda/commit/717365965203ccd14f4bbf42eed85bf98fc84989))

* ✨ Support MessageGroupId handling in SQS ([`435e3e9`](https://github.com/sam-mosleh/turbo-lambda/commit/435e3e9f49879215d48145518a7b30bb97019d24))

## v0.9.2 (2026-06-24)

### Other

* 🎨 Move UnoptimizedQueryError to errors ([`ce4507f`](https://github.com/sam-mosleh/turbo-lambda/commit/ce4507fe3a9bee7a0a67b88b31cee238c074325b))

## v0.9.1 (2026-06-24)

### Other

* 📌 Pin Python platform to Amazon Linux 2023 ([`39c8b1d`](https://github.com/sam-mosleh/turbo-lambda/commit/39c8b1decae40c3b452f53f6e0627bd4caa64c31))

## v0.9.0 (2026-06-24)

### Feature

* ✨ Add sequential scan detector with psycopg ([`6595fac`](https://github.com/sam-mosleh/turbo-lambda/commit/6595facb6fafc4af096eeb6c0ae3c48a015a29b9))

## v0.8.0 (2026-02-21)

### Fix

* 🐛 Fix forward ref types in log_after_call ([`001467b`](https://github.com/sam-mosleh/turbo-lambda/commit/001467b603aa50fed72e0abc32fec5375dd3642f))

## v0.7.1 (2026-02-20)

### Fix

* 🐛 Improve logging json encoder ([`96622f8`](https://github.com/sam-mosleh/turbo-lambda/commit/96622f8a0ad018fc111b0ab55bd0617e81e636f6))

## v0.7.0 (2026-02-19)

### Other

* 🚸 Improve SQS error handling ([`3ec0c83`](https://github.com/sam-mosleh/turbo-lambda/commit/3ec0c8330ae7ff289939dc5a13f22a17dbfcae11))

## v0.6.2 (2026-01-20)

### Other

* 🦺 Improve body type for ApiGatewayResponse ([`6d3ab6b`](https://github.com/sam-mosleh/turbo-lambda/commit/6d3ab6bae716fb80b43caba9ab79f6f0785b4d0f))

## v0.6.1 (2026-01-01)

### Other

* ⬆️ Update dependencies ([`ad6848c`](https://github.com/sam-mosleh/turbo-lambda/commit/ad6848c9ad4b22b595d20586967efebfc4caf2f4))

* 📦️ Relax opentelemetry-api version constraint ([`c390736`](https://github.com/sam-mosleh/turbo-lambda/commit/c390736dccd5a853cfcefca6f3041872670b71f3))

## v0.6.0 (2025-12-18)

### Other

* ⬆️ Update dependencies ([`49a94d4`](https://github.com/sam-mosleh/turbo-lambda/commit/49a94d4ebfc348c0d6828ed60c63856a40eec8fc))

* 🧑‍💻 Add layer publish to the release command ([`b85742f`](https://github.com/sam-mosleh/turbo-lambda/commit/b85742f26afb2ae43563a1b460871dc32297900c))

### Feature

* ✨ Add support for OpenTelemetry ([`b04c547`](https://github.com/sam-mosleh/turbo-lambda/commit/b04c547bd84626571c8ad2f15a38f9665c7957b2))

## v0.5.0 (2025-11-10)

### Other

* 🚸 Use command arguments instead of stdin for filenames ([`8d1182c`](https://github.com/sam-mosleh/turbo-lambda/commit/8d1182c2805aaf4ed32caafbe6034d2228892379))

## v0.4.1 (2025-11-05)

### Fix

* 🐛 Fix decorators logging type hints and usage ([`ab95be9`](https://github.com/sam-mosleh/turbo-lambda/commit/ab95be94c78909fb0362c99fba4096667f967c3e))

## v0.4.0 (2025-11-04)

### Feature

* ✨ Add log_exceptions flag to log_after_call ([`2e4bed8`](https://github.com/sam-mosleh/turbo-lambda/commit/2e4bed838bd4e7ddb5f1ba4be852dfb60618818e))

## v0.3.1 (2025-11-04)

### Fix

* 🐛 Fix type hints of result_extractor ([`4390a70`](https://github.com/sam-mosleh/turbo-lambda/commit/4390a707104813dc35ce6e6ba5e558e88a2ad5ad))

## v0.3.0 (2025-11-03)

## v0.2.0 (2025-11-03)

### Other

* ⬆️ Update pre-commit hooks ([`41424da`](https://github.com/sam-mosleh/turbo-lambda/commit/41424da3bffe19533c6a4697b7991f079e77ed77))

### Feature

* ✨ Add layer recipes to Justfile ([`f05e7d7`](https://github.com/sam-mosleh/turbo-lambda/commit/f05e7d787900a0d75a5be4785b6ebdc0560ab951))

## v0.1.1 (2025-10-21)

### Fix

* 🐛 Add package version in the lock file ([`6969587`](https://github.com/sam-mosleh/turbo-lambda/commit/69695875c5022891357587180405832dee144bdd))

## v0.1.0 (2025-10-21)

### Other

* 🎉 Initialize project ([`fb014f9`](https://github.com/sam-mosleh/turbo-lambda/commit/fb014f9cb99b92c5609a025dbdd80e8aaaac8c4a))

* Initial commit ([`c98d197`](https://github.com/sam-mosleh/turbo-lambda/commit/c98d197e88cba609d41990cfc94023483b9fffc9))

### Feature

* ✨ Publish package in the release recipe ([`48820ff`](https://github.com/sam-mosleh/turbo-lambda/commit/48820ffa901d0333f68c0688208c5663c440f880))
