# Pressure Measurement — Candidate Review and Comparative Selection

**Review date:** 24 December 2026  
**Status:** desk-based engineering comparison for supplier quotation. No transmitter has been purchased, installed, pressurised, or calibrated.

## 1. Measurement requirement and range screen

The pump hydraulic output requires the total-pressure rise across the pump, not a single outlet gauge-pressure reading. The pressure instrument must accept liquid at both ports (wet/wet differential), tolerate the common-mode line pressure, cover the pump's operating differential range with margin, and provide a signal that can be synchronized with flow and DC electrical power.

The preferred pump candidate, TOPSFLO TL-B10-C12-0905, lists a maximum static head of 5 m. At reference water density 1,000 kg/m³ and g = 9.80665 m/s² this is approximately 49.0 kPa or 7.11 psi. This is only a range-screen calculation: it does not mean the pump delivers 5 m head at 9 L/min. The actual operating point is determined by pump and system curves.

## 2. Preferred quotation candidate — Setra Model 230

**Candidate MPN:** 2301010PD2F2DB  
**Listing:** RS stock number 74957988. The RS listing describes the item as a Model 230, 10D, 5 V, Viton configuration and displayed USD 1,181.30, out of stock/backorder at the time of review. The controlled manufacturer/supplier order confirmation must still verify the exact configuration and production revision.

| Property | Manufacturer/listing information |
|---|---:|
| Measurement type | True wet-to-wet differential pressure; single diaphragm |
| Differential span | 0–10 psid = 68.95 kPa |
| Pump head screen | 7.11 psi at 5 m water head; nominal span margin 2.89 psi (19.9 kPa) |
| Accuracy at constant temperature | ±0.25% FS (RSS) |
| Response time | 30–50 ms |
| Maximum line pressure | 350 psig |
| Proof pressure, 0–10 psid unidirectional | High side 100 psi; low side 25 psi |
| Line-pressure effect on zero | ±0.004% FS per psig |
| Operating temperature | −18 to +80 °C |
| Compensated temperature | −1 to +65 °C |
| Thermal zero/span shift | 1.8% FS per 50 °C |
| Wetted sensor material | 17-4 PH stainless steel |
| Seal material | Viton standard |
| Process ports | 1/4-18 NPT female |
| Voltage output | Nominal 0–5 VDC; manufacturer states zero and span factory endpoints within ±25 mV for the 5 VDC output; confirm exact MPN option on controlled order record |
| Voltage-output supply | 9–30 VDC |
| Output impedance | 100 Ω |
| Manifold option | Optional 3- or 5-valve brass manifold |

At 10 psid full scale, ±0.25% FS is ±0.025 psi, approximately ±172 Pa, at constant temperature. At a 50 psig common-mode line pressure, the stated zero shift is ±0.2% FS (about ±138 Pa). The actual line-pressure correction must use the measured common-mode pressure and the exact delivered sensor's calibration.

The 350 psig maximum line-pressure value is not a differential-pressure working setpoint. The high-side and low-side proof-pressure ratings are separate overload ratings and are not continuous working-pressure permissions. The manifold and isolation/equalization arrangement must follow the supplied installation instructions. Tubing, adapters, valves and pump connections need their own pressure ratings.

The manufacturer specifies pressure media compatible with 17-4 PH stainless steel and Viton seals. Confirm the exact water chemistry and any cleaning agents/additives before procurement. Avoid additives pending that confirmation.

## 3. Valid alternative — Honeywell FP5000, 100 kPa wet/wet configuration

**Configuration under review:** `NDW1KF,1AK,2AN,5A,6M,7BA`.

This configuration **is** a valid differential wet/wet FP5000 configuration in Honeywell datasheet 008927, Issue 4. The official UK-hosted Issue 4 copy explicitly lists NDW as Differential, wet/wet and includes a 100 kPa range; one other regional-hosted copy presents a shortened type-code table without NDW. For procurement, use the exact UK Issue 4 code table as the desk-screen source but require written Honeywell/distributor acceptance of the exact order code. The earlier claim that the FP5000 family does not support wet/wet differential pressure was incorrect and is withdrawn.

The manufacturer's nomenclature table decodes it as follows:

| Code | Meaning |
|---|---|
| NDW | Differential, wet/wet |
| 1 | High accuracy, 0.10% FSS |
| KF | 100 kPa range |
| 1AK | 0–60 °C temperature compensation |
| 2AN | 0–5 VDC output |
| 5A | 1/4-18 NPT female pressure port |
| 6M | DIN Form A, 4-pin electrical connection |
| 7BA | Standard wiring |

Relevant manufacturer specifications for this configuration:
- Differential operating ranges are offered from 0.36 psi to 1,000 psi.
- The 100 kPa span is approximately 14.50 psi.
- High-accuracy baseline specification is 0.10% FSS (about 100 Pa for a 100 kPa span).
- For the 0–60 °C compensation option, the high-accuracy thermal-effects error band is less than ±0.5% FSS.
- For operating ranges below 15 psi, maximum allowed common-mode line pressure is 50 psi and the line-pressure effect on zero is ±1% FSS (about 1 kPa for a 100 kPa span).
- The 0–5 V output option requires 9–28 VDC and draws less than 6 mA; frequency response is 3,500 Hz.
- The DIN Form A connector is IP65; the selected 1/4-18 NPT port and wiring must be checked against the controlled order acknowledgement.

The FP5000 has a smaller published baseline accuracy figure than the Setra at constant temperature, but its published common-mode zero effect is materially larger for the sub-15 psi range class. At 50 psi line pressure, Setra's stated effect is about 138 Pa for its 10 psid span, compared with up to about 1 kPa for the FP5000's 100 kPa span under its stated line-pressure specification. This comparison is a datasheet screen, not measured performance. Both instruments need traceable calibration and an uncertainty budget including temperature, line pressure, ADC, wiring, mounting and timing.

## 4. Selection rationale and status

Setra Model 230 is retained as the **preferred quotation candidate** because it offers a true single-diaphragm wet/wet measurement, a 10 psid span that screens above the pump's 7.11 psi maximum-head figure, and a substantially smaller stated line-pressure-induced zero effect. Its cost and backorder status are material disadvantages.

Honeywell FP5000 in the stated NDW configuration remains a **valid technical alternative**, not a rejected or unsupported product. Its higher 100 kPa span and strong nominal accuracy may be useful if the system's common-mode pressure can be held low and its zero shift characterized. The preferred choice cannot be frozen until both exact configurations, media compatibility, supplier availability, calibration documentation, and landed cost are compared.

## 5. ADS1115/Pico interface

Neither sensor's analog output may be connected directly to a 3.3 V Pico GPIO or a 3.3 V-powered ADS1115 input if it can exceed the ADC supply rail.

For the Setra 5 V output class, a 6.2 kΩ upper / 10 kΩ lower divider would scale 5.05 V to approximately 3.12 V. For the FP5000 0–5 V output, the same nominal ratio gives approximately 3.09 V at 5 V. These are arithmetic examples, not approved protection circuits. The final interface needs resistor-tolerance analysis, input/series protection, a clamp strategy, absolute-maximum verification under normal and fault conditions, and calibration of the complete sensor-divider-ADC chain. If a safe interface cannot be verified, use an appropriately rated isolated DAQ/interface.

## 6. Price and procurement screen

- RS lists MPN 2301010PD2F2DB at USD 1,181.30 and marks it out of stock/backorder.
- Instrumart's part-number listing shows USD 1,325.72 for the same MPN family configuration.
- At the NBP 24 December 2026 TT selling benchmark of PKR 276.50/USD, this corresponds to approximately PKR 326,629–366,562 before freight, taxes, duties, bank/card spread, and local distributor margin.
- No public price was verified for the exact FP5000 configuration; request a written quote.

These are foreign public listing observations, not Pakistan quotations, guaranteed availability, or delivered prices.

## 7. Procurement and commissioning hold points

1. Obtain controlled current datasheets and written quotes for both exact configurations; confirm production revision, output zero/span, seal/material options, supply requirements, calibration certificate and delivery to Pakistan.
2. Confirm pump maximum head, expected common-mode pressure, pump port drawing and static pressure before designing pressure connections.
3. Select pressure-rated tubing, adapters, valves and equalization arrangement from actual component datasheets. Never use proof or burst pressure as a working pressure.
4. Confirm water/additive compatibility with 17-4 PH/Viton and FP5000's 316L/Hastelloy C276 wetted construction.
5. Complete and review the 5 V-to-3.3 V input-scaling/protection circuit.
6. Perform traceable ascending/descending pressure calibration, zero checks at relevant common-mode pressure, and pre/post-run drift checks.
7. Record pressure uncertainty, common-mode pressure and sample timestamps. Correct for elevation and velocity differences before treating static pressure differential as total-pressure rise.

**Decision:** Setra Model 230 is preferred for quotation; Honeywell FP5000 `NDW1KF,1AK,2AN,5A,6M,7BA` remains a valid alternative. Neither is purchased, approved for pressurisation, or calibrated.

## References

- [Setra Model 230 manufacturer product page](https://www.setra.com/product/model-230)
- [Setra Model 230 manufacturer datasheet, SSP-230 Rev. K](https://www.setra.com/hubfs/Product_Data_Sheets/Setra_Model_230_Data_Sheet.pdf)
- [Setra Model 230 ordering guide](https://www.hvacquick.com/catalog_files/Setra_Model_230_Catalog.pdf)
- [RS listing for MPN 2301010PD2F2DB](https://us.rs-online.com/product/setra-systems-inc-/2301010pd2f2db/74957988/)
- [Instrumart Setra 230 part-number listing](https://www.instrumart.com/products/all-part-numbers/35196)
- [Honeywell FP5000 manufacturer datasheet, 008927 Issue 4](https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/en-gb/products/test-and-measurement-products/pressure-transducers/general-process/fp5000/documents/sps-siot-t-m-fp5000-pressure-datasheet-008927-1-en-ciid-177979.pdf)
- [NBP FX rate sheet, 24 December 2026](https://www.nbp.com.pk/RateSheetFiles/NBP-RateSheet-24-12-2026.pdf)
