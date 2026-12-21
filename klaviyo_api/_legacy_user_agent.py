"""Mark the bundled legacy client's requests in their User-Agent.

The legacy SDK sends `klaviyo-api-python/25.0.0`, which can't be told apart
from a real 25.0.0 install. This makes it send
`klaviyo-api-python/<version> (legacy) python/<version> urllib3/<version>`
instead, like the new clients' `(sync)` and `(async)`, so API usage can be
counted by client.

The legacy files are a frozen copy of 25.0.0 (`tests/test_legacy_sdk.py`
checks their bytes), so `openapi_client/api_client.py` isn't edited.
Instead, importing `klaviyo_api` installs an import hook that wraps
`ApiClient.__init__` when `openapi_client.api_client` is first loaded, by
any import path. Nothing is loaded early: code that only uses the new
clients never imports the legacy SDK. A User-Agent the caller sets on the
`ApiClient` afterwards still replaces this one.
"""

from __future__ import annotations

import functools
import importlib
import importlib.abc
import platform
import sys
from collections.abc import Sequence
from importlib.machinery import ModuleSpec
from types import ModuleType
from typing import Any

_MODULE = "openapi_client.api_client"
# What the frozen `ApiClient.__init__` sets.
_LEGACY_USER_AGENT = "klaviyo-api-python/25.0.0"


def legacy_user_agent() -> str:
    import urllib3

    from ._transport import _sdk_version

    urllib3_version = getattr(urllib3, "__version__", "unknown")
    return (
        f"klaviyo-api-python/{_sdk_version()} (legacy) "
        f"python/{platform.python_version()} urllib3/{urllib3_version}"
    )


def _mark(module: ModuleType) -> None:
    cls = getattr(module, "ApiClient", None)
    if cls is None or getattr(cls, "_klaviyo_marks_user_agent", False):
        return
    init = cls.__init__

    @functools.wraps(init)
    def __init__(self: Any, *args: Any, **kwargs: Any) -> None:
        init(self, *args, **kwargs)
        if self.user_agent == _LEGACY_USER_AGENT:
            self.user_agent = legacy_user_agent()

    cls.__init__ = __init__
    cls._klaviyo_marks_user_agent = True


class _MarkingLoader(importlib.abc.Loader):
    """Runs `openapi_client.api_client` with its own loader, then marks it.

    Wraps the loader rather than changing it, because a loader can be shared:
    a ZIP archive's `zipimporter` loads every module in the archive.
    """

    def __init__(self, loader: Any) -> None:
        self._loader = loader

    def create_module(self, spec: ModuleSpec) -> ModuleType | None:
        create_module = getattr(self._loader, "create_module", None)
        return create_module(spec) if create_module else None

    def exec_module(self, module: ModuleType) -> None:
        self._loader.exec_module(module)
        _mark(module)

    def __getattr__(self, name: str) -> Any:
        # `get_source`, `get_resource_reader` and the rest, for tools that
        # read them from `module.__loader__`.
        return getattr(self._loader, name)


class _Finder(importlib.abc.MetaPathFinder):
    """Finds nothing itself: asks the other finders for
    `openapi_client.api_client` and marks the module once it has run."""

    # Marks this kind of finder across reloads of this module (each reload
    # makes a new class), so there's one per process and none asks another.
    _klaviyo_legacy_user_agent = True

    def find_spec(
        self,
        fullname: str,
        path: Sequence[str] | None,
        target: ModuleType | None = None,
    ) -> ModuleSpec | None:
        if fullname != _MODULE:
            return None
        for finder in sys.meta_path:
            if getattr(finder, "_klaviyo_legacy_user_agent", False) or not hasattr(
                finder, "find_spec"
            ):
                continue
            spec = finder.find_spec(fullname, path, target)
            if spec is None:
                continue
            if spec.loader is not None and hasattr(spec.loader, "exec_module"):
                spec.loader = _MarkingLoader(spec.loader)
            return spec
        return None


_finder = _Finder()


def install() -> None:
    """Mark `ApiClient` now if it's loaded, else when it first is."""
    # The hook goes in first, so an import that starts while this runs is
    # marked by one or the other (`_mark` does nothing the second time).
    if not any(getattr(f, "_klaviyo_legacy_user_agent", False) for f in sys.meta_path):
        sys.meta_path.insert(0, _finder)
    if _MODULE in sys.modules:
        # Another thread may still be running the module, which is then in
        # `sys.modules` before `ApiClient` is defined: importing it again
        # waits for that import to finish.
        _mark(importlib.import_module(_MODULE))
