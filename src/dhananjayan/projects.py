from __future__ import annotations

from typing import Any

from ._archive import load


def all() -> list[dict[str, Any]]:
    """Return every published project in canonical order."""
    return load()["projects"]


def featured() -> list[dict[str, Any]]:
    """Return projects selected for the main portfolio path."""
    return [project for project in all() if project["featured"]]


def get(project_id: str) -> dict[str, Any] | None:
    """Return a project by stable identifier, or None when absent."""
    return next((project for project in all() if project["id"] == project_id), None)
