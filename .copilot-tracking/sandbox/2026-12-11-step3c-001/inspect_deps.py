"""Inspect plan structure and dependencies on changes the SME withdrew."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import validate_plan_amendment as v  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
PLAN = ROOT / ".copilot-tracking/plans/2026-11-12/meitem-golden-rec-stats-remediation-plan.instructions.md"
WITHDRAWN = {f"CHANGE-AA-{n}" for n in ("007", "009", "010", "012", "013", "014", "016", "019")}

text = PLAN.read_text(encoding="utf-8")
changes = v.load_changes(text)
wd_targets = {t["target_id"]: cid for cid in WITHDRAWN for t in changes[cid]["proposed_implementations"]}
print("withdrawn target count", len(wd_targets))
for cid, c in changes.items():
    if cid in WITHDRAWN:
        continue
    if set(c.get("depends_on_change_ids") or []) & WITHDRAWN:
        print(cid, "depends_on_change_ids", sorted(set(c["depends_on_change_ids"]) & WITHDRAWN))
    for k in ("required_by_change_ids", "co_release_change_ids"):
        if set(c.get(k) or []) & WITHDRAWN:
            print(cid, k, sorted(set(c[k]) & WITHDRAWN))
    for t in c["proposed_implementations"]:
        deps = [d for d in (t.get("depends_on_target_ids") or []) if d in wd_targets]
        partners = [d for d in ((t.get("release_condition") or {}).get("partner_target_ids") or []) if d in wd_targets]
        cg = [r for r in (t.get("cross_group_requires") or []) if r["change_id"] in WITHDRAWN]
        if deps or partners or cg:
            print(" ", cid, t["target_id"], t["target_kind"], t.get("repository_path") or t.get("target_path"),
                  "deps", deps, "partners", partners, "cg", [(r["change_id"], r["kind"], r["resolved_target_ids"]) for r in cg])
print()
print("change keys:", list(changes["CHANGE-AA-019"].keys()))
print("target keys:", list(changes["CHANGE-AA-019"]["proposed_implementations"][0].keys()))
print("test keys:", list((changes["CHANGE-AA-001"].get("proposed_tests") or [{}])[0].keys()))
