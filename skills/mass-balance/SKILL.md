---
name: mass-balance
description: Performs a mass balance on a chemical or process plant from historian data and its process context (a knowledge graph, a P&ID or PFD, a tag list, a process description). Converts every meter to a mass basis (density, temperature, composition), includes vessel inventory changes, reconciles the measurements against the total and component balances, and finds meter errors, analyzer drift and real material losses with their timing and size. Use when the user asks for a mass balance, material balance, component balance, balance closure, data reconciliation, unaccounted losses, yield or shrinkage, which flowmeter is wrong, or whether material is going missing. If the user has a P&ID or PFD as a PDF but no knowledge graph, this skill builds the graph first with the bundled pid-to-kg skill.
---

# Mass balance

The scripts do the arithmetic: unit conversion, the volume-to-mass basis, inventories, reconciliation, gross error tests, detection and charts. You do the engineering judgement: which streams cross the balance boundary, which are utilities, where densities and accuracies come from, and whether the findings make physical sense. Show the user every judgement call and ask them to confirm the ones that matter.

All scripts live in `scripts/` next to this file. Run them with full paths. Work in a folder in the user's directory, for example `mass_balance/<plant>`, and give every `--out` as an absolute path inside that folder, so nothing is written into the skill's own folder.

**Setup (do it yourself, silently unless something is missing).** Python 3.10 or newer, then `pip install -r <this skill>/scripts/requirements.txt` in a virtual environment. Check with `python scripts/mb.py doctor`. If Python is missing, ask the user to install it from python.org and stop.

The people using this are usually process engineers. Talk in engineering terms, run every command yourself, and never ask them to edit JSON or code.

## Workflow

```
- [ ] 0. Inputs:    find the data, the tag list, the process context
- [ ] 1. Graph:     use the knowledge graph, or build one from the P&ID (bundled pid-to-kg), or write topology.json
- [ ] 2. Streams:   python scripts/mb.py streams --kg <graph>      -> confirm boundary and utilities
- [ ] 3. Draft:     python scripts/mb.py draft --kg <graph> --tags <tags> --data <history> --out model.json
- [ ] 4. Complete:  fill every TODO from the process description, data sheets or the user; record the source
- [ ] 5. Check:     python scripts/mb.py check --model model.json
- [ ] 6. Run:       python scripts/mb.py run --model model.json --out <job folder>/results
- [ ] 7. Review:    read results/results.json and the charts; test every finding against the physics
- [ ] 8. Report:    answer in the fixed layout in step 8, citing finding ids
```

### 0. Inputs

Ask for, or find in the folder:

- **Historian data**: CSV, Excel or Parquet, long (`tag, timestamp, value[, quality]`) or wide (one column per tag). Compressed exports are fine; the loader interpolates between stored points and never across a bad-quality sample.
- **Tag dictionary**: at least tag, description and engineering units. Units decide what each tag measures, so they matter.
- **Process context**, the more the better: a knowledge graph, a P&ID or PFD PDF, a process description, vessel data sheets, meter data sheets.
- **A period of normal operation** to use as the baseline, at least three days and ideally two weeks. Ask if it is not documented.

### 1. The graph

- **A knowledge graph is supplied** (`graph.json` or a `kg/` folder from pid-to-kg, or GraphML): use it.
- **A P&ID or PFD PDF and no graph**: build the graph with the bundled skill. Read `../pid-to-kg/SKILL.md` and follow it completely, including its QA loop, with its work directory inside this job's folder. Its scripts are in `../pid-to-kg/scripts/`. Then continue here with `<work>/kg`.
- **Neither**: write `topology.json` with the user from the tag list and process description (format in `references/input_contract.md`). Keep it to the streams that cross the balance boundary, the meters on them and the vessels with level.

### 2. Streams and the boundary

`mb.py streams` lists every material path between equipment and battery limits, with the instruments and control valves on it. Pumps are folded into the stream they move. Decide with the user:

- **Utilities** such as steam, cooling water, nitrogen and instrument air exchange heat but not material with the process. They are excluded from the balance. The draft guesses from line names; confirm each one.
- **The envelope**: by default, every process item on the drawing. Add sub-envelopes only where the streams crossing them are metered, or the balance has nothing to test.
- **Unmetered streams that cross the boundary** (vents, drains to sump, sample points, purges) need an estimate with an uncertainty from the process description, or `"free"` if nothing is known. A free stream absorbs its envelope's imbalance and removes that balance's ability to test anything. Say so to the user.

### 3–4. Draft and complete the model

`mb.py draft` writes `model.json` with every stream, the historian tag mapped to each drawing instrument, meter types and default accuracies where the drawing names the meter, inventories, and the envelope. It maps a field transmitter on the drawing (FT-201) to the tag that carries its reading in the historian (FIC-201.PV) through the signal lines and loop membership. Check every mapping in the printout.

What the draft cannot know is left as `TODO`. Fill each one and add a `"source"` note saying where the value came from:

| TODO | Where to get it |
|---|---|
| Density for a volumetric meter | An inline density tag on the same line; else a density relation from the process description or a property table, with the stream's temperature and composition tags; else a fixed value. See `references/properties.md`. Never leave a volumetric meter on a volume basis. |
| Meter accuracy | Data sheet or process description; else the defaults in `references/meter_uncertainty.md`, and say they are defaults. |
| Analyzer accuracy | Data sheet; else 1 to 2 % of reading. |
| Vessel geometry | Data sheet or process description: diameter, the volume below the level zero (heads, cones, heaters, circulation loop), or a strapping table. |
| Contents density and composition | Usually the outlet stream's, at the vessel temperature. |
| Composition of streams without an analyzer | Zero for a pure solvent or vapour stream, or a fixed value from the process description. Without a composition on every crossing stream, the component balance is skipped. |
| Baseline | A documented normal period, or ask. |

Ask the user only for what the documents do not give, in one short message.

### 5–6. Check and run

`mb.py check` refuses to run while a TODO remains or a tag is missing from the data. `mb.py run` clears its own earlier files from the output folder, then writes:

- `results.json`: everything, machine-readable, in a fixed and validated format (schema 1.0, `references/output_format.md`);
- `mass_balance_report.md` and `mass_balance_report.html` (self-contained, charts embedded);
- `chart_closure.png`, `chart_detection.png`, and `chart_volume_vs_mass.png` when volumetric meters are involved;
- hourly constraint residuals, measured variables, daily stream mass flows, and the detection statistics as CSV.

Never edit `results.json` or the report by hand. If something in them is wrong, fix the model and run again.

### 7. Review before you report

Read `results.json` and look at the charts. Start with `summary` and `findings`: one finding per incident, plus one for significant drift, each with an `id` (`mass-balance-1`, ...), `kind`, `category`, times, `severity`, `tags`, `summary`, `evidence` and `checks`. The balance-specific detail is in `baseline_closure`, `volume_vs_mass`, `reconciliation_baseline`, `incidents` and `drift`. For each item, check it against the process:

- **Baseline closure.** Is each balance's mean gap within about twice the uncertainty implied by the meter accuracies? If not, there is a standing problem even in normal operation: look at the reconciliation table. A meter with a mean normalised adjustment above about 2 disagrees with the others.
- **Volume versus mass.** If volumetric meters are involved, quote both gaps. A large volumetric gap that disappears on a mass basis is expected; it is a basis effect, not a loss.
- **Incidents.** Each has a time window, an onset estimate, a verdict, a size and evidence. The balance alone cannot separate hypotheses with the same signature: a product meter reading low looks exactly like product leaking out before the meter. The pipeline breaks the tie with valve positions (on a pumped line, a real flow change moves the control valve; a meter error does not) and with analyzers on utility streams (process material leaking into steam condensate or cooling water). Check that the tie-breaking evidence is real on the trend: open the tags in the window.
- **Drift.** A steady drift over the record usually means an instrument drifting between calibrations. Report which one fits best, but say it is a candidate for the next calibration round, not a fault.
- **Transients.** Rate changes and setpoint moves shift inventories. The balance includes level changes, so a correct transient does not alarm. If an incident lines up exactly with a setpoint change, look at the setpoint tags before believing it.
- **Things outside the balance.** A change in heat transfer, vacuum or steam demand does not open a mass balance. If the user asks about such an event, say the mass balance is not the tool and suggest a process-data analysis.

### 8. Report to the user

Always answer in this layout, with these headings in this order, so every run reads the same. Plain engineering language; take every number from `results.json`, never recompute it. Keep a heading even when its section is empty, and say so in one line.

```
## Mass balance: <plant>

**Bottom line:** <one or two sentences: does the plant balance in normal operation, and what went wrong when>

### What was balanced
<envelope and equipment; streams in and out; inventories; basis (mass, and components);
 baseline period; values that are defaults or assumptions, each with its source>

### How well it closes in normal operation
| Balance | Gap | % of inflow | Allowed by meter accuracy (1σ) | Within accuracy? |
<one row per entry in baseline_closure>
<volume versus mass, one sentence with both gaps, when volume_vs_mass is not empty>

### Incidents
| Id | When (onset) | Most likely | Size | Category | Severity |
<one row per incident>
<then, for each incident, one short paragraph headed by its id: the evidence that decided it,
 the alternatives that could not be ruled out, and the field checks from its `checks`>

### Calibration priorities
<the drift finding and runner-up, and any meter with a mean normalised adjustment above about 2; or "None.">

### What would improve the balance
<missing meters, density meters or analyzers that would make a balance testable or decisive>

**Report:** <absolute path to mass_balance_report.html>
These are statistical signatures in plant data. Confirm them in the field before acting.
```

## Method references

- `references/methods.md`: basis conversion, inventory, reconciliation, the global, measurement and GLR tests, the trailing reference, equivalence and tie-breaking, with sources.
- `references/input_contract.md`: data formats, `model.json` schema, `topology.json` format.
- `references/meter_uncertainty.md`: default accuracies by meter type and how to treat them.
- `references/properties.md`: density relations and how to fit one from a property table.
- `references/interpreting_results.md`: what each result means and common pitfalls.
- `references/output_format.md`: every output file and the `results.json` schema.

## Limits

- The balance tests what is metered. Unmetered streams with only an estimate weaken it; a free unmetered stream removes the test of its envelope.
- Equivalent hypotheses stay equivalent unless outside evidence (valves, utility analyzers) separates them. Say so when it does not.
- Sizes and onset times are estimates from rolling averages. Onsets are good to about a day for slow faults.
- It is a steady-state balance with inventory terms, run on hourly windows. It does not model dead time between meters, so very fast transients inside an hour are averaged out.
