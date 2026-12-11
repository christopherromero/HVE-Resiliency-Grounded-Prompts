"""Count mentions of withdrawn change and target IDs inside each active change section and the other plan sections."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PLAN = ROOT / ".copilot-tracking/plans/2026-11-12/meitem-golden-rec-stats-remediation-plan.instructions.md"
W = ("007", "009", "010", "012", "013", "014", "016", "019")
pat = re.compile(r"(CHANGE-AA-(?:%s)|TGT-(?:%s)-\d\d|F-(?:%s)\b)" % ("|".join(W), "|".join(W), "|".join(W)))
text = PLAN.read_text(encoding="utf-8")
heads = [(m.start(), m.group(0).strip()) for m in re.finditer(r"(?m)^#{2,3} .*$", text)]
heads.append((len(text), "END"))
for (s, h), (e, _) in zip(heads, heads[1:]):
    sec = text[s:e]
    if any(f"CHANGE-AA-{w}:" in h for w in W):
        continue
    hits = pat.findall(sec)
    if hits:
        lines = [ln for ln in sec.splitlines() if pat.search(ln)]
        print(f"{h[:70]} | hits={len(hits)} lines={len(lines)}")
