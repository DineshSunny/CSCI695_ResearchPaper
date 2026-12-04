import csv
import json
import subprocess
import sys
from pathlib import Path

stage = sys.argv[1]
folder = Path("results") / stage
folder.mkdir(parents=True, exist_ok=True)

queries = [
    q.strip()
    for q in Path("sql/queries.sql").read_text().split(";")
    if q.strip()
]

rows = []

for number, query in enumerate(queries, 1):
    for run in range(6):
        sql = (
            "EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) "
            + query + ";"
        )
        result = subprocess.run(
            [
                "docker", "exec", "-i", "csci695-postgres",
                "psql", "-X", "-qAt",
                "-U", "postgres", "-d", "taxi_research",
                "-v", "ON_ERROR_STOP=1",
            ],
            input=sql, text=True, capture_output=True, check=True,
        )
        plan = json.loads(result.stdout)[0]

        if run == 0:
            continue

        (folder / f"Q{number}_run{run}.json").write_text(
            json.dumps(plan, indent=2)
        )
        rows.append({
            "query": f"Q{number}",
            "run": run,
            "execution_ms": plan["Execution Time"],
            "planning_ms": plan["Planning Time"],
        })

    times = [
        r["execution_ms"] for r in rows
        if r["query"] == f"Q{number}"
    ]
    print(f"Q{number}: {times}", flush=True)

with (folder / "timings.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Saved results to", folder)