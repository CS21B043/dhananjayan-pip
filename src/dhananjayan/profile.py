from __future__ import annotations

from typing import Any

from ._archive import load


def summary() -> dict[str, Any]:
    """Return Dhananjayan's public, owner-maintained profile."""
    return load()["profile"]
