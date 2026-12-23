# Experimental methodology

The default seed is 42. Four 60-slot demand profiles are perturbed by bounded integer noise. Burst changes from 20 to 95 jobs per slot for ten slots before returning to 20. Ramp increases from 20 to 79; decline falls from 80 to 21; oscillation alternates between 20 and 80 every ten slots.

Default service rate is ten jobs per worker, initial capacity three, maximum twelve, queue limit 100. Cost weights are 1 per worker-slot, 0.1 per queued job-slot, 5 per dropped job and 0.2 per unit capacity change.

The experiment uses identical arrivals and initial conditions across policies. Compare dropped jobs and terminal backlog alongside cost; the finite observation window can hide deferred service. Queue area is a congestion proxy rather than a latency percentile. No confidence intervals are claimed from a single seed.

Useful extensions are a multi-seed sensitivity study, varying queue and switching weights, longer actuation delays and heterogeneous service rates. The present model assumes homogeneous workers, deterministic service capacity, immediate availability at the next slot and no placement or network constraints. It is a controlled simulation, not a production autoscaler or a benchmark of Azure or AWS.
