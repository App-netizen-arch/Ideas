# Phase 0–1 Completion Record and Independent Audit

**Audit date:** 24 December 2026  
**Base commit inspected:** eba35268627a6d884560d13455ba4aa7c1450e3b

## 1. Status

| Phase | Mathematics | Python | Physical model | Gate |
|---|---|---|---|---|
| 0 | Literature map, gap candidate, assumptions and hypotheses documented | Existing scaffold reviewed; data schemas and architecture defined | Options compared; pump loop selected provisionally; safety hold point recorded | **Research/documentary gate passed** |
| 1 | Variables, SI units, equations, boundary conditions and limiting cases specified | Baseline package implemented and independently tested | Instrument variables specified; no BOM or measurements yet | **Math/software complete; integrated gate pending** |

Software verification is not physical validation. Phase 1 cannot pass its integrated gate without exact hardware, datasheets, safety review, calibration, and repeated baseline measurements.

## 2. Findings at baseline

- README described an unimplemented scaffold.
- Phase 0 and Phase 1 existed in the roadmap.
- Python package only contained the version declaration.
- Original test suite only checked the package version.
- No Lean project existed.
- Physical plan required a candidate demonstrator comparison.

## 3. Work performed

### Phase 0
- Reviewed infrastructure interdependence, compound hazard, water–power resilience, power-grid cascade, OT guidance, and pump-performance sources.
- Rejected the broad novelty claim that three-domain coupling itself is new.
- Recorded a narrower candidate applied-method contribution and falsifiable H1–H4.
- Compared pumping, cooling, and production utility demonstrators.
- Selected the low-voltage DC recirculating pump provisionally.
- Defined scope exclusions, assumption register, evidence rules, and construction hold point.

### Phase 1
- Defined system boundary and distinguished process path from measurement path.
- Separated dimensional variables, normalized service/availability, monitoring, and command authority.
- Specified DC power, hydraulic power/head, losses, thermal ODE, service, and deficit.
- Added pressure/head requirement: flow alone cannot determine hydraulic output power.
- Implemented Python formulas with validation, exact thermal benchmark and SciPy integration.
- Added SI dimension identities and Lean formalization.

## 4. Independent checks

| Check | Result | What it means |
|---|---|---|
| PYTHONPATH=src python -m pytest -q | **15 passed** | Deterministic tests pass. |
| python -m compileall -q src tests | **Passed** | Sources compile. |
| JSON parsing | **Passed** | Both schemas parse. |
| Draft 2020-12 schema meta-validation | **2 schemas valid** | Both schema definitions satisfy JSON Schema meta-schema. |
| Local Lean build | **Not run** | Lean/Lake absent locally; GitHub CI must kernel-check it. |
| Physical validation | **Not performed** | No apparatus, datasheets, calibrated instruments, or data supplied. |

Fixtures are synthetic software checks, not measured pump data, fitted parameters, or experimental findings.

## 5. Lean theorem scope

The project uses Lean 4.37.1 and Mathlib v4.37.1. ThreeC.lean formalizes:
1. SI dimension identities for voltage-current, pressure-flow, pressure/(density-gravity), power-time, heat capacity, conductance, and temperature rate.
2. Nonnegative DC and hydraulic power under nonnegative input assumptions.
3. Nonnegative loss under P_h<=P_e.
4. Efficiency in [0,1] for positive P_e and 0<=P_h<=P_e.
5. Capped normalized-service bounds.
6. Nonnegative sampled service deficit.
7. Zero thermal RHS at the constant-input equilibrium.
8. Invariance of monitor-only service when only telemetry status changes.

The theorems are conditional on definitions and hypotheses. They do not prove empirical adequacy, parameter identifiability, or observed apparatus behaviour. The Lean source is authored; kernel-check status awaits CI.

## 6. Open work before the physical milestone

- Select pump, DC supply, fuse, enclosure, flow meter, differential-pressure sensor, temperature sensors, tubing, and reservoir from datasheets.
- Record electrical, pressure, and temperature ratings and instrument ranges/accuracy.
- Complete supervised component-specific hazard review and approve safe operating procedure.
- Assemble and commission within approved low-voltage limits.
- Calibrate/synchronize flow, pressure, voltage, current, and temperature.
- Collect repeat baseline runs; estimate uncertainty and identify thermal parameters using calibration data.
- Preserve held-out runs for model evaluation.

## 7. Main outputs

See the PR files for research review, prototype comparison, mathematical specification, Python package, parameter register and schemas, Lean 4 formalization, and independent completion record.
