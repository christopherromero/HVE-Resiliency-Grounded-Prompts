"""Print compact summaries of the named targets."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import validate_plan_amendment as v  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
PLAN = ROOT / ".copilot-tracking/plans/2026-11-12/meitem-golden-rec-stats-remediation-plan.instructions.md"
text = PLAN.read_text(encoding="utf-8")
changes = v.load_changes(text)
want = set(sys.argv[1:])
show_code = "--code" in want
for cid, c in changes.items():
    for t in c["proposed_implementations"]:
        if t["target_id"] in want:
            pi = t["proposed_implementation"]
            print("=" * 100)
            print(cid, t["target_id"], t["target_kind"], t["target"].get("repository_path"), t["target"].get("symbol"),
                  t["target"].get("target_state"))
            print("NARR:", pi.get("narrative_explanation"))
            print("DEPS:", t.get("depends_on_target_ids"), "REL:", t.get("release_condition"), "CG:", t.get("cross_group_requires"))
            print("BOUNDARY allowed:", t["change_boundary"]["implementation_allowed"], "approval:", t["change_boundary"]["approval"]["status"],
                  "validates:", t.get("validates_target_ids"))
            if show_code:
                print(pi.get("illustrative_code"))
