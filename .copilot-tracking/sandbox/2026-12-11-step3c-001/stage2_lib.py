"""Stage 2: update every derived section outside Section 4 from the amended change specifications."""
import copy
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import consts as K  # noqa: E402
import plantext as P  # noqa: E402
import rows as R  # noqa: E402
import tables as T  # noqa: E402
import waves as WV  # noqa: E402
import ydump  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
import validate_plan_amendment as VAL  # noqa: E402


class Ctx:
    def __init__(self, changes, original):
        self.changes = changes
        self.original = original
        self.active = {cid: c for cid, c in changes.items() if not c.get("sme_disposition")}
        self.tinfo = {t["target_id"]: (cid, t) for cid, c in changes.items() for t in c["proposed_implementations"]}
        self.removed = {t["target_id"] for cid in K.WITHDRAWN for t in changes[cid]["proposed_implementations"]}
        self.removed |= set(K.TARGET_WITHDRAWALS) | set(K.TARGET_SUPERSESSIONS)
        self.allowed = {tid for tid, (cid, t) in self.tinfo.items() if cid in self.active and t["change_boundary"]["implementation_allowed"]}
        self.prio = {cid: c["priority"]["value"] for cid, c in self.active.items()}
        removed_tests = set()
        for tid in self.removed:
            cid, t = self.tinfo[tid]
            if t["target_kind"] == "test":
                removed_tests.add(Path(t["target"]["repository_path"]).stem)
        kept_tests = {Path(t["target"]["repository_path"]).stem for tid, (cid, t) in self.tinfo.items()
                      if tid not in self.removed and t["target_kind"] == "test"}
        self.removed_test_names = removed_tests - kept_tests
        self.index = VAL.derive_index(changes)


CMD_REPLACE = {
    "cd source && ./gradlew test --tests '*GoldenRecordDatabaseHealthIndicatorTest' --tests '*ProbeGroupsConfigurationTest'":
        "cd source && ./gradlew test --tests '*ProbeGroupsConfigurationTest'",
}


def cmd_ok(ctx, cmd):
    if any(cid in cmd for cid in K.WITHDRAWN):
        return False
    return not any(f"*{n}'" in cmd for n in ctx.removed_test_names)


def fix(ctx, node, parent_key=None):
    """Generic filter for coverage and register YAML: drop withdrawn and superseded IDs and re-derive allowed lists."""
    if isinstance(node, list):
        if all(isinstance(x, str) for x in node):
            if parent_key and "command" in parent_key:
                out = []
                for x in node:
                    x = CMD_REPLACE.get(x, x)
                    if cmd_ok(ctx, x) and x not in out:
                        out.append(x)
                return out
            return [x for x in node if x not in ctx.removed and x not in K.WITHDRAWN]
        out = []
        for x in node:
            if isinstance(x, dict) and x.get("target_id") in ctx.removed and "change_id" not in x:
                continue
            out.append(fix(ctx, x, parent_key))
        return out
    if not isinstance(node, dict):
        return node
    d = {}
    for k, v in node.items():
        d[k] = fix(ctx, v, parent_key if parent_key and "command" in parent_key else k)
    if isinstance(d.get("change_ids"), list) and isinstance(d.get("priorities"), list) and len(node["change_ids"]) == len(node["priorities"]):
        pairs = [(c, ctx.prio[c]) for c in node["change_ids"] if c in ctx.active]
        d["change_ids"] = [c for c, _ in pairs]
        d["priorities"] = [p for _, p in pairs]
    if "target_ids" in d and isinstance(d["target_ids"], list):
        if "implementation_allowed_target_ids" in d:
            d["implementation_allowed_target_ids"] = [t for t in d["target_ids"] if t in ctx.allowed]
        if "blocked_target_ids" in d:
            d["blocked_target_ids"] = [t for t in d["target_ids"] if t not in ctx.allowed]
        if "plan_disposition_text" in d and str(node.get("plan_disposition_text", "")).startswith("targets:"):
            d["plan_disposition_text"] = "targets: " + ", ".join(d["target_ids"]) if d["target_ids"] else \
                f"withdrawn: the Human SME withdrew the owning change ({K.A_DISP}); no target remains"
            if not d["target_ids"]:
                d["plan_disposition"] = "withdrawn_by_human_sme"
    if "health_target_ids" in d and "implementation_allowed_health_target_ids" in d:
        d["implementation_allowed_health_target_ids"] = [t for t in d["health_target_ids"] if t in ctx.allowed]
    if "plan_handling" in d and str(node["plan_handling"]).startswith("planned:"):
        gone = [c for c in node.get("change_ids") or [] if c in K.WITHDRAWN]
        d["plan_handling"] = ("planned: " + ", ".join(d["change_ids"]) if d.get("change_ids") else "no planned change") + \
            (f"; withdrawn by the Human SME ({K.A_DISP}): " + ", ".join(gone) if gone else "")
    cid = d.get("change_id")
    if isinstance(cid, str) and cid.startswith("CHANGE-"):
        if cid in K.WITHDRAWN:
            d["amendment_status"] = "withdrawn_by_human_sme"
            d["amendment_id"] = K.A_DISP
            if "priority" in d:
                d["original_priority"] = d["priority"]
                d["priority"] = None
        elif cid in K.REPRIORITIZED and "priority" in d:
            d["priority"] = ctx.prio[cid]
            d["calculated_priority"] = K.REPRIORITIZED[cid][3]
            d["priority_override_amendment_id"] = K.A_PRI
        if cid in ctx.active and "implementation_allowed_targets" in d:
            c = ctx.active[cid]
            d["implementation_allowed_targets"] = f"{sum(1 for t in c['proposed_implementations'] if t['change_boundary']['implementation_allowed'])}/{len(c['proposed_implementations'])}"
    tid = d.get("target_id")
    if isinstance(tid, str) and tid in ctx.tinfo and "change_id" not in d and tid not in ctx.removed:
        _, t = ctx.tinfo[tid]
        if "implementation_allowed" in d:
            d["implementation_allowed"] = t["change_boundary"]["implementation_allowed"]
        if "approval_status" in d:
            d["approval_status"] = t["change_boundary"]["approval"]["status"]
        if "symbol" in d:
            d["symbol"] = t["target"]["symbol"]
    return d


def leftovers(data, label):
    pat = re.compile(r"(CHANGE-AA-(?:%s)|TGT-(?:%s)-\d\d|TGT-001-0[12346]\b|TGT-020-(?:09|10|11)\b|goldenRecordDatabase|origin topic|owningRegion|RegionalKafkaClustersTest|ConsumerReplayRestartTest|GlobalClusterZoneFailoverTest)"
                     % ("|".join(c[-3:] for c in K.WITHDRAWN), "|".join(c[-3:] for c in K.WITHDRAWN)))
    out = []

    def walk(n, path):
        if isinstance(n, dict):
            if n.get("amendment_status") == "withdrawn_by_human_sme":
                return
            for k, v in n.items():
                walk(v, path + [str(k)])
        elif isinstance(n, list):
            for i, x in enumerate(n):
                walk(x, path + [str(i)])
        elif isinstance(n, str) and pat.search(n):
            out.append((".".join(path), n))
    walk(data, [label])
    return out
