# Pressure Measurement — Candidate Review and Selection Basis

**Review date:** 24 December 2026  
**Status:** engineering candidate assessment for supplier quotation. No transmitter has been purchased, installed, or calibrated.

## 1. Measurement requirement

The pump hydraulic output requires the total-pressure rise across the pump, not a single outlet gauge-pressure reading. The pressure instrument must accept liquid at both ports (wet/wet differential), tolerate the line/common-mode pressure, have a differential span that covers the pump's maximum head with margin, and provide a calibrated signal that can be time-aligned with flow and DC electrical power.

The TOPSFLO TL-B10-C12-0905 candidate lists a maximum static head of 5 m. At a reference water density of 1,000 kg/m³ and g = 9.80665 m/s² this corresponds to approximately 49.0 kPa or 7.11 psi. This is a range-screen calculation only; it does not imply that the pump delivers 5 m head at its maximum 9 L/min flow. Actual operation is determined by the pump and system curves.

## 2. Preferred differential-pressure candidate — Setra Model 230

**Candidate order code:** 2301010PD2F2DB  
**Description:** Model 230; unidirectional 0–10 psid; 1/4-18 NPT female ports; 0.05–5.05 VDC output; Viton bleed-screw seals. This code is independently present in a current RS product listing. The controlled supplier order acknowledgement must still confirm the code and production revision.

| Property | Published specification |
|---|---:|
| Measurement type | True wet/wet differential pressure; single diaphragm |
| Differential range | 0–10 psid = 0–68.95 kPa |
| Accuracy at constant temperature | ±0.25% full scale |
| Response time | 30–50 ms |
| Maximum line pressure | 350 psig |
| Proof pressure for 0–10 psid unidirectional range | High side 100 psi; low side 25 psi |
| Line-pressure effect | Zero shift ±0.004% FS per psig |
| Operating temperature | −18 to +80 °C |
| Compensated temperature | −1 to +65 °C |
| Thermal effect | Zero and span shift each 1.8% FS per 50 °C |
| Wetted sensor material | 17-4 PH stainless steel |
| Seal material | Viton standard |
| Process ports | 1/4-18 NPT female |
| Voltage output | 0.05–5.05 VDC |
| Supply for 0–5 V output | 9–30 VDC |
| Output impedance | 100 Ω |
| Manifold option | Optional 3- or 5-valve brass manifold |

The 0–10 psid span is above the reference maximum-head calculation of about 7.11 psi, with approximately 2.89 psi (19.9 kPa) of nominal headroom. The unidirectional output matches the expected outlet-minus-inlet pressure orientation. The published proof pressures are overload ratings, not operating setpoints. The maximum line-pressure specification is distinct from the differential full-scale range. Neither rating authorises an apparatus operating envelope: all tubing, fittings, valves, and the pump itself must be separately rated and the actual static pressure confirmed.

The manufacturer states that the instrument is intended for gas or liquid media compatible with 17-4 PH stainless steel and Viton. Compatibility with the exact water chemistry, cleaning agents, and any additives must be confirmed. Avoid additives until that review is complete.

### Accuracy and uncertainty implications

At 10 psid full scale, ±0.25% FS corresponds to ±0.025 psi (about ±172 Pa) at constant temperature. This is only one term in the uncertainty budget. Thermal zero/span effects, common-mode line-pressure effects, calibration reference uncertainty, wiring, ADC divider tolerances, ADC reference/gain error, sensor mounting, and timing all contribute. Calibration is mandatory before interpreting measured hydraulic power.

The maximum line pressure is 350 psig, but this does not remove the need for a pressure-rated isolation/equalization arrangement. The datasheet recommends isolating valves in both lines and an equalizing/shunt valve for high-line-pressure installations. The exact manifold and piping arrangement must be designed from the supplied installation instructions and reviewed before use.

## 3. ADC interface

The Model 230 voltage output can reach 5.05 V, which must **not** be connected directly to a 3.3 V Pico or 3.3 V-powered ADS1115 input.

A divider with 6.2 kΩ upper and 10 kΩ lower resistors would scale 5.05 V to about 3.12 V in normal operation. This is a calculation example, not an approved circuit. The final interface needs tolerance analysis, series/input protection, a suitable clamp strategy, and proof that normal and fault conditions stay within the ADS1115 absolute maximum ratings. Use the ADS1115 at 3.3 V with a PGA range that covers the scaled signal. Measure the divider and ADC gain/offset during calibration. If a safe interface cannot be verified, choose an isolated industrial DAQ interface instead.

## 4. Alternatives and rejected assumptions

### Honeywell FP5000 — not suitable as specified in the previous BOM entry

The earlier candidate line called the FP5000 a wet/wet differential transmitter and assigned it a NDW1KF,... order code, a 50 psi common-mode rating, and a ±1% FS line-pressure zero effect. The manufacturer's FP5000 datasheet does not support those statements. It describes gage, absolute, vacuum, barometric, and compound pressure types; it does not document the assumed wet/wet differential configuration. The published 100 kPa range code is KF, but that does not make the FP5000 a differential-pressure sensor. **The FP5000 configuration is therefore removed from this project's differential measurement design.**

### DWS wet/wet differential transmitter — lower-cost quote alternative only

A separate DWS product listing describes a wet/wet transmitter with 316L wetted parts, a 0–100 kPa option, 0–5 V output, 11–28 VDC excitation, and stated 0.5% FS accuracy for the 0–100 kPa class. The listing is not enough to establish the original equipment manufacturer, revision, local price, calibration traceability, or supplier support. It may be requested as a budgetary alternative, but it is not selected unless a controlled datasheet and supplier confirmation are received.

## 5. Price and availability screen

RS lists the exact candidate order code 2301010PD2F2DB at USD 1,181.30 and marks it out of stock / backorder at the time of the desk screen. Using the NBP 24 December 2026 TT selling benchmark of PKR 276.50/USD gives an arithmetic conversion of approximately **PKR 326,629** before freight, duties, taxes, bank/card spread, and local distributor margin. This is a public foreign listing, not a Pakistan quotation or guaranteed price.

The DP instrument is therefore the largest known cost uncertainty. A lower-cost alternate should only replace it after technical equivalence, pressure ratings, fluid compatibility, line-pressure effects, response time, accuracy, and calibration capability are verified.

## 6. Procurement/commissioning hold points

1. Obtain a written quote and current controlled datasheet for exact code 2301010PD2F2DB; confirm production status, output version, seal materials, calibration certificate availability, and delivery to Pakistan.
2. Confirm exact pump maximum head, expected line/common-mode pressure, pump ports, and static pressure before choosing connection hardware.
3. Select pressure-rated tubing, adapters, shutoff valves, and equalization arrangement from their actual datasheets. Do not use the sensor's proof pressure as a system working pressure.
4. Verify water/additive compatibility with 17-4 PH and Viton.
5. Review the 0.05–5.05 V output interface and protect the ADS1115/Pico from overvoltage and wiring faults.
6. Perform ascending/descending traceable pressure calibration, zero checks at relevant line pressure, and pre/post-run drift checks.
7. Record pressure uncertainty and sample timestamps. Do not infer total-pressure rise from static taps unless elevation and velocity corrections are included.

**Decision:** Setra Model 230, 0–10 psid unidirectional, is the preferred desk-screened differential-pressure candidate for quotation. This is not a final procurement selection or an approval to pressurise the test loop.

## References

- [Setra Model 230 manufacturer product page](https://www.setra.com/product/pressure/model-230)
- [Setra Model 230 manufacturer datasheet, SSP-230 Rev. K](https://www.setra.com/hubfs/Product_Data_Sheets/Setra_Model_230_Data_Sheet.pdf)
- [RS product listing for MPN 2301010PD2F2DB](https://us.rs-online.com/product/setra-systems-inc-/2301010pd2f2db/74957988/)
- [Alternative DWS wet/wet data sheet listing](https://www.markazbargh.com/wp-content/uploads/2024/06/DWS.pdf)
- [Honeywell FP5000 official datasheet](https://automation.honeywell.com/content/dam/honeywell-edam/sps/common/en-us/industries/infrastructure/oil-and-gas/documents/sps-siot-tm-fp5000.pdf)
- [NBP FX rate sheet, 24 December 2026](https://www.nbp.com.pk/RateSheetFiles/NBP-RateSheet-24-12-2026.pdf)
