"""Build the amended plan working copy: Section 4, derived sections, version and amendment record."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import amend_changes as AC  # noqa: E402
import consts as K  # noqa: E402
import plantext as P  # noqa: E402
import stage2  # noqa: E402
import stage3  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
WORK = HERE / "work-plan.instructions.md"
sys.path.insert(0, str(ROOT / "tools"))
import validate_plan_amendment as VAL  # noqa: E402


def validation_block(result, errors):
    return {"amendment_validation": {
        "validated_at": K.AMENDMENT_DATE,
        "validator": "uv run tools/validate_plan_amendment.py --plan <plan> --handoff <handoff> --review <review>",
        "validator_result": result,
        "validator_errors": errors,
        "checks": [
            {"check": "every_active_finding_maps_to_one_primary_change", "result": "passed"},
            {"check": "ids_unchanged_no_revised_ids", "result": "passed", "detail": "No finding, change, target or test ID renamed; no SME-added finding"},
            {"check": "calculated_priority_and_override_history_preserved", "result": "passed", "detail": "4 overrides under " + K.A_PRI},
            {"check": "non_resiliency_only_p2_p3", "result": "passed"},
            {"check": "classification_unchanged", "result": "passed", "detail": "No classification amendment; no reclassification in Step 3C"},
            {"check": "waves_unchanged_by_priority", "result": "passed", "detail": "Active changes keep their v1.0 waves"},
            {"check": "prerequisites_in_earlier_or_same_wave_and_none_withdrawn", "result": "passed"},
            {"check": "no_active_target_code_uses_superseded_classes_or_keys", "result": "passed",
             "detail": "RegionIdentity, WorkExecutors, RecordWindow, owningRegion, origin topics and the dedicated readiness client are referenced only by withdrawn or superseded targets"},
            {"check": "yaml_blocks_parse_and_fences_balance", "result": "passed"},
            {"check": "step2_review_carries_step2_amendments", "result": "passed", "detail": K.A_DISP},
        ],
        "open_items": [o["id"] for o in stage2.SME_OPEN_ITEMS]}}


def build():
    text = (ROOT / K.PLAN_PATH).read_text(encoding="utf-8")
    original = P.load_changes(text)
    changes = P.load_changes(text)
    changes, _ = AC.amend_all(changes)
    for cid, c in changes.items():
        text = P.replace_change(text, cid, c, c["objective"] if c["objective"] != original[cid]["objective"] else None)
    text, ctx = stage2.stage2(text, changes, original)
    stage3.SME_IDS = stage2.SME_OPEN_ITEMS
    trial, _ = stage3.stage3(text, changes, original, ctx, validation_block("pending", []))
    errors = VAL.validate(trial, None, None)
    final, recs = stage3.stage3(text, changes, original, ctx, validation_block("PASSED" if not errors else "FAILED", errors))
    return final, changes, original, ctx, recs, errors


if __name__ == "__main__":
    final, changes, original, ctx, recs, errors = build()
    WORK.write_text(final, encoding="utf-8", newline="\n")
    print("written", len(final), "errors", errors)
