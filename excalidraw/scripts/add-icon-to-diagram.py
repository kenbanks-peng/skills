#!/usr/bin/env python3
"""Add a library icon to an .excalidraw diagram with fresh IDs, grouped with its label."""

import argparse
import copy
import sys
from pathlib import Path

from excalidraw_common import load, new_id, sanitize_name, save, text

LIBRARIES = Path(__file__).resolve().parent.parent / "libraries"


def default_library() -> Path:
    libs = (
        [d for d in LIBRARIES.glob("*") if (d / "icons").is_dir()]
        if LIBRARIES.is_dir()
        else []
    )
    if len(libs) != 1:
        sys.exit(f"Pass --library-path; found {len(libs)} libraries in {LIBRARIES}")
    return libs[0]


def relocate(elements: list, x: float, y: float) -> list:
    elements = copy.deepcopy(elements)
    ids = {e["id"]: new_id() for e in elements}
    groups = {g: new_id() for e in elements for g in e.get("groupIds", [])}
    outer = new_id()
    dx = x - min(e["x"] for e in elements)
    dy = y - min(e["y"] for e in elements)
    for e in elements:
        e["id"] = ids[e["id"]]
        e["x"] += dx
        e["y"] += dy
        e["groupIds"] = [groups[g] for g in e.get("groupIds", [])] + [outer]
        for key in ("startBinding", "endBinding"):
            if e.get(key) and e[key].get("elementId") in ids:
                e[key]["elementId"] = ids[e[key]["elementId"]]
        if e.get("containerId") in ids:
            e["containerId"] = ids[e["containerId"]]
        for b in e.get("boundElements") or []:
            b["id"] = ids.get(b["id"], b["id"])
    return elements


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("diagram", type=Path)
    p.add_argument("icon")
    p.add_argument("x", type=float)
    p.add_argument("y", type=float)
    p.add_argument("--label")
    p.add_argument("--library-path", type=Path)
    a = p.parse_args()

    library = a.library_path or default_library()
    icon_file = library / "icons" / f"{sanitize_name(a.icon)}.json"
    if not icon_file.exists():
        sys.exit(f"Icon not found: {icon_file} (see {library / 'reference.md'})")
    elements = relocate(load(icon_file)["elements"], a.x, a.y)

    if a.label:
        left = min(e["x"] for e in elements)
        right = max(e["x"] + e["width"] for e in elements)
        bottom = max(e["y"] + e["height"] for e in elements)
        label = text(a.label, 0, bottom + 10, groupIds=[elements[0]["groupIds"][-1]])
        label["x"] = (left + right - label["width"]) / 2
        elements.append(label)

    diagram = load(a.diagram)
    diagram.setdefault("elements", []).extend(elements)
    save(a.diagram, diagram)
    print(f"Added {a.icon} ({len(elements)} elements)")


if __name__ == "__main__":
    main()
