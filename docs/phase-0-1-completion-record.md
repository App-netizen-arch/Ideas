## Updated completion audit — 24 December 2026

### Phase 0
The scoping review, candidate gap, hypotheses, terminology, system boundary, and demonstrator comparison are documented. The preliminary desk-based hazard register is in phase-0-preliminary-risk-assessment.md. The research/documentary and concept-risk package is complete. Laboratory-specific approval remains impossible until actual components and site context are known.

### Phase 1
The mathematical specification and Python baseline are implemented. The prototype engineering specification and calibration plan are in phase-1-prototype-engineering-specification.md. A candidate instrumentation architecture and preliminary BOM are now recorded in phase-1-candidate-instrumentation-and-bom.md. Phase 0's public price and availability screen is in phase-0-cost-and-availability-screen.md. The pump candidate is water-compatible by manufacturer specification; the instrument candidates have identified ranges/interfaces and explicit known limitations. They remain desk-screened candidates, not procurement approvals or calibration certificates.

**Formal/software verification at the current checked revision (88e69c2dd8b4c18aeafd859acf4a29b1875cf91d):** GitHub Actions Lean workflow run 51550847212 passed Lean 4.37.1 `lake build --wfail` and the explicit axiom audit. All 17 declared theorem reports were audited: seven have no axioms; the remaining ten use only Lean's standard `propext`, `Classical.choice`, and `Quot.sound`. The audit rejects `sorry`/`admit` proof placeholders and asserts that all 17 theorem reports are present. Python workflow run 51550847115 passed all 15 tests on both Python 3.11 and 3.12. The public thermal Python functions require an explicit heat-partition parameter; no uncalibrated default is assumed. These checks establish code/formal properties only, not empirical accuracy of a pump apparatus.

### Explicit non-completions
- No hardware was purchased, assembled, or energised.
- The candidate BOM is not supplier-frozen: startup current, pump connection drawing, Setra Model 230 availability/quote and pressure-line installation, comparative Honeywell FP5000 alternative configuration and common-mode characterization, 17-4 PH/Viton media compatibility, ADS1115 divider/protection and grounding, flow-sensor variant and all wetted fittings need confirmation. The Setra foreign public listings are USD 1,181.30 (RS, backorder) to USD 1,325.72 (Instrumart), arithmetically PKR 326,629–366,562 at the 24 December 2026 NBP TT selling benchmark; the cost screen is partial listing arithmetic, not a delivered Pakistan quote or total-system budget.
- No site-specific numerical safe operating envelope is approved by a competent supervisor.
- No instrument calibration was performed.
- No measured baseline dataset exists.
- No physical validation claim is made.

### Exit decision
Phase 0 is complete at the literature, scope, hypothesis, demonstrator-comparison and preliminary desk-risk documentation level. The TOPSFLO TL-B10-C12-0905 is the preferred water-compatible pump candidate, but final component selection and laboratory-specific approval remain outstanding. Phase 1's mathematical specification and Python baseline are implemented; the candidate measurement architecture is documented. The Lean build and axiom audit, and Python tests, are now green. The integrated Phase 0–1 exit gate remains open solely on the physical-engineering side: no supplier-frozen BOM, competent supervisor/site safety approval, actual assembly, calibration, or repeated measured baseline exists. Phase 2 is therefore not started.
