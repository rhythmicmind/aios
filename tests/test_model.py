import unittest
from src.model import Battery,generate
from src.agents import ForecastAgent
from src.experiment import simulate,STRATEGIES
class TestEnergy(unittest.TestCase):
    def test_charge(self):
        self.assertEqual(Battery().dispatch(0,100),(10,9.5))
    def test_discharge(self):
        self.assertEqual(Battery().dispatch(10,-100),(-9.5,0))
    def test_full(self): self.assertEqual(Battery().dispatch(40,5),(0,40))
    def test_empty(self): self.assertEqual(Battery().dispatch(0,-5),(0,0))
    def test_reproducible(self): self.assertEqual(generate(42),generate(42))
    def test_forecast(self): self.assertEqual(ForecastAgent().predict([(10,2,.1)],0),(10,2))
    def test_balance(self):
        for strategy in STRATEGIES:
            _,log=simulate(generate(1),strategy)
            for r in log:
                self.assertAlmostEqual(r['grid_import']-r['export'],r['load']-r['solar']+r['battery_flow'])
                self.assertTrue(0<=r['soc']<=40)
                self.assertLessEqual(abs(r['battery_flow']),10)
    def test_baseline(self):
        m,_=simulate([(5,0,.2)],'no_battery'); self.assertEqual(m['cost'],1)
    def test_invalid(self):
        with self.assertRaises(ValueError): Battery(efficiency=0)
if __name__=='__main__': unittest.main()
