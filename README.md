# Scalar Galaxy

This library provides convenient access to the Scalar Galaxy REST API from Python.

The full API of this library can be found in [api.md](https://github.com/scalar/galaxy-python/blob/main/api.md).

<br />

## Contents

- [Installation](#installation)
- [Usage](#usage)
- [API Reference](https://github.com/scalar/galaxy-python/blob/main/api.md)
- [Async](#async)
- [Authentication](#authentication)
- [Environments](#environments)
- [File uploads](#file-uploads)
- [Errors](#errors)
- [Client Options](#client-options)
- [Retries and Timeouts](#retries-and-timeouts)
- [Webhooks](#webhooks)
- [Raw responses](#raw-responses)
- [Undocumented requests](#undocumented-requests)
- [Logging](#logging)
- [Requirements](#requirements)

<br />

## Installation

```sh
pip install scalar-galaxy
```

<br />

## Usage

```python
import os

from scalar_galaxy import Galaxy

client = Galaxy(
    bearer_auth=os.environ.get("BEARER_AUTH"),
)

planet = client.planets.list(
    limit=10,
    offset=0,
)

print(planet)
```

The examples in the following sections assume a `client` configured as shown above.

See the [API reference](https://github.com/scalar/galaxy-python/blob/main/api.md) for every available operation.

<br />

## Async

Every client has an `Async` counterpart (`AsyncGalaxy`) exposing the same resource tree with `await`.

```python
import asyncio

from scalar_galaxy import AsyncGalaxy


async def main() -> None:
    client = AsyncGalaxy()
    planet = await client.planets.list(
        limit=10,
        offset=0,
    )


asyncio.run(main())
```

The async client sends requests through httpx by default. To use aiohttp instead, install the `aiohttp` extra (`pip install 'scalar-galaxy[aiohttp]'`, quoted because shells such as zsh expand the brackets) and pass `http_client=DefaultAioHttpClient()` (`from scalar_galaxy import DefaultAioHttpClient`) to `AsyncGalaxy`.

<br />

## Authentication

Pass credentials to the generated client constructor. Environment variables are read automatically when supported by the target runtime.

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `bearer_auth` | `str \| None` | - | JWT Bearer token authentication Defaults to BEARER_AUTH. |
| `basic_auth_username` | `str \| None` | - | Basic HTTP authentication Defaults to BASIC_AUTH_USERNAME. |
| `api_key_header` | `str \| None` | - | API key request header Defaults to API_KEY_HEADER. |
| `api_key_query` | `str \| None` | - | API key query parameter Defaults to API_KEY_QUERY. |
| `api_key_cookie` | `str \| None` | - | API key browser cookie Defaults to API_KEY_COOKIE. |
| `o_auth2` | `str \| None` | - | OAuth 2.0 authentication Defaults to SCALAR_O_AUTH2. |
| `open_id_connect` | `str \| None` | - | OpenID Connect Authentication Defaults to SCALAR_OPEN_ID_CONNECT. |

Declared schemes:

- `bearerAuth` bearer token
- `basicAuth` basic authentication
- `apiKeyHeader` API key in header `X-API-Key`
- `apiKeyQuery` API key in query `api_key`
- `apiKeyCookie` API key in cookie `api_key`
- `oAuth2` OAuth2/OpenID Connect
- `openIdConnect` OAuth2/OpenID Connect

<br />

## Environments

Without `environment`, `base_url` or the `SCALAR_BASE_URL` environment variable, the client sends requests to the `production` environment. Pass `environment` to pick another, one of `production`, `void`:

```python
from scalar_galaxy import Galaxy

client = Galaxy(environment="void")
```

An explicit `base_url` takes precedence over `environment`. Passing `environment` while the `SCALAR_BASE_URL` environment variable is set raises `ValueError` unless you also pass `base_url=None`.

<br />

## File uploads

A file parameter takes `bytes`, a binary file object such as `open(path, "rb")`, a `pathlib.Path`, or a `(filename, contents, content_type)` tuple that names the part and its media type. `scalar_galaxy.file_from_path(path)` reads a file into a `(filename, contents)` tuple. The async client reads a `pathlib.Path` without blocking the event loop.

<br />

## Errors

Non-success responses throw generated API errors. Error objects expose status, headers, response body, and request metadata where the target runtime supports it.

```python
from scalar_galaxy import APIStatusError

try:
    planet = client.planets.list(
        limit=10,
        offset=0,
    )
except APIStatusError as err:
    print(err.status_code, err.message)
    raise
```

Documented error statuses: `400`, `401`, `403`, `404`, `409`, `422`, `429`.

<br />

## Client Options

Configure the generated client by setting any of these options when you create it.

```python
from scalar_galaxy import Galaxy

client = Galaxy(
    timeout=60.0,
    max_retries=2,
)
```

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `bearer_auth` | `str \| None` | `os.environ.get("BEARER_AUTH")` | JWT Bearer token authentication |
| `basic_auth_username` | `str \| None` | `os.environ.get("BASIC_AUTH_USERNAME")` | Basic HTTP authentication |
| `api_key_header` | `str \| None` | `os.environ.get("API_KEY_HEADER")` | API key request header |
| `api_key_query` | `str \| None` | `os.environ.get("API_KEY_QUERY")` | API key query parameter |
| `api_key_cookie` | `str \| None` | `os.environ.get("API_KEY_COOKIE")` | API key browser cookie |
| `o_auth2` | `str \| None` | `os.environ.get("SCALAR_O_AUTH2")` | OAuth 2.0 authentication |
| `open_id_connect` | `str \| None` | `os.environ.get("SCALAR_OPEN_ID_CONNECT")` | OpenID Connect Authentication |
| `base_url` | `str \| httpx.URL \| None` | - | Override the default API base URL. |
| `timeout` | `float \| Timeout \| None` | `60.0` | Maximum time in seconds to wait for a response before aborting a request. |
| `max_retries` | `int` | `2` | Number of retries for temporary failures. |
| `default_headers` | `Mapping[str, str \| Omit] \| None` | - | Headers sent with every request. `{"Authorization": Omit()}` sends every request without that credential header, matched in any case; a value a call sets still wins. A credential sent as a cookie is not a header: an `Omit()` for `Cookie` leaves it on the request. |
| `default_query` | `Mapping[str, object] \| None` | - | Query parameters sent with every request. |

<br />

## Retries and Timeouts

Generated clients support request timeouts and retry temporary failures such as network errors, 408, 409, 429, and 5xx responses. Retry delays honor `Retry-After` headers when present. Tune the retry and timeout client options shown above, or override them per request.

<br />

## Webhooks

The webhook helper verifies the signature of each delivery your server receives, then decodes its body into a typed event. Pass it the request body exactly as it arrived, before any JSON parsing, together with the request headers: the signature covers the raw body, so one that was parsed and re-serialized fails verification. A delivery whose signature does not verify is rejected before it is decoded.

```python
# `payload` is the raw request body; `headers` holds the request headers.
event = client.webhooks.unwrap(payload, headers=headers)
```

The signing secret comes from the client's `webhook_secret` option, which defaults to the `SCALAR_WEBHOOK_SECRET` environment variable. Pass `key` to use a different secret for one call.

A delivery that does not verify raises `WebhookVerificationError`, which is not a `GalaxyError`, so an `except GalaxyError` around your API calls does not also catch a forged or stale delivery. When `standardwebhooks` is installed, the SDK's `WebhookVerificationError` is also that library's class of the same name, so a handler written against the library's class keeps catching it.

The same resource also has:

- `client.webhooks.verify_signature(payload, headers)` checks a delivery's signature, and fails when it does not verify.
- `client.webhooks.parse_unsafe(payload)` decodes a body into a typed event without checking its signature. Use it only for a body verified elsewhere, or in tests.

<br />

## Raw responses

Prefix a call with `with_raw_response` to get the HTTP response alongside the parsed value. Its `parse()` returns what the ordinary call would have returned:

```python
response = client.with_raw_response.planets.list(
    limit=10,
    offset=0,
)
print(response.status_code, response.headers)
planet = response.parse()
```

`with_streaming_response` returns the same response without reading its body first. Use it as a context manager, and read the body with `read()`, `iter_bytes()` or `parse()` inside the block.

<br />

## Undocumented requests

Every generated method takes `extra_headers`, `extra_query` and `extra_body`, which add headers, query parameters and body properties the document does not describe; values given there win over the method’s own. For an endpoint the SDK has no method for, call the client’s `get`, `post`, `put`, `patch` or `delete` with a path relative to the base URL and the type to parse the response into:

```python
import httpx

response = client.post(
    "/undocumented/endpoint",
    cast_to=httpx.Response,
    body={"name": "value"},
)
print(response.headers)
```

These calls go through the client’s authentication, retries and timeouts like any generated method. `cast_to=httpx.Response` returns the response unparsed; a model class from this package parses the body into it.

<br />

## Logging

- Set the `SCALAR_LOG` environment variable to `info` or `debug` to enable HTTP logging.
- Logs are emitted through the standard `logging` module under the `scalar_galaxy` logger.
- Importing the SDK wraps the process's log record factory: records from the SDK, `httpx`, `httpcore`, `hpack` and `websockets` loggers have credential headers, credential query parameters and URL userinfo logged as `***`. A record factory installed later that does not chain to the previous one turns this off.

<br />

## Requirements

- Python 3.9 or newer

Powered by Scalar.
