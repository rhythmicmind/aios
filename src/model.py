"""Synthetic campus energy model; one-hour intervals, kW and kWh."""
from dataclasses import dataclass
import math
import random

@dataclass(frozen=True)
class Battery:
    capacity: float = 40.0
    power: float = 10.0
    efficiency: float = 0.95
    def __post_init__(self):
        if self.capacity <= 0 or self.power <= 0 or not 0 < self.efficiency <= 1:
            raise ValueError('Invalid battery parameters')
    def dispatch(self, soc, request):
        """Positive request charges; negative discharges. Return AC flow and new SOC."""
        if not 0 <= soc <= self.capacity: raise ValueError('Invalid SOC')
        if request >= 0:
            flow = min(request, self.power, (self.capacity-soc)/self.efficiency)
            return flow, min(self.capacity, soc+flow*self.efficiency)
        flow = min(-request, self.power, soc*self.efficiency)
        return -flow, max(0, soc-flow/self.efficiency)

def generate(seed, days=7, solar_scale=1.0):
    rng=random.Random(seed)
    rows=[]
    for t in range(days*24):
        h=t%24
        load=max(4, 9+ (15 if 8<=h<18 else 0) + (6 if 18<=h<22 else 0)+rng.gauss(0,2))
        solar=max(0, 28*solar_scale*math.sin(math.pi*(h-6)/12)*rng.uniform(.75,1.05)) if 6<h<18 else 0
        price=.34 if 17<=h<22 else (.10 if h<6 else .19)
        rows.append((load,solar,price))
    return rows
