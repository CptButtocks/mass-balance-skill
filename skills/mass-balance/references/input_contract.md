# Input contract

## Historian data

CSV, Excel (`.xlsx`) or Parquet, in either shape.

**Long** (one row per stored sample):

| column (any of these names) | content |
|---|---|
| `tag`, `name`, `tagname`, `point` | tag name |
| `timestamp`, `time`, `datetime`, `ts` | time stamp, any format pandas reads, with or without time zone |
| `value`, `val`, `pv` | the reading |
| `quality`, `status` (optional) | numeric (0 good, 1 uncertain, 2 or more bad) or text ("Good", "Bad", "Comm Fail") |

**Wide**: a time column plus one column per tag. Missing values are empty cells.

The data is put on a regular grid (default 1 minute). Linear interpolation between stored samples reconstructs compressed (swinging door or exception) data. It never runs across a bad-quality sample, and never across a gap longer than 30 minutes.

## Tag dictionary

CSV or Excel. Columns are matched loosely. Only `tag` and `units` are essential.

| column | used for |
|---|---|
| `tag` | matching to the data and to the drawing |
| `description` | naming components, recognising concentration tags in `%` |
| `units` | deciding what the tag measures (mass flow, volumetric flow, density, fraction, temperature, level) and converting to base units |
| `range_lo`, `range_hi` | reported only |
| `unit` / `area` | reported only |

Recognised units are listed in `scripts/massbal/units.py`. A bare `%` is ambiguous (level, valve position or concentration). It is treated as a concentration only when the description says so.

## Knowledge graph

- **pid-to-kg `graph.json`** (or the `kg/` folder that holds it): used directly.
- **GraphML** with the same node `type` (Equipment, Boundary, PipeSegment, Component, Instrument) and edge `type` (FLOWS_TO, MEASURES, SIGNAL_TO, MEMBER_OF, ACTUATES) attributes.
- **`topology.json`** written by hand when no drawing exists:

```json
{
  "plant": "Unit 3 blender",
  "equipment": [{"id": "TK-1", "kind": "tank"}],
  "boundaries": [{"id": "FEED", "name": "feed from storage", "direction": "source"},
                 {"id": "PROD", "name": "product to loading", "direction": "sink"}],
  "streams": [
    {"id": "S1", "from": "FEED", "to": "TK-1", "service": "raw feed",
     "instruments": ["FT-101", "AT-101"], "readouts": {"FT-101": ["FIC-101"]}, "valves": ["FV-101"]},
    {"id": "S2", "from": "TK-1", "to": "PROD", "instruments": ["FT-102"]}
  ],
  "levels": {"TK-1": ["LT-101", "LIC-101"]}
}
```

## model.json

`mb.py draft` writes it, Claude completes it, and `mb.py check` validates it. Paths are relative to the model file. Every value filled from a document should carry a `"source"` note.

```json
{
  "plant": "E-301 Caustic Soda Evaporator",
  "data": {"history": "data/historian_10s.parquet", "tags": "data/tags.csv", "kg": "kg-work/kg", "grid": "1min"},
  "components": ["NaOH"],
  "streams": [
    {
      "id": "S10", "name": "cell liquor -> E-301", "from": "BOUNDARY:...", "to": "E-301",
      "utility": false, "include": true,
      "flow": {"tag": "FIC-201.PV", "units": "m3/h", "basis": "volume", "meter": "magnetic", "accuracy_pct": 0.5},
      "temperature": {"tag": "TI-201", "units": "degC"},
      "density": {"tag": "DI-201", "units": "kg/m3", "accuracy_abs": 1.0},
      "composition": {"NaOH": {"tag": "AI-201", "units": "wt%", "accuracy_abs": 0.3}},
      "density_check": {"correlation": "linear_wT", "params": {"a": 1000, "b": 1100, "c": 0.00045, "Tref": 20},
                        "w": {"tag": "AI-201", "units": "wt%"}, "T": {"tag": "TI-201", "units": "degC"},
                        "accuracy_abs": 13.0},
      "valves": [{"tag": "FV-201", "position_tag": "FV-201.POS"}]
    },
    {
      "id": "S06", "name": "vacuum vent", "from": "E-302", "to": "BOUNDARY:...",
      "flow": null, "estimate": {"value_kgh": 19, "sigma_kgh": 15},
      "composition": {"NaOH": {"value": 0.0}}
    }
  ],
  "inventories": [
    {"equipment": "E-301",
     "level": {"tag": "LIC-201.PV", "units": "m", "accuracy_abs": 0.005},
     "geometry": {"type": "vertical_cylinder", "diameter_m": 2.0, "fixed_volume_m3": 2.0},
     "density": {"correlation": "linear_wT", "params": {}, "w": {"tag": "AI-203", "units": "wt%"},
                 "T": {"tag": "TI-202", "units": "degC"}, "accuracy_abs": 13.0},
     "composition": {"same_as_stream": "S03"}}
  ],
  "envelopes": [{"id": "overall", "equipment": ["E-301", "E-301H", "E-302", "D-302"], "watch_tags": ["AI-402"]}],
  "windows": {"balance": "1h", "detect": "24h"},
  "detection": {"alpha": 0.001, "min_hours": 12},
  "baseline": {"start": "2024-03-01 06:00+00:00", "end": "2024-03-15 06:00+00:00"}
}
```

### Field reference

| field | meaning |
|---|---|
| `flow.basis` | `mass` or `volume` |
| `flow.accuracy_pct` | stated accuracy, % of reading, 95 % |
| `density` | used to convert a volumetric meter; a `tag`, a `correlation`, or a `value` (see properties.md) |
| `density_reading` | a density tag on a mass meter (Coriolis); reported, not used for conversion |
| `density_check` | a relation to test a measured density against; adds a property constraint |
| `composition.<c>` | `tag` + `units` + `accuracy_abs` (in tag units), or a fixed `value` (mass fraction) |
| `estimate` | for an unmetered stream: `{value_kgh, sigma_kgh}`, `"free"`, or `"internal"` (both ends inside the envelope) |
| `include` | `false` to leave a stream out (utilities) |
| `inventories[].geometry` | `vertical_cylinder` (`diameter_m`, `fixed_volume_m3`, `level_offset_m`), `horizontal_cylinder` (`diameter_m`, `length_m`), or `table` (`level`, `volume_m3`) |
| `inventories[].composition` | per component spec, or `{"same_as_stream": id}` |
| `envelopes[].watch_tags` | utility-side tags (condensate pH, cooling water conductivity) to check when a real loss is found |
| `windows.balance` | balance and reconciliation window (default 1 h) |
| `windows.detect` | rolling window for detection (default 24 h) |
| `baseline` | a period of normal operation |
