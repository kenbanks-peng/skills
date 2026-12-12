---
name: excalidraw-diagram-generator
description: 'Generate .excalidraw diagrams from natural language. Use for flowcharts, relationship, mind map, architecture, data flow, swimlane, class, sequence, and ER diagrams, or any request to create an Excalidraw file.'
---

# Excalidraw Diagram Generator

Paths below are relative to this skill's directory.

## Workflow

1. Pick the diagram type; start from its template in `templates/` when one exists.
2. Write `<descriptive-name>.excalidraw`. Schema: `references/excalidraw-schema.md`.
3. Run `python scripts/validate.py <file>`; fix every reported problem.
4. Over ~20 elements: propose splitting into an overview plus detail diagrams.

File skeleton:

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [],
  "appState": { "viewBackgroundColor": "#ffffff", "gridSize": 20 },
  "files": {}
}
```

## Rules

- Every text element: `fontFamily: 5` (Excalifont).
- Shape labels are separate `text` elements bound to the shape; a `text` field on a shape renders nothing.
- Bind arrows to the shapes they connect.
- Unique IDs and `index` values on all elements.
- Spacing: 200–300px horizontal, 100–150px vertical; no overlaps.
- Colors: primary `#a5d8ff`, secondary `#b2f2bb`, central/important `#ffd43b`, warning `#ffc9c9`.
- Mind maps: radial layout, 4–6 branches, 2–4 sub-topics each.

## Notation

| Type | Conventions |
|------|-------------|
| Flowchart | Rectangle steps, diamond decisions |
| Data flow (DFD) | External entities, processes, data stores; arrows show data movement left→right / top-left→bottom-right, never process order |
| Swimlane | Actor header columns, vertical lanes, activity boxes, arrows across lanes for handoffs |
| Class | Name / attributes / methods with `+ - #` visibility. Inheritance: solid + hollow triangle. Implementation: dashed + hollow triangle. Association: solid. Dependency: dashed. Aggregation: solid + hollow diamond. Composition: solid + filled diamond. Multiplicity `1, 0..1, 1..*, *` |
| Sequence | Participants across top, vertical lifelines, time flows down. Sync: solid arrow. Async/return: dashed arrow. Activation boxes on lifelines |
| ER | Entity rectangles listing attributes, PK/FK marked, cardinality 1:1 / 1:N / N:M, dashed junction entity for N:M |

## Icon Libraries

For cloud/architecture icons, check `libraries/<name>/reference.md` (lists icon names).

If missing, tell the user to:
1. Download a `.excalidrawlib` from https://libraries.excalidraw.com/
2. Save it as `libraries/<name>/<name>.excalidrawlib`
3. Run `python scripts/split-excalidraw-library.py libraries/<name>/` (generates `reference.md` and `icons/*.json`)

Otherwise use plain shapes with labels.

If present, build the base diagram (title, regions), then add icons with the script. Do not read icon JSON (200–1000 lines each).

```bash
python scripts/add-icon-to-diagram.py <diagram> <Icon> <x> <y> [--label TEXT] [--library-path DIR]
```

## Arrows

`add-arrow.py` binds each endpoint that lands inside a shape, and binds the label:

```bash
python scripts/add-arrow.py <diagram> <from-x> <from-y> <to-x> <to-y> [--label TEXT] [--style solid|dashed|dotted] [--color HEX]
```

See `scripts/README.md`.
