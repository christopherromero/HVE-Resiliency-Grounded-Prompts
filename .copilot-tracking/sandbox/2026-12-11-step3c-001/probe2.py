"""Probe: apply the generic fix to the coverage and register blocks and list leftover references."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import plantext as P  # noqa: E402
import stage2_lib as S  # noqa: E402

HERE = Path(__file__).parent
text = (HERE / "work-plan.instructions.md").read_text(encoding="utf-8")
orig_text = (S.ROOT / S.K.PLAN_PATH).read_text(encoding="utf-8")
ctx = S.Ctx(P.load_changes(text), P.load_changes(orig_text))
for key in ("health_probe_plan_coverage", "atlas_kafka_joint_coverage", "validation_strategy", "risks_assumptions_open_questions", "architecture_conflict_handling", "planning_interpretations"):
    data = S.fix(ctx, P.get_yaml_block(text, key))
    for path, s in S.leftovers(data, key):
        print(path, "|", s[:400].replace("\n", " "))
