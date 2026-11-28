# E-301 Caustic Soda Evaporator: Process Description

This document describes the E-301 unit, its control system and its
instrumentation, and explains how to read the historian data supplied
with it. It contains what an engineer needs to interpret the data from
first principles: equipment, physical relationships, control strategy,
how every tag and calculated value is defined, and how the instruments
and historian behave normally.

The record covers 90 days of continuous operation and includes
several abnormal events. This document describes only the plant and how
to read its data. It does not say what goes wrong, so it can be given to
someone working the data blind. The events and their root causes are
listed in `FAULT_ANSWER_KEY.md`.

## Contents

1. Service and product requirements
2. Equipment and process flow
3. Design basis
4. Process physics
5. Control strategy
6. Flow, density and composition measurement
7. Instrumentation and tag list
8. Calculated (DCS) tags
9. Instrument and historian behaviour
10. Utilities and external influences
11. Neighbouring equipment in the extract
12. Data files

## 1. Service and product requirements

E-301 is a single-effect, forced-circulation vacuum evaporator that
concentrates caustic soda (sodium hydroxide solution) from the membrane cell
room. Cell liquor arrives at about 32 wt% NaOH and leaves as the commercial
50 wt% grade. Water is boiled off under vacuum, condensed in surface
condenser E-302 on cooling water, collected in receiver D-302 and returned to
the cell room as process water.

Product specification: 49.5 to 50.5 wt% NaOH. Concentration is controlled
through product density, measured by the product Coriolis meter.

Caustic soda is not volatile, so all NaOH entering in the feed leaves in the
product, except for a trace carried into the vapour by entrainment (normally a
few ppm in the condensate). The vapour is water.

## 2. Equipment and process flow

```
 cell liquor (pump P-201)                    steam header  PI-402
   |  DI-201 density, TI-201, AI-201 NaOH       |
 [FV-201]  FIC-201 (FT-201, magnetic)        [FV-401]  FIC-401 (FT-401, vortex)
   |                                            v
   v                      +-------------------------+
 +------------------+     |  heater E-301H (shell)  | PI-401 steam chest
 |  E-301 body      |<====|  liquor in tubes        |==> steam condensate,
 |  LIC-201 (radar) |====>|  circulation pump P-301 |    AI-402 pH, to boiler house
 |  PI-202, TI-202  |     +-------------------------+
 +--------+---------+
     |    | vapour
     |    v
     |  E-302 surface condenser <== cooling water, TI-501
     |    |      \__ vacuum package (non-condensables vented)
     |    v
     |  D-302 condensate receiver, LIC-302
     |    | P-303 [LV-302]  FI-302 (FT-302, magnetic), TI-302, AI-302
     |    v
     |  process condensate to cell room
     | P-302 [LV-203]  FI-203 (FT-203, Coriolis: mass flow and density), TI-203, AI-203
     v
  50 % caustic to storage
```

- **E-301 body**: vertical cylinder, 2.0 m diameter (3.14 m2 cross-section),
  3.0 m working height above the bottom tangent line. The liquor in the body is
  well mixed by the circulation, so the product leaves at body conditions.
- **Heater and circulation loop**: liquor is pumped by P-301 up through the tubes of
  heater E-301H and back to the body. The heater tubes, the circulation piping and
  the cone below the tangent line hold a fixed 2.0 m3 of liquor that is always full
  and not seen by the level instrument. Steam condenses on the shell side.
- **Steam condensate** drains from the heater shell through a trap and returns to
  the boiler house. Its flow is not metered.
- **E-302 condenser and vacuum package**: vapour from the body is condensed on
  cooling water. The vacuum package removes non-condensables (air dissolved in
  the feed and air leaking in) and, with them, a small amount of uncondensed
  water vapour, roughly 0.4 % of the vapour. The vent is not metered.
- **D-302 condensate receiver**: vertical cylinder, 1.2 m diameter (1.13 m2),
  level measured from the bottom tangent line. Condensate is pumped out by P-303.
- **Pumps**: P-201 (feed, belongs to the cell room), P-302 (product) and P-303
  (condensate) run at fixed speed. All four control valves have linear trim.
- Each process stream has a single line. There are no bypasses around the
  flowmeters and no other routine liquid outlets from the unit. Low-point drains
  and vents are closed in normal operation.

## 3. Design basis

| Quantity | Value |
|---|---|
| Feed | 10.0 m3/h at 70 degC, 32.0 wt% NaOH, 1322 kg/m3: 13,216 kg/h (4,229 kg/h NaOH) |
| Product | 8,458 kg/h at 50.0 wt%, 1511 kg/m3 at 76 degC (5.60 m3/h) |
| Water evaporated | 4,758 kg/h |
| Vapour lost through the vacuum vent | about 19 kg/h |
| Process condensate | 4,739 kg/h at 40 degC, 991 kg/m3 (4.78 m3/h) |
| Body pressure / boiling temperature | 7.8 kPa abs / 76.0 degC (boiling point elevation 35 K) |
| Heater duty | 3,175 kW |
| Steam | 5,233 kg/h, chest 3.00 bar abs, header 6.0 bar abs |
| Heater UA as commissioned | 55 kW/K |
| Steam economy | 0.91 kg condensate per kg steam |
| Body level / liquor holdup | 1.5 m / 10.1 t (6.71 m3) |
| Liquor residence time | 72 min on product |
| D-302 level / residence | 0.8 m / 11 min |
| FV-201 / LV-203 / FV-401 / LV-302 at design | 50 / 50 / 50 / 50 % |

Measured by volume, 10.00 m3/h enters and 5.60 + 4.78 = 10.38 m3/h leaves,
a difference of -0.38 m3/h (-3.8 % of feed), with every flow correct. Volumes
are not conserved: the liquor densities differ and the streams are at different
temperatures. Mass is conserved.

## 4. Process physics

Symbols: m mass flow (kg/s), q volumetric flow (m3/s), w NaOH mass fraction,
M liquor mass in E-301 (body plus heater and circulation loop), x valve travel
(0-1).

### 4.1 Physical properties

```
liquor density      rho(w, T) = (1000 + 1100 w) (1 - 0.00045 (T - 20))     kg/m3, T in degC
                    (w = 0 gives water)
boiling point rise  BPE(w)    = 20 w + 100 w^2                             K
water vapour        Antoine equation; latent heat 2501 - 2.37 T            kJ/kg
liquor heat cap.    3.35 kJ/kg.K
```

The density relation agrees with published caustic soda tables to about 1 %
over 20 to 55 wt% and 20 to 100 degC. At design it gives 1322 kg/m3 for the feed and
1511 kg/m3 for the product.

### 4.2 Material balances

```
total:   dM/dt     = m_feed - m_vapour - m_product
NaOH:    d(M w)/dt = m_feed w_feed - m_product w
D-302:   A_D dh_D/dt = m_condensate / rho_water - q_condensate_out
vapour:  m_condensate = m_vapour - m_vent
```

The liquor inventory is

```
M = rho(w, T_body) x (2.0 m3 + 3.142 m2 x level)
```

so 1 cm of body level is about 47 kg of liquor at design, and 1 cm of
D-302 level about 11 kg of condensate.

### 4.3 Vacuum and boiling temperature

```
T_condensing = T_cw,supply + 10 K x (vapour / design vapour) + 6 K
P_body       = water vapour pressure at T_condensing
T_body       = T_condensing + BPE(w)
```

A stronger liquor boils hotter at the same pressure, so at constant vacuum the
body temperature follows concentration.

### 4.4 Heater and energy

```
Q = m_steam x latent heat at T_steam = UA (T_steam - T_body)
m_vapour x latent heat at T_body = Q - m_feed cp (T_body - T_feed) - heat loss
```

`T_steam` is the saturation temperature at the steam chest pressure `PI-401`.
With steam flow controlled, the chest pressure settles wherever the heater can
condense that flow; at design UA is 55 kW/K and heat loss about
34 kW.

### 4.5 Valves

```
q_feed      = 10.00 m3/h x x_FV201 x sqrt(dP_P201)        (dP about 4 bar)
q_product   = 5.60 m3/h x x_LV203 x sqrt(dP_P302)        (dP about 4 bar)
q_condensate= 4.79 m3/h x x_LV302 x sqrt(dP_P303)        (dP about 4 bar)
m_steam     = 6,040 kg/h x x_FV401 x sqrt(P_header - P_chest)   (bar)
```

The pumped-line pressure differences vary only slowly, so on these lines a
steady valve position means a steady volumetric flow.

## 5. Control strategy

Five PI controllers. Mode codes on every `.MODE` tag: **0 = MAN, 1 = AUTO,
2 = CAS** (remote setpoint).

| Loop | Normal mode | Measured variable | Manipulated | Action | Gain (Kc) | Integral (Ti) |
|---|---|---|---|---|---|---|
| FIC-201 | AUTO (1) | FIC-201.PV, m3/h | FV-201 | reverse | 1.6 % output per m3/h | 30 s |
| DIC-203 | AUTO (1) | DIC-203.PV, kg/m3 | FIC-401.SP | reverse | 0.12 % output per kg/m3 | 40 min |
| FIC-401 | CAS (2) | FIC-401.PV, kg/h | FV-401 | reverse | 0.0030 % output per kg/h | 20 s |
| LIC-201 | AUTO (1) | LIC-201.PV, m | LV-203 | direct | 100 % output per m | 15 min |
| LIC-302 | AUTO (1) | LIC-302.PV, m | LV-302 | direct | 60 % output per m | 20 min |

No derivative action. Controllers execute every 10 s scan.

### 5.1 Concentration: DIC-203 cascaded onto steam flow FIC-401

DIC-203 holds product density by setting the steam flow:

```
FIC-401.SP [kg/h] = 1,500 + (DIC-203.OP [%] / 100) x 8,000
```

More steam boils off more water and raises concentration. The loop is slow
because the liquor holdup sits inside it. While it is in AUTO, product density
holds, and a change in feed strength, feed rate or heat transfer shows in the
steam flow, the steam valve and the chest pressure.

### 5.2 Inventories: LIC-201 and LIC-302

Body level is held by the product valve, so any change in how much liquor
arrives, or leaves by any other route, is made up by the product draw. The
receiver level is held by the condensate valve with averaging tuning. Both
vessels have pumped outlets, so neither level regulates itself.

### 5.3 Control valves

All four valves have smart positioners. `.OP` is the demand and `.POS` the
stem position read back. A healthy positioner follows its demand within a few
seconds, so position and demand normally agree to the readback resolution.

## 6. Flow, density and composition measurement

Stated accuracy of the instruments that close the balances, from their data
sheets (as installed, at normal flow):

| Tag | Instrument | Measures | Basis | Stated accuracy |
|---|---|---|---|---|
| FIC-201.PV | FT-201 magnetic flowmeter | feed flow | volume, line temperature | +/-0.5 % of reading |
| DI-201 | vibrating-tube densitometer | feed density | line temperature | +/-1.0 kg/m3 |
| AI-201 | on-line analyzer | feed NaOH | wt % | +/-0.3 wt% |
| FI-203 | FT-203 Coriolis meter | product flow | mass | +/-0.15 % of reading |
| DIC-203.PV | FT-203 Coriolis meter | product density | line temperature | +/-0.5 kg/m3 |
| AI-203 | on-line analyzer | product NaOH | wt % | +/-0.3 wt% |
| FI-302 | FT-302 magnetic flowmeter | process condensate | volume, line temperature | +/-0.5 % of reading |
| FIC-401.PV | FT-401 vortex meter | steam | mass (pressure compensated) | +/-1.5 % of reading |
| LIC-201.PV | radar | body level | m above tangent line | +/-5 mm |
| LIC-302.PV | DP transmitter | receiver level | m above tangent line | +/-10 mm |

The steam meter and the steam condensate are utility streams. They exchange
heat with the process but no material in normal operation.

## 7. Instrumentation and tag list

Every E-301 tag in the historian. Ranges are the transmitter calibrated
ranges; readings are clamped to them. The *transport delay* is the pure
time delay between the vessel and the measurement point.

| Tag | Description | Units | Range | Instrument class | Transport delay | Notes |
|---|---|---|---|---|---|---|
| `FIC-201.PV` | Feed flow to E-301 (magnetic flowmeter) | m3/h | 0 - 20 | flow | - | Feed flow, magnetic flowmeter FT-201 on the feed line downstream of FV-201. Volumetric, at line temperature. |
| `FIC-201.SP` | Feed flow setpoint | m3/h | 0 - 20 | status | - | Operator-entered feed rate: this sets the throughput. |
| `FIC-201.OP` | Feed valve demand | % | 0 - 100 | valve | - | Demand to the FV-201 positioner. |
| `FIC-201.MODE` | Feed flow to E-301 (magnetic flowmeter) controller mode | - | 0 - 2 | status | - | Controller mode (0 MAN, 1 AUTO, 2 CAS). Normal: 1. |
| `DIC-203.PV` | Product density (Coriolis FT-203) | kg/m3 | 1300 - 1700 | density | - | Product density from the density output of Coriolis meter FT-203, at line temperature. Controlled variable of DIC-203. |
| `DIC-203.SP` | Product density setpoint | kg/m3 | 1300 - 1700 | status | - | Operator-entered product density target; sets product concentration. |
| `DIC-203.OP` | Product density controller output | % | 0 - 100 | valve | - | Master output, 0-100 %. Written to FIC-401 as its setpoint (see 5.1). |
| `DIC-203.MODE` | Product density (Coriolis FT-203) controller mode | - | 0 - 2 | status | - | Controller mode. Normal: 1. |
| `FIC-401.PV` | Steam flow to heater (vortex meter) | kg/h | 0 - 10000 | flow | - | Steam flow to the heater, vortex meter FT-401 (mass flow, compensated for header pressure). |
| `FIC-401.SP` | Steam flow setpoint | kg/h | 0 - 10000 | status | - | Remote setpoint from DIC-203 when in cascade. |
| `FIC-401.OP` | Steam valve demand | % | 0 - 100 | valve | - | Demand to the FV-401 positioner. |
| `FIC-401.MODE` | Steam flow to heater (vortex meter) controller mode | - | 0 - 2 | status | - | Controller mode. Normal: 2 (CAS). |
| `LIC-201.PV` | Evaporator body level (radar) | m | 0 - 3 | level | - | Evaporator body level, radar LT-201, measured from the body bottom tangent line. |
| `LIC-201.SP` | Body level setpoint | m | 0 - 3 | status | - | Operator-entered body level setpoint. |
| `LIC-201.OP` | Product valve demand | % | 0 - 100 | valve | - | Demand to the LV-203 positioner (product valve). |
| `LIC-201.MODE` | Evaporator body level (radar) controller mode | - | 0 - 2 | status | - | Controller mode. Normal: 1. |
| `LIC-302.PV` | Condensate receiver D-302 level | m | 0 - 1.6 | level | - | Condensate receiver D-302 level, from the bottom tangent line. |
| `LIC-302.SP` | Receiver level setpoint | m | 0 - 1.6 | status | - | Operator-entered receiver level setpoint. |
| `LIC-302.OP` | Condensate valve demand | % | 0 - 100 | valve | - | Demand to the LV-302 positioner. |
| `LIC-302.MODE` | Condensate receiver D-302 level controller mode | - | 0 - 2 | status | - | Controller mode. Normal: 1. |
| `FV-201.POS` | Feed valve position feedback | % | 0 - 100 | valve | - | Stem position feedback from the FV-201 positioner. |
| `LV-203.POS` | Product valve position feedback | % | 0 - 100 | valve | - | Stem position feedback from the LV-203 positioner. |
| `FV-401.POS` | Steam valve position feedback | % | 0 - 100 | valve | - | Stem position feedback from the FV-401 positioner. |
| `LV-302.POS` | Condensate valve position feedback | % | 0 - 100 | valve | - | Stem position feedback from the LV-302 positioner. |
| `DI-201` | Feed density (inline densitometer) | kg/m3 | 1200 - 1500 | density | - | Feed density, vibrating-tube densitometer on the feed line, at line temperature. Indication only. |
| `TI-201` | Feed temperature | degC | 0 - 120 | temperature | - | Feed temperature, beside DI-201. |
| `AI-201` | Feed NaOH concentration analyzer | wt% | 20 - 45 | analyzer | 5 min | On-line analyzer: NaOH in the feed, wt %. Sample point beside DI-201. |
| `PI-202` | Evaporator body pressure | kPa abs | 0 - 20 | pressure | - | Evaporator body vapour space pressure, kPa absolute. |
| `TI-202` | Evaporator body liquor temperature | degC | 0 - 150 | temperature | - | Boiling liquor temperature in the body. |
| `FI-203` | Product mass flow (Coriolis FT-203) | kg/h | 0 - 20000 | flow | 0 min | Product mass flow from Coriolis meter FT-203 on the product line, downstream of P-302 and LV-203. |
| `TI-203` | Product line temperature at FT-203 | degC | 0 - 150 | temperature | 0 min | Product temperature at FT-203. |
| `AI-203` | Product NaOH concentration analyzer | wt% | 30 - 70 | analyzer | 6 min | On-line analyzer: NaOH in the product, wt %. Sample point downstream of FT-203. |
| `PI-401` | Heater steam chest pressure | bar abs | 0 - 6 | pressure | - | Heater shell (steam chest) pressure, bar absolute. |
| `PI-402` | Steam header pressure | bar abs | 0 - 12 | pressure | - | Site steam header pressure at the unit battery limit, bar absolute. |
| `AI-402` | Heater steam condensate pH | pH | 0 - 14 | electrochemical | 2 min | pH of the heater's steam condensate on its way back to the boiler house. |
| `FI-302` | Process condensate flow (magnetic flowmeter) | m3/h | 0 - 10 | flow | - | Process condensate flow, magnetic flowmeter FT-302 downstream of P-303 and LV-302. Volumetric. |
| `TI-302` | Process condensate temperature | degC | 0 - 100 | temperature | - | Process condensate temperature at FT-302. |
| `AI-302` | Process condensate conductivity | uS/cm | 0 - 100 | electrochemical | 1 min | Conductivity of the process condensate returned to the cell room. |
| `TI-501` | Cooling water supply temperature to E-302 | degC | 0 - 50 | temperature | - | Cooling water supply temperature to condenser E-302. |
| `TI-901` | Ambient temperature | degC | -30 - 50 | temperature | - | Ambient air temperature at the unit. |

Valve positions and controller outputs are in percent of travel or
output. Mode tags are integers. Setpoint tags are written by the DCS.

## 8. Calculated (DCS) tags

The DCS computes these every scan from the *measured* values of the tags
above. It has no other knowledge of the process, so a calculated tag
inherits any error in its inputs. They are historised and compressed
like any other tag.

| Tag | Units | Definition |
|---|---|---|
| `CALC-VBAL` | m3/h | Volumetric liquid balance: `FIC-201.PV - FI-203 / DIC-203.PV - FI-302` |
| `CALC-ECON` | kg/kg | Steam economy: `FI-302 x 1000 (1 - 0.00045 (TI-302 - 20)) / FIC-401.PV` |

Interpretation notes:

- `CALC-VBAL` is the liquid balance the DCS has always carried, by volume. It
  sits near -0.38 m3/h on a healthy unit for the reasons in section 3. It is
  not a mass balance.
- `CALC-ECON` uses water density at the condensate temperature.
- The DCS has no mass-basis or NaOH balance.

## 9. Instrument and historian behaviour

### 9.1 Measurement characteristics by instrument class

Every transmitter adds the lag and noise of its class. The noise wanders
smoothly over the correlation time shown, as real transmitter noise does,
and readings are rounded to the transmitter's digital resolution. Figures
are fractions of the tag's span.

| Class | Sensor lag | Noise (1 sigma) | Noise correlation time | Resolution | Typical calibration drift | Update | Historian deadband |
|---|---|---|---|---|---|---|---|
| analyzer | 90 s | 0.50 % | 600 s | 0.195 % | 0.0400 %/day | 5 min | 0.60 % |
| calculated | - | inherited | inherited | - | inherited | every scan | 0.40 % |
| density | 5 s | 0.08 % | 60 s | 0.006 % | 0.0030 %/day | every scan | 0.08 % |
| electrochemical | 30 s | 0.30 % | 300 s | 0.049 % | 0.0200 %/day | every scan | 0.50 % |
| flow | 2 s | 0.60 % | 25 s | 0.024 % | 0.0040 %/day | every scan | 0.40 % |
| level | 8 s | 0.22 % | 90 s | 0.024 % | 0.0120 %/day | every scan | 0.30 % |
| pressure | 1.5 s | 0.40 % | 18 s | 0.024 % | 0.0030 %/day | every scan | 0.40 % |
| status (SP, MODE) | - | - | - | - | - | on change | on change |
| temperature | 45 s | 0.12 % | 240 s | 0.024 % | 0.0020 %/day | every scan | 0.15 % |
| valve | 3 s | 0.06 % | 30 s | 0.098 % | - | every scan | 0.20 % |

- **Flow** readings are noisy and fast: the meters see real turbulence.
- **Temperature** readings are smooth and slow because the thermowell
  filters the process. `temperature_slow` is the heavy bulk-vessel
  thermowell.
- **Level** readings wander slowly, and each level transmitter's
  calibration drifts slowly and independently.
- **Analyzers** `AI-201` and `AI-203` update once every 5 minutes and hold
  between updates. Their sample systems add 5 and 6 minutes of delay.
- **Density** tags (`DI-201`, `DIC-203.PV`) are continuous and finely resolved.
- **Electrochemical** tags (`AI-302` conductivity, `AI-402` pH) are continuous
  probes with a slower response than a transmitter.
- **Valve positions and controller outputs** are clean, with a
  resolution of about 0.1 % of travel.
- Each transmitter has a small, slowly varying calibration offset of its
  own. Two instruments measuring the same thing therefore agree closely
  but not exactly, and the small gap between them can wander by a few
  tenths of a percent of span over months.

### 9.2 Data quality

- The `quality` field is **0 = good, 1 = uncertain, 2 = bad**.
- Each tag is served by one of several DCS I/O nodes (column `dcs_node` in
  `tags.csv`). Communication outages of a few minutes up to about
  1.5 hours occur occasionally; every tag on the affected node is marked
  bad for the same interval. In the long-format file the value recorded
  against a bad sample is not meaningful. In the regular grid bad samples
  are `NaN`.
- Isolated single-sample spikes occur occasionally on transmitters.
- A transmitter can occasionally stop updating and repeat its last
  reading for minutes to hours while still reporting good quality. A
  stuck reading stores no new values in the compressed record, so on a
  tag that normally moves it shows as a gap in `historian_10s.parquet` and as a
  straight line in the 60 s grid, which interpolates between stored points.
- These data-quality artifacts are a normal property of historian data
  and are not, in themselves, process events.

### 9.3 Historian compression

Analog tags are stored with swinging-door compression, each with its own
deadband (column `compression_deadband_pct` in `tags.csv`, percent of
span). A value is stored only when the signal departs from the line
through the last stored points by more than the deadband. As a result
**every tag has its own irregular timestamps** and there is no shared time
axis. Status tags (modes, operator setpoints) are stored only when they
change. The cascade setpoint `FIC-401.SP`, which changes every scan, is
compressed as an analog tag.

## 10. Utilities and external influences

**Cooling water.** From the site cooling tower at about 25 degC. A cooling tower
cools to near the wet-bulb temperature, so the supply follows the weather:
roughly 0.55 degC per degC of ambient departure from its mean, plus about
+/-0.3 degC of its own. Through the condenser this moves the vacuum, the body
temperature and the density of the liquor at a given concentration.

**Steam.** Site header at about 6.0 bar abs, with a daily demand cycle of
about +/-0.08 bar and slower variation of about +/-0.06 bar.

**Feed.** Cell liquor strength varies by about +/-0.2 wt% over hours with cell
room operation. Feed temperature is about 70 degC and follows ambient a little.

**Ambient temperature** (`TI-901`). Follows the season, a daily cycle of about
+/-6 degC peaking mid-afternoon, and multi-day weather swings.

Because the weather reaches the cooling water, the vacuum and the feed, many
tags share a daily cycle with no causal link between them.

## 11. Neighbouring equipment in the extract

The historian extract also contains tags from other equipment on the same
historian (60 tags in total, identified by the `unit` column of `tags.csv`):

- `CW-*`: Cooling water skid (CW-SKID), 5 control loops
- `N2-*`: Nitrogen header (N2-HDR), 4 control loops
- `SD-*`: Surge drum (SD-101), 4 control loops
- `AIR-*`: Instrument air (IA-SKID), 3 control loops

These units are not connected to E-301 by any process stream or
utility other than sharing the same weather. Deciding which tags bear on a
given question is part of the analysis.

## 12. Data files

| File | Content |
|---|---|
| `historian_10s.parquet` | The full record at the 10 s DCS scan, stored the way a plant historian stores it: one row per stored value, with columns `tag`, `timestamp` (UTC), `value` and `quality`. Each tag keeps a value only when it changes by more than its deadband, so every tag has its own timestamps. |
| `historian_60s.parquet` | The same data on a regular 1-minute grid: a `timestamp` column and one column per tag, filled in by straight-line interpolation between the stored values. Bad-quality samples are blank (`NaN`). Easiest file to open in Excel-style tools or pandas. |
| `tags.csv` | Tag dictionary: description, units, range, instrument class, role (PV/SP/OP/MODE/IND/CALC), loop, DCS node, transport delay, compression deadband, sensor lag, update period, owning unit. |
| `PROCESS_DESCRIPTION.md` | This document. |
| `FAULT_ANSWER_KEY.md` | The abnormal events in the record, their timing and their root causes. |

- The record starts at 2024-03-01 00:00 plant local time (America/Chicago) and runs for 90 days.
- **All timestamps are UTC.** Plant local time is US Central
  (America/Chicago); the period includes the spring daylight-saving change. Daily
  cycles in ambient, the cooling water and the steam header follow local time.
- The DCS scans every 10 s.
- The first 14 days of the record are normal, steady operation and can be
  used as a reference for normal behaviour.
