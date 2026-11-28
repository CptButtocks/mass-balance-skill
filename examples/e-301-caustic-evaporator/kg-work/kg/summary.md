# E-301 Caustic Soda Evaporator: process knowledge graph summary

Built from `E-301_PFD.pdf` (1 sheets) by pid-to-kg 0.1.0 on 2026-11-27. The graph has 79 nodes and 118 edges; this summary covers equipment-level flow, instruments and control loops. Query `graph.duckdb` or `graph.json` for pipe-segment and valve detail.

| Equipment | Instruments | Valves & fittings | Pipe segments | Control loops | Off-page links |
|---|---|---|---|---|---|
| 7 | 26 | 5 | 24 | 7 | 0 |

## Sheets

| Page | Drawing | Title | Type |
|---|---|---|---|
| 1 |  | E-301 CAUSTIC SODA EVAPORATOR | pfd |

## Process flow (equipment to equipment)

Each line reads *upstream → downstream*, with the pipe lines and in-line items between them. Pipes, valves and instruments are collapsed; use `kg_query.py path` for the full route.

- **cell liquor 32 % NaOH from P-201** → **E-301** (EVAPORATOR BODY): through FV-201, FT-201
- **E-301** (EVAPORATOR BODY) → **P-302**
- **E-301** (EVAPORATOR BODY) → **P-301**
- **E-301** (EVAPORATOR BODY) → **E-302** (SURFACE CONDENSER)
- **P-302** → **50 % caustic to storage**: through LV-203, FT-203
- **P-301** → **E-301H** (HEATER)
- **E-302** (SURFACE CONDENSER) → **D-302** (RECEIVER)
- **E-302** (SURFACE CONDENSER) → **CW return**
- **E-302** (SURFACE CONDENSER) → **to vacuum package (non-condensables)**
- **E-301H** (HEATER) → **steam condensate to boiler house**: through steam trap
- **E-301H** (HEATER) → **E-301** (EVAPORATOR BODY)
- **D-302** (RECEIVER) → **P-303**
- **P-303** → **process condensate to cell room**: through LV-302, FT-302
- **CW supply** → **E-302** (SURFACE CONDENSER)
- **steam header** → **E-301H** (HEATER): through FT-401, FV-401

## Equipment

| Tag | Kind | Description | Fed by | Feeds | Status | Sheets |
|---|---|---|---|---|---|---|
| D-302 | vessel | RECEIVER | E-302 | P-303 |  | Page 1 |
| E-301 | vessel | EVAPORATOR BODY | E-301H, cell liquor 32 % NaOH from P-201 | E-302, P-301, P-302 |  | Page 1 |
| E-301H | heater | HEATER | P-301, steam header | E-301, steam condensate to boiler house |  | Page 1 |
| E-302 | heat_exchanger | SURFACE CONDENSER | CW supply, E-301 | CW return, D-302, to vacuum package (non-condensables) |  | Page 1 |
| P-301 | centrifugal_pump |  | E-301 | E-301H |  | Page 1 |
| P-302 | centrifugal_pump |  | E-301 | 50 % caustic to storage |  | Page 1 |
| P-303 | centrifugal_pump |  | D-302 | process condensate to cell room |  | Page 1 |

## Instruments

Location is where the instrument senses the process. Pipe locations read `line (upstream item -> downstream item)`.

| Tag | Variable | Function | Mounted | Senses | Loop |
|---|---|---|---|---|---|
| AI-201 | analysis | indicator | dcs | line (cell liquor 32 % NaOH from P-201 -> FV-201) |  |
| AI-203 | analysis | indicator | dcs | line (FT-203 -> 50 % caustic to storage) |  |
| AI-302 | analysis | indicator | dcs | line (FT-302 -> process condensate to cell room) |  |
| AI-402 | analysis | indicator | dcs | line (steam trap -> steam condensate to boiler house) |  |
| DI-201 | density | indicator | dcs | line (cell liquor 32 % NaOH from P-201 -> FV-201) |  |
| DIC-203 | density | controller | dcs |  | D-203 |
| FI-203 | flow | indicator | dcs |  | F-203 |
| FI-302 | flow | indicator | dcs |  | F-302 |
| FIC-201 | flow | controller | dcs |  | F-201 |
| FIC-401 | flow | controller | dcs |  | F-401 |
| FT-201 | flow | transmitter | field | in-line on line (FV-201 -> E-301) | F-201 |
| FT-203 | flow | transmitter | field | in-line on line (LV-203 -> 50 % caustic to storage) | D-203, F-203 |
| FT-302 | flow | transmitter | field | in-line on line (LV-302 -> process condensate to cell room) | F-302 |
| FT-401 | flow | transmitter | field | in-line on line (steam header -> FV-401) | F-401 |
| LIC-201 | level | controller | dcs |  | L-201 |
| LIC-302 | level | controller | dcs |  | L-302 |
| LT-201 | level | transmitter | field | E-301 | L-201 |
| LT-302 | level | transmitter | field | D-302 | L-302 |
| PI-202 | pressure | indicator | dcs | E-301 |  |
| PI-401 | pressure | indicator | dcs | E-301H |  |
| PI-402 | pressure | indicator | dcs | line (steam header -> FT-401) |  |
| TI-201 | temperature | indicator | dcs | line (cell liquor 32 % NaOH from P-201 -> FV-201) |  |
| TI-202 | temperature | indicator | dcs | E-301 |  |
| TI-203 | temperature | indicator | dcs | line (FT-203 -> 50 % caustic to storage) |  |
| TI-302 | temperature | indicator | dcs | line (LV-302 -> FT-302) |  |
| TI-501 | temperature | indicator | dcs | line (CW supply -> E-302) |  |

## Control loops

| Loop | Type | Sensor(s) | Controller(s) | Final element(s) | Description |
|---|---|---|---|---|---|
| D-203 | control | FT-203 | DIC-203 |  | Control loop D-203 (density). Sensed by FT-203 (in-line on line (LV-203 -> 50 % caustic to storage)). Controlled by DIC-203 (dcs). Cascade master: sets the setpoint of F-401. |
| F-201 | control | FT-201 | FIC-201 | FV-201 | Control loop F-201 (flow). Sensed by FT-201 (in-line on line (FV-201 -> E-301)). Controlled by FIC-201 (dcs). Acts on FV-201. |
| F-203 | monitoring | FT-203 |  |  | Monitoring loop F-203 (flow). Sensed by FT-203 (in-line on line (LV-203 -> 50 % caustic to storage)). |
| F-302 | monitoring | FT-302 |  |  | Monitoring loop F-302 (flow). Sensed by FT-302 (in-line on line (LV-302 -> process condensate to cell room)). |
| F-401 | control | FT-401 | FIC-401 | FV-401 | Control loop F-401 (flow). Sensed by FT-401 (in-line on line (steam header -> FV-401)). Controlled by FIC-401 (dcs). Acts on FV-401. Cascade slave of D-203. |
| L-201 | control | LT-201 | LIC-201 | LV-203 | Control loop L-201 (level). Sensed by LT-201 (E-301). Controlled by LIC-201 (dcs). Acts on LV-203. |
| L-302 | control | LT-302 | LIC-302 | LV-302 | Control loop L-302 (level). Sensed by LT-302 (D-302). Controlled by LIC-302 (dcs). Acts on LV-302. |

## Data quality

0 errors, 0 warnings and 1 informational items; see `qa_report.md`. Every node carries `confidence` and the sheet region it was read from (`provenance`). This graph was machine-extracted from drawings and must be verified by a qualified engineer before use in design, operations or safety work.
