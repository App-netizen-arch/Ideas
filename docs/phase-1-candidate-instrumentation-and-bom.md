# Phase 1 — Candidate Instrumentation Architecture and Preliminary Bill of Materials

**Review date:** 24 December 2026  
**Status:** engineering candidate list for supervisor and supplier review. Not a purchase order, certified design, or permission to assemble/energise.  
**System:** low-voltage DC recirculating clean-water pump loop.

## 1. Measurement architecture

The data path is intentionally split into an analog DAQ and a small digital sensor interface:

```text
12 V isolated/current-limited DC supply
        |
        +-- protected DC branch -- INA260 high-side monitor -- pump
        |                                  |
        |                                  +-- I2C
        |
        +-- no shared mains wiring with water path

Pump inlet/outlet pressure taps -- wet/wet differential transmitter
                                             | 0–5 V analog
                                             v
                              reviewed divider + protection
                                             |
                                             v
                                    ADS1115 ADC (3.3 V)
                                             | I2C
                                             v
                                   Raspberry Pi Pico 2
                                    +-- I2C: INA260 and ADS1115
                                    +-- 1-Wire: three DS18B20 probes
                                    +-- pulse input: YF-S201 via 5 V to 3.3 V level translator
                                             | USB serial
                                             v
Linux host running project Python logger

Optional higher-end route: FP5000 analog output -> reviewed interface ->
MCC USB-1608FS-Plus -> USB -> Linux host Python logger.

YF-S201 is installed in the water return/measurement run only after its
pressure rating, flow direction, pipe adapters and calibration are checked.
```

The host computer remains responsible for experiment metadata, time-series storage, processing, numerical analysis and figures. Pico 2 firmware is MicroPython for sensor interfacing only; it is not a second simulation engine. The preferred economical measurement route uses the ADS1115 module on I²C for the 0–5 V pressure transmitter after a safe 5 V-to-3.3 V scaling/protection design. The MCC USB-1608FS-Plus remains an optional higher-end DAQ if the low-cost route fails required accuracy, common-mode or transient tests. Both acquisition routes are read/logged from Python.

## 2. Candidate component register

| Subsystem | Preferred candidate | Manufacturer/source specification | Engineering status |
|---|---|---|---|
| Pump | TOPSFLO TL-B10-C12-0905 | 12 V DC; 1.38 A rated; 9 L/min maximum flow; 5 m maximum head; pure-water medium; continuous duty; not self-priming; dry-running prohibited | Preferred pump candidate; obtain controlled datasheet, startup current, port drawing and continuous-pressure confirmation |
| Pump supply | Certified isolated 12 V DC laboratory supply with adjustable current limit | Final current capacity and protection depend on verified startup/inrush current and pump instructions | No make/model or current-limit/fuse value frozen |
| DC voltage/current/power | Adafruit INA260 breakout, product 4226 (TI INA260) | High- or low-side DC measurement; 0–36 V bus; ±15 A continuous device rating; 16-bit; I2C; integrated 2 mΩ shunt; TI maximum system gain error 0.15% and offset 5 mA | Suitable electrical range candidate; requires calibration/reference check and correct high-side wiring; not galvanically isolated |
| Differential pump pressure | Honeywell FP5000, proposed configuration `NDW1KF,1AK,2AN,5A,6M,7BA` | Wet/wet differential; 100 kPa full-scale; 0.10% FSS accuracy option; 0–5 V output; 9–28 V supply, less than 6 mA; 0–60 °C compensation; 1/4-18 NPT female ports; DIN A 43650 connector | Configuration for supplier quotation only. Confirm code and port availability; common-mode line-pressure effect is material (see §3) |
| Analog DAQ | ADS1115 16-bit I²C ADC module (Pakistan retail candidate) | Four single-ended or two differential channels; programmable gain; up to 860 samples/s; supply 2.0–5.5 V; retail listings PKR 700–940 | Preferred low-cost candidate for the slow 0–5 V pressure channel only after a reviewed divider/protection circuit, calibration, and input-range verification; 16-bit nominal resolution does not establish accuracy |
| Higher-end optional DAQ | MCC USB-1608FS-Plus, Digilent SKU 6069-410-015 | Eight simultaneous single-ended analog inputs; 16-bit; selectable ±10/±5/±2/±1 V; up to 100 kS/s/channel; one 32-bit event counter; eight digital I/O; Linux and Python support; official list USD 471 | Retain if the ADS1115 path cannot meet measured uncertainty, common-mode or transient requirements; costly import option |
| Flow | YF-S201 Hall-effect pulse sensor, exact vendor variant to be confirmed | 5 V TTL output; vendor-listed range 1–30 L/min; 450 pulses/L; Pakistan retail observations PKR 625–769; one supplier states ±10% | Low-cost candidate only. Calibrate by timed gravimetric collection across actual operating range; never use the generic K-factor as a calibrated result |
| Flow pulse interface | Raspberry Pi Pico 2 with a 5 V-tolerant level translator/divider selected by supervisor | Pico 2 supports USB, I2C, GPIO and MicroPython; its GPIO is not to be exposed directly to the sensor's 5 V output | Interface candidate; input protection and pulse-counting timing must be verified |
| Temperature | Three DS18B20 waterproof probes (pump surface, ambient and bulk water) | 1-Wire; −55 to +125 °C; ±0.5 °C specified from −10 to +85 °C for genuine devices; Pakistan retail generic probe listings PKR 280–300 each | Sensor candidate only. Verify device identity; probe sheath, surface contact, mounting and thermal lag require whole-assembly calibration/characterisation |
| Temperature interface | Pico 2 1-Wire bus, one device per probe | MicroPython RP2 documentation provides OneWire/DS18B20 drivers; use external 4.7 kΩ pull-up | Candidate interface; use non-parasite power unless the final wiring review approves otherwise |
| Hydraulic fittings/tubing | Compatible fittings and tubing for actual pump ports and FP5000 1/4-18 NPT female ports | Exact pressure rating, inner diameter, material, reducers and hose clamps depend on verified pump drawing and sensor configuration | Not selected. No nominal pipe size may be assumed from a marketing photo |
| Reservoir/containment | Stable compatible reservoir, lidded or otherwise protected against splash, with secondary drip tray | Volume, material, freeboard and mounting depend on final bench layout | Not selected |
| Protection/enclosure | Rated DC branch protection, covered terminals, strain relief, emergency isolation and dry electrical enclosure | Select from verified startup current, wire/connector ratings and applicable local lab rules | Not selected or approved |

## 3. Pressure-measurement design limitations

The proposed FP5000 100 kPa span is selected as a range candidate because the pump candidate's published maximum static head is 5 m of water, approximately 49 kPa at ordinary water density. The pressure sensor must not be exposed to differential pressure beyond its full-scale range; the actual operating point must be determined from the pump curve and measured loop system curve.

The proposed 100 kPa range is below 15 psi. Honeywell's FP5000 specification lists a maximum allowed line pressure of 50 psi for ranges below 15 psi and a line-pressure effect on zero of ±1% FSS for this range class. That line-pressure effect can dominate the nominal 0.10% FSS accuracy. Therefore:

- zero the transmitter with both ports at the same pressure before each run;
- record common-mode line pressure and recheck zero at the intended operating pressure;
- quantify the zero shift and include it in the pressure uncertainty budget;
- do not infer the total-pressure rise from a differential static-pressure sensor unless inlet/outlet velocity and elevation corrections are included;
- use compatible, pressure-rated isolation/bleed/vent fittings and never disconnect a pressurised line.

The exact FP5000 order string, port adapter and line-pressure operating envelope require Honeywell/distributor confirmation. The datasheet's maximum line pressure is not an apparatus operating setpoint.

## 4. Electrical measurement and DAQ interfaces

The INA260 is used on the low-voltage DC branch to measure pump-terminal bus voltage and current. The selected breakout is not an isolation barrier. Install it according to its high-side wiring instructions, protect it from inductive transients, and ensure that its terminal block/shunt path is rated for the final wiring and current. Verify voltage/current against a calibrated reference over the intended operating range. The INA260's 15 A chip rating does not establish a fuse or wiring rating for the complete apparatus.

The FP5000 0–5 V output must not be connected directly to a 3.3 V ADS1115/Pico interface. A reviewed resistor divider (for example, a 6.2 kΩ upper resistor and 10 kΩ lower resistor gives about 3.09 V at 5 V nominal), input protection and calibration are required; every ADC input must remain within its absolute maximum ratings under all faults and supply conditions. These example resistor values are not a frozen safety design. The ADS1115 must be powered at 3.3 V for this interface, and the sensor supply/output return, ADC ground and any isolation arrangement must be resolved in a reviewed wiring diagram. If this cannot be achieved safely or uncertainty is inadequate, use the MCC DAQ through a reviewed interface instead.

The YF-S201 output is specified as 5 V TTL. Use a verified level translator or input protection before any 3.3 V Pico GPIO. Do not connect a 5 V signal directly to an unprotected 3.3 V microcontroller pin. Use the DAQ event counter instead only if the exact digital input levels and wiring are confirmed by its controlled manual.

## 5. Sampling and synchronisation proposal

For an initial steady-state baseline, use a common experiment clock and a target record interval of 1 s for electrical and pressure channels. Capture raw YF-S201 pulse timestamps/counts in the Pico and retain the pulse count window and actual elapsed time; calculate flow from calibrated pulses-per-volume, not from nominal frequency alone. Record pump-surface, ambient and bulk-water temperatures at 1 s or the fastest stable update supported by the DS18B20 conversion setting. The DS18B20 conversion delay (up to 750 ms at 12-bit resolution) and the flow sensor's pulse quantisation must be reflected in timestamps and uncertainty.

This 1 s interval is a proposed baseline sampling configuration, not an assertion that all transients are resolved. Before disturbance experiments, measure the relevant response time and increase acquisition rate if required. The USB-1608FS-Plus has far more acquisition capacity than this baseline proposal; high maximum DAQ rate does not itself establish measurement accuracy or synchronisation.

Each stored record must contain UTC timestamp, monotonic device time, run ID, channel, value, SI unit, sensor ID, calibration reference, quality flag, raw pulse count/window where applicable, and software commit. Record clock offset between the host, Pico, and DAQ.

## 6. Calibration and uncertainty plan

1. Electrical channel: compare INA260 bus voltage/current against suitable calibrated references at several points spanning the actual pump operating region. Record polarity, wiring, averaging mode, repeatability and reference uncertainty.
2. Pressure channel: zero both FP5000 ports together; apply traceable differential-pressure points in both ascending and descending sequences over the planned range. Repeat at the relevant common-mode line pressure to measure line-pressure-induced zero shift. Do not exceed pressure ratings.
3. Flow channel: calibrate the exact YF-S201 unit in its installed orientation by collecting a measured mass of water over a timed interval; correct mass to volume using documented water temperature/density; repeat at several flow points and fit a calibration relation with residuals and uncertainty.
4. Temperature: compare each installed DS18B20 probe assembly against a reference thermometer at several points in the intended operating range. Characterise the surface-contact response lag separately from chip accuracy.
5. DAQ: perform range-specific voltage checks and confirm the actual MCC driver/DAQ calibration status. Record gain and offset corrections; do not claim traceability without a traceable reference.
6. Synchronisation: compare timestamps using a common trigger or a documented clock-offset test. Quantify any time skew that could corrupt \(P_e(t)\), \(P_h(t)\), or the thermal fit.
7. Repeat selected calibration points before and after each experiment series to quantify drift.

## 7. Remaining engineering approvals

The following are explicit hold points, not tasks to guess:

- obtain controlled, revision-identified pump and Honeywell datasheets and supplier confirmation of exact models/configurations;
- verify the pump port drawing, pressure limits, startup current and wiring harness;
- freeze compatible fittings/tubing and confirm all pressure ratings;
- verify DAQ/Pico signal levels, grounding, sensor power supplies and protection;
- select the 12 V pump supply and protection only after startup/inrush and wiring ratings are known;
- complete a supervisor-approved, site-specific electrical/water/mechanical/thermal risk assessment and safe operating procedure;
- only then purchase, assemble and commission.

**This register completes a candidate measurement architecture, not a final approved procurement BOM.** No part has been purchased, calibrated, physically tested, or approved for energising. The pump manufacturer's retail product page lists 16.56 W for TL-B10-C12-0905, while some secondary catalogue material lists 16.8 W; use the controlled exact-revision datasheet and supplier confirmation to resolve this before freezing the parameter register.

## 8. Cost observations and procurement implications

Public price observations and a partial component subtotal are recorded in `phase-0-cost-and-availability-screen.md`. At the review date, the ADS1115 module was listed by Pakistani retailers at PKR 700–940, YF-S201 at PKR 625–769, DS18B20 waterproof probes at PKR 280–300 each, and Pico 2 at approximately PKR 2,100–2,580. The optional MCC USB-1608FS-Plus was listed at USD 471 before import costs. These are listing prices, not quotations or an approved budget.

The preferred ADS1115 route requires a designed and validated 5 V-to-3.3 V divider/protection interface for the FP5000 analog output. Nominal 16-bit resolution alone is not evidence of measurement accuracy. The interface must pass calibration and uncertainty assessment before adoption.

## 9. Manufacturer and technical references

These links support the desk-screened specifications above. A live product page is not a substitute for the controlled revision supplied with the exact purchased item.

| Component | Technical source |
|---|---|
| TOPSFLO TL-B10 pump | [Manufacturer TL-B10 product page](https://www.topsflo.com/brushless-dc-pump/brushless-dc-pump.html); [manufacturer B10 technical PDF](https://www.topsflo.com/d/files/0710b10-micro-brushless-dc-centrifugal-pump.pdf) |
| Honeywell FP5000 | [Manufacturer FP5000 datasheet, Issue 4, document 008927](https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/en-gb/products/test-and-measurement-products/pressure-transducers/general-process/fp5000/documents/sps-siot-t-m-fp5000-pressure-datasheet-008927-1-en-ciid-177979.pdf) |
| MCC USB-1608FS-Plus | [Digilent/MCC product specifications](https://digilent.com/shop/mcc-usb-1608fs-plus-simultaneous-usb-daq-device/); [MCC Linux Universal Library](https://github.com/mccdaq/uldaq) |
| INA260 silicon | [Texas Instruments INA260 product page and datasheet](https://www.ti.com/product/INA260); [Adafruit breakout product 4226](https://www.adafruit.com/product/4226) |
| YF-S201 | [EPH Pakistan YF-S201 listing](https://eph.com.pk/product/water-flow-sensor/); [YF-S201B user guide](https://www.handsontec.com/dataspecs/sensor/Water%20Flow%20Sensor.pdf) |
| DS18B20 | [Analog Devices DS18B20 product page and datasheet](https://www.analog.com/en/products/DS18B20.html) |
| Pico 2 / MicroPython | [Raspberry Pi Pico 2 specifications](https://www.raspberrypi.com/products/raspberry-pi-pico-2/); [Raspberry Pi MicroPython documentation](https://www.raspberrypi.com/documentation/microcontrollers/micropython.html); [MicroPython RP2 OneWire reference](https://docs.micropython.org/en/latest/rp2/quickref.html) |

The YF-S201 supplier/vendor descriptions are not uniform: the published accuracy may be ±5% or ±10% depending on the exact variant and supplier. Some product pages label a pressure value as a maximum or proof pressure rather than a continuous working pressure. The project must not use any such value as the permitted system pressure without a controlled specification from the exact supplier. A calibration curve for the exact delivered unit is mandatory.

Retail price observations and the partial small-electronics subtotal are recorded in `phase-0-cost-and-availability-screen.md`. They are not a total-system price or formal quotations. The exact pressure transducer, pump delivered price, isolated supply, protection, plumbing, calibration references, freight, taxes and supplier-confirmed variants remain unpriced.
