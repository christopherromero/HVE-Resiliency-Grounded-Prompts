"""Stage 3: plan version, title bullets, amendment record, Sections 11 and 12."""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import consts as K  # noqa: E402
import plantext as P  # noqa: E402
import ydump  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
A, D, C = K.A_PRI, K.A_DISP, K.A_CONT


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def finding_rows():
    rows = []
    for odisp, fdisp, fid, cid in K.DISPLAY_MAP:
        if cid in K.WITHDRAWN:
            rows.append((fid, odisp, "absent", cid, D, "finding_disposition", "planned", "rejected (withdrawn)"))
        elif cid in K.REPRIORITIZED:
            _, _, _, op, np = K.REPRIORITIZED[cid]
            rows.append((fid, odisp, fdisp, cid, A, "priority", op, f"{np} (Human SME override)"))
        elif cid in K.CONTENT:
            tg = ", ".join(K.CONTENT[cid][3])
            rows.append((fid, odisp, fdisp, cid, C, "implementation_content", "v1.0 proposal", f"final report proposal ({tg})"))
        else:
            rows.append((fid, odisp, fdisp, cid, "none", "presentation_only (renumbered)", "unchanged", "unchanged"))
    return rows


def amendment_records(original, changes):
    common = {"amendment_status": "approved", "approved_by": K.APPROVER, "approved_at": K.APPROVED_AT,
              "sme_name": K.SME_NAME, "sme_role": K.SME_ROLE, "sme_rationale_supplied": K.SME_RATIONALE}
    pri = {"amendment_id": A, "amendment_type": "priority", **common,
           "finding_ids": [v[0] for v in K.REPRIORITIZED.values()], "change_ids": sorted(K.REPRIORITIZED),
           "items": [{"finding_id": v[0], "change_id": cid, "original_report_display_id": v[1], "final_report_display_id": v[2],
                      "original": {"priority": v[3], "rule_id": original[cid]["priority"]["rule_id"]},
                      "revised": {"priority": v[4], "priority_rule_id": "human_sme_override", "calculated_priority_kept": v[3]}}
                     for cid, v in sorted(K.REPRIORITIZED.items())],
           "rationale": f"The final report moves these findings from the P1 section to the P2 section and changes their priority lines. Supplied rationale: '{K.SME_RATIONALE}'; the final report records no further reason (SME-OI-001).",
           "effect": "Priority, mapping rows, tests and every index move to P2; waves, targets, approvals and dependencies are unchanged."}
    disp = {"amendment_id": D, "amendment_type": "finding_disposition", **common,
            "finding_ids": [v[0] for v in K.WITHDRAWN.values()], "change_ids": sorted(K.WITHDRAWN),
            "items": [{"finding_id": v[0], "change_id": cid, "original_report_display_id": v[1], "final_report_display_id": None,
                       "original": {"finding_status": "verified", "classification": "resiliency", "priority": original[cid]["priority"]["value"],
                                    "implementation_wave": original[cid]["implementation_wave"]},
                       "revised": {"finding_disposition": "rejected", "priority": None, "implementation_status": "withdrawn_by_human_sme"}}
                      for cid, v in sorted(K.WITHDRAWN.items())],
            "rationale": f"The eight findings are absent from every section, table and the finding matrix of the final report, which states no deferral or accepted risk. Supplied rationale: '{K.SME_RATIONALE}' (SME-OI-001, SME-OI-002).",
            "dependent_handling": {"target_withdrawals": {k: v[1] for k, v in K.TARGET_WITHDRAWALS.items()},
                                   "relations_removed": "Each active change records the removed relations under sme_dependency_cleanup.",
                                   "rehomed_targets": [],
                                   "content_kept_by_final_report": "The final report keeps the dependent fixes of F-002, F-015, F-017, F-018 and F-021 without the withdrawn classes; those are content amendments under " + C + "."}}
    cont = {"amendment_id": C, "amendment_type": "implementation_content", **common,
            "finding_ids": [v[0] for v in K.CONTENT.values()], "change_ids": sorted(K.CONTENT),
            "items": [{"finding_id": v[0], "change_id": cid, "original_report_display_id": v[1], "final_report_display_id": v[2],
                       "replaced_target_ids": v[3]} for cid, v in K.CONTENT.items()],
            "superseded_target_ids": sorted(K.TARGET_SUPERSESSIONS),
            "tests_written_by_step_3c": ["TGT-001-07", "TGT-018-11", "TGT-021-07"],
            "rationale": "The final report replaces the fix text of these findings; for F-002, F-015, F-017, F-018 and F-021 the changes remove the use of classes and keys of withdrawn changes. Supplied rationale: '" + K.SME_RATIONALE + "'.",
            "architecture_target": "No architecture fact was corrected: the report header, overview and operating scenario are unchanged; only gap rows tied to withdrawn findings were removed (presentation of the disposition)."}
    return [pri, disp, cont]


def dist(changes, active_only=True):
    out = {"P0": 0, "P1": 0, "P2": 0, "P3": 0}
    for c in changes.values():
        v = c["priority"]["value"]
        if v:
            out[v] += 1
    return out


def stage3(text, changes, original, ctx, validation_block):
    active = ctx.active
    idx = ctx.index
    # planning block
    pb = P.get_yaml_block(text, "planning")
    pl = pb["planning"]
    new = {}
    for k, v in pl.items():
        new[k] = v
        if k == "artifact_role":
            new.update({"plan_version": "1.1", "supersedes_plan_version": "1.0", "superseded_plan_copy": K.SUPERSEDED_PLAN,
                        "amended_at": K.AMENDMENT_DATE, "amendment_count": 3, "amendment_ids": K.AMENDMENT_IDS,
                        "amendment_source": K.FINAL_REPORT, "amendment_phase": "step_3c_human_sme_plan_amendment",
                        "human_sme_amendments_applied": True, "classification_amendment_applied": False, "classification_amendments": [],
                        "findings_withdrawn_by_human_sme": sorted(v[0] for v in K.WITHDRAWN.values()),
                        "findings_added_by_human_sme": [], "priority_overrides_by_human_sme": sorted(v[0] for v in K.REPRIORITIZED.values()),
                        "content_amendments_by_human_sme": [v[0] for v in K.CONTENT.values()],
                        "resiliency_qualification_policy": {"classification_preserved_without_reclassification": True,
                                                            "human_sme_amendments_applied": True, "amendment_source": "amended_step_2_review"}})
    new["counts_v1.0"] = pl["counts"]
    new["counts"] = {"verified_findings": 26, "active_findings": 18, "withdrawn_findings": 8, "changes": 26, "active_changes": len(active),
                     "withdrawn_changes": 8, "targets": sum(len(c["proposed_implementations"]) for c in changes.values()),
                     "active_change_targets": sum(len(c["proposed_implementations"]) for c in active.values()),
                     "implementation_allowed_targets": len(idx["implementation_allowed_target_ids"]),
                     "resiliency_changes": len(idx["by_class"]["resiliency"]), "non_resiliency_changes": len(idx["by_class"]["non_resiliency"])}
    text = P.replace_yaml_block(text, "planning", {"planning": new})

    # title bullets
    old = "* Artifact role: authoritative Step 3A remediation plan."
    assert text.count(old) == 1
    text = text.replace(old, f"* Plan version 1.1 (amended {K.AMENDMENT_DATE} by Step 3C from the Human SME final report `{K.FINAL_REPORT}`, amendments "
                             f"{', '.join(K.AMENDMENT_IDS)}). Superseded copy of v1.0: `{K.SUPERSEDED_PLAN}`. Step 4 uses only this version.\n" + old)
    old = "* 26 verified findings map to 26 root-cause changes with 291 targets (291 generated illustrative proposals, 0 targeted discovery)."
    assert text.count(old) == 1
    text = text.replace(old, f"* 26 verified findings map to 26 root-cause changes with 291 targets (291 generated illustrative proposals, 0 targeted discovery). "
                             f"After the Human SME amendments 18 changes are active ({len(idx['implementation_allowed_target_ids'])} implementation-allowed targets) "
                             f"and 8 are withdrawn and kept as history.")
    old = "the plan creates no Db2 or SMTP transport remediation and does not decide the Global Cluster membership of the MEITEM source database (S2-FU-003)."
    assert text.count(old) == 1
    text = text.replace(old, old + " The Human SME readiness design adds an enabled Db2 and the MEITEM source database to readiness (open item SME-OI-003).")

    # amendment record at the end of Section 1
    recs = amendment_records(original, changes)
    table = ["| Finding | Original display | Final display | Change | Amendment | Type | Original | Revised |", "|---|---|---|---|---|---|---|---|"]
    table += ["| " + " | ".join(r) + " |" for r in finding_rows()]
    v10 = dist(original)
    v11 = dict(dist(changes))
    plan_amendment = {"plan_amendment": {
        "plan_version": "1.1", "supersedes_plan_version": "1.0", "amended_at": K.AMENDMENT_DATE,
        "source_artifacts": {"original_report": K.ORIGINAL_REPORT, "original_report_sha256": sha(K.ORIGINAL_REPORT),
                             "final_report": K.FINAL_REPORT, "final_report_sha256": sha(K.FINAL_REPORT),
                             "report_assembly": K.REPORT_ASSEMBLY, "report_handoff": K.REPORT_HANDOFF,
                             "superseded_plan_copy": K.SUPERSEDED_PLAN, "superseded_plan_sha256": sha(K.PLAN_PATH),
                             "review_artifact": K.REVIEW_PATH, "review_sha256_before_amendment": sha(K.REVIEW_PATH)},
        "amendments": recs,
        "distribution_v1_0": {"by_priority": v10, "active_changes": 26, "by_class": {"resiliency": 20, "non_resiliency": 6}},
        "distribution_v1_1": {"by_priority": v11, "active_changes": len(active),
                              "by_class": {k: len(v) for k, v in idx["by_class"].items()},
                              "by_class_and_priority": {k: {p: sum(1 for c in v if active[c]["priority"]["value"] == p) for p in ("P0", "P1", "P2", "P3")}
                                                        for k, v in idx["by_class"].items()},
                              "withdrawn_change_ids": sorted(K.WITHDRAWN)},
        "open_items": [o["id"] for o in SME_IDS],
    }}
    authority = {"implementation_authority": {
        "authoritative_plan_version": "1.1", "superseded_plan_versions": ["1.0"],
        "step_4_must_use": {"plan_path": K.PLAN_PATH, "plan_version": "1.1"},
        "step_4_must_not_use": ["superseded plan copies", "Step 3B report priorities (original or final report)", "pre-amendment handoff summaries",
                                "SME review comments not incorporated into the authoritative plan"],
        "withdrawn_change_ids": sorted(K.WITHDRAWN),
        "withdrawn_or_superseded_target_ids": sorted(set(K.TARGET_WITHDRAWALS) | set(K.TARGET_SUPERSESSIONS))}}
    record = ("### Human SME Amendment Record\n\n"
              f"Plan v1.1 applies the Human SME final assessment report `{K.FINAL_REPORT}` ({K.SME_NAME}, {K.SME_ROLE}). Display IDs are report-only; finding, change and target IDs are unchanged.\n\n"
              + "\n".join(table) + "\n\n```yaml\n" + ydump.dump(plan_amendment) + "\n" + ydump.dump(authority) + "\n```\n\n"
              + "```yaml\n" + ydump.dump(validation_block) + "\n```\n\n")
    marker = "\n## 2. Executive Remediation Strategy\n"
    text = text.replace(marker, "\n" + record + marker[1:], 1)

    # Section 11
    text = text.replace("  plan_handoff: .copilot-tracking/plans/handoffs/03A-planning-summary.yml\n```\n\n## 12.",
                        "  plan_handoff: .copilot-tracking/plans/handoffs/03A-planning-summary.yml\n  plan_version: '1.1'\n"
                        "  step_3b_regenerated_after_amendment: false\n  presentation_artifact_after_amendment: " + K.FINAL_REPORT + "\n```\n\n## 12.", 1)
    # Section 12
    hb = P.get_yaml_block(text, "handoff")
    h = hb["handoff"]
    h["available_selectors"] = {"priorities": [p for p in ("P0", "P1", "P2", "P3") if idx["by_priority"][p]],
                                "waves": sorted(int(w) for w in idx["by_wave"]), "change_ids": sorted(active)}
    h["plan_version"] = "1.1"
    h["amendment_ids"] = K.AMENDMENT_IDS
    h["withdrawn_change_ids"] = sorted(K.WITHDRAWN)
    h["withdrawn_or_superseded_target_ids"] = sorted(set(K.TARGET_WITHDRAWALS) | set(K.TARGET_SUPERSESSIONS))
    h["step_4_must_not_use"] = authority["implementation_authority"]["step_4_must_not_use"]
    text = P.replace_yaml_block(text, "handoff", hb)
    old = "The completion gate below was run against this artifact before it was written."
    assert text.count(old) == 1
    text = text.replace(old, "The completion gate below is history of plan v1.0 (validated 2026-11-13); the plan v1.1 amendment validation is the "
                             "amendment_validation block of the Human SME Amendment Record in Section 1.")
    return text, recs


SME_IDS = []
