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
