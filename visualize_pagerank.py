#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt
import os

# Final PageRank results (from your Docker output)
data = {
    "Page": ["Facebook", "Amazon", "Google", "GitHub", "StackOverflow",
             "Instagram", "Netflix", "Twitter", "Walmart", "YouTube", "Wikipedia"],
    "Rank": [1.818750, 1.457500, 1.457500, 0.735000, 0.735000,
             0.373750, 0.373750, 0.373750, 0.373750, 0.373750, 0.012500]
}

# Build DataFrame and sort descending by Rank
df = pd.DataFrame(data)
df = df.sort_values("Rank", ascending=False).reset_index(drop=True)

# Output filenames
out_dir = os.path.abspath(os.path.dirname(__file__))
csv_path = os.path.join(out_dir, "final_pagerank_results.csv")
png_path = os.path.join(out_dir, "final_pagerank_bar.png")

# Save CSV
df.to_csv(csv_path, index=False)

# Plot: single bar chart using matplotlib (no seaborn, default colors)
plt.figure(figsize=(11,6))
plt.bar(df["Page"], df["Rank"])
plt.xlabel("Page", fontsize=12)
plt.ylabel("PageRank Score", fontsize=12)
plt.title("Final PageRank Scores (Converged)", fontsize=14)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(png_path, dpi=200)
plt.close()

print("Saved CSV:", csv_path)
print("Saved PNG:", png_path)
