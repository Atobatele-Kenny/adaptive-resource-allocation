# Experimental results

These are the observed results from the seed-42 experiment with the default configuration. Cost is expressed in illustrative model units, capacity in worker-slots and queue area in job-slots.

| Workload | Policy | Cost | Capacity | Queue area | Dropped |
|---|---|---:|---:|---:|---:|
| Burst | Fixed | 3086.0 | 180 | 1410 | 553 |
| Burst | Reactive | 1101.4 | 297 | 898 | 142 |
| Burst | Predictive | 249.2 | 219 | 232 | 0 |
| Ramp | Fixed | 6361.9 | 180 | 4169 | 1153 |
| Ramp | Reactive | 416.6 | 415 | 0 | 0 |
| Ramp | Predictive | 331.3 | 305 | 193 | 0 |
| Decline | Fixed | 6726.7 | 180 | 5767 | 1194 |
| Decline | Reactive | 832.7 | 560 | 693 | 40 |
| Decline | Predictive | 343.4 | 324 | 128 | 0 |
| Oscillation | Fixed | 6645.4 | 180 | 3754 | 1218 |
| Oscillation | Reactive | 1142.5 | 419 | 1757 | 108 |
| Oscillation | Predictive | 388.2 | 333 | 436 | 0 |

The ramp is particularly instructive. The reactive policy maintained zero backlog, while the predictive policy accepted 193 job-slots of accumulated backlog in exchange for using 110 fewer worker-slots. Neither dropped jobs. If the workload required immediate service, the reactive result could be preferable despite its higher weighted cost.

The predictive policy incurred lower model cost than the reactive policy in all four profiles, by approximately 77.4%, 20.5%, 58.8% and 66.0%, respectively. It also avoided drops in this run. These observations do not establish general superiority.

There is an important asymmetry in the comparison: the reactive policy can change capacity by only one worker per slot, whereas the predictive policy can select any admissible worker count. The burst result may therefore reflect actuation flexibility as much as forecasting or optimisation. A controlled follow-up should impose identical scaling limits or compare against a reactive policy with unrestricted capacity adjustment.

The fixed baseline uses three workers rather than a tuned static capacity. The cost weights, initial capacity, finite observation window and single seed also influence the comparison. Queue area is not a measured latency distribution; zero drops does not by itself imply zero terminal backlog. Consult the generated summary and trajectories for the complete metrics.

I would treat these results as an illustration of allocation trade-offs, not a claim of statistical significance or a production performance guarantee. Reproduce them using the command in the README.
