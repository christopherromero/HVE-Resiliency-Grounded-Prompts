<!-- markdownlint-disable-file -->
# Spring Boot Assessment Review: meitem-golden-rec-stats (Atlas Global Cluster and Independent Regional Kafka, KAFKA-SCENARIO-006)

* Authoritative Step 2 review for assessment run `meitem-golden-rec-stats-2026-11-12-001`, evaluated against the authoritative inventory `.copilot-tracking/research/2026-11-12/meitem-golden-rec-stats-research.md` (sha256 `8ed43e60a21561af3f6b58448a96662695fe9291982d68a55a53633a8028991f`).
* The approved target is active-active in westus2 and westus: MongoDB Atlas Global Cluster with owningRegion zone ownership and independent regional Kafka clusters with topic mirroring (Rule 006, consistent, architecture confirmation not required). Code is assessed against the target; the current active-standby baseline is context only.
* The application is a Spring Boot 3.4.13 servlet dashboard with two MongoDB clients and a MongoDB session store, raw kafka-clients consumers and an AdminClient (no producer), three RestClient dependencies, SMTP email reports and an optional read-only IBM Db2 query.
* Evaluates every control of the master standard and the five dependency standards listed by Step 1 (mongodb, confluent-kafka, http-client, jvm-runtime, aks-istio). No re-inventory, no source change, and no remediation priority.
* Result: 206 controls; 35 compliant, 72 non_compliant, 20 not_assessed, 79 not_applicable, 0 accepted_risk.
* Findings: 26 verified (17 critical, 8 high, 1 medium, 0 low); 20 resiliency and 6 non-resiliency. No conditional findings: the scenario is approved and consistent.
* No architecture conflict was recorded by Step 1. IBM Db2 and SMTP mail have no registry standard and stay governance gaps.
* User emphasis: see [Health and Probe Coverage Summary](#health-and-probe-coverage-summary).

## Review Metadata

```yaml
review_metadata:
  schema_version: '1.0'
  phase: assessment
  phase_order: '02'
  artifact_role: authoritative_assessment_review
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  run_date: '2026-11-12'
  task_slug: meitem-golden-rec-stats
  invocation: /02-findings runDate=2026-11-12 taskSlug=meitem-golden-rec-stats
  review_artifact: .copilot-tracking/reviews/2026-11-12/meitem-golden-rec-stats-research-review.md
  handoff_artifact: .copilot-tracking/reviews/handoffs/02-assessment-summary.yml
  generated_at: '2026-11-13T00:02:14Z'
  governing_prompt: prompts/02-generate-findings-from-hve-research.prompt.md
  wrapper_prompt: .github/prompts/02-findings.prompt.md
  repository_governance: .github/copilot-instructions.md
  repository_root: source
  application: 'meitem-golden-rec-stats (MSP Golden Record Dashboard): Spring Boot 3.4.13 servlet service with FreeMarker views, Java 17'
  evidence_path_convention: workspace-relative paths that include the source/ repository root, matching Step 1 evidence
  remediation_priority_assigned: false
  priority_authority: Step 3A (grounding/governance/remediation-prioritization.md)
  user_emphasis:
  - id: UE-001
    subject: Health checks and health probes
    handling: 'All 65 controls of the inventory Health Probe Control Catalog for Step 2 are listed in the Health and Probe Coverage Summary with outcome, inventory evidence, external gap and linked findings: 43 catalog controls carry their evaluated control status and 22 controls of standards that Step 1 did not activate or whose assessment domain is disabled are listed as not_applicable with the reason. Deployed probe wiring stays evidence gap EG-G-001 and is never a finding.'
  user_emphasis_authority: User emphasis directs coverage only; it does not override evidence or governance.
```

```yaml
assessment_execution:
  inventory_artifact: .copilot-tracking/research/2026-11-12/meitem-golden-rec-stats-research.md
  inventory_sha256: 8ed43e60a21561af3f6b58448a96662695fe9291982d68a55a53633a8028991f
  inventory_handoff: .copilot-tracking/research/handoffs/01-inventory-summary.yml
  composer_decisions: .copilot-tracking/research/subagents/2026-11-12/01-composer-decisions.md
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  inventory_agent: task-researcher
  evaluator_agent: task-reviewer
  model_used: Claude Opus 5.5 (copilot)
  subagents_used: []
  re_inventory_performed: false
  researcher_invoked_during_evaluation: false
  targeted_evidence_validation_performed: true
  targeted_evidence_validation_scope: Only files and line ranges cited by inventory evidence items were opened, with a small surrounding window, to confirm behavior already recorded by the inventory (consumer restart and deque handling, nested executor waits, token caching, health-claims error mapping, @Cacheable declarations, the publish base URL default and the credential lines that had to be redacted). The six cited @ConfigurationProperties classes were checked for @Validated. No dependency detection, module discovery or repository mapping was performed.
  targeted_evidence_validation_files:
  - source/build.gradle
  - source/create_test_user.py
  - source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/config/GoldenRecordPublishConfig.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaConnectionConfig.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/config/LegacyEgAuthConfig.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemDevPropertiesConfig.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemGoldenRecordPropertiesConfig.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2PropertiesConfig.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/PublishGoldenRecordController.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenItemRecord.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  - source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  - source/src/main/resources/application-local.yml.example
  - source/src/main/resources/application.yml
  - source/src/test/resources/application-test.yml
  framework_verification: 'S2-FWV-001: Spring Boot configuration metadata and ProbesCondition class constants were read from cached 3.4.12 and 3.5.4 jars in the local Maven cache to verify the probe, health-key, session-key and shutdown facts relied on here; this is framework semantics, not repository evidence.'
  source_code_modified: false
  standards_loaded:
  - id: master
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    class: master_standard
  - id: mongodb
    grounding_file: grounding/dependencies/springboot-mongodb.md
    class: dependency_standard
  - id: confluent-kafka
    grounding_file: grounding/dependencies/springboot-confluent-kafka.md
    class: dependency_standard
  - id: http-client
    grounding_file: grounding/dependencies/springboot-http-client.md
    class: dependency_standard
  - id: jvm-runtime
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    class: dependency_standard
  - id: aks-istio
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    class: dependency_standard
  assessment_domain_standards_loaded: []
  governance_read:
  - grounding/exclusions/pcf-code-assessment-exclusion.md
  - grounding/governance/resiliency-finding-qualification-policy.yml
  - grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  - grounding/governance/kafka-operating-scenario-policy.yml
  - grounding/governance/phase-handoff-schema.yml
  governance_referenced_through_step1_records:
  - grounding/governance/external-configuration-resolution-policy.yml
  - grounding/governance/cosmos-mongodb-variant-policy.yml
  - grounding/governance/shared-service-assessment-scope-schema.yml
  approved_context_and_design_contracts_read:
  - application-context/application-architecture-context.yml
  - application-context/assessment-scope-context.yml
  - application-context/designs/Atlas-design.md
  - application-context/designs/Kafka-design.md
  - application-context/designs/Processing-design.md
  governance_and_context_sha256:
    grounding/exclusions/pcf-code-assessment-exclusion.md: 475b9380c4a2397cf07362d7f02bc282c49f9e7aaef44651176243c15e816a5e
    grounding/governance/resiliency-finding-qualification-policy.yml: 86605bbd8185acf1f7f2f8c0c3b3bc8de9631697b47ca7f07f5e55e7dabdf798
    grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml: fb4a764254eabf9b08cd09e8d87ba64d0e1efdacc8ac9ecbabeb4e99c7ad34aa
    grounding/governance/kafka-operating-scenario-policy.yml: f7e1524055f46d3203226bab7c8e5aad9ef84da09e98c7ee9241d2b8c73ba3c8
    grounding/governance/phase-handoff-schema.yml: 5cf2c9aee5a1d2f483cf8762df24bbde91c94fa86585507da8de6a08260d76ae
    grounding/governance/external-configuration-resolution-policy.yml: f6a1ad2947933f35ba4b36915d3e7af457d6e1001a6455f638867984bfff20b4
    grounding/governance/cosmos-mongodb-variant-policy.yml: 4d11a62b87d0c7ba1d566f00bb2f9fd9bb6a1cb9c9f569f7dea44ca5d1970ff3
    grounding/governance/shared-service-assessment-scope-schema.yml: 9f96c76157917adf72659123d4ab7d6296a5e42d32b802d60f0c4e422d90fd1b
    application-context/application-architecture-context.yml: 2a259b854c76c7698e0b0dbbc4431d8ca4d693227ca98c72eb57a2ea6cebad64
    application-context/assessment-scope-context.yml: 1e4abddf7f1cd35cc3e3ae0709c776e543285d62fdec27ae266989b7f2e4c209
    application-context/designs/Atlas-design.md: 3bed1d14782e811345e97910041ace2c21aab28f851d2bc0dce024df5d1efa7a
    application-context/designs/Kafka-design.md: d5d748d9897b25a7d264ce3d1fb00a8a78c81ddbe428f8272287b6e8adccb02a
    application-context/designs/Processing-design.md: 3f6ed42ddf53d924fca6777ab8ed5f254ff3c5dacc9a88611a9d5685de471e32
  source_snapshot_check:
    method: Step 1 fingerprint_method (sha256 manifest over source/, OrdinalIgnoreCase order, Step 1 exclusions)
    before_evaluation:
      manifest_sha256: 8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      file_count: 136
      total_bytes: 50359531
    after_evaluation: recorded in the handoff validation (snapshot_integrity)
```

### Repository Evidence Contract

```yaml
repository_evidence_contract:
  source: prompts/02-generate-findings-from-hve-research.prompt.md (Mandatory repository evidence contract)
  required_fields:
  - evidence_id
  - repository_path
  - symbol
  - source_language
  - evidence_origin
  - assessment_snapshot
  - source_fingerprint
  - original_line_range
  - evidence_purpose
  - original_source_excerpt
  additional_fields:
  - inventory_evidence_ref (the Step 1 evidence item the range comes from)
  - redaction_applied
  - redaction_mode and redaction_note when redacted
  evidence_id_format: 'EV-F-NNN-NN: finding F-NNN, item NN. These IDs are distinct from Step 1 topic-F evidence IDs (EV-F-NNN), which appear only in inventory_evidence_ref and rationale text.'
  locator_precedence:
  - repository_path
  - symbol
  - original_source_excerpt
  - source_fingerprint
  - assessment_snapshot
  - original_line_range
  excerpt_encoding: YAML double-quoted scalar; the decoded value equals the exact UTF-8 source bytes from the first byte of start_line to the end of end_line, excluding the final line terminator, preserving CRLF, tabs and indentation
  fingerprint: sha256 of the exact UTF-8 excerpt (fingerprint_scope exact_excerpt), or of the redacted excerpt (fingerprint_scope redacted_excerpt) for the four credential-bearing items
  line_ranges: Taken from the Step 1 evidence item without change, re-sliced from the assessed snapshot bytes split on LF (status exact); advisory navigation metadata only (line_numbers_authoritative false)
  redaction: EV-F-022-01 to EV-F-022-04 replace credential values (passwords, usernames and hosts in example, utility and test configuration, and the Spring Security password default) with [REDACTED] before hashing; every other item is an exact excerpt with redaction_applied false. No email address or credential literal appears in the review.
  evidence_origin: repository_owned on every item; no config_server_local_equivalent evidence exists (no external configuration source declared)
  context_evidence: Approved architecture context and design contracts are cited by inventory evidence ID or contract row in rationale and risk text only; they are never copied into repository_evidence.
  immutability: Immutable authoritative input for Steps 3A and 3B
```

### Standards Loaded

| Standard | Grounding file | Version | Activation route | Signal | Mode | Controls |
|----------|----------------|---------|------------------|--------|------|----------|
| master | `grounding/master/springboot-aks-active-active-master.md` | 4.0.0 | baseline_master | not_applicable | full | 86 |
| mongodb | `grounding/dependencies/springboot-mongodb.md` | 1.1.0 | production_dependency | production_code_evidence | full | 21 |
| confluent-kafka | `grounding/dependencies/springboot-confluent-kafka.md` | 3.2.0 | production_dependency | production_code_evidence | full | 47 |
| http-client | `grounding/dependencies/springboot-http-client.md` | 2.2.0 | production_dependency | production_code_evidence | full | 12 |
| jvm-runtime | `grounding/dependencies/jvm-runtime-resiliency.md` | 1.1.0 | production_dependency | repository_pattern_evidence | full | 22 |
| aks-istio | `grounding/dependencies/springboot-aks-istio.md` | 2.2.0 | approved_target_platform_capability | architecture_declared_capability | repository_verifiable_controls_only | 18 |

```yaml
standards_loaded:
- id: master
  standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
  class: master_standard
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  version: 4.0.0
  version_basis: front-matter version
  sha256: 95af24d103115b45b37e80ea3af07ff4aa8c460db272dff62c9f4087566c0e63
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  controls_evaluated: 86
  catalog_basis: front matter controls
- id: mongodb
  standard_id: SPRINGBOOT-MONGODB
  class: dependency_standard
  grounding_file: grounding/dependencies/springboot-mongodb.md
  version: 1.1.0
  version_basis: front-matter version
  sha256: 44831791671e234c6c2f6a93b160dd4f14ad29859f2fe0551de5c6468dc1094f
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  controls_evaluated: 21
  catalog_basis: front matter controls
- id: confluent-kafka
  standard_id: confluent-kafka
  class: dependency_standard
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  version: 3.2.0
  version_basis: front matter has no version key; schema_version recorded
  sha256: ca73b26381b56e6bd3ed5d560f42746e36777bc3903d4e954432500ee268d789
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  controls_evaluated: 47
  catalog_basis: front matter controls plus body-only control headings
- id: http-client
  standard_id: SPRINGBOOT-HTTP-CLIENT
  class: dependency_standard
  grounding_file: grounding/dependencies/springboot-http-client.md
  version: 2.2.0
  version_basis: front-matter version
  sha256: e4541f3cc4211dc00db46252f9312acbe3237cd5a3d7abd526f3dc317f33dd00
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  controls_evaluated: 12
  catalog_basis: front matter controls
- id: jvm-runtime
  standard_id: JVM-RUNTIME-RESILIENCY
  class: dependency_standard
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  version: 1.1.0
  version_basis: front-matter version
  sha256: c3a26ad19ed86b98e2484800dae53f0bedc395b25e923f7ad3123200ee79a00b
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  controls_evaluated: 22
  catalog_basis: front matter controls
- id: aks-istio
  standard_id: aks-istio
  class: dependency_standard
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  version: 2.2.0
  version_basis: front matter has no version key; schema_version recorded
  sha256: a5d45ed3214984f9d4173708d5551a3568f39f577f1a28b466c16a653749acf0
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  controls_evaluated: 18
  catalog_basis: front matter controls
assessment_domain_standards_loaded: []
standards_not_loaded_note: Only the baseline master and the Step 1 Dependency Standards to Load were loaded. ibm-db2 and smtp-mail have no registry entry (dependency_standard_gaps); no substitute standard was loaded. Standards that Step 1 did not activate (for example appgateway-glb, apim, keyvault, storage-blob) and the disabled assessment-domain standards were not loaded.
```

## Operating Model and Scenario Evaluation

Step 1 resolved KAFKA-SCENARIO-006 (independent_regional_active_active, approved application context 1.0.0, consistent) and a consistent Atlas Global Cluster pairing with both mongodb and confluent-kafka in scope. Neither is recalculated here. Common Kafka controls, the active-active family and the three joint controls were evaluated; KAFKA-AS, KAFKA-DI and KAFKA-DSE-AA controls and KAFKA-AA-005 and MONGO-012 are not_applicable. The approved Atlas, Kafka and Processing design contracts (#contract rows) establish target requirements; repository contradictions of those rows are findings, and missing deployed topology is an evidence gap.

Kafka use is consumer and admin only: two raw KafkaConsumer threads per instance assign every partition of the literal topic MEITEM-GOLDEN-RECORD, seek by timestamp, commit nothing and keep counts in memory; HTTP endpoints read those counts, scan the topic on demand or query offsets through the AdminClient. Producer, offset-completion and state-ownership controls are therefore not_applicable, while replay safety, topic binding and consumer observability are evaluated.

| Control | Title | Status | Findings |
|---------|-------|--------|----------|
| KAFKA-001 | Bootstrap, schema, and registry endpoints are deployment-injected for the selected Kafka scenario | compliant | none |
| KAFKA-002 | Producer durability settings are explicit and approved | not_applicable | none |
| KAFKA-003 | Consumers are idempotent and tolerate replay and rebalance | non_compliant | F-012 |
| KAFKA-004 | Offset commit aligns with business transaction completion | not_applicable | none |
| KAFKA-005 | Timeouts, reconnect, and backoff settings are bounded | compliant | none |
| KAFKA-006 | Poison records have finite handling and quarantine | compliant | none |
| KAFKA-007 | Critical client and processor state has scenario-aware readiness and telemetry behavior | non_compliant | F-003 |
| KAFKA-008 | Tests cover duplicate, replay, rebalance, broker loss, schema failure, recovery, and the selected operating scenario | non_compliant | F-020 |
| KAFKA-009 | Selected Kafka operating scenario is explicit and evidence-backed | compliant | none |
| KAFKA-010 | Kafka processing role aligns with authoritative state ownership | not_applicable | none |
| KAFKA-011 | Topic, key, schema, group, and event identity are portable across regions | non_compliant | F-013 |
| KAFKA-012 | Scenario and regional role changes do not require rebuilding the application | non_compliant | F-013 |
| KAFKA-AA-001 | Regional clients use their local independent Kafka cluster | compliant | none |
| KAFKA-AA-002 | Cross-cluster duplicate processing is safe | compliant | none |
| KAFKA-AA-003 | Ordering assumptions are scoped explicitly | compliant | none |
| KAFKA-AA-004 | Regional production and consumption remain locally autonomous | compliant | none |
| KAFKA-AA-005 | Kafka replay and Cosmos multi-write behavior are jointly safe | not_applicable | none |
| KAFKA-AA-006 | Active-active tests exercise both independent clusters | non_compliant | F-020 |
| KAFKA-AA-007 | Active-active topic availability exists in both regions | not_assessed (KINF) | none |
| KAFKA-AA-008 | Regional failover does not depend on manual topic recreation | not_assessed (KINF) | none |
| KAFKA-ATLAS-001 | Atlas completion and Kafka progress have an approved recovery boundary | not_applicable | none |
| KAFKA-ATLAS-002 | Regional topic ownership and mirroring preserve writable paths and lineage | non_compliant | F-013 |
| KAFKA-ATLAS-003 | Joint recovery tests cover Atlas elections and independent Kafka clusters | non_compliant | F-020 |
| APP-KAFKA-001 | Consumer startup is region-role controlled | compliant | none |
| APP-KAFKA-004 | Consumer lag and assignment are observable | non_compliant | F-003 |
| MONGO-002 | Write concern matches durability requirements | non_compliant | F-008 |
| MONGO-003 | Read preference and read concern match the regional model | non_compliant | F-008 |
| MONGO-004 | Read-your-writes assumptions survive the regional model | non_compliant | F-008 |
| MONGO-011 | Shard key and unique constraints support the regional write model | non_compliant | F-009 |
| MONGO-014 | Critical MongoDB failure affects readiness but not liveness | non_compliant | F-001 |
| MONGO-015 | Driver reconnect and topology discovery recover without restart | compliant | none |
| APP-WORKLOAD-001 | Workload failover model matches its execution model | compliant | none |
| APP-AA-010 | Application state is region independent | non_compliant | F-012 |
| AKS-ISTIO-005 | Workload execution model determines regional failover behavior | compliant | none |

## Architecture Conflicts and Dependency Standard Gaps

Step 1 recorded no architecture conflict: IBM Db2 is read-only and optional as the context describes, MongoDB is the declared authoritative state, and Kafka is consumer-only as declared. No scenario-specific control was blocked. The open architecture question of whether the MEITEM source database belongs to the approved Global Cluster target (EG-C-009) is routed as S2-FU-003 and the affected sub-criteria are not_assessed.

IBM Db2 (conditional on simsdb2.enabled) and SMTP mail are confirmed network-reached dependencies without a registry entry. No substitute standard was loaded. Their observed facts are recorded as S2-OBS-003, master-control sub-criteria that would need their dependency rules are not_assessed, and the gaps are routed to governance as S2-FU-002.

## Health and Probe Coverage Summary

All 65 controls of the inventory Health Probe Control Catalog for Step 2 are listed with outcome, inventory evidence, external gap and linked findings. The 43 catalog controls of loaded standards carry their evaluated control status; the 22 controls of standards that Step 1 did not activate or whose assessment domain is disabled are not_applicable with the reason. Detailed rationale and sub-criteria are in the control records under 1.4. Deployed Helm and AKS probe settings are externally owned and appear only as evidence gaps (EG-G-001), never as findings.

| Outcome | Health controls |
|---------|-----------------|
| compliant | 11 |
| non_compliant | 18 |
| not_assessed | 4 |
| not_applicable | 32 |
| accepted_risk | 0 |
| **Total** | 65 |

| Catalog ID | Control | Aspect | Outcome | Evidence | External gap | Findings |
|------------|---------|--------|---------|----------|--------------|----------|
| HC-G-001 | APP-AA-007 | readiness | non_compliant | EV-G-018, EV-G-015, EV-G-024, EV-G-026, EV-G-031 | EG-G-001, EG-G-002 | F-001 |
| HC-G-002 | APP-AA-008 | liveness | compliant | EV-G-018, EV-G-015 | EG-G-001 | none |
| HC-G-003 | APP-AA-009 | dependency_health | non_compliant | EV-G-016, EV-G-024, EV-G-026, EV-G-013, EV-G-031 | EG-G-002 | F-001 |
| HC-G-004 | APP-AA-013 | startup | compliant | EV-G-025, EV-G-027, EV-G-028, EV-G-029, EV-G-030, EV-G-039 | EG-G-002 | none |
| HC-G-005 | APP-AA-017 | graceful_shutdown | non_compliant | EV-G-019, EV-G-041, EV-G-040, EV-G-065 | EG-G-001 | F-002 |
| HC-G-006 | APP-AA-018 | other | non_compliant | EV-G-010, EV-G-021 | none | F-020 |
| HC-G-007 | APP-DISC-002 | readiness | not_applicable | none | none | none |
| HC-G-008 | APP-ACT-001 | health_exposure | compliant | EV-G-015, EV-G-017, EV-G-009 | EG-G-004 | none |
| HC-G-009 | APP-ACT-002 | health_exposure | not_applicable | EV-G-055, EV-G-056, EV-G-015 | EG-G-004 | none |
| HC-G-010 | APP-ACT-003 | health_exposure | compliant | EV-G-016, EV-G-018, EV-G-020 | none | none |
| HC-G-011 | APP-HTTP-001 | dependency_health | non_compliant | EV-G-056, EV-G-024, EV-G-026 | none | F-007 |
| HC-G-012 | APP-HTTP-005 | traffic_eligibility | compliant | EV-G-018, EV-G-060, EV-G-061, EV-G-062 | EG-E-003 | none |
| HC-G-013 | APP-CACHE-005 | startup | compliant | EV-G-030, EV-G-047 | none | none |
| HC-G-014 | APP-HEALTH-001 | readiness | not_applicable | EV-G-018, EV-G-019 | none | none |
| HC-G-015 | APP-HEALTH-002 | dependency_health | not_applicable | EV-G-047, EV-G-044 | none | none |
| HC-G-016 | APP-OBS-002 | other | non_compliant | EV-G-043, EV-G-047 | none | F-003 |
| HC-G-017 | APP-PROC-001 | other | not_applicable | EV-G-039, EV-G-040 | EG-G-003 | none |
| HC-G-018 | JVM-010 | graceful_shutdown | non_compliant | EV-G-049, EV-G-053, EV-G-040, EV-G-030 | none | F-007 |
| HC-G-019 | JVM-014 | startup | not_assessed (PRB) | EV-G-028, EV-G-029, EV-G-030, EV-G-039 | EG-G-001 | none |
| HC-G-020 | JVM-015 | graceful_shutdown | not_assessed (DIS) | EV-G-019 | EG-G-003 | none |
| HC-G-021 | JVM-016 | graceful_shutdown | non_compliant | EV-G-018, EV-G-019, EV-G-065 | EG-G-001 | F-002 |
| HC-G-022 | JVM-017 | graceful_shutdown | compliant | EV-G-039, EV-G-041, EV-G-044, EV-G-045, EV-G-048 | none | none |
| HC-G-023 | JVM-018 | graceful_shutdown | compliant | EV-G-041 | none | none |
| HC-G-024 | JVM-019 | graceful_shutdown | non_compliant | EV-G-041, EV-G-048 | none | F-011 |
| HC-G-025 | JVM-020 | other | compliant | EV-G-015, EV-G-009 | none | none |
| HC-G-026 | JVM-021 | graceful_shutdown | not_assessed (PRB) | EV-G-019 | EG-G-001 | none |
| HC-G-027 | JVM-022 | other | not_applicable | EV-G-010 | none | none |
| HC-G-028 | AKS-ISTIO-001 | readiness | non_compliant | EV-G-018, EV-G-015, EV-G-011 | EG-G-001 | F-001 |
| HC-G-029 | AKS-ISTIO-002 | startup | compliant | EV-G-028, EV-G-029, EV-G-030, EV-G-039 | EG-G-001 | none |
| HC-G-030 | AKS-ISTIO-003 | dependency_health | non_compliant | EV-G-024, EV-G-026, EV-G-013, EV-G-058 | none | F-001 |
| HC-G-031 | AKS-ISTIO-004 | other | not_applicable | EV-G-039 | EG-G-004 | none |
| HC-G-032 | AKS-ISTIO-011 | graceful_shutdown | not_assessed (INT) | EV-G-066 | EG-G-004 | none |
| HC-G-033 | AKS-ISTIO-012 | graceful_shutdown | non_compliant | EV-G-019, EV-G-041, EV-G-065 | EG-G-001 | F-002 |
| HC-G-034 | AKS-ISTIO-013 | other | non_compliant | EV-G-017 | none | F-018 |
| HC-G-035 | AKS-ISTIO-014 | other | non_compliant | EV-G-047, EV-G-043 | none | F-003 |
| HC-G-036 | AKS-ISTIO-018 | other | non_compliant | EV-G-010 | none | F-020 |
| HC-G-037 | MONGO-014 | dependency_health | non_compliant | EV-G-018, EV-G-024, EV-G-026, EV-G-012 | EG-G-002 | F-001 |
| HC-G-038 | KAFKA-007 | dependency_health | non_compliant | EV-G-005, EV-G-039, EV-G-047, EV-G-044 | none | F-003 |
| HC-G-039 | KAFKA-AA-004 | dependency_health | compliant | EV-G-018, EV-G-048 | EG-D-001 | none |
| HC-G-040 | KAFKA-AS-008 | other | not_applicable | EV-G-018 | none | none |
| HC-G-041 | KAFKA-DI-011 | other | not_applicable | EV-G-047 | none | none |
| HC-G-042 | HTTP-002 | other | non_compliant | EV-G-049, EV-G-053 | none | F-007 |
| HC-G-043 | HTTP-009 | dependency_health | not_applicable | EV-G-060, EV-G-061, EV-G-062, EV-G-018 | EG-E-003 | none |
| HC-G-044 | GLB-001 | readiness | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-045 | GLB-002 | readiness | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-046 | GLB-003 | liveness | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-047 | GLB-004 | dependency_health | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-048 | GLB-007 | graceful_shutdown | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-049 | GLB-008 | other | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-050 | GLB-009 | startup | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-051 | GLB-011 | graceful_shutdown | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-052 | GLB-012 | health_exposure | not_applicable (standard_not_activated) | none | EG-G-004, EG-E-003 | none |
| HC-G-053 | GLB-017 | health_exposure | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-054 | GLB-018 | traffic_eligibility | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-055 | APIM-007 | dependency_health | not_applicable (standard_not_activated) | none | EG-E-003 | none |
| HC-G-056 | KV-006 | dependency_health | not_applicable (standard_not_activated) | none | EG-B-005 | none |
| HC-G-057 | KV-014 | dependency_health | not_applicable (standard_not_activated) | none | EG-B-005 | none |
| HC-G-058 | K8S-DEPLOY-001 | readiness | not_applicable (assessment_domain_disabled) | none | EG-G-001 | none |
| HC-G-059 | K8S-DEPLOY-002 | liveness | not_applicable (assessment_domain_disabled) | none | EG-G-001 | none |
| HC-G-060 | K8S-DEPLOY-003 | startup | not_applicable (assessment_domain_disabled) | none | EG-G-001 | none |
| HC-G-061 | K8S-DEPLOY-004 | graceful_shutdown | not_applicable (assessment_domain_disabled) | none | EG-G-001 | none |
| HC-G-062 | HK-004 | other | not_applicable (assessment_domain_disabled) | none | none | none |
| HC-G-063 | HK-005 | other | not_applicable (assessment_domain_disabled) | none | none | none |
| HC-G-064 | HK-011 | readiness | not_applicable (assessment_domain_disabled) | none | EG-G-001 | none |
| HC-G-065 | BUILD-008 | other | not_applicable (assessment_domain_disabled) | none | EG-G-003 | none |

### Coverage by Health Aspect

| Aspect | Result | Controls | Findings |
|--------|--------|----------|----------|
| liveness group | The liveness group contains only livenessState; no dependency participates and the health-like business endpoints check nothing. Compliant at repository level; whether a deployed liveness probe targets the aggregate endpoint is external (EG-G-001). | APP-AA-008, AKS-ISTIO-001, MONGO-014 | none |
| readiness group and dependency participation | The readiness group contains only readinessState. Mongo (both templates), mail and db (when simsdb2.enabled) are aggregate-only; Kafka, the AdminClient and the three RestClient targets have no indicator. The approved Atlas Readiness row requires readiness to follow MongoDB server selection, so readiness stays UP on MongoDB loss. Keeping Kafka and outbound HTTP out of readiness is correct for this scenario. | APP-AA-007, MONGO-014, AKS-ISTIO-001, AKS-ISTIO-003, APP-AA-009, KAFKA-007, KAFKA-AA-004, HTTP-009, APP-HTTP-005, APP-HEALTH-001 | F-001 |
| probe enablement and health keys | Probes exist only through the deprecated alias management.health.probes.enabled (still read by ProbesCondition in 3.4.12 and 3.5.4). management.endpoints.health.show-details, diskspace.enabled and status.http-mapping are not Boot properties, so details stay hidden and DOWN and OUT_OF_SERVICE map to 503 by default; the declared values never apply. | APP-CONF-013, APP-ACT-003 | F-025 |
| health check bounds | Aggregate checks run on request threads with no health timeout or cache. The mongo check is bounded only by driver defaults (30 s server selection, unbounded socket read); mail uses the explicit 5 s timeouts; db opens a new DriverManagerDataSource connection per check with no login timeout (registry gap, not assessed). | APP-AA-009, MONGO-014, MONGO-006, APP-HTTP-001, HTTP-002 | F-001, F-005, F-007 |
| startup and readiness gating | The two audit-collection ApplicationRunners finish before ACCEPTING_TRAFFIC; the warm-up thread and Kafka catch-up do not gate readiness; there is no startup group. Startup tolerates MongoDB unavailability, but the attribute mapping loaded at bean construction is not reloaded after a startup failure. Startup-probe budget is external. | APP-AA-013, AKS-ISTIO-002, JVM-014, APP-CACHE-005, APP-AA-014 | F-015 |
| shutdown and readiness withdrawal | Graceful shutdown with a 30 s phase applies by default and readiness is withdrawn at context close, but request work of up to 30 minutes, 1000-message SMTP batches and seven-day topic scans exceed the phase with no termination behavior. The @PreDestroy hook only clears a flag; background work is read-only. Termination grace and entrypoint signal delivery are external. | JVM-016, APP-AA-017, AKS-ISTIO-012, JVM-017, JVM-018, JVM-019, JVM-015, JVM-021 | F-002, F-011 |
| management endpoint exposure | health, info, metrics and prometheus are exposed under /management on port 8080 and are permitAll; no sensitive endpoint is exposed and health details are hidden. Ingress reachability of management paths is external (EG-G-004). | APP-ACT-001, APP-ACT-002, APP-ACT-003 | none |
| processing health and observability | Kafka consumer failure, lag and post-catch-up staleness produce no health, metric or log signal, and cacheFresh stays true; telemetry has no region identity or correlation. JVM baseline meters exist through the metrics endpoint, but prometheus has no registry. | KAFKA-007, APP-KAFKA-004, APP-OBS-002, AKS-ISTIO-014, APP-AA-016, APP-HEALTH-002, JVM-020, AKS-ISTIO-013 | F-003, F-018 |
| health-like business endpoints | GET /api/v1/golden-records/health returns a static UP map, GET /test a constant string and GET /api/v1/division-expansion/status only bean presence; none checks a dependency (S2-OBS-002). The health-claims services are business nutrition data, not application health. | APP-AA-008, AKS-ISTIO-003 | none |
| health tests | The repository has no Java test class, so no readiness transition, shutdown or recovery behavior is tested. | APP-AA-018, AKS-ISTIO-018, JVM-022 | F-020 |
| controls of standards not loaded | appgateway-glb, apim and keyvault were not activated (approved scope out_of_scope or no client found), and kubernetes-deployment-resiliency, helm-kustomize-resiliency and container-build-resiliency belong to disabled assessment domains. Their 22 health controls are listed as not_applicable with the reason; deployed probe and termination settings remain EG-G-001. | catalog rows HC-G-044 to HC-G-065 | none |

### Effective Probe and Shutdown Behavior

```yaml
effective_probe_behavior:
  record_id: S2-HEALTH-001
  framework_version: Spring Boot 3.4.13 plugin (EV-G-001); actuator managed by the plugin BOM (EV-G-002); 3.4.13 jars not cached, key facts verified in 3.4.12 and 3.5.4 metadata (S2-FWV-001, LM-G-001, UNC-G-001)
  endpoints:
    context_path: /msp-golden-record
    base_path: /management
    port: 8080 (no management.server.port)
    exposed:
    - health
    - info
    - metrics
    - prometheus (no registry, LM-G-027)
    aggregate_health_path: /msp-golden-record/management/health (derived)
    liveness_probe_path: /msp-golden-record/management/health/liveness (derived)
    readiness_probe_path: /msp-golden-record/management/health/readiness (derived)
    startup_group: absent (Boot defines none)
    additional_probe_paths: absent (add-additional-paths default false)
  probes_enabled: true through the deprecated alias management.health.probes.enabled, read by ProbesCondition in 3.4.12 and 3.5.4 (S2-FWV-001); the replacement key is absent
  liveness_group_members:
  - livenessState
  readiness_group_members:
  - readinessState
  aggregate_only_contributors:
  - ping
  - mongo (meitemGoldenrecordMongoTemplate, meitemDevMongoTemplate)
  - mail
  - db (only when simsdb2.enabled is true)
  disabled_contributors:
  - diskSpace (management.health.diskspace.enabled false)
  no_contributor:
  - Kafka consumers and AdminClient
  - GoldenRecord publish API
  - Legacy EG token and enriched-attributes endpoints
  - Spring Session store (shares the golden record client, UNC-G-003)
  custom_health_indicators: none
  availability_events_published_by_application: none
  show_details_effective: never (declared always under the unbound management.endpoints.health prefix)
  status_http_mapping_effective: 'framework default: DOWN and OUT_OF_SERVICE 503, others 200 (declared mapping never binds)'
  shutdown:
    server.shutdown: graceful (Boot 3.4 default; key not set)
    spring.lifecycle.timeout-per-shutdown-phase: 30s (default; key not set)
    readiness_on_shutdown: REFUSING_TRAFFIC at servlet context close, before graceful web server shutdown (LM-G-022, LM-G-023)
    long_running_requests: health-claims count waits up to 30 minutes, CSV email requests loop up to 1000 sends, debug requests scan seven days of the topic; none checks for shutdown (F-002)
    kafka_consumers: '@PreDestroy clears a flag only; daemon threads are not woken or joined; nothing is committed (S2-OBS-005)'
    executors: hc-diff-worker pool never shut down (read-only work); per-call ForkJoinPool shut down after each call
  security_on_probe_paths:
    spring_security: /management/** permitAll (EV-G-055)
    session_filter: SessionAuthenticationFilter calls getSession(false); a probe without a session cookie is expected to cause no session store read (UNC-G-002)
  repository_probe_definitions: none (no repository-owned Kubernetes manifest, Helm chart or Kustomize overlay; Dockerfile in the disabled container_build domain)
  health_tests: none (no Java test class)
  external_evidence_required:
  - EG-G-001 deployed liveness, readiness and startup probes, terminationGracePeriodSeconds and preStop per region
  - EG-G-002 SIMS_DB2_ENABLED and MAIL_SMTP_HOST values, and MongoDB values that bound the mongo check
  - EG-G-003 container entrypoint and SIGTERM delivery
  - EG-G-004 ingress and mesh reachability of management paths
```

```yaml
health_probe_coverage:
- catalog_id: HC-G-001
  control_id: APP-AA-007
  standard: master
  health_aspect: readiness
  secondary_aspects:
  - dependency_health
  title: Critical regional dependency failure affects readiness
  severity: critical
  standard_load_status: baseline_master
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-001
  inventory_evidence_refs:
  - EV-G-018
  - EV-G-015
  - EV-G-024
  - EV-G-026
  - EV-G-031
  external_gaps:
  - EG-G-001
  - EG-G-002
  sub_criteria_status:
  - sub_criterion: deployed readiness probe path
    status: not_assessed
  - sub_criterion: mail and Db2 participation
    status: not_assessed
- catalog_id: HC-G-002
  control_id: APP-AA-008
  standard: master
  health_aspect: liveness
  secondary_aspects: []
  title: Liveness excludes external dependencies
  severity: critical
  standard_load_status: baseline_master
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-018
  - EV-G-015
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: deployed liveness probe path
    status: not_assessed
- catalog_id: HC-G-003
  control_id: APP-AA-009
  standard: master
  health_aspect: dependency_health
  secondary_aspects:
  - health_exposure
  title: Health checks are bounded and representative
  severity: high
  standard_load_status: baseline_master
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-001
  inventory_evidence_refs:
  - EV-G-016
  - EV-G-024
  - EV-G-026
  - EV-G-013
  - EV-G-031
  external_gaps:
  - EG-G-002
  sub_criteria_status:
  - sub_criterion: Db2 contributor bound
    status: not_assessed
  - sub_criterion: mail contributor bound
    status: not_assessed
- catalog_id: HC-G-004
  control_id: APP-AA-013
  standard: master
  health_aspect: startup
  secondary_aspects:
  - dependency_health
  title: Startup tolerates temporary dependency unavailability
  severity: high
  standard_load_status: baseline_master
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-025
  - EV-G-027
  - EV-G-028
  - EV-G-029
  - EV-G-030
  - EV-G-039
  external_gaps:
  - EG-G-002
  sub_criteria_status:
  - sub_criterion: recovery of state loaded during a startup outage
    status: non_compliant
- catalog_id: HC-G-005
  control_id: APP-AA-017
  standard: master
  health_aspect: graceful_shutdown
  secondary_aspects:
  - traffic_eligibility
  - readiness
  title: Graceful shutdown and traffic draining are implemented
  severity: high
  standard_load_status: baseline_master
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-002
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-041
  - EV-G-040
  - EV-G-065
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: readiness withdrawal at context close
    status: compliant
  - sub_criterion: terminationGracePeriodSeconds and preStop
    status: not_assessed
- catalog_id: HC-G-006
  control_id: APP-AA-018
  standard: master
  health_aspect: other
  secondary_aspects:
  - graceful_shutdown
  title: Failure behavior is tested
  severity: critical
  standard_load_status: baseline_master
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-020
  inventory_evidence_refs:
  - EV-G-010
  - EV-G-021
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-007
  control_id: APP-DISC-002
  standard: master
  health_aspect: readiness
  secondary_aspects:
  - dependency_health
  title: Critical discovery state participates in readiness
  severity: high
  standard_load_status: baseline_master
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-008
  control_id: APP-ACT-001
  standard: master
  health_aspect: health_exposure
  secondary_aspects: []
  title: Actuator exposure is minimized
  severity: high
  standard_load_status: baseline_master
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-017
  - EV-G-009
  external_gaps:
  - EG-G-004
  sub_criteria_status:
  - sub_criterion: network isolation of /msp-golden-record/management
    status: not_assessed
- catalog_id: HC-G-009
  control_id: APP-ACT-002
  standard: master
  health_aspect: health_exposure
  secondary_aspects: []
  title: Sensitive Actuator endpoints are protected
  severity: critical
  standard_load_status: baseline_master
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-055
  - EV-G-056
  - EV-G-015
  external_gaps:
  - EG-G-004
  sub_criteria_status: []
- catalog_id: HC-G-010
  control_id: APP-ACT-003
  standard: master
  health_aspect: health_exposure
  secondary_aspects: []
  title: Health details avoid sensitive disclosure
  severity: medium
  standard_load_status: baseline_master
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-016
  - EV-G-018
  - EV-G-020
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-011
  control_id: APP-HTTP-001
  standard: master
  health_aspect: dependency_health
  secondary_aspects:
  - other
  title: Blocking dependency and SDK calls are isolated
  severity: critical
  standard_load_status: baseline_master
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-007
  inventory_evidence_refs:
  - EV-G-056
  - EV-G-024
  - EV-G-026
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-012
  control_id: APP-HTTP-005
  standard: master
  health_aspect: traffic_eligibility
  secondary_aspects:
  - readiness
  title: Shared global dependency failure does not drain all regions
  severity: high
  standard_load_status: baseline_master
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-018
  - EV-G-060
  - EV-G-061
  - EV-G-062
  external_gaps:
  - EG-E-003
  sub_criteria_status: []
- catalog_id: HC-G-013
  control_id: APP-CACHE-005
  standard: master
  health_aspect: startup
  secondary_aspects:
  - other
  title: Refresh and warm-up are protected during degradation
  severity: high
  standard_load_status: baseline_master
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-030
  - EV-G-047
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-014
  control_id: APP-HEALTH-001
  standard: master
  health_aspect: readiness
  secondary_aspects:
  - dependency_health
  title: Health contributor identifiers are verified
  severity: high
  standard_load_status: baseline_master
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-018
  - EV-G-019
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-015
  control_id: APP-HEALTH-002
  standard: master
  health_aspect: dependency_health
  secondary_aspects: []
  title: Health state updates after recovery
  severity: high
  standard_load_status: baseline_master
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-047
  - EV-G-044
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-016
  control_id: APP-OBS-002
  standard: master
  health_aspect: other
  secondary_aspects: []
  title: Business throughput and stuck work are observable
  severity: high
  standard_load_status: baseline_master
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-003
  inventory_evidence_refs:
  - EV-G-043
  - EV-G-047
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-017
  control_id: APP-PROC-001
  standard: master
  health_aspect: other
  secondary_aspects:
  - graceful_shutdown
  title: Required companion processes participate in health and lifecycle
  severity: high
  standard_load_status: baseline_master
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-039
  - EV-G-040
  external_gaps:
  - EG-G-003
  sub_criteria_status: []
- catalog_id: HC-G-018
  control_id: JVM-010
  standard: jvm-runtime
  health_aspect: graceful_shutdown
  secondary_aspects: []
  title: Thread and executor bounds
  severity: critical
  standard_load_status: loaded_full
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-007
  inventory_evidence_refs:
  - EV-G-049
  - EV-G-053
  - EV-G-040
  - EV-G-030
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-019
  control_id: JVM-014
  standard: jvm-runtime
  health_aspect: startup
  secondary_aspects: []
  title: Safepoints, JIT, and startup
  severity: medium
  standard_load_status: loaded_full
  status: not_assessed
  reason_code: PRB
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-028
  - EV-G-029
  - EV-G-030
  - EV-G-039
  external_gaps:
  - EG-G-001
  sub_criteria_status: []
- catalog_id: HC-G-020
  control_id: JVM-015
  standard: jvm-runtime
  health_aspect: graceful_shutdown
  secondary_aspects: []
  title: Graceful shutdown signal handling
  severity: critical
  standard_load_status: loaded_full
  status: not_assessed
  reason_code: DIS
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  external_gaps:
  - EG-G-003
  sub_criteria_status: []
- catalog_id: HC-G-021
  control_id: JVM-016
  standard: jvm-runtime
  health_aspect: graceful_shutdown
  secondary_aspects:
  - readiness
  - traffic_eligibility
  title: Readiness withdrawal and request draining
  severity: critical
  standard_load_status: loaded_full
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-002
  inventory_evidence_refs:
  - EV-G-018
  - EV-G-019
  - EV-G-065
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: readiness withdrawal before shutdown
    status: compliant
  - sub_criterion: application budget versus platform termination budget
    status: not_assessed
- catalog_id: HC-G-022
  control_id: JVM-017
  standard: jvm-runtime
  health_aspect: graceful_shutdown
  secondary_aspects: []
  title: Background work and messaging shutdown
  severity: critical
  standard_load_status: loaded_full
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-039
  - EV-G-041
  - EV-G-044
  - EV-G-045
  - EV-G-048
  external_gaps: []
  sub_criteria_status:
  - sub_criterion: consumer wakeup and close ordering
    status: not_assessed
- catalog_id: HC-G-023
  control_id: JVM-018
  standard: jvm-runtime
  health_aspect: graceful_shutdown
  secondary_aspects: []
  title: Shutdown hooks and lifecycle ownership
  severity: high
  standard_load_status: loaded_full
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-041
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-024
  control_id: JVM-019
  standard: jvm-runtime
  health_aspect: graceful_shutdown
  secondary_aspects: []
  title: Forced termination and recovery
  severity: critical
  standard_load_status: loaded_full
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-011
  inventory_evidence_refs:
  - EV-G-041
  - EV-G-048
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-025
  control_id: JVM-020
  standard: jvm-runtime
  health_aspect: other
  secondary_aspects: []
  title: Runtime observability baseline
  severity: high
  standard_load_status: loaded_full
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-009
  external_gaps: []
  sub_criteria_status:
  - sub_criterion: scrapeable export
    status: not_assessed
- catalog_id: HC-G-026
  control_id: JVM-021
  standard: jvm-runtime
  health_aspect: graceful_shutdown
  secondary_aspects:
  - startup
  title: Resource limits and coordinated budgets
  severity: critical
  standard_load_status: loaded_full
  status: not_assessed
  reason_code: PRB
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  external_gaps:
  - EG-G-001
  sub_criteria_status: []
- catalog_id: HC-G-027
  control_id: JVM-022
  standard: jvm-runtime
  health_aspect: other
  secondary_aspects: []
  title: Validation requirements for runtime changes
  severity: high
  standard_load_status: loaded_full
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-010
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-028
  control_id: AKS-ISTIO-001
  standard: aks-istio
  health_aspect: readiness
  secondary_aspects:
  - liveness
  title: Readiness and liveness responsibilities are separated
  severity: critical
  standard_load_status: loaded_repository_verifiable_only
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-001
  inventory_evidence_refs:
  - EV-G-018
  - EV-G-015
  - EV-G-011
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: external dependency excluded from liveness
    status: compliant
  - sub_criterion: probe manifests
    status: not_assessed
- catalog_id: HC-G-029
  control_id: AKS-ISTIO-002
  standard: aks-istio
  health_aspect: startup
  secondary_aspects: []
  title: Startup behavior is explicitly modeled
  severity: high
  standard_load_status: loaded_repository_verifiable_only
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-028
  - EV-G-029
  - EV-G-030
  - EV-G-039
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: startupProbe definition
    status: not_assessed
- catalog_id: HC-G-030
  control_id: AKS-ISTIO-003
  standard: aks-istio
  health_aspect: dependency_health
  secondary_aspects: []
  title: Health checks represent the actual serving path
  severity: critical
  standard_load_status: loaded_repository_verifiable_only
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-001
  inventory_evidence_refs:
  - EV-G-024
  - EV-G-026
  - EV-G-013
  - EV-G-058
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-031
  control_id: AKS-ISTIO-004
  standard: aks-istio
  health_aspect: other
  secondary_aspects:
  - graceful_shutdown
  title: Required companion processes participate in health and lifecycle
  severity: high
  standard_load_status: loaded_repository_verifiable_only
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-039
  external_gaps:
  - EG-G-004
  sub_criteria_status: []
- catalog_id: HC-G-032
  control_id: AKS-ISTIO-011
  standard: aks-istio
  health_aspect: graceful_shutdown
  secondary_aspects:
  - startup
  title: Sidecar startup and shutdown dependencies are validated
  severity: high
  standard_load_status: loaded_repository_verifiable_only
  status: not_assessed
  reason_code: INT
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-066
  external_gaps:
  - EG-G-004
  sub_criteria_status: []
- catalog_id: HC-G-033
  control_id: AKS-ISTIO-012
  standard: aks-istio
  health_aspect: graceful_shutdown
  secondary_aspects:
  - traffic_eligibility
  title: Graceful shutdown drains traffic and completes bounded in-flight work
  severity: critical
  standard_load_status: loaded_repository_verifiable_only
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-002
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-041
  - EV-G-065
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: preStop and terminationGracePeriodSeconds
    status: not_assessed
- catalog_id: HC-G-034
  control_id: AKS-ISTIO-013
  standard: aks-istio
  health_aspect: other
  secondary_aspects: []
  title: Regional identity and routing outcomes are observable
  severity: medium
  standard_load_status: loaded_repository_verifiable_only
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-018
  inventory_evidence_refs:
  - EV-G-017
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-035
  control_id: AKS-ISTIO-014
  standard: aks-istio
  health_aspect: other
  secondary_aspects: []
  title: Business throughput and stuck-work conditions are observable
  severity: high
  standard_load_status: loaded_repository_verifiable_only
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-003
  inventory_evidence_refs:
  - EV-G-047
  - EV-G-043
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-036
  control_id: AKS-ISTIO-018
  standard: aks-istio
  health_aspect: other
  secondary_aspects:
  - readiness
  title: Fault tests cover proxy, dependency, pod, and ownership transitions
  severity: critical
  standard_load_status: loaded_repository_verifiable_only
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-020
  inventory_evidence_refs:
  - EV-G-010
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-037
  control_id: MONGO-014
  standard: mongodb
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  - liveness
  title: Critical MongoDB failure affects readiness but not liveness
  severity: critical
  standard_load_status: loaded_full
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-001
  inventory_evidence_refs:
  - EV-G-018
  - EV-G-024
  - EV-G-026
  - EV-G-012
  external_gaps:
  - EG-G-002
  sub_criteria_status:
  - sub_criterion: MongoDB excluded from liveness
    status: compliant
  - sub_criterion: health check bounded
    status: non_compliant
- catalog_id: HC-G-038
  control_id: KAFKA-007
  standard: confluent-kafka
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  title: Critical client and processor state has scenario-aware readiness and telemetry behavior
  severity: high
  standard_load_status: loaded_full
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-003
  inventory_evidence_refs:
  - EV-G-005
  - EV-G-039
  - EV-G-047
  - EV-G-044
  external_gaps: []
  sub_criteria_status:
  - sub_criterion: scenario-aware readiness
    status: compliant
- catalog_id: HC-G-039
  control_id: KAFKA-AA-004
  standard: confluent-kafka
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  title: Regional production and consumption remain locally autonomous
  severity: critical
  standard_load_status: loaded_full
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-018
  - EV-G-048
  external_gaps:
  - EG-D-001
  sub_criteria_status: []
- catalog_id: HC-G-040
  control_id: KAFKA-AS-008
  standard: confluent-kafka
  health_aspect: other
  secondary_aspects:
  - readiness
  title: Failback prevents reverse duplication and stale ownership
  severity: high
  standard_load_status: loaded_full
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-018
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-041
  control_id: KAFKA-DI-011
  standard: confluent-kafka
  health_aspect: other
  secondary_aspects:
  - dependency_health
  title: Health and telemetry reflect processing rather than database state
  severity: critical
  standard_load_status: loaded_full
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-047
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-042
  control_id: HTTP-002
  standard: http-client
  health_aspect: other
  secondary_aspects:
  - dependency_health
  title: Blocking work is isolated
  severity: critical
  standard_load_status: loaded_full
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-007
  inventory_evidence_refs:
  - EV-G-049
  - EV-G-053
  external_gaps: []
  sub_criteria_status: []
- catalog_id: HC-G-043
  control_id: HTTP-009
  standard: http-client
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  - liveness
  title: Shared dependencies are not blindly added to readiness
  severity: high
  standard_load_status: loaded_full
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-060
  - EV-G-061
  - EV-G-062
  - EV-G-018
  external_gaps:
  - EG-E-003
  sub_criteria_status: []
- catalog_id: HC-G-044
  control_id: GLB-001
  standard: appgateway-glb
  health_aspect: readiness
  secondary_aspects:
  - liveness
  title: Application exposes Spring Boot readiness and liveness endpoints
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-045
  control_id: GLB-002
  standard: appgateway-glb
  health_aspect: readiness
  secondary_aspects:
  - dependency_health
  title: Critical dependency failure propagates to readiness after bounded retries
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-046
  control_id: GLB-003
  standard: appgateway-glb
  health_aspect: liveness
  secondary_aspects: []
  title: Liveness excludes external dependency health
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-047
  control_id: GLB-004
  standard: appgateway-glb
  health_aspect: dependency_health
  secondary_aspects: []
  title: Health endpoint is fast, local, bounded, and representative
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-048
  control_id: GLB-007
  standard: appgateway-glb
  health_aspect: graceful_shutdown
  secondary_aspects:
  - readiness
  title: Graceful shutdown removes readiness before terminating work
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-049
  control_id: GLB-008
  standard: appgateway-glb
  health_aspect: other
  secondary_aspects:
  - traffic_eligibility
  title: Tests verify probe transitions, recovery, and regional traffic eligibility
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-050
  control_id: GLB-009
  standard: appgateway-glb
  health_aspect: startup
  secondary_aspects: []
  title: Startup behavior is explicit and bounded
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-051
  control_id: GLB-011
  standard: appgateway-glb
  health_aspect: graceful_shutdown
  secondary_aspects: []
  title: Long-lived connections define drain and failover behavior
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-052
  control_id: GLB-012
  standard: appgateway-glb
  health_aspect: health_exposure
  secondary_aspects: []
  title: Management endpoints are exposed safely behind regional ingress
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-004
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-053
  control_id: GLB-017
  standard: appgateway-glb
  health_aspect: health_exposure
  secondary_aspects:
  - traffic_eligibility
  title: Probe endpoints are stable, predictable, and orchestration-compatible
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-054
  control_id: GLB-018
  standard: appgateway-glb
  health_aspect: traffic_eligibility
  secondary_aspects:
  - readiness
  title: Readiness transitions and traffic eligibility are observable
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-055
  control_id: APIM-007
  standard: apim
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  title: Critical upstream loss affects readiness only when no degraded mode exists
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-E-003
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-056
  control_id: KV-006
  standard: keyvault
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  title: Sustained Key Vault failure changes readiness for services that cannot operate safely
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-B-005
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-057
  control_id: KV-014
  standard: keyvault
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  - liveness
  title: Key Vault readiness participation is topology-aware
  severity: not_evaluated
  standard_load_status: not_activated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-B-005
  note: Step 1 did not activate this standard (approved scope out_of_scope or no client found), so it is not loaded and the control is not evaluated. The application-side behavior it covers is evaluated by the master, jvm-runtime, mongodb and aks-istio controls in this table.
  sub_criteria_status: []
- catalog_id: HC-G-058
  control_id: K8S-DEPLOY-001
  standard: kubernetes-deployment-resiliency
  health_aspect: readiness
  secondary_aspects:
  - traffic_eligibility
  title: Readiness probes represent serving eligibility
  severity: not_evaluated
  standard_load_status: not_applicable_domain_disabled
  status: not_applicable
  reason_code: assessment_domain_disabled
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-001
  note: The assessment domain of this standard is disabled by assessment scope, so the standard is not loaded and the control is not evaluated; deployed probe and termination settings remain evidence gaps, never findings.
  sub_criteria_status: []
- catalog_id: HC-G-059
  control_id: K8S-DEPLOY-002
  standard: kubernetes-deployment-resiliency
  health_aspect: liveness
  secondary_aspects: []
  title: Liveness probes exclude external dependency health
  severity: not_evaluated
  standard_load_status: not_applicable_domain_disabled
  status: not_applicable
  reason_code: assessment_domain_disabled
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-001
  note: The assessment domain of this standard is disabled by assessment scope, so the standard is not loaded and the control is not evaluated; deployed probe and termination settings remain evidence gaps, never findings.
  sub_criteria_status: []
- catalog_id: HC-G-060
  control_id: K8S-DEPLOY-003
  standard: kubernetes-deployment-resiliency
  health_aspect: startup
  secondary_aspects: []
  title: Startup probes bound slow initialization without masking permanent failure
  severity: not_evaluated
  standard_load_status: not_applicable_domain_disabled
  status: not_applicable
  reason_code: assessment_domain_disabled
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-001
  note: The assessment domain of this standard is disabled by assessment scope, so the standard is not loaded and the control is not evaluated; deployed probe and termination settings remain evidence gaps, never findings.
  sub_criteria_status: []
- catalog_id: HC-G-061
  control_id: K8S-DEPLOY-004
  standard: kubernetes-deployment-resiliency
  health_aspect: graceful_shutdown
  secondary_aspects:
  - readiness
  title: Termination permits readiness withdrawal and graceful drain
  severity: not_evaluated
  standard_load_status: not_applicable_domain_disabled
  status: not_applicable
  reason_code: assessment_domain_disabled
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-001
  note: The assessment domain of this standard is disabled by assessment scope, so the standard is not loaded and the control is not evaluated; deployed probe and termination settings remain evidence gaps, never findings.
  sub_criteria_status: []
- catalog_id: HC-G-062
  control_id: HK-004
  standard: helm-kustomize-resiliency
  health_aspect: other
  secondary_aspects: []
  title: Values schemas validate safety-critical settings
  severity: not_evaluated
  standard_load_status: not_applicable_domain_disabled
  status: not_applicable
  reason_code: assessment_domain_disabled
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps: []
  note: The assessment domain of this standard is disabled by assessment scope, so the standard is not loaded and the control is not evaluated; deployed probe and termination settings remain evidence gaps, never findings.
  sub_criteria_status: []
- catalog_id: HC-G-063
  control_id: HK-005
  standard: helm-kustomize-resiliency
  health_aspect: other
  secondary_aspects: []
  title: Overlays do not remove required resiliency behavior
  severity: not_evaluated
  standard_load_status: not_applicable_domain_disabled
  status: not_applicable
  reason_code: assessment_domain_disabled
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps: []
  note: The assessment domain of this standard is disabled by assessment scope, so the standard is not loaded and the control is not evaluated; deployed probe and termination settings remain evidence gaps, never findings.
  sub_criteria_status: []
- catalog_id: HC-G-064
  control_id: HK-011
  standard: helm-kustomize-resiliency
  health_aspect: readiness
  secondary_aspects:
  - liveness
  - startup
  title: Rendered health probe semantics are complete and regionally consistent
  severity: not_evaluated
  standard_load_status: not_applicable_domain_disabled
  status: not_applicable
  reason_code: assessment_domain_disabled
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-001
  note: The assessment domain of this standard is disabled by assessment scope, so the standard is not loaded and the control is not evaluated; deployed probe and termination settings remain evidence gaps, never findings.
  sub_criteria_status: []
- catalog_id: HC-G-065
  control_id: BUILD-008
  standard: container-build-resiliency
  health_aspect: other
  secondary_aspects: []
  title: Health behavior is not duplicated incorrectly in the image
  severity: not_evaluated
  standard_load_status: not_applicable_domain_disabled
  status: not_applicable
  reason_code: assessment_domain_disabled
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-003
  note: The assessment domain of this standard is disabled by assessment scope, so the standard is not loaded and the control is not evaluated; deployed probe and termination settings remain evidence gaps, never findings.
  sub_criteria_status: []
```

### Framework Verification Record

```yaml
framework_verification:
  record_id: S2-FWV-001
  evidence_class: framework_semantics_verification (local Maven cache jars; not repository evidence)
  artifacts_inspected:
  - artifact: org.springframework.boot:spring-boot-actuator-autoconfigure:3.4.12
    sha256: fb131b34bdf35e459dfe63f1ad22c90706fc4ea79762eedb9047df3d005cb8c2
  - artifact: org.springframework.boot:spring-boot-actuator-autoconfigure:3.5.4
    sha256: e87c739115d7b525ef84db6d954eb4b3b86c6e92a907754da879964b5958d3e3
  - artifact: org.springframework.boot:spring-boot-autoconfigure:3.4.12
    sha256: 3593d8773c3bb7e6fd78c09096d3f6b6a4ec17f700a945ac9ae042d52fc94ab5
  - artifact: org.springframework.boot:spring-boot-autoconfigure:3.5.4
    sha256: 8c04d947b8fe3a237b7e042c6f379c499138122d0dac4e855aba1128c234af72
  - artifact: org.springframework.boot:spring-boot:3.4.12
    sha256: 692470a4dddb8f2ad95a5d52fd9b489ea36c1158ea309ac9231206a31179bd8a
  - artifact: org.springframework.boot:spring-boot:3.5.4
    sha256: 33055ea55f8f937aff1abffe17986b9a6ba3a0361cbca8fb0420c1415d713ad4
  jars_found:
    spring-boot-actuator-autoconfigure:3.4.12: true
    spring-boot-actuator-autoconfigure:3.5.4: true
    spring-boot-autoconfigure:3.4.12: true
    spring-boot-autoconfigure:3.5.4: true
    spring-boot:3.4.12: true
    spring-boot:3.5.4: true
  probes_condition_constants:
    3.4.12:
    - management.endpoint.health.probes.enabled
    - management.health.probes.enabled
    3.5.4:
    - management.endpoint.health.probes.enabled
    - management.health.probes.enabled
  metadata:
    management.endpoint.health.probes.add-additional-paths:
      3.4.12:
        default: false
      3.5.4:
        default: false
    management.endpoint.health.probes.enabled:
      3.4.12:
        default: false
      3.5.4:
        default: false
    management.endpoint.health.show-details:
      3.4.12:
        default: never
      3.5.4:
        default: never
    management.endpoint.health.status.http-mapping:
      3.4.12: {}
      3.5.4: {}
    management.endpoints.web.base-path:
      3.4.12:
        default: /actuator
      3.5.4:
        default: /actuator
    management.endpoints.web.exposure.include:
      3.4.12:
        default:
        - health
      3.5.4:
        default:
        - health
    management.health.db.enabled:
      3.4.12:
        default: true
      3.5.4:
        default: true
    management.health.diskspace.enabled:
      3.4.12:
        default: true
      3.5.4:
        default: true
    management.health.mail.enabled:
      3.4.12:
        default: true
      3.5.4:
        default: true
    management.health.mongo.enabled:
      3.4.12:
        default: true
      3.5.4:
        default: true
    management.info.env.enabled:
      3.4.12:
        default: false
      3.5.4:
        default: false
    management.health.probes.enabled:
      3.4.12:
        default: false
        deprecation:
          replacement: management.endpoint.health.probes.enabled
      3.5.4:
        default: false
        deprecation:
          replacement: management.endpoint.health.probes.enabled
    server.shutdown:
      3.4.12:
        default: graceful
      3.5.4:
        default: graceful
    spring.lifecycle.timeout-per-shutdown-phase:
      3.4.12:
        default: 30s
      3.5.4:
        default: 30s
    spring.session.mongodb.collection-name:
      3.4.12:
        default: sessions
      3.5.4:
        default: sessions
    spring.session.timeout:
      3.4.12: {}
      3.5.4: {}
  checks:
  - '3.4.12: ProbesCondition reads the deprecated alias management.health.probes.enabled as well as management.endpoint.health.probes.enabled'
  - '3.4.12: no management.endpoints.health.* Boot property exists (show-details, diskspace.enabled and status.http-mapping placed there are unbound)'
  - '3.4.12: management.endpoint.health.show-details default never'
  - '3.4.12: the bound status mapping key is management.endpoint.health.status.http-mapping'
  - '3.4.12: management.health.probes.enabled is a deprecated alias of management.endpoint.health.probes.enabled'
  - '3.4.12: server.shutdown default graceful'
  - '3.4.12: spring.lifecycle.timeout-per-shutdown-phase default 30s'
  - '3.4.12: probes add-additional-paths default false'
  - '3.4.12: spring.session.store-type is not a Boot property (unbound)'
  - '3.4.12: mongo, mail and db health enable keys exist (absent from application.yml, so defaults apply)'
  - '3.5.4: ProbesCondition reads the deprecated alias management.health.probes.enabled as well as management.endpoint.health.probes.enabled'
  - '3.5.4: no management.endpoints.health.* Boot property exists (show-details, diskspace.enabled and status.http-mapping placed there are unbound)'
  - '3.5.4: management.endpoint.health.show-details default never'
  - '3.5.4: the bound status mapping key is management.endpoint.health.status.http-mapping'
  - '3.5.4: management.health.probes.enabled is a deprecated alias of management.endpoint.health.probes.enabled'
  - '3.5.4: server.shutdown default graceful'
  - '3.5.4: spring.lifecycle.timeout-per-shutdown-phase default 30s'
  - '3.5.4: probes add-additional-paths default false'
  - '3.5.4: spring.session.store-type is not a Boot property (unbound)'
  - '3.5.4: mongo, mail and db health enable keys exist (absent from application.yml, so defaults apply)'
  all_assertions_passed: true
  boot_3_4_13_note: Spring Boot 3.4.13 jars are not cached; the declared plugin version is bracketed by 3.4.12 and 3.5.4 metadata, which agree on every checked key (same basis as Step 1 LM-G-001).
  limitations:
  - Spring Boot 3.4.13 jars are not cached; 3.4.12 and 3.5.4 agree on every checked key (UNC-G-001, UNC-B-001).
  - Deployment-time environment overrides of absent keys remain external (EG-A-008).
```

## 1. Control Results

### 1.1 Status Summary by Standard

| Standard | Controls | Compliant | Non-compliant | Not assessed | Not applicable | Accepted risk |
|----------|----------|-----------|---------------|--------------|----------------|---------------|
| master | 86 | 15 | 36 | 3 | 32 | 0 |
| mongodb | 21 | 4 | 13 | 2 | 2 | 0 |
| confluent-kafka | 47 | 8 | 8 | 2 | 29 | 0 |
| http-client | 12 | 2 | 3 | 0 | 7 | 0 |
| jvm-runtime | 22 | 4 | 4 | 9 | 5 | 0 |
| aks-istio | 18 | 2 | 8 | 4 | 4 | 0 |
| **Total** | 206 | 35 | 72 | 20 | 79 | 0 |

### 1.2 Not-Assessed Reasons

| Reason code | Meaning | Controls |
|-------------|---------|----------|
| DIS | assessment_domain_disabled_container_build | 8 |
| INT | integration_unconfirmed_in_repository | 4 |
| KINF | deployed_kafka_topology_and_mirroring_external | 2 |
| PRB | deployed_probe_and_termination_settings_external | 2 |
| EXT | external_endpoint_or_regional_values_required | 1 |
| IDX | deployed_mongodb_indexes_external | 1 |
| INV | inventory_evidence_not_cited_no_re_inventory | 1 |
| TEL | external_telemetry_agent_evidence_required | 1 |

No aks-istio application_side control is not_assessed. The four integration_dependent controls are not_assessed (integration_unconfirmed_in_repository), and the two repository_manifest_conditional controls are not_applicable because no repository-owned manifest exists.

### 1.3 Scenario and Policy Control Records

```yaml
scenario_control_records:
- record_id: S2-SCN-001
  subject: Kafka operating scenario
  value: independent_regional_active_active
  rule_id: KAFKA-SCENARIO-006
  status: consistent
  source: approved_application_architecture_context
  architecture_confirmation_required: false
  recalculated: false
  evaluated_families:
  - KAFKA-001..012
  - KAFKA-AA-001..004
  - KAFKA-AA-006..008
  - KAFKA-ATLAS-001..003
  not_applicable_families:
  - KAFKA-AS-001..009
  - KAFKA-DI-001..012
  - KAFKA-DSE-AA-001..003
  - KAFKA-AA-005 (Atlas pairing)
  processing_model: stateless_consumer
  note: Kafka use is consumer and admin only, with raw kafka-clients consumers that keep in-memory statistics. Producer controls (KAFKA-002, APP-KAFKA-005, APP-KAFKA-006), offset-completion controls (KAFKA-004, APP-KAFKA-002) and state-ownership controls (KAFKA-010, KAFKA-ATLAS-001) are not_applicable because the application produces nothing, commits nothing and writes no authoritative state from the Kafka path.
- record_id: S2-SCN-002
  subject: Atlas Global Cluster and Kafka pairing
  policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
  policy_version: 1.0.0
  resolution_status: consistent
  joint_scope_gate: both mongodb and confluent-kafka in_scope
  joint_controls:
    KAFKA-ATLAS-001: not_applicable
    KAFKA-ATLAS-002: non_compliant
    KAFKA-ATLAS-003: non_compliant
  not_applicable_per_policy:
    MONGO-012: not_applicable
    KAFKA-AA-005: not_applicable
  approved_contracts_applied:
  - Atlas-design.md#contract (ADR-ATLAS-001 2.1.0)
  - Kafka-design.md#contract (ADR-KAFKA-001 2.1.0)
  - Processing-design.md#contract (ADR-PROCESSING-001 2.1.0)
  deployed_topology_verified: false
  approval_authenticity_verified: false
- record_id: S2-SCN-003
  subject: Architecture conflicts
  detected: false
  basis: 'IBM DB2 is read-only and optional as the context describes; MongoDB is the authoritative state as declared; Kafka is consumer-only as declared (K14). Context-internal observations stay uncertainties or observations: UNC-A-001, UNC-A-002, UNC-A-003, UNC-A-004, OBS-001, OBS-002, OBS-003; EG-C-009 is an unresolved item for architecture.'
  code_finding_created_for_conflict: false
  scenario_specific_controls_blocked: []
  open_architecture_question: EG-C-009 (MEITEM source database membership in the Global Cluster), routed as S2-FU-003; affected sub-criteria are not_assessed
- record_id: S2-SCN-004
  subject: Dependency standard gaps
  gaps:
  - ibm-db2
  - smtp-mail
  downstream_action: not_assessed_until_governance_resolved
  substitute_standard_loaded: false
  handling: Db2 and SMTP facts are recorded as S2-OBS-003; master-control sub-criteria that would need their dependency rules are not_assessed.
```

### 1.4 Control Status Records

```yaml
control_status_reason_codes:
  EXT:
    label: external_endpoint_or_regional_values_required
    text: 'The control depends on deployed per-region endpoint values that the repository does not hold: KAFKA_BOOTSTRAP_SERVERS, both MongoDB host variables, GOLDENRECORD_PUBLISH_BASE_URL, EG_TOKEN_GENERATION_URL and MAIL_SMTP_HOST are environment values (EG-E-001, EG-F-004, EG-D-001, EG-B-001).'
  PRB:
    label: deployed_probe_and_termination_settings_external
    text: The control depends on deployed probe definitions, the startup budget, terminationGracePeriodSeconds or a preStop hook. No repository-owned Kubernetes manifest or Helm chart exists and deployment_configuration is disabled (EG-G-001, EG-F-003).
  DIS:
    label: assessment_domain_disabled_container_build
    text: JVM flags, heap, collector, OOM options, the container entrypoint and Java agent attachment are defined only in the Dockerfile or launch script, which are in the disabled container_build domain or external (EG-B-003, EG-A-007, EG-G-003).
  INT:
    label: integration_unconfirmed_in_repository
    text: aks-istio is activated by approved target capability in repository_verifiable_controls_only mode; the standard front matter classifies this control as integration_dependent, and no repository evidence confirms Istio participation (EG-A-006, EG-G-004).
  TEL:
    label: external_telemetry_agent_evidence_required
    text: Trace and agent-side export depend on the OpenTelemetry Java agent jar under source/libs, whose attachment is defined in disabled or external artifacts (EG-B-003, UNC-B-006, UNC-F-004). No tracing bridge or exporter is configured in application code.
  KINF:
    label: deployed_kafka_topology_and_mirroring_external
    text: The control depends on deployed regional clusters, topic mirroring, cluster links and topic retention, which are external evidence (EG-A-002, EG-D-003, EG-D-005). The repository creates no topic and configures no replication.
  IDX:
    label: deployed_mongodb_indexes_external
    text: Index, unique and shard-key definitions are not declared in repository code (index_declarations_in_code 0, auto index creation not enabled), and the deployed indexes are external (EG-C-003).
  INV:
    label: inventory_evidence_not_cited_no_re_inventory
    text: The inventory does not cite evidence that settles this control, and Step 2 does not re-inventory the repository.
```

#### master (SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER 4.0.0)

```yaml
control_results:
- control_id: APP-AA-001
  standard: master
  title: One immutable artifact supports both regions
  severity: high
  category: deployability
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'One artifact serves both target regions: no Spring profile selects regional behavior (spring.profiles.active comes from SPRING_PROFILES_ACTIVE with an empty default and no profile file exists, EV-F-051), production code reads no region or zone property (regional_awareness, region token count 0), and endpoints and credentials are environment values (EV-F-053, EV-F-054).'
  sub_criteria:
  - sub_criterion: container image immutability
    status: not_assessed
    basis: The Dockerfile and run.sh are in the disabled container_build domain (EG-B-003, UNC-B-006).
  - sub_criterion: repository default endpoint values
    status: non_compliant
    basis: The publish base URL default names a development westus host; evaluated under APP-AA-002 (F-019).
- control_id: APP-AA-002
  standard: master
  title: Regional endpoints are externally configured
  severity: critical
  category: configuration
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-019
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: goldenrecord.publish.base-url defaults to a physical development host in westus when GOLDENRECORD_PUBLISH_BASE_URL is unset (EV-E-006, EV-F-052), and spring.mail.host defaults to a corporate mail-router hostname (EV-E-004). Kafka bootstrap servers and both MongoDB hosts have no default (EV-F-053, EV-F-054).
  sub_criteria:
  - sub_criterion: SMTP relay endpoint regionality
    status: not_assessed
    basis: smtp-mail has no registry standard (dependency_standard_gaps smtp-mail); relay identity and regional availability are external (EG-A-011, EG-E-005).
- control_id: APP-AA-003
  standard: master
  title: Local-region dependency affinity is explicit
  severity: critical
  category: regional-affinity
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: EXT
  reason: external_endpoint_or_regional_values_required
  rationale: Local-region affinity depends on per-region values of KAFKA_BOOTSTRAP_SERVERS, GOLDENRECORD_PUBLISH_BASE_URL, EG_TOKEN_GENERATION_URL and MAIL_SMTP_HOST, which are deployment-supplied (EG-E-001, EG-D-001, EG-F-004). MongoDB routing follows the approved Atlas driver-discovery contract (TAE-A-005) and zone ownership is evaluated under MONGO-011.
- control_id: APP-AA-004
  standard: master
  title: Dependency calls have bounded timeouts
  severity: critical
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'The three RestClient instances (CL-E-001, CL-E-002, CL-E-003) are built with RestClient.builder().build() and no request factory or timeout (EV-E-010, EV-E-013, EV-E-017). The effective bound depends on runtime classpath detection: a 10 s Reactor Netty response timeout when reactor-netty-http resolves through azure-identity 1.+, otherwise the JDK client with no connect or read timeout (UNC-E-001, EG-E-004). No call sets an overall deadline, and the Legacy EG token call runs inside a synchronized method (EV-E-014).'
  sub_criteria:
  - sub_criterion: MongoDB operation deadlines
    status: non_compliant
    basis: Evaluated under MONGO-006 (F-005).
  - sub_criterion: SMTP write timeout and IBM Db2 query timeout
    status: not_assessed
    basis: smtp-mail and ibm-db2 have no registry standard (dependency_standard_gaps); the observed facts (no SMTP write timeout, no Db2 login or query timeout) are recorded as S2-OBS-003.
- control_id: APP-AA-005
  standard: master
  title: Transient failures use bounded retry with backoff
  severity: high
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No outbound call has a transient-failure retry (outbound_resilience_mechanism_summary retries none; no spring-retry, resilience4j or retry loop, EV-E-041). The idempotent Legacy EG token request is attempted once, so a transient token failure fails the enriched-attributes request with HTTP 500 (OD-E-002, EV-E-014). Mutating publish and enriched-attributes POSTs carry no operation identity and are not safely retryable (evaluated under APP-AA-011, F-011).
- control_id: APP-AA-006
  standard: master
  title: Repeated failures are isolated
  severity: high
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No circuit breaker, bulkhead, rate limiter or concurrency limit exists (outbound_resilience_mechanism_summary). Outbound HTTP and SMTP calls, up to 1000 SMTP sends per CSV request (EV-E-020), a new KafkaConsumer scanning up to seven days per debug request (EV-D-025, EV-D-039) and three sequential AdminClient calls of up to 30 s each per message-count request (EV-D-028, EV-D-035) all run synchronously on Tomcat request threads with no limit.
- control_id: APP-AA-007
  standard: master
  title: Critical regional dependency failure affects readiness
  severity: critical
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-001
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: MongoDB is the approved authoritative state and the session store (TAE-A-003, EV-C-071), yet the readiness group contains only readinessState (EV-G-018, health_and_probe_inventory.probe_groups_summary) and no management.endpoint.health.group key exists (EV-G-019). The mongo contributor for both MongoTemplate beans participates only in aggregate health (EV-G-024, EV-G-026), so loss of MongoDB server selection leaves readiness UP. The approved Atlas Readiness row requires readiness to reflect driver server selection (EV-A-130).
  sub_criteria:
  - sub_criterion: deployed readiness probe path
    status: not_assessed
    basis: Whether the deployed probe targets the readiness group or the aggregate endpoint is external (EG-G-001).
  - sub_criterion: mail and Db2 participation
    status: not_assessed
    basis: smtp-mail and ibm-db2 have no registry standard; their contributors are aggregate-only (S2-OBS-003).
- control_id: APP-AA-008
  standard: master
  title: Liveness excludes external dependencies
  severity: critical
  category: health
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The liveness group contains only livenessState (EV-G-018, LM-G-010); no dependency indicator participates in liveness, and the health-like endpoints /api/v1/golden-records/health and /test check nothing (EV-G-058, EV-G-059).
  sub_criteria:
  - sub_criterion: deployed liveness probe path
    status: not_assessed
    basis: If a deployed liveness probe targets the aggregate /msp-golden-record/management/health endpoint, MongoDB, mail and Db2 would participate in liveness; the deployed path is external (EG-G-001).
- control_id: APP-AA-009
  standard: master
  title: Health checks are bounded and representative
  severity: high
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-001
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'The probe groups bypass the serving path: readiness and liveness report only availability state while every item, statistics and session request depends on MongoDB (EV-G-018, EV-G-024). The aggregate health checks run on the request thread with no health timeout or caching (UNC-G-004): the mongo contributor is bounded only by driver defaults (server selection 30 s, socket read unbounded, mongodb_client_inventory.driver_default_settings_verified).'
  sub_criteria:
  - sub_criterion: Db2 contributor bound
    status: not_assessed
    basis: The db contributor exists only when simsdb2.enabled is true and opens a new DriverManagerDataSource connection per check (EV-G-031); ibm-db2 has no registry standard (EG-G-002, EG-C-006).
  - sub_criterion: mail contributor bound
    status: not_assessed
    basis: testConnection is bounded by the explicit 5 s connect and read timeouts; smtp-mail has no registry standard (EV-G-013).
- control_id: APP-AA-010
  standard: master
  title: Application state is region independent
  severity: critical
  category: state
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-012
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Request-visible results depend on pod-local state: image-change counts and the seven-day item list are held in per-instance deques rebuilt by Kafka replay at each start (LS-F-001, LS-F-002, EV-D-010, EV-D-022), and health-claims scan progress and results live in per-instance maps, so a poll served by another replica starts a separate scan (LS-F-004, MIX-F-007, EV-F-024). Two replicas or two regions return different counts and freshness flags for the same request (multi_instance_behavior).'
- control_id: APP-AA-011
  standard: master
  title: Mutating operations are idempotent
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-011
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Mutating operations carry no operation identity: POST /api/v1/golden-records without an id inserts another document on every repetition (WS-C-001, EV-C-056), the publish and enriched-attributes POSTs send no idempotency key (SE-E-001, SE-E-002), SMTP sends have no send ledger and a CSV request that fails part-way resends earlier parts on repetition (SE-E-003, SE-E-004, EV-E-020), and audit inserts use a fresh ObjectId per attempt (WS-C-007).'
- control_id: APP-AA-012
  standard: master
  title: Concurrency and conflict behavior is defined
  severity: high
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-021
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Concurrent writes can silently overwrite state: PUT /api/v1/golden-records/{id} replaces the whole document read earlier (WS-C-001, EV-C-057), attribute updates target the newest document chosen by a prior read with no prior-value condition (WS-C-004, EV-C-039), and signup uniqueness relies on two exists() reads before the insert (WS-C-009, EV-C-067). No version field or conditional update exists (transactions_and_concurrency.optimistic_concurrency).'
- control_id: APP-AA-013
  standard: master
  title: Startup tolerates temporary dependency unavailability
  severity: high
  category: startup
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Startup tolerates temporary dependency unavailability: MongoClients.create starts background monitoring without blocking (mongodb_client_inventory.connection_failure_behavior_at_startup), the two collection runners and the warm-up thread catch and log failures (EV-G-028, EV-G-029, EV-G-030), Kafka consumer threads start asynchronously and retry every 15 s (EV-G-039, EV-G-044), and the Db2 beans open no connection at startup (EV-F-042). Only a missing MongoDB host or URL prefix stops startup, which is a configuration error rather than an outage (EV-G-025).'
  sub_criteria:
  - sub_criterion: recovery of state loaded during a startup outage
    status: non_compliant
    basis: The attribute mapping loaded at bean construction is not reloaded after a startup failure; evaluated under APP-AA-014 (F-015).
- control_id: APP-AA-014
  standard: master
  title: Dependency recovery occurs without restart
  severity: high
  category: recovery
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-015
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: AttributeMappingService reads gr_attributeMapping once in its constructor and catches any Throwable, so a MongoDB failure during startup leaves zero mappings for the life of the process with no retry or reload (SCHED-F-006, LS-F-011, EV-C-085, EV-C-086). The approved connectivity target requires recovery without a process restart (TAE-A-005, EV-A-018). MongoDB clients, the Kafka consumers (15 s restart) and the Legacy EG token (refresh before expiry) otherwise recover without restart.
- control_id: APP-AA-015
  standard: master
  title: Regional identity is present in telemetry
  severity: medium
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-018
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Telemetry carries no region, zone or cluster identity: no management.metrics.tags or log pattern key exists and no logging configuration file is present (observability_B.region_or_zone_tags, EG-B-004); the only region-like tokens in main code are America/Los_Angeles display formatting (regional_awareness).'
  sub_criteria:
  - sub_criterion: agent-supplied resource attributes
    status: not_assessed
    basis: Telemetry resource attributes would be supplied by the external agent configuration (EG-F-004, UNC-F-004).
- control_id: APP-AA-016
  standard: master
  title: Failures generate actionable signals
  severity: critical
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Consumer failure and recovery are not observable: the consumer loops catch every exception, log a WARN with the message only and restart every 15 s without limit (EV-D-017, EV-D-020); after catch-up a broker outage yields empty polls with no exception, log or status change (kafka_consumption_model.error_handling.broker_unavailable_after_catch_up), and topicLastPollMs is written but never read (EV-D-033). No custom meter, health indicator or Prometheus registry exists (EV-G-009, kafka_health_telemetry_tests), so dependency failures surface only as 500 responses and log lines.'
- control_id: APP-AA-017
  standard: master
  title: Graceful shutdown and traffic draining are implemented
  severity: high
  category: lifecycle
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-002
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Termination loses in-flight work: graceful shutdown (Boot default, 30 s phase, S2-FWV-001) is shorter than synchronous request work that can wait up to 30 minutes for a health-claims scan (EV-B-078), send up to 1000 SMTP messages (EV-F-046) or scan seven days of a topic (EV-D-025); none of it observes shutdown, so a request cut at the end of the phase leaves a partially sent email batch with no record (SE-E-004). The @PreDestroy hook only clears a flag (EV-G-041).'
  sub_criteria:
  - sub_criterion: readiness withdrawal at context close
    status: compliant
    basis: Boot publishes ReadinessState REFUSING_TRAFFIC at servlet context close before graceful web server shutdown (health_and_probe_inventory.graceful_shutdown, LM-G-022, LM-G-023).
  - sub_criterion: terminationGracePeriodSeconds and preStop
    status: not_assessed
    basis: External (EG-G-001, EG-F-003).
- control_id: APP-AA-018
  standard: master
  title: Failure behavior is tested
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-020
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The repository has zero Java test classes (test_coverage.java_test_files 0); the declared test dependencies (EV-G-010) exercise nothing, JaCoCo excludes the whole goldenrecord package and Sonar excludes all Java (EV-E-044, EV-E-045). No timeout, retry, health transition, idempotency, shutdown or recovery behavior is tested (resiliency_test_inventory).
- control_id: APP-DISC-001
  standard: master
  title: Discovery endpoint and regional selection are configurable
  severity: critical
  category: service-discovery
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No DiscoveryClient or service-discovery dependency exists (declared and library usage catalogs).
- control_id: APP-DISC-002
  standard: master
  title: Critical discovery state participates in readiness
  severity: high
  category: service-discovery
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No service discovery is used, so no discovery state can participate in readiness (HC-G-007).
- control_id: APP-CONF-010
  standard: master
  title: Runtime refresh behavior is defined and safe
  severity: high
  category: configuration
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No @RefreshScope, Spring Cloud Config client or runtime refresh exists (external_configuration_resolution.config_client_detected false).
- control_id: APP-REACT-001
  standard: master
  title: Reactive side effects execute once
  severity: critical
  category: reactive
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Reactor is not used by application code: outbound calls use the blocking RestClient and no Mono, Flux, subscribe() or block() call exists (absent_client_types).'
- control_id: APP-REACT-002
  standard: master
  title: Reactive business chains avoid detached subscriptions
  severity: critical
  category: reactive
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Reactor is not used by application code: outbound calls use the blocking RestClient and no Mono, Flux, subscribe() or block() call exists (absent_client_types).'
- control_id: APP-REACT-003
  standard: master
  title: Reactive error handling preserves failure semantics
  severity: high
  category: reactive
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Reactor is not used by application code: outbound calls use the blocking RestClient and no Mono, Flux, subscribe() or block() call exists (absent_client_types).'
- control_id: APP-CACHE-001
  standard: master
  title: Cache TTL and refresh intervals are configurable
  severity: medium
  category: cache
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-016
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Spring caches grByUpc, combinedByUpc, odsDataByUpc and grOdsMappingPaths have no TTL or refresh configuration (no spring.cache key and no provider, LS-F-008, EV-E-029); the service caches use hard-coded 5 and 10 minute constants (EV-F-026, EV-F-021) that cannot be tuned without a code change.
- control_id: APP-CACHE-002
  standard: master
  title: Cache size and eviction are configurable and bounded
  severity: high
  category: cache
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'No cache is size-bounded: the Spring caches fall back to the unbounded in-memory cache manager (UNC-B-003, UNC-F-002), the health-claims comparison cache keeps full item lists per filter key (LS-F-004, EV-F-025), the count and estimate caches have no size cap (LS-F-005, LS-F-007) and the collection-name cache has no eviction (LS-F-009, EV-F-036).'
- control_id: APP-CACHE-003
  standard: master
  title: Cache contents do not create regional correctness dependency
  severity: high
  category: cache
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-016
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Pod-local caches create correctness dependencies: the @Cacheable responses (including 404 responses) are never evicted, even after this application updates the record (WS-C-004 cache_interaction, EV-C-049, EV-C-060), so each replica in each region serves its first cached response for a UPC until restart (MIX-F-009).'
- control_id: APP-ACT-001
  standard: master
  title: Actuator exposure is minimized
  severity: high
  category: management-security
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Web exposure is health, info, metrics and prometheus under /management on the serving port (EV-G-015); env, heapdump, threaddump, loggers, configprops and shutdown are not exposed. The prometheus id has no backing registry (LM-G-027), evaluated under APP-CONF-013.
  sub_criteria:
  - sub_criterion: network isolation of /msp-golden-record/management
    status: not_assessed
    basis: Management shares port 8080 and /management/** is permitAll (EV-G-055); ingress reachability is external (EG-G-004).
- control_id: APP-ACT-002
  standard: master
  title: Sensitive Actuator endpoints are protected
  severity: critical
  category: management-security
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No sensitive Actuator endpoint (env, heapdump, threaddump, loggers, configprops, shutdown) is exposed (EV-G-015).
- control_id: APP-ACT-003
  standard: master
  title: Health details avoid sensitive disclosure
  severity: medium
  category: management-security
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Health details are not disclosed: the declared show-details key sits under the unbound management.endpoints.health prefix, so the effective setting is the default never and the endpoint returns status only (EV-G-016, LM-G-006, S2-FWV-001). The unbound declaration is evaluated under APP-CONF-013 (F-025).'
- control_id: APP-LOG-001
  standard: master
  title: Credentials and sensitive payment data are not logged
  severity: critical
  category: logging-security
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'No credential, token or payment value is logged in the cited code: the Legacy EG token flow logs the token URL and client id but not the secret or token (EV-E-014), the SASL JAAS string is built but not logged (EV-D-029), and AdminClient creation logs only bootstrap servers (EV-B-074). Login prints the submitted username to stdout (EV-B-073), an identifier rather than a credential (S2-OBS-004).'
- control_id: APP-LOG-002
  standard: master
  title: Sensitive objects are masked during serialization
  severity: high
  category: logging-security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-024
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: UserProfile, including its password field (BCrypt hash or legacy plain text), is Serializable and stored whole as the session attribute user (EV-C-027, EV-C-068); the Spring Session default converter serializes it into the user_sessions collection (spring_session_store, EG-C-007).
- control_id: APP-WEB-001
  standard: master
  title: Exception advice matches servlet or reactive model
  severity: high
  category: web-error-handling
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The application is servlet-only; there is no reactive stack, and handlers either map exceptions locally or rely on Spring Boot servlet error handling (inbound_server_configuration.exception_mapping).
- control_id: APP-WEB-002
  standard: master
  title: Dependency failures map to stable caller-visible semantics
  severity: high
  category: web-error-handling
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-014
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Dependency failures can reach callers as success: countDifferences returns an error map that the handler wraps in HTTP 200 (EV-F-022, EV-E-151), failed per-UPC classifications are dropped while the result is reported as complete (EV-F-023), and Kafka counts keep reporting cacheFresh true after a broker outage that occurs after catch-up (EV-G-047). Other failures map to 500 with the exception message regardless of dependency or timeout type (inbound_server_configuration.exception_mapping).'
- control_id: APP-CONF-011
  standard: master
  title: Spring Cloud Config bootstrap has bounded fail-fast behavior
  severity: critical
  category: configuration-bootstrap
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No Spring Cloud Config client is used (external_configuration_detection).
- control_id: APP-CONF-012
  standard: master
  title: Required configuration properties have validated invariants
  severity: high
  category: configuration-bootstrap
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-025
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The six @ConfigurationProperties classes (kafka.connection, goldenrecord.publish, eg.auth, both MongoDB prefixes, simsdb2) carry no @Validated or constraint annotation (EV-D-004, EV-B-101, EV-B-102, EV-B-103, EV-B-104, EV-B-105); eg.auth values are checked only at call time (EV-E-015), and kafka.connection values reach the AdminClient and consumer properties unchecked (EV-D-006, EV-D-029).
  sub_criteria:
  - sub_criterion: binding of unresolved ${...} placeholders
    status: not_assessed
    basis: Expected to bind as literal text for @ConfigurationProperties and to fail startup for the @Value topic key; not verified by execution (UNC-B-007, UNC-D-003).
- control_id: APP-CONF-013
  standard: master
  title: Bound resiliency properties are actually consumed
  severity: high
  category: configuration
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-025
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Declared health and operational keys are not applied: management.endpoints.health.show-details, diskspace.enabled and status.http-mapping are not Boot properties and never bind (EV-G-016, S2-FWV-001), spring.session.store-type is unbound in Boot 3.4 (EV-G-012), report.email.enabled has no reader so it cannot stop sending (EV-F-048), mongo-collection is never read (EV-C-117), and prometheus is exposed without a Prometheus registry (EV-G-015, EV-G-009).'
- control_id: APP-HTTP-001
  standard: master
  title: Blocking dependency and SDK calls are isolated
  severity: critical
  category: dependency-client
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Blocking MongoDB work runs on shared executors: combined/upc runs two blocking reads through supplyAsync on the JDK common pool and joins without a timeout (ASY-F-007, EV-F-033), the health-claims count refresh uses the common pool (ASY-F-008, EV-F-027), and per-UPC ODS lookups run on the shared 8-thread hc-diff-worker pool (ASY-F-006, EV-F-023).'
- control_id: APP-HTTP-002
  standard: master
  title: Dependencies use isolated client pools and timeout profiles
  severity: high
  category: http-client
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The publish API, Legacy EG token endpoint and enriched-attributes endpoint use one undifferentiated default timeout profile with no per-dependency limit (CL-E-001 to CL-E-003); with the expected Reactor Netty request factory they also share the global default connection provider (CL-E-001 effective_defaults, UNC-E-002).
- control_id: APP-HTTP-003
  standard: master
  title: Retry classification covers transient conditions and server guidance
  severity: high
  category: http-client
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No HTTP retry exists (outbound_resilience_mechanism_summary retries none); the absence of retry is evaluated under APP-AA-005 (F-004).
- control_id: APP-HTTP-004
  standard: master
  title: Authentication recovery is sequenced inside retry
  severity: high
  category: http-client
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'A downstream 401 does not invalidate the cached Legacy EG token: the token is reused until two minutes before its expiry (up to the 55 minute fallback) and no path clears it (OD-E-002 token_caching, EV-E-014, EV-E-016), so revoked or rotated credentials keep failing until expiry.'
- control_id: APP-HTTP-005
  standard: master
  title: Shared global dependency failure does not drain all regions
  severity: high
  category: health
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No shared or global dependency participates in readiness; the readiness group contains only readinessState (EV-G-018), so a shared dependency failure cannot drain every region through readiness.
- control_id: APP-TOKEN-001
  standard: master
  title: Token acquisition has bounded last-known-good fallback
  severity: high
  category: authentication-resilience
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Requests do not depend on the token service on every call: the Legacy EG token is cached per instance and reused until two minutes before expiry (LS-F-010, EV-E-013, EV-E-014).'
  sub_criteria:
  - sub_criterion: use of the still-valid cached token when refresh fails
    status: non_compliant
    basis: The refresh window starts two minutes before expiry and a failed refresh throws even though the cached token is still valid; recorded with the token handling in F-004.
- control_id: APP-TOKEN-002
  standard: master
  title: Token refresh is concurrency safe
  severity: high
  category: authentication-resilience
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Token refresh is single-flight: cache check and refresh run in one synchronized method, so concurrent callers neither stampede nor see divergent tokens (EV-E-014, EV-F-038). Holding the monitor during an unbounded token call is evaluated under APP-AA-004 (F-004).'
- control_id: APP-STATE-001
  standard: master
  title: Durable workflow state transitions are ordered and observable
  severity: critical
  category: durable-state
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No workflow status is persisted by this application (authoritative_state_facts).
- control_id: APP-STATE-002
  standard: master
  title: Retry exhaustion reaches a durable terminal state
  severity: high
  category: durable-state
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No retry wraps durable work (transactions_and_concurrency.retry.application_retry 0).
- control_id: APP-ASYNC-001
  standard: master
  title: Async infrastructure is explicitly enabled
  severity: high
  category: async-execution
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No @Async or @EnableAsync exists (application_profile_B.enable_annotations_absent_in_main_code).
- control_id: APP-ASYNC-002
  standard: master
  title: Executor capacity, rejection, and blocking behavior are bounded
  severity: high
  category: async-execution
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Executor capacity is unbounded or blocking: the hc-diff-worker fixed pool has an unbounded queue and is never shut down (EXE-F-001, EV-F-021), outer scan tasks wait on inner tasks submitted to the same 8-thread pool (ASY-F-006, EV-F-023), a new ForkJoinPool per ODS request is awaited with get() and no timeout (EXE-F-002, EV-F-037), and blocking reads are routed to the JDK common pool (EXE-F-003, EV-F-033, EV-F-027).'
- control_id: APP-KAFKA-001
  standard: master
  title: Consumer startup is region-role controlled
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The approved target is multi_active (TAE-A-006, EV-A-015) and the consumers only read their regional cluster into memory with no side effect (kafka_side_effects), so starting them in every instance of both regions matches the approved execution model and needs no role gate.
  sub_criteria:
  - sub_criterion: source-baseline standby pods
    status: not_assessed
    basis: Whether eastus standby pods run the application during migration is external (EG-F-001).
- control_id: APP-KAFKA-002
  standard: master
  title: Consumer acknowledgment follows successful processing
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The consumers mutate no state (mongo_writes_from_kafka_path 0) and commit no offsets (offset_management.commit_mode none).
- control_id: APP-KAFKA-003
  standard: master
  title: Consumer errors have finite retry and dead-letter routing
  severity: high
  category: messaging
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Records are read-only inputs to counters: deserialization is String-only, and a payload that does not parse is skipped deterministically and cannot block a partition or change state (EV-D-031). With no business effect there is nothing to route to a dead-letter topic.'
  sub_criteria:
  - sub_criterion: visibility of skipped records
    status: not_assessed
    basis: Parse failures return false or null without logging; the effect on counts is a runtime fact (UNC-D-005).
- control_id: APP-KAFKA-004
  standard: master
  title: Consumer lag and assignment are observable
  severity: high
  category: messaging
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Consumer lag, assignment and catch-up are not observable to operations: no lag metric or health indicator exists (kafka_health_telemetry_tests), catch-up state is exposed only as cacheFresh and refreshInProgress fields of API responses (EV-G-047), and topicLastPollMs is never read (EV-D-033).'
- control_id: APP-KAFKA-005
  standard: master
  title: Producer delivery is awaited and durable
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No Kafka producer exists (producer_check token counts 0).
- control_id: APP-KAFKA-006
  standard: master
  title: Kafka records carry stable dedupe identity
  severity: high
  category: messaging
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No Kafka producer exists; identity of the consumed MEITEM-GOLDEN-RECORD records is the external producer contract (EG-D-004).
- control_id: APP-KAFKA-007
  standard: master
  title: Bound Kafka client properties are applied
  severity: high
  category: messaging
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Every bound kafka.connection property is applied: bootstrap servers, security protocol, SASL mechanism and the JAAS credentials reach both the consumer and AdminClient properties (EV-D-004, EV-D-006, EV-D-029), and the golden-publish-cdc topic key is read for the message-count mapping (EV-D-008). The kafka.* keys in application-test.yml belong to another application and are never loaded (EV-D-040).'
- control_id: APP-CACHE-004
  standard: master
  title: Cache loading coalesces concurrent misses
  severity: high
  category: cache
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-016
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The four @Cacheable methods do not use synchronized loading, so concurrent cold misses for the same key each run the loader, including a parallel ODS read on a new ForkJoinPool per call for odsDataByUpc (EV-C-051, EV-B-081). The health-claims caches coalesce in-flight loads per instance (EV-F-022, EV-F-027).
- control_id: APP-CACHE-005
  standard: master
  title: Refresh and warm-up are protected during degradation
  severity: high
  category: cache
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Warm-up is protected during degradation: the warm-health-claims thread runs once in the background, each step catches and logs its failure, and caches then refill on demand under their TTL (SCHED-F-005, EV-G-030). Nothing refreshes repeatedly against a failing dependency.'
- control_id: APP-CACHE-006
  standard: master
  title: Cache null and stale semantics are explicit
  severity: high
  category: cache
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-016
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Stale and negative results have no explicit semantics: 404 responses are cached as ResponseEntity values without a condition (EV-F-032, EV-F-034), and cached responses are served with no staleness bound or invalidation (LS-F-008).'
- control_id: APP-HEALTH-001
  standard: master
  title: Health contributor identifiers are verified
  severity: high
  category: health
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No custom health group or group include key exists (EV-G-019, HC-G-014).
- control_id: APP-HEALTH-002
  standard: master
  title: Health state updates after recovery
  severity: high
  category: health
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No cached or scheduled health state exists (custom_health_types count 0, HC-G-015).
- control_id: APP-API-001
  standard: master
  title: State-changing endpoints use safe methods and authorization
  severity: high
  category: api-security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-023
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'State-changing and administrative endpoints are unauthenticated: /api/** is permitAll with CSRF disabled (EV-E-022), so golden record create, replace, attribute edit and delete, the publish proxy, Legacy EG loads and both email sends require no authentication (inbound_security_and_session.unauthenticated_state_changing_api_handlers); only three handlers check a session role (EV-E-130, EV-E-170, EV-E-103).'
- control_id: APP-SUPPLY-001
  standard: master
  title: Shared dependency upgrades have regression tests
  severity: medium
  category: dependency-governance
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-026
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Shared dependencies can change without regression tests: azure-identity 1.+ and microsoft-graph 5.+ are dynamic (EV-B-014) and decide the RestClient request factory and timeouts (UNC-E-001), kafka-clients 3.7.0 and spring-security-crypto 6.4.4 are pinned off the Boot BOM (EV-B-005, EV-B-011, UNC-B-005), springfox 2.9.2 and 3.0.0 sit on Boot 3.4 (EV-B-008, UNC-B-004), and commons-lang3 is declared twice (EV-B-010); no test exists (EV-G-010).'
- control_id: APP-SUPPLY-002
  standard: master
  title: Runtime base image is immutable
  severity: high
  category: supply-chain
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: The Dockerfile base image is in the disabled container_build domain (disabled_domain_presence).
- control_id: APP-OBS-001
  standard: master
  title: Trace export and correlation are operationally complete
  severity: medium
  category: observability
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: TEL
  reason: external_telemetry_agent_evidence_required
  rationale: Whether tracing exists depends on attaching the OpenTelemetry agent from source/libs or run.sh, both outside the enabled scope (UNC-B-006, UNC-F-004).
- control_id: APP-CONF-014
  standard: master
  title: Operationally variable constants are externalized or documented
  severity: low
  category: configuration-hygiene
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-013
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The consumed topic is a compile-time literal list holding MEITEM-GOLDEN-RECORD with no configuration key (EV-D-007, CE-D-001), so changing the topic contract or binding regional origin topics requires a code release.
- control_id: APP-WORKLOAD-001
  standard: master
  title: Workload failover model matches its execution model
  severity: critical
  category: workload-model
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Non-HTTP work is read-only or idempotent: the two Kafka loops only fill per-instance memory (MIX-F-001, MIX-F-002), the warm-up thread only reads (MIX-F-004), and the collection-creation runners are check-then-create with the losing race caught and no duplicate created (MIX-F-003). Running this work in both regions duplicates reads, not business effects; per-instance result divergence is evaluated under APP-AA-010 (F-012).'
- control_id: APP-WORKLOAD-002
  standard: master
  title: Single-active workload activation is fail-safe
  severity: critical
  category: workload-model
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The approved target is multi_active (EV-A-008) and no workload must be owned by exactly one region.
- control_id: APP-SCHED-001
  standard: master
  title: Scheduled work uses distributed ownership
  severity: critical
  category: scheduler
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No scheduled work exists (cron_fixed_rate_fixed_delay_workloads count 0; shedlock declared only, EV-F-056).
- control_id: APP-SCHED-002
  standard: master
  title: Scheduled reprocessing atomically claims and completes work
  severity: critical
  category: scheduler
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No scheduled reprocessor exists.
- control_id: APP-BATCH-001
  standard: master
  title: Batch exit status reflects terminal completion
  severity: critical
  category: batch
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'No batch job exists: the application is a long-running service, email reports are HTTP-triggered (http_triggered_email_reports), and request-path result sizes are evaluated under MONGO-017.'
- control_id: APP-BATCH-002
  standard: master
  title: Batch runs have durable idempotent run identity
  severity: high
  category: batch
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'No batch job exists: the application is a long-running service, email reports are HTTP-triggered (http_triggered_email_reports), and request-path result sizes are evaluated under MONGO-017.'
- control_id: APP-BATCH-003
  standard: master
  title: Business output is durable before success
  severity: critical
  category: batch-output
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'No batch job exists: the application is a long-running service, email reports are HTTP-triggered (http_triggered_email_reports), and request-path result sizes are evaluated under MONGO-017.'
- control_id: APP-BATCH-004
  standard: master
  title: Large result sets are streamed or bounded
  severity: high
  category: batch-memory
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'No batch job exists: the application is a long-running service, email reports are HTTP-triggered (http_triggered_email_reports), and request-path result sizes are evaluated under MONGO-017.'
- control_id: APP-FIN-001
  standard: master
  title: Irreversible financial effects follow a durable intent boundary
  severity: critical
  category: financial-integrity
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No financial or payment operation exists (external_side_effect_candidates SE-E-001 to SE-E-004).
- control_id: APP-FIN-002
  standard: master
  title: Partial financial workflows define compensation and reconciliation
  severity: critical
  category: financial-integrity
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No financial or payment operation exists (external_side_effect_candidates SE-E-001 to SE-E-004).
- control_id: APP-FIN-003
  standard: master
  title: Payment identity is stable across retries and regions
  severity: critical
  category: financial-integrity
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No financial or payment operation exists (external_side_effect_candidates SE-E-001 to SE-E-004).
- control_id: APP-FIN-004
  standard: master
  title: Synthetic success is backed by durable recoverable state
  severity: critical
  category: financial-integrity
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No financial or payment operation exists (external_side_effect_candidates SE-E-001 to SE-E-004).
- control_id: APP-DB-001
  standard: master
  title: Reactive database transaction boundaries are effective
  severity: critical
  category: database-consistency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No reactive database driver or reactive transaction is used (mongodb-driver-reactivestreams is declared but reactive auto-configuration is excluded and unused, EV-C-018).
- control_id: APP-DB-003
  standard: master
  title: Cross-store writes have reconciliation
  severity: critical
  category: database-consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-010
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'One ODS update writes two stores: updateFirst on a caller-selected MEITEM source collection and then an audit insert into ods_stats_audit in the golden record database through another client (WS-C-010, WS-C-011, EV-C-079, EV-C-081); the audit failure is logged and swallowed, and no reconciliation marker exists.'
  sub_criteria:
  - sub_criterion: membership of the MEITEM source database in the Global Cluster target
    status: not_assessed
    basis: Architecture question (EG-C-009).
- control_id: APP-CORRECT-001
  standard: master
  title: Reactive contracts never return null
  severity: critical
  category: correctness
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No method returns Mono or Flux.
- control_id: APP-CORRECT-002
  standard: master
  title: Required business-data failures cannot silently default
  severity: critical
  category: correctness
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-014
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Required data failures default silently: a per-UPC classification that times out or fails is logged and dropped while the scan reports its totals as complete (EV-F-023), a failed countDifferences returns an error map with HTTP 200 (EV-F-022, EV-E-151), and the attribute mapping load leaves zero mappings after a startup failure (EV-C-086, evaluated under APP-AA-014).'
- control_id: APP-FALLBACK-001
  standard: master
  title: Fallback paths are independently reliable and observable
  severity: critical
  category: fallback
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-014
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Fallback outcomes are indistinguishable: a failed diff count becomes an error map in a 200 response and failed per-UPC lookups become non-differences, with only a WARN or ERROR log (EV-F-022, EV-F-023).'
- control_id: APP-OBS-002
  standard: master
  title: Business throughput and stuck work are observable
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The two continuous Kafka loops are long-running workers with no last-success, throughput or lag signal; process health stays UP while consumption stops or loops on errors (SCHED-F-001, SCHED-F-002, EV-D-017, EV-G-047).
- control_id: APP-OBS-003
  standard: master
  title: Correlation propagates across durable and external boundaries
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-018
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'No correlation identifier exists or is propagated: MDC and correlation usage is zero (observability_B.mdc_or_correlation_id_usage_files 0), and the publish, Legacy EG and SMTP calls send no request or correlation header (OD-E-001, OD-E-003, EV-E-011, EV-E-017).'
- control_id: APP-ENDPOINT-001
  standard: master
  title: Durable work stores logical destinations, not stale physical endpoints
  severity: high
  category: regional-affinity
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No durable record stores a destination URL for later processing.
- control_id: APP-PROC-001
  standard: master
  title: Required companion processes participate in health and lifecycle
  severity: high
  category: process-model
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Application code starts no companion process; Java agents attach inside the JVM through disabled or external artifacts (HC-G-017, EG-G-003).
```

#### mongodb (SPRINGBOOT-MONGODB 1.1.0)

```yaml
control_results:
- control_id: MONGO-001
  standard: mongodb
  title: Connection string, database, and region are deployment-injected
  severity: critical
  category: configuration
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: URI prefix, host, database name and credentials of both MongoDB connections are environment placeholders without repository defaults (EV-C-012, EV-C-013, EV-C-014, EV-C-015); the packaged application-local.yml.example is not loaded under that name (EV-C-111).
- control_id: MONGO-002
  standard: mongodb
  title: Write concern matches durability requirements
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-008
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'No write concern is set on either client or template (mongodb_client_inventory.settings_applied_in_code; EV-C-003, EV-C-002), and connection-string options cannot be supplied through configuration because normalizeHost discards everything after the first slash (EV-C-007). Business writes therefore use the unstated server default, while the approved Atlas Write durability row requires w: majority with a bounded write timeout (Atlas-design.md#contract, TAE-A-004, EV-A-125).'
  sub_criteria:
  - sub_criterion: cluster-wide default write concern
    status: not_assessed
    basis: Server and SRV TXT defaults are external (EG-C-002).
- control_id: MONGO-003
  standard: mongodb
  title: Read preference and read concern match the regional model
  severity: critical
  category: regional-affinity
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-008
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Read preference is the driver default primary, which matches the contract, but no read concern is set (EV-C-003, settings_applied_in_code), so decision-making reads use the server default instead of the majority read concern required by the approved Atlas Read consistency row (TAE-A-004).
  sub_criteria:
  - sub_criterion: read preference primary
    status: compliant
    basis: Driver 5.2.1 default primary verified (driver_default_settings_verified).
  - sub_criterion: cluster-wide default read concern
    status: not_assessed
    basis: External (EG-C-002).
- control_id: MONGO-004
  standard: mongodb
  title: Read-your-writes assumptions survive the regional model
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-008
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Attribute updates write and then immediately re-read the same record (WS-C-002 to WS-C-005; EV-C-037, EV-C-039, EV-C-041) without a causally consistent session (causal_consistency_sessions 0), while the approved Read-your-writes row requires causally consistent sessions with majority read and write concern for multi-step operations (TAE-A-004).
  sub_criteria:
  - sub_criterion: cached GET responses after an update
    status: non_compliant
    basis: Evaluated under APP-CACHE-003 (F-016).
- control_id: MONGO-005
  standard: mongodb
  title: Retryable writes and reads are enabled or compensated
  severity: critical
  category: resilience
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Retryable writes and reads are enabled: driver 5.2.1 defaults retryWrites and retryReads true (driver_default_settings_verified), and configuration cannot disable them because no URI option passes through (EV-C-007). Server-side retryable-write deduplication makes the single driver retry safe for inserts.'
- control_id: MONGO-006
  standard: mongodb
  title: Operation, connection, and server-selection timeouts are bounded
  severity: critical
  category: timeout
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-005
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Socket read and operation deadlines are unbounded: neither client sets MongoClientSettings, timeoutMS, socket timeout or maxTime (settings_applied_in_code; EV-C-003, EV-C-005), and URI options cannot be passed because the connection string is rebuilt with only authSource and ssl (EV-C-006, EV-C-007). The verified driver defaults are connect 10 s, server selection 30 s, pool wait 120 s and socket read 0 (no limit), so an operation on a half-open connection can block a request thread indefinitely.'
  sub_criteria:
  - sub_criterion: server-selection and connect bounds
    status: compliant
    basis: Driver defaults 30 s and 10 s are bounded (driver_default_settings_verified).
- control_id: MONGO-007
  standard: mongodb
  title: Connection pool is bounded and sized for the workload
  severity: high
  category: resource-management
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Each of the two long-lived clients uses the bounded driver pool (maximum 100, at most 2 connecting, 120 s maximum wait, driver_default_settings_verified); clients are created once per factory bean and not per request (EV-C-003, EV-C-005).
  sub_criteria:
  - sub_criterion: pool size against replica count and cluster connection limits
    status: not_assessed
    basis: Replica count per region is external (EG-D-008, EG-F-001).
- control_id: MONGO-008
  standard: mongodb
  title: Non-idempotent writes carry stable business identity
  severity: critical
  category: data-correctness
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-011
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Identity is generated per attempt: POST /api/v1/golden-records without an id gets a new ObjectId on each repetition and code expects duplicates per UPC (WS-C-001, EV-C-056, EV-C-036), and audit rows get a driver ObjectId per insert with no operation identity (WS-C-007, EV-C-040).'
- control_id: MONGO-009
  standard: mongodb
  title: Multi-document consistency is explicit and variant-aware
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-010
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Multi-document operations have no transaction or compensation: every attribute edit is an updateFirst followed by a separate audit insert whose failure is logged and swallowed (WS-C-002 to WS-C-005 then WS-C-007; EV-C-058, EV-C-059, EV-C-040), and the ODS update writes another database before its audit (WS-C-010, WS-C-011). No transaction manager or session exists (transactions_and_concurrency.transactions).'
- control_id: MONGO-010
  standard: mongodb
  title: Optimistic concurrency and conflict behavior are defined
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-021
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Read-modify-write sequences have no version or prior-value predicate: PUT replaces the whole document read by findById (EV-C-057), the login upgrade saves the whole profile read earlier (WS-C-008, EV-C-066), attribute updates target an _id chosen by an earlier read (EV-C-039), and signup checks uniqueness with reads before inserting (EV-C-067). No optimistic-locking failure handling exists (duplicate_key_handling 0).'
- control_id: MONGO-011
  standard: mongodb
  title: Shard key and unique constraints support the regional write model
  severity: critical
  category: data-model
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-009
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Under the approved Atlas contract, record-scoped collections are sharded on {owningRegion, record identifier} and the accepting region sets owningRegion once (Atlas-design.md#contract Zone ownership, Ownership assignment and Shard keys rows; TAE-A-004). No document class or write carries owningRegion and main code reads no region identity (atlas_global_cluster_relevant_fields; EV-C-025, EV-C-036, EV-C-040), so gr_goldenitemrecord creates and audit rows cannot be routed to an owning zone. Global uniqueness relies on reads, with no unique index declared (EV-C-067).
  sub_criteria:
  - sub_criterion: record-scoped classification of userprofiles and user_sessions
    status: not_assessed
    basis: Governance decision (UNC-C-004).
  - sub_criterion: MEITEM source database membership in the Global Cluster
    status: not_assessed
    basis: Architecture question (EG-C-009).
  - sub_criterion: deployed zones and shard keys
    status: not_assessed
    basis: External (EG-A-001, EG-C-004).
- control_id: MONGO-012
  standard: mongodb
  title: Throttling and rate-limit responses are handled
  severity: critical
  category: resilience
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Variant-conditional Cosmos RU control; both bindings are native_mongodb (MDB-INT-001, MDB-INT-002) and the Atlas policy lists MONGO-012 as not_applicable.
- control_id: MONGO-013
  standard: mongodb
  title: Change streams and tailing are resumable and region-safe
  severity: high
  category: event-processing
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No change stream or collection tailing exists (mongodb_client_inventory, data_access_catalog).
- control_id: MONGO-014
  standard: mongodb
  title: Critical MongoDB failure affects readiness but not liveness
  severity: critical
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-001
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: MongoDB contributes only to aggregate health (EV-G-024, EV-G-026); readiness contains only readinessState (EV-G-018), contrary to the approved Atlas Readiness row (EV-A-130, TAE-A-011).
  sub_criteria:
  - sub_criterion: MongoDB excluded from liveness
    status: compliant
    basis: Liveness group is livenessState only (EV-G-018).
  - sub_criterion: health check bounded
    status: non_compliant
    basis: Bounded only by driver defaults with an unbounded socket read (F-005).
- control_id: MONGO-015
  standard: mongodb
  title: Driver reconnect and topology discovery recover without restart
  severity: high
  category: recovery
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Long-lived driver clients use default topology discovery with no direct connection or node pinning (EV-C-003, EV-C-005), retryable reads and writes are on, and server selection is bounded at 30 s (driver_default_settings_verified), which matches the approved Recovery row without restart (TAE-A-005).
  sub_criteria:
  - sub_criterion: state loaded once from MongoDB at startup
    status: non_compliant
    basis: Evaluated under APP-AA-014 (F-015).
  - sub_criterion: deployed failover behavior
    status: not_assessed
    basis: External (EG-A-001).
- control_id: MONGO-016
  standard: mongodb
  title: Queries are indexed, filtered, and bounded
  severity: high
  category: performance
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: IDX
  reason: deployed_mongodb_indexes_external
  rationale: Newest-record lookups sort on metaData.goldenRecordUpdatedOn (EV-C-034, EV-C-035) and ODS searches use unanchored case-insensitive regex criteria (EV-C-076, EV-C-079); whether supporting indexes exist is external.
- control_id: MONGO-017
  standard: mongodb
  title: Large result sets are streamed or paginated
  severity: high
  category: resource-management
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Unbounded result sets are materialized: GET /api/v1/golden-records returns repository.findAll() for the whole gr_goldenitemrecord collection (EV-E-110), the unique-attributes endpoint runs a find without limit on a caller-supplied collection (EV-C-054), and findAllByUpc and findAllByItemId return every matching document (data_access_catalog).'
- control_id: MONGO-018
  standard: mongodb
  title: Credentials and connection material are externalized and rotatable
  severity: critical
  category: security-material
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-022
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'MongoDB credentials are committed in repository files: application-local.yml.example, packaged from src/main/resources, holds literal usernames, passwords and hosts for both databases (EV-B-046), create_test_user.py hard-codes a MongoDB user, password and host (EV-E-051), and application-test.yml holds a literal MongoDB password (EV-B-050). The production application.yml values are environment placeholders without defaults (EV-C-012, EV-C-013).'
  sub_criteria:
  - sub_criterion: production credential injection and rotation
    status: compliant
    basis: Production credentials are URL-encoded into the connection string at runtime from environment values (EV-C-006); rotation is a configuration change.
- control_id: MONGO-019
  standard: mongodb
  title: Diagnostics avoid leaking query payloads or personal data
  severity: high
  category: observability
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: INV
  reason: inventory_evidence_not_cited_no_re_inventory
  rationale: Handlers return exception messages in 500 bodies (inbound_server_configuration.exception_mapping), but the inventory does not establish that MongoDB exception detail contains personal data or credentials.
- control_id: MONGO-020
  standard: mongodb
  title: Database telemetry identifies region, operation, and outcome
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-018
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Neither MongoClient registers a CommandListener, pool listener or metrics customizer (EV-C-003, EV-C-005), no meter registry export exists (EV-G-009) and no region tag exists, so database latency and failures cannot be attributed to a region, operation or outcome.
- control_id: MONGO-021
  standard: mongodb
  title: Tests cover failover, throttling, retry, and duplicate writes
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-020
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No test exists for data access (java_test_files 0); embedded MongoDB is declared for tests that do not exist (EV-C-022).
```

#### confluent-kafka (confluent-kafka 3.2.0)

```yaml
control_results:
- control_id: KAFKA-001
  standard: confluent-kafka
  title: Bootstrap, schema, and registry endpoints are deployment-injected for the selected Kafka scenario
  severity: critical
  category: configuration
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Bootstrap servers come from KAFKA_BOOTSTRAP_SERVERS without a default (EV-D-003); no cluster endpoint is hardcoded, both clusters are never combined, and no schema registry is used (kafka_client_configuration).
  sub_criteria:
  - sub_criterion: per-region bootstrap values
    status: not_assessed
    basis: Deployed values are external (EG-D-001).
- control_id: KAFKA-002
  standard: confluent-kafka
  title: Producer durability settings are explicit and approved
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No producer exists (producer_check); the publish proxy forwards to a remote service over HTTP (SE-D-001).
- control_id: KAFKA-003
  standard: confluent-kafka
  title: Consumers are idempotent and tolerate replay and rebalance
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-012
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Replay is not idempotent for the computed results: after any consumer exception the loop recreates the consumer, seeks back 24 hours or seven days and appends matching records again to deques that are not cleared, so counts and item lists include the replayed window twice (EV-D-017, EV-D-013, EV-D-015, kafka_consumption_model.error_handling.state_on_restart). Counting has no key, offset or eventId deduplication, and front pruning assumes ascending timestamps although records from several partitions and two threads interleave (EV-D-019, rule_006_repository_kafka_facts.ordering_dependence).'
  sub_criteria:
  - sub_criterion: magnitude of miscounting
    status: not_assessed
    basis: Depends on restart frequency and traffic (UNC-D-005).
- control_id: KAFKA-004
  standard: confluent-kafka
  title: Offset commit aligns with business transaction completion
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No offset is committed (commit_calls_in_main_code 0) and consumption completes no business transaction; positions are recomputed by timestamp on each start (offset_management).
- control_id: KAFKA-005
  standard: confluent-kafka
  title: Timeouts, reconnect, and backoff settings are bounded
  severity: high
  category: resilience
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Client timeouts and back-off are bounded: request.timeout.ms and default.api.timeout.ms are 30000, poll uses 500 ms, AdminClient futures wait at most 30 s, reconnect back-off defaults cap at 1000 ms, and the restart loop sleeps a fixed 15 s (kafka_client_configuration; EV-D-029, EV-D-021, EV-D-017).'
  sub_criteria:
  - sub_criterion: effective kafka-clients version
    status: not_assessed
    basis: Declared 3.7.0; defaults were read from 3.9.1 (UNC-D-002).
- control_id: KAFKA-006
  standard: confluent-kafka
  title: Poison records have finite handling and quarantine
  severity: high
  category: messaging
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'A malformed record cannot block a partition: values are deserialized as strings and a JSON parse failure only returns false or null, so the record is skipped (EV-D-031, error_handling.poison_record_handling).'
- control_id: KAFKA-007
  standard: confluent-kafka
  title: Critical client and processor state has scenario-aware readiness and telemetry behavior
  severity: high
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Critical consumer state is invisible: there is no Kafka health contributor (LM-G-020), lag metric or poll-age check (kafka_health_telemetry_tests), consumer errors loop with WARN logs only (EV-D-017), and a broker outage after catch-up produces no signal while counts stay marked fresh (EV-G-047).'
  sub_criteria:
  - sub_criterion: scenario-aware readiness
    status: compliant
    basis: Kafka does not participate in readiness, so a remote or local cluster failure cannot drain regional capacity (EV-G-018).
- control_id: KAFKA-008
  standard: confluent-kafka
  title: Tests cover duplicate, replay, rebalance, broker loss, schema failure, recovery, and the selected operating scenario
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-020
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No Kafka test exists (kafka_health_telemetry_tests.tests test_java_files 0); duplicate, replay, broker loss, recovery and the selected scenario are untested.
- control_id: KAFKA-009
  standard: confluent-kafka
  title: Selected Kafka operating scenario is explicit and evidence-backed
  severity: critical
  category: architecture
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'The scenario is explicit: approved context declares independent_regional_active_active, validated consistent under KAFKA-SCENARIO-006 with the Atlas Global Cluster pairing (kafka_operating_scenario, atlas_kafka_scenario).'
- control_id: KAFKA-010
  standard: confluent-kafka
  title: Kafka processing role aligns with authoritative state ownership
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Kafka processing mutates no authoritative state (kafka_scenario_inputs.processing_model stateless_consumer; kafka_path_database_writes none, EV-C-099).
- control_id: KAFKA-011
  standard: confluent-kafka
  title: Topic, key, schema, group, and event identity are portable across regions
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-013
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Topic identity is not portable across the approved regional model: the consumed topic set is the compile-time literal MEITEM-GOLDEN-RECORD (EV-D-007), while the approved Kafka contract requires consumers in each region to bind both origin topics of a logical topic and states that a topic setting that can name only one topic does not meet the contract (EV-A-132, EV-A-133). Consumer identity is a random group id per construction (EV-D-029), which is acceptable because no group membership or commit is used.'
- control_id: KAFKA-012
  standard: confluent-kafka
  title: Scenario and regional role changes do not require rebuilding the application
  severity: high
  category: configuration
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-013
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Binding regional origin topics or changing the topic requires a code change, because WATCH_TOPICS is a static constant with no property (EV-D-007, EV-F-001).
- control_id: KAFKA-AA-001
  standard: confluent-kafka
  title: Regional clients use their local independent Kafka cluster
  severity: critical
  category: regional-affinity
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Each deployment connects to the single cluster named by its KAFKA_BOOTSTRAP_SERVERS value; the code has no second bootstrap list, remote selection or cross-region fallback (EV-D-003, rule_006_repository_kafka_facts.local_region_bootstrap_selection).
  sub_criteria:
  - sub_criterion: deployed regional bootstrap values
    status: not_assessed
    basis: External (EG-D-001).
- control_id: KAFKA-AA-002
  standard: confluent-kafka
  title: Cross-cluster duplicate processing is safe
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Consumption triggers no business effect (kafka_side_effects.consumption_path_side_effects none), so a duplicate delivery through two clusters cannot duplicate a business effect. Duplicate counting in memory is evaluated under KAFKA-003 (F-012).
- control_id: KAFKA-AA-003
  standard: confluent-kafka
  title: Ordering assumptions are scoped explicitly
  severity: high
  category: ordering
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Results do not depend on ordering across clusters; only one cluster is read per deployment (rule_006_repository_kafka_facts.remote_cluster_dependence). The within-cluster timestamp-order assumption of deque pruning is evaluated under KAFKA-003 (F-012).
- control_id: KAFKA-AA-004
  standard: confluent-kafka
  title: Regional production and consumption remain locally autonomous
  severity: critical
  category: availability
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Consumption is locally autonomous: one bootstrap list per deployment, no production, no remote cluster reference, and Kafka does not participate in readiness (EV-D-003, producer_check, EV-G-018).'
- control_id: KAFKA-AA-005
  standard: confluent-kafka
  title: Kafka replay and Cosmos multi-write behavior are jointly safe
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Cosmos multi-write control; the Atlas policy lists KAFKA-AA-005 as not_applicable for the Atlas Global Cluster pairing.
- control_id: KAFKA-AA-006
  standard: confluent-kafka
  title: Active-active tests exercise both independent clusters
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-020
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No test exercises two clusters, duplicate events, ordering, regional outage or recovery (test_java_files 0).
- control_id: KAFKA-ATLAS-001
  standard: confluent-kafka
  title: Atlas completion and Kafka progress have an approved recovery boundary
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'No Kafka-triggered processing writes Atlas: the consumer path only reads gr_goldenitemrecord for enrichment on HTTP requests (EV-C-099, rule_006_repository_kafka_facts.completion_boundary), and the Processing design completion rules apply to listeners that change authoritative state (EV-A-134).'
- control_id: KAFKA-ATLAS-002
  standard: confluent-kafka
  title: Regional topic ownership and mirroring preserve writable paths and lineage
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-013
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The approved mirroring contract has each region read both origin topics of a logical topic on its local cluster (EV-A-132); the repository binding can name only the single literal topic MEITEM-GOLDEN-RECORD (EV-D-007), so the consumed path does not follow the approved ownership and replication contract. No production or republishing exists, so no mirror loop is possible (rule_006_repository_kafka_facts.loop_prevention).
- control_id: KAFKA-ATLAS-003
  standard: confluent-kafka
  title: Joint recovery tests cover Atlas elections and independent Kafka clusters
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-020
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No test covers Atlas elections, independent clusters, mirroring interruption or regional recovery (test_java_files 0).
- control_id: KAFKA-AS-001
  standard: confluent-kafka
  title: Only the active regional role produces and consumes authoritative workloads
  severity: critical
  category: workload-ownership
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AS-002
  standard: confluent-kafka
  title: Kafka activation aligns with Azure SQL primary ownership
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AS-003
  standard: confluent-kafka
  title: Standby activation is fail-safe and split-brain protected
  severity: critical
  category: workload-ownership
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AS-004
  standard: confluent-kafka
  title: Offsets and replicated topic state support controlled promotion
  severity: critical
  category: recovery
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AS-005
  standard: confluent-kafka
  title: Standby or mirror topics are not treated as writable before promotion
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AS-006
  standard: confluent-kafka
  title: Failover preserves stable business and event identity
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AS-007
  standard: confluent-kafka
  title: Application behavior supports ordered SQL and Kafka failover
  severity: critical
  category: recovery
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AS-008
  standard: confluent-kafka
  title: Failback prevents reverse duplication and stale ownership
  severity: high
  category: recovery
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AS-009
  standard: confluent-kafka
  title: Active-standby tests cover promotion, fencing, offsets, and failback
  severity: critical
  category: testing
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006). Active-standby is the source baseline only (migration_context_only).
- control_id: KAFKA-AA-007
  standard: confluent-kafka
  title: Active-active topic availability exists in both regions
  severity: critical
  category: regional-availability
  catalog_source: body_heading
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: KINF
  reason: deployed_kafka_topology_and_mirroring_external
  rationale: The approved context requires topic mirroring of business topics (EV-A-019); availability of MEITEM-GOLDEN-RECORD and its regional origin topics in both regions is external evidence (EG-D-003).
- control_id: KAFKA-AA-008
  standard: confluent-kafka
  title: Regional failover does not depend on manual topic recreation
  severity: critical
  category: recovery
  catalog_source: body_heading
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: KINF
  reason: deployed_kafka_topology_and_mirroring_external
  rationale: The application creates no topic (kafka_admin_usage.operations_not_used createTopics); topic availability after failover is a platform concern evidenced externally.
- control_id: KAFKA-DI-001
  standard: confluent-kafka
  title: Database-independent Kafka processing model is explicit
  severity: critical
  category: architecture
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-002
  standard: confluent-kafka
  title: Regional processing ownership is explicit and safe
  severity: critical
  category: workload-ownership
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-003
  standard: confluent-kafka
  title: Topic-to-topic processing preserves stable identity and lineage
  severity: critical
  category: messaging
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-004
  standard: confluent-kafka
  title: Producer-only workloads observe delivery and ambiguous outcomes
  severity: critical
  category: messaging
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-005
  standard: confluent-kafka
  title: Consumer completion and offset semantics match processing outcome
  severity: critical
  category: consistency
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-006
  standard: confluent-kafka
  title: External side effects are idempotent or reconciled
  severity: critical
  category: consistency
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-007
  standard: confluent-kafka
  title: Stateless processing does not rely on pod-local correctness state
  severity: critical
  category: state
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-008
  standard: confluent-kafka
  title: Kafka Streams and local state stores have an explicit restore contract
  severity: critical
  category: stream-state
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-009
  standard: confluent-kafka
  title: Compacted topics used as state have key, tombstone, and rebuild semantics
  severity: critical
  category: stream-state
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-010
  standard: confluent-kafka
  title: Cross-region duplicates and ordering are defined for the selected ownership model
  severity: critical
  category: ordering
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-011
  standard: confluent-kafka
  title: Health and telemetry reflect processing rather than database state
  severity: critical
  category: health
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DI-012
  standard: confluent-kafka
  title: Database-independent scenario behavior is fault-tested
  severity: critical
  category: testing
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Database-independent scenario family; the approved scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
- control_id: KAFKA-DSE-AA-001
  standard: confluent-kafka
  title: Regional Kafka processing uses local clusters and mirrored required topics
  severity: critical
  category: regional-failover
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: DSE Cassandra scenario controls; dse-cassandra is out_of_scope and not used.
- control_id: KAFKA-DSE-AA-002
  standard: confluent-kafka
  title: Kafka replay is safe for DSE Cassandra mutations
  severity: critical
  category: duplicate-and-replay-safety
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: DSE Cassandra scenario controls; dse-cassandra is out_of_scope and not used.
- control_id: KAFKA-DSE-AA-003
  standard: confluent-kafka
  title: Multi-active workload ownership is explicit
  severity: critical
  category: workload-ownership
  catalog_source: body_heading
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: DSE Cassandra scenario controls; dse-cassandra is out_of_scope and not used.
```

#### http-client (SPRINGBOOT-HTTP-CLIENT 2.2.0)

```yaml
control_results:
- control_id: HTTP-001
  standard: http-client
  title: Complete timeout budget
  severity: critical
  category: timeout
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: No layer of the timeout budget is set in code for the three RestClient dependencies (CL-E-001 to CL-E-003, explicit_timeouts none); the effective connect and response bounds are classpath defaults that are either 30 s and 10 s (Reactor Netty) or unbounded (JDK), and no caller deadline exists (UNC-E-001, UNC-E-002).
- control_id: HTTP-002
  standard: http-client
  title: Blocking work is isolated
  severity: critical
  category: concurrency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: 'Blocking work runs on shared or unbounded executors: MongoDB reads on the JDK common pool (EV-F-033, EV-F-027), ODS lookups on the shared hc-diff-worker pool with an unbounded queue (EV-F-021, EV-F-023), and a per-call ForkJoinPool awaited without a timeout (EV-F-037); saturation behavior is untested (test_java_files 0).'
- control_id: HTTP-003
  standard: http-client
  title: Clients are isolated by dependency
  severity: high
  category: bulkhead
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: The three materially different upstream dependencies share one undifferentiated default timeout profile and no concurrency limit or breaker identity; with the expected Reactor Netty factory they also share the global connection provider (CL-E-001 effective_defaults).
- control_id: HTTP-004
  standard: http-client
  title: Retry is classified and budgeted
  severity: critical
  category: retry
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: The application does not retry outbound calls (outbound_resilience_mechanism_summary).
- control_id: HTTP-005
  standard: http-client
  title: Non-idempotent and ambiguous operations are safe
  severity: critical
  category: data-correctness
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: The application never retries a non-idempotent outbound operation; an ambiguous publish or enriched-attributes outcome is returned to the caller as HTTP 500 (SE-E-001, SE-E-002). Repetition by callers without operation identity is evaluated under APP-AA-011 (F-011).
- control_id: HTTP-006
  standard: http-client
  title: Authentication refresh is sequenced
  severity: high
  category: authentication
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: Token refresh is sequenced before the call inside one synchronized method, so refreshes cannot stampede (EV-E-014). Missing 401 invalidation is evaluated under APP-HTTP-004 (F-004).
- control_id: HTTP-007
  standard: http-client
  title: Circuit breaker and bulkhead reflect actual publisher execution
  severity: high
  category: resilience
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: No circuit breaker or bulkhead decorator exists (outbound_resilience_mechanism_summary).
- control_id: HTTP-008
  standard: http-client
  title: Fallback semantics are explicit
  severity: critical
  category: degradation
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: No outbound HTTP call defines a fallback or default response; failures propagate as HTTP 500 (outbound_resilience_mechanism_summary.fallbacks none).
- control_id: HTTP-009
  standard: http-client
  title: Shared dependencies are not blindly added to readiness
  severity: high
  category: health
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: No outbound HTTP dependency contributes to readiness, liveness or a health group (dependency_health_coverage http-client indicator none, HC-G-043).
- control_id: HTTP-010
  standard: http-client
  title: Certificate and trust-material access is bounded
  severity: high
  category: security-material
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: No certificate, keystore or trust material is loaded for outbound calls in application code.
- control_id: HTTP-011
  standard: http-client
  title: Reconciliation and status-lookup outcomes are classified correctly
  severity: critical
  category: data-correctness-and-reconciliation
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: No status lookup or reconciliation call exists for any outbound operation (SE-E-001 to SE-E-004).
- control_id: HTTP-012
  standard: http-client
  title: Business operation state machines preserve unknown outcomes
  severity: critical
  category: data-correctness-and-reconciliation
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: No outbound operation determines its outcome from a provider lookup, callback or persisted state.
```

#### jvm-runtime (JVM-RUNTIME-RESILIENCY 1.1.0)

```yaml
control_results:
- control_id: JVM-001
  standard: jvm-runtime
  title: Supported runtime and flag compatibility
  severity: critical
  category: runtime-compatibility
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: The build declares Java 17 source and target (EV-B-002), which Spring Boot 3.4 supports; no JVM flag exists in enabled-domain files (build_profile_B.jvm_flags_in_enabled_domain_files none).
  sub_criteria:
  - sub_criterion: container base image and agent flags
    status: not_assessed
    basis: Disabled container_build domain (EG-B-003, EG-A-007).
- control_id: JVM-002
  standard: jvm-runtime
  title: Container awareness
  severity: critical
  category: container-awareness
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: Common-pool and ForkJoinPool sizing derive from the effective processor count (EXE-F-003), but container CPU limits and container-support flags are external or in the disabled container build (EG-F-002).
- control_id: JVM-003
  standard: jvm-runtime
  title: Heap sizing against total container memory
  severity: critical
  category: memory-sizing
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: No heap sizing exists in enabled-domain files; heap flags and memory limits are external.
- control_id: JVM-004
  standard: jvm-runtime
  title: Heap stability and leak detection
  severity: high
  category: memory-stability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Unbounded collections are retained on the heap: the seven-day item deque keeps one map per matching record with no count cap (kafka_consumption_model.memory_bound, EV-D-010), health-claims scan results keep full item lists per filter key for 10 minutes (EV-F-025), and the Spring and service caches have no size bound (LS-F-004 to LS-F-009).'
- control_id: JVM-005
  standard: jvm-runtime
  title: Garbage collector selection
  severity: high
  category: garbage-collection
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: The collector is selected by flags in disabled or external artifacts.
- control_id: JVM-006
  standard: jvm-runtime
  title: GC configuration safety
  severity: high
  category: garbage-collection
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: No GC tuning flag and no System.gc() call exist in the enabled scope (jvm_runtime_facts_B.system_gc_calls 0).
- control_id: JVM-007
  standard: jvm-runtime
  title: GC observability
  severity: medium
  category: observability
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: GC logging would be configured by JVM flags outside the enabled scope.
- control_id: JVM-008
  standard: jvm-runtime
  title: Out-of-memory behavior and diagnostics
  severity: critical
  category: failure-behavior
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: OOM options would be JVM flags outside the enabled scope.
- control_id: JVM-009
  standard: jvm-runtime
  title: Native and off-heap memory
  severity: high
  category: native-memory
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: Agent overhead and native limits depend on container flags and the agent attachment outside the enabled scope (EG-B-003).
- control_id: JVM-010
  standard: jvm-runtime
  title: Thread and executor bounds
  severity: critical
  category: concurrency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Executor bounds hide overload: the hc-diff-worker pool has an unbounded queue and no shutdown (EXE-F-001, EV-F-021), scans submit nested tasks to the same 8 threads and wait on them, so concurrent scans can occupy every worker and leave inner tasks queued until each 60 s wait expires (ASY-F-006, EV-F-023), and request threads wait up to 30 minutes (EV-F-022) or without a bound (EV-F-037, EV-F-033).'
- control_id: JVM-011
  standard: jvm-runtime
  title: Virtual-thread eligibility
  severity: high
  category: concurrency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: Virtual threads are not enabled (jvm_runtime_facts_B.virtual_threads not_detected).
- control_id: JVM-012
  standard: jvm-runtime
  title: Virtual-thread pinning and compatibility
  severity: high
  category: concurrency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: Virtual threads are not enabled.
- control_id: JVM-013
  standard: jvm-runtime
  title: Virtual-thread observability and context
  severity: medium
  category: observability
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: Virtual threads are not enabled.
- control_id: JVM-014
  standard: jvm-runtime
  title: Safepoints, JIT, and startup
  severity: medium
  category: startup
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: PRB
  reason: deployed_probe_and_termination_settings_external
  rationale: Startup duration against the startup-probe budget is external (EG-G-001); the audit-collection runners finish before readiness and the warm-up and Kafka catch-up do not gate readiness (startup_and_readiness_gating).
- control_id: JVM-015
  standard: jvm-runtime
  title: Graceful shutdown signal handling
  severity: critical
  category: lifecycle
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: SIGTERM delivery depends on the container entrypoint in the disabled container_build domain (EG-G-003, UNC-B-006).
- control_id: JVM-016
  standard: jvm-runtime
  title: Readiness withdrawal and request draining
  severity: critical
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-002
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Readiness is withdrawn at context close and graceful shutdown with a 30 s phase applies by default (S2-FWV-001, LM-G-021 to LM-G-023), but long-running requests have no defined termination behavior: a health-claims count waits up to 30 minutes (EV-B-078), a CSV email request loops up to 1000 SMTP sends (EV-F-046), and a debug request scans seven days of a topic (EV-D-025); none checks for shutdown, so in-flight work is cut at the end of the phase.'
  sub_criteria:
  - sub_criterion: readiness withdrawal before shutdown
    status: compliant
    basis: Boot publishes REFUSING_TRAFFIC at servlet context close (graceful_shutdown.readiness_withdrawal).
  - sub_criterion: application budget versus platform termination budget
    status: not_assessed
    basis: terminationGracePeriodSeconds is external (EG-G-001).
- control_id: JVM-017
  standard: jvm-runtime
  title: Background work and messaging shutdown
  severity: critical
  category: lifecycle
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Background work holds no durable or non-idempotent effect: the Kafka loops only fill memory and commit nothing (kafka_offsets_at_shutdown), hc-diff-worker scans and the warm-up are read-only, and the per-call ForkJoinPool is shut down after each call (shutdown_behavior). Abandoning them at JVM exit loses no business work.'
  sub_criteria:
  - sub_criterion: consumer wakeup and close ordering
    status: not_assessed
    basis: Daemon threads are not woken or joined, so whether KafkaConsumer.close completes before JVM exit is timing-dependent (UNC-F-006, S2-OBS-005).
- control_id: JVM-018
  standard: jvm-runtime
  title: Shutdown hooks and lifecycle ownership
  severity: high
  category: lifecycle
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: The only lifecycle hook is a non-blocking @PreDestroy that clears a flag and logs (EV-G-041); no raw JVM shutdown hook, duplicate cleanup or remote mutation exists (absent_lifecycle_mechanisms).
- control_id: JVM-019
  standard: jvm-runtime
  title: Forced termination and recovery
  severity: critical
  category: recovery
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-011
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Abrupt process loss during an externally visible operation has no recovery: a CSV email request that dies after part k leaves no record of sent parts, so a repeat resends them (SE-E-004), and an interrupted publish or enriched-attributes POST has no operation identity or status lookup (SE-E-001, SE-E-002).'
- control_id: JVM-020
  standard: jvm-runtime
  title: Runtime observability baseline
  severity: high
  category: observability
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Baseline runtime signals exist: Actuator exposes the metrics endpoint with the JVM, process and system meters (EV-G-015, effective_health_settings.exposed_endpoints), and no secret, query or payload is written to telemetry in the cited code (APP-LOG-001).'
  sub_criteria:
  - sub_criterion: scrapeable export
    status: not_assessed
    basis: The prometheus exposure has no registry (LM-G-027, F-025); export through the OpenTelemetry agent depends on external attachment (UNC-F-004).
- control_id: JVM-021
  standard: jvm-runtime
  title: Resource limits and coordinated budgets
  severity: critical
  category: budget-coordination
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: PRB
  reason: deployed_probe_and_termination_settings_external
  rationale: The 30 s shutdown phase and the 30 minute request wait (EV-B-078) interact with terminationGracePeriodSeconds and ingress timeouts that are external (EG-G-001, EG-E-003).
- control_id: JVM-022
  standard: jvm-runtime
  title: Validation requirements for runtime changes
  severity: high
  category: testing
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: Step 2 evaluates the existing snapshot; no runtime-flag, sizing, GC, concurrency or lifecycle change is proposed in this phase.
```

#### aks-istio (aks-istio 2.2.0)

```yaml
control_results:
- control_id: AKS-ISTIO-001
  standard: aks-istio
  title: Readiness and liveness responsibilities are separated
  severity: critical
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-001
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Readiness and liveness both carry only framework availability state (EV-G-018), so readiness is an always-UP signal with respect to MongoDB and cannot withdraw traffic when server selection fails (EV-A-130).
  sub_criteria:
  - sub_criterion: external dependency excluded from liveness
    status: compliant
    basis: No dependency in the liveness group (EV-G-018).
  - sub_criterion: probe manifests
    status: not_assessed
    basis: No repository manifest (EG-G-001).
- control_id: AKS-ISTIO-002
  standard: aks-istio
  title: Startup behavior is explicitly modeled
  severity: high
  category: lifecycle
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: 'No fixed delay substitutes for startup semantics: the application has no startup sleep, framework readiness stays REFUSING_TRAFFIC until the context and ApplicationRunners complete, and liveness turns CORRECT at the started event (startup_and_readiness_gating, LM-G-024).'
  sub_criteria:
  - sub_criterion: startupProbe definition
    status: not_assessed
    basis: External; Boot defines no startup group (EG-G-001).
- control_id: AKS-ISTIO-003
  standard: aks-istio
  title: Health checks represent the actual serving path
  severity: critical
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-001
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Probe-group health reports UP while MongoDB, the store for every item, statistics and session request, is unreachable, because no MongoDB signal participates in the readiness group (EV-G-018, EV-G-024, EV-G-026).
- control_id: AKS-ISTIO-004
  standard: aks-istio
  title: Required companion processes participate in health and lifecycle
  severity: high
  category: process-model
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: No required companion process or local proxy is started or called by application code; sidecar participation is not established (EG-G-004, HC-G-031).
- control_id: AKS-ISTIO-005
  standard: aks-istio
  title: Workload execution model determines regional failover behavior
  severity: critical
  category: workload-model
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: The only non-HTTP work is read-only per-instance Kafka consumption, read-only warm-up and idempotent collection creation (MIX-F-001 to MIX-F-005); both regions cannot independently initiate the same business operation through it.
- control_id: AKS-ISTIO-006
  standard: aks-istio
  title: Single-active workloads prevent split-brain execution
  severity: critical
  category: workload-ownership
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: No workload must be owned by exactly one region or instance (approved multi_active target, EV-A-008).
- control_id: AKS-ISTIO-007
  standard: aks-istio
  title: Application and mesh timeout budgets are coordinated
  severity: critical
  category: traffic-management
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: integration_dependent
  shared_service_scope: in_scope
  reason_code: INT
  reason: integration_unconfirmed_in_repository
  rationale: Mesh and gateway timeout coordination is integration-dependent.
- control_id: AKS-ISTIO-008
  standard: aks-istio
  title: Application and mesh retries do not amplify one another
  severity: critical
  category: traffic-management
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: integration_dependent
  shared_service_scope: in_scope
  reason_code: INT
  reason: integration_unconfirmed_in_repository
  rationale: Mesh retry stacking is integration-dependent.
- control_id: AKS-ISTIO-009
  standard: aks-istio
  title: Circuit breaking and connection limits isolate dependencies
  severity: high
  category: traffic-management
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: integration_dependent
  shared_service_scope: in_scope
  reason_code: INT
  reason: integration_unconfirmed_in_repository
  rationale: Mesh circuit breaking and connection limits are integration-dependent.
- control_id: AKS-ISTIO-010
  standard: aks-istio
  title: Istio host and application target contracts are consistent
  severity: critical
  category: egress-contract
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: repository_manifest_conditional
  shared_service_scope: in_scope
  rationale: 'repository_manifest_conditional: no repository-owned Istio resource or Kubernetes manifest exists (disabled_domain_presence kubernetes_manifest_files_present false).'
- control_id: AKS-ISTIO-011
  standard: aks-istio
  title: Sidecar startup and shutdown dependencies are validated
  severity: high
  category: lifecycle
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: integration_dependent
  shared_service_scope: in_scope
  reason_code: INT
  reason: integration_unconfirmed_in_repository
  rationale: Sidecar startup and drain ordering are integration-dependent (EV-G-066).
- control_id: AKS-ISTIO-012
  standard: aks-istio
  title: Graceful shutdown drains traffic and completes bounded in-flight work
  severity: critical
  category: lifecycle
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-002
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: 'Termination loses in-flight work that exceeds the 30 s graceful phase: long health-claims waits, SMTP batches and seven-day topic scans run on request threads without a shutdown check (EV-B-078, EV-F-046, EV-D-025).'
  sub_criteria:
  - sub_criterion: preStop and terminationGracePeriodSeconds
    status: not_assessed
    basis: External (EG-G-001).
- control_id: AKS-ISTIO-013
  standard: aks-istio
  title: Regional identity and routing outcomes are observable
  severity: medium
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-018
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Logs and metrics carry no region, cluster or workload identity and requests carry no correlation (observability_B.region_or_zone_tags, mdc_or_correlation_id_usage_files 0).
- control_id: AKS-ISTIO-014
  standard: aks-istio
  title: Business throughput and stuck-work conditions are observable
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Pod health stays UP while Kafka consumption stops or loops on errors; no throughput, lag or last-poll signal exists (EV-D-017, EV-D-033, EV-G-047).
- control_id: AKS-ISTIO-015
  standard: aks-istio
  title: Fallback paths are independently bounded, durable, and observable
  severity: critical
  category: fallback
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-014
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: 'Fallback outcomes are silent: failed diff counts become 200 responses and failed per-UPC lookups become non-differences without durable recovery state (EV-F-022, EV-F-023, EV-E-151).'
- control_id: AKS-ISTIO-016
  standard: aks-istio
  title: Repository-owned workload security avoids embedded credentials and sensitive telemetry
  severity: critical
  category: security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-022
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: 'Repository configuration commits credentials: application-local.yml.example, which is packaged with the resources, holds literal MongoDB usernames, passwords and hosts for two databases (EV-B-046); create_test_user.py hard-codes a MongoDB user and password (EV-E-051); application-test.yml holds credential values (EV-B-050, test_config_keys_B.redaction_notice); and application.yml defaults the Spring Security user password (EV-B-029).'
- control_id: AKS-ISTIO-017
  standard: aks-istio
  title: Repository-owned topology and disruption settings are evidence items, not assumed facts
  severity: high
  category: availability
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: repository_manifest_conditional
  shared_service_scope: in_scope
  rationale: 'repository_manifest_conditional: no repository-owned Helm chart or Kubernetes manifest exists (disabled_domain_presence helm_chart_files_present false).'
- control_id: AKS-ISTIO-018
  standard: aks-istio
  title: Fault tests cover proxy, dependency, pod, and ownership transitions
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-020
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: No test covers readiness transitions, graceful termination, timeout coordination or active-active behavior (health_related_tests java_test_classes 0).
```

## 2. Findings

### 2.1 Finding Index

| ID | Title | Severity | Class | Primary control | Related controls | Status |
|----|-------|----------|-------|-----------------|------------------|--------|
| F-001 | Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready | critical | resiliency | APP-AA-007 | MONGO-014, AKS-ISTIO-001, AKS-ISTIO-003, APP-AA-009 | verified |
| F-002 | Long-running synchronous request work exceeds the 30 s graceful shutdown phase and has no termination behavior | critical | resiliency | JVM-016 | APP-AA-017, AKS-ISTIO-012 | verified |
| F-003 | Kafka consumer failure, lag and staleness produce no health, metric or alertable signal | critical | resiliency | APP-AA-016 | KAFKA-007, APP-KAFKA-004, APP-OBS-002, AKS-ISTIO-014 | verified |
| F-004 | Outbound RestClient calls have no explicit deadline, no transient-failure retry and no token invalidation on 401 | critical | resiliency | APP-AA-004 | HTTP-001, APP-AA-005, APP-HTTP-004 | verified |
| F-005 | MongoDB operations have no socket-read, operation or query time limit, and configuration cannot add one | critical | resiliency | MONGO-006 | none | verified |
| F-006 | Dependency work runs on Tomcat request threads with no bulkhead, concurrency limit or circuit breaker | high | resiliency | APP-AA-006 | APP-HTTP-002, HTTP-003 | verified |
| F-007 | Blocking work runs on unbounded and nested pools and the JDK common pool, and request threads wait without bounds | critical | resiliency | JVM-010 | APP-ASYNC-002, APP-HTTP-001, HTTP-002 | verified (amended: AMEND-2026-12-11-002, disposition rejected) |
| F-008 | MongoDB write concern, read concern and read-your-writes sessions are left to defaults, contrary to the approved Atlas consistency contract | critical | resiliency | MONGO-002 | MONGO-003, MONGO-004 | verified |
| F-009 | Record-scoped documents carry no owningRegion, so writes cannot follow the approved Atlas zone-ownership contract | critical | resiliency | MONGO-011 | none | verified (amended: AMEND-2026-12-11-002, disposition rejected) |
| F-010 | Attribute and ODS edits and their audit rows are separate non-transactional writes, and audit failures are swallowed | critical | resiliency | MONGO-009 | APP-DB-003 | verified (amended: AMEND-2026-12-11-002, disposition rejected) |
| F-011 | Mutating operations and external side effects carry no operation identity or send record | critical | resiliency | APP-AA-011 | MONGO-008, JVM-019 | verified |
| F-012 | Kafka statistics and scan progress live in per-pod memory, and consumer restarts re-append the replayed window | critical | resiliency | KAFKA-003 | APP-AA-010 | verified (amended: AMEND-2026-12-11-002, disposition rejected) |
| F-013 | The consumed topic is a compile-time literal, contrary to the approved contract to bind both regional origin topics | critical | resiliency | KAFKA-011 | KAFKA-012, KAFKA-ATLAS-002, APP-CONF-014 | verified (amended: AMEND-2026-12-11-002, disposition rejected) |
| F-014 | Failed health-claims comparisons are reported as complete results or as HTTP 200 responses | critical | resiliency | APP-CORRECT-002 | APP-WEB-002, APP-FALLBACK-001, AKS-ISTIO-015 | verified (amended: AMEND-2026-12-11-002, disposition rejected) |
| F-015 | The attribute mapping is loaded once at startup and stays empty for the life of the pod after a MongoDB failure | high | resiliency | APP-AA-014 | none | verified |
| F-016 | Response caches have no TTL or eviction, cache 404 responses, and keep serving data this application has changed | high | resiliency | APP-CACHE-003 | APP-CACHE-001, APP-CACHE-004, APP-CACHE-006 | verified (amended: AMEND-2026-12-11-002, disposition rejected) |
| F-017 | Unbounded MongoDB result sets and in-memory collections can exhaust the heap | high | resiliency | MONGO-017 | JVM-004, APP-CACHE-002 | verified |
| F-018 | Telemetry has no region identity, MongoDB command metrics or propagated correlation | high | resiliency | APP-OBS-003 | APP-AA-015, AKS-ISTIO-013, MONGO-020 | verified |
| F-019 | The publish API base URL defaults to a development host in westus, and the SMTP host has a hard-coded default | critical | resiliency | APP-AA-002 | none | verified (amended: AMEND-2026-12-11-002, disposition rejected) |
| F-020 | No automated test exists, so timeout, health transition, shutdown, replay, Atlas election and regional behavior is unverified | critical | resiliency | APP-AA-018 | MONGO-021, KAFKA-008, KAFKA-AA-006, KAFKA-ATLAS-003, AKS-ISTIO-018 | verified |
| F-021 | Concurrent updates have no optimistic concurrency: whole-document replaces, read-then-write upgrades and read-checked uniqueness | critical | non_resiliency | MONGO-010 | APP-AA-012 | verified |
| F-022 | Credentials are committed in repository files, including MongoDB passwords in the packaged example configuration | critical | non_resiliency | AKS-ISTIO-016 | MONGO-018 | verified |
| F-023 | State-changing and administrative APIs require no authentication | high | non_resiliency | APP-API-001 | none | verified |
| F-024 | The whole UserProfile, including the password field, is stored in the MongoDB session store | high | non_resiliency | APP-LOG-002 | none | verified |
| F-025 | Declared health, session and email-switch keys never bind or are never read, and bound configuration is not validated | high | non_resiliency | APP-CONF-013 | APP-CONF-012 | verified |
| F-026 | Dynamic and off-BOM dependency versions can change runtime behavior without any regression test | medium | non_resiliency | APP-SUPPLY-001 | none | verified |

Severity is taken from the primary control front matter. Resiliency findings are listed first. Remediation priority is not assigned in Step 2; Step 3A assigns it under `grounding/governance/remediation-prioritization.md`.

### F-001: Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready

Probes are enabled only through the deprecated alias management.health.probes.enabled, and no management.endpoint.health.group key exists, so the readiness group contains only readinessState and the liveness group only livenessState. The mongo contributor, a composite over meitemGoldenrecordMongoTemplate and meitemDevMongoTemplate, participates only in the aggregate /msp-golden-record/management/health endpoint, as do mail and, when simsdb2.enabled is true, db. No custom HealthIndicator exists. Every item, statistics, login and session request depends on MongoDB, yet the readiness group cannot report it. The aggregate checks run on request threads with no health timeout or caching, and the mongo check is bounded only by driver defaults (30 s server selection, unbounded socket read).

Risk: When MongoDB server selection fails in a region, for example during an Atlas zone primary election or a network partition (CFS-A-002), every pod keeps reporting readiness UP (CFS-A-012). Kubernetes and any regional traffic manager keep routing requests to pods that can only return 500 errors or hang on MongoDB, and session-bearing requests fail in the session filter. The approved Atlas Readiness row requires readiness to follow driver server selection without making every pod unready on a single zone primary loss; the repository provides neither signal, so traffic cannot be withdrawn and recovery cannot be verified from health.

```yaml
finding:
  finding_id: F-001
  title: Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-AA-007 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-007
  related_control_ids:
  - MONGO-014
  - AKS-ISTIO-001
  - AKS-ISTIO-003
  - APP-AA-009
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  control_activation:
  - control_id: APP-AA-007
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: MONGO-014
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-001
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  - control_id: AKS-ISTIO-003
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  - control_id: APP-AA-009
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: Probes are enabled only through the deprecated alias management.health.probes.enabled, and no management.endpoint.health.group key exists, so the readiness group contains only readinessState and the liveness group only livenessState. The mongo contributor, a composite over meitemGoldenrecordMongoTemplate and meitemDevMongoTemplate, participates only in the aggregate /msp-golden-record/management/health endpoint, as do mail and, when simsdb2.enabled is true, db. No custom HealthIndicator exists. Every item, statistics, login and session request depends on MongoDB, yet the readiness group cannot report it. The aggregate checks run on request threads with no health timeout or caching, and the mongo check is bounded only by driver defaults (30 s server selection, unbounded socket read).
  risk_statement: When MongoDB server selection fails in a region, for example during an Atlas zone primary election or a network partition (CFS-A-002), every pod keeps reporting readiness UP (CFS-A-012). Kubernetes and any regional traffic manager keep routing requests to pods that can only return 500 errors or hang on MongoDB, and session-bearing requests fail in the session filter. The approved Atlas Readiness row requires readiness to follow driver server selection without making every pod unready on a single zone primary loss; the repository provides neither signal, so traffic cannot be withdrawn and recovery cannot be verified from health.
  implementation_boundary: 'Repository-owned health configuration and contributors: readiness group membership in application.yml (or a custom contributor) that reflects MongoDB server selection, with bounded and cached checks, while liveness stays dependency-free. Step 2 does not choose group members or thresholds; the zone-aware readiness semantics come from the approved Atlas contract.'
  evidence_boundary: Deployed probe paths, thresholds and termination settings are externally owned and remain evidence gap EG-G-001; no finding is made against them. Mail and Db2 participation is not assessed because smtp-mail and ibm-db2 have no registry standard.
  related_step1_items:
  - EG-G-001
  - EG-G-002
  - UNC-G-004
  - UNC-G-003
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - traffic_eligibility
    - availability
    failure_scenario: MongoDB server selection fails for a region during an Atlas election or partition while pods stay up (CFS-A-002, CFS-A-012).
    target_architecture_element: TAE-A-011 readiness and liveness contract for MongoDB; TAE-A-003 authoritative state; TAE-A-009 JVM runtime target on AKS
    causal_mechanism: Readiness is computed only from framework availability state, so no MongoDB signal can change traffic eligibility.
    material_impact: Requests keep reaching pods that cannot serve them, and readiness cannot confirm recovery after the election ends.
    non_resiliency_category: not_applicable
    classification_rationale: Repository configuration demonstrates the readiness group composition; the scenario is an approved credible failure with an approved readiness contract (EV-A-130); the traffic-eligibility impact is direct.
    credible_failure_scenario_refs:
    - CFS-A-002
    - CFS-A-012
  repository_evidence:
  - evidence_id: EV-F-001-01
    inventory_evidence_ref: EV-G-018
    repository_path: source/src/main/resources/application.yml
    symbol: probes
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 386316fa96ed2546daf709690dbbd140b36eddca54058278f9bb9294ce5b97c9
    original_line_range:
      start_line: 107
      end_line: 111
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "  health:\r\n    diskspace:\r\n      enabled: false\r\n    probes:\r\n      enabled: true"
  - evidence_id: EV-F-001-02
    inventory_evidence_ref: EV-G-015
    repository_path: source/src/main/resources/application.yml
    symbol: base-path
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: adb42c343e0e8096000257f441dc8451738ff5cd17b0a5f82dd4746af185f553
    original_line_range:
      start_line: 90
      end_line: 93
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    web:\r\n      exposure:\r\n        include: [ 'health', 'info', 'prometheus','metrics' ]\r\n      base-path: /management"
  - evidence_id: EV-F-001-03
    inventory_evidence_ref: EV-G-016
    repository_path: source/src/main/resources/application.yml
    symbol: show-details
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 5c8bb7e388fdfd9525ad891d1b3482e5cc3b2f4a1acfcc15658848b6a51eb176
    original_line_range:
      start_line: 94
      end_line: 103
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    health:\r\n      show-details: always\r\n      diskspace:\r\n        enabled: false\r\n      status:\r\n        http-mapping:\r\n          UP: 200\r\n          UNKNOWN: 400\r\n          DOWN: 500\r\n          OUT_OF_SERVICE: 503"
  - evidence_id: EV-F-001-04
    inventory_evidence_ref: EV-G-024
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: meitemGoldenrecordMongoTemplate
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7ca3e17ab8cc79a4b3821eff64b0c50da542d27678e54b63fd5147026af1117e
    original_line_range:
      start_line: 40
      end_line: 70
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Primary\r\n    @Bean(name = \"meitemGoldenrecordMongoTemplate\")\r\n    public MongoTemplate meitemGoldenrecordMongoTemplate(GoldenItemRecordReadConverter readConverter) throws Exception {\r\n        LOGGER.info(\"Creating Golden Record MongoTemplate...\");\r\n        try {\r\n\r\n            MongoDatabaseFactory factory = meitemGoldenrecordFactory(meitemGoldenRecordConfig);\r\n            \r\n            // Create custom conversions\r\n            MongoCustomConversions customConversions = new MongoCustomConversions(\r\n                    Arrays.asList(readConverter));\r\n            \r\n            // Create mapping context\r\n            MongoMappingContext mappingContext = new MongoMappingContext();\r\n            \r\n            // Create converter with custom conversions\r\n            MappingMongoConverter converter = new MappingMongoConverter(\r\n                    new DefaultDbRefResolver(factory), mappingContext);\r\n            converter.setCustomConversions(customConversions);\r\n            converter.setTypeMapper(new DefaultMongoTypeMapper(null)); \r\n            converter.afterPropertiesSet();\r\n            \r\n            LOGGER.info(\"Successfully created Golden Record MongoTemplate\");\r\n            return new MongoTemplate(factory, converter);\r\n        } catch (Exception e) {\r\n            LOGGER.error(\"Failed to create Golden Record MongoTemplate\");\r\n            LOGGER.error(\"  Error Message: {}\", e.getMessage());\r\n            LOGGER.error(\"  Error Type: {}\", e.getClass().getName());\r\n            throw e;\r\n        }\r\n    }"
  - evidence_id: EV-F-001-05
    inventory_evidence_ref: EV-G-026
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: meitemDevMongoTemplate
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 954b59b1996771ed5d87ef7c6a268cd28ed9d69289af6f60a801c3c116b923a7
    original_line_range:
      start_line: 93
      end_line: 117
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Bean(name = \"meitemDevMongoTemplate\")\r\n    public MongoTemplate meitemDevMongoTemplate() throws Exception {\r\n        LOGGER.info(\"Creating Dev MongoTemplate...\");\r\n        try {\r\n\r\n            MongoDatabaseFactory factory = meitemDevFactory(meitemDevConfig);\r\n            \r\n            // Create mapping context\r\n            MongoMappingContext mappingContext = new MongoMappingContext();\r\n            \r\n            // Create converter\r\n            MappingMongoConverter converter = new MappingMongoConverter(\r\n                    new DefaultDbRefResolver(factory), mappingContext);\r\n            converter.setTypeMapper(new DefaultMongoTypeMapper(null)); \r\n            converter.afterPropertiesSet();\r\n            \r\n            LOGGER.info(\"Successfully created Dev MongoTemplate\");\r\n            return new MongoTemplate(factory, converter);\r\n        } catch (Exception e) {\r\n            LOGGER.error(\"Failed to create Dev MongoTemplate\");\r\n            LOGGER.error(\"  Error Message: {}\", e.getMessage());\r\n            LOGGER.error(\"  Error Type: {}\", e.getClass().getName());\r\n            throw e;\r\n        }\r\n    }"
```

### F-002: Long-running synchronous request work exceeds the 30 s graceful shutdown phase and has no termination behavior

server.shutdown and spring.lifecycle.timeout-per-shutdown-phase are not set, so the Boot 3.4 defaults apply: graceful shutdown with a 30 s phase, and readiness moves to REFUSING_TRAFFIC at context close. Request handlers run work that is far longer than that phase and never observes shutdown: countDifferences waits up to 30 minutes for a health-claims scan, the health-claims CSV email request sends up to 1000 SMTP messages in one loop, and the debug endpoint creates a KafkaConsumer that scans up to seven days of MEITEM-GOLDEN-RECORD. The only lifecycle hook, KafkaMessageCountService.stopConsumers, sets a flag and logs; it neither wakes nor joins the consumer threads.

Risk: On every rolling update, rescheduling or scale-in (CFS-A-006), requests still running when the 30 s phase ends are cut. A CSV email request stops after an unknown number of parts with no record of what was sent, so a repeat resends earlier parts; long scans and waits end in errors for the caller. Because termination happens routinely on AKS, partial external effects and failed user operations recur during normal operations, not only during incidents.

```yaml
finding:
  finding_id: F-002
  title: Long-running synchronous request work exceeds the 30 s graceful shutdown phase and has no termination behavior
  finding_status: verified
  severity: critical
  severity_basis: primary control JVM-016 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: JVM-016
  related_control_ids:
  - APP-AA-017
  - AKS-ISTIO-012
  standards:
  - standard: jvm-runtime
    standard_id: JVM-RUNTIME-RESILIENCY
    version: 1.1.0
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  control_activation:
  - control_id: JVM-016
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: repository_pattern_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-AA-017
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-012
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  shared_service_scope:
    jvm-runtime: runtime standard (no shared-service scope block)
    application: master standard (application scope)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: 'server.shutdown and spring.lifecycle.timeout-per-shutdown-phase are not set, so the Boot 3.4 defaults apply: graceful shutdown with a 30 s phase, and readiness moves to REFUSING_TRAFFIC at context close. Request handlers run work that is far longer than that phase and never observes shutdown: countDifferences waits up to 30 minutes for a health-claims scan, the health-claims CSV email request sends up to 1000 SMTP messages in one loop, and the debug endpoint creates a KafkaConsumer that scans up to seven days of MEITEM-GOLDEN-RECORD. The only lifecycle hook, KafkaMessageCountService.stopConsumers, sets a flag and logs; it neither wakes nor joins the consumer threads.'
  risk_statement: On every rolling update, rescheduling or scale-in (CFS-A-006), requests still running when the 30 s phase ends are cut. A CSV email request stops after an unknown number of parts with no record of what was sent, so a repeat resends earlier parts; long scans and waits end in errors for the caller. Because termination happens routinely on AKS, partial external effects and failed user operations recur during normal operations, not only during incidents.
  implementation_boundary: 'Repository-owned request handling and lifecycle: bounded or cancellable long-running request work, a shutdown check or hand-off for multi-part sends, and an explicit shutdown phase that matches the platform grace period. Step 2 does not choose budgets; terminationGracePeriodSeconds and preStop are external (EG-G-001).'
  evidence_boundary: Boot defaults were verified from cached 3.4.12 and 3.5.4 metadata (S2-FWV-001); 3.4.13 is not cached (UNC-G-001). Container signal delivery depends on the disabled container build (EG-G-003). Duplicate sends after a repeat are evaluated in F-011.
  related_step1_items:
  - EG-G-001
  - EG-F-003
  - EG-G-003
  - UNC-G-001
  - UNC-F-006
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - graceful_termination
    - traffic_eligibility
    failure_scenario: A pod is terminated by a rolling update, rescheduling or scale-in while long requests are in flight (CFS-A-006).
    target_architecture_element: TAE-A-009 JVM runtime target on AKS (graceful_shutdown and readiness_withdrawal required); TAE-A-010 AKS platform capability
    causal_mechanism: Request work longer than the 30 s graceful phase runs without shutdown checks or bounded duration.
    material_impact: In-flight operations are cut during routine pod termination, leaving partial SMTP batches and failed long requests.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows request work exceeding the default shutdown phase and no termination handling; the approved runtime target requires graceful shutdown; the failure is triggered by routine AKS termination.
    credible_failure_scenario_refs:
    - CFS-A-006
  repository_evidence:
  - evidence_id: EV-F-002-01
    inventory_evidence_ref: EV-B-078
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
    symbol: TimeUnit.MINUTES
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 10257fd9105f865c3b390b665facb160ae9c636cfb2cf5f24b3f2c506268e035
    original_line_range:
      start_line: 77
      end_line: 86
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "        CompletableFuture<Map<String, Object>> existing = inflight.get(cacheKey);\r\n        if (existing != null) {\r\n            try { return existing.get(30, TimeUnit.MINUTES); }\r\n            catch (Exception e) { logger.warn(\"Coalesced wait failed: {}\", e.getMessage()); }\r\n        }\r\n        CompletableFuture<Map<String, Object>> myFuture = CompletableFuture.supplyAsync(() ->\r\n                computeUncached(upc, groupCode, hasLiData, source, cacheKey), executor);\r\n        inflight.put(cacheKey, myFuture);\r\n        try {\r\n            return myFuture.get(30, TimeUnit.MINUTES);"
  - evidence_id: EV-F-002-02
    inventory_evidence_ref: EV-F-046
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
    symbol: mailSender.send
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6c02166bc3e7a332a0320be610abc8f9fe3c93d765b3a6a5d97cbfd5d8e1ac36
    original_line_range:
      start_line: 96
      end_line: 141
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        int sentChunks = 0;\r\n        int upcsSent = 0;\r\n        int partNum = 0;\r\n        String cursor = null;\r\n        while (true) {\r\n            Map<String, Object> chunkResp = goldenItemRecordService.getHealthClaimsChunkAfter(upcFilter, groupCode, hasLiData, source, cursor, chunkSizeUpcs);\r\n            @SuppressWarnings(\"unchecked\")\r\n            List<Map<String, Object>> chunk = (List<Map<String, Object>>) chunkResp.getOrDefault(\"items\", Collections.emptyList());\r\n            if (chunk.isEmpty()) break;\r\n            partNum++;\r\n\r\n            String csv = buildHealthClaimsCsv(chunk);\r\n            byte[] csvBytes = csv.getBytes(StandardCharsets.UTF_8);\r\n\r\n            int startIdx = upcsSent + 1;\r\n            int endIdx   = upcsSent + chunk.size();\r\n            String filename = \"health-claims-\" + stamp + \"-part-\"\r\n                    + String.format(\"%03d\", partNum)\r\n                    + (totalChunks > 0 ? \"-of-\" + String.format(\"%03d\", totalChunks) : \"\")\r\n                    + \".csv\";\r\n\r\n            String subject = \"MSP Golden Record — Health Claims Export — Part \"\r\n                    + partNum + (totalChunks > 0 ? \" of \" + totalChunks : \"\")\r\n                    + \" (UPCs \" + startIdx + \"–\" + endIdx + \")\";\r\n            String html = buildHealthClaimsChunkEmailBody(partNum, totalChunks, startIdx, endIdx,\r\n                    chunk.size(), upcFilter, asOf, filename);\r\n\r\n            MimeMessage message = mailSender.createMimeMessage();\r\n            MimeMessageHelper helper = new MimeMessageHelper(message, true, \"UTF-8\");\r\n            helper.setFrom(fromAddress);\r\n            helper.setTo(emails.toArray(new String[0]));\r\n            helper.setSubject(subject);\r\n            helper.setText(html, true);\r\n            helper.addAttachment(filename, new ByteArrayResource(csvBytes), \"text/csv\");\r\n\r\n            mailSender.send(message);\r\n            sentChunks++;\r\n            upcsSent += chunk.size();\r\n            log.info(\"Health Claims chunk {} sent ({} UPCs, {} bytes) to {}\",\r\n                    partNum, chunk.size(), csvBytes.length, emails);\r\n\r\n            Boolean hasMore = (Boolean) chunkResp.get(\"hasMore\");\r\n            cursor = (String) chunkResp.get(\"lastId\");\r\n            if (hasMore == null || !hasMore || cursor == null) break;\r\n            if (partNum >= 1000) break; // safety\r\n        }"
  - evidence_id: EV-F-002-03
    inventory_evidence_ref: EV-D-025
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: findItemMessagesFromKafkaLast7Days
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 681268fc01e591862e63d7b8f8bdd87f096b079232baa467b3dc05a520e4a9ae
    original_line_range:
      start_line: 451
      end_line: 473
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public List<Map<String, Object>> findItemMessagesFromKafkaLast7Days(String itemId, int limit, boolean imageChangeOnly) throws Exception {\r\n        long startMs = System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7);\r\n        List<Map<String, Object>> out = new ArrayList<>();\r\n        if (itemId == null || itemId.isBlank() || limit <= 0) return out;\r\n\r\n        for (String topicName : WATCH_TOPICS) {\r\n            if (out.size() >= limit) break;\r\n            try (KafkaConsumer<String, String> consumer = new KafkaConsumer<>(buildConsumerProps())) {\r\n                List<TopicPartition> partitions = resolvePartitions(topicName);\r\n                consumer.assign(partitions);\r\n\r\n                Map<TopicPartition, Long> query = new HashMap<>();\r\n                for (TopicPartition tp : partitions) query.put(tp, startMs);\r\n                Map<TopicPartition, org.apache.kafka.clients.consumer.OffsetAndTimestamp> starts =\r\n                        consumer.offsetsForTimes(query, Duration.ofSeconds(30));\r\n\r\n                for (TopicPartition tp : partitions) {\r\n                    var oat = starts.get(tp);\r\n                    if (oat == null) consumer.seekToEnd(List.of(tp));\r\n                    else consumer.seek(tp, oat.offset());\r\n                }\r\n\r\n                Map<TopicPartition, Long> endOffsets = consumer.endOffsets(partitions, Duration.ofSeconds(30));"
  - evidence_id: EV-F-002-04
    inventory_evidence_ref: EV-G-041
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: '@PreDestroy'
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 15f2551838f28c86284d108599745da082306803c33dde38f3a0594fab1191e6
    original_line_range:
      start_line: 126
      end_line: 130
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @PreDestroy\r\n    public void stopConsumers() {\r\n        running.set(false);\r\n        logger.info(\"Stopping Kafka listener threads...\");\r\n    }"
  - evidence_id: EV-F-002-05
    inventory_evidence_ref: EV-F-050
    repository_path: source/src/main/resources/application.yml
    symbol: server
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 4ab45b9e1e6b4d9e0aa40e28c7fbdaa65626c015d5878a2991052a52ee5dd565
    original_line_range:
      start_line: 1
      end_line: 4
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "server:\r\n  servlet:\r\n    context-path: /msp-golden-record\r\n  port: 8080"
```

### F-003: Kafka consumer failure, lag and staleness produce no health, metric or alertable signal

The 24 hour and seven-day consumer threads catch every exception, log a WARN with the message only, sleep 15 s and restart without limit. After catch-up, a broker outage makes poll return empty batches with no exception, so nothing is logged and the caught-up flags stay true; the count APIs then keep returning cacheFresh true with stale counts. topicLastPollMs is written on every poll and never read. There is no Kafka health contributor, lag or poll-age metric, custom meter or Prometheus registry; the only catch-up signal is the cacheFresh and refreshInProgress fields of API responses.

Risk: When the regional Kafka cluster becomes unavailable or a consumer keeps failing (CFS-A-003), the service keeps reporting fresh statistics and healthy pods. Operators cannot detect that the dashboard has stopped counting, cannot tell which replica or region is affected, and cannot verify recovery after the cluster returns (CFS-A-012). Wrong publish statistics are presented as current for as long as the condition lasts.

```yaml
finding:
  finding_id: F-003
  title: Kafka consumer failure, lag and staleness produce no health, metric or alertable signal
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-AA-016 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-016
  related_control_ids:
  - KAFKA-007
  - APP-KAFKA-004
  - APP-OBS-002
  - AKS-ISTIO-014
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: confluent-kafka
    standard_id: confluent-kafka
    version: 3.2.0
    grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  control_activation:
  - control_id: APP-AA-016
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: KAFKA-007
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-KAFKA-004
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-OBS-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-014
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  shared_service_scope:
    application: master standard (application scope)
    confluent-kafka: in_scope (approved_application_architecture_context)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: The 24 hour and seven-day consumer threads catch every exception, log a WARN with the message only, sleep 15 s and restart without limit. After catch-up, a broker outage makes poll return empty batches with no exception, so nothing is logged and the caught-up flags stay true; the count APIs then keep returning cacheFresh true with stale counts. topicLastPollMs is written on every poll and never read. There is no Kafka health contributor, lag or poll-age metric, custom meter or Prometheus registry; the only catch-up signal is the cacheFresh and refreshInProgress fields of API responses.
  risk_statement: When the regional Kafka cluster becomes unavailable or a consumer keeps failing (CFS-A-003), the service keeps reporting fresh statistics and healthy pods. Operators cannot detect that the dashboard has stopped counting, cannot tell which replica or region is affected, and cannot verify recovery after the cluster returns (CFS-A-012). Wrong publish statistics are presented as current for as long as the condition lasts.
  implementation_boundary: 'Repository-owned observability for the consumer threads: a staleness or last-poll signal, consumer error and restart metrics, and a health or status signal that does not change traffic eligibility. Step 2 does not choose metric names, thresholds or whether the signal belongs in readiness (Kafka participation in readiness is correctly absent, KAFKA-AA-004).'
  evidence_boundary: Agent-side telemetry export is outside the enabled scope (UNC-F-004). Deployed alerting is external.
  related_step1_items:
  - EG-D-001
  - UNC-D-005
  - UNC-F-004
  dependency_context:
    dependency: confluent-kafka
    operating_scenario: independent_regional_active_active
    scenario_source: approved_application_architecture_context
    context_id: not_provided
    context_version: 1.0.0
    scenario_policy_id: KAFKA-OPERATING-SCENARIO
    scenario_policy_version: 3.4.0
    scenario_rule_id: KAFKA-SCENARIO-006
    scenario_validation_status: consistent
    architecture_confirmation_required: false
    processing_model: stateless_consumer
    regional_processing_model: multi_active
    external_side_effects: none
    kafka_backed_state: none
    conditional_assumptions: []
    related_state_dependencies:
    - mongodb (MDB-INT-001, MDB-INT-002; Atlas Global Cluster target; atlas_kafka_scenario consistent; the Kafka path only reads gr_goldenitemrecord)
    atlas_policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
    atlas_policy_version: 1.0.0
    atlas_resolution_status: consistent
    deployed_topology_verified: false
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - failure_observability
    failure_scenario: The regional Kafka cluster becomes unavailable or a consumer loops on errors (CFS-A-003, CFS-A-012).
    target_architecture_element: TAE-A-006 Kafka operating target; TAE-A-009 JVM runtime target on AKS (runtime_observability required)
    causal_mechanism: Consumer errors are only logged, a post-catch-up outage produces no signal at all, and the freshness flags are never reset by an outage.
    material_impact: Consumer failure cannot be detected and recovery cannot be verified, while stale statistics are served as fresh.
    non_resiliency_category: not_applicable
    classification_rationale: The qualification policy treats observability as resiliency when the absence prevents detecting a service failure or verifying recovery; repository code shows exactly that for the consumer path under an approved credible scenario.
    credible_failure_scenario_refs:
    - CFS-A-003
    - CFS-A-012
  repository_evidence:
  - evidence_id: EV-F-003-01
    inventory_evidence_ref: EV-G-047
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: cacheFresh
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 069241b0d680dd2c0fdd22171e173a9fe1cd0801d8fb719d688fba37b6133529
    original_line_range:
      start_line: 328
      end_line: 358
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    public Map<String, Object> getImageChangeCountByTopicLast24Hours(List<String> topics) {\r\n        long cutoff = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);\r\n        Map<String, Long> counts = new LinkedHashMap<>();\r\n        boolean allCaughtUp = true;\r\n\r\n        for (String topic : topics) {\r\n            ConcurrentLinkedDeque<Long> deque = topicTimestamps.get(topic);\r\n            AtomicBoolean caughtUp = topicCaughtUp.get(topic);\r\n            if (deque == null || caughtUp == null) {\r\n                counts.put(topic, 0L);\r\n                allCaughtUp = false;\r\n            } else {\r\n                pruneTimestamps(deque, cutoff);\r\n                counts.put(topic, (long) deque.size());\r\n                if (!caughtUp.get()) allCaughtUp = false;\r\n            }\r\n        }\r\n\r\n        long total = counts.values().stream().mapToLong(Long::longValue).sum();\r\n        String asOf = ZonedDateTime.now(ZoneId.of(\"America/Los_Angeles\")).format(DISPLAY_FMT);\r\n\r\n        Map<String, Object> response = new LinkedHashMap<>();\r\n        response.put(\"topics\", counts);\r\n        response.put(\"totalImageChanges\", total);\r\n        response.put(\"cacheHit\", true);\r\n        response.put(\"cacheFresh\", allCaughtUp);\r\n        response.put(\"refreshInProgress\", !allCaughtUp);\r\n        response.put(\"computedAtEpochMs\", System.currentTimeMillis());\r\n        response.put(\"asOf\", asOf);\r\n        return response;\r\n    }"
  - evidence_id: EV-F-003-02
    inventory_evidence_ref: EV-D-017
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: Thread.sleep
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7d88a30b87c770fd4fa6680c6d07fe69e7fb88350e84f8659fcf98f4192fc551
    original_line_range:
      start_line: 212
      end_line: 222
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "            } catch (Exception e) {\r\n                if (running.get()) {\r\n                    logger.warn(\"[{}] Consumer error, restarting in 15s: {}\", topicName, e.getMessage());\r\n                    try { Thread.sleep(15_000); } catch (InterruptedException ie) {\r\n                        Thread.currentThread().interrupt();\r\n                        break;\r\n                    }\r\n                }\r\n            }\r\n        }\r\n        logger.info(\"[{}] 24h consumer thread stopped.\", topicName);"
  - evidence_id: EV-F-003-03
    inventory_evidence_ref: EV-D-033
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: topicLastPollMs
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a97cb54e0f29ac085e367bfd3805ae7d091c123e741631caad8b412c9da616f1
    original_line_range:
      start_line: 174
      end_line: 174
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "                    topicLastPollMs.get(topicName).set(System.currentTimeMillis());"
  - evidence_id: EV-F-003-04
    inventory_evidence_ref: EV-G-009
    repository_path: source/build.gradle
    symbol: dependencies
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 262ef85d77312bbd268ad1720eb64ff9b2f8f5b0625838e9cab8c6835b847662
    original_line_range:
      start_line: 44
      end_line: 84
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "dependencies {\r\n    implementation 'org.springframework.boot:spring-boot-starter-mail'\r\n    implementation 'org.springframework.boot:spring-boot-starter-jdbc'\r\n    implementation 'com.ibm.db2:jcc:11.5.9.0'\r\n    implementation 'org.apache.kafka:kafka-clients:3.7.0'\r\n    implementation 'org.apache.poi:poi-ooxml:5.4.1'\r\n    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-spring', version: '5.12.0'\r\n    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-provider-mongo', version: '5.12.0'\r\n    implementation 'org.apache.commons:commons-lang3:3.14.0'\r\n    implementation 'org.springframework.boot:spring-boot-starter-web'\r\n    implementation 'org.springframework.boot:spring-boot-starter-actuator'\r\n    implementation 'io.springfox:springfox-swagger2:2.9.2'\r\n    implementation 'io.springfox:springfox-swagger-ui:3.0.0'\r\n    implementation 'io.springfox:springfox-swagger-common:2.9.2'\r\n    implementation 'org.projectlombok:lombok:1.18.24'\r\n    annotationProcessor 'org.projectlombok:lombok:1.18.24'\r\n    implementation 'org.apache.commons:commons-lang3:3.12.0'\r\n    implementation 'org.mongodb:mongodb-driver-reactivestreams'\r\n    implementation 'commons-io:commons-io:2.18.0'\r\n    implementation 'org.springframework.security:spring-security-crypto:6.4.4'\r\n    implementation 'org.springframework.boot:spring-boot-starter-security'\r\n    implementation 'org.springframework.boot:spring-boot-starter-freemarker'\r\n    implementation 'io.jsonwebtoken:jjwt-api:0.12.5'\r\n    runtimeOnly 'io.jsonwebtoken:jjwt-impl:0.12.5'\r\n    runtimeOnly 'io.jsonwebtoken:jjwt-jackson:0.12.5'\r\n    implementation 'jakarta.persistence:jakarta.persistence-api'\r\n    implementation 'org.springframework.boot:spring-boot-starter-data-mongodb'\r\n    implementation 'org.springframework.session:spring-session-data-mongodb'\r\n    implementation 'org.springframework.boot:spring-boot-starter-validation'\r\n    implementation 'com.microsoft.graph:microsoft-graph:5.+'\r\n    implementation 'com.azure:azure-identity:1.+'\r\n    implementation 'org.springdoc:springdoc-openapi-starter-webmvc-ui:2.8.14'\r\n    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:4.21.0'\r\n    testImplementation 'org.springframework.boot:spring-boot-starter-test'\r\n    testImplementation 'org.junit.jupiter:junit-jupiter-api'\r\n    testImplementation 'org.junit.jupiter:junit-jupiter-engine'\r\n    testImplementation 'org.springframework.security:spring-security-test'\r\n    testImplementation 'org.mockito:mockito-inline:2.13.0'\r\n    testImplementation 'org.mockito:mockito-inline:3.12.4'\r\n    testImplementation 'junit:junit:4.12'\r\n}"
  - evidence_id: EV-F-003-05
    inventory_evidence_ref: EV-D-020
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: Thread.sleep
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 73eb4e62abd5e04b1fb9c0961f8837d9ae91cbd6dc27bf4eb251482eeb22f43d
    original_line_range:
      start_line: 301
      end_line: 311
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "            } catch (Exception e) {\r\n                if (running.get()) {\r\n                    logger.warn(\"[{}] 7d consumer error, restarting in 15s: {}\", topicName, e.getMessage());\r\n                    try { Thread.sleep(15_000); } catch (InterruptedException ie) {\r\n                        Thread.currentThread().interrupt();\r\n                        break;\r\n                    }\r\n                }\r\n            }\r\n        }\r\n        logger.info(\"[{}] 7-day consumer thread stopped.\", topicName);"
```

### F-004: Outbound RestClient calls have no explicit deadline, no transient-failure retry and no token invalidation on 401

PublishGoldenRecordService, LegacyEgOAuthTokenService and LegacyEgEnrichedAttributesService each build a RestClient with RestClient.builder().build() and no request factory, timeout or interceptor. The effective bound depends on which request factory classpath detection selects: Reactor Netty (10 s response timeout, documented 30 s connect) only if reactor-netty-http arrives through the dynamic azure-identity 1.+ dependency, otherwise the JDK client with no connect or read timeout. No call has an overall deadline. The token request runs inside a synchronized method that every enriched-attributes request enters, is attempted once, and is not invalidated when the downstream returns 401; the cached token is reused until two minutes before its expiry, up to a 55 minute fallback.

Risk: A slow or hung GoldenRecord publish API or Legacy EG endpoint (CFS-A-008) holds Tomcat request threads for at least 10 s and, with the JDK factory, without limit. A hung token call blocks every caller of the synchronized token method in that pod. A single transient token failure fails the request with 500, and a revoked or rotated Legacy EG credential keeps failing every call until the cached token expires. Which of these bounds applies can change with an unrelated dependency upgrade.

```yaml
finding:
  finding_id: F-004
  title: Outbound RestClient calls have no explicit deadline, no transient-failure retry and no token invalidation on 401
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-AA-004 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-004
  related_control_ids:
  - HTTP-001
  - APP-AA-005
  - APP-HTTP-004
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: http-client
    standard_id: SPRINGBOOT-HTTP-CLIENT
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-http-client.md
  control_activation:
  - control_id: APP-AA-004
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: HTTP-001
    standard: http-client
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-AA-005
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-HTTP-004
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-003)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: 'PublishGoldenRecordService, LegacyEgOAuthTokenService and LegacyEgEnrichedAttributesService each build a RestClient with RestClient.builder().build() and no request factory, timeout or interceptor. The effective bound depends on which request factory classpath detection selects: Reactor Netty (10 s response timeout, documented 30 s connect) only if reactor-netty-http arrives through the dynamic azure-identity 1.+ dependency, otherwise the JDK client with no connect or read timeout. No call has an overall deadline. The token request runs inside a synchronized method that every enriched-attributes request enters, is attempted once, and is not invalidated when the downstream returns 401; the cached token is reused until two minutes before its expiry, up to a 55 minute fallback.'
  risk_statement: A slow or hung GoldenRecord publish API or Legacy EG endpoint (CFS-A-008) holds Tomcat request threads for at least 10 s and, with the JDK factory, without limit. A hung token call blocks every caller of the synchronized token method in that pod. A single transient token failure fails the request with 500, and a revoked or rotated Legacy EG credential keeps failing every call until the cached token expires. Which of these bounds applies can change with an unrelated dependency upgrade.
  implementation_boundary: 'Repository-owned client construction and token handling: explicit connect, response and overall deadlines per RestClient, bounded retry with backoff for idempotent calls such as the token request, and token invalidation on 401 with a single refresh. Step 2 does not choose values; budgets must fit caller and ingress limits, which are external (EG-E-003).'
  evidence_boundary: The resolved runtime classpath and therefore the effective request factory are unresolved (UNC-E-001, UNC-E-002, EG-E-004). Remote idempotency is external (EG-E-002). Token lifetime is external (EG-E-006).
  related_step1_items:
  - UNC-E-001
  - UNC-E-002
  - EG-E-004
  - EG-E-002
  - EG-E-006
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - dependency_isolation
    - retry_management
    - recovery
    failure_scenario: The GoldenRecord publish API, the Legacy EG token endpoint or the enriched-attributes endpoint is slow, returns transient errors or rejects a rotated credential (CFS-A-008).
    target_architecture_element: TAE-A-001 application deployment target (request path in both regions)
    causal_mechanism: No explicit deadline, a monitor held across an unbounded token call, no retry for an idempotent call and no 401 invalidation.
    material_impact: Request threads stall on a slow dependency, transient errors fail user operations, and credential rotation causes failures until token expiry.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows the missing client policies; the scenario is an approved credible failure for these exact dependencies (CFS-A-008); the impact on request capacity and recovery is direct.
    credible_failure_scenario_refs:
    - CFS-A-008
  repository_evidence:
  - evidence_id: EV-F-004-01
    inventory_evidence_ref: EV-E-010
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
    symbol: RestClient.builder()
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: cb29dbe540570a1ca2db6a66f939ced047d0e5bb050b153204d8af497da67414
    original_line_range:
      start_line: 30
      end_line: 34
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    public PublishGoldenRecordService(GoldenRecordPublishConfig publishConfig) {\r\n        this.publishConfig = publishConfig;\r\n        this.restClient = RestClient.builder()\r\n                .build();\r\n    }"
  - evidence_id: EV-F-004-02
    inventory_evidence_ref: EV-E-013
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
    symbol: RestClient.builder().build()
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7a7531452977507f0192cd1dbf94d44cb0a7add5f0e57a3f37b437b3584f0b74
    original_line_range:
      start_line: 25
      end_line: 36
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private static final Duration TOKEN_EXPIRY_BUFFER = Duration.ofMinutes(2);\r\n\r\n    private final LegacyEgAuthConfig legacyEgAuthConfig;\r\n    private final RestClient restClient;\r\n\r\n    private volatile String cachedAccessToken;\r\n    private volatile Instant cachedExpiresAt = Instant.EPOCH;\r\n\r\n    public LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig) {\r\n        this.legacyEgAuthConfig = legacyEgAuthConfig;\r\n        this.restClient = RestClient.builder().build();\r\n    }"
  - evidence_id: EV-F-004-03
    inventory_evidence_ref: EV-E-014
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
    symbol: LegacyEgOAuthTokenService.resolveDynamicBearerToken
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0ba9819dab01619e745f8818ed71c627c93f760512ad8c6aac92c658e106dc7c
    original_line_range:
      start_line: 42
      end_line: 76
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private synchronized String resolveDynamicBearerToken() {\r\n        Instant now = Instant.now();\r\n        if (hasValue(cachedAccessToken) && cachedExpiresAt.isAfter(now.plus(TOKEN_EXPIRY_BUFFER))) {\r\n            logger.info(\"Reusing cached Legacy EG bearer token; expiresAt={}\", cachedExpiresAt);\r\n            return cachedAccessToken;\r\n        }\r\n\r\n        validateDynamicTokenConfig();\r\n\r\n        MultiValueMap<String, String> form = new LinkedMultiValueMap<>();\r\n        form.add(\"client_id\", legacyEgAuthConfig.getEgTokenClientId().trim());\r\n        form.add(\"client_secret\", legacyEgAuthConfig.getEgTokenClientSecret().trim());\r\n        form.add(\"grant_type\", \"client_credentials\");\r\n\r\n        RestClient.RequestBodySpec request = restClient.post()\r\n                .uri(legacyEgAuthConfig.getEgTokenGenerationUrl().trim())\r\n                .contentType(MediaType.APPLICATION_FORM_URLENCODED);\r\n\r\n        logger.info(\r\n            \"Generating Legacy EG bearer token; tokenUrl={}, clientId={}, grantType=client_credentials\",\r\n            legacyEgAuthConfig.getEgTokenGenerationUrl().trim(),\r\n            legacyEgAuthConfig.getEgTokenClientId().trim());\r\n        OAuthAccessTokenResponse response = request.body(form)\r\n                .retrieve()\r\n                .body(OAuthAccessTokenResponse.class);\r\n\r\n        if (response == null || !hasValue(response.getAccessToken())) {\r\n            throw new IllegalStateException(\"OAuth token endpoint returned no access_token\");\r\n        }\r\n\r\n        cachedAccessToken = response.getAccessToken().trim();\r\n        cachedExpiresAt = resolveExpiry(response, now);\r\n        logger.info(\"Generated Legacy EG bearer token successfully; expiresAt={}\", cachedExpiresAt);\r\n        return cachedAccessToken;\r\n    }"
  - evidence_id: EV-F-004-04
    inventory_evidence_ref: EV-E-016
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
    symbol: LegacyEgOAuthTokenService.resolveExpiry
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e4fd67b73f59e97566cefa8990a3205fc97f8372807ead94e6e0afc797274337
    original_line_range:
      start_line: 87
      end_line: 105
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private Instant resolveExpiry(OAuthAccessTokenResponse response, Instant now) {\r\n        if (hasValue(response.getExpiresOn())) {\r\n            try {\r\n                return Instant.ofEpochSecond(Long.parseLong(response.getExpiresOn().trim()));\r\n            } catch (NumberFormatException ignored) {\r\n                // Fall through to expires_in parsing.\r\n            }\r\n        }\r\n\r\n        if (hasValue(response.getExpiresIn())) {\r\n            try {\r\n                return now.plusSeconds(Long.parseLong(response.getExpiresIn().trim()));\r\n            } catch (NumberFormatException ignored) {\r\n                // Fall through to default expiry.\r\n            }\r\n        }\r\n\r\n        return now.plus(Duration.ofMinutes(55));\r\n    }"
  - evidence_id: EV-F-004-05
    inventory_evidence_ref: EV-E-017
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java
    symbol: LegacyEgEnrichedAttributesService.loadFromLegacyEg
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6753f72b8f7dda7361e9333b52f73efcf7f6c10892c7e19daf8bcc0a8d478418
    original_line_range:
      start_line: 24
      end_line: 43
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,\r\n                                             LegacyEgOAuthTokenService tokenService) {\r\n        this.publishConfig = publishConfig;\r\n        this.tokenService = tokenService;\r\n        this.restClient = RestClient.builder().build();\r\n    }\r\n\r\n    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {\r\n        String endpoint = publishConfig.getLegacyEgEndpoint();\r\n        String bearerToken = tokenService.resolveBearerToken();\r\n        logger.info(\"Calling Legacy EG enriched attributes endpoint: {}\", endpoint);\r\n\r\n        return restClient.post()\r\n                .uri(endpoint)\r\n                .contentType(MediaType.APPLICATION_JSON)\r\n                .headers(headers -> headers.setBearerAuth(bearerToken))\r\n                .body(request)\r\n                .retrieve()\r\n                .toEntity(String.class);\r\n    }"
  - evidence_id: EV-F-004-06
    inventory_evidence_ref: EV-E-041
    repository_path: source/build.gradle
    symbol: spring-boot-starter-web
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a780254b6dac8ee897e8145f12a1fa64f1152fbc2e20c4f04a029a6f5d0a7461
    original_line_range:
      start_line: 45
      end_line: 53
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.springframework.boot:spring-boot-starter-mail'\r\n    implementation 'org.springframework.boot:spring-boot-starter-jdbc'\r\n    implementation 'com.ibm.db2:jcc:11.5.9.0'\r\n    implementation 'org.apache.kafka:kafka-clients:3.7.0'\r\n    implementation 'org.apache.poi:poi-ooxml:5.4.1'\r\n    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-spring', version: '5.12.0'\r\n    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-provider-mongo', version: '5.12.0'\r\n    implementation 'org.apache.commons:commons-lang3:3.14.0'\r\n    implementation 'org.springframework.boot:spring-boot-starter-web'"
```

### F-005: MongoDB operations have no socket-read, operation or query time limit, and configuration cannot add one

Both MongoClients are created with MongoClients.create(new ConnectionString(...)) and no MongoClientSettings. buildMongoConnectionString appends only authSource=admin and ssl=true, and normalizeHost discards everything after the first slash of the configured host, so no URI option such as socketTimeoutMS or timeoutMS can be supplied through environment values. The verified driver 5.2.1 defaults are connect 10 s, server selection 30 s and pool wait 120 s, but socket read 0 (no limit) and no client-side operation timeout; no query sets maxTime.

Risk: During an Atlas election, partition or a half-open connection (CFS-A-002), an in-flight MongoDB read or write can wait indefinitely for a reply. Request threads, health-claims workers, the startup runners and the mongo health contributor all block on the same client, so a region that loses its zone primary can stall instead of failing recoverably as the approved Atlas contract requires. Waits on those threads without timeouts (F-007) extend the stall to callers.

```yaml
finding:
  finding_id: F-005
  title: MongoDB operations have no socket-read, operation or query time limit, and configuration cannot add one
  finding_status: verified
  severity: critical
  severity_basis: primary control MONGO-006 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: MONGO-006
  related_control_ids: []
  standards:
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  control_activation:
  - control_id: MONGO-006
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: Both MongoClients are created with MongoClients.create(new ConnectionString(...)) and no MongoClientSettings. buildMongoConnectionString appends only authSource=admin and ssl=true, and normalizeHost discards everything after the first slash of the configured host, so no URI option such as socketTimeoutMS or timeoutMS can be supplied through environment values. The verified driver 5.2.1 defaults are connect 10 s, server selection 30 s and pool wait 120 s, but socket read 0 (no limit) and no client-side operation timeout; no query sets maxTime.
  risk_statement: During an Atlas election, partition or a half-open connection (CFS-A-002), an in-flight MongoDB read or write can wait indefinitely for a reply. Request threads, health-claims workers, the startup runners and the mongo health contributor all block on the same client, so a region that loses its zone primary can stall instead of failing recoverably as the approved Atlas contract requires. Waits on those threads without timeouts (F-007) extend the stall to callers.
  implementation_boundary: 'Repository-owned MongoDB client construction: explicit socket, operation (timeoutMS) and server-selection settings on both clients, or a supported way to pass URI options. Step 2 does not choose values; they must fit request deadlines and the approved Atlas recovery behavior.'
  evidence_boundary: Server-side and SRV TXT defaults are external (EG-C-002); the driver defaults were verified from cached mongodb-driver-core 5.2.1 for the Boot 3.4.12 BOM (EG-C-008).
  related_step1_items:
  - EG-C-002
  - EG-C-008
  - EG-A-001
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - fault_tolerance
    - availability
    failure_scenario: An Atlas zone primary election or network partition leaves connections half-open or unanswered (CFS-A-002).
    target_architecture_element: TAE-A-005 MongoDB connectivity target; TAE-A-004 Atlas Global Cluster target contract
    causal_mechanism: No socket or operation deadline on any MongoDB operation, and no way to add one through configuration.
    material_impact: Threads block indefinitely on MongoDB during an election or partition instead of failing recoverably.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code fixes the client options and verified driver defaults leave the socket read unbounded; the scenario is approved and credible; the availability impact is direct.
    credible_failure_scenario_refs:
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-005-01
    inventory_evidence_ref: EV-C-006
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: buildMongoConnectionString
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 429ee366a6136fd020cc11afadd7d13a718603d25a91c2aa3fbed8c4b57cee0a
    original_line_range:
      start_line: 204
      end_line: 225
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "        private String buildMongoConnectionString(String urlPrefix, String host, String username, String password) {\r\n                if (urlPrefix == null || urlPrefix.isEmpty()) {\r\n                        throw new IllegalArgumentException(\"MongoDB URL prefix is required\");\r\n                }\r\n                if (host == null || host.isEmpty()) {\r\n                        throw new IllegalArgumentException(\"MongoDB host is required\");\r\n                }\r\n\r\n                String normalizedPrefix = normalizeMongoScheme(urlPrefix);\r\n                String normalizedHost = normalizeHost(host);\r\n                String encodedUsername = encodeMongoCredential(stripWrappingQuotes(username));\r\n                String encodedPassword = encodeMongoCredential(stripWrappingQuotes(password));\r\n\r\n                String credentials = \"\";\r\n                if (!encodedUsername.isEmpty() || !encodedPassword.isEmpty()) {\r\n                        credentials = encodedUsername + \":\" + encodedPassword + \"@\";\r\n                }\r\n\r\n                String connectionString = normalizedPrefix + \"://\" + credentials\r\n                                + normalizedHost + \"/?authSource=admin&ssl=true\";\r\n                return connectionString;\r\n        }"
  - evidence_id: EV-F-005-02
    inventory_evidence_ref: EV-C-007
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: normalizeHost
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 98d3ef0da76e86a24b35134b38ea037f8941de892fbc23f825b71fa32f8f48e0
    original_line_range:
      start_line: 227
      end_line: 253
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        private String normalizeHost(String host) {\r\n                if (host == null) {\r\n                        throw new IllegalArgumentException(\"MongoDB host is missing\");\r\n                }\r\n\r\n                String value = stripWrappingQuotes(host);\r\n                if (value.isEmpty()) {\r\n                        throw new IllegalArgumentException(\"MongoDB host is empty\");\r\n                }\r\n\r\n                int schemeIndex = value.indexOf(\"://\");\r\n                if (schemeIndex >= 0) {\r\n                        value = value.substring(schemeIndex + 3);\r\n                }\r\n\r\n                int atIndex = value.lastIndexOf('@');\r\n                if (atIndex >= 0) {\r\n                        value = value.substring(atIndex + 1);\r\n                }\r\n\r\n                int slashIndex = value.indexOf('/');\r\n                if (slashIndex >= 0) {\r\n                        value = value.substring(0, slashIndex);\r\n                }\r\n\r\n                return value;\r\n        }"
  - evidence_id: EV-F-005-03
    inventory_evidence_ref: EV-C-003
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: meitemGoldenrecordFactory
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b7bf502bc466fcefe46e9ff5a30b389380df36945cf186fe2e0fedca92283f4e
    original_line_range:
      start_line: 72
      end_line: 91
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Primary\r\n    @Bean\r\n    public MongoDatabaseFactory meitemGoldenrecordFactory(final MeitemGoldenRecordPropertiesConfig mongo) throws Exception {\r\n        LOGGER.info(\"Creating Golden Record MongoDatabaseFactory...\");\r\n        \r\n        // Validate configuration\r\n        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {\r\n            throw new IllegalArgumentException(\"meitemgoldenrecord MongoDB host is not configured\");\r\n        }\r\n        \r\n        String connectionString = buildMongoConnectionString(\r\n                mongo.getUrlPrefix(),\r\n                mongo.getHost(),\r\n                mongo.getUsername(),\r\n                mongo.getPassword());\r\n\r\n        return new SimpleMongoClientDatabaseFactory(\r\n                MongoClients.create(new ConnectionString(connectionString)),\r\n                mongo.getDatabase());\r\n    }"
  - evidence_id: EV-F-005-04
    inventory_evidence_ref: EV-C-005
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: meitemDevFactory
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: dcaf41c336fe375d1a24dfb5d2c2c29ff8cfeb01677baaf7907805c2bd60dda6
    original_line_range:
      start_line: 119
      end_line: 138
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Bean\r\n    public MongoDatabaseFactory meitemDevFactory(final MeitemDevPropertiesConfig mongo) throws Exception {\r\n        LOGGER.info(\"Creating Dev MongoDatabaseFactory...\");\r\n        \r\n        // Validate configuration\r\n        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {\r\n            throw new IllegalArgumentException(\"meitemdev MongoDB host is not configured\");\r\n        }\r\n        \r\n        String connectionString = buildMongoConnectionString(\r\n                mongo.getUrlPrefix(),\r\n                mongo.getHost(),\r\n                mongo.getUsername(),\r\n                mongo.getPassword());\r\n\r\n        \r\n        return new SimpleMongoClientDatabaseFactory(\r\n                MongoClients.create(new ConnectionString(connectionString)),\r\n                mongo.getDatabase());\r\n    }"
```

### F-006: Dependency work runs on Tomcat request threads with no bulkhead, concurrency limit or circuit breaker

No resilience4j, circuit breaker, bulkhead, rate limiter or semaphore exists. All outbound HTTP and SMTP work runs synchronously on Tomcat request threads: the health-claims CSV request sends up to 1000 SMTP messages in one loop, every debug request creates its own KafkaConsumer that scans up to seven days of the topic with no concurrency guard, and every message-count request runs describeTopics and two listOffsets calls of up to 30 s each. The three RestClient dependencies share one undifferentiated default timeout profile and, with the expected Reactor Netty factory, the global connection provider. All of these endpoints are under /api/**, which requires no authentication.

Risk: When one dependency degrades (CFS-A-008, CFS-A-009) or a burst of debug or report requests arrives, the calls accumulate on the shared request thread pool with no limit, so unrelated item, statistics and login requests in the same pod lose capacity. Nothing stops traffic to a failing dependency, and per-request Kafka consumers multiply broker load during a cluster disturbance (CFS-A-003).

```yaml
finding:
  finding_id: F-006
  title: Dependency work runs on Tomcat request threads with no bulkhead, concurrency limit or circuit breaker
  finding_status: verified
  severity: high
  severity_basis: primary control APP-AA-006 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-006
  related_control_ids:
  - APP-HTTP-002
  - HTTP-003
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: http-client
    standard_id: SPRINGBOOT-HTTP-CLIENT
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-http-client.md
  control_activation:
  - control_id: APP-AA-006
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-HTTP-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: HTTP-003
    standard: http-client
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-003)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: 'No resilience4j, circuit breaker, bulkhead, rate limiter or semaphore exists. All outbound HTTP and SMTP work runs synchronously on Tomcat request threads: the health-claims CSV request sends up to 1000 SMTP messages in one loop, every debug request creates its own KafkaConsumer that scans up to seven days of the topic with no concurrency guard, and every message-count request runs describeTopics and two listOffsets calls of up to 30 s each. The three RestClient dependencies share one undifferentiated default timeout profile and, with the expected Reactor Netty factory, the global connection provider. All of these endpoints are under /api/**, which requires no authentication.'
  risk_statement: When one dependency degrades (CFS-A-008, CFS-A-009) or a burst of debug or report requests arrives, the calls accumulate on the shared request thread pool with no limit, so unrelated item, statistics and login requests in the same pod lose capacity. Nothing stops traffic to a failing dependency, and per-request Kafka consumers multiply broker load during a cluster disturbance (CFS-A-003).
  implementation_boundary: 'Repository-owned isolation: per-dependency client configuration and concurrency limits, bounded executors or admission control for SMTP batches, Kafka scans and admin queries, and breaker behavior where a dependency fails repeatedly. Step 2 does not choose libraries or limits; capacity data is external.'
  evidence_boundary: Whether Istio provides connection limits is integration-dependent (AKS-ISTIO-009, not_assessed). SMTP-specific behavior is not assessed against a standard because smtp-mail has no registry entry.
  related_step1_items:
  - EG-E-004
  - UNC-E-002
  - EG-E-005
  - EG-D-006
  - EG-D-008
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - dependency_isolation
    - overload_protection
    failure_scenario: One outbound dependency, the SMTP relay or the Kafka cluster degrades, or a burst of heavy requests arrives, while other functions are healthy (CFS-A-008, CFS-A-009, CFS-A-003).
    target_architecture_element: TAE-A-001 application deployment target (request path in both regions); TAE-A-006 Kafka operating target
    causal_mechanism: Unlimited synchronous dependency work on the shared request thread pool with no breaker or per-dependency limit.
    material_impact: One degraded dependency or request type exhausts request capacity for the whole pod.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows the absence of isolation; the scenarios are approved credible failures; capacity exhaustion is a direct dependency-isolation impact.
    credible_failure_scenario_refs:
    - CFS-A-008
    - CFS-A-009
    - CFS-A-003
  repository_evidence:
  - evidence_id: EV-F-006-01
    inventory_evidence_ref: EV-D-039
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
    symbol: getDebugImageChangeItemMessages
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: d004c3654ffe9092de613c018265d5a8472d60a19d4cf3d94e518a67142f0831
    original_line_range:
      start_line: 188
      end_line: 222
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @GetMapping(\"/debug/image-change-item-messages\")\r\n    @Operation(summary = \"Debug raw Kafka messages for itemId\",\r\n            description = \"Returns raw Kafka messages in the last 7 days for the given itemId that match image-change criteria per topic\")\r\n    public ResponseEntity<?> getDebugImageChangeItemMessages(\r\n            @RequestParam String itemId,\r\n            @RequestParam(defaultValue = \"5\") int limit,\r\n            @RequestParam(defaultValue = \"true\") boolean imageChangeOnly) {\r\n        if (itemId == null || itemId.isBlank()) {\r\n            return ResponseEntity.badRequest().body(Map.of(\"error\", \"itemId parameter is required\"));\r\n        }\r\n\r\n        int safeLimit = Math.max(1, Math.min(limit, 20));\r\n        try {\r\n            List<Map<String, Object>> matches = kafkaMessageCountService\r\n                    .findItemMessagesFromKafkaLast7Days(itemId, safeLimit, imageChangeOnly);\r\n\r\n            ZonedDateTime now = ZonedDateTime.now(PACIFIC);\r\n            ZonedDateTime start = now.minusDays(7);\r\n            DateTimeFormatter rangeFmt = DateTimeFormatter.ofPattern(\"MMM d, h:mm a z\");\r\n\r\n            Map<String, Object> response = new LinkedHashMap<>();\r\n            response.put(\"itemId\", itemId);\r\n            response.put(\"windowDays\", 7);\r\n            response.put(\"windowStart\", start.format(rangeFmt));\r\n            response.put(\"windowEnd\", now.format(rangeFmt));\r\n            response.put(\"imageChangeOnly\", imageChangeOnly);\r\n            response.put(\"count\", matches.size());\r\n            response.put(\"messages\", matches);\r\n            return ResponseEntity.ok(response);\r\n        } catch (Exception e) {\r\n            logger.error(\"Failed to fetch debug messages for itemId '{}': {}\", itemId, e.getMessage(), e);\r\n            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)\r\n                    .body(Map.of(\"error\", \"Failed to fetch debug messages: \" + e.getMessage()));\r\n        }\r\n    }"
  - evidence_id: EV-F-006-02
    inventory_evidence_ref: EV-D-025
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: findItemMessagesFromKafkaLast7Days
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 681268fc01e591862e63d7b8f8bdd87f096b079232baa467b3dc05a520e4a9ae
    original_line_range:
      start_line: 451
      end_line: 473
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public List<Map<String, Object>> findItemMessagesFromKafkaLast7Days(String itemId, int limit, boolean imageChangeOnly) throws Exception {\r\n        long startMs = System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7);\r\n        List<Map<String, Object>> out = new ArrayList<>();\r\n        if (itemId == null || itemId.isBlank() || limit <= 0) return out;\r\n\r\n        for (String topicName : WATCH_TOPICS) {\r\n            if (out.size() >= limit) break;\r\n            try (KafkaConsumer<String, String> consumer = new KafkaConsumer<>(buildConsumerProps())) {\r\n                List<TopicPartition> partitions = resolvePartitions(topicName);\r\n                consumer.assign(partitions);\r\n\r\n                Map<TopicPartition, Long> query = new HashMap<>();\r\n                for (TopicPartition tp : partitions) query.put(tp, startMs);\r\n                Map<TopicPartition, org.apache.kafka.clients.consumer.OffsetAndTimestamp> starts =\r\n                        consumer.offsetsForTimes(query, Duration.ofSeconds(30));\r\n\r\n                for (TopicPartition tp : partitions) {\r\n                    var oat = starts.get(tp);\r\n                    if (oat == null) consumer.seekToEnd(List.of(tp));\r\n                    else consumer.seek(tp, oat.offset());\r\n                }\r\n\r\n                Map<TopicPartition, Long> endOffsets = consumer.endOffsets(partitions, Duration.ofSeconds(30));"
  - evidence_id: EV-F-006-03
    inventory_evidence_ref: EV-E-020
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
    symbol: mailSender.send
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0bde1051f6cbfdada3f1cce2cb3314ec076ffe26e305af921f043bb126029c91
    original_line_range:
      start_line: 100
      end_line: 141
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        while (true) {\r\n            Map<String, Object> chunkResp = goldenItemRecordService.getHealthClaimsChunkAfter(upcFilter, groupCode, hasLiData, source, cursor, chunkSizeUpcs);\r\n            @SuppressWarnings(\"unchecked\")\r\n            List<Map<String, Object>> chunk = (List<Map<String, Object>>) chunkResp.getOrDefault(\"items\", Collections.emptyList());\r\n            if (chunk.isEmpty()) break;\r\n            partNum++;\r\n\r\n            String csv = buildHealthClaimsCsv(chunk);\r\n            byte[] csvBytes = csv.getBytes(StandardCharsets.UTF_8);\r\n\r\n            int startIdx = upcsSent + 1;\r\n            int endIdx   = upcsSent + chunk.size();\r\n            String filename = \"health-claims-\" + stamp + \"-part-\"\r\n                    + String.format(\"%03d\", partNum)\r\n                    + (totalChunks > 0 ? \"-of-\" + String.format(\"%03d\", totalChunks) : \"\")\r\n                    + \".csv\";\r\n\r\n            String subject = \"MSP Golden Record — Health Claims Export — Part \"\r\n                    + partNum + (totalChunks > 0 ? \" of \" + totalChunks : \"\")\r\n                    + \" (UPCs \" + startIdx + \"–\" + endIdx + \")\";\r\n            String html = buildHealthClaimsChunkEmailBody(partNum, totalChunks, startIdx, endIdx,\r\n                    chunk.size(), upcFilter, asOf, filename);\r\n\r\n            MimeMessage message = mailSender.createMimeMessage();\r\n            MimeMessageHelper helper = new MimeMessageHelper(message, true, \"UTF-8\");\r\n            helper.setFrom(fromAddress);\r\n            helper.setTo(emails.toArray(new String[0]));\r\n            helper.setSubject(subject);\r\n            helper.setText(html, true);\r\n            helper.addAttachment(filename, new ByteArrayResource(csvBytes), \"text/csv\");\r\n\r\n            mailSender.send(message);\r\n            sentChunks++;\r\n            upcsSent += chunk.size();\r\n            log.info(\"Health Claims chunk {} sent ({} UPCs, {} bytes) to {}\",\r\n                    partNum, chunk.size(), csvBytes.length, emails);\r\n\r\n            Boolean hasMore = (Boolean) chunkResp.get(\"hasMore\");\r\n            cursor = (String) chunkResp.get(\"lastId\");\r\n            if (hasMore == null || !hasMore || cursor == null) break;\r\n            if (partNum >= 1000) break; // safety\r\n        }"
  - evidence_id: EV-F-006-04
    inventory_evidence_ref: EV-D-035
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
    symbol: getMessageCount
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 682e49bbb48ed8abe87f5cf6f306810995c553a40a9f40b30a32c70024c92c38
    original_line_range:
      start_line: 39
      end_line: 80
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @GetMapping(\"/message-count\")\r\n    @Operation(summary = \"Get message count for a Kafka topic\",\r\n               description = \"Returns the number of messages published to the topic from 6AM to 5PM Pacific time today\")\r\n    @ApiResponses({\r\n            @ApiResponse(responseCode = \"200\", description = \"Message count retrieved successfully\"),\r\n            @ApiResponse(responseCode = \"400\", description = \"Invalid topic name\"),\r\n            @ApiResponse(responseCode = \"500\", description = \"Failed to connect to Kafka or retrieve offsets\")\r\n    })\r\n    public ResponseEntity<?> getMessageCount(\r\n            @Parameter(description = \"Kafka topic name\", example = \"MEITEM-goldenpublish-cdc\")\r\n            @RequestParam String topic) {\r\n\r\n        if (topic == null || topic.isBlank()) {\r\n            return ResponseEntity.badRequest().body(Map.of(\"error\", \"topic parameter is required\"));\r\n        }\r\n\r\n        try {\r\n            LocalDate today = LocalDate.now(PACIFIC);\r\n            ZonedDateTime windowStart = today.atTime(6, 0).atZone(PACIFIC);\r\n            ZonedDateTime windowEnd   = today.atTime(17, 0).atZone(PACIFIC);\r\n\r\n            long startMs = windowStart.toInstant().toEpochMilli();\r\n            long endMs   = Math.min(windowEnd.toInstant().toEpochMilli(), System.currentTimeMillis());\r\n\r\n            long count = kafkaMessageCountService.getMessageCountForTimeRange(topic, startMs, endMs);\r\n\r\n            Map<String, Object> response = new LinkedHashMap<>();\r\n            response.put(\"topic\", topic);\r\n            response.put(\"windowStart\", windowStart.format(TIME_FMT));\r\n            response.put(\"windowEnd\", windowEnd.format(TIME_FMT));\r\n            response.put(\"messageCount\", count);\r\n            return ResponseEntity.ok(response);\r\n        } catch (IllegalArgumentException e) {\r\n            logger.warn(\"Topic not found: {}\", topic);\r\n            return ResponseEntity.status(HttpStatus.NOT_FOUND)\r\n                    .body(Map.of(\"error\", e.getMessage()));\r\n        } catch (Exception e) {\r\n            logger.error(\"Failed to retrieve message count for topic '{}': {}\", topic, e.getMessage(), e);\r\n            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)\r\n                    .body(Map.of(\"error\", \"Failed to retrieve message count: \" + e.getMessage()));\r\n        }\r\n    }"
  - evidence_id: EV-F-006-05
    inventory_evidence_ref: EV-E-041
    repository_path: source/build.gradle
    symbol: spring-boot-starter-web
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a780254b6dac8ee897e8145f12a1fa64f1152fbc2e20c4f04a029a6f5d0a7461
    original_line_range:
      start_line: 45
      end_line: 53
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.springframework.boot:spring-boot-starter-mail'\r\n    implementation 'org.springframework.boot:spring-boot-starter-jdbc'\r\n    implementation 'com.ibm.db2:jcc:11.5.9.0'\r\n    implementation 'org.apache.kafka:kafka-clients:3.7.0'\r\n    implementation 'org.apache.poi:poi-ooxml:5.4.1'\r\n    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-spring', version: '5.12.0'\r\n    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-provider-mongo', version: '5.12.0'\r\n    implementation 'org.apache.commons:commons-lang3:3.14.0'\r\n    implementation 'org.springframework.boot:spring-boot-starter-web'"
```

### F-007: Blocking work runs on unbounded and nested pools and the JDK common pool, and request threads wait without bounds

HealthClaimsComparisonService owns a fixed pool of 8 daemon threads with an unbounded queue that is never shut down. Each scan (computeUncached) runs on that pool and submits one task per UPC to the same pool, then waits up to 60 s for each; a request thread waits up to 30 minutes for the scan. ODSRecordService creates a new ForkJoinPool per request and waits on it with get() and no timeout. GoldenItemRecordController.getCombinedDataByUpc runs two blocking MongoDB reads through supplyAsync on the JDK common pool and joins without a timeout, and the health-claims count refresh also uses the common pool.

Risk: When MongoDB or the ODS collections slow down (CFS-A-002) or several distinct scans run, the 8 workers fill with outer scan tasks whose inner per-UPC tasks sit in the unbounded queue until each 60 s wait expires; a scan of up to 100000 UPCs then stalls while request threads wait up to 30 minutes. Common-pool reads share threads with every other common-pool user in the JVM, and unbounded joins tie request threads to slow MongoDB calls. Overload is hidden in queues instead of rejected.

```yaml
finding:
  finding_id: F-007
  title: Blocking work runs on unbounded and nested pools and the JDK common pool, and request threads wait without bounds
  finding_status: verified
  amendment_ids:
  - AMEND-2026-12-11-002
  finding_disposition: rejected
  severity: critical
  severity_basis: primary control JVM-010 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: JVM-010
  related_control_ids:
  - APP-ASYNC-002
  - APP-HTTP-001
  - HTTP-002
  standards:
  - standard: jvm-runtime
    standard_id: JVM-RUNTIME-RESILIENCY
    version: 1.1.0
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: http-client
    standard_id: SPRINGBOOT-HTTP-CLIENT
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-http-client.md
  control_activation:
  - control_id: JVM-010
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: repository_pattern_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-ASYNC-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-HTTP-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: HTTP-002
    standard: http-client
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    jvm-runtime: runtime standard (no shared-service scope block)
    application: master standard (application scope)
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-003)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: HealthClaimsComparisonService owns a fixed pool of 8 daemon threads with an unbounded queue that is never shut down. Each scan (computeUncached) runs on that pool and submits one task per UPC to the same pool, then waits up to 60 s for each; a request thread waits up to 30 minutes for the scan. ODSRecordService creates a new ForkJoinPool per request and waits on it with get() and no timeout. GoldenItemRecordController.getCombinedDataByUpc runs two blocking MongoDB reads through supplyAsync on the JDK common pool and joins without a timeout, and the health-claims count refresh also uses the common pool.
  risk_statement: When MongoDB or the ODS collections slow down (CFS-A-002) or several distinct scans run, the 8 workers fill with outer scan tasks whose inner per-UPC tasks sit in the unbounded queue until each 60 s wait expires; a scan of up to 100000 UPCs then stalls while request threads wait up to 30 minutes. Common-pool reads share threads with every other common-pool user in the JVM, and unbounded joins tie request threads to slow MongoDB calls. Overload is hidden in queues instead of rejected.
  implementation_boundary: 'Repository-owned executor design: separate bounded pools for outer and inner work or non-nested execution, bounded queues with explicit rejection, dedicated executors instead of the common pool, and bounded waits on request threads. Step 2 does not choose sizes; the effective processor count is external (EG-F-002).'
  evidence_boundary: Container CPU allotment, which sets common-pool parallelism, is external (EG-F-002). MongoDB deadlines are evaluated in F-005.
  related_step1_items:
  - EG-F-002
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - overload_protection
    - availability
    failure_scenario: MongoDB or the ODS collections slow down, or several health-claims scans run at once (CFS-A-002).
    target_architecture_element: TAE-A-009 JVM runtime target on AKS; TAE-A-001 application deployment target
    causal_mechanism: Nested tasks on one fixed pool, unbounded queues, the shared common pool and request-thread waits of 30 minutes or without bound.
    material_impact: Worker starvation and long-blocked request threads reduce pod capacity until requests time out at the caller.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows the executor configuration; the slowdown scenario is approved and credible; the starvation mechanism directly removes serving capacity.
    credible_failure_scenario_refs:
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-007-01
    inventory_evidence_ref: EV-F-021
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
    symbol: Executors.newFixedThreadPool
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b5edf9948879b7d7341d3c76a09fcde7596b00efd815b6a84cbe5bdbf5f5c299
    original_line_range:
      start_line: 39
      end_line: 53
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private static final long CACHE_TTL_MS = 10 * 60_000L;\r\n    private static final int WORKER_THREADS = 8;\r\n    private static final int CHUNK_SIZE = 100;\r\n    private static final int MAX_UPCS = 100_000;\r\n    private static final long PER_UPC_TIMEOUT_SEC = 60;\r\n    private static final Pattern CLAIM_PATH = Pattern.compile(\"^claims\\\\[(\\\\d+)\\\\]\\\\.(\\\\w+)$\");\r\n    private static final String[] COMPARE_FIELDS = {\"id\", \"rank\", \"derived\", \"onpack\"};\r\n\r\n    private final ConcurrentHashMap<String, Object[]> cache = new ConcurrentHashMap<>();\r\n    private final ConcurrentHashMap<String, CompletableFuture<Map<String, Object>>> inflight = new ConcurrentHashMap<>();\r\n    private final ExecutorService executor = Executors.newFixedThreadPool(WORKER_THREADS, r -> {\r\n        Thread t = new Thread(r, \"hc-diff-worker\");\r\n        t.setDaemon(true);\r\n        return t;\r\n    });"
  - evidence_id: EV-F-007-02
    inventory_evidence_ref: EV-F-023
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
    symbol: computeUncached
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3608828cdb5b90c08cfdedf10883d8743c67b08d05fb4f2847c9ece7787191da
    original_line_range:
      start_line: 107
      end_line: 155
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private Map<String, Object> computeUncached(String upc, String groupCode, boolean hasLiData, String source, String cacheKey) {\r\n        long t0 = System.nanoTime();\r\n        long total = 0;\r\n        long withDiffs = 0;\r\n        long withRanklessClaim = 0;\r\n        long withNotInGr = 0;\r\n        String cursor = null;\r\n        // Collected so the diff-only / no-rank-only / not-in-gr endpoints can paginate\r\n        // without re-scanning. Order matches the GR _id-desc cursor so pagination is\r\n        // stable across polls.\r\n        List<Map<String, Object>> diffItems = new ArrayList<>();\r\n        List<Map<String, Object>> noRankItems = new ArrayList<>();\r\n        List<Map<String, Object>> notInGrItems = new ArrayList<>();\r\n        // Publish an initial empty/in-progress entry so the scan endpoints can\r\n        // immediately return a \"scanning…\" response on their first poll.\r\n        publishProgress(cacheKey, 0, 0, 0, 0, diffItems, noRankItems, notInGrItems, true, 0);\r\n\r\n        outer:\r\n        while (total < MAX_UPCS) {\r\n            Map<String, Object> chunk = goldenItemRecordService.getHealthClaimsChunkAfter(\r\n                    upc, groupCode, hasLiData, source, cursor, CHUNK_SIZE);\r\n            @SuppressWarnings(\"unchecked\")\r\n            List<Map<String, Object>> items = (List<Map<String, Object>>) chunk.getOrDefault(\"items\", Collections.emptyList());\r\n            if (items.isEmpty()) break;\r\n\r\n            // Single ODS lookup per UPC, classified for both views.\r\n            List<CompletableFuture<UpcClassification>> futures = items.stream().map(item ->\r\n                CompletableFuture.supplyAsync(() -> classifyUpc(item), executor)\r\n            ).collect(Collectors.toList());\r\n\r\n            for (int i = 0; i < futures.size(); i++) {\r\n                CompletableFuture<UpcClassification> f = futures.get(i);\r\n                Map<String, Object> item = items.get(i);\r\n                total++;\r\n                try {\r\n                    UpcClassification cls = f.get(PER_UPC_TIMEOUT_SEC, TimeUnit.SECONDS);\r\n                    if (cls == null) continue;\r\n                    if (cls.hasDiff) { withDiffs++; diffItems.add(item); }\r\n                    if (cls.hasRanklessClaim) { withRanklessClaim++; noRankItems.add(item); }\r\n                    if (cls.hasNotInGrClaim)   { withNotInGr++;       notInGrItems.add(item); }\r\n                } catch (Exception e) {\r\n                    logger.warn(\"Per-UPC classification failed: {}\", e.getMessage());\r\n                }\r\n            }\r\n            // Publish progress after each chunk so the scan endpoints show partial\r\n            // results without waiting for the full scan to finish.\r\n            publishProgress(cacheKey, total, withDiffs, withRanklessClaim, withNotInGr,\r\n                    diffItems, noRankItems, notInGrItems, true,\r\n                    (System.nanoTime() - t0) / 1_000_000L);"
  - evidence_id: EV-F-007-03
    inventory_evidence_ref: EV-F-022
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
    symbol: countDifferences
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6676915b686901f527895d2ba1d49dbec86825ad3afbd3285e75aa004c85f0ef
    original_line_range:
      start_line: 60
      end_line: 95
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Map<String, Object> countDifferences(String upc, String groupCode, boolean hasLiData, String source) {\r\n        String cacheKey = cacheKey(upc, groupCode, hasLiData, source);\r\n        Object[] cached = cache.get(cacheKey);\r\n        // Skip cache hits whose scan hasn't finished — countDifferences callers expect\r\n        // a final, totalEvaluated-complete result.\r\n        boolean cacheDone = cached != null\r\n                && (System.currentTimeMillis() - (long) cached[0]) < CACHE_TTL_MS\r\n                && !(cached.length >= 4 && Boolean.TRUE.equals(cached[3]));\r\n        if (cacheDone) {\r\n            @SuppressWarnings(\"unchecked\")\r\n            Map<String, Object> hit = (Map<String, Object>) cached[1];\r\n            Map<String, Object> copy = new LinkedHashMap<>(hit);\r\n            copy.put(\"fromCache\", true);\r\n            return copy;\r\n        }\r\n        // Coalesce concurrent requests for the same filter combo so we don't run the\r\n        // expensive scan twice in parallel.\r\n        CompletableFuture<Map<String, Object>> existing = inflight.get(cacheKey);\r\n        if (existing != null) {\r\n            try { return existing.get(30, TimeUnit.MINUTES); }\r\n            catch (Exception e) { logger.warn(\"Coalesced wait failed: {}\", e.getMessage()); }\r\n        }\r\n        CompletableFuture<Map<String, Object>> myFuture = CompletableFuture.supplyAsync(() ->\r\n                computeUncached(upc, groupCode, hasLiData, source, cacheKey), executor);\r\n        inflight.put(cacheKey, myFuture);\r\n        try {\r\n            return myFuture.get(30, TimeUnit.MINUTES);\r\n        } catch (Exception e) {\r\n            logger.error(\"Diff count failed for key={}: {}\", cacheKey, e.getMessage(), e);\r\n            Map<String, Object> err = new LinkedHashMap<>();\r\n            err.put(\"error\", e.getMessage());\r\n            return err;\r\n        } finally {\r\n            inflight.remove(cacheKey, myFuture);\r\n        }\r\n    }"
  - evidence_id: EV-F-007-04
    inventory_evidence_ref: EV-F-037
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
    symbol: new ForkJoinPool
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 5fae642dd0e39d3dfdd9b8017893a95c57a188883ec6657a46b66e582155968b
    original_line_range:
      start_line: 79
      end_line: 95
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        // Query all collections in parallel for a significant speed boost\r\n        ConcurrentHashMap<String, Object> concurrentResult = new ConcurrentHashMap<>();\r\n        ForkJoinPool pool = new ForkJoinPool(Math.min(collectionsToQuery.size(), 8));\r\n        try {\r\n            pool.submit(() ->\r\n                collectionsToQuery.parallelStream().forEach(collection -> {\r\n                    Document doc = findOneInCollection(collection, upc, itemId);\r\n                    if (doc != null) {\r\n                        concurrentResult.put(collection, normalizeDocumentData(doc));\r\n                    }\r\n                })\r\n            ).get();\r\n        } catch (Exception e) {\r\n            log.warn(\"Parallel ODS fetch error: {}\", e.getMessage());\r\n        } finally {\r\n            pool.shutdown();\r\n        }"
  - evidence_id: EV-F-007-05
    inventory_evidence_ref: EV-F-033
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: combinedByUpc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7d7014c0068decaf78fcf6556d2a63d39aa724dbea3044a217a8768337de22ce
    original_line_range:
      start_line: 192
      end_line: 209
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @GetMapping(\"/combined/upc/{upc}\")\r\n    @Cacheable(value = \"combinedByUpc\", key = \"#upc\")\r\n    @Operation(summary = \"Get combined ODS and Golden Record by UPC\", description = \"Retrieve both ODS and Golden Record data for a UPC\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Combined data retrieved\"),\r\n        @ApiResponse(responseCode = \"404\", description = \"No data found\")\r\n    })\r\n    public ResponseEntity<?> getCombinedDataByUpc(@Parameter(description = \"Universal Product Code\") @PathVariable String upc) {\r\n        logger.info(\"GET /api/v1/golden-records/combined/upc/{} - Fetching combined ODS and Golden Record data\", upc);\r\n\r\n        // Fetch GR and ODS records in parallel — they query different databases\r\n        CompletableFuture<Optional<GoldenItemRecord>> grFuture =\r\n                CompletableFuture.supplyAsync(() -> service.findByUpc(upc));\r\n        CompletableFuture<ODSRecord> odsFuture =\r\n                CompletableFuture.supplyAsync(() -> odsService.findByUpc(upc));\r\n\r\n        Optional<GoldenItemRecord> goldenRecord = grFuture.join();\r\n        ODSRecord odsRecord = odsFuture.join();"
  - evidence_id: EV-F-007-06
    inventory_evidence_ref: EV-F-027
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: supplyAsync
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: fcc6917e981a695e6607c40cd45f1961e47723684fed6d02832a1d42010a028c
    original_line_range:
      start_line: 888
      end_line: 898
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private void triggerHealthClaimsCountRefresh(String cacheKey, Criteria criteria) {\r\n        healthClaimsCountInflight.computeIfAbsent(cacheKey, k ->\r\n                java.util.concurrent.CompletableFuture.supplyAsync(() -> {\r\n                    try {\r\n                        return computeAndCacheCount(k, criteria);\r\n                    } finally {\r\n                        healthClaimsCountInflight.remove(k);\r\n                    }\r\n                })\r\n        );\r\n    }"
```

### F-008: MongoDB write concern, read concern and read-your-writes sessions are left to defaults, contrary to the approved Atlas consistency contract

Neither MongoTemplate nor MongoClient sets a WriteConcern, WriteConcernResolver or ReadConcern, and URI options cannot be passed through configuration. Business writes therefore use the server default write concern, and reads use primary read preference (driver default) with the server default read concern. Attribute updates write a document and immediately re-read it by _id, UPC or itemId without a causally consistent session. The approved Atlas contract requires w: majority with a bounded write timeout, majority read concern for decision-making reads, and causally consistent sessions with majority read and write concern for write-then-read operations.

Risk: During an Atlas zone primary election (CFS-A-002), a write acknowledged under a non-majority default can be rolled back, and a local read can return data that is later rolled back, so edits shown as saved and the audit trail can silently disappear. A write that times out is not classified as unknown. The application cannot show that its writes meet the approved durability contract.

```yaml
finding:
  finding_id: F-008
  title: MongoDB write concern, read concern and read-your-writes sessions are left to defaults, contrary to the approved Atlas consistency contract
  finding_status: verified
  severity: critical
  severity_basis: primary control MONGO-002 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: MONGO-002
  related_control_ids:
  - MONGO-003
  - MONGO-004
  standards:
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  control_activation:
  - control_id: MONGO-002
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: MONGO-003
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: MONGO-004
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: 'Neither MongoTemplate nor MongoClient sets a WriteConcern, WriteConcernResolver or ReadConcern, and URI options cannot be passed through configuration. Business writes therefore use the server default write concern, and reads use primary read preference (driver default) with the server default read concern. Attribute updates write a document and immediately re-read it by _id, UPC or itemId without a causally consistent session. The approved Atlas contract requires w: majority with a bounded write timeout, majority read concern for decision-making reads, and causally consistent sessions with majority read and write concern for write-then-read operations.'
  risk_statement: During an Atlas zone primary election (CFS-A-002), a write acknowledged under a non-majority default can be rolled back, and a local read can return data that is later rolled back, so edits shown as saved and the audit trail can silently disappear. A write that times out is not classified as unknown. The application cannot show that its writes meet the approved durability contract.
  implementation_boundary: 'Repository-owned client and template configuration: explicit write concern with a bounded write timeout, majority read concern for decision reads, and causal sessions for write-then-read sequences, as the approved Atlas contract requires. Step 2 does not change the contract.'
  evidence_boundary: Cluster-wide default write and read concerns are external (EG-C-002); if they already equal majority, the runtime effect is reduced but the code still depends on an unstated default. Membership of the MEITEM source database in the Global Cluster is unresolved (EG-C-009).
  related_step1_items:
  - EG-C-002
  - EG-C-009
  - EG-A-001
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - durability
    - state_recovery
    failure_scenario: An Atlas zone primary election or partition occurs while writes and reads are in flight (CFS-A-002).
    target_architecture_element: TAE-A-004 Atlas Global Cluster target contract (w majority, majority reads for decisions)
    causal_mechanism: Writes and reads use unstated server defaults and write-then-read flows use no causal session.
    material_impact: Acknowledged edits and audit rows can be rolled back and reads can return rolled-back data after an election.
    non_resiliency_category: not_applicable
    classification_rationale: Repository configuration contradicts approved contract rows; the qualification policy treats a repository-owned incompatibility with the approved target as a finding; the scenario is approved and credible.
    credible_failure_scenario_refs:
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-008-01
    inventory_evidence_ref: EV-C-003
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: meitemGoldenrecordFactory
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b7bf502bc466fcefe46e9ff5a30b389380df36945cf186fe2e0fedca92283f4e
    original_line_range:
      start_line: 72
      end_line: 91
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @Primary\r\n    @Bean\r\n    public MongoDatabaseFactory meitemGoldenrecordFactory(final MeitemGoldenRecordPropertiesConfig mongo) throws Exception {\r\n        LOGGER.info(\"Creating Golden Record MongoDatabaseFactory...\");\r\n        \r\n        // Validate configuration\r\n        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {\r\n            throw new IllegalArgumentException(\"meitemgoldenrecord MongoDB host is not configured\");\r\n        }\r\n        \r\n        String connectionString = buildMongoConnectionString(\r\n                mongo.getUrlPrefix(),\r\n                mongo.getHost(),\r\n                mongo.getUsername(),\r\n                mongo.getPassword());\r\n\r\n        return new SimpleMongoClientDatabaseFactory(\r\n                MongoClients.create(new ConnectionString(connectionString)),\r\n                mongo.getDatabase());\r\n    }"
  - evidence_id: EV-F-008-02
    inventory_evidence_ref: EV-C-002
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: meitemGoldenrecordMongoTemplate
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7ca3e17ab8cc79a4b3821eff64b0c50da542d27678e54b63fd5147026af1117e
    original_line_range:
      start_line: 40
      end_line: 70
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Primary\r\n    @Bean(name = \"meitemGoldenrecordMongoTemplate\")\r\n    public MongoTemplate meitemGoldenrecordMongoTemplate(GoldenItemRecordReadConverter readConverter) throws Exception {\r\n        LOGGER.info(\"Creating Golden Record MongoTemplate...\");\r\n        try {\r\n\r\n            MongoDatabaseFactory factory = meitemGoldenrecordFactory(meitemGoldenRecordConfig);\r\n            \r\n            // Create custom conversions\r\n            MongoCustomConversions customConversions = new MongoCustomConversions(\r\n                    Arrays.asList(readConverter));\r\n            \r\n            // Create mapping context\r\n            MongoMappingContext mappingContext = new MongoMappingContext();\r\n            \r\n            // Create converter with custom conversions\r\n            MappingMongoConverter converter = new MappingMongoConverter(\r\n                    new DefaultDbRefResolver(factory), mappingContext);\r\n            converter.setCustomConversions(customConversions);\r\n            converter.setTypeMapper(new DefaultMongoTypeMapper(null)); \r\n            converter.afterPropertiesSet();\r\n            \r\n            LOGGER.info(\"Successfully created Golden Record MongoTemplate\");\r\n            return new MongoTemplate(factory, converter);\r\n        } catch (Exception e) {\r\n            LOGGER.error(\"Failed to create Golden Record MongoTemplate\");\r\n            LOGGER.error(\"  Error Message: {}\", e.getMessage());\r\n            LOGGER.error(\"  Error Type: {}\", e.getClass().getName());\r\n            throw e;\r\n        }\r\n    }"
  - evidence_id: EV-F-008-03
    inventory_evidence_ref: EV-C-006
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: buildMongoConnectionString
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 429ee366a6136fd020cc11afadd7d13a718603d25a91c2aa3fbed8c4b57cee0a
    original_line_range:
      start_line: 204
      end_line: 225
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        private String buildMongoConnectionString(String urlPrefix, String host, String username, String password) {\r\n                if (urlPrefix == null || urlPrefix.isEmpty()) {\r\n                        throw new IllegalArgumentException(\"MongoDB URL prefix is required\");\r\n                }\r\n                if (host == null || host.isEmpty()) {\r\n                        throw new IllegalArgumentException(\"MongoDB host is required\");\r\n                }\r\n\r\n                String normalizedPrefix = normalizeMongoScheme(urlPrefix);\r\n                String normalizedHost = normalizeHost(host);\r\n                String encodedUsername = encodeMongoCredential(stripWrappingQuotes(username));\r\n                String encodedPassword = encodeMongoCredential(stripWrappingQuotes(password));\r\n\r\n                String credentials = \"\";\r\n                if (!encodedUsername.isEmpty() || !encodedPassword.isEmpty()) {\r\n                        credentials = encodedUsername + \":\" + encodedPassword + \"@\";\r\n                }\r\n\r\n                String connectionString = normalizedPrefix + \"://\" + credentials\r\n                                + normalizedHost + \"/?authSource=admin&ssl=true\";\r\n                return connectionString;\r\n        }"
  - evidence_id: EV-F-008-04
    inventory_evidence_ref: EV-C-037
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: updateRecordAttribute
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ae657352a50984e2261ab3bb3a574d640de5f0330d1cf2f19a05fd3099596c16
    original_line_range:
      start_line: 122
      end_line: 146
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Optional<GoldenItemRecord> updateRecordAttribute(String id, String attributeName, Object attributeValue) {\r\n        logger.info(\"Updating attribute '{}' in record ID: {}\", attributeName, id);\r\n\r\n        Optional<GoldenItemRecord> existingRecord = repository.findById(id);\r\n        if (existingRecord.isEmpty()) {\r\n            logger.warn(\"Record not found with ID: {}\", id);\r\n            return Optional.empty();\r\n        }\r\n\r\n        if (!pathExists(existingRecord.get().getData(), attributeName)) {\r\n            logger.warn(\"Attribute path '{}' does not exist for record ID: {}\", attributeName, id);\r\n            return Optional.empty();\r\n        }\r\n\r\n        Query query = buildIdQuery(id);\r\n        Update update = new Update().set(attributeName, attributeValue);\r\n        UpdateResult result = mongoTemplate.updateFirst(query, update, GoldenItemRecord.class);\r\n\r\n        if (result.getMatchedCount() > 0) {\r\n            Optional<GoldenItemRecord> refreshed = repository.findById(id);\r\n            return refreshed.isPresent() ? refreshed : existingRecord;\r\n        }\r\n        logger.warn(\"Failed to update attribute '{}' for record ID: {}\", attributeName, id);\r\n        return Optional.empty();\r\n    }"
  - evidence_id: EV-F-008-05
    inventory_evidence_ref: EV-C-039
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: updateRecordAttributeByUpc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 912089f338b7b0533c7663fd3112ba0ae8c4af6adfc7fe57dc739af006c9ed34
    original_line_range:
      start_line: 190
      end_line: 221
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Optional<GoldenItemRecord> updateRecordAttributeByUpc(String upc, String attributeName, Object attributeValue) {\r\n        logger.info(\"Updating/Adding attribute '{}' in record with UPC: {}\", attributeName, upc);\r\n\r\n        Optional<GoldenItemRecord> existingRecord = findByUpc(upc);\r\n        if (existingRecord.isEmpty()) {\r\n            logger.warn(\"Record not found with UPC: {}\", upc);\r\n            return Optional.empty();\r\n        }\r\n\r\n        boolean attributeExists = pathExists(existingRecord.get().getData(), attributeName);\r\n        if (attributeExists) {\r\n            logger.info(\"Attribute path '{}' exists, will update\", attributeName);\r\n        } else {\r\n            logger.info(\"Attribute path '{}' does not exist, will create new attribute\", attributeName);\r\n        }\r\n\r\n        // Convert array notation [0] to MongoDB dot notation\r\n        String mongoPath = convertToMongoPath(attributeName);\r\n        logger.info(\"Converting path '{}' to MongoDB format: '{}'\", attributeName, mongoPath);\r\n\r\n        // Target the exact latest record by its _id to avoid updating a stale duplicate\r\n        Query query = buildIdQuery(existingRecord.get().getId());\r\n        Update update = new Update().set(mongoPath, attributeValue);\r\n        UpdateResult result = mongoTemplate.updateFirst(query, update, GoldenItemRecord.class);\r\n\r\n        if (result.getMatchedCount() > 0) {\r\n            Optional<GoldenItemRecord> refreshed = findByUpc(upc);\r\n            return refreshed.isPresent() ? refreshed : existingRecord;\r\n        }\r\n        logger.warn(\"Failed to update/add attribute '{}' for UPC: {}\", attributeName, upc);\r\n        return Optional.empty();\r\n    }"
```

### F-009: Record-scoped documents carry no owningRegion, so writes cannot follow the approved Atlas zone-ownership contract

GoldenItemRecord maps gr_goldenitemrecord with _id, upc, itemId and rawDocument and no owningRegion field; saveRecord inserts or replaces documents without one, and audit rows inserted into gr_stats_audit and ods_stats_audit carry upc and itemId but no owningRegion. Production code reads no region identity at all. Golden record lookups by UPC or itemId run without a region filter, and username and email uniqueness for userprofiles relies on two exists() reads before an insert with no unique index declared. The approved Atlas contract shards record-scoped collections on {owningRegion: 1, <record identifier>: 1}, has the accepting region set owningRegion once, and states that the database does not enforce uniqueness of non-shard-key attributes across zones.

Risk: Under the approved Global Cluster target, records created or audited by this application cannot be placed in an owning zone, so writes cannot be routed to the zone primary that owns them and the per-zone availability behavior of the approved Election and partition row cannot hold (CFS-A-001, CFS-A-002). Moving to the target topology requires a data-model change in this repository rather than configuration.

```yaml
finding:
  finding_id: F-009
  title: Record-scoped documents carry no owningRegion, so writes cannot follow the approved Atlas zone-ownership contract
  finding_status: verified
  amendment_ids:
  - AMEND-2026-12-11-002
  finding_disposition: rejected
  severity: critical
  severity_basis: primary control MONGO-011 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: MONGO-011
  related_control_ids: []
  standards:
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  control_activation:
  - control_id: MONGO-011
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: 'GoldenItemRecord maps gr_goldenitemrecord with _id, upc, itemId and rawDocument and no owningRegion field; saveRecord inserts or replaces documents without one, and audit rows inserted into gr_stats_audit and ods_stats_audit carry upc and itemId but no owningRegion. Production code reads no region identity at all. Golden record lookups by UPC or itemId run without a region filter, and username and email uniqueness for userprofiles relies on two exists() reads before an insert with no unique index declared. The approved Atlas contract shards record-scoped collections on {owningRegion: 1, <record identifier>: 1}, has the accepting region set owningRegion once, and states that the database does not enforce uniqueness of non-shard-key attributes across zones.'
  risk_statement: Under the approved Global Cluster target, records created or audited by this application cannot be placed in an owning zone, so writes cannot be routed to the zone primary that owns them and the per-zone availability behavior of the approved Election and partition row cannot hold (CFS-A-001, CFS-A-002). Moving to the target topology requires a data-model change in this repository rather than configuration.
  implementation_boundary: 'Repository-owned data model and write paths: an owningRegion field set once by the accepting region on record-scoped documents and inherited by related audit rows, region identity available to the application, and uniqueness handled as the approved contract allows. Step 2 does not decide which collections are record-scoped (UNC-C-004).'
  evidence_boundary: Deployed zones, shards and indexes are external (EG-A-001, EG-C-003, EG-C-004). Whether the MEITEM source database is part of the Global Cluster is unresolved (EG-C-009).
  related_step1_items:
  - UNC-C-004
  - EG-C-009
  - EG-C-003
  - EG-C-004
  - EG-A-001
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - regional_failover
    - availability
    failure_scenario: A region or a zone primary is lost under the approved Global Cluster topology (CFS-A-001, CFS-A-002).
    target_architecture_element: TAE-A-004 Atlas Global Cluster target contract (owningRegion shard-key prefix); TAE-A-001 application deployment target
    causal_mechanism: Documents and writes carry no owningRegion, so zone ownership and zone-scoped availability cannot apply.
    material_impact: The application cannot run on the approved target topology with per-zone write ownership and recoverable zone loss.
    non_resiliency_category: not_applicable
    classification_rationale: Repository data model contradicts the approved Zone ownership and Shard keys rows; the policy treats this incompatibility as a finding; the regional failover impact is specific.
    credible_failure_scenario_refs:
    - CFS-A-001
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-009-01
    inventory_evidence_ref: EV-C-025
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenItemRecord.java
    symbol: gr_goldenitemrecord
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3622f202112fbb8af1437b92103687ae31d314ebf75c14328b810830822f4afc
    original_line_range:
      start_line: 15
      end_line: 29
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "@org.springframework.data.mongodb.core.mapping.Document(collection = \"gr_goldenitemrecord\")\r\npublic class GoldenItemRecord implements Serializable {\r\n    \r\n    @Id\r\n    private String id;\r\n    \r\n    @Field(\"upc\")\r\n    private String upc;\r\n    \r\n    @Field(\"itemId\")\r\n    private String itemId;\r\n    \r\n    // Store the complete MongoDB document\r\n    @JsonIgnore\r\n    private Document rawDocument;"
  - evidence_id: EV-F-009-02
    inventory_evidence_ref: EV-C-036
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: saveRecord
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c43aee93d777798430cc9b397a1a05c1838b6bc70a7482fecd8062072ad8457e
    original_line_range:
      start_line: 114
      end_line: 117
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public GoldenItemRecord saveRecord(GoldenItemRecord record) {\r\n        logger.info(\"Saving record: {}\", record);\r\n        return repository.save(record);\r\n    }"
  - evidence_id: EV-F-009-03
    inventory_evidence_ref: EV-C-056
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: createRecord
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 9060bd307a9de4524bd33851827fa0e0b94f885f0867c857ef2a1cfda45b06c1
    original_line_range:
      start_line: 763
      end_line: 773
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @PostMapping\r\n    @Operation(summary = \"Create a new record\", description = \"Create a new golden item record with UPC, Item ID, and flexible data\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"201\", description = \"Record created successfully\"),\r\n        @ApiResponse(responseCode = \"400\", description = \"Invalid request body\")\r\n    })\r\n    public ResponseEntity<GoldenItemRecord> createRecord(@io.swagger.v3.oas.annotations.parameters.RequestBody(description = \"Golden Item Record to create\") @RequestBody GoldenItemRecord record) {\r\n        logger.info(\"POST /api/v1/golden-records - Creating new record: {}\", record);\r\n        GoldenItemRecord savedRecord = service.saveRecord(record);\r\n        return ResponseEntity.status(HttpStatus.CREATED).body(savedRecord);\r\n    }"
  - evidence_id: EV-F-009-04
    inventory_evidence_ref: EV-C-040
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: recordAuditEntry
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: cf085fc94bbe9b8c5ca8516f1bf9dfaa5623e17d656eaaee8c3045c20943e032
    original_line_range:
      start_line: 223
      end_line: 251
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void recordAuditEntry(GoldenItemRecord record,\r\n                                 String attributePath,\r\n                                 Object previousValue,\r\n                                 Object updatedValue,\r\n                                 String updatedBy,\r\n                                 String updatedRole,\r\n                                 String source) {\r\n        if (record == null) {\r\n            return;\r\n        }\r\n\r\n        try {\r\n            Document auditDoc = new Document();\r\n            auditDoc.put(\"upc\", record.getUpc());\r\n            auditDoc.put(\"itemId\", record.getItemId());\r\n            auditDoc.put(\"attributePath\", attributePath);\r\n            auditDoc.put(\"previousValue\", previousValue);\r\n            auditDoc.put(\"updatedValue\", updatedValue);\r\n            auditDoc.put(\"updatedBy\", updatedBy);\r\n            auditDoc.put(\"updatedRole\", updatedRole);\r\n            auditDoc.put(\"updatedAt\", Date.from(Instant.now()));\r\n            auditDoc.put(\"source\", source);\r\n\r\n            mongoTemplate.getCollection(\"gr_stats_audit\").insertOne(auditDoc);\r\n            logger.info(\"Audit entry written for UPC: {} path: {} by: {}\", record.getUpc(), attributePath, updatedBy);\r\n        } catch (Exception e) {\r\n            logger.warn(\"Failed to write audit entry for UPC: {} and path: {}\", record.getUpc(), attributePath, e);\r\n        }\r\n    }"
  - evidence_id: EV-F-009-05
    inventory_evidence_ref: EV-C-034
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: findByUpc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a38ea6da95a42b4fbdc9cd9757925626a80c5f708d93b10aafe3d506babc6bf3
    original_line_range:
      start_line: 57
      end_line: 64
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Optional<GoldenItemRecord> findByUpc(String upc) {\r\n        logger.info(\"Finding latest record by UPC: {}\", upc);\r\n        Query query = new Query(Criteria.where(\"upc\").is(upc))\r\n                .with(Sort.by(Sort.Direction.DESC, \"metaData.goldenRecordUpdatedOn\"))\r\n                .limit(1);\r\n        GoldenItemRecord record = mongoTemplate.findOne(query, GoldenItemRecord.class);\r\n        return Optional.ofNullable(record);\r\n    }"
  - evidence_id: EV-F-009-06
    inventory_evidence_ref: EV-C-067
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
    symbol: registerUser
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 79fea773ed4f3eb599f46bc8041e094d2ce740bf7c4e946f8ead7e09d9a0991d
    original_line_range:
      start_line: 75
      end_line: 122
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public SignupResult registerUser(String username, String email, String password, String role) {\r\n        if (isBlank(username) || isBlank(email) || isBlank(password) || isBlank(role)) {\r\n            return SignupResult.error(\"Username, email, password and role are required\");\r\n        }\r\n\r\n        String normalizedUsername = username.trim();\r\n        String normalizedEmail = email.trim().toLowerCase();\r\n        String normalizedRole = role.trim().toLowerCase();\r\n\r\n        if (!\"admin\".equals(normalizedRole) && !\"user\".equals(normalizedRole) && !\"maintainer\".equals(normalizedRole)) {\r\n            return SignupResult.error(\"Role must be either 'admin', 'maintainer', or 'user'\");\r\n        }\r\n\r\n        if (!isValidEmail(normalizedEmail)) {\r\n            return SignupResult.error(\"Please enter a valid email address\");\r\n        }\r\n\r\n        try {\r\n            Query usernameQuery = new Query(Criteria.where(\"username\").is(normalizedUsername));\r\n            if (mongoTemplate.exists(usernameQuery, \"userprofiles\")) {\r\n                return SignupResult.error(\"Username already exists\");\r\n            }\r\n\r\n            Query emailQuery = new Query(Criteria.where(\"email\").is(normalizedEmail));\r\n            if (mongoTemplate.exists(emailQuery, \"userprofiles\")) {\r\n                return SignupResult.error(\"Email already exists\");\r\n            }\r\n\r\n            UserProfile userProfile = new UserProfile();\r\n            userProfile.setUsername(normalizedUsername);\r\n            userProfile.setEmail(normalizedEmail);\r\n            String trimmedPassword = password.trim();\r\n            String encodedPassword = isAlreadyBCryptHashed(trimmedPassword)\r\n                    ? trimmedPassword\r\n                    : passwordEncoder.encode(trimmedPassword);\r\n            userProfile.setPassword(encodedPassword);\r\n            userProfile.setRole(normalizedRole);\r\n            userProfile.setFullName(normalizedUsername);\r\n            userProfile.setActive(true);\r\n\r\n            mongoTemplate.save(userProfile, \"userprofiles\");\r\n            log.info(\"User registered: {} with role: {}\", normalizedUsername, normalizedRole);\r\n            return SignupResult.success();\r\n        } catch (Exception e) {\r\n            log.error(\"User registration error for username: {}\", normalizedUsername, e);\r\n            return SignupResult.error(\"Unable to create account. Please try again.\");\r\n        }\r\n    }"
```

### F-010: Attribute and ODS edits and their audit rows are separate non-transactional writes, and audit failures are swallowed

Every attribute edit (by id, UPC, itemId and through the FreeMarker UI) runs updateFirst on gr_goldenitemrecord and then a separate insertOne into gr_stats_audit; PATCH /{id}/attributes inserts one audit row per attribute in a loop. recordAuditEntry catches every exception, logs a WARN and returns, so the HTTP response reports success. The ODS update writes a caller-selected MEITEM source collection and then inserts into ods_stats_audit in the golden record database through another client, catching and logging an audit failure at ERROR. No transaction manager, session or reconciliation marker exists.

Risk: If MongoDB fails between the two writes, for example during an Atlas election (CFS-A-002) or pod termination, the business change persists without its audit row and the caller is told the operation succeeded. Audit trails become silently incomplete, and nothing records which changes are missing, so the state cannot be reconciled after recovery.

```yaml
finding:
  finding_id: F-010
  title: Attribute and ODS edits and their audit rows are separate non-transactional writes, and audit failures are swallowed
  finding_status: verified
  amendment_ids:
  - AMEND-2026-12-11-002
  finding_disposition: rejected
  severity: critical
  severity_basis: primary control MONGO-009 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: MONGO-009
  related_control_ids:
  - APP-DB-003
  standards:
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: MONGO-009
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-DB-003
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: Every attribute edit (by id, UPC, itemId and through the FreeMarker UI) runs updateFirst on gr_goldenitemrecord and then a separate insertOne into gr_stats_audit; PATCH /{id}/attributes inserts one audit row per attribute in a loop. recordAuditEntry catches every exception, logs a WARN and returns, so the HTTP response reports success. The ODS update writes a caller-selected MEITEM source collection and then inserts into ods_stats_audit in the golden record database through another client, catching and logging an audit failure at ERROR. No transaction manager, session or reconciliation marker exists.
  risk_statement: If MongoDB fails between the two writes, for example during an Atlas election (CFS-A-002) or pod termination, the business change persists without its audit row and the caller is told the operation succeeded. Audit trails become silently incomplete, and nothing records which changes are missing, so the state cannot be reconciled after recovery.
  implementation_boundary: 'Repository-owned write paths: a transaction or an ordering and compensation contract for an edit and its audit row, surfacing or durably queuing audit failures, and a reconciliation marker for the cross-database ODS case. Step 2 does not choose the mechanism.'
  evidence_boundary: Whether the two databases share a cluster that supports a single transaction is unresolved (EG-C-009).
  related_step1_items:
  - EG-C-009
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - state_recovery
    - durability
    failure_scenario: MongoDB becomes unavailable between an edit and its audit insert during an election or termination (CFS-A-002).
    target_architecture_element: TAE-A-003 authoritative state; TAE-A-004 Atlas Global Cluster target contract
    causal_mechanism: Two independent writes with the second failure swallowed and success returned.
    material_impact: Silent divergence between business data and its audit trail with no reconciliation path.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows the non-atomic sequence and swallowed failure; the scenario is approved and credible; the state-recovery impact is specific.
    credible_failure_scenario_refs:
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-010-01
    inventory_evidence_ref: EV-C-058
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: updateRecordAttribute
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: cea6d9c1d73e4259a101264d61088fde693c135f0c26cfb95fc9a6954ab8f2c2
    original_line_range:
      start_line: 800
      end_line: 829
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @PatchMapping(\"/{id}/attribute\")\r\n    @Operation(summary = \"Update single attribute by ID\", description = \"Update a single attribute in a record identified by MongoDB ID\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Attribute updated successfully\"),\r\n        @ApiResponse(responseCode = \"404\", description = \"Record not found\")\r\n    })\r\n    public ResponseEntity<?> updateRecordAttribute(@Parameter(description = \"MongoDB ObjectId\") @PathVariable String id, \r\n                                                    @io.swagger.v3.oas.annotations.parameters.RequestBody(description = \"Attribute to update\") @RequestBody UpdateAttributeRequest request,\r\n                                                    HttpSession session) {\r\n        logger.info(\"PATCH /api/v1/golden-records/{}/attribute - Updating attribute '{}'\", id, request.getAttributeName());\r\n        Object previousValue = service.findById(id)\r\n            .map(record -> service.getAttributeValue(record.getData(), request.getAttributeName()))\r\n            .orElse(null);\r\n\r\n        Optional<GoldenItemRecord> updatedRecord = service.updateRecordAttribute(\r\n                id, request.getAttributeName(), request.getAttributeValue());\r\n        \r\n        if (updatedRecord.isPresent()) {\r\n            String updatedBy = resolveUsername(session);\r\n            String updatedRole = resolveRole(session);\r\n            service.recordAuditEntry(updatedRecord.get(), request.getAttributeName(), previousValue, request.getAttributeValue(), updatedBy, updatedRole, \"api/id/attribute\");\r\n            return ResponseEntity.ok(updatedRecord.get());\r\n        }\r\n        if (service.findById(id).isPresent()) {\r\n            return ResponseEntity.status(HttpStatus.BAD_REQUEST)\r\n                    .body(java.util.Collections.singletonMap(\"error\", \"Attribute path not found: \" + request.getAttributeName()));\r\n        }\r\n        return ResponseEntity.status(HttpStatus.NOT_FOUND)\r\n                .body(java.util.Collections.singletonMap(\"error\", \"Record not found with ID: \" + id));\r\n    }"
  - evidence_id: EV-F-010-02
    inventory_evidence_ref: EV-C-040
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: recordAuditEntry
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: cf085fc94bbe9b8c5ca8516f1bf9dfaa5623e17d656eaaee8c3045c20943e032
    original_line_range:
      start_line: 223
      end_line: 251
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void recordAuditEntry(GoldenItemRecord record,\r\n                                 String attributePath,\r\n                                 Object previousValue,\r\n                                 Object updatedValue,\r\n                                 String updatedBy,\r\n                                 String updatedRole,\r\n                                 String source) {\r\n        if (record == null) {\r\n            return;\r\n        }\r\n\r\n        try {\r\n            Document auditDoc = new Document();\r\n            auditDoc.put(\"upc\", record.getUpc());\r\n            auditDoc.put(\"itemId\", record.getItemId());\r\n            auditDoc.put(\"attributePath\", attributePath);\r\n            auditDoc.put(\"previousValue\", previousValue);\r\n            auditDoc.put(\"updatedValue\", updatedValue);\r\n            auditDoc.put(\"updatedBy\", updatedBy);\r\n            auditDoc.put(\"updatedRole\", updatedRole);\r\n            auditDoc.put(\"updatedAt\", Date.from(Instant.now()));\r\n            auditDoc.put(\"source\", source);\r\n\r\n            mongoTemplate.getCollection(\"gr_stats_audit\").insertOne(auditDoc);\r\n            logger.info(\"Audit entry written for UPC: {} path: {} by: {}\", record.getUpc(), attributePath, updatedBy);\r\n        } catch (Exception e) {\r\n            logger.warn(\"Failed to write audit entry for UPC: {} and path: {}\", record.getUpc(), attributePath, e);\r\n        }\r\n    }"
  - evidence_id: EV-F-010-03
    inventory_evidence_ref: EV-C-059
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: updateRecordAttributes
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ef5b311955a5ef60cb3dcd9f2c49a83bf7195fdd7f93dc58b1b9a4929c780663
    original_line_range:
      start_line: 834
      end_line: 860
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @PatchMapping(\"/{id}/attributes\")\r\n    @Operation(summary = \"Update multiple attributes by ID\", description = \"Update multiple attributes in a record identified by MongoDB ID\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Attributes updated successfully\"),\r\n        @ApiResponse(responseCode = \"404\", description = \"Record not found\")\r\n    })\r\n    public ResponseEntity<?> updateRecordAttributes(@Parameter(description = \"MongoDB ObjectId\") @PathVariable String id, \r\n                                                     @io.swagger.v3.oas.annotations.parameters.RequestBody(description = \"Attributes map to update\") @RequestBody Map<String, Object> attributes,\r\n                                                     HttpSession session) {\r\n        logger.info(\"PATCH /api/v1/golden-records/{}/attributes - Updating multiple attributes\", id);\r\n        Optional<GoldenItemRecord> existingRecord = service.findById(id);\r\n        Optional<GoldenItemRecord> updatedRecord = service.updateRecordAttributes(id, attributes);\r\n        \r\n        if (updatedRecord.isPresent()) {\r\n            String updatedBy = resolveUsername(session);\r\n            String updatedRole = resolveRole(session);\r\n            for (Map.Entry<String, Object> entry : attributes.entrySet()) {\r\n                Object previousValue = existingRecord\r\n                        .map(record -> service.getAttributeValue(record.getData(), entry.getKey()))\r\n                        .orElse(null);\r\n                service.recordAuditEntry(updatedRecord.get(), entry.getKey(), previousValue, entry.getValue(), updatedBy, updatedRole, \"api/id/attributes\");\r\n            }\r\n            return ResponseEntity.ok(updatedRecord.get());\r\n        }\r\n        return ResponseEntity.status(HttpStatus.NOT_FOUND)\r\n                .body(java.util.Collections.singletonMap(\"error\", \"Record not found with ID: \" + id));\r\n    }"
  - evidence_id: EV-F-010-04
    inventory_evidence_ref: EV-C-079
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
    symbol: updateFirst
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 03a65f47fbbc3737134f4e7f884ad2c96978890fbd7cc14cfbe0ef2d78bf7ed6
    original_line_range:
      start_line: 198
      end_line: 243
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "            // Build query to find document by ID (try multiple ID field names)\r\n            Query query = new Query();\r\n            Criteria criteria = new Criteria().orOperator(\r\n                Criteria.where(\"upc\").is(id),\r\n                Criteria.where(\"upc\").regex(id, \"i\"),\r\n                Criteria.where(\"itemId\").is(id),\r\n                Criteria.where(\"itemId\").regex(id, \"i\"),\r\n                Criteria.where(\"itemID\").is(id),\r\n                Criteria.where(\"itemID\").regex(id, \"i\"),\r\n                Criteria.where(\"_id\").is(id),\r\n                Criteria.where(\"id\").is(id),\r\n                Criteria.where(\"id\").regex(id, \"i\")\r\n            );\r\n            query.addCriteria(criteria);\r\n            \r\n            // Verify document exists first and get previous values\r\n            Map<String, Object> existingDoc = mongoTemplate.findOne(query, Map.class, collection);\r\n            if (existingDoc == null) {\r\n                LOGGER.info(\"Document not found in collection '{}' with id '{}'\", collection, id);\r\n                return ResponseEntity.status(HttpStatus.NOT_FOUND)\r\n                        .body(Map.of(\"error\", \"Document not found in collection: \" + collection));\r\n            }\r\n\r\n            // Extract UPC and ItemID from the document\r\n            String upc = extractIdentifier(existingDoc, \"upc\");\r\n            String itemId = extractIdentifier(existingDoc, \"itemId\", \"itemID\");\r\n\r\n            // Capture previous values for all fields being updated\r\n            Map<String, Object> previousValues = new HashMap<>();\r\n            updateData.forEach((key, value) -> {\r\n                Object prevValue = readPathValue(existingDoc, key);\r\n                previousValues.put(key, prevValue);\r\n            });\r\n            \r\n            // Update the document\r\n            org.springframework.data.mongodb.core.query.Update update = \r\n                new org.springframework.data.mongodb.core.query.Update();\r\n            \r\n            // Add all fields from updateData to the update query\r\n            updateData.forEach((key, value) -> {\r\n                if (value != null) {\r\n                    update.set(key, value);\r\n                }\r\n            });\r\n            \r\n            UpdateResult result = mongoTemplate.updateFirst(query, update, collection);"
  - evidence_id: EV-F-010-05
    inventory_evidence_ref: EV-C-081
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
    symbol: recordOdsAuditEntry
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 27876fe338bb27715d85d41bff838b2ba06f463e64c8d3a937eba6a16ff5637e
    original_line_range:
      start_line: 313
      end_line: 335
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private void recordOdsAuditEntry(String upc, String itemId, String collection, String attributePath, \r\n                                    Object previousValue, Object updatedValue, \r\n                                    String updatedBy, String updatedRole, String source) {\r\n        try {\r\n            Document auditDoc = new Document()\r\n                .append(\"upc\", upc)\r\n                .append(\"itemId\", itemId)\r\n                .append(\"collection\", collection)\r\n                .append(\"attributePath\", attributePath)\r\n                .append(\"previousValue\", previousValue)\r\n                .append(\"updatedValue\", updatedValue)\r\n                .append(\"updatedBy\", updatedBy)\r\n                .append(\"updatedRole\", updatedRole)\r\n                .append(\"updatedAt\", Instant.now())\r\n                .append(\"source\", source);\r\n\r\n            goldenRecordMongoTemplate.getCollection(\"ods_stats_audit\").insertOne(auditDoc);\r\n            LOGGER.info(\"ODS Audit entry written for collection: {}, attributePath: {}\", collection, attributePath);\r\n        } catch (Exception e) {\r\n            LOGGER.error(\"Failed to write ODS audit entry for collection: {}, attributePath: {}\", \r\n                        collection, attributePath, e);\r\n        }\r\n    }"
```

### F-011: Mutating operations and external side effects carry no operation identity or send record

POST /api/v1/golden-records saves the request body; without an id each repetition inserts another document, and code expects duplicates per UPC. The publish proxy and the enriched-attributes load POST to the remote GoldenRecord service without an idempotency key or request identity. The new-item summary and health-claims CSV emails are sent with no send ledger; a CSV request that fails after some parts returns 500 with no record of the parts already sent. Audit rows get a fresh ObjectId per insert.

Risk: When a remote call or SMTP send times out or the pod is lost mid-operation (CFS-A-008, CFS-A-009, CFS-A-006), the outcome is ambiguous and the caller, a gateway or a user can only repeat the request. Each repetition can publish golden records again, resubmit a Legacy EG load, resend emails or create another golden record document, and nothing can detect or reconcile the duplicate.

```yaml
finding:
  finding_id: F-011
  title: Mutating operations and external side effects carry no operation identity or send record
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-AA-011 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-011
  related_control_ids:
  - MONGO-008
  - JVM-019
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  - standard: jvm-runtime
    standard_id: JVM-RUNTIME-RESILIENCY
    version: 1.1.0
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  control_activation:
  - control_id: APP-AA-011
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: MONGO-008
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: JVM-019
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: repository_pattern_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
    jvm-runtime: runtime standard (no shared-service scope block)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: POST /api/v1/golden-records saves the request body; without an id each repetition inserts another document, and code expects duplicates per UPC. The publish proxy and the enriched-attributes load POST to the remote GoldenRecord service without an idempotency key or request identity. The new-item summary and health-claims CSV emails are sent with no send ledger; a CSV request that fails after some parts returns 500 with no record of the parts already sent. Audit rows get a fresh ObjectId per insert.
  risk_statement: When a remote call or SMTP send times out or the pod is lost mid-operation (CFS-A-008, CFS-A-009, CFS-A-006), the outcome is ambiguous and the caller, a gateway or a user can only repeat the request. Each repetition can publish golden records again, resubmit a Legacy EG load, resend emails or create another golden record document, and nothing can detect or reconcile the duplicate.
  implementation_boundary: 'Repository-owned operation identity: a stable request or operation key for mutating endpoints and outbound mutating calls, a send record for multi-part emails, and identity derived from business data for inserts. Remote deduplication is a contract with the GoldenRecord service owner (EG-E-002).'
  evidence_boundary: Whether the remote publish and enriched-attributes operations deduplicate is external (EG-E-002). SMTP relay acceptance behavior is external (EG-E-005).
  related_step1_items:
  - EG-E-002
  - EG-E-005
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - retry_management
    - durability
    failure_scenario: A remote call or SMTP send times out, or the pod is lost mid-operation, and the request is repeated (CFS-A-008, CFS-A-009, CFS-A-006).
    target_architecture_element: TAE-A-001 application deployment target; TAE-A-003 authoritative state
    causal_mechanism: No operation identity or send record, so a repeat cannot be recognized.
    material_impact: Duplicate publishes, Legacy EG loads, emails and golden record documents after ambiguous failures.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows identity-free mutating operations; the triggering scenarios are approved and credible; duplicate external effects are a specific retry-management impact.
    credible_failure_scenario_refs:
    - CFS-A-008
    - CFS-A-009
    - CFS-A-006
  repository_evidence:
  - evidence_id: EV-F-011-01
    inventory_evidence_ref: EV-C-056
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: createRecord
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 9060bd307a9de4524bd33851827fa0e0b94f885f0867c857ef2a1cfda45b06c1
    original_line_range:
      start_line: 763
      end_line: 773
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @PostMapping\r\n    @Operation(summary = \"Create a new record\", description = \"Create a new golden item record with UPC, Item ID, and flexible data\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"201\", description = \"Record created successfully\"),\r\n        @ApiResponse(responseCode = \"400\", description = \"Invalid request body\")\r\n    })\r\n    public ResponseEntity<GoldenItemRecord> createRecord(@io.swagger.v3.oas.annotations.parameters.RequestBody(description = \"Golden Item Record to create\") @RequestBody GoldenItemRecord record) {\r\n        logger.info(\"POST /api/v1/golden-records - Creating new record: {}\", record);\r\n        GoldenItemRecord savedRecord = service.saveRecord(record);\r\n        return ResponseEntity.status(HttpStatus.CREATED).body(savedRecord);\r\n    }"
  - evidence_id: EV-F-011-02
    inventory_evidence_ref: EV-C-036
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: saveRecord
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c43aee93d777798430cc9b397a1a05c1838b6bc70a7482fecd8062072ad8457e
    original_line_range:
      start_line: 114
      end_line: 117
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public GoldenItemRecord saveRecord(GoldenItemRecord record) {\r\n        logger.info(\"Saving record: {}\", record);\r\n        return repository.save(record);\r\n    }"
  - evidence_id: EV-F-011-03
    inventory_evidence_ref: EV-E-011
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
    symbol: PublishGoldenRecordService.publish
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ad1377788cbf1c638275e83325870b5f2b98fde7e73b13832897c239e70ce822
    original_line_range:
      start_line: 42
      end_line: 61
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public PublishGoldenRecordResponse publish(PublishGoldenRecordRequest request) {\r\n        URI uri = buildUri(request);\r\n        logger.info(\"Calling publishGoldenRecord: {}\", uri);\r\n\r\n        try {\r\n            PublishGoldenRecordResponse response = restClient.post()\r\n                    .uri(uri)\r\n                    .retrieve()\r\n                    .body(PublishGoldenRecordResponse.class);\r\n\r\n            logger.info(\"publishGoldenRecord response: message='{}', executionTime={}ms\",\r\n                    response != null ? response.getMessage() : null,\r\n                    response != null ? response.getExecutionTime() : null);\r\n\r\n            return response;\r\n        } catch (Exception e) {\r\n            logger.error(\"Failed to call publishGoldenRecord at {}: {}\", uri, e.getMessage(), e);\r\n            throw e;\r\n        }\r\n    }"
  - evidence_id: EV-F-011-04
    inventory_evidence_ref: EV-E-017
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java
    symbol: LegacyEgEnrichedAttributesService.loadFromLegacyEg
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6753f72b8f7dda7361e9333b52f73efcf7f6c10892c7e19daf8bcc0a8d478418
    original_line_range:
      start_line: 24
      end_line: 43
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,\r\n                                             LegacyEgOAuthTokenService tokenService) {\r\n        this.publishConfig = publishConfig;\r\n        this.tokenService = tokenService;\r\n        this.restClient = RestClient.builder().build();\r\n    }\r\n\r\n    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {\r\n        String endpoint = publishConfig.getLegacyEgEndpoint();\r\n        String bearerToken = tokenService.resolveBearerToken();\r\n        logger.info(\"Calling Legacy EG enriched attributes endpoint: {}\", endpoint);\r\n\r\n        return restClient.post()\r\n                .uri(endpoint)\r\n                .contentType(MediaType.APPLICATION_JSON)\r\n                .headers(headers -> headers.setBearerAuth(bearerToken))\r\n                .body(request)\r\n                .retrieve()\r\n                .toEntity(String.class);\r\n    }"
  - evidence_id: EV-F-011-05
    inventory_evidence_ref: EV-E-020
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
    symbol: mailSender.send
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0bde1051f6cbfdada3f1cce2cb3314ec076ffe26e305af921f043bb126029c91
    original_line_range:
      start_line: 100
      end_line: 141
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        while (true) {\r\n            Map<String, Object> chunkResp = goldenItemRecordService.getHealthClaimsChunkAfter(upcFilter, groupCode, hasLiData, source, cursor, chunkSizeUpcs);\r\n            @SuppressWarnings(\"unchecked\")\r\n            List<Map<String, Object>> chunk = (List<Map<String, Object>>) chunkResp.getOrDefault(\"items\", Collections.emptyList());\r\n            if (chunk.isEmpty()) break;\r\n            partNum++;\r\n\r\n            String csv = buildHealthClaimsCsv(chunk);\r\n            byte[] csvBytes = csv.getBytes(StandardCharsets.UTF_8);\r\n\r\n            int startIdx = upcsSent + 1;\r\n            int endIdx   = upcsSent + chunk.size();\r\n            String filename = \"health-claims-\" + stamp + \"-part-\"\r\n                    + String.format(\"%03d\", partNum)\r\n                    + (totalChunks > 0 ? \"-of-\" + String.format(\"%03d\", totalChunks) : \"\")\r\n                    + \".csv\";\r\n\r\n            String subject = \"MSP Golden Record — Health Claims Export — Part \"\r\n                    + partNum + (totalChunks > 0 ? \" of \" + totalChunks : \"\")\r\n                    + \" (UPCs \" + startIdx + \"–\" + endIdx + \")\";\r\n            String html = buildHealthClaimsChunkEmailBody(partNum, totalChunks, startIdx, endIdx,\r\n                    chunk.size(), upcFilter, asOf, filename);\r\n\r\n            MimeMessage message = mailSender.createMimeMessage();\r\n            MimeMessageHelper helper = new MimeMessageHelper(message, true, \"UTF-8\");\r\n            helper.setFrom(fromAddress);\r\n            helper.setTo(emails.toArray(new String[0]));\r\n            helper.setSubject(subject);\r\n            helper.setText(html, true);\r\n            helper.addAttachment(filename, new ByteArrayResource(csvBytes), \"text/csv\");\r\n\r\n            mailSender.send(message);\r\n            sentChunks++;\r\n            upcsSent += chunk.size();\r\n            log.info(\"Health Claims chunk {} sent ({} UPCs, {} bytes) to {}\",\r\n                    partNum, chunk.size(), csvBytes.length, emails);\r\n\r\n            Boolean hasMore = (Boolean) chunkResp.get(\"hasMore\");\r\n            cursor = (String) chunkResp.get(\"lastId\");\r\n            if (hasMore == null || !hasMore || cursor == null) break;\r\n            if (partNum >= 1000) break; // safety\r\n        }"
  - evidence_id: EV-F-011-06
    inventory_evidence_ref: EV-F-047
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
    symbol: mailSender.send
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ef2e0945bb130322737649b0ef857b8bfa023fb0c3538ab32239f1c63e256848
    original_line_range:
      start_line: 325
      end_line: 334
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        MimeMessage message = mailSender.createMimeMessage();\r\n        MimeMessageHelper helper = new MimeMessageHelper(message, true, \"UTF-8\");\r\n        helper.setFrom(fromAddress);\r\n        helper.setTo(emails.toArray(new String[0]));\r\n        helper.setSubject(\"MSP New Item Summary Report — \" + startDate + \" to \" + endDate);\r\n        helper.setText(html, true);\r\n\r\n        mailSender.send(message);\r\n        log.info(\"New Item Summary report sent to {}\", emails);\r\n    }"
  - evidence_id: EV-F-011-07
    inventory_evidence_ref: EV-C-040
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: recordAuditEntry
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: cf085fc94bbe9b8c5ca8516f1bf9dfaa5623e17d656eaaee8c3045c20943e032
    original_line_range:
      start_line: 223
      end_line: 251
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void recordAuditEntry(GoldenItemRecord record,\r\n                                 String attributePath,\r\n                                 Object previousValue,\r\n                                 Object updatedValue,\r\n                                 String updatedBy,\r\n                                 String updatedRole,\r\n                                 String source) {\r\n        if (record == null) {\r\n            return;\r\n        }\r\n\r\n        try {\r\n            Document auditDoc = new Document();\r\n            auditDoc.put(\"upc\", record.getUpc());\r\n            auditDoc.put(\"itemId\", record.getItemId());\r\n            auditDoc.put(\"attributePath\", attributePath);\r\n            auditDoc.put(\"previousValue\", previousValue);\r\n            auditDoc.put(\"updatedValue\", updatedValue);\r\n            auditDoc.put(\"updatedBy\", updatedBy);\r\n            auditDoc.put(\"updatedRole\", updatedRole);\r\n            auditDoc.put(\"updatedAt\", Date.from(Instant.now()));\r\n            auditDoc.put(\"source\", source);\r\n\r\n            mongoTemplate.getCollection(\"gr_stats_audit\").insertOne(auditDoc);\r\n            logger.info(\"Audit entry written for UPC: {} path: {} by: {}\", record.getUpc(), attributePath, updatedBy);\r\n        } catch (Exception e) {\r\n            logger.warn(\"Failed to write audit entry for UPC: {} and path: {}\", record.getUpc(), attributePath, e);\r\n        }\r\n    }"
```

### F-012: Kafka statistics and scan progress live in per-pod memory, and consumer restarts re-append the replayed window

Each instance keeps image-change timestamps and seven-day item summaries in in-memory deques that are filled by its own 24 hour and seven-day consumer threads. After any consumer exception the loop sleeps 15 s, creates a new consumer, seeks back 24 hours or seven days and appends matching records again, while the deques are not cleared, so the replayed window is counted twice. Records are counted per delivery with no key, offset or eventId deduplication, and pruning removes entries only from the front although records from several partitions and from both threads arrive out of timestamp order. The count and item APIs read only the serving instance, and health-claims scan progress is also per instance, so a poll served by another replica starts a separate scan.

Risk: Any transient broker or network error (CFS-A-003) inflates the reported counts on that pod until the process restarts, and every replica and both regions report different counts and freshness for the same request (CFS-A-010). Pod restarts, rescheduling and failover reset the counts and replay up to seven days from the cluster, and scan polls that land on another pod restart the scan. The dashboard cannot present a consistent or correct picture across instances or after recovery.

```yaml
finding:
  finding_id: F-012
  title: Kafka statistics and scan progress live in per-pod memory, and consumer restarts re-append the replayed window
  finding_status: verified
  amendment_ids:
  - AMEND-2026-12-11-002
  finding_disposition: rejected
  severity: critical
  severity_basis: primary control KAFKA-003 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: KAFKA-003
  related_control_ids:
  - APP-AA-010
  standards:
  - standard: confluent-kafka
    standard_id: confluent-kafka
    version: 3.2.0
    grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: KAFKA-003
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-AA-010
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    confluent-kafka: in_scope (approved_application_architecture_context)
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: Each instance keeps image-change timestamps and seven-day item summaries in in-memory deques that are filled by its own 24 hour and seven-day consumer threads. After any consumer exception the loop sleeps 15 s, creates a new consumer, seeks back 24 hours or seven days and appends matching records again, while the deques are not cleared, so the replayed window is counted twice. Records are counted per delivery with no key, offset or eventId deduplication, and pruning removes entries only from the front although records from several partitions and from both threads arrive out of timestamp order. The count and item APIs read only the serving instance, and health-claims scan progress is also per instance, so a poll served by another replica starts a separate scan.
  risk_statement: Any transient broker or network error (CFS-A-003) inflates the reported counts on that pod until the process restarts, and every replica and both regions report different counts and freshness for the same request (CFS-A-010). Pod restarts, rescheduling and failover reset the counts and replay up to seven days from the cluster, and scan polls that land on another pod restart the scan. The dashboard cannot present a consistent or correct picture across instances or after recovery.
  implementation_boundary: 'Repository-owned consumption state: idempotent counting keyed by record identity or offsets, clearing or rebuilding state on consumer restart, order-independent pruning, and a shared or durable store for results that must be consistent across replicas and regions. Step 2 does not choose the store.'
  evidence_boundary: The magnitude depends on restart frequency and traffic (UNC-D-005). Replica count and topic retention are external (EG-D-008, EG-D-005).
  related_step1_items:
  - UNC-D-005
  - EG-D-005
  - EG-D-008
  - EG-F-001
  dependency_context:
    dependency: confluent-kafka
    operating_scenario: independent_regional_active_active
    scenario_source: approved_application_architecture_context
    context_id: not_provided
    context_version: 1.0.0
    scenario_policy_id: KAFKA-OPERATING-SCENARIO
    scenario_policy_version: 3.4.0
    scenario_rule_id: KAFKA-SCENARIO-006
    scenario_validation_status: consistent
    architecture_confirmation_required: false
    processing_model: stateless_consumer
    regional_processing_model: multi_active
    external_side_effects: none
    kafka_backed_state: none
    conditional_assumptions: []
    related_state_dependencies:
    - mongodb (MDB-INT-001, MDB-INT-002; Atlas Global Cluster target; atlas_kafka_scenario consistent; the Kafka path only reads gr_goldenitemrecord)
    atlas_policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
    atlas_policy_version: 1.0.0
    atlas_resolution_status: consistent
    deployed_topology_verified: false
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - state_recovery
    - workload_ownership
    failure_scenario: A regional Kafka disturbance restarts a consumer, or instances and regions hold different in-memory state (CFS-A-003, CFS-A-010).
    target_architecture_element: TAE-A-006 Kafka operating target; TAE-A-001 application deployment target
    causal_mechanism: Replay into retained deques without deduplication, ordering-dependent pruning, and per-pod result state.
    material_impact: Inflated and inconsistent statistics after recovery and across replicas and regions.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows the non-idempotent replay and pod-local state; the scenarios are approved credible failures (CFS-A-010 names these deques); the state-recovery impact is specific.
    credible_failure_scenario_refs:
    - CFS-A-003
    - CFS-A-010
  repository_evidence:
  - evidence_id: EV-F-012-01
    inventory_evidence_ref: EV-D-013
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: runConsumer
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f8ec7b4b4f9ddf1f560807a87e817a2aae106886db5266f519a7b7b41c056d59
    original_line_range:
      start_line: 134
      end_line: 154
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private void runConsumer(String topicName) {\r\n        while (running.get()) {\r\n            try (KafkaConsumer<String, String> consumer = new KafkaConsumer<>(buildConsumerProps())) {\r\n                // 1. Resolve partitions\r\n                List<TopicPartition> partitions = resolvePartitions(topicName);\r\n                consumer.assign(partitions);\r\n\r\n                // 2. Seek to 24h ago (historical backfill)\r\n                long startMs = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);\r\n                Map<TopicPartition, OffsetSpec> startSpecs = new HashMap<>();\r\n                partitions.forEach(tp -> startSpecs.put(tp, OffsetSpec.forTimestamp(startMs)));\r\n                Map<TopicPartition, ListOffsetsResult.ListOffsetsResultInfo> startInfos =\r\n                        kafkaAdminClient.listOffsets(startSpecs).all().get(30, TimeUnit.SECONDS);\r\n\r\n                // 3. Get current end offsets to know when we've caught up\r\n                Map<TopicPartition, OffsetSpec> endSpecs = new HashMap<>();\r\n                partitions.forEach(tp -> endSpecs.put(tp, OffsetSpec.latest()));\r\n                Map<TopicPartition, ListOffsetsResult.ListOffsetsResultInfo> endInfos =\r\n                        kafkaAdminClient.listOffsets(endSpecs).all().get(30, TimeUnit.SECONDS);\r\n\r\n                Map<TopicPartition, Long> catchupEndOffsets = new HashMap<>();"
  - evidence_id: EV-F-012-02
    inventory_evidence_ref: EV-D-017
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: Thread.sleep
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7d88a30b87c770fd4fa6680c6d07fe69e7fb88350e84f8659fcf98f4192fc551
    original_line_range:
      start_line: 212
      end_line: 222
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "            } catch (Exception e) {\r\n                if (running.get()) {\r\n                    logger.warn(\"[{}] Consumer error, restarting in 15s: {}\", topicName, e.getMessage());\r\n                    try { Thread.sleep(15_000); } catch (InterruptedException ie) {\r\n                        Thread.currentThread().interrupt();\r\n                        break;\r\n                    }\r\n                }\r\n            }\r\n        }\r\n        logger.info(\"[{}] 24h consumer thread stopped.\", topicName);"
  - evidence_id: EV-F-012-03
    inventory_evidence_ref: EV-D-015
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: hasImageChange
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b9fb053fb3f597e54f417b59866759658783268ccc8d32b483d310ffa8249687
    original_line_range:
      start_line: 171
      end_line: 195
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "                // 4. Continuous poll loop — first catches up, then tails\r\n                while (running.get()) {\r\n                    ConsumerRecords<String, String> records = consumer.poll(Duration.ofMillis(500));\r\n                    topicLastPollMs.get(topicName).set(System.currentTimeMillis());\r\n                    long cutoff = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);\r\n\r\n                    for (ConsumerRecord<String, String> record : records) {\r\n                        if (hasImageChange(topicName, record.value())) {\r\n                            // Write to 24h deque\r\n                            topicTimestamps.get(topicName).addLast(record.timestamp());\r\n                            // Also write to 7d deque so 7d count is never less than 24h count\r\n                            topicTimestamps7d.get(topicName).addLast(record.timestamp());\r\n                            Map<String, Object> item = extractItemSummary(record.value(), record.timestamp(), topicName);\r\n                            if (item != null) {\r\n                                topicItems7d.get(topicName).addLast(item);\r\n                            }\r\n                        }\r\n                    }\r\n\r\n                    // Prune entries older than 24h from the front of the deque\r\n                    ConcurrentLinkedDeque<Long> deque = topicTimestamps.get(topicName);\r\n                    while (!deque.isEmpty() && deque.peekFirst() < cutoff) {\r\n                        deque.pollFirst();\r\n                    }\r\n                    pruneItems7d(topicName, System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7));"
  - evidence_id: EV-F-012-04
    inventory_evidence_ref: EV-D-019
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: oneDayAgo
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 43fa6db35f4ccfdfb3e2de5ef6e84bc740a0f1ff4193195055c26b17779dba2b
    original_line_range:
      start_line: 262
      end_line: 284
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "                    ConsumerRecords<String, String> records = consumer.poll(Duration.ofMillis(500));\r\n                    long cutoff7d = System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7);\r\n\r\n                    for (ConsumerRecord<String, String> record : records) {\r\n                        // Only store messages older than 24h — the 24h consumer already covers\r\n                        // the recent window and feeds topicTimestamps7d directly, avoiding doubles\r\n                        long oneDayAgo = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);\r\n                        if (record.timestamp() < oneDayAgo\r\n                                && hasImageChange(topicName, record.value())) {\r\n                            topicTimestamps7d.get(topicName).addLast(record.timestamp());\r\n                            Map<String, Object> item = extractItemSummary(record.value(), record.timestamp(), topicName);\r\n                            if (item != null) {\r\n                                topicItems7d.get(topicName).addLast(item);\r\n                            }\r\n                        }\r\n                    }\r\n\r\n                    // Prune entries older than 7 days\r\n                    ConcurrentLinkedDeque<Long> deque7d = topicTimestamps7d.get(topicName);\r\n                    while (!deque7d.isEmpty() && deque7d.peekFirst() < cutoff7d) {\r\n                        deque7d.pollFirst();\r\n                    }\r\n                    pruneItems7d(topicName, cutoff7d);"
  - evidence_id: EV-F-012-05
    inventory_evidence_ref: EV-D-022
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: getImageChangeCountByTopicLast24Hours
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 069241b0d680dd2c0fdd22171e173a9fe1cd0801d8fb719d688fba37b6133529
    original_line_range:
      start_line: 328
      end_line: 358
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Map<String, Object> getImageChangeCountByTopicLast24Hours(List<String> topics) {\r\n        long cutoff = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);\r\n        Map<String, Long> counts = new LinkedHashMap<>();\r\n        boolean allCaughtUp = true;\r\n\r\n        for (String topic : topics) {\r\n            ConcurrentLinkedDeque<Long> deque = topicTimestamps.get(topic);\r\n            AtomicBoolean caughtUp = topicCaughtUp.get(topic);\r\n            if (deque == null || caughtUp == null) {\r\n                counts.put(topic, 0L);\r\n                allCaughtUp = false;\r\n            } else {\r\n                pruneTimestamps(deque, cutoff);\r\n                counts.put(topic, (long) deque.size());\r\n                if (!caughtUp.get()) allCaughtUp = false;\r\n            }\r\n        }\r\n\r\n        long total = counts.values().stream().mapToLong(Long::longValue).sum();\r\n        String asOf = ZonedDateTime.now(ZoneId.of(\"America/Los_Angeles\")).format(DISPLAY_FMT);\r\n\r\n        Map<String, Object> response = new LinkedHashMap<>();\r\n        response.put(\"topics\", counts);\r\n        response.put(\"totalImageChanges\", total);\r\n        response.put(\"cacheHit\", true);\r\n        response.put(\"cacheFresh\", allCaughtUp);\r\n        response.put(\"refreshInProgress\", !allCaughtUp);\r\n        response.put(\"computedAtEpochMs\", System.currentTimeMillis());\r\n        response.put(\"asOf\", asOf);\r\n        return response;\r\n    }"
  - evidence_id: EV-F-012-06
    inventory_evidence_ref: EV-D-010
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: topicTimestamps
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e873529da807da5109235051dedb7089eb671054892b4a08926e32f71aaa1ae1
    original_line_range:
      start_line: 77
      end_line: 92
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    // Per-topic rolling deque of message timestamps (epoch ms) for matched records — 24h window\r\n    private final Map<String, ConcurrentLinkedDeque<Long>> topicTimestamps = new ConcurrentHashMap<>();\r\n    // True once the initial 24h catch-up for a topic is complete\r\n    private final Map<String, AtomicBoolean> topicCaughtUp = new ConcurrentHashMap<>();\r\n    // Epoch ms of the last poll activity per topic (24h consumer)\r\n    private final Map<String, AtomicLong> topicLastPollMs = new ConcurrentHashMap<>();\r\n\r\n    // Per-topic rolling deque of message timestamps (epoch ms) for matched records — 7-day window\r\n    private final Map<String, ConcurrentLinkedDeque<Long>> topicTimestamps7d = new ConcurrentHashMap<>();\r\n    // Per-topic rolling deque of matched item details for 7-day window\r\n    private final Map<String, ConcurrentLinkedDeque<Map<String, Object>>> topicItems7d = new ConcurrentHashMap<>();\r\n    // True once the initial 7-day catch-up for a topic is complete\r\n    private final Map<String, AtomicBoolean> topicCaughtUp7d = new ConcurrentHashMap<>();\r\n\r\n    // Flag to stop consumer threads on shutdown\r\n    private final AtomicBoolean running = new AtomicBoolean(true);"
  - evidence_id: EV-F-012-07
    inventory_evidence_ref: EV-F-024
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
    symbol: triggerScanIfNeeded
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 226e292dda2fdb48767795823879de4610e92e9c86bb20ff240be04b570d56c0
    original_line_range:
      start_line: 283
      end_line: 297
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private void triggerScanIfNeeded(String upc, String groupCode, boolean hasLiData,\r\n                                     String source, String cacheKey) {\r\n        Object[] entry = cache.get(cacheKey);\r\n        boolean cacheDone = entry != null\r\n                && (System.currentTimeMillis() - (long) entry[0]) < CACHE_TTL_MS\r\n                && entry.length >= 4 && Boolean.FALSE.equals(entry[3]);\r\n        if (cacheDone) return;\r\n        // computeIfAbsent guarantees only one scan runs per cacheKey even under concurrent calls.\r\n        inflight.computeIfAbsent(cacheKey, k -> {\r\n            CompletableFuture<Map<String, Object>> f = CompletableFuture.supplyAsync(() ->\r\n                    computeUncached(upc, groupCode, hasLiData, source, cacheKey), executor);\r\n            f.whenComplete((r, t) -> inflight.remove(cacheKey, f));\r\n            return f;\r\n        });\r\n    }"
```

### F-013: The consumed topic is a compile-time literal, contrary to the approved contract to bind both regional origin topics

KafkaMessageCountService.WATCH_TOPICS is a static constant holding the single topic MEITEM-GOLDEN-RECORD, with no configuration key, and both consumer threads and the debug scan read only that topic. The approved Kafka contract requires consumers in each region to bind both origin topics of a logical topic on the local cluster and states that a consumer topic setting that can name only one topic does not meet the contract.

Risk: Under the approved independent regional clusters with topic mirroring, each region sees only the topic name compiled into the code. Records that originate in the other region and arrive through the mirrored origin topic are not counted, so statistics in a region are incomplete, and after the loss of one region (CFS-A-001) or a mirroring interruption (CFS-A-004) the surviving region cannot report the full publish activity. Adapting the binding per region requires a code release.

```yaml
finding:
  finding_id: F-013
  title: The consumed topic is a compile-time literal, contrary to the approved contract to bind both regional origin topics
  finding_status: verified
  amendment_ids:
  - AMEND-2026-12-11-002
  finding_disposition: rejected
  severity: critical
  severity_basis: primary control KAFKA-011 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: KAFKA-011
  related_control_ids:
  - KAFKA-012
  - KAFKA-ATLAS-002
  - APP-CONF-014
  standards:
  - standard: confluent-kafka
    standard_id: confluent-kafka
    version: 3.2.0
    grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: KAFKA-011
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: KAFKA-012
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: KAFKA-ATLAS-002
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-CONF-014
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    confluent-kafka: in_scope (approved_application_architecture_context)
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: KafkaMessageCountService.WATCH_TOPICS is a static constant holding the single topic MEITEM-GOLDEN-RECORD, with no configuration key, and both consumer threads and the debug scan read only that topic. The approved Kafka contract requires consumers in each region to bind both origin topics of a logical topic on the local cluster and states that a consumer topic setting that can name only one topic does not meet the contract.
  risk_statement: Under the approved independent regional clusters with topic mirroring, each region sees only the topic name compiled into the code. Records that originate in the other region and arrive through the mirrored origin topic are not counted, so statistics in a region are incomplete, and after the loss of one region (CFS-A-001) or a mirroring interruption (CFS-A-004) the surviving region cannot report the full publish activity. Adapting the binding per region requires a code release.
  implementation_boundary: 'Repository-owned topic binding: configurable topic names that can bind both regional origin topics of the logical topic per deployment. Step 2 does not choose topic names; they come from the Kafka design and platform (EG-D-003).'
  evidence_boundary: Deployed origin and mirror topic names, cluster links and lag are external (EG-D-003, EG-A-002). Whether external producers set eventId and originRegion is external (EG-D-004).
  related_step1_items:
  - UNC-A-017
  - EG-D-003
  - EG-A-002
  - EG-D-004
  dependency_context:
    dependency: confluent-kafka
    operating_scenario: independent_regional_active_active
    scenario_source: approved_application_architecture_context
    context_id: not_provided
    context_version: 1.0.0
    scenario_policy_id: KAFKA-OPERATING-SCENARIO
    scenario_policy_version: 3.4.0
    scenario_rule_id: KAFKA-SCENARIO-006
    scenario_validation_status: consistent
    architecture_confirmation_required: false
    processing_model: stateless_consumer
    regional_processing_model: multi_active
    external_side_effects: none
    kafka_backed_state: none
    conditional_assumptions: []
    related_state_dependencies:
    - mongodb (MDB-INT-001, MDB-INT-002; Atlas Global Cluster target; atlas_kafka_scenario consistent; the Kafka path only reads gr_goldenitemrecord)
    atlas_policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
    atlas_policy_version: 1.0.0
    atlas_resolution_status: consistent
    deployed_topology_verified: false
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - regional_failover
    failure_scenario: Topic mirroring is absent or lagging, or one region is lost while the other keeps serving (CFS-A-004, CFS-A-001).
    target_architecture_element: TAE-A-007 Kafka connectivity and mirroring target (consumers bind both origin topics)
    causal_mechanism: A single hard-coded topic name cannot bind the regional origin topics required by the approved contract.
    material_impact: Incomplete regional statistics and no way to follow the approved mirroring model without rebuilding.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code contradicts approved Kafka contract rows (EV-A-132, EV-A-133); kafka_topic_mirroring_absent is a qualifying failure scenario in the policy; the impact is specific to regional failover.
    credible_failure_scenario_refs:
    - CFS-A-004
    - CFS-A-001
  repository_evidence:
  - evidence_id: EV-F-013-01
    inventory_evidence_ref: EV-D-007
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: WATCH_TOPICS
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c82c3aa6f41de2274b1eb4f940e7b5c55573ecd23dad33c4534e6f5264f5c8ae
    original_line_range:
      start_line: 56
      end_line: 57
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private static final List<String> WATCH_TOPICS =\r\n            List.of(\"MEITEM-GOLDEN-RECORD\");"
  - evidence_id: EV-F-013-02
    inventory_evidence_ref: EV-D-011
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: startContinuousConsumers
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f7cc1532e921e70dc5477fa303af5aff267dbffd09d5571b348a3a7cf9c78104
    original_line_range:
      start_line: 94
      end_line: 124
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @PostConstruct\r\n    public void startContinuousConsumers() {\r\n        // Clear in-memory state on startup to avoid carrying any stale cache entries\r\n        topicTimestamps.clear();\r\n        topicCaughtUp.clear();\r\n        topicLastPollMs.clear();\r\n        topicTimestamps7d.clear();\r\n        topicItems7d.clear();\r\n        topicCaughtUp7d.clear();\r\n\r\n        for (String topic : WATCH_TOPICS) {\r\n            // 24h consumer\r\n            topicTimestamps.put(topic, new ConcurrentLinkedDeque<>());\r\n            topicCaughtUp.put(topic, new AtomicBoolean(false));\r\n            topicLastPollMs.put(topic, new AtomicLong(0L));\r\n            final String t24 = topic;\r\n            Thread thread24 = new Thread(() -> runConsumer(t24), \"kafka-listener-24h-\" + t24);\r\n            thread24.setDaemon(true);\r\n            thread24.start();\r\n\r\n            // 7-day consumer (separate thread, separate deque)\r\n            topicTimestamps7d.put(topic, new ConcurrentLinkedDeque<>());\r\n            topicItems7d.put(topic, new ConcurrentLinkedDeque<>());\r\n            topicCaughtUp7d.put(topic, new AtomicBoolean(false));\r\n            final String t7d = topic;\r\n            Thread thread7d = new Thread(() -> runConsumer7d(t7d), \"kafka-listener-7d-\" + t7d);\r\n            thread7d.setDaemon(true);\r\n            thread7d.start();\r\n        }\r\n        logger.info(\"Started 24h and 7-day continuous Kafka listeners for topics: {}\", WATCH_TOPICS);\r\n    }"
  - evidence_id: EV-F-013-03
    inventory_evidence_ref: EV-D-029
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: buildConsumerProps
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c8c83c5f16e42d364d1e555cfd0192ecfe32dbf84b3f081d5a9aa7d922ef1db6
    original_line_range:
      start_line: 570
      end_line: 594
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private Properties buildConsumerProps() {\r\n        Properties props = new Properties();\r\n        props.put(ConsumerConfig.BOOTSTRAP_SERVERS_CONFIG, kafkaConnectionConfig.getBootstrapServers());\r\n        props.put(ConsumerConfig.GROUP_ID_CONFIG, \"image-change-live-\" + UUID.randomUUID());\r\n        props.put(ConsumerConfig.ENABLE_AUTO_COMMIT_CONFIG, \"false\");\r\n        props.put(ConsumerConfig.AUTO_OFFSET_RESET_CONFIG, \"none\");\r\n        props.put(ConsumerConfig.MAX_POLL_RECORDS_CONFIG, \"5000\");\r\n        props.put(ConsumerConfig.FETCH_MAX_BYTES_CONFIG, \"52428800\");\r\n        props.put(ConsumerConfig.MAX_PARTITION_FETCH_BYTES_CONFIG, \"10485760\");\r\n        props.put(ConsumerConfig.FETCH_MIN_BYTES_CONFIG, \"1\");\r\n        props.put(ConsumerConfig.FETCH_MAX_WAIT_MS_CONFIG, \"500\");\r\n        props.put(ConsumerConfig.REQUEST_TIMEOUT_MS_CONFIG, \"30000\");\r\n        props.put(ConsumerConfig.DEFAULT_API_TIMEOUT_MS_CONFIG, \"30000\");\r\n        props.put(ConsumerConfig.SESSION_TIMEOUT_MS_CONFIG, \"30000\");\r\n        props.put(ConsumerConfig.HEARTBEAT_INTERVAL_MS_CONFIG, \"10000\");\r\n        props.put(ConsumerConfig.MAX_POLL_INTERVAL_MS_CONFIG, \"300000\");\r\n        props.put(ConsumerConfig.KEY_DESERIALIZER_CLASS_CONFIG, StringDeserializer.class.getName());\r\n        props.put(ConsumerConfig.VALUE_DESERIALIZER_CLASS_CONFIG, StringDeserializer.class.getName());\r\n        props.put(\"security.protocol\", kafkaConnectionConfig.getSecurityProtocol());\r\n        props.put(SaslConfigs.SASL_MECHANISM, kafkaConnectionConfig.getSaslMechanism());\r\n        props.put(SaslConfigs.SASL_JAAS_CONFIG,\r\n                String.format(\"org.apache.kafka.common.security.scram.ScramLoginModule required username=\\\"%s\\\" password=\\\"%s\\\";\",\r\n                        kafkaConnectionConfig.getUsername(), kafkaConnectionConfig.getPassword()));\r\n        return props;\r\n    }"
```

### F-014: Failed health-claims comparisons are reported as complete results or as HTTP 200 responses

computeUncached counts each UPC as evaluated and catches any failure or 60 s timeout of its per-UPC classification with a WARN, so failed lookups become non-differences while the scan publishes totals as complete. countDifferences catches any failure of its 30 minute wait and returns an error map, which GET /health-claims-diff-count wraps in HTTP 200. After a coalesced wait fails, a new scan starts. Callers cannot distinguish a complete result, a partial result and a failure.

Risk: When MongoDB or the ODS collections slow down or fail during a scan (CFS-A-002), the dashboard reports understated difference counts and lists as if they were complete, and clients see HTTP 200 for failed requests, so monitoring of status codes misses the failure (CFS-A-012). Decisions about health-claims data are made on silently partial results.

```yaml
finding:
  finding_id: F-014
  title: Failed health-claims comparisons are reported as complete results or as HTTP 200 responses
  finding_status: verified
  amendment_ids:
  - AMEND-2026-12-11-002
  finding_disposition: rejected
  severity: critical
  severity_basis: primary control APP-CORRECT-002 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-CORRECT-002
  related_control_ids:
  - APP-WEB-002
  - APP-FALLBACK-001
  - AKS-ISTIO-015
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  control_activation:
  - control_id: APP-CORRECT-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-WEB-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-FALLBACK-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-015
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  shared_service_scope:
    application: master standard (application scope)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: computeUncached counts each UPC as evaluated and catches any failure or 60 s timeout of its per-UPC classification with a WARN, so failed lookups become non-differences while the scan publishes totals as complete. countDifferences catches any failure of its 30 minute wait and returns an error map, which GET /health-claims-diff-count wraps in HTTP 200. After a coalesced wait fails, a new scan starts. Callers cannot distinguish a complete result, a partial result and a failure.
  risk_statement: When MongoDB or the ODS collections slow down or fail during a scan (CFS-A-002), the dashboard reports understated difference counts and lists as if they were complete, and clients see HTTP 200 for failed requests, so monitoring of status codes misses the failure (CFS-A-012). Decisions about health-claims data are made on silently partial results.
  implementation_boundary: 'Repository-owned result semantics: per-UPC failures counted and reported separately, partial results marked as partial, and failures mapped to error status codes. Step 2 does not choose response shapes.'
  evidence_boundary: None beyond the shared MongoDB evidence gaps.
  related_step1_items: []
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - fault_tolerance
    - failure_observability
    failure_scenario: MongoDB or the ODS collections are slow or fail while a scan runs (CFS-A-002, CFS-A-012).
    target_architecture_element: TAE-A-003 authoritative state; TAE-A-001 application deployment target
    causal_mechanism: Failures are converted to defaults and success responses.
    material_impact: Partial and failed comparisons are presented as complete and successful, hiding the dependency failure.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows the conversion; the scenario is approved and credible; the impact is a specific loss of failure visibility and result integrity during dependency degradation.
    credible_failure_scenario_refs:
    - CFS-A-002
    - CFS-A-012
  repository_evidence:
  - evidence_id: EV-F-014-01
    inventory_evidence_ref: EV-F-023
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
    symbol: computeUncached
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3608828cdb5b90c08cfdedf10883d8743c67b08d05fb4f2847c9ece7787191da
    original_line_range:
      start_line: 107
      end_line: 155
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private Map<String, Object> computeUncached(String upc, String groupCode, boolean hasLiData, String source, String cacheKey) {\r\n        long t0 = System.nanoTime();\r\n        long total = 0;\r\n        long withDiffs = 0;\r\n        long withRanklessClaim = 0;\r\n        long withNotInGr = 0;\r\n        String cursor = null;\r\n        // Collected so the diff-only / no-rank-only / not-in-gr endpoints can paginate\r\n        // without re-scanning. Order matches the GR _id-desc cursor so pagination is\r\n        // stable across polls.\r\n        List<Map<String, Object>> diffItems = new ArrayList<>();\r\n        List<Map<String, Object>> noRankItems = new ArrayList<>();\r\n        List<Map<String, Object>> notInGrItems = new ArrayList<>();\r\n        // Publish an initial empty/in-progress entry so the scan endpoints can\r\n        // immediately return a \"scanning…\" response on their first poll.\r\n        publishProgress(cacheKey, 0, 0, 0, 0, diffItems, noRankItems, notInGrItems, true, 0);\r\n\r\n        outer:\r\n        while (total < MAX_UPCS) {\r\n            Map<String, Object> chunk = goldenItemRecordService.getHealthClaimsChunkAfter(\r\n                    upc, groupCode, hasLiData, source, cursor, CHUNK_SIZE);\r\n            @SuppressWarnings(\"unchecked\")\r\n            List<Map<String, Object>> items = (List<Map<String, Object>>) chunk.getOrDefault(\"items\", Collections.emptyList());\r\n            if (items.isEmpty()) break;\r\n\r\n            // Single ODS lookup per UPC, classified for both views.\r\n            List<CompletableFuture<UpcClassification>> futures = items.stream().map(item ->\r\n                CompletableFuture.supplyAsync(() -> classifyUpc(item), executor)\r\n            ).collect(Collectors.toList());\r\n\r\n            for (int i = 0; i < futures.size(); i++) {\r\n                CompletableFuture<UpcClassification> f = futures.get(i);\r\n                Map<String, Object> item = items.get(i);\r\n                total++;\r\n                try {\r\n                    UpcClassification cls = f.get(PER_UPC_TIMEOUT_SEC, TimeUnit.SECONDS);\r\n                    if (cls == null) continue;\r\n                    if (cls.hasDiff) { withDiffs++; diffItems.add(item); }\r\n                    if (cls.hasRanklessClaim) { withRanklessClaim++; noRankItems.add(item); }\r\n                    if (cls.hasNotInGrClaim)   { withNotInGr++;       notInGrItems.add(item); }\r\n                } catch (Exception e) {\r\n                    logger.warn(\"Per-UPC classification failed: {}\", e.getMessage());\r\n                }\r\n            }\r\n            // Publish progress after each chunk so the scan endpoints show partial\r\n            // results without waiting for the full scan to finish.\r\n            publishProgress(cacheKey, total, withDiffs, withRanklessClaim, withNotInGr,\r\n                    diffItems, noRankItems, notInGrItems, true,\r\n                    (System.nanoTime() - t0) / 1_000_000L);"
  - evidence_id: EV-F-014-02
    inventory_evidence_ref: EV-F-022
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
    symbol: countDifferences
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6676915b686901f527895d2ba1d49dbec86825ad3afbd3285e75aa004c85f0ef
    original_line_range:
      start_line: 60
      end_line: 95
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Map<String, Object> countDifferences(String upc, String groupCode, boolean hasLiData, String source) {\r\n        String cacheKey = cacheKey(upc, groupCode, hasLiData, source);\r\n        Object[] cached = cache.get(cacheKey);\r\n        // Skip cache hits whose scan hasn't finished — countDifferences callers expect\r\n        // a final, totalEvaluated-complete result.\r\n        boolean cacheDone = cached != null\r\n                && (System.currentTimeMillis() - (long) cached[0]) < CACHE_TTL_MS\r\n                && !(cached.length >= 4 && Boolean.TRUE.equals(cached[3]));\r\n        if (cacheDone) {\r\n            @SuppressWarnings(\"unchecked\")\r\n            Map<String, Object> hit = (Map<String, Object>) cached[1];\r\n            Map<String, Object> copy = new LinkedHashMap<>(hit);\r\n            copy.put(\"fromCache\", true);\r\n            return copy;\r\n        }\r\n        // Coalesce concurrent requests for the same filter combo so we don't run the\r\n        // expensive scan twice in parallel.\r\n        CompletableFuture<Map<String, Object>> existing = inflight.get(cacheKey);\r\n        if (existing != null) {\r\n            try { return existing.get(30, TimeUnit.MINUTES); }\r\n            catch (Exception e) { logger.warn(\"Coalesced wait failed: {}\", e.getMessage()); }\r\n        }\r\n        CompletableFuture<Map<String, Object>> myFuture = CompletableFuture.supplyAsync(() ->\r\n                computeUncached(upc, groupCode, hasLiData, source, cacheKey), executor);\r\n        inflight.put(cacheKey, myFuture);\r\n        try {\r\n            return myFuture.get(30, TimeUnit.MINUTES);\r\n        } catch (Exception e) {\r\n            logger.error(\"Diff count failed for key={}: {}\", cacheKey, e.getMessage(), e);\r\n            Map<String, Object> err = new LinkedHashMap<>();\r\n            err.put(\"error\", e.getMessage());\r\n            return err;\r\n        } finally {\r\n            inflight.remove(cacheKey, myFuture);\r\n        }\r\n    }"
  - evidence_id: EV-F-014-03
    inventory_evidence_ref: EV-E-151
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
    symbol: ItemOverviewController.getHealthClaimsDiffCount
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ac7b2e4e797882593cb38b079301b0be44b2a39b32db5d58b581042313093a1f
    original_line_range:
      start_line: 427
      end_line: 442
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @GetMapping(\"/health-claims-diff-count\")\r\n    public ResponseEntity<?> getHealthClaimsDiffCount(\r\n            @RequestParam(required = false) String upc,\r\n            @RequestParam(required = false) String groupCode,\r\n            @RequestParam(defaultValue = \"false\") boolean hasLiData,\r\n            @RequestParam(required = false) String source) {\r\n        try {\r\n            Map<String, Object> result = healthClaimsComparisonService\r\n                    .countDifferences(upc, groupCode, hasLiData, source);\r\n            return ResponseEntity.ok(result);\r\n        } catch (Exception e) {\r\n            log.error(\"Failed to count health claims diffs: {}\", e.getMessage(), e);\r\n            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)\r\n                    .body(Map.of(\"error\", \"Failed: \" + e.getMessage()));\r\n        }\r\n    }"
```

### F-015: The attribute mapping is loaded once at startup and stays empty for the life of the pod after a MongoDB failure

AttributeMappingService reads gr_attributeMapping in its constructor during bean creation and catches any Throwable, logging it and continuing with zero mappings. There is no retry, reload or readiness effect, so a pod that starts while MongoDB is unavailable keeps empty mappings until it is restarted, and the GR-to-ODS mapping endpoints return empty results as if no mapping existed.

Risk: A MongoDB election or partition during a pod start (CFS-A-007, CFS-A-002) leaves that pod permanently without mappings while it reports ready, and the approved connectivity target requires recovery without a process restart (TAE-A-005). Only a manual restart repairs it, and pods that started at different times serve different mapping sets.

```yaml
finding:
  finding_id: F-015
  title: The attribute mapping is loaded once at startup and stays empty for the life of the pod after a MongoDB failure
  finding_status: verified
  severity: high
  severity_basis: primary control APP-AA-014 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-014
  related_control_ids: []
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: APP-AA-014
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: AttributeMappingService reads gr_attributeMapping in its constructor during bean creation and catches any Throwable, logging it and continuing with zero mappings. There is no retry, reload or readiness effect, so a pod that starts while MongoDB is unavailable keeps empty mappings until it is restarted, and the GR-to-ODS mapping endpoints return empty results as if no mapping existed.
  risk_statement: A MongoDB election or partition during a pod start (CFS-A-007, CFS-A-002) leaves that pod permanently without mappings while it reports ready, and the approved connectivity target requires recovery without a process restart (TAE-A-005). Only a manual restart repairs it, and pods that started at different times serve different mapping sets.
  implementation_boundary: 'Repository-owned loading of reference data: retry or lazy reload after failure, and a readiness or status signal while mappings are unavailable. Step 2 does not choose the refresh policy.'
  evidence_boundary: None beyond the shared MongoDB evidence gaps.
  related_step1_items: []
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - recoverability
    - recovery
    failure_scenario: MongoDB is unavailable or electing a primary while a pod starts (CFS-A-007, CFS-A-002).
    target_architecture_element: TAE-A-005 MongoDB connectivity target (recover_without_process_restart)
    causal_mechanism: A one-shot constructor load whose failure is swallowed and never retried.
    material_impact: The pod serves empty mappings until a manual restart.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows the one-shot load; the approved target explicitly requires recovery without restart; the recovery impact is specific.
    credible_failure_scenario_refs:
    - CFS-A-007
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-015-01
    inventory_evidence_ref: EV-C-086
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java
    symbol: loadMappingsFromMongo
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 5f893d36028b072904af2a4205cfbeedd8fe388b66e778c70fcd072afb25f2cb
    original_line_range:
      start_line: 67
      end_line: 99
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private void loadMappingsFromMongo() {\r\n        try {\r\n            List<org.bson.Document> docs = goldenRecordMongoTemplate.findAll(org.bson.Document.class, MAPPING_COLLECTION);\r\n            if (docs == null || docs.isEmpty()) {\r\n                log.warn(\"Mongo mapping collection {} returned no documents — service will have no mappings\", MAPPING_COLLECTION);\r\n                return;\r\n            }\r\n\r\n            int loadedCount = 0;\r\n            for (org.bson.Document doc : docs) {\r\n                String grPath = cleanValue(getStringField(doc, \"GRPath\"));\r\n                if (grPath == null) {\r\n                    continue;\r\n                }\r\n\r\n                String sourceCollection = cleanValue(getStringField(doc, \"SourceCollection\"));\r\n                String sourceAttributePath = cleanValue(getStringField(doc, \"SourceAttributePath\"));\r\n                String sourceAttributeName = cleanValue(getStringField(doc, \"SourceAttributeName\"));\r\n\r\n                String odsFullPath = buildOdsPath(sourceCollection, sourceAttributePath, sourceAttributeName);\r\n                if (odsFullPath == null) {\r\n                    continue;\r\n                }\r\n\r\n                registerMapping(grPath, sourceCollection, odsFullPath, sourceAttributePath, sourceAttributeName);\r\n                loadedCount++;\r\n            }\r\n\r\n            log.info(\"Loaded {} mappings from Mongo collection {}\", loadedCount, MAPPING_COLLECTION);\r\n        } catch (Throwable ex) {\r\n            log.error(\"Failed to load mappings from Mongo collection {} — service will have no mappings\", MAPPING_COLLECTION, ex);\r\n        }\r\n    }"
  - evidence_id: EV-F-015-02
    inventory_evidence_ref: EV-C-085
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java
    symbol: loadMappingsFromMongo
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e754b8aa50b89df1d47ba612aa100d92aa74b83ab865bd98041aa588f3d68870
    original_line_range:
      start_line: 62
      end_line: 65
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public AttributeMappingService(@Qualifier(\"meitemGoldenrecordMongoTemplate\") MongoTemplate goldenRecordMongoTemplate) {\r\n        this.goldenRecordMongoTemplate = goldenRecordMongoTemplate;\r\n        loadMappingsFromMongo();\r\n    }"
```

### F-016: Response caches have no TTL or eviction, cache 404 responses, and keep serving data this application has changed

@EnableCaching is used with no CacheManager bean, cache provider or spring.cache key, so the four controller caches (grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths) fall back to the in-memory cache manager with no TTL. They cache whole ResponseEntity values, including 404 responses, and no @CacheEvict or @CachePut exists, so after this application updates a golden record by UPC the cached GET responses still show the old value. The loaders are not synchronized. Service caches use hard-coded 5 and 10 minute constants.

Risk: Every replica in each region serves the first response it cached for a UPC until restart, so after an edit, a delayed upstream write or a failover (CFS-A-010, CFS-A-001) users see different and stale data depending on the pod, and a UPC that returned 404 once stays not found on that pod. A pod restart is the only invalidation.

```yaml
finding:
  finding_id: F-016
  title: Response caches have no TTL or eviction, cache 404 responses, and keep serving data this application has changed
  finding_status: verified
  amendment_ids:
  - AMEND-2026-12-11-002
  finding_disposition: rejected
  severity: high
  severity_basis: primary control APP-CACHE-003 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-CACHE-003
  related_control_ids:
  - APP-CACHE-001
  - APP-CACHE-004
  - APP-CACHE-006
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: APP-CACHE-003
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-CACHE-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-CACHE-004
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-CACHE-006
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: '@EnableCaching is used with no CacheManager bean, cache provider or spring.cache key, so the four controller caches (grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths) fall back to the in-memory cache manager with no TTL. They cache whole ResponseEntity values, including 404 responses, and no @CacheEvict or @CachePut exists, so after this application updates a golden record by UPC the cached GET responses still show the old value. The loaders are not synchronized. Service caches use hard-coded 5 and 10 minute constants.'
  risk_statement: Every replica in each region serves the first response it cached for a UPC until restart, so after an edit, a delayed upstream write or a failover (CFS-A-010, CFS-A-001) users see different and stale data depending on the pod, and a UPC that returned 404 once stays not found on that pod. A pod restart is the only invalidation.
  implementation_boundary: 'Repository-owned cache configuration: TTLs and size limits through a configured provider, eviction on this application writes, no caching of error or not-found responses, and synchronized loading where loaders are expensive. Step 2 does not choose TTL values.'
  evidence_boundary: The effective cache provider is inferred, not verified, because the runtime classpath is unresolved (UNC-B-003, UNC-F-002).
  related_step1_items:
  - UNC-B-003
  - UNC-F-002
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - state_recovery
    failure_scenario: Instances and regions hold different cached state after edits, delayed writes or failover (CFS-A-010, CFS-A-001).
    target_architecture_element: TAE-A-001 application deployment target (multi_active); TAE-A-003 authoritative state
    causal_mechanism: Pod-local caches with no expiry or eviction, including cached not-found responses.
    material_impact: Stale and inconsistent responses across pods and regions until restart.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows the cache configuration; the per-instance divergence scenario is approved (CFS-A-010); the impact is specific to state consistency across instances.
    credible_failure_scenario_refs:
    - CFS-A-010
    - CFS-A-001
  repository_evidence:
  - evidence_id: EV-F-016-01
    inventory_evidence_ref: EV-C-049
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: getRecordByUpc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a49f61b72a5e5875a4d2f77b35d23f1eab89a564f9fd3dead343402f6eff9c5c
    original_line_range:
      start_line: 112
      end_line: 127
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @GetMapping(\"/upc/{upc}\")\r\n    @Operation(summary = \"Get record by UPC\", description = \"Retrieve a record by Universal Product Code\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Record found\"),\r\n        @ApiResponse(responseCode = \"404\", description = \"Record not found\")\r\n    })\r\n    @Cacheable(value = \"grByUpc\", key = \"#upc\")\r\n    public ResponseEntity<?> getRecordByUpc(@Parameter(description = \"Universal Product Code\") @PathVariable String upc) {\r\n        logger.info(\"GET /api/v1/golden-records/upc/{} - Fetching record by UPC\", upc);\r\n        Optional<GoldenItemRecord> record = service.findByUpc(upc);\r\n        if (record.isPresent()) {\r\n            return ResponseEntity.ok(record.get());\r\n        }\r\n        return ResponseEntity.status(HttpStatus.NOT_FOUND)\r\n                .body(java.util.Collections.singletonMap(\"error\", \"Record not found with UPC: \" + upc));\r\n    }"
  - evidence_id: EV-F-016-02
    inventory_evidence_ref: EV-C-050
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: combinedByUpc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: decf7380fc8b289e2d86efe816bbccfdd226e2fd33bb73d335be55a34f5efff1
    original_line_range:
      start_line: 192
      end_line: 193
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @GetMapping(\"/combined/upc/{upc}\")\r\n    @Cacheable(value = \"combinedByUpc\", key = \"#upc\")"
  - evidence_id: EV-F-016-03
    inventory_evidence_ref: EV-C-051
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: odsDataByUpc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f6dbe8aa749212d671925e0ff49fcd84996a5aaac782d553d5beb433ddf0eae9
    original_line_range:
      start_line: 273
      end_line: 281
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Cacheable(value = \"odsDataByUpc\", key = \"#upc\")\r\n    public ResponseEntity<?> getOdsDataByUpc(@Parameter(description = \"Universal Product Code\") @PathVariable String upc) {\r\n        logger.info(\"GET /api/v1/golden-records/ods/upc/{} - Fetching ODS data\", upc);\r\n\r\n        Optional<GoldenItemRecord> goldenRecord = service.findByUpc(upc);\r\n        String itemId = goldenRecord.map(GoldenItemRecord::getItemId).orElse(null);\r\n        Set<String> mappedCollections = mappingService.getMappedOdsCollections();\r\n\r\n        Map<String, Object> odsDataByCollection = odsService.findMappedOdsDataByUpcAndItemId(upc, itemId, mappedCollections);"
  - evidence_id: EV-F-016-04
    inventory_evidence_ref: EV-C-060
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: updateRecordAttributeByUpc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6f2a85bec8ad5acf6981b9f4e6e4211f825693e73df8f0dc68e53793e9fc7f36
    original_line_range:
      start_line: 865
      end_line: 894
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @PatchMapping(\"/upc/{upc}/attribute\")\r\n    @Operation(summary = \"Update attribute by UPC\", description = \"Update a single attribute in a record identified by UPC\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Attribute updated successfully\"),\r\n        @ApiResponse(responseCode = \"404\", description = \"Record not found\")\r\n    })\r\n    public ResponseEntity<?> updateRecordAttributeByUpc(@Parameter(description = \"Universal Product Code\") @PathVariable String upc, \r\n                                                        @io.swagger.v3.oas.annotations.parameters.RequestBody(description = \"Attribute to update\") @RequestBody UpdateAttributeRequest request,\r\n                                                        HttpSession session) {\r\n        logger.info(\"PATCH /api/v1/golden-records/upc/{}/attribute - Updating attribute '{}'\", upc, request.getAttributeName());\r\n        Object previousValue = service.findByUpc(upc)\r\n            .map(record -> service.getAttributeValue(record.getData(), request.getAttributeName()))\r\n            .orElse(null);\r\n\r\n        Optional<GoldenItemRecord> updatedRecord = service.updateRecordAttributeByUpc(\r\n                upc, request.getAttributeName(), request.getAttributeValue());\r\n        \r\n        if (updatedRecord.isPresent()) {\r\n            String updatedBy = resolveUsername(session);\r\n            String updatedRole = resolveRole(session);\r\n            service.recordAuditEntry(updatedRecord.get(), request.getAttributeName(), previousValue, request.getAttributeValue(), updatedBy, updatedRole, \"api/upc/attribute\");\r\n            return ResponseEntity.ok(updatedRecord.get());\r\n        }\r\n        if (service.findByUpc(upc).isPresent()) {\r\n            return ResponseEntity.status(HttpStatus.BAD_REQUEST)\r\n                    .body(java.util.Collections.singletonMap(\"error\", \"Attribute path not found: \" + request.getAttributeName()));\r\n        }\r\n        return ResponseEntity.status(HttpStatus.NOT_FOUND)\r\n                .body(java.util.Collections.singletonMap(\"error\", \"Record not found with UPC: \" + upc));\r\n    }"
  - evidence_id: EV-F-016-05
    inventory_evidence_ref: EV-F-020
    repository_path: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
    symbol: '@EnableCaching'
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 379372ce9b1030faa45db03721e32143d873b2a15fa4190ec90f3a66b155c8cc
    original_line_range:
      start_line: 22
      end_line: 34
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@EnableCaching\r\n@SpringBootApplication(exclude = {\r\n        MongoAutoConfiguration.class,\r\n        MongoDataAutoConfiguration.class,\r\n        MongoReactiveAutoConfiguration.class,\r\n        MongoReactiveDataAutoConfiguration.class,\r\n        DataSourceAutoConfiguration.class,\r\n        DataSourceTransactionManagerAutoConfiguration.class\r\n})\r\n@ComponentScan(basePackages = \"com.albertsons.meitem\")\r\n@EnableMongoRepositories(basePackages = \"com.albertsons.meitem.goldenrecord.repository\", mongoTemplateRef = \"meitemGoldenrecordMongoTemplate\")\r\n@EnableConfigurationProperties({MeitemGoldenRecordPropertiesConfig.class, MeitemDevPropertiesConfig.class, SimsDb2PropertiesConfig.class})\r\npublic class MeitemGoldenRecStatsApplication {"
  - evidence_id: EV-F-016-06
    inventory_evidence_ref: EV-F-026
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: healthClaimsCountCache
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 5a405c3f30f9cb9b2ea681768d1cd8febf05c61f3d9e13aedf8a955a861f1e67
    original_line_range:
      start_line: 580
      end_line: 586
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    // Cache: filterKey -> (cachedAtMillis, count). Lets multiple requests share one slow count.\r\n    private final java.util.concurrent.ConcurrentHashMap<String, long[]> healthClaimsCountCache =\r\n            new java.util.concurrent.ConcurrentHashMap<>();\r\n    // Track which keys have an in-flight count so we don't fire duplicates.\r\n    private final java.util.concurrent.ConcurrentHashMap<String, java.util.concurrent.CompletableFuture<Long>>\r\n            healthClaimsCountInflight = new java.util.concurrent.ConcurrentHashMap<>();\r\n    private static final long HEALTH_CLAIMS_COUNT_TTL_MS = 5 * 60_000L;"
```

### F-017: Unbounded MongoDB result sets and in-memory collections can exhaust the heap

GET /api/v1/golden-records returns repository.findAll() for the whole gr_goldenitemrecord collection, and the unique-attributes endpoint runs a find without limit on a caller-supplied collection; both are reachable without authentication. The seven-day item deque keeps one map per matching record with no count cap, health-claims scan results keep full diff, no-rank and not-in-GR item lists per filter key for 10 minutes, and the Spring caches, count and estimate caches and the collection-name cache have no size bound.

Risk: A single request for the full golden record collection, a burst of distinct scan filters or a high-volume day on the topic (CFS-A-010) can exhaust the JVM heap. An out-of-memory condition stops or restarts the pod and drops all its in-flight work and in-memory statistics, and the same request repeated on other pods can take down capacity across the region.

```yaml
finding:
  finding_id: F-017
  title: Unbounded MongoDB result sets and in-memory collections can exhaust the heap
  finding_status: verified
  severity: high
  severity_basis: primary control MONGO-017 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: MONGO-017
  related_control_ids:
  - JVM-004
  - APP-CACHE-002
  standards:
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  - standard: jvm-runtime
    standard_id: JVM-RUNTIME-RESILIENCY
    version: 1.1.0
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: MONGO-017
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: JVM-004
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: repository_pattern_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-CACHE-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
    jvm-runtime: runtime standard (no shared-service scope block)
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: GET /api/v1/golden-records returns repository.findAll() for the whole gr_goldenitemrecord collection, and the unique-attributes endpoint runs a find without limit on a caller-supplied collection; both are reachable without authentication. The seven-day item deque keeps one map per matching record with no count cap, health-claims scan results keep full diff, no-rank and not-in-GR item lists per filter key for 10 minutes, and the Spring caches, count and estimate caches and the collection-name cache have no size bound.
  risk_statement: A single request for the full golden record collection, a burst of distinct scan filters or a high-volume day on the topic (CFS-A-010) can exhaust the JVM heap. An out-of-memory condition stops or restarts the pod and drops all its in-flight work and in-memory statistics, and the same request repeated on other pods can take down capacity across the region.
  implementation_boundary: 'Repository-owned bounds: pagination or limits on large reads, size caps on in-memory collections and caches, and bounded retention of scan results. Step 2 does not choose limits; heap size is external (EG-A-007).'
  evidence_boundary: Heap size and container memory limits are in the disabled container build or external (EG-A-007, EG-B-003). Collection sizes are runtime facts.
  related_step1_items:
  - EG-A-007
  - EG-B-003
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - overload_protection
    - availability
    failure_scenario: Large reads or growing per-instance in-memory state exhaust the heap of a pod (CFS-A-010).
    target_architecture_element: TAE-A-009 JVM runtime target on AKS (bounded_heap_strategy required)
    causal_mechanism: Whole-collection reads and unbounded in-memory collections retained on the heap.
    material_impact: Pod out-of-memory failures that drop in-flight work and can spread across replicas.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows unbounded reads and retention; the approved runtime target requires a bounded heap strategy; the availability impact is direct.
    credible_failure_scenario_refs:
    - CFS-A-010
  repository_evidence:
  - evidence_id: EV-F-017-01
    inventory_evidence_ref: EV-E-110
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: getAllRecords
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: befa674964771fe34b6927f648e99dca8eedcd94f6150f89d6260102dde10b7c
    original_line_range:
      start_line: 77
      end_line: 87
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @GetMapping\r\n    @Operation(summary = \"Get all records\", description = \"Retrieve all golden item records from the database\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Successfully retrieved all records\",\r\n                content = @Content(mediaType = \"application/json\", schema = @Schema(implementation = GoldenItemRecord.class)))\r\n    })\r\n    public ResponseEntity<List<GoldenItemRecord>> getAllRecords() {\r\n        logger.info(\"GET /api/v1/golden-records - Fetching all records\");\r\n        List<GoldenItemRecord> records = service.getAllRecords();\r\n        return ResponseEntity.ok(records);\r\n    }"
  - evidence_id: EV-F-017-02
    inventory_evidence_ref: EV-C-054
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: goldenRecordMongoTemplate.find
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 2bace4460625aa1b566ae1746478cea798afab9af9909ca7b317ac465dd4e963
    original_line_range:
      start_line: 314
      end_line: 369
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @GetMapping(\"/mapping/unique-msp-goldenrecord-attributes\")\r\n    @Operation(summary = \"Get unique MSP GoldenRecord attributes by group/category\", description = \"Extract unique GoldenRecord attributes from mspGoldenRecord database, filtered by SMIC group code and optional GR category\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Unique MSP GoldenRecord attributes retrieved\")\r\n    })\r\n    public ResponseEntity<?> getUniqueMspGoldenRecordAttributesByGroupCategory(\r\n            @Parameter(description = \"Golden record collection name\")\r\n            @RequestParam(defaultValue = \"gr_goldenitemrecord\") String collection,\r\n            @Parameter(description = \"SMIC Group Code\")\r\n            @RequestParam(required = false) String smicGroupCode,\r\n            @Parameter(description = \"GoldenRecord category (top-level GR path segment, e.g., categorySpecific)\")\r\n            @RequestParam(required = false) String category) {\r\n\r\n        logger.info(\"GET /api/v1/golden-records/mapping/unique-msp-goldenrecord-attributes - collection: {}, smicGroupCode: {}, category: {}\",\r\n                collection, smicGroupCode, category);\r\n\r\n        if (collection == null || collection.trim().isEmpty()) {\r\n            return ResponseEntity.badRequest().body(Map.of(\"error\", \"Collection parameter is required\"));\r\n        }\r\n\r\n        String normalizedCategory = category == null ? \"\" : category.trim();\r\n        String normalizedGroupCode = smicGroupCode == null ? \"\" : smicGroupCode.trim();\r\n\r\n        // Build query to fetch documents with the SMIC group code\r\n        Query query = new Query();\r\n        if (!normalizedGroupCode.isEmpty()) {\r\n            List<Object> smicGroupCodeCandidates = new ArrayList<>();\r\n            smicGroupCodeCandidates.add(normalizedGroupCode);\r\n            try {\r\n                smicGroupCodeCandidates.add(Integer.parseInt(normalizedGroupCode));\r\n            } catch (NumberFormatException ignored) {\r\n                // Non-numeric value, keep string match only\r\n            }\r\n\r\n            Pattern smicGroupCodeRegex = Pattern.compile(\"^\\\\s*\" + Pattern.quote(normalizedGroupCode) + \"\\\\s*$\", Pattern.CASE_INSENSITIVE);\r\n            Criteria smicValueCriteria = new Criteria().orOperator(\r\n                Criteria.where(\"smicGroupCode\").in(smicGroupCodeCandidates),\r\n                Criteria.where(\"smicGroupCode\").regex(smicGroupCodeRegex)\r\n            );\r\n\r\n            query.addCriteria(new Criteria().orOperator(\r\n                Criteria.where(\"tradeItemClassification\").elemMatch(smicValueCriteria),\r\n                Criteria.where(\"rawDocument.tradeItemClassification\").elemMatch(smicValueCriteria),\r\n                new Criteria().orOperator(\r\n                    Criteria.where(\"tradeItemClassification.smicGroupCode\").in(smicGroupCodeCandidates),\r\n                    Criteria.where(\"tradeItemClassification.smicGroupCode\").regex(smicGroupCodeRegex)\r\n                ),\r\n                new Criteria().orOperator(\r\n                    Criteria.where(\"rawDocument.tradeItemClassification.smicGroupCode\").in(smicGroupCodeCandidates),\r\n                    Criteria.where(\"rawDocument.tradeItemClassification.smicGroupCode\").regex(smicGroupCodeRegex)\r\n                )\r\n            ));\r\n        }\r\n\r\n        // Fetch documents from the database\r\n        List<Document> documents = goldenRecordMongoTemplate.find(query, Document.class, collection);"
  - evidence_id: EV-F-017-03
    inventory_evidence_ref: EV-D-010
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: topicTimestamps
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e873529da807da5109235051dedb7089eb671054892b4a08926e32f71aaa1ae1
    original_line_range:
      start_line: 77
      end_line: 92
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    // Per-topic rolling deque of message timestamps (epoch ms) for matched records — 24h window\r\n    private final Map<String, ConcurrentLinkedDeque<Long>> topicTimestamps = new ConcurrentHashMap<>();\r\n    // True once the initial 24h catch-up for a topic is complete\r\n    private final Map<String, AtomicBoolean> topicCaughtUp = new ConcurrentHashMap<>();\r\n    // Epoch ms of the last poll activity per topic (24h consumer)\r\n    private final Map<String, AtomicLong> topicLastPollMs = new ConcurrentHashMap<>();\r\n\r\n    // Per-topic rolling deque of message timestamps (epoch ms) for matched records — 7-day window\r\n    private final Map<String, ConcurrentLinkedDeque<Long>> topicTimestamps7d = new ConcurrentHashMap<>();\r\n    // Per-topic rolling deque of matched item details for 7-day window\r\n    private final Map<String, ConcurrentLinkedDeque<Map<String, Object>>> topicItems7d = new ConcurrentHashMap<>();\r\n    // True once the initial 7-day catch-up for a topic is complete\r\n    private final Map<String, AtomicBoolean> topicCaughtUp7d = new ConcurrentHashMap<>();\r\n\r\n    // Flag to stop consumer threads on shutdown\r\n    private final AtomicBoolean running = new AtomicBoolean(true);"
  - evidence_id: EV-F-017-04
    inventory_evidence_ref: EV-F-025
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
    symbol: cache.put
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c1d76965e75a8011cb6a79a4684a41782bd3622a7d840d9124e09a0d521c0626
    original_line_range:
      start_line: 172
      end_line: 178
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        // Cache layout: [timestampMs, resultMap, diffItems, scanInProgress, noRankItems, notInGrItems].\r\n        cache.put(cacheKey, new Object[]{System.currentTimeMillis(),\r\n                Collections.unmodifiableMap(new LinkedHashMap<>(result)),\r\n                Collections.unmodifiableList(new ArrayList<>(diffItems)),\r\n                Boolean.FALSE,\r\n                Collections.unmodifiableList(new ArrayList<>(noRankItems)),\r\n                Collections.unmodifiableList(new ArrayList<>(notInGrItems))});"
  - evidence_id: EV-F-017-05
    inventory_evidence_ref: EV-F-036
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
    symbol: collectionNameCache
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7d522495a7682a53522340a2ac29c8668c97e992c989a513ee3a0eab7d532e38
    original_line_range:
      start_line: 31
      end_line: 32
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    // Caches the working collection name variant to avoid redundant retry queries\r\n    private final ConcurrentHashMap<String, String> collectionNameCache = new ConcurrentHashMap<>();"
```

### F-018: Telemetry has no region identity, MongoDB command metrics or propagated correlation

No correlation identifier is generated, put in MDC or propagated: the publish, Legacy EG and SMTP calls send no request or correlation header. No logging configuration exists, so logs use the default pattern without region, cluster or workload identity, and no management.metrics.tags key exists. Neither MongoClient registers a CommandListener, pool listener or metrics customizer, and no metrics registry export is declared.

Risk: During a regional failure or failover (CFS-A-001), operators cannot tell which region or pod served a failing request, cannot follow one operation across this service, the GoldenRecord service and SMTP, and cannot attribute MongoDB latency or errors to a region or operation, so failover and recovery cannot be verified from telemetry (CFS-A-012).

```yaml
finding:
  finding_id: F-018
  title: Telemetry has no region identity, MongoDB command metrics or propagated correlation
  finding_status: verified
  severity: high
  severity_basis: primary control APP-OBS-003 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-OBS-003
  related_control_ids:
  - APP-AA-015
  - AKS-ISTIO-013
  - MONGO-020
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  control_activation:
  - control_id: APP-OBS-003
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-AA-015
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-013
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  - control_id: MONGO-020
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: 'No correlation identifier is generated, put in MDC or propagated: the publish, Legacy EG and SMTP calls send no request or correlation header. No logging configuration exists, so logs use the default pattern without region, cluster or workload identity, and no management.metrics.tags key exists. Neither MongoClient registers a CommandListener, pool listener or metrics customizer, and no metrics registry export is declared.'
  risk_statement: During a regional failure or failover (CFS-A-001), operators cannot tell which region or pod served a failing request, cannot follow one operation across this service, the GoldenRecord service and SMTP, and cannot attribute MongoDB latency or errors to a region or operation, so failover and recovery cannot be verified from telemetry (CFS-A-012).
  implementation_boundary: 'Repository-owned telemetry: region and workload identity in logs and metrics, correlation propagated on outbound calls and in logs, and MongoDB command metrics. Step 2 does not choose tag names.'
  evidence_boundary: Agent-supplied resource attributes and export are external (EG-F-004, UNC-F-004); deployed log format is external (EG-B-004).
  related_step1_items:
  - EG-F-004
  - UNC-F-004
  - EG-B-004
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - failure_observability
    - regional_failover
    failure_scenario: A regional failure or failover requires identifying the affected region and verifying recovery (CFS-A-001, CFS-A-012).
    target_architecture_element: TAE-A-001 application deployment target; TAE-A-009 JVM runtime target on AKS (runtime_observability required)
    causal_mechanism: No region identity, correlation or database telemetry in application output.
    material_impact: Failover verification and incident recovery cannot rely on telemetry.
    non_resiliency_category: not_applicable
    classification_rationale: The qualification policy treats telemetry gaps as resiliency when they block failover verification; repository evidence shows that gap for the approved multi-region target.
    credible_failure_scenario_refs:
    - CFS-A-001
    - CFS-A-012
  repository_evidence:
  - evidence_id: EV-F-018-01
    inventory_evidence_ref: EV-E-011
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
    symbol: PublishGoldenRecordService.publish
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ad1377788cbf1c638275e83325870b5f2b98fde7e73b13832897c239e70ce822
    original_line_range:
      start_line: 42
      end_line: 61
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    public PublishGoldenRecordResponse publish(PublishGoldenRecordRequest request) {\r\n        URI uri = buildUri(request);\r\n        logger.info(\"Calling publishGoldenRecord: {}\", uri);\r\n\r\n        try {\r\n            PublishGoldenRecordResponse response = restClient.post()\r\n                    .uri(uri)\r\n                    .retrieve()\r\n                    .body(PublishGoldenRecordResponse.class);\r\n\r\n            logger.info(\"publishGoldenRecord response: message='{}', executionTime={}ms\",\r\n                    response != null ? response.getMessage() : null,\r\n                    response != null ? response.getExecutionTime() : null);\r\n\r\n            return response;\r\n        } catch (Exception e) {\r\n            logger.error(\"Failed to call publishGoldenRecord at {}: {}\", uri, e.getMessage(), e);\r\n            throw e;\r\n        }\r\n    }"
  - evidence_id: EV-F-018-02
    inventory_evidence_ref: EV-E-017
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java
    symbol: LegacyEgEnrichedAttributesService.loadFromLegacyEg
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6753f72b8f7dda7361e9333b52f73efcf7f6c10892c7e19daf8bcc0a8d478418
    original_line_range:
      start_line: 24
      end_line: 43
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,\r\n                                             LegacyEgOAuthTokenService tokenService) {\r\n        this.publishConfig = publishConfig;\r\n        this.tokenService = tokenService;\r\n        this.restClient = RestClient.builder().build();\r\n    }\r\n\r\n    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {\r\n        String endpoint = publishConfig.getLegacyEgEndpoint();\r\n        String bearerToken = tokenService.resolveBearerToken();\r\n        logger.info(\"Calling Legacy EG enriched attributes endpoint: {}\", endpoint);\r\n\r\n        return restClient.post()\r\n                .uri(endpoint)\r\n                .contentType(MediaType.APPLICATION_JSON)\r\n                .headers(headers -> headers.setBearerAuth(bearerToken))\r\n                .body(request)\r\n                .retrieve()\r\n                .toEntity(String.class);\r\n    }"
  - evidence_id: EV-F-018-03
    inventory_evidence_ref: EV-B-027
    repository_path: source/src/main/resources/application.yml
    symbol: meitem-golden-rec-stats
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: d45673099cfeb63240bc12aadbaf3403aca7e20beaa0a21f267c7546cec8fecc
    original_line_range:
      start_line: 8
      end_line: 9
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "  application:\r\n    name: meitem-golden-rec-stats"
  - evidence_id: EV-F-018-04
    inventory_evidence_ref: EV-C-003
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: meitemGoldenrecordFactory
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b7bf502bc466fcefe46e9ff5a30b389380df36945cf186fe2e0fedca92283f4e
    original_line_range:
      start_line: 72
      end_line: 91
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Primary\r\n    @Bean\r\n    public MongoDatabaseFactory meitemGoldenrecordFactory(final MeitemGoldenRecordPropertiesConfig mongo) throws Exception {\r\n        LOGGER.info(\"Creating Golden Record MongoDatabaseFactory...\");\r\n        \r\n        // Validate configuration\r\n        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {\r\n            throw new IllegalArgumentException(\"meitemgoldenrecord MongoDB host is not configured\");\r\n        }\r\n        \r\n        String connectionString = buildMongoConnectionString(\r\n                mongo.getUrlPrefix(),\r\n                mongo.getHost(),\r\n                mongo.getUsername(),\r\n                mongo.getPassword());\r\n\r\n        return new SimpleMongoClientDatabaseFactory(\r\n                MongoClients.create(new ConnectionString(connectionString)),\r\n                mongo.getDatabase());\r\n    }"
  - evidence_id: EV-F-018-05
    inventory_evidence_ref: EV-G-009
    repository_path: source/build.gradle
    symbol: dependencies
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 262ef85d77312bbd268ad1720eb64ff9b2f8f5b0625838e9cab8c6835b847662
    original_line_range:
      start_line: 44
      end_line: 84
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "dependencies {\r\n    implementation 'org.springframework.boot:spring-boot-starter-mail'\r\n    implementation 'org.springframework.boot:spring-boot-starter-jdbc'\r\n    implementation 'com.ibm.db2:jcc:11.5.9.0'\r\n    implementation 'org.apache.kafka:kafka-clients:3.7.0'\r\n    implementation 'org.apache.poi:poi-ooxml:5.4.1'\r\n    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-spring', version: '5.12.0'\r\n    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-provider-mongo', version: '5.12.0'\r\n    implementation 'org.apache.commons:commons-lang3:3.14.0'\r\n    implementation 'org.springframework.boot:spring-boot-starter-web'\r\n    implementation 'org.springframework.boot:spring-boot-starter-actuator'\r\n    implementation 'io.springfox:springfox-swagger2:2.9.2'\r\n    implementation 'io.springfox:springfox-swagger-ui:3.0.0'\r\n    implementation 'io.springfox:springfox-swagger-common:2.9.2'\r\n    implementation 'org.projectlombok:lombok:1.18.24'\r\n    annotationProcessor 'org.projectlombok:lombok:1.18.24'\r\n    implementation 'org.apache.commons:commons-lang3:3.12.0'\r\n    implementation 'org.mongodb:mongodb-driver-reactivestreams'\r\n    implementation 'commons-io:commons-io:2.18.0'\r\n    implementation 'org.springframework.security:spring-security-crypto:6.4.4'\r\n    implementation 'org.springframework.boot:spring-boot-starter-security'\r\n    implementation 'org.springframework.boot:spring-boot-starter-freemarker'\r\n    implementation 'io.jsonwebtoken:jjwt-api:0.12.5'\r\n    runtimeOnly 'io.jsonwebtoken:jjwt-impl:0.12.5'\r\n    runtimeOnly 'io.jsonwebtoken:jjwt-jackson:0.12.5'\r\n    implementation 'jakarta.persistence:jakarta.persistence-api'\r\n    implementation 'org.springframework.boot:spring-boot-starter-data-mongodb'\r\n    implementation 'org.springframework.session:spring-session-data-mongodb'\r\n    implementation 'org.springframework.boot:spring-boot-starter-validation'\r\n    implementation 'com.microsoft.graph:microsoft-graph:5.+'\r\n    implementation 'com.azure:azure-identity:1.+'\r\n    implementation 'org.springdoc:springdoc-openapi-starter-webmvc-ui:2.8.14'\r\n    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:4.21.0'\r\n    testImplementation 'org.springframework.boot:spring-boot-starter-test'\r\n    testImplementation 'org.junit.jupiter:junit-jupiter-api'\r\n    testImplementation 'org.junit.jupiter:junit-jupiter-engine'\r\n    testImplementation 'org.springframework.security:spring-security-test'\r\n    testImplementation 'org.mockito:mockito-inline:2.13.0'\r\n    testImplementation 'org.mockito:mockito-inline:3.12.4'\r\n    testImplementation 'junit:junit:4.12'\r\n}"
```

### F-019: The publish API base URL defaults to a development host in westus, and the SMTP host has a hard-coded default

goldenrecord.publish.base-url resolves from GOLDENRECORD_PUBLISH_BASE_URL with a repository default that names a physical development host in the westus AKS domain, and GoldenRecordPublishConfig builds the publish and enriched-attributes endpoints from it. spring.mail.host defaults to a corporate mail-router hostname. If a deployment omits either variable, the application silently uses the hard-coded host instead of failing at startup.

Risk: A regional deployment that misses the variable sends production publish and Legacy EG load requests to a development westus host. In westus2 this also creates a cross-region dependency, so the loss of westus (CFS-A-001) breaks the publish path in the surviving region, and the misconfiguration is invisible until requests fail.

```yaml
finding:
  finding_id: F-019
  title: The publish API base URL defaults to a development host in westus, and the SMTP host has a hard-coded default
  finding_status: verified
  amendment_ids:
  - AMEND-2026-12-11-002
  finding_disposition: rejected
  severity: critical
  severity_basis: primary control APP-AA-002 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-002
  related_control_ids: []
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: APP-AA-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: goldenrecord.publish.base-url resolves from GOLDENRECORD_PUBLISH_BASE_URL with a repository default that names a physical development host in the westus AKS domain, and GoldenRecordPublishConfig builds the publish and enriched-attributes endpoints from it. spring.mail.host defaults to a corporate mail-router hostname. If a deployment omits either variable, the application silently uses the hard-coded host instead of failing at startup.
  risk_statement: A regional deployment that misses the variable sends production publish and Legacy EG load requests to a development westus host. In westus2 this also creates a cross-region dependency, so the loss of westus (CFS-A-001) breaks the publish path in the surviving region, and the misconfiguration is invisible until requests fail.
  implementation_boundary: 'Repository-owned configuration: no physical host defaults for regional endpoints, with startup validation of required endpoint values. Step 2 does not choose per-region values.'
  evidence_boundary: Deployed values per region are external (EG-E-001). SMTP relay identity and regional availability are external (EG-A-011, EG-E-005).
  related_step1_items:
  - EG-E-001
  - EG-A-011
  - EG-E-005
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - regional_failover
    failure_scenario: One active region is lost while the other keeps serving (CFS-A-001).
    target_architecture_element: TAE-A-001 application deployment target (two regions, same artifact)
    causal_mechanism: A hard-coded westus development host is used whenever the endpoint variable is absent.
    material_impact: Silent cross-region and non-production coupling of the publish path.
    non_resiliency_category: not_applicable
    classification_rationale: Repository configuration shows the hard-coded host; the region-loss scenario is approved; the impact is specific to regional failover.
    credible_failure_scenario_refs:
    - CFS-A-001
  repository_evidence:
  - evidence_id: EV-F-019-01
    inventory_evidence_ref: EV-E-006
    repository_path: source/src/main/resources/application.yml
    symbol: goldenrecord.publish
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: cf617639fe5544fb1d0f0ed7648d1ee7d9062d56efc52c069c30cd8f32b0ff09
    original_line_range:
      start_line: 58
      end_line: 64
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "goldenrecord:\r\n  publish:\r\n    # Base URL of the remote GoldenRecord publish service.\r\n    # Override this per environment via GOLDENRECORD_PUBLISH_BASE_URL env var\r\n    # or by setting goldenrecord.publish.base-url in the profile-specific yml.\r\n    base-url: ${GOLDENRECORD_PUBLISH_BASE_URL:https://meitem.dev.westus.aks.az.albertsons.com}\r\n    context-path: ${GOLDENRECORD_PUBLISH_CONTEXT_PATH:/enterpriseomniitem/itemgoldenrecord}"
  - evidence_id: EV-F-019-02
    inventory_evidence_ref: EV-E-008
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/GoldenRecordPublishConfig.java
    symbol: GoldenRecordPublishConfig.getPublishEndpoint
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b32309579b0911ababe2e90821df54494e647b29dfda7c6fe7b160a5564d9914
    original_line_range:
      start_line: 7
      end_line: 27
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Data\r\n@Configuration\r\n@ConfigurationProperties(prefix = \"goldenrecord.publish\")\r\npublic class GoldenRecordPublishConfig {\r\n\r\n    /** Base URL of the remote golden-record service (varies by environment). */\r\n    private String baseUrl;\r\n\r\n    /** Context path of the remote golden-record service. */\r\n    private String contextPath;\r\n\r\n    /** Full endpoint path for v5/publishGoldenRecord. */\r\n    public String getPublishEndpoint() {\r\n        return baseUrl + contextPath + \"/v5/publishGoldenRecord\";\r\n    }\r\n\r\n    /** Full endpoint path for v1/enrichedAttributes/from-Legacy-EG. */\r\n    public String getLegacyEgEndpoint() {\r\n        return baseUrl + contextPath + \"/v1/enrichedAttributes/from-Legacy-EG\";\r\n    }\r\n}"
```

### F-020: No automated test exists, so timeout, health transition, shutdown, replay, Atlas election and regional behavior is unverified

The repository contains zero Java test classes; src/test holds only an application-test.yml that belongs to another application and is never loaded. Test dependencies (embedded MongoDB, spring-boot-starter-test, JUnit, Mockito) are declared but unused, JaCoCo excludes the whole goldenrecord package from coverage and Sonar excludes all Java.

Risk: None of the failure behaviors in F-001 to F-019 can be verified before or after a change: readiness transitions, termination, timeouts, consumer restart and replay, Atlas elections, independent regional clusters and multi-instance behavior (CFS-A-001 to CFS-A-012). Fixes cannot be proven and regressions in recovery behavior reach production undetected.

```yaml
finding:
  finding_id: F-020
  title: No automated test exists, so timeout, health transition, shutdown, replay, Atlas election and regional behavior is unverified
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-AA-018 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-018
  related_control_ids:
  - MONGO-021
  - KAFKA-008
  - KAFKA-AA-006
  - KAFKA-ATLAS-003
  - AKS-ISTIO-018
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  - standard: confluent-kafka
    standard_id: confluent-kafka
    version: 3.2.0
    grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  control_activation:
  - control_id: APP-AA-018
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: MONGO-021
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: KAFKA-008
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: KAFKA-AA-006
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: KAFKA-ATLAS-003
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-018
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  shared_service_scope:
    application: master standard (application scope)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
    confluent-kafka: in_scope (approved_application_architecture_context)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: The repository contains zero Java test classes; src/test holds only an application-test.yml that belongs to another application and is never loaded. Test dependencies (embedded MongoDB, spring-boot-starter-test, JUnit, Mockito) are declared but unused, JaCoCo excludes the whole goldenrecord package from coverage and Sonar excludes all Java.
  risk_statement: 'None of the failure behaviors in F-001 to F-019 can be verified before or after a change: readiness transitions, termination, timeouts, consumer restart and replay, Atlas elections, independent regional clusters and multi-instance behavior (CFS-A-001 to CFS-A-012). Fixes cannot be proven and regressions in recovery behavior reach production undetected.'
  implementation_boundary: 'Repository-owned tests: fault-oriented tests for the behaviors named in the other findings, using the declared test dependencies. Step 2 does not design tests.'
  evidence_boundary: None.
  related_step1_items: []
  dependency_context:
    dependency: confluent-kafka
    operating_scenario: independent_regional_active_active
    scenario_source: approved_application_architecture_context
    context_id: not_provided
    context_version: 1.0.0
    scenario_policy_id: KAFKA-OPERATING-SCENARIO
    scenario_policy_version: 3.4.0
    scenario_rule_id: KAFKA-SCENARIO-006
    scenario_validation_status: consistent
    architecture_confirmation_required: false
    processing_model: stateless_consumer
    regional_processing_model: multi_active
    external_side_effects: none
    kafka_backed_state: none
    conditional_assumptions: []
    related_state_dependencies:
    - mongodb (MDB-INT-001, MDB-INT-002; Atlas Global Cluster target; atlas_kafka_scenario consistent; the Kafka path only reads gr_goldenitemrecord)
    atlas_policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
    atlas_policy_version: 1.0.0
    atlas_resolution_status: consistent
    deployed_topology_verified: false
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - recovery
    - regional_failover
    failure_scenario: Any of the approved credible failures occurs after a code or dependency change (CFS-A-002, CFS-A-003, CFS-A-006).
    target_architecture_element: TAE-A-001 application deployment target; TAE-A-004 Atlas Global Cluster target contract; TAE-A-006 Kafka operating target
    causal_mechanism: No test exercises any failure path.
    material_impact: Recovery and failover behavior cannot be verified.
    non_resiliency_category: not_applicable
    classification_rationale: The policy gives a missing-test finding the classification of the failure behavior it leaves unverified; here that behavior is resiliency behavior under approved scenarios.
    credible_failure_scenario_refs:
    - CFS-A-002
    - CFS-A-003
    - CFS-A-006
  repository_evidence:
  - evidence_id: EV-F-020-01
    inventory_evidence_ref: EV-G-010
    repository_path: source/build.gradle
    symbol: spring-boot-starter-test
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 49df149648dd66514d5684ec1d78907b49cd7f3ee7e0160a2db7d6a80f854a65
    original_line_range:
      start_line: 76
      end_line: 83
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:4.21.0'\r\n    testImplementation 'org.springframework.boot:spring-boot-starter-test'\r\n    testImplementation 'org.junit.jupiter:junit-jupiter-api'\r\n    testImplementation 'org.junit.jupiter:junit-jupiter-engine'\r\n    testImplementation 'org.springframework.security:spring-security-test'\r\n    testImplementation 'org.mockito:mockito-inline:2.13.0'\r\n    testImplementation 'org.mockito:mockito-inline:3.12.4'\r\n    testImplementation 'junit:junit:4.12'"
  - evidence_id: EV-F-020-02
    inventory_evidence_ref: EV-E-044
    repository_path: source/build.gradle
    symbol: jacocoTestReport
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 60c865ce3ac6e35988f2cbea02c6f1b9d4bfbefd8380558e7cab0d172ec1f04e
    original_line_range:
      start_line: 86
      end_line: 102
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "jacocoTestReport {\r\n    dependsOn test\r\n    reports {\r\n        xml.required.set(true)\r\n        csv.required.set(false)\r\n        html.required.set(true)\r\n        html.outputLocation.set(layout.buildDirectory.dir(\"reports/jacoco/html\"))\r\n    }\r\n    afterEvaluate {\r\n        classDirectories.setFrom(classDirectories.files.collect {\r\n            fileTree(dir: it,\r\n                    exclude: ['com/albertsons/meitem/goldenrecord/**',\r\n                              'com/albertsons/meitem/goldenrecord/**'])\r\n        })\r\n    }\r\n    executionData.setFrom(files(layout.buildDirectory.file('jacoco/test.exec')))\r\n}"
  - evidence_id: EV-F-020-03
    inventory_evidence_ref: EV-E-045
    repository_path: source/build.gradle
    symbol: sonarqube
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6390570ea4e1e701b04844d06b4b9e574075711eda25fb67e61a194d88714f86
    original_line_range:
      start_line: 108
      end_line: 120
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "sonarqube {\r\n    properties {\r\n        // Exclude all Java files from SonarQube analysis\r\n        property \"sonar.exclusions\", \"**/*.java\"\r\n        property \"sonar.test.exclusions\", \"**/*.java\"\r\n\r\n        // Jacoco related properties\r\n        property \"sonar.jacoco.reportPaths\", \"${project.buildDir}/jacoco/test.exec\"\r\n        property \"sonar.coverage.jacoco.xmlReportPaths\", \"${buildDir}/reports/jacoco/test/jacocoTestReport.xml\"\r\n        property \"sonar.coverage.exclusions\", \"**com/albertsons/meitem/**,\" +\r\n                \"**/com/albertsons/meitem/goldenrecord/**\"\r\n    }\r\n}"
  - evidence_id: EV-F-020-04
    inventory_evidence_ref: EV-E-046
    repository_path: source/build.gradle
    symbol: test
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3e68995d87722bc74265f8d314f4b10bec08bc9f5378b5525543507169a6e35c
    original_line_range:
      start_line: 122
      end_line: 124
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "tasks.named('test') {\r\n    useJUnitPlatform()\r\n}"
```

### F-021: Concurrent updates have no optimistic concurrency: whole-document replaces, read-then-write upgrades and read-checked uniqueness

PUT /api/v1/golden-records/{id} reads the record and saves the request body as a full replacement, overwriting fields written meanwhile by other systems. The login path saves the whole user profile read earlier to upgrade a legacy password. Attribute updates choose the target _id from an earlier newest-record read. Signup checks username and email with two exists() reads before inserting. No @Version field, prior-value condition or duplicate-key handling exists.

Risk: Two concurrent writers, in one pod, across pods or across regions, can silently overwrite each other or create duplicate user accounts. Lost updates are not detected or reported.

```yaml
finding:
  finding_id: F-021
  title: 'Concurrent updates have no optimistic concurrency: whole-document replaces, read-then-write upgrades and read-checked uniqueness'
  finding_status: verified
  severity: critical
  severity_basis: primary control MONGO-010 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: MONGO-010
  related_control_ids:
  - APP-AA-012
  standards:
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: MONGO-010
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-AA-012
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: PUT /api/v1/golden-records/{id} reads the record and saves the request body as a full replacement, overwriting fields written meanwhile by other systems. The login path saves the whole user profile read earlier to upgrade a legacy password. Attribute updates choose the target _id from an earlier newest-record read. Signup checks username and email with two exists() reads before inserting. No @Version field, prior-value condition or duplicate-key handling exists.
  risk_statement: Two concurrent writers, in one pod, across pods or across regions, can silently overwrite each other or create duplicate user accounts. Lost updates are not detected or reported.
  implementation_boundary: 'Repository-owned write paths: version or prior-value conditions, defined conflict outcomes and unique constraints as the approved data contract allows. Step 2 does not choose the mechanism.'
  evidence_boundary: Deployed unique indexes are external (EG-C-003).
  related_step1_items:
  - EG-C-003
  finding_classification:
    type: non_resiliency
    qualification_status: not_qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: correctness
    classification_rationale: The defect is a lost-update and duplicate-insert race that exists in any concurrent deployment; it does not depend on an approved failure scenario, so the resiliency gate is not met.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-021-01
    inventory_evidence_ref: EV-C-057
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: updateRecord
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: be44524a359fb4bf9ca311b1806992bd7a37b274b3b2e26d2572b90164d3fe50
    original_line_range:
      start_line: 778
      end_line: 795
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @PutMapping(\"/{id}\")\r\n    @Operation(summary = \"Update complete record\", description = \"Replace the entire record (excluding ID)\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Record updated successfully\"),\r\n        @ApiResponse(responseCode = \"404\", description = \"Record not found\")\r\n    })\r\n    public ResponseEntity<?> updateRecord(@Parameter(description = \"MongoDB ObjectId\") @PathVariable String id, \r\n                                         @io.swagger.v3.oas.annotations.parameters.RequestBody(description = \"Updated record data\") @RequestBody GoldenItemRecord record) {\r\n        logger.info(\"PUT /api/v1/golden-records/{} - Updating record\", id);\r\n        Optional<GoldenItemRecord> existingRecord = service.findById(id);\r\n        if (existingRecord.isPresent()) {\r\n            record.setId(id);\r\n            GoldenItemRecord updatedRecord = service.saveRecord(record);\r\n            return ResponseEntity.ok(updatedRecord);\r\n        }\r\n        return ResponseEntity.status(HttpStatus.NOT_FOUND)\r\n                .body(java.util.Collections.singletonMap(\"error\", \"Record not found with ID: \" + id));\r\n    }"
  - evidence_id: EV-F-021-02
    inventory_evidence_ref: EV-C-066
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
    symbol: authenticate
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7f5d61df37c114ddda666779e8f928047ef63f1e6efa5c2528486949c9d44a2a
    original_line_range:
      start_line: 27
      end_line: 62
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Optional<UserProfile> authenticate(String username, String password) {\r\n        if (username == null || username.trim().isEmpty() || password == null || password.trim().isEmpty()) {\r\n            return Optional.empty();\r\n        }\r\n        \r\n        try {\r\n            // Query userprofiles collection for the user\r\n            Query query = new Query(Criteria.where(\"username\").is(username.trim()));\r\n            UserProfile user = mongoTemplate.findOne(query, UserProfile.class, \"userprofiles\");\r\n            \r\n            // Validate: user exists, password matches, and user is active\r\n            if (user != null && \r\n                user.getPassword() != null && passwordMatches(password, user.getPassword()) && \r\n                user.isActive()) {\r\n                // Upgrade legacy plain-text password to BCrypt hash after successful login\r\n                if (password.equals(user.getPassword())) {\r\n                    user.setPassword(passwordEncoder.encode(password));\r\n                    mongoTemplate.save(user, \"userprofiles\");\r\n                }\r\n                log.info(\"User authenticated: {}\", username);\r\n                return Optional.of(user);\r\n            }\r\n            \r\n            if (user == null) {\r\n                log.warn(\"User not found: {}\", username);\r\n            } else if (user.getPassword() == null || !passwordMatches(password, user.getPassword())) {\r\n                log.warn(\"Invalid password for user: {}\", username);\r\n            } else if (!user.isActive()) {\r\n                log.warn(\"User account inactive: {}\", username);\r\n            }\r\n        } catch (Exception e) {\r\n            log.error(\"Authentication error\", e);\r\n        }\r\n        \r\n        return Optional.empty();\r\n    }"
  - evidence_id: EV-F-021-03
    inventory_evidence_ref: EV-C-039
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
    symbol: updateRecordAttributeByUpc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 912089f338b7b0533c7663fd3112ba0ae8c4af6adfc7fe57dc739af006c9ed34
    original_line_range:
      start_line: 190
      end_line: 221
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Optional<GoldenItemRecord> updateRecordAttributeByUpc(String upc, String attributeName, Object attributeValue) {\r\n        logger.info(\"Updating/Adding attribute '{}' in record with UPC: {}\", attributeName, upc);\r\n\r\n        Optional<GoldenItemRecord> existingRecord = findByUpc(upc);\r\n        if (existingRecord.isEmpty()) {\r\n            logger.warn(\"Record not found with UPC: {}\", upc);\r\n            return Optional.empty();\r\n        }\r\n\r\n        boolean attributeExists = pathExists(existingRecord.get().getData(), attributeName);\r\n        if (attributeExists) {\r\n            logger.info(\"Attribute path '{}' exists, will update\", attributeName);\r\n        } else {\r\n            logger.info(\"Attribute path '{}' does not exist, will create new attribute\", attributeName);\r\n        }\r\n\r\n        // Convert array notation [0] to MongoDB dot notation\r\n        String mongoPath = convertToMongoPath(attributeName);\r\n        logger.info(\"Converting path '{}' to MongoDB format: '{}'\", attributeName, mongoPath);\r\n\r\n        // Target the exact latest record by its _id to avoid updating a stale duplicate\r\n        Query query = buildIdQuery(existingRecord.get().getId());\r\n        Update update = new Update().set(mongoPath, attributeValue);\r\n        UpdateResult result = mongoTemplate.updateFirst(query, update, GoldenItemRecord.class);\r\n\r\n        if (result.getMatchedCount() > 0) {\r\n            Optional<GoldenItemRecord> refreshed = findByUpc(upc);\r\n            return refreshed.isPresent() ? refreshed : existingRecord;\r\n        }\r\n        logger.warn(\"Failed to update/add attribute '{}' for UPC: {}\", attributeName, upc);\r\n        return Optional.empty();\r\n    }"
  - evidence_id: EV-F-021-04
    inventory_evidence_ref: EV-C-067
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
    symbol: registerUser
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 79fea773ed4f3eb599f46bc8041e094d2ce740bf7c4e946f8ead7e09d9a0991d
    original_line_range:
      start_line: 75
      end_line: 122
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public SignupResult registerUser(String username, String email, String password, String role) {\r\n        if (isBlank(username) || isBlank(email) || isBlank(password) || isBlank(role)) {\r\n            return SignupResult.error(\"Username, email, password and role are required\");\r\n        }\r\n\r\n        String normalizedUsername = username.trim();\r\n        String normalizedEmail = email.trim().toLowerCase();\r\n        String normalizedRole = role.trim().toLowerCase();\r\n\r\n        if (!\"admin\".equals(normalizedRole) && !\"user\".equals(normalizedRole) && !\"maintainer\".equals(normalizedRole)) {\r\n            return SignupResult.error(\"Role must be either 'admin', 'maintainer', or 'user'\");\r\n        }\r\n\r\n        if (!isValidEmail(normalizedEmail)) {\r\n            return SignupResult.error(\"Please enter a valid email address\");\r\n        }\r\n\r\n        try {\r\n            Query usernameQuery = new Query(Criteria.where(\"username\").is(normalizedUsername));\r\n            if (mongoTemplate.exists(usernameQuery, \"userprofiles\")) {\r\n                return SignupResult.error(\"Username already exists\");\r\n            }\r\n\r\n            Query emailQuery = new Query(Criteria.where(\"email\").is(normalizedEmail));\r\n            if (mongoTemplate.exists(emailQuery, \"userprofiles\")) {\r\n                return SignupResult.error(\"Email already exists\");\r\n            }\r\n\r\n            UserProfile userProfile = new UserProfile();\r\n            userProfile.setUsername(normalizedUsername);\r\n            userProfile.setEmail(normalizedEmail);\r\n            String trimmedPassword = password.trim();\r\n            String encodedPassword = isAlreadyBCryptHashed(trimmedPassword)\r\n                    ? trimmedPassword\r\n                    : passwordEncoder.encode(trimmedPassword);\r\n            userProfile.setPassword(encodedPassword);\r\n            userProfile.setRole(normalizedRole);\r\n            userProfile.setFullName(normalizedUsername);\r\n            userProfile.setActive(true);\r\n\r\n            mongoTemplate.save(userProfile, \"userprofiles\");\r\n            log.info(\"User registered: {} with role: {}\", normalizedUsername, normalizedRole);\r\n            return SignupResult.success();\r\n        } catch (Exception e) {\r\n            log.error(\"User registration error for username: {}\", normalizedUsername, e);\r\n            return SignupResult.error(\"Unable to create account. Please try again.\");\r\n        }\r\n    }"
```

### F-022: Credentials are committed in repository files, including MongoDB passwords in the packaged example configuration

application-local.yml.example, which sits in src/main/resources and is packaged with the application, contains literal usernames, passwords and hosts for both MongoDB databases. create_test_user.py hard-codes a MongoDB user, password and host. application-test.yml contains literal credential values for keys of another application. application.yml defaults the Spring Security user password to a literal. The values are redacted in this review.

Risk: Anyone with repository or artifact access obtains working database credentials, and the credentials cannot be rotated without also editing the repository. This exposes the golden record and MEITEM source databases.

```yaml
finding:
  finding_id: F-022
  title: Credentials are committed in repository files, including MongoDB passwords in the packaged example configuration
  finding_status: verified
  severity: critical
  severity_basis: primary control AKS-ISTIO-016 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: AKS-ISTIO-016
  related_control_ids:
  - MONGO-018
  standards:
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  control_activation:
  - control_id: AKS-ISTIO-016
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  - control_id: MONGO-018
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: application-local.yml.example, which sits in src/main/resources and is packaged with the application, contains literal usernames, passwords and hosts for both MongoDB databases. create_test_user.py hard-codes a MongoDB user, password and host. application-test.yml contains literal credential values for keys of another application. application.yml defaults the Spring Security user password to a literal. The values are redacted in this review.
  risk_statement: Anyone with repository or artifact access obtains working database credentials, and the credentials cannot be rotated without also editing the repository. This exposes the golden record and MEITEM source databases.
  implementation_boundary: 'Repository-owned files: remove committed credential values and defaults, and rotate the exposed credentials through the owning teams. Step 2 does not rotate credentials.'
  evidence_boundary: Whether the committed credentials are still valid is external.
  related_step1_items: []
  finding_classification:
    type: non_resiliency
    qualification_status: not_qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: security
    classification_rationale: Committed credentials are a security defect; they do not change availability or recovery under an approved failure scenario.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-022-01
    inventory_evidence_ref: EV-B-046
    repository_path: source/src/main/resources/application-local.yml.example
    symbol: 'meitemdev:'
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: redacted_excerpt
      value: e617a61d6858e54bc1e81a54bd7258f8d12de4a5c1cb6b5a1d07ece49f5771cf
    original_line_range:
      start_line: 16
      end_line: 31
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: true
    redaction_mode: yamlcred
    redaction_note: Values of password, username and host keys are replaced by [REDACTED] before hashing; key names, structure and the other lines are preserved.
    original_source_excerpt: "meitemgoldenrecord:\r\n  mongodb:\r\n    urlPrefix: mongodb+srv\r\n    database: meitem-goldenpublish-dev\r\n    host: [REDACTED]\n    username: [REDACTED]\n    password: [REDACTED]\nmongo-collection: \"gr_goldenitemrecord\"\r\n\r\nmeitemdev:\r\n  mongodb:\r\n    urlPrefix: mongodb+srv\r\n    database: meitem-dev\r\n    host: [REDACTED]\n    username: [REDACTED]\n    password: [REDACTED]"
  - evidence_id: EV-F-022-02
    inventory_evidence_ref: EV-E-051
    repository_path: source/create_test_user.py
    symbol: MONGODB_PASSWORD
    source_language: python
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: redacted_excerpt
      value: ec4784e173906e622fc79262b0fc071eea42358dc63596c3a6379f4b134e2817
    original_line_range:
      start_line: 10
      end_line: 16
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: true
    redaction_mode: pycred
    redaction_note: The values of the MONGODB_USERNAME, MONGODB_PASSWORD and MONGODB_HOST constants are replaced by "[REDACTED]" before hashing; names and the other lines are preserved.
    original_source_excerpt: "MONGODB_USERNAME = \"[REDACTED]\"\nMONGODB_PASSWORD = \"[REDACTED]\"\nMONGODB_HOST = \"[REDACTED]\"\nDATABASE = \"meitem-goldenpublish-dev\"\r\nCOLLECTION = \"userprofiles\"\r\n\r\nMONGODB_URI = f\"mongodb+srv://{MONGODB_USERNAME}:{MONGODB_PASSWORD}@{MONGODB_HOST}/?retryWrites=true&w=majority&appName=meitemgolden\""
  - evidence_id: EV-F-022-03
    inventory_evidence_ref: EV-B-029
    repository_path: source/src/main/resources/application.yml
    symbol: SPRING_SECURITY_USER_PASSWORD
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: redacted_excerpt
      value: fb30dfc607a9abb241726c446eda9d604bbe6239130d36f348a5301f6ab8bf43
    original_line_range:
      start_line: 15
      end_line: 18
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: true
    redaction_mode: springpw
    redaction_note: The default value of the SPRING_SECURITY_USER_PASSWORD placeholder is replaced by [REDACTED] before hashing; the key, variable name and the other lines are preserved.
    original_source_excerpt: "  security:\r\n    user:\r\n      name: ${SPRING_SECURITY_USER_NAME:admin}\r\n      password: ${SPRING_SECURITY_USER_PASSWORD:[REDACTED]}"
  - evidence_id: EV-F-022-04
    inventory_evidence_ref: EV-B-050
    repository_path: source/src/test/resources/application-test.yml
    symbol: urlPrefix
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: redacted_excerpt
      value: df18efed5331557003c7a7f7a5ff01feae9e66dcb28efc1428cf2540f057b202
    original_line_range:
      start_line: 5
      end_line: 11
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: true
    redaction_mode: yamlcred
    redaction_note: Values of password, username and host keys are replaced by [REDACTED] before hashing; key names, structure and the other lines are preserved.
    original_source_excerpt: "  urlPrefix: \"mongodb+srv://\"\r\n  name: \"mevend-qa-westus-mongodb-01-pl\"\r\n  host: [REDACTED]\n  username: [REDACTED]\n  password: [REDACTED]\n\r\nmongo-collection: \"memsp-toggles\""
```

### F-023: State-changing and administrative APIs require no authentication

The security filter chain permits /api/**, /auth/**, /management/** and /test without authentication and disables CSRF. Golden record create, replace, attribute edit and delete, the publish proxy, Legacy EG loads and both email-send endpoints are therefore reachable without a session. Only signup, the UI attribute update and the ODS update check a session role inside the handler.

Risk: Any caller that can reach the service can change or delete golden records, trigger remote publishes and loads, and send email reports.

```yaml
finding:
  finding_id: F-023
  title: State-changing and administrative APIs require no authentication
  finding_status: verified
  severity: high
  severity_basis: primary control APP-API-001 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-API-001
  related_control_ids: []
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: APP-API-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: The security filter chain permits /api/**, /auth/**, /management/** and /test without authentication and disables CSRF. Golden record create, replace, attribute edit and delete, the publish proxy, Legacy EG loads and both email-send endpoints are therefore reachable without a session. Only signup, the UI attribute update and the ODS update check a session role inside the handler.
  risk_statement: Any caller that can reach the service can change or delete golden records, trigger remote publishes and loads, and send email reports.
  implementation_boundary: 'Repository-owned security configuration: authentication and authorization on state-changing and administrative endpoints. Step 2 does not choose the authentication model; the ingress path is external (EG-E-003).'
  evidence_boundary: Ingress and gateway controls in front of the service are external (EG-E-003, EG-G-004).
  related_step1_items:
  - EG-E-003
  - EG-G-004
  finding_classification:
    type: non_resiliency
    qualification_status: not_qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: security
    classification_rationale: Missing authorization is a security defect without an approved resiliency failure scenario.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-023-01
    inventory_evidence_ref: EV-E-022
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java
    symbol: SecurityConfig.securityFilterChain
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 136444cdd24d4f1ee05ac4fe6a6a0bb0a564f2e970a0838f8983541f17e32123
    original_line_range:
      start_line: 15
      end_line: 41
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @Bean\r\n    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {\r\n        http\r\n            // Add custom filter to detect session-based authentication\r\n            .addFilterBefore(new SessionAuthenticationFilter(), UsernamePasswordAuthenticationFilter.class)\r\n            .authorizeHttpRequests(authz -> authz\r\n                // Protect UI pages - all msp-item-view endpoints must be authenticated\r\n                .requestMatchers(\"/item-view\", \"/item-view/**\").authenticated()\r\n                // Allow auth endpoints (login/logout) without authentication\r\n                .requestMatchers(\"/auth/**\").permitAll()\r\n                // Allow REST API endpoints without Spring Security authentication\r\n                .requestMatchers(\"/api/**\").permitAll()\r\n                .requestMatchers(\"/management/**\").permitAll()\r\n                .requestMatchers(\"/test\").permitAll()\r\n                // All other requests permitted\r\n                .anyRequest().permitAll()\r\n            )\r\n            .exceptionHandling(exception -> exception\r\n                // Redirect to login page for unauthenticated access to protected resources\r\n                .authenticationEntryPoint((request, response, authException) -> {\r\n                    response.sendRedirect(\"/msp-golden-record/auth/login\");\r\n                })\r\n            )\r\n            .csrf(csrf -> csrf.disable());\r\n\r\n        return http.build();\r\n    }"
  - evidence_id: EV-F-023-02
    inventory_evidence_ref: EV-E-127
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
    symbol: GoldenItemRecordController.deleteRecord
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: bd1f663bd2e53c882554afb479b74bcb768cfdf39696ac43d1aeaacdbfd6fdc1
    original_line_range:
      start_line: 933
      end_line: 947
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @DeleteMapping(\"/{id}\")\r\n    @Operation(summary = \"Delete record\", description = \"Delete a record by its MongoDB ID\")\r\n    @ApiResponses(value = {\r\n        @ApiResponse(responseCode = \"200\", description = \"Record deleted successfully\"),\r\n        @ApiResponse(responseCode = \"404\", description = \"Record not found\")\r\n    })\r\n    public ResponseEntity<?> deleteRecord(@Parameter(description = \"MongoDB ObjectId\") @PathVariable String id) {\r\n        logger.info(\"DELETE /api/v1/golden-records/{} - Deleting record\", id);\r\n        boolean deleted = service.deleteRecord(id);\r\n        if (deleted) {\r\n            return ResponseEntity.ok(java.util.Collections.singletonMap(\"message\", \"Record deleted successfully\"));\r\n        }\r\n        return ResponseEntity.status(HttpStatus.NOT_FOUND)\r\n                .body(java.util.Collections.singletonMap(\"error\", \"Record not found with ID: \" + id));\r\n    }"
  - evidence_id: EV-F-023-03
    inventory_evidence_ref: EV-E-171
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/PublishGoldenRecordController.java
    symbol: PublishGoldenRecordController.publish
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0f84620d87d4b1570c6980478844dafbc892a77cc9ac2f35b0cf7a2887615659
    original_line_range:
      start_line: 45
      end_line: 75
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @PostMapping\r\n    @Operation(\r\n        summary     = \"Publish GoldenRecord items\",\r\n        description = \"Proxies to POST /v5/publishGoldenRecord on the configured downstream service. \"\r\n                    + \"groupCodes and kafkaTopicName are required; startDate, endDate, category, upcs are optional.\"\r\n    )\r\n    @ApiResponses({\r\n        @ApiResponse(responseCode = \"200\", description = \"Publish triggered successfully\"),\r\n        @ApiResponse(responseCode = \"400\", description = \"Missing required parameters\"),\r\n        @ApiResponse(responseCode = \"500\", description = \"Downstream call failed\")\r\n    })\r\n    public ResponseEntity<?> publish(@RequestBody PublishGoldenRecordRequest request) {\r\n        // Basic validation\r\n        if (request.getKafkaTopicName() == null || request.getKafkaTopicName().isEmpty()) {\r\n            return ResponseEntity.badRequest()\r\n                    .body(Map.of(\"error\", \"kafkaTopicName is required\"));\r\n        }\r\n\r\n        logger.info(\"Publishing GoldenRecord – groupCodes={}, topics={}, startDate={}, endDate={}\",\r\n                request.getGroupCodes(), request.getKafkaTopicName(),\r\n                request.getStartDate(), request.getEndDate());\r\n\r\n        try {\r\n            PublishGoldenRecordResponse response = publishService.publish(request);\r\n            return ResponseEntity.ok(response);\r\n        } catch (Exception e) {\r\n            logger.error(\"Publish failed: {}\", e.getMessage(), e);\r\n            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)\r\n                    .body(Map.of(\"error\", \"Publish failed: \" + e.getMessage()));\r\n        }\r\n    }"
  - evidence_id: EV-F-023-04
    inventory_evidence_ref: EV-E-108
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
    symbol: EmailReportController.sendNewItemSummaryReport
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 8090ebbac387a483e6b9eb674b03eed38c0c5ae72bce3853ac3bf090b567611a
    original_line_range:
      start_line: 25
      end_line: 57
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @PostMapping(\"/new-item-summary/send\")\r\n    public ResponseEntity<?> sendNewItemSummaryReport(@RequestBody Map<String, Object> body) {\r\n        String startDate = (String) body.get(\"startDate\");\r\n        String endDate   = (String) body.get(\"endDate\");\r\n        String emailsRaw = (String) body.get(\"emails\");\r\n\r\n        if (startDate == null || endDate == null || emailsRaw == null || emailsRaw.isBlank()) {\r\n            return ResponseEntity.badRequest().body(Map.of(\"error\", \"startDate, endDate, and emails are required\"));\r\n        }\r\n\r\n        List<String> emails = Arrays.stream(emailsRaw.split(\",\"))\r\n                .map(String::trim)\r\n                .filter(e -> !e.isEmpty())\r\n                .collect(Collectors.toList());\r\n\r\n        if (emails.isEmpty()) {\r\n            return ResponseEntity.badRequest().body(Map.of(\"error\", \"No valid email addresses provided\"));\r\n        }\r\n\r\n        try {\r\n            emailReportService.sendNewItemSummaryReport(startDate, endDate, emails);\r\n            return ResponseEntity.ok(Map.of(\r\n                    \"message\", \"Report sent successfully to \" + emails.size() + \" recipient(s)\",\r\n                    \"recipients\", emails\r\n            ));\r\n        } catch (IllegalStateException e) {\r\n            return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).body(Map.of(\"error\", e.getMessage()));\r\n        } catch (Exception e) {\r\n            log.error(\"Failed to send email report: {}\", e.getMessage(), e);\r\n            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)\r\n                    .body(Map.of(\"error\", \"Failed to send report: \" + e.getMessage()));\r\n        }\r\n    }"
```

### F-024: The whole UserProfile, including the password field, is stored in the MongoDB session store

UserProfile is Serializable and carries the password field (a BCrypt hash, or legacy plain text before the login upgrade). handleLogin stores the whole object as the session attribute user, and Spring Session serializes session attributes into the user_sessions collection with its default converter.

Risk: Password hashes, and for legacy accounts possibly plain-text values, are copied into every session document, widening the exposure of credentials to anyone who can read session data.

```yaml
finding:
  finding_id: F-024
  title: The whole UserProfile, including the password field, is stored in the MongoDB session store
  finding_status: verified
  severity: high
  severity_basis: primary control APP-LOG-002 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-LOG-002
  related_control_ids: []
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: APP-LOG-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: UserProfile is Serializable and carries the password field (a BCrypt hash, or legacy plain text before the login upgrade). handleLogin stores the whole object as the session attribute user, and Spring Session serializes session attributes into the user_sessions collection with its default converter.
  risk_statement: Password hashes, and for legacy accounts possibly plain-text values, are copied into every session document, widening the exposure of credentials to anyone who can read session data.
  implementation_boundary: 'Repository-owned session content: store only the identity and role attributes needed by the filter, not the password field. Step 2 does not choose the session model.'
  evidence_boundary: The default session converter behavior is not verified from the spring-session jar (EG-C-007).
  related_step1_items:
  - EG-C-007
  finding_classification:
    type: non_resiliency
    qualification_status: not_qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: security
    classification_rationale: Sensitive data serialization is a security defect without an approved resiliency failure scenario.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-024-01
    inventory_evidence_ref: EV-C-027
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java
    symbol: Serializable
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b9840006a33f2853f4ef1b44e9ed1537ca00f4f4bd42f26a0da50e90ba0b1baa
    original_line_range:
      start_line: 8
      end_line: 20
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "@Document(collection = \"userprofiles\")\r\npublic class UserProfile implements Serializable {\r\n\r\n    private static final long serialVersionUID = 1L;\r\n\r\n    @Id\r\n    private String id;\r\n    private String username;\r\n    private String password;\r\n    private String email;\r\n    private String fullName;\r\n    private String role;\r\n    private boolean active;"
  - evidence_id: EV-F-024-02
    inventory_evidence_ref: EV-C-068
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
    symbol: handleLogin
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 675b57546ece331804263889825710d70d2c07dd8c28cb53351fbd015c29bcae
    original_line_range:
      start_line: 36
      end_line: 65
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @PostMapping(\"/login\")\r\n    public String handleLogin(@RequestParam String username, @RequestParam String password, \r\n                             Model model, HttpSession session) {\r\n        \r\n        // Validate input\r\n        if (username == null || username.trim().isEmpty() || password == null || password.trim().isEmpty()) {\r\n            model.addAttribute(\"error\", \"Username and password are required\");\r\n            return \"login\";\r\n        }\r\n        \r\n        // Authenticate against MongoDB userprofiles collection\r\n        Optional<UserProfile> user = userAuthenticationService.authenticate(username, password);\r\n\r\n        if (user.isPresent()) {\r\n            UserProfile userProfile = user.get();\r\n            // Store authenticated user in session\r\n            session.setAttribute(\"user\", userProfile);\r\n            session.setAttribute(\"username\", userProfile.getUsername());\r\n            session.setAttribute(\"fullName\", userProfile.getFullName());\r\n            session.setAttribute(\"role\", userProfile.getRole());\r\n            \r\n            System.out.println(\"✓ Login successful for: \" + username + \", redirecting to /item-view\");\r\n            return \"redirect:/item-view\";\r\n        } else {\r\n            // Invalid credentials - don't reveal which field was wrong (security best practice)\r\n            model.addAttribute(\"error\", \"Invalid username or password\");\r\n            System.out.println(\"✗ Login failed for: \" + username);\r\n            return \"login\";\r\n        }\r\n    }"
  - evidence_id: EV-F-024-03
    inventory_evidence_ref: EV-B-028
    repository_path: source/src/main/resources/application.yml
    symbol: user_sessions
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0436cda60131f65a49990d97241d9536ba55d835e36b305733c592e0510d71b9
    original_line_range:
      start_line: 10
      end_line: 14
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "  session:\r\n    store-type: mongodb\r\n    timeout: 30m\r\n    mongodb:\r\n      collection-name: user_sessions"
```

### F-025: Declared health, session and email-switch keys never bind or are never read, and bound configuration is not validated

management.endpoints.health.show-details, diskspace.enabled and status.http-mapping are not Spring Boot properties, so the declared values (details always, UNKNOWN 400, DOWN 500) never apply and the defaults (details never, DOWN and OUT_OF_SERVICE 503) do. Probes are enabled only through the deprecated alias management.health.probes.enabled. spring.session.store-type is not bound in Boot 3.4. report.email.enabled has no reader, so setting it to false does not stop email sending. prometheus is exposed without a Prometheus registry. The six @ConfigurationProperties classes have no @Validated constraints.

Risk: Operators reading the configuration believe health details, status mappings and an email kill switch are in effect when they are not, and invalid endpoint or credential values reach clients without a startup failure.

```yaml
finding:
  finding_id: F-025
  title: Declared health, session and email-switch keys never bind or are never read, and bound configuration is not validated
  finding_status: verified
  severity: high
  severity_basis: primary control APP-CONF-013 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-CONF-013
  related_control_ids:
  - APP-CONF-012
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: APP-CONF-013
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-CONF-012
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: management.endpoints.health.show-details, diskspace.enabled and status.http-mapping are not Spring Boot properties, so the declared values (details always, UNKNOWN 400, DOWN 500) never apply and the defaults (details never, DOWN and OUT_OF_SERVICE 503) do. Probes are enabled only through the deprecated alias management.health.probes.enabled. spring.session.store-type is not bound in Boot 3.4. report.email.enabled has no reader, so setting it to false does not stop email sending. prometheus is exposed without a Prometheus registry. The six @ConfigurationProperties classes have no @Validated constraints.
  risk_statement: Operators reading the configuration believe health details, status mappings and an email kill switch are in effect when they are not, and invalid endpoint or credential values reach clients without a startup failure.
  implementation_boundary: 'Repository-owned configuration: move keys to bound names or remove them, wire the email switch or remove it, use the non-deprecated probe key, and validate required properties. Step 2 does not choose values.'
  evidence_boundary: Binding facts were verified from cached Boot 3.4.12 and 3.5.4 metadata (S2-FWV-001). Placeholder binding behavior is unverified (UNC-B-007).
  related_step1_items:
  - UNC-B-007
  - UNC-G-001
  finding_classification:
    type: non_resiliency
    qualification_status: not_qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: correctness
    classification_rationale: Unbound and unvalidated configuration is a configuration-contract defect; its resiliency-relevant effects (readiness composition) are evaluated in F-001, so this finding does not meet the resiliency gate on its own.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-025-01
    inventory_evidence_ref: EV-G-016
    repository_path: source/src/main/resources/application.yml
    symbol: show-details
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 5c8bb7e388fdfd9525ad891d1b3482e5cc3b2f4a1acfcc15658848b6a51eb176
    original_line_range:
      start_line: 94
      end_line: 103
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    health:\r\n      show-details: always\r\n      diskspace:\r\n        enabled: false\r\n      status:\r\n        http-mapping:\r\n          UP: 200\r\n          UNKNOWN: 400\r\n          DOWN: 500\r\n          OUT_OF_SERVICE: 503"
  - evidence_id: EV-F-025-02
    inventory_evidence_ref: EV-G-018
    repository_path: source/src/main/resources/application.yml
    symbol: probes
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 386316fa96ed2546daf709690dbbd140b36eddca54058278f9bb9294ce5b97c9
    original_line_range:
      start_line: 107
      end_line: 111
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "  health:\r\n    diskspace:\r\n      enabled: false\r\n    probes:\r\n      enabled: true"
  - evidence_id: EV-F-025-03
    inventory_evidence_ref: EV-F-048
    repository_path: source/src/main/resources/application.yml
    symbol: enabled
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e881f164d0abb1616cacba63769397ae8ea1bd945fe48d8409fe3b3df157f21d
    original_line_range:
      start_line: 42
      end_line: 42
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    enabled: ${REPORT_EMAIL_ENABLED:true}"
  - evidence_id: EV-F-025-04
    inventory_evidence_ref: EV-G-012
    repository_path: source/src/main/resources/application.yml
    symbol: store-type
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0436cda60131f65a49990d97241d9536ba55d835e36b305733c592e0510d71b9
    original_line_range:
      start_line: 10
      end_line: 14
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "  session:\r\n    store-type: mongodb\r\n    timeout: 30m\r\n    mongodb:\r\n      collection-name: user_sessions"
  - evidence_id: EV-F-025-05
    inventory_evidence_ref: EV-G-015
    repository_path: source/src/main/resources/application.yml
    symbol: base-path
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: adb42c343e0e8096000257f441dc8451738ff5cd17b0a5f82dd4746af185f553
    original_line_range:
      start_line: 90
      end_line: 93
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    web:\r\n      exposure:\r\n        include: [ 'health', 'info', 'prometheus','metrics' ]\r\n      base-path: /management"
  - evidence_id: EV-F-025-06
    inventory_evidence_ref: EV-D-004
    repository_path: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaConnectionConfig.java
    symbol: KafkaConnectionConfig
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 84fef6c59a3cbf0e83f0f4c476d656f5d84457fae6c43c1eef56175d92e81fc8
    original_line_range:
      start_line: 18
      end_line: 26
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Configuration\r\n@ConfigurationProperties(prefix = \"kafka.connection\")\r\npublic class KafkaConnectionConfig {\r\n\r\n    private String bootstrapServers;\r\n    private String saslMechanism = \"SCRAM-SHA-512\";\r\n    private String securityProtocol = \"SASL_SSL\";\r\n    private String username;\r\n    private String password;"
```

### F-026: Dynamic and off-BOM dependency versions can change runtime behavior without any regression test

azure-identity 1.+ and microsoft-graph 5.+ are declared with dynamic versions although no code uses them, and they decide whether reactor-netty-http is on the classpath and therefore which RestClient request factory and timeouts apply. kafka-clients 3.7.0 and spring-security-crypto 6.4.4 are pinned off the Boot BOM, springfox 2.9.2 and 3.0.0 sit beside springdoc on Boot 3.4, and commons-lang3 is declared twice. No test exists to detect a behavior change.

Risk: An unrelated build can silently change client timeouts, Kafka client behavior or startup behavior.

```yaml
finding:
  finding_id: F-026
  title: Dynamic and off-BOM dependency versions can change runtime behavior without any regression test
  finding_status: verified
  severity: medium
  severity_basis: primary control APP-SUPPLY-001 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-SUPPLY-001
  related_control_ids: []
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  control_activation:
  - control_id: APP-SUPPLY-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
  assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
  observed_behavior: azure-identity 1.+ and microsoft-graph 5.+ are declared with dynamic versions although no code uses them, and they decide whether reactor-netty-http is on the classpath and therefore which RestClient request factory and timeouts apply. kafka-clients 3.7.0 and spring-security-crypto 6.4.4 are pinned off the Boot BOM, springfox 2.9.2 and 3.0.0 sit beside springdoc on Boot 3.4, and commons-lang3 is declared twice. No test exists to detect a behavior change.
  risk_statement: An unrelated build can silently change client timeouts, Kafka client behavior or startup behavior.
  implementation_boundary: 'Repository-owned build: pinned or removed unused dynamic dependencies, BOM-aligned versions and regression tests. Step 2 does not choose versions.'
  evidence_boundary: The resolved classpath is unknown without a Gradle resolution (EG-B-002, EG-E-004, UNC-B-005).
  related_step1_items:
  - EG-B-002
  - EG-E-004
  - UNC-B-005
  - UNC-B-004
  finding_classification:
    type: non_resiliency
    qualification_status: not_qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: compatibility
    classification_rationale: Version governance is a compatibility concern; the timeout effect it can cause is evaluated in F-004.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-026-01
    inventory_evidence_ref: EV-B-014
    repository_path: source/build.gradle
    symbol: springdoc-openapi-starter-webmvc-ui:2.8.14
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ad663f15966ee273aa6651113b1cb3280d19f5cc02928ab262d3176616f15388
    original_line_range:
      start_line: 73
      end_line: 75
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    implementation 'com.microsoft.graph:microsoft-graph:5.+'\r\n    implementation 'com.azure:azure-identity:1.+'\r\n    implementation 'org.springdoc:springdoc-openapi-starter-webmvc-ui:2.8.14'"
  - evidence_id: EV-F-026-02
    inventory_evidence_ref: EV-B-005
    repository_path: source/build.gradle
    symbol: com.ibm.db2:jcc:11.5.9.0
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 33262af0adb3682daf2549af33383e4f8c57b5d094b392e3923c12c9d667606d
    original_line_range:
      start_line: 45
      end_line: 49
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.springframework.boot:spring-boot-starter-mail'\r\n    implementation 'org.springframework.boot:spring-boot-starter-jdbc'\r\n    implementation 'com.ibm.db2:jcc:11.5.9.0'\r\n    implementation 'org.apache.kafka:kafka-clients:3.7.0'\r\n    implementation 'org.apache.poi:poi-ooxml:5.4.1'"
  - evidence_id: EV-F-026-03
    inventory_evidence_ref: EV-B-008
    repository_path: source/build.gradle
    symbol: springfox-swagger2
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0c014ee789e699016c2d679034e542f6e2fb7f11e047c5a3bfa6abadb8ca62d7
    original_line_range:
      start_line: 55
      end_line: 57
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'io.springfox:springfox-swagger2:2.9.2'\r\n    implementation 'io.springfox:springfox-swagger-ui:3.0.0'\r\n    implementation 'io.springfox:springfox-swagger-common:2.9.2'"
  - evidence_id: EV-F-026-04
    inventory_evidence_ref: EV-B-010
    repository_path: source/build.gradle
    symbol: commons-lang3:3.12.0
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6a12aa7d30205c23b2b3aa9c8c94d95185adc46d63fec3173314149b24771661
    original_line_range:
      start_line: 60
      end_line: 62
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.apache.commons:commons-lang3:3.12.0'\r\n    implementation 'org.mongodb:mongodb-driver-reactivestreams'\r\n    implementation 'commons-io:commons-io:2.18.0'"
  - evidence_id: EV-F-026-05
    inventory_evidence_ref: EV-B-011
    repository_path: source/build.gradle
    symbol: spring-security-crypto:6.4.4
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T22:55:09Z'
      limitations:
      - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
      - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
      - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
      - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 025514f22a17540d4c167424d05f87f3773d39daecbf4ad68ad88f70bca9bbc5
    original_line_range:
      start_line: 63
      end_line: 65
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.springframework.security:spring-security-crypto:6.4.4'\r\n    implementation 'org.springframework.boot:spring-boot-starter-security'\r\n    implementation 'org.springframework.boot:spring-boot-starter-freemarker'"
```

## 3. Scorecard

| Standard | Evaluated (C + NC) | Compliant | Non-compliant | Compliance rate of evaluated |
|----------|--------------------|-----------|---------------|------------------------------|
| master | 51 | 15 | 36 | 0.294 |
| mongodb | 17 | 4 | 13 | 0.235 |
| confluent-kafka | 16 | 8 | 8 | 0.5 |
| http-client | 5 | 2 | 3 | 0.4 |
| jvm-runtime | 8 | 4 | 4 | 0.5 |
| aks-istio | 10 | 2 | 8 | 0.2 |
| **Total** | 107 | 35 | 72 | 0.327 |

```yaml
scorecard:
  scoring_basis: compliance_rate = compliant / (compliant + non_compliant); not_assessed and not_applicable controls are excluded and never counted as compliant
  controls_total: 206
  status_totals:
    compliant: 35
    non_compliant: 72
    not_assessed: 20
    not_applicable: 79
    accepted_risk: 0
  evaluated_total: 107
  compliance_rate_of_evaluated: 0.327
  by_standard:
  - standard: master
    controls: 86
    compliant: 15
    non_compliant: 36
    not_assessed: 3
    not_applicable: 32
    accepted_risk: 0
    evaluated: 51
    compliance_rate_of_evaluated: 0.294
  - standard: mongodb
    controls: 21
    compliant: 4
    non_compliant: 13
    not_assessed: 2
    not_applicable: 2
    accepted_risk: 0
    evaluated: 17
    compliance_rate_of_evaluated: 0.235
  - standard: confluent-kafka
    controls: 47
    compliant: 8
    non_compliant: 8
    not_assessed: 2
    not_applicable: 29
    accepted_risk: 0
    evaluated: 16
    compliance_rate_of_evaluated: 0.5
  - standard: http-client
    controls: 12
    compliant: 2
    non_compliant: 3
    not_assessed: 0
    not_applicable: 7
    accepted_risk: 0
    evaluated: 5
    compliance_rate_of_evaluated: 0.4
  - standard: jvm-runtime
    controls: 22
    compliant: 4
    non_compliant: 4
    not_assessed: 9
    not_applicable: 5
    accepted_risk: 0
    evaluated: 8
    compliance_rate_of_evaluated: 0.5
  - standard: aks-istio
    controls: 18
    compliant: 2
    non_compliant: 8
    not_assessed: 4
    not_applicable: 4
    accepted_risk: 0
    evaluated: 10
    compliance_rate_of_evaluated: 0.2
  findings:
    total: 26
    verified: 26
    conditional: 0
    by_severity:
      critical: 17
      high: 8
      medium: 1
      low: 0
    by_classification:
      resiliency: 20
      non_resiliency: 6
    by_classification_and_severity:
      resiliency:
        critical: 15
        high: 5
        medium: 0
        low: 0
      non_resiliency:
        critical: 2
        high: 3
        medium: 1
        low: 0
  not_assessed_by_reason:
    external_endpoint_or_regional_values_required: 1
    assessment_domain_disabled_container_build: 8
    external_telemetry_agent_evidence_required: 1
    deployed_mongodb_indexes_external: 1
    inventory_evidence_not_cited_no_re_inventory: 1
    deployed_kafka_topology_and_mirroring_external: 2
    deployed_probe_and_termination_settings_external: 2
    integration_unconfirmed_in_repository: 4
  health_probe_coverage:
    catalogued: 65
    by_outcome:
      compliant: 11
      non_compliant: 18
      not_assessed: 4
      not_applicable: 32
      accepted_risk: 0
  pcf_findings: 0
  infrastructure_findings: 0
```

## 4. Assessment Summary

### 4.1 Summary

* Health and lifecycle: liveness correctly excludes dependencies, but readiness contains only availability state, so MongoDB loss leaves every pod ready contrary to the approved Atlas Readiness row (F-001). Graceful shutdown with a 30 s phase is the default, yet request work of up to 30 minutes, 1000-message SMTP batches and seven-day topic scans have no termination behavior (F-002). Kafka consumer failure and staleness produce no signal while counts stay marked fresh (F-003).
* Dependency calls and capacity: RestClient calls have no explicit deadline, retry or 401 token recovery (F-004); MongoDB operations have no socket or operation deadline and configuration cannot add one (F-005); dependency work runs on request threads without isolation (F-006); nested and unbounded executors and unbounded waits can starve workers (F-007).
* Atlas target contract: write and read concern and read-your-writes sessions are left to defaults (F-008); no owningRegion exists for zone ownership (F-009); edits and their audit rows are separate writes with swallowed failures (F-010); mutating operations and emails carry no operation identity (F-011).
* Kafka and state: in-memory statistics double-count after consumer restarts and differ per pod (F-012); the consumed topic is a compile-time literal instead of both regional origin topics (F-013).
* Failure handling and visibility: failed comparisons are reported as complete or as HTTP 200 (F-014); the attribute mapping stays empty after a startup failure until restart (F-015); caches never expire or evict and cache 404s (F-016); unbounded reads and collections can exhaust the heap (F-017); telemetry lacks region identity and correlation (F-018); the publish base URL defaults to a development westus host (F-019); no test exists (F-020).
* Non-resiliency: lost-update races (F-021), committed credentials (F-022), unauthenticated state-changing APIs (F-023), password data in the session store (F-024), unbound and unvalidated configuration including the deprecated probe alias and a non-functional email switch (F-025), and dynamic or off-BOM dependency versions (F-026).
* Not assessed: container and JVM flags (disabled container_build), deployed probes and termination budgets (EG-G-001), Kafka topic availability and mirroring (external), deployed MongoDB indexes, Istio integration controls, tracing export, and local-region endpoint values.

* Human SME amendments (2026-12-11, Appendix B): the final assessment report withdrew F-007, F-009, F-010, F-012, F-013, F-014, F-016 and F-019 (disposition rejected, AMEND-2026-12-11-002). 26 findings stay verified evidence-backed control violations; 18 remain active (12 resiliency, 6 non-resiliency). No classification, severity, control result or evidence record changed. Priority and content amendments are recorded in the Step 3A plan v1.1.

### 4.2 Observations

Observations carry no finding ID, severity, or priority.

```yaml
observations:
- id: S2-OBS-001
  subject: Probes enabled through a deprecated alias
  observation: Liveness and readiness probe groups exist only because ProbesCondition still reads the deprecated management.health.probes.enabled key (EV-G-018, LM-G-009); the replacement management.endpoint.health.probes.enabled is absent (EV-G-019). The configuration contract defect is part of F-025.
  refs:
  - EV-G-018
  - EV-G-019
  - LM-G-009
- id: S2-OBS-002
  subject: Health-like business endpoints
  observation: GET /api/v1/golden-records/health returns a static UP map and GET /test a constant string; neither checks a dependency (EV-G-058, EV-G-059). Whether any deployed probe or gateway uses them is external (EG-G-001); if one did, it would report UP regardless of MongoDB.
  refs:
  - EV-G-058
  - EV-G-059
  - EG-G-001
- id: S2-OBS-003
  subject: Dependencies without a registry standard (ibm-db2, smtp-mail)
  observation: The conditional Db2 client uses DriverManagerDataSource with no pool, login timeout or query timeout and a new connection per health check (EV-C-101, EV-C-102, EV-G-031); SMTP sends set connect and read timeouts of 5 s but no write timeout (EV-E-004). Their health contributors are aggregate-only. No standard was loaded for either, so these facts are recorded for governance, not evaluated as findings.
  refs:
  - EV-C-101
  - EV-C-102
  - EV-G-031
  - EV-E-004
  - ibm-db2
  - smtp-mail
- id: S2-OBS-004
  subject: Usernames printed to stdout
  observation: Login success and failure print the submitted username with System.out.println, outside the logging framework (EV-B-073).
  refs:
  - EV-B-073
- id: S2-OBS-005
  subject: Kafka shutdown ordering and MongoClient close
  observation: stopConsumers only clears a flag; the daemon consumer threads are not woken or joined, and Spring may close the AdminClient bean while a thread still uses it (EV-G-041, EV-F-041, UNC-F-006). The two MongoClients are never closed at context close (EV-F-015, EV-F-016, UNC-F-005). Both are read-only effects with no durable loss.
  refs:
  - EV-G-041
  - EV-F-041
  - EV-F-015
  - EV-F-016
  - UNC-F-006
  - UNC-F-005
```

### 4.3 Architecture and Evidence Follow-Ups

```yaml
architecture_evidence_follow_ups:
- id: S2-FU-001
  route_to: platform_and_deployment_owners
  subject: Deployed probes and termination settings
  question: Provide the rendered liveness, readiness and startup probe paths, thresholds, terminationGracePeriodSeconds and any preStop hook per region (EG-G-001, EG-F-003). Step 2 made no finding against them.
  step1_refs:
  - EG-G-001
  - EG-F-003
- id: S2-FU-002
  route_to: architecture_governance_review
  subject: Registry gaps ibm-db2 and smtp-mail
  question: Decide whether dependency standards are needed for IBM Db2 (conditional on simsdb2.enabled) and SMTP mail; their controls stay not_assessed until resolved (S2-OBS-003).
  step1_refs:
  - ibm-db2
  - smtp-mail
  - EG-A-010
  - EG-A-011
- id: S2-FU-003
  route_to: architecture_governance_review
  subject: MEITEM source database and the Global Cluster target
  question: Confirm whether the MEITEM source database is part of the approved Atlas Global Cluster target and which collections are record-scoped (EG-C-009, UNC-C-004).
  step1_refs:
  - EG-C-009
  - UNC-C-004
- id: S2-FU-004
  route_to: kafka_platform_team
  subject: Regional origin topics, mirroring and retention
  question: Provide the regional origin and mirror topic names for the logical topic consumed as MEITEM-GOLDEN-RECORD, cluster links, lag and retention against the seven-day replay window (EG-D-003, EG-D-005, UNC-A-017).
  step1_refs:
  - EG-D-003
  - EG-D-005
  - UNC-A-017
- id: S2-FU-005
  route_to: build_owner
  subject: Resolved runtime classpath
  question: Provide a dependency resolution report to establish the RestClient request factory and its default timeouts (EG-E-004, UNC-E-001).
  step1_refs:
  - EG-E-004
  - UNC-E-001
- id: S2-FU-006
  route_to: database_owners
  subject: Cluster default write and read concern
  question: Provide the Atlas cluster-wide default write and read concerns (EG-C-002); F-008 stands because the code relies on an unstated default either way.
  step1_refs:
  - EG-C-002
- id: S2-FU-007
  route_to: producing_application_owners
  subject: External producer event identity
  question: Confirm whether producers of MEITEM-GOLDEN-RECORD set eventId and originRegion headers (EG-D-004).
  step1_refs:
  - EG-D-004
```

### 4.4 Inventory Exceptions

```yaml
inventory_exceptions:
  step1_preserved: []
  step2_recorded: []
  step2_note: Every cited inventory evidence range used for findings matched the assessed snapshot (source fingerprint recomputed before evaluation and equal to Step 1), and every cited symbol was found in its range or in an equivalent token recorded on the evidence item, so no Step 2 inventory exception was required. Step 1 recorded no architecture conflict and no inventory exception. The Step 1 handoff index agreed with the inventory on every value used here, so no handoff exception was recorded.
```

### 4.5 Preserved Unresolved Items

```yaml
step1_unresolved_items:
- EG-G-001
- EG-G-002
- EG-C-009
- ibm-db2
- smtp-mail
- UNC-D-004
- EG-D-002
- UNC-A-017
- UNC-A-001
- UNC-A-009
- UNC-E-001
- EG-A-001
- EG-A-003
step1_evidence_gap_and_uncertainty_ids:
- EG-A-001
- EG-A-002
- EG-A-003
- EG-A-004
- EG-A-005
- EG-A-006
- EG-A-007
- EG-A-008
- EG-A-009
- EG-A-010
- EG-A-011
- EG-A-012
- UNC-A-001
- UNC-A-002
- UNC-A-003
- UNC-A-004
- UNC-A-005
- UNC-A-006
- UNC-A-007
- UNC-A-008
- UNC-A-009
- UNC-A-010
- UNC-A-011
- UNC-A-012
- UNC-A-013
- UNC-A-014
- UNC-A-015
- UNC-A-016
- UNC-A-017
- UNC-A-018
- EG-B-001
- EG-B-002
- EG-B-003
- EG-B-004
- EG-B-005
- EG-B-006
- EG-B-007
- UNC-B-001
- UNC-B-002
- UNC-B-003
- UNC-B-004
- UNC-B-005
- UNC-B-006
- UNC-B-007
- UNC-B-008
- EG-C-001
- EG-C-002
- EG-C-003
- EG-C-004
- EG-C-005
- EG-C-006
- EG-C-007
- EG-C-008
- EG-C-009
- UNC-C-001
- UNC-C-002
- UNC-C-003
- UNC-C-004
- UNC-C-005
- EG-D-001
- EG-D-002
- EG-D-003
- EG-D-004
- EG-D-005
- EG-D-006
- EG-D-007
- EG-D-008
- UNC-D-001
- UNC-D-002
- UNC-D-003
- UNC-D-004
- UNC-D-005
- EG-E-001
- EG-E-002
- EG-E-003
- EG-E-004
- EG-E-005
- EG-E-006
- UNC-E-001
- UNC-E-002
- UNC-E-003
- UNC-E-004
- UNC-E-005
- UNC-E-006
- EG-F-001
- EG-F-002
- EG-F-003
- EG-F-004
- UNC-F-001
- UNC-F-002
- UNC-F-003
- UNC-F-004
- UNC-F-005
- UNC-F-006
- EG-G-001
- EG-G-002
- EG-G-003
- EG-G-004
- EG-G-005
- UNC-G-001
- UNC-G-002
- UNC-G-003
- UNC-G-004
source: .copilot-tracking/research/2026-11-12/meitem-golden-rec-stats-research.md Uncertainties section (unresolved_items, evidence_gaps_A to G, uncertainties_A to G)
```

### 4.6 JVM Runtime Assessment Output

```yaml
jvm_runtime_assessment:
  effective_jdk: unknown
  declared_jdk: 17 (sourceCompatibility and targetCompatibility)
  runtime_source: build
  runtime_source_note: The runtime image, JVM flags and Java agent attachment are in disabled or external artifacts (EG-B-003, EG-A-007).
  container_awareness: not_assessed (JVM-002)
  heap_strategy: unknown
  garbage_collector: unknown
  virtual_threads:
    status: not_detected
    applicability: not_applicable
  graceful_shutdown:
    status: server.shutdown absent; Boot 3.4 default graceful with a 30 s phase
    platform_budget_alignment: unknown (EG-G-001)
    long_running_request_handling: absent (F-002)
  evidence_gaps:
  - EG-B-003
  - EG-A-007
  - EG-G-001
  - EG-G-003
  - EG-F-002
  applicable_controls:
  - JVM-001
  - JVM-002
  - JVM-003
  - JVM-004
  - JVM-005
  - JVM-007
  - JVM-008
  - JVM-009
  - JVM-010
  - JVM-014
  - JVM-015
  - JVM-016
  - JVM-017
  - JVM-018
  - JVM-019
  - JVM-020
  - JVM-021
  not_assessed_controls:
  - JVM-002
  - JVM-003
  - JVM-005
  - JVM-007
  - JVM-008
  - JVM-009
  - JVM-014
  - JVM-015
  - JVM-021
```

### 4.7 Completion Validation

```yaml
completion_validation:
  checks:
  - check: inventory_run_id_and_path_preserved
    status: passed
  - check: inventory_sha256_matches_input
    status: passed
  - check: evaluation_handoff_contract_verified
    status: passed
  - check: no_new_dependencies_added
    status: passed
  - check: only_listed_standards_loaded
    status: passed
  - check: assessment_domain_standards_none_loaded
    status: passed
  - check: runtime_and_domain_standards_separate
    status: passed
  - check: registry_gaps_preserved_without_substitute
    status: passed
  - check: application_side_controls_not_marked_not_assessed
    status: passed
  - check: integration_dependent_controls_not_assessed
    status: passed
  - check: scenario_records_preserved_not_recalculated
    status: passed
  - check: rule_006_families_applied
    status: passed
  - check: no_architecture_conflict_recorded_or_invented
    status: passed
  - check: every_control_has_one_valid_status
    status: passed
  - check: every_finding_maps_to_non_compliant_controls
    status: passed
  - check: every_non_compliant_control_has_a_finding
    status: passed
  - check: missing_evidence_became_not_assessed
    status: passed
  - check: evidence_contract_appears_once
    status: passed
  - check: evidence_items_complete
    status: passed
  - check: excerpts_match_snapshot_bytes_and_sha256
    status: passed
  - check: git_metadata_not_required
    status: passed
  - check: line_numbers_not_authoritative
    status: passed
  - check: repository_evidence_is_repository_owned
    status: passed
  - check: no_credential_literals_or_email_addresses_in_review
    status: passed
  - check: no_infrastructure_or_pcf_findings
    status: passed
  - check: every_finding_classified
    status: passed
  - check: kafka_findings_carry_dependency_context
    status: passed
  - check: health_catalog_fully_listed
    status: passed
  - check: external_probe_wiring_is_gap_not_finding
    status: passed
  - check: source_code_not_modified
    status: passed
  - check: re_inventory_not_performed
    status: passed
  - check: priority_not_assigned
    status: passed
  source_snapshot_after_evaluation: recomputed after writing; recorded in the handoff (snapshot_integrity)
  confirmation: No re-inventory, no researcher invocation, no source or configuration change, no remediation priority, and no infrastructure or PCF finding.
```

## Appendix A: Preserved Step 1 Records

These blocks are copied byte-for-byte from the authoritative inventory and are not recalculated. external_configuration_resolution is summarized in the last subsection with its inventory location.

### A.1 assessment_snapshot

Inventory lines 34-83.

```yaml
assessment_snapshot:
  type: workspace_snapshot
  identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
  provenance: workspace_generated
  git_commit_sha: not_applicable
  dirty_worktree: not_applicable
  captured_at: '2026-11-12T22:55:09Z'
  fingerprint_method:
    algorithm: sha256
    root: source/
    line_format: <UPPERHEX sha256 of raw file bytes><two spaces><path relative to source/ with forward slashes>
    ordering: relative path compared by ToUpperInvariant ordinal (.NET OrdinalIgnoreCase equivalent)
    join: LF between lines, no trailing LF
    encoding: UTF-8
    excluded_directory_names:
    - .git
    - .gradle
    - bin
    - build
    - out
    - target
    excluded_directories_present: []
    file_count: 136
    total_bytes: 50359531
    binary_files_included: true
  git_metadata_check:
    workspace_root_dot_git: false
    source_dot_git: false
    ancestor_dot_git_dirs: []
  file_class_counts:
    other: 2
    documentation: 28
    disabled:container_build: 1
    production_build: 2
    build_tooling: 4
    build_input_binary: 5
    launch_script: 1
    disabled:cicd_pipeline: 20
    disabled:deployment_configuration: 1
    production: 69
    non_runtime_in_src_main: 2
    test: 1
  limitations:
  - No Git metadata at the workspace root, under source/, or in any ancestor directory, so no commit, branch, or dirty-state provenance exists.
  - The fingerprint identifies the bytes present at capture time; it does not prove origin or equality with any deployed artifact.
  - Binary files (jars, images, PDF, xlsx) are hashed but not inspected.
  - source/.gitignore excludes application-local.yml; only the .example file is present, so local developer overrides are not part of the snapshot.
  evidence_refs:
  - EV-A-161
  - EV-A-162
```

### A.2 assessment_scope_resolution

Inventory lines 91-210.

```yaml
assessment_scope_resolution:
  context_path: application-context/assessment-scope-context.yml
  schema_path: grounding/governance/assessment-scope-schema.yml
  context_status: valid
  schema_status: valid
  context_document_type: assessment_scope_context
  schema_document_type: assessment_scope_schema
  context_schema_version: 1.1.0
  schema_version: 1.1.0
  context_id: default-assessment-scope
  context_version: 1.1.0
  context_owner: Cloud Architecture Team
  context_lifecycle_status: active
  defaults_used: false
  enabled_domains:
  - application_code
  - application_configuration
  disabled_domains:
  - container_build
  - cicd_pipeline
  - deployment_configuration
  - frontend_application
  - infrastructure_as_code
  - deployed_infrastructure
  inventory_only_domains: []
  domains_missing_from_context: []
  report_preferences:
    finding_selection_mode: all_priorities
    included_priorities:
    - P0
    - P1
    - P2
    - P3
    include_conditional_findings: true
    include_verified_controls: false
    include_evidence_gaps: true
    excluded_priority_behavior: omit_from_filtered_report
    testing_output_mode: hidden
    testing_output_flags:
      show_test_findings: true
      show_test_code: false
      show_validation_commands: false
      show_acceptance_criteria: false
      show_validation_evidence: false
      include_consolidated_validation_strategy: false
    finding_classification_output:
      include_resiliency_findings: true
      include_non_resiliency_findings: true
      report_section_order:
      - resiliency
      - non_resiliency
      priority_order_within_each_class:
      - P0
      - P1
      - P2
      - P3
      non_resiliency_allowed_priorities:
      - P2
      - P3
  scope_rules_as_declared:
    repository_owned_only: true
    externally_owned_assets: evidence_gap_only
    missing_context_behavior: use_governed_defaults
    unknown_ownership_behavior: not_assessed
    deployed_infrastructure_findings_allowed: false
    pcf_findings_allowed: false
  validation_errors: []
  validation_checks:
  - check: context document_type equals assessment_scope_context
    result: passed
  - check: schema document_type equals assessment_scope_schema
    result: passed
  - check: every declared domain is a schema domain and uses an allowed value
    result: passed
    domains_checked: 8
  - check: all eight schema domains are declared
    result: passed
  - check: finding_selection mode in report_finding_selection.allowed_modes
    result: passed
  - check: include_priorities non-empty, unique, allowed values
    result: passed
  - check: testing_output mode in allowed_testing_output_modes and flags are booleans
    result: passed
  - check: finding_classification_output section and priority order equal schema required_value
    result: passed
  - check: external_configuration_sources key present
    result: absent_uses_schema_default_empty_list
  - check: example or base schema used as fallback
    result: not_used
  context_keys_not_declared_by_schema:
  - report_preferences
  - scope_rules
  context_keys_not_declared_by_schema_detail:
  - scope_rules (whole block) has no schema definition
  - report_preferences is the container used by the context; the schema defines report_finding_selection, testing_output_schema, and a top-level finding_classification_output instead
  - report_preferences.finding_selection.excluded_priority_behavior has no schema definition
  - report_preferences.finding_classification_output.non_resiliency_allowed_priorities has no schema definition
  optional_domain_inventory:
    container_build: presence_only
    cicd_pipeline: presence_only
    deployment_configuration: presence_only
    frontend_application: skipped_by_scope
    infrastructure_as_code: presence_only
    deployed_infrastructure: never_inventoried
  uncertainty_refs:
  - UNC-A-009
  evidence_refs:
  - EV-A-036
  - EV-A-037
  - EV-A-038
  - EV-A-039
  - EV-A-040
  - EV-A-041
  - EV-A-042
  - EV-A-043
  - EV-A-044
  - EV-A-046
  - EV-A-047
  - EV-A-048
  - EV-A-049
```

### A.3 supplied_architecture_context

Inventory lines 420-524.

```yaml
supplied_architecture_context:
  context_status: provided
  source_path: application-context/application-architecture-context.yml
  document_type: application_architecture_context
  schema_version: 3.1.0
  document_lifecycle_status: approved
  metadata_lifecycle_status: approved
  lifecycle_status: approved
  context_id: not_provided
  context_id_note: No context_id key exists; Kafka policy notes say context_id is not required because application_name and repository_name form the stable identity.
  stable_identity:
    application_name: MSP Golden Record Dashboard
    repository_name: meitem-golden-rec-stats
  context_version: 1.0.0
  context_version_source: architecture_context.metadata.version
  owner: MEITEM Team
  approved_by: MEITEM Team
  approved_at: '2024-06-06'
  approval_reference: application-context/designs/Atlas-design.md#contract
  sample_only: false
  source_state_is_illustrative: false
  kafka_declared_scenario: independent_regional_active_active
  kafka_declared_scenario_state: target
  kafka_source_scenario:
    value: active_standby
    regional_processing_model: single_active
    cluster_model:
      type: independent_regional_clusters
      stretched_cluster: false
      cluster_per_region: true
    role: migration_baseline_only
  kafka_target_scenario:
    value: independent_regional_active_active
    regional_processing_model: multi_active
    cluster_model:
      type: independent_regional_clusters
      stretched_cluster: false
      cluster_per_region: true
  expected_scenario_rule_id: KAFKA-SCENARIO-006
  scenario_policy_id: KAFKA-OPERATING-SCENARIO
  kafka_policy_required_context_fields_check:
    fields_checked: 22
    fields_present: 22
    result: passed
  top_level_context_keys:
  - metadata
  - runtime_expectations
  - deployment_evolution
  - authoritative_state
  - dependency_variants
  - atlas_global_cluster_contract
  - kafka_operating_model
  - shared_service_operating_models
  - shared_service_connectivity_contracts
  - shared_service_assessment_scope
  - allowed_expected_statuses
  - dependency_expectations
  - platform_capability_expectations
  - external_side_effects
  - assessment_guidance
  - finding_boundary
  keys_absent_from_context:
  - upstream_dependencies
  - downstream_dependencies
  - context_id
  - dependency_variants.cosmosdb
  provenance: approved_application_architecture_context
  presented_as_repository_evidence: false
  other_context_inputs:
  - path: application-context/assessment-context.md
    summary: 'Free-form assessment context: Java 17, Spring Boot 3.4, runtime AKS deployed through Helm; goal is active-active readiness; infrastructure is not assessed; shared services
      assumed to meet enterprise standards.'
    evidence_refs:
    - EV-A-139
    - EV-A-140
  - path: application-context/reference-architecture-registry.yml
    summary: Reference architecture registry ECOMMERCE-AZURE-SHARED-SERVICES (approved); a Step 3B presentation input, not repository evidence.
    evidence_refs:
    - EV-A-141
  guidance_blocks:
    allowed_expected_statuses:
    - required
    - optional
    - not_expected
    - unknown
    assessment_guidance_assess_code_against: target
    finding_boundary_infrastructure_findings_allowed: false
    evidence_refs:
    - EV-A-031
    - EV-A-033
    - EV-A-034
  evidence_refs:
  - EV-A-001
  - EV-A-002
  - EV-A-003
  - EV-A-014
  - EV-A-015
  - EV-A-016
  - EV-A-063
solution_architecture_context:
  context_status: not_provided
  source_path: application-context/solution-architecture-context.yml
  file_exists: false
  required_for_this_repository: false
  note: Optional input; absence is not an error.
```

### A.4 architecture_relationship_context

Inventory lines 1124-1207.

```yaml
architecture_relationship_context:
  source_path: application-context/application-architecture-context.yml
  context_status: approved
  business_role: MEITEM Team
  business_role_note: The declared value equals the context_owner team name (see UNC-A-002).
  upstream_dependencies: []
  upstream_declaration_status: not_declared_key_absent
  downstream_dependencies: []
  downstream_declaration_status: not_declared_key_absent
  external_side_effects:
    present: unknown
    types: []
    declaration_status: declared_unknown
    evidence_refs:
    - EV-A-032
  authoritative_state:
    dependency: mongodb
    role: authoritative_business_state
    source_operating_model: active_standby
    target_operating_model: active_active
    evidence_refs:
    - EV-A-010
  architecture_decisions:
  - decision_id: ADR-ATLAS-001
    path: application-context/designs/Atlas-design.md
    status: approved
    version: 2.1.0
    approved_at: '2026-11-04'
    evidence_refs:
    - EV-A-124
    - EV-A-125
  - decision_id: ADR-KAFKA-001
    path: application-context/designs/Kafka-design.md
    status: approved
    version: 2.1.0
    approved_at: '2026-11-04'
    evidence_refs:
    - EV-A-126
    - EV-A-127
  - decision_id: ADR-PROCESSING-001
    path: application-context/designs/Processing-design.md
    status: approved
    version: 2.1.0
    approved_at: '2026-11-04'
    evidence_refs:
    - EV-A-128
    - EV-A-129
  context_narrative_relationships:
    provenance: approved_context_metadata_description_narrative
    is_repository_evidence: false
    items:
    - subject: MEITEM-GOLDEN-RECORD Kafka topic
      declared_role: consumed over SASL_SSL; no production of messages
    - subject: golden record MongoDB Atlas database
      declared_role: read and write (golden item records, user profiles)
    - subject: MEITEM source MongoDB Atlas database
      declared_role: data source
    - subject: HTTP session store in MongoDB
      declared_role: session persistence
    - subject: remote GoldenRecord publish API
      declared_role: publish requests proxied
    - subject: IBM DB2 (SIMS)
      declared_role: optional query
    - subject: SMTP server
      declared_role: email reports
    - subject: MSP, SIMS, ODS data areas
      declared_role: monitoring, search, and management scope
    evidence_refs:
    - EV-A-003
  context_internal_observations:
  - UNC-A-001
  - UNC-A-002
  - UNC-A-003
  - UNC-A-004
  - UNC-A-005
  - UNC-A-006
  - UNC-A-008
  evidence_refs:
  - EV-A-002
  - EV-A-003
  - EV-A-010
  - EV-A-032
  declaration_status: not_declared_in_approved_context
  repository_observed_side_effects_ref: 'external_side_effects_summary under ## State and Consistency (evidence_scope repository_observed; kept separate)'
```

### A.5 architecture_conflicts

Inventory lines 9121-9129.

```yaml
architecture_conflicts: []
architecture_conflict_detection:
  detected: false
  basis: 'IBM DB2 is read-only and optional as the context describes; MongoDB is the authoritative state as declared; Kafka is consumer-only as declared (K14). Context-internal observations stay uncertainties or observations: UNC-A-001, UNC-A-002, UNC-A-003, UNC-A-004, OBS-001, OBS-002, OBS-003; EG-C-009 is an unresolved item for architecture.'
  evidence:
  - EV-C-105
  - EV-D-002
  - EV-A-010
  - EV-D-045
```

### A.6 kafka_operating_scenario

Inventory lines 9252-9323.

```yaml
kafka_operating_scenario:
  value: independent_regional_active_active
  declaration:
    source_type: approved_application_architecture_context
    source_path: application-context/application-architecture-context.yml
    context_id: not_provided
    context_version: 1.0.0
    approval_status: approved
  policy_validation:
    policy_id: KAFKA-OPERATING-SCENARIO
    policy_version: 3.4.0
    rule_id: KAFKA-SCENARIO-006
    status: consistent
    basis: Rule 006 context predicates satisfied; tools/validate_atlas_kafka_scenario.py exit 0 with resolution_status consistent (topic A)
  repository_validation:
    status: consistent
    observed_dependencies:
    - mongodb
    - confluent-kafka (consumer and admin, no producer)
    conflicting_evidence: []
  processing_model: stateless_consumer
  processing_model_basis: chosen by label; the policy enum has no definitions and the consumer keeps non-durable in-memory counters (UNC-D-001)
  regional_processing_model:
    value: multi_active
    evidence_status: approved_context
    repository_observation: no region awareness or active-role gating observed
  external_side_effects: none
  external_side_effects_scope: Kafka consumption path only; request-driven HTTP and SMTP side effects exist outside Kafka (SE-E-001, SE-E-002, SE-E-003, SE-E-004)
  kafka_backed_state: none
  selected_assessment_state: target
  source_state_baseline:
    scenario: active_standby
    regional_processing_model: single_active
    cluster_model:
      type: independent_regional_clusters
      stretched_cluster: false
      cluster_per_region: true
    role: migration_context_only
    evidence_refs:
    - EV-A-014
    - EV-A-016
    - EV-A-072
  architecture_confirmation_required: false
  architecture_confirmation_basis: kafka-operating-scenario-policy.yml line 345 sets architecture_confirmation_required false for KAFKA-SCENARIO-006; declaration is approved context
  conditional_assumptions: []
  unresolved_infrastructure_facts:
  - deployed_zones_and_shards
  - electable_nodes_and_quorum
  - deployed_replication
  - regional_health
  - topic_mirroring_state
  - offset_translation_state
  - recovery_objectives
  - 'EG-D-001: Per-region KAFKA_BOOTSTRAP_SERVERS values and whether each regional deployment points at its local cluster'
  - 'EG-D-002: Kafka hosting provider and cluster identity'
  - 'EG-D-003: Deployed origin and mirror topics for the logical topic consumed as MEITEM-GOLDEN-RECORD in each region, cluster links, and replication lag'
  - 'EG-D-004: External producer conformance for eventId and originRegion headers on MEITEM-GOLDEN-RECORD'
  - 'EG-D-005: Topic retention for MEITEM-GOLDEN-RECORD relative to the 7-day replay window'
  - 'EG-D-006: ACLs for the SCRAM principal (describe, offsets, and read on topics that the message-count parameter can name)'
  - 'EG-D-007: Deployed GOLDEN_PUBLISH_CDC_TOPIC value'
  - 'EG-D-008: Replica count per region, which multiplies full-topic readers and replay load'
  rule_006_repository_facts_ref: 'rule_006_repository_kafka_facts (topic D; factual only): single literal topic MEITEM-GOLDEN-RECORD versus both regional origin topics in the design (UNC-A-017), no headers or eventId or deduplication, timestamp seek instead of committed offsets, random group id per consumer, assign() instead of subscribe()'
  evidence_refs:
  - EV-A-014
  - EV-A-015
  - EV-A-065
  - EV-A-064
  - EV-D-010
  - EV-D-013
  - EV-D-029
  - EV-D-046
  - EV-D-055
```

### A.7 atlas_kafka_scenario

Inventory lines 9329-9441.

```yaml
atlas_kafka_scenario:
  policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
  policy_version: 1.0.0
  context_version: 1.0.0
  source_provider: atlas
  source_deployment_model: replica_set
  source_contract_status: current_baseline
  source_role: migration_baseline_only
  target_provider: atlas
  target_deployment_model: global_cluster
  target_contract:
    contract_status: approved
    approval_reference: application-context/designs/Atlas-design.md#contract
    single_primary_per_shard: true
    unrestricted_multi_primary_per_record: false
    zones:
    - zone_id: westus2-zone
      highest_priority_region: westus2
      electable_regions:
      - westus
      - eastus
      data_ownership_reference: application-context/designs/Atlas-design.md#contract
    - zone_id: westus-zone
      highest_priority_region: westus
      electable_regions:
      - westus2
      - eastus
      data_ownership_reference: application-context/designs/Atlas-design.md#contract
    references:
      approval_reference: application-context/designs/Atlas-design.md#contract
      collection_shard_keys_reference: application-context/designs/Atlas-design.md#contract
      global_uniqueness_reference: application-context/designs/Atlas-design.md#contract
      write_concern_reference: application-context/designs/Atlas-design.md#contract
      read_semantics_reference: application-context/designs/Atlas-design.md#contract
      read_your_writes_reference: application-context/designs/Atlas-design.md#contract
      election_and_partition_reference: application-context/designs/Atlas-design.md#contract
      operation_identity_reference: application-context/designs/Processing-design.md#contract
      event_identity_reference: application-context/designs/Processing-design.md#contract
      deduplication_reference: application-context/designs/Processing-design.md#contract
      database_kafka_completion_reference: application-context/designs/Processing-design.md#contract
    kafka_mirroring_contract:
      topic_mirroring_required: true
      accepted_mechanisms:
      - cluster_linking
      - approved_replication_platform
      mirror_scope:
      - business_topics
      - compacted_topics
      internal_topics_mirroring_required: false
      offset_translation_required: true
      failover_requires_topic_availability: true
      topic_ownership_reference: application-context/designs/Kafka-design.md#contract
      replication_direction_reference: application-context/designs/Kafka-design.md#contract
      loop_prevention_reference: application-context/designs/Kafka-design.md#contract
      offset_recovery_reference: application-context/designs/Kafka-design.md#contract
  design_contract_anchor_refs:
  - EV-A-125
  - EV-A-127
  - EV-A-129
  kafka_scenario: independent_regional_active_active
  kafka_rule_id: KAFKA-SCENARIO-006
  scope_bindings:
    mongodb: in_scope
    confluent-kafka: in_scope
  provider_scope_binding_refs:
  - MDB-INT-001
  - MDB-INT-002
  joint_scope_gate: both mongodb and confluent-kafka in_scope
  joint_controls_status: evaluate_when_repository_evidence_available
  resolution_status: consistent
  validator_result: tools/validate_atlas_kafka_scenario.py exit 0, resolution_status consistent, unresolved_inputs []
  unresolved_inputs: []
  architecture_confirmation_required: false
  deployed_topology_verified: false
  approval_authenticity_verified: false
  production_integration_verified: false
  joint_repository_facts:
    mongodb_topic_c:
    - no owningRegion or shard-key fields in documents
    - no unique index declarations
    - no @Version field
    - read-then-$set update paths
    - write concern, read concern and read preference not set (driver defaults)
    mongodb_evidence:
    - EV-C-025
    - EV-C-027
    - EV-C-037
    - EV-C-039
    - EV-C-067
    kafka_topic_d: rule_006_repository_kafka_facts (single literal topic, no event identity, no deduplication, timestamp seek, random group id per consumer, assign())
    kafka_evidence:
    - EV-D-007
    - EV-D-013
    - EV-D-014
    - EV-D-026
    - EV-D-029
    classification: factual only; no control outcome
  multi_database_note: whether the MEITEM source database belongs to the approved Global Cluster target is unresolved (EG-C-009)
  context_provenance:
    path: application-context/application-architecture-context.yml
    version: 1.0.0
    lifecycle_status: approved
  conflicts: []
  evidence_refs:
  - EV-A-011
  - EV-A-012
  - EV-A-013
  - EV-A-019
  - EV-A-017
  - EV-A-073
  - EV-A-070
  - EV-A-071
  - EV-A-065
```

### A.8 mongodb_scope_bindings

Inventory lines 8359-8410.

```yaml
mongodb_scope_bindings:
- integration_id: MDB-INT-001
  standard_id: SPRINGBOOT-MONGODB
  client_ref: MDB-CLIENT-001
  client_bean: meitemGoldenrecordFactory / meitemGoldenrecordMongoTemplate (@Primary)
  database_name_key: meitemgoldenrecord.mongodb.database (${MEITEM_GOLDENRECORD_MONGODB_DBNAME})
  api_variant: native_mongodb
  api_variant_source: approved_context dependency_variants.mongodb.target.provider atlas
  observed_variant: native_mongodb
  observed_variant_basis: standard detect_patterns authSource=admin and mongodb+srv scheme literal in production URI builder; zero Cosmos indicators in the tree
  observed_provider: unknown
  observed_provider_basis: Atlas host names only in non-production files; production host is an environment placeholder
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: golden item records (read, attribute edits, create, replace, delete), user accounts, edit audit logs, statistics and mapping reads; also the session store database (MDB-INT-001 session use)
  evidence_refs:
  - EV-C-002
  - EV-C-003
  - EV-C-006
  - EV-C-008
  - EV-C-012
  - EV-C-023
  - EV-C-036
  - EV-C-040
  - EV-C-067
  - EV-C-071
- integration_id: MDB-INT-002
  standard_id: SPRINGBOOT-MONGODB
  client_ref: MDB-CLIENT-002
  client_bean: meitemDevFactory / meitemDevMongoTemplate
  database_name_key: meitemdev.mongodb.database (${MEITEM_SOURCE_MONGODB_DBNAME})
  api_variant: native_mongodb
  api_variant_source: 'approved_context (description names two MongoDB Atlas databases: golden record and MEITEM source)'
  observed_variant: native_mongodb
  observed_variant_basis: same URI builder as MDB-INT-001
  observed_provider: unknown
  observed_provider_basis: production host is an environment placeholder; the example profile places this database on a different cluster host than MDB-INT-001
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: MEITEM source (ODS) collections read for dashboards and comparison; one write path updates caller-selected collections (WS-C-010)
  evidence_refs:
  - EV-C-004
  - EV-C-005
  - EV-C-013
  - EV-C-075
  - EV-C-079
  - EV-C-087
  - EV-C-092
  - EV-C-095
  - EV-C-097
```

### A.9 cosmos_mongodb_variant_resolution_status

Inventory lines 9445-9459.

```yaml
cosmos_mongodb_variant_resolution_status: not_applicable
cosmos_mongodb_variant_resolution_basis: native_mongodb (Atlas) per approved context; 0 Cosmos hostname, port or SDK hits (topics A and C); policy case native_mongodb_not_eligible (K17)
cosmos_mongodb_variant_policy:
  policy_id: COSMOS-MONGODB-VARIANT
  policy_version: 1.0.0
  policy_path: grounding/governance/cosmos-mongodb-variant-policy.yml
  policy_case: native_mongodb_not_eligible
cosmos_scan:
  topic_a_files_scanned: 136
  topic_a_hits: 0
  topic_c_basis: both integrations resolve to native MongoDB (approved Atlas provider); Cosmos DB production use is absent (whole-tree Cosmos scan 0 hits)
cosmos_mongodb_variant_evidence_refs:
- EV-A-076
- EV-A-077
- EV-A-011
```

### A.10 resiliency_qualification_inputs

Inventory lines 3637-3870.

```yaml
resiliency_qualification_inputs:
  policy:
    path: grounding/governance/resiliency-finding-qualification-policy.yml
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    evidence_refs:
    - EV-A-082
    - EV-A-083
  approved_resiliency_domains:
    values:
    - availability
    - recovery
    - regional_failover
    - fault_tolerance
    - dependency_isolation
    - retry_management
    - traffic_eligibility
    - workload_ownership
    - state_recovery
    - durability
    - recoverability
    - failure_observability
    - overload_protection
    - graceful_termination
    commented_out:
    - timeout_management
    lines: EV-A-084 grounding/governance/resiliency-finding-qualification-policy.yml:29-44
  qualifying_failure_scenarios:
    kafka_topic_mirroring_absent: regional_failover
    lines: EV-A-085 grounding/governance/resiliency-finding-qualification-policy.yml:46-48
  qualification_boundary:
    missing_deployed_topology_proof: evidence_gap
    repository_owned_incompatibility_with_approved_target: candidate
    lines: EV-A-086 grounding/governance/resiliency-finding-qualification-policy.yml:119-121
  target_architecture_elements:
  - id: TAE-A-001
    element: application deployment target
    value: active_active, multi_active traffic, regions westus2 and westus (same artifact)
    state: approved_target
    evidence_refs:
    - EV-A-008
    - EV-A-009
  - id: TAE-A-002
    element: application deployment source baseline
    value: active_standby, single_active, westus primary, eastus disaster_recovery standby
    state: current_baseline_context_only
    evidence_refs:
    - EV-A-007
  - id: TAE-A-003
    element: authoritative state
    value: mongodb authoritative_business_state, target active_active
    state: approved_target
    evidence_refs:
    - EV-A-010
  - id: TAE-A-004
    element: Atlas Global Cluster target contract
    value: zones westus2-zone and westus-zone, single primary per shard, owningRegion shard-key prefix, w majority, primary majority reads for decisions
    state: approved_target
    evidence_refs:
    - EV-A-013
    - EV-A-125
    - EV-A-131
  - id: TAE-A-005
    element: MongoDB connectivity target
    value: atlas_global_cluster_driver_discovery, topology_discovery_required, recover_without_process_restart
    state: approved_target
    evidence_refs:
    - EV-A-018
  - id: TAE-A-006
    element: Kafka operating target
    value: independent_regional_active_active, multi_active, independent clusters per region, not stretched
    state: approved_target
    evidence_refs:
    - EV-A-015
    - EV-A-065
  - id: TAE-A-007
    element: Kafka connectivity and mirroring target
    value: local_region_affinity_required; topic mirroring of business and compacted topics; offset translation required; consumers bind both origin topics
    state: approved_target
    evidence_refs:
    - EV-A-019
    - EV-A-132
    - EV-A-133
  - id: TAE-A-008
    element: event processing completion contract
    value: eventId operation identity, durable processing receipt in the same Atlas transaction, offsets advance after commit; additional effects need a separate design
    state: approved_target
    evidence_refs:
    - EV-A-129
    - EV-A-134
    - EV-A-135
  - id: TAE-A-009
    element: JVM runtime target on AKS
    value: containerized; container_awareness, bounded_heap_strategy, graceful_shutdown, readiness_withdrawal, runtime_observability required
    state: approved_target
    evidence_refs:
    - EV-A-005
  - id: TAE-A-010
    element: AKS/Istio platform capability
    value: execution_platform aks; Istio participation not established
    state: approved_target
    evidence_refs:
    - EV-A-005
    - EV-A-023
  - id: TAE-A-011
    element: readiness and liveness contract for MongoDB
    value: readiness reflects driver server selection; one zone primary loss does not make every pod unready; liveness never depends on MongoDB
    state: approved_target
    evidence_refs:
    - EV-A-130
  credible_failure_scenarios:
  - id: CFS-A-001
    scenario: loss of one active region (westus2 or westus) while the other keeps serving
    approved_domains:
    - regional_failover
    - availability
    target_elements:
    - TAE-A-001
    - TAE-A-006
    basis: approved target multi_active deployment
  - id: CFS-A-002
    scenario: Atlas zone primary election or partition pauses writes for one zone
    approved_domains:
    - fault_tolerance
    - recovery
    - availability
    target_elements:
    - TAE-A-004
    - TAE-A-005
    - TAE-A-011
    basis: Atlas design election and recovery rows
  - id: CFS-A-003
    scenario: regional Kafka cluster unavailable
    approved_domains:
    - regional_failover
    - dependency_isolation
    target_elements:
    - TAE-A-006
    - TAE-A-007
    basis: independent regional clusters
  - id: CFS-A-004
    scenario: Kafka topic mirroring absent or lagging (policy qualifying scenario kafka_topic_mirroring_absent)
    approved_domains:
    - regional_failover
    target_elements:
    - TAE-A-007
    basis: qualification policy qualifying_failure_scenarios
    evidence_refs:
    - EV-A-085
  - id: CFS-A-005
    scenario: the same event is consumed in both regions, or replayed after offset recovery
    approved_domains:
    - state_recovery
    - durability
    - workload_ownership
    target_elements:
    - TAE-A-007
    - TAE-A-008
    basis: Kafka and Processing designs
  - id: CFS-A-006
    scenario: pod termination, rolling update, or rescheduling on AKS
    approved_domains:
    - graceful_termination
    - traffic_eligibility
    target_elements:
    - TAE-A-009
    - TAE-A-010
    basis: jvm-runtime required capabilities
  - id: CFS-A-007
    scenario: MongoDB topology change recovered without process restart
    approved_domains:
    - recovery
    - recoverability
    target_elements:
    - TAE-A-005
    basis: connectivity contract recover_without_process_restart
  - id: CFS-A-008
    scenario: slow or unavailable outbound HTTP dependency (GoldenRecord publish API, Legacy EG token or attributes endpoint)
    approved_domains:
    - dependency_isolation
    - overload_protection
    - retry_management
    target_elements:
    - TAE-A-001
    basis: repository walk RestClient instances (topic E confirms)
    evidence_refs:
    - EV-A-178
    - EV-A-179
    - EV-A-180
  - id: CFS-A-009
    scenario: SMTP relay or IBM DB2 unavailable
    approved_domains:
    - dependency_isolation
    - availability
    target_elements:
    - TAE-A-001
    basis: non-registry dependencies observed (topics C and E confirm)
    evidence_refs:
    - EV-A-182
    - EV-A-185
  - id: CFS-A-010
    scenario: per-instance in-memory state differs across regions and instances under multi_active (Kafka statistics deques rebuilt at startup)
    approved_domains:
    - workload_ownership
    - state_recovery
    target_elements:
    - TAE-A-001
    - TAE-A-006
    basis: repository walk KafkaMessageCountService (topics D and F confirm)
    evidence_refs:
    - EV-A-175
  - id: CFS-A-011
    scenario: MongoDB-backed HTTP session store unavailable or failing over
    approved_domains:
    - availability
    - state_recovery
    target_elements:
    - TAE-A-003
    - TAE-A-005
    basis: spring.session store-type mongodb (topic C confirms)
    evidence_refs:
    - EV-A-188
  - id: CFS-A-012
    scenario: dependency or instance failure not detected by health or probe endpoints
    approved_domains:
    - failure_observability
    - traffic_eligibility
    target_elements:
    - TAE-A-009
    - TAE-A-011
    basis: management health configuration (topic G owns)
    evidence_refs:
    - EV-A-198
  classification_performed: false
```

### A.11 dependency_standards_to_load

Inventory lines 15475-15543.

```yaml
dependency_standards_to_load:
- id: mongodb
  grounding_file: grounding/dependencies/springboot-mongodb.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: Two MongoDatabaseFactory beans built with MongoClients.create, two MongoTemplate beans, MongoRepository interfaces and template writes (topic C) (EV-C-002, EV-C-003, EV-C-004, EV-C-005, EV-C-023, EV-C-036)
  evidence_refs:
  - EV-C-002
  - EV-C-003
  - EV-C-004
  - EV-C-005
  - EV-C-023
  - EV-C-036
- id: http-client
  grounding_file: grounding/dependencies/springboot-http-client.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: Three RestClient instances (publish, Legacy EG token, enriched attributes) with synchronous outbound POST calls (topic E) (EV-E-010, EV-E-011, EV-E-013, EV-E-014, EV-E-017)
  evidence_refs:
  - EV-E-010
  - EV-E-011
  - EV-E-013
  - EV-E-014
  - EV-E-017
- id: confluent-kafka
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: KafkaConsumer constructions in KafkaMessageCountService (24h, 7-day and on-demand) and the AdminClient bean in KafkaAdminConfig over SASL_SSL (topic D) (EV-D-002, EV-D-005, EV-D-011, EV-D-013, EV-D-018, EV-D-025, EV-D-029)
  evidence_refs:
  - EV-D-002
  - EV-D-005
  - EV-D-011
  - EV-D-013
  - EV-D-018
  - EV-D-025
  - EV-D-029
  operating_scenario: independent_regional_active_active
  scenario_source: approved_application_architecture_context
  scenario_rule_id: KAFKA-SCENARIO-006
  scenario_validation_status: consistent
  architecture_confirmation_required: false
- id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  evidence: 'application-context/application-architecture-context.yml runtime_expectations.jvm-runtime execution_platform: aks (EV-A-005); platform_capability_expectations.aks-istio optional (EV-A-030); scope in_scope (EV-A-004)'
  evidence_refs:
  - EV-A-004
  - EV-A-005
  - EV-A-030
  integration_status: unconfirmed_in_repository
- id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  evidence: source/build.gradle repository-owned production build (EV-A-142, EV-A-143) with Spring Boot main class (EV-A-159); topic B build and bootstrap facts (EV-B-001, EV-B-002, EV-B-023)
  evidence_refs:
  - EV-A-142
  - EV-A-143
  - EV-A-159
  - EV-B-001
  - EV-B-002
  - EV-B-023
```

### A.12 baseline_standards

Inventory lines 15547-15550.

```yaml
baseline_standards:
- id: springboot-aks-active-active-master
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  load_basis: baseline master standard for every Spring Boot active-active assessment
```

### A.13 assessment_domain_standards_to_load

Inventory lines 15554-15554.

```yaml
assessment_domain_standards_to_load: []
```

### A.14 dependency_standard_gaps

Inventory lines 15560-15613.

```yaml
dependency_standard_gaps:
- id: ibm-db2
  evidence:
  - EV-C-020
  - EV-C-101
  - EV-C-102
  - EV-C-104
  - EV-C-105
  - EV-C-106
  - EV-B-098
  - EV-A-183
  - EV-A-185
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  basis: 'Confirmed network-reached dependency without a registry entry: DriverManagerDataSource (DB2Driver, no pool) and JdbcTemplate beans with one read-only WITH ... SELECT over SQLDAT3 tables (topic C)'
  activation_condition: simsdb2.enabled=true (SIMS_DB2_ENABLED, default false); per-environment value unknown (UNC-C-005, EG-G-002)
- id: smtp-mail
  evidence:
  - EV-E-018
  - EV-E-020
  - EV-E-021
  - EV-E-041
  - EV-B-094
  - EV-G-003
  - EV-G-013
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  basis: 'Confirmed network-reached dependency without a registry entry: Boot auto-configured JavaMailSender with two HTTP-triggered send sites (OD-E-004, GAP-E-001)'
dependency_standard_gap_rule: A confirmed network-reached dependency with no registry entry gets a dependency_standard_gap (entry_missing); in-process libraries (FreeMarker, Apache POI, springdoc, Spring Security, commons-lang3) do not (K12).
dependency_standard_gap_decisions:
- candidate: spring-session-mongodb
  decision: no_gap_recorded
  basis: The session store runs on the in_scope mongodb service through the @Primary golden record template; covered by the mongodb standard as a use of MDB-INT-001 (UNC-C-002)
  evidence:
  - EV-C-071
  - EV-B-028
  - EV-A-188
- candidate: freemarker, poi-ooxml, springdoc, spring-security, commons-lang3
  decision: no_gap_recorded
  basis: In-process libraries; no network-reached dependency
  evidence:
  - EV-B-109
  - EV-B-019
  - EV-B-107
  - EV-B-062
  - EV-B-007
- candidate: microsoft-graph, azure-identity
  decision: no_gap_recorded
  basis: Declared only; no usage in source (GAP-E-002)
  evidence:
  - EV-E-042
  - EV-B-014
```

### A.15 shared_service_assessment_scope_summary

Inventory lines 14068-14168.

```yaml
shared_service_assessment_scope_summary:
  default_scope: in_scope
  categories:
    in_scope:
    - mongodb
    - confluent-kafka
    - aks-istio
    out_of_scope:
    - apim
    - appgateway-glb
    - azure-functions
    - azure-managed-redis
    - azure-sql
    - cosmosdb
    - dse-cassandra
    - eventhubs
    - keyvault
    - postgresql
    - storage-blob
    informational_only: []
    architecture_only: []
  counts:
    in_scope: 3
    out_of_scope: 11
    informational_only: 0
    architecture_only: 0
    total: 14
  production_use_by_service:
    mongodb: confirmed
    confluent-kafka: confirmed_consumer_and_admin
    aks-istio: not_observed_in_repository
    apim: not_observed
    appgateway-glb: not_observed
    azure-functions: not_observed
    azure-managed-redis: not_observed
    azure-sql: not_observed
    cosmosdb: not_observed
    dse-cassandra: not_observed
    eventhubs: not_observed
    keyvault: not_observed
    postgresql: not_observed
    storage-blob: test_configuration_only
  confirmed_services_without_registry_key:
  - name: ibm-db2
    effective_scope: not_declared_in_context
    relationship: conditional read-only JDBC datasource (simsdb2.enabled, default false)
    dependency_standard_gap_ref: ibm-db2
    evidence_refs:
    - EV-C-101
    - EV-C-105
    - EV-A-183
  - name: smtp-mail
    effective_scope: not_declared_in_context
    relationship: Boot JavaMailSender; HTTP-triggered email reports (OD-E-004)
    dependency_standard_gap_ref: smtp-mail
    evidence_refs:
    - EV-E-018
    - EV-E-020
    - EV-E-021
    - EV-A-181
  non_registry_services_observed:
  - name: IBM DB2 (SIMS)
    canonical_registry_key: none
    scope_entry: absent
    relationship: conditional JDBC datasource
    evidence_refs:
    - EV-A-183
    - EV-A-185
    - EV-A-146
  - name: SMTP mail relay
    canonical_registry_key: none
    scope_entry: absent
    relationship: JavaMailSender email reports
    evidence_refs:
    - EV-A-181
    - EV-A-182
    - EV-A-190
  - name: remote GoldenRecord publish API
    canonical_registry_key: none
    scope_entry: absent
    relationship: outbound HTTP covered by the http-client cross-cutting standard
    evidence_refs:
    - EV-A-178
    - EV-A-195
  - name: Legacy EG OAuth token and enriched attributes endpoints
    canonical_registry_key: none
    scope_entry: absent
    relationship: outbound HTTP covered by the http-client cross-cutting standard
    evidence_refs:
    - EV-A-179
    - EV-A-180
    - EV-A-196
  scope_expansion_by_repository_evidence: none (K8)
  atlas_kafka_joint_scope:
    required_in_scope_services:
    - mongodb
    - confluent-kafka
    mongodb: in_scope
    confluent-kafka: in_scope
    both_in_scope: true
  render_scope_summary: true
```

### A.16 health_probe_external_evidence_gap

Inventory lines 6045-6086.

```yaml
health_probe_external_evidence_gap:
  gap_ref: EG-G-001
  topic: Kubernetes probe and termination settings
  observation: Liveness, readiness, and startup probe paths, ports, periods, thresholds, terminationGracePeriodSeconds, and any preStop hook live in Helm or deployment artifacts that are externally owned or in the disabled deployment_configuration domain; repository files referenced by deployment workflows (source/Actionsfile/*, source/.github/workflows/*) contain no probe or termination tokens (os.walk token scan, presence only).
  evidence_needed: Rendered pod spec or Helm values per region and environment
  affects:
  - HC-G-001
  - HC-G-002
  - HC-G-005
  - HC-G-019
  - HC-G-021
  - HC-G-026
  - HC-G-028
  - HC-G-029
  - HC-G-033
  - HC-G-058
  - HC-G-059
  - HC-G-060
  - HC-G-061
  - HC-G-064
  affects_control_ids:
  - APP-AA-007
  - APP-AA-008
  - APP-AA-017
  - JVM-014
  - JVM-016
  - JVM-021
  - AKS-ISTIO-001
  - AKS-ISTIO-002
  - AKS-ISTIO-012
  - K8S-DEPLOY-001
  - K8S-DEPLOY-002
  - K8S-DEPLOY-003
  - K8S-DEPLOY-004
  - HK-011
  assessment_scope_basis: deployment_configuration and deployed_infrastructure disabled; nothing inferred
  step2_handling: probe wiring, startup budget and drain budget aspects that depend on deployed configuration stay not_assessed with this evidence gap
  related_gaps:
  - EG-G-002
  - EG-G-003
  - EG-G-004
  - EG-F-003
```

### A.17 external_configuration_resolution (summary)

Summary of selected fields; the full record is at inventory lines 11118-12128.

```yaml
external_configuration_resolution_summary:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  config_client_detected: false
  sources: []
  key_counts_by_provenance:
    repo_owned: 43
    config_server_local_equivalent: 0
    unresolved: 14
  conflicts: []
  inventory_exceptions: []
```

## Appendix B: Human SME Amendments

Step 3C recorded these amendments from the Human SME final report `.copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md` (Venkat, SMEReviewer). The original Step 2 records above stay unchanged except for the amendment markers; the plan v1.1 amendment record holds the priority and content amendments, which do not change Step 2 facts.

```yaml
step2_amendments:
- amendment_id: AMEND-2026-12-11-002
  amendment_type: finding_disposition
  source_phase: step_3c_human_sme_review
  final_report: .copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md
  final_report_sha256: a8a3b436baddbac382783b693bd9255ab6eb58fa84b36c705c218381f2e34681
  finding_id: F-007
  change_id: CHANGE-AA-007
  original_report_display_id: P1-004
  final_report_display_id: null
  original:
    finding_status: verified
    classification: resiliency
  revised:
    finding_disposition: rejected
  rationale: 'The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: ''Update''; no further reason is recorded.'
  approved_by: Venkat (SMEReviewer)
  approved_at: '2026-12-11'
- amendment_id: AMEND-2026-12-11-002
  amendment_type: finding_disposition
  source_phase: step_3c_human_sme_review
  final_report: .copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md
  final_report_sha256: a8a3b436baddbac382783b693bd9255ab6eb58fa84b36c705c218381f2e34681
  finding_id: F-009
  change_id: CHANGE-AA-009
  original_report_display_id: P0-002
  final_report_display_id: null
  original:
    finding_status: verified
    classification: resiliency
  revised:
    finding_disposition: rejected
  rationale: 'The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: ''Update''; no further reason is recorded.'
  approved_by: Venkat (SMEReviewer)
  approved_at: '2026-12-11'
- amendment_id: AMEND-2026-12-11-002
  amendment_type: finding_disposition
  source_phase: step_3c_human_sme_review
  final_report: .copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md
  final_report_sha256: a8a3b436baddbac382783b693bd9255ab6eb58fa84b36c705c218381f2e34681
  finding_id: F-010
  change_id: CHANGE-AA-010
  original_report_display_id: P0-003
  final_report_display_id: null
  original:
    finding_status: verified
    classification: resiliency
  revised:
    finding_disposition: rejected
  rationale: 'The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: ''Update''; no further reason is recorded.'
  approved_by: Venkat (SMEReviewer)
  approved_at: '2026-12-11'
- amendment_id: AMEND-2026-12-11-002
  amendment_type: finding_disposition
  source_phase: step_3c_human_sme_review
  final_report: .copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md
  final_report_sha256: a8a3b436baddbac382783b693bd9255ab6eb58fa84b36c705c218381f2e34681
  finding_id: F-012
  change_id: CHANGE-AA-012
  original_report_display_id: P1-008
  final_report_display_id: null
  original:
    finding_status: verified
    classification: resiliency
  revised:
    finding_disposition: rejected
  rationale: 'The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: ''Update''; no further reason is recorded.'
  approved_by: Venkat (SMEReviewer)
  approved_at: '2026-12-11'
- amendment_id: AMEND-2026-12-11-002
  amendment_type: finding_disposition
  source_phase: step_3c_human_sme_review
  final_report: .copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md
  final_report_sha256: a8a3b436baddbac382783b693bd9255ab6eb58fa84b36c705c218381f2e34681
  finding_id: F-013
  change_id: CHANGE-AA-013
  original_report_display_id: P0-004
  final_report_display_id: null
  original:
    finding_status: verified
    classification: resiliency
  revised:
    finding_disposition: rejected
  rationale: 'The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: ''Update''; no further reason is recorded.'
  approved_by: Venkat (SMEReviewer)
  approved_at: '2026-12-11'
- amendment_id: AMEND-2026-12-11-002
  amendment_type: finding_disposition
  source_phase: step_3c_human_sme_review
  final_report: .copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md
  final_report_sha256: a8a3b436baddbac382783b693bd9255ab6eb58fa84b36c705c218381f2e34681
  finding_id: F-014
  change_id: CHANGE-AA-014
  original_report_display_id: P1-010
  final_report_display_id: null
  original:
    finding_status: verified
    classification: resiliency
  revised:
    finding_disposition: rejected
  rationale: 'The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: ''Update''; no further reason is recorded.'
  approved_by: Venkat (SMEReviewer)
  approved_at: '2026-12-11'
- amendment_id: AMEND-2026-12-11-002
  amendment_type: finding_disposition
  source_phase: step_3c_human_sme_review
  final_report: .copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md
  final_report_sha256: a8a3b436baddbac382783b693bd9255ab6eb58fa84b36c705c218381f2e34681
  finding_id: F-016
  change_id: CHANGE-AA-016
  original_report_display_id: P1-012
  final_report_display_id: null
  original:
    finding_status: verified
    classification: resiliency
  revised:
    finding_disposition: rejected
  rationale: 'The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: ''Update''; no further reason is recorded.'
  approved_by: Venkat (SMEReviewer)
  approved_at: '2026-12-11'
- amendment_id: AMEND-2026-12-11-002
  amendment_type: finding_disposition
  source_phase: step_3c_human_sme_review
  final_report: .copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md
  final_report_sha256: a8a3b436baddbac382783b693bd9255ab6eb58fa84b36c705c218381f2e34681
  finding_id: F-019
  change_id: CHANGE-AA-019
  original_report_display_id: P0-005
  final_report_display_id: null
  original:
    finding_status: verified
    classification: resiliency
  revised:
    finding_disposition: rejected
  rationale: 'The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: ''Update''; no further reason is recorded.'
  approved_by: Venkat (SMEReviewer)
  approved_at: '2026-12-11'
```
