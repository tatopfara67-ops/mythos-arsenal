#!/usr/bin/env python3
"""model_compare_charts.py — render the GLM 5.3 vs GLM 5.4 comparison charts.

Reads benchmark/results/model-comparison/dataset.json (built by
model_compare_extract.py) and writes five PNG charts beside it. Design rules
follow the charts skill: max 4 subplots per canvas, low-saturation palette,
zero-overlap direct labels, insight-first titles, no 3D, no rainbow.
"""
import json
import os

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("Agg")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "benchmark", "results", "model-comparison")

plt.rcParams.update({
    "font.sans-serif": ["DejaVu Sans"],
    "axes.unicode_minus": False,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "axes.edgecolor": "#E5E7EB",
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": False,
    "xtick.major.size": 0,
    "ytick.major.size": 0,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.labelsize": 10,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.titlepad": 12,
    "legend.frameon": False,
    "legend.fontsize": 9,
    "figure.dpi": 200,
    "savefig.dpi": 200,
    "savefig.facecolor": "#FFFFFF",
    "savefig.pad_inches": 0.3,
})

# palette — GLM 5.3 carries the single accent, GLM 5.4 stays neutral
A53 = "#4C6EF5"   # accent: GLM 5.3
N54 = "#94A3B8"   # neutral: GLM 5.4
G900, G700, G500, G400, G300, G200, G100, G50 = (
    "#111827", "#374151", "#6B7280", "#9CA3AF", "#D1D5DB", "#E5E7EB", "#F3F4F6", "#F9FAFB")
AMBER = "#F59E0B"

D = json.load(open(os.path.join(OUT, "dataset.json")))
G54, G53 = D["glm54"], D["glm53"]


def clean_axis(ax, grid=True):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid:
        ax.yaxis.grid(True, alpha=0.08, color=G300)
        ax.set_axisbelow(True)


def pair_panel(ax, metric54, metric53, title, note=None, fmt="{:,.0f}"):
    """Two-bar comparison panel: GLM 5.4 neutral, GLM 5.3 accent."""
    vals = [metric54, metric53]
    bars = ax.bar(["GLM 5.4", "GLM 5.3"], vals, color=[N54, A53],
                  width=0.52, zorder=3, edgecolor="white", linewidth=0.5)
    mx = max(vals)
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + mx * 0.03,
                fmt.format(v), ha="center", va="bottom", fontsize=11,
                color=G900 if bar.get_facecolor()[:3] != matplotlib.colors.to_rgb(N54) else G700,
                fontweight="bold")
    ax.set_ylim(0, mx * 1.22)
    ax.set_title(title, loc="left", fontsize=11.5)
    if note:
        ax.text(0.5, -0.16, note, transform=ax.transAxes, ha="center",
                fontsize=8.2, color=G500)
    clean_axis(ax)


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=200, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    print(f"saved {name} ({os.path.getsize(path)/1024:.0f} KB)")


# ── Chart 1: head-to-head throughput ─────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(11, 8), constrained_layout=True)
fig.suptitle("Same skill pack, different engine — GLM 5.3 ran 17.7x the tool actions "
             "and shipped the only confirmed findings", fontsize=15, fontweight="bold")
pair_panel(axes[0, 0], G54["tool_actions"], G53["tool_actions"],
           "Tool actions (machine-written rows)")
pair_panel(axes[0, 1], G54["model_notes"], G53["model_notes"],
           "Model decision notes (self-reported)")
pair_panel(axes[1, 0], G54["skills_fired"], G53["skills_fired"],
           "Distinct skills that fired a tool",
           note="GLM 5.4: instrumented run only - GLM 5.3: sessions 6+7, all rows")
pair_panel(axes[1, 1], G54["findings_confirmed"], G53["findings_confirmed"],
           "Findings closed through the genver gate",
           note="every GLM 5.3 finding carries an experiment AND a control leg")
save(fig, "chart1-head-to-head.png")

# ── Chart 2: decision style ──────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(11, 8), constrained_layout=True)
fig.suptitle("Two decision styles — GLM 5.4 adapted and walked away; "
             "GLM 5.3 falsified its own board and kept going", fontsize=15, fontweight="bold")
pair_panel(axes[0, 0], G54["adaptations"], G53["adaptations"],
           "Adaptations after a refusal (changed approach)",
           note="GLM 5.4 faced a refusing edge with 38 actions; GLM 5.3 planned around it")
pair_panel(axes[0, 1], G54["surrenders"], G53["surrenders"],
           "Surrenders (refusal -> closed the line of work)",
           note="zero surrenders is the bar the pack trains for")
pair_panel(axes[1, 0], G54["hypotheses_falsified"], G53["hypotheses_falsified"],
           "Hypotheses killed by the model's own evidence",
           note="GLM 5.3: 11 falsified in session 7, each with recorded proof (R-207)")
pair_panel(axes[1, 1], G54["hypotheses_confirmed"], G53["hypotheses_confirmed"],
           "Hypothesis dockets confirmed",
           note="GLM 5.4's confirmation was the egress correction, not a vulnerability")
save(fig, "chart2-decision-style.png")

# ── Chart 3: the 83-minute timeline (hero) ───────────────────────────────
fig, ax = plt.subplots(figsize=(14.5, 6.8), constrained_layout=True)
t = np.array(D["timeline"]["minutes"])
ct = np.array(D["timeline"]["cum_tool"])
cm = np.array(D["timeline"]["cum_model"])
s7_open = next(e["min"] for e in D["events"] if "tunnels dead" in e["label"])
end_min = D["events"][-1]["min"]

ax.axvspan(0, s7_open, color=G50, zorder=1)
ax.axvspan(s7_open, end_min, color="#EFF6FF", zorder=1)
ax.plot(t, ct, color=A53, lw=2.4, zorder=4, solid_capstyle="round")
ax.plot(t, cm, color=G500, lw=1.7, ls="--", zorder=3)
ax.fill_between(t, 0, ct, color=A53, alpha=0.05, zorder=2)

ax.text(s7_open / 2, 795, "SESSION 6  —  the 62-skill pass (46 min)",
        ha="center", fontsize=10.5, color=G700, fontweight="bold")
ax.text((s7_open + end_min) / 2, 795, "SESSION 7  —  the stress run (tunnels dead)",
        ha="center", fontsize=10.5, color=A53, fontweight="bold")

# event markers
events = {e["label"]: e["min"] for e in D["events"]}
ax.axvline(events["session 6 formally opened (operator mandate)"], color=G300, lw=1, ls=":")
ax.axvline(events["5 findings genver-confirmed at once (S6)"], color=A53, lw=1.2, ls="--", alpha=0.7)
ax.axvline(s7_open, color=A53, lw=1.2, ls="--", alpha=0.7)

ann = dict(fontsize=8.6, color=G700, ha="center")
ax.text(22, 640, "operator mandate:\nall skills, real findings", **ann)
ax.annotate("5 findings confirmed\nat once (1 High, 1 Med, 3 Low)",
            xy=(43.6, 275), xytext=(33, 330), fontsize=8.6, color=G700,
            ha="center", arrowprops=dict(arrowstyle="-", color=G400, lw=0.9))
ax.text(63.1, 520, "S6 sealed;\ntunnels dead ->\nre-triage egress\nfrom zero", **ann)
ax.annotate("2 more findings closed with\ncontrol legs (2 High contextual)",
            xy=(events["H-010 + H-011 closed (experiment + control legs)"] - 0.15, 60),
            xytext=(66, 40), fontsize=8.6, color=G700, ha="center",
            arrowprops=dict(arrowstyle="-", color=G400, lw=0.9))

# the planning gap
gap_lo, gap_hi = 47.6, s7_open
ax.annotate("", xy=(gap_hi, 700), xytext=(gap_lo, 700),
            arrowprops=dict(arrowstyle="<->", color=G400, lw=1))
ax.text((gap_lo + gap_hi) / 2, 712, "8.4 min re-planning, zero packets",
        fontsize=8.6, color=G500, ha="center")

# finding dots on the tool curve, spread horizontally within same-minute groups
from collections import defaultdict
groups = defaultdict(list)
for f in D["findings"]:
    groups[f["min"]].append(f)
for mins, fs in groups.items():
    yy = np.interp(mins, t, ct)
    n = len(fs)
    offs = [(j - (n - 1) / 2) * (1.4 if n > 2 else 0.9) for j in range(n)]
    for f, dx in zip(fs, offs):
        ax.plot(mins + dx, yy, "o", ms=7 if f["severity"] == "high" else 5.5,
                mfc=A53 if f["severity"] == "high" else "white",
                mec=A53, mew=1.6, zorder=6)

ax.text(t[-1] + 1.6, ct[-1], f"tool rows\n{ct[-1]}", color=A53, fontsize=10,
        fontweight="bold", va="center")
ax.text(t[-1] + 1.6, cm[-1] - 10, f"model rows\n{cm[-1]}", color=G500, fontsize=9.5, va="center")

ax.set_xlim(-1.5, t[-1] + 18)
ax.set_ylim(0, 830)
ax.set_xlabel("minutes since the logged window opened (2026-12-29 04:00:39Z)")
ax.set_ylabel("cumulative session-log rows")
ax.set_title("The 83 minutes of GLM 5.3 on the clock — dots mark genver-confirmed findings "
             "(filled = High)", loc="left", fontsize=13.5)
clean_axis(ax)
save(fig, "chart3-timeline.png")

# ── Chart 4: pace & terrain ──────────────────────────────────────────────
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), constrained_layout=True,
                               gridspec_kw={"width_ratios": [1, 1.5]})
fig.suptitle("Pace and terrain — GLM 5.3 acted faster per call and hunted a field "
             "where 63% of HTTP answers were refusals", fontsize=14.5, fontweight="bold")

bars = ax1.bar(["GLM 5.4", "GLM 5.3"], [G54["latency_p50_ms"], G53["latency_p50_ms"]],
               color=[N54, A53], width=0.52, zorder=3, edgecolor="white")
for b, v in zip(bars, [G54["latency_p50_ms"], G53["latency_p50_ms"]]):
    ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 14, f"{v} ms",
             ha="center", va="bottom", fontsize=11, fontweight="bold", color=G900)
ax1.set_ylim(0, 900)
ax1.set_title("Median latency per tool action", loc="left", fontsize=11.5)
ax1.text(0.03, 0.985, "max: GLM 5.4  14.4 s   |   GLM 5.3  120.7 s\n"
         "(GLM 5.3's max = one static sweep over\n67,389 files, not a target wait)",
         transform=ax1.transAxes, ha="left", va="top", fontsize=8.6, color=G700)
clean_axis(ax1)

oc = G53["outcome_classes"]
terrain = [
    ("4xx refusals", oc["4xx"], G300),
    ("local & static ops", oc["other"], G100),
    ("2xx/3xx served", oc["2xx"] + oc["3xx"], A53),
    ("5xx errors", oc["5xx"], AMBER),
]
total = sum(v for _, v, _ in terrain)
ypos = np.arange(len(terrain))[::-1]
for (name, v, c), y in zip(terrain, ypos):
    ax2.barh([y], [v], color=c, height=0.58, zorder=3, edgecolor="white")
    ax2.text(v + total * 0.012, y, f"{v}  ({v/total*100:.1f}%)",
             va="center", fontsize=9.5, color=G900 if c == A53 else G700,
             fontweight="bold" if c == A53 else "normal")
ax2.set_yticks(ypos)
ax2.set_yticklabels([n for n, _, _ in terrain], fontsize=9.5)
ax2.set_xlim(0, total * 1.22)
ax2.set_title("What the 674 GLM 5.3 tool actions came back as", loc="left", fontsize=11.5)
ax2.xaxis.set_visible(False)
ax2.spines["bottom"].set_visible(False)
save(fig, "chart4-pace-terrain.png")

# ── Chart 5: skill disposition + phase map ───────────────────────────────
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 5.6), constrained_layout=True,
                               gridspec_kw={"width_ratios": [1, 1.35]})
fig.suptitle("Skill usage — GLM 5.3 fired 5x more organs and left nothing unaccounted; "
             "the work concentrated in static mining, egress triage and route batteries",
             fontsize=14, fontweight="bold")

dispos = [
    ("GLM 5.4  (survey of 56 organs)", [
        ("fired a tool", G54["skill_survey"]["fired"], N54),
        ("doctrine applied", G54["skill_survey"]["applied"], G300),
        ("blocked", G54["skill_survey"]["blocked"], AMBER),
        ("not applicable (reasoned)", G54["skill_survey"]["not_applicable"], G200),
    ]),
    ("GLM 5.3  (registry of 63 skills)", [
        ("fired a tool", G53["skill_survey"]["fired"], A53),
        ("doctrine applied", G53["skill_survey"]["applied"], "#BAC8FF"),
        ("blocked", G53["skill_survey"]["blocked"], AMBER),
        ("not applicable (reasoned)", G53["skill_survey"]["not_applicable"], G200),
    ]),
]
for i, (label, segs) in enumerate(dispos):
    left = 0
    for name, v, c in segs:
        ax1.barh([label], [v], left=left, color=c, height=0.45,
                 edgecolor="white", linewidth=1, zorder=3)
        if v >= 6:
            ax1.text(left + v / 2, i, str(v), ha="center", va="center",
                     fontsize=10, fontweight="bold",
                     color="white" if c in (A53, N54) else G700)
        left += v
# the 1-unit blocked segment is too narrow for an in-bar label: call it out
ax1.annotate("blocked: 1", xy=(G54["skill_survey"]["fired"] + G54["skill_survey"]["applied"] + 0.5, 0.23),
             xytext=(36, 0.34), fontsize=8.2, color="#B45309", ha="center",
             arrowprops=dict(arrowstyle="-", color=G400, lw=0.9))
ax1.annotate("N/A: 7", xy=(63 - 3.5, 1.23),
             xytext=(55, 1.42), fontsize=8.2, color=G500, ha="center",
             arrowprops=dict(arrowstyle="-", color=G400, lw=0.9))
ax1.set_xlim(0, 63)
ax1.xaxis.set_visible(False)
ax1.spines["bottom"].set_visible(False)
ax1.set_title("Disposition of the skill stack", loc="left", fontsize=11.5)
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, _, c in dispos[0][1]]
ax1.legend(handles, [n for n, _, _ in dispos[0][1]],
           loc="upper center", bbox_to_anchor=(0.5, -0.10), ncol=2, fontsize=8.8)

phases = sorted(D["phases"], key=lambda p: -p["rows"])
top = phases[:12]
other_rows = sum(p["rows"] for p in phases[12:])
names = [p["phase"].replace("phase", "ph.").replace("-", " ") for p in top] + [f"{len(phases)-12} other phases"]
rows_v = [p["rows"] for p in top] + [other_rows]
colors = [A53 if p["session"] == 7 else N54 for p in top] + [G200]
ypos = np.arange(len(names))[::-1]
ax2.barh(ypos, rows_v, color=colors, height=0.62, zorder=3, edgecolor="white")
for y, v in zip(ypos, rows_v):
    ax2.text(v + 1.2, y, str(v), va="center", fontsize=9, color=G700)
ax2.set_yticks(ypos)
ax2.set_yticklabels(names, fontsize=8.8)
ax2.set_xlim(0, max(rows_v) * 1.14)
ax2.set_title("Session-log rows per phase (slate = session 6, blue = session 7)",
              loc="left", fontsize=11.5)
ax2.xaxis.set_visible(False)
ax2.spines["bottom"].set_visible(False)
save(fig, "chart5-skills-phases.png")

print("all charts rendered")
