#!/usr/bin/env python3
"""Part I.2 style linter on manuscript/build/manuscript_filled.md. Exit 1 on banned terms or exceeded rations."""
import re, sys, statistics
from pathlib import Path
T = (Path(__file__).resolve().parents[1] / "manuscript/build/manuscript_filled.md").read_text()
body = T.split("# References")[0]
BANNED = [r"\bdelve", r"\btapestry", r"\brealm", r"\bintricate", r"\bmeticulous", r"\bpivotal", r"\bparamount", r"\bseamless",
          r"cutting-edge", r"groundbreaking", r"revolutionary", r"unprecedented", r"game-changer", r"\bharness", r"\bunlock",
          r"shed light on", r"pave the way", r"a testament to", r"plays? a (crucial|vital) role", r"in today's world", r"in the era of",
          r"it is worth noting", r"it is important to note", r"^Notably,", r"silent pandemic", r"\blandscape", r"\bleverag",
          r"state-of-the-art", r"^In conclusion,"]
RATION = {r"\brobust": 2, r"\bnovel\b": 2, r"not only .{0,80} but also": 1, r"—": 6, r"\bsignificant(ly)?\b": 4}
issues = []
for b in BANNED:
    for m in re.finditer(b, body, re.I | re.M):
        issues.append(f"BANNED '{m.group(0)}' at …{body[max(0,m.start()-40):m.end()+40]!r}")
for r, mx in RATION.items():
    n = len(re.findall(r, body, re.I))
    if n > mx:
        issues.append(f"RATION '{r}' used {n} > {mx}")
paras = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.startswith("#")]
chains = len(re.findall(r"\b(Moreover|Furthermore|Additionally)\b", body))
if chains > 1: issues.append(f"connective chain words used {chains} times")
if re.search(r"\?\s", body.split("# 3 Results")[0].split("# 1 Introduction")[-1]) and False: pass
rq = [s for s in re.findall(r"[^.?!]*\?", body) if not s.strip().startswith("#") and "##" not in s]
qs = [q for q in rq if len(q) > 0 and not re.search(r"^\s*#+", q)]
heads = set(re.findall(r"^## .*\?$", body, re.M))
rhet = [q for q in qs if q.strip() not in {h[3:] for h in heads} and not any(q.strip() in h for h in heads)]
if rhet: issues.append(f"possible rhetorical questions: {len(rhet)}")
sents = [s for s in re.split(r"(?<=[.!?])\s+", " ".join(paras)) if len(s.split()) > 2]
lens = [len(s.split()) for s in sents]
openers = {}
for p in paras:
    w = p.split()[0] if p.split() else ""
    openers[w] = openers.get(w, 0) + 1
rep = {k: v for k, v in openers.items() if v >= 4 and k not in ("The", "**Background:**", "**Figure")}
if rep: issues.append(f"repeated paragraph openers: {rep}")
res = body.split("# 3 Results")[1].split("# Data availability")[0] if "# 3 Results" in body else ""
nonum = [p[:60] for p in re.split(r"\n\s*\n", res) if p.strip() and not p.startswith("#") and not re.search(r"\d|\(\d", p)]
if nonum: issues.append(f"Results/Discussion paragraphs without number or citation: {nonum}")
print(f"sentences {len(lens)}, mean length {statistics.mean(lens):.1f}, SD {statistics.pstdev(lens):.1f}; em dashes {body.count('—')}")
for i in issues: print(i)
print("style_lint:", "OK" if not issues else f"{len(issues)} issue(s)")
sys.exit(1 if issues else 0)
