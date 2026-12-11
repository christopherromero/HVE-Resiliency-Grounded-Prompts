"""Check that every plan YAML block round-trips through ydump without value changes."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ydump  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
PLAN = ROOT / ".copilot-tracking/plans/2026-11-12/meitem-golden-rec-stats-remediation-plan.instructions.md"
text = PLAN.read_text(encoding="utf-8")
bad = 0
n = 0
for m in re.finditer("```yaml\n(.*?)\n```", text, re.S):
    n += 1
    data = ydump.load(m.group(1))
    out = ydump.dump(data)
    if ydump.load(out) != data:
        bad += 1
        print("MISMATCH at line", text.count("\n", 0, m.start()) + 1)
print("blocks", n, "mismatches", bad)
