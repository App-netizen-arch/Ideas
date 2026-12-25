"""Baseline service and cumulative service-deficit metrics."""
from __future__ import annotations
from collections.abc import Sequence
from ._validation import increasing_series,nonnegative,positive
def normalized_service(flow_m3_s: float,required_flow_m3_s: float)->float:
    """Return min(Q/Q_required,1); preserve raw flow separately."""
    return min(nonnegative("flow_m3_s",flow_m3_s)/positive("required_flow_m3_s",required_flow_m3_s),1.0)
def cumulative_service_deficit_s(time_s: Sequence[float],service_fraction: Sequence[float])->float:
    """Integrate 1-S(t) by trapezoids; output has units of seconds."""
    t,s=increasing_series(time_s,service_fraction,value_name="service_fraction")
    if any(not 0<=x<=1 for x in s): raise ValueError("service_fraction values must lie in [0, 1]")
    d=[1-x for x in s]
    return sum((b-a)*(x+y)/2 for a,b,x,y in zip(t,t[1:],d,d[1:]))
