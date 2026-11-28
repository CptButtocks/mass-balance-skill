# Demo: E-301 caustic soda evaporator

This page records how the mass balance skill was tested, including the run that went badly.

## The test plant

E-301 is a single-effect vacuum evaporator. It concentrates 32 wt% caustic soda (cell liquor) to 50 wt%, with a condenser and a condensate receiver D-302. The datasets come from [HistorianSim](https://github.com/ScottDuncanAI/HistorianSim). Each one holds:
- 90 days of 10-second historian data, compressed the way a real historian stores it;
- a 14-day clean baseline;
- nine fault episodes and two deliberate operator moves;
- an answer key the skill never reads.

| Stream | Meter | Basis |
|---|---|---|
| Feed | FT-201 magnetic flowmeter, with DI-201 densitometer and AI-201 analyzer | m3/h |
| Product | FT-203 Coriolis, with AI-203 analyzer | kg/h |
| Condensate | FT-302 magnetic flowmeter | m3/h |
| Vent to vacuum package | not metered, about 19 kg/h | estimate |
| Steam | FT-401 vortex | utility, outside the balance |

**The full chain was automatic.**
- The PFD was drawn by HistorianSim and printed to PDF.
- pid-to-kg turned the PDF into a knowledge graph with no QA errors.
- The skill drafted the balance model from that graph and mapped every drawing instrument to its historian tag.
- Claude completed the model from the process description: meter accuracies, the density relation, vessel geometry and the vent estimate.

The example is in [`examples/e-301-caustic-evaporator/`](examples/e-301-caustic-evaporator/).

## How it was scored

`score_against_key.py` compares the skill's incidents with the answer key, after the run.
- **A balance fault** is a flowmeter, densitometer or analyzer error, or a real loss of material. It should raise an incident with the right explanation. Only the primary verdict counts as correct. When the skill lists two explanations as equally consistent and the right one is second, that scores as *ambiguous*, not correct.
- **Every other fault** changes the process without changing what enters or leaves: heater fouling, air in-leakage, cooling water or steam supply problems, valve stiction, pump surging, a weaker feed, the Coriolis density reading. The skill should stay silent on these. An incident on one of them is a false alarm.

## Results

| Dataset | Faults | Role | Balance faults correct | False alarms |
|---|---|---|---|---|
| `evap-rca` seed 7 | same types as seed 11 | development | 5 of 5 | 0 |
| `evap-holdout` seed 23 | 5 fault types not in seed 7 | **first blind run** | **1 of 5** | **3** |
| `evap-holdout` seed 23 | as above | after the fixes below (no longer blind) | 5 of 5 | 0 |
| `evap-rca` seed 11 | same types as seed 7, new period | **blind run after the fixes** | **5 of 5** | **0** |

### Normal operation (first 14 days)

| Dataset | Total mass closure | NaOH closure | Within meter accuracy? |
|---|---|---|---|
| Seed 7 | +0.11 % | -0.25 % | yes |
| Seed 11 | -0.12 % | -0.14 % | yes |
| Seed 23 | -0.13 % | -0.01 % | yes |

On seed 7 the same meters added up as volumes miss by -3.45 %, against +0.35 % on a mass basis.

### Seed 11, blind

| Fault | Severity | The skill said | Detected (true onset) |
|---|---|---|---|
| Coriolis FT-203 zero shift | moderate | FI-203 reading low by 204 kg/h | day 23.0 (22.8) |
| Drain valve on the circulation line passing | moderate | Real loss of about 130 kg/h of liquid from E-301 | day 40.2 (39.2) |
| Feed densitometer DI-201 reading high | subtle | DI-201 reading high by 3.5 kg/m3 | day 58.2 (56.0) |
| Product analyzer AI-203 drift | subtle | AI-203 reading high by 0.30 wt% | day 75.8 (72.1) |
| Heater tube leak into the steam side | obvious | Real loss of about 193 kg/h of liquid from E-301 | day 80.3 (80.0) |

It stayed silent on heater fouling, a weaker feed, LV-203 stiction, warm cooling water and both operator moves.

## What the first blind run exposed

Seed 23 contains fault types the skill had not been developed on, and it scored 1 of 5. Two flaws caused this, and neither is specific to this plant.

1. **The drift reference could be contaminated.** The reference that follows slow calibration drift was a straight line fitted to the previous 14 days and extrapolated during an alarm.
   - A slow analyzer drift had a few days' head start before its alarm, and tilted that line.
   - The tilted line was then extrapolated for 50 days, so the alarm never ended. It swallowed four later events, three of them non-balance faults.
   - **Fix:** a robust (Theil-Sen) slope over up to 6 weeks, a median level, and a 10-day cap on any alarm. A change that lasts longer is reported as *persisting* and the reference restarts from the new level.
2. **The valve check drew the wrong conclusion.**
   - The skill read "the product valve agrees with its meter" as proof of a real loss. Product flow also really falls when the feed meter reads high, because the feed controller then passes less feed.
   - The check also ran on the feed flow loop, where the reading sits at setpoint and the valve moves with pump head, so it carried no information.
   - **Fix:** the check is used only where flow follows valve position in the baseline (R² ≥ 0.5 on hourly means), and it compares against the period before the fault began. A meter that agrees with its valve clears that meter only.
   - When two meter biases remain tied, the one needing the smaller error for its stated accuracy is preferred.

After the fixes, seed 7 still scored 5 of 5 and seed 23 scored 5 of 5. Seed 23 was used to find the problems, so that score is not a blind result. Seed 11 was then run once, blind, with no changes afterwards.

A fresh blind run on the seed 23 fault types (a new `evap-holdout` seed) has not been done yet.

## Limits of this test

- **One plant, simulated.** The simulator has realistic instruments, noise, control and historian compression, but real plants have problems it does not model.
- **The balance model was written once for E-301** and reused unchanged for every dataset. On a new plant, the quality of the model (densities, accuracies, the vent estimate) matters as much as the method.
- **A loss is located to a vessel, not to an item.** Which drain or seal is passing needs a walk-down.

## Reproducing it

```bash
pip install -e ".[dev]"
cd examples/e-301-caustic-evaporator
python ../../skills/mass-balance/scripts/mb.py run --model model.json --out results
```

The held-out datasets come from HistorianSim (`historiansim generate evap-rca --seed 11`, `historiansim generate evap-holdout --seed 23`). `run_holdout.py` runs the skill on one blind, and `score_against_key.py` scores it.
