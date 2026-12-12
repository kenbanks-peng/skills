# Excalidraw Schema

Coordinates: origin top-left, y grows downward, pixels.

## Base element

Every element needs all of these fields:

```json
{
  "id": "box1", "type": "rectangle",
  "x": 100, "y": 100, "width": 200, "height": 80, "angle": 0,
  "strokeColor": "#1e1e1e", "backgroundColor": "#a5d8ff",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 1, "opacity": 100,
  "groupIds": [], "frameId": null, "index": "a0",
  "roundness": { "type": 3 },
  "seed": 1234567890, "version": 1, "versionNonce": 987654321,
  "isDeleted": false, "boundElements": null, "updated": 1706659200000,
  "link": null, "locked": false
}
```

- `fillStyle`: `solid | hachure | cross-hatch`
- `strokeStyle`: `solid | dashed | dotted`
- `index`: stacking order (`a0`, `a1`, …), unique
- `seed`, `versionNonce`: random ints < 2^31

## Types

| Type | Use | Extra fields |
|------|-----|--------------|
| `rectangle` | steps, entities, components | `roundness: {type: 3}` |
| `ellipse` | states, emphasis | — |
| `diamond` | decisions | — |
| `arrow` | directed flow | `points`, `startBinding`, `endBinding`, `roundness: {type: 2}` or `null` |
| `line` | dividers, lifelines, undirected links | `points`, `roundness` |
| `text` | labels, titles | `text`, `fontSize`, `fontFamily: 5`, `textAlign`, `verticalAlign`, `roundness: null` |

## Labels inside shapes

A `text` field on a shape is ignored. Use a separate `text` element bound both ways:

- text: `"containerId": "box1"`, `textAlign: "center"`, `verticalAlign: "middle"`, `originalText` = `text`, `lineHeight: 1.25`, centered in the shape
- shape: `"boundElements": [{ "type": "text", "id": "box1-text" }]`

## Arrows and lines

- `points` are relative to `(x, y)`; first point is `[0, 0]`.
- `width`/`height` = extent of points. Horizontal: `[[0,0],[200,0]]`, width 200, height 0.
- Binding: `startBinding`/`endBinding` = `{ "elementId": "box1", "focus": 0, "gap": 1 }`; the shape also lists `{ "type": "arrow", "id": ... }` in `boundElements`. Bound arrows follow moved shapes.
- Label: separate `text` element near the midpoint, `fontSize` 14.

## Sizing

| Element | Size |
|---------|------|
| Rectangle, 1 word | 120–150 × 60–80 |
| Rectangle, 2–4 words | 180–220 × 80–100 |
| Diamond | 120–220 square |
| Ellipse | 100–180 diameter |
| Text width | ≈ chars × fontSize × 0.6 |
| Text height | ≈ fontSize × 1.2 × lines |

Font sizes: title 28–36, header 24–28, label 18–22, annotation 14–16.
