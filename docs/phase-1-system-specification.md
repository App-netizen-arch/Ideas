# Phase 1 — System Boundary, Variables, Units, and Baseline Physics

**System:** low-voltage DC recirculating water-pumping utility loop.  
**Status:** mathematical baseline specified; hardware-specific parameterisation and calibration pending.

## 1. Boundary

The system begins at the DC supply output terminals and ends at hydraulic service output. It includes a pump/motor, inlet and outlet pressure taps, flow path, reservoir, return, ambient environment, and local measurement/logging chain. The measurement chain is recorded separately from the physical service path.

If a manually operated pump continues to run while a logger is unavailable, telemetry loss is an observability loss, not automatically physical service loss. Command/actuation availability enters the physical path only when the design actually depends on it.

## 2. Variables and SI units

| Symbol | Definition | Unit |
|---|---|---|
| V, I | DC voltage and current at pump terminals | V, A |
| P_e=VI | DC electrical input power | W |
| E_e=integral P_e dt | Electrical energy over a declared window | J |
| Q | Volumetric flow rate | m^3/s |
| Δp_p | Corrected total-pressure rise across pump | Pa |
| H_p=Δp_p/(rho g) | Pump total head when total-pressure correction is included | m |
| rho | Fluid density at reference temperature | kg/m^3 |
| g | Gravitational acceleration | m/s^2; declared 9.80665 |
| P_h=Q Δp_p=rho g Q H_p | Useful hydraulic output power | W |
| P_loss=P_e-P_h | Non-hydraulic power difference across chosen boundary | W |
| T_p, T_a, T_w | Pump/motor thermal-node, ambient, and bulk-water absolute temperatures | K internally |
| C_th | Effective lumped thermal capacitance | J/K |
| G_th | Effective thermal conductance to ambient | W/K |
| beta | Fraction of P_loss entering selected thermal node | dimensionless, [0,1] |
| a_E | Available electrical power divided by a declared reference, capped at 1 | dimensionless |
| c_m(t;W) | Valid received scheduled telemetry samples / scheduled samples in window W | [0,1] or N/A |
| c_a(t;W) | Successfully executed and verified actuator commands / valid commands issued in window W | [0,1] or N/A |
| Q_req | Declared required flow | m^3/s |
| S=min(Q/Q_req,1) | Normalized service; raw Q is retained | [0,1] |
| L_s=integral(1-S)dt | Cumulative service deficit | s |

Temperature is stored internally in kelvin: T_K=T_C+273.15. Temperature differences have the same numeric magnitude in kelvin and Celsius. Measure T_w to document the fluid state used for the density value rho(T_w); the baseline may use a constant reference density only when the measured temperature variation justifies that approximation. T_w is not an additional thermal state in the candidate one-node pump-surface model.

### Operational definition of availability measures

The availability measures are finite-window functional ratios, not instantaneous failure probabilities.

For a declared window (W_k=[t_k,t_k+Delta t)), define
[
c_{m,k}=rac{N_{mathrm{valid telemetry},k}}{N_{mathrm{scheduled telemetry},k}}.
]
A telemetry sample counts as valid only if it is received within the preregistered lateness allowance and passes the declared channel, timestamp, range, and quality checks. The sampling schedule and lateness allowance must be recorded. If no samples were scheduled in the window, (c_{m,k}) is undefined/N/A. A rolling representation (c_m(t;W)) uses the same rule over the declared trailing window (W).

For the command path, define
[
c_{a,k}=rac{N_{mathrm{successful verified commands},k}}{N_{mathrm{valid commands issued},k}}.
]
A command counts as successful only when the specified actuator reaches the requested state within the preregistered deadline and that state is confirmed by an independent status or measurement channel. The command types, actuator, deadline, verification channel, and window must be recorded. If no valid commands were issued, (c_{a,k}) is undefined/N/A. In the manually operated Phase 1 baseline, where the logger has no authority over the pump, (c_a) is N/A; it must not be silently assigned 1.

These measures describe observed functional availability over the stated window. They are not component reliability probabilities.

## 3. Baseline equations

### 3.1 Electrical input

\[
P_e(t)=V(t)I(t), \qquad E_e(t_0,t_1)=\int_{t_0}^{t_1}P_e(t)\,dt.
\]

This is for DC terminal measurements. An AC pump requires true-power measurement including power factor/waveform effects; the DC formula must not be reused without change.

### 3.2 Hydraulic output

\[
H_p=\frac{\Delta p_p}{\rho g},\qquad
P_h=Q\Delta p_p=\rho gQH_p.
\]

Here delta-p must represent total-pressure rise. Where inlet/outlet elevation or pipe velocity differs materially, use:

\[
H_p=\frac{p_o-p_i}{\rho g}+\frac{v_o^2-v_i^2}{2g}+(z_o-z_i).
\]

For a circular pipe:

\[
H_{sys}=\Delta z+\left(f\frac{L}{D}+\sum_j K_j\right)\frac{v^2}{2g},
\qquad v=\frac{4Q}{\pi D^2}.
\]

The Darcy friction factor and fitting coefficients are sourced or measured, never guessed. In a closed loop at equal free-surface levels net static lift may be zero, but friction/minor losses remain. The operating point depends on the exact pump curve and system curve.

### 3.3 Energy consistency

\[
P_{loss}=P_e-P_h,\qquad \eta_{wire\to water}=\frac{P_h}{P_e}\quad(P_e>0).
\]

A consistent quasi-steady baseline requires 0 <= P_h <= P_e. An observed efficiency above one is an inconsistency to investigate (boundary, units, timing, calibration, or uncertainty), not a value to clip. The residual P_loss is not a direct calorimetric measurement of heat. During startup, shutdown, or changing flow/speed, it can also contain rates of change of stored rotational, magnetic, and fluid energy, as well as unmeasured transfers. Treat it as an effective non-hydraulic residual only under a declared quasi-steady boundary or after adding the relevant storage terms.

### 3.4 Lumped thermal balance

\[
C_{th}\frac{dT_p}{dt}
=\beta P_{loss}-G_{th}(T_p-T_a),
\quad C_{th}>0,\quad G_{th}>0,\quad 0\le\beta\le1.
\]

This is a first-order approximation over a limited operating range. Parameters C_th, G_th, and beta need calibration. Beta is an empirical fraction of the non-hydraulic residual entering the selected thermal node; it is not assumed to be one and is not inferred from the energy difference alone. The model assumes one representative thermal node, measured ambient temperature, effective constant heat conductance, and approximately constant loss partition. Flow-dependent cooling, multiple thermal masses, radiation, changing properties, and sensor lag may require a richer model.

For constant inputs:

\[
T_\infty=T_a+\frac{\beta P_{loss}}{G_{th}},\qquad
T_p(t)=T_\infty+(T_p(t_0)-T_\infty)\exp\left[-\frac{G_{th}}{C_{th}}(t-t_0)\right].
\]

Time constant tau=C_th/G_th seconds. This is an analytical software benchmark, not a calibrated pump prediction.

### 3.5 Service and deficit

\[
S(t)=\min\left(\frac{Q(t)}{Q_{req}},1\right),\quad Q_{req}>0,
\qquad
L_s=\int_{t_0}^{t_1}[1-S(t)]dt.
\]

S is dimensionless; L_s has units of time. Compare scenarios using the same declared integration window.

## 4. Deterministic component logic

The physical service path is operational only when all required series-path components (supply, pump, hydraulic path) are operational. This is deterministic functional-availability bookkeeping, not a probabilistic reliability model. A probability such as (R(t)=P\{\text{component operates throughout }[0,t]\}), a failure rate, or an MTBF requires an appropriate stochastic model and defensible lifetime/failure data; none is estimated in Phase 1. Do not multiply component reliability probabilities without justified independence. Monitor-only telemetry is not part of the physical series path.

## 5. Boundary conditions

- One selected pump and fixed, documented loop geometry.
- Clean water; constant reference density in the simplest baseline.
- Stable nominal DC supply and pump configuration.
- No imposed disturbance in the baseline.
- Ambient temperature measured near the apparatus; bulk-water temperature T_w measured at a documented point for density/provenance checks.
- Flow, pressure, voltage, current, and temperature synchronized to one clock or documented time alignment.
- Baseline starts after a declared settling criterion.
- No failure rates or climate-event probabilities inferred from short lab runs.

## 6. Analytical/limiting cases

1. Q=0 or delta-p=0 implies P_h=0.
2. V=0 or I=0 implies P_e=0.
3. For P_e>0 and 0<=P_h<=P_e, efficiency is in [0,1] and P_loss is nonnegative.
4. At T_p=T_a+beta P_loss/G_th, the thermal derivative is zero.
5. With P_loss=0, temperature relaxes toward ambient when G_th>0.
6. With G_th=0, heating is linear at rate beta P_loss/C_th; finite equilibrium is not defined unless heat input is zero.
7. Q>=Q_req>0 gives S=1; Q=0 gives S=0.
8. For S in [0,1], cumulative deficit is nonnegative over increasing time.

## 7. Parameter provenance

No pump curve, component rating, density correction, thermal parameter, friction factor, or fitting coefficient is fabricated. Record the exact datasheet/source revision. Identify C_th, G_th, and beta from designated calibration runs. Keep separate runs for later held-out evaluation. If the data cannot identify parameters separately, report non-identifiability.

## 8. Candidate instrumentation design

The candidate channels, DAQ, microcontroller interface, sensor options, and provisional bill of materials are recorded in `phase-1-candidate-instrumentation-and-bom.md`. It is a desk-reviewed candidate architecture only; exact supplier configuration, fitting compatibility, grounding, signal levels and site-specific safety approval remain hold points.

## 9. Phase 1 completion boundary

**Complete:** system boundary; variable/unit register; baseline electrical, hydraulic, loss, thermal, service, and telemetry definitions; dimensional and limiting-case specification; Python and Lean specification.

**Still open:** exact parts/datasheets; component-specific hazard review and supervised construction approval; assembly; instrument calibration/synchronization; repeat baseline data; confirmation that measured apparatus outputs correspond to model variables. Therefore the integrated physical Phase 1 exit gate is not passed.
