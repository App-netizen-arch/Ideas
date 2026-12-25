# 3C Cascading Risk Research Programme

**Working title:** Coupled Energy–CCIS Risk (3C Cascading Risk)  
**Repository:** https://github.com/App-netizen-arch/Ideas  
**Status:** Phase 0–1 mathematical/software baseline implemented; coupled 3C model and physical validation pending  
**Primary implementation language:** Python

## Research purpose

This project investigates how energy-system disruption, climate-related physical infrastructure strain, and cyber/control-system unavailability can interact across interconnected infrastructure and industrial systems. The research asks when combined disturbances produce effects that are greater, longer-lasting, or more widely propagated than isolated disturbances, and which resilience measures reduce those effects.

The project has three coordinated divisions:

1. **Mathematical–Physics Research** — define the system, establish governing relations, analyse coupling, stability, thresholds, and recovery.
2. **Computational Research** — implement the mathematical specification and reproducible experiments in Python only.
3. **Physical Model Research** — build and study a small, isolated, low-voltage industrial-utility demonstrator, provisionally based on a water-pumping process.

The three divisions share one system definition, parameter register, scenario catalogue, and validation plan. Their outputs must be compared; they are not independent projects.

## Research questions

- **RQ1 — Dependency:** Which physical, energy, and digital/control dependencies are relevant to the selected industrial system?
- **RQ2 — Compound effects:** Under what conditions do combined disturbances produce effects beyond the corresponding isolated disturbances?
- **RQ3 — Propagation:** How do degradation, thresholds, and feedback affect the extent and duration of service loss?
- **RQ4 — Recovery:** How do reserve capacity, redundancy, repair constraints, and control availability affect restoration?
- **RQ5 — Resilience:** Which feasible interventions measurably reduce service loss, propagation, or recovery time?
- **RQ6 — Generalisation:** Which findings are specific to the demonstrator, and which can be supported by external industrial or infrastructure evidence?

These are research questions, not conclusions. The project must allow results to contradict the initial expectations.

## Research divisions

| Order | Division | Main outputs |
|---|---|---|
| 01 | Mathematical–Physics | Definitions, assumptions, equations, proofs/derivations, stability and sensitivity analysis |
| 02 | Computational — Python only | Tested package, numerical models, scenario runner, datasets, figures and reproducible experiments |
| 03 | Physical Model | Safe laboratory demonstrator, calibrated measurements, experimental protocols and datasets |

## Roadmap

The programme uses eight phases. Each phase has division-specific deliverables and a formal evidence-based exit gate.

| Phase | Focus |
|---|---|
| 0 | Foundations, literature review, scope and research specification |
| 1 | System boundary, variables, units and baseline models |
| 2 | Coupling mechanisms and dependency representation |
| 3 | Dynamic behaviour, thresholds and cascading-risk analysis |
| 4 | Recovery dynamics, asymmetry and resilience |
| 5 | Industrial, economic and cross-border transmission |
| 6 | Validation, uncertainty, sensitivity and robustness |
| 7 | Synthesis, independent review and release |

The detailed plan is in **docs/research-roadmap.md**. The division-specific plans are:
- **docs/mathematical-physics-plan.md**
- **docs/python-computational-plan.md**
- **docs/physical-model-plan.md**

## Scientific boundaries

- Established physical laws and established mathematical methods are the default. New physical claims require independent derivation and evidence.
- Energy, temperature, control availability, service, and recovery are distinct quantities. They must not be combined into an opaque score without explicit definitions and justification.
- Cyber/control disruption is represented initially through abstract availability, observability, communication-delay, and benign fault-injection variables. The project does not test attacks against real systems.
- Economic and cross-border effects are a later extension and must use sourced data and clearly identified assumptions.
- A small laboratory prototype can validate selected local mechanisms. It cannot by itself validate global trade or financial-market predictions.
- No phase is complete merely because a program executes, a diagram exists, or a prototype powers on.

## Python environment

The research implementation is Python-only. Documentation is written in Markdown and configuration is stored in standard project files.

Recommended setup:

1. Create a Python 3.11 or 3.12 virtual environment.
2. Install the project in editable mode with **python -m pip install -e ".[dev]"**.
3. Run the test suite with **python -m pytest**.

The Python package began as a scaffold and now implements the approved Phase 1 electrical, hydraulic, thermal, service, and dimensional baselines. It does not yet implement Phase 2 cross-domain coupling, dependency networks, or cascading dynamics; those will be added only after their mathematical definitions and assumptions are approved.

## Repository layout

- **docs/** — roadmap, division plans, governance, validation and glossary.
- **src/threec/** — Python research package.
- **tests/** — automated tests.
- **data/** — data policy and documented datasets; raw/private data are not committed by default.
- **results/** — documented experiment outputs and figure conventions.
- **.github/workflows/** — automated Python test workflow.

## Research integrity

All reported numerical results must identify the model version, parameter set, scenario, random seed where relevant, data source, and analysis procedure. Calibration and validation data must be kept separate where possible. Negative results, limitations, and failed assumptions must be retained in the research record.

See **docs/research-governance.md** and **docs/validation-and-data-plan.md**.

## Current status

This repository establishes the research programme and implements the Phase 0–1 component-level mathematical/software baseline. It does **not** claim that the coupled 3C theory, cross-domain/cascade simulation, or physical prototype has been completed or empirically validated. The Phase 1 numerical baseline has not yet been calibrated against a physical apparatus.


## Phase 0–1 status — 25 December 2026

| Phase | Status |
|---|---|
| 0 — Foundations, literature and specification | Focused scoping/documentary gate passed; H1/H2 are now operationally testable, while numerical experiment thresholds remain a preregistration hold point. See docs/phase-0-literature-review.md. |
| 1 — System definition and baseline | Mathematical specification, Python baseline, Lean build/axiom audit, and 16-test Python CI (3.11/3.12) passed; physical-engineering gate remains open. See docs/phase-1-system-specification.md and docs/phase-0-1-completion-record.md. |
| 2–7 | Not started. |

The first system is a low-voltage DC recirculating pump loop. Baseline equations are P_e=VI, P_h=Q delta-p, and P_loss=P_e-P_h. The candidate thermal observation model is dT_p/dt=theta_1 P_loss-theta_2(T_p-T_a), with theta_1=beta/C_th and theta_2=G_th/C_th. Temperature-only calibration fits these two effective coefficients; it does not generally identify C_th, G_th, and beta separately. P_loss is a quasi-steady non-hydraulic residual, not direct calorimetry. Monitoring telemetry is distinct from command/actuation and is defined with command availability over declared observation windows. The deterministic functional-availability model is not a probabilistic reliability model. A provisional candidate instrument architecture and BOM are documented in docs/phase-1-candidate-instrumentation-and-bom.md; the Setra Model 230 wet/wet DP candidate is technically screened in docs/pressure-transducer-candidate-review.md; a date-stamped PKR cost and availability screen is in docs/phase-0-cost-and-availability-screen.md. Supplier confirmation, supervisor review, physical assembly and calibration remain open. Synthetic tests are not physical validation.

Install with python -m pip install -e ".[dev]" and run python -m pytest. The Lean project is in formalization/ and uses Lean 4.37.1 / Mathlib 4.37.1; run lake build there. See the Phase 0–1 completion record for verification limits.
