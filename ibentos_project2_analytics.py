"""
IBENTOS INC. -- BI Data Source Completeness & ETL Pipeline Health Audit
Seed: 5073 | Chart type: B-Data Quality & ETL
Job: Business Intelligence Specialist | Remote (Toronto, ON)
Posting: https://www.jobbank.gc.ca/jobsearch/jobposting/49628784
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 5073
OUT = os.path.join(os.path.dirname(__file__), "chart_p2.png")
NAVY, TEAL, AMBER, RED, LGREY, SLATE = "#1B3A5C", "#00897B", "#FF8F00", "#C62828", "#F5F5F5", "#546E7A"

rng = np.random.default_rng(SEED)
months = np.arange(1, 25)

sources = ["CRM", "ERP", "Data Lake", "API Gateway", "Legacy DB"]
completeness = np.array([
    85 + np.linspace(0, 11, 24) + rng.normal(0, 2, 24),
    90 + np.linspace(0, 6, 24) + rng.normal(0, 1.5, 24),
    78 + np.linspace(0, 16, 24) + rng.normal(0, 2.5, 24),
    92 + np.linspace(0, 4, 24) + rng.normal(0, 1, 24),
    75 + np.linspace(0, 18, 24) + rng.normal(0, 3, 24),
])
completeness = np.clip(completeness, 68, 99)
pipeline_ok = 86 + np.linspace(0, 11, 24) + rng.normal(0, 1.8, 24)
pipeline_ok = np.clip(pipeline_ok, 78, 99)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 4), dpi=150, sharex=True)
fig.patch.set_facecolor(LGREY)
for i, (src, row) in enumerate(zip(sources, completeness)):
    ax1.plot(months, row, color=[NAVY, TEAL, AMBER, SLATE, RED][i], lw=1.8, label=src, alpha=0.88)
ax1.axhline(90, color=RED, lw=1.2, ls="--", label="Target 90%")
ax1.set_ylabel("Completeness (%)", fontsize=8, color=SLATE)
ax1.set_title("IBENTOS -- BI Data Source Completeness & ETL Pipeline Health (24-Month)", fontsize=9, color=NAVY, fontweight="bold", pad=4)
ax1.legend(fontsize=6.5, ncol=3, loc="lower right")
ax1.tick_params(labelsize=7)
ax1.set_facecolor(LGREY)
ax2.fill_between(months, pipeline_ok, color=TEAL, alpha=0.6, label="Pipeline Success %")
ax2.fill_between(months, 100, pipeline_ok + (100 - pipeline_ok), color=RED, alpha=0.3, label="Failure %")
ax2.axhline(95, color=AMBER, lw=1.5, ls="--", label="Target 95%")
ax2.set_ylabel("Pipeline Rate (%)", fontsize=8, color=SLATE)
ax2.set_xlabel("Month", fontsize=8, color=SLATE)
ax2.set_ylim(0, 105)
ax2.legend(fontsize=7, loc="lower right")
ax2.tick_params(labelsize=7)
ax2.set_facecolor(LGREY)
plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches="tight")
plt.close()
print(f"Saved: {OUT}")
