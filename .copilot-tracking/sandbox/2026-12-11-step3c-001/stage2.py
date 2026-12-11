"""Stage 2 driver: every section outside Section 4."""
import copy
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import consts as K  # noqa: E402
import plantext as P  # noqa: E402
import rows as R  # noqa: E402
import stage2_lib as S  # noqa: E402
import tables as T  # noqa: E402
import waves as WV  # noqa: E402
import ydump  # noqa: E402

HERE = Path(__file__).parent
ROOT = S.ROOT
A, D, C = K.A_PRI, K.A_DISP, K.A_CONT

HEALTH_RULES = [
    "Liveness contains only livenessState and never depends on MongoDB, Kafka, mail, Db2 or outbound HTTP; an external dependency outage must never restart pods.",
    f"Readiness contains readinessState and Spring Boot's built-in mongo and db contributors (Human SME amendment {C}); group members are declared explicitly with management.endpoint.health.group.<group>.include.",
    "management.endpoint.health.validate-group-membership is false so the readiness group can name db while Db2 is disabled and its contributor does not exist; the group include lists are pinned by ProbeGroupsConfigurationTest because startup no longer catches a misspelled member.",
    "No dedicated readiness client, custom health indicator or readiness setting is added: the built-in MongoDB check runs through the business templates and inherits their bounds (server selection wait, and the socket-read bound once the MongoDB client change sets one).",
    "Readiness recovers on the next check after the database returns, without a restart, because the built-in contributors run on every readiness request.",
    "In the Atlas Global Cluster target the drivers select a router, so the loss of one zone's primary alone does not make pods unready; in today's replica set an election that outlasts server selection makes readiness drop until a primary is elected.",
    "The MEITEM source database (through the mongo composite) and an enabled Db2 take part in readiness by the Human SME decision; mail, the attribute mapping, Kafka consumers and outbound HTTP stay out of readiness and liveness, and their status signals never change the aggregate HTTP status.",
    "No startup probe group is added; startup tolerates database unavailability and the attribute mapping recovers lazily after startup.",
    "Graceful shutdown keeps the verified Spring Boot 3.4 defaults (server.shutdown graceful, 30 s phase, readiness REFUSING_TRAFFIC at context close).",
    "Only bound management keys are used: management.endpoint.health.probes.enabled (not the deprecated alias), show-details never, framework status mapping (DOWN and OUT_OF_SERVICE 503); exposure is health, info and metrics under /msp-golden-record/management. Any change to details, component visibility or status mapping is approval-gated.",
    "Deployed probe paths, thresholds, timeouts and termination grace are externally owned: deployed probes must target /msp-golden-record/management/health/readiness and /liveness, and the readiness probe timeout must cover the MongoDB check bound (release gate, no deployment change planned).",
]
WAVE_THEMES = {
    1: "Foundations without change dependencies: consumer failure signals, MongoDB client time limits, committed credentials and the session profile, and binding health configuration with validation",
    2: "Health, isolation and Atlas target semantics: MongoDB and Db2 readiness through Spring Boot's built-in contributors, bounded long request work on shutdown, outbound deadlines and retry bounds, concurrency limits, write and read concern with read-your-writes sessions, attribute mapping recovery, and bounded reads",
    3: "Data and identity semantics: operation identity for side effects, telemetry identity, optimistic concurrency, authentication of state-changing APIs, and dependency version alignment",
    4: "Verification: failure, health, shutdown and election tests",
}
CASE_OVERRIDES = {
    "JC-01": {"validation": f"No validation remains planned: the Human SME withdrew the topic-binding change and the regional two-cluster suite ({D}). The case stays an open gap (SME-OI-005).",
              "external_evidence": ["Topic mirroring configuration and mirroring lag on each regional cluster"]},
    "JC-02": {"validation": "The containerTest source set runs AtlasElectionReadinessTest (replica-set step-down: liveness stays 200, writes fail with a handled error and the same process writes and reports ready again after the election; readiness turns 5xx while MongoDB is unreachable and returns without a restart; writes carry majority acknowledgement). RequiredSettingsTest runs now. The regional two-cluster, replay-restart and zone failover suites were withdrawn by the Human SME, so regional Kafka loss, replay and zone failover stay unverified (SME-OI-005).",
              "external_evidence": ["A Docker-capable test runner for the containerTest task", "Deployed Atlas zone mapping and the regional Kafka clusters with topic mirroring"]},
    "JC-03": {"validation": "ProbeGroupsConfigurationTest proves that readiness contains readinessState, mongo and db through Spring Boot's built-in contributors, turns DOWN while MongoDB or an enabled Db2 is down and back UP without a restart, and that liveness stays livenessState only; MongoDbConfigurationClientSettingsTest proves the configurable client timeouts with today's driver defaults when unset; MongoConsistencyTest and MongoDbConfigurationConsistencyTest prove majority write and read concern with the configured write timeout on the golden record client and template; the MEITEM source client keeps today's concerns until its separately approved target ships (MongoDbConfigurationSourceConsistencyTest)."},
    "JC-04": {"validation": f"No validation remains planned: the Human SME withdrew the region-ownership change ({D}). Record ownership for the Global Cluster zones stays an open gap (SME-OI-005)."},
    "JC-05": {"validation": f"KafkaConsumerStatusTest and KafkaConsumerLoopSignalsTest prove that a broker outage or failing consumer shows up in the consumer status metrics and clears after recovery without touching readiness or liveness; after approval KafkaFreshnessSignalTest proves that freshness turns false while consumers are not receiving. The replay-safe windows and the bounded listener stop were withdrawn by the Human SME ({D}), so double counting after a replay and per-instance differences stay open (SME-OI-005).",
              "external_evidence": ["Regional Kafka cluster availability and consumer metrics in the deployed monitoring"]},
}


def counts(ctx):
    idx = ctx.index
    return {p: len(v) for p, v in idx["by_priority"].items()}


def stage2(text, changes, original):
    ctx = S.Ctx(changes, original)
    idx = ctx.index
    active = ctx.active
    n_targets = sum(len(c["proposed_implementations"]) for c in active.values())
    n_allowed = len(idx["implementation_allowed_target_ids"])
    n_pending = len(idx["approval_pending_target_ids"])
    bp = counts(ctx)
    by_class = {k: len(v) for k, v in idx["by_class"].items()}

    # ---------------------------------------------------------------- Section 1: index and interpretations
    stored = P.get_yaml_block(text, "implementation_scope_index")["implementation_scope_index"]
    new_index = {"plan_version": "1.1", "amendment_ids": K.AMENDMENT_IDS}
    new_index.update(idx)
    new_index["withdrawn_change_ids"] = sorted(K.WITHDRAWN)
    new_index["withdrawn_target_ids"] = sorted(t for t in ctx.removed if t not in K.TARGET_SUPERSESSIONS)
    new_index["superseded_target_ids"] = sorted(K.TARGET_SUPERSESSIONS)
    new_index["rehomed_targets"] = []
    new_index["prerequisite_closure_rule"] = stored["prerequisite_closure_rule"]
    new_index["selection_rule"] = (f"Plan v1.1 after Human SME amendments {', '.join(K.AMENDMENT_IDS)}: 8 changes withdrawn "
                                   f"({', '.join(sorted(K.WITHDRAWN))}), 4 priorities overridden to P2 and 6 changes amended in content. "
                                   + stored["selection_rule"])
    text = P.replace_yaml_block(text, "implementation_scope_index", {"implementation_scope_index": new_index})

    interp = P.get_yaml_block(text, "planning_interpretations")
    interp["planning_interpretations"].append({"id": "PLAN-INTERP-015", "subject": "Human SME amendments (plan v1.1)",
                   "interpretation": (f"Step 3C applied the Human SME final assessment report as amendments {', '.join(K.AMENDMENT_IDS)}. Withdrawn changes and "
                                      "superseded or withdrawn targets stay in Section 4 as history with implementation_allowed false; every index, table, wave "
                                      "and selector lists only active changes. Calculated priorities are preserved next to each override.")})
    text = P.replace_yaml_block(text, "planning_interpretations", interp)

    # ---------------------------------------------------------------- Section 2
    s, e = P.section_span(text, "## 2. Executive Remediation Strategy")
    sec = text[s:e]
    head_end = sec.index("### Health and Probe Coverage")
    wave_lines = []
    for w in sorted({c["implementation_wave"] for c in active.values()}):
        ids = sorted(cid for cid, c in active.items() if c["implementation_wave"] == w)
        wave_lines.append(f"{len(wave_lines) + 1}. Wave {w} ({', '.join(ids)}): {WAVE_THEMES[w]}.")
    exec_head = (
        "## 2. Executive Remediation Strategy\n\n"
        f"Plan v1.1 applies the Human SME final assessment report (amendments {', '.join(K.AMENDMENT_IDS)}). Of the 26 verified Step 2 findings, the Human SME "
        f"withdrew 8 (disposition rejected: {', '.join(K.WITHDRAWN[c][0] for c in sorted(K.WITHDRAWN))}), so 18 root-cause changes remain active against the approved "
        f"Rule 006 target (independent regional active-active Kafka with the Atlas Global Cluster). Priorities under AA-REMEDIATION-PRIORITY 1.3.0 after the Human SME "
        f"overrides: P0 {bp['P0']}, P1 {bp['P1']}, P2 {bp['P2']}, P3 {bp['P3']} (v1.0: P0 5, P1 13, P2 8, P3 0). The {by_class['resiliency']} resiliency changes use P0-P3; "
        f"the {by_class['non_resiliency']} non-resiliency changes use P2-P3 only and none appears in the P0 or P1 index.\n\n"
        "Strategy:\n\n" + "\n".join(wave_lines) + "\n" +
        f"{len(wave_lines) + 1}. Health and probes: readiness follows Spring Boot's built-in MongoDB and Db2 contributors and recovers without a restart, liveness never depends on a dependency, long request work is bounded on shutdown inside the graceful shutdown phase, the declared health settings bind under management.endpoint.health, and deployed probe wiring stays the external evidence gap EG-G-001 (user emphasis 1, amended by the Human SME).\n"
        f"{len(wave_lines) + 2}. Atlas Global Cluster and regional Kafka: write and read concerns follow the approved contract; record ownership, regional topic binding, replay-safe statistics and edit-audit grouping were withdrawn by the Human SME and stay open items; no shard key, consistency level, outbox, ledger or deduplication store is invented (user emphasis 2).\n"
        f"{len(wave_lines) + 3}. Deadlines and retry bounds are kept; business-semantic, partner-visible and security targets are isolated and wait for approval records. Approved design rows and the Human SME final report are the approval record only where they literally prescribe the behavior.\n"
        f"{len(wave_lines) + 4}. No architecture conflict is open. IBM Db2 and SMTP mail are registry gaps (S2-FU-002); the Human SME added Db2 to readiness where it is enabled (open item SME-OI-003). Whether the MEITEM source database belongs to the Global Cluster target stays undecided (S2-FU-003).\n"
        f"{len(wave_lines) + 5}. {n_allowed} of {n_targets} targets of active changes are implementation-allowed today; {n_pending} wait for an approval record and 0 for targeted discovery (Section 10 registers).\n\n"
        "| Change | Finding | Class | Priority (rule) | Wave | Allowed now / targets | Objective |\n|---|---|---|---|---|---|---|\n"
        + "\n".join(R.exec_row(c) for c in active.values()) + "\n\n"
        "Withdrawn by the Human SME (history only, not implementable): " + ", ".join(f"{cid} ({K.WITHDRAWN[cid][0]})" for cid in sorted(K.WITHDRAWN)) + ".\n\n")
    sec = exec_head + sec[head_end:]

    h = S.fix(ctx, P.get_yaml_block(sec, "health_probe_plan_coverage"))
    hp = h["health_probe_plan_coverage"]
    hp["design_rules_applied"] = HEALTH_RULES
    hp["health_findings_planned"].get("F-007", {})["amendment_status"] = "withdrawn_by_human_sme"
    hp["amendment_note"] = (f"Plan v1.1: readiness design amended by the Human SME ({C}); the executor change (F-007) withdrawn ({D}); F-003 and F-005 "
                            f"overridden to P2 ({A}). Lists show only active targets; withdrawn and superseded targets stay in Section 4 as history.")
    old_intro = re.search(r"User emphasis 1 asks.*?\n", sec).group(0)
    new_intro = old_intro.replace(", F-007 (CHANGE-AA-007)", "").replace(
        "Health findings planned:", f"Health findings planned (plan v1.1; F-007 withdrawn by the Human SME, {D}):")
    sec = sec.replace(old_intro, new_intro)
    rules_old = re.search(r"Health design rules applied:\n\n(?:\d+\. .*\n)+", sec).group(0)
    sec = sec.replace(rules_old, "Health design rules applied:\n\n" + "\n".join(f"{i + 1}. {r}" for i, r in enumerate(HEALTH_RULES)) + "\n")
    sec = replace_table(sec, "| Health aspect | Controls |", T.health_aspect_rows(hp))
    sec = replace_table(sec, "| Catalog ID | Control |", T.health_control_rows(hp))
    sec = P.replace_yaml_block(sec, "health_probe_plan_coverage", h)

    a = S.fix(ctx, P.get_yaml_block(sec, "atlas_kafka_joint_coverage"))
    ap = a["atlas_kafka_joint_coverage"]
    for case in ap["cases"]:
        case.update(CASE_OVERRIDES.get(case["case_id"], {}))
        if case["case_id"] in ("JC-01", "JC-04", "JC-05", "JC-02"):
            case["amendment_note"] = f"Plan v1.1: changes or suites of this case were withdrawn by the Human SME ({D}); see open item SME-OI-005."
    ap["joint_findings_required"] = [f for f in ap["joint_findings_required"]]
    ap["amendment_note"] = f"Plan v1.1: F-009, F-012 and F-013 withdrawn by the Human SME ({D}); their joint failure cases stay open (SME-OI-005)."
    sec = replace_table(sec, "| Case | Failure case |", T.atlas_rows(ap))
    sec = P.replace_yaml_block(sec, "atlas_kafka_joint_coverage", a)
    text = text[:s] + sec + text[e:]

    # ---------------------------------------------------------------- Section 3 mapping
    m = P.get_yaml_block(text, "mapping")
    for row in m["mapping"]:
        cid = row["change_id"]
        out = {}
        for k, v in row.items():
            out[k] = v
        if cid in K.WITHDRAWN:
            out["original_priority"] = row["priority"]
            out["priority"] = None
            out["disposition"] = "rejected"
            out["implementation_status"] = "not_approved"
            out["disposition_amendment_id"] = D
        elif cid in K.REPRIORITIZED:
            out = {}
            for k, v in row.items():
                out[k] = v
                if k == "priority":
                    out["priority"] = ctx.prio[cid]
                    out["priority_rule_id"] = "human_sme_override"
                    out["original_priority"] = K.REPRIORITIZED[cid][3]
                    out["original_priority_rule_id"] = row["priority_rule_id"]
                    out["priority_amendment_id"] = A
            out["priority_rule_id"] = "human_sme_override"
        if cid in K.CONTENT:
            out["content_amendment_id"] = C
        row.clear()
        row.update(out)
    text = P.replace_yaml_block(text, "mapping", m)
    text = P.replace_yaml_block(text, "finding_to_change_mapping_counts", {"finding_to_change_mapping_counts": {
        "verified_findings": 26, "mapped_to_primary_change": 26, "active_findings": 18, "withdrawn_by_human_sme": 8,
        "consolidated_under_other_change": 0, "unmapped": 0, "changes_without_finding": 0, "active_changes": len(active)}})
    text = text.replace("Every verified finding maps to exactly one primary change; no finding is consolidated under another change, and no change exists without a finding.",
                        f"Every verified finding maps to exactly one primary change; no finding is consolidated under another change, and no change exists without a finding. "
                        f"Plan v1.1: the 8 findings withdrawn by the Human SME keep their rows with disposition rejected ({D}); 4 rows carry a Human SME priority override ({A}).")

    # ---------------------------------------------------------------- Sections 5, 6, 7
    text = replace_table(text, "| Target | Change | Kind |", [r for c in changes.values() for r in R.target_rows(c, bool(c.get("sme_disposition")))])
    text = replace_table(text, "| Test target | Change | Priority |", [r for c in changes.values() for r in R.test_rows(c, bool(c.get("sme_disposition")))])
    text = replace_table(text, "| Backlog item | Change | Priority |", [R.backlog_row(c) for c in active.values()] +
                         [R.backlog_row(c).replace(f"| {c['change_id']} | withdrawn |", f"| {c['change_id']} | withdrawn ({D}) |") for c in changes.values() if c.get("sme_disposition")])
    text = text.replace("> Illustrative proposal only. The code for every target is embedded in its change record (`proposed_implementations[].proposed_implementation.illustrative_code`). The index lists every target and its status.",
                        "> Illustrative proposal only. The code for every target is embedded in its change record (`proposed_implementations[].proposed_implementation.illustrative_code`). The index lists every target and its status; "
                        f"targets of withdrawn changes and withdrawn or superseded targets stay listed as history and are marked in the Allowed now column (plan v1.1).")

    # ---------------------------------------------------------------- Section 8 waves
    wv = P.get_yaml_block(text, "implementation_waves")
    wv["implementation_waves"] = WV.derive_waves(changes, WAVE_THEMES)
    text = P.replace_yaml_block(text, "implementation_waves", wv)

    # ---------------------------------------------------------------- Section 9
    vs = P.get_yaml_block(text, "validation_strategy")
    v = vs["validation_strategy"]
    for w in list(v["per_wave_commands"]):
        cs = [c for c in active.values() if str(c["implementation_wave"]) == w]
        v["per_wave_commands"][w] = sorted({x for c in cs for x in c["validation_commands"] if "#" not in x})
        v["per_wave_commands_after_approval"][w] = sorted({x for c in cs for x in c["validation_commands"] if "#" in x})
    entries = []
    for line in v["health_probe_validation"]:
        mm = re.match(r"(CHANGE-AA-\d{3}) (TGT-\d{3}-\d{2}) ", line)
        cid, tid = mm.group(1), mm.group(2)
        if cid not in active or tid in ctx.removed:
            continue
        e2 = next(x for x in active[cid]["proposed_tests"] if x["test_target_id"] == tid)
        entries.append(f"{cid} {tid} ({e2['test_location']}, {e2['priority_inherited']}): {e2['description']}")
    v["health_probe_validation"] = entries
    v["atlas_kafka_joint_validation"] = S.fix(ctx, v["atlas_kafka_joint_validation"])
    for item in v["atlas_kafka_joint_validation"]:
        for key in ("validation_commands", "validation_commands_after_approval"):
            if key in item:
                item[key] = [x for x in (S.CMD_REPLACE.get(y, y) for y in item[key]) if S.cmd_ok(ctx, x)]
    v["principles"][4] = v["principles"][4].replace("regional origin topic names, ", "")
    v["post_deploy_verification"][0] = ("Readiness returns 503 while the pod cannot reach either MongoDB database (or an enabled Db2) and 200 after recovery without a "
                                        "restart; liveness stays 200 throughout (deployed probe paths and thresholds are external evidence).")
    v["post_deploy_verification"][2] = ("A failed or stalled statistics consumer shows in the consumer status signal and metrics while readiness and liveness stay "
                                        "unchanged.")
    text = P.replace_yaml_block(text, "validation_strategy", vs)

    # ---------------------------------------------------------------- Section 10
    rr = P.get_yaml_block(text, "risks_assumptions_open_questions")
    r = rr["risks_assumptions_open_questions"]
    r["open_questions"] = S.fix(ctx, r["open_questions"])
    oq_new = {c: list(active[c]["open_questions"]) for c in ("CHANGE-AA-001", "CHANGE-AA-020") if c in active}
    for q in r["open_questions"]:
        if q["change_id"] == "CHANGE-AA-001" and q.get("amendment_status") is None:
            q["amendment_status"] = "superseded_by_human_sme"
            q["amendment_id"] = C
        if q["change_id"] == "CHANGE-AA-020" and "GlobalClusterZoneFailoverTest" in q["question"]:
            q["amendment_status"] = "withdrawn_by_human_sme"
            q["amendment_id"] = D
    n = len(r["open_questions"])
    for i, qq in enumerate(oq_new["CHANGE-AA-001"]):
        r["open_questions"].append({"id": f"OQ-3C-{i + 1:03d}", "change_id": "CHANGE-AA-001", "question": qq, "amendment_id": C})
    r["approval_register"] = S.fix(ctx, r["approval_register"])
    for entry in r["design_contract_approved_targets"]:
        if entry["target_id"] in K.TARGET_SUPERSESSIONS:
            entry["amendment_status"] = "superseded_by_human_sme"
            entry["amendment_id"] = C
        elif entry["change_id"] in K.WITHDRAWN:
            entry["amendment_status"] = "withdrawn_by_human_sme"
            entry["amendment_id"] = D
        elif entry["target_id"] == "TGT-001-05":
            entry["amendment_status"] = "approval_replaced_by_human_sme"
            entry["amendment_id"] = C
            entry["current_decision_id"] = C
    r["human_sme_approved_targets"] = [{"change_id": "CHANGE-AA-001", "target_id": "TGT-001-05", "decision_id": C, "approved_by": K.APPROVER,
                                        "approved_at": K.APPROVED_AT, "approval_source": f"{K.FINAL_REPORT}#p0-001"}]
    for entry in r["approved_library_resolution_exceptions"]:
        if entry.get("target_id") in ctx.removed:
            entry["amendment_status"] = "withdrawn_by_human_sme"
            entry["amendment_id"] = D
    r["priority_overrides"] = [{"change_id": cid, "finding_id": v4[0], "calculated_priority": v4[3], "override_priority": v4[4],
                                "rule_id": active[cid]["priority"]["rule_id"], "override_type": "human_sme", "decision_id": A,
                                "override_reason": active[cid]["priority"]["override_reason"], "approved_by": K.APPROVER, "approved_at": K.APPROVED_AT}
                               for cid, v4 in sorted(K.REPRIORITIZED.items())]
    kept_code = "\n".join(t["proposed_implementation"].get("illustrative_code") or "" for tid, (cid, t) in ctx.tinfo.items() if tid not in ctx.removed and cid in active)
    removed_code = "\n".join(t["proposed_implementation"].get("illustrative_code") or "" for tid, (cid, t) in ctx.tinfo.items() if tid in ctx.removed)
    for key in ("new_deployment_variables", "new_required_deployment_variables"):
        gone = [x for x in r[key] if x not in kept_code and x in removed_code]
        r[key] = [x for x in r[key] if x not in gone]
        r[f"{key}_withdrawn_by_amendment"] = gone
    r["plan_level_risks"][0]["risk"] = (f"{n_pending} of {n_targets} targets of active changes wait for an approval record and 0 for targeted discovery; {n_allowed} targets "
                                        "are implementation-allowed today. Changes with blocked targets are only partially implementable until owners decide "
                                        "(approval_register, targeted_discovery_register).")
    for obs in r["preserved_unresolved_items"]["observations"]:
        gone = [cid for cid in sorted(K.WITHDRAWN) if cid in str(obs.get("plan_disposition", ""))]
        if gone:
            obs["amendment_note"] = (f"Plan v1.1: {', '.join(gone)} withdrawn by the Human SME ({D}); the part of this disposition that relies on "
                                     "it is no longer planned (SME-OI-005).")
    r["sme_open_items"] = SME_OPEN_ITEMS
    rr["risks_assumptions_open_questions"] = r
    text = P.replace_yaml_block(text, "risks_assumptions_open_questions", rr)
    return text, ctx


SME_OPEN_ITEMS = [
    {"id": "SME-OI-001", "subject": "Human SME identity and rationale",
     "item": f"The final report was supplied with the SME name '{K.SME_NAME}', role '{K.SME_ROLE}' and rationale '{K.SME_RATIONALE}'. Policy section 16 requires a documented override reason (business sequencing, maintenance window, risk acceptance, regulatory obligation or approved architecture decision); record the reason for each priority override and each withdrawn finding.",
     "owner": "Human SME reviewer", "amendment_ids": K.AMENDMENT_IDS},
    {"id": "SME-OI-002", "subject": "Withdrawn findings without a stated disposition reason",
     "item": "F-007, F-009, F-010, F-012, F-013, F-014, F-016 and F-019 are absent from the final report without a deferral or accepted-risk statement, so they are recorded as rejected. Confirm rejected, or restate them as deferred or accepted risk with an owner.",
     "owner": "Human SME reviewer and application owner", "amendment_ids": [K.A_DISP]},
    {"id": "SME-OI-003", "subject": "Readiness participation of the MEITEM source database and Db2",
     "item": "The Human SME readiness design adds the MEITEM source database (whose Global Cluster membership is undecided, S2-FU-003) and an enabled Db2 (registry gap, S2-FU-002) to readiness. planning.user_requirements and the earlier health design kept both out. Architecture governance confirms the decision; the registry gap for ibm-db2 stays open.",
     "owner": "Architecture governance", "amendment_ids": [K.A_CONT]},
    {"id": "SME-OI-004", "subject": "Approved context still describes withdrawn behavior",
     "item": "application-context/designs/Atlas-design.md (record ownership by owningRegion, readiness through a ping that any selectable server answers) and application-context/designs/Kafka-design.md (consumers bind both regional origin topics) still state behavior whose findings the Human SME withdrew. No architecture fact was corrected in the final report; confirm whether the designs or the withdrawals change.",
     "owner": "Architecture, database and Kafka platform owners", "amendment_ids": [K.A_DISP, K.A_CONT]},
    {"id": "SME-OI-005", "subject": "Joint failure cases left without remediation or verification",
     "item": "Withdrawing F-009, F-012 and F-013 leaves the joint cases JC-01 (regional origin topics), JC-04 (record ownership) and part of JC-05 (replay-safe counting) and JC-02 (regional Kafka, replay and zone suites) without planned remediation or tests. Withdrawing F-016 leaves the response caches unbounded (the final report still lists them under the memory-bound finding).",
     "owner": "Architecture governance and application owner", "amendment_ids": [K.A_DISP]},
    {"id": "SME-OI-006", "subject": "Built-in host defaults stay",
     "item": "With F-019 withdrawn, goldenrecord.publish.base-url keeps its development-host default and spring.mail.host its fixed relay default; every regional deployment must still set GOLDENRECORD_PUBLISH_BASE_URL and MAIL_SMTP_HOST.",
     "owner": "Deployment owners", "amendment_ids": [K.A_DISP]},
]


def replace_table(text, header_prefix, new_rows):
    start = text.index("\n" + header_prefix) + 1
    sep = text.index("\n", text.index("\n", start) + 1) + 1
    end = sep
    while end < len(text) and text[end] == "|":
        end = text.index("\n", end) + 1
    return text[:sep] + "\n".join(new_rows) + "\n" + text[end:]
