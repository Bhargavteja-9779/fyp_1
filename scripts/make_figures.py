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
    fig.savefig(FIG / f"{name}.tiff", dpi=300, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"})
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
    ax[1].barh(by.pathogen.str.replace(" spp.", ""), 100 * by.share_gt1pp, color=C[0], height=0.6)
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
    save(fig, "fig4_trend_flags")

if __name__ == "__main__":
    fig_revisions(); fig_flags()
    print("figures written")
