"""SI base-dimension vector audit, not a runtime unit-conversion library."""
from __future__ import annotations
from dataclasses import dataclass
@dataclass(frozen=True)
class Dimension:
    mass:int=0
    length:int=0
    time:int=0
    temperature:int=0
    current:int=0
    def __mul__(self,other:"Dimension")->"Dimension":
        return Dimension(self.mass+other.mass,self.length+other.length,self.time+other.time,self.temperature+other.temperature,self.current+other.current)
    def __truediv__(self,other:"Dimension")->"Dimension":
        return Dimension(self.mass-other.mass,self.length-other.length,self.time-other.time,self.temperature-other.temperature,self.current-other.current)
DIMENSIONLESS=Dimension()
MASS=Dimension(mass=1)
LENGTH=Dimension(length=1)
TIME=Dimension(time=1)
TEMPERATURE=Dimension(temperature=1)
CURRENT=Dimension(current=1)
VOLTAGE=Dimension(mass=1,length=2,time=-3,current=-1)
PRESSURE=Dimension(mass=1,length=-1,time=-2)
VOLUME_FLOW=Dimension(length=3,time=-1)
DENSITY=Dimension(mass=1,length=-3)
ACCELERATION=Dimension(length=1,time=-2)
POWER=Dimension(mass=1,length=2,time=-3)
ENERGY=Dimension(mass=1,length=2,time=-2)
HEAT_CAPACITANCE=Dimension(mass=1,length=2,time=-2,temperature=-1)
THERMAL_CONDUCTANCE=Dimension(mass=1,length=2,time=-3,temperature=-1)
THERMAL_POWER_GAIN=Dimension(mass=-1,length=-2,time=2,temperature=1)  # K/J
INVERSE_TIME=Dimension(time=-1)  # 1/s
TEMPERATURE_RATE=Dimension(temperature=1,time=-1)
