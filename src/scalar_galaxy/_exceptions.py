# File generated from our OpenAPI spec by Scalar. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ._utils._logs import redact

__all__ = [
    "BadRequestError",
    "AuthenticationError",
    "PermissionDeniedError",
    "NotFoundError",
    "ConflictError",
    "UnprocessableEntityError",
    "RateLimitError",
    "InternalServerError",
    "APIWebhookValidationError",
    "WebhookVerificationError",
    "WebhookMissingHeadersError",
    "EmptyWebhookSecretError",
    "WebSocketConnectionClosedError",
    "WebSocketQueueFullError",
]


class GalaxyError(Exception):
    pass


class APIError(GalaxyError):
    message: str
    request: httpx.Request

    body: object | None
    """The API response body.

    If the API responded with a valid JSON structure then this property will be the
    decoded result.

    If it isn't a valid JSON structure then this will be the raw response.

    If there was no response associated with this error then it will be `None`.
    """

    def __init__(self, message: str, request: httpx.Request, *, body: object | None) -> None:  # noqa: ARG002
        # The message is printed (a traceback, a log line, an error tracker), and a status error's is
        # built from the server's body, which can quote a URL with its userinfo or a query credential:
        # both are masked here by the same rule as the log. `request` and `body` keep their real values.
        message = redact(message)
        super().__init__(message)
        self.request = request
        self.message = message
        self.body = body


class APIResponseValidationError(APIError):
    response: httpx.Response
    status_code: int

    def __init__(self, response: httpx.Response, body: object | None, *, message: str | None = None) -> None:
        super().__init__(message or "Data returned by API invalid for expected schema.", response.request, body=body)
        self.response = response
        self.status_code = response.status_code


class APIWebhookValidationError(APIError):
    pass


try:
    from standardwebhooks.webhooks import WebhookVerificationError as _StandardWebhooksVerificationError  # type: ignore
except ImportError:

    class WebhookVerificationError(Exception):
        """Raised when a webhook delivery's signature, timestamp or signed headers do not verify, or its helper is signed with an algorithm this SDK cannot verify."""

else:

    class WebhookVerificationError(_StandardWebhooksVerificationError):  # type: ignore
        """Raised when a webhook delivery's signature, timestamp or signed headers do not verify, or its helper is signed with an algorithm this SDK cannot verify."""


class WebhookMissingHeadersError(WebhookVerificationError, ValueError):
    """Raised when a webhook delivery lacks a signed header; it is also a `ValueError`, so `except ValueError` handlers catch it."""


try:
    from standardwebhooks.webhooks import EmptyWebhookSecretError as _StandardWebhooksEmptySecretError  # type: ignore
except ImportError:

    class EmptyWebhookSecretError(ValueError):
        """Raised when a webhook signing key decodes to nothing; it is also a `ValueError`, so `except ValueError` handlers catch it."""

else:

    class EmptyWebhookSecretError(ValueError, _StandardWebhooksEmptySecretError):  # type: ignore
        """Raised when a webhook signing key decodes to nothing; it is also a `ValueError`, so `except ValueError` handlers catch it."""


class APIStatusError(APIError):
    """Raised when an API response has a status code of 4xx or 5xx."""

    response: httpx.Response
    status_code: int

    def __init__(self, message: str, *, response: httpx.Response, body: object | None) -> None:
        super().__init__(message, response.request, body=body)
        self.response = response
        self.status_code = response.status_code


class APIConnectionError(APIError):
    def __init__(self, *, message: str = "Connection error.", request: httpx.Request) -> None:
        super().__init__(message, request, body=None)


class APITimeoutError(APIConnectionError):
    def __init__(self, request: httpx.Request) -> None:
        super().__init__(message="Request timed out.", request=request)


class BadRequestError(APIStatusError):
    status_code: Literal[400] = 400  # pyright: ignore[reportIncompatibleVariableOverride]


class AuthenticationError(APIStatusError):
    status_code: Literal[401] = 401  # pyright: ignore[reportIncompatibleVariableOverride]


class PermissionDeniedError(APIStatusError):
    status_code: Literal[403] = 403  # pyright: ignore[reportIncompatibleVariableOverride]


class NotFoundError(APIStatusError):
    status_code: Literal[404] = 404  # pyright: ignore[reportIncompatibleVariableOverride]


class ConflictError(APIStatusError):
    status_code: Literal[409] = 409  # pyright: ignore[reportIncompatibleVariableOverride]


class UnprocessableEntityError(APIStatusError):
    status_code: Literal[422] = 422  # pyright: ignore[reportIncompatibleVariableOverride]


class RateLimitError(APIStatusError):
    status_code: Literal[429] = 429  # pyright: ignore[reportIncompatibleVariableOverride]


class InternalServerError(APIStatusError):
    pass


class WebSocketConnectionClosedError(GalaxyError):
    """Raised when a WebSocket connection closes with unsent messages."""

    unsent_messages: list[str]

    def __init__(self, message: str, *, unsent_messages: list[str]) -> None:
        super().__init__(message)
        self.unsent_messages = unsent_messages


class WebSocketQueueFullError(GalaxyError):
    """Raised when the outgoing WebSocket message queue exceeds its byte-size limit."""

    pass
