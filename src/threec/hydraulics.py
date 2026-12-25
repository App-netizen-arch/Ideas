"""Baseline hydraulic relations for an incompressible-water pump loop."""
from __future__ import annotations
from math import pi
from ._validation import nonnegative,positive
STANDARD_GRAVITY_M_S2=9.80665
def hydraulic_head_m(pressure_rise_pa: float,density_kg_m3: float,gravity_m_s2: float=STANDARD_GRAVITY_M_S2)->float:
    """Convert corrected total-pressure rise to pump head (m)."""
    return nonnegative("pressure_rise_pa",pressure_rise_pa)/(positive("density_kg_m3",density_kg_m3)*positive("gravity_m_s2",gravity_m_s2))
def hydraulic_power_w(flow_m3_s: float,pressure_rise_pa: float)->float:
    """Hydraulic output across pump boundary: Q times corrected total pressure rise."""
    return nonnegative("flow_m3_s",flow_m3_s)*nonnegative("pressure_rise_pa",pressure_rise_pa)
def hydraulic_power_from_head_w(flow_m3_s: float,head_m: float,density_kg_m3: float,gravity_m_s2: float=STANDARD_GRAVITY_M_S2)->float:
    return nonnegative("flow_m3_s",flow_m3_s)*nonnegative("head_m",head_m)*positive("density_kg_m3",density_kg_m3)*positive("gravity_m_s2",gravity_m_s2)
def darcy_weisbach_head_loss_m(flow_m3_s: float,pipe_length_m: float,internal_diameter_m: float,darcy_friction_factor: float,minor_loss_coefficient_sum: float=0.0,gravity_m_s2: float=STANDARD_GRAVITY_M_S2)->float:
    """Steady circular-pipe/fitting loss; friction/K coefficients must be sourced."""
    q=nonnegative("flow_m3_s",flow_m3_s); length=nonnegative("pipe_length_m",pipe_length_m)
    diameter=positive("internal_diameter_m",internal_diameter_m)
    friction=nonnegative("darcy_friction_factor",darcy_friction_factor)
    minor=nonnegative("minor_loss_coefficient_sum",minor_loss_coefficient_sum)
    gravity=positive("gravity_m_s2",gravity_m_s2)
    velocity=4*q/(pi*diameter**2)
    return (friction*length/diameter+minor)*velocity**2/(2*gravity)
def hydraulic_efficiency(hydraulic_power_w_value: float,electrical_input_power_w: float)->float:
    h=nonnegative("hydraulic_power_w",hydraulic_power_w_value); e=positive("electrical_input_power_w",electrical_input_power_w)
    if h>e: raise ValueError("hydraulic power exceeds electrical input; inspect boundary, units, time alignment, and uncertainty")
    return h/e
def nonhydraulic_power_loss_w(electrical_input_power_w: float,hydraulic_power_w_value: float)->float:
    """Return the quasi-steady boundary residual P_e-P_h, not a direct heat measurement."""
    e=nonnegative("electrical_input_power_w",electrical_input_power_w); h=nonnegative("hydraulic_power_w",hydraulic_power_w_value)
    if h>e: raise ValueError("hydraulic power cannot exceed electrical input in this model")
    return e-h
