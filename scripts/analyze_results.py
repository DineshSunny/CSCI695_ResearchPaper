import pandas as pd

baseline = pd.read_csv("results/baseline/timings.csv")
indexed = pd.read_csv("results/indexed/timings.csv")

summary = pd.DataFrame({
    "baseline_ms": baseline.groupby("query").execution_ms.median(),
    "indexed_ms": indexed.groupby("query").execution_ms.median(),
})

summary["speedup"] = summary.baseline_ms / summary.indexed_ms
summary["reduction_pct"] = (
    1 - summary.indexed_ms / summary.baseline_ms
) * 100

summary.to_csv("results/comparison.csv")
print(summary.round(3).to_string())


import json
from pathlib import Path

rows = []

for stage in ["baseline", "indexed"]:
    for path in sorted(Path(f"results/{stage}").glob("Q*_run*.json")):
        plan = json.loads(path.read_text())["Plan"]
        rows.append({
            "stage": stage,
            "query": path.stem.split("_")[0],
            "shared_hits": plan.get("Shared Hit Blocks", 0),
            "shared_reads": plan.get("Shared Read Blocks", 0),
        })

buffers = pd.DataFrame(rows)
report = buffers.groupby(["query", "stage"])[
    ["shared_hits", "shared_reads"]
].median()

report.to_csv("results/buffers.csv")
print("\nMedian shared-buffer activity:")
print(report.to_string())




runs = pd.concat([
    baseline.assign(stage="baseline"),
    indexed.assign(stage="indexed"),
])

variation = runs.groupby(["query", "stage"]).execution_ms.agg(
    ["min", "median", "max", "std"]
)

variation.to_csv("results/timing_variability.csv")
print("\nTiming variability (milliseconds):")
print(variation.round(3).to_string())