# Density relations

A volumetric meter needs a density to put it on a mass basis. In order of preference:

1. **An inline density measurement on the same line**, in the same window (vibrating tube, Coriolis density output).
2. **A density relation** in temperature and composition, fed from the stream's own temperature and analyzer tags.
3. **A fixed value**, with an uncertainty that covers the fluid's normal range.

## Relations available (`"correlation"` in model.json)

| name | form | parameters |
|---|---|---|
| `water` | Kell (1975), 0–150 degC | none; uses `T` |
| `linear_wT` | `rho = (a + b w) (1 - c (T - Tref))` | `a`, `b`, `c`, `Tref` |
| `poly_wT` | `rho = sum_ij coef[i][j] w^i (T - Tref)^j` | `coef`, `Tref` |
| `table` | bilinear interpolation | `w` list, `T` list, `rho` list (len(w) x len(T), row-major) |

`w` is a mass fraction, 0 to 1. The loader converts `wt%`, `ppm` and similar from the tag units.

## Where to get one

- **The process description or design basis** often gives one, as on the E-301 example: `(1000 + 1100 w)(1 - 0.00045 (T - 20))` for caustic soda.
- **Perry's Chemical Engineers' Handbook** and the CRC Handbook have density tables for common aqueous solutions (acids, caustic, salts, sugars, glycols). Put a few points from the operating range in a `table`, or fit `linear_wT` to them.
- **Vendor data sheets** for commercial solutions.
- **The plant's own lab data**: density against concentration and temperature from routine samples. Fit `linear_wT` by least squares.

### Fitting linear_wT from a table

With points `(w_i, T_i, rho_i)` and a chosen `Tref`, fit `rho = a + b w + d (T - Tref) + e w (T - Tref)`, then set `c ≈ -d / a`. If the `e` term matters, use `poly_wT` with `coef = [[a, d], [b, e]]`.

Check the fit across the operating range, not just at design. Then quote its error as the `accuracy_abs` of the relation.

## Pure fluids

- **Water and condensate:** `water` with the line temperature. At 40 degC it gives 992 kg/m3; using 1000 instead would put a 0.8 % error on every condensate reading.
- **Hydrocarbon liquids:** API or standard density with an ASTM D1250 / API MPMS 11.1 volume correction. The simplest form is `linear_wT` with `b = 0`, `a = rho_15` and `c` the thermal expansion coefficient, typically 0.0007–0.001 /K.
- **Steam and gases:** volumetric gas meters must be converted with pressure and temperature (ideal gas or a compressibility). This skill expects gases already compensated to mass, as most DCS configurations do. If they are not, say so and treat the stream as a mass meter with a larger uncertainty.
