"""Python SDK for the Klaviyo API, with a sync and an async client.

    from klaviyo_api import KlaviyoClient, AsyncKlaviyoClient

`KlaviyoClient` is the sync client and `AsyncKlaviyoClient` the asyncio one.
They have the same resources, methods, arguments and models; only `await`
(and `async with` / `async for`) differs.

The package also includes the legacy SDK (version 25.0.0) unchanged, so code
written for it keeps working: `from klaviyo_api import KlaviyoAPI`, the
`openapi_client` package, and `klaviyo_api.filter_builder.FilterBuilder`. It
calls API revision 2026-10-15 and gets no new endpoints, and it will be
removed in October 2028, when that revision retires: getting `KlaviyoAPI` or
`openapi_client` from here warns with `KlaviyoDeprecationWarning`. See
MIGRATING.md for moving to `KlaviyoClient`. It loads only when first used.

Resources live under two namespaces:

- *Stable* resources are at `client.<Resource>`. See
  `klaviyo_api.apis` for the full export list.
- *Beta* resources are at `client.beta.<Resource>`. See
  `klaviyo_api.beta` for the full export list. Beta endpoints send
  a `<rev>.pre` revision header and may change shape or disappear without
  the standard deprecation window; the first access of each beta resource
  fires a `KlaviyoBetaWarning`.

See the README for usage.
"""

import sys
import warnings
from typing import TYPE_CHECKING, Any

from . import _legacy_user_agent
from ._filter_builder import FilterBuilder
from ._models import UnknownVariant
from ._types import RawResponse, RequestOptions, ResponseInfo
from .client import AsyncKlaviyoClient, KlaviyoClient
from .exceptions import (
    AuthenticationError,
    BadRequestError,
    ConflictError,
    ErrorDetail,
    KlaviyoAPIError,
    KlaviyoAuthError,
    KlaviyoBetaWarning,
    KlaviyoConnectionError,
    KlaviyoDeprecationWarning,
    KlaviyoError,
    KlaviyoResponseValidationError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    ServerError,
)

__all__ = [
    # The legacy SDK's names, for `from klaviyo_api import *` (which then
    # loads it). Named imports of the new clients don't.
    "KlaviyoAPI",
    "openapi_client",
    "KlaviyoClient",
    "AsyncKlaviyoClient",
    "KlaviyoError",
    "KlaviyoAPIError",
    "BadRequestError",
    "AuthenticationError",
    "PermissionDeniedError",
    "NotFoundError",
    "ConflictError",
    "RateLimitError",
    "ServerError",
    "KlaviyoConnectionError",
    "KlaviyoResponseValidationError",
    "ErrorDetail",
    "KlaviyoAuthError",
    "KlaviyoBetaWarning",
    "KlaviyoDeprecationWarning",
    "FilterBuilder",
    "UnknownVariant",
    "RequestOptions",
    "RawResponse",
    "ResponseInfo",
]

if TYPE_CHECKING:
    import openapi_client as openapi_client

    from .wrapper import KlaviyoAPI as KlaviyoAPI


# The bundled legacy client sends `(legacy)` in its User-Agent.
_legacy_user_agent.install()

_LEGACY_DEPRECATION = (
    "klaviyo_api.{name} is the legacy SDK (version 25.0.0), which calls API "
    "revision 2026-10-15. It is deprecated and will be removed in October "
    "2028, when that revision retires. Use klaviyo_api.KlaviyoClient instead: "
    "https://github.com/klaviyo/klaviyo-api-python/blob/main/MIGRATING.md"
)


def __getattr__(name: str) -> Any:
    # The legacy SDK's names, imported on first use so that code using only
    # the new clients never loads it. Not cached in the module, so each place
    # that imports them gets the warning (once, under the default filters).
    if name not in ("KlaviyoAPI", "openapi_client"):
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    # `from klaviyo_api import KlaviyoAPI` reads the name twice: first
    # importlib's `hasattr` check, then the import itself. Warn only for the
    # second, which is the caller's line.
    if sys._getframe(1).f_globals.get("__name__") != "importlib._bootstrap":
        warnings.warn(
            _LEGACY_DEPRECATION.format(name=name), KlaviyoDeprecationWarning, stacklevel=2
        )
    if name == "KlaviyoAPI":
        from .wrapper import KlaviyoAPI

        return KlaviyoAPI
    import openapi_client

    return openapi_client
