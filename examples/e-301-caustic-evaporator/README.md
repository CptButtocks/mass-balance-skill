# Example: E-301 caustic soda evaporator

A complete run of the mass balance skill, from a PDF of the PFD to the final report. The data is simulated with [HistorianSim](https://github.com/ScottDuncanAI/HistorianSim). Test results are in [DEMO.md](../../DEMO.md).

| Path | What it is |
|---|---|
| `E-301_PFD.pdf` | The process flow diagram, the only drawing the skill was given |
| `kg-work/` | pid-to-kg's work folder: rendered page, hints, Claude's extraction (`extract/page_01.json`) and the knowledge graph in `kg/` |
| `data/historian_10s.parquet` | 90 days of historian data, long format (`tag, timestamp, value, quality`) |
| `data/tags.csv` | Tag dictionary with units and ranges |
| `data/PROCESS_DESCRIPTION.md` | The plant as an engineer would describe it: equipment, geometry, density relation, meter accuracies |
| `model.json` | The balance model: drafted from the graph by `mb.py draft`, completed from the process description. Every value carries its source. |
| `results/` | The report, `mass_balance_report.html`. Charts, `results.json` and CSV tables are in `results/supporting_files/` |
| `holdout/` | Blind runs on other HistorianSim datasets of the same plant |
| `run_holdout.py` | Runs the skill on another HistorianSim dataset, giving it only the blind files |
| `score_against_key.py` | Scores a run against HistorianSim's answer key, after the run |

The answer key is not included. To score a run, generate the dataset with HistorianSim and point `score_against_key.py` at it.

## Try it

Open this folder in Claude Code with the skills installed and ask:

> Do a mass balance on E-301 using the data in `data/` and the PFD. The first 14 days were normal operation.

Or run the finished model directly:

```bash
python ../../skills/mass-balance/scripts/mb.py run --model model.json --out results
```
