from __future__ import annotations

from typing import Any

from ._archive import load


def all() -> list[dict[str, Any]]:
    """Return the work history, newest first."""
    return load()["experience"]


def current() -> dict[str, Any]:
    """Return the current role."""
    return next(item for item in all() if item["end"] is None)


def get(experience_id: str) -> dict[str, Any] | None:
    """Return one role by stable identifier, or None when absent."""
    return next((item for item in all() if item["id"] == experience_id), None)
