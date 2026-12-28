"""Generate Figure 1 for WPR-2026-12-28.

Panel A: age of each reporting source against a 7-day freshness standard.
Panel B: status of the December 21 acceptance criteria and the December 14 remediation gates.
Panel C: 2026 weekly report cadence with the 7-day standard applied to each interval.
All values are taken from dated checks recorded in the report's Appendix A.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

NAVY = "#14213d"
AMBER = "#f2a541"
GREEN = "#2e8b57"
RED = "#c0392b"
SLATE = "#6b7280"

OUT = Path(__file__).with_name("reporting_health_2026-12-28.png")
TODAY = date(2026, 12, 28)

# (label, as-of date or None, status)  status: fresh / stale / missing
sources = [
    ("Supervisor runtime (local)", date(2026, 12, 28), "fresh"),
    ("Test suite on main", date(2026, 12, 28), "fresh"),
    ("Repository / CI / PR state", date(2026, 12, 28), "fresh"),
    ("Gate verifier output", date(2026, 12, 28), "fresh"),
    ("Last non-report code commit", date(2026, 11, 14), "stale"),
    ("Weekly report cadence", date(2026, 12, 21), "fresh"),
    ("Project & finance baseline", date(2026, 6, 22), "stale"),
    ("Project permit register", date(2026, 6, 22), "stale"),
    ("Permit monitor dataset", date(2026, 3, 22), "stale"),
    ("Essex live permit lane", date(2026, 12, 20), "stale"),
    ("Stripe / revenue ledger", None, "missing"),
    ("Safety / quality / RFI records", None, "missing"),
]

# December 21 acceptance criteria (8) and December 14 remediation gates (7)
criteria = [("WPR-12-21 A1 owner decisions", "open"),
            ("WPR-12-21 A2 source pack", "open"),
            ("WPR-12-21 A3 P-1034 disposition", "open"),
            ("WPR-12-21 A4 Alpha closeout", "open"),
            ("WPR-12-21 A5 permit-data decision", "open"),
            ("WPR-12-21 A6 PR merge/close", "open"),
            ("WPR-12-21 A7 CI + endpoints", "met"),
            ("WPR-12-21 A8 revenue export", "open")]
gates = [("G1 control owner", "fail"), ("G2 action issues", "fail"),
         ("G3 merge protection", "fail"), ("G4 independent review", "fail"),
         ("G5 data ownership", "fail"), ("G6 revenue reporter", "fail"),
         ("G7 export manifest", "fail")]

reports = [date(2026, 2, 16), date(2026, 2, 23), date(2026, 3, 2), date(2026, 3, 9),
           date(2026, 3, 16), date(2026, 3, 23), date(2026, 6, 22), date(2026, 7, 20),
           date(2026, 7, 27), date(2026, 12, 7), date(2026, 12, 14), date(2026, 12, 21), TODAY]

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5})
fig = plt.figure(figsize=(13, 11), dpi=150)
gs = fig.add_gridspec(2, 2, height_ratios=[1.35, 1], hspace=0.42, wspace=0.30,
                      left=0.27, right=0.97, top=0.90, bottom=0.07)

# Panel A
axA = fig.add_subplot(gs[:, 0])
labels, ages = [], []
for label, d, status in reversed(sources):
    labels.append(label)
    ages.append(280 if d is None else (TODAY - d).days)
colors = [SLATE if s == "fresh" else (AMBER if s == "stale" else RED) for _, _, s in reversed(sources)]
y = range(len(labels))
axA.barh(y, ages, color=colors, height=0.62)
axA.set_yticks(list(y))
axA.set_yticklabels([l if ages[i] != 280 else f"{l} (unavailable)" for i, l in enumerate(labels)])
axA.axvline(7, color=GREEN, ls="--", lw=1.2)
axA.text(9, -0.9, "7-day standard", color=GREEN, fontsize=7.5)
for i, a in enumerate(ages):
    axA.text(a + 3, i, "n/a" if a == 280 else f"{a} d", va="center", fontsize=7.5,
             color=RED if a == 280 else NAVY)
axA.set_xlim(0, 320)
axA.set_xlabel("Age on December 28, 2026 (days)")
axA.set_title("A. Reporting-source age vs. 7-day freshness standard", loc="left", fontsize=10, fontweight="bold", color=NAVY)
axA.spines[["top", "right"]].set_visible(False)
axA.legend(handles=[Patch(color=SLATE, label="Fresh (0-7 days)"), Patch(color=AMBER, label="Stale"),
                    Patch(color=RED, label="Unavailable")], loc="center right", frameon=False, fontsize=7.5)

# Panel B
axB = fig.add_subplot(gs[0, 1])
items = criteria + gates
names = [n for n, _ in items]
state = [s for _, s in items]
colB = {"met": GREEN, "open": AMBER, "fail": RED}
axB.barh(range(len(items)), [1] * len(items), color=[colB[s] for s in state], height=0.7)
axB.set_yticks(range(len(items)))
axB.set_yticklabels(names)
axB.axhline(7.5, color="black", lw=0.8)
for i, s in enumerate(state):
    axB.text(0.02, i, s.upper(), va="center", color="white", fontsize=7.5, fontweight="bold")
axB.set_xlim(0, 1)
axB.set_xticks([])
axB.set_title("B. Acceptance criteria (WPR-12-21): 1 of 8 met; remediation gates: 0 of 7",
              loc="left", fontsize=10, fontweight="bold", color=NAVY)
axB.spines[["top", "right", "bottom"]].set_visible(False)

# Panel C
axC = fig.add_subplot(gs[1, 1])
gaps = [(b - a).days for a, b in zip(reports, reports[1:])]
cols = [GREEN if g == 7 else RED for g in gaps]
axC.bar(range(len(gaps)), gaps, color=cols, width=0.7)
axC.set_yscale("log")
axC.set_xticks(range(len(gaps)))
axC.set_xticklabels([b.strftime("%b %d") for b in reports[1:]], rotation=60, fontsize=7.5)
for i, g in enumerate(gaps):
    axC.text(i, g * 1.15, str(g), ha="center", fontsize=7.5)
axC.axhline(7, color=NAVY, ls="--", lw=1)
axC.set_ylim(5, 400)
axC.set_ylabel("Days since prior report (log)")
axC.set_title("C. 2026 weekly report cadence: 9 of 12 intervals at the 7-day standard",
              loc="left", fontsize=10, fontweight="bold", color=NAVY)
axC.spines[["top", "right"]].set_visible(False)

fig.suptitle("Figure 1. Reporting health on December 28, 2026", x=0.27, ha="left", fontsize=13,
             fontweight="bold", color=NAVY)
fig.savefig(OUT, bbox_inches="tight", facecolor="white")
print(OUT)
