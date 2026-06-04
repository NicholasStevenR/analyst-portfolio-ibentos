"""
IBENTOS INC. -- BI Solution NPS by Segment & Report Delivery Dashboard
Seed: 5072 | Chart type: F-Survey/Reporting & BI
Job: Business Intelligence Specialist | Remote (Toronto, ON)
Posting: https://www.jobbank.gc.ca/jobsearch/jobposting/49628784
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED = 5072
OUT = os.path.join(os.path.dirname(__file__), "chart_p1.png")
NAVY, TEAL, AMBER, RED, LGREY, SLATE = "#1B3A5C", "#00897B", "#FF8F00", "#C62828", "#F5F5F5", "#546E7A"

rng = np.random.default_rng(SEED)
months = np.arange(1, 25)

nps_scores = {
    "IT Ops": 34 + np.linspace(0, 26, 24) + rng.normal(0, 3, 24),
    "Business Users": 28 + np.linspace(0, 31, 24) + rng.normal(0, 4, 24),
    "Exec/Mgmt": 41 + np.linspace(0, 18, 24) + rng.normal(0, 2.5, 24),
}
nps_scores = {k: np.clip(v, 10, 80) for k, v in nps_scores.items()}
delivery_rate = 82 + np.linspace(0, 14, 24) + rng.normal(0, 2, 24)
delivery_rate = np.clip(delivery_rate, 75, 99)
stakeholder_cov = 58 + np.linspace(0, 32, 24) + rng.normal(0, 2.5, 24)
stakeholder_cov = np.clip(stakeholder_cov, 50, 95)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11.5, 4), dpi=150, sharex=True)
fig.patch.set_facecolor(LGREY)
colors_used = [NAVY, TEAL, AMBER]
for (segment, vals), color in zip(nps_scores.items(), colors_used):
    ax1.plot(months, vals, color=color, lw=2, label=segment, alpha=0.88)
ax1.axhline(50, color=RED, lw=1.5, ls="--", label="Target NPS 50")
ax1.set_ylabel("NPS Score", fontsize=8, color=SLATE)
ax1.set_title("IBENTOS -- BI Solution NPS by Segment & Report Delivery KPIs (24-Month)", fontsize=9, color=NAVY, fontweight="bold", pad=4)
ax1.legend(fontsize=7, loc="upper left", ncol=4)
ax1.tick_params(labelsize=7)
ax1.set_facecolor(LGREY)
ax2.fill_between(months, delivery_rate, color=TEAL, alpha=0.65, label="Report Delivery Rate %")
ax2.plot(months, stakeholder_cov, color=AMBER, lw=2, ls="--", label="Stakeholder Coverage %")
ax2.axhline(95, color=RED, lw=1.2, ls=":", label="Delivery Target 95%")
ax2.set_ylabel("Rate (%)", fontsize=8, color=SLATE)
ax2.set_xlabel("Month", fontsize=8, color=SLATE)
ax2.set_ylim(45, 105)
ax2.legend(fontsize=7, loc="upper left", ncol=3)
ax2.tick_params(labelsize=7)
ax2.set_facecolor(LGREY)
plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches="tight")
plt.close()
print(f"Saved: {OUT}")
