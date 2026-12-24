## Updated completion audit — 24 December 2026

### Phase 0
The scoping review, candidate gap, hypotheses, terminology, system boundary, and demonstrator comparison are documented. The preliminary desk-based hazard register is in phase-0-preliminary-risk-assessment.md. The research/documentary and concept-risk package is complete. Laboratory-specific approval remains impossible until actual components and site context are known.

### Phase 1
The mathematical specification and Python baseline are implemented. The prototype engineering specification and calibration plan are in phase-1-prototype-engineering-specification.md. These define required channels, selection evidence, calibration checks, baseline records, and thermal parameter-identification requirements. They are design requirements, not fabricated component selections or calibration certificates.

The Lean CI now runs a warning-as-error Lake build and an explicit audit of the project theorem declarations. Earlier runs exposed real-number division, service-bound proof, Mathlib import, namespace, and axiom-audit-path errors. These have been corrected in source; the latest commit still requires its own successful build and audit before formal verification is declared. The thermal heat-partition parameter is now mandatory at the public Python API so an uncalibrated default is not mistaken for evidence.

### Explicit non-completions
- No hardware was purchased, assembled, or energised.
- No manufacturer-specific BOM or numerical operating envelope is approved.
- No instrument calibration was performed.
- No measured baseline dataset exists.
- No physical validation claim is made.

### Exit decision
Phase 0 is complete at the research/documentary and preliminary desk-risk level; laboratory-specific approval remains outstanding. A manufacturer candidate was screened, but its recommended fluid compatibility conflicts with the clean-water simplification, so no pump is selected. Phase 1 is complete at the mathematical/software/design-specification level; its integrated physical exit gate remains open. Phase 2 must not begin until the agreed gate is explicitly revised or physical evidence is obtained.
