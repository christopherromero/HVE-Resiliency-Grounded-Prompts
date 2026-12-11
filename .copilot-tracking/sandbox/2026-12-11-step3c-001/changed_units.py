"""Compare original and final report fix units per finding and emit the changed final units."""
import json
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from report_units import FINAL, ORIG, REP, fix_units, plan_changes, sections, strip_label  # noqa: E402

asm = yaml.safe_load((REP / "11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment.assembly.yml").read_text(encoding="utf-8"))
amap = {row["display_id"]: row["change_ids"][0] for row in asm["report_assembly_manifest"]["display_id_map"]}
orig = sections(ORIG)
final = sections(FINAL)
changes = plan_changes()
result = {}
for title, (fdisp, fbody) in final.items():
    odisp, obody = orig[title]
    cid = amap[odisp]
    ou, of = fix_units(obody)
    fu, ff = fix_units(fbody)
    shown = [t for t in changes[cid]["proposed_implementations"] if t["target_kind"] != "test"]
    entry = {"orig_display": odisp, "final_display": fdisp, "field_changes": {k: {"orig": of.get(k), "final": ff.get(k)}
                                                                              for k in set(of) | set(ff) if of.get(k) != ff.get(k)},
             "unit_count": [len(ou), len(fu)], "changed_units": []}
    if len(ou) == len(fu):
        for t, a, b in zip(shown, ou, fu):
            if a != b:
                entry["changed_units"].append({"target_id": t["target_id"], "orig": a, "final": b})
    else:
        entry["changed_units"].append({"target_id": "COUNT-DIFF", "final_units": fu})
    if entry["field_changes"] or entry["changed_units"]:
        result[cid] = entry
json.dump(result, open(Path(__file__).parent / "changed_units.json", "w", encoding="utf-8"), indent=1)
for cid, e in result.items():
    print(cid, e["orig_display"], "->", e["final_display"], "fields:", sorted(e["field_changes"]),
          "units:", [(u["target_id"], [k for k in ("heading", "lang", "code", "narrative") if u.get("orig", {}).get(k) != u.get("final", {}).get(k)]) for u in e["changed_units"] if u["target_id"] != "COUNT-DIFF"],
          "COUNT-DIFF" if any(u["target_id"] == "COUNT-DIFF" for u in e["changed_units"]) else "")
