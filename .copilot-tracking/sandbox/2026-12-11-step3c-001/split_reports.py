"""Split original and final reports into finding sections and summarize differences."""
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REP = ROOT / ".copilot-tracking/plans/reports"
ORIG = REP / "11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment.md"
FINAL = REP / "11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md"
OUT = Path(__file__).parent


def split(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    units, cur, top, prio, cat = [], None, None, None, None
    pre = []
    for ln in lines:
        m4 = re.match(r"^#### ((P\d)-\d{3}): (.*)$", ln)
        if re.match(r"^# \d", ln):
            top = ln
            if cur:
                units.append(cur); cur = None
            pre.append(ln); continue
        if ln.startswith("## P"):
            prio = ln
            if cur:
                units.append(cur); cur = None
            continue
        if ln.startswith("### ") and not ln.startswith("####"):
            cat = ln[4:]
            if cur:
                units.append(cur); cur = None
            continue
        if m4:
            if cur:
                units.append(cur)
            cur = {"display": m4.group(1), "title": m4.group(3), "top": top, "prio_section": prio,
                   "category": cat, "lines": []}
            continue
        if cur is not None:
            cur["lines"].append(ln)
        else:
            pre.append(ln)
    if cur:
        units.append(cur)
    return units, pre


def norm(text, disp):
    return re.sub(r"\bP\d-\d{3}\b", "PX-XXX", text)


o_units, o_pre = split(ORIG)
f_units, f_pre = split(FINAL)
o_by_title = {u["title"]: u for u in o_units}
res = []
matched_o = set()
for fu in f_units:
    ou = o_by_title.get(fu["title"])
    basis = "exact_title"
    if not ou:
        basis = None
    if ou:
        matched_o.add(ou["display"])
        ot = norm("\n".join(ou["lines"]), ou["display"]).splitlines()
        ft = norm("\n".join(fu["lines"]), fu["display"]).splitlines()
        diff = list(difflib.unified_diff(ot, ft, lineterm="", n=0))
        (OUT / f"diff-{ou['display']}-to-{fu['display']}.diff").write_text("\n".join(diff), encoding="utf-8")
        res.append({"orig": ou["display"], "final": fu["display"], "basis": basis,
                    "orig_top": ou["top"], "final_top": fu["top"], "orig_prio": ou["prio_section"],
                    "final_prio": fu["prio_section"], "orig_cat": ou["category"], "final_cat": fu["category"],
                    "orig_lines": len(ot), "final_lines": len(ft),
                    "diff_added": sum(1 for d in diff if d.startswith("+") and not d.startswith("+++")),
                    "diff_removed": sum(1 for d in diff if d.startswith("-") and not d.startswith("---"))})
    else:
        res.append({"final": fu["display"], "title": fu["title"], "basis": "unmatched"})
removed = [{"orig": u["display"], "title": u["title"]} for u in o_units if u["display"] not in matched_o]
pre_diff = list(difflib.unified_diff(norm("\n".join(o_pre), "").splitlines(), norm("\n".join(f_pre), "").splitlines(), lineterm="", n=0))
(OUT / "diff-nonfinding.diff").write_text("\n".join(pre_diff), encoding="utf-8")
json.dump({"matched": res, "removed": removed}, sys.stdout, indent=1)
