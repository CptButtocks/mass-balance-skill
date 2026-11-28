# Meter uncertainty

Use the instrument data sheet or the plant's calibration records when they exist. They beat any default. Otherwise use these typical installed accuracies, read as 95 % confidence, and tell the user they are defaults.

## Flow

| Meter | Typical installed accuracy (% of reading) | Notes |
|---|---|---|
| Coriolis, mass flow | 0.1 – 0.2 | Zero stability matters at low flow; a zero shift appears as a fixed kg/h offset, not a % |
| Weigh feeder / load cells | 0.25 – 0.5 | |
| Positive displacement | 0.2 – 0.5 | Volumetric; needs density |
| Turbine | 0.25 – 0.5 | Volumetric; viscosity sensitive |
| Magnetic | 0.25 – 0.5 | Volumetric; conductive liquids only; electrode coating reads low |
| Ultrasonic, transit time | 0.5 – 1.0 | Volumetric |
| Vortex | 0.75 – 1.5 | Volumetric on liquids; on steam usually pressure-compensated to mass |
| Venturi | 1.0 | Volumetric or mass via density |
| Orifice / DP | 1.0 – 2.0 of reading near design; worse at low flow (square root) | Wear rounds the edge and reads low |
| Thermal mass (gas) | 1.0 – 2.0 | |
| Variable area | 2 – 5 of full scale | Avoid for balances |
| Unknown | 2.0 | Say so in the report |

## Density

| Source | Typical uncertainty |
|---|---|
| Vibrating-tube densitometer | 0.5 – 1 kg/m3 |
| Coriolis density output | 0.5 – 2 kg/m3 |
| Published relation in concentration and temperature | 0.5 – 1 % of density, plus the error from the concentration and temperature it uses |
| Fixed value | depends on how much the fluid varies: estimate from its range |

## Composition

| Source | Typical uncertainty |
|---|---|
| On-line analyzer (titrator, NIR, GC) | 1 – 2 % of reading, worse near the bottom of range |
| Refractometer (Brix) | 0.1 – 0.2 Brix |
| Conductivity as concentration | 1 – 3 % of reading, temperature compensated |
| Lab sample | 0.5 – 1 % relative; only at sample times |

## Level and inventory

| Source | Typical uncertainty |
|---|---|
| Radar | 3 – 5 mm |
| Guided wave radar | 2 – 5 mm |
| DP transmitter | 0.1 – 0.25 % of span, plus the error in the density used to convert pressure to level |
| Geometry | diameter tolerance, and the volume of heads, nozzles and internals |

For accumulation, what matters is the repeatability of a change over an hour, not the absolute accuracy, so level is rarely the limiting term. The exception is a large vessel with a fast-changing level.

## Reading the result

- Expected scatter in a balance comes from combining these. The report shows it as "expected from meter accuracy (1 sigma)".
- A balance that misses by more than about twice that, steadily, in normal operation has a standing problem: a meter out of calibration, an unmetered stream, or a wrong density.
- A balance that closes much better than the stated accuracy allows is normal. Stated accuracy covers the whole population of installed meters, and one meter's error is mostly a fixed bias. That is why detection works on changes against the plant's own normal, not against zero.
