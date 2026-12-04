import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("results/comparison.csv", index_col="query")

ax = data[["baseline_ms", "indexed_ms"]].plot.bar(
    figsize=(8, 5), logy=True, rot=0
)
ax.set_xlabel("Query")
ax.set_ylabel("Median execution time (ms, logarithmic scale)")
ax.set_title("Query execution before and after indexing")
ax.legend(["Baseline", "Indexed"])

plt.tight_layout()
plt.savefig("figures/query_times.png", dpi=300)
plt.savefig("figures/query_times.pdf")
plt.close()

print("Saved chart in figures/")


buffers = pd.read_csv("results/buffers.csv")
buffers["blocks"] = buffers.shared_hits + buffers.shared_reads

buffers.pivot(
    index="query", columns="stage", values="blocks"
).plot.bar(figsize=(8, 5), rot=0)

plt.ylabel("Median hits + median reads")
plt.title("Shared-buffer activity by query")
plt.tight_layout()
plt.savefig("figures/buffer_activity.png", dpi=300)
plt.savefig("figures/buffer_activity.pdf")
plt.close()

sizes = pd.read_csv("results/index_sizes.csv")
sizes["size_mib"] = sizes.size_bytes / (1024 ** 2)

sizes.plot.bar(
    x="index_name", y="size_mib",
    figsize=(8, 5), legend=False, rot=20
)

plt.xlabel("Index")
plt.ylabel("Index size (MiB)")
plt.title("Index storage requirements")
plt.tight_layout()
plt.savefig("figures/index_sizes.png", dpi=300)
plt.savefig("figures/index_sizes.pdf")
plt.close()