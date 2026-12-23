"""Causal policies: no access to future realised arrivals."""
import math
from allocation.model import transition

def fixed(history, queue, capacity, config):
    return config.initial

def reactive(history, queue, capacity, config):
    utilisation = min(1, history[-1] / (capacity * config.service_rate))
    if queue > 0 or utilisation > 0.8:
        return min(config.maximum, capacity + 1)
    if utilisation < 0.4:
        return max(1, capacity - 1)
    return capacity

def forecast(history, queue, capacity, config):
    """Finite-horizon integer optimisation with persistence forecast.

    Dynamic programming enumerates capacities and caches equivalent states.
    Only the first decision is applied; the horizon is replanned each slot.
    """
    from functools import lru_cache
    predicted = math.ceil(sum(history[-3:]) / len(history[-3:]))

    @lru_cache(None)
    def solve(remaining, backlog, prior):
        if remaining == 0:
            return config.queue_cost * backlog, ()
        best = None
        for n in range(1, config.maximum + 1):
            _, q, d = transition(backlog, predicted, n, config)
            future, path = solve(remaining - 1, q, n)
            cost = (config.capacity_cost * n + config.queue_cost * q
                    + config.drop_cost * d + config.switch_cost * abs(n - prior) + future)
            candidate = (cost, (n,) + path)
            if best is None or candidate < best:
                best = candidate
        return best

    return solve(3, queue, capacity)[1][0]
