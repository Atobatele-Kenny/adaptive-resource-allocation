# Mathematical model

Let t index discrete slots, a_t be arrivals, q_t the backlog entering slot t, n_t the active integer worker count, and mu the per-worker service capacity.

Service is s_t = min(q_t + a_t, mu n_t). Residual work is r_t = q_t + a_t - s_t. For queue limit B, dropped work is d_t = max(0, r_t - B), and q_(t+1) = r_t - d_t.

This gives the conservation identity q_t + a_t = s_t + d_t + q_(t+1). The initial queue is zero. Capacity is bounded by 1 <= n_t <= N. A decision after observing slot t determines n_(t+1), not n_t.

The realised per-slot cost is

J_t = c_n n_t + c_q q_(t+1) + c_d d_t + c_s |n_t - n_(t-1)|.

The coefficients are illustrative cost weights, not cloud prices. The initial switching cost is zero. Queue area measures accumulated backlog in job-slots, not observed individual response times.

For predictive allocation, the next three arrival counts are estimated by the ceiling of the mean of the last up to three observations. At each decision, dynamic programming minimises the sum of predicted slot costs plus a terminal backlog penalty c_q q_end over all integer capacity sequences in the horizon. The state comprises remaining horizon, backlog and previous capacity. Equal-cost sequences are ordered lexicographically by capacity. Only the first action is implemented.

The finite-horizon solution is exact for this discretised model and forecast, not for unknown future demand. The reported realised cost excludes the optimisation-only terminal penalty; terminal backlog is reported separately. No stability guarantee, continuous-time queueing distribution or real-world optimality is claimed.
