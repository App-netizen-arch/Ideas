# Phase 0 — Focused Literature Review and Research-Gap Assessment

**Review date:** 24 December 2026  
**Hypothesis-register refinement:** 25 December 2026, following independent review.  
**Review type:** Focused scoping review, not a PRISMA systematic review or exhaustive novelty search.

## 1. Review question

What is already established concerning infrastructure interdependency, cascading failure, compound climate/physical hazards, water–power resilience, OT/control reliability, and measurement of pump-system energy and hydraulic performance?

The review prioritises peer-reviewed reviews and original conceptual work, official technical guidance, and engineering references. It does not establish that no closely related laboratory study exists.

## 2. Evidence map

| Source | Domain and method | Relevance | Limitation |
|---|---|---|---|
| Rinaldi, Peerenboom & Kelly (2001), “Identifying, understanding, and analyzing critical infrastructure interdependencies”, IEEE Control Systems Magazine 21(6), 11–25. DOI: https://doi.org/10.1109/37.969131 | Foundational framework for physical and information/communications infrastructure interdependencies. | Requires dependencies to be identified by type and direction. | Not a calibrated pump experiment or universal coupling law. |
| Ouyang (2014), “Review on modeling and simulation of interdependent critical infrastructure systems”, Reliability Engineering & System Safety 121, 43–60. DOI: https://doi.org/10.1016/j.ress.2013.06.040 | Review of empirical, agent-based, system-dynamics, economic, and network approaches. | Model choice depends on objective, scale, data, and resilience question. | Does not prescribe this project's component equations. |
| Oikonomou et al. (2021), “Resilience of Interdependent Water and Power Systems: A Literature Review and Conceptual Modeling Framework”, Water 13(20), 2846. DOI: https://doi.org/10.3390/w13202846 | Review and decision-support framework for coupled water/power systems under multiple uncertain threats. | Establishes water–power interdependence and resilience as existing fields. | Infrastructure-scale framework, not validation of this pump-loop baseline. |
| Zscheischler et al. (2020), “A typology of compound weather and climate events”, Nature Reviews Earth & Environment. DOI: https://doi.org/10.1038/s43017-020-0060-z | Review and typology of preconditioned, multivariate, temporally and spatially compounding events. | Gives disciplined vocabulary for compound hazards. | Does not justify treating arbitrary temperature changes as climate hazards. |
| “Modeling critical infrastructure resilience under compounding threats” (2022), Progress in Disaster Science 15, 100244. DOI: https://doi.org/10.1016/j.pdisas.2022.100244 | Systematic literature review of resilience under compounding threats. | Establishes active research coverage and remaining modeling gaps. | Does not show the pump-loop application is globally novel. |
| Chen et al. (2024), “Coupled simulation of urban water networks and interconnected critical urban infrastructure systems: A systematic review and multi-sector research agenda”, Sustainable Cities and Society 104, 105283. DOI: https://doi.org/10.1016/j.scs.2024.105283 | Review of cross-sector water, energy, mobility, and IT simulation literature. | Shows coupled multi-sector simulation is already an active field. | Urban-network emphasis differs from a single instrumented pump. |
| Anbarasu et al. (2024), “Exploring the effects of interdependencies on energy systems in smart communities: A multi-domain modeling and quasi-Monte Carlo sensitivity analysis”, Energy and Buildings 319, 114510. DOI: https://doi.org/10.1016/j.enbuild.2024.114510 | Multi-domain model involving energy, communications, transportation, and water dependencies. | Rules out claims that no prior model joins these domains. | Smart-community model, not the proposed component-level calibration protocol. |
| Nakarmi et al. (2020), “Interaction Graphs for Cascading Failure Analysis in Power Grids: A Survey”, Energies 13(9), 2219. DOI: https://doi.org/10.3390/en13092219 | Survey of graph approaches to power-grid cascading failure. | Supports explicit dependency direction and typed relations. | Not a pump-system model. |
| Guo et al. (2023), “A review on simulation models of cascading failures in power systems”, iEnergy 2(4), 284–296. DOI: https://doi.org/10.23919/IEN.2023.0039 | Review of cascading-failure simulation models. | Confirms specialised grid cascade literature is mature. | Grid models cannot be transplanted unmodified to a small DC pump. |
| Stouffer et al. (2023), NIST SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security. DOI: https://doi.org/10.6028/NIST.SP.800-82r3 | Official guidance on OT performance, reliability, safety, and security. | Supports a safety-aware abstraction of local OT/control availability. | Security guidance is not a physical cascade model. |
| NIST SP 800-82 Rev. 4 Initial Public Draft (21 Sep 2026): https://csrc.nist.gov/pubs/sp/800/82/r4/ipd | Public draft; comment period closed 30 Nov 2026. | Current draft context at review date. | Draft, not a final standard. |
| U.S. DOE (2006), Improving Pumping System Performance: A Sourcebook for Industry, 2nd ed.: https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf | Engineering sourcebook on pump-system efficiency and measurements. | Supports measuring flow, head, and electrical input as distinct variables. | Does not provide this prototype's pump curve or calibration data. |
| ISO 9906:2012, Rotodynamic pumps — Hydraulic performance acceptance tests — Grades 1, 2 and 3: https://www.iso.org/standard/41202.html | Pump hydraulic performance acceptance-test standard. | Reference for hydraulic measurement discipline. | Does not replace compatible instruments or component-specific calibration. |

## 3. Synthesis and candidate gap

The broad topic is **not novel by itself**. Infrastructure interdependency, cascading failure, compound climate hazards, water–power resilience, cyber dependencies, and OT reliability already have substantial literatures. Work in 2021 and 2024 already studies water/power interdependence and multi-domain models involving energy, communications, and water. The project must not claim to be the first three-domain infrastructure model merely because it uses the 3C label.

A narrower candidate contribution is:

> Develop and verify a reproducible component-level baseline for a bounded low-voltage recirculating pump system that keeps electrical input, hydraulic output, and thermal response dimensionally distinct; separates monitor-only telemetry from command/actuation; and later applies matched isolated-versus-compound disturbance comparisons.

This is a **candidate applied-method contribution**, not a demonstrated first-of-its-kind result. A broader search of engineering databases, theses, and laboratory-demonstrator studies is required before publication-level novelty claims.

## 4. Testable hypotheses, structural invariant, and interaction diagnostic

The first two statements below are empirical hypotheses. Their numerical effect and error tolerances must be fixed in a dated experiment preregistration **before** the corresponding data are collected or the held-out results are inspected. The thresholds depend on the finally selected instruments, their uncertainty, and the declared service/temperature requirements; they must not be chosen after seeing the results.

### H1 — Detectable voltage-to-flow response

For the selected DC pump and fixed loop configuration, two distinct terminal-voltage setpoints \(V_L\) and \(V_H\), both inside the verified operating envelope, produce a practically detectable difference in steady-state volumetric flow.

Define the paired response \(\Delta Q=\bar Q(V_L)-\bar Q(V_H)\), using matched run blocks, a declared steady-state window, randomized setpoint order where practicable, and repeated independent runs. Before acquisition, declare a minimum practically relevant flow difference \(\delta_Q>0\), justified from the service requirement \(Q_{\rm req}\) and the combined measurement uncertainty.

- **Support rule:** the 95% confidence interval for \(\Delta Q\) lies wholly outside the equivalence interval \([-\delta_Q,+\delta_Q]\).
- **Rejection rule:** the 95% confidence interval lies wholly inside that equivalence interval, indicating practical equivalence at the declared resolution.
- **Inconclusive:** the interval overlaps an equivalence boundary, the run-quality criteria fail, or the study lacks sufficient precision.

This is a pump-specific test, not a universal linear voltage–flow law. Pressure rise, electrical input, and pump temperature are secondary outcomes unless separately preregistered as primary endpoints.

### H2 — Held-out adequacy of the one-node thermal model in identifiable coordinates

Write the candidate balance in temperature-observation coordinates:
\[
\dot T_p=\theta_1P_{\rm loss}-\theta_2(T_p-T_a),
\qquad
\theta_1=\frac{\beta}{C_{\rm th}},
\qquad
\theta_2=\frac{G_{\rm th}}{C_{\rm th}}.
\]
Temperature trajectories can identify at most these two combinations under sufficiently informative inputs and observations. They do **not** generally identify \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) separately.

H2 states that, over the declared operating range, the effective two-parameter model fitted on calibration runs predicts independent held-out pump-temperature trajectories within predeclared tolerances.

**Calibration and identifiability requirements**

- Fit \(\theta_1\ge0\) and \(\theta_2>0\) directly to calibration trajectories, using measured \(P_{\rm loss}(t)\) and \(T_a(t)\). Fit the ODE/trajectory rather than relying on noisy pointwise numerical derivatives where practicable.
- Calibration data must include informative transients and input variation. A steady-state equilibrium alone generally identifies only the ratio \(\theta_1/\theta_2\), not both coefficients separately.
- Before accepting separate estimates of \(\theta_1\) and \(\theta_2\), report the rank and conditioning of the model-sensitivity/information matrix with respect to the two coefficients. If it is rank deficient or practically ill-conditioned, report the identifiable combination(s) and classify H2 as inconclusive for the two-parameter fit.
- Report uncertainty/covariance and parameter correlation for the fitted effective coefficients.

Before examining held-out outcomes, declare:
- an allowable held-out temperature RMSE, \(\epsilon_{\rm RMSE}\);
- an allowable absolute mean temperature bias, \(\epsilon_{\rm bias}\);
- how both tolerances are derived from temperature-channel uncertainty, intended model use, and available margin to the declared temperature limit.

- **Support rule:** the two effective coefficients are practically identifiable on calibration data, and both \({\rm RMSE}_{\rm holdout}\le\epsilon_{\rm RMSE}\) and \(|\overline{T_{\rm pred}-T_{\rm meas}}|\le\epsilon_{\rm bias}\).
- **Rejection rule:** on a valid, sufficiently informative held-out dataset, either predictive-error metric exceeds its preregistered tolerance.
- **Inconclusive:** sensitivity rank/conditioning is inadequate, parameter uncertainty is unbounded or excessive, the held-out dataset is insufficient, or tolerances were not fixed in advance.

Do not report the three physical quantities \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) as separately calibrated from these temperature trajectories. If \(C_{\rm th}\) is independently measured or fixed by a defensible independent constraint, then \(G_{\rm th}=\theta_2C_{\rm th}\) and \(\beta=\theta_1C_{\rm th}\) may be derived, with the physical bound \(0\le\beta\le1\) checked. Otherwise retain the two effective coefficients as the fitted model parameters.

Calibration and held-out runs must be independent. An analytical benchmark or successful Python test is not evidence that the physical thermal model passes H2.

### M1 — Monitor-only telemetry invariance (structural model property, not an empirical hypothesis)

If no pump command or actuation decision depends on telemetry, removing monitor-only telemetry does not enter the physical service equation. In the Phase 1 baseline, \(S=\min(Q/Q_{\rm req},1)\) contains no monitoring-availability variable. This is a structural property of the declared model and operating architecture, not an independent empirical hypothesis. The Lean theorem verifies only the encoded functional independence; it does not establish that a future physical controller is independent of telemetry.

If a later design makes actuation depend on telemetry, this invariant must be revisited and command-path availability must be modelled explicitly.

### D1 — Compound-interaction diagnostic (not a directional hypothesis)

For disturbances \(A\) and \(B\), retain the diagnostic
\[
I_{AB}=L_{AB}-L_A-L_B+L_0,
\]
where all four cumulative service deficits use matched initial conditions and the same comparison window. \(I_{AB}\) is an estimated diagnostic quantity; its sign is an experimental result, not a hypothesis that can be supported by any possible sign.

- \(I_{AB}>0\): joint deficit exceeds the additive reference.
- \(I_{AB}<0\): joint deficit is below the additive reference.
- \(I_{AB}=0\): additive reference, subject to measurement and estimation uncertainty.

Report an uncertainty interval for \(I_{AB}\). Do not claim non-additivity when that interval is compatible with zero. This interaction measure alone does not establish a network cascade; a cascade also requires a documented sequence of dependent degradation along a dependency path.

### Experimental preregistration hold point

The structure and rejection logic for H1 and H2 are now specified. Their numerical thresholds, exact setpoints, run counts, operating windows, exclusions, and uncertainty procedure must be frozen in a dated protocol after the final measurement system and safe operating envelope are approved, but before outcome data are examined.

## 5. Assumptions register

| ID | Statement | Category | Review trigger |
|---|---|---|---|
| A-001 | First system is one low-voltage DC recirculating pump loop. | Scope | Reopen if feasibility/safety review fails. |
| A-002 | Clean water and one reference density are used in the simplest baseline. | Simplifying assumption | Revisit if density variation matters. |
| A-003 | Flow and corrected pump pressure rise define hydraulic output. | Measurement definition | Requires pressure taps and calibrated flow measurement. |
| A-004 | One thermal node approximates one pump/motor temperature over a limited range. | Candidate assumption | Check against calibration residuals. |
| A-005 | A fraction beta of P_loss enters the selected thermal node, 0 <= beta <= 1. | Model assumption | Identify or reject empirically. |
| A-006 | Monitoring availability and command/actuation availability are separate. | Conceptual distinction | Revisit if automated control is designed. |
| A-007 | National grids, live OT, financial markets, and cross-border effects are excluded initially. | Scope exclusion | Only revisit in later phases with evidence. |
| A-008 | No failure probabilities or MTBF values are assigned without sourced/measured evidence. | Evidence rule | Always enforced. |

## 6. Phase 0 exit status

The bounded research object, literature map, candidate gap, hypotheses, terminology, and evidence/scope rules are documented. The pump demonstrator is selected provisionally, subject to component datasheets and safety approval.

**Status: Phase 0 research/documentary gate passed.** This does not mean hardware is approved, assembled, calibrated, or experimentally validated.
