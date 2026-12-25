# Candidate Component Datasheet Review — Recirculating Pump

**Review date:** 24 December 2026  
**Status:** desk-based screening. The preferred candidate is not purchased, received, inspected, or approved for use.

## 1. Preferred water-compatible candidate

**Manufacturer:** Changsha TOPS Industry & Technology Co., Ltd. (TOPSFLO)  
**Product family:** TL-B10 brushless DC centrifugal water pump  
**Candidate code:** **TL-B10-C12-0905** (12 V variant)

Official product page: https://www.topsflo.com/brushless-dc-pump/brushless-dc-pump.html  
Manufacturer performance-curve image: https://www.topsflo.com/d/pic/tl-b-series/b10.png

The manufacturer identifies pure water as the pump medium, describes all wetted materials as FDA-approved, and lists continuous-duty operation. The TL-B10 product table identifies the C12-0905 variant as 12 V DC, 1.38 A rated current, 9 L/min maximum water flow, and 5 m maximum water head. The manufacturer also says the pump is not self-priming and must not run dry.

| Property | Manufacturer-published information |
|---|---:|
| Candidate model | TL-B10-C12-0905 |
| Rated voltage | 12 V DC |
| Rated current | 1.38 A |
| Maximum water flow | 9 L/min |
| Maximum static head | 5 m |
| Liquid medium | Pure water |
| Working-voltage range (TL-B10 series) | 6–18 V for 12 V series |
| Working mode | Continuous |
| Pump type | Brushless DC centrifugal, magnetic drive |
| Important operating restriction | Not self-priming; dry running prohibited |
| Curve | Manufacturer image linked above |

The curve is manufacturer-published for the TL-B10-C12-0905 variant. Its axes show flow against head; the endpoints are not a single operating point. The pump operating point must be computed from the actual system curve and checked against the full-resolution manufacturer curve or written supplier data. Do not assume 9 L/min and 5 m occur simultaneously.

A derived nominal electrical product (12\,V\times1.38\,A=16.56\,W) is only a rating-based estimate from nominal voltage and listed current, not a separately published guaranteed steady input power or startup current.

## 2. Alternate screened and rejected candidate

**Davies, Craig EBP23, product code 9051**  
Official product page: https://daviescraig.com/product/ebp23-electric-booster-pump-12v-9051/ebp23-electric-booster-pump-12v-9051

This candidate lists 12 V nominal operation, 6–18 V operating range, 1.25 A maximum current, up to 23 L/min, 17.25 L/min at 10 kPa, maximum head pressure 25 kPa, and 19 mm hose fitment. However, the manufacturer's general EBP guidance recommends a 50% glycol/water coolant mixture. That conflicts with the project's clean-water baseline unless the manufacturer confirms pure-water compatibility and the model's fluid-property assumptions are revised. It is therefore not preferred for the current clean-water model. Its 250 kPa burst-pressure figure must not be interpreted as an allowable continuous working pressure.

## 3. Outstanding supplier and engineering confirmations

Before the TL-B10-C12-0905 candidate can be frozen into a procurement BOM, obtain the current controlled datasheet and written supplier confirmation of:

1. Exact wetted-material/chemical compatibility for the intended clean water and any additives.
2. Maximum continuous working pressure at inlet/outlet and permissible pressure transients.
3. Startup/inrush current, recommended supply rating, overcurrent protection, polarity, and wiring/harness details.
4. Port geometry, connection type, hose compatibility, mounting orientation, flooded-suction/priming requirements, and minimum inlet conditions.
5. Whether the supplied production revision exactly matches the published curve and specifications.
6. Availability, warranty, and supplier traceability for the exact candidate code.

The current published page does not provide all of these. The nominal 1.38 A current must not be used alone to choose a fuse, cable, connector, or current-limit setting.

## 4. Selection decision

The **pump-loop concept is retained**. The TL-B10-C12-0905 is the preferred *candidate* because the manufacturer documents pure-water service and supplies a variant-specific flow/head curve. It is not yet a final selected component. No numerical safe operating envelope or build permission follows from this desk review.

No pump, supply, fuse, pressure sensor, flow sensor, tubing, or reservoir has been purchased or physically tested. A competent laboratory supervisor must review the exact controlled datasheets, complete parts list, electrical/water separation, containment, and local risk assessment before construction or energising.
