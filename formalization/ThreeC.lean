module

public import Mathlib

@[expose] public section

/-!
# 3C Phase 1 formal baseline

These theorems establish dimensional identities and elementary consequences
of the Phase 1 definitions. They do not prove that a lumped thermal model
matches a physical apparatus; that requires calibration and measurements.
-/

namespace ThreeC

noncomputable section

/-- SI base-dimension exponents: mass, length, time, temperature, current. -/
structure Dim where
  mass : Int := 0
  length : Int := 0
  time : Int := 0
  temperature : Int := 0
  current : Int := 0
  deriving DecidableEq, Repr

instance : HAdd Dim Dim Dim where
  hAdd a b := ⟨a.mass+b.mass,a.length+b.length,a.time+b.time,
    a.temperature+b.temperature,a.current+b.current⟩

instance : HSub Dim Dim Dim where
  hSub a b := ⟨a.mass-b.mass,a.length-b.length,a.time-b.time,
    a.temperature-b.temperature,a.current-b.current⟩

/-- A real-valued quantity indexed by its SI dimension. -/
structure Quantity (d : Dim) where
  value : ℝ

namespace Dimension
def dimensionless : Dim := ⟨0,0,0,0,0⟩
def mass : Dim := ⟨1,0,0,0,0⟩
def length : Dim := ⟨0,1,0,0,0⟩
def time : Dim := ⟨0,0,1,0,0⟩
def temperature : Dim := ⟨0,0,0,1,0⟩
def current : Dim := ⟨0,0,0,0,1⟩
def voltage : Dim := ⟨1,2,-3,0,-1⟩
def pressure : Dim := ⟨1,-1,-2,0,0⟩
def volumeFlow : Dim := ⟨0,3,-1,0,0⟩
def density : Dim := ⟨1,-3,0,0,0⟩
def acceleration : Dim := ⟨0,1,-2,0,0⟩
def power : Dim := ⟨1,2,-3,0,0⟩
def energy : Dim := ⟨1,2,-2,0,0⟩
def heatCapacity : Dim := ⟨1,2,-2,-1,0⟩
def thermalConductance : Dim := ⟨1,2,-3,-1,0⟩
def temperatureRate : Dim := ⟨0,0,-1,1,0⟩
def thermalPowerGain : Dim := ⟨-1,-2,2,1,0⟩
def inverseTime : Dim := ⟨0,0,-1,0,0⟩
end Dimension

theorem voltage_times_current_is_power :
    Dimension.voltage + Dimension.current = Dimension.power := by decide

theorem pressure_times_volume_flow_is_power :
    Dimension.pressure + Dimension.volumeFlow = Dimension.power := by decide

theorem pressure_over_density_gravity_is_length :
    Dimension.pressure - (Dimension.density + Dimension.acceleration) =
      Dimension.length := by decide

theorem power_times_time_is_energy :
    Dimension.power + Dimension.time = Dimension.energy := by decide

theorem energy_over_temperature_is_heat_capacity :
    Dimension.energy - Dimension.temperature = Dimension.heatCapacity := by decide

theorem power_over_temperature_is_thermal_conductance :
    Dimension.power - Dimension.temperature = Dimension.thermalConductance := by decide

theorem power_over_heat_capacity_is_temperature_rate :
    Dimension.power - Dimension.heatCapacity = Dimension.temperatureRate := by decide

theorem temperature_over_energy_is_thermal_power_gain :
    Dimension.temperature - Dimension.energy = Dimension.thermalPowerGain := by decide

theorem thermal_conductance_over_heat_capacity_is_inverse_time :
    Dimension.thermalConductance - Dimension.heatCapacity = Dimension.inverseTime := by decide

/-- Multiplication adds dimensions; division subtracts dimensions. -/
def qMul {d₁ d₂ : Dim} (x : Quantity d₁) (y : Quantity d₂) :
    Quantity (d₁+d₂) := ⟨x.value*y.value⟩

def qDiv {d₁ d₂ : Dim} (x : Quantity d₁) (y : Quantity d₂) :
    Quantity (d₁-d₂) := ⟨x.value/y.value⟩

def dcInputPower (voltage current : ℝ) : ℝ := voltage*current

theorem dc_input_power_nonnegative (hV : 0 ≤ voltage) (hI : 0 ≤ current) :
    0 ≤ dcInputPower voltage current := by
  exact mul_nonneg hV hI

def hydraulicPower (flow pressureRise : ℝ) : ℝ := flow*pressureRise

theorem hydraulic_power_nonnegative (hQ : 0 ≤ flow) (hP : 0 ≤ pressureRise) :
    0 ≤ hydraulicPower flow pressureRise := by
  exact mul_nonneg hQ hP

def lossPower (electrical hydraulic : ℝ) : ℝ := electrical-hydraulic

theorem loss_power_nonnegative (h : hydraulic ≤ electrical) :
    0 ≤ lossPower electrical hydraulic := by
  exact sub_nonneg.mpr h

def efficiency (hydraulic electrical : ℝ) : ℝ := hydraulic/electrical

theorem efficiency_bounds
    (hHydraulic : 0 ≤ hydraulic) (hOrdered : hydraulic ≤ electrical)
    (hElectrical : 0 < electrical) :
    0 ≤ efficiency hydraulic electrical ∧ efficiency hydraulic electrical ≤ 1 := by
  constructor
  · exact div_nonneg hHydraulic (le_of_lt hElectrical)
  · unfold efficiency
    rw [div_le_iff₀ hElectrical]
    nlinarith

def serviceLevel (flow required : ℝ) : ℝ := min (flow/required) 1

theorem service_level_nonnegative (hFlow : 0 ≤ flow) (hRequired : 0 < required) :
    0 ≤ serviceLevel flow required := by
  unfold serviceLevel
  rcases le_total (flow / required) 1 with h | h
  · rw [min_eq_left h]
    exact div_nonneg hFlow (le_of_lt hRequired)
  · rw [min_eq_right h]
    norm_num

theorem service_level_le_one (flow required : ℝ) :
    serviceLevel flow required ≤ 1 := by
  unfold serviceLevel
  exact min_le_right _ _

theorem service_level_at_requirement (hRequired : 0 < required) :
    serviceLevel required required = 1 := by
  unfold serviceLevel
  rw [div_self (ne_of_gt hRequired)]
  exact min_self 1

/-- Composite trapezoidal service deficit for n adjacent sample intervals. -/
def trapezoidalServiceDeficit (n : ℕ) (times : Fin (n+1) → ℝ)
    (serviceValues : Fin (n+1) → ℝ) : ℝ :=
  ∑ i : Fin n,
    (times i.succ - times i.castSucc) *
      (((1-serviceValues i.castSucc) + (1-serviceValues i.succ)) / 2)

theorem trapezoidal_service_deficit_nonnegative (n : ℕ)
    (times : Fin (n+1) → ℝ) (serviceValues : Fin (n+1) → ℝ)
    (hTime : ∀ i : Fin n, times i.castSucc ≤ times i.succ)
    (hService : ∀ i : Fin (n+1), serviceValues i ≤ 1) :
    0 ≤ trapezoidalServiceDeficit n times serviceValues := by
  unfold trapezoidalServiceDeficit
  apply Finset.sum_nonneg
  intro i _
  apply mul_nonneg
  · exact sub_nonneg.mpr (hTime i)
  · apply div_nonneg
    · exact add_nonneg
        (sub_nonneg.mpr (hService i.castSucc))
        (sub_nonneg.mpr (hService i.succ))
    · norm_num

/-- RHS of C_th*T' = beta*P_loss-G_th*(T-T_a). -/
def thermalRate (C G beta lossPower temperature ambient : ℝ) : ℝ :=
  (beta*lossPower-G*(temperature-ambient))/C

def thermalEquilibrium (ambient beta lossPower G : ℝ) : ℝ :=
  ambient+beta*lossPower/G

theorem thermal_rhs_zero_at_equilibrium
    (C G beta lossPower ambient : ℝ) (hC : C ≠ 0) (hG : G ≠ 0) :
    thermalRate C G beta lossPower
      (thermalEquilibrium ambient beta lossPower G) ambient = 0 := by
  unfold thermalRate thermalEquilibrium
  field_simp [hC,hG]
  ring

/-- Effective heating coefficient theta_1 = beta / C_th. -/
def thermalTheta1 (C beta : ℝ) : ℝ := beta / C

/-- Effective decay coefficient theta_2 = G_th / C_th. -/
def thermalTheta2 (C G : ℝ) : ℝ := G / C

/-- Thermal ODE written in temperature-observation coordinates. -/
def identifiableThermalRate
    (theta1 theta2 lossPower temperature ambient : ℝ) : ℝ :=
  theta1 * lossPower - theta2 * (temperature - ambient)

theorem thermal_rate_in_identifiable_parameter_form
    (C G beta lossPower temperature ambient : ℝ) (hC : C ≠ 0) :
    thermalRate C G beta lossPower temperature ambient =
      identifiableThermalRate (thermalTheta1 C beta) (thermalTheta2 C G)
        lossPower temperature ambient := by
  unfold thermalRate identifiableThermalRate thermalTheta1 thermalTheta2
  field_simp [hC]
  ring

theorem thermal_theta1_invariant_under_common_scaling
    (C beta scale : ℝ) (hC : C ≠ 0) (hScale : scale ≠ 0) :
    thermalTheta1 (scale * C) (scale * beta) = thermalTheta1 C beta := by
  unfold thermalTheta1
  field_simp [hC, hScale]
  ring

theorem thermal_theta2_invariant_under_common_scaling
    (C G scale : ℝ) (hC : C ≠ 0) (hScale : scale ≠ 0) :
    thermalTheta2 (scale * C) (scale * G) = thermalTheta2 C G := by
  unfold thermalTheta2
  field_simp [hC, hScale]
  ring


theorem thermal_rate_invariant_under_common_scaling
    (C G beta scale lossPower temperature ambient : ℝ)
    (hC : C ≠ 0) (hScale : scale ≠ 0) :
    thermalRate (scale * C) (scale * G) (scale * beta)
        lossPower temperature ambient =
      thermalRate C G beta lossPower temperature ambient := by
  have hScaledC : scale * C ≠ 0 := mul_ne_zero hScale hC
  have h1 := thermal_theta1_invariant_under_common_scaling C beta scale hC hScale
  have h2 := thermal_theta2_invariant_under_common_scaling C G scale hC hScale
  calc
    thermalRate (scale * C) (scale * G) (scale * beta)
        lossPower temperature ambient =
      identifiableThermalRate
        (thermalTheta1 (scale * C) (scale * beta)
        ) (thermalTheta2 (scale * C) (scale * G))
        lossPower temperature ambient :=
      thermal_rate_in_identifiable_parameter_form
        (scale * C) (scale * G) (scale * beta)
        lossPower temperature ambient hScaledC
    _ = identifiableThermalRate (thermalTheta1 C beta) (thermalTheta2 C G)
          lossPower temperature ambient := by rw [h1, h2]
    _ = thermalRate C G beta lossPower temperature ambient :=
      (thermal_rate_in_identifiable_parameter_form
        C G beta lossPower temperature ambient hC).symm

/-- Monitor-only status does not enter manually operated physical service. -/
def monitorOnlyService (flow required : ℝ) (_monitorAvailable : ℝ) : ℝ :=
  serviceLevel flow required

theorem monitor_only_telemetry_does_not_change_service
    (flow required monitor₁ monitor₂ : ℝ) :
    monitorOnlyService flow required monitor₁ =
      monitorOnlyService flow required monitor₂ := by
  rfl

end

end ThreeC
