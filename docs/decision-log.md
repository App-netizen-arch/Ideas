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
