# Phase 0 — Physical Demonstrator Selection

**Decision:** Select a low-voltage DC recirculating water-pumping loop as the provisional demonstrator for Phases 0–1.

| Criterion | Water pump loop | Process-cooling loop | Production-utility loop |
|---|---|---|---|
| Direct service measure | Flow and pump head | Flow and temperature delivery | Process-specific |
| Electrical measurement | Direct DC voltage/current | Additional thermal equipment | Potentially many components |
| Thermal behaviour | Pump/motor and water temperatures | Strong thermal relevance, more complex heat load | Process-specific |
| Repeatability | Good potential with fixed geometry | Good after longer stabilisation | More operating states |
| Safety/complexity | Manageable only with current-limited low voltage, water containment, pressure-rated fittings and supervision | More thermal hazards/components | Highest likely complexity |
| Cost exposure | Low-cost ADC/microcontroller and hobby sensors listed locally; calibrated pressure transmitter, pump revision, supply and fittings need quotations | Additional heat source/sink, exchanger and temperature/flow channels | Most hardware and integration costs; process-specific sourcing |
| Parts availability | ADS1115, Pico 2, YF-S201 and generic DS18B20 probes appear in Pakistan retail listings; exact pump and industrial pressure transmitter are quote-dependent | Depends on exchanger and heat-load availability | Depends on selected process and instrumentation |
| Attribution | Relatively clear for one pump | Heat-load and exchanger effects can confound | Multiple production steps confound |

## Selection rationale

The pump loop permits separate measurement of electrical input, hydraulic output, and pump/water/ambient temperature. Local public listings suggest that a low-rate ADS1115/Pico measurement route may keep the small-electronics portion inexpensive; however, the calibrated differential-pressure transmitter, exact pump revision, current-limited supply, fittings and calibration standards dominate unresolved cost. See `phase-0-cost-and-availability-screen.md`. It establishes a transparent baseline before adding a controlled heat exchanger or multi-step production process.

## Provisional boundary

Included: rated low-voltage DC supply output; pump/motor; pressure measurement points; flow path; reservoir and return; ambient environment; local measurement/logging chain.

Excluded: upstream mains distribution, grid dynamics, live OT, remote control networks, water treatment, industrial production, and economic/national infrastructure transmission.


## Component datasheet screen

A manufacturer-documented preferred candidate (TOPSFLO TL-B10-C12-0905) is screened in `candidate-component-datasheet-review.md`. Its manufacturer page lists a 12 V DC, 1.38 A, 9 L/min maximum-flow, 5 m maximum-head variant and specifies pure-water media, but dry running is prohibited and the pump is not self-priming. A manufacturer flow/head curve is linked in the review. The earlier Davies, Craig EBP23 is retained as a rejected alternative because the manufacturer's general EBP guidance recommends glycol/water coolant. The TOPSFLO candidate is not yet frozen into the procurement BOM: startup current, allowable continuous pressure, wiring protection, exact port details, and controlled datasheet revision still require supplier confirmation.

## Safety hold point

Some candidate models and manufacturer datasheets have now been screened in candidate-component-datasheet-review.md and phase-1-candidate-instrumentation-and-bom.md. No complete supplier-frozen BOM or site-specific operating envelope has been approved. Before assembly, verify every exact component revision, record all ratings and installation restrictions, and use the strictest applicable manufacturer limit. Require an isolated current-limited low-voltage supply, suitable fuse/enclosure, secured tubing/reservoir, drip containment, water/electrical separation, strain relief, manual isolation, and competent supervision. Any upstream mains equipment must be certified and handled by a competent authorised person. Stop for leakage, overheating, unexpected current, unstable mounting, damaged insulation, or abnormal behaviour.

**This report does not authorise construction or energising.** A component-specific hazard review and approved safe operating procedure are mandatory.
