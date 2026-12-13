from __future__ import annotations

import json
from copy import deepcopy
from importlib.resources import files
from typing import Any


def load() -> dict[str, Any]:
    """Return an isolated copy of the versioned archive payload."""
    path = files("dhananjayan.data").joinpath("archive.json")
    return deepcopy(json.loads(path.read_text(encoding="utf-8")))
