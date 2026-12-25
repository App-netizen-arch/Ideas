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
| C_th | Physical lumped thermal capacitance; requires an independent measurement/constraint for separate estimation | J/K |
| G_th | Physical thermal conductance; not separately identified from temperature alone | W/K |
| beta | Physical loss-power fraction; not separately identified from temperature alone | dimensionless, [0,1] |
| theta_1=beta/C_th | Effective heating coefficient fitted from temperature trajectories | K/J |
| theta_2=G_th/C_th | Effective thermal decay coefficient fitted from transient trajectories | 1/s |
| a_E | Available electrical power divided by a declared reference, capped at 1 | dimensionless |
| c_m(t;W) | Valid received scheduled telemetry samples / scheduled samples in window W | [0,1] or N/A |
| c_a(t;W) | Successfully executed and verified actuator commands / valid commands issued in window W | [0,1] or N/A |
| Q_req | Declared required flow | m^3/s |
| S=min(Q/Q_req,1) | Normalized service; raw Q is retained | [0,1] |
| L_s=integral(1-S)dt | Cumulative service deficit | s |

Temperature is stored internally in kelvin: T_K=T_C+273.15. Temperature differences have the same numeric magnitude in kelvin and Celsius. Measure T_w to document the fluid state used for the density value rho(T_w); the baseline may use a constant reference density only when the measured temperature variation justifies that approximation. T_w is not an additional thermal state in the candidate one-node pump-surface model.

### Operational definition of availability measures

The availability measures are finite-window functional ratios, not instantaneous failure probabilities.

For a declared window `W_k = [t_k, t_k + Delta t)`, define the finite-window ratio:

```
c_m,k = N_valid_telemetry,k / N_scheduled_telemetry,k
```

A telemetry sample counts as valid only if it is received within the preregistered lateness allowance and passes the declared channel, timestamp, range, and quality checks. The sampling schedule and lateness allowance must be recorded. If no samples were scheduled in the window, `c_m,k` is undefined/N/A. A rolling representation `c_m(t;W)` uses the same rule over the declared trailing window `W`.

For the command path, define:

```
c_a,k = N_successfully_verified_commands,k / N_valid_commands_issued,k
```

A command counts as successful only when the specified actuator reaches the requested state within the preregistered deadline and that state is confirmed by an independent status or measurement channel. The command types, actuator, deadline, verification channel, and window must be recorded. If no valid commands were issued, `c_a,k` is undefined/N/A. In the manually operated Phase 1 baseline, where the logger has no authority over the pump, `c_a` is N/A; it must not be silently assigned 1.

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

### 3.4 Lumped thermal balance and identifiable parameterization

The physical balance is
\[
C_{\rm th}\frac{dT_p}{dt}
=\beta P_{\rm loss}-G_{\rm th}(T_p-T_a),
\quad C_{\rm th}>0,\quad G_{\rm th}>0,\quad 0\le\beta\le1.
\]

For temperature-trajectory calibration, define
\[
\theta_1=\frac{\beta}{C_{\rm th}}\quad[\mathrm{K/J}],
\qquad
\theta_2=\frac{G_{\rm th}}{C_{\rm th}}\quad[\mathrm{s^{-1}}],
\]
so the observation model is
\[
\boxed{\frac{dT_p}{dt}=\theta_1P_{\rm loss}-\theta_2(T_p-T_a).}
\]

This is an exact reparameterization of the stated one-node balance, not a new physical law. The two effective coefficients are the quantities that temperature trajectories can identify, subject to sufficiently informative measured inputs and transients.

**Structural identifiability limitation.** For any common scale factor \(\lambda>0\) for which the physical bounds remain satisfied,
\[
(C_{\rm th},G_{\rm th},\beta)\mapsto
(\lambda C_{\rm th},\lambda G_{\rm th},\lambda\beta)
\]
leaves both \(\theta_1\) and \(\theta_2\), and therefore the entire temperature differential equation, unchanged. Thus \(C_{\rm th}\), \(G_{\rm th}\), and \(\beta\) are not generally separately identifiable from temperature trajectories alone. The model must be calibrated by fitting \(\theta_1,\theta_2\) directly. The physical triplet must not be fitted as three independent free parameters to the same temperature-only data.

The fitted pair also requires **practical** identifiability. Calibration data must include transients and sufficiently varied \(P_{\rm loss}\) and \(T_a\). At a single steady state, only the equilibrium gain \(\theta_1/\theta_2\) is available; the transient decay is needed to estimate \(\theta_2\) separately. Report the sensitivity/information-matrix rank, conditioning, uncertainty, and correlation of the two fitted coefficients. If the rank is deficient or estimates are too uncertain, report only the identifiable combination and mark a two-parameter calibration inconclusive.

For constant \(P_{\rm loss}\) and \(T_a\), with \(\theta_2>0\):
\[
T_\infty=T_a+\frac{\theta_1}{\theta_2}P_{\rm loss},
\qquad
T_p(t)=T_\infty+(T_p(t_0)-T_\infty)e^{-\theta_2(t-t_0)}.
\]
The time constant is \(\tau=1/\theta_2\). If \(\theta_2=0\), there is no finite equilibrium unless \(\theta_1P_{\rm loss}=0\); with nonzero input the limiting solution is linear in time.

To recover the individual physical quantities, one additional independent scalar constraint is needed, such as a defensible independent measurement of \(C_{\rm th}\). If \(C_{\rm th}\) is independently known, derive \(G_{\rm th}=\theta_2C_{\rm th}\) and \(\beta=\theta_1C_{\rm th}\), and verify \(0\le\beta\le1\). Without such independent evidence, retain \(\theta_1,\theta_2\) as the calibrated parameters and do not claim separate estimates of the physical triplet.

The analytical expression is a software benchmark, not a calibrated pump prediction.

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

No pump curve, component rating, density correction, friction factor, or fitting coefficient is fabricated. Record the exact source revision. Fit theta1 and theta2 from designated temperature calibration trajectories, and report local sensitivity rank/conditioning and parameter uncertainty. Do not fit C_th, G_th, and beta as three free parameters from temperature-only observations. Recover any individual physical quantities only when an independent measurement or justified constraint is available. Keep separate runs for held-out evaluation.

## 8. Candidate instrumentation design

The candidate channels, DAQ, microcontroller interface, sensor options, and provisional bill of materials are recorded in `phase-1-candidate-instrumentation-and-bom.md`. It is a desk-reviewed candidate architecture only; exact supplier configuration, fitting compatibility, grounding, signal levels and site-specific safety approval remain hold points.

## 9. Phase 1 completion boundary

**Complete:** system boundary; variable/unit register; baseline electrical, hydraulic, loss, thermal, service, and telemetry definitions; dimensional and limiting-case specification; Python and Lean specification.

**Still open:** exact parts/datasheets; component-specific hazard review and supervised construction approval; assembly; instrument calibration/synchronization; repeat baseline data; confirmation that measured apparatus outputs correspond to model variables. Therefore the integrated physical Phase 1 exit gate is not passed.
