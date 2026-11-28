# Mass balance: E-301 Caustic Soda Evaporator

Data from Mar 1, 2024 to May 30, 2024. Normal operation (the baseline): Mar 1, 2024 to Mar 15, 2024.

## Key takeaways

- **In normal operation the plant balances:** total mass closes within 0.11 % and NaOH closes within 0.25 % of inflow, inside what the meter accuracies allow. Added up as volumes, the same meters miss by 3.5 %: that comes from the volume basis, not from a loss.
- **Real loss of material:** about 127 kg/h (1.0 % of inflow) of liquid from E-301, Apr 10–15. No instrument saw where it went: a drain, vent, seal, sample point or spill.
- **Real loss of material:** about 202 kg/h (1.5 % of inflow) of liquid from E-301, May 20–28. AI-402 (Heater steam condensate pH) moved sharply at the same time, so the material was probably getting into that utility stream.
- **Instrument error:** flowmeter FI-203 on E-301 -> 50 % caustic to storage read 203 kg/h low (2.4 % of its reading), Mar 23–31.
- **Instrument error:** density meter DI-201 on cell liquor 32 % NaOH from P-201 -> E-301 read 3.5 kg/m3 high (0.3 % of its reading), Apr 26 – May 2.
- **Instrument error:** analyzer AI-203 on E-301 -> 50 % caustic to storage read 0.28 wt% high, May 12–18.
- **Slow drift:** AI-203 (NaOH in E-301 -> 50 % caustic to storage) reading high by 2.55 wt% by the end of 89 days, growing steadily. Normal between calibrations, but worth checking first at the next calibration round.
- **Data:** FI-203 did not change for 6 h or more (1 time): check the transmitter is not freezing.

## Actions

1. Look for a leak from E-301 into the utility stream where AI-402 (Heater steam condensate pH) moved: trend it and take a sample of that stream. *(loss, May 20–28)*
2. Walk down E-301 for passing drains, vents, sample points, seals and relief valves. *(loss, Apr 10–15)*
3. Recalibrate AI-203: it is drifting high and also had a step error (May 12–18).
4. Confirm FI-203 was checked or recalibrated after its error (Mar 23–31). If not, check it against a reference.
5. Confirm DI-201 was checked or recalibrated after its error (Apr 26 – May 2). If not, check it against a reference.

These are statistical signatures in plant data. Confirm them in the field before acting.

## Incidents

### Meter error: FI-203 (E-301 -> 50 % caustic to storage) reading low by 203 kg/h

- **Finding:** `mass-balance-1`, instrument error, severity strong.
- **When:** estimated onset 2024-03-23 18:00; alarm 2024-03-24 07:00 to 2024-03-31 03:00.
- **Size:** -203.3 kg/h, 2.4 % of its reading (step). This explanation accounts for 100 % of the change in the balances.
- FI-203 changed by -263 against the two days before the onset; its valve LV-203 (LV-203.POS) moved -0.50 and implies -77.1. Meter and valve disagree: the reading is not following the flow the valve passes.
- The balance alone could not separate unmetered loss of liquid from E-301 from bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h); the evidence above decided it.
- **Field checks:** Check FI-203 (E-301 -> 50 % caustic to storage) against its last calibration, a clamp-on meter or a tank gauge. Trend FI-203 against its valve position (LV-203.POS) over the incident.
- **Other explanations, by likelihood ratio:** unmetered loss of liquid from E-301 (248); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (248); bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) (204); bias on D-302 -> process condensate to cell room: FI-302 (m3/h) (103)

### Real loss of about 127 kg/h of liquid from E-301 (not metered)

- **Finding:** `mass-balance-2`, material loss, severity moderate.
- **When:** estimated onset 2024-04-10 11:00; alarm 2024-04-11 06:00 to 2024-04-15 23:00.
- **Size:** +127.2 kg/h, 1.0 % of inflow (step). This explanation accounts for 100 % of the change in the balances.
- FI-203 changed by -133 against the two days before the onset; its valve LV-203 (LV-203.POS) moved -0.77 and implies -120. Meter and valve agree: FI-203 reads the real flow.
- No utility-side measurement moved: the loss is to a route with no instrument (drain, vent, seal, spill).
- The balance alone could not separate bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) from unmetered loss of liquid from E-301; the evidence above decided it.
- **Field checks:** Walk down D-302, E-301, E-301H, E-302: drains, vents, sample points, seals and relief valves. Check the utility-side measurements (AI-402) for process material, and take a sample of the utility return.
- **Other explanations, by likelihood ratio:** bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (93); unmetered loss of liquid from E-301 (93); bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) (80); bias on D-302 -> process condensate to cell room: FI-302 (m3/h) (43)

### Meter error: density DI-201 (cell liquor 32 % NaOH from P-201 -> E-301) reading high by 3.54 kg/m3

- **Finding:** `mass-balance-3`, instrument error, severity moderate.
- **When:** estimated onset 2024-04-26 20:00; alarm 2024-04-28 06:00 to 2024-05-02 01:00.
- **Size:** +3.5 kg/m3, 0.3 % of its reading (growing). This explanation accounts for 100 % of the change in the balances.
- **Field checks:** Compare DI-201 (cell liquor 32 % NaOH from P-201 -> E-301) with a lab density on a sample taken at the same time.
- **Other explanations, by likelihood ratio:** bias on cell liquor 32 % NaOH from P-201 -> E-301: density (kg/m3) (53); bias on cell liquor 32 % NaOH from P-201 -> E-301: NaOH (AI-201, mass fraction) (19); unmetered loss of liquid from E-301 (4); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (4)

### Analyzer error: AI-203 (NaOH in E-301 -> 50 % caustic to storage) reading high by 0.28 wt%

- **Finding:** `mass-balance-4`, instrument error, severity moderate.
- **When:** estimated onset 2024-05-12 03:00; alarm 2024-05-14 23:00 to 2024-05-18 07:00.
- **Size:** +0.28 wt% (growing). This explanation accounts for 100 % of the change in the balances.
- **Field checks:** Take a lab sample at AI-203 (NaOH in E-301 -> 50 % caustic to storage) and compare it with the analyzer reading.
- **Other explanations, by likelihood ratio:** bias on E-301 -> 50 % caustic to storage: NaOH (AI-203, mass fraction) (27); bias on D-302 -> process condensate to cell room: FI-302 (m3/h) (17); bias on D-302 -> process condensate to cell room: density (kg/m3) (17); unmetered loss of liquid from D-302 (17)

### Real loss of about 202 kg/h of liquid from E-301 (not metered)

- **Finding:** `mass-balance-5`, material loss, severity strong.
- **When:** estimated onset 2024-05-20 13:00; alarm 2024-05-21 01:00 to 2024-05-28 01:00.
- **Size:** +201.7 kg/h, 1.5 % of inflow (step). This explanation accounts for 100 % of the change in the balances.
- FI-203 changed by -198 against the two days before the onset; its valve LV-203 (LV-203.POS) moved -1.18 and implies -182. Meter and valve agree: FI-203 reads the real flow.
- AI-402 moved +41 standard deviations from baseline during the incident: material may be leaving through that route.
- **Field checks:** Walk down D-302, E-301, E-301H, E-302: drains, vents, sample points, seals and relief valves. Check the utility-side measurements (AI-402) for process material, and take a sample of the utility return.
- **Other explanations, by likelihood ratio:** unmetered loss of liquid from E-301 (242); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (242); bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) (199); bias on D-302 -> process condensate to cell room: FI-302 (m3/h) (100)

![Each balance over time](chart_closure.png)

![Detection](chart_detection.png)

Top: each balance, day by day, as % of inflow. The grey band is what the meter accuracies allow; shaded periods are incidents. Bottom: all balances together against the alarm threshold.

## How well the plant balances in normal operation

| Balance | Mean gap | Day-to-day spread | Expected from meter accuracy (1 sigma) | Gap, % of in | Within accuracy? |
|---|---|---|---|---|---|
| overall: total mass | +14.2 kg/h | 44.4 | 43.3 | +0.11 % | yes |
| overall: NaOH | -10.4 kg/h | 36.7 | 27.4 | -0.25 % | yes |
| S10: measured density vs relation | +0.6 kg/m3 | 1.0 | 6.7 | - | yes |

**Volume versus mass.** On envelope overall (metered streams only; S06 left out), the raw volumes miss by -3.45 % while the same streams on a mass basis miss by +0.35 %. Volumes are not conserved when densities and temperatures differ between streams; only the mass basis is meaningful.

![Volume versus mass](chart_volume_vs_mass.png)

## Slow drift between calibrations

Outside the incidents, the balances drift steadily over the record. The single explanation that fits best: **Analyzer error: AI-203 (NaOH in E-301 -> 50 % caustic to storage) reading high by 2.55 wt% by the end of 89 days, growing steadily** (it accounts for 82 % of the drift). Next best: Analyzer error: AI-201 (NaOH in cell liquor 32 % NaOH from P-201 -> E-301) reading low by 1.42 wt%. Slow drift like this is normal between calibrations; it is the instrument to check first at the next calibration round.

## Technical details

### What was balanced

- **overall**: D-302, E-301, E-301H, E-302. In: S10. Out: S03, S06, S09. Inventories: E-301, D-302.
- Data: `historian_10s.parquet` (long format), 2024-03-01 06:00 to 2024-05-30 06:00, 20 tags used, resampled to 1min.

### Reconciled values (baseline average)

| Variable | Measured | Reconciled | Uncertainty (1 sigma) | Mean normalised adjustment |
|---|---|---|---|---|
| E-301 -> 50 % caustic to storage: FI-203 (kg/h) | 8,468 | 8,468 | 6.35 | -0.07 |
| E-301 -> 50 % caustic to storage: NaOH (AI-203, mass fraction) | 0.4988 | 0.4984 | 0.0015 | +0.50 |
| E-302 -> to vacuum package (non-condensables): estimated, unmetered (kg/h) | 19 | 21.59 | 15 | -0.47 |
| D-302 -> process condensate to cell room: FI-302 (m3/h) | 4.75 | 4.752 | 0.0119 | -0.47 |
| D-302 -> process condensate to cell room: density (kg/m3) | 992.6 | 992.6 | 0.5 | -0.47 |
| cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) | 10 | 9.997 | 0.025 | +0.22 |
| cell liquor 32 % NaOH from P-201 -> E-301: density (kg/m3) | 1,321 | 1,321 | 0.5 | +0.18 |
| cell liquor 32 % NaOH from P-201 -> E-301: density relation error (kg/m3) | 0 | -0.04599 | 6.5 | +0.01 |
| cell liquor 32 % NaOH from P-201 -> E-301: NaOH (AI-201, mass fraction) | 0.3188 | 0.3194 | 0.0015 | -0.50 |
| E-301: accumulation (kg/h) | -0.3356 | 2.938 | 16.9 | -0.47 |
| E-301: NaOH accumulation (kg/h) | -0.01827 | -1.452 | 8.57 | +0.50 |
| D-302: accumulation (kg/h) | 0.003268 | 0.7252 | 7.92 | -0.47 |
| D-302: NaOH accumulation (kg/h) | 0 | -1.953e-14 | 1e-06 | +0.50 |

Global test in the baseline: mean statistic 2.9 on 3 degrees of freedom; 6 % of hourly windows fail at the 5 % level. A mean adjustment above about 2 in the table marks a meter that disagrees with the others even in normal operation: a standing bias worth a calibration check.

### Data quality

Share of samples flagged bad: AI-203 0.95 %, AI-402 0.90 %, DIC-203.PV 0.44 %, FI-203 0.42 %, FI-302 0.07 %, FIC-401.PV 0.42 %, FV-401.POS 0.65 %, LIC-201.PV 0.50 %, LIC-302.PV 0.09 %, LV-203.POS 0.94 %, LV-302.POS 0.20 %, TI-202 0.59 %, TI-203 0.52 %, TI-302 0.06 %, TI-501 0.08 %.
Readings that did not change for 6 h or more (possible frozen transmitter): FI-203 (1 stretch).

### Limits

- Findings are statistical signatures in plant data, not proven causes. Confirm in the field before acting.
- Hypotheses with the same signature in the balances cannot be separated by the balances alone. The report says which evidence, if any, separated them.
- Results depend on the baseline being normal operation and on the stated meter accuracies.

## Files

This report is the only file you need. The numbers behind it are in the `supporting_files` folder next to it, for Excel or other tools:

- `results.json`: everything in this report, machine-readable.
- `stream_mass_flows_daily.csv`: each stream in kg/h, daily.
- `measured_variables_hourly.csv` and `constraint_residuals_hourly.csv`: measured values and balance residuals, hourly.
- `detection.csv`: hourly detection statistics.
- The charts as PNG files, and this report as Markdown. `README.txt` lists every file.