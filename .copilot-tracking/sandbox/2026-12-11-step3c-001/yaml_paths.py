"""List YAML key paths outside Section 4 that reference withdrawn IDs or priorities of re-prioritized changes."""
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import validate_plan_amendment as v  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
PLAN = ROOT / ".copilot-tracking/plans/2026-11-12/meitem-golden-rec-stats-remediation-plan.instructions.md"
W = ("007", "009", "010", "012", "013", "014", "016", "019")
pat = re.compile(r"(CHANGE-AA-(?:%s)|TGT-(?:%s)-\d\d|\bF-(?:%s)\b)" % ("|".join(W), "|".join(W), "|".join(W)))
text = PLAN.read_text(encoding="utf-8")
s4 = text.index("\n## 4. Detailed Change Specifications")
s5 = text.index("\n## 5. Illustrative Code Proposals")
counter = Counter()


def walk(node, path):
    if isinstance(node, dict):
        for k, val in node.items():
            walk(val, path + (str(k),))
    elif isinstance(node, list):
        for item in node:
            walk(item, path + ("[]",))
    elif isinstance(node, str) and pat.search(node):
        counter[".".join(path)] += 1


for m in re.finditer(v.FENCE + r"yaml\n(.*?)\n" + v.FENCE, text, re.S):
    if s4 < m.start() < s5:
        continue
    try:
        data = v.load(m.group(1))
    except Exception as exc:  # noqa: BLE001
        print("PARSE", exc)
        continue
    line = text.count("\n", 0, m.start()) + 1
    before = sum(counter.values())
    walk(data, (f"L{line}",))
for k, c in sorted(counter.items()):
    print(c, k)
