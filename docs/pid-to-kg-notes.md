# Notes for the pid-to-kg repo

Issues found while running pid-to-kg 0.1.0 on the E-301 PFD for the mass balance example. Fix them in the pid-to-kg repo, then refresh the bundled copy with `python tools/sync_pid_to_kg.py`. Never edit `skills/pid-to-kg/` here directly.

## 1. DEXPI export fails when the plant id starts with a digit or contains a hyphen

**Seen on:** `--plant-name "E-301 caustic soda evaporator"`, which gives the plant id `e-301-caustic-soda-evaporator`.

**Result:** `dexpi: FAILED`. The XSD rejects the `Model` element:

```
Element 'Model', attribute 'name': [facet 'pattern'] The value 'e-301-caustic-soda-evaporator'
is not accepted by the pattern '([A-Za-z_][A-Za-z_0-9]*)'.
```

The DEXPI metamodel check passed and all other outputs were fine. Any plant name with a hyphen fails, and most equipment-tag-style names have one.

**Cause:** `scripts/pidkg/dexpi/mapping.py` line 144 keeps `-` in the slug and allows a leading digit:

```python
slug = re.sub(r"[^A-Za-z0-9_-]+", "_", kg.plant.id).strip("_") or "plant"
```

**Suggested fix:**

```python
slug = re.sub(r"[^A-Za-z0-9_]+", "_", kg.plant.id).strip("_") or "plant"
if slug[0].isdigit():
    slug = f"plant_{slug}"
```

The URI can keep the original id. Add a test that builds a graph with the plant name `"E-301 test"` and checks that the export is valid.

## 2. Observations, no change needed

- The PFD style drawing (no line numbers, TI balloons shared on the DCS, a cascade drawn as a dashed line between two controllers) extracted cleanly with no QA errors. Every flow meter landed on the correct pipe segment.
- The graph has no engineering units and no stream composition. The mass balance skill gets both from the tag dictionary and the process description, which is the intended split.
