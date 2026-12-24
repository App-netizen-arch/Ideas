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
                                    MCC USB-1608FS-Plus
                                             | USB
                                             v
Linux host running project Python logger
                                             ^
                                             | USB serial
                                   Raspberry Pi Pico 2
                                    +-- I2C: INA260
                                    +-- 1-Wire: two DS18B20 probes
                                    +-- pulse input: YF-S201 via 5 V to 3.3 V level translator

YF-S201 is installed in the water return/measurement run only after its
pressure rating, flow direction, pipe adapters and calibration are checked.
```

The host computer remains responsible for experiment metadata, time-series storage, processing, numerical analysis and figures. Pico 2 firmware is MicroPython for sensor interfacing only; it is not a second simulation engine. The USB DAQ is read from Python using the MCC Linux library.

## 2. Candidate component register

| Subsystem | Preferred candidate | Manufacturer/source specification | Engineering status |
|---|---|---|---|
| Pump | TOPSFLO TL-B10-C12-0905 | 12 V DC; 1.38 A rated; 9 L/min maximum flow; 5 m maximum head; pure-water medium; continuous duty; not self-priming; dry-running prohibited | Preferred pump candidate; obtain controlled datasheet, startup current, port drawing and continuous-pressure confirmation |
| Pump supply | Certified isolated 12 V DC laboratory supply with adjustable current limit | Final current capacity and protection depend on verified startup/inrush current and pump instructions | No make/model or current-limit/fuse value frozen |
| DC voltage/current/power | Adafruit INA260 breakout, product 4226 (TI INA260) | High- or low-side DC measurement; 0–36 V bus; ±15 A continuous device rating; 16-bit; I2C; integrated 2 mΩ shunt; TI maximum system gain error 0.15% and offset 5 mA | Suitable electrical range candidate; requires calibration/reference check and correct high-side wiring; not galvanically isolated |
| Differential pump pressure | Honeywell FP5000, proposed configuration `NDW1KF,1AK,2AN,5A,6M,7BA` | Wet/wet differential; 100 kPa full-scale; 0.10% FSS accuracy option; 0–5 V output; 9–28 V supply, less than 6 mA; 0–60 °C compensation; 1/4-18 NPT female ports; DIN A 43650 connector | Configuration for supplier quotation only. Confirm code and port availability; common-mode line-pressure effect is material (see §3) |
| Analog DAQ | MCC USB-1608FS-Plus, Digilent SKU 6069-410-015 | Eight simultaneous single-ended analog inputs; 16-bit; selectable ±10/±5/±2/±1 V; up to 100 kS/s/channel; one 32-bit event counter; eight digital I/O; Linux and Python support | Suitable DAQ candidate; verify host OS/library compatibility and analog grounding before purchase |
| Flow | YF-S201 Hall-effect pulse sensor, exact vendor variant to be confirmed | 5 V TTL output; vendor-listed range 1–30 L/min; 450 pulses/L; vendor accuracy specification varies (±5% or ±10% across variants/suppliers) | Low-cost candidate only. Calibrate by timed gravimetric collection across actual operating range; never use the generic K-factor as a calibrated result |
| Flow pulse interface | Raspberry Pi Pico 2 with a 5 V-tolerant level translator/divider selected by supervisor | Pico 2 supports USB, I2C, GPIO and MicroPython; its GPIO is not to be exposed directly to the sensor's 5 V output | Interface candidate; input protection and pulse-counting timing must be verified |
| Temperature | Two genuine Analog Devices DS18B20 devices (pump surface and ambient) | 1-Wire; −55 to +125 °C; ±0.5 °C specified from −10 to +85 °C; 9–12-bit output | Sensor candidate. Probe sheath, surface contact, mounting and thermal lag require whole-assembly calibration/characterisation |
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

The FP5000 0–5 V output is connected to one MCC analog input only after the sensor supply, return, output return, DAQ ground and any isolation arrangement are resolved in a reviewed wiring diagram. The DAQ's analog channels are single-ended; grounding must not create a hazardous or misleading loop.

The YF-S201 output is specified as 5 V TTL. Use a verified level translator or input protection before any 3.3 V Pico GPIO. Do not connect a 5 V signal directly to an unprotected 3.3 V microcontroller pin. Use the DAQ event counter instead only if the exact digital input levels and wiring are confirmed by its controlled manual.

## 5. Sampling and synchronisation proposal

For an initial steady-state baseline, use a common experiment clock and a target record interval of 1 s for electrical and pressure channels. Capture raw YF-S201 pulse timestamps/counts in the Pico and retain the pulse count window and actual elapsed time; calculate flow from calibrated pulses-per-volume, not from nominal frequency alone. Record pump-surface and ambient temperatures at 1 s or the fastest stable update supported by the DS18B20 conversion setting. The DS18B20 conversion delay and the flow sensor's pulse quantisation must be reflected in timestamps and uncertainty.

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

**This register completes a candidate measurement architecture, not a final approved procurement BOM.** No part has been purchased, calibrated, physically tested, or approved for energising.

## 8. Manufacturer and technical references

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

No local PKR cost estimate is included because the final variants, supply, fittings, and calibration references are not frozen and no current supplier quotations have been obtained. A costed BOM is a procurement step after the engineering hold points close.
