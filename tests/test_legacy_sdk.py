"""The bundled legacy SDK (25.0.0) keeps working after an upgrade.

The package ships the legacy SDK's files unchanged: `klaviyo_api/wrapper.py`,
`custom_retry.py`, `filter_builder.py` and the `openapi_client` package. These
tests check that the files still match 25.0.0, that code written for it
imports and sends the same requests, and that code using only the new clients
never loads it.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import warnings
import zipfile
from pathlib import Path
from typing import Any

import pytest
import urllib3

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = Path(__file__).parent / "fixtures" / "legacy_sdk_25_0_0.sha256"


def _manifest() -> dict[str, str]:
    entries = {}
    for line in MANIFEST.read_text().splitlines():
        digest, path = line.split(maxsplit=1)
        entries[path] = digest
    return entries


def _legacy_files() -> set[str]:
    files = {f"klaviyo_api/{name}" for name in ("wrapper.py", "custom_retry.py", "filter_builder.py")}
    for path in (ROOT / "openapi_client").rglob("*"):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            files.add(path.relative_to(ROOT).as_posix())
    return files


def test_legacy_files_match_25_0_0() -> None:
    expected = _manifest()
    actual = _legacy_files()
    assert sorted(actual - expected.keys()) == [], "files added to the bundled legacy SDK"
    assert sorted(expected.keys() - actual) == [], "files missing from the bundled legacy SDK"
    changed = [
        path
        for path, digest in expected.items()
        if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != digest
    ]
    assert changed == [], "the bundled legacy SDK must stay byte-identical to 25.0.0"


def test_legacy_import_paths() -> None:
    import klaviyo_api
    import openapi_client
    from klaviyo_api.filter_builder import FilterBuilder as LegacyFilterBuilder
    from klaviyo_api.wrapper import KlaviyoAPI as WrapperKlaviyoAPI
    from openapi_client.models import ProfileCreateQuery

    with pytest.warns(klaviyo_api.KlaviyoDeprecationWarning):
        from klaviyo_api import KlaviyoAPI
    with pytest.warns(klaviyo_api.KlaviyoDeprecationWarning):
        assert klaviyo_api.openapi_client is openapi_client

    assert KlaviyoAPI is WrapperKlaviyoAPI
    assert KlaviyoAPI._REVISION == "2026-10-15"
    assert ProfileCreateQuery.__module__.startswith("openapi_client.")
    # The legacy builder keeps its path; the new one is `klaviyo_api.FilterBuilder`.
    assert LegacyFilterBuilder is not klaviyo_api.FilterBuilder
    # It doesn't chain: each call adds a condition and returns None.
    legacy = LegacyFilterBuilder()
    legacy.equals("email", "a@b.com")
    assert legacy.build() == 'equals(email,"a@b.com")'


def test_star_import_gives_the_legacy_names() -> None:
    code = (
        "from klaviyo_api import *\n"
        "print(KlaviyoAPI.__module__, openapi_client.__name__, KlaviyoClient.__name__)\n"
    )
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True, cwd=ROOT)
    assert out.stdout.split() == ["klaviyo_api.wrapper", "openapi_client", "KlaviyoClient"]


@pytest.mark.parametrize("name", ["KlaviyoAPI", "openapi_client"])
def test_legacy_names_warn_at_the_callers_line(name: str) -> None:
    import klaviyo_api

    with pytest.warns(klaviyo_api.KlaviyoDeprecationWarning, match="removed in October 2028") as record:
        getattr(klaviyo_api, name)
    assert record[0].filename == __file__
    assert f"klaviyo_api.{name} is the legacy SDK" in str(record[0].message)
    assert issubclass(klaviyo_api.KlaviyoDeprecationWarning, DeprecationWarning)


def test_new_names_do_not_warn() -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        from klaviyo_api import AsyncKlaviyoClient, FilterBuilder, KlaviyoClient  # noqa: F401
        from klaviyo_api.apis.profiles.models import ProfileCreateQuery  # noqa: F401


def test_unknown_attribute_still_raises() -> None:
    import klaviyo_api

    with pytest.raises(AttributeError, match="no attribute 'NotAThing'"):
        klaviyo_api.NotAThing  # noqa: B018


def test_new_clients_do_not_load_the_legacy_sdk() -> None:
    code = (
        "import sys\n"
        "import klaviyo_api\n"
        "from klaviyo_api import KlaviyoClient, AsyncKlaviyoClient, FilterBuilder\n"
        "KlaviyoClient(api_key='pk_x').Profiles\n"
        "loaded = sorted(m for m in sys.modules if m == 'openapi_client' or m.startswith('openapi_client.')"
        " or m in ('klaviyo_api.wrapper', 'klaviyo_api.custom_retry', 'klaviyo_api.filter_builder', 'urllib3'))\n"
        "print(loaded)\n"
    )
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True, cwd=ROOT)
    assert out.stdout.strip() == "[]"


def test_legacy_client_sends_the_same_request(monkeypatch: pytest.MonkeyPatch) -> None:
    import klaviyo_api

    with pytest.warns(klaviyo_api.KlaviyoDeprecationWarning):
        from klaviyo_api import KlaviyoAPI

    body = json.dumps({"data": [], "links": {"self": "https://a.klaviyo.com/api/accounts"}}).encode()
    calls: list[dict[str, Any]] = []

    def request(_pool: Any, method: str, url: str, **kwargs: Any) -> urllib3.HTTPResponse:
        calls.append({"method": method, "url": url, **kwargs})
        return urllib3.HTTPResponse(
            body=body, status=200, headers={"Content-Type": "application/vnd.api+json"}, preload_content=True
        )

    monkeypatch.setattr(urllib3.PoolManager, "request", request)

    response = KlaviyoAPI(api_key="pk_test", max_retries=0).Accounts.get_accounts()

    assert len(calls) == 1
    call = calls[0]
    assert call["method"] == "GET"
    assert call["url"] == "https://a.klaviyo.com/api/accounts"
    headers = call["headers"]
    assert headers["Authorization"] == "Klaviyo-API-Key pk_test"
    assert headers["revision"] == "2026-10-15"
    # Marked as the bundled legacy client, not a real 25.0.0 install.
    assert headers["User-Agent"].startswith("klaviyo-api-python/")
    assert " (legacy) python/" in headers["User-Agent"]
    assert headers["User-Agent"] != "klaviyo-api-python/25.0.0"
    assert type(response).__name__ == "GetAccountResponseCollection"
    assert response.data == []


@pytest.mark.parametrize(
    "imports",
    [
        "from klaviyo_api import KlaviyoAPI",
        "from klaviyo_api.wrapper import KlaviyoAPI",
        # The legacy client loaded before `klaviyo_api` is.
        "import openapi_client.api_client\nfrom klaviyo_api import KlaviyoAPI",
    ],
)
def test_legacy_user_agent_by_any_import_path(imports: str) -> None:
    code = (
        f"{imports}\n"
        "api = KlaviyoAPI(api_key='pk_x')\n"
        "print(api.api_client.user_agent)\n"
        "api.api_client.user_agent = 'Mine/1'\n"
        "print(api.api_client.user_agent)\n"
    )
    out = subprocess.run(
        [sys.executable, "-W", "ignore", "-c", code], capture_output=True, text=True, check=True, cwd=ROOT
    )
    marked, overridden = out.stdout.splitlines()
    name, client, python, http = marked.split(" ")
    assert name.startswith("klaviyo-api-python/") and name != "klaviyo-api-python/25.0.0"
    assert (client, python.split("/")[0], http.split("/")[0]) == ("(legacy)", "python", "urllib3")
    # A User-Agent the caller sets still wins.
    assert overridden == "Mine/1"


def test_legacy_user_agent_from_a_zip_archive(tmp_path: Path) -> None:
    # A ZIP archive's modules share one loader, which the hook mustn't change.
    archive = tmp_path / "legacy.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        for path in (ROOT / "openapi_client").rglob("*.py"):
            zf.write(path, path.relative_to(ROOT))
    code = (
        f"import sys\nsys.path.insert(0, {str(archive)!r})\n"
        "from klaviyo_api import KlaviyoAPI\n"
        "import openapi_client\n"
        "print(openapi_client.__file__)\n"
        "print(KlaviyoAPI(api_key='pk_x').api_client.user_agent)\n"
    )
    out = subprocess.run(
        [sys.executable, "-W", "ignore", "-c", code], capture_output=True, text=True, check=True, cwd=tmp_path
    )
    loaded_from, agent = out.stdout.splitlines()
    assert loaded_from.startswith(str(archive))
    assert " (legacy) python/" in agent


def test_legacy_user_agent_when_another_thread_is_importing_it() -> None:
    # Another thread has `openapi_client.api_client` in `sys.modules` but not
    # yet `ApiClient` (it's slowed down in `openapi_client.configuration`,
    # which api_client imports first) when `klaviyo_api` is imported.
    code = """
import importlib.abc, sys, threading, time

class Slow(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if name != "openapi_client.configuration":
            return None
        sys.meta_path.remove(self)
        spec = importlib.util.find_spec(name)
        run = spec.loader.exec_module
        def exec_module(module):
            started.set()
            time.sleep(0.5)
            run(module)
        spec.loader.exec_module = exec_module
        return spec

import importlib.util
started = threading.Event()
sys.meta_path.insert(0, Slow())
thread = threading.Thread(target=__import__, args=("openapi_client.api_client",))
thread.start()
started.wait()
assert "openapi_client.api_client" in sys.modules
import klaviyo_api
thread.join()
from klaviyo_api import KlaviyoAPI
print(KlaviyoAPI(api_key="pk_x").api_client.user_agent)
"""
    out = subprocess.run(
        [sys.executable, "-W", "ignore", "-c", code], capture_output=True, text=True, check=True, cwd=ROOT
    )
    assert " (legacy) python/" in out.stdout
