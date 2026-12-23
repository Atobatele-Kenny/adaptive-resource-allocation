# Adaptive Resource Allocation

A question I find particularly interesting in cloud engineering is whether adding capacity at the point of congestion is already too late. An autoscaler can make a perfectly reasonable decision based on current utilisation and still leave a substantial queue behind while that decision takes effect.

I wanted to examine that behaviour in a small computational model where the assumptions are visible and the allocation policies can be compared under identical demand. This is an independent exploration of established queueing and receding-horizon optimisation ideas, not a reproduction of my doctoral research.

## The model

Time is divided into slots. Each slot receives an integer number of jobs, and each allocated worker can process up to ten jobs per slot by default. Jobs that cannot be served remain in a finite queue; overflow is counted as dropped work. A decision made at the end of a slot changes capacity in the following slot.

If demand suddenly rises, the allocator cannot retroactively increase capacity. That is the constraint I wanted to preserve across all three policies.

The mathematical formulation, including the cost function and timing convention, is in [model.md](docs/model.md).

## Allocation policies

The fixed policy is deliberately simple: it holds capacity at its initial value. It gives us a baseline against which to measure the benefit and cost of adaptation.

The reactive policy adds one worker when there is a backlog or observed demand exceeds 80% of current service capacity. It removes one when the demand ratio falls below 40% and the queue is empty. The gap between thresholds helps avoid immediate reversal around a single threshold, although oscillation is still possible.

The predictive policy takes a different approach. It estimates next-slot demand from the most recent three observations and solves a three-slot integer optimisation problem using dynamic programming. The objective includes capacity, queueing, dropped work and switching costs. Only the first decision is applied before the problem is solved again with updated observations.

I have used a simple persistence forecast because I am interested in the allocation mechanism itself, rather than introducing a forecasting model whose complexity could obscure the comparison. The optimiser never sees future realised demand.

## Running the experiments

```bash
python3 -m unittest discover -s tests -v
python3 -m allocation.experiment --seed 42 --output results
```

The experiment runs four synthetic workload profiles: burst, ramp, decline and oscillation. Each policy receives exactly the same arrivals for a given profile. Per-slot CSV files expose the trajectory, while the JSON summary reports total model cost, allocated capacity, queue area, peak backlog, dropped jobs and terminal backlog.

A lower resource cost is not necessarily a better result. A policy that leaves jobs unserved can appear inexpensive if the evaluation ignores the queue. Conversely, an aggressive policy can eliminate most backlog at an unnecessarily high capacity cost. The comparison should be read in terms of these trade-offs, not a universal ranking.

The [observed experimental results](docs/results.md) discuss why lower model cost does not necessarily imply better service quality, particularly under ramp demand.

See [experimental methodology](docs/experiments.md) for interpretation and limitations. No external dependencies or cloud resources are required.
