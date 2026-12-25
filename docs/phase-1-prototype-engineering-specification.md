# Phase 1 — Prototype Engineering Specification and Calibration Plan

**Status:** design requirements defined; procurement, construction, and operation are not authorised by this document.
**Reference demonstrator:** isolated low-voltage DC recirculating clean-water pump loop.

## 1. Measurement objective
Measure pump-terminal DC voltage/current, volumetric flow, corrected pump total-pressure rise, pump/motor temperature, ambient temperature, and bulk-water temperature for fluid-property provenance. The candidate architecture uses three DS18B20 probe assemblies (pump case, ambient, bulk water), subject to authenticity and calibration checks. All channels share a documented time basis. Monitoring availability is recorded separately from command/actuation.

## 2. Functional architecture
DC supply → protected DC pump circuit → pump/motor → recirculating hydraulic loop → reservoir/return.

Measurement channels:
- DC voltage and current at pump terminals using appropriately rated calibrated instruments.
- Flow in a declared loop section.
- Differential pressure at documented inlet/outlet pressure taps, corrected for elevation and velocity terms where material.
- Pump/motor surface temperature at a repeatable documented location.
- Ambient temperature near the apparatus, outside direct motor exhaust/heat plume.
- Bulk-water temperature at a documented point, used to justify or revise the constant-density approximation.
- Logger records timestamp, channel, value, SI unit, instrument ID, calibration status, and quality flag.

The logger is observational only. It is not a protective device.

## 3. Component and instrument selection requirements

No make/model is selected until availability, datasheets, and supervisor review.

| Item | Required selection evidence |
|---|---|
| DC supply | Certified isolated commercial unit; rating compatible with pump; protection/current limiting within published specification |
| Pump/motor | Preferred candidate: TOPSFLO TL-B10-C12-0905 (12 V DC, 1.38 A rated, 9 L/min maximum flow, 5 m maximum head; manufacturer states pure-water medium). Obtain controlled datasheet and written confirmation of startup current, allowable continuous pressure, wiring/protection, ports, fluid compatibility, and exact curve/revision before procurement. The pump is not self-priming and dry running is prohibited. |
| Tubing/fittings | Water compatibility; documented internal diameter and pressure rating |
| Reservoir/containment | Stable compatible vessel with suitable capacity/freeboard and spill containment |
| Flow instrument | Range covers expected flow; accuracy/resolution and reference calibration method documented |
| Differential-pressure instrument | Range covers pump curve without overload; accuracy, zeroing, ports and compatibility documented |
| Voltage/current measurement | DC-capable and appropriately rated; calibration or documented reference check |
| Temperature sensors | Suitable range/accuracy; repeatable attachment method |
| Data acquisition | Common clock or measured clock offset; justified sample rate; raw export |
| Protection/enclosure | Component-rated protection, covered terminals, strain relief, accessible isolation; supervisor review |

Nominal ratings must be checked together with manufacturer operating curves and installation requirements.

## 4. Calibration and commissioning plan
Before any baseline run:
1. Record instrument identity, range, resolution, calibration date/status, and uncertainty.
2. Zero differential-pressure channel and check offset/drift.
3. Compare flow readings with a traceable or documented reference across the intended range.
4. Verify voltage/current channels against a suitable calibrated reference without exceeding ratings.
5. Compare temperature channels against a suitable reference at multiple points in the intended safe range.
6. Measure timestamp offsets and confirm synchronization is adequate for relevant transients.
7. Record tubing geometry, pressure-tap locations/elevations, reservoir level, fluid temperature, and ambient conditions.
8. Obtain supervisor approval of electrical, water, thermal, mechanical, and spill risks.
9. Commission only under a separately approved procedure and manufacturer limits.
10. Repeat checks after sensor relocation, plumbing changes, repair, or unexplained drift.

Calibration records include instrument/model/serial, reference ID, date, operator role, checked points, raw readings, correction, uncertainty, pass/fail criterion, and next due date. Do not invent certificates or claim traceability without evidence.

## 5. Baseline protocol
Declare prototype revision; component datasheet revisions; fluid/ambient conditions; reservoir level; pump configuration; measurement ranges/sample rates; settling criterion; run duration; stop conditions; and data-quality rules. Collect multiple independent runs after stable operation is defined. Preserve valid raw runs and document exclusions.

For synchronized samples calculate:
P_e = V I; P_h = Q Δp_p; P_loss = P_e − P_h; S = min(Q/Q_req, 1).
Do not clip negative losses or efficiencies above one; investigate boundary, sign, calibration, timing, and uncertainty.

## 6. Thermal parameter identification
Fit the temperature-observation coefficients
\[
\theta_1=\beta/C_{\rm th}\quad[\mathrm{K/J}],\qquad
\theta_2=G_{\rm th}/C_{\rm th}\quad[\mathrm{s^{-1}}]
\]
directly from calibration temperature trajectories using measured \(P_{\rm loss}(t)\) and \(T_a(t)\). Do not fit \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) as three independent free parameters to temperature-only data.

- Use informative transient runs and sufficiently varied loss-power/ambient inputs. A steady-state equilibrium alone generally identifies only \(\theta_1/\theta_2\), not both coefficients separately.
- Fit the integrated ODE/temperature trajectories rather than noisy pointwise numerical derivatives where practicable.
- Report the sensitivity/information-matrix rank and conditioning, parameter intervals/covariance/correlation, residual structure, sensitivity to initial guesses, and alternative-model fit.
- Keep independent runs for held-out validation. H2 is inconclusive for a two-parameter fit if practical identifiability is inadequate or the held-out data are insufficient.
- Retain \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) as unresolved physical quantities unless one independent scalar constraint is measured or justified. If \(C_{\rm th}\) is independently known, derive \(G_{\rm th}=\theta_2C_{\rm th}\) and \(\beta=\theta_1C_{\rm th}\), and verify \(0\le\beta\le1\). Otherwise report only \(\theta_1,\theta_2\).

## 7. Data and uncertainty
Preserve raw data unchanged in CSV or another documented open format. Each row includes UTC timestamp, run ID, channel, value, SI unit, instrument ID, calibration reference, and quality flag. Store metadata using repository schemas. Report uncertainty for derived powers and efficiency, accounting for correlated measurements where relevant.

## 8. Candidate instrumentation and BOM

The detailed candidate architecture and preliminary bill of materials are in `phase-1-candidate-instrumentation-and-bom.md`. The current candidates are TOPSFLO TL-B10-C12-0905 pump, Setra Model 230 true wet/wet differential transmitter (0–10 psid), ADS1115 low-rate ADC with Raspberry Pi Pico 2 interface (MCC USB-1608FS-Plus retained as a higher-end alternative), Adafruit INA260 breakout, YF-S201 flow sensor, and three DS18B20 temperature probes. The Honeywell FP5000 configuration NDW1KF,1AK,2AN,5A,6M,7BA is a valid wet/wet differential alternative according to manufacturer datasheet 008927 Issue 4. It is not the preferred quote candidate because its stated zero effect under common-mode line pressure is larger than the Setra Model 230's; see pressure-transducer-candidate-review.md. The candidates are not a frozen purchase list; supplier confirmation, exact port/fitting selection, ADS1115 input scaling/protection, calibration, signal integrity, and supervisor approval remain necessary. See `pressure-transducer-candidate-review.md` for DP sensor specifications and `phase-0-cost-and-availability-screen.md` for price evidence. The Setra sensor is a major import-cost gate.

## 9. Approval boundary
This document completes design-level requirements for instrumentation and calibration evidence. It does not select hardware, establish numerical safe limits, certify the apparatus, or authorise construction. The physical Phase 1 gate remains open until exact components are selected, a competent supervisor approves the site-specific assessment/procedure, and calibrated repeated baseline measurements are collected.
