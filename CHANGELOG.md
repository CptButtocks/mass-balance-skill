# Changelog

## 0.2.0

Consistent output on every run.

- `results.json` has a fixed, validated format (schema 1.0, `references/output_format.md`): `schema_version`, `tool` and `version`; every key always present; ISO 8601 times; `null` instead of `NaN`; the run fails rather than write anything else.
- New `findings` list in the same format as the process-data-analytics skill: one per incident and one for significant drift, each with an id, kind, category, severity, tags, summary, evidence and field checks. Incidents carry the same id, kind, category, severity, tags and checks.
- `results.json` records the complete model the run used and SHA-256 checksums of the data, tag list and model, with paths as written in the model rather than absolute paths.
- A run removes its own files from an earlier run first, so the output folder never mixes two runs. `chart_volume_vs_mass.png` is written only when volumetric meters are involved.
- The report shows each incident's id, category, severity and field checks.
- SKILL.md: `--out` is an absolute path in the user's working folder; Claude reports in a fixed layout that cites finding ids.
- Example results for E-301 regenerated in the new format. Verdicts are unchanged.

## 0.1.0 (unreleased)

First release.

- `mass-balance` skill:
  - Inputs: historian data in long or wide format (CSV, Excel, Parquet, compressed or not), a tag dictionary, and process context from a pid-to-kg knowledge graph, GraphML or a hand-written `topology.json`.
  - Drafts the balance model automatically from the graph: streams, the historian tag behind each drawing instrument, meter types, valves, vessels with level, utilities and the envelope. Claude completes it from the process description.
  - Puts every stream on a mass basis (density from an inline meter, a relation in temperature and composition, or a value) and includes vessel inventory changes.
  - Closes total and component balances, plus density-consistency checks.
  - Reconciles the measurements by weighted least squares with global and measurement tests.
  - Detects changes against a trailing, drift-following reference with GLR attribution. Separates meter errors from real losses using control valve positions and utility-side analyzers. Reports slow calibration drift separately.
  - Writes a Markdown and self-contained HTML report with charts, `results.json` and CSV tables.
- `pid-to-kg` 0.1.0 bundled, with `tools/sync_pid_to_kg.py` to refresh the copy and its tests.
- Detection follows slow drift with a robust trailing reference (Theil-Sen slope over up to 6 weeks, median level). An alarm longer than 10 days is reported as persisting and the reference restarts, so one uncorrected change cannot hide later events.
- The valve check runs only where flow follows valve position in the baseline (R² ≥ 0.5 on hourly means), and compares against the period before the estimated onset. A meter that agrees with its valve is cleared; one that disagrees is convicted. Tied meter biases are ranked by the error each needs relative to its stated accuracy.
- Worked example: E-301 caustic soda evaporator from HistorianSim, from PFD to knowledge graph to mass balance, scored against the answer key. Results, including the first blind run that failed and what was fixed, are in `DEMO.md`.
