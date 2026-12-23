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
Availability of the monitoring, communication, or control function represented in the model. Monitoring availability and command authority may need separate variables.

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
