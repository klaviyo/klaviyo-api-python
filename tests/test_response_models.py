"""Drift-detection: every fixture under `tests/fixtures/responses/` must
validate cleanly against its declared response model. As the corpus grows
(eventually with sanitized real-world payloads), this catches schema drift
the spec doesn't predict."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from pydantic import BaseModel

from klaviyo_api.apis.accounts.models import GetAccountResponse


FIXTURES = Path(__file__).parent / "fixtures" / "responses"

# Map fixture filename to the pydantic class it should validate against.
CASES: dict[str, type[BaseModel]] = {
    "get_account.json": GetAccountResponse,
}


@pytest.mark.parametrize("filename, model_cls", list(CASES.items()))
def test_fixture_validates(filename: str, model_cls: type[BaseModel]) -> None:
    payload: Any = json.loads((FIXTURES / filename).read_text())
    instance = model_cls.model_validate(payload)
    # Round-trip: serializing and re-parsing should reproduce the same shape.
    again = model_cls.model_validate_json(instance.model_dump_json())
    assert again == instance
