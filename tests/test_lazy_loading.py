"""Resources, and their thousands of models, load on first use, so
`import klaviyo_api` stays fast. These checks run in a fresh interpreter,
since this test session has already imported everything."""
from __future__ import annotations

import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from klaviyo_api import AsyncKlaviyoClient, KlaviyoClient

ROOT = Path(__file__).resolve().parent.parent

# The generated modules that hold the surface; none should load on import.
LOADED = """
import sys
def loaded():
    return sorted(
        m for m in sys.modules
        if m.startswith("klaviyo_api.") and m.rsplit(".", 1)[-1] in ("models", "api", "sync_api", "params")
    )
"""


def _run(code: str) -> str:
    result = subprocess.run(
        [sys.executable, "-W", "ignore", "-c", LOADED + textwrap.dedent(code)],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout.strip()


def test_import_loads_no_resource() -> None:
    assert _run("""
        import klaviyo_api
        klaviyo_api.KlaviyoClient(api_key="pk_x")
        klaviyo_api.AsyncKlaviyoClient(api_key="pk_x")
        print(loaded())
    """) == "[]"


def test_a_resource_loads_only_itself() -> None:
    out = _run("""
        import klaviyo_api
        client = klaviyo_api.KlaviyoClient(api_key="pk_x")
        client.Profiles
        print(loaded())
    """)
    assert out == str([
        "klaviyo_api.apis.profiles.api",
        "klaviyo_api.apis.profiles.models",
        "klaviyo_api.apis.profiles.params",
        "klaviyo_api.apis.profiles.sync_api",
    ])


def test_a_beta_resource_loads_only_itself() -> None:
    out = _run("""
        import klaviyo_api
        klaviyo_api.KlaviyoClient(api_key="pk_x").beta.Forms
        print([m for m in loaded() if not m.startswith("klaviyo_api.beta.forms.")])
    """)
    assert out == "[]"


def test_package_imports_still_work() -> None:
    assert _run("""
        from klaviyo_api.apis import AsyncProfiles, Profiles
        from klaviyo_api.beta import Forms
        from klaviyo_api.apis.profiles.models import GetProfileResponse
        print(Profiles.__name__, AsyncProfiles.__name__, Forms.__module__, GetProfileResponse.__name__)
    """) == "Profiles AsyncProfiles klaviyo_api.beta.forms.sync_api GetProfileResponse"


@pytest.mark.parametrize("cls", [KlaviyoClient, AsyncKlaviyoClient])
def test_a_resource_is_built_once_per_client(cls: type[KlaviyoClient] | type[AsyncKlaviyoClient]) -> None:
    client = cls(api_key="pk_x")
    profiles = client.Profiles
    assert client.Profiles is profiles
    assert profiles._t is client._transport
    assert "Profiles" in dir(client)
    other = cls(api_key="pk_x")
    assert other.Profiles is not profiles


def test_a_scoped_client_gets_its_own_resources() -> None:
    client = KlaviyoClient(api_key="pk_x", dict_responses=True)
    parent = client.Profiles
    with client.options(timeout=5.0) as scoped:
        assert scoped.Profiles is not parent
        assert scoped.Profiles._t is scoped._transport
        assert scoped.Profiles._return_dict is True


def test_an_unknown_attribute_still_raises() -> None:
    client = KlaviyoClient(api_key="pk_x")
    with pytest.raises(AttributeError, match="no attribute 'Profile'"):
        client.Profile  # type: ignore[attr-defined]
    import klaviyo_api.apis

    with pytest.raises(AttributeError, match="has no attribute 'Nope'"):
        klaviyo_api.apis.Nope  # noqa: B018
