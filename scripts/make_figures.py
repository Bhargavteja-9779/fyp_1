#!/usr/bin/env python3
"""All figures from results/ only. Colour-blind-safe reference palette (dataviz skill); 300 dpi PNG + TIFF."""
import glob, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"; FIG.mkdir(exist_ok=True)
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2 = "#191919", "#666666"
plt.rcParams.update({"font.size": 8, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "axes.axisbelow": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.5, "font.family": "DejaVu Sans"})

def run(exp, **kv):
    for d in sorted(glob.glob(str(ROOT / f"results/runs/{exp}/*/seed_0"))):
        c = yaml.safe_load(open(d + "/config.yaml"))
        if all(c.get(k) == v for k, v in kv.items()):
            return Path(d), c, json.load(open(d + "/metrics.json"))
    raise FileNotFoundError(exp, kv)

def save(fig, name):
    fig.savefig(FIG / f"{name}.png", dpi=300, bbox_inches="tight")
    import io
    from PIL import Image
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=300, bbox_inches="tight"); buf.seek(0)
    Image.open(buf).convert("RGB").save(FIG / f"{name}.tiff", compression="tiff_lzw", dpi=(300, 300))
    plt.close(fig)

def fig_revisions():
    d, c, m = run("a1a3", tag="main", mode="full")
    rev = pd.read_csv(d / "revision_table.csv.gz")
    r = rev[rev.t.between(2014, 2024) & rev.pct_r_first.notna() & (rev.n_tested_first >= 10) & rev.delta.notna()]
    fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.4), gridspec_kw=dict(width_ratios=[1.2, 1, 1]))
    bins = np.arange(-15.25, 15.5, 0.5)
    ax[0].hist(r.delta.clip(-15, 15), bins=bins, color=C[0], edgecolor="white", linewidth=0.3)
    ax[0].set_yscale("log"); ax[0].set_xlabel("Revision of %R, latest − first release (pp)"); ax[0].set_ylabel("Cells (log scale)")
    ax[0].axvspan(-1, 1, color="#e6e6e6", zorder=0); ax[0].set_title("A", loc="left", fontweight="bold")
    by = pd.DataFrame(m["a1_by_pathogen"]).sort_values("share_gt1pp")
    from statsmodels.stats.proportion import proportion_confint
    k_ = (by.share_gt1pp * by.n).round(); lo_, hi_ = proportion_confint(k_, by.n, method="wilson")
    ax[1].barh(by.pathogen.str.replace(" spp.", ""), 100 * by.share_gt1pp, color=C[0], height=0.6,
               xerr=[100 * (by.share_gt1pp - lo_), 100 * (hi_ - by.share_gt1pp)], error_kw=dict(ecolor=INK2, lw=0.8))
    ax[1].set_xlabel("Cells revised by > 1 pp (%)"); ax[1].set_title("B", loc="left", fontweight="bold")
    ax[1].tick_params(axis="y", labelsize=6.5)
    for lbl in ax[1].get_yticklabels(): lbl.set_fontstyle("italic")
    yr = pd.DataFrame(m["a1_by_year"])
    ax[2].plot(yr.t, 100 * yr.share_gt1pp, color=C[0], lw=2, marker="o", ms=3)
    ax[2].set_xlabel("Data year"); ax[2].set_ylabel("Cells revised by > 1 pp (%)"); ax[2].set_title("C", loc="left", fontweight="bold")
    fig.tight_layout(); save(fig, "fig2_revisions")

def fig_flags():
    d, c, m = run("a1a3", tag="main", mode="full")
    t = pd.DataFrame(m["a3"]["table"]).fillna(0)
    order = ["decreasing", "none", "increasing"]
    t = t.reindex(index=order, columns=order).fillna(0)  # DataFrame(crosstab.to_dict()): index=real time, columns=latest
    mat = t.to_numpy()
    fig, ax = plt.subplots(figsize=(3.0, 2.6))
    ax.imshow(np.log10(mat + 1), cmap="Blues"); ax.grid(False)
    for i in range(3):
        for j in range(3):
            ax.text(j, i, f"{int(mat[i, j]):,}", ha="center", va="center", color="white" if mat[i, j] > 300 else INK, fontsize=8)
    ax.set_xticks(range(3), order); ax.set_yticks(range(3), order)
    ax.set_xlabel("Trend class using latest release"); ax.set_ylabel("Trend class in real time")
    save(fig, "figS2_trend_flags")

if __name__ == "__main__":
    fig_revisions(); fig_flags()
    print("figures written")

def fig_forecast():
    m = json.load(open(ROOT / "results/metrics.json"))
    a = pd.DataFrame(m["a4"])
    names = {"M1_persistence": "Persistence", "M2_mean3": "Mean of last 3 y", "M3_lintrend": "Linear trend (logit)",
             "M4_ets_damped": "Damped ETS", "M5_arima": "ARIMA", "M6_eb_shrink": "EB-shrunk trend", "M7_gbm": "Gradient boosting"}
    order = list(names)
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.8), sharey=True)
    for ax, sp, title in zip(axs, ["test", "external"], ["A  Locked test (targets 2021–2023)", "B  External period (targets 2024–2025)"]):
        for k, (rg, lab, col, off) in enumerate([("R1", "Real-time training and truth (R1)", C[0], -0.15),
                                                 ("R2", "Latest-release training and truth (R2)", C[1], 0.15)]):
            d = a[(a.split == sp) & (a.regime == rg)].set_index("model").reindex(order)
            y = np.arange(len(order)) + off
            ax.errorbar(d.mae, y, xerr=[d.mae - d.mae_lo, d.mae_hi - d.mae], fmt="o", ms=4, color=col, ecolor=col,
                        elinewidth=1.2, capsize=0, label=lab)
        ax.set_yticks(range(len(order)), [names[o] for o in order]); ax.invert_yaxis()
        ax.set_xlabel("Mean absolute error (percentage points)"); ax.set_title(title, loc="left", fontsize=8, fontweight="bold")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, fontsize=7, loc="upper center", ncol=2, bbox_to_anchor=(0.55, 1.06))
    fig.tight_layout(); save(fig, "figS1_forecast_mae")

def fig_noise_paired():
    m = json.load(open(ROOT / "results/metrics.json")); st = json.load(open(ROOT / "results/statistics.json"))
    u4 = m["amend2"]["u4"]
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.6))
    q = u4["mdc_by_n_quartile"]
    ax[0].bar(range(4), list(q.values()), color=C[0], width=0.6)
    ax[0].set_xticks(range(4), list(q.keys()), fontsize=7)
    ax[0].set_xlabel("Quartile of tested isolates per country and pathogen–antimicrobial group")
    ax[0].set_ylabel("Minimum detectable change (pp)"); ax[0].set_title("A", loc="left", fontweight="bold")
    c = pd.DataFrame(st["a4_contrast_R2_minus_R1"])
    names = {"M1_persistence": "Persistence", "M2_mean3": "Mean of last 3 y", "M3_lintrend": "Linear trend (logit)",
             "M4_ets_damped": "Damped ETS", "M5_arima": "ARIMA", "M6_eb_shrink": "EB-shrunk trend", "M7_gbm": "Gradient boosting"}
    for k, (sp, col, off, lab) in enumerate([("test", C[0], -0.15, "Locked test 2021–2023"), ("external", C[1], 0.15, "External 2024–2025")]):
        d = c[c.split == sp].set_index("model").reindex(list(names))
        y = np.arange(len(names)) + off
        ax[1].errorbar(d["diff"], y, xerr=[d["diff"] - d["lo"], d["hi"] - d["diff"]], fmt="o", ms=4, color=col, elinewidth=1.2, label=lab)
    ax[1].axvline(0, color=INK2, lw=0.8)
    for xm in (-0.1, 0.1):
        ax[1].axvline(xm, color=INK2, lw=0.8, ls="--")
    ax[1].set_xlim(-0.13, 0.13); ax[1].text(0.1, -0.55, "±0.1 pp margin", fontsize=6, color=INK2, ha="center", va="bottom"); ax[1].set_yticks(range(len(names)), list(names.values())); ax[1].invert_yaxis()
    ax[1].set_xlabel("Paired MAE difference, R2 − R1 (pp)"); ax[1].set_title("B", loc="left", fontweight="bold")
    ax[1].legend(frameon=False, fontsize=6.5, loc="upper center", bbox_to_anchor=(0.45, -0.22), ncol=2)
    fig.tight_layout(); save(fig, "fig3_noise_and_paired")

if __name__ == "__main__":
    fig_forecast(); fig_noise_paired()

def fig_design():
    from matplotlib.patches import FancyBboxPatch
    fig, ax = plt.subplots(figsize=(7.6, 2.8)); ax.axis("off"); ax.set_xlim(-0.2, 10.3); ax.set_ylim(0.2, 4.0)
    def box(x, y, w, h, txt, col):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.08", fc=col, ec=INK2, lw=0.6))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=6.8, color=INK, wrap=True)
    box(0.0, 1.3, 2.4, 1.4, "ECDC Surveillance Atlas\narchived annual releases\nEARS-Net 2014–2025\nFWD-AMR 2019–2021", "#eaf2fc")
    box(2.75, 1.3, 2.0, 1.4, "Cells: country ×\npathogen–antimicrobial\ngroup × data year\nfirst vs latest release", "#eaf2fc")
    items = [("Revision size and correlates;\nwithdrawn cells", 3.1), ("Real-time trend, map-class\nand ranking decisions", 2.2),
             ("Forecasts under real-time vs\nrevised data (seven models)", 1.3), ("Replication in food- and\nwaterborne stream; sampling", 0.4)]
    for txt, y in items:
        box(5.2, y, 2.9, 0.75, txt, "#fdf0e8")
    box(8.4, 1.3, 1.5, 1.4, "Locked test\n2021–2023\nExternal\n2024–2025\n(forecasts only)", "#e6f7f2")
    for x0, x1, y in [(2.4, 2.7, 2.0), (4.8, 5.25, 2.0)]:
        ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="->", color=INK2, lw=0.8))
    ax.annotate("", xy=(8.35, 1.7), xytext=(8.15, 1.68), arrowprops=dict(arrowstyle="->", color=INK2, lw=0.8))
    save(fig, "fig1_design")

if __name__ == "__main__":
    fig_design()
