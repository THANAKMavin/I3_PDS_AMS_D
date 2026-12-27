"""Problem 3. Students per Major

Draws the same data as a vertical bar chart (file order) and as a sorted
horizontal bar chart (with values), side by side.

Folder layout expected:
    TP4/
    ├── Code/       <- put this file here
    ├── TP4_Data/   <- majors.csv lives here
    └── figs/       <- created automatically
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Paths are relative to this file, so it works from any working directory
BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "TP4_Data"
FIGS = BASE.parent / "figs"
FIGS.mkdir(exist_ok=True)

# Step 1. Read the file, print the total, sort from smallest to largest
majors = pd.read_csv(DATA / "majors.csv")
print("Total students:", majors["students"].sum())
ranked = majors.sort_values("students")

# Step 2. Left chart: vertical bars in file order
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 3.6))
ax1.bar(majors["major"], majors["students"], color="tab:blue")
ax1.set_title("In file order")
ax1.set_ylabel("Students")
ax1.tick_params(axis="x", rotation=30)

# Step 3. Right chart: horizontal bars, sorted, with values at the bar ends
bars = ax2.barh(ranked["major"], ranked["students"], color="tab:green")
ax2.bar_label(bars, padding=3)
ax2.set_title("Sorted, with values")
ax2.set_xlabel("Students")

# Step 4. Fix the layout, save, and show
plt.tight_layout()
fig.savefig(FIGS / "p3_majors.png", dpi=150, bbox_inches="tight")
plt.show()