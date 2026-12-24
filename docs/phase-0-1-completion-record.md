## Updated completion audit — 24 December 2026

### Phase 0
The scoping review, candidate gap, hypotheses, terminology, system boundary, and demonstrator comparison are documented. The preliminary desk-based hazard register is in phase-0-preliminary-risk-assessment.md. The research/documentary and concept-risk package is complete. Laboratory-specific approval remains impossible until actual components and site context are known.

### Phase 1
The mathematical specification and Python baseline are implemented. The prototype engineering specification and calibration plan are in phase-1-prototype-engineering-specification.md. A candidate instrumentation architecture and preliminary BOM are now recorded in phase-1-candidate-instrumentation-and-bom.md. Phase 0's public price and availability screen is in phase-0-cost-and-availability-screen.md. The pump candidate is water-compatible by manufacturer specification; the instrument candidates have identified ranges/interfaces and explicit known limitations. They remain desk-screened candidates, not procurement approvals or calibration certificates.

The Lean CI now runs a warning-as-error Lake build and an explicit audit of the project theorem declarations. Earlier runs exposed real-number division, service-bound proof, Mathlib import, namespace, and axiom-audit-path errors. These have been corrected in source; the latest commit still requires its own successful build and audit before formal verification is declared. The thermal heat-partition parameter is now mandatory at the public Python API so an uncalibrated default is not mistaken for evidence.

### Explicit non-completions
- No hardware was purchased, assembled, or energised.
- The candidate BOM is not supplier-frozen: startup current, pump connection drawing, FP5000 order configuration/line-pressure effects, ADS1115 divider/protection and grounding, flow-sensor variant and all wetted fittings need confirmation. The cost screen is a partial component listing, not a total-system budget or supplier quotation.
- No site-specific numerical safe operating envelope is approved by a competent supervisor.
- No instrument calibration was performed.
- No measured baseline dataset exists.
- No physical validation claim is made.

### Exit decision
Phase 0 is complete at the literature, scope, hypothesis, demonstrator-comparison and preliminary desk-risk documentation level. The TOPSFLO TL-B10-C12-0905 is the preferred water-compatible pump candidate, but final component selection and laboratory-specific approval remain outstanding. Phase 1's mathematical specification and Python baseline are implemented; the candidate measurement architecture is documented. The Lean build/axiom audit and supplier/supervisor approval still gate closure. The integrated Phase 0–1 exit gate is not passed, so Phase 2 remains not started.
