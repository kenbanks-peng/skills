"""Shared helpers for the Excalidraw scripts."""

import json
import os
import random
import re
import string
import tempfile
import time
import uuid
from pathlib import Path

SHAPES = {"rectangle", "ellipse", "diamond", "image"}
_DIGITS = string.digits + string.ascii_uppercase + string.ascii_lowercase


def sanitize_name(name: str) -> str:
    name = re.sub(r"[^\w\-.]", "", name.replace(" ", "-"))
    return re.sub(r"-+", "-", name).strip("-")


def new_id() -> str:
    return uuid.uuid4().hex[:16]


def element(
    type_: str, x: float, y: float, width: float, height: float, **fields
) -> dict:
    return {
        "id": new_id(),
        "type": type_,
        "x": x,
        "y": y,
        "width": width,
        "height": height,
        "angle": 0,
        "strokeColor": "#1e1e1e",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "index": None,
        "roundness": None,
        "seed": random.randint(1, 2**31 - 1),
        "version": 1,
        "versionNonce": random.randint(1, 2**31 - 1),
        "isDeleted": False,
        "boundElements": None,
        "updated": int(time.time() * 1000),
        "link": None,
        "locked": False,
        **fields,
    }


def text(content: str, x: float, y: float, font_size: int = 16, **fields) -> dict:
    lines = content.split("\n")
    width = max(len(line) for line in lines) * font_size * 0.6
    height = font_size * 1.25 * len(lines)
    defaults = {
        "text": content,
        "originalText": content,
        "fontSize": font_size,
        "fontFamily": 5,
        "textAlign": "center",
        "verticalAlign": "top",
        "containerId": None,
        "autoResize": True,
        "lineHeight": 1.25,
    }
    return element("text", x, y, width, height, **{**defaults, **fields})


def link(container: dict, child: dict, kind: str) -> None:
    container["boundElements"] = (container.get("boundElements") or []) + [
        {"type": kind, "id": child["id"]}
    ]


def shape_at(elements: list, x: float, y: float, tolerance: float = 6) -> dict | None:
    for e in reversed(elements):
        if (
            e["type"] in SHAPES
            and not e.get("isDeleted")
            and (
                e["x"] - tolerance <= x <= e["x"] + e["width"] + tolerance
                and e["y"] - tolerance <= y <= e["y"] + e["height"] + tolerance
            )
        ):
            return e
    return None


def _index_key(i: int) -> str:
    digits, span = 1, 62
    while i >= span:
        i -= span
        digits += 1
        span = 62**digits
    key = ""
    for _ in range(digits):
        i, r = divmod(i, 62)
        key = _DIGITS[r] + key
    return chr(ord("a") + digits - 1) + key


def load(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path: Path, diagram: dict) -> None:
    """Renumber stacking indices, then replace the file atomically."""
    for i, e in enumerate(diagram["elements"]):
        e["index"] = _index_key(i)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(diagram, f, indent=2, ensure_ascii=False)
            f.write("\n")
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise
