"""`tests/constraints-min.txt` pins every runtime dependency at the lowest
version `setup.py` allows, so CI's minimum-versions run tests what users can
actually install."""

from __future__ import annotations

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def _version(text: str) -> tuple[int, ...]:
    # "4.12" and "4.12.0" are the same version.
    parts = [int(part) for part in text.strip().split(".")]
    while parts and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


def _install_requires() -> list[str]:
    tree = ast.parse((ROOT / "setup.py").read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.keyword) and node.arg == "install_requires":
            return [ast.literal_eval(elt) for elt in node.value.elts]  # type: ignore[attr-defined]
    raise AssertionError("setup.py has no install_requires")


def test_constraints_pin_each_runtime_minimum() -> None:
    minimums = {}
    for requirement in _install_requires():
        match = re.fullmatch(r"([A-Za-z0-9_.-]+)>=([^,]+)(,.*)?", requirement)
        assert match, f"{requirement!r} needs a `>=` lower bound"
        minimums[_normalize(match.group(1))] = _version(match.group(2))

    pins = {}
    for line in (Path(__file__).parent / "constraints-min.txt").read_text().splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            name, version = line.split("==")
            pins[_normalize(name)] = _version(version)

    assert pins == minimums
