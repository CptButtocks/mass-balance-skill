# Interpreting the results

## results.json

The full format, with every key, is in `output_format.md`. The balance-specific sections:

| key | what it says |
|---|---|
| `baseline_closure` | For each balance: mean gap in normal operation, its day-to-day spread, what the meter accuracies allow (1 sigma), the gap as % of inflow, and whether it is within twice the allowed uncertainty |
| `volume_vs_mass` | The same envelope balanced on raw volumes and on mass, as % of inflow |
| `reconciliation_baseline` | Average measured and reconciled value of every variable in the baseline, and its mean normalised adjustment |
| `baseline_global_test` | How often the hourly balances fail the chi-square test in the baseline. Above about 20 %, the stated accuracies are optimistic or something is standing wrong |
| `incidents` | When the balances changed, the most likely explanation, its size, equivalent explanations, the evidence from outside the balance, and the runners-up |
| `drift` | Slow change over the record outside incidents, and the instrument that best explains it |
| `data_quality` | Bad-quality samples, missing data and frozen readings among the tags used |

## Reading an incident

- **Verdict**: the explanation after tie-breaking, in plain words, for example "Meter error: FI-203 reading low by 204 kg/h" or "Real loss of about 130 kg/h of liquid from E-301 (not metered)".
- **Size**: the median over the incident. For a ramp ("growing"), the final size is larger than the median.
- **Explains x %**: how much of the change in the balances this one explanation accounts for. Below about 70 %, two things may be happening at once, or the true cause is not in the hypothesis list (an unmetered stream that started flowing, a wrong density relation). Look at the runners-up.
- **Same signature in the balances**: alternatives the balance cannot separate. If no evidence separated them, report both.
- **Evidence**: the valve check and the utility-analyzer check. Trust them only when the trend agrees.
- **Persisting**: the change was still present after 10 days and the reference restarted from the new level. Ask whether it was ever corrected; if not, the plant's balance now carries that error.
- **Equally consistent**: the data cannot separate the explanations listed. Give the user all of them and say what field check would decide.

## Common pitfalls

- **Volumetric balance.** Never conclude a loss from a volumetric gap. Convert to mass first.
- **Wrong density on a big stream.** A 1 % density error on the largest stream is a 1 % imbalance. If the only standing gap points at a density, check the relation and the temperature used.
- **Unmetered streams.** Sample points, purges, flushes, drains and vents add up. A standing loss of a few tenths of a percent with no incident is often one of these.
- **Analyzer timing.** Analyzers lag the flows by minutes and update every few minutes. Hourly windows absorb this; do not run with windows shorter than about 4 analyzer cycles.
- **Level instruments on density.** A DP level transmitter reads a level that depends on the density it was calibrated for. If the liquid density changes, the indicated level changes with no real change in inventory.
- **Startup and shutdown.** Inventories swing and meters run outside their range. Exclude these periods from the baseline.
- **Background drift is not a fault.** Instruments drift between calibrations. Report it as a calibration priority, not an incident.
- **Not every process problem is a balance problem.** Fouling, utility problems and control problems change energy and control behaviour without opening a mass balance. That is correct, not a miss.
