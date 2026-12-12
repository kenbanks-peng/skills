#!/usr/bin/env python3
"""Check an .excalidraw file for errors that break rendering or editing."""

import argparse
import sys
from pathlib import Path

from excalidraw_common import SHAPES, load


def problems(diagram: dict) -> list[str]:
    elements = diagram.get("elements", [])
    by_id = {}
    out = []
    for e in elements:
        eid = e.get("id")
        if eid in by_id:
            out.append(f"duplicate id {eid}")
        by_id[eid] = e
    for e in elements:
        eid, kind = e.get("id"), e.get("type")
        if kind in SHAPES and "text" in e:
            out.append(f"{eid}: text on a {kind} is ignored; use a bound text element")
        if kind == "text" and e.get("fontFamily") != 5:
            out.append(f"{eid}: fontFamily must be 5")
        if e.get("containerId") and e["containerId"] not in by_id:
            out.append(f"{eid}: containerId {e['containerId']} missing")
        for key in ("startBinding", "endBinding"):
            target = (e.get(key) or {}).get("elementId")
            if target and target not in by_id:
                out.append(f"{eid}: {key} target {target} missing")
        for b in e.get("boundElements") or []:
            if b.get("id") not in by_id:
                out.append(f"{eid}: bound element {b.get('id')} missing")
    indices = [e.get("index") for e in elements if e.get("index")]
    if len(indices) != len(set(indices)):
        out.append("duplicate index values")
    return out


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("diagrams", type=Path, nargs="+")
    failed = False
    for path in p.parse_args().diagrams:
        for msg in problems(load(path)):
            print(f"{path}: {msg}")
            failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
