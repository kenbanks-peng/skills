#!/usr/bin/env python3
"""Split the .excalidrawlib in a directory into icons/*.json plus a reference.md index."""

import argparse
import json
import sys
from pathlib import Path

from excalidraw_common import sanitize_name


def items(library: dict) -> list[tuple[str, list]]:
    if "libraryItems" in library:  # v2
        return [
            (i.get("name") or f"Icon-{n}", i["elements"])
            for n, i in enumerate(library["libraryItems"], 1)
        ]
    if "library" in library:  # v1: unnamed element lists
        return [(f"Icon-{n}", els) for n, els in enumerate(library["library"], 1)]
    sys.exit("Not an Excalidraw library: no libraryItems or library key")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    a = p.parse_args()

    libs = list(a.directory.glob("*.excalidrawlib"))
    if len(libs) != 1:
        sys.exit(f"Expected one .excalidrawlib in {a.directory}, found {len(libs)}")
    icons = a.directory / "icons"
    icons.mkdir(exist_ok=True)

    rows, used = [], set()
    for name, elements in items(json.loads(libs[0].read_text(encoding="utf-8"))):
        stem = file = sanitize_name(name) or "Icon"
        n = 2
        while file.lower() in used:
            file, n = f"{stem}-{n}", n + 1
        used.add(file.lower())
        (icons / f"{file}.json").write_text(
            json.dumps({"name": name, "elements": elements}, ensure_ascii=False),
            encoding="utf-8",
        )
        rows.append((name, file))

    rows.sort(key=lambda r: r[1].lower())
    lines = [
        f"# {libs[0].stem}",
        "",
        "Pass the Icon column to add-icon-to-diagram.py.",
        "",
        "| Icon | Name |",
        "|------|------|",
    ]
    lines += [f"| {file} | {name} |" for name, file in rows]
    (a.directory / "reference.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(rows)} icons to {icons}")


if __name__ == "__main__":
    main()
