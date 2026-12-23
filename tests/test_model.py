import unittest
from allocation.model import Config, transition, simulate, summarise
from allocation.policies import fixed, reactive, forecast
from allocation.experiment import workloads

class ModelTests(unittest.TestCase):
    def test_conservation(self):
        for policy in (fixed, reactive, forecast):
            arrivals = [20, 200, 0, 40, 0]
            rows = simulate(arrivals, policy)
            s = summarise(rows)
            self.assertEqual(sum(arrivals), s["served"] + s["dropped"] + s["terminal_queue"])
    def test_overflow(self):
        self.assertEqual(transition(0, 200, 3, Config()), (30, 100, 70))
    def test_delay(self):
        rows = simulate([100, 100], reactive)
        self.assertEqual([r["capacity"] for r in rows], [3, 4])
    def test_causality(self):
        for policy in (fixed, reactive, forecast):
            self.assertEqual(simulate([20, 80, 0], policy)[:2],
                             simulate([20, 80, 200], policy)[:2])
    def test_bounds(self):
        rows = simulate([200]*15, reactive)
        self.assertTrue(all(1 <= r["capacity"] <= 12 for r in rows))
    def test_invalid_arrivals(self):
        with self.assertRaises(ValueError):
            simulate([-1], fixed)
    def test_invalid_config(self):
        with self.assertRaises(ValueError):
            Config(initial=13)
    def test_reproducibility(self):
        self.assertEqual(workloads(42), workloads(42))
    def test_zero_demand(self):
        self.assertEqual(summarise(simulate([0]*5, forecast))["dropped"], 0)
    def test_forecast_optimum_small(self):
        import itertools
        c = Config(maximum=3, initial=2)
        def objective(path):
            q, prior, cost = 0, 2, 0
            for n in path:
                _, q, d = transition(q, 25, n, c)
                cost += c.capacity_cost*n + c.queue_cost*q + c.drop_cost*d + c.switch_cost*abs(n-prior)
                prior = n
            return cost + c.queue_cost*q, path
        best = min(objective(p) for p in itertools.product(range(1,4), repeat=3))
        self.assertEqual(forecast((25,), 0, 2, c), best[1][0])
