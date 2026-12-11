"""Parse report Fix sections into (target heading, code, narrative) units and align them with plan targets."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ydump  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
REP = ROOT / ".copilot-tracking/plans/reports"
ORIG = REP / "11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment.md"
FINAL = REP / "11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md"
PLAN = ROOT / ".copilot-tracking/plans/2026-11-12/meitem-golden-rec-stats-remediation-plan.instructions.md"

DISPLAY_TO_F = {}


def sections(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    out = {}
    cur = None
    fence = False
    for ln in lines:
        if ln.startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{1,4} ", ln):
            m = re.match(r"^#### (P\d-\d{3}): (.*)$", ln)
            if cur:
                out[cur[1]] = (cur[0], "\n".join(cur[2]))
            cur = (m.group(1), m.group(2).strip(), []) if m else None
            continue
        if cur:
            cur[2].append(ln)
    if cur:
        out[cur[1]] = (cur[0], "\n".join(cur[2]))
    return out


def fix_units(body):
    if "**Fix:**" not in body:
        return [], {}
    fix = body.split("**Fix:**", 1)[1]
    notes = ""
    if "**Notes:**" in fix:
        fix, rest = fix.split("**Notes:**", 1)
        notes = rest.split("\n\n", 1)[0].strip()
    units = []
    for m in re.finditer(r"(?ms)^\*Target (.*?)\*\n\n```(\w+)\n(.*?)\n```\n\n(.*?)(?=\n\n\*Target |\Z)", fix):
        units.append({"heading": m.group(1), "lang": m.group(2), "code": m.group(3), "narrative": m.group(4).strip()})
    fields = {}
    for key in ("Issue", "What does this solve", "Resiliency Impact", "Recommended Fix"):
        mm = re.search(r"\*\*%s:\*\* (.*)" % re.escape(key), body)
        if mm:
            fields[key] = mm.group(1).strip()
    fields["Notes"] = notes
    return units, fields


def plan_changes():
    text = PLAN.read_text(encoding="utf-8")
    changes = {}
    for m in re.finditer(r"\n### (CHANGE-[A-Z]+-\d{3}):", text):
        start = text.index("```yaml\n", m.end()) + len("```yaml\n")
        end = text.index("\n```", start)
        changes[m.group(1)] = ydump.load(text[start:end])["change"]
    return changes


def strip_label(code):
    lines = code.split("\n")
    if lines and "Illustrative proposal only." in lines[0]:
        lines = lines[1:]
    return "\n".join(lines).rstrip("\n")


if __name__ == "__main__":
    changes = plan_changes()
    title_to_change = {}
    for cid, c in changes.items():
        title_to_change[cid] = c
    orig = sections(ORIG)
    import json
    amap = {}
    import yaml
    asm = yaml.safe_load((REP / "11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment.assembly.yml").read_text(encoding="utf-8"))
    for row in asm["report_assembly_manifest"]["display_id_map"]:
        amap[row["display_id"]] = row["change_ids"][0]
    for title, (disp, body) in orig.items():
        cid = amap[disp]
        units, _ = fix_units(body)
        shown = [t for t in changes[cid]["proposed_implementations"] if t["target_kind"] != "test"]
        ok = len(units) == len(shown)
        mism = 0
        for u, t in zip(units, shown):
            if strip_label(t["proposed_implementation"]["illustrative_code"]) != u["code"]:
                mism += 1
        print(disp, cid, "units", len(units), "plan_nontest", len(shown), "aligned" if ok else "COUNT-DIFF", "code_mismatch", mism)
