#!/usr/bin/env python3
"""Add an arrow to an .excalidraw diagram. Endpoints inside a shape bind to it."""

import argparse
from pathlib import Path

from excalidraw_common import element, link, load, save, shape_at, text


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("diagram", type=Path)
    p.add_argument("from_x", type=float)
    p.add_argument("from_y", type=float)
    p.add_argument("to_x", type=float)
    p.add_argument("to_y", type=float)
    p.add_argument("--label")
    p.add_argument("--style", choices=["solid", "dashed", "dotted"], default="solid")
    p.add_argument("--color", default="#1e1e1e")
    a = p.parse_args()

    diagram = load(a.diagram)
    elements = diagram.setdefault("elements", [])
    dx, dy = a.to_x - a.from_x, a.to_y - a.from_y
    arrow = element(
        "arrow",
        a.from_x,
        a.from_y,
        abs(dx),
        abs(dy),
        strokeColor=a.color,
        strokeStyle=a.style,
        roundness={"type": 2},
        points=[[0, 0], [dx, dy]],
        startBinding=None,
        endBinding=None,
        startArrowhead=None,
        endArrowhead="arrow",
        lastCommittedPoint=None,
    )
    for key, x, y in (
        ("startBinding", a.from_x, a.from_y),
        ("endBinding", a.to_x, a.to_y),
    ):
        shape = shape_at(elements, x, y)
        if shape:
            arrow[key] = {"elementId": shape["id"], "focus": 0, "gap": 1}
            link(shape, arrow, "arrow")
    added = [arrow]
    if a.label:
        label = text(
            a.label,
            0,
            0,
            14,
            strokeColor=a.color,
            containerId=arrow["id"],
            verticalAlign="middle",
        )
        label["x"] = a.from_x + dx / 2 - label["width"] / 2
        label["y"] = a.from_y + dy / 2 - label["height"] / 2
        link(arrow, label, "text")
        added.append(label)
    elements.extend(added)
    save(a.diagram, diagram)
    bound = [k for k in ("startBinding", "endBinding") if arrow[k]]
    print(
        f"Added arrow {arrow['id']}" + (f" bound: {', '.join(bound)}" if bound else "")
    )


if __name__ == "__main__":
    main()
