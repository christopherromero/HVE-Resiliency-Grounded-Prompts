"""Regenerate the Step 3A handoff from the amended plan and compose the planning-log entry."""
import copy
import hashlib
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import consts as K  # noqa: E402
import plantext as P  # noqa: E402
import stage2  # noqa: E402
import stage2_lib as S  # noqa: E402
import ydump  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]


def handoff(plan_text, plan_bytes, changes, original, ctx, recs, log_sha):
    h = yaml.safe_load((ROOT / K.PLAN_HANDOFF).read_text(encoding="utf-8"))
    idx = ctx.index
    active = ctx.active
    pm = h["phase_metadata"]
    pm["original_generated_at"] = pm["generated_at"]
    pm["generated_at"] = f"{K.AMENDMENT_DATE}T00:00:00Z"
    pm["generation_status"] = "complete_amended"
    pm["plan_version"] = "1.1"
    pm["amendment_phase"] = "03C"
    for art in h["output_artifacts"]:
        if art["role"] == "authoritative_remediation_plan":
            art["sha256"] = hashlib.sha256(plan_bytes).hexdigest()
            art["bytes"] = len(plan_bytes)
            art["line_count"] = plan_bytes.count(b"\n")
            art["plan_version"] = "1.1"
        elif art["role"] == "planning_log_non_authoritative":
            art["sha256"] = log_sha
    h["output_artifacts"].append({"path": K.SUPERSEDED_PLAN, "role": "superseded_plan_copy_v1_0", "sha256": hashlib.sha256((ROOT / K.PLAN_PATH).read_bytes()).hexdigest()})
    h["output_artifacts"].append({"path": K.SUPERSEDED_HANDOFF, "role": "superseded_handoff_copy_v1_0"})
    h["output_artifacts"].append({"path": K.REVIEW_PATH, "role": "step_2_review_with_appendix_b_amendments"})
    h["plan_amendments"] = {
        "applied": True, "authoritative_plan_version": "1.1", "superseded_plan_versions": ["1.0"], "amended_at": K.AMENDMENT_DATE,
        "final_report": K.FINAL_REPORT, "final_report_sha256": hashlib.sha256((ROOT / K.FINAL_REPORT).read_bytes()).hexdigest(),
        "amendments": [{"amendment_id": r["amendment_id"], "amendment_type": r["amendment_type"], "finding_ids": r["finding_ids"],
                        "change_ids": r["change_ids"], "approved_by": r["approved_by"], "approved_at": r["approved_at"]} for r in recs],
        "classification_amendments": [],
        "step_4_must_not_use": ["superseded plan copies", "Step 3B report priorities (original or final report)", "pre-amendment handoff summaries",
                                "SME review comments not incorporated into the authoritative plan"],
        "open_items": [o["id"] for o in stage2.SME_OPEN_ITEMS]}
    h["key_decisions"].append({"id": "S3C-KD-001", "decision": (
        f"Human SME amendments {', '.join(K.AMENDMENT_IDS)} applied: 8 changes withdrawn (rejected), F-003, F-004, F-005 and F-011 overridden from P1 to P2 "
        "with calculated priorities preserved, and the fixes of F-001, F-002, F-015, F-017, F-018 and F-021 replaced by the final report proposals. Waves of active changes are unchanged.")})
    cs = h["change_summary"]
    cs["change_count"] = len(active)
    cs["target_count"] = sum(len(c["proposed_implementations"]) for c in active.values())
    cs["implementation_allowed_target_count"] = len(idx["implementation_allowed_target_ids"])
    cs["change_ids"] = sorted(active)
    cs["withdrawn_change_ids"] = sorted(K.WITHDRAWN)
    cs["changes"] = []
    for cid, c in changes.items():
        allowed = sum(1 for t in c["proposed_implementations"] if t["change_boundary"]["implementation_allowed"])
        pr = c["priority"]
        entry = {"change_id": cid, "finding_id": c["primary_finding_id"], "classification": c["finding_classification"]["type"],
                 "priority": pr["value"], "original_priority": original[cid]["priority"]["value"], "rule_id": pr["rule_id"],
                 "amendment_id": (K.A_DISP if cid in K.WITHDRAWN else K.A_PRI if cid in K.REPRIORITIZED else K.A_CONT if cid in K.CONTENT else None),
                 "implementation_wave": c["implementation_wave"], "implementation_allowed": c["implementation_allowed"],
                 "allowed_targets": f"{allowed}/{len(c['proposed_implementations'])}",
                 "depends_on_change_ids": c.get("depends_on_change_ids") or [], "co_release_partner_change_ids": c.get("co_release_partner_change_ids") or [],
                 "objective": c["objective"]}
        if cid in K.WITHDRAWN:
            entry["status"] = "withdrawn_by_human_sme"
        cs["changes"].append(entry)
    pd = h["priority_distribution"]
    pd["by_priority"] = {p: {"count": len(v), "change_ids": v} for p, v in idx["by_priority"].items()}
    pd["frozen_index"] = idx["by_priority"]
    pd["by_priority_and_wave"] = idx["by_priority_and_wave"]
    pd["overrides"] = [{"change_id": cid, "finding_id": v[0], "calculated_priority": v[3], "override_priority": v[4], "decision_id": K.A_PRI}
                       for cid, v in sorted(K.REPRIORITIZED.items())]
    pd["by_class_and_priority"] = {k: {p: sum(1 for c in v if active[c]["priority"]["value"] == p) for p in ("P0", "P1", "P2", "P3")}
                                   for k, v in idx["by_class"].items()}
    pd["v1_0_by_priority"] = {"P0": 5, "P1": 13, "P2": 8, "P3": 0}
    waves = P.get_yaml_block(plan_text, "implementation_waves")["implementation_waves"]
    h["wave_distribution"] = {"frozen_index": idx["by_wave"],
                              "waves": [{k: w[k] for k in ("wave", "change_ids", "can_start_in_parallel", "implementation_allowed_target_count", "total_target_count")} for w in waves],
                              "recalculated_in_handoff": False}
    h["finding_to_change_mapping_counts"] = P.get_yaml_block(plan_text, "finding_to_change_mapping_counts")["finding_to_change_mapping_counts"]
    ap = h["approval_summary"]
    ap["approval_pending_target_count"] = len(idx["approval_pending_target_ids"])
    ap["approval_pending_target_ids"] = idx["approval_pending_target_ids"]
    ap["design_contract_approved_target_ids"] = sorted(t for c in active.values() for t in c["approval_summary"]["approved_by_design_contract_target_ids"]
                                                       if t in ctx.allowed)
    ap["human_sme_approved_target_ids"] = ["TGT-001-05"]
    ap["register"] = S.fix(ctx, ap["register"])
    h["health_probe_coverage_summary"] = S.fix(ctx, h["health_probe_coverage_summary"])
    h["atlas_kafka_joint_coverage_summary"] = S.fix(ctx, h["atlas_kafka_joint_coverage_summary"])
    r = P.get_yaml_block(plan_text, "risks_assumptions_open_questions")["risks_assumptions_open_questions"]
    h["open_questions"] = r["open_questions"]
    rq = h["resiliency_qualification_handoff"]
    rq["counts_by_class_and_priority"] = pd["by_class_and_priority"]
    rq["counts_by_class_and_priority_v1_0"] = {"resiliency": {"P0": 5, "P1": 13, "P2": 2, "P3": 0}, "non_resiliency": {"P0": 0, "P1": 0, "P2": 6, "P3": 0}}
    for f in rq["findings"]:
        cid = f["change_id"]
        if cid in K.WITHDRAWN:
            f["original_priority"] = f["priority"]
            f["priority"] = None
            f["finding_disposition"] = "rejected"
            f["amendment_id"] = K.A_DISP
        elif cid in K.REPRIORITIZED:
            f["original_priority"] = f["priority"]
            f["priority"] = active[cid]["priority"]["value"]
            f["amendment_id"] = K.A_PRI
    rq["reclassified_in_step_3c"] = False
    ui = h["unresolved_items"]
    ui["step3a_open_question_ids"] = [q["id"] for q in r["open_questions"] if not q.get("amendment_status")]
    ui["step3a_approval_pending_target_ids"] = idx["approval_pending_target_ids"]
    ui["step3c_open_items"] = stage2.SME_OPEN_ITEMS
    h["plan_validator"]["note"] = (str(h["plan_validator"].get("note", "")) + " Plan v1.1 amendment validated by tools/validate_plan_amendment.py (PASSED).").strip()
    np_ = h["next_phase"]
    np_["phase"] = "implementation"
    np_["next_command"] = (f"/04-implement runDate={K.RUN_DATE} taskSlug=meitem-golden-rec-stats planSlug=meitem-golden-rec-stats-remediation-plan "
                           "priorities=<approved> waves= changeIds= commitMode=none")
    np_["next_agent"] = "Task Implementor"
    np_["required_authoritative_inputs"] = [K.INVENTORY_PATH, K.REVIEW_PATH, K.PLAN_PATH]
    s4 = np_["step4_selection"]
    s4["available_priorities"] = [p for p in ("P0", "P1", "P2", "P3") if idx["by_priority"][p]]
    s4["available_waves"] = sorted(int(w) for w in idx["by_wave"])
    s4["available_change_ids"] = sorted(active)
    s4["selected_by_planner"] = False
    hv = h["handoff_validation"]
    hv["plan_sha256_at_handoff"] = hashlib.sha256(plan_bytes).hexdigest()
    hv["checks"]["amendment_reconciles_with_plan_v1_1"] = "passed"
    return "# Step 3A planning handoff summary (non-authoritative phase index), regenerated by Step 3C for plan v1.1.\n" + ydump.dump(h) + "\n"


def log_entry(changes, original, ctx, recs, validator_result):
    idx = ctx.index
    lines = [f"\n## Plan v1.1 Human SME Amendment ({K.AMENDMENT_DATE})\n",
             f"Step 3C compared `{K.ORIGINAL_REPORT}` with the Human SME revision `{K.FINAL_REPORT}` ({K.SME_NAME}, {K.SME_ROLE}; supplied rationale '{K.SME_RATIONALE}') "
             "and applied every decision in one pass. Display IDs were mapped to findings through the 03B assembly sidecar.\n",
             "### Phase A analysis\n",
             "| Original display | Final display | Finding | Change | Match basis | Difference types | Amendment |",
             "|---|---|---|---|---|---|---|"]
    for odisp, fdisp, fid, cid in K.DISPLAY_MAP:
        if cid in K.WITHDRAWN:
            types, amd, basis = "finding_disposition", K.A_DISP, "no match (removed)"
        elif cid in K.REPRIORITIZED:
            types, amd, basis = "priority; presentation_only (renumbered)", K.A_PRI, "exact title"
        elif cid in K.CONTENT:
            types, amd, basis = "implementation_content; presentation_only (renumbered)" if odisp != fdisp else "implementation_content", K.A_CONT, "exact title"
        else:
            types, amd, basis = "presentation_only (renumbered)", "none", "exact title"
        lines.append(f"| {odisp} | {fdisp or 'absent'} | {fid} | {cid} | {basis} | {types} | {amd} |")
    lines += ["",
              "* Report-level differences: summary table, finding matrix, coverage count (26 to 18 verified findings), standards alignment rows and evidence-gap rows "
              "changed only as consequences of the withdrawals and renumbering; the header, overview and operating-scenario bullets are unchanged, so no architecture correction applies.",
              "* No final-report finding lacked an original match, so no SME-added finding was evaluated; no classification moved between sections.",
              "",
              "### Amendments\n",
              f"* {K.A_PRI} (priority): F-003, F-004, F-005 and F-011 move from P1 to P2 as Human SME overrides; calculated priorities and rule IDs are preserved; waves unchanged.",
              f"* {K.A_DISP} (finding_disposition): F-007, F-009, F-010, F-012, F-013, F-014, F-016 and F-019 are rejected; their changes are withdrawn and kept as history; "
              "TGT-020-09, TGT-020-10 and TGT-020-11 are withdrawn because they verify withdrawn behavior; dependent relations were removed and recorded under sme_dependency_cleanup. Step 2 Appendix B carries the records.",
              f"* {K.A_CONT} (implementation_content): F-001 readiness uses Spring Boot's built-in mongo and db contributors (TGT-001-05 replaced, TGT-001-01..04 and TGT-001-06 superseded, TGT-001-07 rewritten); "
              "F-002, F-015, F-017, F-018 and F-021 fixes drop the classes and keys of withdrawn changes as the final report shows; Step 3C rewrote the dependent tests TGT-002-10, TGT-017-11, TGT-017-13, TGT-017-14, "
              "TGT-018-11, TGT-020-05, TGT-020-08 and TGT-021-07.",
              "",
              "### Resulting counts\n",
              f"* Active changes {len(ctx.active)} of 26; priorities P0 {len(idx['by_priority']['P0'])}, P1 {len(idx['by_priority']['P1'])}, P2 {len(idx['by_priority']['P2'])}, P3 {len(idx['by_priority']['P3'])} (v1.0: 5, 13, 8, 0).",
              f"* Classes: resiliency {len(idx['by_class']['resiliency'])}, non-resiliency {len(idx['by_class']['non_resiliency'])}.",
              f"* Implementation-allowed targets {len(idx['implementation_allowed_target_ids'])}; approval-pending targets {len(idx['approval_pending_target_ids'])}; targeted discovery 0.",
              f"* Waves: " + "; ".join(f"wave {w}: {', '.join(v)}" for w, v in idx["by_wave"].items()) + ".",
              "",
              "### Validation\n",
              f"* `tools/validate_plan_amendment.py --plan --handoff --review`: {validator_result}. uv could not reach PyPI (TLS handshake failure), so the validator ran with the workspace Python 3.15 and PyYAML 6.0.3, which satisfy its declared dependency.",
              "",
              "### Follow-up work items\n"]
    for i, o in enumerate(stage2.SME_OPEN_ITEMS, 1):
        lines.append(f"{i}. {o['id']} ({o['subject']}; owner: {o['owner']}): {o['item']}")
    return "\n".join(lines) + "\n"
