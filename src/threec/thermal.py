"""First-order lumped thermal baseline; heat partition must be explicit and calibrated."""
from __future__ import annotations
from collections.abc import Sequence
import numpy as np
from scipy.integrate import solve_ivp
from ._validation import finite_value,nonnegative,positive
def _thermal_inputs(electrical_power_w:float,hydraulic_power_w:float,thermal_capacitance_j_k:float,thermal_conductance_w_k:float,heat_partition:float)->tuple[float,float,float,float,float]:
    e=nonnegative("electrical_power_w",electrical_power_w); h=nonnegative("hydraulic_power_w",hydraulic_power_w)
    if h>e: raise ValueError("hydraulic_power_w cannot exceed electrical_power_w")
    c=positive("thermal_capacitance_j_k",thermal_capacitance_j_k); g=nonnegative("thermal_conductance_w_k",thermal_conductance_w_k)
    beta=finite_value("heat_partition",heat_partition)
    if not 0<=beta<=1: raise ValueError("heat_partition must lie in [0, 1]")
    return e,h,c,g,beta
def _times(time_s:Sequence[float])->np.ndarray:
    t=np.asarray(time_s,dtype=float)
    if t.ndim!=1 or t.size<2 or not np.all(np.isfinite(t)): raise ValueError("time_s must be a finite one-dimensional array of length >= 2")
    if np.any(np.diff(t)<=0): raise ValueError("time_s must be strictly increasing")
    return t
def thermal_rate_k_s(temperature_k:float,ambient_temperature_k:float,electrical_power_w:float,hydraulic_power_w:float,thermal_capacitance_j_k:float,thermal_conductance_w_k:float,heat_partition:float)->float:
    temp=positive("temperature_k",temperature_k); ambient=positive("ambient_temperature_k",ambient_temperature_k)
    e,h,c,g,beta=_thermal_inputs(electrical_power_w,hydraulic_power_w,thermal_capacitance_j_k,thermal_conductance_w_k,heat_partition)
    return (beta*(e-h)-g*(temp-ambient))/c
def thermal_equilibrium_temperature_k(ambient_temperature_k:float,electrical_power_w:float,hydraulic_power_w:float,thermal_conductance_w_k:float,heat_partition:float=1.0)->float:
    ambient=positive("ambient_temperature_k",ambient_temperature_k); e,h,_,g,beta=_thermal_inputs(electrical_power_w,hydraulic_power_w,1.0,thermal_conductance_w_k,heat_partition)
    if g==0: raise ValueError("positive thermal conductance is required for finite equilibrium")
    return ambient+beta*(e-h)/g
def thermal_temperature_analytic_k(time_s:Sequence[float],initial_temperature_k:float,ambient_temperature_k:float,electrical_power_w:float,hydraulic_power_w:float,thermal_capacitance_j_k:float,thermal_conductance_w_k:float,heat_partition:float=1.0)->np.ndarray:
    t=_times(time_s); initial=positive("initial_temperature_k",initial_temperature_k); ambient=positive("ambient_temperature_k",ambient_temperature_k)
    e,h,c,g,beta=_thermal_inputs(electrical_power_w,hydraulic_power_w,thermal_capacitance_j_k,thermal_conductance_w_k,heat_partition)
    q=beta*(e-h); elapsed=t-t[0]
    if g==0: return initial+(q/c)*elapsed
    eq=ambient+q/g
    return eq+(initial-eq)*np.exp(-(g/c)*elapsed)
def simulate_thermal_temperature_k(time_s:Sequence[float],initial_temperature_k:float,ambient_temperature_k:float,electrical_power_w:float,hydraulic_power_w:float,thermal_capacitance_j_k:float,thermal_conductance_w_k:float,heat_partition:float=1.0,*,rtol:float=1e-9,atol:float=1e-11)->np.ndarray:
    t=_times(time_s); initial=positive("initial_temperature_k",initial_temperature_k); ambient=positive("ambient_temperature_k",ambient_temperature_k)
    e,h,c,g,beta=_thermal_inputs(electrical_power_w,hydraulic_power_w,thermal_capacitance_j_k,thermal_conductance_w_k,heat_partition)
    rtol_value=positive("rtol",rtol); atol_value=positive("atol",atol); loss=e-h
    def rhs(_time:float,state:np.ndarray)->list[float]:
        return [(beta*loss-g*(float(state[0])-ambient))/c]
    result=solve_ivp(rhs,(float(t[0]),float(t[-1])),[initial],method="RK45",t_eval=t,rtol=rtol_value,atol=atol_value)
    if not result.success or result.y.shape[1]!=t.size: raise RuntimeError(f"thermal integration failed: {result.message}")
    return result.y[0]
