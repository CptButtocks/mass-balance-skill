# Mass balance: E-301 Caustic Soda Evaporator

Data: `historian_10s.parquet` (long format), 2024-03-01 06:00:00+00:00 to 2024-05-30 06:00:00+00:00, 20 tags used, resampled to 1min. Baseline (normal operation): 2024-03-01 06:00:00+00:00 to 2024-03-15 06:00:00+00:00.

## Balance envelopes

- **overall**: D-302, E-301, E-301H, E-302. In: S10. Out: S03, S06, S09. Inventories: E-301, D-302.

## How well the balances close in normal operation

| Balance | Mean gap | Day-to-day spread | Expected from meter accuracy (1 sigma) | Gap, % of in | Within accuracy? |
|---|---|---|---|---|---|
| overall: total mass | -16.2 kg/h | 44.3 | 43.3 | -0.12 % | yes |
| overall: NaOH | -6.2 kg/h | 36.8 | 27.5 | -0.14 % | yes |
| S10: measured density vs relation | -0.9 kg/m3 | 1.1 | 6.7 | - | yes |

**Volume versus mass.** 
On envelope overall (metered streams only; S06 left out), the raw volumes miss by -3.52 % while the same streams on a mass basis miss by +0.22 %. Volumes are not conserved when densities and temperatures differ between streams; only the mass basis is meaningful.

## Reconciled values (baseline average)

| Variable | Measured | Reconciled | Uncertainty (1 sigma) | Mean normalised adjustment |
|---|---|---|---|---|
| E-301 -> 50 % caustic to storage: FI-203 (kg/h) | 8,550 | 8,550 | 6.41 | +0.39 |
| E-301 -> 50 % caustic to storage: NaOH (AI-203, mass fraction) | 0.4981 | 0.498 | 0.0015 | +0.13 |
| E-302 -> to vacuum package (non-condensables): estimated, unmetered (kg/h) | 19 | 17.3 | 15 | +0.31 |
| D-302 -> process condensate to cell room: FI-302 (m3/h) | 4.709 | 4.708 | 0.0118 | +0.31 |
| D-302 -> process condensate to cell room: density (kg/m3) | 992.9 | 992.9 | 0.5 | +0.31 |
| cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) | 9.999 | 10.01 | 0.025 | -0.39 |
| cell liquor 32 % NaOH from P-201 -> E-301: density (kg/m3) | 1,323 | 1,323 | 0.5 | -0.41 |
| cell liquor 32 % NaOH from P-201 -> E-301: density relation error (kg/m3) | 0 | -0.9346 | 6.5 | +0.15 |
| cell liquor 32 % NaOH from P-201 -> E-301: NaOH (AI-201, mass fraction) | 0.3215 | 0.3216 | 0.0015 | -0.09 |
| E-301: accumulation (kg/h) | 0.1539 | -1.999 | 16.9 | +0.31 |
| E-301: NaOH accumulation (kg/h) | 0.2739 | -0.1038 | 8.55 | +0.13 |
| D-302: accumulation (kg/h) | -0.03293 | -0.5083 | 7.92 | +0.31 |
| D-302: NaOH accumulation (kg/h) | 0 | -5.17e-15 | 1e-06 | +0.13 |

Global test in the baseline: mean statistic 2.7 on 3 degrees of freedom; 8 % of hourly windows fail at the 5 % level. A mean adjustment above about 2 in the table marks a meter that disagrees with the others even in normal operation: a standing bias worth a calibration check.

## Incidents: when the balances changed, and the most likely explanation

### 1. Meter error: FI-203 (E-301 -> 50 % caustic to storage) reading low by 204 kg/h

- **When:** alarm 2024-03-24 06:00:00+00:00 to 2024-03-31 00:00:00+00:00; estimated onset 2024-03-23 17:00:00+00:00.
- **Size:** -203.8 kg/h (step). The finding explains 100 % of the change in the balances.
- **Same signature in the balances:** unmetered loss of liquid from E-301.
- FI-203 changed by -347 against the two days before the onset; its valve LV-203 (LV-203.POS) moved -1.03 and implies -164. Meter and valve disagree: the reading is not following the flow the valve passes.
- **Other explanations, by likelihood ratio:** bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (352); unmetered loss of liquid from E-301 (352); bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) (303); bias on D-302 -> process condensate to cell room: FI-302 (m3/h) (114)

### 2. Real loss of about 130 kg/h of liquid from E-301 (not metered)

- **When:** alarm 2024-04-10 11:00:00+00:00 to 2024-04-16 20:00:00+00:00; estimated onset 2024-04-09 21:00:00+00:00.
- **Size:** +130.3 kg/h (growing). The finding explains 100 % of the change in the balances.
- **Same signature in the balances:** bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h).
- FI-203 changed by -52.7 against the two days before the onset; its valve LV-203 (LV-203.POS) moved -0.30 and implies -48.6. Meter and valve agree: FI-203 reads the real flow.
- No utility-side measurement moved: the loss is to a route with no instrument (drain, vent, seal, spill).
- **Other explanations, by likelihood ratio:** unmetered loss of liquid from E-301 (141); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (141); bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) (127); bias on D-302 -> process condensate to cell room: FI-302 (m3/h) (54)

### 3. Meter error: density DI-201 (cell liquor 32 % NaOH from P-201 -> E-301) reading high by 3.5 kg/m3

- **When:** alarm 2024-04-28 12:00:00+00:00 to 2024-05-02 09:00:00+00:00; estimated onset 2024-04-26 23:00:00+00:00.
- **Size:** +3.5 kg/m3 (growing). The finding explains 100 % of the change in the balances.
- **Other explanations, by likelihood ratio:** bias on cell liquor 32 % NaOH from P-201 -> E-301: density (kg/m3) (54); bias on cell liquor 32 % NaOH from P-201 -> E-301: NaOH (AI-201, mass fraction) (12); bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (10); unmetered loss of liquid from E-301 (10)

### 4. Analyzer error: AI-203 (NaOH in E-301 -> 50 % caustic to storage) reading high by 0.30 wt%

- **When:** alarm 2024-05-16 01:00:00+00:00 to 2024-05-18 19:00:00+00:00; estimated onset 2024-05-14 08:00:00+00:00.
- **Size:** +0.30 wt% (step). The finding explains 100 % of the change in the balances.
- **Other explanations, by likelihood ratio:** bias on E-301 -> 50 % caustic to storage: NaOH (AI-203, mass fraction) (28); bias on cell liquor 32 % NaOH from P-201 -> E-301: NaOH (AI-201, mass fraction) (14); unmetered loss of liquid from D-302 (7); unmetered loss of component-free material (e.g. vapour or water) from overall (7)

### 5. Real loss of about 193 kg/h of liquid from E-301 (not metered)

- **When:** alarm 2024-05-20 14:00:00+00:00 to 2024-05-26 20:00:00+00:00; estimated onset 2024-05-20 02:00:00+00:00.
- **Size:** +193.5 kg/h (step). The finding explains 100 % of the change in the balances.
- **Same signature in the balances:** unmetered loss of liquid from E-301.
- FI-203 changed by -179 against the two days before the onset; its valve LV-203 (LV-203.POS) moved -1.09 and implies -174. Meter and valve agree: FI-203 reads the real flow.
- AI-402 moved +37 standard deviations from baseline during the incident: material may be leaving through that route.
- The balance alone could not separate bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) from unmetered loss of liquid from E-301; the evidence above decided it.
- **Other explanations, by likelihood ratio:** bias on E-301 -> 50 % caustic to storage: FI-203 (kg/h) (317); unmetered loss of liquid from E-301 (317); bias on cell liquor 32 % NaOH from P-201 -> E-301: FIC-201.PV (m3/h) (282); bias on D-302 -> process condensate to cell room: FI-302 (m3/h) (116)

## Slow drift between calibrations

Outside the incidents, the balances drift steadily over the record. The single explanation that fits best: **Meter error: density DI-201 (cell liquor 32 % NaOH from P-201 -> E-301) reading low by 12.4 kg/m3 by the end of 89 days, growing steadily** (it accounts for 89 % of the drift). Next best: Real loss of about 186 kg/h of liquid from E-301 (not metered). Slow drift like this is normal between calibrations; it is the instrument to check first at the next calibration round.

## Charts

![Balance closure](chart_closure.png)

![Detection](chart_detection.png)

![Volume versus mass](chart_volume_vs_mass.png)

## Data quality

Share of samples flagged bad: AI-201 0.27 %, AI-203 0.50 %, AI-402 0.38 %, DI-201 0.10 %, DIC-203.PV 0.19 %, FI-203 0.18 %, FI-302 0.14 %, FIC-201.PV 0.09 %, FIC-401.PV 0.18 %, FV-201.POS 0.20 %, FV-401.POS 0.20 %, LIC-201.PV 0.21 %, LIC-302.PV 0.20 %, LV-203.POS 0.40 %, LV-302.POS 0.46 %, TI-201 0.12 %, TI-202 0.27 %, TI-203 0.25 %, TI-302 0.22 %, TI-501 0.16 %.
Readings that did not change for 6 h or more (possible frozen transmitter): AI-203 (1 stretch), TI-201 (2 stretches).

## Limits

- Findings are statistical signatures in plant data, not proven causes. Confirm in the field before acting.
- Hypotheses with the same signature in the balances cannot be separated by the balances alone. The report says which evidence, if any, separated them.
- Results depend on the baseline being normal operation and on the stated meter accuracies.