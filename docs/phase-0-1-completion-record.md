# Phase 0–1 mathematical–physics completion and review-response record

**Repository:** App-netizen-arch/Ideas  
**Pull request:** #1 — open and unmerged  
**Branch:** \`research/phase-0-1-foundations\`  
**Verified executable-code revision:** \`ad805142ddc013a6f78a40e0d810db44f2700d75\`

## Latest CI verification — 25 December 2026

The corrected Python and Lean source at the verified revision above passed these GitHub Actions workflows:

- **Python run \`51729162148\`:** 16 tests passed on Python 3.11 and 16 tests passed on Python 3.12.
- **Lean run \`51729162142\`:** Lean 4.37.1 / Mathlib 4.37.1 build passed with \`lake build --wfail\`. The explicit axiom audit checked all 23 project theorem declarations. Nine declarations report no axioms; the remaining fourteen use only Lean's standard \`propext\`, \`Classical.choice\`, and \`Quot.sound\`. The audit also rejects \`sorry\` and \`admit\` proof placeholders.

The executable correction and these checks concern the mathematical–physics thermal model, its Python realization, and its Lean formalization. The workflow results are tied to revision \`ad805142ddc013a6f78a40e0d810db44f2700d75\`; subsequent completion-record / decision-log updates do not alter the verified source.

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

## Mathematical correction

The model is written in identifiable coordinates:
\[
\dot T_p=\theta_1P_{\rm loss}-\theta_2(T_p-T_a),
\qquad \theta_1\ge0,\quad\theta_2>0.
\]
The constant-input equilibrium is \(T_\infty=T_a+(\theta_1/\theta_2)P_{\rm loss}\), and the decay time constant is \(\tau=1/\theta_2\).

H2 requires direct fitting of \(\theta_1,\theta_2\), independent held-out prediction, and a practical-identifiability check using the rank/conditioning and uncertainty of the sensitivity/information matrix. It warns that equilibrium-only data generally identify only \(\theta_1/\theta_2\); informative transient data are needed to estimate both coefficients.

The physical quantities \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) are not reported as separately calibrated from temperature alone. If \(C_{\rm th}\) is independently measured or constrained, the other two may be derived as \(G_{\rm th}=\theta_2C_{\rm th}\) and \(\beta=\theta_1C_{\rm th}\), subject to the physical bound on beta.

## Implementation and formalization

- Python thermal functions accept \(\theta_1,\theta_2\) directly.
- A conversion helper maps an independently established physical triplet to effective coefficients for forward prediction only; it is not a temperature-only estimator.
- Python tests include the two parameter sets from the review and verify that their predicted temperature trajectories are identical.
- The dimension audit includes K/J for \(\theta_1\) and 1/s for \(\theta_2\).
- Lean proves the exact reparameterization identity, invariance of both effective coefficients under common scaling, and invariance of the full thermal-rate function under that scaling.
- The axiom audit was expanded to 23 theorem declarations and passed on the verified revision.

## Scope and limitations

This record concerns only the mathematical–physics model and its Python/Lean representation. It does not claim empirical thermal calibration, physical validation, or a completed coupled 3C theory. The one-node thermal model remains a candidate approximation whose predictive adequacy must be tested against held-out observations. Practical identifiability is a data-design and inference question in addition to structural identifiability.

**Disposition:** the reviewer’s structural-identifiability finding has been corrected in the model, parameter register, Python API, Lean proofs, and H2 specification. The mathematical/software checks pass on the stated revision. No physical-model or equipment work is included in this correction.