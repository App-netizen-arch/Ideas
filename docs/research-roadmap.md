# Integrated Research Roadmap

## 1. Programme structure

The 3C Cascading Risk programme is organised into three divisions:

1. Mathematical–Physics Research.
2. Computational Research, implemented in Python only.
3. Physical Model Research.

The divisions progress through common phases. Their work is coordinated through shared definitions, variables, units, parameters, scenarios, and evidence records.

## 2. Research scope and system boundary

The initial research object is a bounded industrial utility system, provisionally a small water-pumping process. The system boundary includes its energy supply, pump and process equipment, thermal/environmental conditions, sensors and communication/control functions, service output, and restoration process.

The initial scope excludes live critical infrastructure, real industrial control networks, operational cyber testing, and unsupported predictions about global financial markets. Economic and cross-border transmission is introduced only after the local infrastructure model is sufficiently defined and validated.

The phrase **CCIS** is used in this project for cyber and climate-related infrastructure strain. The working phrase **3C Cascading Risk** refers to the coupled energy, climate/physical-strain, and cyber/control domains. The glossary defines the terms used in the project.

## 3. Research questions

- RQ1: Which dependencies define the selected system?
- RQ2: When do compound disturbances produce effects beyond isolated disturbances?
- RQ3: How do disturbances propagate, attenuate, or cascade?
- RQ4: How do physical, digital/control, and operational recovery processes differ?
- RQ5: Which resilience interventions reduce measurable service loss?
- RQ6: Which findings are transferable beyond the laboratory demonstrator?

## 4. Phase plan

### Phase 0 — Foundations, literature and specification

**Mathematical–Physics**
- Review energy systems, thermodynamics, heat transfer, dynamical systems, reliability engineering, network science, compound hazards, and infrastructure resilience.
- Define terminology, scope, system boundary, state variables, observables, assumptions, and candidate research hypotheses.
- Map established methods against the research questions and identify a specific, evidence-supported research gap.
- Separate physical mechanisms from statistical associations and economic transmission.

**Computational — Python**
- Establish the Python package, dependency policy, source layout, test framework, reproducibility conventions, and continuous integration.
- Define the data schema, parameter register, scenario format, and experiment metadata.
- Keep the package as a scaffold until equations are specified.

**Physical Model**
- Compare small industrial utility demonstrators, including water pumping, process cooling, and a small recirculating process.
- Evaluate safety, affordability, measurability, repeatability, and relevance.
- Select one demonstrator and define its safe operating envelope and measurement plan.

**Deliverables**
- Literature review and research-gap statement.
- Agreed glossary and system-boundary document.
- Research-question and hypothesis register.
- Python project scaffold and test conventions.
- Prototype selection report and preliminary risk assessment.

**Exit gate**
The three divisions agree on one bounded system, measurable outputs, terminology, and a defensible gap. No model or prototype claim is made before this gate.

### Phase 1 — System definition and baseline models

**Mathematical–Physics**
- Define the system boundary, components, inputs, outputs, states, disturbances, and boundary conditions.
- Establish units and dimensional consistency for all variables.
- Derive the simplest applicable energy-balance and thermal relations from established principles.
- Define normalized availability and service variables without confusing them with dimensional physical quantities.
- Define deterministic functional-availability and service relationships; distinguish observed availability ratios from probability-based reliability, which requires separate failure/lifetime data and a justified stochastic model.

**Computational — Python**
- Implement only the approved baseline equations.
- Add parameter validation, unit-aware documentation, deterministic test cases, and numerical integration.
- Compare numerical solutions against analytical solutions for simplified cases.
- Record solver, time-step, tolerance, and numerical-stability decisions.

**Physical Model**
- Finalise the component-level design and instrumentation.
- Specify low-voltage supply, pump, reservoir, flow measurement, temperature measurement, electrical measurement, and data acquisition.
- Establish calibration procedures and baseline operating conditions.
- Complete a documented electrical, water, thermal, and mechanical safety review before assembly.

**Deliverables**
- System specification and variable/unit register.
- Baseline equations and assumptions.
- Python baseline model and analytical comparison tests.
- Prototype engineering specification and calibration plan.

**Exit gate**
Every implemented equation has an approved definition, units, and test. The prototype measures variables represented in the baseline model.

### Phase 2 — Coupling mechanisms and dependencies

**Mathematical–Physics**
- Define energy, physical/climate, and digital/control dependency layers.
- Represent inter-component dependencies with documented adjacency or influence structures.
- Derive candidate coupling terms and state their physical interpretation.
- Distinguish direct physical coupling from information/control-mediated coupling.
- Examine whether linear, nonlinear, threshold, or delayed coupling is justified.

**Computational — Python**
- Implement the approved dependency representation.
- Implement isolated and coupled model configurations.
- Add tests for disconnected components, absent dependencies, bounded states, and expected limiting behaviour.
- Run controlled comparisons between uncoupled and coupled cases.

**Physical Model**
- Assemble the demonstrator using approved low-voltage components.
- Calibrate instruments and collect normal-operation data.
- Measure energy input, temperature, flow/service output, and control/communication status.
- Establish repeatable operating conditions and measurement uncertainty.

**Deliverables**
- Coupling equations and dependency register.
- Python coupled-model modules and tests.
- Dependency visualisations and comparison experiments.
- Assembled demonstrator and baseline dataset.

**Exit gate**
Each coupling in the model has an explicit interpretation and evidence category. Physical measurements are repeatable within stated uncertainty.

### Phase 3 — Dynamic behaviour and cascading risk

**Mathematical–Physics**
- Analyse dynamic response, feedback, thresholds, stability, and disturbance propagation.
- Define operational failure and service-degradation criteria before examining results.
- Determine conditions for disturbance attenuation, persistence, or propagation.
- Examine compound-event effects against isolated-event baselines.
- Identify mathematical assumptions that could create artificial cascades.

**Computational — Python**
- Implement time-dependent disturbances and component state transitions.
- Add scenario definitions for energy-only, climate/thermal-only, control-only, paired, and combined disturbances.
- Measure service loss, affected components, propagation extent, event duration, and recovery onset.
- Run deterministic tests first; introduce stochastic trials only when distributions and assumptions are justified.
- Record seeds and complete scenario configurations.

**Physical Model**
- Conduct safe, controlled baseline and single-disturbance experiments.
- Then conduct approved paired/compound experiments within manufacturer limits.
- Represent control faults using benign methods such as sensor disconnection, delayed or missing telemetry, and synthetic invalid readings in an isolated setup.
- Do not connect the demonstrator to live operational technology or external control networks.

**Deliverables**
- Stability and threshold analysis.
- Tested cascade-simulation capability.
- Scenario and experiment datasets.
- Experimental comparison of isolated and combined disturbances.

**Exit gate**
The definition of a cascade is operational and measurable. The simulation passes limiting-case tests, and laboratory observations are reported with uncertainty and limitations.

### Phase 4 — Recovery asymmetry and resilience

**Mathematical–Physics**
- Define recovery states, repair processes, reserve capacity, redundancy, and restoration constraints.
- Distinguish physical repair, digital/control restoration, and service restoration.
- Derive service-loss and recovery metrics.
- Analyse how repair delay and limited resources influence resilience.

**Computational — Python**
- Implement restoration and repair dynamics.
- Compare reserve, redundancy, staged restoration, and repair-delay scenarios.
- Calculate cumulative service deficit, recovery time, and unserved output.
- Perform parameter sensitivity analysis on recovery assumptions.

**Physical Model**
- Conduct repeatable shutdown and restoration trials.
- Measure restoration time and service trajectory.
- Compare normal recovery with safe backup or redundancy configurations.
- Document manual intervention and component reset requirements.

**Deliverables**
- Recovery equations and metric definitions.
- Python recovery model and tests.
- Restoration experiment dataset.
- Resilience comparison report.

**Exit gate**
Recovery measures have precise definitions, are computed reproducibly, and can be related to measured prototype outcomes.

### Phase 5 — Industrial, economic and cross-border transmission

**Mathematical–Physics**
- Define the bridge from infrastructure service loss to industrial production and supply-chain consequences.
- Distinguish physical constraints, operational decisions, market prices, and financial outcomes.
- Select an appropriately bounded economic representation, such as process throughput or a documented input-output dependency.
- Define the evidence required before making trade, currency, insurance, or sovereign-risk claims.

**Computational — Python**
- Extend the model with production capacity, input dependency, inventory/buffer, and delay variables where supported by data.
- Keep economic modules separable from physical equations.
- Use sourced, dated data and document currency, units, geography, and transformations.
- Test local industrial consequences before attempting multi-country network scenarios.
- Do not infer market causation from a stylised simulation.

**Physical Model**
- Identify which measured variables correspond to industrial throughput, energy intensity, downtime, and restoration.
- Compare the demonstrator with a real industrial process using published or permissioned data.
- Document which physical features are representative and which are not.
- Do not claim that the small demonstrator recreates international markets.

**Deliverables**
- Infrastructure-to-production mapping.
- Economic extension specification.
- Python industrial-impact module, if data support it.
- Industry case study with data provenance.
- Explicit transferability and non-transferability statement.

**Exit gate**
Every economic relationship is supported by data or labelled as a scenario assumption. Claims are limited to what the evidence can establish.

### Phase 6 — Validation, uncertainty and robustness

**Mathematical–Physics**
- Review derivations, dimensions, limiting cases, conservation properties, and assumptions.
- Analyse parameter identifiability and uncertainty.
- Compare alternative model structures and determine whether conclusions depend on arbitrary modelling choices.
- State which propositions are proven mathematically and which are supported empirically.

**Computational — Python**
- Maintain unit, integration, regression, property, and end-to-end tests as appropriate.
- Compare predictions with held-out laboratory or external observations.
- Separate calibration data from validation data.
- Quantify uncertainty and sensitivity; test numerical convergence and solver dependence.
- Re-run all published experiments from documented configurations.

**Physical Model**
- Repeat key experiments and quantify measurement uncertainty.
- Recalibrate sensors and document drift.
- Compare measured and predicted trajectories using predeclared error metrics.
- Investigate discrepancies rather than tuning them away without justification.
- Preserve failed and contradictory observations.

**Deliverables**
- Independent mathematical review.
- Reproducible validation suite.
- Uncertainty and sensitivity report.
- Experimental repeatability report.
- Model limitations register.

**Exit gate**
The validation protocol is passed against predeclared criteria, or the model is explicitly revised and the affected earlier phases are reopened. A failed validation is a research result, not a reason to conceal the discrepancy.

### Phase 7 — Synthesis, review and release

**Mathematical–Physics**
- Consolidate the theory, equations, assumptions, derivations, and limitations.
- Prepare a manuscript with a clear separation between established results, proposed model contributions, and unresolved hypotheses.
- Obtain independent technical review.

**Computational — Python**
- Freeze a research release with tagged code, environment specification, datasets or data instructions, and experiment configurations.
- Reproduce all headline figures and tables from scripts.
- Document installation, execution, tests, and known limitations.
- Publish only data that may lawfully and ethically be shared.

**Physical Model**
- Produce the final apparatus description, bill of materials, wiring/measurement documentation, safe operating procedure, calibration records, and experimental dataset.
- Document repeatability, deviations, and unresolved design limitations.
- Provide photographs or diagrams only where permissions and safety allow.

**Deliverables**
- Research paper or technical report.
- Python software release.
- Experimental report and dataset package.
- Reproduction instructions.
- Independent review and response log.

**Exit gate**
All headline claims are traceable to equations, code, measurements, or cited evidence. The three divisions agree on the final scope and limitations.

## 5. Cross-phase management

- A phase may be reopened when new evidence invalidates an assumption.
- Each deliverable must have an owner, version, evidence location, and review status.
- A change to a shared variable or equation must be reflected in the mathematical, Python, and physical documentation.
- No global-risk prediction is permitted solely on the basis of the small laboratory model.
- Phase 1 availability ratios are operational/window-based measures. They must not be described as component reliability probabilities or converted into system reliability without a supported stochastic model and dependence assumptions.
- Phase completion is recorded in the decision log with links to evidence and tests.
