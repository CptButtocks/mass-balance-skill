# DEXPI export report

**Status: FAILED**

`graph.dexpi.xml` was **not** written for this build, and any earlier copy was removed. The other graph outputs are unaffected.

| Check | Result |
|---|---|
| Official XSD | FAILED (1 errors) |
| DEXPI metamodel (classes, properties, multiplicity, types, references) | passed |
| DEXPI objects written | 241 |
| Source graph QA errors | 0 |
| `graph.json` SHA-256 | `f2db98ae295523d104a96db3713ffe2c22f7d8ac70d0a98cbe4acecd2ffbe5a1` |
| `graph.dexpi.xml` SHA-256 | `not written` |

## Errors

- line 2: Element 'Model', attribute 'name': [facet 'pattern'] The value 'e-301-caustic-soda-evaporator' is not accepted by the pattern '([A-Za-z_][A-Za-z_0-9]*)'.

This is a semantic export: plant objects, connectivity and instrumentation, with no drawing graphics, so CAD tools will not redraw it as a P&ID. It is machine-extracted, is not a certified DEXPI export, and needs engineering review before use in design, operations or safety work. Confidence scores and drawing provenance stay in `graph.json`.

## Coverage

| Outcome | Nodes | Edges |
|---|---|---|
| Mapped directly | 42 | 22 |
| Represented in a different structure | 36 | 75 |
| Omitted, derivable from the export | 0 | 20 |
| Not represented | 1 | 1 |
| **Total** | **79** | **118** |

## Objects added to satisfy the DEXPI model

These were not read from the drawings.

| Object | Count |
|---|---|
| InstrumentNozzle | 3 |
| ProcessNozzle | 22 |

## Mapping warnings

### `cascade_role_implicit` (1)

The controller signal is exported, but the master/slave cascade role is not explicit.

`D-203 -> F-401`

### `flow_direction_inferred` (6)

Flow direction was inferred, not drawn. DEXPI records it as a normal direction.

`D-302 -> L7`, `L7 -> P-303`, `E-301 -> L9`, `L9 -> P-301`, `E-301 -> L12`, `L12 -> P-302`

### `loop_type_not_represented` (2)

The loop is exported, but its type is not.

`F-203 (monitoring)`, `F-302 (monitoring)`

### `nozzle_synthesized` (7)

Nozzles were added because DEXPI connects pipes and instruments to nozzles. They were not read from the drawing.

`E-301`, `E-302`, `D-302`, `P-303`, `P-301`, `E-301H`, `P-302`

### `pfd_sheet_included` (1)

This PFD sheet is included, so PFD connections may overlap P&ID detail.

`Page 1`

### `sensing_location_coarsened` (10)

The sensing point is recorded on the line segment, not the exact tap.

`AI-201 on L1 [1/3] (exact tap is in graph.json)`, `DI-201 on L1 [1/3] (exact tap is in graph.json)`, `TI-201 on L1 [1/3] (exact tap is in graph.json)`, `TI-203 on L13 [3/3] (exact tap is in graph.json)`, `AI-203 on L13 [3/3] (exact tap is in graph.json)`, `PI-402 on L14 [1/3] (exact tap is in graph.json)`, `AI-402 on L15 [2/2] (exact tap is in graph.json)`, `TI-501 on L4 (exact tap is in graph.json)`, `TI-302 on L8 [2/3] (exact tap is in graph.json)`, `AI-302 on L8 [3/3] (exact tap is in graph.json)`

### `sheet_not_represented` (1)

Sheet identity and title-block data are not in the semantic export. See graph.json.

`Page 1`
