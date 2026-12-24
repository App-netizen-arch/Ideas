# Python Architecture and Data Contract — Phases 0–1

Python 3.11/3.12 is the only computational language. The package uses the existing NumPy/SciPy dependencies and pytest. Phase 1 functions implement only the approved baseline, not cross-domain cascades.

| Module | Responsibility | Equation |
|---|---|---|
| energy.py | DC terminal power and electrical energy | P_e=VI; E_e=integral(P_e dt) |
| hydraulics.py | Head, hydraulic power, Darcy–Weisbach head loss | H=delta-p/(rho g); P_h=Q delta-p |
| thermal.py | Lumped thermal rate, exact solution, SciPy integration | C_th dT/dt=beta P_loss-G_th(T-T_a) |
| metrics.py | Capped service and cumulative deficit | S=min(Q/Q_req,1); L_s=integral(1-S)dt |
| units.py | SI base-dimension identities | M,L,T,Theta,I exponent vectors |

No network/coupling/cascade model is introduced before Phase 2.

## Data contracts

- data/metadata/parameter-register.csv is the single parameter register. Unsourced/unmeasured values remain blank.
- scenario.schema.json stores scenario metadata; it does not specify unapproved dynamics.
- experiment-record.schema.json stores provenance, instruments, calibration, timebase, commit, and validation designation.
- Raw/restricted data are not committed by default. Synthetic fixtures are clearly labelled.

## Reproducibility

1. Public functions use SI values and names with unit suffixes.
2. Reject NaN, infinity, negative physical quantities, nonpositive denominators, and nonmonotone time.
3. Keep raw readings separate from normalized/derived quantities.
4. Record solve_ivp solver, tolerances, times, and code commit.
5. Compare numerical thermal integration to its closed-form constant-input solution.
6. Never describe synthetic fixtures as physical measurements.

The project does not add a runtime unit-conversion library. Explicit SI names and a separate dimension-vector audit are used; arbitrary unit conversion is not automatically enforced.
