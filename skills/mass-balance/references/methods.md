# Methods

## 1. Mass basis

Every stream is converted to kg/h before it enters a balance.

| Meter | Conversion |
|---|---|
| Mass (Coriolis, weigh feeder, thermal mass) | none |
| Volumetric at line conditions (magnetic, vortex on liquid, ultrasonic, turbine, DP on liquid) | `m = q x rho(T, w)` with density from an inline meter, a relation in temperature and composition, or a fixed value |
| Component flow | `m_c = m x w_c`, with `w_c` the mass fraction from an analyzer, or fixed |

Volumes are not conserved. When streams of different density or temperature meet, a volumetric "balance" misses by the shrinkage or expansion even with perfect meters. The report quotes both gaps so the basis effect is visible.

## 2. Inventory

For each vessel with a level measurement, `M = rho x V(level)`. `V` is either `fixed volume + area x level` (vertical cylinder), the segment formula (horizontal cylinder), or a strapping table. The fixed volume matters only for the composition holdup; the accumulation depends on `dV/dlevel`.

The accumulation over a window is `(M_end - M_start) / duration`, taken from the contents at the two ends of the window, lightly smoothed. Component accumulation is `d(M w)/dt`.

## 3. Constraints

For each envelope:

```
total:      sum(m_in) - sum(m_out) - sum(dM/dt) = 0
component:  sum(m_in w_in) - sum(m_out w_out) - sum(d(M w)/dt) = 0     (if every crossing stream has w)
```

and for each stream with both a measured density and a density relation:

```
property:   rho_measured - rho_relation(w, T) - e = 0,   e ~ N(0, sigma_relation)
```

The property constraint is what lets the balance tell a fouled densitometer from a wrong flowmeter.

## 4. Uncertainty

Stated accuracies are read as 95 % confidence, so the standard uncertainty is half the stated value. Flow accuracies are % of reading. The expected scatter of a balance is propagated through the constraint Jacobian: `var(r) = J V J'`.

## 5. Reconciliation

For each hourly window, the weighted least squares adjustment

```
minimise (x - x_m)' V^-1 (x - x_m)   subject to g(x) = 0
```

is solved by successive linearisation (Crowe 1986; Narasimhan and Jordache 2000, ch. 3 and 5):

```
x_(k+1) = x_m - V J' (J V J')^-1 [ g(x_k) + J (x_m - x_k) ]
```

Unmeasured streams get a very large variance, which is equivalent to projecting them out.

- **Global test:** `gamma = r' (J V J')^-1 r`, chi-square with `m - (free variables in constraints)` degrees of freedom.
- **Measurement test:** each adjustment divided by its standard deviation, `diag(V J' (J V J')^-1 J V)^1/2`. In the baseline, a persistent value above about 2 marks a standing bias.

## 6. Detection and diagnosis

Hourly residuals are expressed as a share of the inflow to their balance (% of throughput), so a meter error that is a fixed share of reading looks the same at every rate and a rate change is not an alarm. They are averaged over a rolling 24 h window.

**Reference.** Each window is compared with a reference line that ends 2 days before the window and skips hours already in alarm.
- Its slope is a robust (Theil-Sen) fit over up to 6 weeks, so it follows slow calibration drift. A fault that starts slowly and has a few days' head start in the window barely tilts it.
- Its level is the median of the last 14 days on that slope.
- The line is held while an alarm lasts, so a fault never becomes part of its own reference.
- An alarm that lasts longer than 10 days is closed and reported as *persisting*. The change is taken as the plant's present state and the reference restarts from the new level. This stops one uncorrected change from hiding every event after it.

**Covariance.** The covariance of the rolling residuals comes from the baseline with its trend removed, inflated by 2 for the reference's own error. A floor from the stated accuracies keeps it from collapsing.

**Global statistic.** `z' W z` with `W` the inverse covariance, against chi-square at alpha = 0.001. An alarm holds until the statistic falls below half the threshold. Alarms shorter than 12 h are dropped, and gaps under 12 h are merged.

**GLR.** For each hypothesis `k` with signature `f_k` (its effect on the residual vector), the GLR statistic `T_k = (f_k' W z)^2 / (f_k' W f_k)` and the size `b_k = f_k' W z / (f_k' W f_k)` (Narasimhan and Mah 1987). The hypotheses are:
- a bias on each measured variable, with signature the Jacobian column;
- a loss from each vessel at its contents' composition;
- a loss of component-free material, such as vapour or water.

Inventory accumulations and estimated flows are not given bias hypotheses: neither can be biased in one direction for days.

**Equivalence.** Two hypotheses whose signatures have a W-weighted cosine above 0.98 cannot be told apart by the balances. The best known case: a product meter reading low and product leaking out upstream of that meter, at product composition.

**Tie-breaking from outside the balance.**
- *Valve evidence.* On a line with a control valve, a straight line of flow against valve position is fitted to hourly means over the baseline. The check is used only where that line explains at least half the variation (R² ≥ 0.5). On a tight flow loop the reading sits at setpoint while the valve moves with supply pressure, so the check says nothing there and is skipped. The incident is compared with the two days before its estimated onset, since a slow drift is well under way by the time the alarm is raised.
  - A meter whose change follows its valve reads the real flow, and is cleared.
  - A meter that leaves its valve is the likely error, and is convicted.
  - Agreement on one meter clears that meter only. It says nothing about other meters or about a loss.
- *Accuracy.* When the balances and the evidence leave two meter biases tied, the one that needs the smaller error relative to its stated accuracy is preferred. The others are listed as equally consistent.
- *Utility evidence.* Analyzers on utility streams leaving process equipment (steam condensate pH or conductivity, cooling water conductivity) are compared with the baseline. A large shift says where a real loss is going.

**Drift.** Over the hours not in alarm, a straight line is fitted to each rolling residual. The change over the record is attributed to the hypotheses like an incident.

## Sources

- Crowe, C. M. (1986). Reconciliation of process flow rates by matrix projection. Part II: The nonlinear case. *AIChE Journal* 32(4), 616–623.
- Narasimhan, S. and Mah, R. S. H. (1987). Generalized likelihood ratio method for gross error identification. *AIChE Journal* 33(9), 1514–1521.
- Narasimhan, S. and Jordache, C. (2000). *Data Reconciliation and Gross Error Detection: An Intelligent Use of Process Data.* Gulf Publishing.
- Romagnoli, J. A. and Sánchez, M. C. (2000). *Data Processing and Reconciliation for Chemical Process Operations.* Academic Press.
