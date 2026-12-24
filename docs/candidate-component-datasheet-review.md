# Candidate Component Datasheet Review — Recirculating Pump

**Review date:** 24 December 2026  
**Status:** desk research only; no purchase or operating approval.

## 1. Candidate examined

Davies, Craig EBP23, 12 V DC, product code **9051** (pump only).

Manufacturer product page:  
https://daviescraig.com/product/ebp23-electric-booster-pump-12v-9051/ebp23-electric-booster-pump-12v-9051

The manufacturer's current product page lists:

| Item | Published specification |
|---|---:|
| Nominal voltage | 12 V DC |
| Operating voltage | 6–18 V DC |
| Maximum current | 1.25 A |
| Maximum flow rate | 23 L/min |
| Rated flow rate at 10 kPa | 17.25 L/min |
| Maximum head pressure | 0.25 bar (25 kPa) |
| Maximum head height | 2.5 m |
| Fluid temperature | −40 °C to 120 °C |
| Burst pressure | 250 kPa |
| Hose fitment | 19 mm |
| Pump type | Brushless magnetic-drive pump |

The operating head/pressure and burst-pressure entries are different specifications. **250 kPa burst pressure must not be treated as an allowable continuous operating pressure.** The published maximum head pressure is 25 kPa.

## 2. Compatibility issue

Davies, Craig's general EWP/EBP product guidance recommends a 50% glycol-in-water coolant mixture:
https://daviescraig.com/electric-booster-pumps

The exact glycol chemistry and compatibility with a clean-water-only experiment are not established by the product page. The project's current baseline assumes clean water and a constant reference density. Therefore this pump is **not approved for selection** until the manufacturer confirms the intended fluid composition and the model is updated to use the correct density and viscosity. Do not silently substitute coolant properties with water properties.

## 3. Engineering implications if this candidate is reconsidered

- The supply, wiring, fuse, connectors, and current measurement must be selected from the exact pump/harness instructions and the approved laboratory design. The 1.25 A maximum current alone does not establish fuse or cable ratings.
- Tubing, fittings, pressure sensors, and reservoir connections require their own published working-pressure ratings and compatibility checks.
- The pump is a candidate for a closed recirculating loop, but installation orientation, priming, duty, minimum inlet conditions, and fluid requirements must be confirmed from the exact current installation instructions.
- The pump's maximum fluid-temperature rating does not establish a safe motor-surface temperature limit for the one-node thermal model.
- Its maximum flow and head figures are end-point specifications; the actual operating point must be obtained from the manufacturer's pressure–flow curve and the measured loop system curve.

## 4. Decision

**No component has been selected.** EBP23 9051 is a documented candidate, not a procurement recommendation. The unresolved coolant requirement conflicts with the current clean-water assumption, so the candidate cannot close the Phase 0/1 hardware-selection gate. Obtain written manufacturer confirmation or choose a different pump with a suitable water-compatibility statement and complete datasheet. A competent supervisor must approve the final parts and site-specific hazard assessment before construction or energising.
