# Phase 0–1 mathematical–physics completion and review-response record

**Repository:** App-netizen-arch/Ideas  
**Pull request:** #1 — open and unmerged  
**Branch:** \`research/phase-0-1-foundations\`  
**Pre-correction revision:** \`87aa824b42d9ec653911213a5e820b0b1014308e\`

## Latest pre-correction verification

The 25 December 2026 GitHub Actions runs were checked:
- Python run \`51722092163\`: Python 3.11 and 3.12 jobs succeeded; each log reports 15 tests passed.
- Lean run \`51722092216\`: Lean 4.37.1 / Mathlib 4.37.1 build and the 17-theorem axiom audit succeeded. The audit reports seven declarations without axioms and ten using only \`propext\`, \`Classical.choice\`, and \`Quot.sound\`.

These runs verify the pre-correction executable source at revision \`87aa824b42d9ec653911213a5e820b0b1014308e\`.

## Independent-review finding: structural thermal identifiability

The review correctly identified that temperature trajectories do not generally identify \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) individually. The equation
\[
C_{\rm th}\dot T_p=\beta P_{\rm loss}-G_{\rm th}(T_p-T_a)
\]
depends on the two ratios
\[
\theta_1=\beta/C_{\rm th},\qquad \theta_2=G_{\rm th}/C_{\rm th}.
\]
A common positive scaling of all three physical parameters leaves both ratios and the complete temperature ODE unchanged, provided the physical bounds remain satisfied.

## Mathematical correction applied

The model is now written in identifiable coordinates:
\[
\dot T_p=\theta_1P_{\rm loss}-\theta_2(T_p-T_a),
\qquad \theta_1\ge0,\quad\theta_2>0.
\]
The constant-input equilibrium is \(T_\infty=T_a+(\theta_1/\theta_2)P_{\rm loss}\), and the decay time constant is \(\tau=1/\theta_2\).

H2 now requires direct fitting of \(\theta_1,\theta_2\), independent held-out prediction, and a practical-identifiability check using the rank/conditioning and uncertainty of the sensitivity/information matrix. It warns that equilibrium-only data generally identify only \(\theta_1/\theta_2\); informative transient data are needed to estimate both coefficients.

The physical quantities \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) are not reported as separately calibrated from temperature alone. If \(C_{\rm th}\) is independently measured or constrained, the other two may be derived as \(G_{\rm th}=\theta_2C_{\rm th}\) and \(\beta=\theta_1C_{\rm th}\), subject to the physical bound on beta.

## Implementation changes

- Python thermal functions now accept \(\theta_1,\theta_2\) directly.
- A conversion helper maps an independently established physical triplet to effective coefficients for forward prediction only; it is explicitly not a temperature-only estimator.
- Python tests include the two parameter sets from the review and verify that their predicted temperature trajectories are identical.
- The dimension audit now includes K/J for \(\theta_1\) and 1/s for \(\theta_2\).
- Lean formalization now includes the new dimensions, the exact reparameterization identity, and scaling invariance of both identifiable ratios.
- The Lean axiom audit's expected declaration count has been updated accordingly.

## Scope and limitations

This record concerns only the mathematical–physics model and its Python/Lean representation. It does not claim empirical thermal calibration, physical validation, or a completed coupled 3C theory. The exact-input thermal model remains a candidate lumped approximation whose adequacy must be tested against held-out observations. Practical identifiability is a data-design and inference question in addition to structural identifiability.

The correction is committed to the PR branch. The new Python and Lean CI results must be checked at the resulting branch head before the mathematical–physics correction is marked fully verified.