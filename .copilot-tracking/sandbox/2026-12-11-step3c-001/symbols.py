"""Find symbols introduced by withdrawn or replaced targets that active targets still reference."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import validate_plan_amendment as v  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
PLAN = ROOT / ".copilot-tracking/plans/2026-11-12/meitem-golden-rec-stats-remediation-plan.instructions.md"
WITHDRAWN = {f"CHANGE-AA-{n}" for n in ("007", "009", "010", "012", "013", "014", "016", "019")}
SYMS = sys.argv[1:] or ["GoldenRecordDatabaseHealthIndicator", "goldenRecordDatabase", "MongoReadiness", "RegionIdentity",
                        "RecordWindow", "WorkExecutors", "workExecutors", "owningRegion", "OwningRegion", "RecordOwnership",
                        "origin-topics", "OriginTopic", "originTopics", "goldenrecord.health.mongo", "AuditOutbox", "auditReconcil",
                        "HealthClaimsOutcome", "ResponseCache", "CacheEviction", "goldenrecord.region", "TopicBinding", "PartitionOffset"]
text = PLAN.read_text(encoding="utf-8")
changes = v.load_changes(text)
for cid, c in changes.items():
    if cid in WITHDRAWN:
        continue
    for t in c["proposed_implementations"]:
        code = t["proposed_implementation"].get("illustrative_code") or ""
        narr = t["proposed_implementation"].get("narrative_explanation") or ""
        hits = sorted({s for s in SYMS if s in code or s in narr})
        if hits:
            print(cid, t["target_id"], t["target_kind"], t["target"].get("repository_path"), hits)
    other = {k: c[k] for k in ("proposed_behavior", "acceptance_criteria", "risks", "compatibility_considerations",
                               "release_gates", "open_questions", "operating_scenario_impact", "what_this_solves",
                               "rollback_considerations", "validation_commands") if k in c}
    hits = sorted({s for s in SYMS if s in str(other)})
    if hits:
        print(cid, "change-level", hits)
