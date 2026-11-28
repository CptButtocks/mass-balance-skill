# Mass balance: E-301 Caustic Soda Evaporator

Data: `historian_10s.parquet` (long format), 2024-03-01 06:00:00+00:00 to 2024-05-30 06:00:00+00:00, 20 tags used, resampled to 1min. Baseline (normal operation): 2024-03-01 06:00:00+00:00 to 2024-03-15 06:00:00+00:00.

## Balance envelopes

- **overall**: D-302, E-301, E-301H, E-302. In: S10. Out: S03, S06, S09. Inventories: E-301, D-302.

## How well the balances close in normal operation

| Balance | Mean gap | Day-to-day spread | Expected from meter accuracy (1 sigma) | Gap, % of in | Within accuracy? |
|---|---|---|---|---|---|
| overall: total mass | -16.6 kg/h | 64.6 | 43.2 | -0.13 % | yes |
| overall: NaOH | -0.2 kg/h | 38.1 | 27.4 | -0.01 % | yes |
| S10: measured density vs relation | +0.7 kg/m3 | 1.0 | 6.7 | - | yes |

**Volume versus mass.** 
On envelope overall (metered streams only; S06 left out), the raw volumes miss by -3.77 % while the same streams on a mass basis miss by +0.02 %. Volumes are not conserved when densities and temperatures differ between streams; only the mass basis is meaningful.

## Reconciled values (baseline average)

| Variable | Measured | Reconciled | Uncertainty (1 sigma) | Mean normalised adjustment |
|---|---|---|---|---|
| E-301 -> 50 % caustic to storage: FI-203 (kg/h) | 8,512 | 8,512 | 6.38 | +0.28 |
| E-301 -> 50 % caustic to storage: NaOH (AI-203, mass fraction) | 0.4963 | 0.4964 | 0.0015 | -0.14 |
| E-302 -> to vacuum package (non-condensables): estimated, unmetered (kg/h) | 19 | 16.75 | 15 | +0.41 |
| D-302 -> process condensate to cell room: FI-302 (m3/h) | 4.741 | 4.739 | 0.0119 | +0.41 |
| D-302 -> process condensate to cell room: density (kg/m3) | 992.5 | 992.5 | 0.5 | +0.41 |
| cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) | 9.997 | 10 | 0.025 | -0.35 |
| cell liquor 32 % NaOH from P-201 -> E-301: density (kg/m3) | 1,322 | 1,322 | 0.5 | -0.23 |
| cell liquor 32 % NaOH from P-201 -> E-301: density relation error (kg/m3) | 0 | 0.8011 | 6.5 | -0.13 |
| cell liquor 32 % NaOH from P-201 -> E-301: NaOH (AI-201, mass fraction) | 0.3196 | 0.3194 | 0.0015 | +0.10 |
| E-301: accumulation (kg/h) | 0.1171 | -2.672 | 16.7 | +0.41 |
| E-301: NaOH accumulation (kg/h) | 0.1801 | 0.5578 | 8.22 | -0.14 |
| D-302: accumulation (kg/h) | -0.07034 | -0.6992 | 7.92 | +0.41 |
| D-302: NaOH accumulation (kg/h) | 0 | 5.595e-15 | 1e-06 | -0.14 |

Global test in the baseline: mean statistic 4.1 on 3 degrees of freedom; 12 % of hourly windows fail at the 5 % level. A mean adjustment above about 2 in the table marks a meter that disagrees with the others even in normal operation: a standing bias worth a calibration check.

## Incidents: when the balances changed, and the most likely explanation

### 1. Meter error: FIC-201.PV (cell liquor 32 % NaOH from P-201 -> E-301) reading high by 0.163 m3/h. Equally consistent with the balances: Real loss of about 152 kg/h of liquid from E-301 (not metered)

- **When:** alarm 2024-03-26 04:00:00+00:00 to 2024-03-30 15:00:00+00:00; estimated onset 2024-03-25 10:00:00+00:00.
- **Size:** +0.2 m3/h (growing). The finding explains 100 % of the change in the balances.
- **Same signature in the balances:** bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h); unmetered loss of liquid from E-301.
- Valve check on FIC-201.PV not possible: flow does not follow valve position in the baseline (R2 0.00).
- FI-203 changed by -137 against the two days before the onset; its valve LV-203 (LV-203.POS) moved -0.79 and implies -124. Meter and valve agree: FI-203 reads the real flow.
- Nothing outside the balances separates these explanations: check each instrument or route in the field.
- **Other explanations, by likelihood ratio:** bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) (135); unmetered loss of liquid from E-301 (133); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (133); bias on E-301 -> 50 % caustic to storage: NaOH (AI-203, mass fraction) (111)

### 2. Analyzer error: AI-201 (NaOH in cell liquor 32 % NaOH from P-201 -> E-301) reading low by 0.22 wt%

- **When:** alarm 2024-04-05 05:00:00+00:00 to 2024-04-07 19:00:00+00:00; estimated onset 2024-04-02 14:00:00+00:00.
- **Size:** -0.22 wt% (step). The finding explains 100 % of the change in the balances.
- **Other explanations, by likelihood ratio:** bias on cell liquor 32 % NaOH from P-201 -> E-301: NaOH (AI-201, mass fraction) (30); bias on E-301 -> 50 % caustic to storage: NaOH (AI-203, mass fraction) (8); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (8); unmetered loss of liquid from E-301 (8)

### 3. Meter error: FI-302 (D-302 -> process condensate to cell room) reading low by 0.179 m3/h

- **When:** alarm 2024-04-22 14:00:00+00:00 to 2024-04-24 06:00:00+00:00; estimated onset 2024-04-18 20:00:00+00:00.
- **Size:** -0.2 m3/h (step). The finding explains 100 % of the change in the balances.
- **Same signature in the balances:** bias on D-302 -> process condensate to cell room: density (kg/m3); unmetered loss of liquid from D-302; unmetered loss of component-free material (e.g. vapour or water) from overall.
- FI-302 changed by -0.123 against the two days before the onset; its valve LV-302 (LV-302.POS) moved +0.11 and implies +0.00982. Meter and valve disagree: the reading is not following the flow the valve passes.
- **Other explanations, by likelihood ratio:** bias on D-302 -> process condensate to cell room: FI-302 (m3/h) (19); bias on D-302 -> process condensate to cell room: density (kg/m3) (19); unmetered loss of liquid from D-302 (19); unmetered loss of component-free material (e.g. vapour or water) from overall (19)

### 4. Real loss of about 57 kg/h of liquid from E-301 (not metered). Equally consistent with the balances: Meter error: FIC-201.PV (cell liquor 32 % NaOH from P-201 -> E-301) reading high by 0.0603 m3/h

- **When:** alarm 2024-05-13 11:00:00+00:00 to 2024-05-18 02:00:00+00:00; estimated onset 2024-05-11 17:00:00+00:00.
- **Size:** +56.8 kg/h (step). The finding explains 100 % of the change in the balances.
- **Same signature in the balances:** bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h); bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h).
- FI-203 changed by -154 against the two days before the onset; its valve LV-203 (LV-203.POS) moved -0.87 and implies -137. Meter and valve agree: FI-203 reads the real flow.
- Valve check on FIC-201.PV not possible: flow does not follow valve position in the baseline (R2 0.00).
- AI-402 moved +6 standard deviations from baseline during the incident: material may be leaving through that route.
- Nothing outside the balances separates these explanations: check each instrument or route in the field.
- **Other explanations, by likelihood ratio:** unmetered loss of liquid from E-301 (20); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (20); bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) (20); bias on E-301 -> 50 % caustic to storage: NaOH (AI-203, mass fraction) (18)

### 5. Meter error: density DI-201 (cell liquor 32 % NaOH from P-201 -> E-301) reading high by 8.19 kg/m3

- **When:** alarm 2024-05-20 22:00:00+00:00 to 2024-05-26 01:00:00+00:00; estimated onset 2024-05-20 10:00:00+00:00.
- **Size:** +8.2 kg/m3 (growing). The finding explains 100 % of the change in the balances.
- **Other explanations, by likelihood ratio:** bias on cell liquor 32 % NaOH from P-201 -> E-301: density (kg/m3) (363); bias on cell liquor 32 % NaOH from P-201 -> E-301: NaOH (AI-201, mass fraction) (97); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (93); unmetered loss of liquid from E-301 (93)

## Slow drift between calibrations

Outside the incidents, the balances drift steadily over the record. The single explanation that fits best: **Meter error: density DI-201 (cell liquor 32 % NaOH from P-201 -> E-301) reading high by 7.66 kg/m3 by the end of 89 days, growing steadily** (it accounts for 94 % of the drift). Next best: Analyzer error: AI-201 (NaOH in cell liquor 32 % NaOH from P-201 -> E-301) reading low by 0.49 wt%. Slow drift like this is normal between calibrations; it is the instrument to check first at the next calibration round.

## Charts

![Balance closure](chart_closure.png)

![Detection](chart_detection.png)

![Volume versus mass](chart_volume_vs_mass.png)

## Data quality

Share of samples flagged bad: AI-201 0.22 %, AI-203 0.16 %, AI-402 0.08 %, DI-201 0.10 %, DIC-203.PV 0.06 %, FI-203 0.06 %, FI-302 0.10 %, FIC-201.PV 0.11 %, FIC-401.PV 0.05 %, FV-201.POS 0.11 %, FV-401.POS 0.08 %, LIC-201.PV 0.06 %, LIC-302.PV 0.13 %, LV-203.POS 0.10 %, LV-302.POS 0.23 %, TI-201 0.13 %, TI-202 0.06 %, TI-203 0.06 %, TI-302 0.14 %, TI-501 0.10 %.
Readings that did not change for 6 h or more (possible frozen transmitter): FI-302 (1 stretch), TI-501 (1 stretch).

## Limits

- Findings are statistical signatures in plant data, not proven causes. Confirm in the field before acting.
- Hypotheses with the same signature in the balances cannot be separated by the balances alone. The report says which evidence, if any, separated them.
- Results depend on the baseline being normal operation and on the stated meter accuracies.