"""Cooperating deterministic software agents, not trained RL agents."""
from .model import Battery

class ForecastAgent:
    def predict(self, history, hour):
        # Only previously observed days; no actual future measurements.
        same=[r for t,r in enumerate(history) if t%24==hour]
        if same: return tuple(sum(r[j] for r in same)/len(same) for j in (0,1))
        return (24 if 8<=hour<18 else 12, 0)

class TariffAgent:
    def peak(self, price): return price >= .30
    def cheap(self, price): return price <= .11

class Coordinator:
    def __init__(self, battery=None):
        self.battery=battery or Battery()
        self.forecast=ForecastAgent()
        self.tariff=TariffAgent()
    def request(self, strategy, soc, load, solar, price, history, hour):
        net=load-solar
        if strategy=='no_battery': return 0
        if strategy=='self_consumption': return -net
        if strategy!='coordinated': raise ValueError('Unknown strategy')
        if net<0: return -net
        if self.tariff.peak(price): return -net
        if self.tariff.cheap(price):
            # Reserve space for forecast solar surplus and charge for evening demand.
            surplus=sum(max(0,s-l) for l,s in (self.forecast.predict(history,h) for h in range(6,18)))
            target=max(0,self.battery.capacity-min(self.battery.capacity,surplus*self.battery.efficiency))
            return max(0,(target-soc)/self.battery.efficiency)
        return 0
