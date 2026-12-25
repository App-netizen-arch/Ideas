# Division 01 — Mathematical–Physics Research Plan

## Mission

Build a physically interpretable and mathematically defensible framework for coupled energy–CCIS risk. The aim is to explain and quantify interactions among energy availability, climate/thermal infrastructure strain, cyber/control availability, industrial service, and recovery.

The framework must use established physics and mathematics wherever adequate. It must not claim a new physical law merely because a new application or notation is introduced.

## Scientific objects

The initial bounded system is a small industrial utility process, provisionally a water-pumping system. The system is represented by components, dependencies, operating states, disturbances, service outputs, and recovery processes.

A candidate component state is:

- \(e_i(t)\): normalized energy availability, bounded between zero and one.
- \(T_i(t)\): physical temperature, in kelvin or degrees Celsius with conversions handled correctly.
- \(c_i(t)\): control/communication availability, normalized between zero and one.
- \(s_i(t)\): normalized service output, bounded between zero and one.
- \(r_i(t)\): recovery progress or restoration state, with an explicit operational definition.

These are programme-level candidate variables, not a claim that all five are states in the Phase 1 pump model. Phase 1 instead uses measured dimensional quantities and the normalized service/availability measures in phase-1-system-specification.md. The glossary contains the explicit crosswalk: `e_i` is not consumed electrical power `P_e`; generic `c_i` is split into `c_m` and `c_a`; `s_i` maps to measured-flow service `S`; and `r_i` is deferred to the recovery phase.

## Phase 0 — Foundations and research gap

1. Review established literature in power and energy systems, thermodynamics, heat transfer, industrial process reliability, control-system availability, network science, cascading failure, compound hazards, resilience, and supply-chain risk.
2. Record each source's bibliographic information, publication date, method, assumptions, system scale, and relevant findings.
3. Compare existing models by mechanisms represented, temporal resolution, dependency structure, uncertainty treatment, recovery modelling, and validation evidence.
4. Identify a narrow research gap. Novelty must be established by comparison with literature, not by terminology alone.
5. Define testable hypotheses with predeclared outcomes and rejection rules. The Phase 0 register now specifies H1 (detectable voltage-to-flow response) and H2 (held-out adequacy of the one-node thermal model). Telemetry invariance is classified as a structural model property, and the compound-interaction index is a diagnostic rather than a directional hypothesis. Numerical tolerances and exact experimental settings must be preregistered before data are examined.
6. Establish a notation, units, assumptions, and evidence register.

**Phase 0 outputs:** literature review, gap statement, glossary, research questions, candidate hypotheses, scope and assumptions register.

## Phase 1 — System boundary and baseline physics

1. Draw the system boundary and identify components, inputs, outputs, storage, losses, controls, and environmental conditions.
2. Define dimensional variables and normalized state variables separately.
3. Write an energy balance appropriate to each component. A generic starting point is stored-energy rate equals energy input minus output and losses; the specific balance must follow the selected equipment.
4. For a lumped thermal component, assess whether a relation of the form \(C_{th}\,dT/dt = Q_{in}-Q_{out}\) is adequate. For the candidate one-node model, fit the structurally identifiable ratios \(\theta_1=\beta/C_{th}\) and \(\theta_2=G_{th}/C_{th}\) directly from temperature trajectories; do not infer the three physical parameters independently without an external constraint. Define thermal capacitance, heat flows, and assumptions before use.
5. Define pump/process service using measurable output, such as flow rate over a stated interval, rather than an unobserved abstract score.
6. Define component operating limits using manufacturer specifications and safe test limits.
7. Check all equations dimensionally and verify conservation and physically meaningful limiting cases.

**Phase 1 outputs:** system diagram, variable/unit table, boundary conditions, baseline equations, dimensional checks, and analytical benchmark cases.

## Phase 2 — Coupling and dependency structure

1. Identify dependencies between components and between energy, physical/environmental, and control layers.
2. Build a directed, typed dependency representation. Each edge must specify direction, meaning, units or normalization, and evidence.
3. Distinguish physical dependencies (for example, a pump requires electrical power) from control dependencies (for example, monitoring informs operator action).
4. Define candidate coupling functions \(g_{ij}\) and justify their form. Do not assume that every dependency is linear or symmetric.
5. Represent delays and thresholds only where justified by physical mechanisms or measured behaviour.
6. Analyse limiting cases: zero coupling, independent layers, constant supply, perfect communication, and no environmental stress.
7. Keep cyber/control failure as an abstract operational state in this research. Do not model exploit chains or attack execution.

A generic coupled representation may be written as:

\[
\dot{x}_i = f_i(x_i,u_i,p_i) + \sum_j g_{ij}(x_i,x_j,u)
\]

This is a modelling template, not a final governing equation.

**Phase 2 outputs:** dependency register, coupling equations, assumptions, limiting-case analysis, and candidate parameter ranges.

## Phase 3 — Dynamics, thresholds and cascading behaviour

1. Define component degradation, service reduction, and operational failure using measurable criteria.
2. Define a cascade as a documented sequence of dependent service degradations, not merely any simultaneous set of failures.
3. Analyse local and system-level stability where the model assumptions permit.
4. Identify thresholds and possible nonlinearities; distinguish physical thresholds from analyst-selected scenario thresholds.
5. Compare isolated and compound disturbances under matched initial conditions and comparable exposure.
6. Define propagation breadth, duration, and cumulative service deficit.
7. Investigate whether feedback amplifies or attenuates disturbances.
8. Check for artefacts caused by discretisation, threshold discontinuities, or incorrect dependency direction.

**Phase 3 outputs:** stability/threshold analysis, cascade definition, propositions or testable statements, derivations, and falsification conditions.

## Phase 4 — Recovery and resilience

1. Define restoration states and transition rules for physical repair, control restoration, and service recovery.
2. Represent repair delay, spare-part availability, reserve capacity, redundancy, and operator intervention only where supported by an explicit assumption or evidence.
3. Distinguish restoration of a component from restoration of end-user service.
4. Define recovery time, cumulative service deficit, and resilience measures.
5. Analyse alternative recovery policies without presuming one universal ordering of physical, digital, and economic recovery.
6. Identify parameters that cannot be inferred from the demonstrator and require external evidence.

A candidate service-deficit measure is:

\[
L_s = \int_{t_0}^{t_1} [1-S(t)]\,dt
\]

where \(S(t)\) is a clearly defined normalized service measure. The units and integration interval must be reported.

**Phase 4 outputs:** recovery equations, metric definitions, redundancy model, parameter register, and analytical comparisons.

## Phase 5 — Industrial and economic transmission

1. Map measured service output and downtime to industrial throughput only when the relationship is supported by process data.
2. Separate physical production constraints from inventory decisions, substitution, pricing, and financial responses.
3. Define a bounded industrial case before extending to multi-industry or cross-border networks.
4. Use sourced input-output, trade, energy, and production data for any national or international extension.
5. Specify geographic coverage, observation period, currency, units, sector definitions, and missing-data treatment.
6. Avoid claiming that infrastructure simulation alone predicts exchange rates, insurance premiums, sovereign credit spreads, or market prices.
7. Document the assumptions needed for any proposed infrastructure-to-economic link.

**Phase 5 outputs:** industrial mapping, economic extension equations where justified, data requirements, and explicit limits on inference.

## Phase 6 — Verification, uncertainty and robustness

1. Recheck derivations, signs, dimensions, boundary conditions, and limiting behaviour.
2. Examine identifiability: can the available observations distinguish the parameters being estimated?
3. Quantify parameter and measurement uncertainty.
4. Compare plausible alternative model structures.
5. Perform sensitivity analysis and identify parameters controlling the main conclusions.
6. Determine which results are analytical, numerical, experimental, or data-calibrated.
7. Define what evidence would falsify or materially weaken each major claim.
8. Obtain an independent review of equations and assumptions.

**Phase 6 outputs:** mathematical audit, uncertainty analysis, sensitivity results, falsification record, and limitations statement.

## Phase 7 — Synthesis and publication

1. Consolidate notation, equations, assumptions, derivations, and evidence.
2. Separate established physical laws, established mathematical results, proposed modelling choices, hypotheses, and empirical findings.
3. Include negative results and unresolved discrepancies.
4. State clearly which conclusions are limited to the demonstrator and which are supported by external industrial data.
5. Prepare a manuscript and supplementary technical notes.
6. Respond to independent review without silently changing definitions or removing inconvenient results.

**Phase 7 outputs:** final mathematical specification, manuscript, derivation appendix, limitations register, and review response.

## Mathematical acceptance checklist

- [ ] Every variable has a definition and unit or normalization.
- [ ] Every equation has stated assumptions and boundary conditions.
- [ ] Dimensional consistency is checked.
- [ ] Conservation laws are respected where applicable.
- [ ] Physical thresholds are distinguished from scenario assumptions.
- [ ] Limiting cases behave as expected.
- [ ] Parameter sources or estimation methods are documented.
- [ ] Mathematical proof is not confused with empirical validation.
- [ ] The model can be falsified by stated observations.


## Phase 0–1 implementation record (24 December 2026)

The Phase 0 review, candidate gap, hypotheses, assumptions, and demonstrator comparison are in phase-0-literature-review.md and prototype-selection.md. The Phase 1 boundary, variables, SI units, equations, and limiting cases are in phase-1-system-specification.md.

The initial baseline is a DC-powered recirculating pump. Electrical input, hydraulic output, power difference, and a candidate one-node thermal balance remain dimensionally distinct. Monitoring telemetry is separated from command/actuation.

**Status:** Phase 0 research/documentary gate passed. Phase 1 mathematical specification complete. Hardware build, instrument calibration, and measured apparatus comparison remain open.
