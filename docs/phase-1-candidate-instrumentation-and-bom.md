# Phase 1 — Candidate Instrumentation Architecture and Preliminary Bill of Materials

**Review date:** 24 December 2026  
**Status:** engineering candidate list for supervisor and supplier review. Not a purchase order, certified design, or permission to assemble/energise.  
**System:** low-voltage DC recirculating clean-water pump loop.

## 1. Measurement architecture

The host computer handles experiment metadata, time-series storage, processing, numerical analysis and figures. The Raspberry Pi Pico 2 runs MicroPython only for sensor acquisition and timestamping; it is not a second simulation engine.

\`\`\`text
Pump branch:
Isolated/current-limited 12 VDC source
        |
   rated protection
        |
 INA260 high-side DC monitor ---- I2C ----+
        |                                  |
      Pump                                 |
                                           v
Pressure measurement:                Raspberry Pi Pico 2
Pump outlet (+) ----+                     |
                    |                     +--- USB serial ---> Linux/Python logger
             Setra Model 230                |
              wet/wet DP                   +--- I2C: ADS1115
                    | 0–5 V nominal (verify endpoints) +--- I2C: INA260
Pump inlet (-) -----+                     +--- 1-Wire: 3 x DS18B20
                    |                     +--- pulse input: YF-S201
             reviewed divider                    through 5V-to-3.3V
             and protection                      level interface
                    |
            ADS1115 powered at 3.3 V

Separate low-voltage sensor supply branch for the Setra Model 230 (9–30 VDC).
The supply, common reference, ADC return and protective earthing must be
resolved in a reviewed wiring diagram. No live mains wiring is part of
the water-side apparatus.
\`\`\`

The YF-S201 belongs in the return/measurement section only after the exact unit's pressure rating, flow direction, port adapters and calibration have been checked. The sensor's output is a 5 V pulse signal; a verified level interface is required before any 3.3 V Pico GPIO.

## 2. Candidate component register

| Subsystem | Preferred candidate | Published / listing information | Engineering status |
|---|---|---|---|
| Pump | TOPSFLO TL-B10-C12-0905 | 12 VDC; 1.38 A rated current; 9 L/min maximum flow; 5 m maximum static head; pure-water medium; continuous duty; not self-priming; dry running prohibited | Preferred pump candidate; obtain controlled revision, startup/inrush current, port drawing and continuous-pressure confirmation |
| Pump supply | Certified isolated 12 VDC laboratory supply, adjustable current limit | Final current capacity and protection must be based on verified startup current and wiring ratings | No make/model, fuse, cable or current-limit value frozen |
| Differential pressure | Setra Model 230, MPN 2301010PD2F2DB | True wet/wet single diaphragm; 0–10 psid (68.95 kPa); nominal 0–5 VDC output (factory zero/span endpoints ±25 mV); 9–30 VDC supply; 1/4-18 NPT female; 17-4 PH wetted sensor; Viton seals; ±0.25% FS at constant temperature; 30–50 ms response; maximum line pressure 350 psig | Preferred desk-screened candidate because of lower stated line-pressure zero effect; RS/Instrumart public price observations USD 1,181.30–1,325.72; exact MPN/revision, availability and local quote required. Comparative review in pressure-transducer-candidate-review.md |
| Differential pressure alternative | Honeywell FP5000, proposed code NDW1KF,1AK,2AN,5A,6M,7BA | True wet/wet; 100 kPa (14.50 psi) differential range; 0.10% FSS high-accuracy option; 0–5 VDC output; 9–28 VDC supply; <6 mA; 1/4-18 NPT female; DIN Form A connector; 316L / Hastelloy C276 wetted materials; 0–60 °C compensation | Valid alternative, not rejected. For ranges below 15 psi, datasheet maximum common-mode line pressure is 50 psi and line-pressure zero effect is ±1% FSS. Obtain exact supplier quote and characterize common-mode zero shift before selection |
| ADC | ADS1115 16-bit I2C module, supplied at 3.3 V | Four single-ended or two differential inputs; programmable gain; up to 860 samples/s; Pakistani listing observations PKR 700–940 | Economical low-rate candidate. Either 5 V-class pressure output must be scaled and protected; verify input range, divider gain and calibration. 16-bit nominal resolution does not establish accuracy |
| Higher-end optional DAQ | MCC USB-1608FS-Plus, Digilent SKU 6069-410-015 | Eight simultaneous single-ended analog inputs; 16-bit; selectable ±10/±5/±2/±1 V; up to 100 kS/s/channel; Linux/Python support; official list USD 459–471 | Alternative if ADS1115 route cannot meet measured uncertainty, synchronisation or transient requirements; import cost excluded |
| DC voltage/current/power | Adafruit INA260 breakout, product 4226 (TI INA260) | 0–36 V bus; ±15 A continuous device range; 16-bit; I2C; integrated 2 mΩ shunt; TI maximum gain error 0.15% and offset 5 mA; Adafruit list USD 9.95 | Electrically adequate candidate for the nominal 12 V / 1.38 A pump rating; high-side breakout is not galvanically isolated. Calibrate and review transient/protection path |
| Flow | YF-S201 Hall-effect pulse sensor, exact vendor revision TBD | 5–18 VDC; 5 V TTL pulse output; vendor listings report 1–30 L/min and nominal 450 pulses/L; Pakistan listing observations PKR 625–769; one supplier states ±10%, another listing claims tighter accuracy | Low-cost candidate only. Calibrate the exact delivered unit by timed gravimetric collection; never treat a generic K-factor or seller accuracy as calibration |
| Flow pulse interface | Raspberry Pi Pico 2 with verified 5 V-to-3.3 V level interface | Pico 2 supports USB, I2C, GPIO and MicroPython; Pakistani listing observations PKR 2,100–2,580 | Candidate interface; pulse counting, input protection and timing must be tested |
| Temperature | Three waterproof DS18B20 probe assemblies (pump case, ambient, bulk water) | 1-Wire; −55 to +125 °C; ±0.5 °C specified from −10 to +85 °C for genuine devices; Pakistani listing observations PKR 280–300 each | Candidate only. Verify device identity; calibrate each complete probe, mounting/contact method and thermal lag |
| Temperature interface | Pico 2 1-Wire bus | Use external 4.7 kΩ pull-up and non-parasite power unless a reviewed design specifies otherwise | Candidate interface; confirm wiring and conversion timing |
| Hydraulic fittings/tubing | Pressure-rated, water-compatible fittings selected for actual pump connections and 1/4-18 NPT pressure ports | Pump port drawing, tubing ID, joint material, pressure ratings and adapter geometry not yet supplier-confirmed | Not selected. No nominal hose size may be inferred from a product photograph |
| Reservoir/containment | Stable compatible reservoir with suitable freeboard, splash protection and secondary drip tray | Final volume/material depend on bench layout and return-flow behaviour | Not selected |
| Protection/enclosure | Rated DC branch protection, covered terminals, strain relief, manual isolation and dry electrical enclosure | Select from verified startup current, wiring/connector ratings and site risk review | Not selected or approved |

The Honeywell FP5000 is also a technically valid wet/wet differential alternative in order configuration NDW1KF,1AK,2AN,5A,6M,7BA; it is not rejected. Its 100 kPa high-accuracy range has a stated ±1% FSS line-pressure effect for sub-15 psi configurations. The Setra candidate is preferred for quotation because its 10 psid range has much lower stated line-pressure zero effect, although its public price/backorder status is a major cost issue. The Setra order code, operating range, proof pressure, maximum line pressure, output and common-mode effects are distinct quantities. The instrument's 350 psig maximum line-pressure figure is not a target operating pressure. Proof pressure values are overload ratings, not working limits. See the pressure review for the full distinctions and uncertainty implications.

## 3. Pressure interface and ADC constraints

The Model 230 has a nominal 0–5 VDC output with factory zero and span set within ±25 mV for the 5 V version. The FP5000 2AN output is also nominal 0–5 VDC. Do **not** connect either output directly to a 3.3 V ADS1115 or Pico input.

A 6.2 kΩ upper / 10 kΩ lower resistor divider would scale a conservative 5.05 V design maximum to about 3.12 V at the ADC input. This is an arithmetic example only, not an approved safety circuit. The final interface needs component-tolerance analysis, a series/input protection strategy, an appropriate clamp, and proof that all normal and fault states remain below the ADS1115 absolute maximum. Power the ADC at 3.3 V and select a PGA range compatible with the scaled input. The divider ratio and ADC gain/offset are calibration quantities.

The Model 230 voltage output has a 100 Ω source impedance. The FP5000 2AN is a 0–5 VDC voltage output. The ADC and divider's dynamic response must still be verified. If the low-cost path cannot meet uncertainty or grounding requirements, use a reviewed industrial DAQ/interface rather than bypassing input protection.

The INA260 breakout is not an isolation barrier. The analog output return, ADC ground, sensor supply return and DC pump branch must be resolved in a wiring diagram; avoid unintended ground-current paths. The YF-S201's 5 V TTL signal likewise must not reach an unprotected 3.3 V GPIO.

## 4. Sampling and synchronisation proposal

For a steady baseline, target 1 s records for temperature and summary channels, while acquiring pressure at a higher rate (initial engineering target 50–100 samples/s) and counting flow pulses with their true elapsed-time window. The ADS1115's 860 samples/s is a converter limit, not a guarantee of end-to-end system sampling accuracy or synchronisation.

The Model 230's stated 30–50 ms response makes it suitable for faster pressure observations than a slow HVAC transmitter, but the full sensor, ADC, logger and flow-pulse chain must be tested as a system before choosing transient test durations. The DS18B20 conversion can take up to 750 ms at 12-bit resolution; do not claim synchronized 1 Hz temperature samples without accounting for this conversion delay. Pump surface, ambient and bulk-water temperatures should be retained separately.

Each stored record must contain UTC time, monotonic device time, run ID, channel, value, SI unit, sensor ID, calibration reference, quality flag, raw pulse count/window where applicable, and software commit. Record measured clock offsets between host and Pico.

## 5. Calibration and uncertainty plan

1. **Electrical:** compare INA260 voltage/current against calibrated references at several points across the actual pump operating region. Record polarity, wiring, averaging, repeatability and reference uncertainty.
2. **Differential pressure:** calibrate the selected Setra or Honeywell unit in ascending and descending pressure points across the intended range using a traceable reference. Test zero and line-pressure sensitivity at the maximum intended common-mode pressure. For Setra, record the zero shift against the stated ±0.004% FS per psig effect; for Honeywell, characterize the datasheet's ±1% FSS line-pressure effect for the sub-15 psi configuration. Keep proof-pressure ratings out of the working envelope.
3. **Flow:** calibrate the exact YF-S201 in its installed orientation by collecting a measured mass of water over a timed interval. Convert mass to volume using documented water temperature/density; fit pulses-per-volume with residuals and uncertainty.
4. **Temperature:** compare each installed DS18B20 probe assembly with a reference thermometer over the intended temperature band. Characterise case-contact response lag separately from chip accuracy.
5. **ADC and divider:** calibrate the complete selected pressure-sensor-output-to-ADS1115 chain at multiple voltages with the sensor disconnected, then with the complete instrument chain. Record divider tolerance, gain/offset and noise.
6. **DAQ alternative:** verify range-specific calibration and driver operation if the MCC route is chosen. Do not claim traceability without traceable references.
7. **Synchronisation and drift:** test timestamp offsets; repeat selected calibration points before and after each experimental series.

## 6. Cost observations and procurement implications

Public price observations and a partial small-electronics subtotal are recorded in phase-0-cost-and-availability-screen.md. At the review date, the ADS1115 module was listed by Pakistani retailers at PKR 700–940, YF-S201 at PKR 625–769, DS18B20 waterproof probe assemblies at PKR 280–300 each, and Pico 2 at approximately PKR 2,100–2,580. Adafruit lists the INA260 breakout at USD 9.95. The optional MCC USB-1608FS-Plus was listed at USD 471 before import costs.

The Setra Model 230 candidate is a major cost item: foreign public listing observations are USD 1,181.30–1,325.72 for MPN 2301010PD2F2DB, corresponding arithmetically to about PKR 326,629–366,562 at the NBP benchmark before landed costs. The RS listing is backorder; local availability is unknown. No public price was verified for the Honeywell FP5000 alternate. Do not present the small-electronics subtotal as the complete apparatus budget.

## 7. Remaining engineering approvals

- obtain a controlled, revision-identified TOPSFLO pump datasheet and supplier confirmation of startup current, connection drawing and allowable continuous pressure;
- obtain written quotations and exact order confirmations for Setra Model 230 and/or Honeywell FP5000 NDW configuration, including media compatibility, output, seal material and calibration certificate; choose only after the common-mode/thermal uncertainty budget and landed cost are compared;
- verify static/common-mode pressure and freeze a suitable pressure-rated sensing line, fittings, valves and equalization method;
- approve the ADS1115 divider/protection/grounding design or choose the higher-end DAQ;
- select pump supply, branch protection and wiring only after verified startup and harness data;
- complete supervisor-approved site-specific electrical/water/mechanical/thermal risk assessment and safe operating procedure;
- purchase, assemble and commission only after those hold points close.

**This is a candidate measurement architecture and preliminary BOM, not an approved procurement list or build authorisation.** No part has been purchased, calibrated or physically tested.

## 8. Manufacturer and technical references

| Component | Technical source |
|---|---|
| TOPSFLO TL-B10 pump | [Manufacturer TL-B10 product page](https://www.topsflo.com/brushless-dc-pump/brushless-dc-pump.html); [manufacturer B10 technical PDF](https://www.topsflo.com/d/files/0710b10-micro-brushless-dc-centrifugal-pump.pdf) |
| Setra Model 230 | [Manufacturer product page](https://www.setra.com/product/pressure/model-230); [manufacturer datasheet, SSP-230 Rev. K](https://www.setra.com/hubfs/Product_Data_Sheets/Setra_Model_230_Data_Sheet.pdf); [RS listing for MPN 2301010PD2F2DB](https://us.rs-online.com/product/setra-systems-inc-/2301010pd2f2db/74957988/) |
| DWS alternative | [Wet/wet DWS datasheet listing](https://www.markazbargh.com/wp-content/uploads/2024/06/DWS.pdf) |
| Honeywell FP5000 wet/wet alternative | [Honeywell FP5000 datasheet 008927, Issue 4 (UK official copy)](https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/en-gb/products/test-and-measurement-products/pressure-transducers/general-process/fp5000/documents/sps-siot-t-m-fp5000-pressure-datasheet-008927-1-en-ciid-177979.pdf) |
| MCC USB-1608FS-Plus | [Digilent/MCC product specifications](https://digilent.com/shop/mcc-usb-1608fs-plus-simultaneous-usb-daq-device/); [MCC Linux Universal Library](https://github.com/mccdaq/uldaq) |
| INA260 | [Texas Instruments INA260 product page and datasheet](https://www.ti.com/product/INA260); [Adafruit breakout product 4226](https://www.adafruit.com/product/4226) |
| YF-S201 | [Robostan Pakistan listing](https://robostan.pk/products/yf-s201-water-flow-measurement-sensor); [Electronation Pakistan listing](https://electronation.pk/product-category/sensors/?category-view-mode=list&orderby=price&product_count=96) |
| DS18B20 | [Alpha Electronics Pakistan listing](https://alphaelectronics.pk/product/ds18b20-waterproof-temperature-sensor-with-1-m-cable/); [Robostan Pakistan listing](https://robostan.pk/products/ds18b20-water-proof); [Analog Devices datasheet](https://www.analog.com/en/products/DS18B20.html) |
| Pico 2 / MicroPython | [Raspberry Pi Pico 2](https://www.raspberrypi.com/products/raspberry-pi-pico-2/); [MicroPython RP2 reference](https://docs.micropython.org/en/latest/rp2/quickref.html) |
