#!/usr/bin/env python3
"""E.6.4 gate: our scores vs reference-set median and 75th percentile.
Usage: python scripts/benchmark_compare.py <version k>  -> benchmark/benchmark_report_v<k>.md"""
import sys
from pathlib import Path
import pandas as pd
B = Path(__file__).resolve().parents[1] / "benchmark"
ITEMS = ["novelty", "gap", "data", "baselines", "sensitivity", "statistics", "robustness", "insight",
         "reproducibility", "significance", "clarity"]
def main():
    k = sys.argv[1] if len(sys.argv) > 1 else "1"
    ref = pd.read_csv(B / "rubric_scores.csv")
    ours = pd.read_csv(B / "our_scores.csv").iloc[-1]
    med, p75 = ref[ITEMS].median(), ref[ITEMS].quantile(.75)
    rows, ok_all, above75 = [], True, []
    for it in ITEMS:
        o = float(ours[it]); ge_med = o >= med[it]; ge75 = o >= p75[it]
        ok_all &= ge_med
        if ge75: above75.append(it)
        rows.append(f"| {it} | {o:g} | {med[it]:g} | {p75[it]:g} | {'yes' if ge_med else 'NO'} | {'yes' if ge75 else 'no'} |")
    nov = "novelty" in above75
    others = [i for i in above75 if i != "novelty"]
    redundant = str(ours.get("redundant_by_reference", "no")).lower() not in ("no", "false", "0", "nan")
    gate = ok_all and nov and len(others) >= 2 and not redundant
    ours_total, ref_tot = float(ours[ITEMS].sum()), ref[ITEMS].sum(axis=1)
    txt = [f"# Benchmark report v{k}", f"Scorer: {ours.get('scorer', 'NR')}; basis: {ours.get('basis', 'NR')}", "",
           "| item | ours | ref median | ref 75th | ≥ median | ≥ 75th |", "|---|---|---|---|---|---|", *rows, "",
           f"Total: ours {ours_total:g}; reference median total {ref_tot.median():g}, 75th {ref_tot.quantile(.75):g}, max {ref_tot.max():g}.",
           f"All items ≥ median: {ok_all}. Novelty ≥ 75th: {nov}. Other items ≥ 75th: {others}. Redundant by a reference paper: {redundant}.",
           f"**GATE {'PASSED' if gate else 'FAILED'}**"]
    (B / f"benchmark_report_v{k}.md").write_text("\n".join(txt) + "\n")
    print("\n".join(txt))
if __name__ == "__main__":
    main()
