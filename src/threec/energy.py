"""Baseline electrical quantities for a DC-powered pump."""
from __future__ import annotations
from collections.abc import Sequence
from ._validation import increasing_series,nonnegative
def electrical_input_power(voltage_v: float,current_a: float)->float:
    """DC terminal electrical power in watts."""
    return nonnegative("voltage_v",voltage_v)*nonnegative("current_a",current_a)
def electrical_energy_j(time_s: Sequence[float],power_w: Sequence[float])->float:
    """Integrate DC input power by the composite trapezoidal rule, in joules."""
    t,p=increasing_series(time_s,power_w,value_name="power_w")
    if any(x<0 for x in p): raise ValueError("power_w must be nonnegative")
    return sum((b-a)*(x+y)/2 for a,b,x,y in zip(t,t[1:],p,p[1:]))
