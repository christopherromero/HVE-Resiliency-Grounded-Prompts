"""Apply the Human SME amendments to the Section 4 change specifications."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import consts as K  # noqa: E402
import content as C  # noqa: E402

HERE = Path(__file__).parent
FINAL_UNITS = json.loads((HERE / "changed_units.json").read_text(encoding="utf-8"))


def label(code, lang):
    prefix = "# " if lang in ("yaml", "groovy_yaml") else "// "
    if lang == "groovy":
        prefix = "// "
    return prefix + "Illustrative proposal only.\n" + code


def edit(code, edits, tid):
    for old, new, count in edits:
        found = code.count(old)
        if found != count:
            raise SystemExit(f"{tid}: expected {count} match(es), found {found} for {old[:80]!r}")
        code = code.replace(old, new)
    return code


def ordered_insert(d, after_key, key, value):
    out = {}
    for k, v in d.items():
        out[k] = v
        if k == after_key:
            out[key] = value
    if key not in out:
        out[key] = value
    d.clear()
    d.update(out)


def target(change, tid):
    for t in change["proposed_implementations"]:
        if t["target_id"] == tid:
            return t
    raise KeyError(tid)


def test_entry(change, tid):
    for t in change.get("proposed_tests") or []:
        if t["test_target_id"] == tid:
            return t
    return None


def final_unit(cid, tid):
    for u in FINAL_UNITS[cid]["changed_units"]:
        if u.get("target_id") == tid:
            return u["final"]
    raise KeyError(tid)


# ---------------------------------------------------------------- withdrawal (Case 4)
def withdraw_change(c):
    cid = c["change_id"]
    fid, odisp = K.WITHDRAWN[cid]
    pr = c["priority"]
    orig_prio = pr["value"]
    orig_allowed = [t["target_id"] for t in c["proposed_implementations"] if t["change_boundary"]["implementation_allowed"]]
    new_pr = {}
    for k, v in pr.items():
        new_pr[k] = v
        if k == "value":
            new_pr["value"] = None
            new_pr["original_priority"] = orig_prio
            new_pr["disposition_amendment_id"] = K.A_DISP
    c["priority"] = new_pr
    disp = {
        "amendment_id": K.A_DISP,
        "disposition": "rejected",
        "finding_ids": [fid],
        "source": "Human SME final assessment report",
        "final_report": K.FINAL_REPORT,
        "original_report_display_id": odisp,
        "final_report_display_id": None,
        "final_report_evidence": f"The finding ({odisp} in the generated report) is absent from every section, table and the finding matrix of the final report, and the final report states no deferral or accepted risk.",
        "original_priority": orig_prio,
        "original_implementation_wave": c["implementation_wave"],
        "original_implementation_status": c["implementation_status"],
        "original_implementation_allowed": c["implementation_allowed"],
        "original_implementation_allowed_target_ids": orig_allowed,
        "rationale": f"Human SME rationale supplied with the final report: '{K.SME_RATIONALE}'. The final report records no further reason for removing the finding.",
        "approved_by": K.APPROVER,
        "approved_at": K.APPROVED_AT,
        "effect": "No target of this change may be implemented. Targets, tests and evidence stay as history; the change is removed from every implementation index, wave and selector.",
    }
    c["implementation_status"] = "withdrawn_by_human_sme"
    ordered_insert(c, "implementation_status", "sme_disposition", disp)
    c["implementation_allowed"] = False
    scope = c["implementation_allowed_scope"]
    scope["basis"] = "withdrawn_by_human_sme"
    scope["allowed_target_count"] = 0
    for t in c["proposed_implementations"]:
        cb = t["change_boundary"]
        cb["implementation_allowed"] = False
        ordered_insert(cb, "implementation_allowed", "withdrawn_by_amendment", K.A_DISP)
        t["blocked_by"] = [f"withdrawn_by_human_sme:{K.A_DISP}"] + list(t.get("blocked_by") or [])
    for test in c.get("proposed_tests") or []:
        test["original_priority_inherited"] = test.get("priority_inherited")
        test["priority_inherited"] = None
    aps = c["approval_summary"]
    aps["blocked_target_ids"] = [t["target_id"] for t in c["proposed_implementations"]]
    aps["implementation_allowed_target_ids"] = []
    return c


# ---------------------------------------------------------------- priority override (Case 1)
def override_priority(c):
    cid = c["change_id"]
    fid, odisp, fdisp, op, np = K.REPRIORITIZED[cid]
    pr = c["priority"]
    assert pr["value"] == op and pr["calculated_priority"] == op, cid
    out = {}
    for k, v in pr.items():
        if k in ("override_applied", "override_priority", "override_reason", "override_approved_by", "override_approved_at"):
            continue
        out[k] = v
        if k == "rule_id":
            out["original_calculated_priority"] = op
            out["original_rule_id"] = v
    out["value"] = np
    out["calculated_priority"] = op
    out["override_applied"] = True
    out["override_type"] = "human_sme"
    out["override_priority"] = np
    out["override_reason"] = (f"The Human SME final assessment report places this finding in the {np} section ({odisp} became {fdisp}) and changes its "
                              f"priority line to {np}; the rationale supplied with the final report is '{K.SME_RATIONALE}', and the report records no further reason.")
    out["override_decision_id"] = K.A_PRI
    out["override_approved_by"] = K.APPROVER
    out["override_approved_at"] = K.APPROVED_AT
    c["priority"] = out
    for t in c.get("proposed_tests") or []:
        t["priority_inherited"] = np
    return c


# ---------------------------------------------------------------- dependency cleanup (Case 4 step 4)
def cleanup_dependencies(c, withdrawn_targets, notes):
    cid = c["change_id"]
    removed = {"depends_on_change_ids": [], "co_release_partner_change_ids": [], "targets": []}
    for key in ("depends_on_change_ids", "co_release_partner_change_ids"):
        old = list(c.get(key) or [])
        keep = [x for x in old if x not in K.WITHDRAWN]
        removed[key] = [x for x in old if x in K.WITHDRAWN]
        c[key] = keep
    for t in c["proposed_implementations"]:
        rec = {"target_id": t["target_id"]}
        deps = list(t.get("depends_on_target_ids") or [])
        gone = [d for d in deps if d in withdrawn_targets]
        if gone:
            t["depends_on_target_ids"] = [d for d in deps if d not in withdrawn_targets]
            rec["depends_on_target_ids"] = gone
        rc = t.get("release_condition") or {}
        for key in ("partner_target_ids", "consumer_target_ids"):
            if rc.get(key):
                g = [d for d in rc[key] if d in withdrawn_targets]
                if g:
                    rc[key] = [d for d in rc[key] if d not in withdrawn_targets]
                    rec[f"release_condition.{key}"] = g
        if "partner_target_ids" in rc and not rc["partner_target_ids"]:
            t["release_condition"] = {"type": "independent"}
            rec["release_condition_type"] = "co_release_all -> independent (no partner left)"
        cg = t.get("cross_group_requires")
        if cg:
            g = [r for r in cg if r["change_id"] in K.WITHDRAWN]
            if g:
                rec["cross_group_requires"] = [r["change_id"] for r in g]
                keep = [r for r in cg if r["change_id"] not in K.WITHDRAWN]
                if keep:
                    t["cross_group_requires"] = keep
                else:
                    del t["cross_group_requires"]
        bb = list(t.get("blocked_by") or [])
        gb = [b for b in bb if any(w in b for w in withdrawn_targets)]
        if gb:
            t["blocked_by"] = [b for b in bb if b not in gb]
            rec["blocked_by"] = gb
        vt = t.get("validates_target_ids")
        if vt and any(v in withdrawn_targets for v in vt):
            rec["validates_target_ids"] = [v for v in vt if v in withdrawn_targets]
            t["validates_target_ids"] = [v for v in vt if v not in withdrawn_targets]
        if len(rec) > 1:
            removed["targets"].append(rec)
    for test in c.get("proposed_tests") or []:
        vt = test.get("validates_target_ids") or []
        if any(v in withdrawn_targets for v in vt):
            test["validates_target_ids"] = [v for v in vt if v not in withdrawn_targets]
    if removed["depends_on_change_ids"] or removed["co_release_partner_change_ids"] or removed["targets"] or notes:
        block = {"amendment_id": K.A_DISP,
                 "reason": "Relations to changes or targets withdrawn by the Human SME no longer apply; the removed references are kept here as history.",
                 "removed_depends_on_change_ids": removed["depends_on_change_ids"],
                 "removed_co_release_partner_change_ids": removed["co_release_partner_change_ids"],
                 "removed_target_relations": removed["targets"]}
        if notes:
            block["rewritten_planner_text"] = notes
        c["sme_dependency_cleanup"] = block
    return c


def set_item(lst, index, old_fragment, new, notes, field):
    assert old_fragment in lst[index], (field, index, lst[index][:120])
    notes.append({"field": f"{field}[{index}]", "superseded_text": lst[index], "replacement": new})
    if new is None:
        lst.pop(index)
    else:
        lst[index] = new


def set_field(c, key, old_fragment, new, notes):
    assert old_fragment in c[key], (key, c[key][:120])
    notes.append({"field": key, "superseded_text": c[key], "replacement": new})
    c[key] = new


def set_code(t, code, narrative=None, edits_note=None):
    pi = t["proposed_implementation"]
    pi["illustrative_code"] = code
    if narrative is not None:
        pi["narrative_explanation"] = narrative


def withdraw_target(c, tid, amendment, reason):
    t = target(c, tid)
    cb = t["change_boundary"]
    hist = {"amendment_id": amendment, "status": "withdrawn_from_implementation_scope", "reason": reason,
            "original_implementation_allowed": cb["implementation_allowed"],
            "original_depends_on_target_ids": list(t.get("depends_on_target_ids") or []),
            "original_cross_group_requires": [r["change_id"] for r in t.get("cross_group_requires") or []]}
    cb["implementation_allowed"] = False
    ordered_insert(cb, "implementation_allowed", "withdrawn_by_amendment", amendment)
    t["depends_on_target_ids"] = [d for d in (t.get("depends_on_target_ids") or []) if not any(d.startswith(f"TGT-{w[-3:]}-") for w in K.WITHDRAWN)]
    t.pop("cross_group_requires", None)
    t["blocked_by"] = [f"withdrawn_by_human_sme:{amendment}"]
    t["sme_amendment"] = hist
    entry = test_entry(c, tid)
    if entry:
        entry["description"] = f"Withdrawn from implementation scope by Human SME amendment {amendment}. " + entry["description"]


def supersede_target(c, tid, reason):
    t = target(c, tid)
    cb = t["change_boundary"]
    hist = {"amendment_id": K.A_CONT, "status": "superseded_by_human_sme_design", "reason": reason,
            "original_implementation_allowed": cb["implementation_allowed"],
            "original_depends_on_target_ids": list(t.get("depends_on_target_ids") or []),
            "original_release_condition": copy.deepcopy(t.get("release_condition"))}
    cb["implementation_allowed"] = False
    ordered_insert(cb, "implementation_allowed", "superseded_by_amendment", K.A_CONT)
    t["depends_on_target_ids"] = []
    t["release_condition"] = {"type": "independent"}
    t["blocked_by"] = [f"superseded_by_human_sme:{K.A_CONT}"]
    t["sme_amendment"] = hist
    entry = test_entry(c, tid)
    if entry:
        entry["description"] = f"Superseded by Human SME amendment {K.A_CONT}; not implemented. " + entry["description"]


def recompute_scope(c):
    targets = c["proposed_implementations"]
    allowed = [t["target_id"] for t in targets if t["change_boundary"]["implementation_allowed"]]
    if c.get("sme_disposition"):
        return
    c["implementation_allowed"] = bool(allowed)
    c["implementation_allowed_scope"]["allowed_target_count"] = len(allowed)
    c["implementation_allowed_scope"]["total_target_count"] = len(targets)
    aps = c["approval_summary"]
    aps["approval_required_target_ids"] = [t["target_id"] for t in targets if t["change_boundary"]["approval_required"]]
    aps["approved_by_design_contract_target_ids"] = [t["target_id"] for t in targets if t["change_boundary"]["approval"]["status"] == "approved"
                                                     and str(t["change_boundary"]["approval"].get("decision_id", "")).startswith("ADR-")]
    sme = [t["target_id"] for t in targets if t["change_boundary"]["approval"]["status"] == "approved"
           and str(t["change_boundary"]["approval"].get("decision_id", "")).startswith("AMEND-")]
    if sme:
        aps["approved_by_human_sme_target_ids"] = sme
    aps["approval_pending_target_ids"] = [t["target_id"] for t in targets if t["change_boundary"]["approval_required"]
                                          and t["change_boundary"]["approval"]["status"] not in ("approved", "not_required")]
    aps["design_contract_decisions"] = sorted({t["change_boundary"]["approval"]["decision_id"] for t in targets
                                               if t["change_boundary"]["approval"]["status"] == "approved"
                                               and str(t["change_boundary"]["approval"].get("decision_id", "")).startswith("ADR-")})
    aps["targeted_discovery_target_ids"] = [t["target_id"] for t in targets if t["proposed_implementation"]["illustrative_code_status"] == "targeted_discovery_required"]
    aps["implementation_allowed_target_ids"] = allowed
    aps["blocked_target_ids"] = [t["target_id"] for t in targets if not t["change_boundary"]["implementation_allowed"]]


def recompute_required_by(changes):
    active = {cid for cid, c in changes.items() if not c.get("sme_disposition")}
    inv = {cid: [] for cid in changes}
    for cid in sorted(active):
        for d in changes[cid].get("depends_on_change_ids") or []:
            inv[d].append(cid)
    for cid in active:
        changes[cid]["required_by_change_ids"] = sorted(inv[cid])
