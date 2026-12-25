# Division 03 — Physical Model Research Plan

## Mission

Build a small, safe, measurable laboratory demonstrator of selected industrial utility dependencies. Its purpose is to test local physical and operational mechanisms represented by the mathematical and Python models.

The demonstrator is not a miniature national grid, port, factory network, or financial market. Its conclusions must remain limited to the mechanisms and operating envelope actually tested.

## Provisional demonstrator

The preferred starting concept is a **low-voltage recirculating water-pumping utility system**:

- Small reservoir and closed water loop.
- Low-voltage DC pump and rated power supply.
- Flow measurement and temperature measurement.
- Voltage/current or power measurement through suitable isolated instrumentation.
- Commercial data-acquisition or sensor interface.
- Host computer using Python for logging, analysis, and comparison.
- Manual emergency stop and physical isolation.
- Drip management and separation of water from electrical equipment.

Phase 0 must compare this concept with process cooling and other small utility demonstrators before final selection.

## Safety and test boundaries

- Use a suitably rated, current-limited low-voltage DC supply for the prototype.
- Do not expose the apparatus to live grid faults, high-voltage switching, uncontrolled heating, flooding, or destructive tests.
- Do not open, modify, or test live industrial control equipment.
- Keep the prototype physically and digitally isolated from operational technology and public networks.
- Represent control failures through benign methods: sensor disconnection, delayed/missing telemetry, or synthetic invalid values in a local test environment.
- Stay within every component manufacturer's operating limits.
- Use appropriate fusing, enclosure, strain relief, water containment, and emergency isolation.
- Any upstream mains-powered equipment must be certified and handled according to local electrical safety requirements by a competent, authorised person. Laboratory construction and testing require suitable supervision.
- Stop testing if leakage, overheating, unexpected current, unstable mounting, damaged insulation, or abnormal equipment behaviour occurs.

The risk assessment and safe operating procedure must be approved before assembly or testing.

## Phase 0 — Selection and feasibility

1. Compare candidate demonstrators: water pumping, recirculating process cooling, and a simple production-utility loop.
2. Score industrial relevance, cost, safety, measurability, repeatability, availability of parts, and correspondence with model variables.
3. Define the system boundary and what the model will not represent.
4. Identify a safe operating envelope based on actual component datasheets.
5. Prepare a preliminary bill of materials and calibration plan.
6. Create a hazard register covering electricity, water, heat, moving parts, and data acquisition.
7. Select a prototype only after a feasibility and safety review.

**Deliverables:** option comparison, selected demonstrator specification, preliminary bill of materials, hazard register, and safe operating envelope.

## Phase 1 — Engineering design and baseline instrumentation

1. Draw a component and flow diagram.
2. Specify pump, reservoir, tubing, supply, sensors, acquisition method, and manual controls.
3. Define how flow, temperature, voltage, current/power, and control status will be measured.
4. Establish sensor range, resolution, accuracy, calibration method, and sampling interval.
5. Check the electrical ratings and water compatibility of every component.
6. Define a stable baseline operating point and repeatability procedure.
7. Prepare an assembly and commissioning checklist.

**Deliverables:** engineering drawing, bill of materials, instrument specification, calibration protocol, and baseline procedure.

## Phase 2 — Assembly and baseline characterisation

1. Assemble the system only after safety approval.
2. Inspect wiring, connectors, fuses, water containment, mounting, and isolation.
3. Commission at the lowest suitable safe operating condition.
4. Verify each sensor against a reference or documented calibration method.
5. Collect repeated normal-operation measurements.
6. Estimate measurement noise, drift, and repeatability.
7. Compare observed energy input and service output with the baseline mathematical model.

**Deliverables:** assembled demonstrator, commissioning record, calibration records, baseline dataset, and measurement uncertainty estimate.

## Phase 3 — Controlled disturbance experiments

Experiments proceed from individual disturbances to combinations. The research protocol must define intensity, duration, order, repeat count, stopping conditions, and expected observations before a run.

Candidate tests:
- Energy limitation using a rated, current-limited supply setting or a controlled reduction within component specifications.
- Mild environmental/thermal variation within equipment limits.
- Control/telemetry loss using disconnected sensors, deliberately delayed records, or synthetic invalid values in the isolated host-side data path.
- Paired and compound combinations after individual behaviour is understood.

Do not cause destructive equipment failures. Do not run cyberattacks, malware, penetration tests, or fault injection against live or third-party systems.

**Deliverables:** approved test protocol, run logs, time-series measurements, observed service effects, and deviations report.

## Phase 4 — Recovery and resilience experiments

1. Define a consistent start state for each test.
2. Measure service restoration after each approved disturbance.
3. Compare manual restoration with safe reserve or redundancy arrangements if included in the design.
4. Record the time to restore component function and the time to restore measured service.
5. Repeat selected runs to quantify variability.
6. Document operator intervention and any dependency on unavailable resources.

**Deliverables:** recovery dataset, resilience comparison, repeatability assessment, and revised operating procedure.

## Phase 5 — Industrial relevance

1. Select one real industrial process with a comparable utility dependency.
2. Identify common and non-common features between the process and demonstrator.
3. Use published or permissioned information for energy intensity, operating patterns, output, and downtime where available.
4. Interview or consult qualified practitioners only with appropriate permission and attribution.
5. Map measurements to industrial quantities with explicit scaling assumptions.
6. State which conclusions cannot transfer from the small prototype to an industrial facility or international network.

**Deliverables:** industrial comparison, evidence table, transferability analysis, and case-study report.

## Phase 6 — Experimental validation and uncertainty

1. Repeat key experiments under the predeclared protocol.
2. Recheck sensor calibration and quantify measurement uncertainty.
3. Compare observed trajectories with Python predictions using metrics selected before analysis.
4. Investigate systematic discrepancies and possible missing physics.
5. Separate calibration experiments from validation experiments.
6. Document data exclusions and never silently discard inconvenient runs.
7. Review safety events, near misses, and protocol deviations.

**Deliverables:** validation dataset, prediction-versus-measurement report, uncertainty analysis, and experimental limitations register.

## Phase 7 — Final apparatus and documentation

1. Produce the final component diagram and bill of materials.
2. Publish the safe operating procedure, calibration details, and experiment protocols.
3. Archive raw and processed data with units and metadata.
4. Record the exact Python package version used for analysis.
5. Document repeatability, uncertainties, deviations, and maintenance requirements.
6. Prepare photographs or diagrams only where safe and permitted.

**Deliverables:** physical-model technical report, final experiment dataset, build documentation, calibration records, and safety documentation.

## Physical-model acceptance checklist

- [ ] The demonstrator has a defined industrial analogue and explicit limitations.
- [ ] All components operate within manufacturer ratings.
- [ ] A documented safety assessment exists.
- [ ] Measurement methods and uncertainties are stated.
- [ ] Baseline behaviour is repeatable.
- [ ] Individual disturbances are characterised before combinations.
- [ ] Control faults are simulated benignly in an isolated setup.
- [ ] Recovery is measured consistently.
- [ ] Results can be compared with Python model outputs.
- [ ] The apparatus is not represented as proof of global market behaviour.


## Phase 0–1 implementation record (24 December 2026)

prototype-selection.md compares the Phase 0 candidates and selects a low-voltage DC recirculating pump loop provisionally. The TOPSFLO TL-B10-C12-0905 is the preferred water-compatible pump candidate; the candidate instrument architecture is documented in phase-1-candidate-instrumentation-and-bom.md, with the Setra Model 230 wet/wet differential-pressure candidate assessed in pressure-transducer-candidate-review.md. The measurement plan covers flow, corrected pump pressure rise, DC terminal voltage/current, pump/motor temperature, ambient temperature, and bulk-water temperature.

Several candidate instruments and manufacturer specifications have been screened, and local public-listing price observations are summarised in phase-0-cost-and-availability-screen.md. The ADS1115/Pico route is the lower-cost acquisition candidate; the MCC USB DAQ is an optional higher-end alternative. The BOM is not supplier-frozen. Startup current, Setra availability and pressure-line installation, media compatibility, DAQ grounding/signal-level compatibility, pump port/fitting details, and exact component revisions require confirmation. Therefore no site-specific safe operating envelope or safety approval is claimed. A supervised component-specific hazard review, procurement freeze, commissioning, calibration, and repeatable baseline measurements remain mandatory before the physical Phase 1 gate can pass.
