#!/usr/bin/env python3
"""Check that every step listed in STATE/state.json completed_steps has its outputs."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "0.1": ["MASTER_PROMPT.md", "CLAUDE.md", "STATE/state.json", "STATE/HANDOFF.md",
            "STATE/LOG.md", "STATE/DECISIONS.md", "STATE/NEGATIVE_RESULTS.md", "STATE/project.json"],
    "0.2": ["journal_selection/candidates.csv", "journal_selection/timeline_stats.csv"],
    "0.3": ["journal_selection/journal_comparison.md", "journal_selection/journal_verification.md",
            "journal_selection/selected_journal.md"],
    "1.0": ["journal_selection/author_guidelines.md"],
    "2.0": ["literature/search_log.csv"],
    "3.0": ["literature/candidates.md", "STATE/siblings.md"],
    "4.1": ["literature/matrix.csv"],
    "4.2": ["literature/novelty_map.md"],
    "4.3": ["benchmark/reference_set.csv", "benchmark/rubric_scores.csv"],
    "5.0": ["experiments/PREREGISTRATION.md", "data/DATASETS.md"],
    "5.1": ["data/LEAKAGE_AUDIT.md"],
    "6.0": ["results/metrics.json", "results/statistics.json"],
}

def main() -> int:
    state = json.loads((ROOT / "STATE/state.json").read_text())
    bad = []
    for step in state.get("completed_steps", []):
        for f in REQUIRED.get(step, []):
            p = ROOT / f
            if not p.exists() or (p.is_file() and p.stat().st_size == 0):
                bad.append(f"{step}: missing {f}")
    for b in bad:
        print("MISMATCH", b)
    print("verify_state:", "OK" if not bad else f"{len(bad)} mismatches")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
