"""Discrete-time queue with integer capacity and one-slot actuation delay."""
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class Config:
    service_rate: int = 10
    maximum: int = 12
    initial: int = 3
    queue_limit: int = 100
    capacity_cost: float = 1.0
    queue_cost: float = 0.1
    drop_cost: float = 5.0
    switch_cost: float = 0.2

    def __post_init__(self):
        for v in (self.service_rate, self.maximum, self.initial, self.queue_limit):
            if type(v) is not int or v < 0:
                raise ValueError("Expected nonnegative integer configuration")
        if not 1 <= self.initial <= self.maximum or self.service_rate == 0:
            raise ValueError("Invalid capacity bounds")
        for v in (self.capacity_cost, self.queue_cost, self.drop_cost, self.switch_cost):
            if not math.isfinite(v) or v < 0:
                raise ValueError("Costs must be finite and nonnegative")

def transition(queue, arrivals, capacity, config):
    served = min(queue + arrivals, capacity * config.service_rate)
    residual = queue + arrivals - served
    dropped = max(0, residual - config.queue_limit)
    return served, residual - dropped, dropped

def simulate(arrivals, policy, config=Config()):
    if not arrivals or any(type(a) is not int or a < 0 for a in arrivals):
        raise ValueError("Expected nonempty nonnegative integer arrivals")
    queue, capacity, previous = 0, config.initial, config.initial
    history, rows = [], []
    for t, a in enumerate(arrivals):
        served, queue, dropped = transition(queue, a, capacity, config)
        cost = (config.capacity_cost * capacity + config.queue_cost * queue
                + config.drop_cost * dropped + config.switch_cost * abs(capacity - previous))
        rows.append(dict(t=t, arrivals=a, capacity=capacity, served=served,
                         queue=queue, dropped=dropped, cost=cost))
        history.append(a)
        next_capacity = policy(tuple(history), queue, capacity, config)
        if type(next_capacity) is not int or not 1 <= next_capacity <= config.maximum:
            raise ValueError("Policy returned invalid capacity")
        previous, capacity = capacity, next_capacity
    return rows

def summarise(rows):
    return dict(total_cost=sum(r["cost"] for r in rows),
                capacity_slots=sum(r["capacity"] for r in rows),
                queue_area=sum(r["queue"] for r in rows),
                peak_queue=max(r["queue"] for r in rows),
                dropped=sum(r["dropped"] for r in rows),
                served=sum(r["served"] for r in rows),
                terminal_queue=rows[-1]["queue"])
