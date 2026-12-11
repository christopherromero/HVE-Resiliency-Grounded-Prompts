"""Render the Section 2 markdown tables from their YAML coverage blocks."""


def j(v):
    return ", ".join(v) if v else "none"


def health_aspect_rows(h):
    rows = []
    for a in h["health_aspect_summary"]:
        rows.append(f"| {a['health_aspect']} | {a['controls_text']} | {j(a.get('finding_ids'))} | {j(a.get('change_ids'))} | "
                     f"{j(a.get('health_target_ids'))} | {j(a.get('implementation_allowed_health_target_ids'))} | {a['plan_handling']} |")
    return rows


def health_control_rows(h):
    rows = []
    for c in h["controls"]:
        rows.append(f"| {c['catalog_id']} | {c['control_id']} | {c['health_aspect']} | {c['step2_status']} | {j(c.get('finding_ids'))} | "
                     f"{j(c.get('change_ids'))} | {c['plan_disposition_text']} | {', '.join(c.get('validated_by_test_target_ids') or []) or 'n/a'} |")
    for c in h["aspect_only_controls"]:
        rows.append(f"| not_in_catalog | {c['control_id']} | {c['health_aspect']} | {c['step2_status']} | {j(c.get('finding_ids'))} | "
                     f"{j(c.get('change_ids'))} | {c['plan_disposition_text']} | {', '.join(c.get('validated_by_test_target_ids') or []) or 'n/a'} |")
    return rows


def atlas_rows(a):
    rows = []
    for c in a["cases"]:
        targets = f"{j(c.get('target_ids'))} ({j(c.get('implementation_allowed_target_ids'))})"
        rows.append(f"| {c['case_id']} | {c['failure_case']} | {j(c.get('credible_failure_scenario_refs'))} | {j(c.get('finding_ids'))} | "
                     f"{j(c.get('change_ids'))} | {targets} | {c['validation']} | {'; '.join(c.get('external_evidence') or [])} |")
    return rows
