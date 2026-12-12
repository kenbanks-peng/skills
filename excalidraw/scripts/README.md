# Scripts

Python 3.10+, standard library only. `excalidraw_common.py` holds shared helpers.

## validate.py

```bash
python validate.py <diagram>...
```

Reports duplicate IDs/indices, text on shapes, non-Excalifont text, and dangling bindings. Exits 1 on any problem.

## split-excalidraw-library.py

```bash
python split-excalidraw-library.py <library-dir>
```

Splits the one `.excalidrawlib` in `<library-dir>` (v1 or v2) into `icons/<Icon>.json` and writes `reference.md` mapping icon names to the `Icon` argument. Duplicate names get `-2`, `-3` suffixes.

## add-icon-to-diagram.py

```bash
python add-icon-to-diagram.py <diagram> <icon> <x> <y> [--label TEXT] [--library-path DIR]
```

Places the icon's top-left at `(x, y)` with fresh IDs, grouped with its optional label. `--library-path` is optional when `libraries/` holds exactly one library.

## add-arrow.py

```bash
python add-arrow.py <diagram> <from-x> <from-y> <to-x> <to-y> [--label TEXT] [--style solid|dashed|dotted] [--color HEX]
```

An endpoint inside a shape binds the arrow to it, so the arrow follows when the shape moves. The label is bound to the arrow.

Both editing scripts write atomically and renumber stacking indices. Check third-party library licenses before redistributing split icons.
