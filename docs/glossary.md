# Glossary and Shared Notation

This is the working project glossary. Definitions may be revised through the decision log.

## Terms

**3C Cascading Risk**  
Working name for the coupled risk studied here: interactions among energy-system disruption, climate/physical infrastructure strain, and cyber/control-system unavailability.

**CCIS**  
In this project, Cyber & Climate Infrastructure Strain. The term is retained from the initial problem statement; the exact operational boundary is specified by each model.

**Energy availability**  
Fraction or measure of energy service available relative to a clearly defined reference. It is not the same as stored energy or power.

**Climate/physical strain**  
Environmental or climate-related conditions that affect equipment or process performance, such as elevated ambient temperature or a documented physical hazard. The initial demonstrator focuses on safe, bounded thermal variation.

**Control/communication availability**  
A window-based functional measure, not a failure probability. The Phase 1 baseline separates monitoring/telemetry completeness (c_m) from command/actuation success (c_a). Their operational definitions and undefined cases are specified in phase-1-system-specification.md.

**Service level**  
Measured useful process output relative to a stated baseline or required level.

**Dependency**  
A documented relationship through which the state or output of one component affects another component's operation.

**Compound disturbance**  
Two or more disturbance types present in the same experiment or model scenario.

**Cascade**  
A sequence in which degradation or failure of one component contributes to degradation of one or more dependent components. Simultaneous independent failures are not automatically a cascade.

**Recovery**  
The process by which a component or system restores a declared level of operation or service.

**Resilience**  
A defined capacity to maintain, adapt, or restore service under specified disturbances. The metric must be stated.

**Calibration**  
Estimating model parameters using designated observations.

**Validation**  
Assessing model performance using observations not used for the calibration being evaluated, where data volume permits.

## Candidate symbols

| Symbol | Working meaning | Unit/scale |
|---|---|---|
| \(e_i(t)\) | Energy availability of component i | Normalized [0,1] if defined as a fraction |
| \(T_i(t)\) | Temperature of component i | K or °C; use consistently |
| \(c_i(t)\) | Control/communication availability | Normalized [0,1] if defined as a fraction |
| \(s_i(t)\) | Service level of component i | Normalized [0,1] if defined against a reference |
| \(r_i(t)\) | Recovery state of component i | Definition and scale to be approved |
| \(u(t)\) | External disturbance input | Depends on disturbance |
| \(p\) | Model parameter vector | Parameter-specific units |
| \(A_{ij}\) | Dependency or influence from component j to i | Defined per model; not assumed dimensionless |
| \(L_s\) | Cumulative service deficit | Service fraction × time, if S is normalized |

Do not reuse a symbol with a different meaning in another document without explicitly declaring the change.


## Phase 1 baseline notation

| Symbol | Definition | Unit/scale |
|---|---|---|
| V, I | DC pump-terminal voltage/current | V, A |
| P_e | Electrical input, V I | W |
| Q | Volumetric flow | m^3/s |
| delta-p_p, H_p | Corrected pump total-pressure rise/head | Pa, m |
| P_h | Hydraulic output, Q delta-p_p | W |
| P_loss | P_e-P_h within chosen boundary | W |
| T_p, T_a | Pump thermal node and ambient absolute temperature | K internally |
| C_th, G_th | Effective thermal capacitance/conductance | J/K, W/K |
| beta | Fraction of P_loss into selected thermal node; not separately identified by temperature-only calibration | [0,1] |
| theta_1 | beta/C_th, effective heating coefficient fitted from temperature trajectories | K/J |
| theta_2 | G_th/C_th, effective thermal decay coefficient fitted from temperature trajectories | 1/s |
| a_E | Available electrical source power divided by a declared reference, capped at 1 | [0,1] |
| c_m | Valid received scheduled telemetry samples divided by scheduled samples in a declared window | [0,1] or N/A |
| c_a | Successfully executed and verified actuator commands divided by valid commands issued in a declared window | [0,1] or N/A |
| Q_req, S | Required flow and capped normalized service | m^3/s, [0,1] |
| L_s | Cumulative service deficit | s |

For rolling-window notation, write `c_m(t;W)` and `c_a(t;W)`, with the window `W`, sampling schedule, valid-sample rule, command deadline, and verification rule declared. If the relevant denominator is zero, the measure is undefined/N/A, not zero or one. In the Phase 1 manually operated, logger-only baseline, `c_a` is N/A unless a separately defined actuator command path is installed. Monitoring availability and command authority are not interchangeable. If a manually operated pump continues to run while telemetry is absent, monitoring loss is not physical service failure.

## Crosswalk: general programme notation to the Phase 1 pump-loop baseline

The earlier symbols describe a possible future multi-component model. They are not all active Phase 1 state variables and must not be treated as one-to-one aliases without the following qualifications.

| General symbol | Phase 1 relationship | Important qualification |
|---|---|---|
| `e_i(t)` | No direct alias. `a_E` represents normalized available source power; `P_e` is measured consumed electrical input. | Available source power and consumed terminal power are different quantities. Do not substitute one for the other. |
| `T_i(t)` | `T_p` for the selected pump/motor thermal node; `T_a` is ambient and `T_w` is bulk water. | These are distinct measurement locations/roles, not interchangeable temperatures. |
| `c_i(t)` | Split into `c_m(t;W)` and `c_a(t;W)`. | Monitoring/telemetry and command/actuation use different denominators and can have different operational consequences. |
| `s_i(t)` | `S(t) = min(Q/Q_req, 1)`. | The Phase 1 service variable is derived from measured flow; raw `Q` is retained. |
| `r_i(t)` | Not defined in Phase 1. | Recovery-state dynamics belong to the later recovery phase. |
| `u(t)` | A future exogenous input or disturbance. | The Phase 1 baseline has declared boundary conditions and no imposed disturbance. |
| `p` | A future model parameter vector; Phase 1 parameters are individually listed in the parameter register. | Each parameter retains its own units, provenance, and identification method. |
| `A_ij` | Future directed, typed dependency relation. | Dependency edges and coupling functions are Phase 2 deliverables, not part of the uncoupled Phase 1 baseline. |

The deterministic series-path logic in Phase 1 is a functional operating rule. It is not a probability-based reliability model and supplies no failure probabilities, MTBF values, or independence assumptions.
