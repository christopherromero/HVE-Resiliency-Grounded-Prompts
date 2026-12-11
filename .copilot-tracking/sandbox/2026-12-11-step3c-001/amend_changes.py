"""Section 4 amendment driver: returns the amended change dictionaries and the per-change amendment notes."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import amend_lib as L  # noqa: E402
import consts as K  # noqa: E402
import content as C  # noqa: E402

FINAL_SECTION = {cid: f"{K.FINAL_REPORT}#{v[2].lower()}" for cid, v in K.CONTENT.items()}


def sme_block(cid, tid, summary, superseded_summary, extra=None):
    fid, odisp, fdisp, _ = K.CONTENT[cid]
    block = {"amendment_id": K.A_CONT, "amendment_type": "implementation_content", "finding_id": fid,
             "final_report_section": f"{fdisp} (originally {odisp}) Fix", "final_report": K.FINAL_REPORT,
             "change_summary": summary, "superseded_proposal_summary": superseded_summary,
             "superseded_full_text": f"{K.SUPERSEDED_PLAN} ({tid})", "approved_by": K.APPROVER, "approved_at": K.APPROVED_AT}
    if extra:
        block.update(extra)
    return block


def amend_001(c):
    unit = L.FINAL_UNITS["CHANGE-AA-001"]["changed_units"][0]["final_units"][0]
    code = unit["code"].replace("The configuration cleanup (P2-011) sets", "The configuration cleanup sets")
    assert code != unit["code"]
    t5 = L.target(c, "TGT-001-05")
    t5["target"]["symbol"] = "management.endpoint.health (probes, validate-group-membership, group) / management.health (mongo, db)"
    pi = t5["proposed_implementation"]
    pi["target_symbol"] = t5["target"]["symbol"]
    pi["illustrative_code"] = L.label(code, "yaml")
    pi["narrative_explanation"] = unit["narrative"]
    unresolved = ["Per-environment value of SIMS_DB2_ENABLED, which decides whether the db contributor exists and joins readiness (external, EG-G-002)",
                  "Environments where a Db2 outage must not remove pods from traffic set management.health.db.enabled to false (owner decision)"]
    pi["unresolved_inputs"] = unresolved
    cb = t5["change_boundary"]
    cb["approval"] = {"status": "approved", "decision_id": K.A_CONT, "approved_by": K.APPROVER, "approved_at": K.APPROVED_AT,
                      "required_approvers": [],
                      "approval_reason": "The Human SME final assessment report prescribes this configuration literally as the fix for the readiness finding; it changes no business, partner-visible, security or privacy behavior.",
                      "approval_source": f"{K.FINAL_REPORT}#p0-001 (Recommended Fix and Fix)"}
    cb["unresolved_inputs"] = unresolved
    t5["depends_on_target_ids"] = []
    t5["release_condition"] = {"type": "independent"}
    t5["sme_amendment"] = sme_block("CHANGE-AA-001", "TGT-001-05",
        "Readiness uses only Spring Boot's built-in health support: the bound management.endpoint.health.probes.enabled key, the built-in mongo and db contributors kept on, liveness livenessState, readiness readinessState,mongo,db, and validate-group-membership false so db can be named while Db2 is off.",
        "A goldenRecordDatabase readiness contributor backed by a dedicated MongoClient with five goldenrecord.health.mongo.* settings, a bounded single-flight cached ping, readiness readinessState,goldenRecordDatabase, and the MEITEM source database, Db2 and mail outside readiness.",
        {"report_text_adjustment": "The final report comment cites the configuration cleanup by its report display ID; the plan names it without the display ID because display IDs are report-only.",
         "superseded_user_requirement": "planning.user_requirements (health emphasis): readiness through a dedicated, bounded and cached check on its own MongoClient, and Db2 outside readiness. The Human SME design replaces both; the MEITEM source database and an enabled Db2 now participate in readiness.",
         "superseded_health_design_rules": [2, 3, 4, 5, 6, 7]})
    for tid, reason in K.TARGET_SUPERSESSIONS.items():
        L.supersede_target(c, tid, reason)
    t7 = L.target(c, "TGT-001-07")
    t7["proposed_implementation"]["illustrative_code"] = C.TGT_001_07_CODE
    t7["proposed_implementation"]["narrative_explanation"] = C.TGT_001_07_NARRATIVE
    t7["depends_on_target_ids"] = ["TGT-001-05"]
    t7["validates_target_ids"] = ["TGT-001-05"]
    t7["sme_amendment"] = sme_block("CHANGE-AA-001", "TGT-001-07",
        "Test rewritten by Step 3C for the Human SME design because the final report shows no test code.",
        "Web context runner test of the dedicated goldenRecordDatabase contributor and its five settings.",
        {"tests_written_by_step_3c": True})
    e7 = L.test_entry(c, "TGT-001-07")
    e7["validates_target_ids"] = ["TGT-001-05"]
    e7["description"] = ("Web context runner over the real application.yml management keys: exact group members (readiness readinessState, mongo, db; "
                         "liveness livenessState), startup without Db2, readiness DOWN and back UP with MongoDB while liveness stays UP, mail outside "
                         "readiness, an enabled Db2 in readiness only, and Spring Boot's MongoDB contributor over two templates.")
    c["objective"] = ("Make readiness reflect whether the MongoDB databases, and the SIMS Db2 database where it is enabled, can be reached, using only "
                      "Spring Boot's built-in health contributors and probe groups, while liveness stays dependency-free.")
    c["proposed_behavior"] = ("Only Spring Boot's built-in health support is used. management.endpoint.health.probes.enabled enables the liveness and readiness "
                              "groups in place of the deprecated alias; management.health.mongo.enabled and management.health.db.enabled keep the built-in "
                              "MongoDB and DataSource contributors on; liveness includes livenessState and readiness includes readinessState, mongo and db; "
                              "management.endpoint.health.validate-group-membership is false so db can be named while Db2 is disabled. The mongo contributor "
                              "is the composite Spring Boot registers over meitemGoldenrecordMongoTemplate and meitemDevMongoTemplate, so readiness covers "
                              "the golden record database (with sessions and user profiles) and the MEITEM source database; db exists only when "
                              "simsdb2.enabled is true. Mail, Kafka and outbound HTTP stay out of both groups. No Java code, custom health indicator or "
                              "additional MongoDB client is added.")
    c["what_this_solves"] = ("Pods that cannot reach either MongoDB database, or the SIMS Db2 database where it is enabled, stop receiving traffic and receive "
                             "it again when the database returns, while liveness never restarts pods because of a database outage. Only Spring Boot's own "
                             "health contributors and health groups are used.")
    c["operating_scenario_impact"] = ("Rule 006 target (two active AKS regions, Atlas Global Cluster, independent regional Kafka): the built-in MongoDB check runs "
                                      "its hello command through the business templates. In the Global Cluster target the drivers select a router, so the loss "
                                      "of one zone's primary alone does not make pods unready; in today's replica set an election that outlasts server selection "
                                      "makes readiness drop until a primary is elected. A region whose pods cannot reach either MongoDB database, or an enabled "
                                      "Db2, leaves the regional routing rotation while the other region keeps serving. The MEITEM source database participates in "
                                      "readiness although its Global Cluster membership is undecided (S2-FU-003). Kafka consumers are unaffected and stay out of "
                                      "readiness. No shard key, zone or topology decision is made.")
    c["affected_files"] = ["source/src/main/resources/application.yml",
                           "source/src/test/java/com/albertsons/meitem/goldenrecord/health/ProbeGroupsConfigurationTest.java"]
    c["new_files"] = ["source/src/test/java/com/albertsons/meitem/goldenrecord/health/ProbeGroupsConfigurationTest.java"]
    c["acceptance_criteria"] = [
        "application.yml declares management.endpoint.health.probes.enabled true, validate-group-membership false, liveness include livenessState, readiness include readinessState,mongo,db, and management.health.mongo.enabled and management.health.db.enabled true (ProbeGroupsConfigurationTest).",
        "The application starts with Db2 disabled; readiness then behaves as readinessState plus mongo.",
        "When either MongoDB database cannot be reached, /msp-golden-record/management/health/readiness reports DOWN (503) once the built-in MongoDB check fails, while liveness stays UP.",
        "When Db2 is enabled and cannot be reached, readiness reports DOWN while liveness stays UP.",
        "After the database becomes reachable again, readiness returns to UP on the next check without restarting the pod.",
        "Mail, Kafka and outbound HTTP are members of neither group; the aggregate /management/health endpoint keeps reporting every contributor.",
        "No Java class, custom health indicator or additional MongoDB client is added for readiness.",
    ]
    c["validation_commands"] = ["cd source && ./gradlew test --tests '*ProbeGroupsConfigurationTest'", "cd source && ./gradlew test"]
    c["risks"] = [
        "The MongoDB check runs through the business templates and inherits their bounds: up to the 30-second server selection wait and no socket-read limit until the MongoDB client time-limit change (CHANGE-AA-005) sets one. A slow check holds the health request that long, so the deployed readiness probe timeout must cover it.",
        "Readiness drops when either MongoDB database, or an enabled Db2, is unreachable, including during an Atlas election that outlasts server selection.",
        "Db2 serves only the division expansion views; set management.health.db.enabled to false in any environment where a Db2 outage must not remove pods from traffic.",
        "The db check runs on DriverManagerDataSource, which has no pool, so every check opens a new Db2 connection.",
        "Turning off group-membership validation also stops startup from catching a misspelled group member; ProbeGroupsConfigurationTest pins the include lists.",
        "A database outage across a whole region makes every pod there unready; the regional routing layer must then send traffic to the other region (external routing configuration).",
    ]
    c["compatibility_considerations"] = [
        "Readiness and liveness paths stay /msp-golden-record/management/health/readiness and /liveness; only readiness membership changes.",
        "The aggregate /management/health endpoint is unchanged: the mongo, mail and db contributors already report there.",
        "The configuration cleanup (CHANGE-AA-025, wave 1) sets management.endpoint.health.probes.enabled to the same value; keep one copy of the key when both are merged.",
        "The MEITEM source database and an enabled Db2 now take part in readiness by the Human SME decision; the earlier plan kept both out (open item SME-OI-003).",
    ]
    c["rollback_considerations"] = ["Restore include: readinessState for the readiness group (or remove mongo and db from it) and redeploy; no data is involved."]
    c["depends_on_change_ids"] = ["CHANGE-AA-025"]
    c["release_gates"] = [
        "EG-G-001: deployed readiness and liveness probes target /msp-golden-record/management/health/readiness and /msp-golden-record/management/health/liveness (no deployment change is planned here).",
        "EG-G-001: the deployed readiness probe timeoutSeconds covers the MongoDB check bound (the business client server selection wait, and the socket-read bound once set) in every environment.",
        "EG-G-002: the per-environment SIMS_DB2_ENABLED value is confirmed, and environments where a Db2 outage must not remove pods from traffic set management.health.db.enabled to false before release.",
    ]
    c["open_questions"] = [
        "Which environments enable Db2 (SIMS_DB2_ENABLED), and must a Db2 outage remove pods from traffic there (management.health.db.enabled) (owner: application and platform owners)?",
        "Confirm that the MEITEM source database belongs in readiness while its Global Cluster membership is undecided (S2-FU-003) (owner: architecture governance; Human SME decision).",
    ]
    c["sme_amendment"] = {
        "amendment_id": K.A_CONT, "amendment_type": "implementation_content", "finding_id": "F-001",
        "final_report_section": "P0-001 Recommended Fix, Fix, What does this solve and Notes",
        "summary": "The Human SME replaced the dedicated readiness client with Spring Boot's built-in mongo and db contributors in the readiness group.",
        "superseded_target_ids": sorted(K.TARGET_SUPERSESSIONS),
        "replaced_target_ids": ["TGT-001-05", "TGT-001-07"],
        "removed_dependency": {"change_id": "CHANGE-AA-005", "reason": "The dedicated client used MongoConnectionStrings from that change; the built-in contributor does not. The MongoDB client time-limit change still bounds the check, without being a prerequisite."},
        "superseded_affected_files": ["source/src/main/java/com/albertsons/meitem/goldenrecord/health/GoldenRecordDatabaseHealthIndicator.java",
                                      "source/src/main/java/com/albertsons/meitem/goldenrecord/health/GoldenRecordHealthConfiguration.java",
                                      "source/src/main/java/com/albertsons/meitem/goldenrecord/health/MongoReadinessPing.java",
                                      "source/src/main/java/com/albertsons/meitem/goldenrecord/health/MongoReadinessProperties.java",
                                      "source/src/test/java/com/albertsons/meitem/goldenrecord/health/GoldenRecordDatabaseHealthIndicatorTest.java"],
        "superseded_full_text": K.SUPERSEDED_PLAN, "approved_by": K.APPROVER, "approved_at": K.APPROVED_AT,
    }


def amend_002(c, notes):
    t3 = L.target(c, "TGT-002-03")
    unit = L.final_unit("CHANGE-AA-002", "TGT-002-03")
    t3["proposed_implementation"]["illustrative_code"] = L.label(unit["code"], "java")
    t3["sme_amendment"] = sme_block("CHANGE-AA-002", "TGT-002-03",
        "The scan is submitted to the service's existing comparison pool (executor) instead of the named scan pool of the withdrawn executor change.",
        "computeUncached submitted to workExecutors.healthClaimsScan().")
    t10 = L.target(c, "TGT-002-10")
    t10["proposed_implementation"]["illustrative_code"] = L.edit(t10["proposed_implementation"]["illustrative_code"], C.TGT_002_10_EDITS, "TGT-002-10")
    t10["sme_amendment"] = {"amendment_id": K.A_DISP, "reason": "The test no longer builds the named pools of the withdrawn executor change; it uses and stops the service's existing comparison pool."}
    L.set_item(c["release_gates"], 2, "CHANGE-AA-012", None, notes, "release_gates")


def amend_003(c, notes):
    L.set_item(c["risks"], 1, "origin topics", "Topic tag values are the consumed topic names (today one compiled topic), so meter cardinality stays bounded.", notes, "risks")
    L.set_item(c["compatibility_considerations"], 4, "CHANGE-AA-012",
               "Merge guidance with the replay change no longer applies: the Human SME withdrew that change, so no other change rewrites these loops.", notes, "compatibility_considerations")


def amend_005(c, notes):
    r = c["risks"][1]
    old = r["mitigation"]
    assert "CHANGE-AA-014" in old
    r["mitigation"] = ("Shipping the seam with unset values changes nothing. The earlier gate that tied setting values to the change surfacing swallowed "
                       "comparison failures no longer applies because the Human SME withdrew that change; owners set values knowing that a bounded "
                       "comparison failure stays invisible in the comparison result.")
    notes.append({"field": "risks[1].mitigation", "superseded_text": old, "replacement": r["mitigation"]})
    L.set_item(c["release_gates"], 0, "CHANGE-AA-014",
               "Before any goldenrecord.mongo.client value is set in a deployment: values approved by the application and database owners, sized against the slowest legitimate server round trip per client and the request deadlines.",
               notes, "release_gates")
    L.set_field(c, "objective", "dedicated readiness client", c["objective"].replace(
        " as a shared utility for the dedicated readiness client.", " as a shared utility of both clients."), notes)
    L.set_item(c["compatibility_considerations"], 2, "dedicated readiness client",
               "The readiness check no longer uses a dedicated client: it is Spring Boot's built-in MongoDB contributor over the business templates, so these client bounds also bound the readiness check. MongoConnectionStrings stays the shared connection-string utility of both business clients.",
               notes, "compatibility_considerations")


def amend_011(c, notes):
    t9 = L.target(c, "TGT-011-09")
    old = t9["proposed_implementation"]["narrative_explanation"]
    t9["proposed_implementation"]["narrative_explanation"] = old.replace(
        " The save path behind this method is changed elsewhere for region ownership: keep that change and insert only these lines before the save.",
        " No other planned change edits the save path behind this method; insert only these lines before the save.")
    assert t9["proposed_implementation"]["narrative_explanation"] != old
    notes.append({"field": "proposed_implementations[TGT-011-09].narrative_explanation", "superseded_text": old,
                  "replacement": t9["proposed_implementation"]["narrative_explanation"]})
    t10 = L.target(c, "TGT-011-10")
    old = t10["proposed_implementation"]["narrative_explanation"]
    t10["proposed_implementation"]["narrative_explanation"] = old.replace(
        " This is a focused edit of a method whose transaction handling is changed elsewhere; keep that structure and add only the derived id and the duplicate-key branch.",
        " This is a focused edit of the existing method; add only the derived id and the duplicate-key branch.")
    assert t10["proposed_implementation"]["narrative_explanation"] != old
    notes.append({"field": "proposed_implementations[TGT-011-10].narrative_explanation", "superseded_text": old,
                  "replacement": t10["proposed_implementation"]["narrative_explanation"]})
    t10["proposed_implementation"]["illustrative_code"] = L.edit(t10["proposed_implementation"]["illustrative_code"], C.TGT_011_10_EDITS, "TGT-011-10")
    notes.append({"field": "proposed_implementations[TGT-011-10].illustrative_code", "superseded_text": "comments naming the edit-and-audit change structure",
                  "replacement": "comments describing the existing method"})


def amend_015(c, notes):
    t3 = L.target(c, "TGT-015-03")
    unit = L.final_unit("CHANGE-AA-015", "TGT-015-03")
    t3["proposed_implementation"]["illustrative_code"] = L.label(unit["code"], "yaml")
    t3["sme_amendment"] = sme_block("CHANGE-AA-015", "TGT-015-03",
        "goldenrecord.health is a new block whose only entry is attribute-mapping, because the readiness-check settings that shared the block were superseded.",
        "Comment stating that goldenrecord.health already holds the readiness-check settings.")
    L.set_item(c["risks"], 2, "CHANGE-AA-016",
               "The reload runs on the next access that reads the mapping. A cached response does not read it: while every mapping request is a cache hit (for example only GET /mapping/gr-ods-paths is called and its empty answer is cached), recovery of that endpoint waits for an uncached mapping use (the unique-attributes endpoint, a not yet cached UPC in the combined or ODS lookup). Mapping responses cached while the mapping was missing are cleared only after a reload succeeds. The attributeMappings health component and the availability gauge show the missing mapping meanwhile.",
               notes, "risks")
    L.set_item(c["risks"], 3, "CHANGE-AA-016",
               "A request that started reading the empty mapping before the reload finished can store its response after the caches were cleared; with Spring Boot's in-memory cache manager such an entry stays until the next clear.",
               notes, "risks")
    L.set_item(c["compatibility_considerations"], 4, "CHANGE-AA-016",
               "The cache names grOdsMappingPaths, combinedByUpc and odsDataByUpc are today's @Cacheable names in GoldenItemRecordController; if a later change renames one of them, MAPPING_RESPONSE_CACHES must follow. Clearing works with any CacheManager (today Spring Boot's in-memory manager).",
               notes, "compatibility_considerations")


def amend_017(c, notes):
    for tid in ("TGT-017-08", "TGT-017-09"):
        t = L.target(c, tid)
        unit = L.final_unit("CHANGE-AA-017", tid)
        lang = t["proposed_implementation"]["source_language"]
        t["proposed_implementation"]["illustrative_code"] = L.label(unit["code"], lang)
        t["proposed_implementation"]["narrative_explanation"] = unit["narrative"]
    L.target(c, "TGT-017-08")["sme_amendment"] = sme_block("CHANGE-AA-017", "TGT-017-08",
        "The seven-day item list stays the existing ConcurrentLinkedDeque and is trimmed with pollFirst after each poll; the 24h and 7-day counts stay in their separate deques.",
        "Trim of the RecordWindow item list introduced by the withdrawn replay-safe statistics change.")
    L.target(c, "TGT-017-09")["sme_amendment"] = sme_block("CHANGE-AA-017", "TGT-017-09",
        "The maximum is merged into the existing goldenrecord mapping instead of the goldenrecord.kafka origin-topics mapping of the withdrawn topic-binding change.",
        "Key added next to goldenrecord.kafka.origin-topics.")
    for tid, edits in (("TGT-017-11", C.TGT_017_11_EDITS), ("TGT-017-13", C.TGT_017_13_EDITS), ("TGT-017-14", C.TGT_017_14_EDITS)):
        t = L.target(c, tid)
        t["proposed_implementation"]["illustrative_code"] = L.edit(t["proposed_implementation"]["illustrative_code"], edits, tid)
        t["sme_amendment"] = {"amendment_id": K.A_DISP,
                              "reason": "The test no longer uses classes of withdrawn changes (named pools or origin-topic binding); it uses the service's existing pool or the compiled topic."}
    L.set_field(c, "proposed_behavior", "CHANGE-AA-016", c["proposed_behavior"].replace(
        " The Spring response caches and the service count and estimate caches are bounded by the cache change (CHANGE-AA-016).",
        " The Spring response caches and the service count and estimate caches stay unbounded: the cache change that bounded them was withdrawn by the Human SME, and this change adds no cache bound."), notes)


def amend_018(c, notes):
    for tid in ("TGT-018-03", "TGT-018-04"):
        t = L.target(c, tid)
        unit = L.final_unit("CHANGE-AA-018", tid)
        lang = t["proposed_implementation"]["source_language"]
        t["proposed_implementation"]["illustrative_code"] = L.label(unit["code"], lang)
        t["proposed_implementation"]["narrative_explanation"] = unit["narrative"]
    L.target(c, "TGT-018-03")["sme_amendment"] = sme_block("CHANGE-AA-018", "TGT-018-03",
        "goldenrecord.region.id (GOLDENRECORD_REGION_ID, blank default) is declared here, because the withdrawn region-ownership change no longer declares it.",
        "Configuration that reused the goldenrecord.region.id key of the withdrawn region-ownership change.")
    L.target(c, "TGT-018-04")["sme_amendment"] = sme_block("CHANGE-AA-018", "TGT-018-04",
        "The region tag reads goldenrecord.region.id directly with @Value and a blank default, trims it, and adds no tag when it is blank.",
        "Customizer that took the RegionIdentity bean of the withdrawn region-ownership change.")
    t11 = L.target(c, "TGT-018-11")
    t11["proposed_implementation"]["illustrative_code"] = C.TGT_018_11_CODE
    t11["proposed_implementation"]["narrative_explanation"] = C.TGT_018_11_NARRATIVE
    t11["sme_amendment"] = sme_block("CHANGE-AA-018", "TGT-018-11",
        "Test rewritten by Step 3C for the amended customizer signature (String region instead of RegionIdentity); the final report shows no test code.",
        "Test that built RegionIdentity values.", {"tests_written_by_step_3c": True})
    if "TGT-018-03" not in (c.get("configuration_changes") or []):
        pass


def amend_020(c, notes):
    for tid, (amd, reason) in K.TARGET_WITHDRAWALS.items():
        L.withdraw_target(c, tid, amd, reason)
    t5 = L.target(c, "TGT-020-05")
    t5["proposed_implementation"]["illustrative_code"] = L.edit(t5["proposed_implementation"]["illustrative_code"], C.TGT_020_05_EDITS, "TGT-020-05")
    t5["proposed_implementation"]["narrative_explanation"] = C.TGT_020_05_NARRATIVE
    t5["sme_amendment"] = {"amendment_id": K.A_DISP, "reason": "The harness no longer supplies the origin-topic setting of the withdrawn topic-binding change or the five settings of the superseded dedicated readiness check."}
    t7 = L.target(c, "TGT-020-07")
    t7["proposed_implementation"]["illustrative_code"] = L.edit(t7["proposed_implementation"]["illustrative_code"], [
        (" * One independent regional Kafka cluster. Two instances stand in for the clusters of two regions; a record written to\n"
         " * the other region's origin topic on this cluster plays the role of the mirrored copy.\n",
         " * One independent Kafka cluster for the container suites: it creates topics, publishes records that the statistics count,\n"
         " * and pauses or resumes the broker.\n", 1)], "TGT-020-07")
    old = t7["proposed_implementation"]["narrative_explanation"]
    t7["proposed_implementation"]["narrative_explanation"] = old.replace("shared by the three container suites", "shared by the container suites")
    assert t7["proposed_implementation"]["narrative_explanation"] != old
    notes.append({"field": "proposed_implementations[TGT-020-07]", "superseded_text": "fixture comment about two regional clusters and mirrored origin topics; 'three container suites'",
                  "replacement": "fixture comment without the withdrawn regional topic setup; 'container suites'"})
    t8 = L.target(c, "TGT-020-08")
    t8["proposed_implementation"]["illustrative_code"] = L.edit(t8["proposed_implementation"]["illustrative_code"], C.TGT_020_08_EDITS, "TGT-020-08")
    t8["proposed_implementation"]["narrative_explanation"] = C.TGT_020_08_NARRATIVE
    t8["depends_on_target_ids"] = ["TGT-020-07", "TGT-001-05", "TGT-008-01", "TGT-008-02", "TGT-008-03", "TGT-008-06"]
    for r in t8["cross_group_requires"]:
        if r["change_id"] == "CHANGE-AA-001":
            r["need"] = C.TGT_020_08_NEED_001
            r["resolved_target_ids"] = ["TGT-001-05"]
    t8["sme_amendment"] = {"amendment_id": K.A_CONT,
                           "reason": "Readiness now follows Spring Boot's MongoDB contributor (F-001 content amendment), which needs a selectable primary; the step-down case asserts liveness and recovery after the election instead of readiness staying 200, and the suite uses the compiled topic."}
    e8 = L.test_entry(c, "TGT-020-08")
    e8["description"] = ("Container suite: probes UP with a primary; golden record writes carry w: majority and wtimeout; a primary step-down keeps liveness "
                         "200, fails writes with a handled error, and the same process writes and reports ready again after the election; an unreachable "
                         "MongoDB withdraws readiness but not liveness, and readiness recovers without restart.")
    L.set_field(c, "objective", "regional Kafka clusters", c["objective"].replace(
        "Docker-based suites for MongoDB election and server-selection loss, two independent regional Kafka clusters, and multi-instance replay and restart.",
        "a Docker-based suite for MongoDB election and server-selection loss."), notes)
    L.set_field(c, "proposed_behavior", "origin topics", (
        "The test build keeps only the test libraries the starter brings plus the explicit JUnit Jupiter and Spring Security test declarations, and "
        "coverage covers the application again; code analysis covers all Java once the pipeline owners approve. A harness lists every setting "
        "application.yml requires without a default and supplies all of them for full-application tests, so no test depends on the build machine's "
        "environment or on application-test.yml. A context-level suite without Docker checks the shipped probe and shutdown settings: graceful shutdown "
        "with the 30-second phase, readiness 503 while refusing traffic and back to 200 without restart, liveness unaffected, readiness withdrawn before "
        "an in-flight request drains. A separate container test source set and containerTest task (Testcontainers with versions from the Spring Boot "
        "dependency management, a classpath without the src/test output, suites skipped without Docker and required on release runs) starts the real "
        "application against a TLS MongoDB replica set and a Kafka broker: readiness follows Spring Boot's MongoDB contributor and recovers without "
        "restart after an outage and an election, liveness stays independent of MongoDB, and golden record writes carry majority write concern with a "
        "write timeout."), notes)
    L.set_field(c, "operating_scenario_impact", "origin topics", (
        "Rule 006 target (Atlas Global Cluster, independent regional Kafka KAFKA-SCENARIO-006, AKS multi_active): the suites check the application "
        "side of the approved contracts that remain planned. These are readiness that follows the MongoDB health check and recovers without restart, "
        "liveness independent of MongoDB, majority writes with a bounded wait (Write durability row), Kafka outside the probes, and bounded drain on "
        "termination. They change no runtime behavior, topology, shard key or scenario. Zone-level global cluster behavior, regional Kafka cluster "
        "behavior and replay across instances are not tested after the Human SME amendments; deployed probes, termination grace (EG-G-001), mirroring "
        "and cross-region failover stay external evidence. No Db2 or SMTP transport behavior is tested; Db2 stays disabled and mail points at a closed "
        "loopback port."), notes)
    ac = c["acceptance_criteria"]
    L.set_item(ac, 9, "GlobalClusterZoneFailoverTest", None, notes, "acceptance_criteria")
    L.set_item(ac, 7, "RegionalKafkaClustersTest", None, notes, "acceptance_criteria")
    L.set_item(ac, 6, "GlobalClusterZoneFailoverTest",
               "On a Docker runner with both image properties, -PrequireContainerTests=true and the --tests filters of the container release gate, AtlasElectionReadinessTest executes (not skipped) and passes; without Docker the same command fails instead of passing.",
               notes, "acceptance_criteria")
    vc = c["validation_commands"]
    L.set_item(vc, len(vc) - 1, "RegionalKafkaClustersTest", None, notes, "validation_commands")
    rk = c["risks"]
    L.set_item(rk, 4, "CHANGE-AA-013",
               "TGT-020-08 depends on the readiness and write-concern contracts of CHANGE-AA-001 and CHANGE-AA-008; if a needed target is approval-gated, the suite waits with it, while the build targets, the harness and GracefulShutdownReadinessTest ship on their own.",
               notes, "risks")
    L.set_item(rk, 2, "GlobalClusterZoneFailoverTest",
               "A one-member replica set in a single-host connection shows driver recovery from an election and an outage, not multi-member topology discovery or zone-level global cluster behavior; the zone part of CFS-A-002 stays an evidence gap.",
               notes, "risks")
    L.set_item(rk, 1, "GlobalClusterZoneFailoverTest",
               "TlsMongoReplicaSet replaces the JVM's default SSLContext with one that trusts only the throw-away certificate. Run the container suites in their own JVM (containerTest) and do not add container tests that rely on the default SSL context for other TLS endpoints.",
               notes, "risks")
    L.set_item(rk, 0, "zone suite",
               "The container suites need Docker; without it they are skipped. A green ./gradlew test or check therefore says nothing about the election and outage cases; only a containerTest run with -PrequireContainerTests=true and the release gate's --tests filters counts for the release gate.",
               notes, "risks")
    cc = c["compatibility_considerations"]
    L.set_item(cc, 1, "zone failover suite", cc[1].replace(" (the zone failover suite is also skipped without its connection setting)", ""), notes, "compatibility_considerations")
    rg = c["release_gates"]
    L.set_item(rg, 3, "GlobalClusterZoneFailoverTest", None, notes, "release_gates")
    L.set_item(rg, 2, "CHANGE-AA-012", None, notes, "release_gates")
    L.set_item(rg, 1, "RegionalKafkaClustersTest",
               "./gradlew containerTest -PrequireContainerTests=true -PgoldenrecordTestMongoImage=$GOLDENRECORD_TEST_MONGO_IMAGE -PgoldenrecordTestKafkaImage=$GOLDENRECORD_TEST_KAFKA_IMAGE --tests '*RequiredSettingsTest' --tests '*AtlasElectionReadinessTest' passes on a Docker runner with the approved images, with AtlasElectionReadinessTest executed, before the readiness and write-concern recovery claims of CHANGE-AA-001 and CHANGE-AA-008 are accepted.",
               notes, "release_gates")
    L.set_item(c["open_questions"], 3, "GlobalClusterZoneFailoverTest", None, notes, "open_questions")
    for key in ("affected_files", "new_files"):
        withdrawn_paths = {L.target(c, t)["target"]["repository_path"] for t in K.TARGET_WITHDRAWALS}
        c[key] = [p for p in c[key] if p not in withdrawn_paths]


def amend_021(c, notes):
    t1 = L.target(c, "TGT-021-01")
    unit = L.final_unit("CHANGE-AA-021", "TGT-021-01")
    t1["proposed_implementation"]["illustrative_code"] = L.label(unit["code"], "java")
    t1["proposed_implementation"]["narrative_explanation"] = unit["narrative"]
    t1["sme_amendment"] = sme_block("CHANGE-AA-021", "TGT-021-01",
        "The conditional replace filters by _id and the whole stored document only; it no longer copies or filters by an owning region.",
        "Replace that kept the stored owningRegion and used it as the shard key prefix of the filter (withdrawn region-ownership change).")
    t7 = L.target(c, "TGT-021-07")
    t7["proposed_implementation"]["illustrative_code"] = C.TGT_021_07_CODE
    t7["proposed_implementation"]["narrative_explanation"] = C.TGT_021_07_NARRATIVE
    t7["sme_amendment"] = sme_block("CHANGE-AA-021", "TGT-021-07",
        "Test rewritten by Step 3C for the amended replace without an owning region; the final report shows no test code.",
        "Test that asserted the kept owning region and the owningRegion filter term.", {"tests_written_by_step_3c": True})
    L.set_field(c, "operating_scenario_impact", "owningRegion", (
        "Non-resiliency change with no Rule 006 scenario dependency. On the Atlas Global Cluster the conditional replace filters by _id and the whole "
        "stored document; findAndModify without the shard key on a sharded collection depends on the deployed server version; unique indexes on "
        "userprofiles are valid only while that collection is unsharded or when prefixed by its shard key (Uniqueness row). Kafka is not involved."), notes)


def amend_025(c, notes):
    L.set_item(c["compatibility_considerations"], 4, "CHANGE-AA-019",
               "The unresolved-placeholder checks (TGT-025-07..10) are approval-gated because they turn values that start the application today into startup failures without any regional defect behind them. The removal of the built-in host defaults was withdrawn by the Human SME, so those defaults stay as they are.",
               notes, "compatibility_considerations")


HANDLERS = {"CHANGE-AA-002": amend_002, "CHANGE-AA-003": amend_003, "CHANGE-AA-005": amend_005, "CHANGE-AA-011": amend_011,
            "CHANGE-AA-015": amend_015, "CHANGE-AA-017": amend_017, "CHANGE-AA-018": amend_018, "CHANGE-AA-020": amend_020,
            "CHANGE-AA-021": amend_021, "CHANGE-AA-025": amend_025}


def amend_all(changes):
    original = copy.deepcopy(changes)
    withdrawn_targets = {t["target_id"] for cid in K.WITHDRAWN for t in changes[cid]["proposed_implementations"]}
    withdrawn_targets |= set(K.TARGET_WITHDRAWALS)
    for cid in K.WITHDRAWN:
        L.withdraw_change(changes[cid])
    for cid in K.REPRIORITIZED:
        L.override_priority(changes[cid])
    amend_001(changes["CHANGE-AA-001"])
    notes = {}
    for cid, fn in HANDLERS.items():
        notes[cid] = []
        fn(changes[cid], notes[cid])
    for cid, c in changes.items():
        if cid in K.WITHDRAWN:
            continue
        L.cleanup_dependencies(c, withdrawn_targets - set(t["target_id"] for t in c["proposed_implementations"] if t["target_id"] in K.TARGET_WITHDRAWALS),
                               notes.get(cid) or [])
    L.recompute_required_by(changes)
    for cid, c in changes.items():
        if cid in K.WITHDRAWN:
            continue
        removed_rb = sorted(set(original[cid].get("required_by_change_ids") or []) - set(c["required_by_change_ids"]))
        if removed_rb:
            c.setdefault("sme_dependency_cleanup", {"amendment_id": K.A_DISP,
                                                    "reason": "Relations to changes or targets withdrawn by the Human SME no longer apply; the removed references are kept here as history.",
                                                    "removed_depends_on_change_ids": [], "removed_co_release_partner_change_ids": [], "removed_target_relations": []})
            c["sme_dependency_cleanup"]["removed_required_by_change_ids"] = removed_rb
        L.recompute_scope(c)
    return changes, original
