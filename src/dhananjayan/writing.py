from __future__ import annotations

import builtins
from typing import Any

from ._archive import load


def list() -> builtins.list[dict[str, Any]]:
    """Return published writing, newest first."""
    return sorted(load()["writing"], key=lambda item: item["date"], reverse=True)


def read(writing_id: str) -> dict[str, Any] | None:
    """Return one note or essay by stable identifier, or None when absent."""
    return next((item for item in list() if item["id"] == writing_id), None)
