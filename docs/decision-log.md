# Research Decision Log

Record decisions that affect the shared system definition, mathematical model, Python implementation, physical demonstrator, or research claims.

New decisions should be appended with date, rationale, affected files, and review status. Do not silently overwrite earlier decisions.

## Initial decisions — 2026-12-23

### D-001 — Three-division structure

**Decision:** The programme is divided into (1) Mathematical–Physics, (2) Computational, and (3) Physical Model research.

**Rationale:** The mathematical work defines the model, Python implements and tests it, and the physical demonstrator provides bounded experimental evidence.

**Status:** Accepted as programme structure.

### D-002 — Python-only computational implementation

**Decision:** Python is the sole programming language for research computation, numerical simulation, data processing, tests, and experiment analysis in this repository.

**Rationale:** A single implementation language reduces complexity and supports reproducible scientific workflows.

**Status:** Accepted.

### D-003 — Provisional physical demonstrator

**Decision:** A small low-voltage water-pumping utility system is the provisional prototype. It must be compared against alternatives during Phase 0 before final selection.

**Rationale:** It can provide measurable energy input, flow/service output, temperature, and control/telemetry behaviour at small scale.

**Status:** Provisional; Phase 0 review required.

### D-004 — Eight-phase roadmap

**Decision:** Use Phases 0–7: foundations; system/baseline; coupling; cascading dynamics; recovery; industrial/economic extension; validation; synthesis/release.

**Status:** Accepted as planning structure.

### D-005 — Safe control-fault representation

**Decision:** Control/communication disturbances are represented using benign, isolated mechanisms such as missing or delayed telemetry, sensor disconnection, and synthetic invalid readings. No live infrastructure or third-party system is tested.

**Status:** Accepted safety boundary.

## Future decision template

### D-XXX — [Short title]

- **Date:**
- **Decision:**
- **Rationale:**
- **Evidence considered:**
- **Affected documents/code/data:**
- **Alternatives considered:**
- **Risks and limitations:**
- **Status:** Proposed / Accepted / Rejected / Superseded
- **Review trigger:**


## Phase 0–1 decisions — 2026-12-24

### D-006 — Candidate gap, not broad novelty
Do not claim three-domain infrastructure coupling is itself new. The candidate applied-method contribution is a reproducible pump-loop baseline separating electrical, hydraulic, thermal, and telemetry/command variables, followed by matched disturbance comparisons. Evidence: phase-0-literature-review.md. Status: accepted for Phases 0–1; widen novelty search before publication.

### D-007 — Provisional demonstrator
Select one low-voltage DC recirculating water-pump loop. Rationale: independently measurable flow, head, DC input, and temperature. Exact components and numerical limits remain unselected.

### D-008 — Observability versus command authority
Monitoring/telemetry c_m and command/actuation c_a are distinct. A monitor-only outage does not itself reduce physical service. Revisit if automated control is designed.

### D-009 — Baseline equations
Use P_e=VI, P_h=Q delta-p, P_loss=P_e-P_h, and a candidate one-node thermal balance. Thermal parameters require calibration.

### D-010 — Python baseline
Implement electrical, hydraulic, thermal, service, and SI-dimension functions with analytical/numerical benchmarks. Local tests: 15 passed; PR CI is the remote check.

### D-011 — Lean 4 scope
Formalize SI dimension identities, elementary power/efficiency bounds, service/deficit bounds, thermal equilibrium identity, and monitor-only invariance. Kernel compilation awaits CI.

### D-012 — Physical construction hold
No numerical safety envelope, hardware approval, assembly, or energising until exact parts/datasheets and a supervised component-specific safety procedure are reviewed.


### D-013 — Candidate instrument architecture (provisional)

- **Date:** 2026-12-24
- **Decision:** Record TOPSFLO TL-B10-C12-0905 as the preferred water-compatible pump candidate; screen Setra Model 230 (0–10 psid) as the wet/wet differential-pressure candidate, ADS1115/Pico 2 as the low-cost acquisition path, MCC USB-1608FS-Plus as an alternative, plus INA260, YF-S201 and DS18B20.
- **Rationale:** The candidate system keeps hydraulic, electrical, thermal and monitoring measurements separable, and offers a path to record them through Python.
- **Evidence considered:** docs/candidate-component-datasheet-review.md; docs/phase-1-candidate-instrumentation-and-bom.md; manufacturer pages/datasheets linked therein.
- **Risks and limitations:** Setra order/availability and landed cost, 17-4 PH/Viton media compatibility, line-pressure/thermal uncertainty, YF-S201 vendor/accuracy variation, INA260 non-isolation and transient sensitivity, ADS1115 input protection, Pico 5 V logic-level conversion, pump start current and fitting compatibility require supplier/supervisor resolution.
- **Status:** Provisional candidate architecture, not approved BOM.
- **Review trigger:** Controlled datasheet and supplier confirmation; completed instrument compatibility/uncertainty review; supervisor approval.


### D-014 — Phase 0–1 software/formal verification result

- **Date:** 2026-12-24
- **Evidence:** Python workflow run 51549026710 passed 15 tests on Python 3.11 and 3.12. Lean workflow run 51549026698 passed Lean 4.37.1 `lake build --wfail` and audited all 17 theorem declarations; only standard Lean axioms were reported.
- **Decision:** Mark mathematical/software verification as passed at the tested revision. Do not equate it with physical validation or safety approval.
- **Open gate:** supplier-frozen parts list, competent supervisor/site risk approval, assembly, sensor calibration, and repeated measured baseline remain incomplete. Phase 2 remains not started under the integrated roadmap gate.


### D-015 — Differential-pressure instrument comparison correction

- **Date:** 2026-12-24
- **Correction:** The Honeywell FP5000 is capable of wet/wet differential pressure. Manufacturer datasheet 008927 Issue 4 explicitly lists differential ranges and the NDW differential wet/wet type. The previously added statement that the FP5000 does not support wet/wet differential measurement was incorrect and has been withdrawn.
- **Comparison:** Retain Setra Model 230, MPN 2301010PD2F2DB, as the preferred quotation candidate because its stated line-pressure zero effect is substantially smaller; retain Honeywell FP5000 configuration NDW1KF,1AK,2AN,5A,6M,7BA as a valid alternative subject to common-mode-pressure characterization.
- **Evidence:** docs/pressure-transducer-candidate-review.md; Setra SSP-230 Rev. K; Honeywell 008927 Issue 4; RS and Instrumart public price listings.
- **Status:** No sensor purchased, installed, or calibrated. Supplier confirmation and site-specific safety review remain mandatory.


### D-016 — Final Phase 0–1 CI re-verification after instrument-document correction

- **Date:** 2026-12-24
- **Verified branch head:** `88e69c2dd8b4c18aeafd859acf4a29b1875cf91d`.
- **Python evidence:** GitHub Actions run `51550847115` passed all 15 tests on Python 3.11 and Python 3.12.
- **Lean evidence:** GitHub Actions run `51550847212` passed `lake build --wfail` and the explicit axiom audit. All 17 project theorem declarations were audited; seven have no axioms and ten use only `propext`, `Classical.choice`, and `Quot.sound`. No `sorry` or `admit` proof placeholders were accepted.
- **Decision:** Mathematical/software Phase 1 verification is passed at this repository revision. The Honeywell FP5000 NDW wet/wet configuration is retained as a valid alternative to the Setra Model 230; neither candidate is purchased or approved for operation.
- **Open physical gate:** exact supplier-confirmed parts, supervisor/site-specific hazard review, approved safe operating envelope, construction, calibration, synchronization and repeated measured baseline remain incomplete. Phase 2 remains not started.


### D-017 — Independent review corrections: hypotheses, notation, and availability

- **Date:** 2026-12-25
- **Review basis:** Independent mathematical–physics review of PR #1, including the current review branch rather than the older `main` scaffold.
- **Decision:** Replace the earlier non-falsifiable H1–H4 wording with two empirical hypotheses and two separately classified items. H1 tests a detectable steady-flow response to two preregistered DC voltage setpoints, with an equivalence interval and explicit rejection/inconclusive rules. H2 tests held-out predictive adequacy of the one-node thermal model, using calibration-only parameter fitting and preregistered RMSE/bias tolerances. The telemetry-only invariance is M1, a structural model property. The compound interaction `I_{AB}` is D1, a diagnostic whose value and uncertainty are reported without assuming a sign.
- **Additional corrections:** Add a general-to-Phase-1 notation crosswalk; define `c_m` and `c_a` as finite-window observed functional-availability ratios with explicit denominator-zero handling; mark `c_a` N/A for the manual logger-only baseline; distinguish deterministic functional availability from probability-based reliability.
- **Rationale:** These corrections resolve the documented review findings without inventing physical measurements, changing the Phase 1 governing equations, or claiming a validated coupled theory.
- **Affected files:** `docs/phase-0-literature-review.md`, `docs/glossary.md`, `docs/mathematical-physics-plan.md`, `docs/phase-1-system-specification.md`, `docs/research-roadmap.md`, `docs/phase-0-1-completion-record.md`, `data/metadata/parameter-register.csv`, and `README.md`.
- **Status:** Applied to the review branch; numerical experiment thresholds remain a preregistration hold point.

### D-018 — Current-head CI evidence before documentation review corrections

- **Date:** 2026-12-25
- **Revision:** `bd9511031f77db63a91f31fa9e4f56cf0edb306c`.
- **Python:** Actions run `51551285799`; Python 3.11 and 3.12 jobs succeeded, with 15 tests in each environment.
- **Lean:** Actions run `51551285785`; Lean 4.37.1 build and the 17-declaration axiom audit succeeded.
- **Qualification:** These checks are for the code revision above. The subsequent corrections in D-017 are documentation and metadata edits; their resulting commit and workflow state must be checked separately before the PR is considered ready to merge.


### D-019 — Thermal parameter structural identifiability correction

- **Date:** 2026-12-25
- **Review finding:** Temperature-only trajectories for \(C_{\rm th}\dot T_p=\beta P_{\rm loss}-G_{\rm th}(T_p-T_a)\) identify the combinations \(\theta_1=\beta/C_{\rm th}\) and \(\theta_2=G_{\rm th}/C_{\rm th}\), not the three physical parameters separately in general.
- **Decision:** Use \(\dot T_p=\theta_1P_{\rm loss}-\theta_2(T_p-T_a)\) as the calibrated observation model. Fit the two effective coefficients directly. Retain \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) as physical interpretation parameters; derive individual values only if an independent measurement/constraint (for example, \(C_{\rm th}\)) is available.
- **Practical identifiability:** Require transient calibration data, sufficient input variation, and a rank/conditioning plus uncertainty report for the two-parameter sensitivity/information matrix. Equilibrium-only observations generally identify only \(\theta_1/\theta_2\).
- **Affected mathematical/software files:** \`docs/phase-0-literature-review.md\`, \`docs/phase-1-system-specification.md\`, \`docs/glossary.md\`, \`docs/mathematical-physics-plan.md\`, \`docs/python-architecture-phase-0-1.md\`, \`data/metadata/parameter-register.csv\`, \`src/threec/thermal.py\`, \`src/threec/units.py\`, \`tests/test_phase01.py\`, \`formalization/ThreeC.lean\`, \`formalization/AxiomAudit.lean\`, and \`.github/workflows/lean.yml\`.
- **Status:** Applied to the mathematical–physics specification and code; final CI verification pending.


### D-020 — CI verification of identifiable thermal-coordinate correction

- **Date:** 2026-12-25
- **Verified executable-code revision:** \`ad805142ddc013a6f78a40e0d810db44f2700d75\`.
- **Python Actions:** run \`51729162148\`; 16/16 tests passed on Python 3.11 and 16/16 passed on Python 3.12.
- **Lean Actions:** run \`51729162142\`; Lean 4.37.1 \`lake build --wfail\` passed and all 23 project theorem declarations were audited. Nine declare no axioms; fourteen use only \`propext\`, \`Classical.choice\`, and \`Quot.sound\`. No \`sorry\` or \`admit\` placeholders were accepted.
- **Decision:** mark the structural thermal reparameterization and its Python/Lean implementation verified at the stated revision. H2 must still be tested against informative experimental data; software tests do not validate the thermal approximation empirically.
- **Status:** CI verified for the mathematical–physics code revision. PR #1 remains open and unmerged.


### D-021 — Align calibration plan and project-status documentation after thermal reparameterization

- **Date:** 2026-12-25
- **Decision:** Update the engineering calibration plan to fit theta_1 = beta/C_th and theta_2 = G_th/C_th directly. Require informative transients, sufficient input variation, trajectory fitting, sensitivity/information-matrix rank and conditioning, uncertainty reporting, and independent held-out runs. Do not separately estimate C_th, G_th, and beta from temperature-only data. Derive individual physical values only when an independent constraint is available.
- **Additional documentation correction:** Align the README and computational plan with the implemented Phase 1 baseline and the verified 16-test Python suite; clearly distinguish the implemented component-level baseline from the not-yet-implemented coupled/cascade model.
- **Affected files:** docs/phase-1-prototype-engineering-specification.md, README.md, and docs/python-computational-plan.md.
- **Verification boundary:** These are documentation updates. The executable Python/Lean source remains the version verified at ad805142ddc013a6f78a40e0d810db44f2700d75; GitHub Actions runs 51729162148 and 51729162142 passed. The PR follow-up run at 9bc12e59b870afe7b985208955c12accd27bba92 also completed successfully.
- **Status:** Applied to the Phase 0–1 review branch. PR #1 remains open and unmerged.
