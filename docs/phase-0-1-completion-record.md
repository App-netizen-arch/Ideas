# Phase 0–1 completion and independent-review response

**Repository:** App-netizen-arch/Ideas  
**Pull request:** #1 — open and unmerged  
**Branch:** \`research/phase-0-1-foundations\`  
**Revision recorded before this review response:** \`bd9511031f77db63a91f31fa9e4f56cf0edb306c\`

## Phase 0 — foundations

The focused scoping review, literature map, candidate research gap, six research questions, assumptions register, glossary, and demonstrator comparison are documented. The literature review is explicitly non-exhaustive and makes no first-of-its-kind claim.

The independent review correctly identified that the earlier H1–H4 register did not contain four falsifiable empirical hypotheses. The register has been revised:
- H1 now has a primary endpoint (steady-state flow under two declared DC voltage setpoints), a predeclared minimum relevant effect, and support/rejection/inconclusive rules.
- H2 now tests held-out predictive adequacy of the one-node thermal model, with separate calibration and held-out data and predeclared RMSE/bias tolerances.
- Monitor-only telemetry invariance is classified as a structural model property, not an independent empirical hypothesis.
- The compound interaction \(I_{AB}\) is retained as a diagnostic whose sign and uncertainty are experimental results, not as a hypothesis that permits every possible outcome.

The exact numerical thresholds and experimental settings for H1/H2 remain a preregistration hold point until the instruments and operating limits are fixed. The scoping/documentary gate is passed; publication-level novelty is not established by this focused review.

## Phase 1 — mathematical and software baseline

The low-voltage DC pump-loop boundary, dimensional variable register, electrical input, hydraulic output, Darcy–Weisbach system-loss representation, quasi-steady non-hydraulic residual, candidate lumped thermal balance, normalized flow service, and cumulative service deficit are specified.

The residual \(P_{\rm loss}=P_e-P_h\) is explicitly not a direct calorimetric measurement. The candidate thermal parameters require calibration. The Python implementation and Lean formalization verify the encoded mathematical/software properties; they do not establish empirical accuracy for a real pump.

The independent review also identified missing precision in the availability notation and crosswalk. The system specification and glossary now define \(c_m\) as a finite-window valid-telemetry ratio and \(c_a\) as a finite-window verified-command success ratio. Zero-denominator windows are N/A. In the current manually operated, logger-only baseline, \(c_a\) is N/A. The older programme symbols are explicitly mapped to, or distinguished from, Phase 1 quantities.

The current component-path rule is deterministic functional-availability logic, not a probabilistic reliability model. The roadmap now states that failure probabilities, MTBF, and system reliability require a separately justified stochastic model and failure/lifetime evidence.

## Verification evidence on the pre-review-response code revision

At \`bd9511031f77db63a91f31fa9e4f56cf0edb306c\`, the following GitHub Actions workflows completed successfully:
- Python workflow run \`51551285799\`: Python 3.11 and 3.12 jobs succeeded; the recorded suite contains 15 tests per environment.
- Lean workflow run \`51551285785\`: Lean 4.37.1 / Mathlib 4.37.1 build and explicit axiom audit succeeded. All 17 project theorem declarations were audited; seven report no axioms and ten use only the standard \`propext\`, \`Classical.choice\`, and \`Quot.sound\` axioms. The audit rejects \`sorry\` and \`admit\` placeholders.

These CI results are tied to the stated code revision. Documentation-only review corrections do not change the Python or Lean source; post-correction workflow status is recorded separately in the pull request and repository Actions.

## Explicit non-completions

- No hardware was purchased, assembled, pressurised, or energised.
- The candidate BOM is not supplier-frozen and is not an approved procurement list.
- No competent supervisor has approved a site-specific numerical operating envelope or construction procedure.
- No instrument calibration was performed.
- No measured baseline dataset exists.
- No empirical validation of the physical pump model is claimed.
- Phase 2 has not started.

## Exit decision

The Phase 0 scoping/documentary gate and Phase 1 mathematical/software verification milestone are passed within the stated limits. The numerical experiment preregistration, physical engineering approval, procurement, construction, calibration, and repeated measured baseline remain open gates. The integrated physical Phase 1 exit gate is therefore not passed.