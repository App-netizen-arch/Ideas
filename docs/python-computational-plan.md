# Division 02 — Computational Research Plan (Python Only)

## Mission

Implement the approved mathematical specification as a reproducible Python research model. Python is the only programming language for the computational research, numerical simulation, analysis, testing, and experiment automation in this repository.

The package began as a scaffold and now contains the approved Phase 1 baseline modules. No unapproved equations or placeholder outputs may be presented as scientific results.

## Technology policy

Primary language: Python 3.11 or 3.12.

Initial libraries:
- NumPy — arrays and numerical operations.
- SciPy — numerical integration and scientific methods.
- NetworkX — dependency and network representation.
- Pandas — structured data handling.
- Matplotlib — figures.
- pytest — automated tests.

Additional dependencies require a documented reason. Pin or constrain versions for reproducible releases. Do not introduce a second language for the simulation engine. External instruments may expose vendor firmware or interfaces, but the project's research logic, data processing, and analysis remain Python.

## Planned package architecture

Modules are added as the corresponding research phase is approved:

- energy.py — approved energy-balance models.
- thermal.py — approved thermal models.
- control.py — abstract control/communication availability and benign fault representation.
- network.py — typed component and dependency structures.
- coupling.py — approved cross-domain coupling relations.
- dynamics.py — time evolution and numerical integration.
- cascade.py — degradation propagation and cascade metrics.
- recovery.py — restoration and resilience models.
- economics.py — separately bounded industrial/economic extension.
- metrics.py — documented measurement and risk metrics.
- scenarios.py — configuration and scenario definitions.
- io.py — data import/export and metadata.
- analysis.py — sensitivity, uncertainty, and reporting helpers.

These are planned modules, not a claim that the implementation already exists.

## Phase 0 — Environment and software specification

1. Set up the src package layout, virtual-environment instructions, packaging, and test framework.
2. Establish dependency policy, supported Python versions, continuous integration, and reproducible installation.
3. Define a common schema for components, variables, units, parameters, scenarios, and experiment metadata.
4. Establish random-seed rules and data versioning conventions.
5. Create an architecture note mapping each future module to its mathematical counterpart.
6. Do not implement model equations before Phase 1 specifications are approved.

**Deliverables:** installable package scaffold, test workflow, data schema draft, architecture map, and development instructions.

## Phase 1 — Baseline numerical implementation

1. Translate each approved baseline equation into a small, testable Python function.
2. Validate parameter types, allowed ranges, units, and initial conditions.
3. Implement time integration with a documented SciPy solver and tolerances.
4. Compare numerical solutions with analytical solutions for simple cases.
5. Test conservation, bounded state variables, zero-input cases, and known limiting conditions.
6. Record time-step and solver choices; do not assume a smaller step automatically guarantees correctness.

**Deliverables:** baseline modules, analytical benchmark tests, numerical configuration, and reproducible baseline outputs.

## Phase 2 — Dependency and coupling implementation

1. Represent components and typed dependencies using NetworkX or a justified alternative.
2. Validate graph structure, direction, missing references, and dependency metadata.
3. Implement only coupling functions approved by the mathematical division.
4. Provide configurations for uncoupled and coupled systems.
5. Add tests for zero coupling, disconnected nodes, missing dependencies, and consistent state bounds.
6. Generate network diagrams with labels linked to the component register.
7. Compare coupled and uncoupled behaviour under matched conditions.

**Deliverables:** dependency model, coupled simulation components, tests, network figures, and experiment configurations.

## Phase 3 — Dynamic cascades and scenario experiments

1. Define a machine-readable scenario format for disturbance onset, duration, intensity, affected component, and uncertainty assumptions.
2. Implement energy-only, climate/thermal-only, control-only, paired, and compound scenarios.
3. Implement cascade transitions using operational criteria specified by the mathematical division.
4. Record affected components, service trajectory, event duration, propagation extent, and cumulative deficit.
5. Use deterministic scenarios before stochastic ensembles.
6. For stochastic trials, record distributions, random seeds, sample sizes, and confidence/uncertainty method.
7. Add regression tests for known small networks and edge cases.
8. Keep benign control-fault simulations isolated; do not write software to access, exploit, or disrupt real infrastructure.

**Deliverables:** scenario engine, cascade model, repeatable experiment runner, datasets, figures, and automated tests.

## Phase 4 — Recovery and resilience implementation

1. Implement approved restoration state transitions.
2. Represent repair delay, reserve capacity, redundancy, and restoration resources only with defined assumptions.
3. Implement service-deficit and recovery-time metrics with explicit time windows and units.
4. Compare restoration strategies with matched scenarios.
5. Conduct sensitivity analysis of recovery parameters.
6. Test that restoration does not create energy, inventory, or capacity without an explicit modelled source.

**Deliverables:** recovery module, resilience metrics, scenario comparisons, and sensitivity report.

## Phase 5 — Industrial/economic extension

1. Keep the economic extension modular and separate from physical component equations.
2. Begin with process throughput, downtime, inventory buffers, and input dependency for one selected industrial case.
3. Add external datasets only after documenting source, date, license/usage restrictions, geography, units, currency, sector and transformations.
4. Separate measured parameters from illustrative scenario assumptions.
5. Use multi-region or trade-network models only when adequate data and a clear research question exist.
6. Avoid presenting stylised market outputs as forecasts or causal estimates.

**Deliverables:** bounded industrial-impact module, data ingestion and provenance records, case-study analysis, and limitations.

## Phase 6 — Verification, validation and uncertainty

1. Maintain unit, integration, regression, property, and end-to-end tests as appropriate.
2. Check numerical convergence and solver sensitivity.
3. Separate calibration data from held-out validation data.
4. Compare predictions against physical measurements with predeclared error metrics.
5. Quantify parameter, measurement, and scenario uncertainty.
6. Test alternative structures and sensitivity to assumptions.
7. Reproduce all reported figures and tables from scripts and committed configurations.
8. Keep a record of failed tests, model revisions, and unresolved discrepancies.

**Deliverables:** validation suite, uncertainty and sensitivity reports, reproducible analysis scripts, and release candidate.

## Phase 7 — Software release and reproducibility

1. Tag a versioned release and record the exact commit.
2. Document Python version, dependencies, installation, tests, and commands.
3. Recreate all headline outputs from a clean environment.
4. Include model configuration and data provenance with every result.
5. Publish only data that can lawfully and ethically be shared.
6. Document known limitations and unsupported use cases.
7. Archive a copy of the final experiment protocol and software version with the research manuscript.

**Deliverables:** reproducible Python release, technical documentation, test report, figure-generation scripts, and archived configuration.

## Experiment record schema

Every experiment should record, at minimum:

- Experiment identifier and date.
- Source-code commit or release.
- Scenario identifier and description.
- Initial conditions and boundary conditions.
- Parameter values, units, and sources.
- Solver, tolerances, time-step settings, and random seed.
- Input data references and data-processing steps.
- Outputs, metrics, figures, and log files.
- Calibration/validation designation.
- Known limitations and reviewer notes.

## Computational acceptance checklist

- [ ] Only Python is used for research computation and simulation logic.
- [ ] The implementation matches an approved mathematical specification.
- [ ] Tests cover equations, edge cases, and limiting behaviour.
- [ ] Numerical settings are documented.
- [ ] Random seeds and configurations are recorded.
- [ ] Results can be regenerated from a clean environment.
- [ ] Calibration and validation are distinguished.
- [ ] No result is described as validated without corresponding evidence.


## Phase 0–1 implementation record (25 December 2026)

The package includes `energy.py`, `hydraulics.py`, `thermal.py`, `metrics.py`, and `units.py`. The thermal API uses the structurally identifiable observation coefficients `theta_1 = beta/C_th` [K/J] and `theta_2 = G_th/C_th` [1/s]; it does not estimate the three physical parameters independently from temperature-only observations. The test suite covers DC input/energy, pump head/power, Darcy–Weisbach loss, energy consistency, thermal equilibrium, numerical integration versus the closed-form solution, service/deficit bounds, invalid inputs, SI dimensions, and thermal parameter-scaling invariance.

Data contracts and software boundaries are documented in `python-architecture-phase-0-1.md`, with the parameter register and JSON schemas in `data/metadata/`. No Phase 2 coupling or cascade model has been added.

**Remote verification:** GitHub Actions run `51729162148` passed 16 tests on Python 3.11 and 16 tests on Python 3.12. The independently versioned executable-code revision is recorded in `docs/phase-0-1-completion-record.md`. These software checks do not constitute empirical calibration or physical validation.
