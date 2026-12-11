"""Finalize Step 3C: superseded copies, amended plan, review, log entry and regenerated handoff."""
import hashlib
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_plan  # noqa: E402
import consts as K  # noqa: E402
import handoff_log as HL  # noqa: E402
import review_amend  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
VAL = build_plan.VAL

plan_text, changes, original, ctx, recs, errors = build_plan.build()
assert not errors, errors
review_text = review_amend.build_review()
plan_bytes = plan_text.encode("utf-8")

# Pre-validate against working copies before touching any authoritative artifact.
(HERE / "work-review.md").write_text(review_text, encoding="utf-8", newline="\n")
tmp_handoff = HERE / "work-handoff.yml"
tmp_handoff.write_text(HL.handoff(plan_text, plan_bytes, changes, original, ctx, recs, "pending"), encoding="utf-8", newline="\n")
errs = VAL.validate(plan_text, tmp_handoff, HERE / "work-review.md")
assert not errs, errs

sup = ROOT / K.SUPERSEDED_DIR
sup.mkdir(parents=True, exist_ok=True)
if not (ROOT / K.SUPERSEDED_PLAN).exists():
    shutil.copy2(ROOT / K.PLAN_PATH, ROOT / K.SUPERSEDED_PLAN)
if not (ROOT / K.SUPERSEDED_HANDOFF).exists():
    shutil.copy2(ROOT / K.PLAN_HANDOFF, ROOT / K.SUPERSEDED_HANDOFF)

(ROOT / K.PLAN_PATH).write_bytes(plan_bytes)
(ROOT / K.REVIEW_PATH).write_text(review_text, encoding="utf-8", newline="\n")
log_path = ROOT / K.PLAN_LOG
log = log_path.read_text(encoding="utf-8")
if f"## Plan v1.1 Human SME Amendment ({K.AMENDMENT_DATE})" not in log:
    log = log.rstrip("\n") + "\n" + HL.log_entry(changes, original, ctx, recs, "PASSED")
    log_path.write_text(log, encoding="utf-8", newline="\n")
log_sha = hashlib.sha256(log_path.read_bytes()).hexdigest()
(ROOT / K.PLAN_HANDOFF).write_text(HL.handoff(plan_text, plan_bytes, changes, original, ctx, recs, log_sha), encoding="utf-8", newline="\n")
print("final plan sha", hashlib.sha256(plan_bytes).hexdigest(), "bytes", len(plan_bytes))
