# Phase 0 — Physical Demonstrator Selection

**Decision:** Select a low-voltage DC recirculating water-pumping loop as the provisional demonstrator for Phases 0–1.

| Criterion | Water pump loop | Process-cooling loop | Production-utility loop |
|---|---|---|---|
| Direct service measure | Flow and pump head | Flow and temperature delivery | Process-specific |
| Electrical measurement | Direct DC voltage/current | Additional thermal equipment | Potentially many components |
| Thermal behaviour | Pump/motor and water temperatures | Strong thermal relevance, more complex heat load | Process-specific |
| Repeatability | Good potential with fixed geometry | Good after longer stabilisation | More operating states |
| Safety/complexity | Manageable only with current-limited low voltage, water containment, supervision | More thermal hazards/components | Highest likely complexity |
| Attribution | Relatively clear for one pump | Heat-load and exchanger effects can confound | Multiple production steps confound |

## Selection rationale

The pump loop permits separate measurement of electrical input, hydraulic output, and temperature. It establishes a transparent baseline before adding a controlled heat exchanger or multi-step production process.

## Provisional boundary

Included: rated low-voltage DC supply output; pump/motor; pressure measurement points; flow path; reservoir and return; ambient environment; local measurement/logging chain.

Excluded: upstream mains distribution, grid dynamics, live OT, remote control networks, water treatment, industrial production, and economic/national infrastructure transmission.


## Component datasheet screen

A manufacturer-documented candidate (Davies, Craig EBP23, product code 9051) has been screened in `candidate-component-datasheet-review.md`. Its published voltage, current, flow, head, hose, temperature, and burst specifications are recorded there. The manufacturer's general EBP guidance recommends a 50% glycol/water coolant mixture, which conflicts with the current clean-water simplification until compatibility and fluid properties are confirmed. This candidate is therefore **not selected or approved**. No exact pump, supply, sensor, tubing, or fitting BOM is authorised.

## Safety hold point

No numerical voltage, current, temperature, pressure, or flow limit is declared because no component models or manufacturer datasheets have been selected. Before assembly, record all ratings and use the strictest applicable manufacturer limit. Require an isolated current-limited low-voltage supply, suitable fuse/enclosure, secured tubing/reservoir, drip containment, water/electrical separation, strain relief, manual isolation, and competent supervision. Any upstream mains equipment must be certified and handled by a competent authorised person. Stop for leakage, overheating, unexpected current, unstable mounting, damaged insulation, or abnormal behaviour.

**This report does not authorise construction or energising.** A component-specific hazard review and approved safe operating procedure are mandatory.
