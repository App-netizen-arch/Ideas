"""Independent numerical and dimensional checks for Phase 1."""
from __future__ import annotations
import math
import numpy as np
import pytest
from threec.energy import electrical_energy_j,electrical_input_power
from threec.hydraulics import darcy_weisbach_head_loss_m,hydraulic_efficiency,hydraulic_head_m,hydraulic_power_from_head_w,hydraulic_power_w,nonhydraulic_power_loss_w
from threec.metrics import cumulative_service_deficit_s,normalized_service
from threec.thermal import simulate_thermal_temperature_k,thermal_equilibrium_temperature_k,thermal_rate_k_s,thermal_temperature_analytic_k
from threec.units import ACCELERATION,CURRENT,DENSITY,ENERGY,HEAT_CAPACITANCE,LENGTH,POWER,PRESSURE,TEMPERATURE,TEMPERATURE_RATE,THERMAL_CONDUCTANCE,TIME,VOLUME_FLOW,VOLTAGE

def test_dc_power():
    assert electrical_input_power(12,2.5)==pytest.approx(30)
    assert electrical_input_power(0,2.5)==0
@pytest.mark.parametrize("v,i",[(-1,1),(1,-1),(math.nan,1)])
def test_dc_power_rejects_invalid(v,i):
    with pytest.raises(ValueError): electrical_input_power(v,i)
def test_electrical_energy_trapezoid():
    assert electrical_energy_j([0,2,4],[10,10,10])==pytest.approx(40)
def test_hydraulic_power_and_head():
    assert hydraulic_power_w(2.5e-4,80_000)==pytest.approx(20)
    h=hydraulic_head_m(100_000,1000)
    assert h==pytest.approx(100_000/(1000*9.80665))
    assert hydraulic_power_from_head_w(2.5e-4,80_000/(1000*9.80665),1000)==pytest.approx(20)
def test_darcy_weisbach_loss():
    assert darcy_weisbach_head_loss_m(0,5,.02,.03,2)==0
    assert darcy_weisbach_head_loss_m(1e-4,5,.02,.03,2)>0
def test_energy_consistency():
    assert hydraulic_efficiency(20,30)==pytest.approx(2/3)
    assert nonhydraulic_power_loss_w(30,20)==pytest.approx(10)
    with pytest.raises(ValueError,match="exceeds"): hydraulic_efficiency(31,30)
    with pytest.raises(ValueError): nonhydraulic_power_loss_w(30,31)
def test_thermal_equilibrium():
    ambient=293.15; pe,ph,c,g,beta=30,20,120,.6,.6
    eq=thermal_equilibrium_temperature_k(ambient,pe,ph,g,beta)
    assert eq==pytest.approx(303.15)
    assert thermal_rate_k_s(eq,ambient,pe,ph,c,g,beta)==pytest.approx(0,abs=1e-14)
def test_numerical_thermal_matches_closed_form():
    # Synthetic software fixture only; not a pump measurement.
    times=np.linspace(0,1000,101)
    args=dict(initial_temperature_k=300,ambient_temperature_k=293.15,electrical_power_w=30,hydraulic_power_w=20,thermal_capacitance_j_k=120,thermal_conductance_w_k=.6,heat_partition=.6)
    exact=thermal_temperature_analytic_k(times,**args)
    numeric=simulate_thermal_temperature_k(times,**args)
    np.testing.assert_allclose(numeric,exact,rtol=2e-8,atol=2e-8)
    assert numeric[0]==pytest.approx(args["initial_temperature_k"])
def test_zero_conductance_limit():
    x=thermal_temperature_analytic_k([0,2,4],300,293.15,30,20,100,0,.5)
    assert x.tolist()==pytest.approx([300,300.1,300.2])
def test_service_and_deficit():
    assert normalized_service(0,1e-3)==0
    assert normalized_service(1e-3,1e-3)==1
    assert normalized_service(2e-3,1e-3)==1
    assert cumulative_service_deficit_s([0,10],[1,0])==pytest.approx(5)
    assert cumulative_service_deficit_s([0,10],[1,1])==0
def test_invalid_time_service_and_equilibrium():
    with pytest.raises(ValueError): electrical_energy_j([0,0],[1,1])
    with pytest.raises(ValueError): cumulative_service_deficit_s([0,1],[1,1.1])
    with pytest.raises(ValueError): normalized_service(1,0)
    with pytest.raises(ValueError): thermal_equilibrium_temperature_k(293,10,5,0,0.5)
def test_dimension_identities():
    assert VOLTAGE*CURRENT==POWER
    assert PRESSURE*VOLUME_FLOW==POWER
    assert PRESSURE/(DENSITY*ACCELERATION)==LENGTH
    assert POWER*TIME==ENERGY
    assert ENERGY/TEMPERATURE==HEAT_CAPACITANCE
    assert POWER/TEMPERATURE==THERMAL_CONDUCTANCE
    assert POWER/HEAT_CAPACITANCE==TEMPERATURE_RATE
