<!-- markdownlint-disable-file -->
# Spring Boot Assessment Review: meitem-service (Atlas Global Cluster and Independent Regional Kafka, KAFKA-SCENARIO-006)

* Authoritative Step 2 review for assessment run `meitem-service-2026-11-12-001`, evaluated against the authoritative inventory `.copilot-tracking/research/2026-11-12/meitem-service-research.md` (sha256 `45a8fc9dfee50ea441a34d7322e6563926a49d2f4ea4b7ea544d7e68ef6888fd`).
* The approved target is active-active in westus2 and westus: MongoDB Atlas Global Cluster with owningRegion zone ownership and independent regional Kafka clusters with topic mirroring (Rule 006, consistent, architecture confirmation not required). Code is assessed against the target; the current active-standby baseline is context only.
* Evaluates every control of the master standard and the seven dependency standards listed by Step 1 (mongodb, confluent-kafka, storage-blob, apim, http-client, jvm-runtime, aks-istio). No re-inventory, no source change, and no remediation priority.
* Result: 244 controls; 34 compliant, 93 non_compliant, 50 not_assessed, 67 not_applicable, 0 accepted_risk.
* Findings: 24 verified (17 critical, 6 high, 1 medium, 0 low); 18 resiliency and 6 non-resiliency. No conditional findings: the scenario is approved and consistent.
* ARCH-CONFLICT-001 (IBM Db2 SIMS and CIC writes not declared in approved context) stays open by user decision and is routed to architecture governance; scenario-specific Db2 path evaluation is not_assessed. See [Architecture Conflict Handling](#architecture-conflict-handling).
* User emphasis: see [Health and Probe Coverage Summary](#health-and-probe-coverage-summary).

## Review Metadata

```yaml
review_metadata:
  schema_version: '1.0'
  phase: assessment
  phase_order: '02'
  artifact_role: authoritative_assessment_review
  assessment_run_id: meitem-service-2026-11-12-001
  run_date: '2026-11-12'
  task_slug: meitem-service
  invocation: /02-findings runDate=2026-11-12 taskSlug=meitem-service
  review_artifact: .copilot-tracking/reviews/2026-11-12/meitem-service-research-review.md
  handoff_artifact: .copilot-tracking/reviews/handoffs/02-assessment-summary.yml
  generated_at: '2026-11-12T23:03:12Z'
  governing_prompt: prompts/02-generate-findings-from-hve-research.prompt.md
  wrapper_prompt: .github/prompts/02-findings.prompt.md
  repository_governance: .github/copilot-instructions.md
  repository_root: source
  evidence_path_convention: workspace-relative paths that include the source/ repository root, matching Step 1 evidence
  remediation_priority_assigned: false
  priority_authority: Step 3A (grounding/governance/remediation-prioritization.md)
  user_decisions_honored:
  - id: UD-001
    subject: ARCH-CONFLICT-001 (IBM Db2 SIMS and CIC not declared in approved context)
    decision: Continue with the conflict open.
    handling: Routed to architecture governance review (S2-FU-001). Scenario-specific evaluation of item-create, CIC and SIMS paths that write Db2 is not_assessed; common controls are evaluated where repository evidence is sufficient. No code finding is created for the conflict and no Db2 role is assumed.
  user_emphasis:
  - id: UE-001
    subject: Health checks and health probes
    handling: All 54 controls of the inventory health_probe_controls_for_step2 catalog are listed in the Health and Probe Coverage Summary with outcome, inventory evidence, external gap (EG-G-001, EG-G-002 and others) and linked findings, plus coverage by health aspect.
  user_emphasis_authority: User emphasis directs coverage only; it does not override evidence or governance.
```

```yaml
assessment_execution:
  inventory_artifact: .copilot-tracking/research/2026-11-12/meitem-service-research.md
  inventory_sha256: 45a8fc9dfee50ea441a34d7322e6563926a49d2f4ea4b7ea544d7e68ef6888fd
  inventory_handoff: .copilot-tracking/research/handoffs/01-inventory-summary.yml
  assessment_run_id: meitem-service-2026-11-12-001
  inventory_agent: task-researcher
  evaluator_agent: task-reviewer
  model_used: Claude Opus 5.5 (copilot)
  subagents_used: []
  re_inventory_performed: false
  researcher_invoked_during_evaluation: false
  targeted_evidence_validation_performed: true
  targeted_evidence_validation_scope: Excerpts were sliced only from files and line ranges cited by inventory evidence items, and those cited ranges were read to confirm behavior already recorded by the inventory. Two single-line test-configuration excerpts were redacted. No dependency detection, module discovery, or repository mapping was performed.
  framework_verification: 'S2-FWV-001: Spring Boot configuration metadata and ProbesCondition class constants were read from cached 3.2.0 and 3.4.12 jars in the local Maven cache to verify the probe, health, Prometheus and shutdown key facts relied on here; this is framework semantics, not repository evidence.'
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
  - id: storage-blob
    grounding_file: grounding/dependencies/springboot-storage-blob.md
    class: dependency_standard
  - id: apim
    grounding_file: grounding/dependencies/springboot-apim.md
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
  approved_design_contracts_read:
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
    application-context/designs/Atlas-design.md: 3bed1d14782e811345e97910041ace2c21aab28f851d2bc0dce024df5d1efa7a
    application-context/designs/Kafka-design.md: d5d748d9897b25a7d264ce3d1fb00a8a78c81ddbe428f8272287b6e8adccb02a
    application-context/designs/Processing-design.md: 3f6ed42ddf53d924fca6777ab8ed5f254ff3c5dacc9a88611a9d5685de471e32
  source_snapshot_check:
    method: SHA256 over LF-joined lines '<UPPERHEX sha256 of file bytes>  <path relative to source/ with forward slashes>' sorted by relpath.upper(), no trailing LF; all files under source/ except directories named .git, build, .gradle, target, out, node_modules ('bin' not excluded)
    before_evaluation:
      manifest_sha256: 6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      file_count: 2131
      total_bytes: 67781629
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
  fingerprint: sha256 of the exact UTF-8 excerpt (fingerprint_scope exact_excerpt), or of the redacted excerpt (fingerprint_scope redacted_excerpt) for the two test-configuration credential lines
  line_ranges: Taken from the Step 1 evidence item without change, re-sliced from the assessed snapshot bytes split on LF (status exact); advisory navigation metadata only (line_numbers_authoritative false)
  redaction: EV-F-022-01 replaces an AccountKey value and EV-F-022-02 replaces a SAS query string including its signature before hashing; every other item is an exact excerpt with redaction_applied false.
  evidence_origin: repository_owned on every item; no config_server_local_equivalent evidence exists (no external configuration source declared)
  context_evidence: Approved architecture context and design contracts are cited by inventory evidence ID in rationale and risk text only; they are never copied into repository_evidence.
  immutability: Immutable authoritative input for Steps 3A and 3B
```

### Standards Loaded

| Standard | Grounding file | Version | Activation route | Signal | Mode | Controls |
|----------|----------------|---------|------------------|--------|------|----------|
| master | `grounding/master/springboot-aks-active-active-master.md` | 4.0.0 | baseline_master | not_applicable | full | 86 |
| mongodb | `grounding/dependencies/springboot-mongodb.md` | 1.1.0 | production_dependency | production_code_evidence | full | 21 |
| confluent-kafka | `grounding/dependencies/springboot-confluent-kafka.md` | 3.2.0 | production_dependency | production_code_evidence | full | 47 |
| storage-blob | `grounding/dependencies/springboot-storage-blob.md` | 2.2.0 | production_dependency | production_code_evidence | full | 20 |
| apim | `grounding/dependencies/springboot-apim.md` | 2.2.0 | production_dependency | production_code_evidence | full | 18 |
| http-client | `grounding/dependencies/springboot-http-client.md` | 2.2.0 | production_dependency | production_code_evidence | full | 12 |
| jvm-runtime | `grounding/dependencies/jvm-runtime-resiliency.md` | 1.1.0 | production_dependency | production_code_evidence | full | 22 |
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
- id: storage-blob
  standard_id: storage-blob
  class: dependency_standard
  grounding_file: grounding/dependencies/springboot-storage-blob.md
  version: 2.2.0
  version_basis: front matter has no version key; schema_version recorded
  sha256: 625afbf09169876522c17d7fd4f185df4fda00a6b76effe4ae4473ce22cf7020
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  controls_evaluated: 20
  catalog_basis: front matter controls
- id: apim
  standard_id: apim
  class: dependency_standard
  grounding_file: grounding/dependencies/springboot-apim.md
  version: 2.2.0
  version_basis: front matter has no version key; schema_version recorded
  sha256: 2cd4acc400ae37880fa30f8ebb8b7d851084f319bcd9c721486033823e2a5eca
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  controls_evaluated: 18
  catalog_basis: front matter controls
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
  activation_signal: production_code_evidence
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
standards_not_loaded_note: Only the baseline master and the Step 1 Dependency Standards to Load were loaded. ibm-db2, togglz-mongodb-feature-flags, liquibase-mongodb and graphql have no registry entry (dependency_standard_gaps); no substitute standard was loaded. appgateway-glb was not activated by Step 1 and was not loaded.
```

## Operating Model and Scenario Evaluation

Step 1 resolved KAFKA-SCENARIO-006 (independent_regional_active_active, approved application context 1.0.0, consistent) and a consistent Atlas Global Cluster pairing with both mongodb and confluent-kafka in scope. Neither is recalculated here. Common Kafka controls, the active-active family and the three joint controls were evaluated; KAFKA-AS, KAFKA-DI and KAFKA-DSE-AA controls and KAFKA-AA-005 and MONGO-012 are not_applicable. The approved Atlas, Kafka and Processing design contracts (#contract rows cited as EV-A evidence) establish target requirements; repository contradictions of those rows are findings, and missing deployed topology is an evidence gap.

Kafka use is producer-only: one Optiva topic is published after item creation. The bulk-upload consumer and bulk producer are dormant because meitem.kafka.consumer.auto.start is not set in repository configuration, so consumer-dependent controls are not_assessed (DORMANT) and their latent behavior is recorded as S2-OBS-001.

| Control | Title | Status | Findings |
|---------|-------|--------|----------|
| KAFKA-001 | Bootstrap, schema, and registry endpoints are deployment-injected for the selected Kafka scenario | compliant | none |
| KAFKA-002 | Producer durability settings are explicit and approved | non_compliant | F-012 |
| KAFKA-003 | Consumers are idempotent and tolerate replay and rebalance | not_assessed (DORMANT) | none |
| KAFKA-004 | Offset commit aligns with business transaction completion | not_assessed (DORMANT) | none |
| KAFKA-005 | Timeouts, reconnect, and backoff settings are bounded | compliant | none |
| KAFKA-006 | Poison records have finite handling and quarantine | not_assessed (DORMANT) | none |
| KAFKA-007 | Critical client and processor state has scenario-aware readiness and telemetry behavior | non_compliant | F-015 |
| KAFKA-008 | Tests cover duplicate, replay, rebalance, broker loss, schema failure, recovery, and the selected operating scenario | non_compliant | F-017 |
| KAFKA-009 | Selected Kafka operating scenario is explicit and evidence-backed | compliant | none |
| KAFKA-010 | Kafka processing role aligns with authoritative state ownership | not_assessed (DORMANT) | none |
| KAFKA-011 | Topic, key, schema, group, and event identity are portable across regions | non_compliant | F-013 |
| KAFKA-012 | Scenario and regional role changes do not require rebuilding the application | compliant | none |
| KAFKA-AA-001 | Regional clients use their local independent Kafka cluster | compliant | none |
| KAFKA-AA-002 | Cross-cluster duplicate processing is safe | not_assessed (DORMANT) | none |
| KAFKA-AA-003 | Ordering assumptions are scoped explicitly | non_compliant | F-013 |
| KAFKA-AA-004 | Regional production and consumption remain locally autonomous | compliant | none |
| KAFKA-AA-005 | Kafka replay and Cosmos multi-write behavior are jointly safe | not_applicable | none |
| KAFKA-AA-006 | Active-active tests exercise both independent clusters | non_compliant | F-017 |
| KAFKA-AA-007 | Active-active topic availability exists in both regions | not_assessed (KINF) | none |
| KAFKA-AA-008 | Regional failover does not depend on manual topic recreation | not_assessed (KINF) | none |
| KAFKA-ATLAS-001 | Atlas completion and Kafka progress have an approved recovery boundary | not_assessed (DORMANT) | none |
| KAFKA-ATLAS-002 | Regional topic ownership and mirroring preserve writable paths and lineage | non_compliant | F-013 |
| KAFKA-ATLAS-003 | Joint recovery tests cover Atlas elections and independent Kafka clusters | non_compliant | F-017 |
| MONGO-008 | Non-idempotent writes carry stable business identity | non_compliant | F-011 |
| MONGO-009 | Multi-document consistency is explicit and variant-aware | non_compliant | F-009 |
| MONGO-010 | Optimistic concurrency and conflict behavior are defined | non_compliant | F-019 |
| MONGO-011 | Shard key and unique constraints support the regional write model | non_compliant | F-008 |
| MONGO-013 | Change streams and tailing are resumable and region-safe | non_compliant | F-007 |
| MONGO-014 | Critical MongoDB failure affects readiness but not liveness | non_compliant | F-005 |
| APP-WORKLOAD-001 | Workload failover model matches its execution model | non_compliant | F-007 |
| APP-WORKLOAD-002 | Single-active workload activation is fail-safe | not_applicable | none |
| APP-SCHED-001 | Scheduled work uses distributed ownership | non_compliant | F-007 |
| AKS-ISTIO-005 | Workload execution model determines regional failover behavior | non_compliant | F-007 |
| AKS-ISTIO-006 | Single-active workloads prevent split-brain execution | not_applicable | none |

## Architecture Conflict Handling

ARCH-CONFLICT-001 records that production code writes IBM Db2 SIMS tables and allocates CIC values from Db2, while the approved context declares MongoDB as the only authoritative state and no Db2 dependency. By user decision the conflict stays open. Step 2 creates no finding for the conflict, does not assume a Db2 role, keeps the Kafka scenario (no policy predicate covers Db2), and evaluates common controls where repository evidence suffices. The Db2-specific parts below are not_assessed and routed to architecture governance (S2-FU-001); IBM Db2 also has no registry standard (S2-FU-002).

| Control | Sub-criterion not assessed | Basis |
|---------|----------------------------|-------|
| APP-AA-004 | Db2 query timeouts | IBM Db2 has no registry standard (dependency_standard_gaps ibm-db2) and its role is under ARCH-CONFLICT-001. |
| APP-AA-011 | CIC allocation and SIMS writes on retry | Item-create, CIC and SIMS paths that write IBM Db2 are scenario-specific under ARCH-CONFLICT-001. |
| APP-DB-003 | Db2 and MongoDB item-create writes | Cross-store Db2 plus MongoDB create, compensation and SIMS paths are scenario-specific under ARCH-CONFLICT-001 (EV-C-042, EV-C-043); routed to architecture governance. |
| MONGO-008 | CIC identity | CIC allocation from Db2 is scenario-specific under ARCH-CONFLICT-001. |
| MONGO-009 | Db2 plus MongoDB create flows | Scenario-specific under ARCH-CONFLICT-001. |
| MONGO-011 | cross-region uniqueness of CIC | CIC is issued from Db2 (scenario-specific under ARCH-CONFLICT-001). |

## Health and Probe Coverage Summary

All 54 controls of the inventory health_probe_controls_for_step2 catalog are listed with outcome, inventory evidence, external gap and linked findings. The 11 appgateway-glb rows are not_applicable because Step 1 did not activate that standard. Detailed rationale and sub-criteria are in the control records under 1.4. Deployed Helm and AKS probe settings are externally owned and appear only as evidence gaps (EG-G-001), never as findings.

| Control | Aspect | Status | Evidence | External gap | Findings |
|---------|--------|--------|----------|--------------|----------|
| APP-AA-007 | readiness | non_compliant | EV-G-019, EV-G-040, EV-G-041, EV-G-038 | EG-G-001 | F-005 |
| APP-AA-008 | liveness | compliant | EV-G-019, EV-G-015 | EG-G-001 | none |
| APP-AA-009 | aggregate_health | not_assessed (HLT) | EV-G-035, EV-G-040, EV-G-041, EV-G-047, EV-G-016 | EG-G-007, EG-G-008, EG-G-002 | none |
| APP-AA-013 | startup | not_assessed (STU) | EV-G-037, EV-G-038, EV-G-027, EV-G-033 | EG-C-005, EG-G-008, EG-G-005 | none |
| APP-AA-017 | shutdown_drain | non_compliant | EV-G-014, EV-G-019, EV-G-053, EV-G-054, EV-G-056 | EG-G-001, EG-F-004 | F-006 |
| APP-AA-018 | aggregate_health | non_compliant | EV-G-036, EV-G-055 | none | F-017 |
| APP-DISC-002 | readiness | not_applicable | none | none | none |
| APP-ACT-001 | exposure_security | compliant | EV-G-015, EV-G-021, EV-G-023 | EG-G-004 | none |
| APP-ACT-002 | exposure_security | not_applicable | EV-G-044, EV-G-045, EV-G-046, EV-G-048, EV-G-024, EV-G-025 | EG-G-005, EG-G-002 | none |
| APP-ACT-003 | exposure_security | non_compliant | EV-G-016, EV-G-035 | none | F-021 |
| APP-HTTP-001 | dependency_health | non_compliant | EV-G-047, EV-G-042 | EG-G-002 | F-004 |
| APP-HTTP-005 | traffic_eligibility | compliant | EV-G-019, EV-G-015 | none | none |
| APP-HEALTH-001 | readiness | not_applicable | EV-G-019 | none | none |
| APP-HEALTH-002 | dependency_health | not_applicable | none | none | none |
| APP-OBS-002 | health_observability | non_compliant | none | none | F-015 |
| APP-PROC-001 | aggregate_health | not_applicable | EV-G-012 | EG-B-005 | none |
| JVM-010 | shutdown_drain | non_compliant | EV-G-053, EV-G-054 | none | F-004 |
| JVM-014 | startup | not_assessed (PRB) | EV-G-037, EV-G-043 | EG-G-001 | none |
| JVM-015 | shutdown_drain | not_assessed (DIS) | EV-G-014, EV-G-043 | EG-B-005 | none |
| JVM-016 | shutdown_drain | non_compliant | EV-G-019, EV-G-014, EV-G-056 | EG-G-001 | F-006 |
| JVM-017 | shutdown_drain | non_compliant | EV-G-053, EV-G-054 | none | F-006 |
| JVM-018 | shutdown_drain | not_applicable | none | none | none |
| JVM-019 | shutdown_drain | non_compliant | none | none | F-006 |
| JVM-020 | health_observability | non_compliant | EV-G-015, EV-G-005, EV-G-006, EV-G-022 | none | F-021 |
| JVM-021 | shutdown_drain | not_assessed (PRB) | EV-G-053, EV-G-027 | EG-G-001, EG-F-004 | none |
| JVM-022 | shutdown_drain | not_applicable | EV-G-036 | none | none |
| AKS-ISTIO-001 | readiness | non_compliant | EV-G-019, EV-G-015, EV-G-014 | EG-G-001 | F-005 |
| AKS-ISTIO-002 | startup | compliant | EV-G-037, EV-G-038 | EG-G-001 | none |
| AKS-ISTIO-003 | aggregate_health | non_compliant | EV-G-035, EV-G-040, EV-G-041 | none | F-005 |
| AKS-ISTIO-004 | aggregate_health | not_applicable | EV-G-012 | EG-A-006 | none |
| AKS-ISTIO-011 | shutdown_drain | not_assessed (INT) | none | EG-A-006 | none |
| AKS-ISTIO-012 | shutdown_drain | non_compliant | EV-G-014, EV-G-053, EV-G-019 | EG-G-001 | F-006 |
| AKS-ISTIO-013 | health_observability | non_compliant | EV-G-022 | none | F-016 |
| AKS-ISTIO-014 | health_observability | non_compliant | none | none | F-015 |
| AKS-ISTIO-018 | shutdown_drain | non_compliant | EV-G-036 | none | F-017 |
| MONGO-014 | dependency_health | non_compliant | EV-G-040, EV-G-041, EV-G-039, EV-G-019 | EG-G-007 | F-005 |
| KAFKA-007 | dependency_health | non_compliant | EV-G-019 | none | F-015 |
| KAFKA-AA-004 | dependency_health | compliant | EV-G-019 | EG-D-001 | none |
| KAFKA-DI-011 | health_observability | not_applicable | none | none | none |
| BLOB-005 | dependency_health | compliant | EV-G-019 | none | none |
| APIM-007 | dependency_health | compliant | EV-G-019 | none | none |
| HTTP-002 | aggregate_health | non_compliant | EV-G-047 | EG-G-002 | F-004 |
| HTTP-009 | dependency_health | not_applicable | EV-G-019 | none | none |
| GLB-001 | readiness | not_applicable (standard_not_activated) | EV-G-019, EV-G-015, EV-G-014 | EG-G-004 | none |
| GLB-002 | readiness | not_applicable (standard_not_activated) | EV-G-019, EV-G-040 | EG-G-004 | none |
| GLB-003 | liveness | not_applicable (standard_not_activated) | EV-G-019 | EG-G-004 | none |
| GLB-004 | aggregate_health | not_applicable (standard_not_activated) | EV-G-035, EV-G-047, EV-G-016 | EG-G-004 | none |
| GLB-007 | shutdown_drain | not_applicable (standard_not_activated) | EV-G-014, EV-G-019, EV-G-053 | EG-G-004 | none |
| GLB-008 | traffic_eligibility | not_applicable (standard_not_activated) | EV-G-036 | EG-G-004 | none |
| GLB-009 | startup | not_applicable (standard_not_activated) | EV-G-037 | EG-G-004 | none |
| GLB-011 | shutdown_drain | not_applicable (standard_not_activated) | none | EG-G-004 | none |
| GLB-012 | exposure_security | not_applicable (standard_not_activated) | EV-G-015, EV-G-044, EV-G-045, EV-G-016 | EG-G-004 | none |
| GLB-017 | traffic_eligibility | not_applicable (standard_not_activated) | EV-G-015, EV-G-014, EV-G-020 | EG-G-004 | none |
| GLB-018 | health_observability | not_applicable (standard_not_activated) | none | EG-G-004 | none |

### Coverage by Health Aspect

| Aspect | Result | Controls | Findings |
|--------|--------|----------|----------|
| liveness group | Liveness group contains only livenessState (library default; no group include key). No dependency participates; the /health/jdbc controller is outside every probe group. Compliant at repository level; the deployed liveness path is external (EG-G-001). | APP-AA-008, AKS-ISTIO-001 | none |
| readiness group and dependency participation | Readiness group contains only readinessState. The mongo contributor (mongoTemplate and mongoTemplateSecondary) participates only in aggregate health; db and diskSpace are disabled; no Kafka, Blob, APIM or HTTP contributor exists. The approved Atlas contract requires readiness to follow MongoDB server selection, so readiness stays UP on MongoDB loss. | APP-AA-007, MONGO-014, AKS-ISTIO-001, AKS-ISTIO-003, APP-HTTP-005, HTTP-009, BLOB-005, APIM-007, KAFKA-007, KAFKA-AA-004, APP-HEALTH-001 | F-005 |
| startup | No startup group exists (Boot defines none). DB2HealthCheck logs and continues; the Liquibase MongoDB connection opened at bean creation has unresolved outage behavior. Startup probe budget is external. | APP-AA-013, AKS-ISTIO-002, JVM-014 | none |
| shutdown and readiness withdrawal | Framework publishes REFUSING_TRAFFIC at context close, but server.shutdown is absent so the 3.3.x default immediate applies (medium confidence), the @Async executor is not drained, the static pool is never shut down and accepted bulk uploads live only in memory. threadPoolExecutor can wait 600 s against a 30 s phase; termination grace is external. | APP-AA-017, JVM-016, JVM-017, JVM-019, AKS-ISTIO-012, JVM-021, JVM-015 | F-006 |
| management endpoint exposure and authentication | health, info, prometheus and metrics are exposed under /item/management on port 8080; no sensitive endpoint is exposed. Neither security chain requires authentication on management paths; the deployed chain (SECURITY_ENABLED) and the JwtTokenFilter exclusion list are external. | APP-ACT-001, APP-ACT-002, APP-API-001 | none |
| unbound health keys | management.health.show-details and management.health.status.http-mapping are not Boot properties (verified in 3.2.0 and 3.4.12 metadata), so show-details is never and DOWN and OUT_OF_SERVICE map to 503 by default; the declared UNKNOWN 400 and DOWN 500 never apply. Probes are enabled through the deprecated but still-read alias. | APP-CONF-013, APP-ACT-003 | F-023, F-021 |
| custom /health/jdbc endpoint | A business REST endpoint, not an actuator contributor or probe group member; it borrows a Db2 connection with isValid(2) bounded by an unresolved Hikari timeout and returns the SQLException message in its 500 body to unauthenticated callers. Db2 readiness participation depends on the Db2 role under ARCH-CONFLICT-001. | APP-ACT-003, APP-AA-009, APP-AA-008 | F-021 |
| probe-path coupling | JwtTokenFilter runs on probe paths unless VALIDATION_EXCLUSION_URLS excludes them (EG-G-002) and then evaluates a Togglz feature on the secondary MongoDB client; blocking work on shared pools affects request threads that also serve probes. | APP-AA-009, APP-HTTP-001, HTTP-002 | F-004 |
| health observability | No throughput, backlog, last-run or failure metric exists for publication, bulk uploads, scheduled jobs or the change stream, so health stays UP when processing stops; telemetry has no region identity. | APP-OBS-002, AKS-ISTIO-014, AKS-ISTIO-013, JVM-020 | F-015, F-016, F-021 |
| health tests | HealthCheckControllerTest is a Mockito unit test of /health/jdbc (3 tests). No test touches actuator, availability state, probe groups or shutdown. | APP-AA-018, AKS-ISTIO-018, JVM-022 | F-017 |

### Effective Probe and Shutdown Behavior

```yaml
effective_probe_behavior:
  record_id: S2-HEALTH-001
  framework_version: Spring Boot 3.3.4 plugin with spring-boot-actuator-autoconfigure 3.3.11 pinned (EV-G-001, EV-G-004); resolved version unresolved (UNC-G-001); key facts verified in 3.2.0 and 3.4.12 metadata (S2-FWV-001)
  endpoints:
    context_path: /item
    base_path: /management
    port: 8080 (management.server.port not set)
    exposed:
    - health
    - info
    - prometheus
    - metrics
    aggregate_health_path: /item/management/health
    liveness_probe_path: /item/management/health/liveness
    readiness_probe_path: /item/management/health/readiness
    startup_group: absent
    main_port_additional_paths: absent (probes add-additional-paths default false)
    custom_health_endpoint: /item/health/jdbc (business controller, Db2)
  probes_enabled: 'true: management.health.probes.enabled (deprecated alias) is read by the ProbesCondition in 3.2.0 and 3.4.12 (S2-FWV-001)'
  liveness_group_members:
  - livenessState
  readiness_group_members:
  - readinessState
  aggregate_health_contributors:
  - ping
  - livenessState
  - readinessState
  - mongo (mongoTemplate, mongoTemplateSecondary)
  - ssl (unknown for 3.3.x, UNC-G-004)
  disabled_contributors:
  - db (management.health.db.enabled false)
  - diskSpace (management.health.diskspace.enabled false)
  no_contributor:
  - Kafka
  - Azure Blob Storage
  - APIM and DCAT
  - HTTP dependencies
  - Togglz
  - mail (no JavaMailSender in production)
  custom_health_indicators: none
  availability_events_published_by_application: none
  show_details_effective: never (declared always under the unbound management.health prefix)
  status_http_mapping_effective: 'framework default: DOWN and OUT_OF_SERVICE 503, others 200 (declared mapping under management.health never binds)'
  shutdown:
    server.shutdown: immediate (3.3.x default; key not set; medium confidence)
    spring.lifecycle.timeout-per-shutdown-phase: 30s (default; key not set)
    readiness_on_shutdown: REFUSING_TRAFFIC when the web application context starts closing (framework behavior, LM-G-022)
    executor_drain: threadPoolExecutor waits up to 600 s; default @Async executor not a bean and not drained; static item-list pool never shut down
    kafka_producer: DefaultKafkaProducerFactory closes as a lifecycle bean; queued @Async publishes are not awaited (UNC-D-003)
    scheduled_jobs_and_change_stream: no shutdown check; change-stream container is a lifecycle bean on an unmanaged single-thread executor
  security_on_probe_paths:
    spring_security: no authentication rule on /item/management under either chain (EV-G-044, EV-G-045)
    jwt_token_filter: runs on every path not in VALIDATION_EXCLUSION_URLS (EG-G-002); evaluates a Togglz feature backed by the secondary MongoDB client
    forbidden_urls: FORBIDDEN_URLS default empty (EG-G-006)
  repository_probe_definitions: none (no repository-owned Kubernetes manifest, Helm chart, Kustomize overlay or Dockerfile HEALTHCHECK in enabled domains)
  health_tests: HealthCheckControllerTest (Mockito, /health/jdbc) only
  external_evidence_required:
  - EG-G-001 deployed liveness, readiness and startup probes, terminationGracePeriodSeconds and preStop per region
  - EG-G-002 VALIDATION_EXCLUSION_URLS value (JwtTokenFilter and Togglz lookup on probe paths)
  - EG-G-004 gateway and APIM health probe targets
  - EG-G-005 SECURITY_ENABLED per environment
  - EG-G-007 MongoDB driver timeouts bounding the mongo contributor
  - EG-G-008 Db2 pool timeout bounding /health/jdbc
```

```yaml
health_probe_coverage:
- control_id: APP-AA-007
  standard: master
  health_aspect: readiness
  title: Critical regional dependency failure affects readiness
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-005
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-040
  - EV-G-041
  - EV-G-038
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: deployed readiness probe path
    status: not_assessed
- control_id: APP-AA-008
  standard: master
  health_aspect: liveness
  title: Liveness excludes external dependencies
  severity: critical
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-015
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: deployed liveness probe path
    status: not_assessed
- control_id: APP-AA-009
  standard: master
  health_aspect: aggregate_health
  title: Health checks are bounded and representative
  severity: high
  status: not_assessed
  reason_code: HLT
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-035
  - EV-G-040
  - EV-G-041
  - EV-G-047
  - EV-G-016
  external_gaps:
  - EG-G-007
  - EG-G-008
  - EG-G-002
  sub_criteria_status: []
- control_id: APP-AA-013
  standard: master
  health_aspect: startup
  title: Startup tolerates temporary dependency unavailability
  severity: high
  status: not_assessed
  reason_code: STU
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-037
  - EV-G-038
  - EV-G-027
  - EV-G-033
  external_gaps:
  - EG-C-005
  - EG-G-008
  - EG-G-005
  sub_criteria_status: []
- control_id: APP-AA-017
  standard: master
  health_aspect: shutdown_drain
  title: Graceful shutdown and traffic draining are implemented
  severity: high
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-006
  inventory_evidence_refs:
  - EV-G-014
  - EV-G-019
  - EV-G-053
  - EV-G-054
  - EV-G-056
  external_gaps:
  - EG-G-001
  - EG-F-004
  sub_criteria_status:
  - sub_criterion: terminationGracePeriodSeconds and preStop
    status: not_assessed
  - sub_criterion: readiness withdrawal at context close
    status: compliant
- control_id: APP-AA-018
  standard: master
  health_aspect: aggregate_health
  title: Failure behavior is tested
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-017
  inventory_evidence_refs:
  - EV-G-036
  - EV-G-055
  external_gaps: []
  sub_criteria_status: []
- control_id: APP-DISC-002
  standard: master
  health_aspect: readiness
  title: Critical discovery state participates in readiness
  severity: high
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps: []
  sub_criteria_status: []
- control_id: APP-ACT-001
  standard: master
  health_aspect: exposure_security
  title: Actuator exposure is minimized
  severity: high
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-021
  - EV-G-023
  external_gaps:
  - EG-G-004
  sub_criteria_status:
  - sub_criterion: network isolation of /item/management
    status: not_assessed
- control_id: APP-ACT-002
  standard: master
  health_aspect: exposure_security
  title: Sensitive Actuator endpoints are protected
  severity: critical
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-044
  - EV-G-045
  - EV-G-046
  - EV-G-048
  - EV-G-024
  - EV-G-025
  external_gaps:
  - EG-G-005
  - EG-G-002
  sub_criteria_status: []
- control_id: APP-ACT-003
  standard: master
  health_aspect: exposure_security
  title: Health details avoid sensitive disclosure
  severity: medium
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-021
  inventory_evidence_refs:
  - EV-G-016
  - EV-G-035
  external_gaps: []
  sub_criteria_status: []
- control_id: APP-HTTP-001
  standard: master
  health_aspect: dependency_health
  title: Blocking dependency and SDK calls are isolated
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-004
  inventory_evidence_refs:
  - EV-G-047
  - EV-G-042
  external_gaps:
  - EG-G-002
  sub_criteria_status: []
- control_id: APP-HTTP-005
  standard: master
  health_aspect: traffic_eligibility
  title: Shared global dependency failure does not drain all regions
  severity: high
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-015
  external_gaps: []
  sub_criteria_status: []
- control_id: APP-HEALTH-001
  standard: master
  health_aspect: readiness
  title: Health contributor identifiers are verified
  severity: high
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  external_gaps: []
  sub_criteria_status: []
- control_id: APP-HEALTH-002
  standard: master
  health_aspect: dependency_health
  title: Health state updates after recovery
  severity: high
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps: []
  sub_criteria_status: []
- control_id: APP-OBS-002
  standard: master
  health_aspect: health_observability
  title: Business throughput and stuck work are observable
  severity: high
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-015
  inventory_evidence_refs: []
  external_gaps: []
  sub_criteria_status: []
- control_id: APP-PROC-001
  standard: master
  health_aspect: aggregate_health
  title: Required companion processes participate in health and lifecycle
  severity: high
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-012
  external_gaps:
  - EG-B-005
  sub_criteria_status: []
- control_id: JVM-010
  standard: jvm-runtime
  health_aspect: shutdown_drain
  title: Thread and executor bounds
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-004
  inventory_evidence_refs:
  - EV-G-053
  - EV-G-054
  external_gaps: []
  sub_criteria_status: []
- control_id: JVM-014
  standard: jvm-runtime
  health_aspect: startup
  title: Safepoints, JIT, and startup
  severity: medium
  status: not_assessed
  reason_code: PRB
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-037
  - EV-G-043
  external_gaps:
  - EG-G-001
  sub_criteria_status: []
- control_id: JVM-015
  standard: jvm-runtime
  health_aspect: shutdown_drain
  title: Graceful shutdown signal handling
  severity: critical
  status: not_assessed
  reason_code: DIS
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-014
  - EV-G-043
  external_gaps:
  - EG-B-005
  sub_criteria_status: []
- control_id: JVM-016
  standard: jvm-runtime
  health_aspect: shutdown_drain
  title: Readiness withdrawal and request draining
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-006
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-014
  - EV-G-056
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: readiness withdrawal at context close
    status: compliant
  - sub_criterion: application budget versus platform termination budget
    status: not_assessed
- control_id: JVM-017
  standard: jvm-runtime
  health_aspect: shutdown_drain
  title: Background work and messaging shutdown
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-006
  inventory_evidence_refs:
  - EV-G-053
  - EV-G-054
  external_gaps: []
  sub_criteria_status: []
- control_id: JVM-018
  standard: jvm-runtime
  health_aspect: shutdown_drain
  title: Shutdown hooks and lifecycle ownership
  severity: high
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps: []
  sub_criteria_status: []
- control_id: JVM-019
  standard: jvm-runtime
  health_aspect: shutdown_drain
  title: Forced termination and recovery
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-006
  inventory_evidence_refs: []
  external_gaps: []
  sub_criteria_status: []
- control_id: JVM-020
  standard: jvm-runtime
  health_aspect: health_observability
  title: Runtime observability baseline
  severity: high
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-021
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-005
  - EV-G-006
  - EV-G-022
  external_gaps: []
  sub_criteria_status:
  - sub_criterion: baseline runtime signals
    status: compliant
- control_id: JVM-021
  standard: jvm-runtime
  health_aspect: shutdown_drain
  title: Resource limits and coordinated budgets
  severity: critical
  status: not_assessed
  reason_code: PRB
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-053
  - EV-G-027
  external_gaps:
  - EG-G-001
  - EG-F-004
  sub_criteria_status: []
- control_id: JVM-022
  standard: jvm-runtime
  health_aspect: shutdown_drain
  title: Validation requirements for runtime changes
  severity: high
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-036
  external_gaps: []
  sub_criteria_status: []
- control_id: AKS-ISTIO-001
  standard: aks-istio
  health_aspect: readiness
  title: Readiness and liveness responsibilities are separated
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-005
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-015
  - EV-G-014
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: external dependency excluded from liveness
    status: compliant
  - sub_criterion: probe manifests
    status: not_assessed
- control_id: AKS-ISTIO-002
  standard: aks-istio
  health_aspect: startup
  title: Startup behavior is explicitly modeled
  severity: high
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-037
  - EV-G-038
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: startupProbe definition
    status: not_assessed
- control_id: AKS-ISTIO-003
  standard: aks-istio
  health_aspect: aggregate_health
  title: Health checks represent the actual serving path
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-005
  inventory_evidence_refs:
  - EV-G-035
  - EV-G-040
  - EV-G-041
  external_gaps: []
  sub_criteria_status: []
- control_id: AKS-ISTIO-004
  standard: aks-istio
  health_aspect: aggregate_health
  title: Required companion processes participate in health and lifecycle
  severity: high
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-012
  external_gaps:
  - EG-A-006
  sub_criteria_status: []
- control_id: AKS-ISTIO-011
  standard: aks-istio
  health_aspect: shutdown_drain
  title: Sidecar startup and shutdown dependencies are validated
  severity: high
  status: not_assessed
  reason_code: INT
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-A-006
  sub_criteria_status: []
- control_id: AKS-ISTIO-012
  standard: aks-istio
  health_aspect: shutdown_drain
  title: Graceful shutdown drains traffic and completes bounded in-flight work
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-006
  inventory_evidence_refs:
  - EV-G-014
  - EV-G-053
  - EV-G-019
  external_gaps:
  - EG-G-001
  sub_criteria_status:
  - sub_criterion: preStop and terminationGracePeriodSeconds
    status: not_assessed
- control_id: AKS-ISTIO-013
  standard: aks-istio
  health_aspect: health_observability
  title: Regional identity and routing outcomes are observable
  severity: medium
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-016
  inventory_evidence_refs:
  - EV-G-022
  external_gaps: []
  sub_criteria_status: []
- control_id: AKS-ISTIO-014
  standard: aks-istio
  health_aspect: health_observability
  title: Business throughput and stuck-work conditions are observable
  severity: high
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-015
  inventory_evidence_refs: []
  external_gaps: []
  sub_criteria_status: []
- control_id: AKS-ISTIO-018
  standard: aks-istio
  health_aspect: shutdown_drain
  title: Fault tests cover proxy, dependency, pod, and ownership transitions
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-017
  inventory_evidence_refs:
  - EV-G-036
  external_gaps: []
  sub_criteria_status: []
- control_id: MONGO-014
  standard: mongodb
  health_aspect: dependency_health
  title: Critical MongoDB failure affects readiness but not liveness
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-005
  inventory_evidence_refs:
  - EV-G-040
  - EV-G-041
  - EV-G-039
  - EV-G-019
  external_gaps:
  - EG-G-007
  sub_criteria_status:
  - sub_criterion: MongoDB excluded from liveness
    status: compliant
  - sub_criterion: health check bounded
    status: not_assessed
- control_id: KAFKA-007
  standard: confluent-kafka
  health_aspect: dependency_health
  title: Critical client and processor state has scenario-aware readiness and telemetry behavior
  severity: high
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-015
  inventory_evidence_refs:
  - EV-G-019
  external_gaps: []
  sub_criteria_status:
  - sub_criterion: scenario-aware readiness
    status: compliant
- control_id: KAFKA-AA-004
  standard: confluent-kafka
  health_aspect: dependency_health
  title: Regional production and consumption remain locally autonomous
  severity: critical
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  external_gaps:
  - EG-D-001
  sub_criteria_status: []
- control_id: KAFKA-DI-011
  standard: confluent-kafka
  health_aspect: health_observability
  title: Health and telemetry reflect processing rather than database state
  severity: critical
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps: []
  sub_criteria_status: []
- control_id: BLOB-005
  standard: storage-blob
  health_aspect: dependency_health
  title: Critical storage failure affects readiness only when service cannot operate
  severity: high
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  external_gaps: []
  sub_criteria_status: []
- control_id: APIM-007
  standard: apim
  health_aspect: dependency_health
  title: Critical upstream loss affects readiness only when no degraded mode exists
  severity: high
  status: compliant
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  external_gaps: []
  sub_criteria_status: []
- control_id: HTTP-002
  standard: http-client
  health_aspect: aggregate_health
  title: Blocking work is isolated
  severity: critical
  status: non_compliant
  reason_code: not_applicable
  finding_ids:
  - F-004
  inventory_evidence_refs:
  - EV-G-047
  external_gaps:
  - EG-G-002
  sub_criteria_status: []
- control_id: HTTP-009
  standard: http-client
  health_aspect: dependency_health
  title: Shared dependencies are not blindly added to readiness
  severity: high
  status: not_applicable
  reason_code: not_applicable
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  external_gaps: []
  sub_criteria_status: []
- control_id: GLB-001
  standard: appgateway-glb
  health_aspect: readiness
  title: Application exposes Spring Boot readiness and liveness endpoints
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-015
  - EV-G-014
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-002
  standard: appgateway-glb
  health_aspect: readiness
  title: Critical dependency failure propagates to readiness after bounded retries
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-040
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-003
  standard: appgateway-glb
  health_aspect: liveness
  title: Liveness excludes external dependency health
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-019
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-004
  standard: appgateway-glb
  health_aspect: aggregate_health
  title: Health endpoint is fast, local, bounded, and representative
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-035
  - EV-G-047
  - EV-G-016
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-007
  standard: appgateway-glb
  health_aspect: shutdown_drain
  title: Graceful shutdown removes readiness before terminating work
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-014
  - EV-G-019
  - EV-G-053
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-008
  standard: appgateway-glb
  health_aspect: traffic_eligibility
  title: Tests verify probe transitions, recovery, and regional traffic eligibility
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-036
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-009
  standard: appgateway-glb
  health_aspect: startup
  title: Startup behavior is explicit and bounded
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-037
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-011
  standard: appgateway-glb
  health_aspect: shutdown_drain
  title: Long-lived connections define drain and failover behavior
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-012
  standard: appgateway-glb
  health_aspect: exposure_security
  title: Management endpoints are exposed safely behind regional ingress
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-044
  - EV-G-045
  - EV-G-016
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-017
  standard: appgateway-glb
  health_aspect: traffic_eligibility
  title: Probe endpoints are stable, predictable, and orchestration-compatible
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-014
  - EV-G-020
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
- control_id: GLB-018
  standard: appgateway-glb
  health_aspect: health_observability
  title: Readiness transitions and traffic eligibility are observable
  severity: not_evaluated
  status: not_applicable
  reason_code: standard_not_activated
  finding_ids: []
  inventory_evidence_refs: []
  external_gaps:
  - EG-G-004
  note: appgateway-glb was not activated by Step 1 (no_signal_matched; context platform expectation not_expected); the standard is not loaded and the control is not evaluated in Step 2. Related application-side behavior is covered by the master, jvm-runtime and aks-istio controls in this table.
  sub_criteria_status: []
```

### Framework Verification Record

```yaml
framework_verification:
  record_id: S2-FWV-001
  evidence_class: framework_semantics_verification (local Maven cache jars; not repository evidence)
  artifacts_inspected:
  - artifact: org.springframework.boot:spring-boot-actuator-autoconfigure:3.2.0
    sha256: 3d38bfc413b96673ffeb96775d800c1ff2dd2b116c716957d9ad57cc7543528f
  - artifact: org.springframework.boot:spring-boot-actuator-autoconfigure:3.4.12
    sha256: fb131b34bdf35e459dfe63f1ad22c90706fc4ea79762eedb9047df3d005cb8c2
  - artifact: org.springframework.boot:spring-boot-autoconfigure:3.2.0
    sha256: c317b3c218da4fa2f1715e06a5c22432f508cfd64dff0d83946c39092e6848a6
  - artifact: org.springframework.boot:spring-boot-autoconfigure:3.4.12
    sha256: 3593d8773c3bb7e6fd78c09096d3f6b6a4ec17f700a945ac9ae042d52fc94ab5
  - artifact: org.springframework.boot:spring-boot:3.2.0
    sha256: 768ce558b6a998d203666d9647ed60a5ec8a6e0cd4598a6a7f6bdf226ff5e5d6
  - artifact: org.springframework.boot:spring-boot:3.4.12
    sha256: 692470a4dddb8f2ad95a5d52fd9b489ea36c1158ea309ac9231206a31179bd8a
  jars_found:
    spring-boot-actuator-autoconfigure:3.2.0: true
    spring-boot-actuator-autoconfigure:3.4.12: true
    spring-boot-autoconfigure:3.2.0: true
    spring-boot-autoconfigure:3.4.12: true
    spring-boot:3.2.0: true
    spring-boot:3.4.12: true
  probes_condition_constants:
    3.2.0:
    - management.endpoint.health.probes.enabled
    - management.health.probes.enabled
    3.4.12:
    - management.endpoint.health.probes.enabled
    - management.health.probes.enabled
  metadata:
    management.endpoint.health.probes.add-additional-paths:
      3.2.0:
        default: false
      3.4.12:
        default: false
    management.endpoint.health.probes.enabled:
      3.2.0:
        default: false
      3.4.12:
        default: false
    management.endpoint.health.show-details:
      3.2.0:
        default: never
      3.4.12:
        default: never
    management.endpoint.health.status.http-mapping:
      3.2.0: {}
      3.4.12: {}
    management.endpoints.web.base-path:
      3.2.0:
        default: /actuator
      3.4.12:
        default: /actuator
    management.endpoints.web.exposure.include:
      3.2.0:
        default:
        - health
      3.4.12:
        default:
        - health
    management.health.db.enabled:
      3.2.0:
        default: true
      3.4.12:
        default: true
    management.health.diskspace.enabled:
      3.2.0:
        default: true
      3.4.12:
        default: true
    management.health.mongo.enabled:
      3.2.0:
        default: true
      3.4.12:
        default: true
    management.health.ping.enabled:
      3.2.0:
        default: true
      3.4.12:
        default: true
    management.info.env.enabled:
      3.2.0:
        default: false
      3.4.12:
        default: false
    management.prometheus.metrics.export.enabled:
      3.2.0:
        default: true
      3.4.12:
        default: true
    management.health.probes.enabled:
      3.2.0:
        default: false
        deprecation:
          replacement: management.endpoint.health.probes.enabled
      3.4.12:
        default: false
        deprecation:
          replacement: management.endpoint.health.probes.enabled
    management.metrics.export.prometheus.enabled:
      3.2.0:
        deprecation:
          level: error
          replacement: management.prometheus.metrics.export.enabled
      3.4.12:
        deprecation:
          level: error
          replacement: management.prometheus.metrics.export.enabled
    management.metrics.export.prometheus.step:
      3.2.0:
        deprecation:
          level: error
          replacement: management.prometheus.metrics.export.step
      3.4.12:
        deprecation:
          level: error
          replacement: management.prometheus.metrics.export.step
    server.max-http-request-header-size:
      3.2.0:
        default: 8KB
      3.4.12:
        default: 8KB
    server.shutdown:
      3.2.0:
        default: immediate
      3.4.12:
        default: graceful
    spring.lifecycle.timeout-per-shutdown-phase:
      3.2.0:
        default: 30s
      3.4.12:
        default: 30s
  checks:
  - '3.2.0: ProbesCondition reads the deprecated alias management.health.probes.enabled and management.endpoint.health.probes.enabled'
  - '3.2.0: management.health.show-details is not a Boot configuration property (unbound)'
  - '3.2.0: no management.health.status.* Boot property exists (status.http-mapping under management.health is unbound)'
  - '3.2.0: management.endpoint.health.show-details default never'
  - '3.2.0: bound key is management.endpoint.health.status.http-mapping'
  - '3.2.0: management.health.probes.enabled is a deprecated alias of management.endpoint.health.probes.enabled'
  - '3.2.0: spring.lifecycle.timeout-per-shutdown-phase default 30s'
  - '3.2.0: probes add-additional-paths default false'
  - '3.2.0: management.metrics.export.prometheus.enabled is error-level deprecated (not bound)'
  - '3.2.0: db, diskspace and mongo health enable keys are bound'
  - '3.4.12: ProbesCondition reads the deprecated alias management.health.probes.enabled and management.endpoint.health.probes.enabled'
  - '3.4.12: management.health.show-details is not a Boot configuration property (unbound)'
  - '3.4.12: no management.health.status.* Boot property exists (status.http-mapping under management.health is unbound)'
  - '3.4.12: management.endpoint.health.show-details default never'
  - '3.4.12: bound key is management.endpoint.health.status.http-mapping'
  - '3.4.12: management.health.probes.enabled is a deprecated alias of management.endpoint.health.probes.enabled'
  - '3.4.12: spring.lifecycle.timeout-per-shutdown-phase default 30s'
  - '3.4.12: probes add-additional-paths default false'
  - '3.4.12: management.metrics.export.prometheus.enabled is error-level deprecated (not bound)'
  - '3.4.12: db, diskspace and mongo health enable keys are bound'
  - '3.2.0: server.shutdown default immediate'
  - '3.4.12: server.shutdown default graceful'
  all_assertions_passed: true
  boot_3_3_x_note: No 3.3.x jar with metadata is cached (3.3.8 and 3.3.11 are POM-only or absent); facts that agree in 3.2.0 and 3.4.12 are high confidence; server.shutdown default for 3.3.x is immediate with medium confidence (graceful became the default in 3.4).
  limitations:
  - No 3.3.x jar with configuration metadata is cached; facts that agree in 3.2.0 and 3.4.12 are high confidence, and the 3.3.x server.shutdown default immediate is medium confidence (UNC-G-002, UNC-G-003).
  - Deployment-time environment overrides of absent keys remain external (EG-A-003).
```

## 1. Control Results

### 1.1 Status Summary by Standard

| Standard | Controls | Compliant | Non-compliant | Not assessed | Not applicable | Accepted risk |
|----------|----------|-----------|---------------|--------------|----------------|---------------|
| master | 86 | 11 | 38 | 14 | 23 | 0 |
| mongodb | 21 | 3 | 8 | 9 | 1 | 0 |
| confluent-kafka | 47 | 6 | 8 | 8 | 25 | 0 |
| storage-blob | 20 | 5 | 10 | 3 | 2 | 0 |
| apim | 18 | 7 | 6 | 3 | 2 | 0 |
| http-client | 12 | 0 | 8 | 0 | 4 | 0 |
| jvm-runtime | 22 | 1 | 6 | 9 | 6 | 0 |
| aks-istio | 18 | 1 | 9 | 4 | 4 | 0 |
| **Total** | 244 | 34 | 93 | 50 | 67 | 0 |

### 1.2 Not-Assessed Reasons

| Reason code | Meaning | Controls |
|-------------|---------|----------|
| DORMANT | kafka_consumer_dormant_activation_external | 10 |
| DIS | assessment_domain_disabled_container_build | 8 |
| INV | inventory_evidence_not_cited_no_re_inventory | 8 |
| EGM | mongodb_uri_options_unresolved | 6 |
| EXT | external_endpoint_or_regional_values_required | 5 |
| INT | integration_unconfirmed_in_repository | 4 |
| KINF | deployed_kafka_topology_and_mirroring_external | 2 |
| PRB | deployed_probe_and_termination_settings_external | 2 |
| HLT | health_check_bounds_depend_on_unresolved_values | 1 |
| SDK | azure_blob_sdk_defaults_unverified | 1 |
| SEC | security_chain_and_exclusion_values_external | 1 |
| STU | startup_coupling_behavior_unresolved | 1 |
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
  processing_model: stateless_producer
  note: Active Kafka use is producer-only (Optiva publish). Consumer-dependent controls are not_assessed because the only consumer is dormant under repository configuration (DORMANT).
- record_id: S2-SCN-002
  subject: Atlas Global Cluster and Kafka pairing
  policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
  policy_version: 1.0.0
  resolution_status: consistent
  joint_scope_gate: both mongodb and confluent-kafka in_scope
  joint_controls:
    KAFKA-ATLAS-001: not_assessed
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
  subject: ARCH-CONFLICT-001 (IBM Db2)
  route_to: architecture_governance_review
  resolution_status: unresolved
  affected_scope: scenario-specific evaluation of item-create / CIC / SIMS paths that write IBM Db2; Mongo-only and Kafka-only scenario predicates are not affected
  code_finding_created_for_conflict: false
  common_controls: evaluated where repository evidence is sufficient
  scenario_specific_sub_evaluations_not_assessed:
  - control_id: APP-AA-004
    sub_criterion: Db2 query timeouts
    status: not_assessed
    basis: IBM Db2 has no registry standard (dependency_standard_gaps ibm-db2) and its role is under ARCH-CONFLICT-001.
  - control_id: APP-AA-011
    sub_criterion: CIC allocation and SIMS writes on retry
    status: not_assessed
    basis: Item-create, CIC and SIMS paths that write IBM Db2 are scenario-specific under ARCH-CONFLICT-001.
  - control_id: APP-DB-003
    sub_criterion: Db2 and MongoDB item-create writes
    status: not_assessed
    basis: Cross-store Db2 plus MongoDB create, compensation and SIMS paths are scenario-specific under ARCH-CONFLICT-001 (EV-C-042, EV-C-043); routed to architecture governance.
  - control_id: MONGO-008
    sub_criterion: CIC identity
    status: not_assessed
    basis: CIC allocation from Db2 is scenario-specific under ARCH-CONFLICT-001.
  - control_id: MONGO-009
    sub_criterion: Db2 plus MongoDB create flows
    status: not_assessed
    basis: Scenario-specific under ARCH-CONFLICT-001.
  - control_id: MONGO-011
    sub_criterion: cross-region uniqueness of CIC
    status: not_assessed
    basis: CIC is issued from Db2 (scenario-specific under ARCH-CONFLICT-001).
  user_decision: UD-001 continue with the conflict open
- record_id: S2-SCN-004
  subject: Dependency standard gaps
  gaps:
  - ibm-db2
  - togglz-mongodb-feature-flags
  - liquibase-mongodb
  - graphql
  downstream_action: not_assessed_until_governance_resolved
  substitute_standard_loaded: false
```

### 1.4 Control Status Records

```yaml
control_status_reason_codes:
  EGM:
    label: mongodb_uri_options_unresolved
    text: All three MongoDB connections are built from environment placeholders (MONGODB_URL_PREFIX, MONGODB_HOST and credentials) and no MongoClientSettings, write concern, read preference, read concern or timeout is set in code (EV-C-003, EV-C-009, EV-C-011, mongodb_client_inventory.settings_applied_in_code). Effective options come from the unresolved URI values or driver and Atlas defaults (EG-C-002, EG-A-003, EG-G-007), so repository evidence cannot establish the behavior.
  EXT:
    label: external_endpoint_or_regional_values_required
    text: The control depends on deployed endpoint values, their regionality or external contracts. All 22 outbound endpoint aliases are deployment-supplied (UA-E-001 to UA-E-022, EG-E-001), APIM traversal of most calls is not determinable (EG-E-002), and placeholder values come from an externally owned configuration (EG-A-003).
  PRB:
    label: deployed_probe_and_termination_settings_external
    text: The control depends on deployed probe definitions, startup budget, terminationGracePeriodSeconds or preStop. No repository-owned manifest exists and deployment_configuration is disabled (EG-G-001, EG-F-004).
  DIS:
    label: assessment_domain_disabled_container_build
    text: JVM flags, heap, GC, OOM options, entrypoint, CPU and memory limits and Java agent attachment are defined only in the container build or deployment, which are disabled or external (EG-B-005, EG-A-008). Dockerfile presence is recorded by path only.
  INT:
    label: integration_unconfirmed_in_repository
    text: aks-istio is activated by approved target capability in repository_verifiable_controls_only mode; the standard front matter classifies this control as integration_dependent, and no repository evidence confirms Istio integration (EG-A-006).
  TEL:
    label: external_telemetry_agent_evidence_required
    text: Trace propagation depends on the OpenTelemetry Java agent jar under source/libs; its attachment is defined in disabled or external artifacts (EG-B-005, UNC-B-004). No tracing library or exporter is configured in application code.
  INV:
    label: inventory_evidence_not_cited_no_re_inventory
    text: The inventory does not cite evidence that settles this control, and Step 2 does not re-inventory the repository.
  DORMANT:
    label: kafka_consumer_dormant_activation_external
    text: The only Kafka consumer (BulkItemUploadConsumerImpl and KafkaConsumerConfig) exists only when meitem.kafka.consumer.auto.start is true; the key is commented out in repository configuration, so no consumer is created (EV-D-029, EV-D-033, EV-F-091). Whether any deployment enables it is external (EG-D-002, UNC-F-006). Consumer behavior is recorded as latent observations, not findings.
  KINF:
    label: deployed_kafka_topology_and_mirroring_external
    text: The control depends on deployed regional clusters, topic mirroring, cluster links and offset translation, which are external evidence (EG-A-002, EG-D-003). The repository neither creates topics nor configures replication (kafka_admin_lifecycle_observability).
  HLT:
    label: health_check_bounds_depend_on_unresolved_values
    text: 'Health check latency bounds depend on unresolved values: Mongo driver server-selection and socket settings for the mongo contributor (EG-G-007), Db2 pool timeout for /health/jdbc (EG-G-008), and whether JwtTokenFilter with its Togglz Mongo lookup runs on probe paths (EG-G-002).'
  STU:
    label: startup_coupling_behavior_unresolved
    text: Startup opens a Liquibase MongoDB connection at bean creation with host and database keys that exist only as environment lookups (EV-F-081, EV-C-014, EG-C-005). Whether MongoConnection.open blocks or fails startup during a temporary outage is unresolved (UNC-C-006), and the OAuth2 issuer is used only when security.enabled is true (EG-G-005).
  SEC:
    label: security_chain_and_exclusion_values_external
    text: Endpoint protection depends on SECURITY_ENABLED (selects SecurityConfig or OAuth2SecurityConfig) and VALIDATION_EXCLUSION_URLS and FORBIDDEN_URLS, whose deployed values are external (EG-G-005, EG-B-006, EG-G-006).
  SDK:
    label: azure_blob_sdk_defaults_unverified
    text: No RequestRetryOptions, ParallelTransferOptions or HTTP client options are set in code (storage_blob_inventory); the azure-storage-blob 12.23.0 defaults are recorded with medium confidence and are not byte-verified (UNC-F-003).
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
  rationale: 'One artifact serves both target regions: no Spring profile selects regional behavior, no region or zone property is read by production code, and every endpoint, credential and cron value is an environment placeholder (EV-F-102, EV-C-011, EV-D-011, UA-E-001 to UA-E-022).'
  sub_criteria:
  - sub_criterion: container image immutability
    status: not_assessed
    basis: Dockerfile is in the disabled container_build domain (EG-B-005).
  - sub_criterion: spring.profiles.active supplied as a map
    status: not_assessed
    basis: Binding of the nested map against the List property is not verified (UNC-B-002); no regional profile file exists.
- control_id: APP-AA-002
  standard: master
  title: Regional endpoints are externally configured
  severity: critical
  category: configuration
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Every outbound endpoint, the Kafka bootstrap list, both MongoDB hosts, the Db2 URL and both Blob Storage endpoints are injected through placeholders without hardcoded hosts (UA-E-001 to UA-E-022, EV-D-011, EV-C-011, EV-F-002, EV-F-003).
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
  rationale: Local-region affinity depends on the per-region values of BOOTSTRAP_SERVER, the 22 HTTP endpoint aliases and the storage endpoints, which are deployment-supplied (EG-E-001, EG-D-001, EG-F-002). MongoDB routing follows the approved Atlas driver-discovery contract and is evaluated under MONGO-011.
- control_id: APP-AA-004
  standard: master
  title: Dependency calls have bounded timeouts
  severity: critical
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-001
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'No outbound client sets a connect, read or response timeout: both RestTemplate beans use default request factories (EV-E-041), both WebClient beans and 20 per-call WebClient builders use the default connector (EV-E-040, outbound_http_client_construction), 32 block() calls have no duration (outbound_resilience_mechanism_summary), HttpURLConnection HEAD checks set no timeout (EV-E-089), the JWKS load per inbound request sets none (EV-E-010), and Blob Storage calls set no timeout (EV-F-001, EV-F-015).'
  sub_criteria:
  - sub_criterion: MongoDB operation deadlines
    status: not_assessed
    basis: Driver timeouts come from the unresolved URI (EG-C-002); evaluated under MONGO-006.
  - sub_criterion: Db2 query timeouts
    status: not_assessed
    basis: IBM Db2 has no registry standard (dependency_standard_gaps ibm-db2) and its role is under ARCH-CONFLICT-001.
- control_id: APP-AA-005
  standard: master
  title: Transient failures use bounded retry with backoff
  severity: high
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-011
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No outbound HTTP call has a transient-failure retry (reactor retry 0, outbound_resilience_mechanism_summary); the only HTTP retry is the bulk loop that re-POSTs item creation to this service up to three times without an operation identity or jitter (EV-D-043, EV-D-039). Spring Retry wraps only MongoDB command exceptions (EV-E-092).
- control_id: APP-AA-006
  standard: master
  title: Repeated failures are isolated
  severity: high
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No circuit breaker, bulkhead, concurrency limit or per-dependency pool exists (resilience4j 0, EV-E-093); 20 call sites build a new WebClient per call on default shared Reactor Netty resources, unrelated dependencies share the default restTemplate (APIM token, DCAT, BPN lookup and the create-item self-call), and Blob clients are built per call (EV-E-067, EV-E-041, EV-F-005).
- control_id: APP-AA-007
  standard: master
  title: Critical regional dependency failure affects readiness
  severity: critical
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-005
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: MongoDB is the approved authoritative state, yet the readiness group contains only readinessState (EV-G-019, health_and_probe_inventory.probe_groups) and no management.endpoint.health.group key exists (absent_configuration_keys). The mongo contributor participates only in aggregate health (EV-G-040, EV-G-041), so loss of MongoDB server selection leaves readiness UP.
  sub_criteria:
  - sub_criterion: deployed readiness probe path
    status: not_assessed
    basis: Whether the deployed probe targets the readiness group or the aggregate endpoint is external (EG-G-001).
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
  rationale: The liveness group contains only livenessState (EV-G-019); no dependency participates in liveness, and the /health/jdbc controller is outside every probe group (EV-G-035).
  sub_criteria:
  - sub_criterion: deployed liveness probe path
    status: not_assessed
    basis: If a deployed liveness probe targets the aggregate /item/management/health endpoint or /item/health/jdbc, MongoDB or Db2 would participate in liveness; the deployed path is external (EG-G-001).
- control_id: APP-AA-009
  standard: master
  title: Health checks are bounded and representative
  severity: high
  category: health
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: HLT
  reason: health_check_bounds_depend_on_unresolved_values
  rationale: The mongo contributor runs a hello command per MongoTemplate bounded only by driver settings from the unresolved URI (EV-G-040, EV-G-041, UNC-G-008); /health/jdbc borrows a pooled Db2 connection bounded by the unresolved Hikari timeout plus isValid(2) (EV-G-035, EG-G-008); probe requests not matched by the external exclusion list run a Togglz state lookup on the secondary MongoDB client in JwtTokenFilter (EV-G-047, EG-G-002).
- control_id: APP-AA-010
  standard: master
  title: Application state is region independent
  severity: critical
  category: state
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Bulk upload progress for an accepted 202 request lives only in local variables of an @Async loop on the receiving pod, with no persisted claim, checkpoint or resume marker (EV-F-051, EV-F-052, local_state_inventory.in_memory_job_tracking); loss of the pod or region loses the remaining work.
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
  rationale: 'Mutating calls carry no operation identity: the bulk loop retries the create-item POST without an idempotency key (EV-D-043, EV-D-039), no mutating outbound call sends an idempotency key (external_side_effects_summary_for_architecture_relationship), and new attribute and distribution-card identifiers are generated per request attempt (EV-C-090, EV-C-089).'
  sub_criteria:
  - sub_criterion: CIC allocation and SIMS writes on retry
    status: not_assessed
    basis: Item-create, CIC and SIMS paths that write IBM Db2 are scenario-specific under ARCH-CONFLICT-001.
- control_id: APP-AA-012
  standard: master
  title: Concurrency and conflict behavior is defined
  severity: high
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-019
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Item lock acquisition reads the document, checks the lock in memory and saves the whole document (EV-C-056); attribute and brand updates replace whole documents by _id (EV-C-063, EV-C-067); the bulk error count is computed from a read and written back unconditionally (EV-C-066). No version field exists in repository models (concurrency_and_consistency.optimistic_locking).
- control_id: APP-AA-013
  standard: master
  title: Startup tolerates temporary dependency unavailability
  severity: high
  category: startup
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: STU
  reason: startup_coupling_behavior_unresolved
  rationale: DB2HealthCheck swallows a failed startup connection (EV-F-080) and Blob and Kafka clients are built without network calls (LC-F-010, EV-D-015), but the Liquibase MongoDB connection is opened at bean creation and its behavior during a temporary outage is unresolved (EV-F-081, UNC-C-006).
- control_id: APP-AA-014
  standard: master
  title: Dependency recovery occurs without restart
  severity: high
  category: recovery
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Clients recover without restart: MongoDB clients are long-lived driver instances with topology discovery and no node pinning (EV-C-003, EV-C-009); HTTP clients are built per call or reconnect per request (outbound_http_client_construction); the APIM token is fetched per call (EV-E-083); the Kafka producer reconnects with library back-off defaults (kafka_producer_inventory.producer_client_defaults).'
  sub_criteria:
  - sub_criterion: credential rotation for MongoDB, Kafka SASL, storage connection strings and the static read SAS token
    status: not_assessed
    basis: Values are environment placeholders read at startup; rotation contracts are external (EG-A-003, EG-F-002).
- control_id: APP-AA-015
  standard: master
  title: Regional identity is present in telemetry
  severity: medium
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-016
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Metric common tags are application (unset spring.application.name), drcategory dr2 and apm; no region, zone or cluster tag exists (EV-F-100, observability_inventory.metrics.region_or_zone_tags) and the log pattern carries no region field (EV-B-081).
- control_id: APP-AA-016
  standard: master
  title: Failures generate actionable signals
  severity: critical
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-015
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No custom meter exists (MeterRegistry, Counter, Timer and Gauge 0, observability_inventory.metrics.custom_meters_in_code); Optiva publish failures are logged at INFO (EV-D-019); workflow mutation failures are logged only (EV-D-051, EV-D-054); bulk upload results are written only when the loop ends (EV-F-052). Dependency failure and recovery produce no actionable signal.
- control_id: APP-AA-017
  standard: master
  title: Graceful shutdown and traffic draining are implemented
  severity: high
  category: lifecycle
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: server.shutdown is absent (EV-F-092), whose Spring Boot 3.3.x default is immediate (S2-FWV-001, medium confidence); the default @Async executor is not a bean and is never drained (EV-F-041, EV-G-054); the static item-list pool is never shut down (EV-F-044); and fire-and-forget work is untracked (EV-F-059, EV-F-057, EV-F-058). Termination can drop in-flight requests and queued work.
  sub_criteria:
  - sub_criterion: terminationGracePeriodSeconds and preStop
    status: not_assessed
    basis: External (EG-G-001, EG-F-004).
  - sub_criterion: readiness withdrawal at context close
    status: compliant
    basis: Spring Boot publishes ReadinessState REFUSING_TRAFFIC when the context closes (LM-G-022).
- control_id: APP-AA-018
  standard: master
  title: Failure behavior is tested
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Tests are Mockito unit tests and MockMvc slices (test_coverage.frameworks); one @SpringBootTest and one @DataMongoTest exist (EV-E-108, EV-E-107); no test uses a broker, a fault server, timeouts or connection failures (fault_oriented_test_signals.http_timeout_or_connection_failure 0); MockWebServer enqueues only HTTP 200 (EV-E-103); no test exercises health transitions, shutdown, Atlas elections or cross-cluster replay (health_and_probe_inventory.tests).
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
  rationale: No DiscoveryClient or service-discovery dependency exists (library_usage, configuration_class_index).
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
  rationale: No service discovery is used, so no discovery state can participate in readiness.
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
  rationale: 'No @RefreshScope, Spring Cloud Config client or runtime refresh exists (external_configuration_detection: config client not observed).'
- control_id: APP-REACT-001
  standard: master
  title: Reactive side effects execute once
  severity: critical
  category: reactive
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Each mutating Reactor publisher is subscribed once, either by a single block() or by one subscribe() call (EV-E-055, EV-E-056, EV-F-059); no publisher is cached, re-subscribed or retried (reactor_retry_or_retryWhen 0).
- control_id: APP-REACT-002
  standard: master
  title: Reactive business chains avoid detached subscriptions
  severity: critical
  category: reactive
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-014
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: MeitemApiClientService triggers the spreadsheet-info PUT with subscribe() and returns without awaiting completion; errors are only logged in doOnError (EV-F-059, EV-E-058).
- control_id: APP-REACT-003
  standard: master
  title: Reactive error handling preserves failure semantics
  severity: high
  category: reactive
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-014
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: onErrorResume converts every workflow next-item and vendor-name error to an empty result (EV-E-054, EV-E-075, EV-E-076), onErrorReturn(false) turns any enrichment-gateway error into "GTIN not found" (EV-E-069), and the Azure AD code exchange completes empty on error (EV-E-014).
- control_id: APP-CACHE-001
  standard: master
  title: Cache TTL and refresh intervals are configurable
  severity: medium
  category: cache
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No application cache exists (local_state_inventory.caches 0; guava CacheBuilder unused).
- control_id: APP-CACHE-002
  standard: master
  title: Cache size and eviction are configurable and bounded
  severity: high
  category: cache
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No application cache exists.
- control_id: APP-CACHE-003
  standard: master
  title: Cache contents do not create regional correctness dependency
  severity: high
  category: cache
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No application cache exists.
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
  rationale: Web exposure is health, info, prometheus and metrics (EV-G-015); env, heapdump, threaddump, loggers, configprops and shutdown are not exposed, and the togglz actuator endpoint is not web-exposed (EV-G-023).
  sub_criteria:
  - sub_criterion: network isolation of /item/management
    status: not_assessed
    basis: Management shares port 8080 (EV-G-015); APIM or mesh restriction is external (EG-G-004).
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
  rationale: No sensitive actuator endpoint (env, heapdump, threaddump, loggers, configprops, shutdown) is exposed (EV-G-015). Protection of the Togglz console is evaluated under APP-API-001.
- control_id: APP-ACT-003
  standard: master
  title: Health details avoid sensitive disclosure
  severity: medium
  category: management-security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-021
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Actuator health details are hidden because the declared show-details key is unbound and the bound default is never (EV-G-016, S2-FWV-001), but the custom /item/health/jdbc endpoint returns the SQLException message in its 500 body to unauthenticated callers (EV-G-035, EV-G-044).
- control_id: APP-LOG-001
  standard: master
  title: Credentials and sensitive payment data are not logged
  severity: critical
  category: logging-security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-021
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: LoggingInterceptor logs every request header name and value, including Authorization, on every request (EV-B-101, EV-B-100); MaliciousContentFilter logs full POST and PUT bodies (EV-E-011); ItemAuditLogControllerAspect collects request headers (EV-B-106); LatencyPerformanceMonitor logs method arguments and return values at DEBUG, which is enabled for its package (EV-B-103, EV-B-081).
- control_id: APP-LOG-002
  standard: master
  title: Sensitive objects are masked during serialization
  severity: high
  category: logging-security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-021
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: APIMConfig is a Lombok @Data class whose maps hold the APIM client secret and subscription key (EV-E-082); the generated toString exposes them to any logging or diagnostic serialization.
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
  rationale: The application is servlet-only; GlobalExceptionHandler is a servlet @ControllerAdvice and GraphQL errors use a DataFetcherExceptionResolverAdapter (EV-E-015, EV-E-020).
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
  rationale: 'Dependency failures reach callers as empty or success outcomes: next-item and vendor lookups return empty (EV-E-054, EV-E-059), workflow mutation failures are logged while the request succeeds (EV-D-051), and IncorrectResultSizeDataAccessException maps to 400 BAD_REQUEST (EV-E-017).'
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
  - F-023
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: APIMConfig, WorkflowConfig, PartnerPodConfig, GtinSearchProperties and DsdDivisionConfig are @ConfigurationProperties classes without @Validated or constraints (configuration_class_index); @Value-bound service base URLs with empty defaults (UA-E-002, UA-E-003, UA-E-005, UA-E-006, UA-E-007) also reach per-call WebClient builders unchecked.
- control_id: APP-CONF-013
  standard: master
  title: Bound resiliency properties are actually consumed
  severity: high
  category: configuration
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-023
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: management.health.show-details and management.health.status.http-mapping are not Boot properties and never bind (EV-G-016, EV-G-020, S2-FWV-001); management.metrics.export.prometheus.* is error-level deprecated and unbound (EV-G-022); meitem.kafka.producer.topic and getBPNFromAPIMURL are declared but never read (EV-D-007, UA-E-022).
- control_id: APP-HTTP-001
  standard: master
  title: Blocking dependency and SDK calls are isolated
  severity: critical
  category: dependency-client
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Blocking MongoDB queries run on the JVM common ForkJoinPool through supplyAsync without an executor and parallel streams (EV-F-046, EV-F-047, EV-F-048, EV-B-128), and request threads join those futures without timeouts (EV-F-045, EV-B-119).
- control_id: APP-HTTP-002
  standard: master
  title: Dependencies use isolated client pools and timeout profiles
  severity: high
  category: http-client
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Unrelated dependencies share one default restTemplate (APIM token, DCAT update, DCAT BPN lookup, create-item self-call) and the default Reactor Netty resources of every WebClient, with one undifferentiated timeout profile of none (EV-E-041, EV-E-040, outbound_http_client_construction).
- control_id: APP-HTTP-003
  standard: master
  title: Retry classification covers transient conditions and server guidance
  severity: high
  category: http-client
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-011
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The bulk loop decides retryability from a response message, ignores Retry-After (retry_after_handling 0) and uses doubling sleeps without jitter (EV-D-043, EV-F-053).
- control_id: APP-HTTP-004
  standard: master
  title: Authentication recovery is sequenced inside retry
  severity: high
  category: http-client
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Token-authenticated outbound calls do not reuse stale credentials: the APIM token is requested fresh for every DCAT call (EV-E-083, EV-E-086) and other calls pass the caller Authorization header through (OD-E-001, OD-E-008). Per-call token acquisition load is evaluated under APP-TOKEN-001.'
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
  rationale: No shared or global dependency participates in readiness; the readiness group contains only readinessState (EV-G-019), so a shared dependency failure cannot drain every region through readiness.
- control_id: APP-TOKEN-001
  standard: master
  title: Token acquisition has bounded last-known-good fallback
  severity: high
  category: authentication-resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-002
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Every DCAT push requests a new APIM token synchronously with no cache or last-known-good token, and a token failure yields an empty bearer token (EV-E-083, EV-E-086); every non-excluded inbound request loads the issuer JWKS synchronously with no cache or timeout (EV-E-010, EV-E-009).
- control_id: APP-TOKEN-002
  standard: master
  title: Token refresh is concurrency safe
  severity: high
  category: authentication-resilience
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No token cache exists; tokens are requested per call (EV-E-083).
- control_id: APP-STATE-001
  standard: master
  title: Durable workflow state transitions are ordered and observable
  severity: critical
  category: durable-state
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-014
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Item lifecycle status updates to the workflow service are @Async fire-and-forget PUTs from four call sites, so successive updates can reorder, and failures are only logged (EV-F-058, EV-D-053, SE-D-05).
- control_id: APP-STATE-002
  standard: master
  title: Retry exhaustion reaches a durable terminal state
  severity: high
  category: durable-state
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Bulk retry exhaustion reaches a terminal state: the item is marked with cicCreationError and the error count is updated (EV-D-041, EV-F-052). Loss of the pod before the loop ends is evaluated under APP-AA-010 (F-006).'
- control_id: APP-ASYNC-001
  standard: master
  title: Async infrastructure is explicitly enabled
  severity: high
  category: async-execution
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: '@Async is not established on several methods: sendEmailForSingleItem, getTransientItemList and getItemListAndCountMap are self-invoked and run synchronously on the caller thread (EV-F-055, EV-F-062, EV-F-064), and getItemListAndCountMap returns a Map, which @Async cannot return asynchronously (EV-F-065).'
- control_id: APP-ASYNC-002
  standard: master
  title: Executor capacity, rejection, and blocking behavior are bounded
  severity: high
  category: async-execution
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The threadPoolExecutor bean has no queue capacity (unbounded queue) with max 1000 threads that never grow (EV-F-043); the static newFixedThreadPool(8) has an unbounded queue and is never shut down (EV-F-044); ten supplyAsync sites and 31 parallel streams route blocking work to the common pool (EV-F-046, EV-B-128); the default @Async executor (5 to 20 threads, 25 queue slots) sets no rejection policy, so the default AbortPolicy rejects new work when it is saturated (EV-F-041, EV-F-042).
- control_id: APP-KAFKA-001
  standard: master
  title: Consumer startup is region-role controlled
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: No Kafka consumer exists under repository configuration (EV-D-033). If enabled, the listener autoStartup binds to the same property and is not region-aware (EV-F-090); recorded as observation S2-OBS-001.
- control_id: APP-KAFKA-002
  standard: master
  title: Consumer acknowledgment follows successful processing
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: No consumer exists under repository configuration. The dormant listener acknowledges every batch in finally regardless of per-item outcome (EV-D-035); recorded as observation S2-OBS-001.
- control_id: APP-KAFKA-003
  standard: master
  title: Consumer errors have finite retry and dead-letter routing
  severity: high
  category: messaging
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: No consumer exists under repository configuration. The dormant DefaultErrorHandler recoverer only logs and no dead-letter publishing exists (EV-D-032); recorded as observation S2-OBS-001.
- control_id: APP-KAFKA-004
  standard: master
  title: Consumer lag and assignment are observable
  severity: high
  category: messaging
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: No consumer exists under repository configuration, so no lag or assignment signal is required today.
- control_id: APP-KAFKA-005
  standard: master
  title: Producer delivery is awaited and durable
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-012
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: KafkaPublishService.sendMessage returns void and only logs the send outcome (EV-D-019); the publish runs @Async after item creation (EV-D-020, EV-D-022), so HTTP 201 is returned independently of broker acknowledgment and a failed send is never retried or surfaced.
- control_id: APP-KAFKA-006
  standard: master
  title: Kafka records carry stable dedupe identity
  severity: high
  category: messaging
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-013
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Optiva records are sent with a null key and no headers; the payload holds itemId and ingredientId only (EV-D-019, EV-D-021). No eventId exists that a retry, replay or mirror could preserve.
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
  rationale: 'Every declared producer setting is applied to the producer factory: bootstrap servers, serializers, security protocol, SASL mechanism and JAAS configuration (EV-D-014, EV-D-015).'
  sub_criteria:
  - sub_criterion: dormant consumer properties
    status: not_assessed
    basis: Consumer keys are commented out and the consumer is dormant (EV-D-008, EG-D-002).
- control_id: APP-CACHE-004
  standard: master
  title: Cache loading coalesces concurrent misses
  severity: high
  category: cache
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No cache loader exists.
- control_id: APP-CACHE-005
  standard: master
  title: Refresh and warm-up are protected during degradation
  severity: high
  category: cache
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No cache refresh or warm-up exists.
- control_id: APP-CACHE-006
  standard: master
  title: Cache null and stale semantics are explicit
  severity: high
  category: cache
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No cache stores tokens or remote data; the APIM token is requested per call (EV-E-083).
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
  rationale: 'No custom health group or group.*.include key exists (absent_configuration_keys: management.endpoint.health.group).'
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
  rationale: 'No custom or cached health state exists (health_and_probe_inventory.health_contributors.custom: none).'
- control_id: APP-API-001
  standard: master
  title: State-changing endpoints use safe methods and authorization
  severity: high
  category: api-security
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: SEC
  reason: security_chain_and_exclusion_values_external
  rationale: The Togglz console is unsecured at the Togglz level (EV-E-006) and is authenticated only when security.enabled is true (EV-E-013); with the repository default false no SecurityFilterChain rule protects any path (EV-G-044). The deployed SECURITY_ENABLED and exclusion values are external (EG-G-005, EG-B-006), so the effective authorization of administrative endpoints cannot be determined.
- control_id: APP-SUPPLY-001
  standard: master
  title: Shared dependency upgrades have regression tests
  severity: medium
  category: dependency-governance
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-024
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: 'Explicit pins diverge from the Spring Boot 3.3.4 BOM: spring-boot-starter-test 2.5.4, mockito 4.5.1, spring-retry 1.3.1, spring-boot-starter-aop 3.2.5, spring-boot-actuator-autoconfigure 3.3.11, micrometer-registry-prometheus 1.12.5, spring-security-core 6.4.1 and kafka-clients 3.9.1 (version_pins_vs_boot_bom, EV-B-006, EV-B-013, EV-B-014); only one test loads an application context (EV-E-108).'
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
  rationale: LoggingInterceptor reads the trace id through the agent-shaded OpenTelemetry Span API (EV-B-097, EV-B-098); export and continuity depend on agent attachment outside the enabled scope (UNC-B-004).
- control_id: APP-CONF-014
  standard: master
  title: Operationally variable constants are externalized or documented
  severity: low
  category: configuration-hygiene
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: INV
  reason: inventory_evidence_not_cited_no_re_inventory
  rationale: The inventory cites no partner or operationally variable constant beyond the literal attribute cron (EV-B-132), which is an internal schedule, not a partner contract.
- control_id: APP-WORKLOAD-001
  standard: master
  title: Workload failover model matches its execution model
  severity: critical
  category: workload-model
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Two stale-lock cron jobs, the attribute status cron and the attribute change-stream listener execute in every running instance of every region with no gate (multi_instance_execution_matrix, EV-F-070, EV-F-076, EV-F-050); the lock jobs write record-scoped documents with unconditional full saves (EV-C-057).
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
  rationale: The approved target is multi_active (EV-A-020) and approved context declares no single-active workload, so "exactly one region must own work" is not established. Concurrent execution of the scheduled and change-stream work is evaluated under APP-WORKLOAD-001 and APP-SCHED-001 (F-007).
- control_id: APP-SCHED-001
  standard: master
  title: Scheduled work uses distributed ownership
  severity: critical
  category: scheduler
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: The three @Scheduled jobs and the change-stream container use only per-pod triggers with no distributed lock, lease or leader election (scheduler_infrastructure.distributed_lock_library_tokens 0, EV-F-070, EV-F-050); every pod in both regions runs them against shared MongoDB documents.
- control_id: APP-SCHED-002
  standard: master
  title: Scheduled reprocessing atomically claims and completes work
  severity: critical
  category: scheduler
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: Stale-lock cleanup selects stale documents and later saves each loaded document with lock null (EV-F-073, EV-C-057); selection and release are not atomic, so a user who re-acquires or edits the item between the two steps is overwritten.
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
  rationale: The application is a long-running service; no code path exits the process after a run (jvm_runtime_facts.system_exit_calls 0).
- control_id: APP-BATCH-002
  standard: master
  title: Batch runs have durable idempotent run identity
  severity: high
  category: batch
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: A bulk upload run is identified by bulkUploadId, but progress is held in local variables and the final error count is written only when the loop ends (EV-F-051, EV-F-052); after pod loss a rerun cannot distinguish complete, partial or duplicate execution.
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
  rationale: Report generation that uploads files has no production caller (EV-F-028); no job reports success for a required file.
- control_id: APP-BATCH-004
  standard: master
  title: Large result sets are streamed or bounded
  severity: high
  category: batch-memory
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: INV
  reason: inventory_evidence_not_cited_no_re_inventory
  rationale: The inventory cites no unbounded job read; the stale-lock and attribute jobs read stale documents or issue one updateMulti (EV-F-073, EV-F-076).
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
  rationale: No financial or payment operation exists; external side effects are email, workflow, legacy item, DCAT, batch and Optiva effects (external_side_effects_catalog SE-D-01 to SE-D-12).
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
  rationale: No financial or payment operation exists; external side effects are email, workflow, legacy item, DCAT, batch and Optiva effects (external_side_effects_catalog SE-D-01 to SE-D-12).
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
  rationale: No financial or payment operation exists; external side effects are email, workflow, legacy item, DCAT, batch and Optiva effects (external_side_effects_catalog SE-D-01 to SE-D-12).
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
  rationale: No financial or payment operation exists; external side effects are email, workflow, legacy item, DCAT, batch and Optiva effects (external_side_effects_catalog SE-D-01 to SE-D-12).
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
  rationale: No reactive database driver or reactive transaction exists (mongodb_client_inventory.scan_counts.ReactiveMongoTemplate_or_reactivestreams 0).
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
  rationale: 'Image, digital-asset, spreadsheet and ingredient-file operations write Azure Blob Storage and MongoDB metadata as separate steps with no reconciliation marker: uploads save metadata after the blob (EV-F-023, EV-F-013), deletes remove the blob before the metadata (EV-F-008, EV-F-015), and per-image delete failures are logged and skipped (EV-F-026).'
  sub_criteria:
  - sub_criterion: Db2 and MongoDB item-create writes
    status: not_assessed
    basis: Cross-store Db2 plus MongoDB create, compensation and SIMS paths are scenario-specific under ARCH-CONFLICT-001 (EV-C-042, EV-C-043); routed to architecture governance.
- control_id: APP-CORRECT-001
  standard: master
  title: Reactive contracts never return null
  severity: critical
  category: correctness
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  reason_code: INV
  reason: inventory_evidence_not_cited_no_re_inventory
  rationale: One method wraps a blocking result in Mono.just (EV-E-053); the inventory does not cite whether any reactive return path can be null.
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
  rationale: 'Required dependency data failures become defaults and processing continues: an enrichment-gateway timeout or 5xx becomes "GTIN not present" (EV-E-069), next-item and vendor-name lookups become empty (EV-E-054, EV-E-075), vendor emails become an empty set (EV-E-059), IMT desk users become null (EV-E-065), and workflow draft, start and progress failures are logged while item processing continues (EV-D-051, EV-D-054, EV-D-055).'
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
  rationale: Every fallback is an empty, false or null value that callers cannot distinguish from a genuine no-data result (EV-E-069, EV-E-054, EV-E-059); dual failure and fallback use are not recorded.
- control_id: APP-OBS-002
  standard: master
  title: Business throughput and stuck work are observable
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-015
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No last-success, run-duration, backlog or throughput signal exists for the stale-lock and attribute jobs, the change stream or bulk upload runs (observability_inventory.metrics.custom_meters_in_code, EV-F-052); process health stays UP when processing stops.
- control_id: APP-OBS-003
  standard: master
  title: Correlation propagates across durable and external boundaries
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-016
  activation_route: baseline_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: application_scope
  rationale: No correlation identifier is put in MDC or propagated on outbound calls (mdc_put_calls_in_main_code 0, correlation_header_propagation 0); the trace id is read from the agent-shaded Span API only for logging (EV-B-098), and Optiva records and mutating HTTP calls carry no correlation (EV-D-021, EV-E-085).
- control_id: APP-ENDPOINT-001
  standard: master
  title: Durable work stores logical destinations, not stale physical endpoints
  severity: high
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
  rationale: Image metadata stores blob URLs that are later returned to callers and sent to DCAT (EV-F-021, EV-F-025); whether those URLs name a region-specific storage account is external (EG-F-001, UNC-F-002).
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
  rationale: 'Application code starts no companion process (jvm_runtime_facts: no ProcessBuilder or raw thread creation); Java agents attach inside the JVM through disabled or external artifacts (libs_directory_jars).'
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
  rationale: URI prefix, host, database names and credentials of all three MongoDB connections are environment placeholders without repository defaults (EV-C-011, EV-C-002, EV-C-008, EV-C-017).
- control_id: MONGO-002
  standard: mongodb
  title: Write concern matches durability requirements
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: EGM
  reason: mongodb_uri_options_unresolved
  rationale: 'No write concern is set in code or on either template (mongodb_client_inventory.settings_applied_in_code); the approved contract requires w: majority with a bounded write timeout (EV-A-065), but the effective value depends on the unresolved URI and Atlas defaults.'
- control_id: MONGO-003
  standard: mongodb
  title: Read preference and read concern match the regional model
  severity: critical
  category: regional-affinity
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: EGM
  reason: mongodb_uri_options_unresolved
  rationale: No read preference or read concern is set in code (EV-C-003); the approved contract requires primary reads with majority read concern for decisions (EV-A-066). Effective values come from the unresolved URI.
- control_id: MONGO-004
  standard: mongodb
  title: Read-your-writes assumptions survive the regional model
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: EGM
  reason: mongodb_uri_options_unresolved
  rationale: No causally consistent session exists (atlas_global_cluster_relevant_fields.causal_consistency_sessions 0) and write-then-read sequences exist on the primary client (concurrency_and_consistency.read_semantics), but staleness depends on the unresolved effective read preference and concern; the inventory cites no specific write-then-read site.
- control_id: MONGO-005
  standard: mongodb
  title: Retryable writes and reads are enabled or compensated
  severity: critical
  category: resilience
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: EGM
  reason: mongodb_uri_options_unresolved
  rationale: No retryWrites or retryReads setting exists in code; driver defaults apply unless the unresolved URI changes them. Spring Retry re-runs nine save methods on MongoCommandException with four attempts and 50 ms delay (EV-C-052, EV-C-054).
- control_id: MONGO-006
  standard: mongodb
  title: Operation, connection, and server-selection timeouts are bounded
  severity: critical
  category: timeout
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: EGM
  reason: mongodb_uri_options_unresolved
  rationale: No connect, socket, server-selection, pool-wait or maxTime setting exists except maxTime on GTIN search aggregations (EV-C-078, EV-C-079); driver defaults, including an unbounded socket read, apply unless the unresolved URI sets values.
- control_id: MONGO-007
  standard: mongodb
  title: Connection pool is bounded and sized for the workload
  severity: high
  category: resource-management
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: EGM
  reason: mongodb_uri_options_unresolved
  rationale: Three long-lived clients use driver pool defaults unless the URI sets pool options (EV-C-003, EV-C-009, EV-C-014); clients are not recreated per request.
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
  rationale: 'Identity is generated per attempt for retryable or repeatable writes: attribute identifiers are random UUIDs created in the request path (EV-C-090), distribution-card identifiers are new ObjectIds (EV-C-089), and the bulk create-item retry carries no operation identity (EV-D-043, EV-D-039).'
  sub_criteria:
  - sub_criterion: CIC identity
    status: not_assessed
    basis: CIC allocation from Db2 is scenario-specific under ARCH-CONFLICT-001.
- control_id: MONGO-009
  standard: mongodb
  title: Multi-document consistency is explicit and variant-aware
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-009
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: GTIN delete issues 16 independent deleteMany calls across 14 collections with no transaction (EV-C-070); the enrichment-gateway pipeline patches transientitem and transientsellingattributes in two separate writes (EV-C-071); transient and corporate cleanup issues sequential deletes across collections (EV-C-073). No ordering contract or compensation exists.
  sub_criteria:
  - sub_criterion: participation of mongoTemplate in mongoTransactionManager transactions
    status: not_assessed
    basis: The template uses its own database factory while the transaction manager uses a separate factory bean (EV-C-004, EV-C-006); effective session sharing is unverified (UNC-C-001, low confidence).
  - sub_criterion: Db2 plus MongoDB create flows
    status: not_assessed
    basis: Scenario-specific under ARCH-CONFLICT-001.
- control_id: MONGO-010
  standard: mongodb
  title: Optimistic concurrency and conflict behavior are defined
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-019
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'Read-modify-write and whole-document replace sequences have no version or conditional predicate: item lock acquisition (EV-C-056), stale lock release (EV-C-057), attribute and brand findAndReplace (EV-C-063, EV-C-067) and the bulk error count (EV-C-066). No optimistic-locking failure handling exists (DuplicateKeyException and version handling 0).'
  sub_criteria:
  - sub_criterion: '@Version on external meitem-core models'
    status: not_assessed
    basis: ItemTransientModel and ItemOverviewModel come from an uninspectable jar (EG-C-001, UNC-F-004); the attribute and brand models are in the repository and have no version field.
- control_id: MONGO-011
  standard: mongodb
  title: Shard key and unique constraints support the regional write model
  severity: critical
  category: data-model
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-008
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Under the approved Atlas Global Cluster contract, record-scoped collections are sharded on {owningRegion, record identifier} and the accepting region sets owningRegion (EV-A-058, EV-A-059, EV-A-061). Production code reads no region identity (EV-F-102), never references owningRegion, and writes and queries record-scoped documents by _id or itemId only (EV-C-071, EV-C-056, atlas_global_cluster_relevant_fields).
  sub_criteria:
  - sub_criterion: cross-region uniqueness of CIC
    status: not_assessed
    basis: CIC is issued from Db2 (scenario-specific under ARCH-CONFLICT-001).
  - sub_criterion: deployed zones and shard keys
    status: not_assessed
    basis: External (EG-A-001, EG-C-003).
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
  rationale: Variant-conditional Cosmos RU control; all three bindings are native_mongodb (MDB-INT-001 to MDB-INT-003) and the Atlas policy lists MONGO-012 as not_applicable.
- control_id: MONGO-013
  standard: mongodb
  title: Change streams and tailing are resumable and region-safe
  severity: high
  category: event-processing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The attribute change-stream container starts automatically in every instance of both regions on its own single-thread executor and persists no resume token (EV-F-050, EV-C-075, concurrency_and_consistency.change_streams); events during a disconnect, restart or failover are not replayed by this code.
- control_id: MONGO-014
  standard: mongodb
  title: Critical MongoDB failure affects readiness but not liveness
  severity: critical
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-005
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: MongoDB contributes only to the aggregate health endpoint (EV-G-040, EV-G-041); the readiness group is readinessState only (EV-G-019). The approved Atlas contract requires readiness to reflect driver server selection while liveness never depends on MongoDB (EV-A-069).
  sub_criteria:
  - sub_criterion: MongoDB excluded from liveness
    status: compliant
    basis: Liveness group is livenessState only (EV-G-019).
  - sub_criterion: health check bounded
    status: not_assessed
    basis: Bounded by unresolved driver settings (EG-G-007).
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
  rationale: Long-lived driver clients use default topology discovery with no node pinning, direct connection or custom cluster listener (EV-C-003, EV-C-009, mongodb_client_inventory.settings_applied_in_code); recovery after an election follows the approved Recovery row (EV-A-070) without restart.
  sub_criteria:
  - sub_criterion: server-selection timeout and retryable operations
    status: not_assessed
    basis: Unresolved URI options (EG-C-002); evaluated under MONGO-005 and MONGO-006.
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
  reason_code: EXT
  reason: external_endpoint_or_regional_values_required
  rationale: Index creation is a manual script that code does not run (EV-C-086) and $search requires Atlas Search indexes (EV-C-077); deployed indexes are external (EG-C-003).
- control_id: MONGO-017
  standard: mongodb
  title: Large result sets are streamed or paginated
  severity: high
  category: resource-management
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
  rationale: The inventory cites no specific unbounded query on a growing collection.
- control_id: MONGO-018
  standard: mongodb
  title: Credentials and connection material are externalized and rotatable
  severity: critical
  category: security-material
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: MongoDB and Liquibase credentials are environment placeholders concatenated at runtime; nothing is committed or defaulted, and rotation is a configuration change (EV-C-011, EV-C-017, EV-C-003).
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
  rationale: MongoTemplate DEBUG logging writes query text (EV-C-095), but the inventory does not establish whether logged filters or documents contain personal data. Repository-wide payload logging is evaluated under APP-LOG-001 (F-021).
- control_id: MONGO-020
  standard: mongodb
  title: Database telemetry identifies region, operation, and outcome
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-016
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The custom MongoClient beans register no CommandListener, pool listener or metrics customizer (EV-C-003, EV-C-009) and no region tag exists (EV-F-100); database latency and failures cannot be attributed to a region or operation.
- control_id: MONGO-021
  standard: mongodb
  title: Tests cover failover, throttling, retry, and duplicate writes
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: One @DataMongoTest and mocked repositories only; the embedded-Mongo configuration has no tests (EV-E-106, EV-E-107); no test covers elections, read staleness, retry exhaustion, conflicts or duplicate writes.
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
  rationale: Producer bootstrap servers come from meitem.kafka.bootstrap.server bound to BOOTSTRAP_SERVER without a default (EV-D-011, EV-D-014); no cluster or registry endpoint is hardcoded and no schema registry is used (kafka_dependency_facts).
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
  status: non_compliant
  finding_ids:
  - F-012
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Library defaults give acks all and idempotence (producer_client_defaults), but the send result is only logged and the caller has already returned success (EV-D-019, EV-D-022); after delivery.timeout.ms the record is lost with no retry, outbox or caller-visible outcome.
- control_id: KAFKA-003
  standard: confluent-kafka
  title: Consumers are idempotent and tolerate replay and rebalance
  severity: critical
  category: messaging
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: No consumer is active under repository configuration (EV-D-033). The dormant consumer has no event identity or receipt check (EV-D-036); recorded as observation S2-OBS-001.
- control_id: KAFKA-004
  standard: confluent-kafka
  title: Offset commit aligns with business transaction completion
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: No consumer is active. The dormant listener acknowledges every batch in finally regardless of per-item outcome (EV-D-035); recorded as observation S2-OBS-001.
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
  rationale: 'Producer timeouts and back-off are bounded by verified kafka-clients defaults: request.timeout.ms 30000, delivery.timeout.ms 120000, max.block.ms 60000, retry and reconnect back-off capped at 1000 ms (producer_client_defaults); the blocking send runs on an @Async thread (EV-D-020).'
  sub_criteria:
  - sub_criterion: effective kafka-clients version
    status: not_assessed
    basis: Gradle resolution not executed (UNC-D-001); the cited defaults are the same across 3.7 and 3.9.
- control_id: KAFKA-006
  standard: confluent-kafka
  title: Poison records have finite handling and quarantine
  severity: high
  category: messaging
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: No consumer is active. The dormant error handler uses finite FixedBackOff with a log-only recoverer (EV-D-032).
- control_id: KAFKA-007
  standard: confluent-kafka
  title: Critical client and processor state has scenario-aware readiness and telemetry behavior
  severity: high
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-015
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No Kafka health contributor, producer metric or send-failure metric exists, and send failures are logged at INFO (EV-D-019, kafka_admin_lifecycle_observability); failed Optiva publication is invisible to monitoring.
  sub_criteria:
  - sub_criterion: scenario-aware readiness
    status: compliant
    basis: Kafka does not participate in readiness, so a remote or local cluster failure cannot drain regional capacity (EV-G-019).
- control_id: KAFKA-008
  standard: confluent-kafka
  title: Tests cover duplicate, replay, rebalance, broker loss, schema failure, recovery, and the selected operating scenario
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Kafka tests mock KafkaTemplate; the publish failure test has no assertion (EV-D-078), TestKafkaConfig is unused (EV-D-077) and KafkaPublishService is excluded from coverage (EV-D-080); no broker, duplicate, replay or regional-cluster test exists (kafka_tests_D).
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
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: Active Kafka use is producer-only and does not mutate authoritative state (kafka_scenario_inputs.processing_model stateless_producer); only the dormant consumer would, through the create-item self-call (EV-D-037, EV-D-038).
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
  rationale: 'Optiva records carry no event identity: null key, no eventId or originRegion header, payload {itemId, ingredientId} (EV-D-019, EV-D-021). A broker-level retry is deduplicated by idempotence, but an application resend, replay or mirrored copy cannot be recognized.'
- control_id: KAFKA-012
  standard: confluent-kafka
  title: Scenario and regional role changes do not require rebuilding the application
  severity: high
  category: configuration
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Bootstrap servers, topic names and credentials are deployment-injected (EV-D-011, EV-D-007, EV-D-014); no region, cluster role or scenario is compiled into the artifact.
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
  rationale: Each deployment connects to the single cluster named by its own BOOTSTRAP_SERVER value; the code never combines clusters, selects a remote cluster or falls back across regions (EV-D-011, EV-D-015, kafka_scenario_inputs.kafka_cluster_model).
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
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: The application consumes no events under repository configuration, so it processes no cross-cluster duplicate. Producer event identity for downstream deduplication is evaluated under KAFKA-011 (F-013).
- control_id: KAFKA-AA-003
  standard: confluent-kafka
  title: Ordering assumptions are scoped explicitly
  severity: high
  category: ordering
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-013
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The approved Kafka contract scopes ordering per key and requires records to be keyed by the business record identifier (EV-A-080); Optiva records are sent with a null key (EV-D-019), so records for one item spread across partitions without any per-item order.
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
  rationale: 'Production is locally autonomous: one bootstrap list per deployment, no synchronous dual-cluster publishing, and Kafka does not participate in readiness (EV-D-011, EV-D-019, EV-G-019).'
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
  - F-017
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No test exercises two clusters, duplicate events, ordering, regional outage or concurrent state updates (kafka_tests_D broker_backed_tests 0).
- control_id: KAFKA-ATLAS-001
  standard: confluent-kafka
  title: Atlas completion and Kafka progress have an approved recovery boundary
  severity: critical
  category: consistency
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: DORMANT
  reason: kafka_consumer_dormant_activation_external
  rationale: No event-triggered processing is active, so no offset completion exists. The Optiva publish after an Atlas write is an additional effect that the approved Processing design leaves to common controls until a separate design is approved (EV-A-098, EV-A-099); it is evaluated under APP-KAFKA-005 and KAFKA-002 (F-012).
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
  rationale: The approved contract requires producers to set eventId and originRegion once per logical event so that mirroring preserves lineage (EV-A-078, EV-A-084); the producer sets no header (EV-D-019). The topic itself is deployment-injected (EV-D-007), so writable-topic routing is not contradicted.
- control_id: KAFKA-ATLAS-003
  standard: confluent-kafka
  title: Joint recovery tests cover Atlas elections and independent Kafka clusters
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No test covers Atlas elections, ambiguous writes, duplicate or reordered events from two clusters, mirroring interruption or regional recovery (kafka_tests_D, test_coverage.integration_style_tests).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: Active-standby scenario family; the approved and consistent scenario is independent_regional_active_active (KAFKA-SCENARIO-006).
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
  rationale: The approved context requires topic mirroring (EV-A-029); the repository publishes to one deployment-injected topic and contains no mirror or cluster-link configuration, so availability of required topics in both regions is external evidence.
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
  rationale: The application creates no topics (no NewTopic or KafkaAdmin bean); topic recreation during failover is a platform concern evidenced externally.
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

#### storage-blob (storage-blob 2.2.0)

```yaml
control_results:
- control_id: BLOB-001
  standard: storage-blob
  title: Storage endpoint or account is deployment-injected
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
  rationale: The bean endpoint, container names and connection string are environment placeholders without defaults (EV-F-002, EV-F-003).
- control_id: BLOB-002
  standard: storage-blob
  title: Client timeout and retry policies are bounded
  severity: high
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-001
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No RequestRetryOptions, timeout or HTTP client option is set on any Blob client (EV-F-001, EV-F-005, EV-F-006), and listing and delete calls pass a null timeout (EV-F-015, EV-F-024, EV-F-032); per-try timeouts default to none (sdk_default_behavior_note, medium confidence).
- control_id: BLOB-003
  standard: storage-blob
  title: Write operations are idempotent and concurrency-safe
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
  rationale: 'Writes are not concurrency-safe: the digital-asset path checks exists() then uploads (EV-F-007); spreadsheet metadata is deleted and re-saved after the blob upload (EV-F-013); V3 image uploads use a new time-based UUID name per attempt, so a retried request creates a second blob (EV-F-019).'
- control_id: BLOB-004
  standard: storage-blob
  title: Application does not store durable state on pod-local storage
  severity: critical
  category: state
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No production code writes uploaded content to pod-local files (storage_blob_inventory.pod_local_storage local_file_write_calls 0).
- control_id: BLOB-005
  standard: storage-blob
  title: Critical storage failure affects readiness only when service cannot operate
  severity: high
  category: health
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Blob Storage does not participate in readiness or liveness (EV-G-019) and only image, document and report operations use it; item APIs that use MongoDB keep serving during a storage outage, so withdrawing readiness on storage loss would drain unaffected capability.
- control_id: BLOB-006
  standard: storage-blob
  title: Downloads and uploads stream data and bound memory usage
  severity: high
  category: performance
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-018
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Whole blobs are copied into byte arrays and Base64 strings (EV-F-009) or ByteArrayOutputStream buffers (EV-F-029, EV-F-030) before returning.
- control_id: BLOB-007
  standard: storage-blob
  title: Recovery handles DNS, private endpoint, authentication, and client reconnection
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
  rationale: The SDK reconnects per request and per-call clients are rebuilt from configuration (EV-F-005, EV-F-006); nothing caches a failed connection.
  sub_criteria:
  - sub_criterion: credential rotation for the bean endpoint and static SAS
    status: not_assessed
    basis: Credential form of IMAGE_CONTAINER_URL is unresolved (UNC-F-001, EG-F-002).
- control_id: BLOB-008
  standard: storage-blob
  title: Tests cover timeout, conflict, partial transfer, retry, and recovery
  severity: high
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Blob calls are tested only through mocked clients; no test covers timeout, conflict, partial transfer, retry or recovery (test_coverage.fault_oriented_test_signals).
- control_id: BLOB-009
  standard: storage-blob
  title: Credentials use approved identity and least-privilege delegation
  severity: critical
  category: security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-022
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Committed test configuration contains a literal storage connection string with an AccountKey and a blob URL with a SAS signature (EV-B-094, EV-B-093); production uses shared-key connection strings (EV-F-003) and one static read SAS token injected at startup (EV-F-004, EV-F-020), so rotation requires a restart and no approved credential contract is referenced.
- control_id: BLOB-010
  standard: storage-blob
  title: Signed URLs and tokens are never logged or persisted unsafely
  severity: critical
  category: security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-022
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The static read SAS token is appended to stored blob URLs returned to API callers (EV-F-021, EV-F-022) and sent to the DCAT partner (EV-F-025), where it can be reused for any blob it grants.
- control_id: BLOB-011
  standard: storage-blob
  title: Large transfers use bounded chunking, parallelism, and safe retry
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
  reason_code: SDK
  reason: azure_blob_sdk_defaults_unverified
  rationale: Uploads use upload(InputStream, length) with SDK default transfer options (EV-F-019, EV-F-023); chunking and resume behavior of 12.23.0 are unverified.
- control_id: BLOB-012
  standard: storage-blob
  title: Data integrity is verified for critical transfers
  severity: high
  category: data-correctness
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
  rationale: No checksum is set or verified, but the inventory does not establish that corruption of these images and documents would be business-affecting, and SDK integrity defaults are unverified (UNC-F-003).
- control_id: BLOB-013
  standard: storage-blob
  title: Blob naming and prefix strategy avoids collisions and hotspots
  severity: medium
  category: data-model
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-010
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The DSD bulk-upload archive uses the original upload filename with no item or time prefix (EV-F-031), and legacy image names are <upc>_<originalFilename> (EV-F-018), so uploads from different users or items can collide.
- control_id: BLOB-014
  standard: storage-blob
  title: Versioning, soft delete, and immutability assumptions are explicit
  severity: high
  category: data-model
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No business logic depends on blob versions, snapshots, soft delete or immutability; deletes remove snapshots explicitly (EV-F-024).
  sub_criteria:
  - sub_criterion: account versioning and soft-delete settings
    status: not_assessed
    basis: External (EG-F-001).
- control_id: BLOB-015
  standard: storage-blob
  title: Blob leases used for coordination are bounded and fenced
  severity: critical
  category: coordination
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No blob lease is used (storage_blob_inventory.lease_usage scan_count 0).
- control_id: BLOB-016
  standard: storage-blob
  title: Secondary-endpoint read behavior and staleness are explicit
  severity: high
  category: consistency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No secondary or RA-GRS endpoint is configured or read (storage_blob_inventory.regional_endpoint secondary 0).
- control_id: BLOB-017
  standard: storage-blob
  title: Clients are reused with explicit lifecycle and bounded resources
  severity: high
  category: resource-management
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: BlobUtil and DigitalAssetsServiceImpl build a new BlobServiceClient from the connection string on every call (EV-F-005, EV-F-006).
- control_id: BLOB-018
  standard: storage-blob
  title: Batch and parallel operations handle partial failure
  severity: high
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
  rationale: Tab clear deletes image blobs one by one and logs and skips failures (EV-F-026); section and ingredient purges delete blobs and then metadata with no per-item outcome (EV-F-015, EV-F-032), so partial success is treated as success.
- control_id: BLOB-019
  standard: storage-blob
  title: Content metadata and type handling are explicit
  severity: medium
  category: contract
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
  rationale: Image uploads set content type in a separate call after upload (EV-F-019, EV-F-023); the inventory does not establish downstream dependence on content type for other blobs.
- control_id: BLOB-020
  standard: storage-blob
  title: Temporary and intermediate blob cleanup is defined
  severity: medium
  category: lifecycle
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-010
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: A blob uploaded before a failed metadata save, a superseded UUID-named image, or a blob left by a failed section purge has no cleanup or reconciliation path (EV-F-023, EV-F-019, EV-F-015).
```

#### apim (apim 2.2.0)

```yaml
control_results:
- control_id: APIM-001
  standard: apim
  title: Upstream API base URL is deployment-injected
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
  rationale: APIM token URL, DCAT URLs, client credentials and subscription key are deployment-injected (EV-E-047, EV-E-082).
- control_id: APIM-002
  standard: apim
  title: Client honors bounded connect, response, and overall timeouts
  severity: critical
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-001
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The APIM token request and the DCAT PUT use the default restTemplate with no connect or read timeout (EV-E-083, EV-E-041, OD-E-012, OD-E-013).
- control_id: APIM-003
  standard: apim
  title: Retries are bounded and restricted to safe operations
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
  rationale: No APIM-mediated call is retried; 4xx and 5xx responses are parsed into the response and recorded as FAILURE (EV-E-084, EV-E-086).
- control_id: APIM-004
  standard: apim
  title: Circuit breaker and bulkhead isolate failing APIs
  severity: high
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: APIM token and DCAT calls share the default restTemplate with the create-item self-call and the BPN lookup, with no circuit breaker or bulkhead (EV-E-041, EV-E-087).
- control_id: APIM-005
  standard: apim
  title: Forwarded host, scheme, and client headers are handled safely
  severity: high
  category: http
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
  rationale: The inventory cites no redirect, absolute-link or forwarded-header handling for the inbound gateway path (EG-E-003).
- control_id: APIM-006
  standard: apim
  title: Correlation and region headers propagate through calls
  severity: medium
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-016
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: DCAT requests carry the APIM bearer token, subscription key and Client-ID but no correlation or region header (EV-E-085, correlation_header_propagation 0).
- control_id: APIM-007
  standard: apim
  title: Critical upstream loss affects readiness only when no degraded mode exists
  severity: high
  category: health
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No upstream API participates in readiness; DCAT failure is surfaced per request and recorded as egress FAILURE (EV-G-019, EV-E-086), which matches a degraded mode for the image push.
- control_id: APIM-008
  standard: apim
  title: Tests cover 429, 5xx, timeout, connection reset, duplicate prevention, and recovery
  severity: high
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: DCAT and APIM utility tests use mocked RestTemplate responses only; no 429, timeout, connection reset or recovery test exists (EV-E-109, fault_oriented_test_signals).
- control_id: APIM-009
  standard: apim
  title: Subscription keys, tokens, and certificates are externally supplied and refreshed safely
  severity: critical
  category: security
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The subscription key and client credentials are environment-supplied (EV-E-047) and the token is requested fresh for each call (EV-E-083); no credential is committed in production configuration.
  sub_criteria:
  - sub_criterion: rotation without restart
    status: not_assessed
    basis: Environment values are read at startup; the rotation contract is external (EG-E-007).
  - sub_criterion: toString exposure of APIMConfig
    status: not_applicable
    basis: Evaluated under APP-LOG-002 (F-021).
- control_id: APIM-010
  standard: apim
  title: Throttling responses honor server guidance with jittered backoff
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
  rationale: APIM-mediated calls are not retried, so 429 responses cannot be retried immediately or synchronously across instances (EV-E-084).
- control_id: APIM-011
  standard: apim
  title: Ambiguous upstream outcomes are not classified as success or duplicate
  severity: critical
  category: data-correctness
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: The DCAT update is an idempotent PUT; a 4xx or 5xx response is recorded as FAILURE and other transport errors propagate (EV-E-084, EV-E-086), so no ambiguous outcome is recorded as success or duplicate.
- control_id: APIM-012
  standard: apim
  title: Request and response payloads are bounded and streamed where required
  severity: high
  category: performance
  catalog_source: front_matter
  status: compliant
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: 'APIM payloads are small JSON bodies: image URL lists for one UPC and a token response (EV-E-086, EV-E-083).'
- control_id: APIM-013
  standard: apim
  title: Connection pooling, endpoint resolution, and TLS material are managed for regional endpoints
  severity: high
  category: recovery
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: EXT
  reason: external_endpoint_or_regional_values_required
  rationale: The default restTemplate uses JDK HttpURLConnection keep-alive and JVM DNS caching; recovery after endpoint or certificate change depends on JVM settings and endpoint values outside the repository (EG-E-004, EG-E-007).
- control_id: APIM-014
  standard: apim
  title: Stable idempotency identity is propagated for non-idempotent operations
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
  rationale: The only APIM-mediated mutation is an idempotent PUT; no non-idempotent APIM operation exists.
- control_id: APIM-015
  standard: apim
  title: Cached upstream responses have bounded freshness and safe stale behavior
  severity: medium
  category: cache
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No upstream response is cached.
- control_id: APIM-016
  standard: apim
  title: API version and contract compatibility are explicit
  severity: medium
  category: contract
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  reason_code: EXT
  reason: external_endpoint_or_regional_values_required
  rationale: DCAT requests use a vendor media type and environment-supplied URLs (EV-E-085, EV-E-047); the upstream contract version is external.
- control_id: APIM-017
  standard: apim
  title: Diagnostics exclude secrets, tokens, and personal data
  severity: critical
  category: security
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-021
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: Per-request logs include every inbound header value, including Authorization and any gateway-forwarded subscription header (EV-B-101).
- control_id: APIM-018
  standard: apim
  title: Client-side concurrency limiting prevents overload amplification
  severity: high
  category: resilience
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: in_scope
  rationale: No client-side concurrency limit exists for APIM token or DCAT calls (semaphore and bulkhead 0); concurrent image pushes each open token and DCAT requests on request threads (EV-E-086).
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
  - F-001
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: 'No layer of the timeout budget is set for any outbound HTTP call (outbound_resilience_mechanism_summary: connect 0, response or read 0, Mono.timeout 0, block() with duration 0) and no caller passes a remaining deadline (EV-E-040, EV-E-041, EV-E-054).'
- control_id: HTTP-002
  standard: http-client
  title: Blocking work is isolated
  severity: critical
  category: concurrency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: Blocking MongoDB and HTTP work runs on the common ForkJoinPool and parallel streams (EV-F-046, EV-F-047, EV-F-048), the default @Async executor runs blocking RestTemplate workflow calls (EV-F-058, EV-D-053), and saturation behavior is untested.
- control_id: HTTP-003
  standard: http-client
  title: Clients are isolated by dependency
  severity: high
  category: bulkhead
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-003
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: Workflow, legacy, batch, vendor, IMT, enrichment-gateway and partner calls share the default WebClient connector resources, and APIM, DCAT and the self-call share one RestTemplate, with no per-dependency pool, timeout profile or concurrency limit (outbound_http_client_construction).
- control_id: HTTP-004
  standard: http-client
  title: Retry is classified and budgeted
  severity: critical
  category: retry
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-011
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: The bulk create-item retry uses doubling sleeps without jitter, ignores Retry-After and is not budgeted against any caller deadline (EV-D-043, EV-F-053, retry_after_handling 0).
- control_id: HTTP-005
  standard: http-client
  title: Non-idempotent and ambiguous operations are safe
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
  shared_service_scope: cross_cutting_client_standard
  rationale: The non-idempotent create-item POST is retried up to three times after failures whose outcome may be ambiguous, without an idempotency key or reconciliation (EV-D-043, EV-D-039, SE-D-10).
- control_id: HTTP-006
  standard: http-client
  title: Authentication refresh is sequenced
  severity: high
  category: authentication
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-002
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: Each DCAT call fetches a new APIM token before the call (EV-E-086, EV-E-083), so concurrent pushes each hit the token endpoint, and a failed token fetch proceeds with an empty bearer token instead of failing the operation.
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
  status: non_compliant
  finding_ids:
  - F-014
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: Fallbacks convert required lookups into empty, false or null outcomes (EV-E-069, EV-E-054, EV-E-075, EV-E-076, EV-E-065) and primary failure cannot be distinguished from no data.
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
  rationale: 'No outbound HTTP dependency contributes to readiness, liveness or a health group (health_contributors.storage_blob_apim_http_clients: none).'
- control_id: HTTP-010
  standard: http-client
  title: Certificate and trust-material access is bounded
  severity: high
  category: security-material
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-002
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: cross_cutting_client_standard
  rationale: Signing keys (trust material) for inbound token validation are fetched from the issuer JWKS URL on every validation with no cache, timeout or last-known-good key set (EV-E-010).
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
  rationale: No status-lookup or reconciliation call exists for any outbound operation.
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
  rationale: No outbound operation determines its outcome from a provider lookup, callback or reconciliation API.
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
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: The build declares Java 17 source and target (EV-B-002), which Spring Boot 3.3 supports; no JVM flag exists in enabled-domain files (jvm_runtime_facts).
  sub_criteria:
  - sub_criterion: container base image and agent flags
    status: not_assessed
    basis: Disabled container_build domain (EG-B-005).
- control_id: JVM-002
  standard: jvm-runtime
  title: Container awareness
  severity: critical
  category: container-awareness
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: Common-pool and parallel-stream sizing derives from the JVM processor count, but container CPU limits and container-support flags are external or in the disabled container build.
- control_id: JVM-003
  standard: jvm-runtime
  title: Heap sizing against total container memory
  severity: critical
  category: memory-sizing
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: No heap sizing exists in the enabled scope; heap flags and memory limits are external.
- control_id: JVM-004
  standard: jvm-runtime
  title: Heap stability and leak detection
  severity: high
  category: memory-stability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-020
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Request context is retained: LoggingInterceptor removes its ThreadLocal only in postHandle, which does not run when a handler throws (EV-B-099, EV-F-110), so the next request on the same Tomcat thread can read the previous caller context through RequestContextManager (EV-F-111).'
- control_id: JVM-005
  standard: jvm-runtime
  title: Garbage collector selection
  severity: high
  category: garbage-collection
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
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
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: No GC tuning flag and no System.gc() call exist in the enabled scope (jvm_runtime_facts.system_gc_calls 0).
- control_id: JVM-007
  standard: jvm-runtime
  title: GC observability
  severity: medium
  category: observability
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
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
  activation_signal: production_code_evidence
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
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: Netty direct memory, agent overhead and native limits depend on container flags and limits outside the enabled scope.
- control_id: JVM-010
  standard: jvm-runtime
  title: Thread and executor bounds
  severity: critical
  category: concurrency
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-004
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: The threadPoolExecutor bean queue is unbounded with a 1000-thread maximum that is never reached (EV-F-043); the static fixed pool queue is unbounded and the pool is never shut down (EV-F-044); the default @Async executor is not a bean, is never drained and sets no rejection policy (EV-F-041, EV-F-042).
- control_id: JVM-011
  standard: jvm-runtime
  title: Virtual-thread eligibility
  severity: high
  category: concurrency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: Virtual threads are not enabled (jvm_runtime_facts.virtual_threads not configured).
- control_id: JVM-012
  standard: jvm-runtime
  title: Virtual-thread pinning and compatibility
  severity: high
  category: concurrency
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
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
  activation_signal: production_code_evidence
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
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: PRB
  reason: deployed_probe_and_termination_settings_external
  rationale: Startup duration against the startup-probe budget is external (EG-G-001).
- control_id: JVM-015
  standard: jvm-runtime
  title: Graceful shutdown signal handling
  severity: critical
  category: lifecycle
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: DIS
  reason: assessment_domain_disabled_container_build
  rationale: SIGTERM delivery depends on the container entrypoint in the disabled container_build domain.
- control_id: JVM-016
  standard: jvm-runtime
  title: Readiness withdrawal and request draining
  severity: critical
  category: health
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'server.shutdown is absent (EV-F-092), so the Spring Boot 3.3.x default immediate applies (S2-FWV-001: 3.2.0 metadata immediate, 3.4.12 graceful; medium confidence for 3.3.x); in-flight requests, including synchronous multipart forwards to the batch service and DSD uploads, are not drained.'
  sub_criteria:
  - sub_criterion: readiness withdrawal at context close
    status: compliant
    basis: Framework publishes REFUSING_TRAFFIC (LM-G-022).
  - sub_criterion: application budget versus platform termination budget
    status: not_assessed
    basis: terminationGracePeriodSeconds is external (EG-G-001).
- control_id: JVM-017
  standard: jvm-runtime
  title: Background work and messaging shutdown
  severity: critical
  category: lifecycle
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Background work is abandoned at shutdown: the default @Async executor running bulk uploads, audit writes, workflow lifecycle updates, Optiva publication and create-item proxies is not drained (EV-F-041, EV-F-057, EV-F-058, EV-D-020), the static pool is never shut down (EV-F-044), and the fire-and-forget subscribe is untracked (EV-F-059).'
- control_id: JVM-018
  standard: jvm-runtime
  title: Shutdown hooks and lifecycle ownership
  severity: high
  category: lifecycle
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: Application code registers no shutdown hook or lifecycle callback (jvm_runtime_facts.lifecycle_callbacks all 0).
- control_id: JVM-019
  standard: jvm-runtime
  title: Forced termination and recovery
  severity: critical
  category: recovery
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: Accepted bulk uploads, queued audit and workflow updates and the Optiva publish have no durable record, so abrupt pod loss drops them without replay, reconciliation or startup recovery (EV-F-051, EV-F-052, EV-F-057, EV-D-020).
- control_id: JVM-020
  standard: jvm-runtime
  title: Runtime observability baseline
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-021
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  rationale: 'Telemetry exposes secrets and payloads: all request headers including Authorization (EV-B-101), full request bodies (EV-E-011), method arguments and return values at DEBUG (EV-B-103), and Optiva message bodies (EV-D-019).'
  sub_criteria:
  - sub_criterion: baseline runtime signals
    status: compliant
    basis: jvm, process and system meters are enabled with Prometheus exposure (EV-B-064, EV-G-015).
- control_id: JVM-021
  standard: jvm-runtime
  title: Resource limits and coordinated budgets
  severity: critical
  category: budget-coordination
  catalog_source: front_matter
  status: not_assessed
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  shared_service_scope: no_shared_service_block
  reason_code: PRB
  reason: deployed_probe_and_termination_settings_external
  rationale: The threadPoolExecutor waits up to 600 s on context close (EV-G-053) against a 30 s phase default (LM-G-009); the platform termination grace is external (EG-G-001, EG-F-004).
- control_id: JVM-022
  standard: jvm-runtime
  title: Validation requirements for runtime changes
  severity: high
  category: testing
  catalog_source: front_matter
  status: not_applicable
  finding_ids: []
  activation_route: production_dependency
  activation_signal: production_code_evidence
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
  - F-005
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Both probe groups contain only framework availability state (EV-G-019), so readiness is an always-UP signal with respect to MongoDB and cannot withdraw traffic when server selection fails.
  sub_criteria:
  - sub_criterion: external dependency excluded from liveness
    status: compliant
    basis: No dependency in the liveness group (EV-G-019).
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
  rationale: 'No fixed delay substitutes for startup semantics: the application has no startup sleep, and framework readiness stays REFUSING_TRAFFIC until the context and runners complete (LM-G-023, EV-G-037).'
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
  - F-005
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Probe-group health reports UP while MongoDB, the authoritative store for every item API, is unreachable, because no MongoDB signal participates in the readiness group (EV-G-019, EV-G-040).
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
  rationale: No required companion process or local proxy is started or called by application code; sidecar presence is external (EG-A-006).
- control_id: AKS-ISTIO-005
  standard: aks-istio
  title: Workload execution model determines regional failover behavior
  severity: critical
  category: workload-model
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-007
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Scheduled lock cleanup, the attribute cron and the change-stream listener run in both regions and every pod and can independently update the same documents (multi_instance_execution_matrix, EV-F-070, EV-F-050).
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
  rationale: The approved target is multi_active and no workload is declared single-active, so exactly-one-owner work is not established; concurrent execution is evaluated under AKS-ISTIO-005 (F-007).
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
  rationale: 'repository_manifest_conditional: no repository-owned Istio resource or Kubernetes manifest exists (disabled_domain_presence).'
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
  rationale: Sidecar startup and drain ordering are integration-dependent.
- control_id: AKS-ISTIO-012
  standard: aks-istio
  title: Graceful shutdown drains traffic and completes bounded in-flight work
  severity: critical
  category: lifecycle
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-006
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Termination loses in-flight requests under the immediate shutdown default, queued @Async work, the in-memory bulk upload loop and fire-and-forget calls (EV-F-092, EV-F-041, EV-F-051, EV-F-059).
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
  - F-016
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Logs and metrics carry no region, cluster or workload identity (EV-F-100, EV-B-081).
- control_id: AKS-ISTIO-014
  standard: aks-istio
  title: Business throughput and stuck-work conditions are observable
  severity: high
  category: observability
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-015
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: Pod health stays UP while bulk uploads, scheduled jobs, the change stream or Optiva publication stop or fail; no throughput, backlog or last-run signal exists (EV-F-052, EV-D-019).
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
  rationale: Fallbacks silently convert dependency failures into empty or false results without durable recovery state (EV-E-069, EV-E-054, EV-F-059).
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
  rationale: 'Repository configuration commits credentials: the test configuration contains a storage AccountKey and a SAS signature (EV-B-094, EV-B-093). Header and payload logging is evaluated under APP-LOG-001 (F-021).'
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
  rationale: 'repository_manifest_conditional: no repository-owned Helm chart or Kubernetes manifest exists (disabled_domain_presence).'
- control_id: AKS-ISTIO-018
  standard: aks-istio
  title: Fault tests cover proxy, dependency, pod, and ownership transitions
  severity: critical
  category: testing
  catalog_source: front_matter
  status: non_compliant
  finding_ids:
  - F-017
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  shared_service_scope: in_scope
  rationale: No test covers readiness transitions, graceful termination, timeout coordination or active-active ownership (health_and_probe_inventory.tests, test_coverage).
```

## 2. Findings

### 2.1 Finding Index

| ID | Title | Severity | Class | Primary control | Related controls | Status |
|----|-------|----------|-------|-----------------|------------------|--------|
| F-001 | Outbound HTTP, token, JWKS and Blob Storage calls have no connect, read or overall deadline | critical | resiliency | APP-AA-004 | HTTP-001, APIM-002, BLOB-002 | verified |
| F-002 | Inbound token validation loads the issuer JWKS on every request and the DCAT path requests an APIM token per call, with no cache, timeout or last-known-good fallback | high | resiliency | APP-TOKEN-001 | HTTP-006, HTTP-010 | verified |
| F-003 | Outbound clients are built per call and share default connection resources with no bulkhead, concurrency limit or circuit breaker | high | resiliency | APP-AA-006 | APP-HTTP-002, HTTP-003, APIM-004, APIM-018, BLOB-017 | verified |
| F-004 | Blocking MongoDB and HTTP work runs on the JVM common pool, an unbounded-queue executor, a never-shut-down static pool, and self-invoked @Async methods | critical | resiliency | APP-HTTP-001 | HTTP-002, APP-ASYNC-001, APP-ASYNC-002, JVM-010 | verified |
| F-005 | Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready | critical | resiliency | MONGO-014 | APP-AA-007, AKS-ISTIO-001, AKS-ISTIO-003 | verified |
| F-006 | Termination and pod loss abandon in-flight requests, queued async work and in-process bulk uploads without drain, checkpoint or recovery | critical | resiliency | JVM-016 | APP-AA-017, JVM-017, JVM-019, AKS-ISTIO-012, APP-AA-010, APP-BATCH-002 | verified |
| F-007 | Stale-lock jobs, the attribute status job and the attribute change stream run in every pod of both regions without ownership, and lock cleanup overwrites whole documents | critical | resiliency | APP-SCHED-001 | APP-SCHED-002, APP-WORKLOAD-001, AKS-ISTIO-005, MONGO-013 | verified |
| F-008 | No region identity or owningRegion field exists, so record-scoped writes and queries cannot follow the approved Atlas Global Cluster zone-ownership contract | critical | resiliency | MONGO-011 | none | verified |
| F-009 | Multi-collection MongoDB updates and deletes run as independent writes without a transaction, ordering contract or compensation | critical | resiliency | MONGO-009 | none | verified |
| F-010 | Blob uploads and deletes and their MongoDB metadata are separate non-atomic steps with check-then-act, collision-prone names, unchecked partial deletes and no orphan reconciliation | critical | resiliency | APP-DB-003 | BLOB-003, BLOB-013, BLOB-018, BLOB-020 | verified |
| F-011 | Retried and repeatable mutating operations carry no stable operation identity | critical | resiliency | APP-AA-011 | APP-AA-005, APP-HTTP-003, HTTP-004, HTTP-005, MONGO-008 | verified |
| F-012 | Optiva Kafka publication is fire-and-forget after item creation; send failures are logged at INFO and never retried or surfaced | critical | resiliency | APP-KAFKA-005 | KAFKA-002 | verified |
| F-013 | Optiva records have a null key and no eventId or originRegion header, contrary to the approved Kafka identity and ordering contract | critical | resiliency | KAFKA-011 | APP-KAFKA-006, KAFKA-AA-003, KAFKA-ATLAS-002 | verified |
| F-014 | Dependency failures become empty, false, null, logged-only or detached outcomes and processing continues | critical | resiliency | APP-CORRECT-002 | APP-REACT-002, APP-REACT-003, APP-FALLBACK-001, APP-WEB-002, APP-STATE-001, HTTP-008, AKS-ISTIO-015 | verified |
| F-015 | Failures and stuck work produce no metric, health signal or alertable level | critical | resiliency | APP-AA-016 | APP-OBS-002, AKS-ISTIO-014, KAFKA-007 | verified |
| F-016 | Telemetry has no region identity, MongoDB command metrics or propagated correlation | high | resiliency | APP-OBS-003 | APP-AA-015, AKS-ISTIO-013, MONGO-020, APIM-006 | verified |
| F-017 | Timeout, health-transition, shutdown, Atlas election and cross-cluster Kafka behavior is untested | critical | resiliency | APP-AA-018 | MONGO-021, KAFKA-008, KAFKA-AA-006, KAFKA-ATLAS-003, APIM-008, BLOB-008, AKS-ISTIO-018 | verified |
| F-018 | Large uploads and downloads are materialized in memory as byte arrays, in-memory workbooks and buffered request bodies | high | resiliency | BLOB-006 | none | verified |
| F-019 | Concurrent updates have no optimistic concurrency: item lock acquisition, whole-document replaces and read-modify-write counters | critical | non_resiliency | MONGO-010 | APP-AA-012 | verified |
| F-020 | Request context and per-request data leak across requests through a ThreadLocal that is not cleared on errors and through singleton fields | high | non_resiliency | JVM-004 | none | verified |
| F-021 | Logs and diagnostic responses expose request headers, request bodies, method arguments, secret-bearing configuration objects and exception detail | critical | non_resiliency | APP-LOG-001 | APP-LOG-002, APP-ACT-003, APIM-017, JVM-020 | verified |
| F-022 | Storage credentials: test configuration commits an account key and a SAS signature, and one static read SAS is appended to URLs returned to callers and DCAT | critical | non_resiliency | BLOB-009 | BLOB-010, AKS-ISTIO-016 | verified |
| F-023 | Declared health, metrics and Kafka keys never bind or are never read, and bound configuration classes are not validated | high | non_resiliency | APP-CONF-013 | APP-CONF-012 | verified |
| F-024 | Pinned library versions diverge from the Spring Boot 3.3.4 BOM without context-level regression tests | medium | non_resiliency | APP-SUPPLY-001 | none | verified |

Severity is taken from the primary control front matter. Resiliency findings are listed first. Remediation priority is not assigned in Step 2; Step 3A assigns it under `grounding/governance/remediation-prioritization.md`.

### F-001: Outbound HTTP, token, JWKS and Blob Storage calls have no connect, read or overall deadline

Both RestTemplate beans are built without a request factory or timeouts (restTemplate is new RestTemplate(); workflowRestTemplate uses a plain RestTemplateBuilder), so the APIM token request, the DCAT PUT, the BPN lookup, the workflow calls and the create-item self-call use the JDK HttpURLConnection defaults of no connect and no read timeout. Both WebClient beans and the 20 per-call WebClient builders use the default connector with no connect or response timeout, and all 32 block() calls and one blockFirst() have no duration. Image URL HEAD checks open HttpURLConnection without timeouts, and the inbound JWKS load sets none. Blob clients set no RequestRetryOptions or timeout, and list and delete calls pass a null timeout, so per-try timeouts follow SDK defaults (no per-try bound, medium confidence).

Risk: Latency or a half-open connection at any of 19 HTTP dependencies or Blob Storage (CFS-A-011) holds Tomcat request threads, @Async executor threads and bulk-upload threads indefinitely. Because the calls run on shared request and executor threads (F-003, F-004), one slow dependency exhausts capacity for unrelated item APIs in the affected region, and readiness stays UP (F-005), so traffic keeps arriving. The pod does not recover until the remote side closes the socket or the pod restarts.

```yaml
finding:
  finding_id: F-001
  title: Outbound HTTP, token, JWKS and Blob Storage calls have no connect, read or overall deadline
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-AA-004 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-004
  related_control_ids:
  - HTTP-001
  - APIM-002
  - BLOB-002
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: http-client
    standard_id: SPRINGBOOT-HTTP-CLIENT
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-http-client.md
  - standard: apim
    standard_id: apim
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-apim.md
  - standard: storage-blob
    standard_id: storage-blob
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-storage-blob.md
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
  - control_id: APIM-002
    standard: apim
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: BLOB-002
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-019)
    apim: in_scope (approved_application_architecture_context)
    storage-blob: in_scope (approved_application_architecture_context)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: Both RestTemplate beans are built without a request factory or timeouts (restTemplate is new RestTemplate(); workflowRestTemplate uses a plain RestTemplateBuilder), so the APIM token request, the DCAT PUT, the BPN lookup, the workflow calls and the create-item self-call use the JDK HttpURLConnection defaults of no connect and no read timeout. Both WebClient beans and the 20 per-call WebClient builders use the default connector with no connect or response timeout, and all 32 block() calls and one blockFirst() have no duration. Image URL HEAD checks open HttpURLConnection without timeouts, and the inbound JWKS load sets none. Blob clients set no RequestRetryOptions or timeout, and list and delete calls pass a null timeout, so per-try timeouts follow SDK defaults (no per-try bound, medium confidence).
  risk_statement: Latency or a half-open connection at any of 19 HTTP dependencies or Blob Storage (CFS-A-011) holds Tomcat request threads, @Async executor threads and bulk-upload threads indefinitely. Because the calls run on shared request and executor threads (F-003, F-004), one slow dependency exhausts capacity for unrelated item APIs in the affected region, and readiness stays UP (F-005), so traffic keeps arriving. The pod does not recover until the remote side closes the socket or the pod restarts.
  implementation_boundary: 'Repository-owned client construction and call sites: RestTemplate and WebClient builders, per-call builders, HttpURLConnection usage and Blob client options. Step 2 does not set values; deadlines must be agreed with callers and with APIM and gateway limits, which are external (EG-E-002, EG-E-007).'
  evidence_boundary: Effective JVM system properties (sun.net.client.*, reactor.netty.*) and endpoint values are external (EG-E-004, EG-E-001); none is set in enabled-domain files. MongoDB driver timeouts are evaluated separately (MONGO-006, not_assessed). Db2 query timeouts fall under ARCH-CONFLICT-001 and the ibm-db2 registry gap.
  related_step1_items:
  - EG-E-001
  - EG-E-002
  - EG-E-004
  - EG-E-007
  - UNC-F-003
  - UNC-E-002
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - dependency_isolation
    - fault_tolerance
    failure_scenario: An HTTP dependency, the APIM token endpoint, the token issuer JWKS endpoint or Blob Storage becomes slow or stops responding without closing connections (CFS-A-011).
    target_architecture_element: TAE-A-009 APIM-mediated outbound calls; TAE-A-008 Azure Blob Storage dependency; TAE-A-001 AKS multi-region active-active deployment
    causal_mechanism: Unbounded connect and read waits on request and executor threads, with no caller deadline to cut them.
    material_impact: Thread exhaustion and stalled item, image and bulk operations in a region while it still reports ready; recovery depends on remote socket closure or pod restart.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows no deadline on any outbound call; the scenario is an approved credible failure (CFS-A-011) on approved target elements; the mechanism and the regional capacity impact are direct and specific to dependency isolation.
    credible_failure_scenario_refs:
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-001-01
    inventory_evidence_ref: EV-E-041
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java
    symbol: workflowRestTemplate
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 1a5f285aced81464d35c9809e336005f174e211e45f79adb5db215d8bc87e0c8
    original_line_range:
      start_line: 11
      end_line: 27
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "@Configuration\r\npublic class RestTemplateConfig {\r\n\r\n    @Bean(\"restTemplate\")\r\n    public RestTemplate restTemplate() {\r\n        return new RestTemplate();\r\n    }\r\n\r\n    @Bean(\"workflowRestTemplate\")\r\n    public RestTemplate workflowRestTemplate(WorkflowConfig workflowConfig) {\r\n        return new RestTemplateBuilder()\r\n                .defaultHeader(HttpHeaders.ACCEPT, MediaType.ALL_VALUE)\r\n                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)\r\n                .uriTemplateHandler(new DefaultUriBuilderFactory(workflowConfig.getBaseUrl()))\r\n                .build();\r\n    }\r\n}"
  - evidence_id: EV-F-001-02
    inventory_evidence_ref: EV-E-040
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/WebClientConfig.java
    symbol: getWebClient
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c7a9bc1799c66e5e2de082ec3d07b3dc9e8aa98250184568b8a647f706018909
    original_line_range:
      start_line: 14
      end_line: 43
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Configuration\r\n@Slf4j\r\npublic class WebClientConfig implements WebFluxConfigurer {\r\n\r\n    @Value(\"${1ws.gdsn.baseUrl}\")\r\n    private String gdsnBaseUrl;\r\n\r\n    @Value(\"${webclient.max-in-memory-size}\")\r\n    private int maxInMemorySize;\r\n\r\n    @Value(\"${meitem.batch.serviceToServiceBaseUrl}\")\r\n    private String serviceToServiceBaseUrl;\r\n\r\n    @Bean\r\n    @Primary\r\n    public WebClient getWebClient() {\r\n        return WebClient.builder().exchangeStrategies(ExchangeStrategies.builder()\r\n                .codecs(clientCodecConfigurer -> clientCodecConfigurer.defaultCodecs().maxInMemorySize(maxInMemorySize))\r\n                .build()).baseUrl(gdsnBaseUrl).defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)\r\n            .build();\r\n    }\r\n\r\n    @Bean\r\n    public WebClient emailSenderWebClient() {\r\n        return WebClient.builder()\r\n                .baseUrl(serviceToServiceBaseUrl)\r\n                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)\r\n                .build();\r\n    }\r\n}"
  - evidence_id: EV-F-001-03
    inventory_evidence_ref: EV-E-054
    repository_path: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
    symbol: getNextItem
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b3716e67cd3efb53b9bca72c2a85444002952fe3e8d70039cd887aafd8762a1a
    original_line_range:
      start_line: 421
      end_line: 434
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public NextItemResponse getNextItem() throws Exception {\r\n        try {\r\n            HttpEntity<ItemListRequest> reqHeader = new HttpEntity<>(headers);\r\n            URIBuilder uriBuilder = new URIBuilder(workflowConfig.getBaseUrl());\r\n            URI uri = uriBuilder.setPath(uriBuilder.getPath() + workflowConfig.getNextItemPath()).build();\r\n            log.info(\"Workflow service next item  endpoint : load balancer url : {} \", uriBuilder.getPath());\r\n\r\n            NextItemResponse nextItemResponse = WebClient.builder().build().get().uri(uri).headers(httpHeaders -> {\r\n                httpHeaders.addAll(reqHeader.getHeaders());\r\n                httpHeaders.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));\r\n            }).retrieve().bodyToMono(NextItemResponse.class).onErrorResume(e -> Mono.empty()).block();\r\n\r\n            log.info(\"Received next item response from Workflow service : {} \", objectMapper.writeValueAsString(nextItemResponse));\r\n            return nextItemResponse;"
  - evidence_id: EV-F-001-04
    inventory_evidence_ref: EV-E-062
    repository_path: source/src/main/java/com/albertsons/meitem/service/batch/v4Upload/impl/ItemBatchServiceV4Impl.java
    symbol: getBulkItemV4UploadResponse
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 335d87d8393b5ed2f394df2686d52331bc693417cf767467e7f191832d6a699e
    original_line_range:
      start_line: 35
      end_line: 60
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public BulkItemResponse getBulkItemV4UploadResponse(MultipartFile multipartFile) throws Exception{\r\n        String authRole = String.valueOf(RequestContextManager.getValue(GlobalConstants.AUTHROLE));\r\n        AuthRole role = AuthRole.fromCode(authRole);\r\n        String gln = httpServletRequest.getParameter(GlobalConstants.GLN) != null ? httpServletRequest.getParameter(GlobalConstants.GLN) : StringUtils.EMPTY;\r\n        String vendorName = httpServletRequest.getParameter(GlobalConstants.VENDOR_NAME) != null ? httpServletRequest.getParameter(GlobalConstants.VENDOR_NAME) : StringUtils.EMPTY;\r\n        String vendorNumber = \"\";\r\n        if (role == AuthRole.VENDOR_USER) {\r\n            vendorNumber =  ObjectUtils.isNotEmpty(RequestContextManager.getValue(GlobalConstants.VENDOR_ID)) ? String.valueOf(RequestContextManager.getValue(GlobalConstants.VENDOR_ID)) : ((List<String>) RequestContextManager.getValue(GlobalConstants.VENDOR_NUMBERS)).get(0);\r\n\r\n        } else {\r\n            vendorNumber = String.valueOf(RequestContextManager.getValue(GlobalConstants.VENDOR_ID));\r\n\r\n        }\r\n        WebClient webClient = WebClient.builder().baseUrl(baseUrl).exchangeStrategies(ExchangeStrategies.builder()\r\n                .codecs(codecs -> codecs.defaultCodecs().maxInMemorySize(unlimitedBuffer)).build()).build();\r\n        MultipartBodyBuilder builder = new MultipartBodyBuilder();\r\n        builder.part(GlobalConstants.FILE, multipartFile.getResource());\r\n        builder.part(GlobalConstants.VENDOR_NAME, vendorName);\r\n        builder.part(GlobalConstants.GLN, gln);\r\n        return webClient.post().uri(GlobalConstants.V4_UPLOAD_URI)\r\n                .header(HttpHeaders.CONTENT_TYPE, MediaType.MULTIPART_FORM_DATA_VALUE)\r\n                .header(GlobalConstants.AUTHROLE, String.valueOf(RequestContextManager.getValue(GlobalConstants.AUTHROLE)))\r\n                .header(GlobalConstants.VENDOR_NUMBER,vendorNumber)\r\n                .header(GlobalConstants.AUTHORIZATION,httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))\r\n                .body(BodyInserters.fromMultipartData(builder.build())).retrieve().bodyToMono(BulkItemResponse.class)\r\n                .block();"
  - evidence_id: EV-F-001-05
    inventory_evidence_ref: EV-E-083
    repository_path: source/src/main/java/com/albertsons/meitem/utils/APIMUtil.java
    symbol: getAPIMToken
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c92342fa2758e3b2a1008ca7e44ec18ab8223a45bc9e5348280272d6afae8490
    original_line_range:
      start_line: 30
      end_line: 58
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public String getAPIMToken(){\r\n        String token = \"\";\r\n        Map<String, String> configValues = apimConfig.getApim();\r\n        String uri = configValues.get(\"url\");\r\n      \r\n        HttpHeaders headers = setHeaders(configValues);\r\n        MultiValueMap<String,String> params = setParams(configValues);\r\n        HttpEntity<?> entity = new HttpEntity<>(params,headers);\r\n\r\n        try {\r\n            ResponseEntity<APIMTokenResponse> response = restTemplate.postForEntity(uri,entity,APIMTokenResponse.class);\r\n            if (response != null && response.getStatusCodeValue() == 200) {\r\n                APIMTokenResponse responseBody = response.getBody();\r\n                if (responseBody != null ) {\r\n                    token = responseBody.getAccess_token();\r\n                }\r\n            }\r\n        } catch (Exception e) {\r\n            log.error(\"caught Exception during rest template call\",e);\r\n        }\r\n\r\n        return token;\r\n    }\r\n\r\n    public MultiValueMap<String, String> setParams(Map<String, String> configValues) {\r\n        MultiValueMap<String, String> params = new LinkedMultiValueMap<>();\r\n        params.add(\"client_id\",configValues.get(\"clientId\"));\r\n        params.add(\"client_secret\",configValues.get(\"clientSecret\"));\r\n        params.add(\"grant_type\",configValues.get(\"grantType\"));"
  - evidence_id: EV-F-001-06
    inventory_evidence_ref: EV-E-089
    repository_path: source/src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java
    symbol: validateImageTemplateUrlCommon
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3674ec2bd7558e3858362a2103152f173591244f89e0c09cff42d92facf326b0
    original_line_range:
      start_line: 164
      end_line: 179
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private static boolean validateImageTemplateUrlCommon(String imageUrl) {\r\n        URL obj = null;\r\n        HttpURLConnection connection = null;\r\n        int responseCode = 0;\r\n        boolean isValid = false;\r\n        try {\r\n            obj = new URL(imageUrl);\r\n            connection = (HttpURLConnection) obj.openConnection();\r\n            connection.setRequestMethod(\"HEAD\");\r\n            responseCode = connection.getResponseCode();\r\n            connection.disconnect();\r\n            isValid = (responseCode == HttpStatus.OK.value());\r\n        } catch (IOException e) {\r\n            throw new ImageTemplateURLException(\"Exception during Validating imageURL \" + e);\r\n        }\r\n        return isValid;"
  - evidence_id: EV-F-001-07
    inventory_evidence_ref: EV-F-001
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java
    symbol: blobStorageContainerClient
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ae874a451a9f247c099397573c8ad696a897d2d40d0f7b4499876e682ce80d92
    original_line_range:
      start_line: 13
      end_line: 27
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Configuration\r\npublic class BlobConfiguration {\r\n\r\n    @Value(\"${blobStorageUrl}\")\r\n    String blobStorageUrl;\r\n\r\n    @Value(\"${blobContainer}\")\r\n    String blobContainer;\r\n\r\n    \r\n\t@Bean\r\n\tpublic BlobContainerClient blobStorageContainerClient() throws URISyntaxException {\r\n\t\tBlobServiceClient blobServiceClient = new BlobServiceClientBuilder().endpoint(blobStorageUrl).buildClient();\r\n\t\tSystem.out.println(\"In BlobConfiguration, blob container client received\");\r\n\t\treturn blobServiceClient.getBlobContainerClient(blobContainer);"
  - evidence_id: EV-F-001-08
    inventory_evidence_ref: EV-F-015
    repository_path: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
    symbol: listBlobsByHierarchy
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 325f9d080c4ebe8302a012886f571df0a673a2f63383c304c1b61264d96ec120
    original_line_range:
      start_line: 274
      end_line: 294
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        blobStorageContainerClient.listBlobsByHierarchy(prefix).forEach(blobItem -> {\r\n            String folderName = blobItem.getName();\r\n            if (!folderName.endsWith(\"/\")) return; // Only process folders\r\n            String sectionFolderPrefix = folderName + expectedSectionPath;\r\n            for (BlobItem sectionBlob : blobStorageContainerClient.listBlobs(new com.azure.storage.blob.models.ListBlobsOptions().setPrefix(sectionFolderPrefix), null)) {\r\n                if (sectionBlob == null) continue;\r\n                String blobName = sectionBlob.getName();\r\n                if (blobName == null) continue;\r\n                log.info(\"Deleting blob: {}\", blobName);\r\n                BlobClient blobClient = blobStorageContainerClient.getBlobClient(blobName);\r\n                if (blobClient.exists()) {\r\n                    blobClient.delete();\r\n                } else {\r\n                    log.info(\"Blob not found, skipping deletion: {}\", blobName);\r\n                }\r\n            }\r\n        });\r\n\r\n        List<DistributionSpreadsheetFileMetadataModel> metadataList = metadataRepository.findByUpcAndSection(upc, section)\r\n                .orElseThrow(() -> new MongodbDataNotFoundException(\"No metadata found for section: \" + section));\r\n        metadataRepository.deleteAll(metadataList);"
```

### F-002: Inbound token validation loads the issuer JWKS on every request and the DCAT path requests an APIM token per call, with no cache, timeout or last-known-good fallback

JwtTokenFilter runs at the highest precedence for every request whose URI is not in the externally supplied exclusion list and extracts claims through DynamicJwtTokenValidator.validateJwt. validateJwt derives the JWKS URL from the token issuer claim and calls JWKSet.load(URL) on every validation, with no cache, connect timeout or read timeout; any failure becomes VendorDetailsNotFoundInRequestException. On the image path, imageUrlsToDCAT calls APIMUtil.getAPIMToken before every DCAT push; getAPIMToken posts client credentials to the APIM token endpoint each time, caches nothing, and returns an empty string on any exception, which is then sent as the bearer token.

Risk: Every non-excluded inbound request in both regions depends synchronously on the token issuer JWKS endpoint. A slow or unavailable issuer (CFS-A-011) makes every authenticated item API fail or hang, in every region at once, with no last-known-good key set; issuer load scales with request rate. DCAT pushes fail during any APIM token endpoint disturbance and add one token request per push.

```yaml
finding:
  finding_id: F-002
  title: Inbound token validation loads the issuer JWKS on every request and the DCAT path requests an APIM token per call, with no cache, timeout or last-known-good fallback
  finding_status: verified
  severity: high
  severity_basis: primary control APP-TOKEN-001 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-TOKEN-001
  related_control_ids:
  - HTTP-006
  - HTTP-010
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
  - control_id: APP-TOKEN-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: HTTP-006
    standard: http-client
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: HTTP-010
    standard: http-client
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-019)
    apim: in_scope (approved_application_architecture_context)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: JwtTokenFilter runs at the highest precedence for every request whose URI is not in the externally supplied exclusion list and extracts claims through DynamicJwtTokenValidator.validateJwt. validateJwt derives the JWKS URL from the token issuer claim and calls JWKSet.load(URL) on every validation, with no cache, connect timeout or read timeout; any failure becomes VendorDetailsNotFoundInRequestException. On the image path, imageUrlsToDCAT calls APIMUtil.getAPIMToken before every DCAT push; getAPIMToken posts client credentials to the APIM token endpoint each time, caches nothing, and returns an empty string on any exception, which is then sent as the bearer token.
  risk_statement: Every non-excluded inbound request in both regions depends synchronously on the token issuer JWKS endpoint. A slow or unavailable issuer (CFS-A-011) makes every authenticated item API fail or hang, in every region at once, with no last-known-good key set; issuer load scales with request rate. DCAT pushes fail during any APIM token endpoint disturbance and add one token request per push.
  implementation_boundary: 'Repository-owned token validation and token acquisition: JWKS retrieval and caching in DynamicJwtTokenValidator, and token acquisition in APIMUtil. Step 2 does not choose a cache, key-rotation window or token lifetime; the issuer rotation contract and APIM token lifetime are external (EG-E-007).'
  evidence_boundary: The issuer URL comes from the inbound token; the exclusion list is external (EG-B-006, EG-G-002). Nimbus JWKSet.load defaults are unverified (UNC-E-002).
  related_step1_items:
  - EG-B-006
  - EG-G-002
  - EG-E-007
  - UNC-E-002
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - availability
    - dependency_isolation
    failure_scenario: The token issuer JWKS endpoint or the APIM token endpoint is slow or unavailable (CFS-A-011).
    target_architecture_element: TAE-A-001 AKS multi-region active-active deployment (inbound request path in both regions); TAE-A-009 APIM-mediated outbound calls
    causal_mechanism: A synchronous, unbounded network fetch of trust material and tokens on every request, with no cached value to fall back on.
    material_impact: All authenticated inbound traffic in both regions fails or stalls together during an issuer disturbance, and DCAT image pushes fail during token endpoint disturbance.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows the per-request fetch; the scenario is credible and approved (CFS-A-011); the coupling of every request to one remote endpoint is a direct availability and isolation mechanism, not a general quality concern.
    credible_failure_scenario_refs:
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-002-01
    inventory_evidence_ref: EV-E-010
    repository_path: source/src/main/java/com/albertsons/meitem/interceptor/DynamicJwtTokenValidator.java
    symbol: JWKSet.load
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b58e614813eed5ddc64bd384f9e9ece061d43a4d2352f8f166c2496c6ad94227
    original_line_range:
      start_line: 24
      end_line: 50
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "  public static Map<String, Object> validateJwt(String token) {\r\n    Map<String, Object> defaultClaims = new HashMap<>();\r\n    Instant start = Instant.now();\r\n    try {\r\n      JWT jwt = JWTParser.parse(token);\r\n      JWTClaimsSet jwtClaimsSet = jwt.getJWTClaimsSet();\r\n      Map<String, Object> claims = jwtClaimsSet.getClaims();\r\n\r\n      String issuer = jwtClaimsSet.getIssuer();\r\n      String jwksAdUrl = issuer.concat(\"/.well-known/keys\");\r\n      log.debug(\"DynamicJwtTokenValidator # validateJwt # JWKs Url - {}\", jwksAdUrl);\r\n      URL jwksUrl = new URL(jwksAdUrl);\r\n      JWKSet jwkSet = JWKSet.load(jwksUrl);\r\n      JWSObject jwsObject = (JWSObject) jwt;\r\n      String kid = jwsObject.getHeader().getKeyID();\r\n      JWK jwk = jwkSet.getKeyByKeyId(kid);\r\n      JWSVerifier verifier = new RSASSAVerifier(jwk.toRSAKey());\r\n\r\n      if (jwsObject.verify(verifier)) {\r\n        log.debug(\"DynamicJwtTokenValidator # validateJwt # Signature verified - {}\", kid);\r\n        defaultClaims = claims;\r\n      }\r\n    } catch (Exception e) {\r\n      log.error(\r\n          \"DynamicJwtTokenValidator # validateJwt # Error while processing the JWT details! {}\",\r\n          e.getMessage());\r\n      throw new VendorDetailsNotFoundInRequestException(\"Signature in token is Invalid!\");"
  - evidence_id: EV-F-002-02
    inventory_evidence_ref: EV-E-009
    repository_path: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java
    symbol: doFilter
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f3df2af7ad7e8504c31a04ccc52143c9b78cdc94b1e3880e1272021cd1ed16ee
    original_line_range:
      start_line: 74
      end_line: 88
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "  @Override\r\n  public void doFilter(\r\n          ServletRequest servletRequest, ServletResponse servletResponse, FilterChain chain)\r\n          throws IOException, ServletException {\r\n    HttpServletRequest request = (HttpServletRequest) servletRequest;\r\n    HttpServletResponse response = (HttpServletResponse) servletResponse;\r\n    Instant start = Instant.now();\r\n    if (checkForbidden(request, response)) {\r\n      return;\r\n    }\r\n    if (!shouldSkipFilter(request)) {\r\n      log.debug(\"JwtTokenFilter # doFilter # JwtTokenValidator proceeding with validation\");\r\n      if (\"OPTIONS\".equalsIgnoreCase(request.getMethod())) {\r\n        response.setStatus(HttpServletResponse.SC_OK);\r\n        chain.doFilter(request, response);"
  - evidence_id: EV-F-002-03
    inventory_evidence_ref: EV-E-083
    repository_path: source/src/main/java/com/albertsons/meitem/utils/APIMUtil.java
    symbol: getAPIMToken
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c92342fa2758e3b2a1008ca7e44ec18ab8223a45bc9e5348280272d6afae8490
    original_line_range:
      start_line: 30
      end_line: 58
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public String getAPIMToken(){\r\n        String token = \"\";\r\n        Map<String, String> configValues = apimConfig.getApim();\r\n        String uri = configValues.get(\"url\");\r\n      \r\n        HttpHeaders headers = setHeaders(configValues);\r\n        MultiValueMap<String,String> params = setParams(configValues);\r\n        HttpEntity<?> entity = new HttpEntity<>(params,headers);\r\n\r\n        try {\r\n            ResponseEntity<APIMTokenResponse> response = restTemplate.postForEntity(uri,entity,APIMTokenResponse.class);\r\n            if (response != null && response.getStatusCodeValue() == 200) {\r\n                APIMTokenResponse responseBody = response.getBody();\r\n                if (responseBody != null ) {\r\n                    token = responseBody.getAccess_token();\r\n                }\r\n            }\r\n        } catch (Exception e) {\r\n            log.error(\"caught Exception during rest template call\",e);\r\n        }\r\n\r\n        return token;\r\n    }\r\n\r\n    public MultiValueMap<String, String> setParams(Map<String, String> configValues) {\r\n        MultiValueMap<String, String> params = new LinkedMultiValueMap<>();\r\n        params.add(\"client_id\",configValues.get(\"clientId\"));\r\n        params.add(\"client_secret\",configValues.get(\"clientSecret\"));\r\n        params.add(\"grant_type\",configValues.get(\"grantType\"));"
  - evidence_id: EV-F-002-04
    inventory_evidence_ref: EV-E-086
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
    symbol: imageUrlsToDCAT
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7741b00279ce5a917aada7e6d43ae6d4a0c481edf0cef46543c30d1fe6d6da75
    original_line_range:
      start_line: 1059
      end_line: 1077
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "\tpublic DCATUpdateImageResponse imageUrlsToDCAT(String upc){\r\n\r\n\t\tboolean toggle =this.sendMSPImagesToDCAT();\r\n\t\tlog.info(\"The toggle value is : \" + toggle);\r\n\t\tif(toggle) {\r\n\t\t\tDCATUpdateImageRequest dcatUpdateImageRequest = this.getBlobUrlsByUpc(upc);\r\n\t\t\tString token = apimUtil.getAPIMToken();\r\n\t\t\tDCATUpdateImageResponse dcatUpdateImageResponse= dcatUtil.passInfoToDCAT(token, dcatUpdateImageRequest);\r\n\t\t\tString dcatDeliveryMessage = dcatUpdateImageResponse.getMessage();\r\n\t\t\tString dcatDeliveryStatus = \"\";\r\n  \t\tif(dcatUpdateImageResponse!=null && dcatUpdateImageResponse.getStatus().equalsIgnoreCase(\"OK\")){\r\n  \t\t\t    dcatDeliveryStatus = GlobalConstants.SUCCESSFUL;\r\n\t\t\t\tthis.updateEgressInfoToODS(upc,dcatDeliveryStatus,dcatDeliveryMessage);\r\n\t\t\t}else{\r\n\t\t\t\tdcatDeliveryStatus = GlobalConstants.FAILURE;\r\n\t\t\t\tthis.updateEgressInfoToODS(upc,dcatDeliveryStatus,dcatDeliveryMessage);\r\n\t\t\t}\r\n\r\n\t\t\treturn dcatUpdateImageResponse;"
```

### F-003: Outbound clients are built per call and share default connection resources with no bulkhead, concurrency limit or circuit breaker

Twenty call sites build a new WebClient per call with WebClient.builder().build() or WebClient.create() (for example the enrichment-gateway GET, vendor-name lookups and the partner email POST), all on the default shared Reactor Netty connector. The default restTemplate bean is shared by the APIM token request, the DCAT update, the DCAT BPN lookup and the create-item self-call. BlobUtil and DigitalAssetsServiceImpl construct a new BlobServiceClient from the connection string on every call. The build declares no resilience4j, circuit breaker, bulkhead or rate limiter, and no semaphore or concurrency limit guards any dependency.

Risk: When one dependency degrades (CFS-A-011), calls to it accumulate on shared request and executor threads and shared connection resources with no limit, so unrelated dependencies and item APIs in the same pod lose capacity. Repeated client construction adds connection setup and memory churn under load, and no breaker stops traffic to a failing dependency, so retries by callers and the bulk loop keep load on it.

```yaml
finding:
  finding_id: F-003
  title: Outbound clients are built per call and share default connection resources with no bulkhead, concurrency limit or circuit breaker
  finding_status: verified
  severity: high
  severity_basis: primary control APP-AA-006 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-006
  related_control_ids:
  - APP-HTTP-002
  - HTTP-003
  - APIM-004
  - APIM-018
  - BLOB-017
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: http-client
    standard_id: SPRINGBOOT-HTTP-CLIENT
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-http-client.md
  - standard: apim
    standard_id: apim
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-apim.md
  - standard: storage-blob
    standard_id: storage-blob
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-storage-blob.md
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
  - control_id: APIM-004
    standard: apim
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APIM-018
    standard: apim
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: BLOB-017
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-019)
    apim: in_scope (approved_application_architecture_context)
    storage-blob: in_scope (approved_application_architecture_context)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: Twenty call sites build a new WebClient per call with WebClient.builder().build() or WebClient.create() (for example the enrichment-gateway GET, vendor-name lookups and the partner email POST), all on the default shared Reactor Netty connector. The default restTemplate bean is shared by the APIM token request, the DCAT update, the DCAT BPN lookup and the create-item self-call. BlobUtil and DigitalAssetsServiceImpl construct a new BlobServiceClient from the connection string on every call. The build declares no resilience4j, circuit breaker, bulkhead or rate limiter, and no semaphore or concurrency limit guards any dependency.
  risk_statement: When one dependency degrades (CFS-A-011), calls to it accumulate on shared request and executor threads and shared connection resources with no limit, so unrelated dependencies and item APIs in the same pod lose capacity. Repeated client construction adds connection setup and memory churn under load, and no breaker stops traffic to a failing dependency, so retries by callers and the bulk loop keep load on it.
  implementation_boundary: 'Repository-owned client construction and isolation: reuse of WebClient, RestTemplate and Blob clients per dependency, per-dependency pools and limits. Step 2 does not choose a library or limits; pool and concurrency budgets need capacity data that is external.'
  evidence_boundary: Reactor Netty and JDK defaults are not set in enabled-domain files (EG-E-004). Whether Istio provides connection limits is integration-dependent (AKS-ISTIO-009, not_assessed).
  related_step1_items:
  - EG-E-004
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - dependency_isolation
    - overload_protection
    failure_scenario: One HTTP dependency or Blob Storage degrades while others remain healthy (CFS-A-011).
    target_architecture_element: TAE-A-009 APIM-mediated outbound calls; TAE-A-008 Azure Blob Storage dependency
    causal_mechanism: Shared default client resources and threads with no per-dependency limit or breaker let one failing dependency consume capacity needed by others.
    material_impact: Cross-dependency capacity loss and amplified load on the failing dependency within a region.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows the absence of isolation on approved in-scope dependencies; the failure scenario and the shared-resource mechanism are specific to dependency isolation.
    credible_failure_scenario_refs:
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-003-01
    inventory_evidence_ref: EV-E-067
    repository_path: source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java
    symbol: fetchExternalApiData
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ed661bbb9ffb4e3a75f01e3b6932a9dd1169453296953c184da995d4cb639452
    original_line_range:
      start_line: 957
      end_line: 967
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    public String fetchExternalApiData(EnrichInfoRequest enrichInfoRequest) throws IOException {\r\n        List<String> requestForExternalApi = generateRequestForExternalApi(enrichInfoRequest.getExternalApiRequests());\r\n        UriComponentsBuilder uriComponentsBuilder = buildUri(requestForExternalApi);\r\n        webClient = WebClient.builder().build();\r\n\r\n        return webClient.get()\r\n                .uri(uriComponentsBuilder.toUriString())\r\n                .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)\r\n                .retrieve()\r\n                .bodyToMono(String.class)\r\n                .block();"
  - evidence_id: EV-F-003-02
    inventory_evidence_ref: EV-E-075
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java
    symbol: getVendorName
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3d7afa6210de3de9cfb7bcdaa03cb787e3dec9f9303aaa6c226c5c61cd80720f
    original_line_range:
      start_line: 1244
      end_line: 1254
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public String getVendorName(String vendorNumber, String email){\r\n        try {\r\n            URIBuilder uriBuilder = new URIBuilder(vendorBaseUrl);\r\n            URI uri = uriBuilder.setPath(uriBuilder.getPath() + \"user/vendor\").addParameter(\"email\",email).build();\r\n            VendorResponse vendorResponse = WebClient.builder().build().get()\r\n                    .uri(uri)\r\n                    .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))\r\n                    .retrieve()\r\n                    .bodyToMono(VendorResponse.class)\r\n                    .onErrorResume(e -> Mono.empty())\r\n                    .block();"
  - evidence_id: EV-F-003-03
    inventory_evidence_ref: EV-E-070
    repository_path: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
    symbol: invokePartnerPodEmailService
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 420c70849497e0c741a72db98fc05891701d7df815fbafcd4b036afd54660e26
    original_line_range:
      start_line: 211
      end_line: 225
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private void invokePartnerPodEmailService(SendEmailForItemActionsRequest sendEmailForItemActionsRequest, String templateBody, Optional<ItemActionEmailTemplates> emailTemplate) {\r\n        WebClient webClient = WebClient.create(partnerPodConfig.getBaseUrl());\r\n        Mono<String> emailBodyMono = Mono.just(templateBody);\r\n        webClient.post().uri(uriBuilder -> uriBuilder.path(partnerPodConfig.getEmailServicePath())\r\n                        .queryParam(GlobalConstants.SUBJECT, emailTemplate.get().getEmailSubject())\r\n                        .queryParam(GlobalConstants.RECIPIENTS, sendEmailForItemActionsRequest.getRecipientEmail())\r\n                        .build())\r\n                .header(HttpHeaders.CONTENT_TYPE, MediaType.TEXT_HTML_VALUE)\r\n                .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))\r\n                .header(GlobalConstants.SUBSCRIPTION_KEY, partnerPodConfig.getSubscriptionKey())\r\n                .body(emailBodyMono, new ParameterizedTypeReference<String>() {\r\n                })\r\n                .retrieve()\r\n                .bodyToMono(String.class)\r\n                .block();"
  - evidence_id: EV-F-003-04
    inventory_evidence_ref: EV-E-041
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java
    symbol: workflowRestTemplate
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 1a5f285aced81464d35c9809e336005f174e211e45f79adb5db215d8bc87e0c8
    original_line_range:
      start_line: 11
      end_line: 27
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Configuration\r\npublic class RestTemplateConfig {\r\n\r\n    @Bean(\"restTemplate\")\r\n    public RestTemplate restTemplate() {\r\n        return new RestTemplate();\r\n    }\r\n\r\n    @Bean(\"workflowRestTemplate\")\r\n    public RestTemplate workflowRestTemplate(WorkflowConfig workflowConfig) {\r\n        return new RestTemplateBuilder()\r\n                .defaultHeader(HttpHeaders.ACCEPT, MediaType.ALL_VALUE)\r\n                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)\r\n                .uriTemplateHandler(new DefaultUriBuilderFactory(workflowConfig.getBaseUrl()))\r\n                .build();\r\n    }\r\n}"
  - evidence_id: EV-F-003-05
    inventory_evidence_ref: EV-F-005
    repository_path: source/src/main/java/com/albertsons/meitem/utils/BlobUtil.java
    symbol: getBlobContainerClient
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ffb52e2771f74a26a3e8bdc4f8ab87db328d5088ced4ee86d51bbb954769bdaa
    original_line_range:
      start_line: 18
      end_line: 35
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Value(\"${azure.storage.account-name}\")\r\n    private String storageAccountName;\r\n\r\n    @Value(\"${azure.storage.account-key}\")\r\n    private String storageAccountKey;\r\n\r\n    @Value(\"${azure.storage.blob-container-name}\")\r\n    private String blobContainerName;\r\n\r\n    @Value(\"${azure.storage.connection-string}\")\r\n    private String storageConnectionString;\r\n\r\n    private BlobServiceClientBuilder blobServiceClientBuilder;\r\n\r\n    public BlobContainerClient getBlobContainerClient() {\r\n        BlobServiceClient blobServiceClient = new BlobServiceClientBuilder().connectionString(storageConnectionString).buildClient();\r\n        BlobContainerClient blobContainerClient = blobServiceClient.getBlobContainerClient(blobContainerName);\r\n        return blobContainerClient;"
  - evidence_id: EV-F-003-06
    inventory_evidence_ref: EV-F-006
    repository_path: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
    symbol: getBlobContainerClient
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 5dcbd99ebea0d4d0796e761601a126362a2df7fe2382eab98dc60ec7f71e40ef
    original_line_range:
      start_line: 36
      end_line: 48
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Value(\"${azure.storage.blob-container-name}\")\r\n    String blobContainerName;\r\n\r\n    @Value(\"${azure.storage.connection-string}\")\r\n    String storageConnectionString;\r\n\r\n    BlobServiceClientBuilder blobServiceClientBuilder;\r\n\r\n\r\n    public BlobContainerClient getBlobContainerClient() {\r\n        log.info(\"Getting Blob Container client.\");\r\n        BlobServiceClient blobServiceClient = new BlobServiceClientBuilder().connectionString(storageConnectionString).buildClient();\r\n        return blobServiceClient.getBlobContainerClient(blobContainerName);"
  - evidence_id: EV-F-003-07
    inventory_evidence_ref: EV-E-093
    repository_path: source/build.gradle
    symbol: spring-boot-starter-webflux
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 116ca1fbfbc1d37aff312e28a727f8421f1b9ba8a9af91795c81338b07197d55
    original_line_range:
      start_line: 47
      end_line: 66
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.springframework.retry:spring-retry:1.3.1'\r\n    implementation 'org.springframework.kafka:spring-kafka:3.2.4'\r\n    implementation 'org.springframework.boot:spring-boot-starter-mail'\r\n    implementation 'com.ibm.db2.jcc:db2jcc:db2jcc4'\r\n    implementation 'org.projectlombok:lombok:1.18.32'\r\n    implementation ('org.owasp.encoder:encoder:1.2.3'){exclude group: 'javax.servlet', module: 'servlet-api'}\r\n    implementation 'org.springframework.boot:spring-boot-starter-security'\r\n    implementation('org.owasp.esapi:esapi:2.5.3.0:jakarta') {\r\n        exclude group: 'javax.servlet', module: 'javax.servlet-api'\r\n        exclude group: 'org.slf4j', module: 'slf4j-api'\r\n    }\r\n    implementation 'org.modelmapper:modelmapper:3.1.0'\r\n    implementation 'org.apache.commons:commons-lang3:3.13.0'\r\n    implementation 'io.micrometer:micrometer-registry-prometheus:1.12.5'\r\n    implementation 'org.apache.directory.studio:org.apache.commons.codec:1.8'\r\n    implementation 'org.springframework.boot:spring-boot-starter-webflux'\r\n    implementation 'io.netty:netty-handler:4.1.118.Final'\r\n    implementation 'org.apache.tomcat.embed:tomcat-embed-core:10.1.42'\r\n    implementation 'org.springframework:spring-webmvc:6.1.14'\r\n    implementation 'org.springframework:spring-webflux:6.1.14'"
```

### F-004: Blocking MongoDB and HTTP work runs on the JVM common pool, an unbounded-queue executor, a never-shut-down static pool, and self-invoked @Async methods

GtinSearchResolverImpl fans out up to six MongoDB queries with CompletableFuture.supplyAsync without an executor and joins without a timeout; WarehouseDistributionServiceImpl and AsyncTodoListPopulationServiceImpl do the same, the latter nesting supplyAsync inside an @Async method; 31 parallel-stream sites also use the common ForkJoinPool. ManageItemListService holds a static Executors.newFixedThreadPool(8) with an unbounded queue that is never shut down, and request threads join its futures without a timeout. The threadPoolExecutor bean sets no queue capacity, so its queue is unbounded and the configured 1000-thread maximum never applies. The default @Async executor is created inside AsyncConfigurer.getAsyncExecutor and is not a bean. sendEmailForSingleItem, getTransientItemList and getItemListAndCountMap are @Async but self-invoked, so they run synchronously on the caller thread, and getItemListAndCountMap returns a Map.

Risk: Under MongoDB or HTTP latency (CFS-A-002, CFS-A-011), blocking work saturates the shared common pool, which is also used by every parallel stream in the JVM, and request threads wait on joins with no bound. Unbounded queues hide overload until memory or latency fails, and work believed to be asynchronous blocks request threads. A zone primary election or a slow dependency therefore spreads to unrelated requests in the pod.

```yaml
finding:
  finding_id: F-004
  title: Blocking MongoDB and HTTP work runs on the JVM common pool, an unbounded-queue executor, a never-shut-down static pool, and self-invoked @Async methods
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-HTTP-001 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-HTTP-001
  related_control_ids:
  - HTTP-002
  - APP-ASYNC-001
  - APP-ASYNC-002
  - JVM-010
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: http-client
    standard_id: SPRINGBOOT-HTTP-CLIENT
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-http-client.md
  - standard: jvm-runtime
    standard_id: JVM-RUNTIME-RESILIENCY
    version: 1.1.0
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  control_activation:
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
  - control_id: APP-ASYNC-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-ASYNC-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: JVM-010
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-019)
    jvm-runtime: runtime standard (no shared-service scope block)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: GtinSearchResolverImpl fans out up to six MongoDB queries with CompletableFuture.supplyAsync without an executor and joins without a timeout; WarehouseDistributionServiceImpl and AsyncTodoListPopulationServiceImpl do the same, the latter nesting supplyAsync inside an @Async method; 31 parallel-stream sites also use the common ForkJoinPool. ManageItemListService holds a static Executors.newFixedThreadPool(8) with an unbounded queue that is never shut down, and request threads join its futures without a timeout. The threadPoolExecutor bean sets no queue capacity, so its queue is unbounded and the configured 1000-thread maximum never applies. The default @Async executor is created inside AsyncConfigurer.getAsyncExecutor and is not a bean. sendEmailForSingleItem, getTransientItemList and getItemListAndCountMap are @Async but self-invoked, so they run synchronously on the caller thread, and getItemListAndCountMap returns a Map.
  risk_statement: Under MongoDB or HTTP latency (CFS-A-002, CFS-A-011), blocking work saturates the shared common pool, which is also used by every parallel stream in the JVM, and request threads wait on joins with no bound. Unbounded queues hide overload until memory or latency fails, and work believed to be asynchronous blocks request threads. A zone primary election or a slow dependency therefore spreads to unrelated requests in the pod.
  implementation_boundary: Repository-owned executor choice and configuration for the listed call sites, queue bounds and rejection behavior, and @Async invocation through the proxy. Step 2 does not size pools; sizes need workload data.
  evidence_boundary: Effective processor count, which sizes the common pool, depends on container CPU limits and flags outside the enabled scope (JVM-002, not_assessed).
  related_step1_items:
  - UNC-F-005
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - overload_protection
    - dependency_isolation
    failure_scenario: MongoDB server selection pauses during a zone election, or an HTTP dependency slows (CFS-A-002, CFS-A-011).
    target_architecture_element: TAE-A-003 MongoDB Atlas Global Cluster; TAE-A-002 JVM runtime on AKS with bounded resource strategy
    causal_mechanism: Blocking calls on the shared common pool and unbounded queues, joined without timeouts on request threads.
    material_impact: Pod-wide saturation and unbounded queue growth that turns a dependency slowdown into request failure across unrelated APIs.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows the executor routing and unbounded queues; the approved failure scenarios directly drive the saturation mechanism; the impact is overload of the regional serving path.
    credible_failure_scenario_refs:
    - CFS-A-002
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-004-01
    inventory_evidence_ref: EV-F-046
    repository_path: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
    symbol: supplyAsync
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6283d3214de37867b60e25e974175890c155ac25a0d16f2a705bee19fa2c27dc
    original_line_range:
      start_line: 78
      end_line: 105
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private FanOutResult fanOut(List<String> terms, int perStoreLimit) {\r\n        Set<Store> stores = properties.getStores();\r\n        if (stores.isEmpty()) {\r\n            log.warn(\"gtin search ran with no stores configured - check meitem.gtin-search.stores\");\r\n            return new FanOutResult(List.of(), false);\r\n        }\r\n\r\n        List<CompletableFuture<List<GtinMatch>>> futures = new ArrayList<>();\r\n        if (stores.contains(Store.HIERARCHY_V2)) {\r\n            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findHierarchyApproved(terms, perStoreLimit)));\r\n        }\r\n        if (stores.contains(Store.TRANSIENT_HIERARCHY_V2)) {\r\n            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findHierarchyTransient(terms, perStoreLimit)));\r\n        }\r\n        if (stores.contains(Store.CONSUMER_UNITS)) {\r\n            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findConsumerUnitApproved(terms, perStoreLimit)));\r\n        }\r\n        if (stores.contains(Store.TRANSIENT_CONSUMER_UNITS)) {\r\n            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findConsumerUnitTransient(terms, perStoreLimit)));\r\n        }\r\n        if (stores.contains(Store.ITEM_UPC)) {\r\n            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findItemUpcApproved(terms, perStoreLimit)));\r\n        }\r\n        if (stores.contains(Store.TRANSIENT_ITEM_UPC)) {\r\n            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findItemUpcTransient(terms, perStoreLimit)));\r\n        }\r\n\r\n        CompletableFuture.allOf(futures.toArray(new CompletableFuture[0])).join();"
  - evidence_id: EV-F-004-02
    inventory_evidence_ref: EV-F-047
    repository_path: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java
    symbol: supplyAsync
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 51bae8a413cbe7f8b1601616feecccf93d1bae842ab524d5b505eff18d2c85ce
    original_line_range:
      start_line: 1288
      end_line: 1303
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        CompletableFuture<List<TransientConsumerUnit>> transientConsumerUnitsFuture = CompletableFuture.supplyAsync(() ->\r\n                mongoTemplate.find(\r\n                        Query.query(Criteria.where(\"corporateItemCode\").in(corporateItemCodes).and(\"itemId\").is(itemId)),\r\n                        TransientConsumerUnit.class\r\n                )\r\n        );\r\n        CompletableFuture<List<ItemConsumerUnit>> itemConsumerUnitsFuture = CompletableFuture.supplyAsync(() ->\r\n                mongoTemplate.find(\r\n                        Query.query(Criteria.where(\"corporateItemCode\").in(corporateItemCodes).and(\"itemId\").is(itemId)),\r\n                        ItemConsumerUnit.class\r\n                )\r\n        );\r\n\r\n        // Wait for both queries to complete\r\n        List<TransientConsumerUnit> transientConsumerUnits = transientConsumerUnitsFuture.join();\r\n        List<ItemConsumerUnit> itemConsumerUnits = itemConsumerUnitsFuture.join();"
  - evidence_id: EV-F-004-03
    inventory_evidence_ref: EV-F-048
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java
    symbol: getItems
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 84324f85cc836431f54c998c4a9d61d57964c81062a47f7a26bdfd1877a10c4f
    original_line_range:
      start_line: 99
      end_line: 110
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Async\r\n    public CompletableFuture<List<Item>> getItems(List<String> itemIdList, AuthRole role,\r\n                                           String userId, ToDoListRequest toDoListRequest,\r\n                                           List<String> vendorNumbers) {\r\n\r\n\r\n        log.info(\"Start : Retrieve Transient Items based on Items Ids from workflow service.\");\r\n\r\n        // Remove RevisionItems\r\n        //TODO - need to discuss with business  excludeRevisionItems(role, transientModels);\r\n\r\n        return CompletableFuture.supplyAsync(() ->"
  - evidence_id: EV-F-004-04
    inventory_evidence_ref: EV-F-045
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
    symbol: manageItemListExecutor
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 39a69a10114925ce499a05d84b37747fb0c308ca8f933a992480bfa3482a4159
    original_line_range:
      start_line: 248
      end_line: 262
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        CompletableFuture<Set<String>> declinedFuture = CompletableFuture\r\n                .supplyAsync(() -> getDeclinedItemIdsBatch(itemIds), manageItemListExecutor);\r\n\r\n        CompletableFuture<Set<String>> multiUpcFuture = isMultiUpcActive\r\n                ? CompletableFuture.supplyAsync(() -> getMultiUpcItemIdsBatch(items), manageItemListExecutor)\r\n                : CompletableFuture.completedFuture(Set.of());\r\n\r\n        // Non-DB work runs on main thread WHILE DB calls execute in parallel\r\n        updateWorkflowDisplayText(role, items);\r\n        if (isMaintenanceActive) updateMaintenanceRibbonText(role, items);\r\n        if (!isFreshNavigationActive) updateItemNavigationType(viewItemListResponse);\r\n\r\n        // Wait for both parallel DB results\r\n        Set<String> declinedItemIds = declinedFuture.join();\r\n        Set<String> multiUpcItemIds = multiUpcFuture.join();"
  - evidence_id: EV-F-004-05
    inventory_evidence_ref: EV-F-044
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
    symbol: newFixedThreadPool
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 97957cda6191537bf67b41ced9f9ef348e715050e5645795be62c8dd346c5513
    original_line_range:
      start_line: 200
      end_line: 200
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private static final ExecutorService manageItemListExecutor = Executors.newFixedThreadPool(8);"
  - evidence_id: EV-F-004-06
    inventory_evidence_ref: EV-F-043
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java
    symbol: threadPoolExecutor
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a647ce9e2971329f565e7fbe4494fb7f888f49ca0069218c12c1fd191d249f25
    original_line_range:
      start_line: 11
      end_line: 22
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Bean(\"threadPoolExecutor\")\r\n    public TaskExecutor getThreadPoolExecutor() {\r\n        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();\r\n        executor.setCorePoolSize(10);\r\n        executor.setMaxPoolSize(1000);\r\n        executor.setAllowCoreThreadTimeOut(false);\r\n        executor.setKeepAliveSeconds(120);\r\n        executor.setThreadNamePrefix(\"Report-task-\");\r\n        executor.setAwaitTerminationSeconds(600);\r\n        executor.setWaitForTasksToCompleteOnShutdown(true);\r\n        executor.initialize();\r\n        return executor;"
  - evidence_id: EV-F-004-07
    inventory_evidence_ref: EV-F-055
    repository_path: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
    symbol: sendEmailForSingleItem
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e543ee628e5586fc9a8215d62b0bf6e00f55f580ba481b087a192cb9d9b83991
    original_line_range:
      start_line: 162
      end_line: 166
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        Optional.ofNullable(itemCommunicationEventsModel.getEventName())\r\n                .filter(communicationEventName ->  EmailRequiredTransitions.getNames().contains(communicationEventName.toLowerCase()))\r\n                .ifPresent(communicationEventName -> {\r\n                    log.info(\"SendEmailForSingleItem: Started for itemId: {} with event: {}\", itemCommunicationEventsModel.getItemId(), eventName);\r\n                    sendEmailForSingleItem(itemCommunicationEventsModel, headers);"
  - evidence_id: EV-F-004-08
    inventory_evidence_ref: EV-F-062
    repository_path: source/src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java
    symbol: getTransientItemList
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 21f5e1f6ade2ea631522951674df0d0360603b774c50feaa4de0d8d62fc6f5d4
    original_line_range:
      start_line: 183
      end_line: 183
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "\t\t\t\tCompletableFuture<List<ItemTransientModel>> transientItemList = getTransientItemList("
```

### F-005: Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready

Probes are enabled through the deprecated alias management.health.probes.enabled, which Spring Boot still reads (S2-FWV-001). No management.endpoint.health.group key exists, so the readiness group contains only readinessState and the liveness group only livenessState. The mongo health contributor (one child per MongoTemplate, mongoTemplate and mongoTemplateSecondary) participates only in the aggregate /item/management/health endpoint. No custom health indicator or availability event exists.

Risk: The approved Atlas contract requires readiness to reflect whether the driver can select a server through topology discovery, while liveness never depends on MongoDB (EV-A-069). When a pod or region cannot reach any MongoDB server (CFS-A-001, CFS-A-002 with quorum loss), /item/management/health/readiness stays UP, so the platform keeps routing item traffic to pods whose authoritative store is unusable instead of shifting it to the healthy region.

```yaml
finding:
  finding_id: F-005
  title: Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready
  finding_status: verified
  severity: critical
  severity_basis: primary control MONGO-014 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: MONGO-014
  related_control_ids:
  - APP-AA-007
  - AKS-ISTIO-001
  - AKS-ISTIO-003
  standards:
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  control_activation:
  - control_id: MONGO-014
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-AA-007
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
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
  shared_service_scope:
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
    application: master standard (application scope)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: Probes are enabled through the deprecated alias management.health.probes.enabled, which Spring Boot still reads (S2-FWV-001). No management.endpoint.health.group key exists, so the readiness group contains only readinessState and the liveness group only livenessState. The mongo health contributor (one child per MongoTemplate, mongoTemplate and mongoTemplateSecondary) participates only in the aggregate /item/management/health endpoint. No custom health indicator or availability event exists.
  risk_statement: The approved Atlas contract requires readiness to reflect whether the driver can select a server through topology discovery, while liveness never depends on MongoDB (EV-A-069). When a pod or region cannot reach any MongoDB server (CFS-A-001, CFS-A-002 with quorum loss), /item/management/health/readiness stays UP, so the platform keeps routing item traffic to pods whose authoritative store is unusable instead of shifting it to the healthy region.
  implementation_boundary: Repository-owned health group configuration and any MongoDB readiness contributor. Step 2 does not decide whether the secondary database participates or how one zone election is treated; the Atlas contract says that one zone primary loss alone must not make every pod unready.
  evidence_boundary: Whether the deployed readiness probe targets the readiness group or the aggregate endpoint is external (EG-G-001); if it targets the aggregate endpoint, MongoDB already participates, but the same aggregate would then also drive liveness if used there. The health check bound depends on unresolved driver settings (EG-G-007).
  related_step1_items:
  - EG-G-001
  - EG-G-007
  - UNC-G-008
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - traffic_eligibility
    - availability
    failure_scenario: A pod or region loses MongoDB server selection while the other region remains healthy (CFS-A-001, CFS-A-002).
    target_architecture_element: TAE-A-003 MongoDB Atlas Global Cluster; TAE-A-004 driver topology discovery connectivity; TAE-A-001 AKS multi-region active-active deployment
    causal_mechanism: The readiness group excludes every dependency signal, so readiness cannot change on MongoDB loss.
    material_impact: Traffic continues to pods that cannot serve item APIs, so regional failover through traffic eligibility does not happen.
    non_resiliency_category: not_applicable
    classification_rationale: Repository configuration contradicts the approved readiness contract for an approved target element; the mechanism and the traffic-eligibility impact are direct.
    credible_failure_scenario_refs:
    - CFS-A-001
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-005-01
    inventory_evidence_ref: EV-G-019
    repository_path: source/src/main/resources/application.yml
    symbol: probes
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 42318d51f14a137c7baad8e07a9cb9b525a5110339103e8ac1f094773c62da93
    original_line_range:
      start_line: 23
      end_line: 24
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    probes:\r\n      enabled: true"
  - evidence_id: EV-F-005-02
    inventory_evidence_ref: EV-G-015
    repository_path: source/src/main/resources/application.yml
    symbol: base-path
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: dbcaba4cd57081288f57b326a913d50d4cc0628c7d7e6a1c63424271f4aa0c2d
    original_line_range:
      start_line: 12
      end_line: 16
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "  endpoints:\r\n    web:\r\n      exposure:\r\n        include: [ 'health', 'info', 'prometheus', 'metrics' ]\r\n      base-path: /management"
  - evidence_id: EV-F-005-03
    inventory_evidence_ref: EV-G-040
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
    symbol: mongoTemplate
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c0aded4939ef210cfb02c5f4917fef2a8dfeaceac959de018967cdfba891a39a
    original_line_range:
      start_line: 51
      end_line: 69
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Primary\r\n    @Bean\r\n    public MongoClient mongoClient() {\r\n        String connectionString = urlPrefix + username + \":\" + password + \"@\" + mongoDbHost;\r\n        return MongoClients.create(new ConnectionString(connectionString));\r\n    }\r\n\r\n    //For primary mongo client  template\r\n    @Primary\r\n    @Bean (name = \"mongoTemplate\")\r\n    public MongoTemplate mongoTemplate() {\r\n        MongoTemplate mongoTemplate = new MongoTemplate(mongoClient(), mongoDbName);\r\n        MappingMongoConverter converter = (MappingMongoConverter) mongoTemplate.getConverter();\r\n        mongoTemplate.setSessionSynchronization(SessionSynchronization.ALWAYS);\r\n        converter.setMapKeyDotReplacement(\".\");\r\n        converter.setCustomConversions(customConversions());\r\n        converter.afterPropertiesSet();\r\n        return mongoTemplate;\r\n    }"
  - evidence_id: EV-F-005-04
    inventory_evidence_ref: EV-G-041
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java
    symbol: mongoTemplateSecondary
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: ab3236036287c89f67fd0bfcdb56f3e9ba56aef2adbded464874597e5c6fa15c
    original_line_range:
      start_line: 48
      end_line: 65
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Bean(name = \"mongoClientSecondary\")\r\n    public MongoClient mongoClientSecondary() {\r\n        StringBuilder connectionStringBuilder = new StringBuilder();\r\n        connectionStringBuilder.append(urlPrefix).append(username).append(\":\").append(password).append(\"@\").append(mongoDbHost);\r\n        String connectionString = connectionStringBuilder.toString();\r\n        return MongoClients.create(new ConnectionString(connectionString));\r\n    }\r\n    // For secondary mongo client  template\r\n    @Bean(name = \"mongoTemplateSecondary\")\r\n    public MongoTemplate mongoTemplateSecondary() {\r\n        MongoTemplate mongoTemplateSec = new MongoTemplate(mongoClientSecondary(), mongoDbName);\r\n        MappingMongoConverter converter = (MappingMongoConverter) mongoTemplateSec.getConverter();\r\n        mongoTemplateSec.setSessionSynchronization(SessionSynchronization.ALWAYS);\r\n        converter.setMapKeyDotReplacement(\".\");\r\n        converter.setCustomConversions(customConversionsSecondary());\r\n        converter.afterPropertiesSet();\r\n        return mongoTemplateSec;\r\n    }"
  - evidence_id: EV-F-005-05
    inventory_evidence_ref: EV-G-017
    repository_path: source/src/main/resources/application.yml
    symbol: 'db:'
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 31c68e39eef64e26d15d99b4888408dce0111c1dd4d2c6f2d344a2e6229f93cb
    original_line_range:
      start_line: 19
      end_line: 20
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    db:\r\n      enabled: false"
```

### F-006: Termination and pod loss abandon in-flight requests, queued async work and in-process bulk uploads without drain, checkpoint or recovery

No server.shutdown or spring.lifecycle.timeout-per-shutdown-phase key exists, so the Spring Boot 3.3.x default server.shutdown immediate applies (verified 3.2.0 metadata immediate and 3.4.12 graceful; medium confidence for 3.3.x). The default @Async executor, which runs bulk uploads, audit-log writes, workflow lifecycle updates, the Optiva publish and create-item proxies, is created outside the bean lifecycle and sets no wait-for-tasks or await-termination. The static item-list pool is never shut down, the spreadsheet-info PUT is fire-and-forget, and the threadPoolExecutor bean waits up to 600 s. Bulk upload v1 returns 202 and then processes items in one @Async loop whose progress lives only in local variables; the final error count is written when the loop ends and no claim, checkpoint or resume marker exists.

Risk: On every rolling update, scale-in or eviction (CFS-A-010), and on pod or region loss (CFS-A-001), in-flight requests such as multipart forwards and DSD uploads are cut, queued audit and workflow updates and Optiva messages are dropped, and accepted bulk uploads stop part-way. Callers already received 201 or 202, nothing records which items remain, and a resubmission cannot distinguish completed from pending items, so recovery is manual and may duplicate creations (F-011).

```yaml
finding:
  finding_id: F-006
  title: Termination and pod loss abandon in-flight requests, queued async work and in-process bulk uploads without drain, checkpoint or recovery
  finding_status: verified
  severity: critical
  severity_basis: primary control JVM-016 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: JVM-016
  related_control_ids:
  - APP-AA-017
  - JVM-017
  - JVM-019
  - AKS-ISTIO-012
  - APP-AA-010
  - APP-BATCH-002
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
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-AA-017
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: JVM-017
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: JVM-019
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-012
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  - control_id: APP-AA-010
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-BATCH-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    jvm-runtime: runtime standard (no shared-service scope block)
    application: master standard (application scope)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
    confluent-kafka: in_scope (approved_application_architecture_context)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: No server.shutdown or spring.lifecycle.timeout-per-shutdown-phase key exists, so the Spring Boot 3.3.x default server.shutdown immediate applies (verified 3.2.0 metadata immediate and 3.4.12 graceful; medium confidence for 3.3.x). The default @Async executor, which runs bulk uploads, audit-log writes, workflow lifecycle updates, the Optiva publish and create-item proxies, is created outside the bean lifecycle and sets no wait-for-tasks or await-termination. The static item-list pool is never shut down, the spreadsheet-info PUT is fire-and-forget, and the threadPoolExecutor bean waits up to 600 s. Bulk upload v1 returns 202 and then processes items in one @Async loop whose progress lives only in local variables; the final error count is written when the loop ends and no claim, checkpoint or resume marker exists.
  risk_statement: On every rolling update, scale-in or eviction (CFS-A-010), and on pod or region loss (CFS-A-001), in-flight requests such as multipart forwards and DSD uploads are cut, queued audit and workflow updates and Optiva messages are dropped, and accepted bulk uploads stop part-way. Callers already received 201 or 202, nothing records which items remain, and a resubmission cannot distinguish completed from pending items, so recovery is manual and may duplicate creations (F-011).
  implementation_boundary: Repository-owned shutdown configuration, executor lifecycle and drain settings, and durable progress for accepted bulk uploads. The drain budget must fit the external termination grace (EG-G-001); Step 2 does not choose a checkpoint store or job framework.
  evidence_boundary: terminationGracePeriodSeconds, preStop and SIGTERM delivery are external or in disabled domains (EG-G-001, EG-F-004). The 3.3.x shutdown default is medium confidence (UNC-G-003, UNC-F-008); the executor, bulk-progress and fire-and-forget defects do not depend on it.
  related_step1_items:
  - EG-G-001
  - EG-F-004
  - UNC-G-003
  - UNC-F-008
  - UNC-F-005
  - UNC-G-011
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - graceful_termination
    - recovery
    failure_scenario: A pod is terminated for a rolling update or scale-in, or a pod or region is lost (CFS-A-010, CFS-A-001).
    target_architecture_element: TAE-A-002 JVM runtime on AKS with required graceful shutdown and readiness withdrawal; TAE-A-001 AKS multi-region active-active deployment
    causal_mechanism: Immediate web-server stop, undrained in-memory executor queues and job state held only in pod memory.
    material_impact: Lost accepted work and partially processed bulk uploads with no record to resume or reconcile.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows the absent drain and pod-local progress; termination is an approved credible scenario for an approved required capability; the loss of accepted work is a direct, material recovery impact.
    credible_failure_scenario_refs:
    - CFS-A-010
    - CFS-A-001
  repository_evidence:
  - evidence_id: EV-F-006-01
    inventory_evidence_ref: EV-F-092
    repository_path: source/src/main/resources/application.yml
    symbol: context-path
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 230a2266680d573f8b591cb2cae1f7a6b68946d2b85827d2e7360586518d8f99
    original_line_range:
      start_line: 1
      end_line: 9
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "server:\r\n  port: 8080\r\n  max-http-request-header-size: 32KB\r\n  servlet:\r\n    context-path: /item\r\n  compression:\r\n    enabled: true\r\n    mime-types: application/json\r\n    min-response-size: 4096"
  - evidence_id: EV-F-006-02
    inventory_evidence_ref: EV-F-041
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/AsyncConfig.java
    symbol: getAsyncExecutor
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 5b688ac5ea84f859d2ba46a79cace95c69e2ed82eb0b8f4fa6c89b807563c669
    original_line_range:
      start_line: 16
      end_line: 40
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "public class AsyncConfig implements AsyncConfigurer {\r\n    @Value(\"${async.executor.corePoolSize}\")\r\n    private int corePoolSize;\r\n\r\n    @Value(\"${async.executor.maxPoolSize}\")\r\n    private int maxPoolSize;\r\n\r\n    @Value(\"${async.executor.queueCapacity}\")\r\n    private int queueCapacity;\r\n\r\n    @Override\r\n    public Executor getAsyncExecutor() {\r\n        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();\r\n        executor.setCorePoolSize(corePoolSize);\r\n        executor.setMaxPoolSize(maxPoolSize);\r\n        executor.setQueueCapacity(queueCapacity);\r\n        executor.setThreadNamePrefix(\"Async Executor -\");\r\n        executor.initialize();\r\n        return executor;\r\n    }\r\n\r\n    @Override\r\n    public AsyncUncaughtExceptionHandler getAsyncUncaughtExceptionHandler() {\r\n        return (throwable, method, params) ->\r\n                log.error(\"Uncaught exception in @Async method '{}'\", method.getName(), throwable);"
  - evidence_id: EV-F-006-03
    inventory_evidence_ref: EV-G-053
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java
    symbol: setAwaitTerminationSeconds
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 526ab8df2dbcfc13a8d4e1912b94f0f971c4bbd4dad46833619403ab6be05027
    original_line_range:
      start_line: 11
      end_line: 23
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Bean(\"threadPoolExecutor\")\r\n    public TaskExecutor getThreadPoolExecutor() {\r\n        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();\r\n        executor.setCorePoolSize(10);\r\n        executor.setMaxPoolSize(1000);\r\n        executor.setAllowCoreThreadTimeOut(false);\r\n        executor.setKeepAliveSeconds(120);\r\n        executor.setThreadNamePrefix(\"Report-task-\");\r\n        executor.setAwaitTerminationSeconds(600);\r\n        executor.setWaitForTasksToCompleteOnShutdown(true);\r\n        executor.initialize();\r\n        return executor;\r\n    }"
  - evidence_id: EV-F-006-04
    inventory_evidence_ref: EV-F-044
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
    symbol: newFixedThreadPool
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 97957cda6191537bf67b41ced9f9ef348e715050e5645795be62c8dd346c5513
    original_line_range:
      start_line: 200
      end_line: 200
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private static final ExecutorService manageItemListExecutor = Executors.newFixedThreadPool(8);"
  - evidence_id: EV-F-006-05
    inventory_evidence_ref: EV-F-051
    repository_path: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
    symbol: processItemsAsync
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 66e2b61fb5c4cb4bf0225e4e1c5e042a2443e42c8ff115f8cac3731daf096047
    original_line_range:
      start_line: 46
      end_line: 69
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Async\r\n    public void processItemsAsync(String bulkUploadId, String authMspToken, String authToken) {\r\n        String threadName = Thread.currentThread().getName();\r\n        long jobStartTime = System.currentTimeMillis();\r\n        log.info(\"[{}] Starting async processing for bulkUploadId: {}\", threadName, bulkUploadId);\r\n\r\n        try {\r\n            Set<String> validItemIds = getValidItemIdsFromCollections(bulkUploadId);\r\n\r\n            if (validItemIds.isEmpty()) {\r\n                log.warn(\"[{}] No valid items found (with empty itemerrors) for bulkUploadId: {}\", threadName, bulkUploadId);\r\n                return;\r\n            }\r\n\r\n            int total = validItemIds.size();\r\n            log.info(\"[{}] Found {} valid items to process for bulkUploadId: {}\", threadName, total, bulkUploadId);\r\n\r\n            int submitted = 0;\r\n            int errors = 0;\r\n            int current = 0;\r\n            int consecutiveErrors = 0;\r\n\r\n            for (String itemId : validItemIds) {\r\n                if (Thread.currentThread().isInterrupted()) {"
  - evidence_id: EV-F-006-06
    inventory_evidence_ref: EV-F-052
    repository_path: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
    symbol: updateErrorItemCount
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: eadd45eefd6aba5686531e25a14895de34109e1cb50193df801239bb32c07873
    original_line_range:
      start_line: 133
      end_line: 137
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "            bulkUploadCountService.updateErrorItemCount(bulkUploadId);\r\n            log.info(\"[{}] Final count reconciliation done for bulkUploadId: {}\", threadName, bulkUploadId);\r\n\r\n        } catch (Throwable t) {\r\n            log.error(\"[{}] FATAL: async thread died unexpectedly for bulkUploadId: {} — processing halted\","
  - evidence_id: EV-F-006-07
    inventory_evidence_ref: EV-F-057
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemAuditLogServiceImpl.java
    symbol: doItemAuditLog
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3436b39d9d395d24f8258211c9b4ecce1a37a32410a7a32900624630da491988
    original_line_range:
      start_line: 31
      end_line: 33
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    // Making the method asynchronous to avoid blocking the main thread\r\n    @Async\r\n    public void doItemAuditLog(Object request, Object response, String authRole, Map<String, Object> headers, String action, String createdBy, String apiName, String apiStatus, int httpErrorCode, String traceId, String itemId, String channel) throws JsonProcessingException {"
  - evidence_id: EV-F-006-08
    inventory_evidence_ref: EV-F-059
    repository_path: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java
    symbol: subscribe
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b88d04b2c0544d54d5d503cae5c046db43ac8cac5587be4e24d751febbd22c07
    original_line_range:
      start_line: 60
      end_line: 80
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        webClient.put()\r\n                .uri(uriBuilder -> uriBuilder\r\n                        .path(\"/distributionspreadsheet/spreadsheetinfo\")\r\n                        .build())\r\n                .bodyValue(requestBody)\r\n                .retrieve()\r\n                .onStatus(\r\n                        HttpStatusCode::isError,\r\n                        clientResponse -> clientResponse.bodyToMono(String.class)\r\n                                .flatMap(errorResponse -> {\r\n                                    log.error(\"Error while updating distribution spreadsheetInfo for distributionId: {}, error: {}\",\r\n                                            distributionId, errorResponse);\r\n                                    return Mono.error(new RuntimeException(errorResponse));\r\n                                })\r\n                )\r\n                .bodyToMono(Void.class)\r\n                .doOnSuccess(unused ->\r\n                        log.info(\"Distribution spreadsheetInfo updated for distributionId: {}\", distributionId))\r\n                .doOnError(exception ->\r\n                        log.error(\"Failed to update distribution spreadsheetInfo for distributionId: {}\", distributionId, exception))\r\n                .subscribe();"
```

### F-007: Stale-lock jobs, the attribute status job and the attribute change stream run in every pod of both regions without ownership, and lock cleanup overwrites whole documents

removeStaleLock and removeStaleLockForCicCreated are @Scheduled on ITEM_LOCK_SCHDLR_CRON with no lock, lease or leader election; each loads every transient item or item overview document whose lock is older than ITEM_LOCK_TIMEOUT and saves the whole loaded document with lock set to null. updateAttributeStatus runs every eight minutes in every pod. MongoConfigStream starts a change-stream container on the attribute collection automatically in every instance on its own single-thread executor, and no resume token is stored. Nothing reads a region, role or owner before these run.

Risk: Under the approved multi_active target every pod in westus2 and westus fires the lock jobs at the same cron time (TAE-A-001). Between the stale query and each save, a user can re-acquire the lock or edit the draft through the item APIs; the job then writes back the stale document and erases the new lock and the edit. With more pods and two regions the window and the write volume multiply against the zone primaries. The change stream misses events during a disconnect, restart or election (CFS-A-002) and relies on the eight-minute job to catch up.

```yaml
finding:
  finding_id: F-007
  title: Stale-lock jobs, the attribute status job and the attribute change stream run in every pod of both regions without ownership, and lock cleanup overwrites whole documents
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-SCHED-001 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-SCHED-001
  related_control_ids:
  - APP-SCHED-002
  - APP-WORKLOAD-001
  - AKS-ISTIO-005
  - MONGO-013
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
  - control_id: APP-SCHED-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-SCHED-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-WORKLOAD-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-005
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  - control_id: MONGO-013
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: removeStaleLock and removeStaleLockForCicCreated are @Scheduled on ITEM_LOCK_SCHDLR_CRON with no lock, lease or leader election; each loads every transient item or item overview document whose lock is older than ITEM_LOCK_TIMEOUT and saves the whole loaded document with lock set to null. updateAttributeStatus runs every eight minutes in every pod. MongoConfigStream starts a change-stream container on the attribute collection automatically in every instance on its own single-thread executor, and no resume token is stored. Nothing reads a region, role or owner before these run.
  risk_statement: Under the approved multi_active target every pod in westus2 and westus fires the lock jobs at the same cron time (TAE-A-001). Between the stale query and each save, a user can re-acquire the lock or edit the draft through the item APIs; the job then writes back the stale document and erases the new lock and the edit. With more pods and two regions the window and the write volume multiply against the zone primaries. The change stream misses events during a disconnect, restart or election (CFS-A-002) and relies on the eight-minute job to catch up.
  implementation_boundary: Repository-owned scheduling coordination, conditional lock release, and change-stream resume behavior. Step 2 does not choose a lock product or decide which region owns which job; that ownership decision needs architecture approval under the Atlas zone-ownership contract.
  evidence_boundary: Replica counts per region and the cron values are external (EG-F-003, EG-F-006). Whether the external item models carry a version field that would turn the overwrite into a failure is unknown (UNC-F-004).
  related_step1_items:
  - EG-F-003
  - EG-F-006
  - UNC-F-004
  - UNC-F-007
  - UNC-F-009
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - workload_ownership
    - state_recovery
    failure_scenario: All pods in both active regions run the same scheduled and change-stream work, and a pod restart or zone election interrupts the change stream (CFS-A-002).
    target_architecture_element: TAE-A-001 AKS multi-region active-active deployment with the same artifact; TAE-A-003 MongoDB Atlas Global Cluster with zone ownership
    causal_mechanism: Per-pod triggers with non-atomic select-then-save of whole documents and a change stream without a durable resume point.
    material_impact: Lost user edits and lock state on authoritative item drafts, multiplied by pod and region count, and missed change events after interruption.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows unowned execution of work that mutates authoritative records under the approved multi_active target; the overwrite mechanism and its state impact are specific to workload ownership.
    credible_failure_scenario_refs:
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-007-01
    inventory_evidence_ref: EV-F-070
    repository_path: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
    symbol: removeStaleLock
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 54bcab521d08088c04ce61a36b7e1c26caf31b943654221f60494734f8ef2a42
    original_line_range:
      start_line: 156
      end_line: 175
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    @Override\r\n    @Scheduled(cron = \"${item.lock.cron-expression}\")\r\n    public void removeStaleLock() {\r\n\r\n        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);\r\n        List<ItemTransientModel> staleLockItems = itemTransientRepository.findStaleItems(cutOffTime);\r\n        staleLockItems.forEach(item -> {\r\n            item.setLock(null);\r\n            itemTransientRepository.save(item);\r\n        });\r\n    }\r\n    @Override\r\n    @Scheduled(cron = \"${item.lock.cron-expression}\")\r\n    public void removeStaleLockForCicCreated() {\r\n\r\n        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);\r\n        List<ItemOverviewModel> staleLockItems = createItemOverviewRepository.findStaleItems(cutOffTime);\r\n        staleLockItems.forEach(item -> {\r\n            item.setLock(null);\r\n            createItemOverviewRepository.save(item);"
  - evidence_id: EV-F-007-02
    inventory_evidence_ref: EV-C-057
    repository_path: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
    symbol: removeStaleLock
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 27b855af3c673cfbbcbc2705e72f7d82c5aae6be1992f076c0d86706d2475276
    original_line_range:
      start_line: 156
      end_line: 177
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Override\r\n    @Scheduled(cron = \"${item.lock.cron-expression}\")\r\n    public void removeStaleLock() {\r\n\r\n        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);\r\n        List<ItemTransientModel> staleLockItems = itemTransientRepository.findStaleItems(cutOffTime);\r\n        staleLockItems.forEach(item -> {\r\n            item.setLock(null);\r\n            itemTransientRepository.save(item);\r\n        });\r\n    }\r\n    @Override\r\n    @Scheduled(cron = \"${item.lock.cron-expression}\")\r\n    public void removeStaleLockForCicCreated() {\r\n\r\n        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);\r\n        List<ItemOverviewModel> staleLockItems = createItemOverviewRepository.findStaleItems(cutOffTime);\r\n        staleLockItems.forEach(item -> {\r\n            item.setLock(null);\r\n            createItemOverviewRepository.save(item);\r\n        });\r\n    }"
  - evidence_id: EV-F-007-03
    inventory_evidence_ref: EV-F-073
    repository_path: source/src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java
    symbol: findStaleItems
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7df8446c7e3c1aba1b77cb63aeacf9d591cc121fb8a0edbde8d7d62b684f5cd0
    original_line_range:
      start_line: 48
      end_line: 49
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Query(value = \"{'lock.lockDate': {$lt: ?0}}\")\r\n    List<ItemTransientModel> findStaleItems(ZonedDateTime cutOffTime);"
  - evidence_id: EV-F-007-04
    inventory_evidence_ref: EV-F-076
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java
    symbol: updateMulti
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 138797124a8677add1e1d047c8695fe72a0ede78930982c71b749cafa415bf66
    original_line_range:
      start_line: 654
      end_line: 677
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Override\r\n    public void updateAttributeStatus(String attributeId) {\r\n\r\n        log.info(\"Updating Attributes Status on:\" + new Date());\r\n        List<Criteria> criteria = new ArrayList<>();\r\n        Query query = new Query();\r\n        if(!attributeId.isEmpty())\r\n            criteria.add(Criteria.where(\"attributeId\").is(attributeId));\r\n\r\n        criteria.add(Criteria.where(ATTRIBUTE_EFFECTIVEDATE).exists(true));\r\n        criteria.add(Criteria.where(ATTRIBUTE_EFFECTIVEDATE).lte(new Date()));\r\n        criteria.add(Criteria.where(STATUS).is(\"SCHD\"));\r\n        query.addCriteria(new Criteria().andOperator(criteria.toArray(new Criteria[criteria.size()])));\r\n        Update update = new Update();\r\n        update.set(STATUS,\"ACTV\");\r\n        UpdateResult updateResult = mongoTemplate.updateMulti(query,update,AttributeModel.class);\r\n        log.info(\"Updated Attributes Count:\" + updateResult);\r\n    }\r\n    /*\r\n        Updating Attribute Status from SCHD to ACTV on a daily basis based on effectiveDate\r\n     */\r\n    @Scheduled(cron = \"0 0/8 * * * *\")\r\n    public void updateAttributeStatus(){\r\n        updateAttributeStatus(\"\");"
  - evidence_id: EV-F-007-05
    inventory_evidence_ref: EV-F-050
    repository_path: source/src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java
    symbol: newSingleThreadExecutor
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 1c36ff36090787d066ecd7ddc62cc03df052daf5a9e4b285f387d6499044ac12
    original_line_range:
      start_line: 21
      end_line: 38
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Bean\r\n    MessageListenerContainer messageListenerContainer(MongoTemplate template, DocumnetMessageListener documnetMessageListener) {\r\n        Executor executor = Executors.newSingleThreadExecutor();\r\n        MessageListenerContainer messageListenerContainer = new DefaultMessageListenerContainer(template, executor) {\r\n            @Override\r\n            public boolean isAutoStartup() {\r\n                return true;\r\n            }\r\n        };\r\n\r\n        ChangeStreamRequest<Document> request = ChangeStreamRequest.builder(documnetMessageListener)\r\n                .collection(\"attribute\")\r\n                .filter(newAggregation(match(where(\"operationType\").in(\"insert\", \"update\", \"replace\"))))\r\n                .fullDocumentLookup(FullDocument.UPDATE_LOOKUP)\r\n                .build();\r\n        messageListenerContainer.register(request, Document.class);\r\n\r\n        return messageListenerContainer;"
  - evidence_id: EV-F-007-06
    inventory_evidence_ref: EV-F-077
    repository_path: source/src/main/java/com/albertsons/meitem/service/streams/DocumnetMessageListener.java
    symbol: onMessage
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b52571eb689d8b81eb25d196740c8b2feb6ead4e1b695fd5574cfea41b01c45f
    original_line_range:
      start_line: 28
      end_line: 51
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void onMessage(Message<ChangeStreamDocument<Document>, Document> message) {\r\n        System.out.println(\"receive message: \" + message);\r\n        ChangeStreamDocument<Document> changeStreamDocument = message.getRaw();\r\n        if (null != changeStreamDocument) {\r\n            // Update Attribute Status for update action\r\n            if (null != message.getRaw() && ObjectUtils.isNotEmpty(message.getRaw()) && Objects.requireNonNull(message.getRaw()).getOperationTypeString().equalsIgnoreCase(\"update\") && Objects.requireNonNull(\r\n                    Objects.requireNonNull(changeStreamDocument.getUpdateDescription()).getUpdatedFields())\r\n                .containsKey(\"attribute.effectiveDate\")) {\r\n                String attributeId = changeStreamDocument.getFullDocument().getString(\"attributeId\");\r\n                attributeService.updateAttributeStatus(attributeId);\r\n\r\n            }\r\n            // Update Attribute Status for replace action\r\n            if (ObjectUtils.isNotEmpty(message.getRaw()) && Objects.requireNonNull(message.getRaw()).getOperationTypeString().equalsIgnoreCase(\"replace\")) {\r\n                Document attributeDocument = changeStreamDocument.getFullDocument();\r\n                String status = attributeDocument.getString(\"status\");\r\n                if (status.equalsIgnoreCase(\"SCHD\")) {\r\n                    String attributeId = changeStreamDocument.getFullDocument().getString(\"attributeId\");\r\n                    attributeService.updateAttributeStatus(attributeId);\r\n                }\r\n            }\r\n        }\r\n        log.info(\"Received Message in collection: {},message raw: {}, message body:{}\",\r\n                message.getProperties().getCollectionName(), message.getRaw(), message.getBody());"
```

### F-008: No region identity or owningRegion field exists, so record-scoped writes and queries cannot follow the approved Atlas Global Cluster zone-ownership contract

Production code reads no region, zone or owner value (the only zone token is a time-zone comment), all three MongoDB connections share one MONGODB_HOST and URL prefix, and no repository code references owningRegion or a shard key. Record-scoped documents such as transient items, item overviews and selling attributes are written and queried by _id or itemId alone, for example the enrichment-gateway pipeline updates transientitem by _id and transientsellingattributes by itemId, and lock acquisition loads and saves the transient item by id.

Risk: The approved target shards record-scoped collections on {owningRegion, record identifier} and requires the accepting region to set owningRegion once (EV-A-058, EV-A-059, EV-A-061). Without the field, records cannot be assigned to the westus2 or westus zone, so the application cannot achieve the approved regional write ownership; every record-scoped query lacks the shard key and becomes scatter-gather, which per the contract returns unknown rather than not-found when a zone is unreachable (CFS-A-003). Writes for records that cannot be placed by owner depend on whichever zone holds them, so one zone outage affects both regions (CFS-A-002).

```yaml
finding:
  finding_id: F-008
  title: No region identity or owningRegion field exists, so record-scoped writes and queries cannot follow the approved Atlas Global Cluster zone-ownership contract
  finding_status: verified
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
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: Production code reads no region, zone or owner value (the only zone token is a time-zone comment), all three MongoDB connections share one MONGODB_HOST and URL prefix, and no repository code references owningRegion or a shard key. Record-scoped documents such as transient items, item overviews and selling attributes are written and queried by _id or itemId alone, for example the enrichment-gateway pipeline updates transientitem by _id and transientsellingattributes by itemId, and lock acquisition loads and saves the transient item by id.
  risk_statement: The approved target shards record-scoped collections on {owningRegion, record identifier} and requires the accepting region to set owningRegion once (EV-A-058, EV-A-059, EV-A-061). Without the field, records cannot be assigned to the westus2 or westus zone, so the application cannot achieve the approved regional write ownership; every record-scoped query lacks the shard key and becomes scatter-gather, which per the contract returns unknown rather than not-found when a zone is unreachable (CFS-A-003). Writes for records that cannot be placed by owner depend on whichever zone holds them, so one zone outage affects both regions (CFS-A-002).
  implementation_boundary: 'Repository-owned data model and query construction: an owningRegion value derived from deployment-injected region identity, and its use in record-scoped writes and queries. Which collections are record-scoped follows the Atlas design Applying the Contract section; Step 2 does not change the contract or choose migration steps.'
  evidence_boundary: Most document models come from the external meitem-core jar (EG-C-001), but no repository code sets or queries owningRegion and the application has no region identity to assign. Deployed zones, shard keys and indexes are external (EG-A-001, EG-C-003). CIC uniqueness across regions depends on Db2 and stays under ARCH-CONFLICT-001.
  related_step1_items:
  - EG-A-001
  - EG-C-001
  - EG-C-003
  - ARCH-CONFLICT-001
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - regional_failover
    - availability
    failure_scenario: A zone primary election or loss of a zone quorum, or a cross-zone lookup that cannot reach every zone (CFS-A-002, CFS-A-003).
    target_architecture_element: TAE-A-003 MongoDB Atlas Global Cluster with zones westus2-zone and westus-zone and owningRegion record ownership
    causal_mechanism: Records carry no owner and queries carry no shard key, so zone routing and zone-scoped availability cannot apply.
    material_impact: The approved regional write ownership and partition behavior cannot be achieved; zone loss affects records of both regions and lookups lose deterministic routing.
    non_resiliency_category: not_applicable
    classification_rationale: Repository behavior is directly incompatible with an approved target contract element (qualification_boundary repository_owned_incompatibility_with_approved_target); the impact is specific to regional failover.
    credible_failure_scenario_refs:
    - CFS-A-002
    - CFS-A-003
  repository_evidence:
  - evidence_id: EV-F-008-01
    inventory_evidence_ref: EV-C-071
    repository_path: source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java
    symbol: updateMulti
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b22312c8a6a2d17a7b63ece92e04e321ed1c995124c327ee1025a1f0aac04a68
    original_line_range:
      start_line: 1262
      end_line: 1282
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private void fixItemTypeAfterEgProcessing(EnrichInfoRequest enrichInfoRequest, String egProductType) {\r\n        if (egProductType == null || \"each\".equalsIgnoreCase(egProductType)) return;\r\n        String itemGtin = enrichInfoRequest.getExternalApiRequests().stream()\r\n                .findFirst().map(ExternalApiRequest::getGtin).orElse(null);\r\n        if (StringUtils.isEmpty(itemGtin)) return;\r\n        ItemTransientModel itemTransient = itemTransientRepository.findByGtin(itemGtin);\r\n        if (itemTransient == null || StringUtils.isEmpty(itemTransient.getId())) {\r\n            log.warn(\"EG pipeline: fixItemTypeAfterEgProcessing — could not find ItemTransientModel for gtin={}\", itemGtin);\r\n            return;\r\n        }\r\n        String itemId = itemTransient.getId();\r\n        String normalizedType = egProductType.toLowerCase();\r\n        mongoTemplate.updateFirst(\r\n                new Query(Criteria.where(\"_id\").is(itemId)),\r\n                new Update().set(\"isForConsumerResale\", Boolean.TRUE).set(\"itemType\", normalizedType),\r\n                ItemTransientModel.class);\r\n        log.info(\"EG pipeline: fixItemTypeAfterEgProcessing — set transientitem itemId={} itemType={} isForConsumerResale=true\", itemId, normalizedType);\r\n        mongoTemplate.updateMulti(\r\n                new Query(Criteria.where(\"itemId\").is(itemId)),\r\n                new Update().set(\"itemType\", normalizedType),\r\n                \"transientsellingattributes\");"
  - evidence_id: EV-F-008-02
    inventory_evidence_ref: EV-C-056
    repository_path: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
    symbol: insertLockDetails
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 8eef81b2e4e625a8ad8f5e4f7220fa7b432fe53ba554ad5cf99930755622ddd6
    original_line_range:
      start_line: 37
      end_line: 68
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public ItemLockModel insertLockDetails(String itemId, String user, String authRole, Boolean isCicCreated) throws ItemLockException {\r\n\r\n        if(!isCicCreated) {\r\n            var itemTransientModel = getItemTransientModel(itemId);\r\n\r\n            if (Objects.nonNull(itemTransientModel.getLock())) {\r\n                throw new ItemLockException(\"Lock already created, so can't be created again\");\r\n            }\r\n            return saveLock(user, itemTransientModel, authRole);\r\n        }\r\n        else {\r\n            var itemOverviewModel = getItemOverviewModel(itemId);\r\n\r\n            if (Objects.nonNull(itemOverviewModel.getLock())) {\r\n                throw new ItemLockException(\"Lock already created, so can't be created again\");\r\n            }\r\n            return saveLockForCicCreated(user, itemOverviewModel, authRole);\r\n        }\r\n    }\r\n\r\n\r\n    private com.albertsons.meitem.core.model.mongo.ItemLockModel saveLock(String user, ItemTransientModel itemTransientModel, String authRole) {\r\n        itemTransientModel.setLock(com.albertsons.meitem.core.model.mongo.ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of(\"UTC\"))).lockedBy(user).authRole(authRole).build());\r\n        ItemTransientModel updatedItemTransientModel = itemTransientRepository.save(itemTransientModel);\r\n        if(updatedItemTransientModel!=null){\r\n            return updatedItemTransientModel.getLock();\r\n        }\r\n        return null;\r\n    }\r\n    private com.albertsons.meitem.core.model.mongo.ItemLockModel saveLockForCicCreated(String user, ItemOverviewModel itemOverviewModel, String authRole) {\r\n        itemOverviewModel.setLock(com.albertsons.meitem.core.model.mongo.ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of(\"UTC\"))).lockedBy(user).authRole(authRole).build());\r\n        ItemOverviewModel updateItemTransientModel = createItemOverviewRepository.save(itemOverviewModel);"
  - evidence_id: EV-F-008-03
    inventory_evidence_ref: EV-C-011
    repository_path: source/src/main/resources/application.yml
    symbol: MONGODB_URL_PREFIX
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 2723474bcee17b44ecf73262f124b00c857e3f98e3be850da42c864c49927d72
    original_line_range:
      start_line: 118
      end_line: 130
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "mongodb:\r\n  primary:\r\n    urlPrefix: ${MONGODB_URL_PREFIX}\r\n    name: ${MONGODB_NAME}\r\n    host: ${MONGODB_HOST}\r\n    username: ${MONGODB_USER_NAME}\r\n    password: ${MONGODB_PWD}\r\n  secondary:\r\n    urlPrefix: ${MONGODB_URL_PREFIX}\r\n    name: ${MONGODB_NAME_SECONDARY}\r\n    host: ${MONGODB_HOST}\r\n    username: ${MONGODB_USER_NAME_SECONDARY}\r\n    password: ${MONGODB_PWD_SECONDARY}"
  - evidence_id: EV-F-008-04
    inventory_evidence_ref: EV-F-102
    repository_path: source/src/main/java/com/albertsons/meitem/utils/ItemImageMetaUtils.java
    symbol: zone
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 5029998c9c7967f9de511c6d3f6db691aa4040d6c0f2456926237cec5e4017ae
    original_line_range:
      start_line: 134
      end_line: 134
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "\t\t//provide zone id"
  - evidence_id: EV-F-008-05
    inventory_evidence_ref: EV-C-003
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
    symbol: mongoClient
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 005daea4cc151ca3642ccc665da22341e52e9dd903c1c550651707b47db38c26
    original_line_range:
      start_line: 51
      end_line: 56
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Primary\r\n    @Bean\r\n    public MongoClient mongoClient() {\r\n        String connectionString = urlPrefix + username + \":\" + password + \"@\" + mongoDbHost;\r\n        return MongoClients.create(new ConnectionString(connectionString));\r\n    }"
```

### F-009: Multi-collection MongoDB updates and deletes run as independent writes without a transaction, ordering contract or compensation

DeleteModifyGtinServiceImpl deletes one item from 14 collections with 16 sequential raw-driver deleteMany calls in a class without @Transactional. The enrichment-gateway pipeline updates transientitem with updateFirst and transientsellingattributes with updateMulti as two separate writes. CommonItemServiceImpl cleanup issues sequential repository deletes across compliance, hierarchy, selling attributes, transient item and overview collections. Where @Transactional is used, mongoTemplate is built with its own database factory while mongoTransactionManager binds a separate factory bean, so whether template operations join the transaction is unverified (UNC-C-001).

Risk: A zone primary election (CFS-A-002), a pod termination (CFS-A-010) or any write error part-way through these sequences leaves an item partially deleted or partially patched across collections, for example a transient item without its selling attributes, or workflow and image metadata without the item. Nothing records the incomplete operation, so the inconsistency persists until found manually.

```yaml
finding:
  finding_id: F-009
  title: Multi-collection MongoDB updates and deletes run as independent writes without a transaction, ordering contract or compensation
  finding_status: verified
  severity: critical
  severity_basis: primary control MONGO-009 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: MONGO-009
  related_control_ids: []
  standards:
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  control_activation:
  - control_id: MONGO-009
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: DeleteModifyGtinServiceImpl deletes one item from 14 collections with 16 sequential raw-driver deleteMany calls in a class without @Transactional. The enrichment-gateway pipeline updates transientitem with updateFirst and transientsellingattributes with updateMulti as two separate writes. CommonItemServiceImpl cleanup issues sequential repository deletes across compliance, hierarchy, selling attributes, transient item and overview collections. Where @Transactional is used, mongoTemplate is built with its own database factory while mongoTransactionManager binds a separate factory bean, so whether template operations join the transaction is unverified (UNC-C-001).
  risk_statement: A zone primary election (CFS-A-002), a pod termination (CFS-A-010) or any write error part-way through these sequences leaves an item partially deleted or partially patched across collections, for example a transient item without its selling attributes, or workflow and image metadata without the item. Nothing records the incomplete operation, so the inconsistency persists until found manually.
  implementation_boundary: 'Repository-owned write grouping for these flows: an Atlas multi-document transaction within one owningRegion as the approved Processing design describes, or an approved ordering and compensation contract. Step 2 does not choose between them.'
  evidence_boundary: Db2 plus MongoDB create and SIMS flows are excluded from this finding and stay under ARCH-CONFLICT-001. Deployed transaction support follows the Atlas target (EG-A-001).
  related_step1_items:
  - UNC-C-001
  - UNC-C-002
  - ARCH-CONFLICT-001
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - state_recovery
    failure_scenario: A zone primary election, pod termination or write error interrupts a multi-collection update or delete (CFS-A-002, CFS-A-010).
    target_architecture_element: TAE-A-003 MongoDB Atlas Global Cluster; TAE-A-007 Atlas transaction completion contract
    causal_mechanism: Independent writes with no atomic boundary or recorded progress.
    material_impact: Partially deleted or patched items that cannot be detected or recovered automatically.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows non-atomic multi-collection writes; the interruption scenarios are approved; the persistent partial state is a direct recovery impact.
    credible_failure_scenario_refs:
    - CFS-A-002
    - CFS-A-010
  repository_evidence:
  - evidence_id: EV-F-009-01
    inventory_evidence_ref: EV-C-070
    repository_path: source/src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java
    symbol: deleteMany
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6c3f288fd754f703912090d9cc403d25a9e282ebc54bfbacbd08286957987f2a
    original_line_range:
      start_line: 372
      end_line: 406
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_HIERARCHY)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_HIERARCHY_V2)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_COMPLIANCE)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_SELLING_ATTRIBUTES)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_DISTRIBUTION)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_ITEM)\r\n                        .deleteMany(isDefaultGtin(gtin)\r\n                                ? new Document(\"_id\", new ObjectId(docItemId))\r\n                                : new Document(GlobalConstants.GTIN_KEY, docGtin));\r\n                mongoTemplate.getCollection(GlobalConstants.EG_ATTRIBUTE_SOURCE_INFO)\r\n                        .deleteMany(new Document(GlobalConstants.GTIN_VALUE, docGtin));\r\n                mongoTemplate.getCollection(GlobalConstants.ITEM_WORKFLOW)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.ITEM_ENRICH_INFO)\r\n                        .deleteMany(new Document(GlobalConstants.GTIN_GLN, docGtingln));\r\n                mongoTemplate.getCollection(GlobalConstants.ITEM_ENRICH_INFO)\r\n                        .deleteMany(new Document(GlobalConstants.GTIN_GLN, docGtin));\r\n                mongoTemplate.getCollection(GlobalConstants.ITEM_ATTRIBUTE)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.ITEM_IMAGE_META_DATA)\r\n                        .deleteMany(new Document(GlobalConstants.UPC, docGtin));\r\n                mongoTemplate.getCollection(GlobalConstants.ITEM_IMAGE_META_DATA)\r\n                        .deleteMany(new Document(GlobalConstants.UPC, packUpc));\r\n                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_EXTENDED_CIC_INFO)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_ITEM_JURISDICTION)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                mongoTemplate.getCollection(GlobalConstants.ITEM_IDENTIFIERS)\r\n                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));\r\n                log.info(\"UPC {} with itemId {} is deleted\", docGtin, docItemId);"
  - evidence_id: EV-F-009-02
    inventory_evidence_ref: EV-C-071
    repository_path: source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java
    symbol: updateMulti
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b22312c8a6a2d17a7b63ece92e04e321ed1c995124c327ee1025a1f0aac04a68
    original_line_range:
      start_line: 1262
      end_line: 1282
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private void fixItemTypeAfterEgProcessing(EnrichInfoRequest enrichInfoRequest, String egProductType) {\r\n        if (egProductType == null || \"each\".equalsIgnoreCase(egProductType)) return;\r\n        String itemGtin = enrichInfoRequest.getExternalApiRequests().stream()\r\n                .findFirst().map(ExternalApiRequest::getGtin).orElse(null);\r\n        if (StringUtils.isEmpty(itemGtin)) return;\r\n        ItemTransientModel itemTransient = itemTransientRepository.findByGtin(itemGtin);\r\n        if (itemTransient == null || StringUtils.isEmpty(itemTransient.getId())) {\r\n            log.warn(\"EG pipeline: fixItemTypeAfterEgProcessing — could not find ItemTransientModel for gtin={}\", itemGtin);\r\n            return;\r\n        }\r\n        String itemId = itemTransient.getId();\r\n        String normalizedType = egProductType.toLowerCase();\r\n        mongoTemplate.updateFirst(\r\n                new Query(Criteria.where(\"_id\").is(itemId)),\r\n                new Update().set(\"isForConsumerResale\", Boolean.TRUE).set(\"itemType\", normalizedType),\r\n                ItemTransientModel.class);\r\n        log.info(\"EG pipeline: fixItemTypeAfterEgProcessing — set transientitem itemId={} itemType={} isForConsumerResale=true\", itemId, normalizedType);\r\n        mongoTemplate.updateMulti(\r\n                new Query(Criteria.where(\"itemId\").is(itemId)),\r\n                new Update().set(\"itemType\", normalizedType),\r\n                \"transientsellingattributes\");"
  - evidence_id: EV-F-009-03
    inventory_evidence_ref: EV-C-073
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemServiceImpl.java
    symbol: deleteByItemId
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 98283959f929f276dd4699519c9a59daa686b0114b408442c7327b5144e0afb0
    original_line_range:
      start_line: 239
      end_line: 258
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void deleteTransientData(String itemId) {\r\n        transientComplianceRepository.deleteByItemId(itemId);\r\n        transientHierarchyRepository.deleteByItemId(itemId);\r\n        deleteTransientHierarchyV2(itemId);\r\n        transientSellingAttributesRepository.deleteByItemId(itemId);\r\n        itemTransientRepository.deleteById(itemId);\r\n    }\r\n\r\n    private void deleteTransientHierarchyV2(String itemId){\r\n        SaveHierarchyModel existingHierarchy = saveHierarchyRepository.findByItemId(itemId);\r\n        if (ObjectUtils.isNotEmpty(existingHierarchy)) {\r\n            saveHierarchyRepository.deleteByItemId(itemId);\r\n        }\r\n    }\r\n\r\n    public void deleteCorporateData(String itemId) {\r\n        itemComplianceRepository.deleteByItemId(itemId);\r\n        itemHierarchyRepository.deleteByItemId(itemId);\r\n        sellingAttributesRepository.deleteByItemId(itemId);\r\n        createItemOverviewRepository.deleteByItemId(itemId);"
  - evidence_id: EV-F-009-04
    inventory_evidence_ref: EV-C-004
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
    symbol: SessionSynchronization.ALWAYS
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: bd9099558ea40e29865a248e18d58b4dfe617aa8d74a27e9e6f1224621c30198
    original_line_range:
      start_line: 58
      end_line: 69
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    //For primary mongo client  template\r\n    @Primary\r\n    @Bean (name = \"mongoTemplate\")\r\n    public MongoTemplate mongoTemplate() {\r\n        MongoTemplate mongoTemplate = new MongoTemplate(mongoClient(), mongoDbName);\r\n        MappingMongoConverter converter = (MappingMongoConverter) mongoTemplate.getConverter();\r\n        mongoTemplate.setSessionSynchronization(SessionSynchronization.ALWAYS);\r\n        converter.setMapKeyDotReplacement(\".\");\r\n        converter.setCustomConversions(customConversions());\r\n        converter.afterPropertiesSet();\r\n        return mongoTemplate;\r\n    }"
  - evidence_id: EV-F-009-05
    inventory_evidence_ref: EV-C-006
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
    symbol: MongoTransactionManager
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 63a7eee41c98ab499198d5709ffd03272fe4a3a2f8deb24d19bbbd7a1118b5be
    original_line_range:
      start_line: 82
      end_line: 91
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Bean\r\n    public MongoDatabaseFactory mongoDatabaseFactory() {\r\n        return new SimpleMongoClientDatabaseFactory(mongoClient(), mongoDbName);\r\n    }\r\n\r\n    @Primary\r\n    @Bean(name = \"mongoTransactionManager\")\r\n    public MongoTransactionManager transactionManager(MongoDatabaseFactory dbFactory) {\r\n        return new MongoTransactionManager(dbFactory);\r\n    }"
```

### F-010: Blob uploads and deletes and their MongoDB metadata are separate non-atomic steps with check-then-act, collision-prone names, unchecked partial deletes and no orphan reconciliation

ItemImageServiceImpl uploads an image under a new time-based UUID name, then sets headers, then saves metadata outside any coordinated boundary; a repeated request creates a second blob. DigitalAssetsServiceImpl checks exists() and then uploads, and deletes the blob before updating MongoDB metadata. DistributionSpreadsheetService deletes and re-saves the metadata row after the upload, and section purges delete blobs and then metadata with no per-item outcome. SellingAttributesTabClear deletes image blobs one by one and logs and skips failures. The DSD bulk-upload archive is stored under the original filename with no item or time prefix, and legacy images use <upc>_<originalFilename>.

Risk: A pod termination, Blob Storage error or MongoDB error between the two writes (CFS-A-010, CFS-A-011) leaves orphan blobs, metadata that points to deleted blobs, or duplicated metadata rows. Concurrent uploads of the same file name from different users or items collide and are reported as failures. Partial purges report success. No marker or job reconciles the two stores.

```yaml
finding:
  finding_id: F-010
  title: Blob uploads and deletes and their MongoDB metadata are separate non-atomic steps with check-then-act, collision-prone names, unchecked partial deletes and no orphan reconciliation
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-DB-003 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-DB-003
  related_control_ids:
  - BLOB-003
  - BLOB-013
  - BLOB-018
  - BLOB-020
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: storage-blob
    standard_id: storage-blob
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-storage-blob.md
  control_activation:
  - control_id: APP-DB-003
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: BLOB-003
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: BLOB-013
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: BLOB-018
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: BLOB-020
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    storage-blob: in_scope (approved_application_architecture_context)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: ItemImageServiceImpl uploads an image under a new time-based UUID name, then sets headers, then saves metadata outside any coordinated boundary; a repeated request creates a second blob. DigitalAssetsServiceImpl checks exists() and then uploads, and deletes the blob before updating MongoDB metadata. DistributionSpreadsheetService deletes and re-saves the metadata row after the upload, and section purges delete blobs and then metadata with no per-item outcome. SellingAttributesTabClear deletes image blobs one by one and logs and skips failures. The DSD bulk-upload archive is stored under the original filename with no item or time prefix, and legacy images use <upc>_<originalFilename>.
  risk_statement: A pod termination, Blob Storage error or MongoDB error between the two writes (CFS-A-010, CFS-A-011) leaves orphan blobs, metadata that points to deleted blobs, or duplicated metadata rows. Concurrent uploads of the same file name from different users or items collide and are reported as failures. Partial purges report success. No marker or job reconciles the two stores.
  implementation_boundary: Repository-owned write ordering, naming and outcome handling for these flows, plus a reconciliation marker. Step 2 does not choose a cleanup job, lifecycle policy or naming scheme; naming changes affect stored URLs consumed by API clients and DCAT.
  evidence_boundary: Storage account redundancy, soft delete and lifecycle policies are external (EG-F-001). Db2 plus MongoDB writes are excluded from this finding (ARCH-CONFLICT-001).
  related_step1_items:
  - EG-F-001
  - UNC-F-002
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - state_recovery
    failure_scenario: A pod termination or a Blob Storage or MongoDB error occurs between the blob write and the metadata write (CFS-A-010, CFS-A-011).
    target_architecture_element: TAE-A-008 Azure Blob Storage dependency; TAE-A-003 MongoDB Atlas Global Cluster
    causal_mechanism: Two-store writes with no ordering contract, idempotent naming or reconciliation marker.
    material_impact: Persistent divergence between stored files and their metadata visible to API clients and DCAT.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows the non-atomic two-store sequences on approved dependencies; interruption is an approved scenario; the divergence is a direct state recovery impact.
    credible_failure_scenario_refs:
    - CFS-A-010
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-010-01
    inventory_evidence_ref: EV-F-023
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
    symbol: setHttpHeaders
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 234fc38d6caff0a533013d6e923ce1740cfb727d3dc5f22ec1db359c2422165c
    original_line_range:
      start_line: 748
      end_line: 757
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "\t\t\t\t\tString fileName = Generators.timeBasedGenerator().generate().toString();\r\n\t\t\t\t\tBlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName);\r\n\t\t\t\t\tblobClient.upload(dataStream, file.getSize());\r\n\t\t\t\t\tlog.info(\"Image upload complete\");\r\n\r\n\t\t\t\t\tif (blobClient.exists()) {\r\n\t\t\t\t\t\tBlobHttpHeaders header =  new BlobHttpHeaders().setContentType(file.getContentType());\r\n\t\t\t\t\t\tblobImageUri = blobClient.getBlobUrl().toString();\r\n\t\t\t\t\t\tblobClient.setHttpHeaders(header);\r\n\t\t\t\t\t\tlog.info(\"Image url: {}\", blobImageUri);"
  - evidence_id: EV-F-010-02
    inventory_evidence_ref: EV-F-007
    repository_path: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
    symbol: uploadDigitalAssets
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 39a3e4a18248f1e851ac17949d44e185060008085ca531bf23ddf541a2c6defe
    original_line_range:
      start_line: 52
      end_line: 62
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void uploadDigitalAssets(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest, MultipartFile file) throws IOException {\r\n        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);\r\n        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);\r\n        boolean blobExistsCheck = blobClient.exists();\r\n        if (blobExistsCheck) {\r\n            log.info(\"The File was already located on Azure Storage Blob. {}\", StringUtils.normalizeSpace(uniqueFileName));\r\n        } else {\r\n            blobClient.upload(file.getInputStream(), file.getSize());\r\n            log.info(\"The File is uploaded successfully on Azure Storage Blob. {}\", StringUtils.normalizeSpace(uniqueFileName));\r\n        }\r\n        digitalAssetsMongoService.saveDigitalAssetsMetaData(digitalAssetsMetaDataRequest);"
  - evidence_id: EV-F-010-03
    inventory_evidence_ref: EV-F-008
    repository_path: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
    symbol: deleteDigitalAssets
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6b94c2f469ea7dccf60b6303135c0ffa1e38b748e72affd68cde0385c580f607
    original_line_range:
      start_line: 66
      end_line: 74
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void deleteDigitalAssets(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest) {\r\n        log.info(\"Deleting File from Storage Blob.\");\r\n        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);\r\n        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);\r\n        blobClient.delete();\r\n        log.info(\"Deleted File from Storage Blob. {}\", StringUtils.normalizeSpace(uniqueFileName));\r\n\r\n        //Updating Status as Deleted for the DigitalAssetMetaData\r\n        digitalAssetsMongoService.updateDigitalAssetsMetaData(digitalAssetsMetaDataRequest);"
  - evidence_id: EV-F-010-04
    inventory_evidence_ref: EV-F-013
    repository_path: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
    symbol: findByFileNameAndFileExtensionAndUpcAndSection
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c548a8a35b5236f9b9da21bf8317efbb1305c2b5bcb9025e04f37c53e0c2580b
    original_line_range:
      start_line: 172
      end_line: 192
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        if (uploadStatus) {\r\n            // Delete existing metadata for the same file name in the same section and UPC to avoid duplicates\r\n            metadataRepository.findByFileNameAndFileExtensionAndUpcAndSection(\r\n                    getFileNameWithoutExtension(originalFilename),\r\n                    getFileExtension(originalFilename),\r\n                    upc,\r\n                    section\r\n            ).ifPresent(metadataRepository::delete);\r\n\r\n\r\n            DistributionSpreadsheetFileMetadataModel metadata = new DistributionSpreadsheetFileMetadataModel();\r\n            metadata.setFileName(getFileNameWithoutExtension(originalFilename));\r\n            metadata.setFileExtension(getFileExtension(originalFilename));\r\n            metadata.setFileContentType(file.getContentType());\r\n            metadata.setFileSizeBytes(file.getSize());\r\n            metadata.setItemId(itemId);\r\n            metadata.setUpc(upc);\r\n            metadata.setSection(section);\r\n            metadata.setUrl(blobClient.getBlobUrl());\r\n            metadata.setAuditInfo(auditInfo);\r\n            metadataRepository.save(metadata);"
  - evidence_id: EV-F-010-05
    inventory_evidence_ref: EV-F-019
    repository_path: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
    symbol: timeBasedGenerator
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 88a3f2dc6ccf040abb0d573872dc02d59db53ab1c0bcdb105eb68b8eed397759
    original_line_range:
      start_line: 218
      end_line: 228
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "\t\t\t\t\tString fileName = Generators.timeBasedGenerator().generate().toString();\r\n\t\t\t\t\tBlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName.concat(\".\").concat(str[1]));\r\n\t\t\t\t\t\r\n\t\t\t\t\tblobClient.upload(dataStream, file.getSize());\r\n\t\t\t\t\tlog.info(\"Image upload complete\");\r\n\t\t\t\t\t\r\n\t\t\t\t\tif (blobClient.exists()) {\r\n\t\t\t\t\t\tBlobHttpHeaders header =  new BlobHttpHeaders().setContentType(file.getContentType());\r\n\t\t\t\t\t\tblobImageUri = blobClient.getBlobUrl();\r\n\t\t\t\t\t\tblobClient.setHttpHeaders(header);\r\n\t\t\t\t\t\tlog.info(\"Image url: {}\", blobImageUri);"
  - evidence_id: EV-F-010-06
    inventory_evidence_ref: EV-F-026
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/SellingAttributesTabClear.java
    symbol: delete
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: dd4dd71e50c5b9b92e3de34151f3d9ec25a8ed9d23495529c57e14a3f0958187
    original_line_range:
      start_line: 97
      end_line: 114
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "\tprivate void deleteImagesFromBlockStorage(ItemImageModel itemImageModel) {\r\n\t\tif (!Objects.isNull(itemImageModel) && !CollectionUtils.isEmpty(itemImageModel.getImages())) {\r\n\t\t\titemImageModel.getImages().forEach(itemImage -> {\r\n\t\t\t\tString fileName = null;\r\n\t\t\t\ttry {\r\n\t\t\t\t\tString imageUrl = itemImage.getImageUrl();\r\n\t\t\t\t\tfileName = imageUrl.substring(imageUrl.lastIndexOf(\"/\") + 1);\r\n\t\t\t\t\tBlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName);\r\n\t\t\t\t\tblobClient.delete();\r\n\t\t\t\t\t\r\n\t\t\t\t\tif (!blobClient.exists()) {\r\n\t\t\t\t\t\tlog.info(\"Image deleted: {}\", fileName);\r\n\t\t\t\t\t} else {\r\n\t\t\t\t\t\tlog.error(\"Image not deleted: {}\", fileName);\r\n\t\t\t\t\t}\r\n\t\t\t\t} catch (Exception ex) {\r\n\t\t\t\t\tlog.error(\"Error while deleting image: {}\", fileName);\r\n\t\t\t\t\tlog.error(\"Error is: {}\", ex);"
  - evidence_id: EV-F-010-07
    inventory_evidence_ref: EV-F-031
    repository_path: source/src/main/java/com/albertsons/meitem/validation/FileValidation.java
    symbol: upload
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f64c6a83d20f93489ff28be384d1eea3b06d187dccac22235bae0ec1b92fe79c
    original_line_range:
      start_line: 160
      end_line: 169
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "            BlobClient blobClient = blobUtil.getBlobContainerClient().getBlobClient(multipartFile.getOriginalFilename());\r\n            if (ObjectUtils.isNotEmpty(blobClient)) {\r\n                blobClient.upload(multipartFile.getInputStream());\r\n                blobUrl = blobClient.getBlobUrl();\r\n                log.info(\"Uploaded file to blob : Blob Url {}\", blobUrl);\r\n            } else {\r\n                log.info(\"File not uploaded to blob\");\r\n            }\r\n            log.info(\"Saving DSD bulk upload file metadata, blobUrl : {}\", blobUrl);\r\n            saveFileMetadata(blobUrl, multipartFile, dsdBulkUploadRequest, itemDistributionResponseList);"
  - evidence_id: EV-F-010-08
    inventory_evidence_ref: EV-F-015
    repository_path: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
    symbol: listBlobsByHierarchy
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 325f9d080c4ebe8302a012886f571df0a673a2f63383c304c1b61264d96ec120
    original_line_range:
      start_line: 274
      end_line: 294
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        blobStorageContainerClient.listBlobsByHierarchy(prefix).forEach(blobItem -> {\r\n            String folderName = blobItem.getName();\r\n            if (!folderName.endsWith(\"/\")) return; // Only process folders\r\n            String sectionFolderPrefix = folderName + expectedSectionPath;\r\n            for (BlobItem sectionBlob : blobStorageContainerClient.listBlobs(new com.azure.storage.blob.models.ListBlobsOptions().setPrefix(sectionFolderPrefix), null)) {\r\n                if (sectionBlob == null) continue;\r\n                String blobName = sectionBlob.getName();\r\n                if (blobName == null) continue;\r\n                log.info(\"Deleting blob: {}\", blobName);\r\n                BlobClient blobClient = blobStorageContainerClient.getBlobClient(blobName);\r\n                if (blobClient.exists()) {\r\n                    blobClient.delete();\r\n                } else {\r\n                    log.info(\"Blob not found, skipping deletion: {}\", blobName);\r\n                }\r\n            }\r\n        });\r\n\r\n        List<DistributionSpreadsheetFileMetadataModel> metadataList = metadataRepository.findByUpcAndSection(upc, section)\r\n                .orElseThrow(() -> new MongodbDataNotFoundException(\"No metadata found for section: \" + section));\r\n        metadataRepository.deleteAll(metadataList);"
```

### F-011: Retried and repeatable mutating operations carry no stable operation identity

BulkItemUploadAsyncProcessorImpl.processItemDirect retries BulkItemProcessingService.processItem up to three times with doubling sleeps and no jitter when a failure message is classified as retryable. processItem posts back to the create-item endpoints of the same service (/item/v4/createitem or /item/v4/warehouse/createitem) through restTemplate.exchange with no idempotency key; each attempt can also run the workflow progress POST and, through the create path, the legacy CIC POST and the Optiva publish. No mutating outbound call in the repository sends an idempotency key or operation identifier. Attribute identifiers are random UUIDs and distribution-card identifiers new ObjectIds created per request. Spring Retry covers only MongoDB command exceptions; no other HTTP retry exists, and Retry-After is never read.

Risk: When a create-item attempt times out or fails after taking effect, for example during dependency latency or a zone election (CFS-A-004, CFS-A-011), the next attempt has no identity to recognize the first, so the item can be created twice with downstream workflow, legacy and Optiva effects repeated. A client that repeats an attribute or distribution request after an ambiguous response creates a second record. Transient HTTP failures elsewhere are not retried at all.

```yaml
finding:
  finding_id: F-011
  title: Retried and repeatable mutating operations carry no stable operation identity
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-AA-011 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-011
  related_control_ids:
  - APP-AA-005
  - APP-HTTP-003
  - HTTP-004
  - HTTP-005
  - MONGO-008
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: http-client
    standard_id: SPRINGBOOT-HTTP-CLIENT
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-http-client.md
  - standard: mongodb
    standard_id: SPRINGBOOT-MONGODB
    version: 1.1.0
    grounding_file: grounding/dependencies/springboot-mongodb.md
  control_activation:
  - control_id: APP-AA-011
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-AA-005
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-HTTP-003
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: HTTP-004
    standard: http-client
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: HTTP-005
    standard: http-client
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: MONGO-008
    standard: mongodb
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-019)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: BulkItemUploadAsyncProcessorImpl.processItemDirect retries BulkItemProcessingService.processItem up to three times with doubling sleeps and no jitter when a failure message is classified as retryable. processItem posts back to the create-item endpoints of the same service (/item/v4/createitem or /item/v4/warehouse/createitem) through restTemplate.exchange with no idempotency key; each attempt can also run the workflow progress POST and, through the create path, the legacy CIC POST and the Optiva publish. No mutating outbound call in the repository sends an idempotency key or operation identifier. Attribute identifiers are random UUIDs and distribution-card identifiers new ObjectIds created per request. Spring Retry covers only MongoDB command exceptions; no other HTTP retry exists, and Retry-After is never read.
  risk_statement: When a create-item attempt times out or fails after taking effect, for example during dependency latency or a zone election (CFS-A-004, CFS-A-011), the next attempt has no identity to recognize the first, so the item can be created twice with downstream workflow, legacy and Optiva effects repeated. A client that repeats an attribute or distribution request after an ambiguous response creates a second record. Transient HTTP failures elsewhere are not retried at all.
  implementation_boundary: 'Repository-owned retry policy and identity: an operation identifier reused across attempts, idempotent handling in the create endpoint, and classification of retryable outcomes. Step 2 does not prescribe receipt storage or change business uniqueness rules; the Processing design covers event-triggered flows only, and HTTP-initiated effects need a separately approved design (EV-A-098).'
  evidence_boundary: Downstream idempotency of workflow, legacy, batch and partner services is external (EG-D-007). CIC allocation and SIMS effects of a repeated create stay under ARCH-CONFLICT-001.
  related_step1_items:
  - EG-D-007
  - UNC-D-004
  - ARCH-CONFLICT-001
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - retry_management
    - state_recovery
    failure_scenario: A mutating call times out or fails after taking effect and is retried, or a caller repeats a request after an ambiguous response (CFS-A-004, CFS-A-011).
    target_architecture_element: TAE-A-007 operation identity and deduplication contract; TAE-A-003 MongoDB Atlas Global Cluster
    causal_mechanism: Retries and repeats without a stable identity that the receiver can use to detect a duplicate.
    material_impact: Duplicate items, attributes and distribution cards, and repeated workflow and Optiva effects after recovery.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows identity-free retries of mutating operations; ambiguous outcomes are an approved credible scenario; the duplicate business effects are a direct impact on recovery correctness.
    credible_failure_scenario_refs:
    - CFS-A-004
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-011-01
    inventory_evidence_ref: EV-D-043
    repository_path: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
    symbol: processItemDirect
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: fa1d24efa626265a6520b3e378ebd347adeb00c01130f25344936371db8b5dae
    original_line_range:
      start_line: 147
      end_line: 186
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private ProcessingOutcome processItemDirect(String itemId, String bulkUploadId, String authMspToken, String authToken) {\r\n        KafkaBulkItemMessage message = KafkaBulkItemMessage.builder()\r\n                .itemId(itemId)\r\n                .authorizationMspToken(authMspToken)\r\n                .authToken(authToken)\r\n                .bulkUploadId(bulkUploadId)\r\n                .build();\r\n\r\n        long backoffMs = INITIAL_BACKOFF_MS;\r\n\r\n        for (int attempt = 1; attempt <= MAX_RETRY_ATTEMPTS; attempt++) {\r\n            try {\r\n                BulkItemProcessingService.ItemProcessingResult result =\r\n                        bulkItemProcessingService.processItem(message);\r\n\r\n                if (result.success()) {\r\n                    if (attempt > 1) {\r\n                        log.info(\"Item {} succeeded on retry attempt {}/{}\", itemId, attempt, MAX_RETRY_ATTEMPTS);\r\n                    }\r\n                    return ProcessingOutcome.SUCCESS;\r\n                }\r\n\r\n                // 401 means the JWT token has expired — signal caller to abort the entire run\r\n                if (isTokenExpired(result.message())) {\r\n                    log.error(\"JWT token expired processing item {} (attempt {}/{}): {}\",\r\n                            itemId, attempt, MAX_RETRY_ATTEMPTS, result.message());\r\n                    return ProcessingOutcome.TOKEN_EXPIRED;\r\n                }\r\n\r\n                if (!isRetryable(result.message())) {\r\n                    log.error(\"Non-retryable failure for item {} (attempt {}/{}): {}\",\r\n                            itemId, attempt, MAX_RETRY_ATTEMPTS, result.message());\r\n                    return ProcessingOutcome.FAILURE;\r\n                }\r\n\r\n                if (attempt < MAX_RETRY_ATTEMPTS) {\r\n                    log.warn(\"Retryable failure for item {} (attempt {}/{}): {}. Retrying in {}ms\",\r\n                            itemId, attempt, MAX_RETRY_ATTEMPTS, result.message(), backoffMs);\r\n                    Thread.sleep(backoffMs);\r\n                    backoffMs *= 2;"
  - evidence_id: EV-F-011-02
    inventory_evidence_ref: EV-D-039
    repository_path: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
    symbol: callCreateItemEndpoint
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: d38deccd4eb44e1f18620d1f6c440e822aae06ce0d4d1c6ebc63301d90d670d6
    original_line_range:
      start_line: 265
      end_line: 300
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private ItemProcessingResult callCreateItemEndpoint(String endpoint,\r\n                                                        CreateItemRequest createItemRequest,\r\n                                                        HttpHeaders headers,\r\n                                                        String itemId,\r\n                                                        String bulkUploadId) {\r\n        String url = serviceBaseUrl + endpoint;\r\n        HttpEntity<CreateItemRequest> entity = new HttpEntity<>(createItemRequest, headers);\r\n\r\n        log.debug(\"Calling {} endpoint at {} for item {}\", endpoint, url, itemId);\r\n        ResponseEntity<Object> response;\r\n\r\n        try {\r\n            response = restTemplate.exchange(\r\n                    url,\r\n                    HttpMethod.POST,\r\n                    entity,\r\n                    Object.class\r\n            );\r\n\r\n            log.info(\"Called {} endpoint for item {}. HTTP Status: {}, Response: {}\",\r\n                    endpoint, itemId, response.getStatusCode(), response.getBody());\r\n\r\n            // Check the application-level status in the response body\r\n            // The endpoint returns 201 even on failures, so we need to check the response status field\r\n            String status = getStatusFromResponse(response.getBody());\r\n\r\n            if (\"FAILED\".equalsIgnoreCase(status)) {\r\n                log.error(\"Item creation FAILED for item {}. Response status={}, Full response: {}\",\r\n                        itemId, status, response.getBody());\r\n                throw new BulkItemUploadException(\"Item creation failed with status: \" + status + \". Response: \" + response.getBody());\r\n            }\r\n\r\n            log.info(\"Item creation SUCCEEDED for item {}. Response status=SUCCESS\", itemId);\r\n\r\n            // Update CIC created count and error count ONLY on successful API call\r\n            updateCountsOnSuccess(bulkUploadId, itemId);"
  - evidence_id: EV-F-011-03
    inventory_evidence_ref: EV-C-090
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java
    symbol: UUID
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 58da57cdd16ce05ebd51c1802f1da1272179ac203b3e2ecdb48d7c81b3a86b71
    original_line_range:
      start_line: 112
      end_line: 112
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "                attributeData.setAttributeId(UUID.randomUUID().toString());"
  - evidence_id: EV-F-011-04
    inventory_evidence_ref: EV-C-089
    repository_path: source/src/main/java/com/albertsons/meitem/service/distribution/impl/DirectStoreDistributionServiceImplV1.java
    symbol: ObjectId
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f75701637506f570a221c81f368471dcf48d447682899928c6472de918978f7f
    original_line_range:
      start_line: 453
      end_line: 453
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        distribution.setId(String.valueOf(new ObjectId()));"
  - evidence_id: EV-F-011-05
    inventory_evidence_ref: EV-E-092
    repository_path: source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java
    symbol: Retryable
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f8a63b4008db104220c3d3c63228d279f03819fd151ae2f4ec00d079fe48c69c
    original_line_range:
      start_line: 350
      end_line: 350
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Retryable(value = {MongoCommandException.class, UncategorizedMongoDbException.class}, maxAttemptsExpression = \"${saveDraft.retry.maxAttempts}\","
```

### F-012: Optiva Kafka publication is fire-and-forget after item creation; send failures are logged at INFO and never retried or surfaced

CreateItemProxy.saveItemNew completes item creation and then, when the MSP_OPTIVA_INTEGRATION toggle is active, calls the @Async publishKafkaMessageForOptivaIntegration, which sends one message per ingredient through KafkaPublishService.sendMessage. sendMessage calls kafkaTemplate.send(topic, message), returns void, and attaches a whenComplete callback that logs failure at INFO and success with the offset. The HTTP 201 response does not depend on the send. No retry, outbox or failure record exists. acks and enable.idempotence are not set, so the kafka-clients defaults all and true apply.

Risk: When the regional cluster is unavailable or slow beyond delivery.timeout.ms (CFS-A-005, CFS-A-009), or the pod stops before the @Async task runs (CFS-A-010), the item exists in MongoDB but the Optiva event is lost with only an INFO log line. Nothing allows the event to be found or resent, so downstream Optiva state diverges from the item store.

```yaml
finding:
  finding_id: F-012
  title: Optiva Kafka publication is fire-and-forget after item creation; send failures are logged at INFO and never retried or surfaced
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-KAFKA-005 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-KAFKA-005
  related_control_ids:
  - KAFKA-002
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: confluent-kafka
    standard_id: confluent-kafka
    version: 3.2.0
    grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  control_activation:
  - control_id: APP-KAFKA-005
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: KAFKA-002
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    confluent-kafka: in_scope (approved_application_architecture_context)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: CreateItemProxy.saveItemNew completes item creation and then, when the MSP_OPTIVA_INTEGRATION toggle is active, calls the @Async publishKafkaMessageForOptivaIntegration, which sends one message per ingredient through KafkaPublishService.sendMessage. sendMessage calls kafkaTemplate.send(topic, message), returns void, and attaches a whenComplete callback that logs failure at INFO and success with the offset. The HTTP 201 response does not depend on the send. No retry, outbox or failure record exists. acks and enable.idempotence are not set, so the kafka-clients defaults all and true apply.
  risk_statement: When the regional cluster is unavailable or slow beyond delivery.timeout.ms (CFS-A-005, CFS-A-009), or the pod stops before the @Async task runs (CFS-A-010), the item exists in MongoDB but the Optiva event is lost with only an INFO log line. Nothing allows the event to be found or resent, so downstream Optiva state diverges from the item store.
  implementation_boundary: Repository-owned publish completion and failure handling. The approved Processing design treats outbound events as additional effects that need a separately approved completion and reconciliation design (EV-A-098); Step 2 does not prescribe an outbox or retry store.
  evidence_boundary: Broker idempotent-write permission and deployed producer overrides are external (EG-D-004). Whether the toggle is active is runtime state (EG-D-005). Downstream consumers are external (EG-D-006).
  related_step1_items:
  - EG-D-004
  - EG-D-005
  - EG-D-006
  - UNC-D-003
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
    processing_model: stateless_producer
    regional_processing_model: multi_active
    external_side_effects: unknown
    kafka_backed_state: none
    conditional_assumptions: []
    related_state_dependencies:
    - mongodb (MDB-INT-001, MDB-INT-002, MDB-INT-003; Atlas Global Cluster target; atlas_kafka_scenario consistent)
    - ibm-db2 (written by production code; role unresolved under ARCH-CONFLICT-001; no Kafka scenario effect)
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
    - durability
    - failure_observability
    failure_scenario: The regional Kafka cluster is unavailable or does not acknowledge, or the pod stops before the async publish runs (CFS-A-005, CFS-A-009, CFS-A-010).
    target_architecture_element: TAE-A-005 independent regional Kafka clusters; TAE-A-007 completion contract
    causal_mechanism: The send outcome is not awaited, recorded or retried, and failure is logged only at INFO.
    material_impact: Silent loss of Optiva events for items that exist, with no recovery path.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows the fire-and-forget publish; broker non-acknowledgment is an approved credible scenario; the lost, undetected event is a direct durability impact.
    credible_failure_scenario_refs:
    - CFS-A-005
    - CFS-A-009
    - CFS-A-010
  repository_evidence:
  - evidence_id: EV-F-012-01
    inventory_evidence_ref: EV-D-019
    repository_path: source/src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java
    symbol: sendMessage
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 38a38926d3311ae7121afeca08678c3caa042e708505739aea720a65364b843d
    original_line_range:
      start_line: 22
      end_line: 32
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    public void sendMessage(String message) {\r\n\r\n        CompletableFuture<SendResult<String, String>> completableFuture = kafkaTemplate.send(topic, message);\r\n        completableFuture.whenComplete(\r\n            (result, ex) -> {\r\n                if (ex != null) {\r\n                    log.info(\"Unable to send message=[\" + message + \"] due to : \" + ex.getMessage());\r\n                } else if (result != null) {\r\n                    log.info(\"Sent message=[\" + message + \"] with offset=[\" + result.getRecordMetadata().offset() + \"]\");\r\n                }\r\n            });"
  - evidence_id: EV-F-012-02
    inventory_evidence_ref: EV-D-020
    repository_path: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java
    symbol: publishKafkaMessageForOptivaIntegration
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b52ae6ac01a439a5665ee33b8adddcc2a38068ed5c85fa8705dfd135edde8eb3
    original_line_range:
      start_line: 30
      end_line: 37
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Async\r\n    public void publishKafkaMessageForOptivaIntegration(CreateItemV3Request createItemV3Request, CreateItemV4Response createItemV4Response) {\r\n        log.debug(\"Inside publishKafkaMessageForOptivaIntegration\");\r\n        Optional.ofNullable(createItemV3Request)\r\n                .map(CreateItemV3Request::getData)\r\n                .filter(data -> isValidData(data, createItemV4Response))\r\n                .filter(this::isIngredientMaterial)\r\n                .ifPresent(data -> processAndSendMessage(data.getOverview().getItemId(), data.getIngredients().getIngredientInfo()));"
  - evidence_id: EV-F-012-03
    inventory_evidence_ref: EV-D-022
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/CreateItemProxy.java
    symbol: saveItemNew
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 96aee8fb87966fa7b80d9b4b0fb071075d0aaf32ab5b07248500af5d46a0ee5b
    original_line_range:
      start_line: 169
      end_line: 183
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public Object saveItemNew(AuthRole authRole , CreateItemRequest createItemRequest, boolean isDSD){\r\n        if (ObjectUtils.isNotEmpty(createItemRequest) && !createItemRequest.getItemId().isEmpty() ) {\r\n            CreateItemV3Request createItemV3Request =  createItemV3Service.createItemRequest(authRole, createItemRequest.getItemId() , createItemRequest.getDistributionIds());\r\n\r\n            log.info(\"saveItemNew->> createItemV3Request {} \" , createItemV3Request);\r\n            Object result = isDSD ? saveItemWithHierarchyGroups(authRole,createItemV3Request) : createWarehouseItemProxy.saveWarehouseItemWithHierarchyGroups(authRole,createItemV3Request);\r\n            CreateItemV4Response createItemV4Response = (CreateItemV4Response) result;\r\n            log.info(\"Started publishing message to Optiva {}\", optivaIntegrationService);\r\n            if (featureManager.isActive(ItemFeatures.MSP_OPTIVA_INTEGRATION)) {\r\n                optivaIntegrationService.publishKafkaMessageForOptivaIntegration(createItemV3Request, createItemV4Response);\r\n            }\r\n            if (featureManager.isActive(ItemFeatures.ENABLE_AUDIT_INFO_AND_SIMS_UPDATE)) {\r\n                log.info(\"saveItemNew Legacy Client Service getting invoked for itemId: {}\", createItemRequest.getItemId());\r\n                auditInfoUtils.updateMaintainAuditInfo(createItemRequest.getItemId(), authToken);\r\n                legacyClientService.updateCreateUserIdInSIMSBasedOnCics(cicsUtil.getCorporateItemCodesByItemId(createItemRequest.getItemId()), username);"
  - evidence_id: EV-F-012-04
    inventory_evidence_ref: EV-D-015
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
    symbol: producerFactory
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e36104bdf85378bb348ba4b6e291f52558eb02f2f5627088320044dc84cf4297
    original_line_range:
      start_line: 59
      end_line: 77
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public ProducerFactory<String, String> producerFactory() {\r\n        Map<String, Object> config = new HashMap<>();\r\n        config.put(ProducerConfig.BOOTSTRAP_SERVERS_CONFIG, bootstrapServer);\r\n        config.put(ProducerConfig.KEY_SERIALIZER_CLASS_CONFIG, StringSerializer.class);\r\n        config.put(ProducerConfig.VALUE_SERIALIZER_CLASS_CONFIG, StringSerializer.class);\r\n\r\n        config.put(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG, saslVal);\r\n        config.put(SaslConfigs.SASL_MECHANISM, saslMech);\r\n        config.put(SaslConfigs.SASL_JAAS_CONFIG,\r\n            securityLoginModule.concat(\" required username=\").concat(username).concat(\" password=\").concat(specialCharacterCheck(password))\r\n                .concat(\";\"));\r\n        config.put(SslConfigs.SSL_ENDPOINT_IDENTIFICATION_ALGORITHM_CONFIG, \"\");\r\n\r\n/*        // ===== SSL truststore (NEW) =====\r\n        config.put(SslConfigs.SSL_TRUSTSTORE_LOCATION_CONFIG, truststoreLocation);\r\n        config.put(SslConfigs.SSL_TRUSTSTORE_PASSWORD_CONFIG, truststorePassword);\r\n        config.put(SslConfigs.SSL_TRUSTSTORE_TYPE_CONFIG, truststoreType);*/\r\n\r\n        return new DefaultKafkaProducerFactory<>(config);"
```

### F-013: Optiva records have a null key and no eventId or originRegion header, contrary to the approved Kafka identity and ordering contract

processAndSendMessage builds one JSON message {itemId, ingredientId} per ingredient and calls sendMessage, which uses kafkaTemplate.send(topic, message) with no key and no headers. No eventId, originRegion, causation or correlation identifier is produced anywhere on the publish path.

Risk: The approved Kafka design requires producers to set eventId and originRegion once per logical event and to key records by the business record identifier, because mirroring, offset recovery and replay are expected to deliver duplicates (EV-A-078, EV-A-080, EV-A-082). After a regional cluster loss and recovery or a mirroring interruption (CFS-A-005, CFS-A-006), consumers of the Optiva topic in either region cannot recognize duplicate or mirrored copies, and records for the same item land on different partitions with no per-item order.

```yaml
finding:
  finding_id: F-013
  title: Optiva records have a null key and no eventId or originRegion header, contrary to the approved Kafka identity and ordering contract
  finding_status: verified
  severity: critical
  severity_basis: primary control KAFKA-011 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: KAFKA-011
  related_control_ids:
  - APP-KAFKA-006
  - KAFKA-AA-003
  - KAFKA-ATLAS-002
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
  - control_id: APP-KAFKA-006
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: KAFKA-AA-003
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
  shared_service_scope:
    confluent-kafka: in_scope (approved_application_architecture_context)
    application: master standard (application scope)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: processAndSendMessage builds one JSON message {itemId, ingredientId} per ingredient and calls sendMessage, which uses kafkaTemplate.send(topic, message) with no key and no headers. No eventId, originRegion, causation or correlation identifier is produced anywhere on the publish path.
  risk_statement: The approved Kafka design requires producers to set eventId and originRegion once per logical event and to key records by the business record identifier, because mirroring, offset recovery and replay are expected to deliver duplicates (EV-A-078, EV-A-080, EV-A-082). After a regional cluster loss and recovery or a mirroring interruption (CFS-A-005, CFS-A-006), consumers of the Optiva topic in either region cannot recognize duplicate or mirrored copies, and records for the same item land on different partitions with no per-item order.
  implementation_boundary: 'Repository-owned record construction on the Optiva publish path: record key and identity headers. Step 2 does not define the header schema beyond the approved contract and does not change the payload contract with Optiva consumers.'
  evidence_boundary: Optiva consumers are in other repositories (EG-D-006). Deployed topic mirroring is external (EG-A-002, EG-D-003).
  related_step1_items:
  - EG-D-006
  - EG-A-002
  - EG-D-003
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
    processing_model: stateless_producer
    regional_processing_model: multi_active
    external_side_effects: unknown
    kafka_backed_state: none
    conditional_assumptions: []
    related_state_dependencies:
    - mongodb (MDB-INT-001, MDB-INT-002, MDB-INT-003; Atlas Global Cluster target; atlas_kafka_scenario consistent)
    - ibm-db2 (written by production code; role unresolved under ARCH-CONFLICT-001; no Kafka scenario effect)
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
    - recovery
    failure_scenario: A regional Kafka cluster is lost and recovered through checkpoint and offset translation, or topic mirroring is interrupted (CFS-A-005, CFS-A-006).
    target_architecture_element: TAE-A-005 independent regional Kafka clusters; TAE-A-006 topic mirroring with origin topics and offset translation
    causal_mechanism: Records have no stable identity or key that survives mirroring and replay.
    material_impact: Duplicate Optiva events after failover cannot be deduplicated and per-item ordering is lost.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence contradicts approved contract rows for an approved target element; duplicate delivery after recovery is an approved credible scenario.
    credible_failure_scenario_refs:
    - CFS-A-005
    - CFS-A-006
  repository_evidence:
  - evidence_id: EV-F-013-01
    inventory_evidence_ref: EV-D-021
    repository_path: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java
    symbol: processAndSendMessage
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: cf42adfb3b09a53d1af46d0b0d00c6bdb74fd4976c26c25d9d58ddf43a48b43e
    original_line_range:
      start_line: 57
      end_line: 69
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private void processAndSendMessage(String itemId, List<IngredientInfo> ingredientInfoStream) {\r\n        ingredientInfoStream.forEach(ingredientInfo -> {\r\n            Integer ingredientId = ingredientInfo.getIngredientId();\r\n            ObjectNode kafkaMessageNode = new ObjectMapper().createObjectNode()\r\n                    .put(\"itemId\", itemId)\r\n                    .put(\"ingredientId\", ingredientId);\r\n            try {\r\n                log.info(\"Publishing Kafka message for new Ingredient item Optiva Integration: {}\", kafkaMessageNode);\r\n                kafkaPublisherService.sendMessage(kafkaMessageNode.toString());\r\n            } catch (Exception e) {\r\n                log.error(\"Error while publishing Kafka message for itemId={}, ingredientId={}: {}\", itemId, ingredientId, e.getMessage(), e);\r\n            }\r\n        });"
  - evidence_id: EV-F-013-02
    inventory_evidence_ref: EV-D-019
    repository_path: source/src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java
    symbol: sendMessage
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 38a38926d3311ae7121afeca08678c3caa042e708505739aea720a65364b843d
    original_line_range:
      start_line: 22
      end_line: 32
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void sendMessage(String message) {\r\n\r\n        CompletableFuture<SendResult<String, String>> completableFuture = kafkaTemplate.send(topic, message);\r\n        completableFuture.whenComplete(\r\n            (result, ex) -> {\r\n                if (ex != null) {\r\n                    log.info(\"Unable to send message=[\" + message + \"] due to : \" + ex.getMessage());\r\n                } else if (result != null) {\r\n                    log.info(\"Sent message=[\" + message + \"] with offset=[\" + result.getRecordMetadata().offset() + \"]\");\r\n                }\r\n            });"
  - evidence_id: EV-F-013-03
    inventory_evidence_ref: EV-D-016
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
    symbol: kafkaTemplate
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 1d46fbba7d7ee2cfa8f7857189e437faa773e1faa4e9534b27fb549be3b5e100
    original_line_range:
      start_line: 81
      end_line: 83
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public KafkaTemplate<String, String> kafkaTemplate() {\r\n        return new KafkaTemplate<>(producerFactory());\r\n    }"
```

### F-014: Dependency failures become empty, false, null, logged-only or detached outcomes and processing continues

DeleteModifyGtinServiceImpl.fetchExternalApiData maps any enrichment-gateway error, including timeouts and 5xx, to false through onErrorReturn(false), which reads as "GTIN not present". WorkflowServiceClient.getNextItem, CommonDistributionServiceImpl.getVendorName and VendorUtil.getVendorName turn every error into an empty result; getVendorEmails returns an empty set; IMT lookups return null. Workflow draft, start, progress and distribution updates log failures and the item flow continues; lifecycle status PUTs are @Async fire-and-forget from four call sites. The spreadsheet-info PUT to meitem-api is started with subscribe() and not awaited.

Risk: During dependency latency or outage (CFS-A-011), callers receive results that look valid: a GTIN treated as absent, an item with no next workflow step, an email with no vendor recipients, and items whose workflow state was never updated. Lifecycle updates can apply out of order. Operators and callers cannot tell a failure from a genuine empty result, and nothing records the work for later repair.

```yaml
finding:
  finding_id: F-014
  title: Dependency failures become empty, false, null, logged-only or detached outcomes and processing continues
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-CORRECT-002 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-CORRECT-002
  related_control_ids:
  - APP-REACT-002
  - APP-REACT-003
  - APP-FALLBACK-001
  - APP-WEB-002
  - APP-STATE-001
  - HTTP-008
  - AKS-ISTIO-015
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: http-client
    standard_id: SPRINGBOOT-HTTP-CLIENT
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-http-client.md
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
  - control_id: APP-REACT-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-REACT-003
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
  - control_id: APP-WEB-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-STATE-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: HTTP-008
    standard: http-client
    activation_route: production_dependency
    activation_signal: production_code_evidence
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
    http-client: cross-cutting client standard; concrete upstreams are repository-observed (OD-E-001 to OD-E-019)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: DeleteModifyGtinServiceImpl.fetchExternalApiData maps any enrichment-gateway error, including timeouts and 5xx, to false through onErrorReturn(false), which reads as "GTIN not present". WorkflowServiceClient.getNextItem, CommonDistributionServiceImpl.getVendorName and VendorUtil.getVendorName turn every error into an empty result; getVendorEmails returns an empty set; IMT lookups return null. Workflow draft, start, progress and distribution updates log failures and the item flow continues; lifecycle status PUTs are @Async fire-and-forget from four call sites. The spreadsheet-info PUT to meitem-api is started with subscribe() and not awaited.
  risk_statement: 'During dependency latency or outage (CFS-A-011), callers receive results that look valid: a GTIN treated as absent, an item with no next workflow step, an email with no vendor recipients, and items whose workflow state was never updated. Lifecycle updates can apply out of order. Operators and callers cannot tell a failure from a genuine empty result, and nothing records the work for later repair.'
  implementation_boundary: Repository-owned error mapping at these call sites, distinguishing failure from no data, and surfacing or recording failed mutations. Step 2 does not decide which flows may degrade; that is a product decision.
  evidence_boundary: Downstream idempotency and the semantics of empty responses from external services are external (EG-D-007).
  related_step1_items:
  - EG-D-007
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - fault_tolerance
    - failure_observability
    failure_scenario: An HTTP dependency such as the workflow service, the enrichment gateway, the vendor service or IMT is slow or failing (CFS-A-011).
    target_architecture_element: TAE-A-009 APIM-mediated and service-to-service outbound calls
    causal_mechanism: Error handlers convert failures into default values or discard them, and asynchronous mutations are detached from the caller.
    material_impact: Silent incorrect outcomes and lost workflow state changes during dependency failure, invisible to monitoring.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows the conversions; dependency failure is an approved scenario; the loss of failure visibility and of state changes is a direct fault-tolerance impact.
    credible_failure_scenario_refs:
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-014-01
    inventory_evidence_ref: EV-E-069
    repository_path: source/src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java
    symbol: onErrorReturn
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e0b2e9a8edbb22a8bfcd82a2f3c715988471d58cf9dfe7eaa9586722cd8afa9a
    original_line_range:
      start_line: 435
      end_line: 448
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private boolean fetchExternalApiData(EnrichInfoRequest enrichInfoRequest) {\r\n        List<String> requestForExternalApi = egInfoServiceImpl.generateRequestForExternalApi(\r\n                enrichInfoRequest.getExternalApiRequests());\r\n        UriComponentsBuilder uriComponentsBuilder = egInfoServiceImpl.buildUri(requestForExternalApi);\r\n        webClient = WebClient.builder().build();\r\n\r\n        return Optional.ofNullable(webClient.get()\r\n                .uri(uriComponentsBuilder.toUriString())\r\n                .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)\r\n                .retrieve()\r\n                .toBodilessEntity()\r\n                .map(responseEntity -> responseEntity.getStatusCode() != HttpStatus.NOT_FOUND)\r\n                .onErrorReturn(false)\r\n                .block()).orElse(false);"
  - evidence_id: EV-F-014-02
    inventory_evidence_ref: EV-E-054
    repository_path: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
    symbol: getNextItem
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b3716e67cd3efb53b9bca72c2a85444002952fe3e8d70039cd887aafd8762a1a
    original_line_range:
      start_line: 421
      end_line: 434
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public NextItemResponse getNextItem() throws Exception {\r\n        try {\r\n            HttpEntity<ItemListRequest> reqHeader = new HttpEntity<>(headers);\r\n            URIBuilder uriBuilder = new URIBuilder(workflowConfig.getBaseUrl());\r\n            URI uri = uriBuilder.setPath(uriBuilder.getPath() + workflowConfig.getNextItemPath()).build();\r\n            log.info(\"Workflow service next item  endpoint : load balancer url : {} \", uriBuilder.getPath());\r\n\r\n            NextItemResponse nextItemResponse = WebClient.builder().build().get().uri(uri).headers(httpHeaders -> {\r\n                httpHeaders.addAll(reqHeader.getHeaders());\r\n                httpHeaders.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));\r\n            }).retrieve().bodyToMono(NextItemResponse.class).onErrorResume(e -> Mono.empty()).block();\r\n\r\n            log.info(\"Received next item response from Workflow service : {} \", objectMapper.writeValueAsString(nextItemResponse));\r\n            return nextItemResponse;"
  - evidence_id: EV-F-014-03
    inventory_evidence_ref: EV-E-059
    repository_path: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
    symbol: getVendorEmails
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: fca3eaf0849b02d41d96b8f396660369ddf83bc214265ed5e2789bfd94266e7f
    original_line_range:
      start_line: 59
      end_line: 89
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public VendorServiceClient(WebClient webClient) {\r\n        this.webClient = webClient;\r\n    }\r\n\r\n    public Set<String> getVendorEmails(String vendorNumber) {\r\n        try {\r\n            String authToken = httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION);\r\n            if (StringUtils.isBlank(authToken)) {\r\n                //TOBE IMPLEMENTED:  Throw exception when the JWT token integration is done\r\n                return Set.of();\r\n            }\r\n            UserAccessDetails userAccessDetails = webClient.get()\r\n                    .uri(vendorBaseUrl + \"/user/userAccessDetails?pillar=item&vendorNumber=\" + vendorNumber)\r\n                    // TOBE IMPLEMENTED: Replace this with SpringSecurityContext when Token validation is in progress\r\n                    .header(GlobalConstants.AUTHORIZATION, authToken)\r\n                    .retrieve()\r\n                    .bodyToMono(UserAccessDetails.class)\r\n                    .block();\r\n            if (userAccessDetails != null && CollectionUtils.isNotEmpty(userAccessDetails.getUserAccessProfile())) {\r\n                return userAccessDetails.getUserAccessProfile().stream()\r\n                        .map(uap-> uap.getProfileInfo())\r\n                        .map(p -> p.getEmailAddress())\r\n                        // TOBE IMPLEMENTED: Vendor API is returning too many email ids causing a failure to send email.\r\n                        // Limiting this to 10 for now.\r\n                        .limit(MAX_NUMBER_OF_EMAILS)\r\n                        .collect(Collectors.toSet());\r\n            }\r\n        } catch (Exception e) {\r\n            log.error(\"Exception occurred while retrieving vendor email addresses: {}\", e.getMessage());\r\n        }\r\n        return Set.of();"
  - evidence_id: EV-F-014-04
    inventory_evidence_ref: EV-E-075
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java
    symbol: getVendorName
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3d7afa6210de3de9cfb7bcdaa03cb787e3dec9f9303aaa6c226c5c61cd80720f
    original_line_range:
      start_line: 1244
      end_line: 1254
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public String getVendorName(String vendorNumber, String email){\r\n        try {\r\n            URIBuilder uriBuilder = new URIBuilder(vendorBaseUrl);\r\n            URI uri = uriBuilder.setPath(uriBuilder.getPath() + \"user/vendor\").addParameter(\"email\",email).build();\r\n            VendorResponse vendorResponse = WebClient.builder().build().get()\r\n                    .uri(uri)\r\n                    .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))\r\n                    .retrieve()\r\n                    .bodyToMono(VendorResponse.class)\r\n                    .onErrorResume(e -> Mono.empty())\r\n                    .block();"
  - evidence_id: EV-F-014-05
    inventory_evidence_ref: EV-D-051
    repository_path: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
    symbol: draft
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: e396cd4e7ee393afa421b1e7dbb744e1a32601f072ef01d23f9dea6ef262a57b
    original_line_range:
      start_line: 103
      end_line: 124
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void draft(AuthRole role, String itemId,  TransientDistributionModel transientDistribution) {\r\n        DraftDistribution draftDistribution = DraftDistribution.builder()\r\n                .distributionId(transientDistribution.getId())\r\n                .vendorNumber(transientDistribution.getVendorNumber()).build();\r\n\r\n        WorkflowDraftRequest workflowDraftRequest = WorkflowDraftRequest.builder().itemId(itemId)\r\n                .authRole(role.getRole())\r\n                .distributions(List.of(draftDistribution))\r\n                .build();\r\n        try {\r\n            log.info(\"Workflow.draft: Item entry for itemId: {} with request {}\", itemId, workflowDraftRequest);\r\n            HttpEntity<WorkflowDraftRequest> httpEntity = new HttpEntity<>(workflowDraftRequest, headers);\r\n            ResponseEntity<WorkflowStartResponse> workflowResponseEntity = restTemplate.postForEntity(workflowConfig.getDraftPath(), httpEntity, WorkflowStartResponse.class);\r\n            HttpStatusCode statusCode = workflowResponseEntity.getStatusCode();\r\n            if (statusCode == HttpStatus.CREATED) {\r\n                WorkflowStartResponse workflowStartResponse = workflowResponseEntity.getBody();\r\n                log.info(\"Workflow.draft: Item entry completed for itemId: {} with response {}\", itemId, workflowStartResponse);\r\n            } else {\r\n                log.error(\"Workflow.draft: Error received for itemId({}) after calling  Item entry. statusCode={}\", itemId, statusCode);\r\n            }\r\n        } catch (RestClientException exception) {\r\n            log.error(\"Workflow.draft: Error occurred for itemId({}) when calling First time Item entry. Error={}\", itemId, exception.getMessage());"
  - evidence_id: EV-F-014-06
    inventory_evidence_ref: EV-F-058
    repository_path: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
    symbol: updateItemLifecycleStatus
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 749bf696a9a2ba5e7b348f2194a1920637294c274df11f95311f233dba0fc840
    original_line_range:
      start_line: 144
      end_line: 145
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Async\r\n    public void updateItemLifecycleStatus(String itemId, ItemLifecycleStatus lifeCycleStatus) {"
  - evidence_id: EV-F-014-07
    inventory_evidence_ref: EV-F-059
    repository_path: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java
    symbol: subscribe
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: b88d04b2c0544d54d5d503cae5c046db43ac8cac5587be4e24d751febbd22c07
    original_line_range:
      start_line: 60
      end_line: 80
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        webClient.put()\r\n                .uri(uriBuilder -> uriBuilder\r\n                        .path(\"/distributionspreadsheet/spreadsheetinfo\")\r\n                        .build())\r\n                .bodyValue(requestBody)\r\n                .retrieve()\r\n                .onStatus(\r\n                        HttpStatusCode::isError,\r\n                        clientResponse -> clientResponse.bodyToMono(String.class)\r\n                                .flatMap(errorResponse -> {\r\n                                    log.error(\"Error while updating distribution spreadsheetInfo for distributionId: {}, error: {}\",\r\n                                            distributionId, errorResponse);\r\n                                    return Mono.error(new RuntimeException(errorResponse));\r\n                                })\r\n                )\r\n                .bodyToMono(Void.class)\r\n                .doOnSuccess(unused ->\r\n                        log.info(\"Distribution spreadsheetInfo updated for distributionId: {}\", distributionId))\r\n                .doOnError(exception ->\r\n                        log.error(\"Failed to update distribution spreadsheetInfo for distributionId: {}\", distributionId, exception))\r\n                .subscribe();"
  - evidence_id: EV-F-014-08
    inventory_evidence_ref: EV-E-065
    repository_path: source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java
    symbol: fetchAndSaveSmicDetails
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: d3b09d96e438d6bc772694f5e11dce92618b2a033510eb2b1efbb51b64e72d89
    original_line_range:
      start_line: 727
      end_line: 743
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public GenericResponse fetchAndSaveSmicDetails(String ldapId, String source){\r\n        GenericResponse.GenericResponseBuilder genericResponseBuilder = GenericResponse.builder().code(GlobalConstants.PREFERENCES_CREATED);\r\n        List<ImtMerchantDataResponse> imtMerchantDataResponses = null;\r\n        if(\"BATCH\".equalsIgnoreCase(source) && (featureManager.isActive(ItemFeatures.SMIC_AUTH_NM) || featureManager.isActive(ItemFeatures.SMIC_AUTH_DM)))\r\n        {\r\n            log.info(\"Batch job is running for fetching SMIC details\");\r\n                WebClient webClient = WebClient.builder().baseUrl(imtBaseUrl).build();\r\n                try {\r\n                    imtMerchantDataResponses= webClient.get().uri(API_ITEM_DESKUSERS)\r\n                            .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)\r\n                            .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))\r\n                            .retrieve()\r\n                            .bodyToMono(new ParameterizedTypeReference<List<ImtMerchantDataResponse>>() {\r\n                            })\r\n                            .block();\r\n                } catch (Exception e) {\r\n                    log.error(\"Error while fetching data from IMT\", e);"
```

### F-015: Failures and stuck work produce no metric, health signal or alertable level

Production code registers no custom meter (MeterRegistry, Counter, Timer and Gauge all 0; one @Observed method). Optiva send failures are logged at INFO. Workflow mutation failures are logged and processing continues. Bulk upload v1 writes its final error count only when the loop ends and logs any Throwable. The stale-lock jobs, the attribute job and the change stream emit no run or last-success signal, and no Kafka producer metric or health contributor exists. Metrics export only framework meters with application, drcategory and apm tags.

Risk: When a dependency fails or work stops (CFS-A-008, CFS-A-011), for example Optiva publication failing, a bulk upload stalling after a pod restart, or the change stream stopping, pod health stays UP and no metric changes, so operators cannot detect the failure or verify recovery after a regional failover.

```yaml
finding:
  finding_id: F-015
  title: Failures and stuck work produce no metric, health signal or alertable level
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-AA-016 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-AA-016
  related_control_ids:
  - APP-OBS-002
  - AKS-ISTIO-014
  - KAFKA-007
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  - standard: confluent-kafka
    standard_id: confluent-kafka
    version: 3.2.0
    grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  control_activation:
  - control_id: APP-AA-016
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
  - control_id: KAFKA-007
    standard: confluent-kafka
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
    confluent-kafka: in_scope (approved_application_architecture_context)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: Production code registers no custom meter (MeterRegistry, Counter, Timer and Gauge all 0; one @Observed method). Optiva send failures are logged at INFO. Workflow mutation failures are logged and processing continues. Bulk upload v1 writes its final error count only when the loop ends and logs any Throwable. The stale-lock jobs, the attribute job and the change stream emit no run or last-success signal, and no Kafka producer metric or health contributor exists. Metrics export only framework meters with application, drcategory and apm tags.
  risk_statement: When a dependency fails or work stops (CFS-A-008, CFS-A-011), for example Optiva publication failing, a bulk upload stalling after a pod restart, or the change stream stopping, pod health stays UP and no metric changes, so operators cannot detect the failure or verify recovery after a regional failover.
  implementation_boundary: Repository-owned failure and progress signals for publication, bulk uploads, scheduled jobs, the change stream and outbound mutations. Step 2 does not define alert thresholds.
  evidence_boundary: Metric backends, dashboards and alert rules are external. Trace export depends on the external agent (APP-OBS-001, not_assessed).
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
    processing_model: stateless_producer
    regional_processing_model: multi_active
    external_side_effects: unknown
    kafka_backed_state: none
    conditional_assumptions: []
    related_state_dependencies:
    - mongodb (MDB-INT-001, MDB-INT-002, MDB-INT-003; Atlas Global Cluster target; atlas_kafka_scenario consistent)
    - ibm-db2 (written by production code; role unresolved under ARCH-CONFLICT-001; no Kafka scenario effect)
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
    failure_scenario: A dependency failure or stalled background work during normal operation or after failover (CFS-A-008, CFS-A-011).
    target_architecture_element: TAE-A-002 JVM runtime on AKS with required runtime observability
    causal_mechanism: Failures are logged at non-alerting levels or not at all, and no counter or progress metric exists.
    material_impact: Service failures and incomplete recovery cannot be detected or verified (cannot_detect_service_failure, cannot_verify_recovery).
    non_resiliency_category: not_applicable
    classification_rationale: Observability findings qualify when they prevent detection of service failure or verification of recovery; repository evidence shows both for approved runtime observability.
    credible_failure_scenario_refs:
    - CFS-A-008
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-015-01
    inventory_evidence_ref: EV-F-052
    repository_path: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
    symbol: updateErrorItemCount
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: eadd45eefd6aba5686531e25a14895de34109e1cb50193df801239bb32c07873
    original_line_range:
      start_line: 133
      end_line: 137
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "            bulkUploadCountService.updateErrorItemCount(bulkUploadId);\r\n            log.info(\"[{}] Final count reconciliation done for bulkUploadId: {}\", threadName, bulkUploadId);\r\n\r\n        } catch (Throwable t) {\r\n            log.error(\"[{}] FATAL: async thread died unexpectedly for bulkUploadId: {} — processing halted\","
  - evidence_id: EV-F-015-02
    inventory_evidence_ref: EV-D-019
    repository_path: source/src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java
    symbol: sendMessage
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 38a38926d3311ae7121afeca08678c3caa042e708505739aea720a65364b843d
    original_line_range:
      start_line: 22
      end_line: 32
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void sendMessage(String message) {\r\n\r\n        CompletableFuture<SendResult<String, String>> completableFuture = kafkaTemplate.send(topic, message);\r\n        completableFuture.whenComplete(\r\n            (result, ex) -> {\r\n                if (ex != null) {\r\n                    log.info(\"Unable to send message=[\" + message + \"] due to : \" + ex.getMessage());\r\n                } else if (result != null) {\r\n                    log.info(\"Sent message=[\" + message + \"] with offset=[\" + result.getRecordMetadata().offset() + \"]\");\r\n                }\r\n            });"
  - evidence_id: EV-F-015-03
    inventory_evidence_ref: EV-D-054
    repository_path: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
    symbol: progress
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 50c67ccdca405654b268e6613552ab551e90afc5455e669331be5610646acca2
    original_line_range:
      start_line: 166
      end_line: 190
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void progress(String itemId, List<com.albertsons.meitem.core.request.distribution.Distribution> distributions,String status) {\r\n        List<DivisionProgressRequest> divisionProgressRequest = new ArrayList<>();\r\n        distributions.forEach(\r\n                d -> divisionProgressRequest.addAll(getDistributionsForProgress(d, status))\r\n        );\r\n\r\n        WorkflowProgressRequest workflowProgressRequest = WorkflowProgressRequest.builder().itemId(itemId)\r\n                .locations(divisionProgressRequest).build();\r\n        try {\r\n            log.info(\"Workflow.start: Starting for itemId: {} with request {}\", itemId, workflowProgressRequest);\r\n            HttpHeaders headersProgress = new HttpHeaders();\r\n            headersProgress.addAll(headers);\r\n            headersProgress.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));\r\n            HttpEntity<WorkflowProgressRequest> httpEntity = new HttpEntity<>(workflowProgressRequest, headersProgress);\r\n            ResponseEntity<WorkflowProgressResponse> workflowResponseEntity = restTemplate.postForEntity(workflowConfig.getProgressPath(), httpEntity, WorkflowProgressResponse.class);\r\n            HttpStatusCode statusCode = workflowResponseEntity.getStatusCode();\r\n            if (statusCode == HttpStatus.OK) {\r\n                WorkflowProgressResponse workflowProgressResponse = workflowResponseEntity.getBody();\r\n                log.info(\"Workflow.start: Completed for itemId: {} with response {}\", itemId, workflowProgressResponse);\r\n            } else {\r\n                log.error(\"Workflow.start: Error received for itemId({}) after calling. statusCode={}\", itemId, statusCode);\r\n            }\r\n        } catch (RestClientException exception) {\r\n            log.error(\"Workflow.start: Error occurred for itemId({}) when calling. Error={}\", itemId, ExceptionUtils.getStackTrace(exception));\r\n           // throw new ItemCreationException(\"Error occurred while calling workflow service to progress item\");"
  - evidence_id: EV-F-015-04
    inventory_evidence_ref: EV-B-064
    repository_path: source/src/main/resources/application.yml
    symbol: percentiles-histogram
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 08191fc04f76d83af613d51daab6bbf990d59cc10da0d859c107e0812824c47d
    original_line_range:
      start_line: 31
      end_line: 54
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "  info:\r\n    env:\r\n      enabled: true\r\n  metrics:\r\n    tags:\r\n      application: ${spring.application.name}\r\n      drcategory: dr2\r\n      apm: micrometer\r\n    export:\r\n      prometheus:\r\n        enabled: true\r\n        step: 60\r\n    enable:\r\n      jvm: true\r\n      process: true\r\n      system: true\r\n    distribution:\r\n      percentiles-histogram:\r\n        http:\r\n          server:\r\n            requests: true\r\n        all: true\r\n      percentiles:\r\n        all: 0, 0.5, 0.75, 0.95, 0.99, 1.0"
  - evidence_id: EV-F-015-05
    inventory_evidence_ref: EV-B-105
    repository_path: source/src/main/java/com/albertsons/meitem/controller/item/egw/EnrichmentGatewayController.java
    symbol: Observed
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 10f766f6786d413497149b9b8877f92c002c2287e4d380038e528e7d0f54e609
    original_line_range:
      start_line: 46
      end_line: 46
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Observed(name = \"Performance.Track.Handler.observer\")"
```

### F-016: Telemetry has no region identity, MongoDB command metrics or propagated correlation

Metric common tags are application (from an unset spring.application.name), drcategory dr2 and apm; no region, zone or cluster tag exists, and the JSON log pattern carries trace and span ids from MDC but no region. No application code puts a value in MDC; LoggingInterceptor reads the trace id through the agent-shaded Span API for its own log line. The custom MongoClient beans register no CommandListener or pool metrics. DCAT requests and Optiva records carry no correlation or region identifier, and no correlation header is propagated on outbound calls.

Risk: With both regions active, an incident cannot be attributed to the serving region, and slow or failing database operations cannot be tied to a region, operation or business request, so failover decisions and post-failover verification rely on guesswork (CFS-A-001, CFS-A-002).

```yaml
finding:
  finding_id: F-016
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
  - APIM-006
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
  - standard: apim
    standard_id: apim
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-apim.md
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
  - control_id: APIM-006
    standard: apim
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
    apim: in_scope (approved_application_architecture_context)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: Metric common tags are application (from an unset spring.application.name), drcategory dr2 and apm; no region, zone or cluster tag exists, and the JSON log pattern carries trace and span ids from MDC but no region. No application code puts a value in MDC; LoggingInterceptor reads the trace id through the agent-shaded Span API for its own log line. The custom MongoClient beans register no CommandListener or pool metrics. DCAT requests and Optiva records carry no correlation or region identifier, and no correlation header is propagated on outbound calls.
  risk_statement: With both regions active, an incident cannot be attributed to the serving region, and slow or failing database operations cannot be tied to a region, operation or business request, so failover decisions and post-failover verification rely on guesswork (CFS-A-001, CFS-A-002).
  implementation_boundary: Repository-owned telemetry tags, MongoDB client instrumentation and correlation propagation. Step 2 does not choose a tracing product.
  evidence_boundary: The deployed SPRING_APPLICATION_NAME and agent attachment are external (EG-B-002, EG-B-005, UNC-B-004).
  related_step1_items:
  - EG-B-002
  - EG-B-005
  - UNC-B-004
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - failure_observability
    - regional_failover
    failure_scenario: Loss or degradation of one active region or one Atlas zone (CFS-A-001, CFS-A-002).
    target_architecture_element: TAE-A-001 AKS multi-region active-active deployment; TAE-A-002 JVM runtime with required runtime observability
    causal_mechanism: Telemetry lacks region and operation attribution and request correlation.
    material_impact: Failover verification and incident recovery are blocked by the inability to localize failures (blocks_failover_verification).
    non_resiliency_category: not_applicable
    classification_rationale: Observability findings qualify when they block failover verification; region attribution is required for the approved two-region target.
    credible_failure_scenario_refs:
    - CFS-A-001
    - CFS-A-002
  repository_evidence:
  - evidence_id: EV-F-016-01
    inventory_evidence_ref: EV-F-100
    repository_path: source/src/main/resources/application.yml
    symbol: drcategory
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 55f81b29d2d40f580e068319c5d73342ff7fca4385cfd65431244a7dcf5a0ade
    original_line_range:
      start_line: 35
      end_line: 38
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    tags:\r\n      application: ${spring.application.name}\r\n      drcategory: dr2\r\n      apm: micrometer"
  - evidence_id: EV-F-016-02
    inventory_evidence_ref: EV-B-081
    repository_path: source/src/main/resources/application.yml
    symbol: trace_id
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6ac05b359d82c696886708d6466e2826e2f4b078b8b4e7f69409a15a8410dd1e
    original_line_range:
      start_line: 282
      end_line: 302
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "logging:\r\n  pattern:\r\n    console: \"{\\\"timestamp\\\":\\\"%d{ISO8601}\\\",\\\"trace_id\\\":\\\"%X{trace_id}\\\",\\\"span_id\\\":\\\"%X{span_id}\\\",\\\"trace_flags\\\":\\\"%X{trace_flags}\\\",\\\"parentspanid\\\":\\\"%X{span_id}\\\",\\\"message\\\":\\\"%m\\\"}%n\"\r\n  level:\r\n    org:\r\n      springframework:\r\n        web: DEBUG\r\n        data:\r\n          mongodb:\r\n            core:\r\n              MongoTemplate: DEBUG\r\n    com:\r\n      albertsons:\r\n        meitem:\r\n          interceptor: DEBUG\r\n          aspect: DEBUG\r\n          service:\r\n            bulkitemupload: DEBUG\r\n          controller:\r\n            item:\r\n              bulkupload: DEBUG"
  - evidence_id: EV-F-016-03
    inventory_evidence_ref: EV-B-098
    repository_path: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java
    symbol: Span.current
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: dd0f010e078acec2f9dbfc86afc17a9dff882cc2345ed7f26efd50ca0e8185e0
    original_line_range:
      start_line: 52
      end_line: 66
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) throws Exception {\r\n        // Capture start time of API call\r\n        request.setAttribute(\"startTime\", System.currentTimeMillis());\r\n\r\n        // Set traceId\r\n            Optional.ofNullable(Span.current().getSpanContext().getTraceId()).ifPresent(traceId -> {\r\n                synchronized (requestContextThreadLocal) {\r\n                    Map<String, Object> requestContextMap = requestContextThreadLocal.get();\r\n                    requestContextMap.put(\"traceId\", traceId);\r\n\r\n                    log.info(\"traceId:{}\", traceId);\r\n                }\r\n            });\r\n        extractAndStoreAuthRoleAndVendorNumber(request);\r\n        return true;"
  - evidence_id: EV-F-016-04
    inventory_evidence_ref: EV-C-003
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
    symbol: mongoClient
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 005daea4cc151ca3642ccc665da22341e52e9dd903c1c550651707b47db38c26
    original_line_range:
      start_line: 51
      end_line: 56
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @Primary\r\n    @Bean\r\n    public MongoClient mongoClient() {\r\n        String connectionString = urlPrefix + username + \":\" + password + \"@\" + mongoDbHost;\r\n        return MongoClients.create(new ConnectionString(connectionString));\r\n    }"
  - evidence_id: EV-F-016-05
    inventory_evidence_ref: EV-E-085
    repository_path: source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java
    symbol: Ocp-Apim-Subscription-Key
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a58ba7c91556c3730af3c4b2cc691cc1d613e6026bd8fc35d8fff53ba821dcde
    original_line_range:
      start_line: 97
      end_line: 106
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private HttpHeaders setHeaders(String token){\r\n        String contentType = \"application/vnd.safeway.config.master.product.v1+json\";\r\n        HttpHeaders headers = new HttpHeaders();\r\n        Map<String, String> dcatAPIMHeaders = apimConfig.getApimApiHeader();\r\n        String bearerToken= \"Bearer \"+token;\r\n        headers.set(\"Authorization\", bearerToken);\r\n        headers.set(\"Ocp-Apim-Subscription-Key\", dcatAPIMHeaders.get(\"Ocp-Apim-Subscription-Key\"));\r\n        headers.set(\"Content-Type\", contentType);\r\n        headers.set(\"Client-ID\", dcatAPIMHeaders.get(\"Client-ID\"));\r\n        return headers;"
```

### F-017: Timeout, health-transition, shutdown, Atlas election and cross-cluster Kafka behavior is untested

The 412 test files are Mockito unit tests and MockMvc slices; one @SpringBootTest and one @DataMongoTest exist. No live test uses an embedded broker, embedded MongoDB, Testcontainers or WireMock; TestKafkaConfig and TestMongoConfig have no tests. The single MockWebServer enqueues only HTTP 200, and no test raises a timeout or connection failure. KafkaPublishServiceTest has no assertion on the failure path and KafkaPublishService is excluded from coverage. The only health test is a Mockito test of the /health/jdbc controller; nothing exercises actuator probes, readiness transitions or shutdown.

Risk: The behaviors behind F-001, F-005, F-006, F-012 and F-013 (timeouts, readiness on MongoDB loss, drain on termination, publication failure, event identity under replay) and the approved Atlas election and Kafka recovery cases (CFS-A-002, CFS-A-005, CFS-A-010) are unverified, so a change can regress them unnoticed and recovery claims for the active-active target cannot be demonstrated.

```yaml
finding:
  finding_id: F-017
  title: Timeout, health-transition, shutdown, Atlas election and cross-cluster Kafka behavior is untested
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
  - APIM-008
  - BLOB-008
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
  - standard: apim
    standard_id: apim
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-apim.md
  - standard: storage-blob
    standard_id: storage-blob
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-storage-blob.md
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
  - control_id: APIM-008
    standard: apim
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: BLOB-008
    standard: storage-blob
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
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
    confluent-kafka: in_scope (approved_application_architecture_context)
    apim: in_scope (approved_application_architecture_context)
    storage-blob: in_scope (approved_application_architecture_context)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: The 412 test files are Mockito unit tests and MockMvc slices; one @SpringBootTest and one @DataMongoTest exist. No live test uses an embedded broker, embedded MongoDB, Testcontainers or WireMock; TestKafkaConfig and TestMongoConfig have no tests. The single MockWebServer enqueues only HTTP 200, and no test raises a timeout or connection failure. KafkaPublishServiceTest has no assertion on the failure path and KafkaPublishService is excluded from coverage. The only health test is a Mockito test of the /health/jdbc controller; nothing exercises actuator probes, readiness transitions or shutdown.
  risk_statement: The behaviors behind F-001, F-005, F-006, F-012 and F-013 (timeouts, readiness on MongoDB loss, drain on termination, publication failure, event identity under replay) and the approved Atlas election and Kafka recovery cases (CFS-A-002, CFS-A-005, CFS-A-010) are unverified, so a change can regress them unnoticed and recovery claims for the active-active target cannot be demonstrated.
  implementation_boundary: Repository-owned tests. Step 2 does not choose a test framework; a single-node MongoDB or one embedded broker does not prove Global Cluster or cross-cluster recovery, so those cases need the approved test strategy.
  evidence_boundary: Deployed fault-injection and DR test evidence, if any, is external.
  related_step1_items:
  - UNC-E-004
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
    processing_model: stateless_producer
    regional_processing_model: multi_active
    external_side_effects: unknown
    kafka_backed_state: none
    conditional_assumptions: []
    related_state_dependencies:
    - mongodb (MDB-INT-001, MDB-INT-002, MDB-INT-003; Atlas Global Cluster target; atlas_kafka_scenario consistent)
    - ibm-db2 (written by production code; role unresolved under ARCH-CONFLICT-001; no Kafka scenario effect)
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
    failure_scenario: Zone elections, regional Kafka recovery, pod termination and dependency timeouts (CFS-A-002, CFS-A-005, CFS-A-010, CFS-A-011).
    target_architecture_element: TAE-A-003 MongoDB Atlas Global Cluster; TAE-A-005 independent regional Kafka clusters; TAE-A-002 JVM runtime on AKS
    causal_mechanism: Failure-path behavior has no executable verification.
    material_impact: Recovery and failover behavior of the target cannot be verified and can regress silently.
    non_resiliency_category: not_applicable
    classification_rationale: Missing tests inherit the classification of the resiliency behaviors they leave unverified (testing_controls rule).
    credible_failure_scenario_refs:
    - CFS-A-002
    - CFS-A-005
    - CFS-A-010
    - CFS-A-011
  repository_evidence:
  - evidence_id: EV-F-017-01
    inventory_evidence_ref: EV-D-078
    repository_path: source/src/test/java/com/albertsons/meitem/service/kafka/KafkaPublishServiceTest.java
    symbol: testSendMessage_KafkaTemplateReturnsFailure
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 4c0bf3bd74afd0c72cebbeb0356bc9cfc6a680d3bca31cac7b3aca3bd72600a6
    original_line_range:
      start_line: 53
      end_line: 61
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    void testSendMessage_KafkaTemplateReturnsFailure() {\r\n        // Setup\r\n        // Configure KafkaTemplate.send(...).\r\n        final CompletableFuture<SendResult<String, String>> sendResultCompletableFuture = CompletableFuture.failedFuture(\r\n            new Exception(\"message\"));\r\n        when(mockKafkaTemplate.send(\"topic\", \"message\")).thenReturn(sendResultCompletableFuture);\r\n\r\n        // Run the test\r\n        kafkaPublishServiceUnderTest.sendMessage(\"message\");"
  - evidence_id: EV-F-017-02
    inventory_evidence_ref: EV-E-103
    repository_path: source/src/test/java/com/albertsons/meitem/service/ItemEventServiceImplTest.java
    symbol: setResponseCode
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 1203dbf3de306a43ccecdeebdf6a9133b15ee144a13118f7d5258b5405835d5d
    original_line_range:
      start_line: 715
      end_line: 716
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        MockResponse mockedResponse = new MockResponse().setResponseCode(HttpStatus.OK.value());\r\n        mockServer.enqueue(mockedResponse);"
  - evidence_id: EV-F-017-03
    inventory_evidence_ref: EV-G-036
    repository_path: source/src/test/java/com/albertsons/meitem/controller/item/HealthCheckControllerTest.java
    symbol: HealthCheckControllerTest
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 8765db331fd505bf29bf1a9c5f4802163deb67a5739ecea2ba964bc6d7eff318
    original_line_range:
      start_line: 32
      end_line: 39
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@ExtendWith(MockitoExtension.class)\r\nclass HealthCheckControllerTest {\r\n\r\n    @InjectMocks\r\n    private HealthCheckController healthCheckController;\r\n\r\n    @Mock\r\n    private DataSource dataSource;"
  - evidence_id: EV-F-017-04
    inventory_evidence_ref: EV-E-108
    repository_path: source/src/test/java/com/albertsons/meitem/service/ItemSpotlightDashboardServiceImplTest.java
    symbol: SpringBootTest
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 49e6471fe4ac36c857caa7d5e9e0a9e0e5321da735de7ed059818b470184e454
    original_line_range:
      start_line: 49
      end_line: 49
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@SpringBootTest"
  - evidence_id: EV-F-017-05
    inventory_evidence_ref: EV-D-077
    repository_path: source/src/test/java/com/albertsons/meitem/configuration/TestKafkaConfig.java
    symbol: TestKafkaConfig
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 79fc3be1d63c5db28ce3ef7acd218914cc6806ca788c786fe2ae1d6cbab04ee2
    original_line_range:
      start_line: 12
      end_line: 27
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@TestConfiguration\r\npublic class TestKafkaConfig {\r\n\r\n    @Autowired\r\n    private EmbeddedKafkaBroker embeddedKafkaBroker;\r\n\r\n    @Bean\r\n    public ProducerFactory<String, String> producerFactory() {\r\n        return new DefaultKafkaProducerFactory<>(KafkaTestUtils.producerProps(embeddedKafkaBroker));\r\n    }\r\n\r\n    @Bean\r\n    public KafkaTemplate<String, String> kafkaTemplate() {\r\n        KafkaTemplate<String, String> kafkaTemplate = new KafkaTemplate<>(producerFactory());\r\n        kafkaTemplate.setDefaultTopic(\"test-topic\");\r\n        return kafkaTemplate;"
  - evidence_id: EV-F-017-06
    inventory_evidence_ref: EV-D-080
    repository_path: source/build.gradle
    symbol: KafkaPublishService.class
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 48ee233cf20d0cc4207966bcef1e6ca581affff6a6789486af8dd30d4191c04b
    original_line_range:
      start_line: 140
      end_line: 140
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "                              'com/albertsons/meitem/service/kafka/KafkaPublishService.class',"
  - evidence_id: EV-F-017-07
    inventory_evidence_ref: EV-E-106
    repository_path: source/src/test/java/com/albertsons/meitem/configuration/TestMongoConfig.java
    symbol: MongodStarter
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: be43fa99f45979d203b957f74987b90eca500a092435ff2c6111aed52f7d1c94
    original_line_range:
      start_line: 4
      end_line: 9
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "import de.flapdoodle.embed.mongo.MongodExecutable;\r\nimport de.flapdoodle.embed.mongo.MongodStarter;\r\nimport de.flapdoodle.embed.mongo.config.ImmutableMongodConfig;\r\nimport de.flapdoodle.embed.mongo.config.MongodConfig;\r\nimport de.flapdoodle.embed.mongo.config.Net;\r\nimport de.flapdoodle.embed.mongo.distribution.Version;"
```

### F-018: Large uploads and downloads are materialized in memory as byte arrays, in-memory workbooks and buffered request bodies

Digital-asset reads copy the whole blob into a byte array and Base64 string. Invalid-GTIN downloads buffer the whole blob into a ByteArrayOutputStream. Uploaded spreadsheets are opened with in-memory HSSFWorkbook or XSSFWorkbook. MaliciousContentFilter reads every non-multipart POST and PUT body into a String. ItemController reads whole report streams with readAllBytes. Multipart limits default to 100MB per file and 5000MB per request.

Risk: Concurrent large uploads or downloads during a burst, for example traffic shifted from a failed region (CFS-A-001), hold several copies of each payload in heap; with the 5000MB request default this can exhaust heap and kill the pod, removing capacity exactly when the surviving region must absorb load.

```yaml
finding:
  finding_id: F-018
  title: Large uploads and downloads are materialized in memory as byte arrays, in-memory workbooks and buffered request bodies
  finding_status: verified
  severity: high
  severity_basis: primary control BLOB-006 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: BLOB-006
  related_control_ids: []
  standards:
  - standard: storage-blob
    standard_id: storage-blob
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-storage-blob.md
  control_activation:
  - control_id: BLOB-006
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    storage-blob: in_scope (approved_application_architecture_context)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: Digital-asset reads copy the whole blob into a byte array and Base64 string. Invalid-GTIN downloads buffer the whole blob into a ByteArrayOutputStream. Uploaded spreadsheets are opened with in-memory HSSFWorkbook or XSSFWorkbook. MaliciousContentFilter reads every non-multipart POST and PUT body into a String. ItemController reads whole report streams with readAllBytes. Multipart limits default to 100MB per file and 5000MB per request.
  risk_statement: Concurrent large uploads or downloads during a burst, for example traffic shifted from a failed region (CFS-A-001), hold several copies of each payload in heap; with the 5000MB request default this can exhaust heap and kill the pod, removing capacity exactly when the surviving region must absorb load.
  implementation_boundary: 'Repository-owned transfer handling: streaming reads and writes and request size limits. Step 2 does not choose limits; they depend on product file-size requirements.'
  evidence_boundary: Heap size and container memory limits are external or in the disabled container build (JVM-003, not_assessed); GLOBAL_MAX_FILE_SIZE overrides are external (EG-B-001).
  related_step1_items:
  - EG-B-001
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - overload_protection
    - availability
    failure_scenario: A burst of concurrent large transfers, including load shifted from a failed region (CFS-A-001).
    target_architecture_element: TAE-A-008 Azure Blob Storage dependency; TAE-A-002 JVM runtime with bounded heap strategy
    causal_mechanism: Full in-memory materialization of large payloads with very high default request limits.
    material_impact: Heap exhaustion and pod loss under load.
    non_resiliency_category: not_applicable
    classification_rationale: Repository evidence shows in-memory materialization on approved dependency paths; regional load shift is an approved scenario; pod loss is a direct availability impact.
    credible_failure_scenario_refs:
    - CFS-A-001
  repository_evidence:
  - evidence_id: EV-F-018-01
    inventory_evidence_ref: EV-F-009
    repository_path: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
    symbol: copyToByteArray
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: fabfd087df2c347deace364ae36678043dc01b7dec77d007a9f5f0db90462f61
    original_line_range:
      start_line: 78
      end_line: 85
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    public ResponseEntity<Object> getDigitalAsset(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest) {\r\n        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);\r\n        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);\r\n        boolean blobExistsCheck = blobClient.exists();\r\n        if (ObjectUtils.isNotEmpty(blobClient) && blobExistsCheck) {\r\n            try (InputStream inputStream = blobClient.openInputStream()) {\r\n                byte[] imageBytes = StreamUtils.copyToByteArray(inputStream);\r\n                String base64Image = Base64.getEncoder().encodeToString(imageBytes);"
  - evidence_id: EV-F-018-02
    inventory_evidence_ref: EV-F-029
    repository_path: source/src/main/java/com/albertsons/meitem/service/file/v3Upload/impl/FileServiceImplV3.java
    symbol: download
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 88d4a70576bc48338fe32b4406028ab5a7b323282d9b56aba3c7935db1b6df23
    original_line_range:
      start_line: 93
      end_line: 97
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private byte[] downloadFileFromBlob(String fileName) {\r\n        BlobClient blob = blobUtil.getBlobContainerClient().getBlobClient(fileName);\r\n        ByteArrayOutputStream outputStream = new ByteArrayOutputStream();\r\n        blob.download(outputStream);\r\n        return outputStream.toByteArray();"
  - evidence_id: EV-F-018-03
    inventory_evidence_ref: EV-B-120
    repository_path: source/src/main/java/com/albertsons/meitem/validation/FileValidation.java
    symbol: XSSFWorkbook
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 50e448103961e339bfcaed9772421ea92f64d056e90d8210ccb22305610c9394
    original_line_range:
      start_line: 336
      end_line: 337
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "            case \"xls\" -> new HSSFWorkbook(multipartFile.getInputStream());\r\n            case \"xlsx\" -> new XSSFWorkbook(multipartFile.getInputStream());"
  - evidence_id: EV-F-018-04
    inventory_evidence_ref: EV-E-011
    repository_path: source/src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java
    symbol: MaliciousContentFilter
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f3080e66e9f67d74732afe41285486c0d2fada45df42426ad8163463f4dd21d8
    original_line_range:
      start_line: 29
      end_line: 79
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Component\r\n@Order(Ordered.HIGHEST_PRECEDENCE)\r\n@Slf4j\r\npublic class MaliciousContentFilter implements Filter {\r\n\r\n    // Define patterns for identifying malicious content\r\n    private static final Pattern SQL_INJECTION_PATTERN = Pattern.compile(\"(?i)(\\\\.([';]+|--|\\\\bOR\\\\b|\\\\bAND\\\\b)|=\\\\s*['\\\"].*['\\\"])\");\r\n    private static final Pattern XSS_PATTERN = Pattern.compile(\r\n            \"(?i)<script[^>]*>|</script>|\\\\b(?:on\\\\w+|src|href|style)=['\\\"][^'\\\"]*['\\\"]\",\r\n            Pattern.CASE_INSENSITIVE\r\n    );\r\n    @Override\r\n    public void init(FilterConfig filterConfig) throws ServletException {\r\n    }\r\n    private final Logger logger = ESAPI.getLogger(MaliciousContentFilter.class);\r\n    @Override\r\n    public void doFilter(ServletRequest request, ServletResponse response,\r\n                         FilterChain chain)\r\n            throws IOException, ServletException {\r\n\r\n        HttpServletRequest httpServletRequest = (HttpServletRequest) request;\r\n        HttpServletResponse httpServletResponse = (HttpServletResponse) response;\r\n\r\n        CacheableStreamHttpServletRequest wrappedRequest = new CacheableStreamHttpServletRequest(httpServletRequest);\r\n        ContentCachingResponseWrapper responseWrapper = new ContentCachingResponseWrapper(httpServletResponse);\r\n        String contentType = StringUtils.isNotEmpty(httpServletRequest.getContentType()) ? httpServletRequest.getContentType() : \"\";\r\n        if (HttpMethod.GET.name().equalsIgnoreCase(httpServletRequest.getMethod()) ) {\r\n            chain.doFilter(new RequestWrapper(httpServletRequest), response);\r\n            return;\r\n        }\r\n        // Check if the request is for the Togglz console\r\n        else if(httpServletRequest.getRequestURI().contains(GlobalConstants.TOGGLZ_EDIT_URL_PATTERN)){\r\n            chain.doFilter(request, response);\r\n            log.info(\"Inside of  {}\" , GlobalConstants.TOGGLZ_EDIT_URL_PATTERN);\r\n            return;\r\n        }\r\n        // Check if the request method is POST or PUT (or any method where a request body is expected)\r\n        else if (HttpMethod.POST.name().equalsIgnoreCase(httpServletRequest.getMethod()) || \"PUT\".equalsIgnoreCase(\r\n                httpServletRequest.getMethod())) {\r\n            if (!contentType.contains(MediaType.MULTIPART_FORM_DATA_VALUE)) {\r\n                String requestBody = IOUtils.toString(wrappedRequest.getInputStream(), wrappedRequest.getCharacterEncoding());\r\n                logger.info(Logger.EVENT_SUCCESS, String.format(\"Request Body: %s\", requestBody));\r\n                if (containsXSS1(requestBody)) {\r\n                    log.info(\"Malicious content detected: Cross-Site Scripting (XSS)\");\r\n                    // Reject the request with a 400 Bad Request response\r\n                    ((HttpServletResponse) response).sendError(HttpServletResponse.SC_BAD_REQUEST,\r\n                            \"Malicious content detected: Cross-Site Scripting (XSS)\");\r\n                    return;\r\n                }\r\n                // Check for SQL injection\r\n                if (containsSQLInjection(requestBody)) {"
  - evidence_id: EV-F-018-05
    inventory_evidence_ref: EV-E-002
    repository_path: source/src/main/resources/application.yml
    symbol: max-request-size
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a73cfd6f3e5ed3a02e8f0f1930849a8d17e14f10b2c6dfa1b7ad79a1febdbde9
    original_line_range:
      start_line: 103
      end_line: 105
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    multipart:\r\n      max-file-size: ${GLOBAL_MAX_FILE_SIZE:100MB}\r\n      max-request-size: ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB}"
  - evidence_id: EV-F-018-06
    inventory_evidence_ref: EV-B-124
    repository_path: source/src/main/java/com/albertsons/meitem/controller/item/ItemController.java
    symbol: readAllBytes
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: d0ad0930065e7a6c9301e5c47742dea2ccf91fd2a94d8affad91696be3f6a439
    original_line_range:
      start_line: 356
      end_line: 356
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "            byte[] data = reportStream.readAllBytes();"
```

### F-019: Concurrent updates have no optimistic concurrency: item lock acquisition, whole-document replaces and read-modify-write counters

ItemLockServiceImpl.insertLockDetails loads the transient item or item overview, checks getLock() in memory and saves the whole document. Attribute updates and brand updates load, modify and findAndReplace the document by _id. BulkUploadCountServiceImpl computes the error count from a findOne and writes it back with updateFirst $set. Repository models have no version field and no conditional predicate is used.

Risk: Two editors who request the lock at the same time can both succeed, and the later save erases the lock and changes of the other editor; concurrent attribute or brand edits silently lose one update; concurrent count updates lose increments.

```yaml
finding:
  finding_id: F-019
  title: 'Concurrent updates have no optimistic concurrency: item lock acquisition, whole-document replaces and read-modify-write counters'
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
    mongodb: in_scope (approved_application_architecture_context; MDB-INT-001, MDB-INT-002, MDB-INT-003)
    application: master standard (application scope)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: ItemLockServiceImpl.insertLockDetails loads the transient item or item overview, checks getLock() in memory and saves the whole document. Attribute updates and brand updates load, modify and findAndReplace the document by _id. BulkUploadCountServiceImpl computes the error count from a findOne and writes it back with updateFirst $set. Repository models have no version field and no conditional predicate is used.
  risk_statement: Two editors who request the lock at the same time can both succeed, and the later save erases the lock and changes of the other editor; concurrent attribute or brand edits silently lose one update; concurrent count updates lose increments.
  implementation_boundary: Repository-owned conditional updates or version checks for these documents. Step 2 does not define merge or conflict behavior, which is a product decision.
  evidence_boundary: Whether the external meitem-core lock models carry @Version is unknown (EG-C-001, UNC-F-004).
  related_step1_items:
  - EG-C-001
  - UNC-F-004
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
    classification_rationale: The defect is a lost-update race that exists in any multi-threaded deployment; no approved failure scenario is required to trigger it, so the resiliency gate is not met.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-019-01
    inventory_evidence_ref: EV-C-056
    repository_path: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
    symbol: insertLockDetails
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 8eef81b2e4e625a8ad8f5e4f7220fa7b432fe53ba554ad5cf99930755622ddd6
    original_line_range:
      start_line: 37
      end_line: 68
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    public ItemLockModel insertLockDetails(String itemId, String user, String authRole, Boolean isCicCreated) throws ItemLockException {\r\n\r\n        if(!isCicCreated) {\r\n            var itemTransientModel = getItemTransientModel(itemId);\r\n\r\n            if (Objects.nonNull(itemTransientModel.getLock())) {\r\n                throw new ItemLockException(\"Lock already created, so can't be created again\");\r\n            }\r\n            return saveLock(user, itemTransientModel, authRole);\r\n        }\r\n        else {\r\n            var itemOverviewModel = getItemOverviewModel(itemId);\r\n\r\n            if (Objects.nonNull(itemOverviewModel.getLock())) {\r\n                throw new ItemLockException(\"Lock already created, so can't be created again\");\r\n            }\r\n            return saveLockForCicCreated(user, itemOverviewModel, authRole);\r\n        }\r\n    }\r\n\r\n\r\n    private com.albertsons.meitem.core.model.mongo.ItemLockModel saveLock(String user, ItemTransientModel itemTransientModel, String authRole) {\r\n        itemTransientModel.setLock(com.albertsons.meitem.core.model.mongo.ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of(\"UTC\"))).lockedBy(user).authRole(authRole).build());\r\n        ItemTransientModel updatedItemTransientModel = itemTransientRepository.save(itemTransientModel);\r\n        if(updatedItemTransientModel!=null){\r\n            return updatedItemTransientModel.getLock();\r\n        }\r\n        return null;\r\n    }\r\n    private com.albertsons.meitem.core.model.mongo.ItemLockModel saveLockForCicCreated(String user, ItemOverviewModel itemOverviewModel, String authRole) {\r\n        itemOverviewModel.setLock(com.albertsons.meitem.core.model.mongo.ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of(\"UTC\"))).lockedBy(user).authRole(authRole).build());\r\n        ItemOverviewModel updateItemTransientModel = createItemOverviewRepository.save(itemOverviewModel);"
  - evidence_id: EV-F-019-02
    inventory_evidence_ref: EV-C-063
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java
    symbol: findAndReplace
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: c7044cdd369ef2b7ea605404d3646bae261987acc91947ab2da612dece7bdd2a
    original_line_range:
      start_line: 207
      end_line: 214
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "                FindAndReplaceOptions findAndReplaceOptions = new FindAndReplaceOptions().returnNew();\r\n\r\n                if(attributeData.getAttribute().getEffectiveDate()==null && attributeData.getStatus().equals(ACTVSTR)){\r\n                    attributeData.getAttribute().setEffectiveDate(Date.from(Instant.now()));\r\n\r\n                }\r\n\r\n                AttributeModel attributeModelResult = mongoTemplate.findAndReplace(query, attributeModel, findAndReplaceOptions);"
  - evidence_id: EV-F-019-03
    inventory_evidence_ref: EV-C-067
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/orgmas/impl/BrandMasterDataServiceImpl.java
    symbol: findAndReplace
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6325d6af8d3241659ec3a69230b85d84fd248aa1cef8a149f8f561f9810dae2e
    original_line_range:
      start_line: 317
      end_line: 321
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "                    Query query = new Query().addCriteria(Criteria.where(\"_id\").is(new ObjectId(bld.getId())));;\r\n                    //BrandDataModel bdm = BrandMapper.INSTANCE.brandListEntity(brandDataResult);\r\n                    FindAndReplaceOptions findAndReplaceOptions = new FindAndReplaceOptions().returnNew();\r\n                    //mongoTemplate.findAndReplace(query, bdm, findAndReplaceOptions);\r\n                    mongoTemplate.findAndReplace(query, brandDataResult, findAndReplaceOptions);"
  - evidence_id: EV-F-019-04
    inventory_evidence_ref: EV-C-066
    repository_path: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkUploadCountServiceImpl.java
    symbol: updateFirst
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: bad39510aea88e1bcdfdbb53cab5b82b3c3d0af025b6525339d8c6ee154850b0
    original_line_range:
      start_line: 51
      end_line: 77
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void updateErrorItemCount(String bulkUploadId) {\r\n        try {\r\n            log.info(\"Updating totalErrorItemCount for bulkUploadId: {}\", bulkUploadId);\r\n\r\n            Query query = buildQuery(bulkUploadId);\r\n            Document doc = mongoTemplate.findOne(query, Document.class, GlobalConstants.BULK_UPLOAD_PROCESS_COLLECTION);\r\n\r\n            if (doc == null) {\r\n                log.warn(\"BulkUploadProcess document not found for bulkUploadId: {}\", bulkUploadId);\r\n                return;\r\n            }\r\n\r\n            Object totalItemCountObj = doc.get(GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_ITEM_COUNT);\r\n            Object totalCICCreatedObj = doc.get(GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_CIC_CREATED_ITEM_COUNT);\r\n\r\n            if (totalItemCountObj == null || totalCICCreatedObj == null) {\r\n                log.warn(\"Cannot calculate totalErrorItemCount — totalItemCount={}, totalCICCreatedItemCount={} for bulkUploadId: {}\",\r\n                        totalItemCountObj, totalCICCreatedObj, bulkUploadId);\r\n                return;\r\n            }\r\n\r\n            int totalItemCount = ((Number) totalItemCountObj).intValue();\r\n            int totalCICCreated = ((Number) totalCICCreatedObj).intValue();\r\n            int totalErrorCount = totalItemCount - totalCICCreated;\r\n\r\n            Update update = new Update().set(GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_ERROR_ITEM_COUNT, totalErrorCount);\r\n            mongoTemplate.updateFirst(query, update, GlobalConstants.BULK_UPLOAD_PROCESS_COLLECTION);"
```

### F-020: Request context and per-request data leak across requests through a ThreadLocal that is not cleared on errors and through singleton fields

LoggingInterceptor keeps traceId, authRole, vendor numbers, itemId and userName in a ThreadLocal and removes it only in postHandle, which Spring MVC skips when the handler throws; afterCompletion does not clear it, and RequestContextManager exposes the values to any code on the thread. NotifyItemActionsServiceImpl stores email, cic, item name, user name and vendor name in singleton fields per request; AuthRoleHeaderValidationAspect stores the current authRole in a singleton field; DistributionSpreadsheetService shares one result list across concurrent uploads; a parallel stream writes into a non-thread-safe HashMap.

Risk: After any failed request, the next request served by the same Tomcat thread can read the previous caller identity, vendor and item context. Concurrent requests can send an email with another request item or user details, validate the wrong auth role, or return another upload result list.

```yaml
finding:
  finding_id: F-020
  title: Request context and per-request data leak across requests through a ThreadLocal that is not cleared on errors and through singleton fields
  finding_status: verified
  severity: high
  severity_basis: primary control JVM-004 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: JVM-004
  related_control_ids: []
  standards:
  - standard: jvm-runtime
    standard_id: JVM-RUNTIME-RESILIENCY
    version: 1.1.0
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  control_activation:
  - control_id: JVM-004
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    jvm-runtime: runtime standard (no shared-service scope block)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: LoggingInterceptor keeps traceId, authRole, vendor numbers, itemId and userName in a ThreadLocal and removes it only in postHandle, which Spring MVC skips when the handler throws; afterCompletion does not clear it, and RequestContextManager exposes the values to any code on the thread. NotifyItemActionsServiceImpl stores email, cic, item name, user name and vendor name in singleton fields per request; AuthRoleHeaderValidationAspect stores the current authRole in a singleton field; DistributionSpreadsheetService shares one result list across concurrent uploads; a parallel stream writes into a non-thread-safe HashMap.
  risk_statement: After any failed request, the next request served by the same Tomcat thread can read the previous caller identity, vendor and item context. Concurrent requests can send an email with another request item or user details, validate the wrong auth role, or return another upload result list.
  implementation_boundary: Repository-owned request-scoped state handling in the interceptor, services and aspect. Step 2 does not redesign the request context mechanism.
  evidence_boundary: Runtime frequency of the races depends on concurrency and is not measured.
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
    non_resiliency_category: correctness
    classification_rationale: Cross-request state leakage is a concurrency and data-isolation defect without an approved resiliency failure scenario.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-020-01
    inventory_evidence_ref: EV-B-099
    repository_path: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java
    symbol: requestContextThreadLocal.remove
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f2a51e22137ff65bfde59cddf7fdadae9edce3c5b9be5fd07b1fdd3d04aad34a
    original_line_range:
      start_line: 70
      end_line: 75
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    public void postHandle(\r\n        HttpServletRequest request, HttpServletResponse response, Object handler,\r\n        ModelAndView modelAndView) {\r\n        // Clear thread local\r\n        requestContextThreadLocal.remove();\r\n    }"
  - evidence_id: EV-F-020-02
    inventory_evidence_ref: EV-F-110
    repository_path: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java
    symbol: requestContextThreadLocal
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 77d52517095a75dd1011714a1f2080dc515691862afd1696aad45401d61e7f6d
    original_line_range:
      start_line: 43
      end_line: 74
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private final ThreadLocal<Map<String, Object>> requestContextThreadLocal = ThreadLocal.withInitial(HashMap::new);\r\n\r\n    @Autowired\r\n    FeatureManager featureManager;\r\n\r\n    @Autowired\r\n    ESAPILoggerUtil esapiLoggerUtil;\r\n\r\n    @Override\r\n    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) throws Exception {\r\n        // Capture start time of API call\r\n        request.setAttribute(\"startTime\", System.currentTimeMillis());\r\n\r\n        // Set traceId\r\n            Optional.ofNullable(Span.current().getSpanContext().getTraceId()).ifPresent(traceId -> {\r\n                synchronized (requestContextThreadLocal) {\r\n                    Map<String, Object> requestContextMap = requestContextThreadLocal.get();\r\n                    requestContextMap.put(\"traceId\", traceId);\r\n\r\n                    log.info(\"traceId:{}\", traceId);\r\n                }\r\n            });\r\n        extractAndStoreAuthRoleAndVendorNumber(request);\r\n        return true;\r\n    }\r\n\r\n    @Override\r\n    public void postHandle(\r\n        HttpServletRequest request, HttpServletResponse response, Object handler,\r\n        ModelAndView modelAndView) {\r\n        // Clear thread local\r\n        requestContextThreadLocal.remove();"
  - evidence_id: EV-F-020-03
    inventory_evidence_ref: EV-F-111
    repository_path: source/src/main/java/com/albertsons/meitem/utils/RequestContextManager.java
    symbol: loggingInterceptor
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 1b0366b6abd86d35a41e7767ef9ca7a54e2576232ca09e010a1fa1223ec8651b
    original_line_range:
      start_line: 7
      end_line: 16
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Component\r\npublic class RequestContextManager {\r\n\r\n    public static LoggingInterceptor loggingInterceptor;\r\n\r\n    public RequestContextManager(LoggingInterceptor loggingInterceptor) {\r\n        this.loggingInterceptor = loggingInterceptor;\r\n    }\r\n    public static Object getValue(String key) {\r\n        return loggingInterceptor.getValueFromContext(key);"
  - evidence_id: EV-F-020-04
    inventory_evidence_ref: EV-F-112
    repository_path: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
    symbol: cic
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a265433ac11709d288b1833ee8e46b0574dfd09e2323589bdeda63d5d9bf2789
    original_line_range:
      start_line: 71
      end_line: 79
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private Smic smic;\r\n    private Email email;\r\n    private String cic;\r\n    private String groupDescription;\r\n    private String categoryDescription;\r\n    private String itemName;\r\n    private String userName;\r\n    private String vendorName;\r\n    private String gtin;"
  - evidence_id: EV-F-020-05
    inventory_evidence_ref: EV-F-113
    repository_path: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
    symbol: gtin
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 246af9fb826a8713b82acc2071f4c874b658b345ffc8e1443692de9eb7417a76
    original_line_range:
      start_line: 96
      end_line: 97
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "                gtin = sendEmailForItemActionsRequest.getGtin();\r\n                email = new Email();"
  - evidence_id: EV-F-020-06
    inventory_evidence_ref: EV-F-116
    repository_path: source/src/main/java/com/albertsons/meitem/aspect/AuthRoleHeaderValidationAspect.java
    symbol: authRole
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: be5ddfe554df0a220fe287edb3490de31733bf932175a54ca4547c93c3575cc1
    original_line_range:
      start_line: 22
      end_line: 29
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private String authRole;\r\n\r\n    @Autowired\r\n    private FeatureManager featureManager;\r\n\r\n    @Before(\"within(@org.springframework.web.bind.annotation.RestController *)\")\r\n    public void validateAuthRoleHeader(){\r\n        authRole = String.valueOf(RequestContextManager.getValue(GlobalConstants.AUTHROLE));"
  - evidence_id: EV-F-020-07
    inventory_evidence_ref: EV-F-011
    repository_path: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
    symbol: listFilesResponse
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 2905c733a8b78407039707681585bf1388267f0456cce03afd42acd30012969d
    original_line_range:
      start_line: 71
      end_line: 88
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private final List<DistributionSpreadsheetFileUploadResponse> listFilesResponse = new ArrayList<>();\r\n\r\n    private final DistributionSpreadsheetFilesMetadataRepository metadataRepository;\r\n\r\n    public DistributionSpreadsheetService(DistributionSpreadsheetFilesMetadataRepository metadataRepository) {\r\n        this.metadataRepository = metadataRepository;\r\n    }\r\n\r\n    @PostConstruct\r\n    private void init() {\r\n        ALLOWED_SECTIONS = Set.of(allowedSectionsConfig.split(\",\"));\r\n        ALLOWED_FILE_EXTENSIONS_ADDITIONAL_DOCUMENTS = Set.of(allowedFileExtensionsAdditionalDocumentsConfig.split(\",\"));\r\n        ALLOWED_FILE_EXTENSIONS = Set.of(allowedFileExtensionsConfig.split(\",\"));\r\n    }\r\n\r\n    public List<DistributionSpreadsheetFileUploadResponse> uploadDistributionSpreadsheetFiles(List<MultipartFile> files, String itemId, String upc, String section) throws IOException, ParseException {\r\n        log.info(\"Uploading distribution spreadsheet files for itemId: {}, upc: {}, section: {}\", itemId, upc, section);\r\n        listFilesResponse.clear();"
  - evidence_id: EV-F-020-08
    inventory_evidence_ref: EV-F-060
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java
    symbol: parallelStream
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 8858d796db3eb59727b035d415448f260c6b4f40997bbd0e638d41d648d8eda0
    original_line_range:
      start_line: 262
      end_line: 266
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "        HashMap<String,List<String>> catGroupRespMap=new HashMap<>();\r\n\r\n        List<ListGroupCategories> groupDetailsResponse = new ArrayList<>();\r\n        if(attributeModel.isPresent() &&  !ObjectUtils.isEmpty(attributeModel)) {\r\n            attributeModel.get().getGroupCategories().parallelStream().forEach(obj -> catGroupRespMap.put(obj.getGroupCode(), obj.getCategoryCodes().stream().filter(ob -> !ob.equals(\"\")).collect(Collectors.toList())));"
```

### F-021: Logs and diagnostic responses expose request headers, request bodies, method arguments, secret-bearing configuration objects and exception detail

LoggingInterceptor.afterCompletion logs one line per request that includes every request header name and value, including Authorization. MaliciousContentFilter logs the full body of every non-multipart POST and PUT. ItemAuditLogControllerAspect collects request headers and logs full stack traces. LatencyPerformanceMonitor logs method arguments and return values at DEBUG, and DEBUG is enabled for the aspect package, org.springframework.web and MongoTemplate. KafkaPublishService logs every Optiva message. APIMConfig is a Lombok @Data class whose maps hold the APIM client secret and subscription key. The unauthenticated /item/health/jdbc endpoint returns the SQLException message in its 500 body.

Risk: Bearer tokens and any gateway-forwarded keys in request headers, request payloads and internal data reach log storage, where anyone with log access can reuse tokens; a toString of APIMConfig would print secrets; database error detail is disclosed to any caller of /item/health/jdbc.

```yaml
finding:
  finding_id: F-021
  title: Logs and diagnostic responses expose request headers, request bodies, method arguments, secret-bearing configuration objects and exception detail
  finding_status: verified
  severity: critical
  severity_basis: primary control APP-LOG-001 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: APP-LOG-001
  related_control_ids:
  - APP-LOG-002
  - APP-ACT-003
  - APIM-017
  - JVM-020
  standards:
  - standard: master
    standard_id: SPRINGBOOT-AKS-ACTIVE-ACTIVE-MASTER
    version: 4.0.0
    grounding_file: grounding/master/springboot-aks-active-active-master.md
  - standard: apim
    standard_id: apim
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-apim.md
  - standard: jvm-runtime
    standard_id: JVM-RUNTIME-RESILIENCY
    version: 1.1.0
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  control_activation:
  - control_id: APP-LOG-001
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-LOG-002
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APP-ACT-003
    standard: master
    activation_route: baseline_master
    activation_signal: not_applicable
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: APIM-017
    standard: apim
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: JVM-020
    standard: jvm-runtime
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  shared_service_scope:
    application: master standard (application scope)
    apim: in_scope (approved_application_architecture_context)
    jvm-runtime: runtime standard (no shared-service scope block)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: LoggingInterceptor.afterCompletion logs one line per request that includes every request header name and value, including Authorization. MaliciousContentFilter logs the full body of every non-multipart POST and PUT. ItemAuditLogControllerAspect collects request headers and logs full stack traces. LatencyPerformanceMonitor logs method arguments and return values at DEBUG, and DEBUG is enabled for the aspect package, org.springframework.web and MongoTemplate. KafkaPublishService logs every Optiva message. APIMConfig is a Lombok @Data class whose maps hold the APIM client secret and subscription key. The unauthenticated /item/health/jdbc endpoint returns the SQLException message in its 500 body.
  risk_statement: Bearer tokens and any gateway-forwarded keys in request headers, request payloads and internal data reach log storage, where anyone with log access can reuse tokens; a toString of APIMConfig would print secrets; database error detail is disclosed to any caller of /item/health/jdbc.
  implementation_boundary: Repository-owned logging content, log levels, toString exclusions and error bodies. Step 2 does not set a log retention or masking product.
  evidence_boundary: Log destinations, retention and access control are external.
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
    classification_rationale: Credential and data exposure through logs and responses is a security defect; it does not affect availability or recovery in an approved failure scenario.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-021-01
    inventory_evidence_ref: EV-B-101
    repository_path: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java
    symbol: getHeaderKeyValuePairs
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 1bff714a69dd130d9d21f05a3075e85307224c4fab82f953429ef8f090efdef5
    original_line_range:
      start_line: 206
      end_line: 220
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    private String getHeaderKeyValuePairs(HttpServletRequest request) {\r\n        Enumeration<String> headerNames = request.getHeaderNames();\r\n        StringBuilder headerKeyValuePairs = new StringBuilder();\r\n\r\n        while (headerNames.hasMoreElements()) {\r\n            String headerName = headerNames.nextElement();\r\n            String headerValue = request.getHeader(headerName);\r\n            headerKeyValuePairs.append(headerName).append(\":\").append(headerValue);\r\n\r\n            if (headerNames.hasMoreElements()) {\r\n                headerKeyValuePairs.append(\", \");\r\n            }\r\n        }\r\n\r\n        return headerKeyValuePairs.toString();"
  - evidence_id: EV-F-021-02
    inventory_evidence_ref: EV-B-100
    repository_path: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java
    symbol: getHeaderKeyValuePairs
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0d2bd672fe39cefb12b259bf3a3c50bd6a174d6cc97e9da245a8634c04ae3075
    original_line_range:
      start_line: 87
      end_line: 105
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public void afterCompletion(HttpServletRequest request, HttpServletResponse response, Object handler, Exception exception) {\r\n        // Capture end time of API call and calculate response time\r\n        long startTime = (long) request.getAttribute(\"startTime\");\r\n        long endTime = System.currentTimeMillis();\r\n        long timeTaken = Math.abs(endTime - startTime);\r\n        Throwable thrownException=(Exception)request.getAttribute(\"exception\");\r\n        StringBuilder sb = logApiDetails(request, response);\r\n        //sb.append(\", payload=\").append(getPayloadOrQueryString(request));\r\n        sb.append(\", headers=\").append(getHeaderKeyValuePairs(request));\r\n        sb.append(\", requestLatencyMillis=\").append(timeTaken);\r\n        if (exception != null) {\r\n            appendExceptionLog(exception,sb);\r\n            log.error(StringUtils.normalizeSpace(sb.toString()));\r\n        } else if (thrownException != null) {\r\n            appendExceptionLog(thrownException,sb);\r\n            log.error(StringUtils.normalizeSpace(sb.toString()));\r\n\r\n        } else\r\n            log.info(StringUtils.normalizeSpace(sb.toString()));"
  - evidence_id: EV-F-021-03
    inventory_evidence_ref: EV-E-011
    repository_path: source/src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java
    symbol: MaliciousContentFilter
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: f3080e66e9f67d74732afe41285486c0d2fada45df42426ad8163463f4dd21d8
    original_line_range:
      start_line: 29
      end_line: 79
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Component\r\n@Order(Ordered.HIGHEST_PRECEDENCE)\r\n@Slf4j\r\npublic class MaliciousContentFilter implements Filter {\r\n\r\n    // Define patterns for identifying malicious content\r\n    private static final Pattern SQL_INJECTION_PATTERN = Pattern.compile(\"(?i)(\\\\.([';]+|--|\\\\bOR\\\\b|\\\\bAND\\\\b)|=\\\\s*['\\\"].*['\\\"])\");\r\n    private static final Pattern XSS_PATTERN = Pattern.compile(\r\n            \"(?i)<script[^>]*>|</script>|\\\\b(?:on\\\\w+|src|href|style)=['\\\"][^'\\\"]*['\\\"]\",\r\n            Pattern.CASE_INSENSITIVE\r\n    );\r\n    @Override\r\n    public void init(FilterConfig filterConfig) throws ServletException {\r\n    }\r\n    private final Logger logger = ESAPI.getLogger(MaliciousContentFilter.class);\r\n    @Override\r\n    public void doFilter(ServletRequest request, ServletResponse response,\r\n                         FilterChain chain)\r\n            throws IOException, ServletException {\r\n\r\n        HttpServletRequest httpServletRequest = (HttpServletRequest) request;\r\n        HttpServletResponse httpServletResponse = (HttpServletResponse) response;\r\n\r\n        CacheableStreamHttpServletRequest wrappedRequest = new CacheableStreamHttpServletRequest(httpServletRequest);\r\n        ContentCachingResponseWrapper responseWrapper = new ContentCachingResponseWrapper(httpServletResponse);\r\n        String contentType = StringUtils.isNotEmpty(httpServletRequest.getContentType()) ? httpServletRequest.getContentType() : \"\";\r\n        if (HttpMethod.GET.name().equalsIgnoreCase(httpServletRequest.getMethod()) ) {\r\n            chain.doFilter(new RequestWrapper(httpServletRequest), response);\r\n            return;\r\n        }\r\n        // Check if the request is for the Togglz console\r\n        else if(httpServletRequest.getRequestURI().contains(GlobalConstants.TOGGLZ_EDIT_URL_PATTERN)){\r\n            chain.doFilter(request, response);\r\n            log.info(\"Inside of  {}\" , GlobalConstants.TOGGLZ_EDIT_URL_PATTERN);\r\n            return;\r\n        }\r\n        // Check if the request method is POST or PUT (or any method where a request body is expected)\r\n        else if (HttpMethod.POST.name().equalsIgnoreCase(httpServletRequest.getMethod()) || \"PUT\".equalsIgnoreCase(\r\n                httpServletRequest.getMethod())) {\r\n            if (!contentType.contains(MediaType.MULTIPART_FORM_DATA_VALUE)) {\r\n                String requestBody = IOUtils.toString(wrappedRequest.getInputStream(), wrappedRequest.getCharacterEncoding());\r\n                logger.info(Logger.EVENT_SUCCESS, String.format(\"Request Body: %s\", requestBody));\r\n                if (containsXSS1(requestBody)) {\r\n                    log.info(\"Malicious content detected: Cross-Site Scripting (XSS)\");\r\n                    // Reject the request with a 400 Bad Request response\r\n                    ((HttpServletResponse) response).sendError(HttpServletResponse.SC_BAD_REQUEST,\r\n                            \"Malicious content detected: Cross-Site Scripting (XSS)\");\r\n                    return;\r\n                }\r\n                // Check for SQL injection\r\n                if (containsSQLInjection(requestBody)) {"
  - evidence_id: EV-F-021-04
    inventory_evidence_ref: EV-B-103
    repository_path: source/src/main/java/com/albertsons/meitem/aspect/LatencyPerformanceMonitor.java
    symbol: createArgsMessage
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6910c4db3a5b64bc951b562f9406e0e53e79fe3496f10c5312598e15b52f68bd
    original_line_range:
      start_line: 74
      end_line: 97
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    private void logMethodLatency(ProceedingJoinPoint joinPoint, Throwable throwable, long methodLatencyMillis, Object returnVal, String returnValueLabel) {\r\n        if (log.isDebugEnabled()){\r\n            TargetInfo targetInfo = getTargetInfo(joinPoint);\r\n            String returnValStr = null;\r\n            if (returnVal != null) {\r\n                returnValStr = toReturnValStr(returnVal);\r\n            }\r\n\r\n            StringBuilder sb = new StringBuilder().append(\"event_type=latency, targetClass=\")\r\n                    .append(joinPoint.getTarget().getClass().getName()).append(\", targetMethod=\")\r\n                    .append(joinPoint.getSignature().getName()).append(\", methodLatencyMillis=\")\r\n                    .append(methodLatencyMillis);\r\n            if (throwable != null) {\r\n                sb.append(\", exception=\").append(throwable.getClass().getName());\r\n                Throwable rootCause = ExceptionUtils.getRootCause(throwable);\r\n                if (rootCause != null) {\r\n                    sb.append(\", rootCauseException=\").append(rootCause.getClass().getName())\r\n                            .append(\", rootCauseExceptionMsg='\").append(rootCause.getMessage()).append(\"'\");\r\n                }\r\n\r\n            }\r\n            sb.append(createReturnValMsg(returnValStr, returnValueLabel));\r\n            sb.append(createArgsMessage(joinPoint.getArgs()));\r\n            log.debug(sb.toString());"
  - evidence_id: EV-F-021-05
    inventory_evidence_ref: EV-B-081
    repository_path: source/src/main/resources/application.yml
    symbol: trace_id
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6ac05b359d82c696886708d6466e2826e2f4b078b8b4e7f69409a15a8410dd1e
    original_line_range:
      start_line: 282
      end_line: 302
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "logging:\r\n  pattern:\r\n    console: \"{\\\"timestamp\\\":\\\"%d{ISO8601}\\\",\\\"trace_id\\\":\\\"%X{trace_id}\\\",\\\"span_id\\\":\\\"%X{span_id}\\\",\\\"trace_flags\\\":\\\"%X{trace_flags}\\\",\\\"parentspanid\\\":\\\"%X{span_id}\\\",\\\"message\\\":\\\"%m\\\"}%n\"\r\n  level:\r\n    org:\r\n      springframework:\r\n        web: DEBUG\r\n        data:\r\n          mongodb:\r\n            core:\r\n              MongoTemplate: DEBUG\r\n    com:\r\n      albertsons:\r\n        meitem:\r\n          interceptor: DEBUG\r\n          aspect: DEBUG\r\n          service:\r\n            bulkitemupload: DEBUG\r\n          controller:\r\n            item:\r\n              bulkupload: DEBUG"
  - evidence_id: EV-F-021-06
    inventory_evidence_ref: EV-E-082
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/APIMConfig.java
    symbol: APIMConfig
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6184452984d112bcf00e0600d0ea93cf0ef59124a7ee57a9bc80d9e315d3df8d
    original_line_range:
      start_line: 12
      end_line: 19
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Data\r\n@Configuration\r\n//@PropertySources\r\n        //({@PropertySource(value=\"classpath:application.yml\", factory = YmlPropertySourceFactory.class)})\r\n@ConfigurationProperties\r\npublic class APIMConfig {\r\n    private Map<String,String> apim;\r\n    private Map<String,String> apimApiHeader;"
  - evidence_id: EV-F-021-07
    inventory_evidence_ref: EV-G-035
    repository_path: source/src/main/java/com/albertsons/meitem/controller/item/HealthCheckController.java
    symbol: /health/jdbc
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: cfa186c19610db3f17d067ddd60cf703d539dbe8a57e7c453725f31ca2a790f1
    original_line_range:
      start_line: 24
      end_line: 37
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @GetMapping(\"/health/jdbc\")\r\n    public ResponseEntity<String> checkJdbcConnection() {\r\n        log.info(\"Checking jdbc connection\");\r\n        try (Connection connection = dataSource.getConnection()) {\r\n            if (connection.isValid(2)) {\r\n                return new ResponseEntity<>(\"JDBC connection is healthy\", HttpStatus.OK);\r\n            } else {\r\n                return new ResponseEntity<>(\"JDBC connection is not valid\", HttpStatus.INTERNAL_SERVER_ERROR);\r\n            }\r\n        } catch (SQLException e) {\r\n            log.error(\"Failed to get JDBC connection\", e);\r\n            return new ResponseEntity<>(\"Failed to get JDBC connection: \" + e.getMessage(), HttpStatus.INTERNAL_SERVER_ERROR);\r\n        }\r\n    }"
  - evidence_id: EV-F-021-08
    inventory_evidence_ref: EV-B-106
    repository_path: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java
    symbol: getHeader
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: a431a1df54e84a9828d9b308eca3c2448da51c503de3340a2d3ff61ba75dfc4d
    original_line_range:
      start_line: 231
      end_line: 248
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    @AfterThrowing(value = \"transientItemControllerPointCut() || itemHierarchyControllerPointCut()||itemCreateItemControllerPointCut()||distributionControllerPointCut()||\" +\r\n            \"complianceControllerPointCut()||itemControllerPointCut()||masterDataControllerPointCut() ||ImtDataControllerPointCut() || maintenanceControllerPointCut() || draftWarehouseControllerPointCut() || draftSellingAttributesPointCut()\"\r\n            + \"|| itemDetailV3ControllerPointCut() || itemDetailV3GraphQLControllerPointCut() ||internalControllerPointCut() || advanceSearchControllerPointCut() || imageControllerPointCut() || ingredientsControllerPointCut() || itemErrorControllerPointCut() || ingredientAttributesFilesControllerPointCut() || egControllerPointCut() || gtinValidationCommonControllerPointCut() || warehouseLikeCicControllerPointCut()\", throwing = \"ex\")\r\n\r\n    public void itemAuditForException(JoinPoint joinPoint, Exception ex) throws Throwable {\r\n        Object[] signatureArgs = joinPoint.getArgs();\r\n        String token = Optional.ofNullable(httpServletRequest.getHeader(authToken)).orElse(null);\r\n        String authRole = Optional.ofNullable(RequestContextManager.getValue(GlobalConstants.AUTHROLE)).map(String::valueOf).orElse(null);\r\n        Map<String, Object> headers = Collections.list(httpServletRequest.getHeaderNames()).stream()\r\n                .filter(header -> !StringUtils.equalsIgnoreCase(header, authToken))\r\n                .collect(Collectors.toMap(header -> header, header -> httpServletRequest.getHeader(header)));\r\n\r\n        Object requestBody = Arrays.stream(signatureArgs)\r\n                .filter(obj -> !(obj instanceof String || obj instanceof List || Optional.ofNullable(obj).isEmpty()))\r\n                .findFirst()\r\n                .orElse(null);\r\n\r\n        log.error(\"@@- After AfterThrowing - Exception : {}\", ExceptionUtils.getStackTrace(ex));"
```

### F-022: Storage credentials: test configuration commits an account key and a SAS signature, and one static read SAS is appended to URLs returned to callers and DCAT

source/src/test/resources/application-test.yml contains a literal storage connection string with an AccountKey and a literal blob URL with SAS query parameters including a signature (both redacted in the evidence below). Production configuration supplies azure.storage.connection-string and account-key from environment variables (shared-key authentication, no managed identity) and a single readonlySasToken from IMAGE_READ_ONLY_SAS_TOKEN that is injected once at startup. ImageTemplateUtil.encodeImageUrl and the DCAT request builder append that token to stored blob URLs returned to API callers and sent to the DCAT partner.

Risk: Anyone with repository access holds a storage account key and SAS for the test account; the production read token is shared by every returned URL, can be reused for any blob it grants, and rotation requires a restart with no approved credential contract.

```yaml
finding:
  finding_id: F-022
  title: 'Storage credentials: test configuration commits an account key and a SAS signature, and one static read SAS is appended to URLs returned to callers and DCAT'
  finding_status: verified
  severity: critical
  severity_basis: primary control BLOB-009 front-matter severity
  priority: not_assigned_in_step_2
  primary_control_id: BLOB-009
  related_control_ids:
  - BLOB-010
  - AKS-ISTIO-016
  standards:
  - standard: storage-blob
    standard_id: storage-blob
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-storage-blob.md
  - standard: aks-istio
    standard_id: aks-istio
    version: 2.2.0
    grounding_file: grounding/dependencies/springboot-aks-istio.md
  control_activation:
  - control_id: BLOB-009
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: BLOB-010
    standard: storage-blob
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    capability_control_class: not_applicable
  - control_id: AKS-ISTIO-016
    standard: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    capability_control_class: application_side
  shared_service_scope:
    storage-blob: in_scope (approved_application_architecture_context)
    aks-istio: in_scope (capability-activated, repository_verifiable_controls_only)
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: source/src/test/resources/application-test.yml contains a literal storage connection string with an AccountKey and a literal blob URL with SAS query parameters including a signature (both redacted in the evidence below). Production configuration supplies azure.storage.connection-string and account-key from environment variables (shared-key authentication, no managed identity) and a single readonlySasToken from IMAGE_READ_ONLY_SAS_TOKEN that is injected once at startup. ImageTemplateUtil.encodeImageUrl and the DCAT request builder append that token to stored blob URLs returned to API callers and sent to the DCAT partner.
  risk_statement: Anyone with repository access holds a storage account key and SAS for the test account; the production read token is shared by every returned URL, can be reused for any blob it grants, and rotation requires a restart with no approved credential contract.
  implementation_boundary: Repository-owned test configuration and credential handling. Revoking or rotating the committed credentials is an owner action outside Step 2. Changing how image URLs are signed affects API clients and the DCAT contract and needs security and partner approval.
  evidence_boundary: Whether the committed key and SAS are still valid, and the scope and expiry of the production read token, are external (EG-F-002, UNC-F-001).
  related_step1_items:
  - EG-F-002
  - UNC-F-001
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
    classification_rationale: Committed and shared credentials are a security defect without an approved resiliency failure scenario.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-022-01
    inventory_evidence_ref: EV-B-094
    repository_path: source/src/test/resources/application-test.yml
    symbol: connection-string
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: redacted_excerpt
      value: c2aefaa7e3b9aa6d8085709d47b133c1795d3dede8741329b428af93a22df02f
    original_line_range:
      start_line: 135
      end_line: 135
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: true
    redaction_mode: acctkey
    redaction_note: The AccountKey value is replaced by [REDACTED] before hashing; the key name and the other connection-string fields are preserved.
    original_source_excerpt: "    connection-string: DefaultEndpointsProtocol=https;AccountName=meitemdevdev1st01;AccountKey=[REDACTED];EndpointSuffix=core.windows.net"
  - evidence_id: EV-F-022-02
    inventory_evidence_ref: EV-B-093
    repository_path: source/src/test/resources/application-test.yml
    symbol: blobStorageUrl
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: redacted_excerpt
      value: f26b3479d7e4a18a41d090bb6db6eed3c8dcbcd109f1351b3f87f387377a959c
    original_line_range:
      start_line: 54
      end_line: 54
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: true
    redaction_mode: sas
    redaction_note: The SAS query string, including its signature, is replaced by [REDACTED-SAS-QUERY] before hashing; key name, scheme, host and path are preserved.
    original_source_excerpt: "blobStorageUrl: https://meitemdevdev4st01.blob.core.windows.net/digitalasset?[REDACTED-SAS-QUERY]"
  - evidence_id: EV-F-022-03
    inventory_evidence_ref: EV-F-022
    repository_path: source/src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java
    symbol: encodeImageUrl
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 81592438042f07ad84f131756757f9a23b329e4e02afef19e99e440a5fd65b34
    original_line_range:
      start_line: 249
      end_line: 257
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    public static List<ImageTemplateV2> encodeImageUrl(List<ImageTemplateV2> resultImageTemplateList, String readonlySasToken) {\r\n        for (ImageTemplateV2 obj : resultImageTemplateList) {\r\n            String imageUrl = obj.getImageUrl();\r\n            if (imageUrl != null && !\"\".equalsIgnoreCase(imageUrl)) {\r\n                if (GlobalConstants.IMAGE_SOURCE_VENDOR.equalsIgnoreCase(obj.getImageSource())\r\n                        || GlobalConstants.IMAGE_SOURCE_GENAI.equalsIgnoreCase(obj.getImageSource())) {\r\n                    imageUrl = imageUrl.concat(\"?\").concat(readonlySasToken);\r\n                }\r\n                obj.setImageUrl(imageUrl);"
  - evidence_id: EV-F-022-04
    inventory_evidence_ref: EV-F-025
    repository_path: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
    symbol: readonlySasToken
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 0ef8cdad5bda5998ae45356c4631c69eb096ee602fda8fcc67e1060f4fde5ff5
    original_line_range:
      start_line: 1029
      end_line: 1044
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "\tprivate DCATUpdateImageRequest getBlobUrlsByUpc(String upc) {\r\n\t\tList<ItemImageMetaDataModel_V3> itemImageMetaDataModel_v3List = itemImageMetadataV3Repository.findByUpc(upc);\r\n\t\tList<DCATImage> blobUrlList = new ArrayList<>();\r\n\t\tMap<String, String> validImageTypes = imageDQConfig.getDcatValidImageTypes();\r\n\t\titemImageMetaDataModel_v3List.forEach(imageMetadata -> {\r\n\t\tif(imageMetadata.getImageType()!=null && validImageTypes.containsKey(imageMetadata.getImageType()))\r\n\t\t{\r\n\t\t\t\tDCATImage dcatImage = new DCATImage();\r\n\t\t\t\t//dcatImage.setImagePath(imageMetadata.getImageUrl().concat(\"?\").concat(sasToken));\r\n\t\t\t\tdcatImage.setImagePath(imageMetadata.getImageUrl().concat(\"?\").concat(readonlySasToken));\r\n\t\t\t\tdcatImage.setImageType(validImageTypes.get(imageMetadata.getImageType()));\r\n\t\t\t\tblobUrlList.add(dcatImage);\r\n\t\t\t}\r\n\t\t});\r\n\r\n\t\treturn new DCATUpdateImageRequest(blobUrlList,upc);"
  - evidence_id: EV-F-022-05
    inventory_evidence_ref: EV-F-003
    repository_path: source/src/main/resources/application.yml
    symbol: connection-string
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 174ae2641daa4a44f8ce016e879eb5556d1f5f89b32dcf0c823d40fee9d30328
    original_line_range:
      start_line: 303
      end_line: 308
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "azure:\r\n  storage:\r\n    connection-string: ${AZURE_STORAGE_CONNECTION_STRING}\r\n    blob-container-name: ${AZURE_BLOB_CONTAINER_NAME}\r\n    account-name: ${AZURE_ACCOUNT_NAME}\r\n    account-key: ${AZURE_ACCOUNT_KEY}"
  - evidence_id: EV-F-022-06
    inventory_evidence_ref: EV-F-020
    repository_path: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
    symbol: readonlySasToken
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 22723f63aa37c245890d11921441ca28b202e546439f373f61bcebc2e0929978
    original_line_range:
      start_line: 70
      end_line: 74
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "\t@Value(\"${sasToken}\")\r\n    String sasToken;\r\n\r\n\t@Value(\"${readonlySasToken}\")\r\n\tString readonlySasToken;"
```

### F-023: Declared health, metrics and Kafka keys never bind or are never read, and bound configuration classes are not validated

show-details always and the status http-mapping (UNKNOWN 400, DOWN 500) are declared under management.health, where no Boot property exists, so the defaults never and DOWN or OUT_OF_SERVICE to 503 apply (S2-FWV-001). Prometheus export keys use the error-level deprecated management.metrics.export.prometheus names. meitem.kafka.producer.topic and getBPNFromAPIMURL are declared and never read. APIMConfig and the other @ConfigurationProperties classes have no @Validated or constraints, and @Value-bound service base URLs default to empty strings.

Risk: The declared intent for health detail, status mapping and metrics export never applies, so operators reading the configuration draw wrong conclusions about probe responses; missing or empty values reach clients at runtime instead of failing at startup.

```yaml
finding:
  finding_id: F-023
  title: Declared health, metrics and Kafka keys never bind or are never read, and bound configuration classes are not validated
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
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: show-details always and the status http-mapping (UNKNOWN 400, DOWN 500) are declared under management.health, where no Boot property exists, so the defaults never and DOWN or OUT_OF_SERVICE to 503 apply (S2-FWV-001). Prometheus export keys use the error-level deprecated management.metrics.export.prometheus names. meitem.kafka.producer.topic and getBPNFromAPIMURL are declared and never read. APIMConfig and the other @ConfigurationProperties classes have no @Validated or constraints, and @Value-bound service base URLs default to empty strings.
  risk_statement: The declared intent for health detail, status mapping and metrics export never applies, so operators reading the configuration draw wrong conclusions about probe responses; missing or empty values reach clients at runtime instead of failing at startup.
  implementation_boundary: Repository-owned configuration keys and validation annotations. Step 2 does not decide which declared intent is wanted.
  evidence_boundary: Deployment overrides of these keys are external (EG-B-001). The effective probe behavior that matters for resiliency is evaluated in F-005.
  related_step1_items:
  - EG-B-001
  - UNC-B-006
  - UNC-B-007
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
    classification_rationale: Unbound and unvalidated configuration leaves framework defaults in place; the resiliency-relevant effects are evaluated in F-005, so this configuration-contract defect does not meet the gate by itself.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-023-01
    inventory_evidence_ref: EV-G-016
    repository_path: source/src/main/resources/application.yml
    symbol: show-details
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 7650e189c1a316a16edcb88ec498853858f1af14cdcad37db9ab12b6adcf13a7
    original_line_range:
      start_line: 18
      end_line: 18
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    show-details: always"
  - evidence_id: EV-F-023-02
    inventory_evidence_ref: EV-G-020
    repository_path: source/src/main/resources/application.yml
    symbol: http-mapping
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 193ca7bdcef4f0016b1f1f281df1a8affed9e648b59770af3707019a851b3e91
    original_line_range:
      start_line: 25
      end_line: 30
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    status:\r\n      http-mapping:\r\n        UP: 200\r\n        UNKNOWN: 400\r\n        DOWN: 500\r\n        OUT_OF_SERVICE: 503"
  - evidence_id: EV-F-023-03
    inventory_evidence_ref: EV-G-022
    repository_path: source/src/main/resources/application.yml
    symbol: prometheus
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 9c4c2892cc36cad194107a2834dbaab42480f602f8d45fcc3f784a1d7a05fe68
    original_line_range:
      start_line: 39
      end_line: 42
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    export:\r\n      prometheus:\r\n        enabled: true\r\n        step: 60"
  - evidence_id: EV-F-023-04
    inventory_evidence_ref: EV-D-007
    repository_path: source/src/main/resources/application.yml
    symbol: optiva
    source_language: yaml
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: dc466912afe5b928b168549c237752a48c110063d18143c7ec0eb62c331ed16d
    original_line_range:
      start_line: 167
      end_line: 173
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "  kafka:\r\n    producer:\r\n      topic: ${MEITEM_TOPIC_NAME}\r\n      username: ${PUBLISHER_USER_NAME}\r\n      password: ${PUBLISHER_PASSWORD}\r\n      optiva:\r\n        topic: ${MEITEM_OPTIVA_TOPIC_NAME}"
  - evidence_id: EV-F-023-05
    inventory_evidence_ref: EV-E-082
    repository_path: source/src/main/java/com/albertsons/meitem/configuration/APIMConfig.java
    symbol: APIMConfig
    source_language: java
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 6184452984d112bcf00e0600d0ea93cf0ef59124a7ee57a9bc80d9e315d3df8d
    original_line_range:
      start_line: 12
      end_line: 19
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "@Data\r\n@Configuration\r\n//@PropertySources\r\n        //({@PropertySource(value=\"classpath:application.yml\", factory = YmlPropertySourceFactory.class)})\r\n@ConfigurationProperties\r\npublic class APIMConfig {\r\n    private Map<String,String> apim;\r\n    private Map<String,String> apimApiHeader;"
```

### F-024: Pinned library versions diverge from the Spring Boot 3.3.4 BOM without context-level regression tests

build.gradle pins spring-boot-starter-test 2.5.4 and mockito-core 4.5.1 against a Spring Boot 3.3.4 build, spring-retry 1.3.1 (BOM 2.0.x), spring-boot-starter-aop 3.2.5, spring-boot-actuator-autoconfigure 3.3.11, micrometer-registry-prometheus 1.12.5 (BOM 1.13.x), spring-security-core 6.4.1 and kafka-clients 3.9.1. Only one test loads an application context.

Risk: Mixed framework, actuator, retry and test-library versions can change health, retry and client behavior on upgrade, and the test suite would not detect it.

```yaml
finding:
  finding_id: F-024
  title: Pinned library versions diverge from the Spring Boot 3.3.4 BOM without context-level regression tests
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
  assessment_run_id: meitem-service-2026-11-12-001
  observed_behavior: build.gradle pins spring-boot-starter-test 2.5.4 and mockito-core 4.5.1 against a Spring Boot 3.3.4 build, spring-retry 1.3.1 (BOM 2.0.x), spring-boot-starter-aop 3.2.5, spring-boot-actuator-autoconfigure 3.3.11, micrometer-registry-prometheus 1.12.5 (BOM 1.13.x), spring-security-core 6.4.1 and kafka-clients 3.9.1. Only one test loads an application context.
  risk_statement: Mixed framework, actuator, retry and test-library versions can change health, retry and client behavior on upgrade, and the test suite would not detect it.
  implementation_boundary: Repository-owned dependency declarations and context-level tests. Step 2 does not choose versions.
  evidence_boundary: The resolved classpath was not computed (EG-B-003, UNC-G-001, UNC-E-004).
  related_step1_items:
  - EG-B-003
  - UNC-G-001
  - UNC-E-004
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
    classification_rationale: Version governance is a compatibility concern with no specific approved failure scenario.
    credible_failure_scenario_refs: []
  repository_evidence:
  - evidence_id: EV-F-024-01
    inventory_evidence_ref: EV-B-014
    repository_path: source/build.gradle
    symbol: spring-boot-starter-test:2.5.4
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 353e06f1038dd1e344c995298826d0d7555be41db4f06acc6131d6b73cfeeb24
    original_line_range:
      start_line: 101
      end_line: 108
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: primary
    redaction_applied: false
    original_source_excerpt: "    testImplementation 'org.springframework.boot:spring-boot-starter-test:2.5.4'\r\n    testImplementation 'org.springframework.kafka:spring-kafka-test:3.2.4'\r\n    testImplementation 'org.mockito:mockito-core:4.5.1'\r\n    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:3.5.4'\r\n    testImplementation 'io.projectreactor:reactor-test:3.6.0'\r\n    testImplementation 'org.springframework.security:spring-security-test'\r\n    testImplementation 'com.squareup.okhttp3:mockwebserver:4.9.3'\r\n    testImplementation 'com.squareup.okhttp3:okhttp:4.9.3'"
  - evidence_id: EV-F-024-02
    inventory_evidence_ref: EV-B-006
    repository_path: source/build.gradle
    symbol: spring-kafka:3.2.4
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: 3285faed02555dddaf027ad201f1292343fb18296480a982b25519802af31536
    original_line_range:
      start_line: 46
      end_line: 48
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.springframework.boot:spring-boot-starter-aop:3.2.5'\r\n    implementation 'org.springframework.retry:spring-retry:1.3.1'\r\n    implementation 'org.springframework.kafka:spring-kafka:3.2.4'"
  - evidence_id: EV-F-024-03
    inventory_evidence_ref: EV-B-013
    repository_path: source/build.gradle
    symbol: kafka-clients:3.9.1
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: bd36fc6bd334bf6ec60395e8d747128e778449008b7c4bb871676007ff431c58
    original_line_range:
      start_line: 87
      end_line: 99
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.springframework.security:spring-security-oauth2-resource-server:6.3.4'\r\n    implementation 'org.springframework.boot:spring-boot-starter-oauth2-client'\r\n    implementation 'org.togglz:togglz-spring-boot-starter:4.4.0'\r\n    implementation 'org.springframework.boot:spring-boot-starter-graphql'\r\n    implementation 'com.graphql-java:graphql-java-extended-scalars:22.0'\r\n    implementation 'org.springframework.boot:spring-boot-actuator-autoconfigure:3.3.11'\r\n    implementation 'org.apache.kafka:kafka-clients:3.9.1'\r\n    implementation 'commons-beanutils:commons-beanutils:1.11.0'\r\n    implementation 'org.springframework.security:spring-security-crypto:6.3.8'\r\n    implementation 'net.minidev:json-smart:2.5.2'\r\n    implementation 'commons-fileupload:commons-fileupload:1.6.0'\r\n    implementation 'com.albertsons:meitem-core:3.0.9.2-RELEASE-46.0'\r\n    implementation 'com.albertsons:meitem-common-module:1.5.3.8-RELEASE-46.0'"
  - evidence_id: EV-F-024-04
    inventory_evidence_ref: EV-B-009
    repository_path: source/build.gradle
    symbol: micrometer-registry-prometheus:1.12.5
    source_language: groovy
    evidence_origin: repository_owned
    assessment_snapshot:
      type: workspace_snapshot
      identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
      provenance: workspace_generated
      git_commit_sha: not_applicable
      dirty_worktree: not_applicable
      captured_at: '2026-11-12T21:36:08Z'
      limitations:
      - Not a Git repository; no commit identity or dirty state is available
      - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
      - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
    source_fingerprint:
      algorithm: sha256
      normalization: exact_utf8_excerpt
      fingerprint_scope: exact_excerpt
      value: d7bca7fb75629159d838766400b884fb555e7c8369061a0345b4290ae65b8d00
    original_line_range:
      start_line: 58
      end_line: 61
      status: exact
      line_numbers_authoritative: false
    evidence_purpose: supporting
    redaction_applied: false
    original_source_excerpt: "    implementation 'org.modelmapper:modelmapper:3.1.0'\r\n    implementation 'org.apache.commons:commons-lang3:3.13.0'\r\n    implementation 'io.micrometer:micrometer-registry-prometheus:1.12.5'\r\n    implementation 'org.apache.directory.studio:org.apache.commons.codec:1.8'"
```

## 3. Scorecard

| Standard | Evaluated (C + NC) | Compliant | Non-compliant | Compliance rate of evaluated |
|----------|--------------------|-----------|---------------|------------------------------|
| master | 49 | 11 | 38 | 0.224 |
| mongodb | 11 | 3 | 8 | 0.273 |
| confluent-kafka | 14 | 6 | 8 | 0.429 |
| storage-blob | 15 | 5 | 10 | 0.333 |
| apim | 13 | 7 | 6 | 0.538 |
| http-client | 8 | 0 | 8 | 0.0 |
| jvm-runtime | 7 | 1 | 6 | 0.143 |
| aks-istio | 10 | 1 | 9 | 0.1 |
| **Total** | 127 | 34 | 93 | 0.268 |

```yaml
scorecard:
  scoring_basis: compliance_rate = compliant / (compliant + non_compliant); not_assessed and not_applicable controls are excluded and never counted as compliant
  controls_total: 244
  status_totals:
    compliant: 34
    non_compliant: 93
    not_assessed: 50
    not_applicable: 67
    accepted_risk: 0
  evaluated_total: 127
  compliance_rate_of_evaluated: 0.268
  by_standard:
  - standard: master
    controls: 86
    compliant: 11
    non_compliant: 38
    not_assessed: 14
    not_applicable: 23
    accepted_risk: 0
    evaluated: 49
    compliance_rate_of_evaluated: 0.224
  - standard: mongodb
    controls: 21
    compliant: 3
    non_compliant: 8
    not_assessed: 9
    not_applicable: 1
    accepted_risk: 0
    evaluated: 11
    compliance_rate_of_evaluated: 0.273
  - standard: confluent-kafka
    controls: 47
    compliant: 6
    non_compliant: 8
    not_assessed: 8
    not_applicable: 25
    accepted_risk: 0
    evaluated: 14
    compliance_rate_of_evaluated: 0.429
  - standard: storage-blob
    controls: 20
    compliant: 5
    non_compliant: 10
    not_assessed: 3
    not_applicable: 2
    accepted_risk: 0
    evaluated: 15
    compliance_rate_of_evaluated: 0.333
  - standard: apim
    controls: 18
    compliant: 7
    non_compliant: 6
    not_assessed: 3
    not_applicable: 2
    accepted_risk: 0
    evaluated: 13
    compliance_rate_of_evaluated: 0.538
  - standard: http-client
    controls: 12
    compliant: 0
    non_compliant: 8
    not_assessed: 0
    not_applicable: 4
    accepted_risk: 0
    evaluated: 8
    compliance_rate_of_evaluated: 0.0
  - standard: jvm-runtime
    controls: 22
    compliant: 1
    non_compliant: 6
    not_assessed: 9
    not_applicable: 6
    accepted_risk: 0
    evaluated: 7
    compliance_rate_of_evaluated: 0.143
  - standard: aks-istio
    controls: 18
    compliant: 1
    non_compliant: 9
    not_assessed: 4
    not_applicable: 4
    accepted_risk: 0
    evaluated: 10
    compliance_rate_of_evaluated: 0.1
  findings:
    total: 24
    verified: 24
    conditional: 0
    by_severity:
      critical: 17
      high: 6
      medium: 1
      low: 0
    by_classification:
      resiliency: 18
      non_resiliency: 6
    by_classification_and_severity:
      resiliency:
        critical: 14
        high: 4
        medium: 0
        low: 0
      non_resiliency:
        critical: 3
        high: 2
        medium: 1
        low: 0
  not_assessed_by_reason:
    external_endpoint_or_regional_values_required: 5
    health_check_bounds_depend_on_unresolved_values: 1
    startup_coupling_behavior_unresolved: 1
    kafka_consumer_dormant_activation_external: 10
    security_chain_and_exclusion_values_external: 1
    assessment_domain_disabled_container_build: 8
    external_telemetry_agent_evidence_required: 1
    inventory_evidence_not_cited_no_re_inventory: 8
    mongodb_uri_options_unresolved: 6
    deployed_kafka_topology_and_mirroring_external: 2
    azure_blob_sdk_defaults_unverified: 1
    deployed_probe_and_termination_settings_external: 2
    integration_unconfirmed_in_repository: 4
  pcf_findings: 0
  infrastructure_findings: 0
```

## 4. Assessment Summary

### 4.1 Summary

* Dependency calls and isolation: no outbound HTTP, token, JWKS or Blob call has a deadline (F-001); every inbound request loads the issuer JWKS and every DCAT push requests a new APIM token (F-002); clients are built per call with no bulkhead or breaker (F-003); blocking MongoDB and HTTP work runs on the common pool and unbounded executors (F-004).
* Health and lifecycle: readiness ignores MongoDB server selection, contrary to the approved Atlas readiness row (F-005); liveness correctly excludes dependencies; termination and pod loss drop in-flight requests, queued async work and accepted bulk uploads (F-006).
* Active-active state: scheduled lock cleanup, the attribute job and the change stream run in every pod of both regions and the cleanup overwrites whole documents (F-007); no owningRegion or region identity exists for the approved Atlas zone-ownership contract (F-008); multi-collection writes and Blob-plus-metadata writes have no atomic boundary or reconciliation (F-009, F-010); retried and repeated mutations carry no operation identity (F-011).
* Kafka: the Optiva publish is fire-and-forget with INFO-level failure logging (F-012) and has no key, eventId or originRegion, contrary to the approved Kafka contract (F-013). Consumer controls are not assessed because the only consumer is dormant.
* Failure handling and visibility: dependency failures become empty, false or logged-only outcomes (F-014); failures and stuck work produce no metric (F-015); telemetry has no region identity or correlation (F-016); failure behavior is untested (F-017); large transfers are materialized in memory (F-018).
* Non-resiliency: lost-update races (F-019), request state leaking across requests (F-020), headers, bodies, secrets and exception detail in logs and responses (F-021), committed and shared storage credentials (F-022), unbound and unvalidated configuration (F-023) and diverging library pins (F-024).
* Not assessed: MongoDB write concern, read semantics, retryable writes, timeouts and pools (URI options unresolved), Kafka mirroring and topic availability (external), dormant consumer controls, JVM flags and probes (external or disabled domains), Istio integration controls, and Db2-specific paths (ARCH-CONFLICT-001).

### 4.2 Observations

Observations carry no finding ID, severity, or priority.

```yaml
observations:
- id: S2-OBS-001
  subject: Dormant Kafka bulk consumer
  observation: If meitem.kafka.consumer.auto.start were set true, the bulk listener would acknowledge every batch in finally regardless of per-item outcome (EV-D-035), recover only by logging (EV-D-032), process records without event identity or receipt (EV-D-036), bind a single topic setting where the approved contract requires both origin topics (EV-D-034, EV-A-084), and start in every region (EV-F-090). These are latent; the consumer is not created under repository configuration.
  refs:
  - EV-D-029
  - EV-D-033
  - EG-D-002
  - UNC-F-006
- id: S2-OBS-002
  subject: Bearer tokens in a dormant Kafka payload
  observation: KafkaBulkItemMessage carries authorizationMspToken and authToken (EV-D-028); the dormant bulk producer would publish caller tokens to Kafka. The producer has no production caller (EV-D-027).
  refs:
  - EV-D-026
  - EV-D-027
- id: S2-OBS-003
  subject: Startup coupling to an empty Liquibase changelog
  observation: LiquibaseConfig opens a third MongoDB connection with separate credentials at startup although master.xml has no active changeSets and the update trigger is commented out (EV-F-081, EV-C-016, EV-F-082). Its outage behavior is unresolved (UNC-C-006).
  refs:
  - EV-C-014
  - UNC-C-006
  - EG-C-005
- id: S2-OBS-004
  subject: Workflow email recorded as sent without sending
  observation: EmailNotificationService renders the workflow email but the send is commented out, and notification history is saved as success (EV-D-047).
  refs:
  - EV-D-047
  - SE-D-04
- id: S2-OBS-005
  subject: Probe-path coupling through JwtTokenFilter
  observation: JwtTokenFilter runs for every request including management paths unless the external exclusion list contains them; for non-excluded requests it evaluates a Togglz feature backed by the secondary MongoDB client (EV-G-046, EV-G-047, EV-G-042). The test exclusion list includes /item/management (EV-G-031), but the production value is unresolved (EG-G-002).
  refs:
  - EG-G-002
  - UNC-G-006
- id: S2-OBS-006
  subject: Producer hostname verification
  observation: The producer sets ssl.endpoint.identification.algorithm to an empty string (EV-D-015), which disables broker hostname verification when an SSL protocol is used; the deployed protocol is external (EG-D-008). No loaded control covers this setting.
  refs:
  - EG-D-008
- id: S2-OBS-007
  subject: Db2 health signals
  observation: management.health.db.enabled is false (EV-G-017); Db2 health appears only in the custom /item/health/jdbc endpoint and the startup DB2HealthCheck log (EV-G-035, EV-G-037). Whether Db2 should affect readiness depends on its role, which is open under ARCH-CONFLICT-001.
  refs:
  - ARCH-CONFLICT-001
  - EG-G-008
```

### 4.3 Architecture and Evidence Follow-Ups

```yaml
architecture_evidence_follow_ups:
- id: S2-FU-001
  subject: IBM Db2 role (ARCH-CONFLICT-001)
  route_to: architecture_governance_review
  question: Is IBM Db2 (SIMS) the system of record for corporate item identity (CIC), or a downstream legacy synchronization target? Until resolved, scenario-specific evaluation of item-create, CIC and SIMS paths stays not_assessed (sub-criteria of APP-AA-004, APP-AA-011, APP-DB-003, MONGO-008, MONGO-009 and MONGO-011).
  step1_refs:
  - ARCH-CONFLICT-001
  - UNC-C-004
  - EG-C-004
- id: S2-FU-002
  subject: Dependency standard gaps
  route_to: governance_registry_owner
  question: Add or decline registry standards for ibm-db2, togglz-mongodb-feature-flags, liquibase-mongodb and graphql; their specific controls are not evaluated.
  step1_refs:
  - ibm-db2
  - togglz-mongodb-feature-flags
  - liquibase-mongodb
  - graphql
- id: S2-FU-003
  subject: Deployed probes and termination budget
  route_to: platform_owner
  question: Provide deployed liveness, readiness and startup probe paths and thresholds, terminationGracePeriodSeconds and preStop per region, to settle JVM-014, JVM-021 and the deployed-path sub-criteria of APP-AA-007, APP-AA-008 and AKS-ISTIO-001.
  step1_refs:
  - EG-G-001
  - EG-F-004
- id: S2-FU-004
  subject: Security chain and probe exclusion values
  route_to: deployment_configuration_owner
  question: Provide SECURITY_ENABLED, VALIDATION_EXCLUSION_URLS and FORBIDDEN_URLS per environment, to settle APP-API-001, APP-AA-009 and S2-OBS-005.
  step1_refs:
  - EG-G-002
  - EG-G-005
  - EG-G-006
  - EG-B-006
- id: S2-FU-005
  subject: MongoDB connection options
  route_to: deployment_configuration_owner
  question: Provide the effective URI options (write concern, read preference and concern, retryable writes and reads, timeouts, pool settings) to settle MONGO-002 to MONGO-007 against the approved Atlas contract.
  step1_refs:
  - EG-C-002
  - EG-G-007
  - EG-A-003
- id: S2-FU-006
  subject: Kafka regional topology and mirroring
  route_to: kafka_platform_owner
  question: Provide regional bootstrap and topic values, cluster links or mirroring, and offset translation evidence to settle KAFKA-AA-007 and KAFKA-AA-008 and the deployed sub-criteria of KAFKA-001 and KAFKA-AA-001.
  step1_refs:
  - EG-A-002
  - EG-D-001
  - EG-D-003
  - kafka-infrastructure
- id: S2-FU-007
  subject: Dormant consumer activation
  route_to: deployment_configuration_owner
  question: Confirm that meitem.kafka.consumer.auto.start is not true in any environment; if it is, the dormant consumer controls must be evaluated (S2-OBS-001).
  step1_refs:
  - EG-D-002
  - UNC-F-006
  - UNC-D-005
- id: S2-FU-008
  subject: Additional-effects completion design
  route_to: architecture_governance_review
  question: The approved Processing design leaves outbound events and mutating calls to a separately approved completion and reconciliation design (EV-A-098); none is referenced. Approve one for the Optiva publish and the mutating HTTP effects before remediation of F-011 and F-012 chooses a mechanism.
  step1_refs:
  - EG-A-009
  - EG-D-007
- id: S2-FU-009
  subject: Noncanonical scope keys
  route_to: architecture_governance_review
  question: Resolve the SCOPE-006 entries databricks and elasticsearch (preserved from Step 1).
  step1_refs:
  - databricks
  - elasticsearch
  - EG-A-010
- id: S2-FU-010
  subject: Approval authenticity of the approved context
  route_to: architecture_governance_review
  question: metadata.approval_reference is not_provided; confirm the approval record for context 1.0.0 and the three design contracts.
  step1_refs:
  - EG-A-004
```

### 4.4 Inventory Exceptions

```yaml
inventory_exceptions:
  step1_preserved:
  - id: SCOPE-006
    type: shared_service_scope_noncanonical_key
    blocked_entries:
    - databricks
    - elasticsearch
    route_to: architecture_governance_review
  - id: ARCH-CONFLICT-001
    type: architecture_conflict
    route_to: architecture_governance_review
    resolution_status: unresolved
  step2_recorded: []
  step2_note: Every cited inventory evidence range used for findings matched the assessed snapshot (source fingerprint recomputed before evaluation and equal to Step 1), and every cited symbol was found in its range, so no Step 2 inventory exception was required. The Step 1 handoff index agreed with the inventory on every value used here, so no handoff exception was recorded.
```

### 4.5 Preserved Unresolved Items

```yaml
step1_unresolved_items:
- ARCH-CONFLICT-001
- EG-G-001
- EG-G-002
- ibm-db2
- togglz-mongodb-feature-flags
- liquibase-mongodb
- graphql
- databricks
- elasticsearch
- kafka-infrastructure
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
- EG-C-001
- EG-C-002
- EG-C-003
- EG-C-004
- EG-C-005
- EG-C-006
- UNC-C-001
- UNC-C-002
- UNC-C-003
- UNC-C-004
- UNC-C-005
- UNC-C-006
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
- UNC-D-006
- UNC-D-007
- EG-E-001
- EG-E-002
- EG-E-003
- EG-E-004
- EG-E-005
- EG-E-006
- EG-E-007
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
- EG-F-005
- EG-F-006
- UNC-F-001
- UNC-F-002
- UNC-F-003
- UNC-F-004
- UNC-F-005
- UNC-F-006
- UNC-F-007
- UNC-F-008
- UNC-F-009
- EG-G-001
- EG-G-002
- EG-G-003
- EG-G-004
- EG-G-005
- EG-G-006
- EG-G-007
- EG-G-008
- UNC-G-001
- UNC-G-002
- UNC-G-003
- UNC-G-004
- UNC-G-005
- UNC-G-006
- UNC-G-007
- UNC-G-008
- UNC-G-009
- UNC-G-010
- UNC-G-011
source: .copilot-tracking/research/2026-11-12/meitem-service-research.md Uncertainties section (unresolved_items, evidence_gaps_A to G, uncertainties_A to G)
```

### 4.6 JVM Runtime Assessment Output

```yaml
jvm_runtime_assessment:
  effective_jdk: unknown
  declared_jdk: 17 (sourceCompatibility and targetCompatibility)
  runtime_source: build
  runtime_source_note: The runtime image, JVM flags and Java agent attachment are in disabled or external artifacts (EG-B-005, EG-A-008).
  container_awareness: not_assessed (JVM-002)
  heap_strategy: unknown
  garbage_collector: unknown
  virtual_threads:
    status: not_detected
    applicability: not_applicable
  graceful_shutdown:
    status: server.shutdown absent; 3.3.x default immediate (medium confidence)
    platform_budget_alignment: unknown (EG-G-001)
    executor_drain: partial (threadPoolExecutor 600 s; default @Async executor and static pool not drained)
  evidence_gaps:
  - EG-B-005
  - EG-A-008
  - EG-G-001
  - EG-F-004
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
  - check: architecture_conflict_preserved_and_routed
    status: passed
  - check: architecture_conflict_created_no_code_finding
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
  - check: no_unredacted_secrets_in_review
    status: passed
  - check: no_infrastructure_or_pcf_findings
    status: passed
  - check: every_finding_classified
    status: passed
  - check: kafka_findings_carry_dependency_context
    status: passed
  - check: health_catalog_fully_listed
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

Inventory lines 34-51.

```yaml
assessment_snapshot:
  type: workspace_snapshot
  identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
  provenance: workspace_generated
  git_commit_sha: not_applicable
  dirty_worktree: not_applicable
  captured_at: '2026-11-12T21:36:08Z'
  file_count: 2131
  total_bytes: 67781629
  method: SHA256 over LF-joined lines '<UPPERHEX sha256 of file bytes>  <path relative to source/ with forward slashes>' sorted by relpath.upper(), no trailing LF; all files under source/ except directories named .git, build, .gradle, target, out, node_modules ('bin' not excluded)
  git_metadata_scan:
    workspace_tree_git_dirs: 0
    ancestor_git_dirs: 0
    basis: os.walk of the workspace for .git entries and os.path.exists of <ancestor>/.git for every ancestor up to the drive root
  limitations:
  - Not a Git repository; no commit identity or dirty state is available
  - Fingerprint identifies the bytes present at capture time only; it does not prove origin or deployed artifact identity
  - The fingerprint covers disabled-domain files and binary jars under source/libs as bytes only
```

### A.2 assessment_scope_resolution

Inventory lines 59-144.

```yaml
assessment_scope_resolution:
  context_path: application-context/assessment-scope-context.yml
  schema_path: grounding/governance/assessment-scope-schema.yml
  context_status: valid
  schema_status: valid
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
  findings_enabled_domains: []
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
    testing_output:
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
  scope_rules:
    repository_owned_only: true
    externally_owned_assets: evidence_gap_only
    missing_context_behavior: use_governed_defaults
    unknown_ownership_behavior: not_assessed
    deployed_infrastructure_findings_allowed: false
    pcf_findings_allowed: false
  external_configuration_sources: []
  context_metadata:
    schema_version: 1.1.0
    lifecycle_status: active
    context_id: default-assessment-scope
    context_version: 1.1.0
    owner: Cloud Architecture Team
  schema_metadata:
    schema_version: 1.1.0
    schema_id: ASSESSMENT-SCOPE-CONTEXT
    lifecycle_status: active
  validation_errors: []
  evidence_refs:
  - EV-A-001
  - EV-A-002
  - EV-A-003
  - EV-A-004
  - EV-A-005
  - EV-A-006
  - EV-A-007
  - EV-A-008
  - EV-A-009
  - EV-A-010
  - EV-A-011
  - EV-A-012
  - EV-A-013
  - EV-A-015
  - EV-A-014
```

### A.3 supplied_architecture_context

Inventory lines 414-460.

```yaml
supplied_architecture_context:
  context_status: provided
  source_path: application-context/application-architecture-context.yml
  context_id: not_provided
  context_identity:
    application_name: MEITEM (Merchandising Item)
    repository_name: meitem-service
  context_version: 1.0.0
  lifecycle_status: approved
  document_schema_version: 3.1.0
  context_owner: MEITEM Team
  approved_by: MEITEM Team
  approved_at: '2026-11-12'
  approval_reference: not_provided
  sample_only: false
  source_state_is_illustrative: false
  kafka_declared_scenario: independent_regional_active_active
  kafka_declared_scenario_by_state:
    source: active_standby
    target: independent_regional_active_active
  expected_scenario_rule_id: KAFKA-SCENARIO-006
  selected_assessment_state: target
  evidence_refs:
  - EV-A-016
  - EV-A-017
  - EV-A-026
  - EV-A-052
  context_id_note: context metadata declares no context_id; context_version 1.0.0 is recorded
solution_architecture_context:
  context_status: not_provided
  source_path: application-context/solution-architecture-context.yml
  basis: Test-Path equivalent (os.path.exists) false; os.walk over the workspace found only template files
  template_files_not_used_as_context:
  - application-context/Templates/solution-architecture-context-simple.yml
  - application-context/Templates/solution-architecture-context.yml
reference_architecture_registry:
  path: application-context/reference-architecture-registry.yml
  status: present, lifecycle approved; Step 3B presentation input, not repository evidence
  evidence: EV-A-055
assessment_context_note:
  path: application-context/assessment-context.md
  states:
    language: Java 17
    framework: Spring Boot 3.3
    runtime: AKS
  assessment_goal: empty
  evidence: EV-A-054
```

### A.4 architecture_relationship_context

Inventory lines 1588-1605.

```yaml
architecture_relationship_context:
  source_path: application-context/application-architecture-context.yml
  context_status: approved
  business_role: Item setup, maintenance, bulk upload, and approval workflow API for merchants and vendors
  upstream_dependencies: []
  upstream_dependencies_declared: false
  downstream_dependencies: []
  downstream_dependencies_declared: false
  relationship_declaration_basis: 'architecture_context keys parsed: metadata, runtime_expectations, deployment_evolution, authoritative_state, dependency_variants, atlas_global_cluster_contract, kafka_operating_model, shared_service_operating_models, shared_service_connectivity_contracts, shared_service_assessment_scope, allowed_expected_statuses, dependency_expectations, platform_capability_expectations, external_side_effects, assessment_guidance, finding_boundary; no upstream_dependencies or downstream_dependencies key is present'
  external_side_effects:
    present: unknown
    types: []
  evidence_refs:
  - EV-A-017
  - EV-A-051
  - EV-A-053
  declaration_status: not_declared_in_approved_context
  repository_observed_side_effects_ref: external_side_effects_summary_for_architecture_relationship (repository_observed; kept separate from this approved-context record)
```

### A.5 architecture_conflict

Inventory lines 8922-8968.

```yaml
architecture_conflict:
  id: ARCH-CONFLICT-001
  detected: true
  affected_area: dependency_relationship
  context_source: application_context
  context_declaration: authoritative_state mongodb; no IBM Db2 dependency declared
  context_evidence:
  - EV-A-022
  - EV-A-049
  - EV-A-027
  repository_evidence:
  - EV-C-019
  - EV-C-020
  - EV-C-032
  - EV-C-033
  - EV-C-034
  - EV-C-035
  - EV-C-037
  - EV-C-038
  - EV-C-040
  - EV-C-042
  - EV-C-043
  - EV-C-044
  - EV-C-045
  - EV-C-046
  - EV-C-047
  - EV-C-093
  repository_observation: Production code writes IBM Db2 SIMS tables (five INSERT statements and one UPDATE), allocates corporate item codes (CIC) by reading the current value plus one, writes Db2 before MongoDB during item create with compensating deletes, and runs four @Transactional methods on db2TransactionManager (topic C).
  policy_evidence:
  - EV-A-145
  - EV-A-150
  - EV-A-151
  - EV-A-159
  - EV-A-184
  - EV-A-185
  policy_observation: The Kafka and Atlas scenario policies name Azure SQL as the only relational authoritative-state predicate; no policy predicate covers IBM Db2.
  resolution_status: unresolved
  assessment_action:
    common_controls: evaluate_when_evidence_available
    scenario_specific_controls: not_assessed
    code_finding_created_for_conflict: false
    route_to: architecture_governance_review
  affected_scope: scenario-specific evaluation of item-create / CIC / SIMS paths that write IBM Db2; Mongo-only and Kafka-only scenario predicates are not affected
  kafka_scenario_effect: none; kafka_operating_scenario stays KAFKA-SCENARIO-006 consistent because no policy predicate covers IBM Db2 (K14)
  open_question: Is IBM Db2 (SIMS) the system of record for corporate item identity (CIC), or a downstream legacy synchronization target?
  open_question_ref: UNC-C-004
  dependency_standard_gap_ref: ibm-db2
```

### A.6 kafka_operating_scenario

Inventory lines 9114-9170.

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
    - confluent-kafka (producer-only)
    - storage-blob
    - ibm-db2 (see ARCH-CONFLICT-001)
    conflicting_evidence: []
  processing_model: stateless_producer
  processing_model_rationale: request-driven publish after item create; no active consumer and no Kafka-backed state (topic D)
  regional_processing_model:
    value: multi_active
    evidence_status: approved_context
    repository_observation: no region awareness or active-role gating observed
  external_side_effects: unknown
  external_side_effects_basis: mutating HTTP calls and the Optiva publish carry no idempotency key; downstream idempotency is not determinable from the repository (topic D, EG-D-007)
  kafka_backed_state: none
  selected_assessment_state: target
  source_state:
    scenario: active_standby
    regional_processing_model: single_active
    reporting_label: current
  architecture_confirmation_required: false
  architecture_confirmation_basis: KAFKA-SCENARIO-006 sets architecture_confirmation_required false and the declaration is approved context
  conditional_assumptions: []
  unresolved_infrastructure_facts:
  - deployed regional Kafka cluster topology
  - Cluster Linking or approved topic mirroring state
  - consumer offset translation and checkpoint state
  - regional bootstrap server values (BOOTSTRAP_SERVER per deployment)
  - deployed Atlas zones, shards, electable nodes and quorum
  architecture_conflict_refs:
  - ARCH-CONFLICT-001
  evidence_refs:
  - EV-A-026
  - EV-A-022
  - EV-A-023
  - EV-A-027
  - EV-A-150
  - EV-A-195
  - EV-D-019
  - EV-D-022
  - EV-D-015
```

### A.7 atlas_kafka_scenario

Inventory lines 9176-9332.

```yaml
atlas_kafka_scenario:
  policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
  policy_version: 1.0.0
  context_version: 1.0.0
  source_provider: atlas
  source_deployment_model: replica_set
  target_provider: atlas
  target_deployment_model: global_cluster
  target_contract:
    contract_status: approved
    approval_reference: application-context/designs/Atlas-design.md#contract
    zones:
    - zone_id: westus2-zone
      highest_priority_region: westus2
      electable_regions:
      - westus
      - eastus
    - zone_id: westus-zone
      highest_priority_region: westus
      electable_regions:
      - westus2
      - eastus
    single_primary_per_shard: true
    unrestricted_multi_primary_per_record: false
    evidence: EV-A-025
  source_contract:
    contract_status: current_baseline
    note: description is template instruction text; source contract remains unresolved and is not filled from the target
    evidence: EV-A-024
  contract_references:
    atlas_design:
      approval_reference: application-context/designs/Atlas-design.md#contract
      zones_and_ownership:
      - EV-A-058
      - EV-A-059
      - EV-A-060
      shard_keys_and_uniqueness:
      - EV-A-061
      - EV-A-062
      - EV-A-063
      consistency:
      - EV-A-065
      - EV-A-066
      - EV-A-067
      election_partition_readiness_recovery:
      - EV-A-068
      - EV-A-069
      - EV-A-070
    processing_design:
      approval_reference: application-context/designs/Processing-design.md#contract
      identity:
      - EV-A-088
      - EV-A-089
      deduplication:
      - EV-A-090
      completion_and_recovery:
      - EV-A-091
      - EV-A-093
      - EV-A-095
      - EV-A-097
    kafka_design:
      approval_reference: application-context/designs/Kafka-design.md#contract
      topic_ownership:
      - EV-A-075
      mirroring_and_replication:
      - EV-A-076
      - EV-A-079
      offset_recovery:
      - EV-A-082
      producer_completion:
      - EV-A-081
    context_mirroring_contract: EV-A-029
  kafka_scenario: independent_regional_active_active
  kafka_rule_id: KAFKA-SCENARIO-006
  scope_bindings:
    mongodb: in_scope
    confluent-kafka: in_scope
  provider_scope_binding_refs:
  - MDB-INT-001
  - MDB-INT-002
  - MDB-INT-003
  joint_scope_gate: both mongodb and confluent-kafka in_scope (gate satisfied for scope only)
  resolution_status: consistent
  validator_result: tools/validate_atlas_kafka_scenario.py exit 0, resolution_status consistent, unresolved_inputs []
  unresolved_inputs: []
  architecture_confirmation_required: false
  deployed_topology_verified: false
  approval_authenticity_verified: false
  production_integration_verified: false
  joint_repository_facts:
  - contract_item: operation_identity
    repository_status: not_observed
    evidence:
    - EV-D-021
    - EV-D-036
  - contract_item: event_identity
    repository_status: not_observed
    evidence:
    - EV-D-019
  - contract_item: deduplication
    repository_status: not_observed
    evidence:
    - EV-D-036
    - EV-D-037
  - contract_item: database_kafka_completion
    repository_status: observed_for_producer; not_applicable_to_active_consumers
    evidence:
    - EV-D-019
    - EV-D-020
    - EV-D-022
    - EV-D-035
  - contract_item: additional_effects_scope
    repository_status: observed
    evidence:
    - EV-D-019
    - EV-D-048
    - EV-D-059
  - contract_item: topic_ownership
    repository_status: configuration_binding_only
    evidence:
    - EV-D-007
    - EV-D-018
  - contract_item: replication_direction
    repository_status: not_applicable_to_repository
    evidence: []
  - contract_item: loop_prevention
    repository_status: not_applicable_to_active_code
    evidence:
    - EV-D-038
    - EV-D-022
  - contract_item: offset_recovery
    repository_status: not_applicable_to_active_code
    evidence:
    - EV-D-030
    - EV-D-031
  - contract_item: ordering_and_key
    repository_status: observed
    evidence:
    - EV-D-019
    - EV-D-027
  - contract_item: producer_completion
    repository_status: observed
    evidence:
    - EV-D-015
    - EV-D-019
  - contract_item: consumer_topic_binding
    repository_status: not_applicable_to_active_code
    evidence:
    - EV-D-034
  joint_repository_facts_summary: No event identifier or operation identifier, null record key on the Optiva publish, fire-and-forget @Async publish after item create, no outbox, no deduplication receipt (topic D; factual only)
  side_effects_ref: external_side_effects_catalog (SE-D-01..SE-D-12)
  conflicts:
  - ARCH-CONFLICT-001 (IBM Db2 dependency relationship; does not change the Atlas/Kafka pairing)
  evidence_refs:
  - EV-A-195
  - EV-A-025
  - EV-A-029
```

### A.8 mongodb_scope_bindings

Inventory lines 8132-8187.

```yaml
mongodb_scope_bindings:
- integration_id: MDB-INT-001
  standard_id: SPRINGBOOT-MONGODB
  client_bean: mongoClient / mongoTemplate (@Primary)
  database_name_key: mongodb.primary.name (${MONGODB_NAME})
  api_variant: native_mongodb
  api_variant_source: approved_context dependency_variants.mongodb.target.provider=atlas
  observed_variant: unknown
  observed_provider_evidence: no URI scheme or host in repository; Atlas Search $search stages used (EV-C-077)
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: authoritative item draft (transient*), live item (itemoverview, corporate, itemdistribution, sellingattributes, compliance, hierarchy), workflow, audit, reference/master data and coordination state
  evidence_refs:
  - EV-C-001
  - EV-C-003
  - EV-C-004
  - EV-C-011
  - EV-C-077
- integration_id: MDB-INT-002
  standard_id: SPRINGBOOT-MONGODB
  client_bean: mongoClientSecondary / mongoTemplateSecondary; togglz MongoStateRepository
  database_name_key: mongodb.secondary.name (${MONGODB_NAME_SECONDARY})
  api_variant: native_mongodb
  api_variant_source: approved_context (same MONGODB_HOST as MDB-INT-001)
  observed_variant: unknown
  observed_provider_evidence: same host and URL prefix placeholders as MDB-INT-001
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: 'configuration and audit state: schema validation documents (read per request), togglz feature state, togglz audit log'
  evidence_refs:
  - EV-C-007
  - EV-C-009
  - EV-C-010
  - EV-C-012
  - EV-C-081
  - EV-C-082
  - EV-C-083
- integration_id: MDB-INT-003
  standard_id: SPRINGBOOT-MONGODB
  client_bean: LiquibaseConfig.database (MongoLiquibaseDatabase)
  database_name_key: mongodb.name (no YAML key; environment lookup)
  api_variant: native_mongodb
  api_variant_source: approved_context (urlPrefix shared with MDB-INT-001)
  observed_variant: unknown
  observed_provider_evidence: connection string built from mongodb.primary.urlPrefix and mongodb.host
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: schema-migration connection opened at startup; changelog has no active changeSets and the update trigger is commented out
  evidence_refs:
  - EV-C-014
  - EV-C-015
  - EV-C-016
  - EV-C-017
```

### A.9 cosmos_mongodb_variant_resolution_status

Inventory lines 9106-9108.

```yaml
cosmos_mongodb_variant_resolution_status: not_applicable
cosmos_mongodb_variant_resolution_basis: native_mongodb (Atlas) per approved context; no Cosmos hostnames, ports or SDK observed (topic C scan); Cosmos DB for MongoDB production use is not confirmed, so the cosmos_mongodb_variant_resolution object is not emitted
cosmos_mongodb_variant_policy: grounding/governance/cosmos-mongodb-variant-policy.yml
```

### A.10 resiliency_qualification_inputs

Inventory lines 3789-3930.

```yaml
resiliency_qualification_inputs:
  policy_id: RESILIENCY-FINDING-QUALIFICATION
  policy_version: 1.1.0
  policy_path: grounding/governance/resiliency-finding-qualification-policy.yml
  step_1_obligation: inventory applicable target architecture elements and credible failure scenarios needed by Step 2; no classification in Step 1
  obligation_source: EV-A-183
  policy_evidence:
  - EV-A-178
  - EV-A-180
  policy_has_no_phase_specific_section: true
  approved_resiliency_domains_evidence: EV-A-181
  policy_observation:
    duplicate_top_level_key: purpose
    evidence: EV-A-179
  target_architecture_elements:
  - id: TAE-A-001
    element: AKS multi-region active-active application deployment (target regions westus2 and westus, same artifact)
    source: approved context
    evidence:
    - EV-A-020
    - EV-A-021
  - id: TAE-A-002
    element: JVM runtime on AKS with required container awareness, bounded heap strategy, graceful shutdown, readiness withdrawal, runtime observability
    source: approved context
    evidence:
    - EV-A-018
  - id: TAE-A-003
    element: MongoDB Atlas Global Cluster with zones westus2-zone and westus-zone, one writable primary per shard, owningRegion record ownership
    source: approved context and Atlas design
    evidence:
    - EV-A-025
    - EV-A-060
    - EV-A-058
  - id: TAE-A-004
    element: MongoDB driver topology discovery connectivity that recovers without process restart
    source: approved context and Atlas design
    evidence:
    - EV-A-028
    - EV-A-070
  - id: TAE-A-005
    element: Independent regional Kafka clusters with local region affinity and multi-active processing
    source: approved context and Kafka design
    evidence:
    - EV-A-026
    - EV-A-029
    - EV-A-074
  - id: TAE-A-006
    element: Kafka topic mirroring (cluster linking or approved replication platform) with origin topics per region and offset translation
    source: approved context and Kafka design
    evidence:
    - EV-A-029
    - EV-A-076
    - EV-A-082
  - id: TAE-A-007
    element: Processing receipt and Atlas transaction completion contract (operation identity, deduplication, offset completion)
    source: Processing design
    evidence:
    - EV-A-090
    - EV-A-091
    - EV-A-093
  - id: TAE-A-008
    element: Azure Blob Storage dependency (in scope, required)
    source: approved context
    evidence:
    - EV-A-042
    - EV-A-049
  - id: TAE-A-009
    element: Azure API Management mediated outbound calls (in scope, required platform capability)
    source: approved context
    evidence:
    - EV-A-032
    - EV-A-050
  - id: TAE-A-010
    element: AKS platform runtime (aks-istio in scope; Istio not evidenced)
    source: approved context
    evidence:
    - EV-A-031
    - EV-A-018
  credible_failure_scenarios:
  - id: CFS-A-001
    scenario: Loss of one active application region (westus2 or westus) while the other remains active
    basis: target deployment and Atlas election/partition contract
    evidence:
    - EV-A-020
    - EV-A-068
  - id: CFS-A-002
    scenario: Zone primary election or loss of zone quorum pauses writes for records owned by that zone
    basis: Atlas design
    evidence:
    - EV-A-068
    - EV-A-069
  - id: CFS-A-003
    scenario: Cross-zone lookup without owningRegion cannot reach every zone (result unknown, not 'not found')
    basis: Atlas design
    evidence:
    - EV-A-064
  - id: CFS-A-004
    scenario: Majority write timeout or unknown commit result with ambiguous outcome
    basis: Atlas and Processing designs
    evidence:
    - EV-A-065
    - EV-A-095
  - id: CFS-A-005
    scenario: Loss of a regional Kafka cluster with recovery through checkpoint and offset translation (duplicates expected)
    basis: Kafka design and connectivity contract
    evidence:
    - EV-A-082
    - EV-A-029
  - id: CFS-A-006
    scenario: Kafka topic mirroring absent or unavailable at failover
    basis: qualification policy qualifying_failure_scenarios kafka_topic_mirroring_absent; connectivity failover_requires_topic_availability
    evidence:
    - EV-A-182
    - EV-A-029
  - id: CFS-A-007
    scenario: The same event processed in both regions concurrently
    basis: Processing design
    evidence:
    - EV-A-092
  - id: CFS-A-008
    scenario: Deterministically failing (poison) event after bounded retries
    basis: Processing design
    evidence:
    - EV-A-096
  - id: CFS-A-009
    scenario: Producer send not acknowledged by the broker (acks=all completion)
    basis: Kafka design
    evidence:
    - EV-A-081
  - id: CFS-A-010
    scenario: Pod termination or rolling restart on AKS (graceful shutdown and readiness withdrawal capabilities required)
    basis: approved context runtime expectations
    evidence:
    - EV-A-018
  - id: CFS-A-011
    scenario: Latency or unavailability of APIM-mediated HTTP dependencies or Blob Storage
    basis: approved context scope entries; dependency_isolation is an approved domain
    evidence:
    - EV-A-032
    - EV-A-042
    - EV-A-181
  classification_performed: false
```

### A.11 dependency_standards_to_load

Inventory lines 16819-16900.

```yaml
dependency_standards_to_load:
- id: mongodb
  grounding_file: grounding/dependencies/springboot-mongodb.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: MongoClient and MongoTemplate beans, Mongo repositories (topic C) (EV-C-001, EV-C-003, EV-C-004, EV-C-009, EV-C-062)
  evidence_refs:
  - EV-C-001
  - EV-C-003
  - EV-C-004
  - EV-C-009
  - EV-C-062
- id: storage-blob
  grounding_file: grounding/dependencies/springboot-storage-blob.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: BlobServiceClientBuilder constructions and Blob client calls (topic F) (EV-F-001, EV-F-005, EV-F-006, EV-F-007)
  evidence_refs:
  - EV-F-001
  - EV-F-005
  - EV-F-006
  - EV-F-007
- id: apim
  grounding_file: grounding/dependencies/springboot-apim.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: DCATUtil.passInfoToDCAT PUT with Ocp-Apim-Subscription-Key and APIM bearer token (topic E) (EV-E-083, EV-E-084, EV-E-085, EV-E-086)
  evidence_refs:
  - EV-E-083
  - EV-E-084
  - EV-E-085
  - EV-E-086
- id: http-client
  grounding_file: grounding/dependencies/springboot-http-client.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: WebClient and RestTemplate bean and per-call constructions with outbound calls (topic E) (EV-E-040, EV-E-041, EV-E-053, EV-E-054, EV-E-056)
  evidence_refs:
  - EV-E-040
  - EV-E-041
  - EV-E-053
  - EV-E-054
  - EV-E-056
- id: confluent-kafka
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: KafkaPublishConfig producer factory and KafkaTemplate used by KafkaPublishService.sendMessage (topic D) (EV-D-013, EV-D-015, EV-D-016, EV-D-019, EV-D-020)
  evidence_refs:
  - EV-D-013
  - EV-D-015
  - EV-D-016
  - EV-D-019
  - EV-D-020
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
  evidence: 'application-context/application-architecture-context.yml runtime_expectations.jvm-runtime execution_platform: aks (EV-A-018); platform_capability_expectations.aks-istio optional (EV-A-050)'
  integration_status: unconfirmed_in_repository
- id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: Gradle Spring Boot 3.3.4 build with Java 17 and a single @SpringBootApplication (topic B) (EV-B-001, EV-B-002, EV-B-019, EV-A-215)
  evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-019
  - EV-A-215
```

### A.12 baseline_standards

Inventory lines 16904-16907.

```yaml
baseline_standards:
- id: springboot-aks-active-active-master
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  load_basis: baseline master standard for every Spring Boot active-active assessment
```

### A.13 assessment_domain_standards_to_load

Inventory lines 16911-16911.

```yaml
assessment_domain_standards_to_load: []
```

### A.14 dependency_standard_gaps

Inventory lines 16917-17025.

```yaml
dependency_standard_gaps:
- id: ibm-db2
  evidence:
  - EV-C-019
  - EV-C-020
  - EV-C-032
  - EV-C-033
  - EV-C-034
  - EV-C-035
  - EV-A-204
  - EV-A-220
  - EV-A-223
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  basis: Db2DatasourceConfig HikariDataSource and db2TransactionManager beans; NamedParameterJdbcTemplate INSERT and UPDATE statements on SIMS tables; @Transactional on the Db2 manager (topic C); registry token scan finds 0 occurrences of db2, ibm or jcc
  architecture_conflict_ref: ARCH-CONFLICT-001
- id: togglz-mongodb-feature-flags
  evidence:
  - EV-C-012
  - EV-B-151
  - EV-G-042
  - EV-G-047
  - EV-A-206
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  basis: MongoStateRepository on the secondary Mongo client stores feature state; FeatureManager injected in 97 files; JwtTokenFilter calls featureManager.isActive on the inbound request path (topic G); registry token scan finds 0 occurrences of togglz
- id: liquibase-mongodb
  evidence:
  - EV-C-014
  - EV-C-015
  - EV-C-016
  - EV-F-081
  - EV-A-207
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  basis: LiquibaseConfig opens a Mongo connection at bean creation outside the test profile although the changelog has no active changeSets and the update trigger is commented out; registry token scan finds 0 occurrences of liquibase
- id: graphql
  evidence:
  - EV-E-031
  - EV-E-032
  - EV-B-033
  - EV-E-003
  - EV-A-209
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  basis: ItemDetailV3GraphQLController (@QueryMapping) is bound to the schema query field itemDetailV3GraphQL with a RuntimeWiringConfigurer; inbound API framework in production use; registry token scan finds 0 occurrences of graphql
dependency_standard_gap_decisions:
- candidate: contentone-sdk
  decision: no_gap_recorded
  basis: Only com.oneworldsync.contentone.model types are imported by gdsn DTO classes; no SDK client (api/auth packages) is invoked from main code; 1WorldSync HTTP calls go through the WebClient bean (topic E CL-E-001)
  evidence:
  - EV-B-163
  - EV-A-242
- candidate: spring-mail-smtp
  decision: no_gap_recorded
  basis: 0 JavaMailSender or MimeMessage usages; spring.mail keys commented out; declared_only (topic B)
  evidence:
  - EV-B-066
  - EV-A-203
registry_token_scan:
  method: case-insensitive count of tokens in dependency-standard-registry.yml
  counts:
    db2: 0
    ibm: 0
    jcc: 0
    graphql: 0
    mail: 0
    smtp: 0
    togglz: 0
    liquibase: 0
    contentone: 0
    jpa: 0
    hibernate: 0
    h2: 0
    otel: 0
    opentelemetry: 0
    pyroscope: 0
    prometheus: 0
    security: 0
    oauth2: 0
grounding_dependencies_directory:
- angular-rxjs.md
- cicd-pipeline-resiliency.md
- container-build-resiliency.md
- frontend-ssr-server.md
- frontend-web-client.md
- helm-kustomize-resiliency.md
- jvm-runtime-resiliency.md
- kubernetes-deployment-resiliency.md
- react-ui.md
- springboot-aks-istio.md
- springboot-apim.md
- springboot-appgateway-glb.md
- springboot-azure-function.md
- springboot-azure-managed-redis.md
- springboot-azure-sql.md
- springboot-confluent-kafka.md
- springboot-cosmosdb.md
- springboot-dse-cassandra.md
- springboot-eventhubs.md
- springboot-http-client.md
- springboot-keyvault.md
- springboot-mongodb.md
- springboot-postgresql.md
- springboot-storage-blob.md
```

### A.15 shared_service_assessment_scope_summary

Inventory lines 14810-14881.

```yaml
shared_service_assessment_scope_summary:
  contract_version: 1.0.0
  default_scope: in_scope
  service_entry_count: 16
  categories:
    in_scope:
    - aks-istio
    - apim
    - appgateway-glb
    - storage-blob
    - mongodb
    - confluent-kafka
    out_of_scope:
    - azure-functions
    - azure-managed-redis
    - azure-sql
    - cosmosdb
    - dse-cassandra
    - eventhubs
    - keyvault
    - postgresql
    informational_only: []
    architecture_only: []
    blocked_noncanonical_key:
    - databricks
    - elasticsearch
  counts:
    in_scope: 6
    out_of_scope: 8
    informational_only: 0
    architecture_only: 0
    blocked_noncanonical_key: 2
  atlas_kafka_joint_scope:
    required_in_scope_services:
    - mongodb
    - confluent-kafka
    both_in_scope: true
    evidence:
    - EV-A-140
    - EV-A-045
    - EV-A-046
  registry_standards_without_scope_entry:
    ids:
    - http-client
    - jvm-runtime
    - frontend-web-client
    - angular-rxjs
    - react-ui
    - frontend-ssr-server
    behavior: standards that declare no shared service pass the scope gate; for a shared-service key absent from services, default_behavior.missing_service_entry gives in_scope with scope_source default_scope
    evidence:
    - EV-A-138
    - EV-A-130
  validation:
    context_root_valid: passed
    scope_values_valid: passed
    service_keys_canonical: failed
    required_fields_present: passed
  validation_pending_downstream:
  - non_in_scope_services_not_control_evaluated
  - non_in_scope_services_not_prioritized
  - scope_summary_reconciles
  render_scope_summary: true
  schema:
    path: grounding/governance/shared-service-assessment-scope-schema.yml
    schema_id: SHARED-SERVICE-ASSESSMENT-SCOPE
    scope_definitions_evidence: EV-A-134
    handoff_rules_evidence: EV-A-139
    evidence: EV-A-132
  evidence:
  - EV-A-030
  - EV-A-047
```

### A.16 health_probe_external_evidence_gap

Inventory lines 6189-6199.

```yaml
health_probe_external_evidence_gap:
  gap_ref: EG-G-001
  subject: Deployed probe configuration
  detail: Kubernetes or Helm liveness, readiness, and startup probe paths, ports, periods, thresholds, terminationGracePeriodSeconds, and preStop are externally owned; deployment_configuration is disabled. No deployed state is inferred.
  affects:
  - probe path wiring
  - startup budget
  - drain budget versus 600 s executor wait and 30 s phase default
  owner: external platform
  assessment_scope_basis: deployment_configuration disabled; deployed_infrastructure disabled
  step2_handling: probe-wiring, startup-budget and drain-budget aspects that depend on deployed configuration remain not_assessed with this evidence gap
```

### A.17 external_configuration_resolution (summary)

Summary of selected fields; the full record is at inventory lines 11273-13245.

```yaml
external_configuration_resolution_summary:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  config_client_detected: false
  sources: []
  key_counts_by_provenance:
    repo_owned: 88
    config_server_local_equivalent: 0
    unresolved: 74
  conflicts: []
  inventory_exceptions: []
```
