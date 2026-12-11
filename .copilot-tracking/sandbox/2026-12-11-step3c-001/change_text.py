"""Show change-spec string values (outside illustrative code) that mention withdrawn IDs, symbols or the superseded readiness design."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from report_units import plan_changes  # noqa: E402

W = ("007", "009", "010", "012", "013", "014", "016", "019")
pat = re.compile(r"(CHANGE-AA-(?:%s)|TGT-(?:%s)-\d\d|\bF-(?:%s)\b|owningRegion|owning region|origin topic|RegionIdentity|WorkExecutors|"
                 r"RecordWindow|goldenRecordDatabase|goldenrecord\.health\.mongo|dedicated readiness|readiness client|MongoReadiness|"
                 r"GoldenRecordDatabaseHealthIndicator|region identity|record ownership|cache lifetime|replay-safe|named pool|shared pool)" % ("|".join(W),) * 1
                 % () if False else
                 r"(CHANGE-AA-(?:%s)|TGT-(?:%s)-\d\d|\bF-(?:%s)\b|owningRegion|owning region|origin topic|RegionIdentity|WorkExecutors|"
                 r"RecordWindow|goldenRecordDatabase|goldenrecord\.health\.mongo|dedicated readiness|readiness client|MongoReadiness|"
                 r"GoldenRecordDatabaseHealthIndicator|record ownership|cache lifetime|replay-safe)" % ("|".join(W), "|".join(W), "|".join(W)), re.I)
SKIP = {"illustrative_code", "evidence", "original_source_excerpt"}


def walk(node, path, out):
    if isinstance(node, dict):
        for k, val in node.items():
            if k in SKIP:
                continue
            walk(val, path + [str(k)], out)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            walk(item, path + [str(i)], out)
    elif isinstance(node, str) and pat.search(node):
        out.append((".".join(path), node))


changes = plan_changes()
for cid in sys.argv[1:]:
    out = []
    walk(changes[cid], [], out)
    print("#" * 30, cid)
    for p, s in out:
        print(f"- {p}: {s}")
