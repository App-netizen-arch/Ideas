"""Validation helpers for the Phase 1 baseline modules."""
from __future__ import annotations
from collections.abc import Sequence
from math import isfinite
def finite_value(name: str, value: float) -> float:
    number=float(value)
    if not isfinite(number): raise ValueError(f"{name} must be finite")
    return number
def nonnegative(name: str, value: float) -> float:
    number=finite_value(name,value)
    if number<0: raise ValueError(f"{name} must be nonnegative")
    return number
def positive(name: str, value: float) -> float:
    number=finite_value(name,value)
    if number<=0: raise ValueError(f"{name} must be strictly positive")
    return number
def increasing_series(time_s: Sequence[float], values: Sequence[float], *, value_name: str) -> tuple[list[float],list[float]]:
    times=[finite_value("time_s",x) for x in time_s]
    data=[finite_value(value_name,x) for x in values]
    if len(times)<2: raise ValueError("at least two time samples are required")
    if len(times)!=len(data): raise ValueError("time_s and values must have equal lengths")
    if any(b<=a for a,b in zip(times,times[1:])): raise ValueError("time_s must be strictly increasing")
    return times,data
