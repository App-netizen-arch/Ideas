"""First-order lumped thermal model in structurally identifiable coordinates."""
from __future__ import annotations

from collections.abc import Sequence
from typing import NamedTuple

import numpy as np
from scipy.integrate import solve_ivp

from ._validation import finite_value, nonnegative, positive


class EffectiveThermalParameters(NamedTuple):
    """Temperature-trajectory parameters: theta1 [K/J], theta2 [1/s]."""

    theta1_k_per_j: float
    theta2_per_s: float


def effective_thermal_parameters_from_physical(
    thermal_capacitance_j_k: float,
    thermal_conductance_w_k: float,
    heat_partition: float,
) -> EffectiveThermalParameters:
    """Map an independently known physical triplet to the effective coefficients.

    Temperature-only calibration identifies beta/C_th and G_th/C_th, not
    C_th, G_th, and beta separately. This conversion is for forward use when
    the physical triplet is independently measured or justified; it must not
    be used to fit all three physical parameters to temperature trajectories.
    """
    capacitance = positive("thermal_capacitance_j_k", thermal_capacitance_j_k)
    conductance = positive("thermal_conductance_w_k", thermal_conductance_w_k)
    beta = finite_value("heat_partition", heat_partition)
    if not 0 <= beta <= 1:
        raise ValueError("heat_partition must lie in [0, 1]")
    return EffectiveThermalParameters(
        theta1_k_per_j=beta / capacitance,
        theta2_per_s=conductance / capacitance,
    )


def _thermal_inputs(
    electrical_power_w: float,
    hydraulic_power_w: float,
    theta1_k_per_j: float,
    theta2_per_s: float,
) -> tuple[float, float, float, float]:
    electrical = nonnegative("electrical_power_w", electrical_power_w)
    hydraulic = nonnegative("hydraulic_power_w", hydraulic_power_w)
    if hydraulic > electrical:
        raise ValueError("hydraulic_power_w cannot exceed electrical_power_w")
    theta1 = nonnegative("theta1_k_per_j", theta1_k_per_j)
    theta2 = nonnegative("theta2_per_s", theta2_per_s)
    return electrical, hydraulic, theta1, theta2


def _times(time_s: Sequence[float]) -> np.ndarray:
    times = np.asarray(time_s, dtype=float)
    if times.ndim != 1 or times.size < 2 or not np.all(np.isfinite(times)):
        raise ValueError("time_s must be a finite one-dimensional array of length >= 2")
    if np.any(np.diff(times) <= 0):
        raise ValueError("time_s must be strictly increasing")
    return times


def thermal_rate_k_s(
    temperature_k: float,
    ambient_temperature_k: float,
    electrical_power_w: float,
    hydraulic_power_w: float,
    theta1_k_per_j: float,
    theta2_per_s: float,
) -> float:
    """Evaluate dT/dt = theta1*P_loss - theta2*(T - T_ambient)."""
    temperature = positive("temperature_k", temperature_k)
    ambient = positive("ambient_temperature_k", ambient_temperature_k)
    electrical, hydraulic, theta1, theta2 = _thermal_inputs(
        electrical_power_w, hydraulic_power_w, theta1_k_per_j, theta2_per_s
    )
    return theta1 * (electrical - hydraulic) - theta2 * (temperature - ambient)


def thermal_equilibrium_temperature_k(
    ambient_temperature_k: float,
    electrical_power_w: float,
    hydraulic_power_w: float,
    theta1_k_per_j: float,
    theta2_per_s: float,
) -> float:
    """Return the constant-input equilibrium; theta2 must be positive."""
    ambient = positive("ambient_temperature_k", ambient_temperature_k)
    electrical, hydraulic, theta1, theta2 = _thermal_inputs(
        electrical_power_w, hydraulic_power_w, theta1_k_per_j, theta2_per_s
    )
    if theta2 == 0:
        raise ValueError("positive theta2_per_s is required for finite equilibrium")
    return ambient + theta1 * (electrical - hydraulic) / theta2


def thermal_temperature_analytic_k(
    time_s: Sequence[float],
    initial_temperature_k: float,
    ambient_temperature_k: float,
    electrical_power_w: float,
    hydraulic_power_w: float,
    theta1_k_per_j: float,
    theta2_per_s: float,
) -> np.ndarray:
    """Exact solution for constant loss power and ambient temperature."""
    times = _times(time_s)
    initial = positive("initial_temperature_k", initial_temperature_k)
    ambient = positive("ambient_temperature_k", ambient_temperature_k)
    electrical, hydraulic, theta1, theta2 = _thermal_inputs(
        electrical_power_w, hydraulic_power_w, theta1_k_per_j, theta2_per_s
    )
    loss_power = electrical - hydraulic
    elapsed = times - times[0]
    if theta2 == 0:
        return initial + theta1 * loss_power * elapsed
    equilibrium = ambient + theta1 * loss_power / theta2
    return equilibrium + (initial - equilibrium) * np.exp(-theta2 * elapsed)


def simulate_thermal_temperature_k(
    time_s: Sequence[float],
    initial_temperature_k: float,
    ambient_temperature_k: float,
    electrical_power_w: float,
    hydraulic_power_w: float,
    theta1_k_per_j: float,
    theta2_per_s: float,
    *,
    rtol: float = 1e-9,
    atol: float = 1e-11,
) -> np.ndarray:
    """Integrate the identifiable-coordinate thermal model with RK45."""
    times = _times(time_s)
    initial = positive("initial_temperature_k", initial_temperature_k)
    ambient = positive("ambient_temperature_k", ambient_temperature_k)
    electrical, hydraulic, theta1, theta2 = _thermal_inputs(
        electrical_power_w, hydraulic_power_w, theta1_k_per_j, theta2_per_s
    )
    rtol_value = positive("rtol", rtol)
    atol_value = positive("atol", atol)
    loss_power = electrical - hydraulic

    def rhs(_time: float, state: np.ndarray) -> list[float]:
        return [theta1 * loss_power - theta2 * (float(state[0]) - ambient)]

    result = solve_ivp(
        rhs,
        (float(times[0]), float(times[-1])),
        [initial],
        method="RK45",
        t_eval=times,
        rtol=rtol_value,
        atol=atol_value,
    )
    if not result.success or result.y.shape[1] != times.size:
        raise RuntimeError(f"thermal integration failed: {result.message}")
    return result.y[0]
