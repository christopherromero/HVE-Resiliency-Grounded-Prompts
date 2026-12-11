"""Render Sections 2 (change table), 5, 6 and 7 rows from change specifications."""


def j(v, sep=", "):
    return sep.join(v) if v else "none"


def prio_text(c):
    pr = c["priority"]
    if pr.get("value") is None:
        return f"withdrawn ({pr.get('original_priority')}, {pr['rule_id']})"
    if pr.get("override_applied"):
        return f"{pr['value']} (Human SME override; calculated {pr['calculated_priority']} {pr['rule_id']})"
    return f"{pr['value']} ({pr['rule_id']})"


def exec_row(c):
    allowed = sum(1 for t in c["proposed_implementations"] if t["change_boundary"]["implementation_allowed"])
    return (f"| {c['change_id']} | {c['primary_finding_id']} | {c['finding_classification']['type']} | {prio_text(c)} | {c['implementation_wave']} | "
            f"{allowed}/{len(c['proposed_implementations'])} | {c['objective']} |")


def target_rows(c, withdrawn=False):
    rows = []
    for t in c["proposed_implementations"]:
        pi = t["proposed_implementation"]
        allowed = "yes" if t["change_boundary"]["implementation_allowed"] else "no"
        cb = t["change_boundary"]
        if withdrawn or cb.get("withdrawn_by_amendment"):
            allowed = "no (withdrawn)"
        elif cb.get("superseded_by_amendment"):
            allowed = "no (superseded)"
        rows.append(f"| {t['target_id']} | {c['change_id']} | {t['target_kind']} | {pi['illustrative_code_status']} | {pi['source_language']} | "
                    f"`{t['target']['repository_path']}` | {allowed} |")
    return rows


def test_rows(c, withdrawn=False):
    rows = []
    tmap = {t["target_id"]: t for t in c["proposed_implementations"]}
    for e in c.get("proposed_tests") or []:
        t = tmap[e["test_target_id"]]
        cb = t["change_boundary"]
        allowed = "yes" if cb["implementation_allowed"] else "no"
        if withdrawn or cb.get("withdrawn_by_amendment"):
            allowed = "no (withdrawn)"
        elif cb.get("superseded_by_amendment"):
            allowed = "no (superseded)"
        prio = e["priority_inherited"] if e.get("priority_inherited") else "withdrawn"
        rows.append(f"| {e['test_target_id']} | {c['change_id']} | {prio} | {j(e.get('validates_target_ids'))} | `{e['test_location']}` | {allowed} |")
    return rows


def backlog_row(c):
    owners = j(c["approval_summary"].get("required_approvers"), "; ")
    prio = c["priority"]["value"] or "withdrawn"
    return (f"| {c['objective']} | {c['change_id']} | {prio} | {c['implementation_wave']} | {c['complexity']} | "
            f"{j(c.get('depends_on_change_ids'))} | {j(c.get('co_release_partner_change_ids'))} | {owners} |")
