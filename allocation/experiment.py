import argparse
import csv
import json
import random
from pathlib import Path
from allocation.model import Config, simulate, summarise
from allocation.policies import fixed, reactive, forecast

def workloads(seed):
    rng = random.Random(seed)
    profiles = {
        "burst": [20]*15 + [95]*10 + [20]*35,
        "ramp": [20+t for t in range(60)],
        "decline": [80-t for t in range(60)],
        "oscillation": [20 if t % 20 < 10 else 80 for t in range(60)],
    }
    return {name: [max(0, a+rng.randint(-5,5)) for a in profile]
            for name, profile in profiles.items()}

def run(output, seed):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    results = []
    for name, arrivals in workloads(seed).items():
        for policy in (fixed, reactive, forecast):
            rows = simulate(arrivals, policy, Config())
            with (output / f"{name}-{policy.__name__}.csv").open("w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            results.append(dict(workload=name, policy=policy.__name__, **summarise(rows)))
    (output / "summary.json").write_text(json.dumps(results, indent=2))
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    print(json.dumps(run(args.output, args.seed), indent=2))
