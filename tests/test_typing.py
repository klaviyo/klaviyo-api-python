"""Static typing of the generated surface: `dict_responses` decides the
return types, `attributes=` is checked against its TypedDict, and the
constructor rejects unknown keyword arguments."""
from __future__ import annotations

import inspect
from pathlib import Path
from typing import get_type_hints

import pytest

from klaviyo_api._base_client import _ClientBase
from klaviyo_api._types import ClientOptions

HERE = Path(__file__).parent


def test_types_check() -> None:
    api = pytest.importorskip("mypy.api")
    stdout, stderr, status = api.run(
        ["--strict", "--warn-unused-ignores", "--no-incremental", str(HERE / "typing" / "dict_responses.py")]
    )
    assert status == 0, stdout + stderr


def test_legacy_code_types_check_as_in_25(tmp_path: Path) -> None:
    """Code written for the bundled legacy SDK gets no new type errors:
    `klaviyo_api.wrapper`'s stub makes `KlaviyoAPI` `Any`, as the untyped
    25.0.0 package was. Run with an empty config, not this repo's, which
    skips the legacy modules. `--follow-imports=silent` reports errors only
    in the checked file, as mypy does for an installed package; here the
    package is this checkout, not site-packages."""
    api = pytest.importorskip("mypy.api")
    config = tmp_path / "mypy.ini"
    config.write_text("[mypy]\n")
    stdout, stderr, status = api.run(
        [
            "--config-file",
            str(config),
            "--follow-imports=silent",
            "--no-incremental",
            str(HERE / "typing" / "legacy_usage.py"),
        ]
    )
    assert status == 0, stdout + stderr


def test_client_options_match_the_constructor() -> None:
    """`ClientOptions` types the generated constructors' `**options`: it
    must list every keyword `_ClientBase.__init__` takes, except
    `dict_responses` (its own overloaded argument) and the private ones."""
    params = {
        name
        for name in inspect.signature(_ClientBase.__init__).parameters
        if name not in ("self", "dict_responses") and not name.startswith("_")
    }
    assert set(get_type_hints(ClientOptions)) == params
