"""`KlaviyoClient` and `AsyncKlaviyoClient` expose the same surface.

Both clients' resources are generated from the same operations, so this
guards the wiring and the hand-written scaffold: the same resources and
beta resources, the same methods with the same signatures (only the
iterator type differs), sync methods that are plain functions and async ones
that are coroutines, and the same constructor arguments.
"""

from __future__ import annotations

import inspect
import warnings
from typing import Any

import pytest

from klaviyo_api import AsyncKlaviyoClient, KlaviyoClient, KlaviyoBetaWarning


def _resources(client: Any) -> dict[str, Any]:
    # Resources load on first read, so list them from the client's map
    # rather than from what's been loaded so far.
    return {name: getattr(client, name) for name in type(client)._RESOURCES}


def _beta_resources(client: Any) -> dict[str, Any]:
    names = [n for n, v in vars(type(client.beta)).items() if isinstance(v, property)]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", KlaviyoBetaWarning)
        return {name: getattr(client.beta, name) for name in names}


def _methods(resource: Any) -> dict[str, Any]:
    return {
        name: member
        for name, member in inspect.getmembers(type(resource), inspect.isfunction)
        if not name.startswith("_")
    }


def _pairs() -> list[tuple[str, Any, Any]]:
    sync, async_ = KlaviyoClient(api_key="pk_x"), AsyncKlaviyoClient(api_key="pk_x")
    out = []
    for group in (_resources, _beta_resources):
        sync_resources, async_resources = group(sync), group(async_)
        assert sync_resources.keys() == async_resources.keys()
        out += [(name, sync_resources[name], async_resources[name]) for name in sorted(sync_resources)]
    return out


PAIRS = _pairs()


def test_both_clients_have_the_same_resources() -> None:
    assert len(PAIRS) > 30
    for name, sync_resource, async_resource in PAIRS:
        assert type(async_resource).__name__ == "Async" + type(sync_resource).__name__, name


@pytest.mark.parametrize(("name", "sync_resource", "async_resource"), PAIRS, ids=[p[0] for p in PAIRS])
def test_resource_methods_match(name: str, sync_resource: Any, async_resource: Any) -> None:
    sync_methods, async_methods = _methods(sync_resource), _methods(async_resource)
    assert sync_methods.keys() == async_methods.keys()
    for method, sync_fn in sync_methods.items():
        async_fn = async_methods[method]
        sync_sig, async_sig = inspect.signature(sync_fn), inspect.signature(async_fn)
        assert sync_sig.parameters == async_sig.parameters, f"{name}.{method}"
        # `from __future__ import annotations` keeps annotations as strings;
        # only a paginator's iterator type may differ.
        sync_returns = str(sync_sig.return_annotation).replace("Iterator[", "AsyncIterator[")
        assert sync_returns == str(async_sig.return_annotation), f"{name}.{method}"
        # Deprecated aliases included: the sync one is a plain function too.
        assert not inspect.iscoroutinefunction(sync_fn), f"{name}.{method}"
        assert not inspect.isasyncgenfunction(sync_fn), f"{name}.{method}"
        assert inspect.iscoroutinefunction(async_fn) or inspect.isasyncgenfunction(async_fn), (
            f"{name}.{method}"
        )
        assert getattr(sync_fn, "__metadata__", None) == getattr(async_fn, "__metadata__", None)


def test_constructors_take_the_same_arguments() -> None:
    assert inspect.signature(KlaviyoClient) == inspect.signature(AsyncKlaviyoClient)
    assert KlaviyoClient.DEFAULT_REVISION == AsyncKlaviyoClient.DEFAULT_REVISION


def test_lifecycle_methods_mirror_each_other() -> None:
    for sync_name, async_name in (
        ("__enter__", "__aenter__"),
        ("__exit__", "__aexit__"),
        ("close", "aclose"),
        ("options", "options"),
    ):
        assert callable(getattr(KlaviyoClient, sync_name))
        assert callable(getattr(AsyncKlaviyoClient, async_name))
    assert not hasattr(KlaviyoClient, "aclose")
    assert not hasattr(AsyncKlaviyoClient, "close")
