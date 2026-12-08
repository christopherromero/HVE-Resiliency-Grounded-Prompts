---
applyTo: '.copilot-tracking/changes/2026-11-19/ocrr-refund-qualification-remediation-plan-changes.md'
---
<!-- markdownlint-disable-file -->
# Authoritative Remediation Plan: ocrr-refund-qualification (Step 3A)

> **Plan version 1.1 (Human SME amended, 2026-12-01).** This version supersedes plan version 1.0 (sha256 `d65080cf7bb981017f0c0179062b5382a2d1f466eee06ad6cd97d7e6a928cff1`, preserved unchanged at `.copilot-tracking/plans/2026-11-19/superseded/ocrr-refund-qualification-remediation-plan-v1.0.md`). Amendments AMEND-2026-12-01-001 to AMEND-2026-12-01-004 record the Human SME review of the Step 3B report that produced `.copilot-tracking/plans/reports/12-01-2026-ocrr-refund-qualification-code-level-resiliency-assessment-final.md`: CHANGE-AA-007 P1 to P0, CHANGE-AA-006 P1 to P2, F-008, F-009, F-010 and F-012 rejected, and revised implementation content for CHANGE-AA-001 to CHANGE-AA-007 and CHANGE-AA-011. No classification changed. Where a change or target carries an `sme_amendment` record, that record is authoritative over the pre-amendment content retained beside it for history. See [Human SME Plan Amendment](#human-sme-plan-amendment-amend-2026-12-01) and section 12.

Implementation-ready, governed remediation plan for the 12 verified Step 2 findings of the `ocrr-refund-qualification` microservice (Spring Boot 3.5.3 WebFlux, R2DBC Azure SQL, Spring Cloud Config client). Approved target: active-standby, single active region (westus2 primary, westus disaster recovery), Azure SQL through one failover-group read-write listener, no Kafka. Every code and configuration block in this plan is labeled `Illustrative proposal only.`; Step 4 validates the repository and applies the final changes. No source, configuration, test, inventory or review file was modified by this phase.

## 1. Planning Metadata

```yaml
planning:
  schema_version: '2.0'
  phase: remediation_planning
  phase_order: 03A
  artifact_role: authoritative_remediation_plan
  assessment_run_id: ocrr-refund-qualification-2026-11-19-001
  run_date: '2026-11-19'
  task_slug: ocrr-refund-qualification
  plan_slug: ocrr-refund-qualification-remediation-plan
  generated_at: '2026-11-19T18:30:00-08:00'
  inventory_artifact: .copilot-tracking/research/2026-11-19/ocrr-refund-qualification-research.md
  inventory_sha256: b32dd3e08e68c354da95de54df6b1347e9b30951e70e56f767e2a841703952c3
  review_artifact: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md
  review_sha256: 2a96f71ad0d96e1e1d3f05bd867830c3ef2e1085053d419a4e1dce29311c3a71
  plan_artifact: .copilot-tracking/plans/2026-11-19/ocrr-refund-qualification-remediation-plan.instructions.md
  handoff_artifact: .copilot-tracking/plans/handoffs/03A-planning-summary.yml
  planning_log: .copilot-tracking/plans/logs/2026-11-19/ocrr-refund-qualification-remediation-plan-log.md
  non_authoritative_inputs_read:
  - path: .copilot-tracking/reviews/handoffs/02-assessment-summary.yml
    sha256: 30fb03ab8e68bd4b8266c6087d7970ddcf91020f635d649b7ffa3077209d74b2
    role: step2_handoff_index_only
  - path: .copilot-tracking/research/handoffs/01-inventory-summary.yml
    sha256: fd3a8bb073ace53c28867b0772c6919531e7fa4cc38ab5b4308a2ab70125eeee
    role: step1_handoff_not_used_for_decisions
  governing_prompt: prompts/03A-create-authoritative-remediation-plan.prompt.md
  wrapper_prompt: .github/prompts/03a-plan.prompt.md
  repository_governance: .github/copilot-instructions.md
  planner_agent: task-planner
  model_policy: Claude Opus 5.5 (copilot) for this step and the plan-validation subagent; no researcher subagent was invoked (prohibited in Step 3A).
  repository_reinventoried: false
  controls_reassessed: false
  new_findings_created: false
  source_code_modified: false
  infrastructure_remediation_added: false
  pcf_remediation_added: false
  illustrative_code_included: true
  prioritization_policy:
    path: grounding/governance/remediation-prioritization.md
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    lifecycle_status: proposed
    sha256: 8805b3c17f2cdbc83e3a766c584980074ec3391c289389667040ba385a0ab4e1
  approved_libraries:
    path: grounding/governance/approved-libraries.yml
    lifecycle_status: approved
    sha256: d0a7e70063d8f0e4e4fbe448bc91bcf10f87a1eaa162b028217a2d431ba41d51
    approved_capabilities:
      resiliency_library: resilience4j
      resiliency_capabilities:
      - circuit_breaker
      - retry
      - bulkhead
      - time_limiter
      metrics: micrometer
      tracing: open_telemetry
      integration_testing: testcontainers
      api_mocking: wiremock
    version_source: not_specified
  qualification_policy:
    path: grounding/governance/resiliency-finding-qualification-policy.yml
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
  grounding_read:
  - grounding/master/springboot-aks-active-active-master.md
  - grounding/dependencies/springboot-azure-sql.md
  - grounding/dependencies/jvm-runtime-resiliency.md
  - grounding/dependencies/springboot-aks-istio.md
  - grounding/exclusions/pcf-code-assessment-exclusion.md
  - grounding/governance/external-configuration-resolution-policy.yml
  - grounding/governance/phase-handoff-schema.yml
  standards_from_inventory:
  - springboot-aks-active-active-master (always_loaded_master, full)
  - azure-sql (production_dependency, full)
  - jvm-runtime (production_dependency, full)
  - aks-istio (approved_target_platform_capability, repository_verifiable_controls_only)
  - pcf-code-assessment-exclusion (suppress_all)
  assessment_snapshot:
    type: workspace_snapshot
    identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
    provenance: workspace_generated
    git_commit_sha: not_applicable
    dirty_worktree: not_applicable
    captured_at: '2026-11-19T13:02:19-08:00'
    limitations:
    - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
    - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
  source_fingerprint_handling: Every Step 2 evidence record is preserved verbatim (repository path, symbol, exact CRLF-preserving excerpt, excerpt sha256, file sha256, snapshot, advisory line range). Targets anchored only in the Step 1 inventory carry source_fingerprint evidence_not_available. Line numbers are advisory everywhere (line_numbers_authoritative false).
  git_metadata: No Git repository exists; the workspace_snapshot identity is used and no commit SHA is required or invented. Missing Git is not targeted-discovery justification.
  assessment_scope:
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
    targets_in_disabled_domains: 0
  user_emphasis: 'Health checks and probes: bounded non-blocking R2DBC health check, explicit liveness/readiness group configuration where governance supports it, externally owned probe and termination values kept as evidence gaps, and tests that prove the health behavior (see section 2 Health and Probe Coverage).'
  user_decisions:
  - id: UD-3A-001
    ref: AF-003
    decided_by: application owner (user), recorded by the orchestrator
    decided_at: '2026-11-19'
    decision: Keep today's silent default-cohort behavior during a database failure, but make it observable (for example a metric counter and a structured warning log that identifies the fallback). Do not plan a change that fails the request or alters the eligibility decision or response shape for F-002.
    provenance: User instruction for the Step 3A invocation on 2026-11-19 (orchestrator record of the AF-003 product decision).
  plan_interpretations:
  - id: PLAN-INTERP-001
    subject: Library resolution scope
    interpretation: approved-libraries.yml governs adding a resiliency, observability or testing library. Platform libraries the application already uses as its programming model (Spring, Reactor operators such as timeout and retryWhen, R2DBC SPI and r2dbc-pool settings, Caffeine) are not governed library selections; their targets record library_resolution applicability not_applicable. Micrometer and Testcontainers are recorded as approved selections; Spring Retry is not approved and stays targeted discovery.
  - id: PLAN-INTERP-002
    subject: Unset settings
    interpretation: No numeric value is invented. Every new setting is a deployment value; while unset, the code keeps today's behavior (existing repository constants or framework defaults, which are named where they are restated). Explicitly configured values are validated where an inconsistency would break a guarantee.
  - id: PLAN-INTERP-003
    subject: Repository-local health and logging configuration versus Config Server keys
    interpretation: management.* and logging.* keys are not delivered by any supplied mirror (CFG-SRC-001 local_equivalent none). Repository application.yml values are effective only while the Config Server delivers no value for the same keys (external-configuration-resolution-policy merge_semantics config_server_overrides_repo_local true). Targets that add such keys cite this precedence basis and do not close not_assessed controls; no mirror or server-side file is edited and no target is external_config_owned.
  - id: PLAN-INTERP-004
    subject: Change-level implementation_allowed
    interpretation: A change is implementation_allowed when at least one of its targets is; Step 4 implements only targets whose change_boundary.implementation_allowed is true.
    amended_by: AMEND-2026-12-01-004
    amended_interpretation: Step 4 implements only targets listed in the amended change-level implementation_allowed_scope.allowed_target_ids. A target-level sme_amendment record overrides the target's pre-amendment change_boundary.implementation_allowed and illustrative code; withdrawn targets are never implemented.
  - id: PLAN-INTERP-005
    subject: Human SME amendment precedence
    interpretation: 'Plan version 1.1 incorporates the Human SME decisions AMEND-2026-12-01-001 to AMEND-2026-12-01-004. For CHANGE-AA-001 to CHANGE-AA-007 and CHANGE-AA-011 the SME-approved illustrative code (rendered in the 2026-12-01 final report) supersedes the version 1.0 proposals and, where the SME chose them, replaces PLAN-INTERP-002 unset-keeps-today defaults with illustrative, environment-overridable defaults (ocrr.database.* deadlines and retry schedule, ocrr.database.pool.max-validation-time 2s, Config client retry 6 attempts from 1000 ms). These values remain examples, not approved production values; each environment can override them.'
  plan_version: '1.1'
  supersedes_plan_version: '1.0'
  superseded_plan_sha256: d65080cf7bb981017f0c0179062b5382a2d1f466eee06ad6cd97d7e6a928cff1
  superseded_plan_copy: .copilot-tracking/plans/2026-11-19/superseded/ocrr-refund-qualification-remediation-plan-v1.0.md
  amended_at: '2026-12-01'
  amendment_applied_at: '2026-12-07'
  amendment_count: 4
  amendment_ids:
  - AMEND-2026-12-01-001
  - AMEND-2026-12-01-002
  - AMEND-2026-12-01-003
  - AMEND-2026-12-01-004
  amendment_source: .copilot-tracking/plans/reports/12-01-2026-ocrr-refund-qualification-code-level-resiliency-assessment-final.md
  amendment_source_sha256: 6980a7e4a1f0228c4937d047c42e51b777678aa4bb2f9a18ab63aa64856d3755
  amendment_procedure: step3a-human-sme-amendment-instructions.md
  human_sme_amendments_applied: true
  classification_amendment_applied: false
  classification_amendments: []
  step2_review_amended: false
  step2_review_amendment_reason: No finding classification changed; priority, disposition and implementation-content amendments are Step 3A authority.
```

### Human SME Plan Amendment (AMEND-2026-12-01)

A Human SME reviewed the version 1.0 Step 3B report (`11-19-2026-ocrr-refund-qualification-code-level-resiliency-assessment.md`) and produced the final report `12-01-2026-ocrr-refund-qualification-code-level-resiliency-assessment-final.md`. The decisions below are recorded as controlled amendments. Finding, change, test, evidence and control IDs are unchanged; new target IDs are added only for new files or edit sites the SME introduced. The original calculated priorities, classifications and version 1.0 target content are preserved in the records below, in each change record, and in the superseded copy.

```yaml
plan_amendment:
  amendment_set_id: AMEND-2026-12-01
  amendment_version: '1.0'
  amendment_status: approved
  amended_at: '2026-12-01T00:00:00Z'
  amended_by: Human SME reviewer
  reviewer_role: Application or resiliency SME
  approved_by: Human SME reviewer
  approved_at: '2026-12-01'
  recorded_by: Step 3A amendment (GitHub Copilot), 2026-12-07, from the SME final report and the user's confirmation of the dispositions
  source_artifact:
    path: .copilot-tracking/plans/2026-11-19/ocrr-refund-qualification-remediation-plan.instructions.md
    plan_version_amended: '1.0'
    plan_sha256_before_amendment: d65080cf7bb981017f0c0179062b5382a2d1f466eee06ad6cd97d7e6a928cff1
    original_assessment_run_id: ocrr-refund-qualification-2026-11-19-001
  sme_decision_evidence:
    reviewed_report: .copilot-tracking/plans/reports/11-19-2026-ocrr-refund-qualification-code-level-resiliency-assessment.md
    reviewed_report_sha256: 07b622bb5cf44a25d069a4cbab2675f4a4fac5f518e6ca92bcb0684c0c193b92
    final_report: .copilot-tracking/plans/reports/12-01-2026-ocrr-refund-qualification-code-level-resiliency-assessment-final.md
    final_report_sha256: 6980a7e4a1f0228c4937d047c42e51b777678aa4bb2f9a18ab63aa64856d3755
    final_report_display_id_map:
      P0-001: F-007 / CHANGE-AA-007
      P1-001: F-001 / CHANGE-AA-001
      P1-002: F-002 / CHANGE-AA-002
      P1-003: F-004 / CHANGE-AA-004
      P1-004: F-005 / CHANGE-AA-005
      P2-001: F-006 / CHANGE-AA-006
      P2-002: F-003 / CHANGE-AA-003
      P2-003: F-011 / CHANGE-AA-011
    omitted_from_final_report: [F-008, F-009, F-010, F-012]
    disposition_confirmation: The final report omits F-008, F-009, F-010 and F-012 without a stated disposition; the user confirmed on 2026-12-07 that the SME disposition is rejected.
  amendments:
  - amendment_id: AMEND-2026-12-01-001
    amendment_type: priority_override
    finding_id: F-007
    change_id: CHANGE-AA-007
    classification_unchanged: resiliency
    original_priority: P1
    revised_priority: P0
    original_rule_id: P1-RCV-006
    override_type: human_sme_priority_override
    policy_basis: AA-REMEDIATION-PRIORITY 1.3.0 section 16 (human override); the SME rationale aligns with P0-AA-001 and P0-AA-003 under a worst-case assumption about the externally set CONFIG_SERVER_ENDPOINT.
    rationale: >-
      The application cannot start without the Config Server because the repository configures no database URL.
      Any pod that starts while the Config Server is unreachable, including standby pods scaled up for a failover,
      stays in a crash loop until it returns, and a region missing CONFIG_SERVER_ENDPOINT silently loads the
      development West US configuration. The endpoint value is set outside the repository, so the SME prioritized
      the worst case; every region must confirm the endpoint and Config Server availability during a regional failover.
    approved_by: Human SME reviewer
    approved_at: '2026-12-01'
  - amendment_id: AMEND-2026-12-01-002
    amendment_type: priority_override
    finding_id: F-006
    change_id: CHANGE-AA-006
    classification_unchanged: resiliency
    original_priority: P1
    revised_priority: P2
    original_rule_id: P1-RCV-005
    override_type: human_sme_priority_override
    policy_basis: AA-REMEDIATION-PRIORITY 1.3.0 section 16 (human override); no numbered P2 rule is claimed.
    rationale: >-
      Local validation already discards connections the database closes actively, so the pool recovers without a
      restart. Only half-open connections the pod has not yet seen close pass local validation, and each can fail
      about one request before the pool discards it. The residual impact is a short burst of failed requests per
      pod right after the listener moves, not an inability to recover.
    approved_by: Human SME reviewer
    approved_at: '2026-12-01'
  - amendment_id: AMEND-2026-12-01-003
    amendment_type: disposition
    disposition: rejected
    implementation_status: not_approved
    findings:
    - {finding_id: F-008, change_id: CHANGE-AA-008, classification: resiliency, original_priority: P2, original_rule_id: P2-ASSURE-001, original_wave: 2}
    - {finding_id: F-009, change_id: CHANGE-AA-009, classification: non_resiliency, original_priority: P2, original_rule_id: P2-NR-001, original_wave: 2}
    - {finding_id: F-010, change_id: CHANGE-AA-010, classification: non_resiliency, original_priority: P2, original_rule_id: P2-NR-001, original_wave: 3}
    - {finding_id: F-012, change_id: CHANGE-AA-012, classification: non_resiliency, original_priority: P3, original_rule_id: P3-NR-001, original_wave: 2}
    rationale: The SME removed these findings from the final assessment report; the user confirmed the disposition rejected. The Step 2 findings and their evidence stay valid and unchanged; only remediation is not approved. Their changes stay in this plan for history, are excluded from every implementation index and Step 4 selector, and their release gates, approvals (APR-3A-003) and open questions are withdrawn.
    step2_finding_status_changed: false
    approved_by: Human SME reviewer
    approved_at: '2026-12-01'
  - amendment_id: AMEND-2026-12-01-004
    amendment_type: implementation_content_revision
    change_ids: [CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-003, CHANGE-AA-004, CHANGE-AA-005, CHANGE-AA-006, CHANGE-AA-007, CHANGE-AA-011]
    summary:
    - 'CHANGE-AA-001: remove the custom r2dbcHealthIndicator bean so Spring Boot''s non-blocking R2DBC indicator reports r2dbc; DatabaseHealthProperties, DatabaseHealthIndicator and ocrr.health.database.timeout are withdrawn; probe groups unchanged; readiness-on-database stays gated (APR-3A-001) with three added preconditions.'
    - 'CHANGE-AA-002: counter only (no additional structured warning); MeterRegistry is a required injection.'
    - 'CHANGE-AA-003: invalid input answers 400 only through a new InvalidRequestException thrown by the three request checks (still gated APR-3A-002); the policy read composes the operation deadline of CHANGE-AA-004.'
    - 'CHANGE-AA-004: required, validated ocrr.database.* settings with illustrative defaults (5s, 5s, 2 retries, 500ms); the operation deadline moves inside the channel and policy service reads, so the controller and warm-up edits are withdrawn; cohort endpoint deadline stays gated (APR-3A-004).'
    - 'CHANGE-AA-005: the cause chain uses commons-lang3 ExceptionUtils.getThrowableList instead of a private helper.'
    - 'CHANGE-AA-006: validation query without an explicit ValidationDepth, inline pool configuration, illustrative max-validation-time 2s.'
    - 'CHANGE-AA-007: Spring Retry and Spring AOP approved for Config client bootstrap retry with illustrative retry values (resolves DISC-3A-001); request-timeout keys withdrawn.'
    - 'CHANGE-AA-011: the committed-credentials build test is withdrawn.'
    approval_gates_changed:
    - DISC-3A-001 resolved by the SME (Spring Retry approved for Config client bootstrap retry only).
    - APR-3A-003 withdrawn together with rejected CHANGE-AA-008.
    - APR-3A-001, APR-3A-002 and APR-3A-004 unchanged and still required.
    business_logic_gates_changed: false
    security_and_privacy_gates_changed: false
    approved_by: Human SME reviewer
    approved_at: '2026-12-01'
    illustrative_code_verification: The amended illustrative code and the tests revised to follow it were not compiled during the amendment (no repository source or scratch build is available in this workspace); Step 4 validates and compiles them against the repository.
implementation_authority:
  authoritative_plan_version: '1.1'
  superseded_plan_versions:
  - '1.0'
  step_4_must_use:
    plan_path: .copilot-tracking/plans/2026-11-19/ocrr-refund-qualification-remediation-plan.instructions.md
    plan_version: '1.1'
  step_4_must_not_use:
  - superseded plan copies (.copilot-tracking/plans/2026-11-19/superseded/, .copilot/prompt3a-Enhancements/)
  - Step 3B report priorities or code (11-19-2026 report and the 12-01-2026 final report)
  - pre-amendment handoff summaries (03A-planning-summary-v1.0.yml, 03B-report-summary.yml)
  - SME review comments not incorporated into this plan
```

### Preserved Step 1 and Step 2 Records

Copied verbatim from the Step 2 review's preserved Step 1 records (no recalculation).

```yaml
assessment_snapshot:
  type: workspace_snapshot
  identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
  provenance: workspace_generated
  git_commit_sha: not_applicable
  dirty_worktree: not_applicable
  captured_at: '2026-11-19T13:02:19-08:00'
  file_count: 72
  identifier_method: SHA256 over UTF-8 lines '<repository-relative path>\t<lowercase sha256>\n' for every file under source/, sorted by path (no exclusions applied because target/, build/, .gradle/, .git/ and IDE folders are absent).
  limitations:
  - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
  - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
```
```yaml
assessment_scope_resolution:
  context_path: application-context/assessment-scope-context.yml
  schema_path: grounding/governance/assessment-scope-schema.yml
  context_status: valid
  schema_status: valid
  defaults_used: false
  context_identity:
    document_type: assessment_scope_context
    context_id: default-assessment-scope
    context_version: 1.1.0
    schema_version: 1.1.0
    lifecycle_status: active
  schema_identity:
    document_type: assessment_scope_schema
    schema_id: ASSESSMENT-SCOPE-CONTEXT
    schema_version: 1.1.0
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
  scope_rules:
    repository_owned_only: true
    externally_owned_assets: evidence_gap_only
    unknown_ownership_behavior: not_assessed
    deployed_infrastructure_findings_allowed: false
    pcf_findings_allowed: false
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
  external_configuration_sources_declared:
  - CFG-SRC-001
  validation_errors: []
  validation_notes:
  - Every domain value is an allowed value of the schema allowed_domains block.
  - testing_output.mode hidden is an allowed testing output mode; all testing_output flags are booleans.
  - finding_selection.mode all_priorities with unique allowed priorities P0-P3.
  - external_configuration_sources item CFG-SRC-001 matches the schema item contract (source_id pattern, type spring_cloud_config_server, activation_mode detected_config_client with detected_via, application_name, profiles list, server_availability unavailable, local_equivalent.status none).
  - No example, base, or sample schema was used; examples/assessment-scope-schema-base.yml was not read.
```
```yaml
azure_sql_operating_context:
  shared_service_operating_model:
    source: active_standby
    target: active_standby
    contract_version: 1.1.0
    context_lines: 139-148
  connectivity_contract:
    source:
      connectivity_model: regional_server_endpoint
      lifecycle_status: current
    target:
      connectivity_model: failover_group_listener
      read_write_listener_required: true
      direct_regional_server_endpoint_prohibited: true
      application_must_use_listener_for:
      - r2dbc
      read_only_listener:
        allowed: true
        requires_explicit_read_only_workload: true
      expected_application_behavior:
        reconnect_without_redeploy: true
        reconnect_without_connection_string_change: true
        recover_without_process_restart: true
      external_evidence_required:
      - approved failover group listener DNS name
      - database membership in the failover group
      - failover policy and operational ownership
    context_lines: 255-282
  repository_observation: Endpoint selection is a single externally supplied db.url (no region-aware code); the production value is unresolved (CFG-SRC-001).
  deployed_failover_group_verified: false
```
```yaml
external_configuration_resolution:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  config_client_detected: true
  detection_evidence:
  - signal: 'build: spring-cloud-starter-config'
    file: source/pom.xml
    key: org.springframework.cloud:spring-cloud-starter-config 4.1.1
    start_line: 125
    end_line: 129
    evidence: EV-A-025
  - signal: 'build: spring-cloud-starter-bootstrap (enables bootstrap.yml)'
    file: source/pom.xml
    key: org.springframework.cloud:spring-cloud-starter-bootstrap 4.1.1
    start_line: 130
    end_line: 134
    evidence: EV-A-026
  - signal: 'files: bootstrap.yml'
    file: source/src/main/resources/bootstrap.yml
    key: 'spring.cloud.config.enabled: true; spring.cloud.config.uri'
    start_line: 1
    end_line: 7
    evidence: EV-A-035
  sources:
  - source_id: CFG-SRC-001
    activation_mode: detected_config_client
    authority_basis: unresolved
    declaration_owner: not_applicable
    declaration_reference: not_applicable
    config_client_detected: true
    client_match_status: client_unconfirmed
    client_match_detail: Client detected (EV-A-025, EV-A-026, EV-A-035). Observed application name ocrr-refund-qualification (spring.application.name; spring.cloud.config.name absent) matches the declaration. The profile binding is not observable in the repository (no spring.cloud.config.profile or spring.profiles.active anywhere), so the declared [prod] is neither confirmed nor contradicted. Label absent in repository and declaration. No ECR-CONFLICT-002 or ECR-CONFLICT-003 condition exists.
    application_name: ocrr-refund-qualification
    profiles:
    - prod
    profiles_note: declared by the customer in assessment scope; customer to confirm; set outside the repository
    label: not_provided
    server_availability: unavailable
    local_equivalent_status: none
    authority: unresolved
    root_path: not_applicable
    files_in_precedence_order: []
    provenance_origin: not_available
    provenance_source_revision: not_available
    declared_fingerprint: not_available
    computed_fingerprint: not_available
    fingerprint_handling: not_available
    fingerprint_validation: not_assessed
    file_fingerprints: []
    binding_observation_refs:
    - EV-A-025
    - EV-A-026
    - EV-A-035
    observations:
    - 'Validator run: uv-equivalent `py tools/validate_external_configuration_sources.py --workspace . --context application-context/assessment-scope-context.yml` returned status unresolved, authority unresolved, authority_basis unresolved, local_equivalent_status none, validation error {code: none, field: local_equivalent.status}, exit code 1. A second run with observed bindings (client detected, application name, evidence refs) returned the same result because the tool stops at the local_equivalent status check.'
    - 'User decision recorded by the orchestrator: no Config Server mirror will be supplied; server-delivered keys (prod db.url, db.username, db.password) remain not_assessed evidence gaps under CFG-SRC-001.'
    - spring.cloud.config.fail-fast, retry, allow-override, override-none, and override-system-properties are not set in the repository.
    - The live Config Server was not queried.
    validation_errors:
    - code: none
      field: local_equivalent.status
  effective_configuration:
  - key: spring.application.name
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 3
      end_line: 3
      status: exact
    value: ocrr-refund-qualification
    overridden_values:
    - file: source/src/main/resources/bootstrap.yml
      line: 3
      value: ocrr-refund-qualification
  - key: spring.cloud.config.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/bootstrap.yml
    winning_line_range:
      start_line: 6
      end_line: 6
      status: exact
    value: 'true'
    overridden_values: []
  - key: spring.cloud.config.uri
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/bootstrap.yml
    winning_line_range:
      start_line: 7
      end_line: 7
      status: exact
    value: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}
    overridden_values: []
    note: Runtime value depends on the CONFIG_SERVER_ENDPOINT environment variable (external).
  - key: spring.cloud.config.fail-fast
    provenance: repo_owned
    source_id: not_applicable
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: not_set (framework default false, FD-H-019)
    overridden_values: []
  - key: spring.webflux.base-path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/bootstrap.yml
    winning_line_range:
      start_line: 9
      end_line: 9
      status: exact
    value: ${APP_CONTEXT_PATH:/}
    overridden_values: []
    note: Runtime value depends on APP_CONTEXT_PATH (external).
  - key: server.port
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: 'unresolved: 7878 (application.yml line 8) or ${SERVER_PORT:8080} (bootstrap.yml line 11)'
    overridden_values:
    - file: source/src/main/resources/application.yml
      line: 8
      value: '7878'
    - file: source/src/main/resources/bootstrap.yml
      line: 11
      value: ${SERVER_PORT:8080}
    note: Two repository values; bootstrap-versus-application precedence, SERVER_PORT, and any server-delivered value were not resolved (UNC-004).
  - key: poolInitialSize
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 25
      end_line: 25
      status: exact
    value: '1'
    overridden_values: []
    note: Repository-owned value; a server-delivered override is not observable (CFG-SRC-001 has no local equivalent).
  - key: poolMaxSize
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 26
      end_line: 26
      status: exact
    value: '10'
    overridden_values: []
    note: Repository-owned value; a server-delivered override is not observable (CFG-SRC-001 has no local equivalent).
  - key: maxIdleTime
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 27
      end_line: 27
      status: exact
    value: 20 (minutes in R2dbcConfig)
    overridden_values: []
    note: Repository-owned value; a server-delivered override is not observable (CFG-SRC-001 has no local equivalent).
  - key: maxAcquireTimeSeconds
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: not set in repository; in-code default 5
    overridden_values: []
    note: Server may deliver a value; code default applies otherwise (EV-A-041).
  - key: maxCreateConnectionTimeSeconds
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: not set in repository; in-code default 10
    overridden_values: []
    note: Server may deliver a value; code default applies otherwise (EV-A-041).
  - key: maxLifeTimeMinutes
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: not set in repository; in-code default 30
    overridden_values: []
    note: Server may deliver a value; code default applies otherwise (EV-A-041).
  - key: db.url
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: unresolved for non-local profiles
    overridden_values:
    - file: source/src/main/resources/application-local.yml
      line: 6
      profile: local
      value: r2dbc:sqlserver://ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433/ocrr-omni-dev-westus-sqldb-01?encrypt=true&trustServerCertificate=true&hostNameInCertificate=*.database.windows.net
    note: Server-delivered (CFG-SRC-001); not_assessed evidence gap accepted by the user. Customer-stated production hosts are context only (CSF-001).
  - key: db.username
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: <redacted>
    overridden_values:
    - file: source/src/main/resources/application-local.yml
      line: 7
      profile: local
      value: <redacted>
    note: Server-delivered (CFG-SRC-001); not_assessed evidence gap.
  - key: db.password
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: <redacted>
    overridden_values:
    - file: source/src/main/resources/application-local.yml
      line: 8
      profile: local
      value: <redacted>
    note: Server-delivered (CFG-SRC-001); not_assessed evidence gap.
  - key: management.*
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: not set in repository (Spring Boot defaults apply unless server-delivered)
    overridden_values: []
    note: FD-H-001 to FD-H-008.
  - key: server.shutdown
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: not set in repository (framework default graceful, FD-H-020)
    overridden_values: []
  - key: spring.lifecycle.timeout-per-shutdown-phase
    provenance: unresolved
    source_id: CFG-SRC-001
    winning_file: not_available
    winning_line_range:
      status: not_available
    value: not set in repository (framework default 30s, FD-H-021)
    overridden_values: []
  - key: refund-qualification.log-sampling-enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 17
      end_line: 17
      status: exact
    value: 'false'
    overridden_values: []
    note: Repository-owned value; a server-delivered override is not observable (CFG-SRC-001 has no local equivalent).
  - key: refund-qualification.log-sample-rate
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 18
      end_line: 18
      status: exact
    value: '0.1'
    overridden_values: []
    note: Repository-owned value; a server-delivered override is not observable (CFG-SRC-001 has no local equivalent).
  key_counts_by_provenance:
    repo_owned: 10
    config_server_local_equivalent: 0
    unresolved: 10
  conflicts: []
  inventory_exceptions: []
  server_delivered_keys_not_assessed:
  - db.url
  - db.username
  - db.password
```
```yaml
shared_service_scope_resolution:
  schema_path: grounding/governance/shared-service-assessment-scope-schema.yml
  context_root: architecture_context.shared_service_assessment_scope
  context_status: valid
  default_scope: in_scope
  contract_version: 1.0.0
  canonical_key_source: dependency_standard_registry
  validation: {context_root_valid: passed, scope_values_valid: passed, service_keys_canonical: passed, required_fields_present: passed}
  records:
  - {service_key: aks-istio, production_use_status: architecture_declared_capability_integration_unconfirmed, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: 'context lines 116, 299, 305', conflicts: []}
  - {service_key: apim, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: appgateway-glb, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: azure-functions, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: azure-managed-redis, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: azure-sql, production_use_status: confirmed_production_use, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Repository-owned R2DBC Azure SQL integration is the authoritative state for refund qualification decisions and is assessed against the active-standby target., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: 'EV-B-004, EV-B-020, EV-B-021, EV-B-022', conflicts: []}
  - {service_key: confluent-kafka, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: cosmosdb, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: dse-cassandra, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: eventhubs, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: keyvault, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: mongodb, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: postgresql, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  - {service_key: storage-blob, production_use_status: not_observed_in_repository, effective_scope: in_scope, scope_source: approved_application_context_service_entry, rationale: Included in the application code-level resiliency assessment when production use is confirmed., scope_owner: application_architecture, architecture_reasoning_allowed: true, observations_allowed: true, findings_allowed: true, remediation_allowed: true, evidence_basis: registry signal scan count 0, conflicts: []}
  conflicts: []
shared_service_assessment_scope_summary: {in_scope_used: [azure-sql], in_scope_architecture_declared_capability: [aks-istio], in_scope_not_observed: [apim, appgateway-glb, azure-functions, azure-managed-redis, confluent-kafka, cosmosdb, dse-cassandra, eventhubs, keyvault, mongodb, postgresql, storage-blob], out_of_scope: [], informational_only: [], architecture_only: [], mongodb_scope_bindings: [], mongodb_scope_binding_note: 'No MongoDB driver, Cosmos Mongo, or Atlas integration exists in the repository (registry scan count 0).'}
```

```yaml
scenario_preservation:
  kafka_scenario: not_applicable
  kafka_policy_version: 3.4.0
  cosmos_mongodb_variant_resolution: not_applicable
  atlas_kafka_scenario: not_applicable
  dse_kafka_scenario: not_applicable
  azure_sql_operating_model:
    source: active_standby
    target: active_standby
    contract_version: 1.1.0
  azure_sql_connectivity_target: failover_group_listener
  architecture_conflict_detected: false
  recalculated: false
```

## 2. Executive Remediation Strategy

**Amended (plan version 1.1, AMEND-2026-12-01).** Twelve verified findings (7 resiliency, 5 non-resiliency) still map one-to-one to twelve root-cause changes. The Human SME rejected four of them (F-008, F-009, F-010, F-012), so eight changes remain planned: 6 resiliency and 2 non-resiliency. Planned priorities: P0 1 (CHANGE-AA-007, SME override from P1), P1 4 (CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-004, CHANGE-AA-005), P2 3 (CHANGE-AA-006, SME override from P1, and non-resiliency CHANGE-AA-003 and CHANGE-AA-011), P3 0. The plan stops the Config Server bootstrap from silently using a dev westus host and adds fail-fast with bounded startup retry, replaces the blocking Azure SQL health check with Spring Boot's non-blocking R2DBC indicator and declares the probe groups explicitly, makes the database deadlines and retry schedule validated settings with illustrative defaults, classifies transient failures by type, and makes the default-cohort fallback observable (UD-3A-001). Pool validation after a failover remains planned at P2. Readiness on Azure SQL (APR-3A-001), the HTTP status contract (APR-3A-002) and the cohort-endpoint deadline (APR-3A-004) remain approval-gated; Spring Retry was approved by the SME (DISC-3A-001 resolved). One P2 test target (TGT-006-04) needs targeted discovery because the SME's inline pool configuration leaves no unit-test seam.

Version 1.0 summary (superseded, kept for history): twelve changes, P0 0, P1 6, P2 5, P3 1; no P0 rule established by the evidence; the only targeted discovery was Spring Retry.

| Change | Finding | Class | Priority | Rule | Wave | Disposition | Targets | Allowed now | Approval pending | Discovery | Objective |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CHANGE-AA-001 | F-001 | resiliency | P1 | P1-RCV-002 | 1 | planned (content revised, AMEND-004) | 8 | 4 | 2 | 0 | Remove the blocking Azure SQL health check in favor of Spring Boot's non-blocking R2DBC indicator, keep the database check out of liveness, and make readiness gating on the database an explicit, approval-gated decision. |
| CHANGE-AA-002 | F-002 | resiliency | P1 | P1-RCV-008 | 1 | planned (content revised, AMEND-004) | 3 | 3 | 0 | 0 | Make every default-cohort response observable and distinguishable (database or mapping failure versus missing cohort) without changing the response, the eligibility decision or the API. |
| CHANGE-AA-003 | F-003 | non_resiliency | P2 | P2-NR-001 | 2 | planned (content revised, AMEND-004) | 8 | 4 | 4 | 0 | Preserve the database cause for diagnosis on every path now, and make dependency failures distinguishable for callers once the API owner approves the status contract. |
| CHANGE-AA-004 | F-004 | resiliency | P1 | P1-RCV-002 | 1 | planned (content revised, AMEND-004) | 18 | 12 | 2 | 0 | Give every database read path a validated, configurable deadline and a configurable retry schedule that provably fits inside it. |
| CHANGE-AA-005 | F-005 | resiliency | P1 | P1-RCV-001 | 1 | planned (content revised, AMEND-004) | 2 | 2 | 0 | 0 | Retry the failures a failover actually produces, within the existing bounded schedule, and keep non-retryable failures non-retryable. |
| CHANGE-AA-006 | F-006 | resiliency | P2 (override; calculated P1) | human_sme_override (calculated P1-RCV-005) | 1 | planned (priority AMEND-002, content AMEND-004) | 4 | 3 | 0 | 1 | Evict half-open connections left by a failover at acquisition time, within a bounded validation time, without a restart. |
| CHANGE-AA-007 | F-007 | resiliency | P0 (override; calculated P1) | human_sme_override (calculated P1-RCV-006) | 1 | planned (priority AMEND-001, content AMEND-004) | 5 | 5 | 0 | 0 | Make a missing Config Server address a clear startup failure instead of a silent fallback to a dev regional host, and retry an unreachable Config Server a bounded number of times before failing fast. |
| CHANGE-AA-008 | F-008 | resiliency | P2 (not scheduled) | P2-ASSURE-001 | none (was 2) | rejected (AMEND-003) | 5 | 0 | 0 | 0 | Not approved for implementation. |
| CHANGE-AA-009 | F-009 | non_resiliency | P2 (not scheduled) | P2-NR-001 | none (was 2) | rejected (AMEND-003) | 4 | 0 | 0 | 0 | Not approved for implementation. |
| CHANGE-AA-010 | F-010 | non_resiliency | P2 (not scheduled) | P2-NR-001 | none (was 3) | rejected (AMEND-003) | 5 | 0 | 0 | 0 | Not approved for implementation. |
| CHANGE-AA-011 | F-011 | non_resiliency | P2 | P2-NR-001 | 2 | planned (content revised, AMEND-004) | 2 | 1 | 0 | 0 | Stop committing database credentials. |
| CHANGE-AA-012 | F-012 | non_resiliency | P3 (not scheduled) | P3-NR-001 | none (was 2) | rejected (AMEND-003) | 3 | 0 | 0 | 0 | Not approved for implementation. |

Target counts include withdrawn targets; "Allowed now" counts only targets that remain implementation-allowed after the amendment.

### Health and Probe Coverage

User emphasis: health checks and probes. Health-related findings F-001, F-006 and F-007 have concrete planned targets; F-008 and F-012 were rejected by the Human SME (AMEND-2026-12-01-003). Every one of the 38 Step 2 health controls is listed with its plan disposition. Externally owned probe definitions, termination grace and server-delivered `management.*`, `server.shutdown` and `spring.lifecycle.*` values stay evidence gaps (EG-002, EG-003, EG-004); no value is invented for them.

| Health aspect | Targets | Status | Plan handling |
|---|---|---|---|
| Non-blocking Azure SQL health check | TGT-001-03, TGT-001-06 | allowed (revised, AMEND-004) | The custom blocking r2dbcHealthIndicator bean is removed; Spring Boot's ConnectionFactoryHealthIndicator reports the same r2dbc component without blocking a shared thread. It has no time limit of its own: an unreachable database reports DOWN within the pool acquire and create limits, and a stalled query waits until the caller times out. TGT-001-01 and TGT-001-02 (custom reactive indicator and its timeout) are withdrawn. |
| Explicit liveness and readiness groups (probe indicators enabled) | TGT-001-04, TGT-001-07 | allowed | liveness = livenessState only, readiness = readinessState (framework members made explicit); effective while the Config Server sends no management.endpoint.health.* value (EG-002). Probes must call /actuator/health/liveness and /actuator/health/readiness, never the aggregate endpoint (release gate). |
| Readiness gated on Azure SQL | TGT-001-05, TGT-001-08 | approval APR-3A-001 (AF-001) | Adds r2dbc to readiness only after architecture approval and only when database failures are confined to the withdrawn region, a whole-database outage policy is agreed, and the readiness probe timeout withdraws a pod promptly when the check stalls. |
| Startup group / startup probe | none | not planned | AKS-ISTIO-002 not_applicable (startup is short and warm-ups do not block); startup-probe settings are external (EG-004). |
| Pool recovery after failover | TGT-006-01 to TGT-006-03 (TGT-006-04 discovery) | allowed at P2 (AMEND-002) | Validation query SELECT 1 replaces half-open connections; max-validation-time illustrative 2s. |
| Config Server bootstrap at startup | TGT-007-01 to TGT-007-05 | allowed at P0 (AMEND-001) | No dev westus default, fail-fast on, bounded Spring Retry startup retry (DISC-3A-001 resolved by the SME). |
| Health behavior proven in the build | TGT-008-05 | rejected (AMEND-003) | Not implemented. |
| Pool and health recovery against a real SQL Server | TGT-008-01 to TGT-008-04 | rejected (AMEND-003) | Not implemented; APR-3A-003 withdrawn. |
| Region identity in telemetry and health events | TGT-012-01 to TGT-012-03 | rejected (AMEND-003) | Not implemented. |
| Probe timings, termination grace, preStop, server.shutdown | none | evidence gap | EG-003, EG-004, AF-004: externally owned; no target and no invented value. |

| Control | Standard | Relation | Step 2 outcome | Finding | Change | Plan disposition | External evidence gap |
|---|---|---|---|---|---|---|---|
| APP-AA-007 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: not_assessed (EG-002, AF-001): readiness composition is server-delivered; the gated readiness target exists only as an approval-pending proposal and does not close the control. | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-AA-008 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: not_assessed (EG-002, EG-004): the explicit liveness group is protective configuration for this change; it does not close the control while the server-delivered keys and probe targets are unknown. | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement); EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| APP-AA-009 | springboot-aks-active-active-master | primary | non_compliant | F-001 (related) | CHANGE-AA-001 | planned in CHANGE-AA-001 (TGT-001-03, TGT-001-04, TGT-001-06, TGT-001-07; TGT-001-01 and TGT-001-02 withdrawn by AMEND-2026-12-01-004) | none |
| APP-AA-013 | springboot-aks-active-active-master | primary | non_compliant | F-007 (related) | CHANGE-AA-007 | planned in CHANGE-AA-007 (TGT-007-01, TGT-007-02, TGT-007-03, TGT-007-04, TGT-007-05; P0 by AMEND-2026-12-01-001) | none |
| APP-AA-017 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: not_assessed (EG-003, EG-004): graceful-shutdown keys are server-delivered and termination settings external; no shutdown test is planned against unknown effective values. | EG-003 Server-delivered server.shutdown and spring.lifecycle.timeout-per-shutdown-phase; EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| APP-DISC-002 | springboot-aks-active-active-master | primary | not_applicable (no_discovery_client) | none | none | not planned: Step 2 outcome not_applicable | none |
| APP-HTTP-005 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: Step 2 outcome not_assessed | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-ACT-001 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: Step 2 outcome not_assessed | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-ACT-002 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: Step 2 outcome not_assessed | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement); EG-007 ocrr-common-core rc-1.1-20261012-12 contents |
| APP-ACT-003 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: Step 2 outcome not_assessed | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-HEALTH-001 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: Step 2 outcome not_assessed | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-HEALTH-002 | springboot-aks-active-active-master | primary | not_applicable (no_cached_health_state) | none | none | not planned: Step 2 outcome not_applicable | none |
| APP-PROC-001 | springboot-aks-active-active-master | primary | not_applicable (single_process) | none | none | not planned: Step 2 outcome not_applicable | none |
| APP-AA-018 | springboot-aks-active-active-master | adjacent | non_compliant | F-008 (primary) | CHANGE-AA-008 | not planned: remediation rejected by Human SME (AMEND-2026-12-01-003); control stays non_compliant | none |
| APP-HTTP-001 | springboot-aks-active-active-master | adjacent | non_compliant | F-001 (related) | CHANGE-AA-001 | planned in CHANGE-AA-001 (TGT-001-03, TGT-001-04, TGT-001-06, TGT-001-07; TGT-001-01 and TGT-001-02 withdrawn by AMEND-2026-12-01-004) | none |
| APP-CACHE-005 | springboot-aks-active-active-master | adjacent | compliant | none | none | not planned: Step 2 outcome compliant | none |
| APP-CONF-011 | springboot-aks-active-active-master | adjacent | non_compliant | F-007 (primary) | CHANGE-AA-007 | planned in CHANGE-AA-007 (TGT-007-01, TGT-007-02, TGT-007-03, TGT-007-04, TGT-007-05; P0 by AMEND-2026-12-01-001) | none |
| APP-OBS-002 | springboot-aks-active-active-master | adjacent | not_applicable (request_driven_only) | none | none | not planned: Step 2 outcome not_applicable | none |
| SQL-006 | azure-sql | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: not_assessed (EG-002, AF-001). | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement); EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| SQL-015 | azure-sql | primary | non_compliant | F-001 (primary) | CHANGE-AA-001 | planned in CHANGE-AA-001 (TGT-001-03, TGT-001-04, TGT-001-06, TGT-001-07; TGT-001-01 and TGT-001-02 withdrawn by AMEND-2026-12-01-004) | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| SQL-010 | azure-sql | adjacent | non_compliant | F-006 (primary) | CHANGE-AA-006 | planned in CHANGE-AA-006 at P2 (AMEND-2026-12-01-002) (TGT-006-01, TGT-006-02, TGT-006-03; TGT-006-04 targeted discovery) | EG-013 ConnectionPool close at context shutdown and effective background eviction |
| JVM-014 | jvm-runtime | primary | not_assessed (external_evidence_required) | none | none | not planned: Step 2 outcome not_assessed | EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| JVM-015 | jvm-runtime | primary | not_assessed (assessment_domain_disabled) | none | none | not planned: Step 2 outcome not_assessed | EG-008 JVM options, container entrypoint and base image |
| JVM-016 | jvm-runtime | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: not_assessed (EG-003, EG-004). | EG-003 Server-delivered server.shutdown and spring.lifecycle.timeout-per-shutdown-phase; EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| JVM-017 | jvm-runtime | primary | not_applicable (request_driven_only) | none | none | not planned: Step 2 outcome not_applicable | none |
| JVM-018 | jvm-runtime | primary | not_assessed (evidence_insufficient) | none | none | not planned: Step 2 outcome not_assessed | EG-013 ConnectionPool close at context shutdown and effective background eviction |
| JVM-019 | jvm-runtime | adjacent | not_applicable (no_durable_work) | none | none | not planned: Step 2 outcome not_applicable | none |
| JVM-021 | jvm-runtime | adjacent | not_assessed (external_evidence_required) | none | none | not planned: Step 2 outcome not_assessed | EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop; EG-009 Inbound ingress path and caller timeout budgets |
| JVM-022 | jvm-runtime | adjacent | not_applicable (no_runtime_change) | none | none | not planned: Step 2 outcome not_applicable | none |
| AKS-ISTIO-001 | aks-istio | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: Step 2 outcome not_assessed | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement); EG-012 Effective server.port and APP_CONTEXT_PATH |
| AKS-ISTIO-002 | aks-istio | primary | not_applicable (startup_not_long_running) | none | none | not planned: not_applicable in Step 2 (startup is not long-running): no startup group or startup-probe target is planned; startup-probe settings are external (EG-004). | none |
| AKS-ISTIO-003 | aks-istio | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: not_assessed (EG-002). | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| AKS-ISTIO-004 | aks-istio | primary | not_applicable (no_companion_process) | none | none | not planned: Step 2 outcome not_applicable | none |
| AKS-ISTIO-011 | aks-istio | primary | not_assessed (integration_unconfirmed_in_repository) | none | none | not planned: Step 2 outcome not_assessed | EG-010 Istio service mesh use |
| AKS-ISTIO-012 | aks-istio | primary | not_assessed (external_configuration_unresolved) | none | none | not planned: not_assessed (EG-003, EG-004). | EG-003 Server-delivered server.shutdown and spring.lifecycle.timeout-per-shutdown-phase; EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| AKS-ISTIO-013 | aks-istio | adjacent | non_compliant | F-012 (related) | CHANGE-AA-012 | not planned: remediation rejected by Human SME (AMEND-2026-12-01-003); control stays non_compliant | none |
| AKS-ISTIO-014 | aks-istio | adjacent | not_applicable (request_driven_only) | none | none | not planned: Step 2 outcome not_applicable | none |
| AKS-ISTIO-018 | aks-istio | adjacent | non_compliant | F-008 (related) | CHANGE-AA-008 | not planned: remediation rejected by Human SME (AMEND-2026-12-01-003); control stays non_compliant | none |

### Architecture Conflict Handling

Step 1 and Step 2 record no architecture conflict (architecture_conflicts 0). The open architecture item AF-001 (readiness gating on Azure SQL under the shared listener) is an approval input for TGT-001-05 and TGT-001-08, not a conflict; AF-002 and AF-004 remain evidence requests and receive no remediation.

## 3. Finding-to-Change Mapping

```yaml
mapping:
- finding_id: F-001
  primary_control_id: SQL-015
  related_control_ids:
  - APP-AA-009
  - APP-HTTP-001
  classification: resiliency
  change_id: CHANGE-AA-001
  priority: P1
  priority_rule_id: P1-RCV-002
  implementation_wave: 1
  disposition: planned
  consolidated_findings: []
- finding_id: F-002
  primary_control_id: APP-REACT-003
  related_control_ids:
  - APP-CORRECT-002
  - APP-FALLBACK-001
  - AKS-ISTIO-015
  classification: resiliency
  change_id: CHANGE-AA-002
  priority: P1
  priority_rule_id: P1-RCV-008
  implementation_wave: 1
  disposition: planned_observability_only_by_user_decision_UD-3A-001
  consolidated_findings: []
- finding_id: F-003
  primary_control_id: APP-WEB-002
  related_control_ids:
  - APP-WEB-001
  - APP-AA-016
  classification: non_resiliency
  change_id: CHANGE-AA-003
  priority: P2
  priority_rule_id: P2-NR-001
  implementation_wave: 2
  disposition: planned
  consolidated_findings: []
- finding_id: F-004
  primary_control_id: SQL-009
  related_control_ids:
  - SQL-002
  - APP-AA-004
  classification: resiliency
  change_id: CHANGE-AA-004
  priority: P1
  priority_rule_id: P1-RCV-002
  implementation_wave: 1
  disposition: planned
  consolidated_findings: []
- finding_id: F-005
  primary_control_id: SQL-003
  related_control_ids:
  - APP-AA-005
  classification: resiliency
  change_id: CHANGE-AA-005
  priority: P1
  priority_rule_id: P1-RCV-001
  implementation_wave: 1
  disposition: planned
  consolidated_findings: []
- finding_id: F-006
  primary_control_id: SQL-010
  related_control_ids:
  - SQL-005
  - SQL-019
  classification: resiliency
  change_id: CHANGE-AA-006
  priority: P2
  priority_rule_id: human_sme_override
  calculated_priority: P1
  calculated_rule_id: P1-RCV-005
  priority_amendment_id: AMEND-2026-12-01-002
  implementation_wave: 1
  disposition: planned
  content_amendment_id: AMEND-2026-12-01-004
  consolidated_findings: []
- finding_id: F-007
  primary_control_id: APP-CONF-011
  related_control_ids:
  - APP-AA-002
  - APP-AA-013
  classification: resiliency
  change_id: CHANGE-AA-007
  priority: P0
  priority_rule_id: human_sme_override
  calculated_priority: P1
  calculated_rule_id: P1-RCV-006
  priority_amendment_id: AMEND-2026-12-01-001
  implementation_wave: 1
  disposition: planned
  content_amendment_id: AMEND-2026-12-01-004
  consolidated_findings: []
- finding_id: F-008
  primary_control_id: APP-AA-018
  related_control_ids:
  - SQL-008
  - SQL-014
  - SQL-016
  - SQL-020
  - AKS-ISTIO-018
  - APP-SUPPLY-001
  classification: resiliency
  change_id: CHANGE-AA-008
  priority: P2
  priority_rule_id: P2-ASSURE-001
  implementation_wave: none
  original_implementation_wave: 2
  disposition: rejected
  implementation_status: not_approved
  disposition_amendment_id: AMEND-2026-12-01-003
  consolidated_findings: []
- finding_id: F-009
  primary_control_id: APP-CACHE-006
  related_control_ids:
  - APP-CACHE-001
  - APP-CACHE-002
  classification: non_resiliency
  change_id: CHANGE-AA-009
  priority: P2
  priority_rule_id: P2-NR-001
  implementation_wave: none
  original_implementation_wave: 2
  disposition: rejected
  implementation_status: not_approved
  disposition_amendment_id: AMEND-2026-12-01-003
  consolidated_findings: []
- finding_id: F-010
  primary_control_id: APP-CACHE-004
  related_control_ids: []
  classification: non_resiliency
  change_id: CHANGE-AA-010
  priority: P2
  priority_rule_id: P2-NR-001
  implementation_wave: none
  original_implementation_wave: 3
  disposition: rejected
  implementation_status: not_approved
  disposition_amendment_id: AMEND-2026-12-01-003
  consolidated_findings: []
- finding_id: F-011
  primary_control_id: AKS-ISTIO-016
  related_control_ids: []
  classification: non_resiliency
  change_id: CHANGE-AA-011
  priority: P2
  priority_rule_id: P2-NR-001
  implementation_wave: 2
  disposition: planned
  consolidated_findings: []
- finding_id: F-012
  primary_control_id: APP-AA-015
  related_control_ids:
  - AKS-ISTIO-013
  classification: non_resiliency
  change_id: CHANGE-AA-012
  priority: P3
  priority_rule_id: P3-NR-001
  implementation_wave: none
  original_implementation_wave: 2
  disposition: rejected
  implementation_status: not_approved
  disposition_amendment_id: AMEND-2026-12-01-003
  consolidated_findings: []
```

| Finding | Title | Class | Severity | Primary control | Change | Priority | Wave | Disposition |
|---|---|---|---|---|---|---|---|---|
| F-001 | Custom Azure SQL health indicator blocks without a deadline on the shared scheduler | resiliency | critical | SQL-015 | CHANGE-AA-001 | P1 | 1 | planned |
| F-002 | Cohort lookup turns any database failure into a successful default cohort used for eligibility decisions | resiliency | high | APP-REACT-003 | CHANGE-AA-002 | P1 | 1 | planned (observability only, UD-3A-001) |
| F-003 | Database outages and timeouts are reported as missing configuration or unmapped server errors | non_resiliency | high | APP-WEB-002 | CHANGE-AA-003 | P2 | 2 | planned |
| F-004 | Database operation deadlines are partial, hard-coded and inconsistent with the retry schedule | resiliency | critical | SQL-009 | CHANGE-AA-004 | P1 | 1 | planned |
| F-005 | Transient SQL failures are classified by message text and ignore R2DBC transient and timeout types | resiliency | critical | SQL-003 | CHANGE-AA-005 | P1 | 1 | planned |
| F-006 | R2DBC pool keeps stale connections eligible after failover because it performs no remote validation | resiliency | critical | SQL-010 | CHANGE-AA-006 | P2 (SME override; calculated P1) | 1 | planned |
| F-007 | Config Server bootstrap defaults to a dev westus host and has no fail-fast or retry configuration | resiliency | critical | APP-CONF-011 | CHANGE-AA-007 | P0 (SME override; calculated P1) | 1 | planned |
| F-008 | Database failure, deadline, health and shutdown behavior is not tested | resiliency | critical | APP-AA-018 | CHANGE-AA-008 | P2 | none | rejected (AMEND-2026-12-01-003) |
| F-009 | Configuration caches never expire and their size is hard-coded | non_resiliency | high | APP-CACHE-006 | CHANGE-AA-009 | P2 | none | rejected (AMEND-2026-12-01-003) |
| F-010 | Cache-aside loads do not coalesce concurrent misses | non_resiliency | high | APP-CACHE-004 | CHANGE-AA-010 | P2 | none | rejected (AMEND-2026-12-01-003) |
| F-011 | Database credentials are committed in the local-profile configuration file | non_resiliency | critical | AKS-ISTIO-016 | CHANGE-AA-011 | P2 | 2 | planned |
| F-012 | Logs and telemetry carry no region or instance identity | non_resiliency | medium | APP-AA-015 | CHANGE-AA-012 | P3 | none | rejected (AMEND-2026-12-01-003) |

Every non-compliant control of Step 2 is mapped through its finding (35 controls in 12 findings); no control is planned outside a finding. After AMEND-2026-12-01-003 the controls of F-008, F-009, F-010 and F-012 stay non_compliant and are not remediated by this plan.

```yaml
mapping_validation:
  findings_total: 12
  changes_total: 12
  mapped_one_to_one: 12
  planned_changes: 8
  rejected_changes: 4
  classification_preservation_required:
    resiliency_findings: 7
    non_resiliency_findings: 5
  planned_by_class:
    resiliency: 6
    non_resiliency: 2
  rejected_by_class:
    resiliency: 1
    non_resiliency: 3
  planned_by_class_and_priority:
    resiliency: {P0: 1, P1: 4, P2: 1, P3: 0}
    non_resiliency: {P0: 0, P1: 0, P2: 2, P3: 0}
  non_resiliency_in_p0_or_p1: 0
  reclassification_performed_by_step_3a: false
```

## 4. Detailed Change Specifications

### CHANGE-AA-001: Make the Azure SQL health check non-blocking and bounded by a deployment-configured timeout, declare the liveness and readiness groups explicitly so the database check never joins liveness, and offer readiness gating on the database only after architecture approval.

* Finding `F-001` (resiliency, severity critical), primary control `SQL-015`; priority **P1** under `P1-RCV-002`; wave 1; complexity low (amended from medium).
* Allowed now (amended): TGT-001-03, TGT-001-04, TGT-001-06, TGT-001-07. Approval pending: TGT-001-05, TGT-001-08. Withdrawn: TGT-001-01, TGT-001-02. Targeted discovery: none.
* Depends on: none. Required by: none (CHANGE-AA-008 rejected).
* Human SME amendment: AMEND-2026-12-01-004 (content). The amendment record below is authoritative for Step 4.

#### SME Amendment: CHANGE-AA-001

```yaml
sme_amendment:
  change_id: CHANGE-AA-001
  amendment_ids: [AMEND-2026-12-01-004]
  priority_changed: false
  classification_changed: false
  wave_changed: false
  amended_objective: Replace the blocking Azure SQL health check with Spring Boot's own non-blocking R2DBC health indicator, keep the database check out of liveness, and make readiness gating on the database an explicit, approval-gated decision.
  amended_proposed_behavior: The custom r2dbcHealthIndicator bean is removed, so Spring Boot's auto-configured ConnectionFactoryHealthIndicator (bean r2dbcHealthContributor) reports the r2dbc component without blocking a scheduler thread. application.yml enables the probe indicators and declares liveness = livenessState and readiness = readinessState. The built-in check has no time limit of its own; an unreachable database reports DOWN within the pool acquire and create limits, and a stalled query waits until the caller (probe) times out. Probes must call the liveness and readiness group paths, never the aggregate endpoint.
  amended_what_this_solves: Health calls stop holding a shared thread during a database stall; once the platform probes target the liveness group, a database outage can no longer restart pods.
  allowed_target_ids: [TGT-001-03, TGT-001-04, TGT-001-06, TGT-001-07]
  approval_pending_target_ids: [TGT-001-05, TGT-001-08]
  withdrawn_target_ids: [TGT-001-01, TGT-001-02]
  targeted_discovery_target_ids: []
  amended_affected_files:
  - source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  - source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java (remove R2DBC, QUERY_OK and QUERY_FAILED only if no other reference remains)
  - source/src/main/resources/application.yml
  - source/src/test/java/com/safeway/ocrr/config/R2dbcHealthContributorTest.java (new)
  - source/src/test/java/com/safeway/ocrr/config/ProbeGroupsConfigurationTest.java (new)
  - source/src/test/java/com/safeway/ocrr/config/ReadinessIncludesDatabaseTest.java (new, gated)
  target_amendments:
  - target_id: TGT-001-01
    disposition: withdrawn
    implementation_allowed_after_amendment: false
    reason: The SME replaced the custom reactive indicator and its ocrr.health.database.timeout with Spring Boot's built-in indicator; DatabaseHealthProperties is not created.
  - target_id: TGT-001-02
    disposition: withdrawn
    implementation_allowed_after_amendment: false
    reason: DatabaseHealthIndicator is not created; Spring Boot's ConnectionFactoryHealthIndicator takes over the r2dbc component.
  - target_id: TGT-001-03
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
    symbol: R2dbcConfig.r2dbcHealthIndicator (removed)
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
          // Removed: the custom r2dbcHealthIndicator bean (lines 83-99). Spring Boot's auto-configured,
          // non-blocking R2DBC health indicator now reports the "r2dbc" health component.
    narrative_explanation: Delete the r2dbcHealthIndicator @Bean method. Spring Boot then provides its own non-blocking R2DBC health check under the same r2dbc name (its condition backs off only while a bean named r2dbcHealthIndicator or r2dbcHealthContributor exists). Remove the imports that become unused (HealthIndicator, Health, Connection and Mono if no other member uses them) and the R2DBC, QUERY_OK and QUERY_FAILED constants only when no other reference remains.
    unresolved_inputs:
    - Whether the Config Server delivers management.health.defaults.enabled=false or management.health.r2dbc.enabled=false (EG-002); if so, management.health.r2dbc.enabled=true must also be delivered, or the database check disappears from health.
  - target_id: TGT-001-04
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/resources/application.yml
    symbol: management.endpoint.health.probes / group.liveness / group.readiness
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      # Illustrative proposal only.
      # Added at the root of application.yml; existing keys stay unchanged.
      management:
        endpoint:
          health:
            probes:
              # Creates the livenessState and readinessState indicators on every platform, not only on Kubernetes.
              enabled: true
            group:
              # Liveness never depends on the database: a database outage must not restart pods.
              liveness:
                include: livenessState
              # Same members as the framework probe group; adding the database check needs an architecture decision.
              readiness:
                include: readinessState
    narrative_explanation: Same management block as version 1.0; the ocrr.health.database.timeout key is withdrawn. Liveness then reports only whether the application is running. Config Server values for these keys override this file (PLAN-INTERP-003); check them before release. Merge with the ocrr.database block of TGT-004-11 at the root of the same file.
  - target_id: TGT-001-05
    disposition: revised_text_gate_unchanged
    implementation_allowed_after_amendment: false
    approval_required: APR-3A-001
    illustrative_code: |
      # Illustrative proposal only.
      # Replaces the readiness group members declared above.
      management:
        endpoint:
          health:
            group:
              readiness:
                include: readinessState,r2dbc
    narrative_explanation: 'Optional: readiness then follows the database, so a pod stops receiving traffic while Azure SQL is unreachable and gets it back on recovery, without a restart. Apply only after the architecture owners agree (APR-3A-001), and only when three conditions hold: database failures are confined to the region whose pods would be withdrawn (the failover-group listener is shared, so a database-wide outage would withdraw the only active region), an outage policy for the whole database is agreed, and the readiness probe timeout is short enough to withdraw a pod promptly when the check stalls.'
  - target_id: TGT-001-06
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/test/java/com/safeway/ocrr/config/R2dbcHealthContributorTest.java
    symbol: R2dbcHealthContributorTest (replaces DatabaseHealthIndicatorTest)
    target_state: new_file
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      package com.safeway.ocrr.config;

      import io.r2dbc.spi.ConnectionFactory;
      import org.junit.jupiter.api.Test;
      import org.springframework.boot.actuate.autoconfigure.health.HealthContributorAutoConfiguration;
      import org.springframework.boot.actuate.autoconfigure.r2dbc.ConnectionFactoryHealthContributorAutoConfiguration;
      import org.springframework.boot.actuate.r2dbc.ConnectionFactoryHealthIndicator;
      import org.springframework.boot.autoconfigure.AutoConfigurations;
      import org.springframework.boot.test.context.runner.ApplicationContextRunner;

      import java.lang.reflect.Method;
      import java.util.Arrays;

      import static org.assertj.core.api.Assertions.assertThat;
      import static org.mockito.Mockito.mock;

      class R2dbcHealthContributorTest {

          @Test
          void r2dbcConfigNoLongerDeclaresTheBlockingHealthIndicator() {
              assertThat(Arrays.stream(R2dbcConfig.class.getDeclaredMethods()).map(Method::getName))
                      .doesNotContain("r2dbcHealthIndicator");
          }

          @Test
          void springBootProvidesTheNonBlockingR2dbcHealthIndicator() {
              new ApplicationContextRunner()
                      .withConfiguration(AutoConfigurations.of(HealthContributorAutoConfiguration.class,
                              ConnectionFactoryHealthContributorAutoConfiguration.class))
                      .withBean(ConnectionFactory.class, () -> mock(ConnectionFactory.class))
                      .run(context -> {
                          assertThat(context).doesNotHaveBean("r2dbcHealthIndicator");
                          // The bean name r2dbcHealthContributor gives the health component id r2dbc.
                          assertThat(context.getBean("r2dbcHealthContributor")).isInstanceOf(ConnectionFactoryHealthIndicator.class);
                      });
          }
      }
    narrative_explanation: Proves the custom blocking bean is gone and that Spring Boot registers its non-blocking ConnectionFactoryHealthIndicator under the r2dbc component name. DatabaseHealthIndicatorTest is not created.
    validates_target_ids: [TGT-001-03]
  - target_id: TGT-001-07
    disposition: retained
    implementation_allowed_after_amendment: true
    note: Unchanged. The stub bean named r2dbcHealthIndicator in the test only supplies an r2dbc component for group membership checks; it does not reintroduce the production bean.
  - target_id: TGT-001-08
    disposition: retained_gate_unchanged
    implementation_allowed_after_amendment: false
    approval_required: APR-3A-001
  amended_proposed_tests:
  - {test_target_id: TGT-001-06, test_symbol: R2dbcHealthContributorTest, validates_target_ids: [TGT-001-03], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-001-07, test_symbol: ProbeGroupsConfigurationTest, validates_target_ids: [TGT-001-04], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-001-08, test_symbol: ReadinessIncludesDatabaseTest, validates_target_ids: [TGT-001-05], priority: P1, implementation_allowed: false, blocked_by: [APR-3A-001, 'target:TGT-001-05']}
  amended_acceptance_criteria:
  - R2dbcConfig declares no r2dbcHealthIndicator bean, and Spring Boot's ConnectionFactoryHealthIndicator reports the r2dbc health component.
  - No health check calls block() on a shared scheduler thread.
  - The liveness group contains livenessState and never r2dbc; the readiness group contains readinessState.
  - 'After approval APR-3A-001 only: readiness contains r2dbc, reports DOWN while the database check is DOWN, and returns to UP after the database check recovers without a restart.'
  amended_validation_commands:
  - mvn -f source/pom.xml -Dtest=R2dbcHealthContributorTest,ProbeGroupsConfigurationTest test
  - 'After approval APR-3A-001 only: mvn -f source/pom.xml -Dtest=ReadinessIncludesDatabaseTest test'
  amended_release_gates:
  - In every region's deployment values, the Kubernetes liveness probe calls /actuator/health/liveness and the readiness probe /actuator/health/readiness (under the effective port and APP_CONTEXT_PATH), never the aggregate /actuator/health; the aggregate endpoint includes the database check, so a database stall or outage would fail liveness and restart every pod of the active region (EG-004, external).
  - Config Server configuration confirmed to deliver no conflicting management.endpoint.health.* keys, or the same values placed there; if it disables default health indicators, it also sets management.health.r2dbc.enabled=true (EG-002).
  withdrawn_release_gates:
  - OCRR_HEALTH_DATABASE_TIMEOUT set per environment (the setting no longer exists).
  amended_risks:
  - RISK-3A-001 and RISK-3A-002 unchanged.
  - RISK-3A-003 withdrawn (no health timeout setting); replaced by RISK-3A-029.
  - 'RISK-3A-029: The built-in indicator has no time limit; a stalled query is bounded only by the caller. A probe on the aggregate endpoint still times out instead of receiving DOWN, so the probe-path release gate is required.'
  amended_compatibility_considerations:
  - The r2dbc component id is unchanged; its detail content changes from the custom 'Validation query is successful.' / 'Validation query failed.' messages to Spring Boot's ConnectionFactoryHealthIndicator details (database product name and validation query or error).
  amended_rollback_considerations:
  - Restore the previous r2dbcHealthIndicator bean and remove the management.endpoint.health block.
  amended_open_questions:
  - OQ-3A-001 unchanged (architecture decision AF-001 for TGT-001-05 and TGT-001-08).
  - OQ-3A-002 withdrawn (no OCRR_HEALTH_DATABASE_TIMEOUT setting).
  - 'OQ-3A-013 (platform_owner): confirm per region that the liveness and readiness probes call the group paths under the effective port and base path.'
  amended_required_by_change_ids: []
```

Pre-amendment change record (version 1.0, retained for history; superseded where the amendment above differs):

```yaml
change:
  change_id: CHANGE-AA-001
  sme_amendment_ref: 'AMEND-2026-12-01-004 (see SME Amendment: CHANGE-AA-001; authoritative)'
  disposition: planned
  plan_version: '1.1'
  finding_ids:
  - F-001
  primary_finding_id: F-001
  primary_control_id: SQL-015
  related_control_ids:
  - APP-AA-009
  - APP-HTTP-001
  category: health_and_traffic_eligibility
  severity_from_step2: critical
  assessment_domains:
  - application_code
  - application_configuration
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - fault_tolerance
    - availability
    - traffic_eligibility
    failure_scenario: 'CFS-002: Azure SQL slow or unresponsive during request handling or health checking (also during a failover-group failover, CFS-001).'
    target_architecture_element: TAE-002 Azure SQL authoritative state and TAE-006 Kubernetes probing of the pod
    causal_mechanism: block() with no timeout inside the only database health contributor, executed on the shared boundedElastic scheduler and drawing from the request connection pool
    material_impact: Health results stop arriving during database degradation, so probe outcomes and traffic eligibility depend on probe timeouts and the health path consumes scheduler threads and pool connections needed by requests.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code demonstrates an unbounded blocking health check (credible failure scenario, approved domains, causal mechanism and material impact on traffic eligibility are all established).
  resiliency_related: true
  priority:
    value: P1
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P1-RCV-002
    secondary_rule_ids:
    - P1-RCV-009
    rationale: 'Repository code runs the only database health contributor as an imperative check that calls block() without a timeout on the shared boundedElastic scheduler; once a pooled connection is acquired, a stalled statement holds the scheduler thread and one of the 10 pool connections for as long as the database stalls, and the health response does not complete. Missing timeouts that can exceed the readiness and probe budget are P1-RCV-002. Secondary P1-RCV-009: concurrent health calls consume scheduler threads and request-pool connections without a bound.'
    p0_elevation_evaluation: 'P0-AA-004 not established: readiness and liveness group composition is delivered by unresolved Config Server keys (EG-002) and probe targets are external (EG-004), so the evidence does not show that the deployment stays ready while the database is lost. P0-AA-001/002/003/005/006/007, P0-DUR-001/002/003, P0-RCV-001 and P0-SEC-001: no startup, regional artifact, endpoint, volatile-state, state-corruption, durability or security mechanism is involved in this root cause.'
    severity_used_as_sole_input: false
    calculated_priority: P1
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 1
  complexity: medium
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-001-03
    - TGT-001-04
    - TGT-001-06
    - TGT-001-07
    approval_pending_target_ids:
    - TGT-001-05
    - TGT-001-08
    withdrawn_target_ids:
    - TGT-001-01
    - TGT-001-02
    targeted_discovery_target_ids: []
    amended_by: AMEND-2026-12-01-004
    pre_amendment_allowed_target_ids: [TGT-001-01, TGT-001-02, TGT-001-03, TGT-001-04, TGT-001-06, TGT-001-07]
    rule: Step 4 implements only the allowed_target_ids above, using the SME amendment code for revised targets; gated targets wait for their approval record; withdrawn targets are never implemented.
  objective: Bound the Azure SQL health check without blocking a shared thread, keep the database check out of liveness, and make readiness gating on the database an explicit, approval-gated decision.
  existing_behavior:
    description: R2dbcConfig.r2dbcHealthIndicator is an imperative HealthIndicator that runs SELECT 1 on a pooled connection and calls block() with no timeout. Spring Boot adapts it onto the shared boundedElastic scheduler without a timeout, and Boot's own R2DBC contributor backs off because of the bean name. Repository configuration declares no health group, so readiness and liveness composition follows framework defaults or unresolved Config Server keys.
    observed_behavior_step2: R2dbcConfig.r2dbcHealthIndicator is an imperative HealthIndicator that acquires a pooled connection, runs SELECT 1 and calls block() with no timeout. Because the bean name is r2dbcHealthIndicator, Spring Boot's own R2DBC health contributor backs off (FD-H-009). In the reactive stack the indicator runs through HealthIndicatorReactiveAdapter on the shared boundedElastic scheduler with no timeout operator (FD-H-012), and Spring Boot provides no general health timeout (FD-H-013). Connection acquisition is bounded by the pool (maxAcquireTime 5s and maxCreateConnectionTime 10s code defaults), but once a connection is acquired the statement execution and result read have no bound in code.
    risk_statement_step2: When Azure SQL becomes slow or a connection stalls after acquisition (CFS-002, or mid-failover under CFS-001), each /actuator/health call holds a boundedElastic thread for as long as the statement stalls and the HTTP health response does not complete. Concurrent health calls also take connections from the same 10-connection pool used by request traffic. A probe that targets the aggregate health endpoint then times out instead of receiving a prompt DOWN, so traffic-eligibility decisions depend on probe timeouts rather than on a bounded health result.
    required_behavior_step2: The database health check completes within a configurable bound that is shorter than the probe timeout and returns DOWN when the bound expires, without blocking a shared scheduler thread (for example a ReactiveHealthIndicator with a timeout operator, or Boot's contributor with a validation query and an explicit timeout).
    validation_expectation_step2: A test with a stalled connection (for example a delayed publisher or a proxy that holds the socket) shows the health component returns DOWN within the configured bound and releases the connection.
    evidence_boundary_step2: Repository code only. Readiness or liveness participation of the component depends on unresolved server-delivered management.* keys (EG-002) and on external probe definitions (EG-004); those parts are not asserted.
    evidence:
    - evidence_id: EV-F-001-01
      inventory_evidence_ref: EV-B-005
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      symbol: r2dbcHealthIndicator
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: de7aef1c3ec95dd37987d6f2a522d03e042d05dfdec9de92e77905e30059788b
      source_file_sha256: 4f0a91b82fc47615af0a82002e2b69b3dfa655d90be14b3e87abff61574a94d6
      original_line_range:
        start_line: 83
        end_line: 99
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "    // Enable R2DBC health check for /actuator/health\r\n    @Bean\r\n    public HealthIndicator r2dbcHealthIndicator(ConnectionFactory connectionFactory) {\r\n        return () -> {\r\n            try {\r\n                Mono.usingWhen(\r\n                        connectionFactory.create(),\r\n                        conn -> Mono.from(conn.createStatement(\"SELECT 1\").execute())\r\n                                .flatMap(result -> Mono.from(result.map((row, meta) -> row.get(0)))),\r\n                        Connection::close\r\n                ).block();\r\n                return Health.up().withDetail(R2DBC, QUERY_OK).build();\r\n            } catch (Exception e) {\r\n                return Health.down(e).withDetail(R2DBC, QUERY_FAILED).build();\r\n            }\r\n        };\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-001-02
      inventory_evidence_ref: EV-H-015
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      symbol: R2dbcConfig maxAcquireTimeSeconds / maxCreateConnectionTimeSeconds / maxLifeTimeMinutes
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 720550f0c5c0d7b1b1a03abccb8014d267c7c8c5d21ed419d6f9f04b15f6ba0b
      source_file_sha256: 4f0a91b82fc47615af0a82002e2b69b3dfa655d90be14b3e87abff61574a94d6
      original_line_range:
        start_line: 41
        end_line: 48
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @Value(\"${maxAcquireTimeSeconds:5}\")\r\n    private int maxAcquireTimeSeconds;\r\n\r\n    @Value(\"${maxCreateConnectionTimeSeconds:10}\")\r\n    private int maxCreateConnectionTimeSeconds;\r\n\r\n    @Value(\"${maxLifeTimeMinutes:30}\")\r\n    private int maxLifeTimeMinutes;"
      line_numbers_authoritative: false
  proposed_behavior: A ReactiveHealthIndicator with the same bean name (component id r2dbc, same detail key and messages) runs SELECT 1 without blocking and, when ocrr.health.database.timeout is set, reports DOWN once the timeout expires and returns the connection to the pool. application.yml enables the probe health indicators and declares liveness = livenessState and readiness = readinessState (today's framework composition), so the database check is never part of liveness. Adding r2dbc to readiness is a separate, approval-gated configuration target pending the architecture decision on readiness gating under the shared failover-group listener.
  what_this_solves: Health calls no longer hold a boundedElastic thread during a database stall and, once the timeout is configured, finish with DOWN inside the probe budget instead of timing out at the probe; the liveness group can never restart pods because of a database outage.
  operating_scenario_impact: 'Approved target: active-standby, single active region, Azure SQL through one failover-group read-write listener (KAFKA not used). The bounded check makes database degradation in the active region visible as a prompt DOWN in aggregate health. Whether the active region''s readiness should withdraw on sustained SQL loss is the open architecture decision AF-001; until it is approved, readiness keeps today''s composition and no traffic-eligibility behavior changes.'
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: azure-sql
    effective_scope: in_scope
    step2_scope_record: in_scope (Step 2 finding dependency_context)
    remediation_allowed: true
    source: Step 1 shared_service_scope_resolution preserved in the Step 2 review and the finding dependency_context
  related_step2_items:
  - EG-002
  - EG-004
  - AF-001
  - AF-004
  controls_not_remediated_by_this_change:
  - control_id: APP-AA-007
    reason: 'not_assessed (EG-002, AF-001): readiness composition is server-delivered; the gated readiness target exists only as an approval-pending proposal and does not close the control.'
  - control_id: APP-AA-008
    reason: 'not_assessed (EG-002, EG-004): the explicit liveness group is protective configuration for this change; it does not close the control while the server-delivered keys and probe targets are unknown.'
  - control_id: SQL-006
    reason: not_assessed (EG-002, AF-001).
  - control_id: AKS-ISTIO-003
    reason: not_assessed (EG-002).
  - control_id: AKS-ISTIO-002
    reason: 'not_applicable in Step 2 (startup is not long-running): no startup group or startup-probe target is planned; startup-probe settings are external (EG-004).'
  affected_files:
  - source/src/main/java/com/safeway/ocrr/config/DatabaseHealthIndicator.java
  - source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  - source/src/main/java/com/safeway/ocrr/properties/DatabaseHealthProperties.java
  - source/src/main/resources/application.yml
  - source/src/test/java/com/safeway/ocrr/config/DatabaseHealthIndicatorTest.java
  - source/src/test/java/com/safeway/ocrr/config/ProbeGroupsConfigurationTest.java
  - source/src/test/java/com/safeway/ocrr/config/ReadinessIncludesDatabaseTest.java
  new_files:
  - source/src/main/java/com/safeway/ocrr/config/DatabaseHealthIndicator.java
  - source/src/main/java/com/safeway/ocrr/properties/DatabaseHealthProperties.java
  - source/src/test/java/com/safeway/ocrr/config/DatabaseHealthIndicatorTest.java
  - source/src/test/java/com/safeway/ocrr/config/ProbeGroupsConfigurationTest.java
  - source/src/test/java/com/safeway/ocrr/config/ReadinessIncludesDatabaseTest.java
  configuration_changes:
  - TGT-001-04
  - TGT-001-05
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-001-01
  - TGT-001-02
  - TGT-001-03
  - TGT-001-04
  - TGT-001-05
  - TGT-001-06
  - TGT-001-07
  - TGT-001-08
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-001-01
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: withdrawn, implementation_allowed_after_amendment: false}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/properties/DatabaseHealthProperties.java
      symbol: DatabaseHealthProperties
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/properties/DatabaseHealthProperties.java
      target_symbol: DatabaseHealthProperties
      replaces_or_updates_evidence_ids:
      - EV-F-001-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.properties;

        import lombok.Data;
        import org.springframework.boot.context.properties.ConfigurationProperties;
        import org.springframework.context.annotation.Configuration;

        import java.time.Duration;

        /**
         * Settings of the Azure SQL health check. While {@code timeout} is not set the check waits as long as the
         * database takes, as it always has; set it below the timeout of every probe that calls the health endpoint.
         */
        @Configuration
        @ConfigurationProperties(prefix = "ocrr.health.database")
        @Data
        public class DatabaseHealthProperties {

            /** Upper bound for one health check: connection acquisition, SELECT 1 and reading the result. */
            private Duration timeout;
        }
      narrative_explanation: 'Binds ocrr.health.database.timeout, following the existing DbProperties pattern (@Configuration + @ConfigurationProperties + Lombok). No default value is invented: an unset timeout keeps today''s unbounded wait.'
      discovery_required_reason: null
      unresolved_inputs:
      - Value of OCRR_HEALTH_DATABASE_TIMEOUT per environment (must stay below the external probe timeouts, EG-004)
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Value of OCRR_HEALTH_DATABASE_TIMEOUT per environment (must stay below the external probe timeouts, EG-004)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-001-06
    blocked_by: []
    release_gate: null
  - target_id: TGT-001-02
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: withdrawn, implementation_allowed_after_amendment: false}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/config/DatabaseHealthIndicator.java
      symbol: DatabaseHealthIndicator
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/config/DatabaseHealthIndicator.java
      target_symbol: DatabaseHealthIndicator
      replaces_or_updates_evidence_ids:
      - EV-F-001-01
      - EV-F-001-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import io.r2dbc.spi.Connection;
        import io.r2dbc.spi.ConnectionFactory;
        import org.springframework.boot.actuate.health.Health;
        import org.springframework.boot.actuate.health.ReactiveHealthIndicator;
        import reactor.core.publisher.Mono;

        import java.time.Duration;

        import static com.safeway.ocrr.constants.QualificationConstants.QUERY_FAILED;
        import static com.safeway.ocrr.constants.QualificationConstants.QUERY_OK;
        import static com.safeway.ocrr.constants.QualificationConstants.R2DBC;

        /**
         * Non-blocking Azure SQL health check. It runs SELECT 1 on a pooled connection without holding a scheduler
         * thread, reports DOWN when the optional timeout expires, and always gives the connection back to the pool,
         * also when the timeout cancels a stalled query.
         */
        public class DatabaseHealthIndicator implements ReactiveHealthIndicator {

            static final String VALIDATION_QUERY = "SELECT 1";

            private final ConnectionFactory connectionFactory;
            private final Duration timeout;

            public DatabaseHealthIndicator(ConnectionFactory connectionFactory, Duration timeout) {
                if (timeout != null && (timeout.isZero() || timeout.isNegative())) {
                    throw new IllegalArgumentException("ocrr.health.database.timeout must be positive when it is set");
                }
                this.connectionFactory = connectionFactory;
                this.timeout = timeout;
            }

            @Override
            public Mono<Health> health() {
                Mono<Object> check = Mono.usingWhen(
                        connectionFactory.create(),
                        conn -> Mono.from(conn.createStatement(VALIDATION_QUERY).execute())
                                .flatMap(result -> Mono.from(result.map((row, meta) -> row.get(0)))),
                        Connection::close);
                if (timeout != null) {
                    check = check.timeout(timeout);
                }
                return check
                        .then(Mono.fromSupplier(() -> Health.up().withDetail(R2DBC, QUERY_OK).build()))
                        .onErrorResume(e -> Mono.just(Health.down(e).withDetail(R2DBC, QUERY_FAILED).build()));
            }
        }
      narrative_explanation: 'Same query, detail key and messages as today, expressed as a reactive check: no block(), so no boundedElastic thread is held, and Mono.usingWhen closes the connection on success, error and cancellation (the timeout cancels the query). A non-positive timeout fails at startup instead of reporting DOWN on every call.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-001-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-001-06
    blocked_by: []
    release_gate: null
  - target_id: TGT-001-03
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-001'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      symbol: R2dbcConfig.r2dbcHealthIndicator
      target_state: existing_file
      anchor_evidence_id: EV-F-001-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-005
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: de7aef1c3ec95dd37987d6f2a522d03e042d05dfdec9de92e77905e30059788b
      original_line_range:
        start_line: 83
        end_line: 99
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-001-01
      original_source_excerpt: "    // Enable R2DBC health check for /actuator/health\r\n    @Bean\r\n    public HealthIndicator r2dbcHealthIndicator(ConnectionFactory connectionFactory) {\r\n        return () -> {\r\n            try {\r\n                Mono.usingWhen(\r\n                        connectionFactory.create(),\r\n                        conn -> Mono.from(conn.createStatement(\"SELECT 1\").execute())\r\n                                .flatMap(result -> Mono.from(result.map((row, meta) -> row.get(0)))),\r\n                        Connection::close\r\n                ).block();\r\n                return Health.up().withDetail(R2DBC, QUERY_OK).build();\r\n            } catch (Exception e) {\r\n                return Health.down(e).withDetail(R2DBC, QUERY_FAILED).build();\r\n            }\r\n        };\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      target_symbol: R2dbcConfig.r2dbcHealthIndicator
      replaces_or_updates_evidence_ids:
      - EV-F-001-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseHealthProperties;
        import org.springframework.boot.actuate.health.ReactiveHealthIndicator;

            // Enable R2DBC health check for /actuator/health
            @Bean
            public ReactiveHealthIndicator r2dbcHealthIndicator(ConnectionFactory connectionFactory,
                                                                DatabaseHealthProperties databaseHealthProperties) {
                return new DatabaseHealthIndicator(connectionFactory, databaseHealthProperties.getTimeout());
            }
      narrative_explanation: Replaces the blocking lambda with the reactive indicator. The bean name stays r2dbcHealthIndicator, so the health component id stays r2dbc and Spring Boot's own R2DBC contributor keeps backing off as today. The now-unused imports of HealthIndicator, Health, Mono and Connection can be removed.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-001-01
    - TGT-001-02
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-001-06
    blocked_by: []
    release_gate: null
  - target_id: TGT-001-04
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-001'}
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/application.yml
      symbol: management.endpoint.health.probes / group.liveness / group.readiness; ocrr.health.database.timeout
      target_state: existing_file
      anchor_evidence_id: EV-H-010
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-H-010
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 1
        end_line: 27
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-H-010 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/main/resources/application.yml
      target_symbol: management.endpoint.health.probes / group.liveness / group.readiness; ocrr.health.database.timeout
      replaces_or_updates_evidence_ids:
      - EV-F-001-01
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        # Added at the root of application.yml; existing keys stay unchanged.
        management:
          endpoint:
            health:
              probes:
                # Creates the livenessState and readinessState indicators on every platform, not only on Kubernetes.
                enabled: true
              group:
                # Liveness never depends on the database: a database outage must not restart pods.
                liveness:
                  include: livenessState
                # Same members as the framework probe group; adding the database check needs an architecture decision.
                readiness:
                  include: readinessState
        ocrr:
          health:
            database:
              # Blank keeps today's unbounded wait; set it below every probe timeout that calls the health endpoint.
              timeout: ${OCRR_HEALTH_DATABASE_TIMEOUT:}
      narrative_explanation: 'Declares the liveness and readiness groups explicitly with today''s framework members (verified: Spring Boot uses a user-defined liveness or readiness group instead of creating its own), so the reactive database check is never part of liveness. Precedence basis: Spring Cloud Config property sources override application.yml, so these repository values are effective only while the Config Server delivers no value for the same keys; server-side configuration is not edited.'
      discovery_required_reason: null
      unresolved_inputs:
      - Whether the Config Server delivers management.endpoint.health.* keys for ocrr-refund-qualification (EG-002)
      - Value of OCRR_HEALTH_DATABASE_TIMEOUT per environment (EG-004 probe timeouts are external)
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Whether the Config Server delivers management.endpoint.health.* keys for ocrr-refund-qualification (EG-002)
      - Value of OCRR_HEALTH_DATABASE_TIMEOUT per environment (EG-004 probe timeouts are external)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-001-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-001-07
    blocked_by: []
    release_gate: null
  - target_id: TGT-001-05
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised_text_gate_unchanged, implementation_allowed_after_amendment: false, approval_required: APR-3A-001}
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/application.yml
      symbol: management.endpoint.health.group.readiness.include
      target_state: existing_file
      anchor_evidence_id: EV-H-010
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-H-010
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 1
        end_line: 27
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-H-010 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/main/resources/application.yml
      target_symbol: management.endpoint.health.group.readiness.include
      replaces_or_updates_evidence_ids:
      - EV-F-001-01
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        # Replaces the readiness group members declared above.
        management:
          endpoint:
            health:
              group:
                readiness:
                  include: readinessState,r2dbc
      narrative_explanation: 'Makes readiness follow the bounded database check: when Azure SQL stays unreachable the pod reports not ready and receives traffic again after the check recovers, without a restart. It changes traffic eligibility of the active region under the shared failover-group listener, so the architecture review must approve it first.'
      discovery_required_reason: null
      unresolved_inputs:
      - AF-001 decision on readiness gating on Azure SQL under the shared failover-group listener
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-001
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - architecture_governance_review
        approval_reason: Adding the database check to readiness changes traffic eligibility of the active region; Step 2 routed this decision (AF-001) to architecture governance because the listener is shared by both regions and cached configuration plus the default cohort can still answer requests.
      implementation_allowed: false
      unresolved_inputs:
      - AF-001 decision on readiness gating on Azure SQL under the shared failover-group listener
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-001-04
    - TGT-001-03
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-001-08
    blocked_by:
    - APR-3A-001
    release_gate: null
  - target_id: TGT-001-06
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, revised_repository_path: source/src/test/java/com/safeway/ocrr/config/R2dbcHealthContributorTest.java, authoritative_code: 'SME Amendment: CHANGE-AA-001'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/config/DatabaseHealthIndicatorTest.java
      symbol: DatabaseHealthIndicatorTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/config/DatabaseHealthIndicatorTest.java
      target_symbol: DatabaseHealthIndicatorTest
      replaces_or_updates_evidence_ids:
      - EV-F-001-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import io.r2dbc.spi.Connection;
        import io.r2dbc.spi.ConnectionFactory;
        import io.r2dbc.spi.Result;
        import io.r2dbc.spi.Statement;
        import org.junit.jupiter.api.BeforeEach;
        import org.junit.jupiter.api.Test;
        import com.safeway.ocrr.properties.DatabaseHealthProperties;
        import org.springframework.boot.actuate.health.Status;
        import org.springframework.boot.autoconfigure.AutoConfigurations;
        import org.springframework.boot.autoconfigure.context.ConfigurationPropertiesAutoConfiguration;
        import org.springframework.boot.test.context.runner.ApplicationContextRunner;
        import reactor.core.publisher.Mono;
        import reactor.test.StepVerifier;

        import java.time.Duration;
        import java.util.function.BiFunction;

        import static org.assertj.core.api.Assertions.assertThat;
        import static org.junit.jupiter.api.Assertions.assertThrows;
        import static org.mockito.ArgumentMatchers.any;
        import static org.mockito.Mockito.doReturn;
        import static org.mockito.Mockito.mock;
        import static org.mockito.Mockito.verify;
        import static org.mockito.Mockito.when;

        class DatabaseHealthIndicatorTest {

            private final ConnectionFactory connectionFactory = mock(ConnectionFactory.class);
            private final Connection connection = mock(Connection.class);
            private final Statement statement = mock(Statement.class);

            @BeforeEach
            void setUp() {
                doReturn(Mono.just(connection)).when(connectionFactory).create();
                when(connection.createStatement(DatabaseHealthIndicator.VALIDATION_QUERY)).thenReturn(statement);
                doReturn(Mono.empty()).when(connection).close();
            }

            @Test
            void reportsUpWithTheExistingDetailWhenTheQuerySucceeds() {
                Result result = mock(Result.class);
                doReturn(Mono.just(result)).when(statement).execute();
                doReturn(Mono.just(1)).when(result).map(any(BiFunction.class));

                StepVerifier.create(new DatabaseHealthIndicator(connectionFactory, Duration.ofSeconds(1)).health())
                        .assertNext(health -> {
                            assertThat(health.getStatus()).isEqualTo(Status.UP);
                            assertThat(health.getDetails()).containsEntry("r2dbc", "Validation query is successful.");
                        })
                        .verifyComplete();
                verify(connection).close();
            }

            @Test
            void reportsDownWhenTheTimeoutExpiresAndReleasesTheConnection() {
                doReturn(Mono.never()).when(statement).execute();

                StepVerifier.withVirtualTime(() -> new DatabaseHealthIndicator(connectionFactory, Duration.ofSeconds(2)).health())
                        .expectSubscription()
                        .expectNoEvent(Duration.ofMillis(1999))
                        .thenAwait(Duration.ofMillis(1))
                        .assertNext(health -> {
                            assertThat(health.getStatus()).isEqualTo(Status.DOWN);
                            assertThat(health.getDetails()).containsEntry("r2dbc", "Validation query failed.");
                        })
                        .verifyComplete();
                verify(connection).close();
            }

            @Test
            void reportsDownWhenTheQueryFails() {
                doReturn(Mono.error(new IllegalStateException("connection reset"))).when(statement).execute();

                StepVerifier.create(new DatabaseHealthIndicator(connectionFactory, Duration.ofSeconds(1)).health())
                        .assertNext(health -> assertThat(health.getStatus()).isEqualTo(Status.DOWN))
                        .verifyComplete();
                verify(connection).close();
            }

            @Test
            void waitsForTheDatabaseWhenNoTimeoutIsConfigured() {
                doReturn(Mono.never()).when(statement).execute();

                StepVerifier.withVirtualTime(() -> new DatabaseHealthIndicator(connectionFactory, null).health())
                        .expectSubscription()
                        .expectNoEvent(Duration.ofHours(1))
                        .thenCancel()
                        .verify();
            }

            @Test
            void rejectsANonPositiveTimeout() {
                assertThrows(IllegalArgumentException.class, () -> new DatabaseHealthIndicator(connectionFactory, Duration.ZERO));
            }

            @Test
            void healthBeanUsesTheTimeoutBoundFromConfiguration() {
                doReturn(Mono.never()).when(statement).execute();
                new ApplicationContextRunner()
                        .withConfiguration(AutoConfigurations.of(ConfigurationPropertiesAutoConfiguration.class))
                        .withUserConfiguration(DatabaseHealthProperties.class)
                        .withPropertyValues("ocrr.health.database.timeout=2s")
                        .run(context -> {
                            DatabaseHealthProperties properties = context.getBean(DatabaseHealthProperties.class);
                            assertThat(properties.getTimeout()).isEqualTo(Duration.ofSeconds(2));
                            StepVerifier.withVirtualTime(() -> new R2dbcConfig().r2dbcHealthIndicator(connectionFactory, properties).health())
                                    .expectSubscription()
                                    .thenAwait(Duration.ofSeconds(2))
                                    .assertNext(health -> assertThat(health.getStatus()).isEqualTo(Status.DOWN))
                                    .verifyComplete();
                        });
            }

            @Test
            void blankTimeoutBindsAsUnset() {
                new ApplicationContextRunner()
                        .withConfiguration(AutoConfigurations.of(ConfigurationPropertiesAutoConfiguration.class))
                        .withUserConfiguration(DatabaseHealthProperties.class)
                        .withPropertyValues("ocrr.health.database.timeout=")
                        .run(context -> assertThat(context.getBean(DatabaseHealthProperties.class).getTimeout()).isNull());
            }
        }
      narrative_explanation: 'Proves the bound with virtual time: a stalled query yields DOWN exactly at the timeout and the connection is closed; success and failure keep the existing detail messages; an unset timeout keeps today''s wait; the health bean takes the timeout bound from ocrr.health.database.timeout, and a blank value binds as unset.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-001-01
    - TGT-001-02
    - TGT-001-03
    validates_target_ids:
    - TGT-001-01
    - TGT-001-02
    - TGT-001-03
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-001-07
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/config/ProbeGroupsConfigurationTest.java
      symbol: ProbeGroupsConfigurationTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/config/ProbeGroupsConfigurationTest.java
      target_symbol: ProbeGroupsConfigurationTest
      replaces_or_updates_evidence_ids:
      - EV-F-001-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import org.junit.jupiter.api.Test;
        import org.springframework.boot.actuate.autoconfigure.availability.AvailabilityHealthContributorAutoConfiguration;
        import org.springframework.boot.actuate.autoconfigure.availability.AvailabilityProbesAutoConfiguration;
        import org.springframework.boot.actuate.autoconfigure.endpoint.EndpointAutoConfiguration;
        import org.springframework.boot.actuate.autoconfigure.endpoint.web.WebEndpointAutoConfiguration;
        import org.springframework.boot.actuate.autoconfigure.health.HealthContributorAutoConfiguration;
        import org.springframework.boot.actuate.autoconfigure.health.HealthEndpointAutoConfiguration;
        import org.springframework.boot.actuate.health.Health;
        import org.springframework.boot.actuate.health.HealthEndpointGroup;
        import org.springframework.boot.actuate.health.HealthEndpointGroups;
        import org.springframework.boot.actuate.health.ReactiveHealthIndicator;
        import org.springframework.boot.autoconfigure.AutoConfigurations;
        import org.springframework.boot.autoconfigure.availability.ApplicationAvailabilityAutoConfiguration;
        import org.springframework.boot.env.YamlPropertySourceLoader;
        import org.springframework.boot.test.context.runner.ReactiveWebApplicationContextRunner;
        import org.springframework.core.io.ClassPathResource;
        import reactor.core.publisher.Mono;

        import java.io.IOException;
        import java.io.UncheckedIOException;

        import static org.assertj.core.api.Assertions.assertThat;

        class ProbeGroupsConfigurationTest {

            static ReactiveWebApplicationContextRunner withApplicationYaml(ReactiveHealthIndicator databaseCheck) {
                return new ReactiveWebApplicationContextRunner()
                        .withInitializer(context -> {
                            try {
                                new YamlPropertySourceLoader().load("application.yml", new ClassPathResource("application.yml"))
                                        .forEach(source -> context.getEnvironment().getPropertySources().addLast(source));
                            } catch (IOException e) {
                                throw new UncheckedIOException(e);
                            }
                        })
                        .withConfiguration(AutoConfigurations.of(ApplicationAvailabilityAutoConfiguration.class,
                                EndpointAutoConfiguration.class, WebEndpointAutoConfiguration.class,
                                HealthContributorAutoConfiguration.class, HealthEndpointAutoConfiguration.class,
                                AvailabilityHealthContributorAutoConfiguration.class, AvailabilityProbesAutoConfiguration.class))
                        .withBean("r2dbcHealthIndicator", ReactiveHealthIndicator.class, () -> databaseCheck);
            }

            @Test
            void livenessContainsOnlyTheLivenessStateNeverTheDatabaseCheck() {
                withApplicationYaml(() -> Mono.just(Health.down().build())).run(context -> {
                    HealthEndpointGroup liveness = context.getBean(HealthEndpointGroups.class).get("liveness");
                    assertThat(liveness).isNotNull();
                    assertThat(liveness.isMember("livenessState")).isTrue();
                    assertThat(liveness.isMember("r2dbc")).isFalse();
                });
            }

            @Test
            void readinessContainsTheReadinessState() {
                withApplicationYaml(() -> Mono.just(Health.down().build())).run(context -> {
                    HealthEndpointGroup readiness = context.getBean(HealthEndpointGroups.class).get("readiness");
                    assertThat(readiness).isNotNull();
                    assertThat(readiness.isMember("readinessState")).isTrue();
                });
            }
        }
      narrative_explanation: Loads the repository application.yml into a minimal actuator context and checks the declared group members; it does not pin whether readiness contains the database check, so it stays valid before and after the approval-gated readiness change.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-001-04
    validates_target_ids:
    - TGT-001-04
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-001-08
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/config/ReadinessIncludesDatabaseTest.java
      symbol: ReadinessIncludesDatabaseTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/config/ReadinessIncludesDatabaseTest.java
      target_symbol: ReadinessIncludesDatabaseTest
      replaces_or_updates_evidence_ids:
      - EV-F-001-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import org.junit.jupiter.api.Test;
        import org.springframework.boot.actuate.endpoint.ApiVersion;
        import org.springframework.boot.actuate.endpoint.SecurityContext;
        import org.springframework.boot.actuate.endpoint.web.WebServerNamespace;
        import org.springframework.boot.actuate.health.Health;
        import org.springframework.boot.actuate.health.ReactiveHealthEndpointWebExtension;
        import org.springframework.boot.availability.AvailabilityChangeEvent;
        import org.springframework.boot.availability.LivenessState;
        import org.springframework.boot.availability.ReadinessState;
        import reactor.core.publisher.Mono;

        import java.util.concurrent.atomic.AtomicReference;

        import static org.assertj.core.api.Assertions.assertThat;

        class ReadinessIncludesDatabaseTest {

            /** HTTP status a probe receives from the reactive health endpoint for the given group. */
            private static int probeStatus(ReactiveHealthEndpointWebExtension health, String group) {
                return health.health(ApiVersion.V3, WebServerNamespace.SERVER, SecurityContext.NONE, group).block().getStatus();
            }

            @Test
            void readinessFollowsTheDatabaseCheckAndRecoversWithoutRestart() {
                AtomicReference<Health> database = new AtomicReference<>(Health.down().build());
                ProbeGroupsConfigurationTest.withApplicationYaml(() -> Mono.fromSupplier(database::get))
                        .run(context -> {
                            // An application context runner publishes no availability events, so the test sets both states.
                            AvailabilityChangeEvent.publish(context, LivenessState.CORRECT);
                            AvailabilityChangeEvent.publish(context, ReadinessState.ACCEPTING_TRAFFIC);
                            ReactiveHealthEndpointWebExtension health = context.getBean(ReactiveHealthEndpointWebExtension.class);

                            assertThat(probeStatus(health, "readiness")).isEqualTo(503);
                            assertThat(probeStatus(health, "liveness")).isEqualTo(200);

                            database.set(Health.up().build());
                            assertThat(probeStatus(health, "readiness")).isEqualTo(200);
                        });
            }
        }
      narrative_explanation: 'Uses the reactive health endpoint that serves the probe paths: once r2dbc is a readiness member, readiness answers 503 while the database check is DOWN, liveness keeps answering 200, and readiness answers 200 again after the check recovers, in the same context without a restart.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-001
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - architecture_governance_review
        approval_reason: Adding the database check to readiness changes traffic eligibility of the active region; Step 2 routed this decision (AF-001) to architecture governance because the listener is shared by both regions and cached configuration plus the default cohort can still answer requests.
      implementation_allowed: false
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-001-05
    - TGT-001-07
    validates_target_ids:
    - TGT-001-05
    validated_by_test_target_ids: []
    blocked_by:
    - APR-3A-001
    - target:TGT-001-05
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-001-06
    test_symbol: DatabaseHealthIndicatorTest
    validates_target_ids:
    - TGT-001-01
    - TGT-001-02
    - TGT-001-03
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-001-07
    test_symbol: ProbeGroupsConfigurationTest
    validates_target_ids:
    - TGT-001-04
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-001-08
    test_symbol: ReadinessIncludesDatabaseTest
    validates_target_ids:
    - TGT-001-05
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: false
    blocked_by:
    - APR-3A-001
    - target:TGT-001-05
  acceptance_criteria:
  - With ocrr.health.database.timeout set, a stalled validation query makes the r2dbc component DOWN no later than the timeout and the connection is closed (returned to the pool).
  - With the timeout unset, the r2dbc component waits for the database as before, without occupying a boundedElastic thread.
  - The r2dbc component keeps its id, detail key r2dbc and the messages 'Validation query is successful.' / 'Validation query failed.'.
  - The liveness group contains livenessState and never r2dbc; the readiness group contains readinessState.
  - 'After approval APR-3A-001 only: readiness contains r2dbc, reports DOWN while the database check is DOWN, and returns to UP after the database check recovers without a restart.'
  validation_commands:
  - mvn -f source/pom.xml -Dtest=DatabaseHealthIndicatorTest,ProbeGroupsConfigurationTest test
  - 'After approval APR-3A-001 only: mvn -f source/pom.xml -Dtest=ReadinessIncludesDatabaseTest test'
  risks:
  - 'Repository-local management.endpoint.health.* values are effective only while the Config Server delivers no value for the same keys (Spring Cloud Config precedence: remote property sources override application.yml); EG-002 stays open until the server-side configuration is supplied.'
  - Explicit groups inherit the health endpoint's show-details setting (delivered externally, EG-002); with show-details always the probe responses would list their member components.
  - The timeout value must stay below every probe timeout that calls the health endpoint; probe timings are external (EG-004).
  compatibility_considerations:
  - Component id r2dbc, detail key and messages are unchanged; Boot's own r2dbc contributor still backs off because the bean name is unchanged.
  - On AKS the declared groups have the same members as the framework probe groups; off Kubernetes the probe indicators and group paths now also exist.
  rollback_considerations:
  - Revert R2dbcConfig.r2dbcHealthIndicator and remove the management.endpoint.health block; unset OCRR_HEALTH_DATABASE_TIMEOUT to keep the unbounded behavior without a code rollback.
  depends_on_change_ids: []
  required_by_change_ids: []
  pre_amendment_required_by_change_ids:
  - CHANGE-AA-008
  release_gates:
  - OCRR_HEALTH_DATABASE_TIMEOUT set per environment below the external readiness and liveness probe timeouts (EG-004).
  - Config Server configuration confirmed to deliver no conflicting management.endpoint.health.* keys, or the same values placed there (EG-002).
  approval_summary:
  - register_id: APR-3A-001
    kind: approval
    required_approvers:
    - architecture_governance_review
    status: not_available
    target_ids:
    - TGT-001-05
    - TGT-001-08
  open_questions:
  - id: OQ-3A-001
    question: 'AF-001 architecture decision: should the active region''s readiness withdraw on sustained Azure SQL loss under the shared failover-group listener (enables TGT-001-05 and TGT-001-08)?'
    owner: architecture_governance_review
  - id: OQ-3A-002
    question: Value of OCRR_HEALTH_DATABASE_TIMEOUT per environment, below the external probe timeouts.
    owner: platform_owner
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-002: Keep today's default-cohort response during a database failure, as the application owner decided, and make every such fallback observable through a tagged counter and a structured warning that tells a lookup failure apart from a missing cohort.

* Finding `F-002` (resiliency, severity high), primary control `APP-REACT-003`; priority **P1** under `P1-RCV-008`; wave 1; complexity low.
* Allowed now (amended): TGT-002-01, TGT-002-02, TGT-002-03. Approval pending: none. Targeted discovery: none.
* Depends on: none. Required by: none.
* Human SME amendment: AMEND-2026-12-01-004 (content). The amendment record below is authoritative for Step 4.

#### SME Amendment: CHANGE-AA-002

```yaml
sme_amendment:
  change_id: CHANGE-AA-002
  amendment_ids: [AMEND-2026-12-01-004]
  priority_changed: false
  classification_changed: false
  wave_changed: false
  business_decision_preserved: UD-3A-001 (default cohort still returned; observability only)
  amended_objective: Make every default-cohort response observable and distinguishable (database or mapping failure versus missing cohort) through a tagged counter, without changing the response, the eligibility decision or the API.
  amended_proposed_behavior: On both default paths the service increments ocrr.cohort.default.responses with tag reason=lookup_error (and the exception type) or reason=not_found. The existing error log already records each lookup failure, so no additional structured warning is written. MeterRegistry is a required injection.
  allowed_target_ids: [TGT-002-01, TGT-002-02, TGT-002-03]
  approval_pending_target_ids: []
  withdrawn_target_ids: []
  targeted_discovery_target_ids: []
  target_amendments:
  - target_id: TGT-002-01
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
    symbol: CustomerCohortService.getCustomerCohort / countDefaultCohort
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import io.micrometer.core.instrument.Counter;
      import io.micrometer.core.instrument.MeterRegistry;

          static final String DEFAULT_COHORT_METRIC = "ocrr.cohort.default.responses";

          @Autowired
          private MeterRegistry meterRegistry;

          public Mono<CustomerCohortResponse> getCustomerCohort(String requestId, String source, String uuid) {
              if (isBlank(requestId) || isBlank(source) || isBlank(uuid)) {
                  log.error("Cohort validation failed for " + SUFFIX, requestId, uuid, source);
                  return Mono.error(new IllegalArgumentException("Invalid cohort request parameters"));
              }

              log.info(FETCHING_COHORT_MSG, requestId, uuid, source);
              Instant startTime = Instant.now();

              return cohortRepository.findByCustomerUuid(uuid)
                      .map(entity -> toCohortResponse(requestId, entity))
                      .doOnNext(resp -> log.info(SUCCESS_COHORT_MSG, requestId, uuid, source))
                      .switchIfEmpty(Mono.fromCallable(() -> defaultCohortResponse(requestId, uuid, source))
                              .doOnNext(resp -> {
                                  log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source);
                                  countDefaultCohort("not_found", "none");
                              }))
                      .onErrorResume(throwable -> {
                          log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());
                          // The default cohort is still returned on purpose; the counter makes the fallback visible.
                          countDefaultCohort("lookup_error", throwable.getClass().getSimpleName());
                          return Mono.just(defaultCohortResponse(requestId, uuid, source));
                      })
                      .doFinally(signalType -> {
                          long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();
                          log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);
                      });
          }

          private void countDefaultCohort(String reason, String errorType) {
              Counter.builder(DEFAULT_COHORT_METRIC)
                      .description("Cohort responses built from the default cohort instead of a stored customer profile")
                      .tag("reason", reason)
                      .tag("error", errorType)
                      .register(meterRegistry)
                      .increment();
          }
    narrative_explanation: Responses do not change; the default cohort is still returned on both paths. Compared with version 1.0, the structured warning, its message constant and the Metrics.globalRegistry fallback are dropped; MeterRegistry is a required injection, so every test that builds the service without Spring must supply a registry (TGT-002-02 already does; TGT-002-03 covers the existing test class).
  - target_id: TGT-002-02
    disposition: retained
    implementation_allowed_after_amendment: true
    note: Unchanged code; it injects a SimpleMeterRegistry through ReflectionTestUtils and never asserted the dropped warning.
  - target_id: TGT-002-03
    disposition: added
    implementation_allowed_after_amendment: true
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    repository_path: source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java
    symbol: CustomerCohortServiceTest (meter registry for the required injection)
    target_state: existing_file
    anchor_evidence_id: EV-F-002-04
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import io.micrometer.core.instrument.MeterRegistry;
      import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
      import org.mockito.Spy;

          // @InjectMocks injects this registry, so the error and not-found paths can count their default cohorts.
          @Spy
          private MeterRegistry meterRegistry = new SimpleMeterRegistry();
    narrative_explanation: The existing JUnit 4 class builds the service with @InjectMocks; without a registry, the counter call inside onErrorResume would throw and testGetCustomerCohort_Timeout and testGetCustomerCohort_OtherError would no longer return the default cohort. Existing test methods stay unchanged.
    change_boundary: {classification: test_only, approval_required: false, implementation_allowed: true}
    library_resolution: {capability: metrics, approved_library: micrometer, approval_status: approved, dependency_change_required: false}
    validates_target_ids: [TGT-002-01]
  amended_proposed_tests:
  - {test_target_id: TGT-002-02, test_symbol: CustomerCohortServiceFallbackMetricsTest, validates_target_ids: [TGT-002-01], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-002-03, test_symbol: CustomerCohortServiceTest, validates_target_ids: [TGT-002-01], priority: P1, implementation_allowed: true, blocked_by: []}
  amended_acceptance_criteria:
  - A repository error still returns the default cohort (Low, zero metrics) with the same response shape and completes successfully.
  - That error increments ocrr.cohort.default.responses{reason=lookup_error,error=<exception type>} once; the existing error log line is unchanged and no additional log line is added.
  - An empty repository result increments ocrr.cohort.default.responses{reason=not_found,error=none} and no lookup_error counter.
  - A stored cohort increments no counter.
  - The existing CustomerCohortServiceTest methods keep passing with the injected registry.
  amended_validation_commands:
  - mvn -f source/pom.xml -Dtest=CustomerCohortServiceFallbackMetricsTest,CustomerCohortServiceTest test
  amended_affected_files:
  - source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
  - source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceFallbackMetricsTest.java (new)
  - source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java
  amended_rollback_considerations:
  - Remove the counter calls and the MeterRegistry field; responses are identical either way.
  release_gates_unchanged: true
  open_questions_unchanged: [OQ-3A-003]
```

Pre-amendment change record (version 1.0, retained for history; superseded where the amendment above differs):

```yaml
change:
  change_id: CHANGE-AA-002
  sme_amendment_ref: 'AMEND-2026-12-01-004 (see SME Amendment: CHANGE-AA-002; authoritative)'
  disposition: planned
  plan_version: '1.1'
  finding_ids:
  - F-002
  primary_finding_id: F-002
  primary_control_id: APP-REACT-003
  related_control_ids:
  - APP-CORRECT-002
  - APP-FALLBACK-001
  - AKS-ISTIO-015
  category: failure_observability
  severity_from_step2: high
  assessment_domains:
  - application_code
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - fault_tolerance
    - failure_observability
    failure_scenario: 'CFS-001/CFS-002: Azure SQL outage, slowness or failover-group failover while pods keep serving.'
    target_architecture_element: TAE-002 Azure SQL authoritative business state
    causal_mechanism: onErrorResume replaces every repository error with a success-shaped default cohort that feeds the decision
    material_impact: Eligibility decisions during a database failure are computed from default data and returned as success, hiding the failure of the authoritative-state read from callers and preventing them from retrying or holding the request.
    non_resiliency_category: not_applicable
    classification_rationale: The failure scenario (authoritative-state outage or failover) causally produces undetectable degraded decisions; impact is specific to failure handling of the authoritative dependency, not a general correctness concern.
  resiliency_related: true
  priority:
    value: P1
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P1-RCV-008
    secondary_rule_ids: []
    rationale: CustomerCohortService replaces every repository error with a success-shaped default cohort that feeds the eligibility decision; the only trace is a free-text error log line, there is no metric, marker or health effect, so operators cannot reliably detect that the authoritative-state read is failing or verify that it recovered (P1-RCV-008). The application owner decided (AF-003, 2026-11-19) to keep the response behavior, so the remediation is limited to making the fallback detectable.
    p0_elevation_evaluation: 'P0-DUR-002 not applicable: the path is a read and no work is durably accepted. P0-AA-006 and P0-RCV-001: no authoritative state is written. P0-AA-004: no readiness mechanism is involved. P0-AA-001/002/003/005/007, P0-DUR-001/003 and P0-SEC-001: not applicable to this root cause.'
    severity_used_as_sole_input: false
    calculated_priority: P1
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 1
  complexity: low
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-002-01
    - TGT-002-02
    - TGT-002-03
    approval_pending_target_ids: []
    withdrawn_target_ids: []
    targeted_discovery_target_ids: []
    amended_by: AMEND-2026-12-01-004
    pre_amendment_allowed_target_ids: [TGT-002-01, TGT-002-02]
    rule: Step 4 implements only the allowed_target_ids above, using the SME amendment code for revised and added targets.
  objective: Make every default-cohort response observable and distinguishable (database or mapping failure versus missing cohort) without changing the response, the eligibility decision or the API.
  existing_behavior:
    description: getCustomerCohort maps any repository error to defaultCohortResponse (cohort Low, zero metrics) with onErrorResume and logs only the error message; an empty result returns the same default with a warning. Callers and operators cannot tell a failure-produced default from a real cohort.
    observed_behavior_step2: CustomerCohortService.getCustomerCohort maps any error from cohortRepository.findByCustomerUuid to defaultCohortResponse (cohort Low, all metrics zero) with onErrorResume, logging only the message. RefundQualificationService zips this result with channel and policy configuration and builds the eligibility decision from it. GET /cohort/{uuid} returns the same default with a success status. The existing test CustomerCohortServiceTest asserts the default for TimeoutException and RuntimeException, so the behavior is intentional in code, but callers cannot tell a default produced by a database failure from a real cohort.
    risk_statement_step2: During an Azure SQL outage or failover (CFS-001, CFS-002), POST /refund/eligibility keeps returning success responses whose decisions are computed from the default cohort instead of the customer's stored profile, and GET /cohort/{uuid} returns default data as success. Channel and policy configuration usually come from never-expiring caches, so the request path appears healthy while the authoritative-state read is failing, and the degraded decisions are not distinguishable or recoverable afterwards.
    required_behavior_step2: 'A database failure on the cohort path is surfaced distinctly from a cohort that does not exist: either propagated as a dependency failure, or returned as an explicitly marked degraded result with a metric and an approved business rule. The not-found default for a missing row can stay.'
    validation_expectation_step2: Tests show that a repository error produces the agreed failure or degraded marker (not an unmarked default), while an empty result still produces the not-found default.
    evidence_boundary_step2: Changing the response for database failures alters caller-visible business behavior; the acceptable outcome is a product decision (AF-003). Business-logic approval is a separate Step 3A dimension.
    evidence:
    - evidence_id: EV-F-002-01
      inventory_evidence_ref: EV-B-025
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
      symbol: onErrorResume
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 9857c82c342cf5bb0d77734c8f91ffc4ba522de9a9639d12bc7f396a962cc9c8
      source_file_sha256: 2e92bf33e090efa90e731c1a92d77e61a8ddeba6be05932dd5f3fe59cdeb3d22
      original_line_range:
        start_line: 45
        end_line: 67
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "    public Mono<CustomerCohortResponse> getCustomerCohort(String requestId, String source, String uuid) {\r\n        if (isBlank(requestId) || isBlank(source) || isBlank(uuid)) {\r\n            log.error(\"Cohort validation failed for \" + SUFFIX, requestId, uuid, source);\r\n            return Mono.error(new IllegalArgumentException(\"Invalid cohort request parameters\"));\r\n        }\r\n\r\n        log.info(FETCHING_COHORT_MSG, requestId, uuid, source);\r\n        Instant startTime = Instant.now();\r\n\r\n        return cohortRepository.findByCustomerUuid(uuid)\r\n                .map(entity -> toCohortResponse(requestId, entity))\r\n                .doOnNext(resp -> log.info(SUCCESS_COHORT_MSG, requestId, uuid, source))\r\n                .switchIfEmpty(Mono.fromCallable(() -> defaultCohortResponse(requestId, uuid, source))\r\n                        .doOnNext(resp -> log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source)))\r\n                .onErrorResume(throwable -> {\r\n                    log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());\r\n                    return Mono.just(defaultCohortResponse(requestId, uuid, source));\r\n                })\r\n                .doFinally(signalType -> {\r\n                    long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();\r\n                    log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);\r\n                });\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-002-02
      inventory_evidence_ref: EV-B-027
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
      symbol: defaultCohortResponse
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 1d8d2ba978449043362ddb0966cf628b7e975c451476882424802a24471a5a34
      source_file_sha256: 2e92bf33e090efa90e731c1a92d77e61a8ddeba6be05932dd5f3fe59cdeb3d22
      original_line_range:
        start_line: 102
        end_line: 117
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    private CustomerCohortResponse defaultCohortResponse(String requestId, String uuid, String source) {\r\n        log.info(RETURNING_DEFAULT_COHORT_MSG, requestId, uuid, source);\r\n        return CustomerCohortResponse.builder()\r\n                .requestId(requestId)\r\n                .updatedDate(now(UTC).toString())\r\n                .customer(Customer.builder()\r\n                        .customeruuid(uuid)\r\n                        .customerCohort(DEFAULT_COHORT)\r\n                        .build())\r\n                .metrics(Metric.builder()\r\n                        .totalSales(BigDecimal.ZERO)\r\n                        .totalOrdersRefundedPercent(BigDecimal.ZERO)\r\n                        .totalAmountRefundedPercent(BigDecimal.ZERO)\r\n                        .build())\r\n                .build();\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-002-03
      inventory_evidence_ref: EV-B-030
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
      symbol: timeout
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: cbc2bd2de9d62a96a74a084144fbc119f45bfbef64f06e696e2634ddcdd86586
      source_file_sha256: dfca0edbb49d7964cb2eff562f570a67d150631b8386e7c9159ffb8c66bf42f3
      original_line_range:
        start_line: 52
        end_line: 78
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    public Mono<RefundQualificationResponse> getRefundQualification(RefundQualificationRequest request) {\r\n        if (request == null) {\r\n            log.warn(\"Validation failed: RefundQualificationRequest is null\");\r\n            return Mono.error(new IllegalArgumentException(\"RefundQualificationRequest cannot be null\"));\r\n        }\r\n        if (equalsIgnoreCase(request.getRefundCategory(), REFUND_CATEGORY) && CollectionUtils.isEmpty(request.getItems())) {\r\n            log.warn(\"Validation failed: Items empty for refund category\");\r\n            return Mono.error(new IllegalArgumentException(\"Invalid payload - items cannot be empty for refund category\"));\r\n        }\r\n        String orderId = request.getOrderId();\r\n        String refundId = request.getRefundId();\r\n        String refundOrigin = request.getRefundOrigin();\r\n        String customerUuid = request.getCustomeruuid();\r\n        log.info(FETCHING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin);\r\n\r\n        return Mono.zip(\r\n                        cohortService.getCustomerCohort(refundId, refundOrigin, customerUuid),\r\n                        channelConfigService.getChannelConfigurationByChannel(refundOrigin).collectList(),\r\n                        policyConfigService.getAllPolicy().collectList()\r\n                )\r\n                .map(tuple -> buildQualificationResponse(request, tuple))\r\n                .timeout(ofSeconds(TIMEOUT_SECONDS))\r\n                .onErrorResume(throwable -> {\r\n                    log.error(ERROR_PROCESSING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin, throwable);\r\n                    return handleError(refundId, refundOrigin, customerUuid, throwable);\r\n                });\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-002-04
      inventory_evidence_ref: EV-B-063
      evidence_origin: repository_owned
      repository_path: source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java
      symbol: TimeoutException
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 2076b825ff847fa6b2a4b98126e7b8a4a678bf072f43f191de19015587c08f7b
      source_file_sha256: e2304a1f5b091fd6eff176531e378266ee8470e436c6a731e4543209dfe22b90
      original_line_range:
        start_line: 59
        end_line: 84
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @Test\r\n    public void testGetCustomerCohort_Timeout() {\r\n        String requestId = \"req123\";\r\n        String source = \"testSource\";\r\n        String uuid = \"uuidTimeout\";\r\n        Mockito.when(cohortRepository.findByCustomerUuid(uuid))\r\n                .thenReturn(Mono.error(new TimeoutException(\"Timeout\")));\r\n        StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))\r\n                .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && \"Low\".equals(resp.getCustomer().getCustomerCohort()))\r\n                .expectComplete()\r\n                .verify();\r\n    }\r\n\r\n    @Test\r\n    public void testGetCustomerCohort_OtherError() {\r\n        String requestId = \"req123\";\r\n        String source = \"testSource\";\r\n        String uuid = \"uuidError\";\r\n        RuntimeException runtimeException = new RuntimeException(\"DB error\");\r\n        Mockito.when(cohortRepository.findByCustomerUuid(uuid))\r\n                .thenReturn(Mono.error(runtimeException));\r\n        StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))\r\n                .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && \"Low\".equals(resp.getCustomer().getCustomerCohort()))\r\n                .expectComplete()\r\n                .verify();\r\n    }"
      line_numbers_authoritative: false
  proposed_behavior: On both default paths the service increments the counter ocrr.cohort.default.responses with tag reason=lookup_error (and the exception type) or reason=not_found, and on the failure path also writes a structured warning (fallback=default_cohort reason=lookup_error requestId source errorType). The response, its shape, the eligibility decision and the existing log lines stay exactly as today.
  what_this_solves: Operators can alert on and trend default cohorts produced by database failures, separate them from customers without a stored cohort, and confirm that they stop after the database recovers.
  operating_scenario_impact: 'Approved target: active-standby with Azure SQL as authoritative state. During an Azure SQL outage or failover-group failover the eligibility API keeps answering from the default cohort (business decision AF-003); the counter makes the duration and volume of degraded decisions in the active region measurable.'
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  business_decision_record:
    id: UD-3A-001
    ref: AF-003
    decided_by: application owner (user), recorded by the orchestrator
    decided_at: '2026-11-19'
    decision: Keep today's silent default-cohort behavior during a database failure, but make it observable (for example a metric counter and a structured warning log that identifies the fallback). Do not plan a change that fails the request or alters the eligibility decision or response shape for F-002.
    provenance: User instruction for the Step 3A invocation on 2026-11-19 (orchestrator record of the AF-003 product decision).
  remediation_scope_validation:
  - service_key: azure-sql
    effective_scope: in_scope
    step2_scope_record: in_scope (Step 2 finding dependency_context)
    remediation_allowed: true
    source: Step 1 shared_service_scope_resolution preserved in the Step 2 review and the finding dependency_context
  related_step2_items:
  - AF-003
  - EG-014
  controls_not_remediated_by_this_change:
  - control_id: APP-CORRECT-002
    reason: Response semantics unchanged by decision UD-3A-001 (AF-003); no target fails the request or marks the response.
  - control_id: AKS-ISTIO-015
    reason: Fallback stays success-shaped by decision UD-3A-001; the counter covers the observability part only.
  affected_files:
  - source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
  - source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceFallbackMetricsTest.java
  new_files:
  - source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceFallbackMetricsTest.java
  configuration_changes: []
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-002-01
  - TGT-002-02
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-002-01
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-002'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
      symbol: CustomerCohortService.getCustomerCohort
      target_state: existing_file
      anchor_evidence_id: EV-F-002-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-025
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 9857c82c342cf5bb0d77734c8f91ffc4ba522de9a9639d12bc7f396a962cc9c8
      original_line_range:
        start_line: 45
        end_line: 67
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-002-01
      original_source_excerpt: "    public Mono<CustomerCohortResponse> getCustomerCohort(String requestId, String source, String uuid) {\r\n        if (isBlank(requestId) || isBlank(source) || isBlank(uuid)) {\r\n            log.error(\"Cohort validation failed for \" + SUFFIX, requestId, uuid, source);\r\n            return Mono.error(new IllegalArgumentException(\"Invalid cohort request parameters\"));\r\n        }\r\n\r\n        log.info(FETCHING_COHORT_MSG, requestId, uuid, source);\r\n        Instant startTime = Instant.now();\r\n\r\n        return cohortRepository.findByCustomerUuid(uuid)\r\n                .map(entity -> toCohortResponse(requestId, entity))\r\n                .doOnNext(resp -> log.info(SUCCESS_COHORT_MSG, requestId, uuid, source))\r\n                .switchIfEmpty(Mono.fromCallable(() -> defaultCohortResponse(requestId, uuid, source))\r\n                        .doOnNext(resp -> log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source)))\r\n                .onErrorResume(throwable -> {\r\n                    log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());\r\n                    return Mono.just(defaultCohortResponse(requestId, uuid, source));\r\n                })\r\n                .doFinally(signalType -> {\r\n                    long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();\r\n                    log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);\r\n                });\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
      target_symbol: CustomerCohortService.getCustomerCohort
      replaces_or_updates_evidence_ids:
      - EV-F-002-01
      - EV-F-002-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import io.micrometer.core.instrument.Counter;
        import io.micrometer.core.instrument.MeterRegistry;
        import io.micrometer.core.instrument.Metrics;

            static final String DEFAULT_COHORT_METRIC = "ocrr.cohort.default.responses";
            private static final String DEFAULT_COHORT_FALLBACK_MSG =
                    "Cohort lookup failed, returning the default cohort. fallback=default_cohort reason=lookup_error requestId={} source={} errorType={}";

            // Spring injects the application registry; the initializer keeps unit tests that build the service without Spring working.
            @Autowired(required = false)
            private MeterRegistry meterRegistry = Metrics.globalRegistry;

            public Mono<CustomerCohortResponse> getCustomerCohort(String requestId, String source, String uuid) {
                if (isBlank(requestId) || isBlank(source) || isBlank(uuid)) {
                    log.error("Cohort validation failed for " + SUFFIX, requestId, uuid, source);
                    return Mono.error(new IllegalArgumentException("Invalid cohort request parameters"));
                }

                log.info(FETCHING_COHORT_MSG, requestId, uuid, source);
                Instant startTime = Instant.now();

                return cohortRepository.findByCustomerUuid(uuid)
                        .map(entity -> toCohortResponse(requestId, entity))
                        .doOnNext(resp -> log.info(SUCCESS_COHORT_MSG, requestId, uuid, source))
                        .switchIfEmpty(Mono.fromCallable(() -> defaultCohortResponse(requestId, uuid, source))
                                .doOnNext(resp -> {
                                    log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source);
                                    countDefaultCohort("not_found", "none");
                                }))
                        .onErrorResume(throwable -> {
                            log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());
                            // The default cohort is still returned on purpose; the counter and warning make the fallback visible.
                            String errorType = throwable.getClass().getSimpleName();
                            countDefaultCohort("lookup_error", errorType);
                            log.warn(DEFAULT_COHORT_FALLBACK_MSG, requestId, source, errorType);
                            return Mono.just(defaultCohortResponse(requestId, uuid, source));
                        })
                        .doFinally(signalType -> {
                            long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();
                            log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);
                        });
            }

            private void countDefaultCohort(String reason, String errorType) {
                Counter.builder(DEFAULT_COHORT_METRIC)
                        .description("Cohort responses built from the default cohort instead of a stored customer profile")
                        .tag("reason", reason)
                        .tag("error", errorType)
                        .register(meterRegistry)
                        .increment();
            }
      narrative_explanation: Only the counter calls, the structured warning and the meter-registry field are new; every existing statement, log line and return value is unchanged, so the default cohort is still returned on both paths.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      capability: metrics
      approved_library: micrometer
      approval_source: approved_libraries_governance
      approval_status: approved
      repository_availability: available
      version_source: parent_pom
      dependency_change_required: false
      unresolved_inputs: []
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-002-02
    blocked_by: []
    release_gate: null
  - target_id: TGT-002-02
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceFallbackMetricsTest.java
      symbol: CustomerCohortServiceFallbackMetricsTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceFallbackMetricsTest.java
      target_symbol: CustomerCohortServiceFallbackMetricsTest
      replaces_or_updates_evidence_ids:
      - EV-F-002-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.service;

        import com.safeway.ocrr.entity.CohortEntity;
        import com.safeway.ocrr.repository.CohortRepository;
        import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
        import org.junit.jupiter.api.BeforeEach;
        import org.junit.jupiter.api.Test;
        import org.junit.jupiter.api.extension.ExtendWith;
        import org.mockito.InjectMocks;
        import org.mockito.Mock;
        import org.mockito.junit.jupiter.MockitoExtension;
        import org.springframework.dao.TransientDataAccessResourceException;
        import org.springframework.test.util.ReflectionTestUtils;
        import reactor.core.publisher.Mono;
        import reactor.test.StepVerifier;

        import java.math.BigDecimal;
        import java.time.LocalDateTime;

        import static org.assertj.core.api.Assertions.assertThat;
        import static org.mockito.Mockito.when;

        // JUnit 5 on purpose: the existing CustomerCohortServiceTest uses the JUnit 4 runner.
        @ExtendWith(MockitoExtension.class)
        class CustomerCohortServiceFallbackMetricsTest {

            @Mock
            private CohortRepository cohortRepository;

            @InjectMocks
            private CustomerCohortService service;

            private final SimpleMeterRegistry registry = new SimpleMeterRegistry();

            @BeforeEach
            void useTestRegistry() {
                ReflectionTestUtils.setField(service, "meterRegistry", registry);
            }

            @Test
            void databaseFailureStillReturnsTheDefaultCohortAndIsCounted() {
                when(cohortRepository.findByCustomerUuid("uuid-1"))
                        .thenReturn(Mono.error(new TransientDataAccessResourceException("connection lost")));

                StepVerifier.create(service.getCustomerCohort("req-1", "WEB", "uuid-1"))
                        .assertNext(response -> {
                            assertThat(response.getCustomer().getCustomerCohort()).isEqualTo("Low");
                            assertThat(response.getMetrics().getTotalSales()).isEqualByComparingTo(BigDecimal.ZERO);
                        })
                        .verifyComplete();

                assertThat(registry.get(CustomerCohortService.DEFAULT_COHORT_METRIC)
                        .tag("reason", "lookup_error").tag("error", "TransientDataAccessResourceException")
                        .counter().count()).isEqualTo(1.0);
            }

            @Test
            void missingCohortIsCountedSeparatelyFromFailures() {
                when(cohortRepository.findByCustomerUuid("uuid-2")).thenReturn(Mono.empty());

                StepVerifier.create(service.getCustomerCohort("req-2", "WEB", "uuid-2"))
                        .assertNext(response -> assertThat(response.getCustomer().getCustomerCohort()).isEqualTo("Low"))
                        .verifyComplete();

                assertThat(registry.get(CustomerCohortService.DEFAULT_COHORT_METRIC).tag("reason", "not_found").counter().count())
                        .isEqualTo(1.0);
                assertThat(registry.find(CustomerCohortService.DEFAULT_COHORT_METRIC).tag("reason", "lookup_error").counter()).isNull();
            }

            @Test
            void storedCohortIsNotCounted() {
                CohortEntity entity = new CohortEntity();
                entity.setCustomerUuid("uuid-3");
                entity.setDwLastUpdateTs(LocalDateTime.of(2026, 1, 1, 0, 0));
                when(cohortRepository.findByCustomerUuid("uuid-3")).thenReturn(Mono.just(entity));

                StepVerifier.create(service.getCustomerCohort("req-3", "WEB", "uuid-3"))
                        .assertNext(response -> assertThat(response.getCustomer().getCustomeruuid()).isEqualTo("uuid-3"))
                        .verifyComplete();

                assertThat(registry.find(CustomerCohortService.DEFAULT_COHORT_METRIC).counters()).isEmpty();
            }
        }
      narrative_explanation: 'Pins the business decision (the default cohort is still returned on a database failure) and proves the new signal: one lookup_error count per failure, a separate not_found count for missing cohorts and no count for stored cohorts.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      capability: metrics
      approved_library: micrometer
      approval_source: approved_libraries_governance
      approval_status: approved
      repository_availability: available
      version_source: parent_pom
      dependency_change_required: false
      unresolved_inputs: []
    depends_on_target_ids:
    - TGT-002-01
    validates_target_ids:
    - TGT-002-01
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-002-02
    test_symbol: CustomerCohortServiceFallbackMetricsTest
    validates_target_ids:
    - TGT-002-01
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - A repository error still returns the default cohort (Low, zero metrics) with the same response shape and completes successfully.
  - That error increments ocrr.cohort.default.responses{reason=lookup_error,error=<exception type>} once and logs one structured warning that names the fallback.
  - An empty repository result increments ocrr.cohort.default.responses{reason=not_found,error=none} and no lookup_error counter.
  - A stored cohort increments no counter.
  - 'No new customer identifier is written to logs: the warning carries requestId, source and the exception type only.'
  validation_commands:
  - mvn -f source/pom.xml -Dtest=CustomerCohortServiceFallbackMetricsTest test
  risks:
  - The response for database failures stays success-shaped by business decision AF-003; APP-REACT-003, APP-CORRECT-002 and AKS-ISTIO-015 remain non-compliant in Step 5 terms unless an accepted-risk record is created for that decision.
  - Tag error carries exception simple names; cardinality is bounded by the exception types the repository path can raise.
  compatibility_considerations:
  - No change to CustomerCohortResponse, to GET /cohort/{uuid}, to POST /refund/eligibility or to existing log lines.
  rollback_considerations:
  - Remove the counter and warning calls; behavior returns to the current state.
  depends_on_change_ids: []
  required_by_change_ids: []
  release_gates:
  - Dashboards or alerts on ocrr.cohort.default.responses{reason=lookup_error} defined by the operations owner (external).
  approval_summary: []
  open_questions:
  - id: OQ-3A-003
    question: Should the AF-003 decision to keep the success-shaped default be recorded as an accepted risk for APP-REACT-003, APP-CORRECT-002 and AKS-ISTIO-015 (owner and review date)?
    owner: application_owner
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-003: Keep the original database failure as the cause on every configuration path and log it, and, after API-owner approval, answer dependency failures, deadline expiry and invalid input with distinct, documented statuses instead of the shared 500.

* Finding `F-003` (non_resiliency, severity high), primary control `APP-WEB-002`; priority **P2** under `P2-NR-001`; wave 2; complexity medium.
* Allowed now: TGT-003-01, TGT-003-02, TGT-003-04, TGT-003-06. Approval pending (amended): TGT-003-03, TGT-003-05, TGT-003-07, TGT-003-08. Targeted discovery: none.
* Depends on: CHANGE-AA-004. Required by: none (CHANGE-AA-010 rejected).
* Human SME amendment: AMEND-2026-12-01-004 (content). The amendment record below is authoritative for Step 4. Not in a P0/P1 Step 4 selection.

#### SME Amendment: CHANGE-AA-003

```yaml
sme_amendment:
  change_id: CHANGE-AA-003
  amendment_ids: [AMEND-2026-12-01-004]
  priority_changed: false
  classification_changed: false
  wave_changed: false
  amended_proposed_behavior: The policy read keeps the database failure as the cause and composes the CHANGE-AA-004 retry and operation deadline; both configuration handlers log the root-cause type, SQL state and error code. After API-owner approval (APR-3A-002), deadline expiry and an unavailable or slow database answer 503, and only the service's own three request checks answer 400 through a dedicated InvalidRequestException (every other IllegalArgumentException keeps today's 500). Malformed requests and missing headers already get 400 from WebFlux; cohort read failures still return the default cohort (UD-3A-001).
  allowed_target_ids: [TGT-003-01, TGT-003-02, TGT-003-04, TGT-003-06]
  approval_pending_target_ids: [TGT-003-03, TGT-003-05, TGT-003-07, TGT-003-08]
  withdrawn_target_ids: []
  targeted_discovery_target_ids: []
  target_amendments:
  - target_id: TGT-003-01
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
    symbol: PolicyConfigService.getPoliciesWithCache
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
          private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {
              List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);
              if (cached != null && !cached.isEmpty()) {
                  log.info("Cache hit for the key {}", cacheKey);
                  return Flux.fromIterable(cached);
              }
              log.warn("policy-config: fetching from db for the key: {}", cacheKey);
              return dbSupplier.get()
                      .collectList()
                      .doOnNext(list -> {
                          if (!CollectionUtils.isEmpty(list)) {
                              policyConfigCache.put(cacheKey, list);
                          }
                      })
                      .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))
                      .retryWhen(databaseResilience.retry())
                      .timeout(databaseResilience.getOperationTimeout())
                      // Only this mapping is new: the database failure stays attached as the cause, while the exception type,
                      // its message and therefore the HTTP response are the same as before.
                      .onErrorMap(throwable -> throwable instanceof NoPolicyConfigException
                              ? throwable
                              : new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND, throwable));
          }
    narrative_explanation: Composes the CHANGE-AA-004 version of this method (TGT-004-04 revised, with retry and operation deadline); only the onErrorMap statement is new here. Callers see the same error type and message as today; the logs show the underlying database error.
  - target_id: TGT-003-02
    disposition: retained
    implementation_allowed_after_amendment: true
    note: Cause logging in handleNoChannelConfig and handleNoPolicyConfig plus describeCause stays ungated; when APR-3A-002 is approved, TGT-003-03 supersedes these two handlers with the combined version below.
  - target_id: TGT-003-03
    disposition: revised_gate_unchanged
    implementation_allowed_after_amendment: false
    approval_required: APR-3A-002
    repository_path: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
    symbol: GlobalExceptionHandler dependency-failure, deadline and InvalidRequestException handlers
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import io.r2dbc.spi.R2dbcBadGrammarException;
      import io.r2dbc.spi.R2dbcException;
      import io.r2dbc.spi.R2dbcNonTransientResourceException;
      import io.r2dbc.spi.R2dbcPermissionDeniedException;
      import io.r2dbc.spi.R2dbcTransientException;
      import org.springframework.core.NestedExceptionUtils;
      import org.springframework.dao.DataAccessResourceFailureException;
      import org.springframework.dao.PermissionDeniedDataAccessException;
      import org.springframework.dao.TransientDataAccessException;
      import org.springframework.r2dbc.BadSqlGrammarException;
      import reactor.core.publisher.Mono;

      import java.util.concurrent.TimeoutException;

          static final String DEPENDENCY_FAILURE = "Database unavailable or did not respond in time";

          @ExceptionHandler(TimeoutException.class)
          public ResponseEntity<Map<String, Object>> handleTimeout(TimeoutException ex, ServerHttpRequest request) {
              return dependencyFailure(ex, request);
          }

          @ExceptionHandler({TransientDataAccessException.class, DataAccessResourceFailureException.class, R2dbcTransientException.class,
                  R2dbcNonTransientResourceException.class})
          public Mono<ResponseEntity<Map<String, Object>>> handleDatabaseFailure(Exception ex, ServerHttpRequest request) {
              if (isDependencyFailure(ex)) {
                  return Mono.just(dependencyFailure(ex, request));
              }
              // A rejected login or another defect behind these types keeps today's default 500 response.
              return Mono.error(ex);
          }

          @ExceptionHandler(InvalidRequestException.class)
          public ResponseEntity<Map<String, Object>> handleInvalidRequest(InvalidRequestException ex, ServerHttpRequest request) {
              log.warn("GlobalExceptionHandler: invalid request for path: {}, message: {}", request.getPath().value(), ex.getMessage());
              Map<String, Object> body = new LinkedHashMap<>();
              body.put("timestamp", OffsetDateTime.now().toString());
              body.put("path", request.getPath().value());
              body.put("status", HttpStatus.BAD_REQUEST.value());
              body.put("error", ex.getMessage());
              return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(body);
          }

          @ExceptionHandler(NoChannelConfigException.class)
          public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {
              if (isDependencyFailure(ex.getCause())) {
                  return dependencyFailure(ex, request);
              }
              log.error("GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}, cause: {}",
                      request.getPath().value(), ex.getMessage(), describeCause(ex));
              Map<String, Object> body = new LinkedHashMap<>();
              body.put("timestamp", OffsetDateTime.now().toString());
              body.put("path", request.getPath().value());
              body.put("status", 500);
              body.put("error", "No channel config found in db");
              body.put("details", ex.getMessage());
              return ResponseEntity.status(500).body(body);
          }

          @ExceptionHandler(NoPolicyConfigException.class)
          public ResponseEntity<Map<String, Object>> handleNoPolicyConfig(NoPolicyConfigException ex, ServerHttpRequest request) {
              if (isDependencyFailure(ex.getCause())) {
                  return dependencyFailure(ex, request);
              }
              log.error("GlobalExceptionHandler: Handling NoPolicyConfigException for path: {}, message: {}, cause: {}",
                      request.getPath().value(), ex.getMessage(), describeCause(ex));
              Map<String, Object> body = new LinkedHashMap<>();
              body.put("timestamp", OffsetDateTime.now().toString());
              body.put("path", request.getPath().value());
              body.put("status", 500);
              body.put("error", "No policy config found in db");
              body.put("details", ex.getMessage());
              return ResponseEntity.status(500).body(body);
          }

          private ResponseEntity<Map<String, Object>> dependencyFailure(Throwable ex, ServerHttpRequest request) {
              log.error("GlobalExceptionHandler: database dependency failure for path: {}, cause: {}", request.getPath().value(), describeCause(ex));
              Map<String, Object> body = new LinkedHashMap<>();
              body.put("timestamp", OffsetDateTime.now().toString());
              body.put("path", request.getPath().value());
              body.put("status", HttpStatus.SERVICE_UNAVAILABLE.value());
              body.put("error", DEPENDENCY_FAILURE);
              return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).body(body);
          }

          /** Unavailable or slow database (not a defect in the query or the permissions), anywhere in the cause chain. */
          static boolean isDependencyFailure(Throwable cause) {
              boolean dependency = false;
              for (Throwable current = cause; current != null; current = current.getCause() == current ? null : current.getCause()) {
                  if (current instanceof BadSqlGrammarException || current instanceof R2dbcBadGrammarException
                          || current instanceof R2dbcPermissionDeniedException || current instanceof PermissionDeniedDataAccessException) {
                      return false;
                  }
                  if (current instanceof TimeoutException || current instanceof TransientDataAccessException || current instanceof R2dbcTransientException
                          || current instanceof DataAccessResourceFailureException || current instanceof R2dbcNonTransientResourceException) {
                      dependency = true;
                  }
              }
              return dependency;
          }

          /** Names the root cause without its message, so no query text or data value reaches the log. */
          static String describeCause(Throwable ex) {
              Throwable root = NestedExceptionUtils.getMostSpecificCause(ex);
              if (root == ex) {
                  return "none";
              }
              if (root instanceof R2dbcException r2dbc) {
                  return root.getClass().getSimpleName() + " sqlState=" + r2dbc.getSqlState() + " errorCode=" + r2dbc.getErrorCode();
              }
              return root.getClass().getSimpleName();
          }
    narrative_explanation: Same mapping as version 1.0 except that the 400 handler is bound to InvalidRequestException instead of every IllegalArgumentException. Query, permission and login errors, and genuinely missing configuration, keep today's 500; a 503 body contains no exception text.
  - target_id: TGT-003-04
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/test/java/com/safeway/ocrr/service/PolicyConfigServiceErrorCauseTest.java
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only. Replaces setUp() of the version 1.0 test; both test methods stay unchanged.
      import com.safeway.ocrr.properties.DatabaseResilienceProperties;
      import java.time.Duration;

          @BeforeEach
          void setUp() {
              DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();
              databaseResilience.setEligibilityTimeout(Duration.ofSeconds(5));
              databaseResilience.setOperationTimeout(Duration.ofSeconds(5));
              databaseResilience.setRetryMaxAttempts(2);
              databaseResilience.setRetryBackoff(Duration.ofMillis(500));
              ReflectionTestUtils.setField(service, "repository", repository);
              ReflectionTestUtils.setField(service, "policyConfigCache", Caffeine.newBuilder().build());
              ReflectionTestUtils.setField(service, "databaseResilience", databaseResilience);
          }
    narrative_explanation: The SME version of DatabaseResilienceProperties has no defaults and the service field is a required injection, so the test supplies the settings. A DataAccessResourceFailureException without a transient cause is not retried, so the assertions are unchanged.
  - target_id: TGT-003-05
    disposition: revised_gate_unchanged
    implementation_allowed_after_amendment: false
    approval_required: APR-3A-002
    illustrative_code: |
      // Illustrative proposal only. Changes to the version 1.0 GlobalExceptionHandlerDependencyFailureTest.
                  @GetMapping("/invalid")
                  Mono<String> invalid() {
                      return Mono.error(new InvalidRequestException("Invalid cohort request parameters"));
                  }

                  @GetMapping("/other-illegal-argument")
                  Mono<String> otherIllegalArgument() {
                      return Mono.error(new IllegalArgumentException("unexpected"));
                  }

              @Test
              void otherIllegalArgumentKeepsTodaysServerError() {
                  client.get().uri("/other-illegal-argument").exchange().expectStatus().isEqualTo(500);
              }
    narrative_explanation: The invalid-input endpoint throws InvalidRequestException (still 400); a new case proves that any other IllegalArgumentException keeps 500. All other cases are unchanged.
  - target_id: TGT-003-06
    disposition: retained
    implementation_allowed_after_amendment: true
  - target_id: TGT-003-07
    disposition: added
    implementation_allowed_after_amendment: false
    approval_required: APR-3A-002
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    repository_path: source/src/main/java/com/safeway/ocrr/exception/InvalidRequestException.java
    symbol: InvalidRequestException
    target_state: new_file
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      package com.safeway.ocrr.exception;

      /** A request the service rejects before reading any data. */
      public class InvalidRequestException extends IllegalArgumentException {

          public InvalidRequestException(String message) {
              super(message);
          }
      }
    narrative_explanation: Code that already catches IllegalArgumentException keeps working.
    change_boundary: {classification: contract_change, approval_required: true, approval_decision_id: APR-3A-002, implementation_allowed: false}
    library_resolution: {applicability: not_applicable}
    validated_by_test_target_ids: [TGT-003-05]
  - target_id: TGT-003-08
    disposition: added
    implementation_allowed_after_amendment: false
    approval_required: APR-3A-002
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    repository_path: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java (request check, advisory line 48) and source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java (request checks, advisory lines 55 and 59)
    symbol: CustomerCohortService.getCustomerCohort and RefundQualificationService.getRefundQualification request validation
    anchor_evidence_ids: [EV-F-002-01, EV-F-002-03]
    target_state: existing_file
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
                  return Mono.error(new InvalidRequestException("Invalid cohort request parameters"));

                  return Mono.error(new InvalidRequestException("RefundQualificationRequest cannot be null"));

                  return Mono.error(new InvalidRequestException("Invalid payload - items cannot be empty for refund category"));
    narrative_explanation: Messages stay the same; only these three checks move to 400 once TGT-003-03 is approved, and every other IllegalArgumentException keeps today's 500. Shares files with TGT-002-01 and TGT-004-05; apply on top of them.
    change_boundary: {classification: contract_change, approval_required: true, approval_decision_id: APR-3A-002, implementation_allowed: false}
    library_resolution: {applicability: not_applicable}
    depends_on_target_ids: [TGT-003-07]
    validated_by_test_target_ids: [TGT-003-05]
  amended_proposed_tests:
  - {test_target_id: TGT-003-04, test_symbol: PolicyConfigServiceErrorCauseTest, validates_target_ids: [TGT-003-01], priority: P2, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-003-05, test_symbol: GlobalExceptionHandlerDependencyFailureTest, validates_target_ids: [TGT-003-03, TGT-003-07, TGT-003-08], priority: P2, implementation_allowed: false, blocked_by: [APR-3A-002]}
  - {test_target_id: TGT-003-06, test_symbol: GlobalExceptionHandlerCauseLoggingTest, validates_target_ids: [TGT-003-02], priority: P2, implementation_allowed: true, blocked_by: []}
  amended_acceptance_criteria:
  - A repository error on the policy path produces NoPolicyConfigException with the database failure as cause and the unchanged message 'No policy group found in db'.
  - An empty policy table still produces NoPolicyConfigException without a cause and the same message.
  - The NoChannelConfig and NoPolicyConfig handler log lines include the root-cause type (and SQL state and error code for R2DBC exceptions); response bodies are unchanged.
  - 'After approval APR-3A-002 only: a TimeoutException or an unavailable or slow database answers 503 with error ''Database unavailable or did not respond in time''; grammar and permission failures keep 500, whether thrown directly or as the cause of another exception; an InvalidRequestException from the three request checks answers 400 and any other IllegalArgumentException keeps 500; a missing configuration row still answers 500.'
  amended_validation_commands:
  - mvn -f source/pom.xml -Dtest=PolicyConfigServiceErrorCauseTest,GlobalExceptionHandlerCauseLoggingTest test
  - 'After approval APR-3A-002 only: mvn -f source/pom.xml -Dtest=GlobalExceptionHandlerDependencyFailureTest test'
  amended_required_by_change_ids: []
  release_gates_unchanged: true
  open_questions_unchanged: [OQ-3A-004]
```

Pre-amendment change record (version 1.0, retained for history; superseded where the amendment above differs):

```yaml
change:
  change_id: CHANGE-AA-003
  sme_amendment_ref: 'AMEND-2026-12-01-004 (see SME Amendment: CHANGE-AA-003; authoritative)'
  disposition: planned
  plan_version: '1.1'
  finding_ids:
  - F-003
  primary_finding_id: F-003
  primary_control_id: APP-WEB-002
  related_control_ids:
  - APP-WEB-001
  - APP-AA-016
  category: error_contract
  severity_from_step2: high
  assessment_domains:
  - application_code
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
    non_resiliency_category: contract
    classification_rationale: The violation is evidence-backed, but failures remain visible as 500 responses and error logs, so no failure scenario is left undetected or unrecoverable; the impact is caller contract and diagnosability. Retained as non_resiliency.
  resiliency_related: false
  priority:
    value: P2
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P2-NR-001
    secondary_rule_ids: []
    rationale: 'Non-resiliency contract finding (Step 2 classification non_resiliency, category contract): callers receive the same 500 for invalid input, missing configuration rows, database outage and deadline expiry, and the policy path drops the database cause. The defect is evidence-backed and warrants planned remediation, but failures remain visible as 500 responses and error logs, so no resiliency impact chain is established; non-resiliency findings are limited to P2/P3 and the caller-contract impact makes it P2 (P2-NR-001).'
    p0_elevation_evaluation: 'Not evaluated for P0/P1: non-resiliency findings may only use P2 or P3 (policy section 15).'
    severity_used_as_sole_input: false
    calculated_priority: P2
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 2
  complexity: medium
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-003-01
    - TGT-003-02
    - TGT-003-04
    - TGT-003-06
    approval_pending_target_ids:
    - TGT-003-03
    - TGT-003-05
    - TGT-003-07
    - TGT-003-08
    withdrawn_target_ids: []
    targeted_discovery_target_ids: []
    amended_by: AMEND-2026-12-01-004
    pre_amendment_approval_pending_target_ids: [TGT-003-03, TGT-003-05]
    rule: Step 4 implements only the allowed_target_ids above, using the SME amendment code for revised targets; gated targets (including the added TGT-003-07 and TGT-003-08) wait for APR-3A-002.
  objective: Preserve the database cause for diagnosis on every path now, and make dependency failures distinguishable for callers once the API owner approves the status contract.
  existing_behavior:
    description: PolicyConfigService replaces every terminal error with a new NoPolicyConfigException without the cause; ChannelConfigService keeps the cause. GlobalExceptionHandler answers both with HTTP 500 'No ... config found in db'. TimeoutException, IllegalArgumentException and R2DBC exceptions have no handler and become the framework default 500.
    observed_behavior_step2: PolicyConfigService.getPoliciesWithCache replaces every terminal error, including connection and timeout failures, with a new NoPolicyConfigException that does not carry the cause. ChannelConfigService wraps errors in NoChannelConfigException (cause kept). GlobalExceptionHandler maps both to HTTP 500 with the text 'No policy config found in db' or 'No channel config found in db'. TimeoutException from the 5s eligibility deadline, IllegalArgumentException from request validation and R2DBC exceptions have no handler and fall through to the framework default 500 (handleError re-emits them unchanged).
    risk_statement_step2: Callers receive the same 500 for invalid input, missing configuration rows, database outage and deadline expiry, so they cannot apply retry or back-off rules to transient dependency failures, and operators see 'not found in db' messages without the underlying database exception on the policy path.
    required_behavior_step2: Dependency failures and deadline expiry map to a stable, documented dependency-failure status distinct from missing data and from invalid input, and the original cause is kept for logging on every path.
    validation_expectation_step2: Handler tests (WebTestClient) assert the status and body for a database error, a timeout, an invalid request and a genuinely empty configuration table.
    evidence_boundary_step2: Changes caller-visible status codes (partner contract). Repository code only.
    evidence:
    - evidence_id: EV-F-003-01
      inventory_evidence_ref: EV-B-028
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      symbol: getPoliciesWithCache
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 36953904dc9d8790f8a0a3ab71f0f22627b50d0f4ba4ecdcb3f7080ddd47f1de
      source_file_sha256: a0d28b21a3ee1b0dbcfb5038844689f977a15c91493cc39a53df8a125176ee65
      original_line_range:
        start_line: 32
        end_line: 49
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "    private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {\r\n        List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"policy-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (!CollectionUtils.isEmpty(list)) {\r\n                        policyConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-003-02
      inventory_evidence_ref: EV-B-023
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      symbol: retryWhen
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 6f37ec18a6c3d0a6199356984f81856fbff707d77575725bdb4f958750d89308
      source_file_sha256: 2fb723521e90b442b58de266e7cdca7758775d96bea883d63d230b473ea30b92
      original_line_range:
        start_line: 30
        end_line: 47
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {\r\n        List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key: {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"channel-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (list != null && !list.isEmpty()) {\r\n                        channelConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-003-03
      inventory_evidence_ref: EV-B-044
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
      symbol: handleNoChannelConfig
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: ae10fe74e51aea6d9c9c2e1487f3cca0541c465b4dbde8e04c67e81d6d5343f6
      source_file_sha256: aa920b45ff3cde1405b1ab6a7b45be9c0e08ab6c86bfbe07e24af54cc4c018ab
      original_line_range:
        start_line: 46
        end_line: 68
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @ExceptionHandler(IncorrectResultSizeDataAccessException.class)\r\n    public ResponseEntity<Map<String, Object>> handleIncorrectResultSize(IncorrectResultSizeDataAccessException ex, ServerHttpRequest request) {\r\n        log.error(\"GlobalExceptionHandler: Handling IncorrectResultSizeDataAccessException for path: {}, message: {}\", request.getPath().value(), ex.getMessage());\r\n        Map<String, Object> body = new LinkedHashMap<>();\r\n        body.put(\"timestamp\", OffsetDateTime.now().toString());\r\n        body.put(\"path\", request.getPath().value());\r\n        body.put(\"status\", 500);\r\n        body.put(\"error\", \"Non-unique result returned from database query\");\r\n        body.put(\"details\", ex.getMessage());\r\n        return ResponseEntity.status(500).body(body);\r\n    }\r\n\r\n    @ExceptionHandler(NoChannelConfigException.class)\r\n    public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {\r\n        log.error(\"GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}\", request.getPath().value(), ex.getMessage());\r\n        Map<String, Object> body = new LinkedHashMap<>();\r\n        body.put(\"timestamp\", OffsetDateTime.now().toString());\r\n        body.put(\"path\", request.getPath().value());\r\n        body.put(\"status\", 500);\r\n        body.put(\"error\", \"No channel config found in db\");\r\n        body.put(\"details\", ex.getMessage());\r\n        return ResponseEntity.status(500).body(body);\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-003-04
      inventory_evidence_ref: EV-B-045
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
      symbol: handleInvalidRuleExpression
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: d18524b69d8f3a3e5ece66ab032d9b83c27979b7dc9ba086ba2c4dd04f1736ef
      source_file_sha256: aa920b45ff3cde1405b1ab6a7b45be9c0e08ab6c86bfbe07e24af54cc4c018ab
      original_line_range:
        start_line: 70
        end_line: 92
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @ExceptionHandler(NoPolicyConfigException.class)\r\n    public ResponseEntity<Map<String, Object>> handleNoPolicyConfig(NoPolicyConfigException ex, ServerHttpRequest request) {\r\n        log.error(\"GlobalExceptionHandler: Handling NoPolicyConfigException for path: {}, message: {}\", request.getPath().value(), ex.getMessage());\r\n        Map<String, Object> body = new LinkedHashMap<>();\r\n        body.put(\"timestamp\", OffsetDateTime.now().toString());\r\n        body.put(\"path\", request.getPath().value());\r\n        body.put(\"status\", 500);\r\n        body.put(\"error\", \"No policy config found in db\");\r\n        body.put(\"details\", ex.getMessage());\r\n        return ResponseEntity.status(500).body(body);\r\n    }\r\n\r\n    @ExceptionHandler(InvalidRuleExpresionException.class)\r\n    public ResponseEntity<Map<String, Object>> handleInvalidRuleExpression(InvalidRuleExpresionException ex, ServerHttpRequest request) {\r\n        log.error(\"GlobalExceptionHandler: Handling InvalidRuleExpressionException for path: {}, message: {}\", request.getPath().value(), ex.getMessage());\r\n        Map<String, Object> body = new LinkedHashMap<>();\r\n        body.put(\"timestamp\", OffsetDateTime.now().toString());\r\n        body.put(\"path\", request.getPath().value());\r\n        body.put(\"status\", 500);\r\n        body.put(\"error\", \"Invalid rule expression in configuration\");\r\n        body.put(\"details\", ex.getMessage());\r\n        return ResponseEntity.status(500).body(body);\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-003-05
      inventory_evidence_ref: EV-B-039
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
      symbol: handleError
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 7c49a1aaae50c2b576d2c55abad78ac773487489eaafd2b840f52cc8f10c6821
      source_file_sha256: 9707f34ea57437ab65e5401dd82984a8a9e2c42713c112089492de33a46b2063
      original_line_range:
        start_line: 83
        end_line: 109
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    /**\r\n     * Handles errors and logs them appropriately.\r\n     * Returns a Mono error with the correct exception type.\r\n     */\r\n    public static <T> Mono<T> handleError(String requestId, String source, String uuid, Throwable throwable) {\r\n        if (throwable instanceof BadSqlGrammarException) {\r\n            logError(requestId, source, uuid, throwable, BAD_SQL_GRAMMAR);\r\n            return Mono.error(new DBException(requestId, BAD_SQL_GRAMMAR));\r\n        }\r\n        if (throwable instanceof TimeoutException) {\r\n            logError(requestId, source, uuid, throwable, TIMEOUT_EXCEPTION);\r\n            return Mono.error(throwable);\r\n        }\r\n        if (throwable instanceof IncorrectResultSizeDataAccessException) {\r\n            logError(requestId, source, uuid, throwable, NON_UNIQUE_RESULT_EXCEPTION);\r\n            return Mono.error(throwable);\r\n        }\r\n        logError(requestId, source, uuid, throwable, UNEXPECTED_EXCEPTION);\r\n        return Mono.error(throwable);\r\n    }\r\n\r\n    /**\r\n     * Centralized error logging for DB operations.\r\n     */\r\n    public static void logError(String requestId, String source, String uuid, Throwable throwable, String message) {\r\n        log.error(ERROR_LOG_PATTERN, requestId, source, uuid, message, throwable != null ? throwable.getMessage() : EMPTY);\r\n    }"
      line_numbers_authoritative: false
  proposed_behavior: 'Allowed now: the policy path keeps the database failure as the cause (same exception type, message and response), and the two configuration handlers log the root-cause type with its SQL state and error code. After approval APR-3A-002: TimeoutException and database unavailability (Spring transient and resource-failure types and R2DBC transient and resource types, thrown directly or as the cause of a configuration exception, with no grammar or permission failure in the cause chain) answer 503 with a stable body, IllegalArgumentException answers 400, and genuinely missing configuration keeps today''s 500.'
  what_this_solves: Operators see the real database failure behind 'No policy config found in db'; after approval, callers can apply retry or back-off rules to dependency failures and stop retrying invalid requests.
  operating_scenario_impact: 'Approved target: active-standby, Azure SQL through the failover-group listener. During a failover the eligibility API currently reports ''No ... config found in db''; with the approved mapping, callers receive a dependency-failure status they can retry against the same active region.'
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: azure-sql
    effective_scope: in_scope
    step2_scope_record: in_scope (Step 2 finding dependency_context)
    remediation_allowed: true
    source: Step 1 shared_service_scope_resolution preserved in the Step 2 review and the finding dependency_context
  related_step2_items:
  - EG-014
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
  - source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
  - source/src/test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerCauseLoggingTest.java
  - source/src/test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerDependencyFailureTest.java
  - source/src/test/java/com/safeway/ocrr/service/PolicyConfigServiceErrorCauseTest.java
  new_files:
  - source/src/test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerCauseLoggingTest.java
  - source/src/test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerDependencyFailureTest.java
  - source/src/test/java/com/safeway/ocrr/service/PolicyConfigServiceErrorCauseTest.java
  configuration_changes: []
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-003-01
  - TGT-003-02
  - TGT-003-03
  - TGT-003-04
  - TGT-003-05
  - TGT-003-06
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-003-01
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-003'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      symbol: PolicyConfigService.getPoliciesWithCache
      target_state: existing_file
      anchor_evidence_id: EV-F-003-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-028
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 36953904dc9d8790f8a0a3ab71f0f22627b50d0f4ba4ecdcb3f7080ddd47f1de
      original_line_range:
        start_line: 32
        end_line: 49
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-003-01
      original_source_excerpt: "    private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {\r\n        List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"policy-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (!CollectionUtils.isEmpty(list)) {\r\n                        policyConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      target_symbol: PolicyConfigService.getPoliciesWithCache
      replaces_or_updates_evidence_ids:
      - EV-F-003-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
            private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {
                List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);
                if (cached != null && !cached.isEmpty()) {
                    log.info("Cache hit for the key {}", cacheKey);
                    return Flux.fromIterable(cached);
                }
                log.warn("policy-config: fetching from db for the key: {}", cacheKey);
                return dbSupplier.get()
                        .collectList()
                        .doOnNext(list -> {
                            if (!CollectionUtils.isEmpty(list)) {
                                policyConfigCache.put(cacheKey, list);
                            }
                        })
                        .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))
                        .retryWhen(databaseResilience.retry())
                        // Only this mapping is new: the database failure stays attached as the cause, while the exception type,
                        // its message and therefore the HTTP response are the same as before.
                        .onErrorMap(throwable -> throwable instanceof NoPolicyConfigException
                                ? throwable
                                : new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND, throwable));
            }
      narrative_explanation: Shown as the whole method including the configurable retry introduced for the database deadlines; only the onErrorMap statement is new here. NoPolicyConfigException already has a (policyGroup, message, cause) constructor, and the empty-table exception passes through unchanged, so callers see the same type and message.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-04
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-003-04
    blocked_by: []
    release_gate: null
  - target_id: TGT-003-02
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
      symbol: GlobalExceptionHandler.handleNoChannelConfig / handleNoPolicyConfig (log statements)
      target_state: existing_file
      anchor_evidence_id: EV-F-003-03
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-044
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: ae10fe74e51aea6d9c9c2e1487f3cca0541c465b4dbde8e04c67e81d6d5343f6
      original_line_range:
        start_line: 46
        end_line: 68
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-003-03
      original_source_excerpt: "    @ExceptionHandler(IncorrectResultSizeDataAccessException.class)\r\n    public ResponseEntity<Map<String, Object>> handleIncorrectResultSize(IncorrectResultSizeDataAccessException ex, ServerHttpRequest request) {\r\n        log.error(\"GlobalExceptionHandler: Handling IncorrectResultSizeDataAccessException for path: {}, message: {}\", request.getPath().value(), ex.getMessage());\r\n        Map<String, Object> body = new LinkedHashMap<>();\r\n        body.put(\"timestamp\", OffsetDateTime.now().toString());\r\n        body.put(\"path\", request.getPath().value());\r\n        body.put(\"status\", 500);\r\n        body.put(\"error\", \"Non-unique result returned from database query\");\r\n        body.put(\"details\", ex.getMessage());\r\n        return ResponseEntity.status(500).body(body);\r\n    }\r\n\r\n    @ExceptionHandler(NoChannelConfigException.class)\r\n    public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {\r\n        log.error(\"GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}\", request.getPath().value(), ex.getMessage());\r\n        Map<String, Object> body = new LinkedHashMap<>();\r\n        body.put(\"timestamp\", OffsetDateTime.now().toString());\r\n        body.put(\"path\", request.getPath().value());\r\n        body.put(\"status\", 500);\r\n        body.put(\"error\", \"No channel config found in db\");\r\n        body.put(\"details\", ex.getMessage());\r\n        return ResponseEntity.status(500).body(body);\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
      target_symbol: GlobalExceptionHandler.handleNoChannelConfig / handleNoPolicyConfig (log statements)
      replaces_or_updates_evidence_ids:
      - EV-F-003-03
      - EV-F-003-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import io.r2dbc.spi.R2dbcException;
        import org.springframework.core.NestedExceptionUtils;

            @ExceptionHandler(NoChannelConfigException.class)
            public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {
                log.error("GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}, cause: {}",
                        request.getPath().value(), ex.getMessage(), describeCause(ex));
                Map<String, Object> body = new LinkedHashMap<>();
                body.put("timestamp", OffsetDateTime.now().toString());
                body.put("path", request.getPath().value());
                body.put("status", 500);
                body.put("error", "No channel config found in db");
                body.put("details", ex.getMessage());
                return ResponseEntity.status(500).body(body);
            }

            @ExceptionHandler(NoPolicyConfigException.class)
            public ResponseEntity<Map<String, Object>> handleNoPolicyConfig(NoPolicyConfigException ex, ServerHttpRequest request) {
                log.error("GlobalExceptionHandler: Handling NoPolicyConfigException for path: {}, message: {}, cause: {}",
                        request.getPath().value(), ex.getMessage(), describeCause(ex));
                Map<String, Object> body = new LinkedHashMap<>();
                body.put("timestamp", OffsetDateTime.now().toString());
                body.put("path", request.getPath().value());
                body.put("status", 500);
                body.put("error", "No policy config found in db");
                body.put("details", ex.getMessage());
                return ResponseEntity.status(500).body(body);
            }

            /** Names the root cause without its message, so no query text or data value reaches the log. */
            static String describeCause(Throwable ex) {
                Throwable root = NestedExceptionUtils.getMostSpecificCause(ex);
                if (root == ex) {
                    return "none";
                }
                if (root instanceof R2dbcException r2dbc) {
                    return root.getClass().getSimpleName() + " sqlState=" + r2dbc.getSqlState() + " errorCode=" + r2dbc.getErrorCode();
                }
                return root.getClass().getSimpleName();
            }
      narrative_explanation: Only the log statements and the describeCause helper are new; the status, body and handled types are unchanged. The helper logs the root-cause type, SQL state and error code but never the cause message.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-003-06
    blocked_by: []
    release_gate: null
  - target_id: TGT-003-03
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised_gate_unchanged, implementation_allowed_after_amendment: false, approval_required: APR-3A-002, authoritative_code: 'SME Amendment: CHANGE-AA-003'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
      symbol: GlobalExceptionHandler dependency-failure, deadline and invalid-input handlers
      target_state: existing_file
      anchor_evidence_id: EV-F-003-03
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-044
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: ae10fe74e51aea6d9c9c2e1487f3cca0541c465b4dbde8e04c67e81d6d5343f6
      original_line_range:
        start_line: 46
        end_line: 68
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-003-03
      original_source_excerpt: "    @ExceptionHandler(IncorrectResultSizeDataAccessException.class)\r\n    public ResponseEntity<Map<String, Object>> handleIncorrectResultSize(IncorrectResultSizeDataAccessException ex, ServerHttpRequest request) {\r\n        log.error(\"GlobalExceptionHandler: Handling IncorrectResultSizeDataAccessException for path: {}, message: {}\", request.getPath().value(), ex.getMessage());\r\n        Map<String, Object> body = new LinkedHashMap<>();\r\n        body.put(\"timestamp\", OffsetDateTime.now().toString());\r\n        body.put(\"path\", request.getPath().value());\r\n        body.put(\"status\", 500);\r\n        body.put(\"error\", \"Non-unique result returned from database query\");\r\n        body.put(\"details\", ex.getMessage());\r\n        return ResponseEntity.status(500).body(body);\r\n    }\r\n\r\n    @ExceptionHandler(NoChannelConfigException.class)\r\n    public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {\r\n        log.error(\"GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}\", request.getPath().value(), ex.getMessage());\r\n        Map<String, Object> body = new LinkedHashMap<>();\r\n        body.put(\"timestamp\", OffsetDateTime.now().toString());\r\n        body.put(\"path\", request.getPath().value());\r\n        body.put(\"status\", 500);\r\n        body.put(\"error\", \"No channel config found in db\");\r\n        body.put(\"details\", ex.getMessage());\r\n        return ResponseEntity.status(500).body(body);\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
      target_symbol: GlobalExceptionHandler dependency-failure, deadline and invalid-input handlers
      replaces_or_updates_evidence_ids:
      - EV-F-003-03
      - EV-F-003-04
      - EV-F-003-05
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import io.r2dbc.spi.R2dbcBadGrammarException;
        import io.r2dbc.spi.R2dbcException;
        import io.r2dbc.spi.R2dbcNonTransientResourceException;
        import io.r2dbc.spi.R2dbcPermissionDeniedException;
        import io.r2dbc.spi.R2dbcTransientException;
        import org.springframework.core.NestedExceptionUtils;
        import org.springframework.dao.DataAccessResourceFailureException;
        import org.springframework.dao.PermissionDeniedDataAccessException;
        import org.springframework.dao.TransientDataAccessException;
        import org.springframework.r2dbc.BadSqlGrammarException;
        import reactor.core.publisher.Mono;

        import java.util.concurrent.TimeoutException;

            static final String DEPENDENCY_FAILURE = "Database unavailable or did not respond in time";

            @ExceptionHandler(TimeoutException.class)
            public ResponseEntity<Map<String, Object>> handleTimeout(TimeoutException ex, ServerHttpRequest request) {
                return dependencyFailure(ex, request);
            }

            @ExceptionHandler({TransientDataAccessException.class, DataAccessResourceFailureException.class, R2dbcTransientException.class,
                    R2dbcNonTransientResourceException.class})
            public Mono<ResponseEntity<Map<String, Object>>> handleDatabaseFailure(Exception ex, ServerHttpRequest request) {
                if (isDependencyFailure(ex)) {
                    return Mono.just(dependencyFailure(ex, request));
                }
                // A rejected login or another defect behind these types keeps today's default 500 response.
                return Mono.error(ex);
            }

            @ExceptionHandler(IllegalArgumentException.class)
            public ResponseEntity<Map<String, Object>> handleInvalidRequest(IllegalArgumentException ex, ServerHttpRequest request) {
                log.warn("GlobalExceptionHandler: invalid request for path: {}, message: {}", request.getPath().value(), ex.getMessage());
                Map<String, Object> body = new LinkedHashMap<>();
                body.put("timestamp", OffsetDateTime.now().toString());
                body.put("path", request.getPath().value());
                body.put("status", HttpStatus.BAD_REQUEST.value());
                body.put("error", ex.getMessage());
                return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(body);
            }

            @ExceptionHandler(NoChannelConfigException.class)
            public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {
                if (isDependencyFailure(ex.getCause())) {
                    return dependencyFailure(ex, request);
                }
                log.error("GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}, cause: {}",
                        request.getPath().value(), ex.getMessage(), describeCause(ex));
                Map<String, Object> body = new LinkedHashMap<>();
                body.put("timestamp", OffsetDateTime.now().toString());
                body.put("path", request.getPath().value());
                body.put("status", 500);
                body.put("error", "No channel config found in db");
                body.put("details", ex.getMessage());
                return ResponseEntity.status(500).body(body);
            }

            @ExceptionHandler(NoPolicyConfigException.class)
            public ResponseEntity<Map<String, Object>> handleNoPolicyConfig(NoPolicyConfigException ex, ServerHttpRequest request) {
                if (isDependencyFailure(ex.getCause())) {
                    return dependencyFailure(ex, request);
                }
                log.error("GlobalExceptionHandler: Handling NoPolicyConfigException for path: {}, message: {}, cause: {}",
                        request.getPath().value(), ex.getMessage(), describeCause(ex));
                Map<String, Object> body = new LinkedHashMap<>();
                body.put("timestamp", OffsetDateTime.now().toString());
                body.put("path", request.getPath().value());
                body.put("status", 500);
                body.put("error", "No policy config found in db");
                body.put("details", ex.getMessage());
                return ResponseEntity.status(500).body(body);
            }

            private ResponseEntity<Map<String, Object>> dependencyFailure(Throwable ex, ServerHttpRequest request) {
                log.error("GlobalExceptionHandler: database dependency failure for path: {}, cause: {}", request.getPath().value(), describeCause(ex));
                Map<String, Object> body = new LinkedHashMap<>();
                body.put("timestamp", OffsetDateTime.now().toString());
                body.put("path", request.getPath().value());
                body.put("status", HttpStatus.SERVICE_UNAVAILABLE.value());
                body.put("error", DEPENDENCY_FAILURE);
                return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).body(body);
            }

            /** Unavailable or slow database (not a defect in the query or the permissions), anywhere in the cause chain. */
            static boolean isDependencyFailure(Throwable cause) {
                boolean dependency = false;
                for (Throwable current = cause; current != null; current = current.getCause() == current ? null : current.getCause()) {
                    if (current instanceof BadSqlGrammarException || current instanceof R2dbcBadGrammarException
                            || current instanceof R2dbcPermissionDeniedException || current instanceof PermissionDeniedDataAccessException) {
                        return false;
                    }
                    if (current instanceof TimeoutException || current instanceof TransientDataAccessException || current instanceof R2dbcTransientException
                            || current instanceof DataAccessResourceFailureException || current instanceof R2dbcNonTransientResourceException) {
                        dependency = true;
                    }
                }
                return dependency;
            }
      narrative_explanation: 'Composes the logging handlers of the allowed target with new handlers: deadline expiry and an unavailable or slow database (directly or as the cause of a configuration exception) answer 503 with a body that contains no exception text; grammar and permission failures are not treated as unavailability and keep 500, consistent with the retry classification; the handler for database exceptions thrown directly applies the same rule and hands anything that is not unavailability (for example a rejected login reported as a connection failure) back to the framework, which answers with today''s default 500 response; invalid input answers 400; genuinely missing configuration keeps 500. The status codes are the API owner''s decision (503 and 400 are the proposal).'
      discovery_required_reason: null
      unresolved_inputs:
      - API-owner approval of the status codes for dependency failure (503 proposed), deadline expiry (503 proposed) and invalid input (400 proposed)
    change_boundary:
      classification: partner_contract_change
      existing_business_behavior_preserved: false
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-002
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - api_owner_partner_contract
        approval_reason: 'Answering 503 or 400 instead of today''s 500 changes the meaning of HTTP status codes for every caller (partner-contract change); the status values themselves need owner approval. The approval also covers the classification rule: only a failure whose cause chain shows an unavailable or slow database (timeout, Spring transient or resource-failure types, R2DBC transient or non-transient-resource types) and contains no grammar or permission failure answers 503, whether it is thrown directly or wrapped in a configuration exception; every other database failure keeps today''s 500 response.'
      implementation_allowed: false
      unresolved_inputs:
      - API-owner approval of the status codes for dependency failure (503 proposed), deadline expiry (503 proposed) and invalid input (400 proposed)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-003-02
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-003-05
    blocked_by:
    - APR-3A-002
    release_gate: null
  - target_id: TGT-003-04
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-003'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/service/PolicyConfigServiceErrorCauseTest.java
      symbol: PolicyConfigServiceErrorCauseTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/service/PolicyConfigServiceErrorCauseTest.java
      target_symbol: PolicyConfigServiceErrorCauseTest
      replaces_or_updates_evidence_ids:
      - EV-F-003-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.service;

        import com.github.benmanes.caffeine.cache.Caffeine;
        import com.safeway.ocrr.exception.NoPolicyConfigException;
        import com.safeway.ocrr.repository.PolicyConfigRepository;
        import org.junit.jupiter.api.BeforeEach;
        import org.junit.jupiter.api.Test;
        import org.springframework.dao.DataAccessResourceFailureException;
        import org.springframework.test.util.ReflectionTestUtils;
        import reactor.core.publisher.Flux;
        import reactor.test.StepVerifier;

        import static org.assertj.core.api.Assertions.assertThat;
        import static org.mockito.Mockito.mock;
        import static org.mockito.Mockito.when;

        class PolicyConfigServiceErrorCauseTest {

            private final PolicyConfigRepository repository = mock(PolicyConfigRepository.class);
            private final PolicyConfigService service = new PolicyConfigService();

            @BeforeEach
            void setUp() {
                ReflectionTestUtils.setField(service, "repository", repository);
                ReflectionTestUtils.setField(service, "policyConfigCache", Caffeine.newBuilder().build());
            }

            @Test
            void databaseFailureIsKeptAsTheCauseWithTheSameMessage() {
                DataAccessResourceFailureException failure = new DataAccessResourceFailureException("Failed to obtain R2DBC Connection");
                when(repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc()).thenReturn(Flux.error(failure));

                StepVerifier.create(service.getAllPolicy())
                        .expectErrorSatisfies(error -> {
                            assertThat(error).isInstanceOf(NoPolicyConfigException.class).hasMessage("No policy group found in db");
                            assertThat(error.getCause()).isSameAs(failure);
                        })
                        .verify();
            }

            @Test
            void emptyPolicyTableStillReportsMissingConfigurationWithoutACause() {
                when(repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc()).thenReturn(Flux.empty());

                StepVerifier.create(service.getAllPolicy())
                        .expectErrorSatisfies(error -> {
                            assertThat(error).isInstanceOf(NoPolicyConfigException.class).hasMessage("No policy group found in db");
                            assertThat(error.getCause()).isNull();
                        })
                        .verify();
            }
        }
      narrative_explanation: Shows that a database failure now travels as the cause while the exception type and message stay the same, and that an empty table is still reported as missing configuration.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-003-01
    validates_target_ids:
    - TGT-003-01
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-003-05
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised_gate_unchanged, implementation_allowed_after_amendment: false, approval_required: APR-3A-002, authoritative_code: 'SME Amendment: CHANGE-AA-003'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerDependencyFailureTest.java
      symbol: GlobalExceptionHandlerDependencyFailureTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerDependencyFailureTest.java
      target_symbol: GlobalExceptionHandlerDependencyFailureTest
      replaces_or_updates_evidence_ids:
      - EV-F-003-03
      - EV-F-003-05
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.exception;

        import org.junit.jupiter.api.Test;
        import org.springframework.dao.DataAccessResourceFailureException;
        import org.springframework.test.web.reactive.server.WebTestClient;
        import org.springframework.web.bind.annotation.GetMapping;
        import org.springframework.web.bind.annotation.RestController;
        import reactor.core.publisher.Mono;

        import java.util.concurrent.TimeoutException;

        class GlobalExceptionHandlerDependencyFailureTest {

            @RestController
            static class FailingController {
                @GetMapping("/timeout")
                Mono<String> timeout() {
                    return Mono.error(new TimeoutException("Did not observe any item within 5000ms"));
                }

                @GetMapping("/database-down")
                Mono<String> databaseDown() {
                    return Mono.error(new NoChannelConfigException("WEB", "No channel config found in db",
                            new DataAccessResourceFailureException("Failed to obtain R2DBC Connection")));
                }

                @GetMapping("/missing-configuration")
                Mono<String> missingConfiguration() {
                    return Mono.error(new NoPolicyConfigException("ALL", "No policy group found in db"));
                }

                @GetMapping("/grammar")
                Mono<String> grammar() {
                    return Mono.error(new NoChannelConfigException("WEB", "No channel config found in db",
                            new io.r2dbc.spi.R2dbcBadGrammarException("Invalid object name 'dbo.channel_config'")));
                }

                @GetMapping("/login-rejected")
                Mono<String> loginRejected() {
                    return Mono.error(new NoChannelConfigException("WEB", "No channel config found in db",
                            new org.springframework.dao.DataAccessResourceFailureException("Failed to obtain R2DBC Connection",
                                    new io.r2dbc.spi.R2dbcPermissionDeniedException("Login failed"))));
                }

                @GetMapping("/connection-unavailable")
                Mono<String> connectionUnavailable() {
                    return Mono.error(new DataAccessResourceFailureException("Failed to obtain R2DBC Connection",
                            new io.r2dbc.spi.R2dbcTransientResourceException("Connection reset")));
                }

                @GetMapping("/login-rejected-directly")
                Mono<String> loginRejectedDirectly() {
                    return Mono.error(new DataAccessResourceFailureException("Failed to obtain R2DBC Connection",
                            new io.r2dbc.spi.R2dbcPermissionDeniedException("Login failed")));
                }

                @GetMapping("/invalid")
                Mono<String> invalid() {
                    return Mono.error(new IllegalArgumentException("Invalid cohort request parameters"));
                }
            }

            private final WebTestClient client = WebTestClient.bindToController(new FailingController())
                    .controllerAdvice(new GlobalExceptionHandler())
                    .build();

            @Test
            void deadlineExpiryIsADependencyFailure() {
                client.get().uri("/timeout").exchange()
                        .expectStatus().isEqualTo(503)
                        .expectBody().jsonPath("$.error").isEqualTo(GlobalExceptionHandler.DEPENDENCY_FAILURE);
            }

            @Test
            void databaseFailureBehindAConfigurationLookupIsADependencyFailure() {
                client.get().uri("/database-down").exchange().expectStatus().isEqualTo(503);
            }

            @Test
            void missingConfigurationKeepsTheExistingResponse() {
                client.get().uri("/missing-configuration").exchange()
                        .expectStatus().isEqualTo(500)
                        .expectBody().jsonPath("$.error").isEqualTo("No policy config found in db");
            }

            @Test
            void grammarFailureIsNotADependencyFailure() {
                client.get().uri("/grammar").exchange().expectStatus().isEqualTo(500);
            }

            @Test
            void rejectedLoginBehindAConnectionFailureIsNotADependencyFailure() {
                client.get().uri("/login-rejected").exchange().expectStatus().isEqualTo(500);
            }

            @Test
            void connectionFailureReportedDirectlyIsADependencyFailure() {
                client.get().uri("/connection-unavailable").exchange().expectStatus().isEqualTo(503);
            }

            @Test
            void rejectedLoginReportedDirectlyAsAConnectionFailureKeepsTheDefault500() {
                client.get().uri("/login-rejected-directly").exchange().expectStatus().isEqualTo(500);
            }

            @Test
            void invalidInputIsAClientError() {
                client.get().uri("/invalid").exchange().expectStatus().isBadRequest();
            }
        }
      narrative_explanation: 'Proves the approved mapping end to end through the controller advice: deadline expiry and database unavailability answer 503 whether thrown directly or wrapped; grammar failures and rejected logins keep 500 in both forms; missing configuration keeps 500; invalid input answers 400.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-002
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - api_owner_partner_contract
        approval_reason: 'Answering 503 or 400 instead of today''s 500 changes the meaning of HTTP status codes for every caller (partner-contract change); the status values themselves need owner approval. The approval also covers the classification rule: only a failure whose cause chain shows an unavailable or slow database (timeout, Spring transient or resource-failure types, R2DBC transient or non-transient-resource types) and contains no grammar or permission failure answers 503, whether it is thrown directly or wrapped in a configuration exception; every other database failure keeps today''s 500 response.'
      implementation_allowed: false
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-003-03
    validates_target_ids:
    - TGT-003-03
    validated_by_test_target_ids: []
    blocked_by:
    - APR-3A-002
    - target:TGT-003-03
    release_gate: null
  - target_id: TGT-003-06
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerCauseLoggingTest.java
      symbol: GlobalExceptionHandlerCauseLoggingTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerCauseLoggingTest.java
      target_symbol: GlobalExceptionHandlerCauseLoggingTest
      replaces_or_updates_evidence_ids:
      - EV-F-003-03
      - EV-F-003-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.exception;

        import io.r2dbc.spi.R2dbcTransientResourceException;
        import org.junit.jupiter.api.Test;
        import org.springframework.dao.DataAccessResourceFailureException;
        import org.springframework.http.ResponseEntity;
        import org.springframework.mock.http.server.reactive.MockServerHttpRequest;

        import java.util.Map;

        import static org.assertj.core.api.Assertions.assertThat;

        class GlobalExceptionHandlerCauseLoggingTest {

            @Test
            void describesTheRootCauseWithoutItsMessage() {
                Throwable wrapped = new NoPolicyConfigException("ALL", "No policy group found in db",
                        new DataAccessResourceFailureException("Failed to obtain R2DBC Connection",
                                new R2dbcTransientResourceException("server detail text", "08S01", 10054)));

                String description = GlobalExceptionHandler.describeCause(wrapped);

                assertThat(description).isEqualTo("R2dbcTransientResourceException sqlState=08S01 errorCode=10054");
                assertThat(description).doesNotContain("server detail text");
            }

            @Test
            void reportsNoneWhenThereIsNoCause() {
                assertThat(GlobalExceptionHandler.describeCause(new NoChannelConfigException("WEB", "No channel config found in db"))).isEqualTo("none");
            }

            @Test
            void missingConfigurationResponseIsUnchanged() {
                ResponseEntity<Map<String, Object>> response = new GlobalExceptionHandler().handleNoPolicyConfig(
                        new NoPolicyConfigException("ALL", "No policy group found in db"), MockServerHttpRequest.get("/policy-config/all").build());

                assertThat(response.getStatusCode().value()).isEqualTo(500);
                assertThat(response.getBody()).containsEntry("error", "No policy config found in db");
            }
        }
      narrative_explanation: Pins the logging helper (root-cause type, SQL state and error code, never the message) and shows that the response for genuinely missing configuration stays 500 with the same error text.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-003-02
    validates_target_ids:
    - TGT-003-02
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-003-04
    test_symbol: PolicyConfigServiceErrorCauseTest
    validates_target_ids:
    - TGT-003-01
    priority: P2
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-003-05
    test_symbol: GlobalExceptionHandlerDependencyFailureTest
    validates_target_ids:
    - TGT-003-03
    priority: P2
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: false
    blocked_by:
    - APR-3A-002
    - target:TGT-003-03
  - test_target_id: TGT-003-06
    test_symbol: GlobalExceptionHandlerCauseLoggingTest
    validates_target_ids:
    - TGT-003-02
    priority: P2
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - A repository error on the policy path produces NoPolicyConfigException with the database failure as cause and the unchanged message 'No policy group found in db'.
  - An empty policy table still produces NoPolicyConfigException without a cause and the same message.
  - The NoChannelConfig and NoPolicyConfig handler log lines include the root-cause type (and SQL state and error code for R2DBC exceptions); response bodies are unchanged.
  - 'After approval APR-3A-002 only: a TimeoutException or an unavailable or slow database answers 503 with error ''Database unavailable or did not respond in time''; grammar and permission failures keep 500, whether thrown directly or as the cause of another exception; an IllegalArgumentException answers 400; a missing configuration row still answers 500 ''No channel config found in db'' / ''No policy config found in db''.'
  validation_commands:
  - mvn -f source/pom.xml -Dtest=PolicyConfigServiceErrorCauseTest,GlobalExceptionHandlerCauseLoggingTest test
  - 'After approval APR-3A-002 only: mvn -f source/pom.xml -Dtest=GlobalExceptionHandlerDependencyFailureTest test'
  risks:
  - Changing 500 to 503/400 changes the meaning of HTTP statuses for every caller of the four endpoints; it is gated on the API owner (APR-3A-002) and must be communicated to callers before release.
  - Exception messages are not added to logs; only the root-cause class, SQL state and error code are logged, so no new data reaches the logs (EG-014 classification unchanged).
  compatibility_considerations:
  - Allowed targets keep every status code and response body unchanged.
  - The gated mapping keeps the existing body fields (timestamp, path, status, error) and adds no customer data.
  rollback_considerations:
  - Revert the onErrorMap line and the log statements; revert the gated handlers independently if callers object after release.
  depends_on_change_ids:
  - CHANGE-AA-004
  required_by_change_ids: []
  pre_amendment_required_by_change_ids:
  - CHANGE-AA-010
  release_gates:
  - 'After approval APR-3A-002: callers of POST /refund/eligibility, GET /cohort/{uuid}, GET /channel-config/{channel} and GET /policy-config/all informed of the 503/400 contract.'
  approval_summary:
  - register_id: APR-3A-002
    kind: approval
    required_approvers:
    - api_owner_partner_contract
    status: not_available
    target_ids:
    - TGT-003-03
    - TGT-003-05
  open_questions:
  - id: OQ-3A-004
    question: Which status codes does the API owner approve for database unavailability and deadline expiry (503 is proposed for both) and for invalid input (400 proposed)?
    owner: api_owner
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-004: Make the eligibility deadline and the retry schedule deployment-configurable with today's values as defaults, add an optional deadline to the single-read endpoints and the startup warm-ups, and refuse explicitly configured schedules that cannot fit inside their deadline.

* Finding `F-004` (resiliency, severity critical), primary control `SQL-009`; priority **P1** under `P1-RCV-002`; wave 1; complexity medium.
* Allowed now (amended): TGT-004-01, TGT-004-02, TGT-004-03, TGT-004-04, TGT-004-05, TGT-004-11, TGT-004-12, TGT-004-13, TGT-004-14, TGT-004-15, TGT-004-16, TGT-004-17. Approval pending: TGT-004-06, TGT-004-18. Withdrawn: TGT-004-07, TGT-004-08, TGT-004-09, TGT-004-10. Targeted discovery: none.
* Depends on: none. Required by: CHANGE-AA-003 (CHANGE-AA-010 rejected).
* Human SME amendment: AMEND-2026-12-01-004 (content). The amendment record below is authoritative for Step 4.

#### SME Amendment: CHANGE-AA-004

```yaml
sme_amendment:
  change_id: CHANGE-AA-004
  amendment_ids: [AMEND-2026-12-01-004]
  priority_changed: false
  classification_changed: false
  wave_changed: false
  plan_interpretation_changed: PLAN-INTERP-002 no longer applies to this change; the SME chose required, validated settings with illustrative defaults in application.yml (PLAN-INTERP-005).
  amended_objective: Give every database read path a validated, configurable deadline and a configurable retry schedule that provably fits inside it.
  amended_proposed_behavior: DatabaseResilienceProperties binds ocrr.database.eligibility-timeout, operation-timeout, retry-max-attempts and retry-backoff; every value is required (@NotNull, retry-max-attempts >= 0) and startup fails when either deadline is not longer than the nominal backoff total backoff x (2^attempts - 1). application.yml supplies illustrative defaults (5s, 5s, 2 retries, 500 ms = 1.5 s of nominal backoff). The eligibility deadline comes from configuration; the channel and policy service reads (and therefore their endpoints, the eligibility decision and both cache warm-ups) apply the operation deadline inside the service, retries included. The cohort endpoint deadline stays gated (APR-3A-004).
  amended_what_this_solves: Every read endpoint can be bounded per environment, retries always fit inside the configured deadline, and deadlines can be aligned with caller and gateway budgets without a code release.
  allowed_target_ids: [TGT-004-01, TGT-004-02, TGT-004-03, TGT-004-04, TGT-004-05, TGT-004-11, TGT-004-12, TGT-004-13, TGT-004-14, TGT-004-15, TGT-004-16, TGT-004-17]
  approval_pending_target_ids: [TGT-004-06, TGT-004-18]
  withdrawn_target_ids: [TGT-004-07, TGT-004-08, TGT-004-09, TGT-004-10]
  targeted_discovery_target_ids: []
  amended_affected_files:
  - source/src/main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java (new)
  - source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  - source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
  - source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
  - source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
  - source/src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java (gated APR-3A-004)
  - source/src/main/resources/application.yml
  - source/src/test/java/com/safeway/ocrr/properties/DatabaseResiliencePropertiesTest.java (new)
  - source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java
  - source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
  - source/src/test/java/com/safeway/ocrr/service/DatabaseOperationTimeoutTest.java (new)
  - source/src/test/java/com/safeway/ocrr/service/ConfigServicesRetrySettingsTest.java (new)
  - source/src/test/java/com/safeway/ocrr/service/WarmUpReadDeadlineTest.java (new)
  - source/src/test/java/com/safeway/ocrr/controller/CohortEndpointDeadlineTest.java (new, gated)
  target_amendments:
  - target_id: TGT-004-01
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java
    symbol: DatabaseResilienceProperties
    target_state: new_file
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      package com.safeway.ocrr.properties;

      import com.safeway.ocrr.utils.QualificationUtils;
      import jakarta.validation.constraints.AssertTrue;
      import jakarta.validation.constraints.NotNull;
      import jakarta.validation.constraints.PositiveOrZero;
      import lombok.Data;
      import org.springframework.boot.context.properties.ConfigurationProperties;
      import org.springframework.context.annotation.Configuration;
      import org.springframework.validation.annotation.Validated;
      import reactor.util.retry.Retry;

      import java.time.Duration;

      /** Deadlines and retry schedule of the Azure SQL reads; the values come from application.yml. */
      @Configuration
      @ConfigurationProperties(prefix = "ocrr.database")
      @Validated
      @Data
      public class DatabaseResilienceProperties {

          /** Overall deadline of the eligibility decision (cohort, channel and policy reads together, retries included). */
          @NotNull
          private Duration eligibilityTimeout;

          /** Deadline of one channel or policy read, retries included, and of the channel cache warm-up. */
          @NotNull
          private Duration operationTimeout;

          /** Retries after the first attempt for transient failures. */
          @NotNull
          @PositiveOrZero
          private Integer retryMaxAttempts;

          /** First backoff; every later retry doubles it (before jitter). */
          @NotNull
          private Duration retryBackoff;

          public Retry retry() {
              return QualificationUtils.getRetry(retryMaxAttempts, retryBackoff);
          }

          /** Both deadlines must be longer than the nominal backoff total, backoff x (2^attempts - 1), before jitter. */
          @AssertTrue(message = "ocrr.database deadlines must be longer than the nominal retry backoff")
          public boolean isRetryInsideDeadlines() {
              if (eligibilityTimeout == null || operationTimeout == null || retryMaxAttempts == null || retryBackoff == null) {
                  return true; // reported by @NotNull
              }
              Duration backoffTotal = retryBackoff.multipliedBy((1L << retryMaxAttempts) - 1);
              return eligibilityTimeout.compareTo(backoffTotal) > 0 && operationTimeout.compareTo(backoffTotal) > 0;
          }
      }
    narrative_explanation: Startup fails if a value is missing or a deadline is too short for the retry schedule, so a deadline shorter than its retries (today 5 s against 14 s of backoff) can no longer be configured. Requires jakarta.validation on the classpath, as version 1.0 did; Step 4 confirms spring-boot-starter-validation (or another Bean Validation provider) is present.
  - target_id: TGT-004-02
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
    symbol: QualificationUtils.getDefaultRetry / getRetry (advisory lines 68-74)
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
          public static Retry getDefaultRetry() {
              return getRetry(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS));
          }

          public static Retry getRetry(int maxAttempts, Duration backoff) {
              return Retry.backoff(maxAttempts, backoff)
                      .doBeforeRetry(retrySignal ->
                              log.warn("Retrying DB operation, attempt {} due to error: {}", retrySignal.totalRetries() + 1, retrySignal.failure().toString())
                      )
                      .filter(QualificationUtils::isTransientError);
          }
    narrative_explanation: Existing callers of getDefaultRetry() keep today's schedule. Only the retry methods are touched; isTransientError belongs to TGT-005-01 in the same file.
  - target_id: TGT-004-03
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
    symbol: ChannelConfigService.getChannelConfig / getAllActiveChannelConfiguration (advisory lines 30-51)
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import com.safeway.ocrr.properties.DatabaseResilienceProperties;

          @Autowired
          private DatabaseResilienceProperties databaseResilience;

          private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {
              List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);
              if (cached != null && !cached.isEmpty()) {
                  log.info("Cache hit for the key: {}", cacheKey);
                  return Flux.fromIterable(cached);
              }
              log.warn("channel-config: fetching from db for the key: {}", cacheKey);
              return dbSupplier.get()
                      .collectList()
                      .doOnNext(list -> {
                          if (list != null && !list.isEmpty()) {
                              channelConfigCache.put(cacheKey, list);
                          }
                      })
                      .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))
                      .retryWhen(databaseResilience.retry())
                      .timeout(databaseResilience.getOperationTimeout())
                      .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
          }

          public Flux<ChannelConfig> getAllActiveChannelConfiguration() {
              return channelConfigRepository.findByIsActiveTrueOrderByRuleOrderAsc().map(QualificationUtils::toChannelConfig)
                      .collectList()
                      .timeout(databaseResilience.getOperationTimeout())
                      .flatMapMany(Flux::fromIterable);
          }
    narrative_explanation: The deadline covers the whole read, retries included (Flux.timeout applied after collectList bounds the whole read, not the gap between rows). The channel endpoint, the eligibility decision and the channel cache warm-up all use these methods, so they need no change of their own. Step 4 confirms getAllActiveChannelConfiguration's current body before replacing it.
  - target_id: TGT-004-04
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
    symbol: PolicyConfigService.getPoliciesWithCache (retry and operation deadline)
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import com.safeway.ocrr.properties.DatabaseResilienceProperties;

          @Autowired
          private DatabaseResilienceProperties databaseResilience;

          private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {
              List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);
              if (cached != null && !cached.isEmpty()) {
                  log.info("Cache hit for the key {}", cacheKey);
                  return Flux.fromIterable(cached);
              }
              log.warn("policy-config: fetching from db for the key: {}", cacheKey);
              return dbSupplier.get()
                      .collectList()
                      .doOnNext(list -> {
                          if (!CollectionUtils.isEmpty(list)) {
                              policyConfigCache.put(cacheKey, list);
                          }
                      })
                      .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))
                      .retryWhen(databaseResilience.retry())
                      .timeout(databaseResilience.getOperationTimeout())
                      .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));
          }
    narrative_explanation: The policy endpoint, the eligibility decision and the policy cache warm-up all use this method, so they need no change of their own. CHANGE-AA-003 (TGT-003-01, P2) later replaces the onErrorResume with a cause-preserving onErrorMap.
  - target_id: TGT-004-05
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
    symbol: RefundQualificationService.getRefundQualification (timeout)
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import com.safeway.ocrr.properties.DatabaseResilienceProperties;

          @Autowired
          private DatabaseResilienceProperties databaseResilience;

                      .map(tuple -> buildQualificationResponse(request, tuple))
                      .timeout(databaseResilience.getEligibilityTimeout())
    narrative_explanation: The eligibility deadline now comes from configuration; error handling is unchanged. The static import of ofSeconds and TIMEOUT_SECONDS become unused here.
  - target_id: TGT-004-06
    disposition: revised_gate_unchanged
    implementation_allowed_after_amendment: false
    approval_required: APR-3A-004
    repository_path: source/src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java
    illustrative_code: |
      // Illustrative proposal only.
      import com.safeway.ocrr.properties.DatabaseResilienceProperties;

          @Autowired
          DatabaseResilienceProperties databaseResilience;

          @GetMapping("/cohort/{uuid}")
          public Mono<CustomerCohortResponse> getCustomerCohort(@RequestHeader String requestId,
                                                                @RequestHeader String source,
                                                                @PathVariable("uuid") String uuid) {
              return customerCohortService.getCustomerCohort(requestId, source, uuid)
                      .timeout(databaseResilience.getOperationTimeout());
          }
    narrative_explanation: 'Optional: a stalled lookup on GET /cohort/{uuid} then ends with an error instead of waiting; the eligibility decision is not affected. Whether it should end in an error or return the counted default cohort is the application owner''s decision (APR-3A-004). If applied, any @WebFluxTest slice of this controller must provide a DatabaseResilienceProperties bean.'
  - target_id: TGT-004-07
    disposition: withdrawn
    implementation_allowed_after_amendment: false
    reason: The operation deadline is applied inside ChannelConfigService (TGT-004-03), so ChannelConfigController needs no change.
  - target_id: TGT-004-08
    disposition: withdrawn
    implementation_allowed_after_amendment: false
    reason: The operation deadline is applied inside PolicyConfigService (TGT-004-04), so PolicyConfigController needs no change.
  - target_id: TGT-004-09
    disposition: withdrawn
    implementation_allowed_after_amendment: false
    reason: ChannelCache's warm-up calls getAllActiveChannelConfiguration, which now carries the operation deadline (TGT-004-03).
  - target_id: TGT-004-10
    disposition: withdrawn
    implementation_allowed_after_amendment: false
    reason: PolicyCache's warm-up calls getAllPolicy, which now carries the operation deadline (TGT-004-04).
  - target_id: TGT-004-11
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/resources/application.yml
    symbol: ocrr.database.eligibility-timeout / operation-timeout / retry-max-attempts / retry-backoff
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      # Illustrative proposal only.
      # Added at the root of application.yml; the defaults are illustrative and each environment can override them.
      ocrr:
        database:
          eligibility-timeout: ${OCRR_DATABASE_ELIGIBILITY_TIMEOUT:5s}
          operation-timeout: ${OCRR_DATABASE_OPERATION_TIMEOUT:5s}
          retry-max-attempts: ${OCRR_DATABASE_RETRY_MAX_ATTEMPTS:2}
          retry-backoff: ${OCRR_DATABASE_RETRY_BACKOFF:500ms}
    narrative_explanation: The defaults are examples that fit together (2 retries starting at 500 ms add 1.5 s of nominal backoff, inside the 5-second deadlines). Keys are flat (retry-max-attempts, retry-backoff), not the version 1.0 nested retry.* keys. Merge with the management block of TGT-001-04; CHANGE-AA-006 (P2) later adds ocrr.database.pool under the same block.
  - target_id: TGT-004-12
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/test/java/com/safeway/ocrr/properties/DatabaseResiliencePropertiesTest.java
    target_state: new_file
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      package com.safeway.ocrr.properties;

      import org.junit.jupiter.api.Test;
      import org.springframework.boot.autoconfigure.AutoConfigurations;
      import org.springframework.boot.autoconfigure.context.ConfigurationPropertiesAutoConfiguration;
      import org.springframework.boot.autoconfigure.validation.ValidationAutoConfiguration;
      import org.springframework.boot.context.properties.bind.Binder;
      import org.springframework.boot.env.YamlPropertySourceLoader;
      import org.springframework.boot.test.context.runner.ApplicationContextRunner;
      import org.springframework.core.env.StandardEnvironment;
      import org.springframework.core.io.ClassPathResource;

      import java.io.IOException;
      import java.time.Duration;

      import static org.assertj.core.api.Assertions.assertThat;

      class DatabaseResiliencePropertiesTest {

          private final ApplicationContextRunner runner = new ApplicationContextRunner()
                  .withConfiguration(AutoConfigurations.of(ConfigurationPropertiesAutoConfiguration.class, ValidationAutoConfiguration.class))
                  .withUserConfiguration(DatabaseResilienceProperties.class);

          @Test
          void consistentScheduleIsAccepted() {
              runner.withPropertyValues("ocrr.database.eligibility-timeout=5s", "ocrr.database.operation-timeout=5s",
                              "ocrr.database.retry-max-attempts=2", "ocrr.database.retry-backoff=500ms")
                      .run(context -> {
                          assertThat(context).hasNotFailed();
                          DatabaseResilienceProperties properties = context.getBean(DatabaseResilienceProperties.class);
                          assertThat(properties.getEligibilityTimeout()).isEqualTo(Duration.ofSeconds(5));
                          assertThat(properties.retry()).isNotNull();
                      });
          }

          @Test
          void applicationYamlDefaultsAreBoundAndConsistent() throws IOException {
              StandardEnvironment environment = new StandardEnvironment();
              environment.getPropertySources().remove(StandardEnvironment.SYSTEM_ENVIRONMENT_PROPERTY_SOURCE_NAME);
              new YamlPropertySourceLoader().load("application.yml", new ClassPathResource("application.yml"))
                      .forEach(environment.getPropertySources()::addLast);

              DatabaseResilienceProperties bound = Binder.get(environment).bindOrCreate("ocrr.database", DatabaseResilienceProperties.class);

              assertThat(bound.getEligibilityTimeout()).isEqualTo(Duration.ofSeconds(5));
              assertThat(bound.getOperationTimeout()).isEqualTo(Duration.ofSeconds(5));
              assertThat(bound.getRetryMaxAttempts()).isEqualTo(2);
              assertThat(bound.getRetryBackoff()).isEqualTo(Duration.ofMillis(500));
              assertThat(bound.isRetryInsideDeadlines()).isTrue();
          }

          @Test
          void missingValueFailsStartup() {
              runner.withPropertyValues("ocrr.database.eligibility-timeout=5s", "ocrr.database.operation-timeout=5s",
                              "ocrr.database.retry-max-attempts=2")
                      .run(context -> assertThat(context).hasFailed());
          }

          @Test
          void todaysScheduleInsideAFiveSecondDeadlineFailsStartup() {
              // 3 retries from 2 s add 14 s of nominal backoff, longer than the 5 s deadline.
              runner.withPropertyValues("ocrr.database.eligibility-timeout=5s", "ocrr.database.operation-timeout=5s",
                              "ocrr.database.retry-max-attempts=3", "ocrr.database.retry-backoff=2s")
                      .run(context -> assertThat(context).hasFailed());
          }

          @Test
          void operationDeadlineShorterThanTheScheduleFailsStartup() {
              runner.withPropertyValues("ocrr.database.eligibility-timeout=5s", "ocrr.database.operation-timeout=1s",
                              "ocrr.database.retry-max-attempts=2", "ocrr.database.retry-backoff=500ms")
                      .run(context -> assertThat(context).hasFailed());
          }
      }
    narrative_explanation: Proves the required settings, the illustrative application.yml defaults, and that a deadline not longer than the nominal backoff total stops startup. Replaces the version 1.0 blank-keeps-today tests.
  - target_id: TGT-004-13
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import com.safeway.ocrr.properties.DatabaseResilienceProperties;
      import org.junit.jupiter.api.BeforeEach;
      import org.mockito.Spy;
      import reactor.core.publisher.Flux;

      import java.time.Duration;
      import java.util.concurrent.TimeoutException;

          // Required by the service; @InjectMocks injects this spy, so the existing tests also get the settings.
          @Spy
          DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

          @BeforeEach
          void databaseSettings() {
              databaseResilience.setEligibilityTimeout(Duration.ofSeconds(5));
              databaseResilience.setOperationTimeout(Duration.ofSeconds(5));
              databaseResilience.setRetryMaxAttempts(2);
              databaseResilience.setRetryBackoff(Duration.ofMillis(500));
          }

          @Test
          void eligibilityFailsAtTheConfiguredDeadline() {
              databaseResilience.setEligibilityTimeout(Duration.ofSeconds(2));
              when(cohortService.getCustomerCohort(anyString(), anyString(), anyString())).thenReturn(Mono.never());
              when(channelConfigService.getChannelConfigurationByChannel(anyString())).thenReturn(Flux.fromIterable(channels));
              when(policyConfigService.getAllPolicy()).thenReturn(Flux.fromIterable(policies));

              StepVerifier.withVirtualTime(() -> service.getRefundQualification(request))
                      .expectSubscription()
                      .expectNoEvent(Duration.ofMillis(1999))
                      .thenAwait(Duration.ofMillis(1))
                      .expectError(TimeoutException.class)
                      .verify();
          }
    narrative_explanation: The service field is now a required injection without defaults, so the spy is populated before every test, including the existing ones (otherwise getRefundQualification fails with a NullPointerException). The version 1.0 test for the unconfigured 5 s fallback is dropped because no fallback exists.
  - target_id: TGT-004-14
    disposition: retained
    implementation_allowed_after_amendment: true
  - target_id: TGT-004-15
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/test/java/com/safeway/ocrr/service/DatabaseOperationTimeoutTest.java
    symbol: DatabaseOperationTimeoutTest (service-level operation deadline; replaces the controller-level test)
    target_state: new_file
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      package com.safeway.ocrr.service;

      import com.github.benmanes.caffeine.cache.Caffeine;
      import com.safeway.ocrr.exception.NoChannelConfigException;
      import com.safeway.ocrr.exception.NoPolicyConfigException;
      import com.safeway.ocrr.properties.DatabaseResilienceProperties;
      import com.safeway.ocrr.repository.ChannelConfigRepository;
      import com.safeway.ocrr.repository.PolicyConfigRepository;
      import org.junit.jupiter.api.Test;
      import org.springframework.test.util.ReflectionTestUtils;
      import reactor.core.publisher.Flux;
      import reactor.test.StepVerifier;

      import java.time.Duration;
      import java.util.concurrent.TimeoutException;

      import static org.assertj.core.api.Assertions.assertThat;
      import static org.mockito.Mockito.mock;
      import static org.mockito.Mockito.when;

      class DatabaseOperationTimeoutTest {

          static DatabaseResilienceProperties operationTimeout(Duration timeout) {
              DatabaseResilienceProperties properties = new DatabaseResilienceProperties();
              properties.setEligibilityTimeout(Duration.ofSeconds(5));
              properties.setOperationTimeout(timeout);
              properties.setRetryMaxAttempts(0);
              properties.setRetryBackoff(Duration.ofMillis(100));
              return properties;
          }

          @Test
          void channelReadEndsAStalledQueryAtTheOperationDeadline() {
              ChannelConfigRepository repository = mock(ChannelConfigRepository.class);
              when(repository.findByChannelAndIsActiveTrueOrderByRuleOrderAsc("WEB")).thenAnswer(invocation -> Flux.never());
              ChannelConfigService service = new ChannelConfigService();
              ReflectionTestUtils.setField(service, "channelConfigRepository", repository);
              ReflectionTestUtils.setField(service, "channelConfigCache", Caffeine.newBuilder().build());
              ReflectionTestUtils.setField(service, "databaseResilience", operationTimeout(Duration.ofSeconds(1)));

              StepVerifier.withVirtualTime(() -> service.getChannelConfigurationByChannel("WEB"))
                      .expectSubscription()
                      .expectNoEvent(Duration.ofMillis(999))
                      .thenAwait(Duration.ofMillis(1))
                      .expectErrorSatisfies(error -> {
                          assertThat(error).isInstanceOf(NoChannelConfigException.class);
                          assertThat(error.getCause()).isInstanceOf(TimeoutException.class);
                      })
                      .verify();
          }

          @Test
          void policyReadEndsAStalledQueryAtTheOperationDeadline() {
              PolicyConfigRepository repository = mock(PolicyConfigRepository.class);
              when(repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc()).thenAnswer(invocation -> Flux.never());
              PolicyConfigService service = new PolicyConfigService();
              ReflectionTestUtils.setField(service, "repository", repository);
              ReflectionTestUtils.setField(service, "policyConfigCache", Caffeine.newBuilder().build());
              ReflectionTestUtils.setField(service, "databaseResilience", operationTimeout(Duration.ofSeconds(1)));

              StepVerifier.withVirtualTime(service::getAllPolicy)
                      .expectSubscription()
                      .expectNoEvent(Duration.ofMillis(999))
                      .thenAwait(Duration.ofMillis(1))
                      .expectError(NoPolicyConfigException.class)
                      .verify();
          }
      }
    narrative_explanation: Proves the operation deadline inside both cache-aside service reads, which serve GET /channel-config/{channel}, GET /policy-config/all and the eligibility decision. Because the deadline follows collectList, a read whose rows keep arriving slowly is bounded the same way.
    validates_target_ids: [TGT-004-01, TGT-004-03, TGT-004-04]
  - target_id: TGT-004-16
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/test/java/com/safeway/ocrr/service/ConfigServicesRetrySettingsTest.java
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only. Replaces oneRetry() of the version 1.0 test; both test methods stay unchanged.
          private static DatabaseResilienceProperties oneRetry() {
              DatabaseResilienceProperties properties = new DatabaseResilienceProperties();
              properties.setEligibilityTimeout(Duration.ofSeconds(5));
              properties.setOperationTimeout(Duration.ofSeconds(5));
              properties.setRetryMaxAttempts(1);
              properties.setRetryBackoff(Duration.ofMillis(100));
              return properties;
          }
    narrative_explanation: Uses the flat SME setters and supplies both deadlines, which the services now apply.
  - target_id: TGT-004-17
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/test/java/com/safeway/ocrr/service/WarmUpReadDeadlineTest.java
    symbol: WarmUpReadDeadlineTest (replaces CacheWarmUpDeadlineTest)
    target_state: new_file
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      package com.safeway.ocrr.service;

      import com.github.benmanes.caffeine.cache.Caffeine;
      import com.safeway.ocrr.exception.NoPolicyConfigException;
      import com.safeway.ocrr.repository.ChannelConfigRepository;
      import com.safeway.ocrr.repository.PolicyConfigRepository;
      import org.junit.jupiter.api.Test;
      import org.springframework.test.util.ReflectionTestUtils;
      import reactor.core.publisher.Flux;
      import reactor.test.StepVerifier;

      import java.time.Duration;
      import java.util.concurrent.TimeoutException;
      import java.util.concurrent.atomic.AtomicBoolean;

      import static org.assertj.core.api.Assertions.assertThat;
      import static org.mockito.Mockito.mock;
      import static org.mockito.Mockito.when;

      class WarmUpReadDeadlineTest {

          private final AtomicBoolean cancelled = new AtomicBoolean();

          @Test
          void channelWarmUpReadIsAbandonedAtTheOperationDeadline() {
              ChannelConfigRepository repository = mock(ChannelConfigRepository.class);
              when(repository.findByIsActiveTrueOrderByRuleOrderAsc()).thenAnswer(invocation -> Flux.never().doOnCancel(() -> cancelled.set(true)));
              ChannelConfigService service = new ChannelConfigService();
              ReflectionTestUtils.setField(service, "channelConfigRepository", repository);
              ReflectionTestUtils.setField(service, "channelConfigCache", Caffeine.newBuilder().build());
              ReflectionTestUtils.setField(service, "databaseResilience", DatabaseOperationTimeoutTest.operationTimeout(Duration.ofSeconds(1)));

              StepVerifier.withVirtualTime(service::getAllActiveChannelConfiguration)
                      .expectSubscription()
                      .thenAwait(Duration.ofSeconds(1))
                      .expectError(TimeoutException.class)
                      .verify();
              assertThat(cancelled).isTrue();
          }

          @Test
          void policyWarmUpReadIsAbandonedAtTheOperationDeadline() {
              PolicyConfigRepository repository = mock(PolicyConfigRepository.class);
              when(repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc()).thenAnswer(invocation -> Flux.never().doOnCancel(() -> cancelled.set(true)));
              PolicyConfigService service = new PolicyConfigService();
              ReflectionTestUtils.setField(service, "repository", repository);
              ReflectionTestUtils.setField(service, "policyConfigCache", Caffeine.newBuilder().build());
              ReflectionTestUtils.setField(service, "databaseResilience", DatabaseOperationTimeoutTest.operationTimeout(Duration.ofSeconds(1)));

              StepVerifier.withVirtualTime(service::getAllPolicy)
                      .expectSubscription()
                      .thenAwait(Duration.ofSeconds(1))
                      .expectError(NoPolicyConfigException.class)
                      .verify();
              assertThat(cancelled).isTrue();
          }
      }
    narrative_explanation: ChannelCache.loadChannelConfigs and PolicyCache.loadAllPolicies stay unchanged and fire-and-forget; their reads (getAllActiveChannelConfiguration and getAllPolicy) now give up a stalled query at the operation deadline and cancel it.
    validates_target_ids: [TGT-004-03, TGT-004-04]
  - target_id: TGT-004-18
    disposition: retained_gate_unchanged
    implementation_allowed_after_amendment: false
    approval_required: APR-3A-004
    note: Unchanged; the controller reads only getOperationTimeout, so the version 1.0 settings object still suffices.
  amended_proposed_tests:
  - {test_target_id: TGT-004-12, test_symbol: DatabaseResiliencePropertiesTest, validates_target_ids: [TGT-004-01, TGT-004-11], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-004-13, test_symbol: RefundQualificationServiceTest, validates_target_ids: [TGT-004-05], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-004-14, test_symbol: QualificationUtilsTest (configured retry schedule), validates_target_ids: [TGT-004-02], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-004-15, test_symbol: DatabaseOperationTimeoutTest, validates_target_ids: [TGT-004-01, TGT-004-03, TGT-004-04], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-004-16, test_symbol: ConfigServicesRetrySettingsTest, validates_target_ids: [TGT-004-03, TGT-004-04], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-004-17, test_symbol: WarmUpReadDeadlineTest, validates_target_ids: [TGT-004-03, TGT-004-04], priority: P1, implementation_allowed: true, blocked_by: []}
  - {test_target_id: TGT-004-18, test_symbol: CohortEndpointDeadlineTest, validates_target_ids: [TGT-004-06], priority: P1, implementation_allowed: false, blocked_by: [APR-3A-004, 'target:TGT-004-06']}
  amended_acceptance_criteria:
  - All four ocrr.database.* values are required; application.yml supplies the illustrative defaults 5s, 5s, 2 and 500ms, and each environment can override them.
  - The eligibility decision fails with a TimeoutException at the configured eligibility deadline.
  - The channel and policy service reads, and therefore GET /channel-config/{channel}, GET /policy-config/all and both cache warm-ups, end a stalled read at the configured operation deadline, retries included.
  - The configured retry schedule is used by the channel and policy reads; QualificationUtils.getDefaultRetry() keeps today's schedule for any other caller.
  - Startup fails when a value is missing or when either deadline is not longer than the nominal backoff total.
  - 'After approval APR-3A-004 only: the operation deadline ends a stalled GET /cohort/{uuid} lookup as the owner decided.'
  amended_validation_commands:
  - mvn -f source/pom.xml -Dtest=DatabaseResiliencePropertiesTest,RefundQualificationServiceTest,QualificationUtilsTest,DatabaseOperationTimeoutTest,ConfigServicesRetrySettingsTest,WarmUpReadDeadlineTest test
  - 'After approval APR-3A-004 only: mvn -f source/pom.xml -Dtest=CohortEndpointDeadlineTest test'
  amended_release_gates:
  - Deployment values for OCRR_DATABASE_ELIGIBILITY_TIMEOUT, OCRR_DATABASE_OPERATION_TIMEOUT, OCRR_DATABASE_RETRY_MAX_ATTEMPTS and OCRR_DATABASE_RETRY_BACKOFF agreed with the caller and gateway timeout budgets, or the illustrative defaults explicitly accepted (EG-009).
  - 'Decision UD-3A-001: the eligibility deadline is kept at or above the 5-second pool acquisition bound (maxAcquireTimeSeconds), otherwise cohort lookups that return the default cohort today turn into deadline errors.'
  amended_risks:
  - RISK-3A-008, RISK-3A-009, RISK-3A-010 and RISK-3A-027 unchanged.
  - 'RISK-3A-030: Unlike version 1.0, every path changes behavior on deployment: the channel and policy reads and both warm-ups gain a 5 s default deadline, and the eligibility retry schedule changes from 3 x 2 s to 2 x 500 ms. Confirm the defaults with the application owner before release.'
  - 'RISK-3A-031: isRetryInsideDeadlines computes 1L << retryMaxAttempts; values of 63 or more overflow Duration.multipliedBy. Validation still stops startup, but with an ArithmeticException instead of the constraint message.'
  - 'RISK-3A-032: The required @Autowired DatabaseResilienceProperties fields make every unit test that builds ChannelConfigService, PolicyConfigService or RefundQualificationService without Spring supply a populated settings object (TGT-003-04, TGT-004-13, TGT-004-15 to TGT-004-17).'
  amended_compatibility_considerations:
  - QualificationUtils.getDefaultRetry() keeps its behavior for any other caller.
  - The version 1.0 optional injection with default instances is replaced by required injection.
  amended_rollback_considerations:
  - Restore the constants in the three services and remove the properties class and the ocrr.database.* block.
  amended_required_by_change_ids: [CHANGE-AA-003]
  open_questions_unchanged: [OQ-3A-005, OQ-3A-012]
```

Pre-amendment change record (version 1.0, retained for history; superseded where the amendment above differs):

```yaml
change:
  change_id: CHANGE-AA-004
  sme_amendment_ref: 'AMEND-2026-12-01-004 (see SME Amendment: CHANGE-AA-004; authoritative)'
  disposition: planned
  plan_version: '1.1'
  finding_ids:
  - F-004
  primary_finding_id: F-004
  primary_control_id: SQL-009
  related_control_ids:
  - SQL-002
  - APP-AA-004
  category: timeouts_and_retry_budget
  severity_from_step2: critical
  assessment_domains:
  - application_code
  - application_configuration
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - fault_tolerance
    - retry_management
    - availability
    failure_scenario: 'CFS-002: Azure SQL slow or unresponsive during request handling.'
    target_architecture_element: TAE-002 Azure SQL authoritative state
    causal_mechanism: missing operation deadlines on three endpoints and hard-coded retry delays that exceed the only deadline
    material_impact: Requests can hang and hold pool connections during database degradation, and the effective retry behavior differs from the declared one, reducing availability of the active region.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code shows unbounded database paths and a misaligned retry budget under a credible database-degradation scenario.
  resiliency_related: true
  priority:
    value: P1
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P1-RCV-002
    secondary_rule_ids: []
    rationale: 'Only POST /refund/eligibility has a deadline (hard-coded 5 s); GET /cohort, GET /channel-config, GET /policy-config/all and the startup warm-ups run Azure SQL queries without any repository-owned bound, and the hard-coded retry backoffs (about 2 s, 4 s, 8 s) exceed the only deadline. During database slowness (CFS-002) requests can hang and hold pool connections, and the deadline cannot be aligned with caller budgets without a release: missing and misaligned timeouts are P1-RCV-002.'
    p0_elevation_evaluation: 'P0-AA-004: no readiness mechanism in this root cause. P0-AA-001/002/003/005/006/007, P0-DUR-001/002/003, P0-RCV-001, P0-SEC-001: the paths are reads; no startup, region, state, durability or security mechanism is involved.'
    severity_used_as_sole_input: false
    calculated_priority: P1
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 1
  complexity: medium
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-004-01
    - TGT-004-02
    - TGT-004-03
    - TGT-004-04
    - TGT-004-05
    - TGT-004-11
    - TGT-004-12
    - TGT-004-13
    - TGT-004-14
    - TGT-004-15
    - TGT-004-16
    - TGT-004-17
    approval_pending_target_ids:
    - TGT-004-06
    - TGT-004-18
    withdrawn_target_ids:
    - TGT-004-07
    - TGT-004-08
    - TGT-004-09
    - TGT-004-10
    targeted_discovery_target_ids: []
    amended_by: AMEND-2026-12-01-004
    pre_amendment_allowed_target_ids: [TGT-004-01, TGT-004-02, TGT-004-03, TGT-004-04, TGT-004-05, TGT-004-07, TGT-004-08, TGT-004-09, TGT-004-10, TGT-004-11, TGT-004-12, TGT-004-13, TGT-004-14, TGT-004-15, TGT-004-16, TGT-004-17]
    rule: Step 4 implements only the allowed_target_ids above, using the SME amendment code for revised targets; gated targets wait for their approval record; withdrawn targets are never implemented.
  objective: Give every database read path a configurable overall deadline and make the retry schedule configurable and provably inside that deadline, without changing behavior while nothing is configured.
  existing_behavior:
    description: RefundQualificationService applies timeout(ofSeconds(TIMEOUT_SECONDS = 5)); the channel and policy cache-aside reads retry with Retry.backoff(MAX_RETRY_ATTEMPTS = 3, RETRY_BACKOFF_SECONDS = 2); the cohort, channel and policy endpoints and the startup warm-ups have no timeout; R2dbcConfig sets no statement timeout. All values are compile-time constants.
    observed_behavior_step2: 'Only RefundQualificationService.getRefundQualification applies a deadline: timeout(ofSeconds(TIMEOUT_SECONDS)) over the zipped cohort, channel and policy lookups, where TIMEOUT_SECONDS = 5 is a compile-time constant. GET /cohort/{uuid}, GET /channel-config/{channel}, GET /policy-config/all and the startup warm-ups run database queries without any timeout operator. R2dbcConfig sets no statement, query or lock-wait timeout (such options could only arrive through the unresolved db.url). Inside the 5s deadline the channel and policy lookups use Retry.backoff(MAX_RETRY_ATTEMPTS = 3, RETRY_BACKOFF_SECONDS = 2), whose three exponential backoff delays (about 2s, 4s and 8s before jitter) alone add up to more than 5 seconds, so the full retry schedule cannot complete inside the deadline. None of these values can be changed without a code release.'
    risk_statement_step2: When Azure SQL is slow or a connection stalls after acquisition (CFS-002), requests to the cohort, channel and policy endpoints have no repository-owned upper bound and hold connections from the 10-connection pool, and the configured retries on the eligibility path cannot all run within its deadline. The deadline and retry budget cannot be aligned with caller or gateway budgets without redeploying.
    required_behavior_step2: Every database operation path has a configurable overall deadline that includes acquisition, execution and retries; retry attempts and backoff are configurable and fit inside that deadline. No numeric values are prescribed here.
    validation_expectation_step2: Virtual-time tests (StepVerifier.withVirtualTime) show each endpoint path fails within its configured deadline when the repository publisher never completes, and that the retry schedule completes inside the deadline.
    evidence_boundary_step2: Repository code and configuration only. Driver-level options in the server-delivered db.url are an evidence gap (EG-001).
    evidence:
    - evidence_id: EV-F-004-01
      inventory_evidence_ref: EV-B-030
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
      symbol: timeout
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: cbc2bd2de9d62a96a74a084144fbc119f45bfbef64f06e696e2634ddcdd86586
      source_file_sha256: dfca0edbb49d7964cb2eff562f570a67d150631b8386e7c9159ffb8c66bf42f3
      original_line_range:
        start_line: 52
        end_line: 78
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "    public Mono<RefundQualificationResponse> getRefundQualification(RefundQualificationRequest request) {\r\n        if (request == null) {\r\n            log.warn(\"Validation failed: RefundQualificationRequest is null\");\r\n            return Mono.error(new IllegalArgumentException(\"RefundQualificationRequest cannot be null\"));\r\n        }\r\n        if (equalsIgnoreCase(request.getRefundCategory(), REFUND_CATEGORY) && CollectionUtils.isEmpty(request.getItems())) {\r\n            log.warn(\"Validation failed: Items empty for refund category\");\r\n            return Mono.error(new IllegalArgumentException(\"Invalid payload - items cannot be empty for refund category\"));\r\n        }\r\n        String orderId = request.getOrderId();\r\n        String refundId = request.getRefundId();\r\n        String refundOrigin = request.getRefundOrigin();\r\n        String customerUuid = request.getCustomeruuid();\r\n        log.info(FETCHING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin);\r\n\r\n        return Mono.zip(\r\n                        cohortService.getCustomerCohort(refundId, refundOrigin, customerUuid),\r\n                        channelConfigService.getChannelConfigurationByChannel(refundOrigin).collectList(),\r\n                        policyConfigService.getAllPolicy().collectList()\r\n                )\r\n                .map(tuple -> buildQualificationResponse(request, tuple))\r\n                .timeout(ofSeconds(TIMEOUT_SECONDS))\r\n                .onErrorResume(throwable -> {\r\n                    log.error(ERROR_PROCESSING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin, throwable);\r\n                    return handleError(refundId, refundOrigin, customerUuid, throwable);\r\n                });\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-004-02
      inventory_evidence_ref: EV-B-006
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java
      symbol: TIMEOUT_SECONDS
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 3b862f97d8aa4d6dff22e2c676f68ccb3c05607362e704ea68d65da1d8b91426
      source_file_sha256: 3d47f85f62645ed73b256ef4a7d5d8184460e472271587aff47b416b1e5a5056
      original_line_range:
        start_line: 3
        end_line: 6
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "public class QualificationConstants {\r\n    public static final int TIMEOUT_SECONDS = 5;\r\n    public static final int MAX_RETRY_ATTEMPTS = 3;\r\n    public static final int RETRY_BACKOFF_SECONDS = 2;"
      line_numbers_authoritative: false
    - evidence_id: EV-F-004-03
      inventory_evidence_ref: EV-B-025
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
      symbol: onErrorResume
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 9857c82c342cf5bb0d77734c8f91ffc4ba522de9a9639d12bc7f396a962cc9c8
      source_file_sha256: 2e92bf33e090efa90e731c1a92d77e61a8ddeba6be05932dd5f3fe59cdeb3d22
      original_line_range:
        start_line: 45
        end_line: 67
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    public Mono<CustomerCohortResponse> getCustomerCohort(String requestId, String source, String uuid) {\r\n        if (isBlank(requestId) || isBlank(source) || isBlank(uuid)) {\r\n            log.error(\"Cohort validation failed for \" + SUFFIX, requestId, uuid, source);\r\n            return Mono.error(new IllegalArgumentException(\"Invalid cohort request parameters\"));\r\n        }\r\n\r\n        log.info(FETCHING_COHORT_MSG, requestId, uuid, source);\r\n        Instant startTime = Instant.now();\r\n\r\n        return cohortRepository.findByCustomerUuid(uuid)\r\n                .map(entity -> toCohortResponse(requestId, entity))\r\n                .doOnNext(resp -> log.info(SUCCESS_COHORT_MSG, requestId, uuid, source))\r\n                .switchIfEmpty(Mono.fromCallable(() -> defaultCohortResponse(requestId, uuid, source))\r\n                        .doOnNext(resp -> log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source)))\r\n                .onErrorResume(throwable -> {\r\n                    log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());\r\n                    return Mono.just(defaultCohortResponse(requestId, uuid, source));\r\n                })\r\n                .doFinally(signalType -> {\r\n                    long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();\r\n                    log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);\r\n                });\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-004-04
      inventory_evidence_ref: EV-B-023
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      symbol: retryWhen
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 6f37ec18a6c3d0a6199356984f81856fbff707d77575725bdb4f958750d89308
      source_file_sha256: 2fb723521e90b442b58de266e7cdca7758775d96bea883d63d230b473ea30b92
      original_line_range:
        start_line: 30
        end_line: 47
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {\r\n        List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key: {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"channel-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (list != null && !list.isEmpty()) {\r\n                        channelConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-004-05
      inventory_evidence_ref: EV-B-004
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      symbol: ConnectionPoolConfiguration
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 38d51b1f2e3e0d9b0d6b391a3045b96abf56f88fae1b235f38ed4a4dcc42ef03
      source_file_sha256: 4f0a91b82fc47615af0a82002e2b69b3dfa655d90be14b3e87abff61574a94d6
      original_line_range:
        start_line: 50
        end_line: 81
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @Bean\r\n    public ConnectionFactory connectionFactory() {\r\n        ConnectionFactoryOptions options = ConnectionFactoryOptions.parse(dbProperties.getUrl())\r\n                .mutate()\r\n                .option(ConnectionFactoryOptions.USER, dbProperties.getUsername())\r\n                .option(ConnectionFactoryOptions.PASSWORD, dbProperties.getPassword())\r\n                .option(Option.valueOf(\"tcpKeepAlive\"), true)\r\n                .option(Option.valueOf(\"sendStringParametersAsUnicode\"), false)\r\n                .build();\r\n        ConnectionFactory connectionFactory = ConnectionFactories.get(options);\r\n\r\n        log.info(\r\n                \"poolInitialSize={}, poolMaxSize={}, maxIdleTime={}m, maxAcquireTime={}s, maxCreateConnectionTime={}s, maxLifeTime={}m, sendStringParametersAsUnicode=false\",\r\n                poolInitialSize,\r\n                poolMaxSize,\r\n                maxIdleTime,\r\n                maxAcquireTimeSeconds,\r\n                maxCreateConnectionTimeSeconds,\r\n                maxLifeTimeMinutes\r\n        );\r\n\r\n        ConnectionPoolConfiguration configuration = ConnectionPoolConfiguration.builder(connectionFactory)\r\n                .initialSize(poolInitialSize)\r\n                .maxSize(poolMaxSize)\r\n                .maxIdleTime(Duration.ofMinutes(maxIdleTime))\r\n                .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.\r\n                .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))\r\n                .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))\r\n                .acquireRetry(2)\r\n                .build();\r\n        return new ConnectionPool(configuration);\r\n    }"
      line_numbers_authoritative: false
  proposed_behavior: DatabaseResilienceProperties binds ocrr.database.eligibility-timeout, ocrr.database.operation-timeout, ocrr.database.retry.max-attempts and ocrr.database.retry.backoff. Unset values keep today's 5 s deadline, 3 retries from 2 s and no deadline elsewhere. The services use the configured retry, the eligibility path the configured deadline, and the three read endpoints plus both warm-ups apply the operation deadline when it is set. Startup fails when an explicitly configured deadline is not longer than the nominal retry backoff total.
  what_this_solves: Requests on every read endpoint can be bounded per environment, retries always fit inside the configured deadline, and the values can be aligned with caller and gateway budgets without a code release.
  operating_scenario_impact: 'Approved target: active-standby, single active region on Azure SQL through the failover-group listener. During database slowness or a failover in the active region, configured deadlines release requests and pool connections predictably instead of holding them for as long as the database stalls.'
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: azure-sql
    effective_scope: in_scope
    step2_scope_record: in_scope (Step 2 finding dependency_context)
    remediation_allowed: true
    source: Step 1 shared_service_scope_resolution preserved in the Step 2 review and the finding dependency_context
  related_step2_items:
  - EG-001
  - EG-009
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java
  - source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java
  - source/src/main/java/com/safeway/ocrr/controller/ChannelConfigController.java
  - source/src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java
  - source/src/main/java/com/safeway/ocrr/controller/PolicyConfigController.java
  - source/src/main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java
  - source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
  - source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
  - source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
  - source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  - source/src/main/resources/application.yml
  - source/src/test/java/com/safeway/ocrr/cache/CacheWarmUpDeadlineTest.java
  - source/src/test/java/com/safeway/ocrr/controller/CohortEndpointDeadlineTest.java
  - source/src/test/java/com/safeway/ocrr/controller/DatabaseOperationTimeoutTest.java
  - source/src/test/java/com/safeway/ocrr/properties/DatabaseResiliencePropertiesTest.java
  - source/src/test/java/com/safeway/ocrr/service/ConfigServicesRetrySettingsTest.java
  - source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java
  - source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
  new_files:
  - source/src/main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java
  - source/src/test/java/com/safeway/ocrr/cache/CacheWarmUpDeadlineTest.java
  - source/src/test/java/com/safeway/ocrr/controller/CohortEndpointDeadlineTest.java
  - source/src/test/java/com/safeway/ocrr/controller/DatabaseOperationTimeoutTest.java
  - source/src/test/java/com/safeway/ocrr/properties/DatabaseResiliencePropertiesTest.java
  - source/src/test/java/com/safeway/ocrr/service/ConfigServicesRetrySettingsTest.java
  configuration_changes:
  - TGT-004-11
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-004-01
  - TGT-004-02
  - TGT-004-03
  - TGT-004-04
  - TGT-004-05
  - TGT-004-06
  - TGT-004-07
  - TGT-004-08
  - TGT-004-09
  - TGT-004-10
  - TGT-004-11
  - TGT-004-12
  - TGT-004-13
  - TGT-004-14
  - TGT-004-15
  - TGT-004-16
  - TGT-004-17
  - TGT-004-18
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-004-01
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java
      symbol: DatabaseResilienceProperties
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java
      target_symbol: DatabaseResilienceProperties
      replaces_or_updates_evidence_ids:
      - EV-F-004-01
      - EV-F-004-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.properties;

        import com.safeway.ocrr.utils.QualificationUtils;
        import jakarta.validation.constraints.AssertTrue;
        import lombok.Data;
        import org.springframework.boot.context.properties.ConfigurationProperties;
        import org.springframework.context.annotation.Configuration;
        import org.springframework.validation.annotation.Validated;
        import reactor.core.publisher.Flux;
        import reactor.core.publisher.Mono;
        import reactor.util.retry.Retry;

        import java.time.Duration;

        import static com.safeway.ocrr.constants.QualificationConstants.MAX_RETRY_ATTEMPTS;
        import static com.safeway.ocrr.constants.QualificationConstants.RETRY_BACKOFF_SECONDS;
        import static com.safeway.ocrr.constants.QualificationConstants.TIMEOUT_SECONDS;

        /**
         * Deadlines and retry schedule of the Azure SQL reads. Every value is optional; an unset value keeps the
         * behavior the service had before these settings existed (5 s eligibility deadline, 3 retries starting at 2 s,
         * no deadline on the other read paths). Values that are set must leave room for the whole retry schedule.
         */
        @Configuration
        @ConfigurationProperties(prefix = "ocrr.database")
        @Validated
        @Data
        public class DatabaseResilienceProperties {

            /** Overall deadline of the eligibility decision (cohort, channel and policy reads together, retries included). */
            private Duration eligibilityTimeout;

            /** Deadline of the single-read endpoints and the startup cache warm-ups; unset means no deadline. */
            private Duration operationTimeout;

            private RetrySettings retry = new RetrySettings();

            @Data
            public static class RetrySettings {

                /** Retries after the first attempt for transient failures. */
                private Integer maxAttempts;

                /** First backoff; every later retry doubles it (before jitter). */
                private Duration backoff;
            }

            public Duration effectiveEligibilityTimeout() {
                return eligibilityTimeout != null ? eligibilityTimeout : Duration.ofSeconds(TIMEOUT_SECONDS);
            }

            public int effectiveRetryMaxAttempts() {
                return retry.getMaxAttempts() != null ? retry.getMaxAttempts() : MAX_RETRY_ATTEMPTS;
            }

            public Duration effectiveRetryBackoff() {
                return retry.getBackoff() != null ? retry.getBackoff() : Duration.ofSeconds(RETRY_BACKOFF_SECONDS);
            }

            public Retry retry() {
                return QualificationUtils.getRetry(effectiveRetryMaxAttempts(), effectiveRetryBackoff());
            }

            public <T> Mono<T> withOperationTimeout(Mono<T> operation) {
                return operationTimeout == null ? operation : operation.timeout(operationTimeout);
            }

            /** The deadline covers the whole read, not the gap between rows; configuration lists are small, so the read is buffered. */
            public <T> Flux<T> withOperationTimeout(Flux<T> operation) {
                return operationTimeout == null ? operation : operation.collectList().timeout(operationTimeout).flatMapMany(Flux::fromIterable);
            }

            /** Sum of the nominal backoff delays (before jitter) of the effective retry schedule. */
            public Duration nominalRetryBackoffTotal() {
                Duration total = Duration.ZERO;
                Duration next = effectiveRetryBackoff();
                for (int attempt = 0; attempt < effectiveRetryMaxAttempts(); attempt++) {
                    total = total.plus(next);
                    next = next.multipliedBy(2);
                }
                return total;
            }

            @AssertTrue(message = "ocrr.database.* values must be positive; a configured eligibility-timeout or operation-timeout, and the eligibility deadline whenever the retry schedule is configured, must be longer than the nominal backoff total of the retry schedule")
            public boolean isScheduleConsistent() {
                if (isNotPositive(eligibilityTimeout) || isNotPositive(operationTimeout) || isNotPositive(retry.getBackoff())
                        || (retry.getMaxAttempts() != null && retry.getMaxAttempts() < 0)) {
                    return false;
                }
                Duration backoffTotal = nominalRetryBackoffTotal();
                boolean retryConfigured = retry.getMaxAttempts() != null || retry.getBackoff() != null;
                // Only deadlines a deployment set (or the eligibility deadline a configured schedule must fit into) are checked,
                // so the built-in 5 s deadline and 14 s schedule of earlier releases still start as before.
                boolean eligibilityFits = (eligibilityTimeout == null && !retryConfigured) || effectiveEligibilityTimeout().compareTo(backoffTotal) > 0;
                boolean operationFits = operationTimeout == null || operationTimeout.compareTo(backoffTotal) > 0;
                return eligibilityFits && operationFits;
            }

            private static boolean isNotPositive(Duration value) {
                return value != null && (value.isZero() || value.isNegative());
            }
        }
      narrative_explanation: 'Today''s constants stay the defaults, so nothing changes until a deployment sets a value. Configured values are validated at startup: a configured deadline (and the eligibility deadline whenever the retry schedule is configured) must be longer than the nominal backoff total (backoff x (2^attempts - 1)), so today''s inconsistency (14 s of backoff inside a 5 s deadline) is rejected as soon as someone configures either side. The operation deadline buffers the read and bounds the whole read, not the gap between rows. No numeric value is introduced.'
      discovery_required_reason: null
      unresolved_inputs:
      - Per-environment values of OCRR_DATABASE_ELIGIBILITY_TIMEOUT, OCRR_DATABASE_OPERATION_TIMEOUT, OCRR_DATABASE_RETRY_MAX_ATTEMPTS and OCRR_DATABASE_RETRY_BACKOFF (EG-009)
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Per-environment values of OCRR_DATABASE_ELIGIBILITY_TIMEOUT, OCRR_DATABASE_OPERATION_TIMEOUT, OCRR_DATABASE_RETRY_MAX_ATTEMPTS and OCRR_DATABASE_RETRY_BACKOFF (EG-009)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-02
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-12
    - TGT-004-15
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-02
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
      symbol: QualificationUtils.getDefaultRetry / getRetry
      target_state: existing_file
      anchor_evidence_id: EV-F-005-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-038
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: bef1193d08d4a79ed1c85a8cc34070f41491080c3b2a10c32ef652de0447332b
      original_line_range:
        start_line: 42
        end_line: 74
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-005-01
      original_source_excerpt: "    /**\r\n     * Determines if an error is transient and worth retrying.\r\n     * Returns false for SQL grammar errors and authentication failures.\r\n     * Returns true for network-related errors.\r\n     */\r\n    public static boolean isTransientError(Throwable throwable) {\r\n        // Do not retry for bad SQL grammar\r\n        if (throwable instanceof BadSqlGrammarException) {\r\n            return false;\r\n        }\r\n        String message = Optional.ofNullable(throwable.getMessage()).orElse(EMPTY).toLowerCase();\r\n        // Do not retry for authentication failures\r\n        if (message.contains(\"login failed\") ||\r\n                message.contains(\"authentication failed\") ||\r\n                message.contains(\"password\") ||\r\n                message.contains(\"invalid credentials\")) {\r\n            return false;\r\n        }\r\n        // Retry for network-related errors\r\n        return throwable instanceof java.net.SocketException\r\n                || message.contains(\"connection reset\")\r\n                || message.contains(\"connection unexpectedly closed\")\r\n                || message.contains(\"connection has been closed by peer\")\r\n                || message.contains(\"connection closed\");\r\n    }\r\n\r\n    public static Retry getDefaultRetry() {\r\n        return Retry.backoff(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS))\r\n                .doBeforeRetry(retrySignal ->\r\n                        log.warn(\"Retrying DB operation, attempt {} due to error: {}\", retrySignal.totalRetries() + 1, retrySignal.failure().toString())\r\n                )\r\n                .filter(QualificationUtils::isTransientError);\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
      target_symbol: QualificationUtils.getDefaultRetry / getRetry
      replaces_or_updates_evidence_ids:
      - EV-F-005-01
      - EV-F-004-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
            public static Retry getDefaultRetry() {
                return getRetry(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS));
            }

            public static Retry getRetry(int maxAttempts, Duration backoff) {
                return Retry.backoff(maxAttempts, backoff)
                        .doBeforeRetry(retrySignal ->
                                log.warn("Retrying DB operation, attempt {} due to error: {}", retrySignal.totalRetries() + 1, retrySignal.failure().toString())
                        )
                        .filter(QualificationUtils::isTransientError);
            }
      narrative_explanation: Extracts the existing retry specification into getRetry(attempts, backoff); getDefaultRetry() returns exactly the same specification as before.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-14
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-03
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      symbol: ChannelConfigService.getChannelConfig (retry)
      target_state: existing_file
      anchor_evidence_id: EV-F-004-04
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-023
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 6f37ec18a6c3d0a6199356984f81856fbff707d77575725bdb4f958750d89308
      original_line_range:
        start_line: 30
        end_line: 47
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-004-04
      original_source_excerpt: "    private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {\r\n        List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key: {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"channel-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (list != null && !list.isEmpty()) {\r\n                        channelConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      target_symbol: ChannelConfigService.getChannelConfig (retry)
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;

            // Spring injects the bound settings; the default instance keeps today's values where the class is built without Spring.
            @Autowired(required = false)
            private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {
                List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);
                if (cached != null && !cached.isEmpty()) {
                    log.info("Cache hit for the key: {}", cacheKey);
                    return Flux.fromIterable(cached);
                }
                log.warn("channel-config: fetching from db for the key: {}", cacheKey);
                return dbSupplier.get()
                        .collectList()
                        .doOnNext(list -> {
                            if (list != null && !list.isEmpty()) {
                                channelConfigCache.put(cacheKey, list);
                            }
                        })
                        .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))
                        .retryWhen(databaseResilience.retry())
                        .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
            }
      narrative_explanation: Only the field and the retryWhen argument are new; with no configuration the retry is the same 3 x 2 s schedule as getDefaultRetry().
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-16
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-04
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      symbol: PolicyConfigService.getPoliciesWithCache (retry)
      target_state: existing_file
      anchor_evidence_id: EV-F-003-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-028
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 36953904dc9d8790f8a0a3ab71f0f22627b50d0f4ba4ecdcb3f7080ddd47f1de
      original_line_range:
        start_line: 32
        end_line: 49
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-003-01
      original_source_excerpt: "    private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {\r\n        List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"policy-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (!CollectionUtils.isEmpty(list)) {\r\n                        policyConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      target_symbol: PolicyConfigService.getPoliciesWithCache (retry)
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      - EV-F-005-03
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;

            // Spring injects the bound settings; the default instance keeps today's values where the class is built without Spring.
            @Autowired(required = false)
            private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {
                List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);
                if (cached != null && !cached.isEmpty()) {
                    log.info("Cache hit for the key {}", cacheKey);
                    return Flux.fromIterable(cached);
                }
                log.warn("policy-config: fetching from db for the key: {}", cacheKey);
                return dbSupplier.get()
                        .collectList()
                        .doOnNext(list -> {
                            if (!CollectionUtils.isEmpty(list)) {
                                policyConfigCache.put(cacheKey, list);
                            }
                        })
                        .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))
                        .retryWhen(databaseResilience.retry())
                        .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));
            }
      narrative_explanation: Only the field and the retryWhen argument are new; the error mapping is unchanged here.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-16
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-05
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
      symbol: RefundQualificationService.getRefundQualification (timeout)
      target_state: existing_file
      anchor_evidence_id: EV-F-004-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-030
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: cbc2bd2de9d62a96a74a084144fbc119f45bfbef64f06e696e2634ddcdd86586
      original_line_range:
        start_line: 52
        end_line: 78
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-004-01
      original_source_excerpt: "    public Mono<RefundQualificationResponse> getRefundQualification(RefundQualificationRequest request) {\r\n        if (request == null) {\r\n            log.warn(\"Validation failed: RefundQualificationRequest is null\");\r\n            return Mono.error(new IllegalArgumentException(\"RefundQualificationRequest cannot be null\"));\r\n        }\r\n        if (equalsIgnoreCase(request.getRefundCategory(), REFUND_CATEGORY) && CollectionUtils.isEmpty(request.getItems())) {\r\n            log.warn(\"Validation failed: Items empty for refund category\");\r\n            return Mono.error(new IllegalArgumentException(\"Invalid payload - items cannot be empty for refund category\"));\r\n        }\r\n        String orderId = request.getOrderId();\r\n        String refundId = request.getRefundId();\r\n        String refundOrigin = request.getRefundOrigin();\r\n        String customerUuid = request.getCustomeruuid();\r\n        log.info(FETCHING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin);\r\n\r\n        return Mono.zip(\r\n                        cohortService.getCustomerCohort(refundId, refundOrigin, customerUuid),\r\n                        channelConfigService.getChannelConfigurationByChannel(refundOrigin).collectList(),\r\n                        policyConfigService.getAllPolicy().collectList()\r\n                )\r\n                .map(tuple -> buildQualificationResponse(request, tuple))\r\n                .timeout(ofSeconds(TIMEOUT_SECONDS))\r\n                .onErrorResume(throwable -> {\r\n                    log.error(ERROR_PROCESSING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin, throwable);\r\n                    return handleError(refundId, refundOrigin, customerUuid, throwable);\r\n                });\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
      target_symbol: RefundQualificationService.getRefundQualification (timeout)
      replaces_or_updates_evidence_ids:
      - EV-F-004-01
      - EV-F-004-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;

            // Spring injects the bound settings; the default instance keeps the 5 s deadline where the class is built without Spring.
            @Autowired(required = false)
            private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            public Mono<RefundQualificationResponse> getRefundQualification(RefundQualificationRequest request) {
                if (request == null) {
                    log.warn("Validation failed: RefundQualificationRequest is null");
                    return Mono.error(new IllegalArgumentException("RefundQualificationRequest cannot be null"));
                }
                if (equalsIgnoreCase(request.getRefundCategory(), REFUND_CATEGORY) && CollectionUtils.isEmpty(request.getItems())) {
                    log.warn("Validation failed: Items empty for refund category");
                    return Mono.error(new IllegalArgumentException("Invalid payload - items cannot be empty for refund category"));
                }
                String orderId = request.getOrderId();
                String refundId = request.getRefundId();
                String refundOrigin = request.getRefundOrigin();
                String customerUuid = request.getCustomeruuid();
                log.info(FETCHING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin);

                return Mono.zip(
                                cohortService.getCustomerCohort(refundId, refundOrigin, customerUuid),
                                channelConfigService.getChannelConfigurationByChannel(refundOrigin).collectList(),
                                policyConfigService.getAllPolicy().collectList()
                        )
                        .map(tuple -> buildQualificationResponse(request, tuple))
                        .timeout(databaseResilience.effectiveEligibilityTimeout())
                        .onErrorResume(throwable -> {
                            log.error(ERROR_PROCESSING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin, throwable);
                            return handleError(refundId, refundOrigin, customerUuid, throwable);
                        });
            }
      narrative_explanation: Only the field and the timeout argument are new; the static import of Duration.ofSeconds is no longer needed. The deadline still wraps the three reads including their retries, and handleError still re-emits the TimeoutException.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-13
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-06
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised_gate_unchanged, implementation_allowed_after_amendment: false, approval_required: APR-3A-004, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java
      symbol: CustomerCohortController.getCustomerCohort
      target_state: existing_file
      anchor_evidence_id: EV-B-016
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-B-016
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 12
        end_line: 23
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-B-016 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java
      target_symbol: CustomerCohortController.getCustomerCohort
      replaces_or_updates_evidence_ids:
      - EV-F-004-03
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;

            @Autowired(required = false)
            DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            @GetMapping("/cohort/{uuid}")
            public Mono<CustomerCohortResponse> getCustomerCohort(@RequestHeader String requestId,
                                                                  @RequestHeader String source,
                                                                  @PathVariable("uuid") String uuid) {
                return databaseResilience.withOperationTimeout(customerCohortService.getCustomerCohort(requestId, source, uuid));
            }
      narrative_explanation: The deadline wraps the whole cohort lookup at the endpoint, outside the service's fallback, so a configured deadline ends a stalled lookup with an error instead of waiting; the eligibility path is not affected because it calls the service directly under its own deadline. Unset keeps today's behavior. Whether a stalled cohort lookup may end in an error, or should return the counted default cohort instead, is the application owner's call, so this target waits for that decision.
      discovery_required_reason: null
      unresolved_inputs:
      - 'Application-owner decision: on a cohort-endpoint deadline, answer with an error (shown) or with the counted default cohort'
    change_boundary:
      classification: business_logic_change
      existing_business_behavior_preserved: false
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-004
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - application_owner
        approval_reason: Decision UD-3A-001 keeps today's cohort behavior for database failures; a deadline on the cohort endpoint would end a stalled lookup with an error (or, alternatively, with the default cohort), which changes what that caller receives during a database stall. The application owner must confirm which outcome applies before the endpoint gets a deadline.
      implementation_allowed: false
      unresolved_inputs:
      - 'Application-owner decision: on a cohort-endpoint deadline, answer with an error (shown) or with the counted default cohort'
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-18
    blocked_by:
    - APR-3A-004
    release_gate: null
  - target_id: TGT-004-07
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: withdrawn, implementation_allowed_after_amendment: false}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/controller/ChannelConfigController.java
      symbol: ChannelConfigController.getChannelConfig
      target_state: existing_file
      anchor_evidence_id: EV-B-015
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-B-015
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 11
        end_line: 20
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-B-015 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/controller/ChannelConfigController.java
      target_symbol: ChannelConfigController.getChannelConfig
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;

            @Autowired(required = false)
            DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            @GetMapping("/channel-config/{channel}")
            public Flux<ChannelConfig> getChannelConfig(@PathVariable("channel") String channel) {
                return databaseResilience.withOperationTimeout(service.getChannelConfigurationByChannel(channel));
            }
      narrative_explanation: Applies the optional operation deadline to GET /channel-config/{channel}, retries included. Unset keeps today's behavior.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-15
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-08
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: withdrawn, implementation_allowed_after_amendment: false}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/controller/PolicyConfigController.java
      symbol: PolicyConfigController.getPolicyGroupt
      target_state: existing_file
      anchor_evidence_id: EV-B-017
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-B-017
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 10
        end_line: 19
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-B-017 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/controller/PolicyConfigController.java
      target_symbol: PolicyConfigController.getPolicyGroupt
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;

            @Autowired(required = false)
            DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            @GetMapping("/policy-config/all")
            public Flux<PolicyConfig> getPolicyGroupt() {
                return databaseResilience.withOperationTimeout(service.getAllPolicy());
            }
      narrative_explanation: Applies the optional operation deadline to GET /policy-config/all, retries included. Unset keeps today's behavior.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-15
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-09
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: withdrawn, implementation_allowed_after_amendment: false}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java
      symbol: ChannelCache.loadChannelConfigs
      target_state: existing_file
      anchor_evidence_id: EV-H-018
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-H-018
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 24
        end_line: 39
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-H-018 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java
      target_symbol: ChannelCache.loadChannelConfigs
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;

            @Autowired(required = false)
            private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            @PostConstruct
            public void loadChannelConfigs() {
                databaseResilience.withOperationTimeout(channelConfigService.getAllActiveChannelConfiguration())
                        .collectList()
                        .doOnNext(channelConfigs -> {
                            if (channelConfigs != null) {
                                channelConfigs.stream()
                                        .filter(config -> config.getChannel() != null)
                                        .collect(groupingBy(ChannelConfig::getChannel))
                                        .forEach((channel, configs) -> channelConfigCache.put(channel, configs));
                            }
                        })
                        .doOnError(e -> log.error("Error loading channel configs from DB: {}", e.getMessage(), e))
                        .doFinally(signalType -> log.info("Channel cache loading finished with signal: {}", signalType))
                        .subscribe();
            }
      narrative_explanation: The warm-up still runs fire-and-forget and does not gate startup or readiness; with the operation deadline set, a stalled warm-up query ends with the existing error log and the cache-aside path loads the entries on demand.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-17
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-10
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: withdrawn, implementation_allowed_after_amendment: false}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java
      symbol: PolicyCache.loadAllPolicies
      target_state: existing_file
      anchor_evidence_id: EV-H-019
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-H-019
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 24
        end_line: 36
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-H-019 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java
      target_symbol: PolicyCache.loadAllPolicies
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;

            @Autowired(required = false)
            private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            @PostConstruct
            public void loadAllPolicies() {
                databaseResilience.withOperationTimeout(policyConfigService.getAllPolicy())
                        .collectList()
                        .doOnNext(allPolicies -> {
                            if (allPolicies != null) {
                                policyConfigCache.put(ALL_POLICY, allPolicies);
                            }
                        })
                        .doOnError(e -> log.error("Error loading policy configs from DB: {}", e.getMessage(), e))
                        .doFinally(signalType -> log.info("Policy cache loading finished with signal: {}", signalType))
                        .subscribe();
            }
      narrative_explanation: 'Same as the channel warm-up: still fire-and-forget, bounded only when the operation deadline is set.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-17
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-11
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/application.yml
      symbol: ocrr.database.eligibility-timeout / operation-timeout / retry.*
      target_state: existing_file
      anchor_evidence_id: EV-H-010
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-H-010
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 1
        end_line: 27
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-H-010 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/main/resources/application.yml
      target_symbol: ocrr.database.eligibility-timeout / operation-timeout / retry.*
      replaces_or_updates_evidence_ids:
      - EV-F-004-02
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        # Added at the root of application.yml; a blank value keeps today's behavior for that setting.
        ocrr:
          database:
            eligibility-timeout: ${OCRR_DATABASE_ELIGIBILITY_TIMEOUT:}
            operation-timeout: ${OCRR_DATABASE_OPERATION_TIMEOUT:}
            retry:
              max-attempts: ${OCRR_DATABASE_RETRY_MAX_ATTEMPTS:}
              backoff: ${OCRR_DATABASE_RETRY_BACKOFF:}
      narrative_explanation: Exposes the four settings as deployment values. Spring Boot binds a blank value as unset, so the code defaults (today's constants) apply until a deployment provides a value.
      discovery_required_reason: null
      unresolved_inputs:
      - Per-environment values of the four OCRR_DATABASE_* settings (EG-009)
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Per-environment values of the four OCRR_DATABASE_* settings (EG-009)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-004-12
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-12
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/properties/DatabaseResiliencePropertiesTest.java
      symbol: DatabaseResiliencePropertiesTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/properties/DatabaseResiliencePropertiesTest.java
      target_symbol: DatabaseResiliencePropertiesTest
      replaces_or_updates_evidence_ids:
      - EV-F-004-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.properties;

        import org.junit.jupiter.api.Test;
        import org.springframework.boot.autoconfigure.AutoConfigurations;
        import org.springframework.boot.autoconfigure.context.ConfigurationPropertiesAutoConfiguration;
        import org.springframework.boot.autoconfigure.validation.ValidationAutoConfiguration;
        import org.springframework.boot.context.properties.bind.Binder;
        import org.springframework.boot.env.YamlPropertySourceLoader;
        import org.springframework.boot.test.context.runner.ApplicationContextRunner;
        import org.springframework.core.env.StandardEnvironment;
        import org.springframework.core.io.ClassPathResource;

        import java.io.IOException;
        import java.time.Duration;

        import static org.assertj.core.api.Assertions.assertThat;

        class DatabaseResiliencePropertiesTest {

            private final ApplicationContextRunner runner = new ApplicationContextRunner()
                    .withConfiguration(AutoConfigurations.of(ConfigurationPropertiesAutoConfiguration.class, ValidationAutoConfiguration.class))
                    .withUserConfiguration(DatabaseResilienceProperties.class);

            @Test
            void blankValuesKeepTodaysDeadlineAndRetrySchedule() {
                runner.withPropertyValues("ocrr.database.eligibility-timeout=", "ocrr.database.operation-timeout=",
                                "ocrr.database.retry.max-attempts=", "ocrr.database.retry.backoff=")
                        .run(context -> {
                            DatabaseResilienceProperties properties = context.getBean(DatabaseResilienceProperties.class);
                            assertThat(properties.effectiveEligibilityTimeout()).isEqualTo(Duration.ofSeconds(5));
                            assertThat(properties.effectiveRetryMaxAttempts()).isEqualTo(3);
                            assertThat(properties.effectiveRetryBackoff()).isEqualTo(Duration.ofSeconds(2));
                            assertThat(properties.getOperationTimeout()).isNull();
                        });
            }

            @Test
            void applicationYamlKeepsTodaysValuesUntilTheDeploymentSetsThem() throws IOException {
                StandardEnvironment environment = new StandardEnvironment();
                environment.getPropertySources().remove(StandardEnvironment.SYSTEM_ENVIRONMENT_PROPERTY_SOURCE_NAME);
                new YamlPropertySourceLoader().load("application.yml", new ClassPathResource("application.yml"))
                        .forEach(environment.getPropertySources()::addLast);

                DatabaseResilienceProperties bound = Binder.get(environment).bindOrCreate("ocrr.database", DatabaseResilienceProperties.class);

                assertThat(bound.isScheduleConsistent()).isTrue();
                assertThat(bound.effectiveEligibilityTimeout()).isEqualTo(Duration.ofSeconds(5));
                assertThat(bound.getOperationTimeout()).isNull();
            }

            @Test
            void consistentScheduleIsAccepted() {
                runner.withPropertyValues("ocrr.database.eligibility-timeout=4s", "ocrr.database.operation-timeout=4s",
                                "ocrr.database.retry.max-attempts=2", "ocrr.database.retry.backoff=500ms")
                        .run(context -> {
                            assertThat(context).hasNotFailed();
                            assertThat(context.getBean(DatabaseResilienceProperties.class).nominalRetryBackoffTotal())
                                    .isEqualTo(Duration.ofMillis(1500));
                        });
            }

            @Test
            void operationDeadlineAloneIsCheckedAgainstTheScheduleNotTheBuiltInEligibilityDeadline() {
                runner.withPropertyValues("ocrr.database.operation-timeout=20s").run(context -> assertThat(context).hasNotFailed());
                runner.withPropertyValues("ocrr.database.operation-timeout=10s").run(context -> assertThat(context).hasFailed());
            }

            @Test
            void deadlineShorterThanTheRetryScheduleFailsStartup() {
                runner.withPropertyValues("ocrr.database.eligibility-timeout=3s")
                        .run(context -> assertThat(context).hasFailed());
            }

            @Test
            void nonPositiveDeadlineFailsStartup() {
                runner.withPropertyValues("ocrr.database.operation-timeout=0s")
                        .run(context -> assertThat(context).hasFailed());
            }
        }
      narrative_explanation: Shows that blank deployment values (also through the repository application.yml) bind as unset and keep today's values, that a consistent schedule is accepted, and that a deadline shorter than the retry schedule (or not positive) stops startup.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    - TGT-004-11
    validates_target_ids:
    - TGT-004-01
    - TGT-004-11
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-13
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java
      symbol: RefundQualificationServiceTest (deadline tests)
      target_state: existing_file
      anchor_evidence_id: EV-F-008-02
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-065
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 7872d41f10b3a1a3fd8809ed3e53170de8c58942524497e0d2e3bd9df9905585
      original_line_range:
        start_line: 80
        end_line: 89
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-008-02
      original_source_excerpt: "    @Test\r\n    void testMonoZipError() {\r\n        when(cohortService.getCustomerCohort(anyString(), anyString(), anyString())).thenReturn(Mono.error(new RuntimeException(\"fail\")));\r\n        when(channelConfigService.getChannelConfigurationByChannel(anyString())).thenReturn(reactor.core.publisher.Flux.fromIterable(channels));\r\n        when(policyConfigService.getAllPolicy()).thenReturn(reactor.core.publisher.Flux.fromIterable(policies));\r\n\r\n        StepVerifier.create(service.getRefundQualification(request))\r\n                .expectErrorMatches(e -> e instanceof RuntimeException && e.getMessage().contains(\"fail\"))\r\n                .verify();\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java
      target_symbol: RefundQualificationServiceTest (deadline tests)
      replaces_or_updates_evidence_ids:
      - EV-F-008-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;
        import org.mockito.Spy;
        import reactor.core.publisher.Flux;

        import java.time.Duration;
        import java.util.concurrent.TimeoutException;

            @Spy
            DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

            @Test
            void eligibilityFailsAtTheConfiguredDeadline() {
                databaseResilience.setEligibilityTimeout(Duration.ofSeconds(2));
                when(cohortService.getCustomerCohort(anyString(), anyString(), anyString())).thenReturn(Mono.never());
                when(channelConfigService.getChannelConfigurationByChannel(anyString())).thenReturn(Flux.fromIterable(channels));
                when(policyConfigService.getAllPolicy()).thenReturn(Flux.fromIterable(policies));

                StepVerifier.withVirtualTime(() -> service.getRefundQualification(request))
                        .expectSubscription()
                        .expectNoEvent(Duration.ofMillis(1999))
                        .thenAwait(Duration.ofMillis(1))
                        .expectError(TimeoutException.class)
                        .verify();
            }

            @Test
            void eligibilityKeepsTheFiveSecondDeadlineWhenNothingIsConfigured() {
                when(cohortService.getCustomerCohort(anyString(), anyString(), anyString())).thenReturn(Mono.never());
                when(channelConfigService.getChannelConfigurationByChannel(anyString())).thenReturn(Flux.fromIterable(channels));
                when(policyConfigService.getAllPolicy()).thenReturn(Flux.fromIterable(policies));

                StepVerifier.withVirtualTime(() -> service.getRefundQualification(request))
                        .expectSubscription()
                        .expectNoEvent(Duration.ofMillis(4999))
                        .thenAwait(Duration.ofMillis(1))
                        .expectError(TimeoutException.class)
                        .verify();
            }
      narrative_explanation: 'Adds a spied settings object (Mockito injects it into the service) and two virtual-time tests: the configured deadline is honored, and the unconfigured deadline is still 5 s. Existing tests are unchanged.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-05
    validates_target_ids:
    - TGT-004-05
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-14
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
      symbol: QualificationUtilsTest (configured retry schedule)
      target_state: existing_file
      anchor_evidence_id: EV-F-008-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-068
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 691340a814387bd6b24bd4edfc9c23a0f043d0d563f1caa6e5997010e4666adc
      original_line_range:
        start_line: 13
        end_line: 37
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-008-01
      original_source_excerpt: "class QualificationUtilsTest {\r\n\r\n    @Test\r\n    void testIsTransientError_socketException() {\r\n        Throwable t = new java.net.SocketException(\"Connection reset\");\r\n        assertTrue(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testIsTransientError_authenticationFailure() {\r\n        Throwable t = new RuntimeException(\"login failed\");\r\n        assertFalse(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testIsTransientError_otherError() {\r\n        Throwable t = new RuntimeException(\"some other error\");\r\n        assertFalse(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testGetDefaultRetry() {\r\n        Retry retry = QualificationUtils.getDefaultRetry();\r\n        assertNotNull(retry);\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
      target_symbol: QualificationUtilsTest (configured retry schedule)
      replaces_or_updates_evidence_ids:
      - EV-F-008-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import reactor.core.publisher.Flux;
        import reactor.test.StepVerifier;

        import java.time.Duration;
        import java.util.concurrent.atomic.AtomicInteger;

            @Test
            void configuredRetryScheduleCompletesWithinItsBackoffBudget() {
                AtomicInteger attempts = new AtomicInteger();
                Flux<String> read = Flux.defer(() -> attempts.incrementAndGet() <= 2
                        ? Flux.error(new java.net.SocketException("Connection reset"))
                        : Flux.just("ok"));

                // Two retries from 100 ms: nominal 100 + 200 ms, at most 450 ms with the default jitter of 50 percent.
                StepVerifier.withVirtualTime(() -> read.retryWhen(QualificationUtils.getRetry(2, Duration.ofMillis(100))))
                        .expectSubscription()
                        .thenAwait(Duration.ofMillis(450))
                        .expectNext("ok")
                        .verifyComplete();
                assertEquals(3, attempts.get());
            }

            @Test
            void defaultRetryStillGivesUpAfterThreeRetries() {
                AtomicInteger attempts = new AtomicInteger();
                Flux<String> read = Flux.defer(() -> {
                    attempts.incrementAndGet();
                    return Flux.error(new java.net.SocketException("Connection reset"));
                });

                StepVerifier.withVirtualTime(() -> read.retryWhen(QualificationUtils.getDefaultRetry()))
                        .expectSubscription()
                        .thenAwait(Duration.ofSeconds(30))
                        .expectError()
                        .verify();
                assertEquals(4, attempts.get());
            }
      narrative_explanation: Uses a network failure that both the current and the type-based classification treat as transient, so the schedule test is independent of the classification change.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-02
    validates_target_ids:
    - TGT-004-02
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-15
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, revised_repository_path: source/src/test/java/com/safeway/ocrr/service/DatabaseOperationTimeoutTest.java, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/controller/DatabaseOperationTimeoutTest.java
      symbol: DatabaseOperationTimeoutTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/controller/DatabaseOperationTimeoutTest.java
      target_symbol: DatabaseOperationTimeoutTest
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.controller;

        import com.safeway.ocrr.properties.DatabaseResilienceProperties;
        import com.safeway.ocrr.service.ChannelConfigService;
        import com.safeway.ocrr.service.PolicyConfigService;
        import org.junit.jupiter.api.Test;
        import org.springframework.test.util.ReflectionTestUtils;
        import reactor.core.publisher.Flux;
        import reactor.core.publisher.Mono;
        import reactor.test.StepVerifier;

        import java.time.Duration;
        import java.util.concurrent.TimeoutException;

        import static org.mockito.Mockito.mock;
        import static org.mockito.Mockito.when;

        class DatabaseOperationTimeoutTest {

            private static DatabaseResilienceProperties withOperationTimeout(Duration timeout) {
                DatabaseResilienceProperties properties = new DatabaseResilienceProperties();
                properties.setOperationTimeout(timeout);
                return properties;
            }

            @Test
            void channelEndpointEndsAStalledReadAtTheConfiguredDeadline() {
                ChannelConfigService service = mock(ChannelConfigService.class);
                when(service.getChannelConfigurationByChannel("WEB")).thenReturn(Flux.never());
                ChannelConfigController controller = new ChannelConfigController();
                ReflectionTestUtils.setField(controller, "service", service);
                ReflectionTestUtils.setField(controller, "databaseResilience", withOperationTimeout(Duration.ofSeconds(1)));

                StepVerifier.withVirtualTime(() -> controller.getChannelConfig("WEB"))
                        .expectSubscription()
                        .thenAwait(Duration.ofSeconds(1))
                        .expectError(TimeoutException.class)
                        .verify();
            }

            @Test
            void slowlyStreamingReadStillEndsAtTheDeadline() {
                PolicyConfigService service = mock(PolicyConfigService.class);
                // Built on call, so the delays run on the virtual clock of StepVerifier.withVirtualTime.
                when(service.getAllPolicy()).thenAnswer(invocation -> Flux.just(
                        com.safeway.ocrr.domain.PolicyConfig.builder().policyGroup("Standard").build(),
                        com.safeway.ocrr.domain.PolicyConfig.builder().policyGroup("Standard").build(),
                        com.safeway.ocrr.domain.PolicyConfig.builder().policyGroup("Standard").build()).delayElements(Duration.ofMillis(600)));
                PolicyConfigController controller = new PolicyConfigController();
                ReflectionTestUtils.setField(controller, "service", service);
                ReflectionTestUtils.setField(controller, "databaseResilience", withOperationTimeout(Duration.ofSeconds(1)));

                // Each row arrives within the deadline, but the whole read does not.
                StepVerifier.withVirtualTime(controller::getPolicyGroupt)
                        .expectSubscription()
                        .thenAwait(Duration.ofSeconds(1))
                        .expectError(TimeoutException.class)
                        .verify();
            }

            @Test
            void policyEndpointWaitsAsBeforeWhenNoDeadlineIsConfigured() {
                PolicyConfigService service = mock(PolicyConfigService.class);
                when(service.getAllPolicy()).thenReturn(Flux.never());
                PolicyConfigController controller = new PolicyConfigController();
                ReflectionTestUtils.setField(controller, "service", service);

                StepVerifier.withVirtualTime(controller::getPolicyGroupt)
                        .expectSubscription()
                        .expectNoEvent(Duration.ofHours(1))
                        .thenCancel()
                        .verify();
            }
        }
      narrative_explanation: 'Proves the optional endpoint deadline on the configuration endpoints: a stalled read and a read whose rows arrive slowly both end at the configured deadline, and an endpoint without configuration still waits as today.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-01
    - TGT-004-07
    - TGT-004-08
    validates_target_ids:
    - TGT-004-01
    - TGT-004-07
    - TGT-004-08
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-16
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/service/ConfigServicesRetrySettingsTest.java
      symbol: ConfigServicesRetrySettingsTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/service/ConfigServicesRetrySettingsTest.java
      target_symbol: ConfigServicesRetrySettingsTest
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.service;

        import com.github.benmanes.caffeine.cache.Caffeine;
        import com.safeway.ocrr.exception.NoChannelConfigException;
        import com.safeway.ocrr.exception.NoPolicyConfigException;
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;
        import com.safeway.ocrr.repository.ChannelConfigRepository;
        import com.safeway.ocrr.repository.PolicyConfigRepository;
        import org.junit.jupiter.api.Test;
        import org.springframework.test.util.ReflectionTestUtils;
        import reactor.core.publisher.Flux;
        import reactor.test.StepVerifier;

        import java.time.Duration;
        import java.util.concurrent.atomic.AtomicInteger;

        import static org.assertj.core.api.Assertions.assertThat;
        import static org.mockito.Mockito.mock;
        import static org.mockito.Mockito.when;

        class ConfigServicesRetrySettingsTest {

            private static DatabaseResilienceProperties oneRetry() {
                DatabaseResilienceProperties properties = new DatabaseResilienceProperties();
                properties.getRetry().setMaxAttempts(1);
                properties.getRetry().setBackoff(Duration.ofMillis(100));
                return properties;
            }

            private static <T> Flux<T> alwaysReset(AtomicInteger reads) {
                return Flux.defer(() -> {
                    reads.incrementAndGet();
                    return Flux.error(new java.net.SocketException("Connection reset"));
                });
            }

            @Test
            void policyReadsUseTheConfiguredRetryCount() {
                AtomicInteger reads = new AtomicInteger();
                PolicyConfigRepository repository = mock(PolicyConfigRepository.class);
                when(repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc()).thenReturn(alwaysReset(reads));
                PolicyConfigService service = new PolicyConfigService();
                ReflectionTestUtils.setField(service, "repository", repository);
                ReflectionTestUtils.setField(service, "policyConfigCache", Caffeine.newBuilder().build());
                ReflectionTestUtils.setField(service, "databaseResilience", oneRetry());

                StepVerifier.withVirtualTime(service::getAllPolicy)
                        .expectSubscription()
                        .thenAwait(Duration.ofSeconds(1))
                        .expectError(NoPolicyConfigException.class)
                        .verify();
                assertThat(reads).hasValue(2);
            }

            @Test
            void channelReadsUseTheConfiguredRetryCount() {
                AtomicInteger reads = new AtomicInteger();
                ChannelConfigRepository repository = mock(ChannelConfigRepository.class);
                when(repository.findByChannelAndIsActiveTrueOrderByRuleOrderAsc("WEB")).thenReturn(alwaysReset(reads));
                ChannelConfigService service = new ChannelConfigService();
                ReflectionTestUtils.setField(service, "channelConfigRepository", repository);
                ReflectionTestUtils.setField(service, "channelConfigCache", Caffeine.newBuilder().build());
                ReflectionTestUtils.setField(service, "databaseResilience", oneRetry());

                StepVerifier.withVirtualTime(() -> service.getChannelConfigurationByChannel("WEB"))
                        .expectSubscription()
                        .thenAwait(Duration.ofSeconds(1))
                        .expectError(NoChannelConfigException.class)
                        .verify();
                assertThat(reads).hasValue(2);
            }
        }
      narrative_explanation: 'Shows that both cache-aside reads take their retry count and backoff from the bound settings: with one configured retry, a persistent network failure is read twice and then reported as today.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-03
    - TGT-004-04
    validates_target_ids:
    - TGT-004-03
    - TGT-004-04
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-17
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, revised_repository_path: source/src/test/java/com/safeway/ocrr/service/WarmUpReadDeadlineTest.java, authoritative_code: 'SME Amendment: CHANGE-AA-004'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/cache/CacheWarmUpDeadlineTest.java
      symbol: CacheWarmUpDeadlineTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/cache/CacheWarmUpDeadlineTest.java
      target_symbol: CacheWarmUpDeadlineTest
      replaces_or_updates_evidence_ids:
      - EV-F-004-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.cache;

        import com.github.benmanes.caffeine.cache.Caffeine;
        import com.safeway.ocrr.domain.ChannelConfig;
        import com.safeway.ocrr.domain.PolicyConfig;
        import com.safeway.ocrr.properties.DatabaseResilienceProperties;
        import com.safeway.ocrr.service.ChannelConfigService;
        import com.safeway.ocrr.service.PolicyConfigService;
        import org.junit.jupiter.api.AfterEach;
        import org.junit.jupiter.api.Test;
        import org.springframework.test.util.ReflectionTestUtils;
        import reactor.core.publisher.Flux;
        import reactor.test.scheduler.VirtualTimeScheduler;

        import java.time.Duration;
        import java.util.concurrent.atomic.AtomicBoolean;

        import static org.assertj.core.api.Assertions.assertThat;
        import static org.mockito.Mockito.mock;
        import static org.mockito.Mockito.when;

        class CacheWarmUpDeadlineTest {

            private final VirtualTimeScheduler time = VirtualTimeScheduler.getOrSet();
            private final AtomicBoolean cancelled = new AtomicBoolean();

            @AfterEach
            void resetTime() {
                VirtualTimeScheduler.reset();
            }

            private static DatabaseResilienceProperties operationTimeout(Duration timeout) {
                DatabaseResilienceProperties properties = new DatabaseResilienceProperties();
                properties.setOperationTimeout(timeout);
                return properties;
            }

            private ChannelCache channelCacheWith(DatabaseResilienceProperties properties) {
                ChannelConfigService service = mock(ChannelConfigService.class);
                when(service.getAllActiveChannelConfiguration()).thenReturn(Flux.<ChannelConfig>never().doOnCancel(() -> cancelled.set(true)));
                ChannelCache cache = new ChannelCache();
                ReflectionTestUtils.setField(cache, "channelConfigService", service);
                ReflectionTestUtils.setField(cache, "channelConfigCache", Caffeine.newBuilder().build());
                ReflectionTestUtils.setField(cache, "databaseResilience", properties);
                return cache;
            }

            @Test
            void stalledChannelWarmUpIsAbandonedAtTheOperationDeadline() {
                channelCacheWith(operationTimeout(Duration.ofSeconds(1))).loadChannelConfigs();
                time.advanceTimeBy(Duration.ofSeconds(1));
                assertThat(cancelled).isTrue();
            }

            @Test
            void stalledPolicyWarmUpIsAbandonedAtTheOperationDeadline() {
                PolicyConfigService service = mock(PolicyConfigService.class);
                when(service.getAllPolicy()).thenReturn(Flux.<PolicyConfig>never().doOnCancel(() -> cancelled.set(true)));
                PolicyCache cache = new PolicyCache();
                ReflectionTestUtils.setField(cache, "policyConfigService", service);
                ReflectionTestUtils.setField(cache, "policyConfigCache", Caffeine.newBuilder().build());
                ReflectionTestUtils.setField(cache, "databaseResilience", operationTimeout(Duration.ofSeconds(1)));

                cache.loadAllPolicies();
                time.advanceTimeBy(Duration.ofSeconds(1));
                assertThat(cancelled).isTrue();
            }

            @Test
            void withoutADeadlineTheWarmUpKeepsWaitingAsBefore() {
                channelCacheWith(new DatabaseResilienceProperties()).loadChannelConfigs();
                time.advanceTimeBy(Duration.ofHours(1));
                assertThat(cancelled).isFalse();
            }
        }
      narrative_explanation: Shows that both fire-and-forget warm-ups give up a stalled read at the configured operation deadline (the read is cancelled) and keep waiting as before when no deadline is configured.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-09
    - TGT-004-10
    validates_target_ids:
    - TGT-004-09
    - TGT-004-10
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-004-18
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/controller/CohortEndpointDeadlineTest.java
      symbol: CohortEndpointDeadlineTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/controller/CohortEndpointDeadlineTest.java
      target_symbol: CohortEndpointDeadlineTest
      replaces_or_updates_evidence_ids:
      - EV-F-004-03
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.controller;

        import com.safeway.ocrr.properties.DatabaseResilienceProperties;
        import com.safeway.ocrr.service.CustomerCohortService;
        import org.junit.jupiter.api.Test;
        import org.springframework.test.util.ReflectionTestUtils;
        import reactor.core.publisher.Mono;
        import reactor.test.StepVerifier;

        import java.time.Duration;
        import java.util.concurrent.TimeoutException;

        import static org.mockito.Mockito.mock;
        import static org.mockito.Mockito.when;

        class CohortEndpointDeadlineTest {

            @Test
            void cohortEndpointEndsAStalledLookupAtTheConfiguredDeadline() {
                CustomerCohortService service = mock(CustomerCohortService.class);
                when(service.getCustomerCohort("req-1", "WEB", "uuid-1")).thenReturn(Mono.never());
                DatabaseResilienceProperties properties = new DatabaseResilienceProperties();
                properties.setOperationTimeout(Duration.ofSeconds(1));
                CustomerCohortController controller = new CustomerCohortController();
                ReflectionTestUtils.setField(controller, "customerCohortService", service);
                ReflectionTestUtils.setField(controller, "databaseResilience", properties);

                StepVerifier.withVirtualTime(() -> controller.getCustomerCohort("req-1", "WEB", "uuid-1"))
                        .expectSubscription()
                        .thenAwait(Duration.ofSeconds(1))
                        .expectError(TimeoutException.class)
                        .verify();
            }
        }
      narrative_explanation: 'Shows the approved cohort-endpoint behavior: a stalled lookup ends at the configured deadline. If the owner chooses the counted default cohort instead of an error, the assertion changes to the default response.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-004
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - application_owner
        approval_reason: Decision UD-3A-001 keeps today's cohort behavior for database failures; a deadline on the cohort endpoint would end a stalled lookup with an error (or, alternatively, with the default cohort), which changes what that caller receives during a database stall. The application owner must confirm which outcome applies before the endpoint gets a deadline.
      implementation_allowed: false
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-004-06
    validates_target_ids:
    - TGT-004-06
    validated_by_test_target_ids: []
    blocked_by:
    - APR-3A-004
    - target:TGT-004-06
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-004-12
    test_symbol: DatabaseResiliencePropertiesTest
    validates_target_ids:
    - TGT-004-01
    - TGT-004-11
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-004-13
    test_symbol: RefundQualificationServiceTest (deadline tests)
    validates_target_ids:
    - TGT-004-05
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-004-14
    test_symbol: QualificationUtilsTest (configured retry schedule)
    validates_target_ids:
    - TGT-004-02
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-004-15
    test_symbol: DatabaseOperationTimeoutTest
    validates_target_ids:
    - TGT-004-01
    - TGT-004-07
    - TGT-004-08
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-004-16
    test_symbol: ConfigServicesRetrySettingsTest
    validates_target_ids:
    - TGT-004-03
    - TGT-004-04
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-004-17
    test_symbol: CacheWarmUpDeadlineTest
    validates_target_ids:
    - TGT-004-09
    - TGT-004-10
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-004-18
    test_symbol: CohortEndpointDeadlineTest
    validates_target_ids:
    - TGT-004-06
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: false
    blocked_by:
    - APR-3A-004
    - target:TGT-004-06
  acceptance_criteria:
  - With no ocrr.database.* value set, the eligibility deadline is 5 s, retries are 3 with a 2 s initial backoff, and the other endpoints have no deadline (today's behavior).
  - A configured eligibility timeout replaces the 5 s deadline; a configured operation timeout makes GET /channel-config/{channel}, GET /policy-config/all and both warm-ups fail with a TimeoutException when the whole read does not finish in time (also when rows keep arriving slowly).
  - 'After approval APR-3A-004 only: the same operation timeout ends a stalled GET /cohort/{uuid} lookup as the owner decided (error shown; counted default cohort as the alternative).'
  - A configured retry schedule is used by the channel and policy reads and completes inside its deadline.
  - Startup fails with a message naming ocrr.database.* when a configured deadline (or the eligibility deadline whenever the retry schedule is configured) is not longer than the nominal backoff total; setting only the operation deadline is checked against the schedule, not against the built-in 5 s eligibility deadline.
  validation_commands:
  - mvn -f source/pom.xml -Dtest=DatabaseResiliencePropertiesTest,RefundQualificationServiceTest,QualificationUtilsTest,DatabaseOperationTimeoutTest,ConfigServicesRetrySettingsTest,CacheWarmUpDeadlineTest test
  - 'After approval APR-3A-004 only: mvn -f source/pom.xml -Dtest=CohortEndpointDeadlineTest test'
  risks:
  - On GET /cohort/{uuid} a deadline would turn a stalled lookup into an error (today the call waits and a database failure returns the default cohort); because decision UD-3A-001 keeps the cohort behavior, that target is gated on the application owner (APR-3A-004).
  - An eligibility deadline shorter than the pool acquisition bound (maxAcquireTimeSeconds, 5 s by default) would turn cohort-lookup failures that return the default cohort today into deadline errors; the release gate keeps the eligibility deadline at or above that bound.
  - The startup check uses the nominal backoff (before Reactor's jitter of up to 50 percent); deadlines should leave headroom above it.
  - Values must be chosen against caller and gateway budgets, which are external (EG-009).
  compatibility_considerations:
  - Without configuration every path behaves exactly as today; QualificationUtils.getDefaultRetry() keeps its behavior for any other caller.
  - New injection points use @Autowired(required = false) with a default instance, so slice tests and Mockito tests that build these classes without Spring keep working.
  rollback_considerations:
  - Unset the OCRR_DATABASE_* values to return to today's behavior; revert the classes if needed.
  depends_on_change_ids: []
  required_by_change_ids:
  - CHANGE-AA-003
  pre_amendment_required_by_change_ids:
  - CHANGE-AA-003
  - CHANGE-AA-010
  release_gates:
  - Deployment values for OCRR_DATABASE_ELIGIBILITY_TIMEOUT, OCRR_DATABASE_OPERATION_TIMEOUT, OCRR_DATABASE_RETRY_MAX_ATTEMPTS and OCRR_DATABASE_RETRY_BACKOFF agreed with the caller and gateway timeout budgets (EG-009).
  - 'Decision UD-3A-001: OCRR_DATABASE_ELIGIBILITY_TIMEOUT is not set below the pool acquisition bound (maxAcquireTimeSeconds) so that a cohort-lookup failure still returns the default cohort within the eligibility deadline, as today.'
  approval_summary:
  - register_id: APR-3A-004
    kind: approval
    required_approvers:
    - application_owner
    status: not_available
    target_ids:
    - TGT-004-06
    - TGT-004-18
  open_questions:
  - id: OQ-3A-005
    question: Per-environment values for the eligibility deadline, the operation deadline and the retry schedule, aligned with caller and gateway budgets (EG-009).
    owner: application_owner
  - id: OQ-3A-012
    question: Does decision UD-3A-001 extend to a stalled GET /cohort/{uuid} lookup, and should an expired cohort-endpoint deadline answer with an error (shown in TGT-004-06) or with the counted default cohort (APR-3A-004)?
    owner: application_owner
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-005: Classify transient database failures by exception type across the whole cause chain (R2DBC and Spring transient types, R2DBC timeouts including pool acquisition, network exceptions) while still never retrying grammar, permission and authentication failures.

* Finding `F-005` (resiliency, severity critical), primary control `SQL-003`; priority **P1** under `P1-RCV-001`; wave 1; complexity low.
* Allowed now: TGT-005-01, TGT-005-02. Approval pending: none. Targeted discovery: none.
* Depends on: none. Required by: none.
* Human SME amendment: AMEND-2026-12-01-004 (content). The amendment record below is authoritative for Step 4.

#### SME Amendment: CHANGE-AA-005

```yaml
sme_amendment:
  change_id: CHANGE-AA-005
  amendment_ids: [AMEND-2026-12-01-004]
  priority_changed: false
  classification_changed: false
  wave_changed: false
  allowed_target_ids: [TGT-005-01, TGT-005-02]
  approval_pending_target_ids: []
  withdrawn_target_ids: []
  targeted_discovery_target_ids: []
  target_amendments:
  - target_id: TGT-005-01
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
    symbol: QualificationUtils.isTransientError (advisory lines 42-66)
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import io.r2dbc.spi.R2dbcBadGrammarException;
      import io.r2dbc.spi.R2dbcPermissionDeniedException;
      import io.r2dbc.spi.R2dbcTransientException;
      import org.springframework.dao.PermissionDeniedDataAccessException;
      import org.springframework.dao.TransientDataAccessException;
      import org.apache.commons.lang3.exception.ExceptionUtils;

      import java.util.List;

          /**
           * Determines if an error is transient and worth retrying. The whole cause chain is inspected because Spring
           * wraps connection-acquisition failures (for example a pool acquire timeout during a failover) in a
           * non-transient DataAccessResourceFailureException.
           * Returns false when any exception in the chain is a grammar, permission or authentication failure.
           * Returns true for R2DBC and Spring transient types (including R2DBC timeouts) and network errors.
           */
          public static boolean isTransientError(Throwable throwable) {
              List<Throwable> chain = ExceptionUtils.getThrowableList(throwable);
              for (Throwable current : chain) {
                  if (isNonRetryable(current)) {
                      return false;
                  }
              }
              for (Throwable current : chain) {
                  if (current instanceof R2dbcTransientException
                          || current instanceof TransientDataAccessException
                          || current instanceof java.net.SocketException
                          || hasNetworkMessage(current)) {
                      return true;
                  }
              }
              return false;
          }

          private static boolean isNonRetryable(Throwable throwable) {
              if (throwable instanceof BadSqlGrammarException
                      || throwable instanceof R2dbcBadGrammarException
                      || throwable instanceof R2dbcPermissionDeniedException
                      || throwable instanceof PermissionDeniedDataAccessException) {
                  return true;
              }
              String message = lowerCaseMessage(throwable);
              return message.contains("login failed")
                      || message.contains("authentication failed")
                      || message.contains("password")
                      || message.contains("invalid credentials");
          }

          private static boolean hasNetworkMessage(Throwable throwable) {
              String message = lowerCaseMessage(throwable);
              return message.contains("connection reset")
                      || message.contains("connection unexpectedly closed")
                      || message.contains("connection has been closed by peer")
                      || message.contains("connection closed");
          }

          private static String lowerCaseMessage(Throwable throwable) {
              return Optional.ofNullable(throwable.getMessage()).orElse(EMPTY).toLowerCase();
          }
    narrative_explanation: Errors that are retried today are still retried, and grammar and authentication errors still fail at once; pool timeouts (R2dbcTimeoutException is an R2dbcTransientException) and R2DBC transient errors are now retried too. A request deadline (java.util.concurrent.TimeoutException) is deliberately not retried. The version 1.0 private causeChain helper is replaced by commons-lang3 ExceptionUtils.getThrowableList, which also stops on cyclic cause chains; Step 4 confirms commons-lang3 is already a dependency (the existing code uses its EMPTY constant through a static import).
  - target_id: TGT-005-02
    disposition: retained
    implementation_allowed_after_amendment: true
  amended_notes:
  - The exception types the driver raises for each failover error have not been observed against a real failover; confirm them against the errors logged during a real failover before relying on the classification (RISK-3A-011; the container suite of rejected CHANGE-AA-008 no longer covers it).
  acceptance_criteria_unchanged: true
  validation_commands_unchanged: true
```

Pre-amendment change record (version 1.0, retained for history; superseded where the amendment above differs):

```yaml
change:
  change_id: CHANGE-AA-005
  sme_amendment_ref: 'AMEND-2026-12-01-004 (see SME Amendment: CHANGE-AA-005; authoritative)'
  disposition: planned
  plan_version: '1.1'
  finding_ids:
  - F-005
  primary_finding_id: F-005
  primary_control_id: SQL-003
  related_control_ids:
  - APP-AA-005
  category: retry_classification
  severity_from_step2: critical
  assessment_domains:
  - application_code
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - retry_management
    - regional_failover
    - fault_tolerance
    failure_scenario: 'CFS-001: Azure SQL failover-group failover while pods keep running.'
    target_architecture_element: TAE-003 Azure SQL failover-group listener connectivity with reconnect without restart
    causal_mechanism: message-substring classification excludes R2DBC transient and timeout exception types from retry
    material_impact: Requests during the failover window fail immediately instead of being retried within the bound, lengthening the visible outage of the active region.
    non_resiliency_category: not_applicable
    classification_rationale: Repository code demonstrates that retry is absent for transient failure types that occur during the stated failover scenario.
  resiliency_related: true
  priority:
    value: P1
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P1-RCV-001
    secondary_rule_ids: []
    rationale: 'During a failover-group failover (CFS-001) connections drop and acquisitions time out until the listener points to the new primary; isTransientError only recognizes a top-level SocketException or a few message substrings, so R2DBC transient types, timeouts and wrapped failures fail the request on the first attempt. Expected failover transitions become terminal customer-visible failures because transient-failure classification is absent: P1-RCV-001.'
    p0_elevation_evaluation: 'P0-AA-006 and P0-RCV-001: only idempotent reads are retried; no state is written. Other P0 rules: no startup, region, readiness, durability or security mechanism in this root cause.'
    severity_used_as_sole_input: false
    calculated_priority: P1
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 1
  complexity: low
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-005-01
    - TGT-005-02
    approval_pending_target_ids: []
    targeted_discovery_target_ids: []
    rule: Step 4 implements only targets whose change_boundary.implementation_allowed is true; gated and discovery targets wait for their approval or decision record.
  objective: Retry the failures a failover actually produces, within the existing bounded schedule, and keep non-retryable failures non-retryable.
  existing_behavior:
    description: isTransientError returns false for BadSqlGrammarException and for messages with login, authentication, password or credential text; it returns true only for a top-level java.net.SocketException or messages containing connection-reset or connection-closed text. Spring wraps a pool acquisition timeout (R2dbcTimeoutException) in DataAccessResourceFailureException('Failed to obtain R2DBC Connection'), which is therefore never retried.
    observed_behavior_step2: QualificationUtils.isTransientError returns true only for java.net.SocketException or messages containing 'connection reset', 'connection unexpectedly closed', 'connection has been closed by peer' or 'connection closed'. It returns false for any message containing 'password', 'login failed', 'authentication failed' or 'invalid credentials'. It does not check the R2DBC SPI transient exception types (R2dbcTransientException and its subclasses) or timeout exceptions, so pool-acquisition timeouts and transient server errors whose text does not match are treated as terminal on the first attempt.
    risk_statement_step2: During a failover-group failover (CFS-001), connections are dropped and new connections can fail with server errors or acquisition timeouts until the listener points to the new primary. Only failures whose message happens to match the listed substrings are retried; the rest fail the request immediately, so the bounded retry does not cover the failover window it is meant to absorb.
    required_behavior_step2: Transient classification uses exception types (R2DBC transient and timeout types) and documented transient SQL error codes in addition to, or instead of, message text, while still excluding authentication and grammar failures.
    validation_expectation_step2: Unit tests for isTransientError cover R2dbcTransientResourceException, R2dbcTimeoutException, a pool acquisition timeout and authentication failures; a retry test shows a transient type is retried and an authentication failure is not.
    evidence_boundary_step2: Repository code only. Which exact exception types and messages the effective r2dbc-mssql version raises for each Azure SQL failover error was not verified at runtime; the defect is that type-based classification is absent.
    evidence:
    - evidence_id: EV-F-005-01
      inventory_evidence_ref: EV-B-038
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
      symbol: getDefaultRetry
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: bef1193d08d4a79ed1c85a8cc34070f41491080c3b2a10c32ef652de0447332b
      source_file_sha256: 9707f34ea57437ab65e5401dd82984a8a9e2c42713c112089492de33a46b2063
      original_line_range:
        start_line: 42
        end_line: 74
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "    /**\r\n     * Determines if an error is transient and worth retrying.\r\n     * Returns false for SQL grammar errors and authentication failures.\r\n     * Returns true for network-related errors.\r\n     */\r\n    public static boolean isTransientError(Throwable throwable) {\r\n        // Do not retry for bad SQL grammar\r\n        if (throwable instanceof BadSqlGrammarException) {\r\n            return false;\r\n        }\r\n        String message = Optional.ofNullable(throwable.getMessage()).orElse(EMPTY).toLowerCase();\r\n        // Do not retry for authentication failures\r\n        if (message.contains(\"login failed\") ||\r\n                message.contains(\"authentication failed\") ||\r\n                message.contains(\"password\") ||\r\n                message.contains(\"invalid credentials\")) {\r\n            return false;\r\n        }\r\n        // Retry for network-related errors\r\n        return throwable instanceof java.net.SocketException\r\n                || message.contains(\"connection reset\")\r\n                || message.contains(\"connection unexpectedly closed\")\r\n                || message.contains(\"connection has been closed by peer\")\r\n                || message.contains(\"connection closed\");\r\n    }\r\n\r\n    public static Retry getDefaultRetry() {\r\n        return Retry.backoff(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS))\r\n                .doBeforeRetry(retrySignal ->\r\n                        log.warn(\"Retrying DB operation, attempt {} due to error: {}\", retrySignal.totalRetries() + 1, retrySignal.failure().toString())\r\n                )\r\n                .filter(QualificationUtils::isTransientError);\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-005-02
      inventory_evidence_ref: EV-B-023
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      symbol: retryWhen
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 6f37ec18a6c3d0a6199356984f81856fbff707d77575725bdb4f958750d89308
      source_file_sha256: 2fb723521e90b442b58de266e7cdca7758775d96bea883d63d230b473ea30b92
      original_line_range:
        start_line: 30
        end_line: 47
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {\r\n        List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key: {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"channel-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (list != null && !list.isEmpty()) {\r\n                        channelConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-005-03
      inventory_evidence_ref: EV-B-028
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      symbol: getPoliciesWithCache
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 36953904dc9d8790f8a0a3ab71f0f22627b50d0f4ba4ecdcb3f7080ddd47f1de
      source_file_sha256: a0d28b21a3ee1b0dbcfb5038844689f977a15c91493cc39a53df8a125176ee65
      original_line_range:
        start_line: 32
        end_line: 49
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {\r\n        List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"policy-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (!CollectionUtils.isEmpty(list)) {\r\n                        policyConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));\r\n    }"
      line_numbers_authoritative: false
  proposed_behavior: 'isTransientError walks the cause chain: any grammar, permission or authentication failure in the chain makes it non-retryable (as today, now also when wrapped); otherwise R2dbcTransientException (including R2dbcTimeoutException and R2dbcTransientResourceException), Spring TransientDataAccessException, a SocketException or the existing network messages anywhere in the chain make it retryable.'
  what_this_solves: Reads that fail during the failover window, including pool acquisition timeouts, are retried within the bound instead of failing immediately, so the visible outage of the active region gets shorter.
  operating_scenario_impact: 'Approved target: active-standby with the failover-group listener. The bounded retry of the channel and policy reads now covers the failover window it was meant to absorb. The cohort read is not retried (unchanged); its failures still return the default cohort by decision UD-3A-001.'
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: azure-sql
    effective_scope: in_scope
    step2_scope_record: in_scope (Step 2 finding dependency_context)
    remediation_allowed: true
    source: Step 1 shared_service_scope_resolution preserved in the Step 2 review and the finding dependency_context
  related_step2_items: []
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  - source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
  new_files: []
  configuration_changes: []
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-005-01
  - TGT-005-02
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-005-01
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-005'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
      symbol: QualificationUtils.isTransientError
      target_state: existing_file
      anchor_evidence_id: EV-F-005-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-038
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: bef1193d08d4a79ed1c85a8cc34070f41491080c3b2a10c32ef652de0447332b
      original_line_range:
        start_line: 42
        end_line: 74
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-005-01
      original_source_excerpt: "    /**\r\n     * Determines if an error is transient and worth retrying.\r\n     * Returns false for SQL grammar errors and authentication failures.\r\n     * Returns true for network-related errors.\r\n     */\r\n    public static boolean isTransientError(Throwable throwable) {\r\n        // Do not retry for bad SQL grammar\r\n        if (throwable instanceof BadSqlGrammarException) {\r\n            return false;\r\n        }\r\n        String message = Optional.ofNullable(throwable.getMessage()).orElse(EMPTY).toLowerCase();\r\n        // Do not retry for authentication failures\r\n        if (message.contains(\"login failed\") ||\r\n                message.contains(\"authentication failed\") ||\r\n                message.contains(\"password\") ||\r\n                message.contains(\"invalid credentials\")) {\r\n            return false;\r\n        }\r\n        // Retry for network-related errors\r\n        return throwable instanceof java.net.SocketException\r\n                || message.contains(\"connection reset\")\r\n                || message.contains(\"connection unexpectedly closed\")\r\n                || message.contains(\"connection has been closed by peer\")\r\n                || message.contains(\"connection closed\");\r\n    }\r\n\r\n    public static Retry getDefaultRetry() {\r\n        return Retry.backoff(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS))\r\n                .doBeforeRetry(retrySignal ->\r\n                        log.warn(\"Retrying DB operation, attempt {} due to error: {}\", retrySignal.totalRetries() + 1, retrySignal.failure().toString())\r\n                )\r\n                .filter(QualificationUtils::isTransientError);\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
      target_symbol: QualificationUtils.isTransientError
      replaces_or_updates_evidence_ids:
      - EV-F-005-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import io.r2dbc.spi.R2dbcBadGrammarException;
        import io.r2dbc.spi.R2dbcPermissionDeniedException;
        import io.r2dbc.spi.R2dbcTransientException;
        import org.springframework.dao.PermissionDeniedDataAccessException;
        import org.springframework.dao.TransientDataAccessException;

        import java.util.ArrayList;
        import java.util.Collections;
        import java.util.IdentityHashMap;
        import java.util.List;
        import java.util.Set;

            /**
             * Determines if an error is transient and worth retrying. The whole cause chain is inspected because Spring
             * wraps connection-acquisition failures (for example a pool acquire timeout during a failover) in a
             * non-transient DataAccessResourceFailureException.
             * Returns false when any exception in the chain is a grammar, permission or authentication failure.
             * Returns true for R2DBC and Spring transient types (including R2DBC timeouts) and network errors.
             */
            public static boolean isTransientError(Throwable throwable) {
                List<Throwable> chain = causeChain(throwable);
                for (Throwable current : chain) {
                    if (isNonRetryable(current)) {
                        return false;
                    }
                }
                for (Throwable current : chain) {
                    if (current instanceof R2dbcTransientException
                            || current instanceof TransientDataAccessException
                            || current instanceof java.net.SocketException
                            || hasNetworkMessage(current)) {
                        return true;
                    }
                }
                return false;
            }

            private static boolean isNonRetryable(Throwable throwable) {
                if (throwable instanceof BadSqlGrammarException
                        || throwable instanceof R2dbcBadGrammarException
                        || throwable instanceof R2dbcPermissionDeniedException
                        || throwable instanceof PermissionDeniedDataAccessException) {
                    return true;
                }
                String message = lowerCaseMessage(throwable);
                return message.contains("login failed")
                        || message.contains("authentication failed")
                        || message.contains("password")
                        || message.contains("invalid credentials");
            }

            private static boolean hasNetworkMessage(Throwable throwable) {
                String message = lowerCaseMessage(throwable);
                return message.contains("connection reset")
                        || message.contains("connection unexpectedly closed")
                        || message.contains("connection has been closed by peer")
                        || message.contains("connection closed");
            }

            private static String lowerCaseMessage(Throwable throwable) {
                return Optional.ofNullable(throwable.getMessage()).orElse(EMPTY).toLowerCase();
            }

            private static List<Throwable> causeChain(Throwable throwable) {
                List<Throwable> chain = new ArrayList<>();
                Set<Throwable> seen = Collections.newSetFromMap(new IdentityHashMap<>());
                for (Throwable current = throwable; current != null && seen.add(current); current = current.getCause()) {
                    chain.add(current);
                }
                return chain;
            }
      narrative_explanation: Keeps every existing rule (grammar and authentication failures never retry; SocketException and the four network messages retry) and adds type-based classification over the cause chain. The identity set stops on cyclic cause chains. A plain java.util.concurrent.TimeoutException is deliberately not retryable because it is the request deadline itself.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-005-02
    blocked_by: []
    release_gate: null
  - target_id: TGT-005-02
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
      symbol: QualificationUtilsTest (type-based classification)
      target_state: existing_file
      anchor_evidence_id: EV-F-008-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-068
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 691340a814387bd6b24bd4edfc9c23a0f043d0d563f1caa6e5997010e4666adc
      original_line_range:
        start_line: 13
        end_line: 37
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-008-01
      original_source_excerpt: "class QualificationUtilsTest {\r\n\r\n    @Test\r\n    void testIsTransientError_socketException() {\r\n        Throwable t = new java.net.SocketException(\"Connection reset\");\r\n        assertTrue(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testIsTransientError_authenticationFailure() {\r\n        Throwable t = new RuntimeException(\"login failed\");\r\n        assertFalse(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testIsTransientError_otherError() {\r\n        Throwable t = new RuntimeException(\"some other error\");\r\n        assertFalse(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testGetDefaultRetry() {\r\n        Retry retry = QualificationUtils.getDefaultRetry();\r\n        assertNotNull(retry);\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
      target_symbol: QualificationUtilsTest (type-based classification)
      replaces_or_updates_evidence_ids:
      - EV-F-008-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import io.r2dbc.spi.R2dbcBadGrammarException;
        import io.r2dbc.spi.R2dbcNonTransientResourceException;
        import io.r2dbc.spi.R2dbcPermissionDeniedException;
        import io.r2dbc.spi.R2dbcRollbackException;
        import io.r2dbc.spi.R2dbcTimeoutException;
        import io.r2dbc.spi.R2dbcTransientResourceException;
        import org.springframework.dao.DataAccessResourceFailureException;
        import org.springframework.dao.PermissionDeniedDataAccessException;
        import org.springframework.dao.QueryTimeoutException;
        import org.springframework.dao.TransientDataAccessResourceException;
        import reactor.core.publisher.Flux;
        import reactor.test.StepVerifier;

        import java.time.Duration;
        import java.util.concurrent.TimeoutException;
        import java.util.concurrent.atomic.AtomicInteger;

            @Test
            void transientR2dbcAndSpringTypesAreRetryable() {
                assertTrue(QualificationUtils.isTransientError(new R2dbcTransientResourceException("session closed by the server")));
                assertTrue(QualificationUtils.isTransientError(new R2dbcTimeoutException("Connection acquisition timed out after 5000ms")));
                assertTrue(QualificationUtils.isTransientError(new R2dbcRollbackException("transaction was chosen as deadlock victim")));
                assertTrue(QualificationUtils.isTransientError(new TransientDataAccessResourceException("resource temporarily unavailable")));
                assertTrue(QualificationUtils.isTransientError(new QueryTimeoutException("query timed out")));
            }

            @Test
            void wrappedPoolAcquireTimeoutAndNetworkErrorsAreRetryable() {
                assertTrue(QualificationUtils.isTransientError(new DataAccessResourceFailureException("Failed to obtain R2DBC Connection",
                        new R2dbcTimeoutException("Connection acquisition timed out after 5000ms", new TimeoutException()))));
                assertTrue(QualificationUtils.isTransientError(new DataAccessResourceFailureException("Failed to obtain R2DBC Connection",
                        new java.net.ConnectException("Connection refused"))));
            }

            @Test
            void grammarPermissionAndAuthenticationFailuresAreNeverRetried() {
                assertFalse(QualificationUtils.isTransientError(new R2dbcBadGrammarException("Invalid object name 'dbo.policy_config'")));
                assertFalse(QualificationUtils.isTransientError(new R2dbcPermissionDeniedException("permission denied")));
                assertFalse(QualificationUtils.isTransientError(new PermissionDeniedDataAccessException("permission denied", null)));
                assertFalse(QualificationUtils.isTransientError(new DataAccessResourceFailureException("Failed to obtain R2DBC Connection",
                        new R2dbcNonTransientResourceException("Login failed for user"))));
                assertFalse(QualificationUtils.isTransientError(new R2dbcTransientResourceException("Login failed for user")));
            }

            @Test
            void deadlineExpiryItselfIsNotRetried() {
                assertFalse(QualificationUtils.isTransientError(new TimeoutException("Did not observe any item within 5000ms")));
            }

            @Test
            void transientFailureIsRetriedAndAuthenticationFailureIsAttemptedOnce() {
                AtomicInteger transientAttempts = new AtomicInteger();
                Flux<String> failover = Flux.defer(() -> transientAttempts.incrementAndGet() < 3
                        ? Flux.error(new DataAccessResourceFailureException("Failed to obtain R2DBC Connection",
                                new R2dbcTimeoutException("Connection acquisition timed out after 5000ms")))
                        : Flux.just("ok"));
                StepVerifier.withVirtualTime(() -> failover.retryWhen(QualificationUtils.getDefaultRetry()))
                        .expectSubscription()
                        .thenAwait(Duration.ofSeconds(30))
                        .expectNext("ok")
                        .verifyComplete();
                assertEquals(3, transientAttempts.get());

                AtomicInteger loginAttempts = new AtomicInteger();
                Flux<String> login = Flux.defer(() -> {
                    loginAttempts.incrementAndGet();
                    return Flux.error(new R2dbcNonTransientResourceException("Login failed for user"));
                });
                StepVerifier.create(login.retryWhen(QualificationUtils.getDefaultRetry()))
                        .expectError(R2dbcNonTransientResourceException.class)
                        .verify();
                assertEquals(1, loginAttempts.get());
            }
      narrative_explanation: Covers the type-based rules including the wrapped pool acquisition timeout that Spring raises during a failover, and the retry behavior end to end with virtual time.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-005-01
    validates_target_ids:
    - TGT-005-01
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-005-02
    test_symbol: QualificationUtilsTest (type-based classification)
    validates_target_ids:
    - TGT-005-01
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - R2dbcTransientResourceException, R2dbcTimeoutException, R2dbcRollbackException, TransientDataAccessResourceException and QueryTimeoutException are retryable.
  - DataAccessResourceFailureException caused by R2dbcTimeoutException (pool acquisition timeout) or by a ConnectException is retryable.
  - Grammar, permission and authentication failures are not retryable, also when wrapped or when the type is transient but the message reports a login failure.
  - The existing three classification tests keep passing.
  - A transient failure is retried up to the configured attempts and then succeeds; an authentication failure is attempted once.
  validation_commands:
  - mvn -f source/pom.xml -Dtest=QualificationUtilsTest test
  risks:
  - Which exception types r2dbc-mssql 1.0.0 raises for each Azure SQL failover error was not verified at runtime (Step 2 boundary); the container suite of the test-assurance change exercises a broken-connection scenario after approval.
  compatibility_considerations:
  - Only read paths that already use the retry (channel and policy cache-aside reads, including the policy warm-up) are affected; retry count and backoff are unchanged by this change.
  rollback_considerations:
  - Revert isTransientError to the message-based version.
  depends_on_change_ids: []
  required_by_change_ids: []
  release_gates: []
  approval_summary: []
  open_questions: []
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-006: Validate pooled Azure SQL connections against the database before they are handed out, with a deployment-configured validation query (default: the SELECT 1 the health check already uses) and an optional validation time limit, so connections broken by a failover are replaced instead of failing requests.

* Finding `F-006` (resiliency, severity critical), primary control `SQL-010`; priority **P2** by Human SME override (calculated **P1** under `P1-RCV-005`); wave 1 (unchanged); complexity low.
* Allowed now (amended): TGT-006-01, TGT-006-02, TGT-006-03. Approval pending: none. Targeted discovery: TGT-006-04.
* Depends on: none. Required by: none (CHANGE-AA-008 rejected).
* Human SME amendments: AMEND-2026-12-01-002 (priority P1 to P2), AMEND-2026-12-01-004 (content). Not in a P0/P1 Step 4 selection.

#### SME Amendment: CHANGE-AA-006

```yaml
sme_amendment:
  change_id: CHANGE-AA-006
  amendment_ids: [AMEND-2026-12-01-002, AMEND-2026-12-01-004]
  priority_changed: true
  original_priority: P1
  revised_priority: P2
  classification_changed: false
  wave_changed: false
  wave_rationale: Wave 1 is kept; priority does not move the wave, and the change has no dependency on a later wave.
  amended_existing_behavior_note: Local validation already discards connections that the database closed actively; only half-open connections the pod has not yet seen close pass local validation and fail on first use.
  amended_material_impact: After a failover-group failover, each half-open pooled connection can be handed out once and fail a request before the pool discards it, so each pod can fail up to about one request per pooled connection right after the listener has moved.
  amended_operating_scenario_impact: 'Approved target: active-standby with the failover-group read-write listener. The change shortens the burst of failed requests right after a failover; recovery without a restart already happens today, one failed request per half-open connection.'
  allowed_target_ids: [TGT-006-01, TGT-006-02, TGT-006-03]
  approval_pending_target_ids: []
  withdrawn_target_ids: []
  targeted_discovery_target_ids: [TGT-006-04]
  target_amendments:
  - target_id: TGT-006-01
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/properties/DatabasePoolProperties.java
    target_state: new_file
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      package com.safeway.ocrr.properties;

      import lombok.Data;
      import org.springframework.boot.context.properties.ConfigurationProperties;
      import org.springframework.context.annotation.Configuration;

      import java.time.Duration;

      /** Validation of pooled Azure SQL connections before they are handed out. */
      @Configuration
      @ConfigurationProperties(prefix = "ocrr.database.pool")
      @Data
      public class DatabasePoolProperties {

          /** Query run on a pooled connection before use; blank keeps local-only validation. */
          private String validationQuery;

          /** Upper bound for that validation; unset keeps the r2dbc-pool default. */
          private Duration maxValidationTime;
      }
  - target_id: TGT-006-02
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
    symbol: R2dbcConfig.connectionFactory (pool configuration, inline)
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only.
      import com.safeway.ocrr.properties.DatabasePoolProperties;
      import org.springframework.util.StringUtils;

          @Autowired
          private DatabasePoolProperties poolProperties;

          @Bean
          public ConnectionFactory connectionFactory() {
              ConnectionFactoryOptions options = ConnectionFactoryOptions.parse(dbProperties.getUrl())
                      .mutate()
                      .option(ConnectionFactoryOptions.USER, dbProperties.getUsername())
                      .option(ConnectionFactoryOptions.PASSWORD, dbProperties.getPassword())
                      .option(Option.valueOf("tcpKeepAlive"), true)
                      .option(Option.valueOf("sendStringParametersAsUnicode"), false)
                      .build();
              ConnectionFactory connectionFactory = ConnectionFactories.get(options);

              log.info(
                      "poolInitialSize={}, poolMaxSize={}, maxIdleTime={}m, maxAcquireTime={}s, maxCreateConnectionTime={}s, maxLifeTime={}m, sendStringParametersAsUnicode=false",
                      poolInitialSize,
                      poolMaxSize,
                      maxIdleTime,
                      maxAcquireTimeSeconds,
                      maxCreateConnectionTimeSeconds,
                      maxLifeTimeMinutes
              );

              ConnectionPoolConfiguration.Builder builder = ConnectionPoolConfiguration.builder(connectionFactory)
                      .initialSize(poolInitialSize)
                      .maxSize(poolMaxSize)
                      .maxIdleTime(Duration.ofMinutes(maxIdleTime))
                      .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.
                      .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))
                      .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))
                      .acquireRetry(2);
              // A connection that fails the query is discarded and the pool tries another one, so connections broken
              // by a database failover are replaced before a request uses them.
              if (StringUtils.hasText(poolProperties.getValidationQuery())) {
                  builder.validationQuery(poolProperties.getValidationQuery());
              }
              if (poolProperties.getMaxValidationTime() != null) {
                  builder.maxValidationTime(poolProperties.getMaxValidationTime());
              }
              return new ConnectionPool(builder.build());
          }
    narrative_explanation: Connections are checked before use and broken ones are replaced; the other pool settings are unchanged. r2dbc-pool runs the validation query whenever one is set, so no explicit ValidationDepth is needed. The version 1.0 package-private poolConfiguration seam is not introduced. Shares R2dbcConfig with TGT-001-03 (bean removal); apply on top of it.
  - target_id: TGT-006-03
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/resources/application.yml
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      # Illustrative proposal only.
      # Added under the ocrr.database block of application.yml.
      ocrr:
        database:
          pool:
            # Same query as the health check; a blank value keeps today's local-only validation.
            validation-query: ${OCRR_DATABASE_POOL_VALIDATION_QUERY:SELECT 1}
            # Illustrative default; keep it below the request deadline. Blank keeps the r2dbc-pool default (no limit).
            max-validation-time: ${OCRR_DATABASE_POOL_MAX_VALIDATION_TIME:2s}
    narrative_explanation: The 2-second limit is an example; each environment can override it.
  - target_id: TGT-006-04
    disposition: targeted_discovery_required
    implementation_allowed_after_amendment: false
    discovery_required_reason: The version 1.0 test builds the pool through the package-private R2dbcConfig.poolConfiguration(ConnectionFactory) seam, which the SME-approved TGT-006-02 does not introduce; the inline connectionFactory() parses db.url and loads a real R2DBC driver, so the planned mocked-pool test has no entry point.
    unresolved_inputs:
    - 'Decision for Step 4 or the SME: (a) add the version 1.0 package-private poolConfiguration(ConnectionFactory) method with identical behavior (a deviation from the SME code that changes structure, not behavior) and keep the version 1.0 test without ValidationDepth stubbing changes, or (b) accept CHANGE-AA-006 without a unit test and verify it during a failover exercise.'
  amended_acceptance_criteria:
  - With the validation query configured (default SELECT 1), the pool runs it before handing out a connection and discards a connection that fails it.
  - OCRR_DATABASE_POOL_MAX_VALIDATION_TIME (illustrative default 2s) bounds the validation.
  - With a blank validation query, the pool keeps today's local validation.
  - Existing pool settings (initial and maximum size, idle, lifetime, acquire and create times, acquire retry) are unchanged.
  amended_validation_commands:
  - 'After the TGT-006-04 discovery decision only: mvn -f source/pom.xml -Dtest=R2dbcPoolConfigurationTest test'
  - mvn -f source/pom.xml test (full suite stays green)
  amended_release_gates:
  - OCRR_DATABASE_POOL_MAX_VALIDATION_TIME confirmed per environment below the request deadline, or the 2s illustrative default accepted.
  - The delivered production host is the failover-group read-write listener (EG-005, EG-006); otherwise the recovery does not follow a failover.
  amended_risks:
  - RISK-3A-012 and RISK-3A-013 unchanged.
  - RISK-3A-014 withdrawn (an illustrative validation time limit now applies by default).
  amended_open_questions:
  - OQ-3A-006 unchanged (per-environment value; the 2s default is illustrative).
  - 'OQ-3A-014 (application_owner or SME): choose option (a) or (b) for TGT-006-04.'
  amended_required_by_change_ids: []
```

Pre-amendment change record (version 1.0, retained for history; superseded where the amendment above differs):

```yaml
change:
  change_id: CHANGE-AA-006
  sme_amendment_ref: 'AMEND-2026-12-01-002 and AMEND-2026-12-01-004 (see SME Amendment: CHANGE-AA-006; authoritative)'
  disposition: planned
  plan_version: '1.1'
  finding_ids:
  - F-006
  primary_finding_id: F-006
  primary_control_id: SQL-010
  related_control_ids:
  - SQL-005
  - SQL-019
  category: connection_pool_recovery
  severity_from_step2: critical
  assessment_domains:
  - application_code
  - application_configuration
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - regional_failover
    - recovery
    failure_scenario: 'CFS-001: Azure SQL regional outage or failover-group failover while pods keep running.'
    target_architecture_element: 'TAE-003 failover-group listener connectivity: reconnect without redeploy, configuration change or restart'
    causal_mechanism: no remote validation, so connections broken by failover remain eligible until a request fails on them
    material_impact: Requests keep failing after the listener has moved, delaying recovery of the active region.
    non_resiliency_category: not_applicable
    classification_rationale: Repository configuration demonstrates the gap the target connectivity contract requires the application to handle.
  resiliency_related: true
  priority:
    value: P2
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    original_calculated_priority: P1
    original_rule_id: P1-RCV-005
    rule_id: P1-RCV-005
    secondary_rule_ids:
    - P1-RCV-001
    rationale: 'The pool performs only local validation (no validation query, r2dbc-pool defaults), so after a failover-group failover (CFS-001) connections to the old primary stay eligible for up to the idle and lifetime limits and each one fails the request that receives it. The application cannot restore service by itself once the listener has moved; recovery depends on request failures consuming the stale connections (P1-RCV-005). Secondary P1-RCV-001: those failover-transition failures reach callers as terminal errors.'
    p0_elevation_evaluation: 'P1-RCV-010 considered: the defect is not an endpoint bypass (endpoint use is the open evidence gap EG-005). P0-AA-003/004, P0-AA-001/002/005/006/007, P0-DUR-001/002/003, P0-RCV-001, P0-SEC-001: not established; the pool serves reads and no state is corrupted.'
    severity_used_as_sole_input: false
    calculated_priority: P1
    override_applied: true
    override_type: human_sme
    override_priority: P2
    override_reason: Local validation already discards connections the database closes actively, so the pool recovers without a restart; only half-open connections pass local validation and each fails about one request before it is discarded. The residual impact is a short burst of failed requests per pod right after the listener moves, not an inability to recover.
    override_decision_id: AMEND-2026-12-01-002
    override_approved_by: Human SME reviewer
    override_approved_at: '2026-12-01'
  implementation_wave: 1
  complexity: low
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-006-01
    - TGT-006-02
    - TGT-006-03
    approval_pending_target_ids: []
    withdrawn_target_ids: []
    targeted_discovery_target_ids:
    - TGT-006-04
    amended_by: AMEND-2026-12-01-004
    pre_amendment_allowed_target_ids: [TGT-006-01, TGT-006-02, TGT-006-03, TGT-006-04]
    rule: Step 4 implements only the allowed_target_ids above, using the SME amendment code for revised targets; the discovery target waits for its decision.
  objective: Evict connections broken by a failover at acquisition time, within a bounded validation time, without a restart.
  existing_behavior:
    description: R2dbcConfig builds ConnectionPoolConfiguration with initialSize, maxSize, maxIdleTime, maxLifeTime, maxAcquireTime, maxCreateConnectionTime and acquireRetry(2), with no validationQuery, validationDepth or maxValidationTime, so only local validation runs and validation has no time limit.
    observed_behavior_step2: 'R2dbcConfig builds ConnectionPoolConfiguration with initialSize, maxSize, maxIdleTime (20 minutes from application.yml), maxLifeTime (30 minutes code default), maxAcquireTime, maxCreateConnectionTime and acquireRetry(2). It sets no validationQuery, validationDepth or maxValidationTime, so the r2dbc-pool 1.0.0.RELEASE defaults apply: local validation only, no validation query and no validation time limit (FD-B-002). tcpKeepAlive is set on the driver options.'
    risk_statement_step2: After a failover-group failover (CFS-001), idle pooled connections to the old primary pass local validation and are handed to requests; each such connection fails on first use, and connections can stay in the pool for up to the configured idle and lifetime limits. Recovery therefore happens one failed request at a time rather than by eviction, which lengthens the error window after the listener has moved.
    required_behavior_step2: The pool validates connections against the database path when they are acquired (or evicts them on a failover signal) within a configurable validation time, and idle, lifetime and validation settings are configurable.
    validation_expectation_step2: An integration test (for example Testcontainers SQL Server with a proxy) breaks pooled connections and shows the next acquisition gets a valid connection and the request succeeds without restart.
    evidence_boundary_step2: Repository code only. Deployment of the failover group and whether production uses the listener are external (EG-005, EG-006). Effective background eviction is unverified (EG-013).
    evidence:
    - evidence_id: EV-F-006-01
      inventory_evidence_ref: EV-H-014
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      symbol: R2dbcConfig#connectionFactory ConnectionPool
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 3877b599663905fdfdf6a58f7a2229a4029e7f2115c44bfc4f842cf644dfc319
      source_file_sha256: 4f0a91b82fc47615af0a82002e2b69b3dfa655d90be14b3e87abff61574a94d6
      original_line_range:
        start_line: 71
        end_line: 80
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "        ConnectionPoolConfiguration configuration = ConnectionPoolConfiguration.builder(connectionFactory)\r\n                .initialSize(poolInitialSize)\r\n                .maxSize(poolMaxSize)\r\n                .maxIdleTime(Duration.ofMinutes(maxIdleTime))\r\n                .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.\r\n                .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))\r\n                .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))\r\n                .acquireRetry(2)\r\n                .build();\r\n        return new ConnectionPool(configuration);"
      line_numbers_authoritative: false
    - evidence_id: EV-F-006-02
      inventory_evidence_ref: EV-H-015
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      symbol: R2dbcConfig maxAcquireTimeSeconds / maxCreateConnectionTimeSeconds / maxLifeTimeMinutes
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 720550f0c5c0d7b1b1a03abccb8014d267c7c8c5d21ed419d6f9f04b15f6ba0b
      source_file_sha256: 4f0a91b82fc47615af0a82002e2b69b3dfa655d90be14b3e87abff61574a94d6
      original_line_range:
        start_line: 41
        end_line: 48
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @Value(\"${maxAcquireTimeSeconds:5}\")\r\n    private int maxAcquireTimeSeconds;\r\n\r\n    @Value(\"${maxCreateConnectionTimeSeconds:10}\")\r\n    private int maxCreateConnectionTimeSeconds;\r\n\r\n    @Value(\"${maxLifeTimeMinutes:30}\")\r\n    private int maxLifeTimeMinutes;"
      line_numbers_authoritative: false
  proposed_behavior: R2dbcConfig.poolConfiguration(connectionFactory) applies ocrr.database.pool.validation-query (application.yml default ${OCRR_DATABASE_POOL_VALIDATION_QUERY:SELECT 1}) with remote validation depth, and ocrr.database.pool.max-validation-time when set. A connection that fails validation is discarded and the pool hands out another one (up to the existing acquireRetry). A blank validation query keeps today's local validation.
  what_this_solves: After the listener moves to the new primary, requests receive validated connections instead of failing one by one on stale ones; recovery no longer needs a restart or a series of failed requests.
  operating_scenario_impact: 'Approved target: Azure SQL failover group with one read-write listener (expected behavior: reconnect without redeploy and without process restart). Remote validation lets the active region''s pool follow the listener after a failover. Whether production db.url uses the listener stays EG-005/AF-002.'
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: azure-sql
    effective_scope: in_scope
    step2_scope_record: in_scope (Step 2 finding dependency_context)
    remediation_allowed: true
    source: Step 1 shared_service_scope_resolution preserved in the Step 2 review and the finding dependency_context
  related_step2_items:
  - EG-005
  - EG-006
  - EG-013
  - AF-002
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  - source/src/main/java/com/safeway/ocrr/properties/DatabasePoolProperties.java
  - source/src/main/resources/application.yml
  - source/src/test/java/com/safeway/ocrr/config/R2dbcPoolConfigurationTest.java
  new_files:
  - source/src/main/java/com/safeway/ocrr/properties/DatabasePoolProperties.java
  - source/src/test/java/com/safeway/ocrr/config/R2dbcPoolConfigurationTest.java
  configuration_changes:
  - TGT-006-03
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-006-01
  - TGT-006-02
  - TGT-006-03
  - TGT-006-04
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-006-01
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-006'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/properties/DatabasePoolProperties.java
      symbol: DatabasePoolProperties
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/properties/DatabasePoolProperties.java
      target_symbol: DatabasePoolProperties
      replaces_or_updates_evidence_ids:
      - EV-F-006-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.properties;

        import lombok.Data;
        import org.springframework.boot.context.properties.ConfigurationProperties;
        import org.springframework.context.annotation.Configuration;

        import java.time.Duration;

        /** Validation of pooled Azure SQL connections before they are handed out. */
        @Configuration
        @ConfigurationProperties(prefix = "ocrr.database.pool")
        @Data
        public class DatabasePoolProperties {

            /** Query run on a pooled connection before use; blank keeps local-only validation. */
            private String validationQuery;

            /** Upper bound for that validation; unset keeps the r2dbc-pool default. */
            private Duration maxValidationTime;
        }
      narrative_explanation: Binds the two validation settings, following the existing DbProperties pattern.
      discovery_required_reason: null
      unresolved_inputs:
      - Value of OCRR_DATABASE_POOL_MAX_VALIDATION_TIME per environment
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Value of OCRR_DATABASE_POOL_MAX_VALIDATION_TIME per environment
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-006-04
    blocked_by: []
    release_gate: null
  - target_id: TGT-006-02
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-006'}
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      symbol: R2dbcConfig.connectionFactory / poolConfiguration
      target_state: existing_file
      anchor_evidence_id: EV-F-006-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-H-014
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 3877b599663905fdfdf6a58f7a2229a4029e7f2115c44bfc4f842cf644dfc319
      original_line_range:
        start_line: 71
        end_line: 80
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-006-01
      original_source_excerpt: "        ConnectionPoolConfiguration configuration = ConnectionPoolConfiguration.builder(connectionFactory)\r\n                .initialSize(poolInitialSize)\r\n                .maxSize(poolMaxSize)\r\n                .maxIdleTime(Duration.ofMinutes(maxIdleTime))\r\n                .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.\r\n                .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))\r\n                .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))\r\n                .acquireRetry(2)\r\n                .build();\r\n        return new ConnectionPool(configuration);"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      target_symbol: R2dbcConfig.connectionFactory / poolConfiguration
      replaces_or_updates_evidence_ids:
      - EV-F-006-01
      - EV-F-006-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.properties.DatabasePoolProperties;
        import io.r2dbc.spi.ValidationDepth;
        import org.springframework.util.StringUtils;

            // Spring injects the bound settings; the default instance keeps local validation where the class is built without Spring.
            @Autowired(required = false)
            private DatabasePoolProperties poolProperties = new DatabasePoolProperties();

            @Bean
            public ConnectionFactory connectionFactory() {
                ConnectionFactoryOptions options = ConnectionFactoryOptions.parse(dbProperties.getUrl())
                        .mutate()
                        .option(ConnectionFactoryOptions.USER, dbProperties.getUsername())
                        .option(ConnectionFactoryOptions.PASSWORD, dbProperties.getPassword())
                        .option(Option.valueOf("tcpKeepAlive"), true)
                        .option(Option.valueOf("sendStringParametersAsUnicode"), false)
                        .build();
                ConnectionFactory connectionFactory = ConnectionFactories.get(options);

                log.info(
                        "poolInitialSize={}, poolMaxSize={}, maxIdleTime={}m, maxAcquireTime={}s, maxCreateConnectionTime={}s, maxLifeTime={}m, sendStringParametersAsUnicode=false",
                        poolInitialSize,
                        poolMaxSize,
                        maxIdleTime,
                        maxAcquireTimeSeconds,
                        maxCreateConnectionTimeSeconds,
                        maxLifeTimeMinutes
                );

                return new ConnectionPool(poolConfiguration(connectionFactory));
            }

            ConnectionPoolConfiguration poolConfiguration(ConnectionFactory connectionFactory) {
                ConnectionPoolConfiguration.Builder builder = ConnectionPoolConfiguration.builder(connectionFactory)
                        .initialSize(poolInitialSize)
                        .maxSize(poolMaxSize)
                        .maxIdleTime(Duration.ofMinutes(maxIdleTime))
                        .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.
                        .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))
                        .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))
                        .acquireRetry(2);
                // A connection that fails the query is discarded and the pool tries another one, so connections broken
                // by a database failover are replaced before a request uses them.
                if (StringUtils.hasText(poolProperties.getValidationQuery())) {
                    builder.validationQuery(poolProperties.getValidationQuery())
                            .validationDepth(ValidationDepth.REMOTE);
                }
                if (poolProperties.getMaxValidationTime() != null) {
                    builder.maxValidationTime(poolProperties.getMaxValidationTime());
                }
                return builder.build();
            }
      narrative_explanation: The pool settings are moved unchanged into a package-private poolConfiguration method so they can be tested without a database; only the two validation settings are new.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-006-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-006-04
    blocked_by: []
    release_gate: null
  - target_id: TGT-006-03
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-006'}
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/application.yml
      symbol: ocrr.database.pool.validation-query / max-validation-time
      target_state: existing_file
      anchor_evidence_id: EV-H-010
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-H-010
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 1
        end_line: 27
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-H-010 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/main/resources/application.yml
      target_symbol: ocrr.database.pool.validation-query / max-validation-time
      replaces_or_updates_evidence_ids:
      - EV-F-006-01
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        # Added under the ocrr.database block of application.yml.
        ocrr:
          database:
            pool:
              # Same query as the health check; a blank value keeps today's local-only validation.
              validation-query: ${OCRR_DATABASE_POOL_VALIDATION_QUERY:SELECT 1}
              # Blank keeps the r2dbc-pool default (no limit); set it below the request deadline.
              max-validation-time: ${OCRR_DATABASE_POOL_MAX_VALIDATION_TIME:}
      narrative_explanation: Turns remote validation on with the query the repository already uses for its health check; the validation time limit stays a deployment value because no approved number exists.
      discovery_required_reason: null
      unresolved_inputs:
      - Value of OCRR_DATABASE_POOL_MAX_VALIDATION_TIME per environment
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Value of OCRR_DATABASE_POOL_MAX_VALIDATION_TIME per environment
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-006-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-006-04
    blocked_by: []
    release_gate: null
  - target_id: TGT-006-04
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: targeted_discovery_required, implementation_allowed_after_amendment: false, see: 'SME Amendment: CHANGE-AA-006'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/config/R2dbcPoolConfigurationTest.java
      symbol: R2dbcPoolConfigurationTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/config/R2dbcPoolConfigurationTest.java
      target_symbol: R2dbcPoolConfigurationTest
      replaces_or_updates_evidence_ids:
      - EV-F-006-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import com.safeway.ocrr.properties.DatabasePoolProperties;
        import io.r2dbc.pool.ConnectionPool;
        import io.r2dbc.spi.Connection;
        import io.r2dbc.spi.ConnectionFactory;
        import io.r2dbc.spi.R2dbcNonTransientResourceException;
        import io.r2dbc.spi.Result;
        import io.r2dbc.spi.Statement;
        import io.r2dbc.spi.ValidationDepth;
        import io.r2dbc.spi.Wrapped;
        import org.junit.jupiter.api.Test;
        import org.reactivestreams.Publisher;
        import org.springframework.boot.context.properties.bind.Binder;
        import org.springframework.boot.env.YamlPropertySourceLoader;
        import org.springframework.core.env.StandardEnvironment;
        import org.springframework.core.io.ClassPathResource;
        import org.springframework.test.util.ReflectionTestUtils;
        import reactor.core.publisher.Mono;
        import reactor.test.StepVerifier;

        import java.io.IOException;
        import java.util.function.BiFunction;

        import static org.mockito.ArgumentMatchers.any;
        import static org.mockito.Mockito.doReturn;
        import static org.mockito.Mockito.mock;
        import static org.mockito.Mockito.never;
        import static org.mockito.Mockito.verify;

        class R2dbcPoolConfigurationTest {

            private static R2dbcConfig configWith(DatabasePoolProperties pool) {
                R2dbcConfig config = new R2dbcConfig();
                ReflectionTestUtils.setField(config, "poolInitialSize", 0);
                ReflectionTestUtils.setField(config, "poolMaxSize", 10);
                ReflectionTestUtils.setField(config, "maxIdleTime", 20);
                ReflectionTestUtils.setField(config, "maxAcquireTimeSeconds", 5);
                ReflectionTestUtils.setField(config, "maxCreateConnectionTimeSeconds", 10);
                ReflectionTestUtils.setField(config, "maxLifeTimeMinutes", 30);
                ReflectionTestUtils.setField(config, "poolProperties", pool);
                return config;
            }

            /** A connection the driver still reports as open whose SELECT 1 answers with the given publisher. */
            private static Connection connection(Publisher<? extends Result> selectOne) {
                Connection connection = mock(Connection.class);
                Statement statement = mock(Statement.class);
                doReturn(statement).when(connection).createStatement("SELECT 1");
                doReturn(selectOne).when(statement).execute();
                doReturn(Mono.just(true)).when(connection).validate(any(ValidationDepth.class));
                doReturn(Mono.empty()).when(connection).close();
                return connection;
            }

            private static Result oneRow() {
                Result result = mock(Result.class);
                doReturn(Mono.just(1)).when(result).map(any(BiFunction.class));
                return result;
            }

            private static Connection acquireAndUnwrap(ConnectionPool pool) {
                @SuppressWarnings("unchecked")
                Wrapped<Connection> pooled = (Wrapped<Connection>) Mono.from(pool.create()).block();
                return pooled.unwrap();
            }

            @Test
            void connectionThatFailsTheValidationQueryIsReplacedBeforeUse() {
                Connection stale = connection(Mono.error(new R2dbcNonTransientResourceException("Connection reset by peer")));
                Connection fresh = connection(Mono.just(oneRow()));
                ConnectionFactory factory = mock(ConnectionFactory.class);
                // Like a real driver, the factory returns one cold publisher that opens a new connection per subscription.
                java.util.Iterator<Connection> opened = java.util.List.of(stale, fresh).iterator();
                doReturn(Mono.fromSupplier(opened::next)).when(factory).create();
                DatabasePoolProperties settings = new DatabasePoolProperties();
                settings.setValidationQuery("SELECT 1");

                ConnectionPool pool = new ConnectionPool(configWith(settings).poolConfiguration(factory));
                try {
                    org.assertj.core.api.Assertions.assertThat(acquireAndUnwrap(pool)).isSameAs(fresh);
                    verify(stale).close();
                } finally {
                    StepVerifier.create(pool.disposeLater()).verifyComplete();
                }
            }

            @Test
            void applicationYamlTurnsRemoteValidationOnByDefault() throws IOException {
                StandardEnvironment environment = new StandardEnvironment();
                environment.getPropertySources().remove(StandardEnvironment.SYSTEM_ENVIRONMENT_PROPERTY_SOURCE_NAME);
                new YamlPropertySourceLoader().load("application.yml", new ClassPathResource("application.yml"))
                        .forEach(environment.getPropertySources()::addLast);

                DatabasePoolProperties bound = Binder.get(environment).bindOrCreate("ocrr.database.pool", DatabasePoolProperties.class);

                org.assertj.core.api.Assertions.assertThat(bound.getValidationQuery()).isEqualTo("SELECT 1");
                org.assertj.core.api.Assertions.assertThat(bound.getMaxValidationTime()).isNull();
            }

            @Test
            void blankValidationQueryKeepsTodaysLocalValidation() {
                Connection stale = connection(Mono.error(new R2dbcNonTransientResourceException("Connection reset by peer")));
                ConnectionFactory factory = mock(ConnectionFactory.class);
                doReturn(Mono.just(stale)).when(factory).create();

                ConnectionPool pool = new ConnectionPool(configWith(new DatabasePoolProperties()).poolConfiguration(factory));
                try {
                    org.assertj.core.api.Assertions.assertThat(acquireAndUnwrap(pool)).isSameAs(stale);
                    verify(stale, never()).createStatement("SELECT 1");
                } finally {
                    StepVerifier.create(pool.disposeLater()).verifyComplete();
                }
            }
        }
      narrative_explanation: 'Builds a real r2dbc pool from R2dbcConfig''s configuration with mocked connections: with the validation query, a connection whose SELECT 1 fails is closed and a new one is handed out; with a blank query, today''s local validation hands out the stale connection without running a query. The broken-session scenario against a real server is part of the container suite after its approval.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-006-01
    - TGT-006-02
    - TGT-006-03
    validates_target_ids:
    - TGT-006-01
    - TGT-006-02
    - TGT-006-03
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-006-04
    test_symbol: R2dbcPoolConfigurationTest
    validates_target_ids:
    - TGT-006-01
    - TGT-006-02
    - TGT-006-03
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - With the validation query configured (default SELECT 1), a pooled connection whose validation query fails is closed and another connection is handed out instead.
  - With OCRR_DATABASE_POOL_MAX_VALIDATION_TIME set, the pool applies that limit to the validation; unset keeps the r2dbc-pool default.
  - With a blank validation query, the pool keeps today's local validation (a connection that the driver reports as open is handed out without a query).
  - Existing pool settings (initial and maximum size, idle, lifetime, acquire and create times, acquire retry) are unchanged.
  validation_commands:
  - mvn -f source/pom.xml -Dtest=R2dbcPoolConfigurationTest test
  risks:
  - Each acquisition now costs one round trip for SELECT 1; with the pool maximum of 10 this adds per-request latency of one short query.
  - acquireRetry(2) bounds how many stale connections one acquisition can discard; with more stale connections than that, one request can still fail before the pool is clean (later acquisitions continue to evict).
  - Without OCRR_DATABASE_POOL_MAX_VALIDATION_TIME a stalled validation query is bounded only by the request deadline.
  compatibility_considerations:
  - No change to the connection factory options, pool sizes or timeouts; the log line is unchanged.
  rollback_considerations:
  - Set OCRR_DATABASE_POOL_VALIDATION_QUERY to a blank value to return to local validation without a code rollback.
  depends_on_change_ids: []
  required_by_change_ids: []
  pre_amendment_required_by_change_ids:
  - CHANGE-AA-008
  release_gates:
  - OCRR_DATABASE_POOL_MAX_VALIDATION_TIME value chosen per environment below the request deadline.
  approval_summary: []
  open_questions:
  - id: OQ-3A-006
    question: Value of OCRR_DATABASE_POOL_MAX_VALIDATION_TIME per environment.
    owner: application_owner
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-007: Remove the built-in dev westus Config Server address, fail fast when the Config Server cannot be reached, make the per-request Config Server timeouts deployment values, and keep tests independent of the Config Server; bounded bootstrap retry waits for a library decision.

* Finding `F-007` (resiliency, severity critical), primary control `APP-CONF-011`; priority **P0** by Human SME override (calculated **P1** under `P1-RCV-006`); wave 1 (unchanged); complexity low.
* Allowed now (amended): TGT-007-01, TGT-007-02, TGT-007-03, TGT-007-04, TGT-007-05. Approval pending: none. Targeted discovery: none (DISC-3A-001 resolved by the SME).
* Depends on: none. Required by: none (CHANGE-AA-008 rejected).
* Human SME amendments: AMEND-2026-12-01-001 (priority P1 to P0), AMEND-2026-12-01-004 (content). The amendment record below is authoritative for Step 4.

#### SME Amendment: CHANGE-AA-007

```yaml
sme_amendment:
  change_id: CHANGE-AA-007
  amendment_ids: [AMEND-2026-12-01-001, AMEND-2026-12-01-004]
  priority_changed: true
  original_priority: P1
  revised_priority: P0
  classification_changed: false
  wave_changed: false
  wave_rationale: Wave 1 is kept; it is already the first wave and the change has no prerequisite.
  amended_objective: Make a missing Config Server address a clear startup failure instead of a silent fallback to a dev regional host, and retry an unreachable Config Server a bounded number of times before failing fast.
  amended_proposed_behavior: bootstrap.yml takes the URI only from CONFIG_SERVER_ENDPOINT (no default), sets fail-fast from CONFIG_SERVER_FAIL_FAST (default true), and bounds startup retry with spring.cloud.config.retry.* (illustrative defaults 6 attempts, 1000 ms initial interval, multiplier 1.1, 2000 ms maximum interval, each overridable). spring-retry and spring-boot-starter-aop are added without explicit versions (managed by the Spring Boot parent). The version 1.0 request-connect-timeout and request-read-timeout keys are withdrawn; the client defaults (10 s connect, 185 s read) apply. A test-only bootstrap.yml disables the Config Server client for tests.
  amended_what_this_solves: A pod can no longer start against the development Config Server when the endpoint variable is missing. A short Config Server outage no longer ends a pod's start attempt because the client retries; a longer one stops startup with an error that names the cause instead of a later failure on the missing database URL. The application still cannot start without a reachable Config Server.
  amended_resiliency_impact: The application cannot start without the Config Server because the repository configures no database URL. Any pod that starts while the Config Server is unreachable, including standby pods scaled up for a failover, stays in a crash loop until it returns, and a region missing the endpoint variable silently loads the development West US configuration.
  allowed_target_ids: [TGT-007-01, TGT-007-02, TGT-007-03, TGT-007-04, TGT-007-05]
  approval_pending_target_ids: []
  withdrawn_target_ids: []
  targeted_discovery_target_ids: []
  discovery_resolution:
    register_id: DISC-3A-001
    status: resolved_by_human_sme_amendment
    decision: Spring Retry with spring-boot-starter-aop is approved for the Spring Cloud Config client bootstrap retry only; it is not approved as a general retry library (Resilience4j stays the approved retry library for application code).
    decided_by: Human SME reviewer
    decided_at: '2026-12-01'
    amendment_id: AMEND-2026-12-01-004
    governance_follow_up: Record the spring-retry exception (scope Config client bootstrap retry) in grounding/governance/approved-libraries.yml or its exception register (OQ-3A-015); this is a non-blocking governance record, not a Step 4 gate.
  target_amendments:
  - target_id: TGT-007-01
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/resources/bootstrap.yml
    symbol: spring.cloud.config.uri / fail-fast (whole file, including the retry block of TGT-007-03)
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      # Illustrative proposal only.
      spring:
        application:
          name: ocrr-refund-qualification
        cloud:
          config:
            enabled: true
            # No built-in address: a deployment without CONFIG_SERVER_ENDPOINT fails at startup instead of
            # loading another environment's configuration.
            uri: ${CONFIG_SERVER_ENDPOINT}
            # Stop at startup with a clear error when the Config Server cannot be reached.
            fail-fast: ${CONFIG_SERVER_FAIL_FAST:true}
            # Bounded startup retry (needs spring-retry and spring-boot-starter-aop); the defaults are illustrative.
            retry:
              max-attempts: ${CONFIG_SERVER_RETRY_MAX_ATTEMPTS:6}
              initial-interval: ${CONFIG_SERVER_RETRY_INITIAL_INTERVAL:1000}
              multiplier: ${CONFIG_SERVER_RETRY_MULTIPLIER:1.1}
              max-interval: ${CONFIG_SERVER_RETRY_MAX_INTERVAL:2000}
        webflux:
          base-path: ${APP_CONTEXT_PATH:/}
      server:
        port: ${SERVER_PORT:8080}
    narrative_explanation: Whole file shown. This takes effect without any Config Server change because the application reads these settings before it contacts the Config Server. The retry defaults are examples (about 6 seconds of waiting across 6 attempts); each environment can override them. The request-timeout keys of version 1.0 are not added.
  - target_id: TGT-007-02
    disposition: revised_discovery_resolved
    implementation_allowed_after_amendment: true
    repository_path: source/pom.xml
    symbol: spring-retry and spring-boot-starter-aop dependencies
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      <!-- Illustrative proposal only. -->
      <!-- Added to <dependencies>; versions come from the spring-boot-starter-parent dependency management. -->
              <dependency>
                  <groupId>org.springframework.retry</groupId>
                  <artifactId>spring-retry</artifactId>
              </dependency>
              <dependency>
                  <groupId>org.springframework.boot</groupId>
                  <artifactId>spring-boot-starter-aop</artifactId>
              </dependency>
    narrative_explanation: With these two dependencies and fail-fast on, the Config Server client retries with the TGT-007-01 settings before startup fails. Step 4 confirms the Spring Boot parent manages both versions.
    library_resolution:
      capability: retry
      approved_library: spring-retry (Config client bootstrap retry only)
      approval_source: human_sme_amendment AMEND-2026-12-01-004
      approval_status: approved_by_human_sme
      repository_availability: dependency_change_required
      version_source: parent_pom
      dependency_change_required: true
    change_boundary: {classification: supporting_configuration, approval_required: false, approval_status: resolved_by_human_sme_amendment, decision_id: DISC-3A-001, implementation_allowed: true}
  - target_id: TGT-007-03
    disposition: revised_discovery_resolved
    implementation_allowed_after_amendment: true
    repository_path: source/src/main/resources/bootstrap.yml
    symbol: spring.cloud.config.retry.*
    illustrative_code_status: generated
    note: Implemented by the retry block inside the TGT-007-01 file (same file, applied together).
    depends_on_target_ids: [TGT-007-01, TGT-007-02]
    change_boundary: {classification: supporting_configuration, approval_required: false, approval_status: resolved_by_human_sme_amendment, decision_id: DISC-3A-001, implementation_allowed: true}
  - target_id: TGT-007-04
    disposition: retained
    implementation_allowed_after_amendment: true
  - target_id: TGT-007-05
    disposition: revised
    implementation_allowed_after_amendment: true
    repository_path: source/src/test/java/com/safeway/ocrr/config/BootstrapConfigurationTest.java
    illustrative_code_status: generated
    label: Illustrative proposal only.
    illustrative_code: |
      // Illustrative proposal only. Replaces unsetRequestTimeoutsKeepTheClientDefaults() of the version 1.0 test;
      // every other test method of version 1.0 stays unchanged.
      import org.springframework.cloud.config.client.RetryProperties;

      import static org.assertj.core.api.Assertions.assertThatCode;

          @Test
          void startupRetryIsBoundedAndOverridable() throws IOException {
              RetryProperties defaults = Binder.get(environment(Map.of("CONFIG_SERVER_ENDPOINT", "https://config.example.test/")))
                      .bind("spring.cloud.config.retry", RetryProperties.class).get();
              assertThat(defaults.getMaxAttempts()).isEqualTo(6);
              assertThat(defaults.getInitialInterval()).isEqualTo(1000L);
              assertThat(defaults.getMultiplier()).isEqualTo(1.1);
              assertThat(defaults.getMaxInterval()).isEqualTo(2000L);

              RetryProperties overridden = Binder.get(environment(Map.of("CONFIG_SERVER_RETRY_MAX_ATTEMPTS", "3")))
                      .bind("spring.cloud.config.retry", RetryProperties.class).get();
              assertThat(overridden.getMaxAttempts()).isEqualTo(3);
          }

          @Test
          void retryLibrariesAreOnTheClasspath() {
              // The Config client retries at bootstrap only when Spring Retry and AOP are present.
              assertThatCode(() -> Class.forName("org.springframework.retry.annotation.Retryable")).doesNotThrowAnyException();
              assertThatCode(() -> Class.forName("org.aspectj.lang.annotation.Aspect")).doesNotThrowAnyException();
          }
    narrative_explanation: Proves the bounded, overridable retry schedule and the presence of the retry libraries; the version 1.0 tests for no built-in address, fail-fast default, deployment-supplied address and immediate fail-fast against a closed port stay unchanged (the test calls the locator directly, outside the retry interceptor).
    validates_target_ids: [TGT-007-01, TGT-007-02, TGT-007-03, TGT-007-04]
  amended_proposed_tests:
  - {test_target_id: TGT-007-05, test_symbol: BootstrapConfigurationTest, validates_target_ids: [TGT-007-01, TGT-007-02, TGT-007-03, TGT-007-04], priority: P0, priority_basis: behavior_validation_tests_inherit_behavior_priority, implementation_allowed: true, blocked_by: []}
  amended_acceptance_criteria:
  - 'With CONFIG_SERVER_ENDPOINT unset, no built-in host is used: the address stays an unresolved placeholder and, with fail-fast on (the default), startup stops with the Config client''s fail-fast error.'
  - With CONFIG_SERVER_ENDPOINT set, spring.cloud.config.uri equals that value.
  - fail-fast resolves to true unless CONFIG_SERVER_FAIL_FAST is false.
  - spring.cloud.config.retry binds 6 attempts, 1000 ms initial interval, multiplier 1.1 and 2000 ms maximum interval by default, and each value is overridable through its CONFIG_SERVER_RETRY_* variable.
  - spring-retry and spring-boot-starter-aop are on the runtime classpath without explicit versions.
  - With fail-fast and an unreachable Config Server, property-source location fails with the client's fail-fast error (after the bounded retries at real startup).
  - Tests that start a Spring context no longer contact a Config Server.
  amended_validation_commands:
  - mvn -f source/pom.xml -Dtest=BootstrapConfigurationTest test
  - mvn -f source/pom.xml dependency:tree -Dincludes=org.springframework.retry,org.springframework.boot:spring-boot-starter-aop
  amended_release_gates:
  - CONFIG_SERVER_ENDPOINT confirmed in the deployment values of every environment and region, including both production regions and local runs, before release; otherwise pods stop at startup (external deployment configuration).
  - The Config Server named by CONFIG_SERVER_ENDPOINT is reachable from each region and stays available during a regional failover (external; the P0 priority assumes the worst case for this value).
  - The total retry time plus the client's 10-second connect timeout per attempt fits the startup probe budget (six attempts against an unreachable host can take about a minute; EG-004).
  amended_risks:
  - RISK-3A-015, RISK-3A-016 and RISK-3A-028 unchanged.
  - RISK-3A-017 withdrawn (bounded startup retry is now planned).
  - 'RISK-3A-033: Fail-fast does not let a pod start without the Config Server; startup in both regions, including standby pods scaled up for a failover, still depends on the Config Server that CONFIG_SERVER_ENDPOINT names.'
  amended_open_questions:
  - OQ-3A-007 closed (Spring Retry approved by the SME, AMEND-2026-12-01-004).
  - OQ-3A-008 withdrawn (request-timeout keys withdrawn).
  - 'OQ-3A-015 (platform_governance): record the spring-retry exception for Config client bootstrap retry in the approved-libraries governance (non-blocking).'
  amended_rollback_considerations:
  - Restore the default address and remove the fail-fast and retry settings and the two dependencies; or set CONFIG_SERVER_FAIL_FAST=false per environment.
  amended_required_by_change_ids: []
  targeted_implementation_discovery_required_after_amendment: false
```

Pre-amendment change record (version 1.0, retained for history; superseded where the amendment above differs):

```yaml
change:
  change_id: CHANGE-AA-007
  sme_amendment_ref: 'AMEND-2026-12-01-001 and AMEND-2026-12-01-004 (see SME Amendment: CHANGE-AA-007; authoritative)'
  disposition: planned
  plan_version: '1.1'
  finding_ids:
  - F-007
  primary_finding_id: F-007
  primary_control_id: APP-CONF-011
  related_control_ids:
  - APP-AA-002
  - APP-AA-013
  category: configuration_bootstrap
  severity_from_step2: critical
  assessment_domains:
  - application_code
  - application_configuration
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - availability
    - recovery
    - regional_failover
    failure_scenario: 'CFS-003: Config Server unreachable at pod startup or during a regional event.'
    target_architecture_element: TAE-005 Spring Cloud Config Server delivering runtime configuration including the SQL connection
    causal_mechanism: no fail-fast or retry plus a regional dev default for the server URI
    material_impact: Pods in the active or recovering region crash-loop without bounded retry while the Config Server is unavailable, or start against the wrong environment's configuration.
    non_resiliency_category: not_applicable
    classification_rationale: Repository bootstrap configuration demonstrates the gap under a credible startup and regional-recovery scenario.
  resiliency_related: true
  priority:
    value: P0
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    original_calculated_priority: P1
    original_rule_id: P1-RCV-006
    rule_id: P1-RCV-006
    secondary_rule_ids: []
    rationale: 'bootstrap.yml defaults spring.cloud.config.uri to a dev westus host and sets no fail-fast or retry. When the Config Server is unreachable at pod start (CFS-003) the client silently continues, connectionFactory then fails because db.url is server-delivered, and the pod restarts without bounded retry or a clear reason; a missing CONFIG_SERVER_ENDPOINT silently loads another environment''s configuration. Startup is fragile and recovery is delayed, but the evidence does not show that the application cannot start in an approved region when the endpoint is set: P1-RCV-006.'
    p0_elevation_evaluation: 'P0-AA-001 not established: startup succeeds when the Config Server is reachable. P0-AA-002 not established: the same artifact works in both regions when CONFIG_SERVER_ENDPOINT is set; deployment values are external (disabled domains). P0-AA-003 not established: the dev default applies only when the variable is missing, which the evidence does not show for any deployment. Other P0 rules: not applicable.'
    severity_used_as_sole_input: false
    calculated_priority: P1
    override_applied: true
    override_type: human_sme
    override_priority: P0
    override_reason: The application cannot start without the Config Server because the repository configures no database URL; any pod that starts while the Config Server is unreachable, including standby pods scaled up for a failover, stays in a crash loop until it returns, and a region missing CONFIG_SERVER_ENDPOINT silently loads the development West US configuration. The endpoint value is set outside the repository, so the SME prioritized the worst case (aligned with P0-AA-001 and P0-AA-003 under that assumption).
    override_decision_id: AMEND-2026-12-01-001
    override_approved_by: Human SME reviewer
    override_approved_at: '2026-12-01'
  implementation_wave: 1
  complexity: low
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-007-01
    - TGT-007-02
    - TGT-007-03
    - TGT-007-04
    - TGT-007-05
    approval_pending_target_ids: []
    withdrawn_target_ids: []
    targeted_discovery_target_ids: []
    amended_by: AMEND-2026-12-01-004
    pre_amendment_allowed_target_ids: [TGT-007-01, TGT-007-04, TGT-007-05]
    pre_amendment_targeted_discovery_target_ids: [TGT-007-02, TGT-007-03]
    rule: Step 4 implements only the allowed_target_ids above, using the SME amendment code for revised targets (DISC-3A-001 resolved by the SME).
  objective: Make a missing or unreachable Config Server a clear, immediate startup failure instead of a silent fallback to a dev regional host or a later crash, and keep the bootstrap timeouts configurable.
  existing_behavior:
    description: 'bootstrap.yml: spring.cloud.config.enabled true and uri ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus...}; no fail-fast, retry or request-timeout keys; spring-retry is not declared. Tests that start a Spring context also run the bootstrap Config Server client.'
    observed_behavior_step2: bootstrap.yml sets spring.cloud.config.enabled true and spring.cloud.config.uri ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}, so an unset environment variable silently points any region and environment at a dev westus Config Server. spring.cloud.config.fail-fast, retry and request timeout keys are not set (fail-fast defaults to false, FD-H-019), and spring-retry is not declared. The SQL connection (db.url, credentials) is delivered by the Config Server for non-local profiles; R2dbcConfig.connectionFactory parses db.url at bean creation.
    risk_statement_step2: When the Config Server is unreachable at pod start or during a regional event (CFS-003), the client continues without remote configuration, connectionFactory creation then fails because db.url is absent, and the pod exits and restarts without bounded retry or a clear fail-fast reason. If CONFIG_SERVER_ENDPOINT is missing in a target region, the pod loads configuration from the dev westus server instead of failing.
    required_behavior_step2: The Config Server location has no environment-specific default (a missing value fails fast), and bootstrap uses explicit fail-fast with bounded, configurable retry and per-attempt timeouts.
    validation_expectation_step2: A startup test with an unreachable Config Server shows bounded retries followed by a clear fail-fast error; a test without CONFIG_SERVER_ENDPOINT shows startup fails instead of using a default host.
    evidence_boundary_step2: Repository bootstrap configuration only. Config Server deployment and its regional placement are external. Effective request timeout defaults of config-client 4.1.1 are not verified (EG-011).
    evidence:
    - evidence_id: EV-F-007-01
      inventory_evidence_ref: EV-A-035
      evidence_origin: repository_owned
      repository_path: source/src/main/resources/bootstrap.yml
      symbol: 'name: ocrr-refund-qualification'
      source_language: yaml
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 058903eed2b93df0498bdb75eb0c6c81b4385290e775a8998f8abeaa3f7c046c
      source_file_sha256: 86d02c532aa0f41a67633cfd270d4a7d5c2227a31a671198ef9ada9de739354a
      original_line_range:
        start_line: 1
        end_line: 7
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "spring:\r\n  application:\r\n    name: ocrr-refund-qualification\r\n  cloud:\r\n    config:\r\n      enabled: true\r\n      uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}"
      line_numbers_authoritative: false
    - evidence_id: EV-F-007-02
      inventory_evidence_ref: EV-A-042
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
      symbol: connectionFactory
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: d5520b7013b9883617207c486e1229fe57b048823525464cfa3b62e18cb7cb45
      source_file_sha256: 4f0a91b82fc47615af0a82002e2b69b3dfa655d90be14b3e87abff61574a94d6
      original_line_range:
        start_line: 50
        end_line: 59
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @Bean\r\n    public ConnectionFactory connectionFactory() {\r\n        ConnectionFactoryOptions options = ConnectionFactoryOptions.parse(dbProperties.getUrl())\r\n                .mutate()\r\n                .option(ConnectionFactoryOptions.USER, dbProperties.getUsername())\r\n                .option(ConnectionFactoryOptions.PASSWORD, dbProperties.getPassword())\r\n                .option(Option.valueOf(\"tcpKeepAlive\"), true)\r\n                .option(Option.valueOf(\"sendStringParametersAsUnicode\"), false)\r\n                .build();\r\n        ConnectionFactory connectionFactory = ConnectionFactories.get(options);"
      line_numbers_authoritative: false
    - evidence_id: EV-F-007-03
      inventory_evidence_ref: EV-A-025
      evidence_origin: repository_owned
      repository_path: source/pom.xml
      symbol: spring-cloud-starter-config
      source_language: xml
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 30ec9710c0c95c7fd10c417816597a008c21da5955b5a3260687880922571cdc
      source_file_sha256: d777a95f01e8b64207063b14dff5197249808b7ccb658b3321888e469346aece
      original_line_range:
        start_line: 125
        end_line: 129
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "        <dependency>\r\n            <groupId>org.springframework.cloud</groupId>\r\n            <artifactId>spring-cloud-starter-config</artifactId>\r\n            <version>4.1.1</version>\r\n        </dependency>"
      line_numbers_authoritative: false
  proposed_behavior: bootstrap.yml takes the URI only from CONFIG_SERVER_ENDPOINT (no default), sets fail-fast from CONFIG_SERVER_FAIL_FAST (default true) and exposes request-connect-timeout and request-read-timeout as deployment values whose fallbacks are the Config client's own defaults (10000 ms and 185000 ms, the same in config-client 4.1.1, 4.2.1 and 4.3.0). A test-only bootstrap.yml disables the Config Server client for tests. Bounded retry (spring.cloud.config.retry.*) needs Spring Retry, which the approved-library governance does not list; that part is targeted discovery.
  what_this_solves: A pod in any region or environment can no longer start against the dev westus Config Server by accident, and an unreachable Config Server produces an immediate fail-fast error that names the cause instead of a later bean-creation failure.
  operating_scenario_impact: 'Approved target: active-standby on AKS with the same artifact in westus2 and westus. The deployment of each region must supply CONFIG_SERVER_ENDPOINT; a missing value now stops the pod instead of loading dev configuration. Config Server placement and availability per region are external.'
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: not_applicable
    effective_scope: not_applicable
    remediation_allowed: true
    source: The finding names no shared service (Step 2 dependency_context not_applicable); the change touches repository-owned code and configuration only.
  related_step2_items:
  - EG-011
  - CFG-SRC-001
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/pom.xml
  - source/src/main/resources/bootstrap.yml
  - source/src/test/java/com/safeway/ocrr/config/BootstrapConfigurationTest.java
  - source/src/test/resources/bootstrap.yml
  new_files:
  - source/src/test/java/com/safeway/ocrr/config/BootstrapConfigurationTest.java
  - source/src/test/resources/bootstrap.yml
  configuration_changes:
  - TGT-007-01
  - TGT-007-03
  - TGT-007-04
  dependency_changes:
  - TGT-007-02
  illustrative_code_blocks:
  - TGT-007-01
  - TGT-007-04
  - TGT-007-05
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-007-01
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, authoritative_code: 'SME Amendment: CHANGE-AA-007'}
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/bootstrap.yml
      symbol: spring.cloud.config.uri / fail-fast / request-connect-timeout / request-read-timeout
      target_state: existing_file
      anchor_evidence_id: EV-F-007-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-A-035
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 058903eed2b93df0498bdb75eb0c6c81b4385290e775a8998f8abeaa3f7c046c
      original_line_range:
        start_line: 1
        end_line: 7
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-007-01
      original_source_excerpt: "spring:\r\n  application:\r\n    name: ocrr-refund-qualification\r\n  cloud:\r\n    config:\r\n      enabled: true\r\n      uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/main/resources/bootstrap.yml
      target_symbol: spring.cloud.config.uri / fail-fast / request-connect-timeout / request-read-timeout
      replaces_or_updates_evidence_ids:
      - EV-F-007-01
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        spring:
          application:
            name: ocrr-refund-qualification
          cloud:
            config:
              enabled: true
              # No built-in address: a deployment without CONFIG_SERVER_ENDPOINT fails at startup instead of
              # loading another environment's configuration.
              uri: ${CONFIG_SERVER_ENDPOINT}
              # Stop at startup with a clear error when the Config Server cannot be reached.
              fail-fast: ${CONFIG_SERVER_FAIL_FAST:true}
              # Milliseconds. The fallbacks are the Config client's own defaults, so nothing changes until a deployment sets a value.
              request-connect-timeout: ${CONFIG_SERVER_REQUEST_CONNECT_TIMEOUT:10000}
              request-read-timeout: ${CONFIG_SERVER_REQUEST_READ_TIMEOUT:185000}
          webflux:
            base-path: ${APP_CONTEXT_PATH:/}
        server:
          port: ${SERVER_PORT:8080}
      narrative_explanation: Whole file shown; only the uri default is removed and the fail-fast and request-timeout keys are new. The timeout fallbacks restate the client defaults because the client binds these keys to int, so an empty value would stop startup; a deployment either leaves the variables unset or sets milliseconds. These bootstrap keys are repository-owned (bootstrap.yml configures the client itself), so the change is effective without any Config Server change.
      discovery_required_reason: null
      unresolved_inputs:
      - CONFIG_SERVER_ENDPOINT present in the deployment values of every environment (external)
      - Values of CONFIG_SERVER_REQUEST_CONNECT_TIMEOUT and CONFIG_SERVER_REQUEST_READ_TIMEOUT (unset keeps the client defaults)
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - CONFIG_SERVER_ENDPOINT present in the deployment values of every environment (external)
      - Values of CONFIG_SERVER_REQUEST_CONNECT_TIMEOUT and CONFIG_SERVER_REQUEST_READ_TIMEOUT (unset keeps the client defaults)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-007-05
    blocked_by: []
    release_gate: null
  - target_id: TGT-007-02
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised_discovery_resolved, implementation_allowed_after_amendment: true, discovery_resolved: DISC-3A-001, authoritative_code: 'SME Amendment: CHANGE-AA-007'}
    target_kind: build
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/pom.xml
      symbol: spring-retry and spring-boot-starter-aop dependencies
      target_state: existing_file
      anchor_evidence_id: EV-F-007-03
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-A-025
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 30ec9710c0c95c7fd10c417816597a008c21da5955b5a3260687880922571cdc
      original_line_range:
        start_line: 125
        end_line: 129
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-007-03
      original_source_excerpt: "        <dependency>\r\n            <groupId>org.springframework.cloud</groupId>\r\n            <artifactId>spring-cloud-starter-config</artifactId>\r\n            <version>4.1.1</version>\r\n        </dependency>"
    proposed_implementation:
      illustrative_code_status: targeted_discovery_required
      source_language: xml
      target_repository_path: source/pom.xml
      target_symbol: spring-retry and spring-boot-starter-aop dependencies
      replaces_or_updates_evidence_ids:
      - EV-F-007-03
      label: Illustrative proposal only.
      illustrative_code: null
      narrative_explanation: Spring Cloud Config client retries bootstrap property-source location only when Spring Retry and AOP are on the classpath; with them, spring.cloud.config.retry.* bounds the attempts and intervals.
      discovery_required_reason: grounding/governance/approved-libraries.yml (lifecycle_status approved) lists resilience4j as the approved retry library and prohibits unapproved substitution, while the Spring Cloud Config client supports bootstrap retry only through Spring Retry. Adding Spring Retry is a platform-governance library decision that this plan must not make.
      unresolved_inputs:
      - Platform-governance decision to approve Spring Retry (and spring-boot-starter-aop) for Config client bootstrap retry
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: DISC-3A-001
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - platform_governance
        approval_reason: approved-libraries.yml approves resilience4j for retry and prohibits unapproved substitution; the Config client supports bootstrap retry only through Spring Retry, so the library decision and the retry values must come from platform governance.
      implementation_allowed: false
      unresolved_inputs:
      - Platform-governance decision to approve Spring Retry (and spring-boot-starter-aop) for Config client bootstrap retry
    library_resolution:
      capability: retry
      approved_library: not_selected
      approval_source: not_available
      approval_status: not_approved
      repository_availability: dependency_change_required
      version_source: parent_pom
      dependency_change_required: true
      unresolved_inputs:
      - Platform-governance approval of Spring Retry (with spring-boot-starter-aop) as the Spring Cloud Config client bootstrap retry mechanism; approved-libraries.yml approves resilience4j for retry and the Config client supports only Spring Retry
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids: []
    blocked_by:
    - DISC-3A-001
    release_gate: null
  - target_id: TGT-007-03
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised_discovery_resolved, implementation_allowed_after_amendment: true, discovery_resolved: DISC-3A-001, authoritative_code: 'SME Amendment: CHANGE-AA-007 (retry block of TGT-007-01)'}
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/bootstrap.yml
      symbol: spring.cloud.config.retry.*
      target_state: existing_file
      anchor_evidence_id: EV-F-007-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-A-035
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 058903eed2b93df0498bdb75eb0c6c81b4385290e775a8998f8abeaa3f7c046c
      original_line_range:
        start_line: 1
        end_line: 7
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-007-01
      original_source_excerpt: "spring:\r\n  application:\r\n    name: ocrr-refund-qualification\r\n  cloud:\r\n    config:\r\n      enabled: true\r\n      uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}"
    proposed_implementation:
      illustrative_code_status: targeted_discovery_required
      source_language: yaml
      target_repository_path: source/src/main/resources/bootstrap.yml
      target_symbol: spring.cloud.config.retry.*
      replaces_or_updates_evidence_ids:
      - EV-F-007-01
      label: Illustrative proposal only.
      illustrative_code: null
      narrative_explanation: Bounded bootstrap retry (initial interval, multiplier, maximum interval and attempts) as deployment values, active only together with Spring Retry.
      discovery_required_reason: The retry keys have no effect without the Spring Retry dependency (TGT-007-02), whose approval is a pending platform-governance decision; the retry attempts and intervals also have no approved values.
      unresolved_inputs:
      - Spring Retry approval (DISC-3A-001)
      - Approved retry attempts and intervals for Config client bootstrap
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: DISC-3A-001
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - platform_governance
        approval_reason: approved-libraries.yml approves resilience4j for retry and prohibits unapproved substitution; the Config client supports bootstrap retry only through Spring Retry, so the library decision and the retry values must come from platform governance.
      implementation_allowed: false
      unresolved_inputs:
      - Spring Retry approval (DISC-3A-001)
      - Approved retry attempts and intervals for Config client bootstrap
    library_resolution:
      capability: retry
      approved_library: not_selected
      approval_source: not_available
      approval_status: not_approved
      repository_availability: dependency_change_required
      version_source: parent_pom
      dependency_change_required: true
      unresolved_inputs:
      - Platform-governance approval of Spring Retry (with spring-boot-starter-aop) as the Spring Cloud Config client bootstrap retry mechanism; approved-libraries.yml approves resilience4j for retry and the Config client supports only Spring Retry
    depends_on_target_ids:
    - TGT-007-02
    - TGT-007-01
    validates_target_ids: []
    validated_by_test_target_ids: []
    blocked_by:
    - DISC-3A-001
    - target:TGT-007-02
    release_gate: null
  - target_id: TGT-007-04
    target_kind: test_configuration
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/resources/bootstrap.yml
      symbol: spring.cloud.config.enabled (tests)
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/test/resources/bootstrap.yml
      target_symbol: spring.cloud.config.enabled (tests)
      replaces_or_updates_evidence_ids:
      - EV-F-007-01
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        # Test classpath copy of bootstrap.yml: Spring contexts started by tests never contact a Config Server.
        spring:
          application:
            name: ocrr-refund-qualification
          cloud:
            config:
              enabled: false
      narrative_explanation: The test resource shadows the production bootstrap.yml on the test classpath, so context-starting tests neither need CONFIG_SERVER_ENDPOINT nor stop on fail-fast; production startup is unaffected.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-007-05
    blocked_by: []
    release_gate: null
  - target_id: TGT-007-05
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: revised, implementation_allowed_after_amendment: true, priority_after_amendment: P0, authoritative_code: 'SME Amendment: CHANGE-AA-007'}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/config/BootstrapConfigurationTest.java
      symbol: BootstrapConfigurationTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/config/BootstrapConfigurationTest.java
      target_symbol: BootstrapConfigurationTest
      replaces_or_updates_evidence_ids:
      - EV-F-007-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import org.junit.jupiter.api.Test;
        import org.springframework.boot.context.properties.bind.Bindable;
        import org.springframework.boot.context.properties.bind.Binder;
        import org.springframework.boot.env.YamlPropertySourceLoader;
        import org.springframework.cloud.config.client.ConfigClientProperties;
        import org.springframework.cloud.config.client.ConfigServicePropertySourceLocator;
        import org.springframework.core.env.MapPropertySource;
        import org.springframework.core.env.MutablePropertySources;
        import org.springframework.core.env.StandardEnvironment;
        import org.springframework.core.io.FileSystemResource;

        import java.io.IOException;
        import java.net.ServerSocket;
        import java.util.HashMap;
        import java.util.Map;

        import static org.assertj.core.api.Assertions.assertThat;
        import static org.junit.jupiter.api.Assertions.assertThrows;

        class BootstrapConfigurationTest {

            /** The production bootstrap.yml, read from the source tree because the test classpath has its own copy. */
            private static StandardEnvironment environment(Map<String, Object> deploymentValues) throws IOException {
                StandardEnvironment environment = new StandardEnvironment();
                MutablePropertySources sources = environment.getPropertySources();
                sources.remove(StandardEnvironment.SYSTEM_ENVIRONMENT_PROPERTY_SOURCE_NAME);
                sources.remove(StandardEnvironment.SYSTEM_PROPERTIES_PROPERTY_SOURCE_NAME);
                sources.addFirst(new MapPropertySource("deployment", new HashMap<>(deploymentValues)));
                new YamlPropertySourceLoader().load("bootstrap", new FileSystemResource("src/main/resources/bootstrap.yml"))
                        .forEach(sources::addLast);
                return environment;
            }

            private static ConfigClientProperties bind(StandardEnvironment environment) {
                ConfigClientProperties properties = new ConfigClientProperties(environment);
                Binder.get(environment).bind("spring.cloud.config", Bindable.ofInstance(properties));
                return properties;
            }

            @Test
            void configServerAddressHasNoBuiltInDefault() throws IOException {
                StandardEnvironment environment = environment(Map.of());
                assertThrows(IllegalArgumentException.class, () -> environment.getProperty("spring.cloud.config.uri"));
            }

            @Test
            void missingConfigServerAddressStopsStartupThroughFailFast() throws IOException {
                StandardEnvironment environment = environment(Map.of());
                ConfigClientProperties properties = bind(environment);
                // Binding keeps the unresolved placeholder as text; fail-fast turns the unusable address into a startup error.
                assertThat(properties.getUri()).containsExactly("${CONFIG_SERVER_ENDPOINT}");

                IllegalStateException error = assertThrows(IllegalStateException.class,
                        () -> new ConfigServicePropertySourceLocator(properties).locate(environment));
                assertThat(error.getMessage()).contains("fail fast");
            }

            @Test
            void configServerAddressComesFromTheDeployment() throws IOException {
                StandardEnvironment environment = environment(Map.of("CONFIG_SERVER_ENDPOINT", "https://config.example.test/"));
                assertThat(environment.getProperty("spring.cloud.config.uri")).isEqualTo("https://config.example.test/");
            }

            @Test
            void failFastIsOnUnlessTheDeploymentTurnsItOff() throws IOException {
                assertThat(environment(Map.of()).getProperty("spring.cloud.config.fail-fast")).isEqualTo("true");
                assertThat(environment(Map.of("CONFIG_SERVER_FAIL_FAST", "false")).getProperty("spring.cloud.config.fail-fast")).isEqualTo("false");
            }

            @Test
            void unsetRequestTimeoutsKeepTheClientDefaults() throws IOException {
                ConfigClientProperties defaults = new ConfigClientProperties(new StandardEnvironment());
                ConfigClientProperties bound = bind(environment(Map.of("CONFIG_SERVER_ENDPOINT", "https://config.example.test/")));

                assertThat(bound.isFailFast()).isTrue();
                assertThat(bound.getRequestConnectTimeout()).isEqualTo(defaults.getRequestConnectTimeout());
                assertThat(bound.getRequestReadTimeout()).isEqualTo(defaults.getRequestReadTimeout());
            }

            @Test
            void unreachableConfigServerFailsFastWithTheClientError() throws IOException {
                int closedPort;
                try (ServerSocket socket = new ServerSocket(0)) {
                    closedPort = socket.getLocalPort();
                }
                StandardEnvironment environment = environment(Map.of("CONFIG_SERVER_ENDPOINT", "http://127.0.0.1:" + closedPort));
                ConfigServicePropertySourceLocator locator = new ConfigServicePropertySourceLocator(bind(environment));

                IllegalStateException error = assertThrows(IllegalStateException.class, () -> locator.locate(environment));
                assertThat(error.getMessage()).contains("fail fast");
            }
        }
      narrative_explanation: 'Reads the production bootstrap.yml from the source tree (the test classpath copy disables the client): the address has no default and a missing address stops startup through fail-fast, fail-fast is on by default, unset timeouts keep the client defaults, and an unreachable server fails immediately with the client''s fail-fast error.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-007-01
    - TGT-007-04
    validates_target_ids:
    - TGT-007-01
    - TGT-007-04
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-007-05
    test_symbol: BootstrapConfigurationTest
    validates_target_ids:
    - TGT-007-01
    - TGT-007-04
    priority: P1
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - 'With CONFIG_SERVER_ENDPOINT unset, no built-in host is used: the address stays an unresolved placeholder and, with fail-fast on (the default), startup stops with the Config client''s fail-fast error.'
  - With CONFIG_SERVER_ENDPOINT set, spring.cloud.config.uri equals that value.
  - fail-fast resolves to true unless CONFIG_SERVER_FAIL_FAST is false.
  - Unset request timeout variables keep the Config client defaults.
  - With fail-fast and an unreachable Config Server, property-source location fails immediately with the client's fail-fast error.
  - Tests that start a Spring context no longer contact a Config Server.
  validation_commands:
  - mvn -f source/pom.xml -Dtest=BootstrapConfigurationTest test
  risks:
  - Every deployment and every developer run must now set CONFIG_SERVER_ENDPOINT; deployment values live in external Helm or Actionsfile parameters (disabled domains) and must be confirmed before release.
  - Local runs that relied on reaching the dev Config Server by default, or that started without it, now need CONFIG_SERVER_ENDPOINT and, when the server is unreachable, CONFIG_SERVER_FAIL_FAST=false.
  - With CONFIG_SERVER_FAIL_FAST=false and no CONFIG_SERVER_ENDPOINT the client continues without remote configuration (the placeholder stays unresolved); non-local profiles then stop at connectionFactory because db.url is server-delivered, so fail-fast should stay on outside local development.
  - Without the retry decision, a short Config Server outage during pod start fails the pod immediately; Kubernetes restarts it with its own backoff.
  compatibility_considerations:
  - spring.application.name, spring.cloud.config.enabled, spring.webflux.base-path and server.port keep their current values.
  rollback_considerations:
  - Restore the previous bootstrap.yml; or set CONFIG_SERVER_FAIL_FAST=false per environment.
  depends_on_change_ids: []
  required_by_change_ids: []
  pre_amendment_required_by_change_ids:
  - CHANGE-AA-008
  release_gates:
  - CONFIG_SERVER_ENDPOINT confirmed in the deployment values of every environment and region before release (external deployment configuration).
  approval_summary:
  - register_id: DISC-3A-001
    kind: discovery
    required_approvers:
    - platform_governance
    status: not_available
    target_ids:
    - TGT-007-02
    - TGT-007-03
  open_questions:
  - id: OQ-3A-007
    question: Approve Spring Retry (with spring-boot-starter-aop) for Spring Cloud Config client bootstrap retry, and the retry attempts and intervals (targets TGT-007-02 and TGT-007-03)?
    owner: platform_governance
  - id: OQ-3A-008
    question: Values of CONFIG_SERVER_REQUEST_CONNECT_TIMEOUT and CONFIG_SERVER_REQUEST_READ_TIMEOUT per environment (unset keeps the client defaults).
    owner: platform_owner
  targeted_implementation_discovery_required: true
  targeted_discovery_scope: target_level_only
```

### CHANGE-AA-008: Add executable proof of the database failure behavior: a Docker-free context test that starts with Azure SQL unreachable and checks liveness against the bounded database check, and, after license approval, a SQL Server container suite that kills pooled sessions and freezes the database to prove pool recovery and bounded, self-recovering health without a restart.

* **Disposition: rejected by Human SME (AMEND-2026-12-01-003); implementation_status not_approved. No target of this change may be implemented; it appears in no priority, wave or Step 4 selector index.** Approval APR-3A-003 is withdrawn with it.
* Finding `F-008` (resiliency, severity critical), primary control `APP-AA-018`; priority **P2** under `P2-ASSURE-001` (retained for history, not scheduled); wave none (was 2); complexity high.
* Allowed now: none (pre-amendment: TGT-008-05). Approval pending: none (pre-amendment: TGT-008-01, TGT-008-02, TGT-008-03, TGT-008-04). Targeted discovery: none.
* Depends on: CHANGE-AA-001, CHANGE-AA-006, CHANGE-AA-007 (historical). Required by: none.

```yaml
sme_amendment:
  change_id: CHANGE-AA-008
  amendment_ids: [AMEND-2026-12-01-003]
  disposition: rejected
  implementation_status: not_approved
  implementation_allowed_after_amendment: false
  allowed_target_ids: []
  rejected_target_ids: [TGT-008-01, TGT-008-02, TGT-008-03, TGT-008-04, TGT-008-05]
  withdrawn_approvals: [APR-3A-003]
  withdrawn_open_questions: [OQ-3A-009]
  withdrawn_release_gates: all release gates of this change
  step2_finding_status_changed: false
  controls_remaining_non_compliant: [APP-AA-018, SQL-008, SQL-014, SQL-016, SQL-020, AKS-ISTIO-018, APP-SUPPLY-001]
  approved_by: Human SME reviewer
  approved_at: '2026-12-01'
```

Pre-amendment change record (version 1.0, retained for history; not approved for implementation):

```yaml
change:
  change_id: CHANGE-AA-008
  disposition: rejected
  implementation_status_after_amendment: not_approved
  implementation_allowed_after_amendment: false
  sme_amendment_ref: AMEND-2026-12-01-003
  plan_version: '1.1'
  finding_ids:
  - F-008
  primary_finding_id: F-008
  primary_control_id: APP-AA-018
  related_control_ids:
  - SQL-008
  - SQL-014
  - SQL-016
  - SQL-020
  - AKS-ISTIO-018
  - APP-SUPPLY-001
  category: failure_verification
  severity_from_step2: critical
  assessment_domains:
  - application_code
  finding_classification:
    type: resiliency
    qualification_status: qualified
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    resiliency_domains:
    - fault_tolerance
    - recovery
    - regional_failover
    - traffic_eligibility
    failure_scenario: 'CFS-001, CFS-002, CFS-003 and CFS-004: database failover, database slowness, Config Server loss and pod termination.'
    target_architecture_element: TAE-002, TAE-003, TAE-005 and TAE-006
    causal_mechanism: absence of tests for the specific failure behaviors recorded in F-001 and F-004 to F-007
    material_impact: Failover, recovery and traffic-eligibility behavior cannot be verified before release.
    non_resiliency_category: not_applicable
    classification_rationale: Testing findings inherit the class of the failure behavior they leave unverified; the unverified behaviors are resiliency findings.
  resiliency_related: true
  priority:
    value: P2
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P2-ASSURE-001
    secondary_rule_ids: []
    rationale: 'Standalone missing-test finding: no test covers deadline expiry, retry execution, health bounds, pool recovery, startup with dependencies unavailable or the driver and pool behavior across upgrades. The runtime defects are recorded separately (F-001, F-004 to F-007) and their behavior tests sit in those changes at their own priority; the shared failure harness itself does not create the failure, so it is P2-ASSURE-001 (it can still be a release gate).'
    p0_elevation_evaluation: 'Not elevated: policy section 6.2 forbids P0/P1 for a standalone missing-test finding.'
    severity_used_as_sole_input: false
    calculated_priority: P2
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 2
  complexity: high
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-008-05
    approval_pending_target_ids:
    - TGT-008-01
    - TGT-008-02
    - TGT-008-03
    - TGT-008-04
    targeted_discovery_target_ids: []
    rule: Step 4 implements only targets whose change_boundary.implementation_allowed is true; gated and discovery targets wait for their approval or decision record.
  objective: Prove in the build that the service starts and keeps liveness while Azure SQL is unreachable and, once approved, that pooled connections and the health check recover from real database failures without a restart.
  existing_behavior:
    description: Six unit-test classes with mocked collaborators; no @SpringBootTest, no R2DBC slice and no Testcontainers test; no test of health, probe groups, pool recovery, startup without dependencies or shutdown. Two classes use JUnit 4 without a vintage engine.
    observed_behavior_step2: The six test classes (89 test methods) are unit tests with mocked collaborators. QualificationUtilsTest only asserts that getDefaultRetry() is not null and checks three classification inputs; RefundQualificationServiceTest checks error propagation without exercising the 5s timeout; CustomerCohortServiceTest asserts the default cohort for mocked errors. No @SpringBootTest, @DataR2dbcTest or Testcontainers test exists (count 0), and no test covers the health indicator, probe groups, pool recovery, startup with the database or Config Server unavailable, or graceful shutdown. Two classes use JUnit 4 without a vintage engine (execution unverified, UNC-011).
    risk_statement_step2: The behaviors in F-001 and F-004 to F-007, and any change made to fix them, cannot be shown to work under database failover, slowness or Config Server loss, and Boot BOM or pinned r2dbc upgrades can change pool and driver behavior without detection.
    required_behavior_step2: Automated tests cover deadline expiry, retry execution and classification, health indicator bounds, pool recovery after broken connections, startup with dependencies unavailable and graceful shutdown on the reactive stack.
    validation_expectation_step2: The listed tests run in the standard build and fail when the corresponding behavior regresses.
    evidence_boundary_step2: Testing only. Platform topology is simulated, not provisioned.
    evidence:
    - evidence_id: EV-F-008-01
      inventory_evidence_ref: EV-B-068
      evidence_origin: repository_owned
      repository_path: source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
      symbol: testGetDefaultRetry
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 691340a814387bd6b24bd4edfc9c23a0f043d0d563f1caa6e5997010e4666adc
      source_file_sha256: e38ef674c405c480908acf1e84f0135f09051ae61da885bd394e0908eb58370c
      original_line_range:
        start_line: 13
        end_line: 37
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "class QualificationUtilsTest {\r\n\r\n    @Test\r\n    void testIsTransientError_socketException() {\r\n        Throwable t = new java.net.SocketException(\"Connection reset\");\r\n        assertTrue(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testIsTransientError_authenticationFailure() {\r\n        Throwable t = new RuntimeException(\"login failed\");\r\n        assertFalse(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testIsTransientError_otherError() {\r\n        Throwable t = new RuntimeException(\"some other error\");\r\n        assertFalse(QualificationUtils.isTransientError(t));\r\n    }\r\n\r\n    @Test\r\n    void testGetDefaultRetry() {\r\n        Retry retry = QualificationUtils.getDefaultRetry();\r\n        assertNotNull(retry);\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-008-02
      inventory_evidence_ref: EV-B-065
      evidence_origin: repository_owned
      repository_path: source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java
      symbol: testMonoZipError
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 7872d41f10b3a1a3fd8809ed3e53170de8c58942524497e0d2e3bd9df9905585
      source_file_sha256: bd0c06c7aff5f58c07538ce3ad2b9071072bb80540685af9bc2658d9d13d6088
      original_line_range:
        start_line: 80
        end_line: 89
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @Test\r\n    void testMonoZipError() {\r\n        when(cohortService.getCustomerCohort(anyString(), anyString(), anyString())).thenReturn(Mono.error(new RuntimeException(\"fail\")));\r\n        when(channelConfigService.getChannelConfigurationByChannel(anyString())).thenReturn(reactor.core.publisher.Flux.fromIterable(channels));\r\n        when(policyConfigService.getAllPolicy()).thenReturn(reactor.core.publisher.Flux.fromIterable(policies));\r\n\r\n        StepVerifier.create(service.getRefundQualification(request))\r\n                .expectErrorMatches(e -> e instanceof RuntimeException && e.getMessage().contains(\"fail\"))\r\n                .verify();\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-008-03
      inventory_evidence_ref: EV-B-063
      evidence_origin: repository_owned
      repository_path: source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java
      symbol: TimeoutException
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 2076b825ff847fa6b2a4b98126e7b8a4a678bf072f43f191de19015587c08f7b
      source_file_sha256: e2304a1f5b091fd6eff176531e378266ee8470e436c6a731e4543209dfe22b90
      original_line_range:
        start_line: 59
        end_line: 84
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @Test\r\n    public void testGetCustomerCohort_Timeout() {\r\n        String requestId = \"req123\";\r\n        String source = \"testSource\";\r\n        String uuid = \"uuidTimeout\";\r\n        Mockito.when(cohortRepository.findByCustomerUuid(uuid))\r\n                .thenReturn(Mono.error(new TimeoutException(\"Timeout\")));\r\n        StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))\r\n                .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && \"Low\".equals(resp.getCustomer().getCustomerCohort()))\r\n                .expectComplete()\r\n                .verify();\r\n    }\r\n\r\n    @Test\r\n    public void testGetCustomerCohort_OtherError() {\r\n        String requestId = \"req123\";\r\n        String source = \"testSource\";\r\n        String uuid = \"uuidError\";\r\n        RuntimeException runtimeException = new RuntimeException(\"DB error\");\r\n        Mockito.when(cohortRepository.findByCustomerUuid(uuid))\r\n                .thenReturn(Mono.error(runtimeException));\r\n        StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))\r\n                .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && \"Low\".equals(resp.getCustomer().getCustomerCohort()))\r\n                .expectComplete()\r\n                .verify();\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-008-04
      inventory_evidence_ref: EV-B-061
      evidence_origin: repository_owned
      repository_path: source/src/test/java/com/safeway/ocrr/controller/CustomerCohortControllerTest.java
      symbol: '@WebFluxTest'
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 60d62242acc8d1b7de426297b398128b6e0454fe77afeb387a19aa89d8d7c273
      source_file_sha256: 2a4fb1629145703b4fcd81cf3c1d98308116b10afa8f7c649fbb1fdc3e22c1fe
      original_line_range:
        start_line: 17
        end_line: 27
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "@WebFluxTest(CustomerCohortController.class)\r\n@RunWith(MockitoJUnitRunner.class)\r\npublic class CustomerCohortControllerTest {\r\n    @Autowired\r\n    private WebTestClient webTestClient;\r\n\r\n    @Mock\r\n    private CustomerCohortService customerCohortService;\r\n\r\n    @InjectMocks\r\n    private CustomerCohortController customerCohortController;"
      line_numbers_authoritative: false
  proposed_behavior: 'Allowed now: StartupWithoutDatabaseTest starts the full application against a closed database port (Config Server disabled by the test bootstrap.yml) and checks that liveness is UP and aggregate health is DOWN within the configured bound. After approval APR-3A-003: Testcontainers SQL Server (with the JDBC driver its readiness wait needs) runs DatabaseFailoverContainerTest, which kills the application''s pooled sessions and expects the next cohort read to return the stored cohort, and pauses the container to expect DOWN within the bound and UP again after unpausing, without a restart. Container tests skip when Docker is unavailable.'
  what_this_solves: The failure behaviors fixed by the health, deadline, classification, pool-validation and bootstrap changes become regression-tested, including after Spring Boot BOM or pinned r2dbc upgrades.
  operating_scenario_impact: Simulates the failure modes of the approved active-standby target (database failover, database stall, startup without dependencies) inside the build; failover-group topology itself is not provisioned (Step 2 boundary).
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: azure-sql
    effective_scope: in_scope
    step2_scope_record: in_scope (Step 2 finding dependency_context)
    remediation_allowed: true
    source: Step 1 shared_service_scope_resolution preserved in the Step 2 review and the finding dependency_context
  related_step2_items:
  - EG-007
  - EG-011
  - OBS-005
  controls_not_remediated_by_this_change:
  - control_id: APP-AA-017
    reason: 'not_assessed (EG-003, EG-004): graceful-shutdown keys are server-delivered and termination settings external; no shutdown test is planned against unknown effective values.'
  - control_id: JVM-016
    reason: not_assessed (EG-003, EG-004).
  - control_id: AKS-ISTIO-012
    reason: not_assessed (EG-003, EG-004).
  affected_files:
  - source/pom.xml
  - source/src/test/java/com/safeway/ocrr/DatabaseFailoverContainerTest.java
  - source/src/test/java/com/safeway/ocrr/StartupWithoutDatabaseTest.java
  - source/src/test/java/com/safeway/ocrr/support/AzureSqlContainerSupport.java
  - source/src/test/resources/container-license-acceptance.txt
  new_files:
  - source/src/test/java/com/safeway/ocrr/DatabaseFailoverContainerTest.java
  - source/src/test/java/com/safeway/ocrr/StartupWithoutDatabaseTest.java
  - source/src/test/java/com/safeway/ocrr/support/AzureSqlContainerSupport.java
  - source/src/test/resources/container-license-acceptance.txt
  configuration_changes:
  - TGT-008-02
  dependency_changes:
  - TGT-008-01
  illustrative_code_blocks:
  - TGT-008-01
  - TGT-008-02
  - TGT-008-03
  - TGT-008-04
  - TGT-008-05
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-008-01
    target_kind: build
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/pom.xml
      symbol: testcontainers mssqlserver, junit-jupiter and mssql-jdbc test dependencies
      target_state: existing_file
      anchor_evidence_id: EV-A-017
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-A-017
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 85
        end_line: 89
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-A-017 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: xml
      target_repository_path: source/pom.xml
      target_symbol: testcontainers mssqlserver, junit-jupiter and mssql-jdbc test dependencies
      replaces_or_updates_evidence_ids:
      - EV-F-008-04
      label: Illustrative proposal only.
      illustrative_code: |
        <!-- Illustrative proposal only. -->
        <!-- Added to <dependencies>; versions come from the spring-boot-starter-parent dependency management. -->
                <dependency>
                    <groupId>org.testcontainers</groupId>
                    <artifactId>mssqlserver</artifactId>
                    <scope>test</scope>
                </dependency>
                <dependency>
                    <groupId>org.testcontainers</groupId>
                    <artifactId>junit-jupiter</artifactId>
                    <scope>test</scope>
                </dependency>
                <dependency>
                    <!-- The SQL Server container checks readiness over JDBC; the application itself keeps using R2DBC. -->
                    <groupId>com.microsoft.sqlserver</groupId>
                    <artifactId>mssql-jdbc</artifactId>
                    <scope>test</scope>
                </dependency>
      narrative_explanation: Adds the approved integration-testing library (Testcontainers) with versions managed by the Spring Boot parent, plus the JDBC driver the SQL Server container uses for its startup check. Test scope only.
      discovery_required_reason: null
      unresolved_inputs:
      - License acceptance for the SQL Server container image and Docker in the build environment (APR-3A-003)
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-003
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - platform_owner_and_legal
        approval_reason: The Testcontainers SQL Server module starts the Microsoft SQL Server image only after its license is accepted in the repository; accepting a third-party license and running Docker in the external build environment are owner decisions.
      implementation_allowed: false
      unresolved_inputs:
      - License acceptance for the SQL Server container image and Docker in the build environment (APR-3A-003)
    library_resolution:
      capability: integration_testing
      approved_library: testcontainers
      approval_source: approved_libraries_governance
      approval_status: approved
      repository_availability: dependency_change_required
      version_source: parent_pom
      dependency_change_required: true
      unresolved_inputs:
      - SQL Server container image license acceptance (approval APR-3A-003)
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids: []
    blocked_by:
    - APR-3A-003
    release_gate: null
  - target_id: TGT-008-02
    target_kind: test_configuration
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/resources/container-license-acceptance.txt
      symbol: container-license-acceptance.txt
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: text
      target_repository_path: source/src/test/resources/container-license-acceptance.txt
      target_symbol: container-license-acceptance.txt
      replaces_or_updates_evidence_ids:
      - EV-F-008-04
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        mcr.microsoft.com/mssql/server:2022-latest
      narrative_explanation: Testcontainers starts the SQL Server image only when a line of this file names the image, which records the license acceptance. The image and tag are part of the approval.
      discovery_required_reason: null
      unresolved_inputs:
      - Approved SQL Server image and tag (2022-latest is the proposal)
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-003
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - platform_owner_and_legal
        approval_reason: The Testcontainers SQL Server module starts the Microsoft SQL Server image only after its license is accepted in the repository; accepting a third-party license and running Docker in the external build environment are owner decisions.
      implementation_allowed: false
      unresolved_inputs:
      - Approved SQL Server image and tag (2022-latest is the proposal)
    library_resolution:
      capability: integration_testing
      approved_library: testcontainers
      approval_source: approved_libraries_governance
      approval_status: approved
      repository_availability: dependency_change_required
      version_source: parent_pom
      dependency_change_required: true
      unresolved_inputs:
      - SQL Server container image license acceptance (approval APR-3A-003)
    depends_on_target_ids:
    - TGT-008-01
    validates_target_ids: []
    validated_by_test_target_ids: []
    blocked_by:
    - APR-3A-003
    - target:TGT-008-01
    release_gate: null
  - target_id: TGT-008-03
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/support/AzureSqlContainerSupport.java
      symbol: AzureSqlContainerSupport
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/support/AzureSqlContainerSupport.java
      target_symbol: AzureSqlContainerSupport
      replaces_or_updates_evidence_ids:
      - EV-F-008-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.support;

        import io.r2dbc.spi.Connection;
        import io.r2dbc.spi.ConnectionFactories;
        import io.r2dbc.spi.ConnectionFactory;
        import io.r2dbc.spi.ConnectionFactoryOptions;
        import io.r2dbc.spi.Result;
        import org.springframework.test.context.DynamicPropertyRegistry;
        import org.springframework.test.context.DynamicPropertySource;
        import org.testcontainers.containers.MSSQLServerContainer;
        import org.testcontainers.junit.jupiter.Container;
        import org.testcontainers.junit.jupiter.Testcontainers;
        import org.testcontainers.utility.DockerImageName;
        import reactor.core.publisher.Flux;
        import reactor.core.publisher.Mono;

        /** One SQL Server container for the failure tests; skipped when Docker is not available. */
        @Testcontainers(disabledWithoutDocker = true)
        public abstract class AzureSqlContainerSupport {

            @Container
            protected static final MSSQLServerContainer<?> SQL_SERVER =
                    new MSSQLServerContainer<>(DockerImageName.parse("mcr.microsoft.com/mssql/server:2022-latest"));

            protected static final String COHORT_TABLE_DDL = """
                    IF OBJECT_ID('dbo.household_profile_summary') IS NULL
                    CREATE TABLE dbo.household_profile_summary (
                        household_id BIGINT PRIMARY KEY,
                        customer_uuid NVARCHAR(64) NOT NULL,
                        policy_group NVARCHAR(64),
                        loyalty_tier NVARCHAR(64),
                        risk_tier NVARCHAR(64),
                        total_spend_2yr DECIMAL(18, 2),
                        refund_rate_2yr DECIMAL(9, 4),
                        request_rate_2yr DECIMAL(9, 4),
                        dw_last_update_ts DATETIME2)
                    """;

            protected static String r2dbcUrl() {
                return "r2dbc:sqlserver://" + SQL_SERVER.getHost() + ":" + SQL_SERVER.getMappedPort(MSSQLServerContainer.MS_SQL_SERVER_PORT) + "/master";
            }

            @DynamicPropertySource
            static void databaseProperties(DynamicPropertyRegistry registry) {
                registry.add("db.url", AzureSqlContainerSupport::r2dbcUrl);
                registry.add("db.username", SQL_SERVER::getUsername);
                registry.add("db.password", SQL_SERVER::getPassword);
            }

            /** Runs one statement on a separate administrative connection, outside the application's pool. */
            protected static void execute(String sql) {
                ConnectionFactory admin = ConnectionFactories.get(ConnectionFactoryOptions.parse(r2dbcUrl()).mutate()
                        .option(ConnectionFactoryOptions.USER, SQL_SERVER.getUsername())
                        .option(ConnectionFactoryOptions.PASSWORD, SQL_SERVER.getPassword())
                        .build());
                Mono.usingWhen(admin.create(),
                                connection -> Flux.from(connection.createStatement(sql).execute()).flatMap(Result::getRowsUpdated).then(),
                                Connection::close)
                        .block();
            }
        }
      narrative_explanation: 'Shared container base: one SQL Server container per test class, the db.* properties pointed at it, and a helper that runs administrative statements outside the application''s pool. Credentials come from the container at run time.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-003
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - platform_owner_and_legal
        approval_reason: The Testcontainers SQL Server module starts the Microsoft SQL Server image only after its license is accepted in the repository; accepting a third-party license and running Docker in the external build environment are owner decisions.
      implementation_allowed: false
      unresolved_inputs: []
    library_resolution:
      capability: integration_testing
      approved_library: testcontainers
      approval_source: approved_libraries_governance
      approval_status: approved
      repository_availability: dependency_change_required
      version_source: parent_pom
      dependency_change_required: true
      unresolved_inputs:
      - SQL Server container image license acceptance (approval APR-3A-003)
    depends_on_target_ids:
    - TGT-008-01
    - TGT-008-02
    validates_target_ids: []
    validated_by_test_target_ids: []
    blocked_by:
    - APR-3A-003
    - target:TGT-008-01
    - target:TGT-008-02
    release_gate: null
  - target_id: TGT-008-04
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/DatabaseFailoverContainerTest.java
      symbol: DatabaseFailoverContainerTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/DatabaseFailoverContainerTest.java
      target_symbol: DatabaseFailoverContainerTest
      replaces_or_updates_evidence_ids:
      - EV-F-008-04
      - EV-F-006-01
      - EV-F-001-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr;

        import com.github.dockerjava.api.DockerClient;
        import com.safeway.ocrr.support.AzureSqlContainerSupport;
        import org.junit.jupiter.api.BeforeAll;
        import org.junit.jupiter.api.Test;
        import org.springframework.beans.factory.annotation.Autowired;
        import org.springframework.boot.test.context.SpringBootTest;
        import org.springframework.test.web.reactive.server.WebTestClient;
        import org.testcontainers.DockerClientFactory;

        import java.time.Duration;

        import static org.awaitility.Awaitility.await;

        // Named *Test so that the existing surefire configuration runs it; it is skipped when Docker is unavailable.
        @SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT, properties = {
                "ocrr.health.database.timeout=2s",
                "ocrr.database.pool.validation-query=SELECT 1",
                "ocrr.database.pool.max-validation-time=2s"})
        class DatabaseFailoverContainerTest extends AzureSqlContainerSupport {

            @Autowired
            private WebTestClient webTestClient;

            @BeforeAll
            static void createCohort() {
                execute(COHORT_TABLE_DDL);
                execute("DELETE FROM dbo.household_profile_summary WHERE household_id = 1");
                execute("INSERT INTO dbo.household_profile_summary (household_id, customer_uuid, policy_group, total_spend_2yr, "
                        + "refund_rate_2yr, request_rate_2yr, dw_last_update_ts) VALUES (1, 'uuid-failover', 'Restricted', 10, 0, 0, SYSUTCDATETIME())");
            }

            private WebTestClient.ResponseSpec readCohort() {
                return webTestClient.get().uri("/cohort/uuid-failover")
                        .header("requestId", "req-failover").header("source", "TEST")
                        .exchange();
            }

            @Test
            void killedPooledSessionsAreReplacedWithoutRestart() {
                for (int i = 0; i < 3; i++) {
                    readCohort().expectStatus().isOk();
                }
                // Breaks every pooled connection the way a failover does: the server ends the sessions.
                execute("DECLARE @kill NVARCHAR(MAX) = N''; "
                        + "SELECT @kill += N'KILL ' + CAST(session_id AS NVARCHAR(10)) + N'; ' FROM sys.dm_exec_sessions "
                        + "WHERE is_user_process = 1 AND session_id <> @@SPID; EXEC sp_executesql @kill;");

                // A stale connection would fail the read and the service would answer with the default cohort (Low).
                readCohort().expectStatus().isOk()
                        .expectBody().jsonPath("$.customer.customerCohort").isEqualTo("High");
            }

            @Test
            void healthIsDownWithinTheBoundWhileTheDatabaseIsFrozenAndRecovers() {
                DockerClient docker = DockerClientFactory.instance().client();
                docker.pauseContainerCmd(SQL_SERVER.getContainerId()).exec();
                try {
                    webTestClient.mutate().responseTimeout(Duration.ofSeconds(10)).build()
                            .get().uri("/actuator/health").exchange()
                            .expectStatus().isEqualTo(503)
                            .expectBody().jsonPath("$.status").isEqualTo("DOWN");
                    webTestClient.get().uri("/actuator/health/liveness").exchange().expectStatus().isOk();
                } finally {
                    docker.unpauseContainerCmd(SQL_SERVER.getContainerId()).exec();
                }
                await().atMost(Duration.ofSeconds(60)).untilAsserted(() ->
                        webTestClient.get().uri("/actuator/health").exchange().expectStatus().isOk());
            }
        }
      narrative_explanation: Kills the application's pooled sessions and expects the stored cohort (High via the existing Restricted mapping) on the next read, which only works when stale connections are validated and replaced; freezes the database and expects a bounded DOWN, unaffected liveness and recovery to UP without a restart. Durations here are test fixtures, not production values.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: true
      approval:
        status: not_available
        decision_id: APR-3A-003
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers:
        - platform_owner_and_legal
        approval_reason: The Testcontainers SQL Server module starts the Microsoft SQL Server image only after its license is accepted in the repository; accepting a third-party license and running Docker in the external build environment are owner decisions.
      implementation_allowed: false
      unresolved_inputs: []
    library_resolution:
      capability: integration_testing
      approved_library: testcontainers
      approval_source: approved_libraries_governance
      approval_status: approved
      repository_availability: dependency_change_required
      version_source: parent_pom
      dependency_change_required: true
      unresolved_inputs:
      - SQL Server container image license acceptance (approval APR-3A-003)
    depends_on_target_ids:
    - TGT-008-03
    - TGT-001-03
    - TGT-001-04
    - TGT-006-02
    - TGT-006-03
    - TGT-007-04
    validates_target_ids: []
    validated_by_test_target_ids: []
    blocked_by:
    - APR-3A-003
    - target:TGT-008-03
    release_gate: null
  - target_id: TGT-008-05
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/StartupWithoutDatabaseTest.java
      symbol: StartupWithoutDatabaseTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/StartupWithoutDatabaseTest.java
      target_symbol: StartupWithoutDatabaseTest
      replaces_or_updates_evidence_ids:
      - EV-F-008-04
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr;

        import org.junit.jupiter.api.Test;
        import org.springframework.beans.factory.annotation.Autowired;
        import org.springframework.boot.test.context.SpringBootTest;
        import org.springframework.test.context.DynamicPropertyRegistry;
        import org.springframework.test.context.DynamicPropertySource;
        import org.springframework.test.web.reactive.server.WebTestClient;

        import java.io.IOException;
        import java.io.UncheckedIOException;
        import java.net.ServerSocket;

        @SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT, properties = {
                "db.username=unused", "db.password=unused", "ocrr.health.database.timeout=2s"})
        class StartupWithoutDatabaseTest {

            @Autowired
            private WebTestClient webTestClient;

            @DynamicPropertySource
            static void unreachableDatabase(DynamicPropertyRegistry registry) {
                int closedPort = closedPort();
                registry.add("db.url", () -> "r2dbc:sqlserver://127.0.0.1:" + closedPort + "/unused");
            }

            private static int closedPort() {
                try (ServerSocket socket = new ServerSocket(0)) {
                    return socket.getLocalPort();
                } catch (IOException e) {
                    throw new UncheckedIOException(e);
                }
            }

            @Test
            void startsAndKeepsLivenessUpWhileTheDatabaseCheckReportsDown() {
                webTestClient.get().uri("/actuator/health/liveness").exchange()
                        .expectStatus().isOk()
                        .expectBody().jsonPath("$.status").isEqualTo("UP");
                webTestClient.get().uri("/actuator/health").exchange()
                        .expectStatus().isEqualTo(503)
                        .expectBody().jsonPath("$.status").isEqualTo("DOWN");
            }
        }
      narrative_explanation: 'Runs in the standard build without Docker: the application starts while the database port is closed (warm-ups do not block startup), liveness stays UP and the aggregate health reports DOWN. Readiness is not asserted because whether readiness follows the database is a separate, approval-gated decision.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-001-03
    - TGT-001-04
    - TGT-007-04
    validates_target_ids: []
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-008-03
    test_symbol: AzureSqlContainerSupport
    validates_target_ids: []
    priority: P2
    priority_basis: standalone assurance change P2-ASSURE-001
    implementation_allowed: false
    blocked_by:
    - APR-3A-003
    - target:TGT-008-01
    - target:TGT-008-02
  - test_target_id: TGT-008-04
    test_symbol: DatabaseFailoverContainerTest
    validates_target_ids: []
    priority: P2
    priority_basis: standalone assurance change P2-ASSURE-001
    implementation_allowed: false
    blocked_by:
    - APR-3A-003
    - target:TGT-008-03
  - test_target_id: TGT-008-05
    test_symbol: StartupWithoutDatabaseTest
    validates_target_ids: []
    priority: P2
    priority_basis: standalone assurance change P2-ASSURE-001
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - 'StartupWithoutDatabaseTest passes in the standard build: the context starts, /actuator/health/liveness answers 200 UP and /actuator/health answers 503 DOWN while the database is unreachable.'
  - 'After approval APR-3A-003 only: with Docker available, killing all application sessions is followed by a cohort read that returns the stored cohort (not the default) without a restart.'
  - 'After approval APR-3A-003 only: a paused database makes /actuator/health DOWN within the configured health timeout and UP again after unpausing, without a restart.'
  - Without Docker the container suite is skipped, not failed.
  validation_commands:
  - mvn -f source/pom.xml -Dtest=StartupWithoutDatabaseTest test
  - 'After approval APR-3A-003 only: mvn -f source/pom.xml -Dtest=DatabaseFailoverContainerTest test'
  risks:
  - The full-context test also loads ocrr-common-core auto-configuration, whose contents are unknown (EG-007); it may need additional test properties.
  - The SQL Server container image is licensed separately; accepting it for build use is the approval APR-3A-003 and Docker availability in the build environment is external (CI is a disabled domain).
  - The container test schema is a test fixture derived from CohortEntity, not the production DDL.
  compatibility_considerations:
  - Existing tests are unchanged; JUnit 4 classes remain as they are (OBS-005 is not a finding).
  rollback_considerations:
  - Remove the new test classes and test dependencies.
  depends_on_change_ids:
  - CHANGE-AA-001
  - CHANGE-AA-006
  - CHANGE-AA-007
  required_by_change_ids: []
  release_gates:
  - 'After approval APR-3A-003: a build environment with Docker runs DatabaseFailoverContainerTest before releases that change the database client, pool or health code (release gate, not a priority elevation).'
  approval_summary:
  - register_id: APR-3A-003
    kind: approval
    required_approvers:
    - platform_owner_and_legal
    status: not_available
    target_ids:
    - TGT-008-01
    - TGT-008-02
    - TGT-008-03
    - TGT-008-04
  open_questions:
  - id: OQ-3A-009
    question: Approve use of the Microsoft SQL Server container image (license acceptance) and Docker in the build environment for the container suite (APR-3A-003), and confirm the image and tag?
    owner: platform_owner_and_legal
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-009: Make the size and the staleness bound (expire-after-write) of the policy and channel configuration caches deployment values, keeping today's 10-key limit and no expiry while they are unset.

* **Disposition: rejected by Human SME (AMEND-2026-12-01-003); implementation_status not_approved. No target of this change may be implemented; it appears in no priority, wave or Step 4 selector index.**
* Finding `F-009` (non_resiliency, severity high), primary control `APP-CACHE-006`; priority **P2** under `P2-NR-001` (retained for history, not scheduled); wave none (was 2); complexity low.
* Allowed now: none (pre-amendment: TGT-009-01, TGT-009-02, TGT-009-03, TGT-009-04). Approval pending: none. Targeted discovery: none.
* Depends on: none. Required by: none.

```yaml
sme_amendment:
  change_id: CHANGE-AA-009
  amendment_ids: [AMEND-2026-12-01-003]
  disposition: rejected
  implementation_status: not_approved
  implementation_allowed_after_amendment: false
  allowed_target_ids: []
  rejected_target_ids: [TGT-009-01, TGT-009-02, TGT-009-03, TGT-009-04]
  withdrawn_open_questions: [OQ-3A-010]
  withdrawn_release_gates: all release gates of this change
  step2_finding_status_changed: false
  controls_remaining_non_compliant: [APP-CACHE-006, APP-CACHE-001, APP-CACHE-002]
  approved_by: Human SME reviewer
  approved_at: '2026-12-01'
```

Pre-amendment change record (version 1.0, retained for history; not approved for implementation):

```yaml
change:
  change_id: CHANGE-AA-009
  disposition: rejected
  implementation_status_after_amendment: not_approved
  implementation_allowed_after_amendment: false
  sme_amendment_ref: AMEND-2026-12-01-003
  plan_version: '1.1'
  finding_ids:
  - F-009
  primary_finding_id: F-009
  primary_control_id: APP-CACHE-006
  related_control_ids:
  - APP-CACHE-001
  - APP-CACHE-002
  category: cache_staleness
  severity_from_step2: high
  assessment_domains:
  - application_code
  - application_configuration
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
    classification_rationale: 'No credible failure scenario turns this into a failover, recovery or availability impact: a database failure is masked by the cache rather than caused by it, and stale rules are a consistency and maintainability concern. Retained as non_resiliency.'
  resiliency_related: false
  priority:
    value: P2
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P2-NR-001
    secondary_rule_ids: []
    rationale: 'Non-resiliency correctness finding: rule and channel configuration changed in Azure SQL is never picked up until each pod is evicted manually or restarted, so pods and regions can apply different business rules for an unbounded period. The policy cache rules default staleness to P3 and would elevate customer-visible incorrect processing to P1, but non-resiliency findings are capped at P2; the material rule inconsistency warrants planned remediation: P2-NR-001.'
    p0_elevation_evaluation: 'Not evaluated for P0/P1: non-resiliency findings may only use P2 or P3.'
    severity_used_as_sole_input: false
    calculated_priority: P2
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 2
  complexity: low
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-009-01
    - TGT-009-02
    - TGT-009-03
    - TGT-009-04
    approval_pending_target_ids: []
    targeted_discovery_target_ids: []
    rule: Step 4 implements only targets whose change_boundary.implementation_allowed is true; gated and discovery targets wait for their approval or decision record.
  objective: Give each configuration cache a configurable staleness bound and size without changing behavior until values are set.
  existing_behavior:
    description: 'CacheConfig builds both caches with Caffeine.newBuilder().maximumSize(10).build(): no expiry or refresh, literal size. Entries change only through size eviction or the per-instance DELETE /cache/clear endpoints.'
    observed_behavior_step2: 'CacheConfig builds policyConfigCache and channelConfigCache with Caffeine.newBuilder().maximumSize(10).build(): no expireAfterWrite, expireAfterAccess or refreshAfterWrite (count 0), and the size is a literal. Entries are replaced only by size eviction or by DELETE /cache/clear/... on the single instance that receives the request; the service code puts non-empty results only.'
    risk_statement_step2: Rule and channel configuration changed in Azure SQL is not picked up until each pod is evicted separately or restarted, so different pods and regions can apply different rules for an unbounded period.
    required_behavior_step2: Each cache has a documented, configurable staleness bound (TTL or refresh) and a configurable size.
    validation_expectation_step2: Tests with a fake ticker show entries expire or refresh after the configured bound.
    evidence_boundary_step2: Repository code only. The current behavior also keeps cached configuration available during a database outage; a staleness bound must preserve the intended degraded-mode behavior, which is a design decision.
    evidence:
    - evidence_id: EV-F-009-01
      inventory_evidence_ref: EV-B-009
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/config/CacheConfig.java
      symbol: maximumSize
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: e66d22e37e0e8b32b6431234724be4465656112451e448e51a31b12ff09fcbe6
      source_file_sha256: b7f8ea407395d97e217f5de77aa965249844ce1f9a495926dba13506042d9a07
      original_line_range:
        start_line: 13
        end_line: 30
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "@Configuration\r\n@EnableCaching\r\npublic class CacheConfig {\r\n\r\n\r\n    @Bean\r\n    public Cache<String, List<PolicyConfig>> policyConfigCache() {\r\n        return Caffeine.newBuilder()\r\n                .maximumSize(10)\r\n                .build();\r\n    }\r\n\r\n    @Bean\r\n    public Cache<String, List<ChannelConfig>> channelConfigCache() {\r\n        return Caffeine.newBuilder()\r\n                .maximumSize(10)\r\n                .build();\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-009-02
      inventory_evidence_ref: EV-B-014
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/controller/CacheController.java
      symbol: evictCache
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 05fe7076849d5bd395688003b73409456d6701da9cd140780c3af3393cfe5e2e
      source_file_sha256: 89cf7b1630ef90355ba638a9c5ffb4781e4009c4fb5bd3d84ff717694d3ee171
      original_line_range:
        start_line: 43
        end_line: 63
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    @DeleteMapping(\"/cache/clear/policy-config/{cacheName}\")\r\n    public ResponseEntity<String> evictPolicyCache(@PathVariable String cacheName) {\r\n        return evictCache(policyConfigCache, cacheName);\r\n    }\r\n\r\n    @GetMapping(\"/cache/show/channel-config\")\r\n    public ResponseEntity<?> showChannelConfigCache() {\r\n        return ResponseEntity.ok(channelConfigCache.asMap());\r\n    }\r\n\r\n    @GetMapping(\"/cache/show/policy-config\")\r\n    public ResponseEntity<?> showPolicyConfigCache() {\r\n        return ResponseEntity.ok(policyConfigCache.asMap());\r\n    }\r\n\r\n    private ResponseEntity<String> evictCache(Cache<String, ?> cache, String cacheName) {\r\n        cache.invalidate(cacheName);\r\n        String response = cacheName + \" cache eviction requested\";\r\n        log.info(response);\r\n        return ResponseEntity.ok(response);\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-009-03
      inventory_evidence_ref: EV-B-023
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      symbol: retryWhen
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 6f37ec18a6c3d0a6199356984f81856fbff707d77575725bdb4f958750d89308
      source_file_sha256: 2fb723521e90b442b58de266e7cdca7758775d96bea883d63d230b473ea30b92
      original_line_range:
        start_line: 30
        end_line: 47
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {\r\n        List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key: {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"channel-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (list != null && !list.isEmpty()) {\r\n                        channelConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));\r\n    }"
      line_numbers_authoritative: false
  proposed_behavior: 'ConfigCacheProperties binds ocrr.cache.policy-config.* and ocrr.cache.channel-config.* (maximum-size, expire-after-write). CacheConfig builds each cache from them: unset size keeps 10, unset expiry keeps entries until evicted. Expired entries are reloaded by the existing cache-aside path on the next request.'
  what_this_solves: Operators can bound how long a pod serves outdated rules and tune the cache size per environment without a code release.
  operating_scenario_impact: Not a resiliency change. In the active region all pods converge on the database rules within the configured bound after a rule change; after a switchover the newly active region loads fresh rules on demand.
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: not_applicable
    effective_scope: not_applicable
    remediation_allowed: true
    source: The finding names no shared service (Step 2 dependency_context not_applicable); the change touches repository-owned code and configuration only.
  related_step2_items: []
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/src/main/java/com/safeway/ocrr/config/CacheConfig.java
  - source/src/main/java/com/safeway/ocrr/properties/ConfigCacheProperties.java
  - source/src/main/resources/application.yml
  - source/src/test/java/com/safeway/ocrr/config/CacheConfigTest.java
  new_files:
  - source/src/main/java/com/safeway/ocrr/properties/ConfigCacheProperties.java
  - source/src/test/java/com/safeway/ocrr/config/CacheConfigTest.java
  configuration_changes:
  - TGT-009-03
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-009-01
  - TGT-009-02
  - TGT-009-03
  - TGT-009-04
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-009-01
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/properties/ConfigCacheProperties.java
      symbol: ConfigCacheProperties
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/properties/ConfigCacheProperties.java
      target_symbol: ConfigCacheProperties
      replaces_or_updates_evidence_ids:
      - EV-F-009-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.properties;

        import lombok.Data;
        import org.springframework.boot.context.properties.ConfigurationProperties;
        import org.springframework.context.annotation.Configuration;

        import java.time.Duration;

        /** Size and staleness bound of the policy and channel configuration caches. */
        @Configuration
        @ConfigurationProperties(prefix = "ocrr.cache")
        @Data
        public class ConfigCacheProperties {

            private Spec policyConfig = new Spec();

            private Spec channelConfig = new Spec();

            @Data
            public static class Spec {

                /** Maximum number of cache keys; unset keeps 10. */
                private Long maximumSize;

                /** Time after which a loaded entry is dropped and read again from the database; unset keeps entries until evicted. */
                private Duration expireAfterWrite;
            }
        }
      narrative_explanation: Binds per-cache settings. The class name avoids Spring Boot's own CacheProperties.
      discovery_required_reason: null
      unresolved_inputs:
      - Per-environment values of OCRR_CACHE_POLICY_CONFIG_* and OCRR_CACHE_CHANNEL_CONFIG_* (OQ-3A-010)
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Per-environment values of OCRR_CACHE_POLICY_CONFIG_* and OCRR_CACHE_CHANNEL_CONFIG_* (OQ-3A-010)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-009-04
    blocked_by: []
    release_gate: null
  - target_id: TGT-009-02
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/config/CacheConfig.java
      symbol: CacheConfig.policyConfigCache / channelConfigCache / buildCache
      target_state: existing_file
      anchor_evidence_id: EV-F-009-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-009
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: e66d22e37e0e8b32b6431234724be4465656112451e448e51a31b12ff09fcbe6
      original_line_range:
        start_line: 13
        end_line: 30
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-009-01
      original_source_excerpt: "@Configuration\r\n@EnableCaching\r\npublic class CacheConfig {\r\n\r\n\r\n    @Bean\r\n    public Cache<String, List<PolicyConfig>> policyConfigCache() {\r\n        return Caffeine.newBuilder()\r\n                .maximumSize(10)\r\n                .build();\r\n    }\r\n\r\n    @Bean\r\n    public Cache<String, List<ChannelConfig>> channelConfigCache() {\r\n        return Caffeine.newBuilder()\r\n                .maximumSize(10)\r\n                .build();\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/config/CacheConfig.java
      target_symbol: CacheConfig.policyConfigCache / channelConfigCache / buildCache
      replaces_or_updates_evidence_ids:
      - EV-F-009-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.github.benmanes.caffeine.cache.Ticker;
        import com.safeway.ocrr.properties.ConfigCacheProperties;
        import org.springframework.beans.factory.annotation.Autowired;

            static final long DEFAULT_MAXIMUM_SIZE = 10;

            // Spring injects the bound settings; the default instance keeps today's caches where the class is built without Spring.
            @Autowired(required = false)
            private ConfigCacheProperties cacheProperties = new ConfigCacheProperties();

            @Bean
            public Cache<String, List<PolicyConfig>> policyConfigCache() {
                return buildCache(cacheProperties.getPolicyConfig(), Ticker.systemTicker());
            }

            @Bean
            public Cache<String, List<ChannelConfig>> channelConfigCache() {
                return buildCache(cacheProperties.getChannelConfig(), Ticker.systemTicker());
            }

            static <V> Cache<String, V> buildCache(ConfigCacheProperties.Spec spec, Ticker ticker) {
                Caffeine<Object, Object> builder = Caffeine.newBuilder()
                        .maximumSize(spec.getMaximumSize() != null ? spec.getMaximumSize() : DEFAULT_MAXIMUM_SIZE)
                        .ticker(ticker);
                if (spec.getExpireAfterWrite() != null) {
                    builder.expireAfterWrite(spec.getExpireAfterWrite());
                }
                return builder.build();
            }
      narrative_explanation: Both beans keep their names and types; today's literal size 10 becomes the default of the size setting, and expiry is applied only when configured. The ticker parameter lets tests move time without waiting.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-009-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-009-04
    blocked_by: []
    release_gate: null
  - target_id: TGT-009-03
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/application.yml
      symbol: ocrr.cache.policy-config.* / ocrr.cache.channel-config.*
      target_state: existing_file
      anchor_evidence_id: EV-H-010
      anchor_evidence_source: step1_inventory
      inventory_evidence_ref: EV-H-010
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: evidence_not_available
      original_line_range:
        start_line: 1
        end_line: 27
        status: advisory_from_step1_inventory
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: evidence_not_available
      original_source_excerpt: evidence_not_available
      evidence_note: Step 2 holds no excerpt for this symbol; the Step 1 inventory record EV-H-010 locates it (path, symbol, advisory lines).
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/main/resources/application.yml
      target_symbol: ocrr.cache.policy-config.* / ocrr.cache.channel-config.*
      replaces_or_updates_evidence_ids:
      - EV-F-009-01
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        # Added under the ocrr block of application.yml; blank keeps today's 10-key caches without expiry.
        ocrr:
          cache:
            policy-config:
              maximum-size: ${OCRR_CACHE_POLICY_CONFIG_MAXIMUM_SIZE:}
              expire-after-write: ${OCRR_CACHE_POLICY_CONFIG_EXPIRE_AFTER_WRITE:}
            channel-config:
              maximum-size: ${OCRR_CACHE_CHANNEL_CONFIG_MAXIMUM_SIZE:}
              expire-after-write: ${OCRR_CACHE_CHANNEL_CONFIG_EXPIRE_AFTER_WRITE:}
      narrative_explanation: Exposes the four cache settings as deployment values without choosing numbers.
      discovery_required_reason: null
      unresolved_inputs:
      - Per-environment cache size and staleness bound (OQ-3A-010)
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Per-environment cache size and staleness bound (OQ-3A-010)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-009-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-009-04
    blocked_by: []
    release_gate: null
  - target_id: TGT-009-04
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/config/CacheConfigTest.java
      symbol: CacheConfigTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/config/CacheConfigTest.java
      target_symbol: CacheConfigTest
      replaces_or_updates_evidence_ids:
      - EV-F-009-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import com.github.benmanes.caffeine.cache.Cache;
        import com.safeway.ocrr.properties.ConfigCacheProperties;
        import org.junit.jupiter.api.Test;
        import org.springframework.boot.context.properties.bind.Binder;
        import org.springframework.boot.env.YamlPropertySourceLoader;
        import org.springframework.core.env.StandardEnvironment;
        import org.springframework.core.io.ClassPathResource;

        import java.io.IOException;
        import java.time.Duration;
        import java.util.List;
        import java.util.concurrent.atomic.AtomicLong;

        import static org.assertj.core.api.Assertions.assertThat;

        class CacheConfigTest {

            private final AtomicLong nanos = new AtomicLong();

            @Test
            void entriesExpireAfterTheConfiguredBound() {
                ConfigCacheProperties.Spec spec = new ConfigCacheProperties.Spec();
                spec.setExpireAfterWrite(Duration.ofMinutes(5));
                Cache<String, List<String>> cache = CacheConfig.buildCache(spec, nanos::get);

                cache.put("ALL_POLICY", List.of("rule"));
                nanos.addAndGet(Duration.ofMinutes(5).minusSeconds(1).toNanos());
                assertThat(cache.getIfPresent("ALL_POLICY")).isNotNull();
                nanos.addAndGet(Duration.ofSeconds(2).toNanos());
                assertThat(cache.getIfPresent("ALL_POLICY")).isNull();
            }

            @Test
            void unsetSettingsKeepEntriesAndTheTenKeyLimit() {
                Cache<String, List<String>> cache = CacheConfig.buildCache(new ConfigCacheProperties.Spec(), nanos::get);

                cache.put("WEB", List.of("rule"));
                nanos.addAndGet(Duration.ofDays(365).toNanos());
                assertThat(cache.getIfPresent("WEB")).isNotNull();
                assertThat(cache.policy().eviction().orElseThrow().getMaximum()).isEqualTo(10);
                assertThat(cache.policy().expireAfterWrite()).isEmpty();
            }

            @Test
            void applicationYamlKeepsTodaysCachesUntilValuesAreSet() throws IOException {
                StandardEnvironment environment = new StandardEnvironment();
                environment.getPropertySources().remove(StandardEnvironment.SYSTEM_ENVIRONMENT_PROPERTY_SOURCE_NAME);
                new YamlPropertySourceLoader().load("application.yml", new ClassPathResource("application.yml"))
                        .forEach(environment.getPropertySources()::addLast);

                ConfigCacheProperties bound = Binder.get(environment).bindOrCreate("ocrr.cache", ConfigCacheProperties.class);

                assertThat(bound.getPolicyConfig().getMaximumSize()).isNull();
                assertThat(bound.getPolicyConfig().getExpireAfterWrite()).isNull();
                assertThat(bound.getChannelConfig().getMaximumSize()).isNull();
                assertThat(bound.getChannelConfig().getExpireAfterWrite()).isNull();
            }

            @Test
            void configuredMaximumSizeIsApplied() {
                ConfigCacheProperties.Spec spec = new ConfigCacheProperties.Spec();
                spec.setMaximumSize(25L);
                Cache<String, List<String>> cache = CacheConfig.buildCache(spec, nanos::get);

                assertThat(cache.policy().eviction().orElseThrow().getMaximum()).isEqualTo(25);
            }
        }
      narrative_explanation: Uses a fake ticker to show the configured staleness bound and that unset settings keep today's caches.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-009-01
    - TGT-009-02
    - TGT-009-03
    validates_target_ids:
    - TGT-009-01
    - TGT-009-02
    - TGT-009-03
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-009-04
    test_symbol: CacheConfigTest
    validates_target_ids:
    - TGT-009-01
    - TGT-009-02
    - TGT-009-03
    priority: P2
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - With expire-after-write set, an entry is present just before the bound and absent after it (fake ticker).
  - With nothing set, entries never expire and the maximum size is 10.
  - A configured maximum size is applied.
  validation_commands:
  - mvn -f source/pom.xml -Dtest=CacheConfigTest test
  risks:
  - An expired entry is read again from Azure SQL; during a database outage, requests that would have been served from a cached entry then fail. Today's never-expiring cache masks database outages for cached keys (Step 2 evidence boundary), so choosing the bound is a design trade-off for the application owner.
  compatibility_considerations:
  - Cache bean types and names are unchanged, so CacheController and the warm-ups keep working.
  rollback_considerations:
  - Unset the OCRR_CACHE_* values to return to today's behavior.
  depends_on_change_ids: []
  required_by_change_ids: []
  release_gates:
  - Application owner chooses the staleness bound with the outage trade-off in mind (OQ-3A-010).
  approval_summary: []
  open_questions:
  - id: OQ-3A-010
    question: Which staleness bound (expire-after-write) is acceptable for policy and channel rules, given that expired entries are not available during a database outage?
    owner: application_owner
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-010: Let concurrent cache misses for the same policy or channel key share one database read (retries included) through a small single-flight helper, while a caller that gives up lets the next caller start a fresh read.

* **Disposition: rejected by Human SME (AMEND-2026-12-01-003); implementation_status not_approved. No target of this change may be implemented; it appears in no priority, wave or Step 4 selector index.**
* Finding `F-010` (non_resiliency, severity high), primary control `APP-CACHE-004`; priority **P2** under `P2-NR-001` (retained for history, not scheduled); wave none (was 3); complexity medium.
* Allowed now: none (pre-amendment: TGT-010-01, TGT-010-02, TGT-010-03, TGT-010-04, TGT-010-05). Approval pending: none. Targeted discovery: none.
* Depends on: CHANGE-AA-003, CHANGE-AA-004 (historical). Required by: none.

```yaml
sme_amendment:
  change_id: CHANGE-AA-010
  amendment_ids: [AMEND-2026-12-01-003]
  disposition: rejected
  implementation_status: not_approved
  implementation_allowed_after_amendment: false
  allowed_target_ids: []
  rejected_target_ids: [TGT-010-01, TGT-010-02, TGT-010-03, TGT-010-04, TGT-010-05]
  withdrawn_plan_validation_items: ['PV3-01 / WI-08 (SingleFlight join/cancel race) no longer applies']
  withdrawn_release_gates: all release gates of this change
  step2_finding_status_changed: false
  controls_remaining_non_compliant: [APP-CACHE-004]
  approved_by: Human SME reviewer
  approved_at: '2026-12-01'
```

Pre-amendment change record (version 1.0, retained for history; not approved for implementation):

```yaml
change:
  change_id: CHANGE-AA-010
  disposition: rejected
  implementation_status_after_amendment: not_approved
  implementation_allowed_after_amendment: false
  sme_amendment_ref: AMEND-2026-12-01-003
  plan_version: '1.1'
  finding_ids:
  - F-010
  primary_finding_id: F-010
  primary_control_id: APP-CACHE-004
  related_control_ids: []
  category: cache_loading
  severity_from_step2: high
  assessment_domains:
  - application_code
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
    non_resiliency_category: performance
    classification_rationale: The duplicate load is bounded by the 10-connection pool per pod against small configuration tables; no material availability or recovery impact is established. Retained as non_resiliency.
  resiliency_related: false
  priority:
    value: P2
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P2-NR-001
    secondary_rule_ids: []
    rationale: 'Non-resiliency performance finding: every concurrent miss for the same key runs its own query with up to three retries, multiplying database load after startup, after a failed warm-up or after a manual eviction. The duplication is bounded by the 10-connection pool per pod, so no resiliency impact is established, but the explicit performance problem warrants planned remediation: P2-NR-001.'
    p0_elevation_evaluation: 'Not evaluated for P0/P1: non-resiliency findings may only use P2 or P3.'
    severity_used_as_sole_input: false
    calculated_priority: P2
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 3
  complexity: medium
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-010-01
    - TGT-010-02
    - TGT-010-03
    - TGT-010-04
    - TGT-010-05
    approval_pending_target_ids: []
    targeted_discovery_target_ids: []
    rule: Step 4 implements only targets whose change_boundary.implementation_allowed is true; gated and discovery targets wait for their approval or decision record.
  objective: Ensure N simultaneous misses for one key cause one repository call without creating a shared wait that could outlive a stuck query.
  existing_behavior:
    description: getChannelConfig and getPoliciesWithCache read with getIfPresent and, on a miss, each run their own query and put the list after it completes; nothing is shared between concurrent misses.
    observed_behavior_step2: ChannelConfigService.getChannelConfig and PolicyConfigService.getPoliciesWithCache read with getIfPresent and, on a miss, run the database query and put the list only after it completes. There is no loader (Cache.get with a mapping function, AsyncCache) or shared in-flight publisher, so every concurrent miss for the same key runs its own query with up to 3 retries.
    risk_statement_step2: After startup before warm-up completes, after a failed warm-up, or after a manual eviction, concurrent requests for the same key each query the database; the 10-connection pool bounds the concurrency per pod.
    required_behavior_step2: Concurrent misses for the same key share one load.
    validation_expectation_step2: A concurrency test shows N simultaneous misses cause one repository call.
    evidence_boundary_step2: Repository code only.
    evidence:
    - evidence_id: EV-F-010-01
      inventory_evidence_ref: EV-B-023
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      symbol: retryWhen
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 6f37ec18a6c3d0a6199356984f81856fbff707d77575725bdb4f958750d89308
      source_file_sha256: 2fb723521e90b442b58de266e7cdca7758775d96bea883d63d230b473ea30b92
      original_line_range:
        start_line: 30
        end_line: 47
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "    private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {\r\n        List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key: {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"channel-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (list != null && !list.isEmpty()) {\r\n                        channelConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));\r\n    }"
      line_numbers_authoritative: false
    - evidence_id: EV-F-010-02
      inventory_evidence_ref: EV-B-028
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      symbol: getPoliciesWithCache
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 36953904dc9d8790f8a0a3ab71f0f22627b50d0f4ba4ecdcb3f7080ddd47f1de
      source_file_sha256: a0d28b21a3ee1b0dbcfb5038844689f977a15c91493cc39a53df8a125176ee65
      original_line_range:
        start_line: 32
        end_line: 49
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {\r\n        List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"policy-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (!CollectionUtils.isEmpty(list)) {\r\n                        policyConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));\r\n    }"
      line_numbers_authoritative: false
  proposed_behavior: A SingleFlight<K, V> helper keeps one reference-counted shared read per key while it is in flight; concurrent misses subscribe to it, the entry disappears when the read finishes or when any of its callers gives up (so later callers start a fresh read instead of joining one that may be stuck), and when the last caller that joined it cancels the read is cancelled. Both services use it around their existing read, retry and error mapping, which stay unchanged.
  what_this_solves: A burst of requests after startup or eviction issues one read per key instead of one per request, without changing results, errors or the cache-aside behavior.
  operating_scenario_impact: Not a resiliency change. Fewer duplicate reads in the active region after startup or a switchover, when caches are empty.
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: not_applicable
    effective_scope: not_applicable
    remediation_allowed: true
    source: The finding names no shared service (Step 2 dependency_context not_applicable); the change touches repository-owned code and configuration only.
  related_step2_items: []
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
  - source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
  - source/src/main/java/com/safeway/ocrr/utils/SingleFlight.java
  - source/src/test/java/com/safeway/ocrr/service/ConfigServicesCoalescingTest.java
  - source/src/test/java/com/safeway/ocrr/utils/SingleFlightTest.java
  new_files:
  - source/src/main/java/com/safeway/ocrr/utils/SingleFlight.java
  - source/src/test/java/com/safeway/ocrr/service/ConfigServicesCoalescingTest.java
  - source/src/test/java/com/safeway/ocrr/utils/SingleFlightTest.java
  configuration_changes: []
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-010-01
  - TGT-010-02
  - TGT-010-03
  - TGT-010-04
  - TGT-010-05
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-010-01
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/utils/SingleFlight.java
      symbol: SingleFlight
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/utils/SingleFlight.java
      target_symbol: SingleFlight
      replaces_or_updates_evidence_ids:
      - EV-F-010-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.utils;

        import reactor.core.publisher.Mono;

        import java.util.concurrent.ConcurrentHashMap;
        import java.util.concurrent.ConcurrentMap;
        import java.util.concurrent.atomic.AtomicReference;
        import java.util.function.Supplier;

        /**
         * Lets concurrent callers that ask for the same key share one in-flight load. A finished load is forgotten at
         * once (caching stays the caller's job). The load keeps running only while at least one caller still waits:
         * when the last caller gives up, for example on a deadline, the database read is cancelled as it would be
         * without sharing. As soon as any caller gives up, the load is no longer offered to new callers, which start a
         * fresh load, so a stuck read is held only by the callers that joined it before that point.
         */
        public final class SingleFlight<K, V> {

            private final ConcurrentMap<K, Mono<V>> inFlight = new ConcurrentHashMap<>();

            public Mono<V> load(K key, Supplier<Mono<V>> loader) {
                return Mono.defer(() -> {
                    Mono<V> shared = inFlight.computeIfAbsent(key, k -> newLoad(k, loader));
                    // Once any caller gives up, later callers start a fresh load instead of joining one that may be stuck.
                    return shared.doOnCancel(() -> inFlight.remove(key, shared));
                });
            }

            private Mono<V> newLoad(K key, Supplier<Mono<V>> loader) {
                AtomicReference<Mono<V>> self = new AtomicReference<>();
                // publish().refCount(1) shares one subscription and cancels it when the last subscriber cancels.
                Mono<V> load = Mono.defer(loader)
                        .doFinally(signal -> inFlight.remove(key, self.get()))
                        .flux()
                        .publish()
                        .refCount(1)
                        .singleOrEmpty();
                self.set(load);
                return load;
            }
        }
      narrative_explanation: 'Technology-neutral coalescing helper built only on Reactor, which the services already use. It shares the in-flight read, not the result: caching remains in the existing Caffeine caches. Reference-counted sharing keeps cancellation as today: when every waiting caller has given up (request deadline, client disconnect), the database read is cancelled and its connection released. A caller that gives up also takes the read out of the sharing map, so requests arriving after that start their own read instead of waiting on one that may be stuck.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-010-04
    blocked_by: []
    release_gate: null
  - target_id: TGT-010-02
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      symbol: ChannelConfigService.getChannelConfig (coalescing)
      target_state: existing_file
      anchor_evidence_id: EV-F-010-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-023
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 6f37ec18a6c3d0a6199356984f81856fbff707d77575725bdb4f958750d89308
      original_line_range:
        start_line: 30
        end_line: 47
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-010-01
      original_source_excerpt: "    private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {\r\n        List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key: {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"channel-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (list != null && !list.isEmpty()) {\r\n                        channelConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
      target_symbol: ChannelConfigService.getChannelConfig (coalescing)
      replaces_or_updates_evidence_ids:
      - EV-F-010-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.utils.SingleFlight;
        import reactor.core.publisher.Mono;

            private final SingleFlight<String, List<ChannelConfig>> channelLoads = new SingleFlight<>();

            private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {
                List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);
                if (cached != null && !cached.isEmpty()) {
                    log.info("Cache hit for the key: {}", cacheKey);
                    return Flux.fromIterable(cached);
                }
                // Only the sharing is new: concurrent misses for the same key wait for one read; read, retry and error mapping are unchanged.
                return channelLoads.load(cacheKey, () -> {
                            log.warn("channel-config: fetching from db for the key: {}", cacheKey);
                            return dbSupplier.get()
                                    .collectList()
                                    .doOnNext(list -> {
                                        if (list != null && !list.isEmpty()) {
                                            channelConfigCache.put(cacheKey, list);
                                        }
                                    })
                                    .flatMap(list -> list.isEmpty()
                                            ? Mono.<List<ChannelConfig>>error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND))
                                            : Mono.just(list))
                                    .retryWhen(databaseResilience.retry())
                                    .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
                        })
                        .flatMapMany(Flux::fromIterable);
            }
      narrative_explanation: Includes the configurable retry introduced for the database deadlines. The read now emits the whole list once (Mono) so it can be shared; the same exceptions, messages and retries apply.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-010-01
    - TGT-004-03
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-010-05
    blocked_by: []
    release_gate: null
  - target_id: TGT-010-03
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      symbol: PolicyConfigService.getPoliciesWithCache (coalescing)
      target_state: existing_file
      anchor_evidence_id: EV-F-010-02
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-B-028
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 36953904dc9d8790f8a0a3ab71f0f22627b50d0f4ba4ecdcb3f7080ddd47f1de
      original_line_range:
        start_line: 32
        end_line: 49
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-010-02
      original_source_excerpt: "    private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {\r\n        List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);\r\n        if (cached != null && !cached.isEmpty()) {\r\n            log.info(\"Cache hit for the key {}\", cacheKey);\r\n            return Flux.fromIterable(cached);\r\n        }\r\n        log.warn(\"policy-config: fetching from db for the key: {}\", cacheKey);\r\n        return dbSupplier.get()\r\n                .collectList()\r\n                .doOnNext(list -> {\r\n                    if (!CollectionUtils.isEmpty(list)) {\r\n                        policyConfigCache.put(cacheKey, list);\r\n                    }\r\n                })\r\n                .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))\r\n                .retryWhen(getDefaultRetry())\r\n                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));\r\n    }"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
      target_symbol: PolicyConfigService.getPoliciesWithCache (coalescing)
      replaces_or_updates_evidence_ids:
      - EV-F-010-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        import com.safeway.ocrr.utils.SingleFlight;
        import reactor.core.publisher.Mono;

            private final SingleFlight<String, List<PolicyConfig>> policyLoads = new SingleFlight<>();

            private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {
                List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);
                if (cached != null && !cached.isEmpty()) {
                    log.info("Cache hit for the key {}", cacheKey);
                    return Flux.fromIterable(cached);
                }
                // Only the sharing is new: concurrent misses for the same key wait for one read; read, retry and error mapping are unchanged.
                return policyLoads.load(cacheKey, () -> {
                            log.warn("policy-config: fetching from db for the key: {}", cacheKey);
                            return dbSupplier.get()
                                    .collectList()
                                    .doOnNext(list -> {
                                        if (!CollectionUtils.isEmpty(list)) {
                                            policyConfigCache.put(cacheKey, list);
                                        }
                                    })
                                    .flatMap(list -> list.isEmpty()
                                            ? Mono.<List<PolicyConfig>>error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND))
                                            : Mono.just(list))
                                    .retryWhen(databaseResilience.retry())
                                    .onErrorMap(throwable -> throwable instanceof NoPolicyConfigException
                                            ? throwable
                                            : new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND, throwable));
                        })
                        .flatMapMany(Flux::fromIterable);
            }
      narrative_explanation: Includes the configurable retry and the cause-preserving error mapping introduced for the database deadlines and the error contract; only the sharing is new.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: resiliency_mechanism
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-010-01
    - TGT-004-04
    - TGT-003-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-010-05
    blocked_by: []
    release_gate: null
  - target_id: TGT-010-04
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/utils/SingleFlightTest.java
      symbol: SingleFlightTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/utils/SingleFlightTest.java
      target_symbol: SingleFlightTest
      replaces_or_updates_evidence_ids:
      - EV-F-010-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.utils;

        import org.junit.jupiter.api.Test;
        import reactor.core.Disposable;
        import reactor.core.publisher.Mono;
        import reactor.core.publisher.Sinks;
        import reactor.test.StepVerifier;

        import java.time.Duration;
        import java.util.List;
        import java.util.concurrent.CopyOnWriteArrayList;
        import java.util.concurrent.atomic.AtomicBoolean;
        import java.util.concurrent.atomic.AtomicInteger;

        import static org.assertj.core.api.Assertions.assertThat;

        class SingleFlightTest {

            private final SingleFlight<String, String> flights = new SingleFlight<>();
            private final AtomicInteger loads = new AtomicInteger();

            @Test
            void concurrentCallersShareOneLoad() {
                Sinks.One<String> database = Sinks.one();
                List<String> received = new CopyOnWriteArrayList<>();
                for (int i = 0; i < 5; i++) {
                    flights.load("WEB", () -> {
                        loads.incrementAndGet();
                        return database.asMono();
                    }).subscribe(received::add);
                }

                database.tryEmitValue("rules");

                assertThat(loads).hasValue(1);
                assertThat(received).containsExactly("rules", "rules", "rules", "rules", "rules");
            }

            @Test
            void aFinishedLoadIsNotReused() {
                StepVerifier.create(flights.load("WEB", () -> Mono.fromSupplier(() -> "first-" + loads.incrementAndGet())))
                        .expectNext("first-1").verifyComplete();
                StepVerifier.create(flights.load("WEB", () -> Mono.fromSupplier(() -> "second-" + loads.incrementAndGet())))
                        .expectNext("second-2").verifyComplete();
            }

            @Test
            void aCallerThatGivesUpLetsTheNextCallerStartAFreshLoad() {
                Disposable stalled = flights.load("WEB", () -> {
                    loads.incrementAndGet();
                    return Mono.never();
                }).subscribe();
                stalled.dispose();

                StepVerifier.create(flights.load("WEB", () -> {
                            loads.incrementAndGet();
                            return Mono.just("fresh");
                        }))
                        .expectNext("fresh")
                        .verifyComplete();
                assertThat(loads).hasValue(2);
            }

            @Test
            void theDatabaseReadIsCancelledWhenTheLastWaitingCallerLeaves() {
                java.util.concurrent.atomic.AtomicBoolean readCancelled = new java.util.concurrent.atomic.AtomicBoolean();
                Disposable first = flights.load("WEB", () -> Mono.<String>never().doOnCancel(() -> readCancelled.set(true))).subscribe();
                Disposable second = flights.load("WEB", () -> Mono.<String>never()).subscribe();

                first.dispose();
                assertThat(readCancelled).isFalse();
                second.dispose();
                assertThat(readCancelled).isTrue();
            }

            @Test
            void theReadContinuesForCallersThatStillWait() {
                Sinks.One<String> database = Sinks.one();
                List<String> received = new CopyOnWriteArrayList<>();
                Disposable leaving = flights.load("WEB", database::asMono).subscribe();
                flights.load("WEB", database::asMono).subscribe(received::add);

                leaving.dispose();
                database.tryEmitValue("rules");

                assertThat(received).containsExactly("rules");
            }

            @Test
            void aCallerArrivingAfterAnotherGaveUpGetsAFreshReadInsteadOfTheStuckOne() {
                AtomicBoolean stuckReadCancelled = new AtomicBoolean();
                Disposable waiting = flights.load("WEB", () -> {
                    loads.incrementAndGet();
                    return Mono.<String>never().doOnCancel(() -> stuckReadCancelled.set(true));
                }).subscribe();
                Disposable givingUp = flights.load("WEB", () -> Mono.just("not used: joins the read above")).subscribe();
                givingUp.dispose();

                StepVerifier.create(flights.load("WEB", () -> {
                            loads.incrementAndGet();
                            return Mono.just("fresh");
                        }))
                        .expectNext("fresh")
                        .expectComplete()
                        .verify(Duration.ofSeconds(5));
                assertThat(loads).hasValue(2);
                assertThat(stuckReadCancelled).isFalse();

                waiting.dispose();
                assertThat(stuckReadCancelled).isTrue();
            }

            @Test
            void aFailedLoadIsSharedAndTheNextCallerTriesAgain() {
                Sinks.One<String> database = Sinks.one();
                List<Throwable> errors = new CopyOnWriteArrayList<>();
                for (int i = 0; i < 3; i++) {
                    flights.load("WEB", () -> {
                        loads.incrementAndGet();
                        return database.asMono();
                    }).subscribe(value -> { }, errors::add);
                }
                database.tryEmitError(new IllegalStateException("database unavailable"));

                assertThat(errors).hasSize(3);
                StepVerifier.create(flights.load("WEB", () -> Mono.just("recovered"))).expectNext("recovered").verifyComplete();
                assertThat(loads).hasValue(1);
            }
        }
      narrative_explanation: Proves sharing, that finished and failed loads are not reused, that the database read is cancelled only when the last waiting caller leaves, and that once one caller gives up while another still waits, a new caller gets a fresh read (two reads in total) while the earlier read is cancelled only when its last caller leaves.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-010-01
    validates_target_ids:
    - TGT-010-01
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  - target_id: TGT-010-05
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/service/ConfigServicesCoalescingTest.java
      symbol: ConfigServicesCoalescingTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/service/ConfigServicesCoalescingTest.java
      target_symbol: ConfigServicesCoalescingTest
      replaces_or_updates_evidence_ids:
      - EV-F-010-01
      - EV-F-010-02
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.service;

        import com.github.benmanes.caffeine.cache.Caffeine;
        import com.safeway.ocrr.domain.ChannelConfig;
        import com.safeway.ocrr.domain.PolicyConfig;
        import com.safeway.ocrr.entity.ChannelConfigEntity;
        import com.safeway.ocrr.entity.PolicyConfigEntity;
        import com.safeway.ocrr.repository.ChannelConfigRepository;
        import com.safeway.ocrr.repository.PolicyConfigRepository;
        import org.junit.jupiter.api.Test;
        import org.springframework.test.util.ReflectionTestUtils;
        import reactor.core.publisher.Flux;
        import reactor.core.publisher.Sinks;

        import java.util.List;
        import java.util.concurrent.CopyOnWriteArrayList;
        import java.util.concurrent.atomic.AtomicInteger;

        import static org.assertj.core.api.Assertions.assertThat;
        import static org.mockito.Mockito.mock;
        import static org.mockito.Mockito.when;

        class ConfigServicesCoalescingTest {

            @Test
            void concurrentMissesForOneChannelCauseOneRepositoryCall() {
                ChannelConfigRepository repository = mock(ChannelConfigRepository.class);
                ChannelConfigEntity entity = mock(ChannelConfigEntity.class);
                when(entity.getChannel()).thenReturn("WEB");
                when(entity.getRuleExpression()).thenReturn("true");
                Sinks.Many<ChannelConfigEntity> rows = Sinks.many().unicast().onBackpressureBuffer();
                AtomicInteger calls = new AtomicInteger();
                when(repository.findByChannelAndIsActiveTrueOrderByRuleOrderAsc("WEB"))
                        .thenReturn(Flux.defer(() -> {
                            calls.incrementAndGet();
                            return rows.asFlux();
                        }));

                ChannelConfigService service = new ChannelConfigService();
                ReflectionTestUtils.setField(service, "channelConfigRepository", repository);
                ReflectionTestUtils.setField(service, "channelConfigCache", Caffeine.newBuilder().build());

                List<ChannelConfig> received = new CopyOnWriteArrayList<>();
                for (int i = 0; i < 5; i++) {
                    service.getChannelConfigurationByChannel("WEB").subscribe(received::add);
                }
                rows.tryEmitNext(entity);
                rows.tryEmitComplete();

                assertThat(calls).hasValue(1);
                assertThat(received).hasSize(5).allSatisfy(config -> assertThat(config.getChannel()).isEqualTo("WEB"));
            }

            @Test
            void concurrentMissesForAllPoliciesCauseOneRepositoryCall() {
                PolicyConfigRepository repository = mock(PolicyConfigRepository.class);
                PolicyConfigEntity entity = mock(PolicyConfigEntity.class);
                when(entity.getPolicyGroup()).thenReturn("Standard");
                when(entity.getRuleExpression()).thenReturn("true");
                Sinks.Many<PolicyConfigEntity> rows = Sinks.many().unicast().onBackpressureBuffer();
                AtomicInteger calls = new AtomicInteger();
                when(repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc())
                        .thenReturn(Flux.defer(() -> {
                            calls.incrementAndGet();
                            return rows.asFlux();
                        }));

                PolicyConfigService service = new PolicyConfigService();
                ReflectionTestUtils.setField(service, "repository", repository);
                ReflectionTestUtils.setField(service, "policyConfigCache", Caffeine.newBuilder().build());

                List<PolicyConfig> received = new CopyOnWriteArrayList<>();
                for (int i = 0; i < 5; i++) {
                    service.getAllPolicy().subscribe(received::add);
                }
                rows.tryEmitNext(entity);
                rows.tryEmitComplete();

                assertThat(calls).hasValue(1);
                assertThat(received).hasSize(5).allSatisfy(policy -> assertThat(policy.getPolicyGroup()).isEqualTo("Standard"));
            }
        }
      narrative_explanation: 'Shows the end-to-end effect on both services: five simultaneous misses for one channel, or for all policies, produce one repository call and five identical results.'
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-010-02
    - TGT-010-03
    validates_target_ids:
    - TGT-010-02
    - TGT-010-03
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-010-04
    test_symbol: SingleFlightTest
    validates_target_ids:
    - TGT-010-01
    priority: P2
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  - test_target_id: TGT-010-05
    test_symbol: ConfigServicesCoalescingTest
    validates_target_ids:
    - TGT-010-02
    - TGT-010-03
    priority: P2
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - Five concurrent misses for one key cause one repository call and all five callers receive the same rules.
  - After a read finishes, the next miss reads again (only the cache stores results).
  - When the last waiting caller cancels, the shared database read is cancelled (as an unshared read is today) and the next caller starts a new read; while another caller still waits, the read continues.
  - When one caller gives up while another still waits, a caller arriving afterwards starts its own read (two reads in total) instead of joining the possibly stuck one; the earlier read is cancelled when its last caller leaves.
  - Errors, retries and messages of both services are unchanged.
  validation_commands:
  - mvn -f source/pom.xml -Dtest=SingleFlightTest,ConfigServicesCoalescingTest test
  risks:
  - 'A caller that gives up while others still wait does not cancel the shared read: the read keeps its connection until the last caller that joined it leaves, bounded by those callers'' own deadlines, and all of them fail with it where today only the request on the stuck connection fails. From the first give-up on, new callers start a fresh read instead of joining it, so a stuck read never holds later requests; under repeated give-ups one key can have several reads in flight, never more than one per request as today.'
  compatibility_considerations:
  - The 'fetching from db' warning is now logged once per shared read instead of once per request.
  rollback_considerations:
  - Revert the two service methods to the composed versions without SingleFlight.
  depends_on_change_ids:
  - CHANGE-AA-003
  - CHANGE-AA-004
  required_by_change_ids: []
  release_gates: []
  approval_summary: []
  open_questions: []
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-011: Replace the committed database username and password of the local profile with environment placeholders, and add a test that fails when configuration files contain literal credential values; rotating the exposed credentials is an external action.

* Finding `F-011` (non_resiliency, severity critical), primary control `AKS-ISTIO-016`; priority **P2** under `P2-NR-001`; wave 2; complexity low.
* Allowed now (amended): TGT-011-01. Withdrawn: TGT-011-02. Approval pending: none. Targeted discovery: none.
* Depends on: none. Required by: none.
* Human SME amendment: AMEND-2026-12-01-004 (content). Not in a P0/P1 Step 4 selection.

#### SME Amendment: CHANGE-AA-011

```yaml
sme_amendment:
  change_id: CHANGE-AA-011
  amendment_ids: [AMEND-2026-12-01-004]
  priority_changed: false
  classification_changed: false
  wave_changed: false
  amended_objective: Stop committing database credentials.
  amended_what_this_solves: The repository and the jar no longer carry usable database credentials.
  allowed_target_ids: [TGT-011-01]
  approval_pending_target_ids: []
  withdrawn_target_ids: [TGT-011-02]
  targeted_discovery_target_ids: []
  target_amendments:
  - target_id: TGT-011-01
    disposition: retained
    implementation_allowed_after_amendment: true
    illustrative_code: |
      # Illustrative proposal only.
      # Only the two credential lines change; the db.url line stays as it is.
      db:
       username: ${OCRR_LOCAL_DB_USERNAME}
       password: ${OCRR_LOCAL_DB_PASSWORD}
    narrative_explanation: Keep the one-space indentation under db. Local runs need both variables set; without them the application stops at startup instead of using committed credentials.
  - target_id: TGT-011-02
    disposition: withdrawn
    implementation_allowed_after_amendment: false
    reason: The SME removed the committed-credentials build test from the final recommendation.
  amended_proposed_tests: []
  amended_acceptance_criteria:
  - application-local.yml contains no credential values; db.username and db.password reference OCRR_LOCAL_DB_USERNAME and OCRR_LOCAL_DB_PASSWORD with no default.
  - The exposed credentials are rotated (external action, recorded as a release gate).
  amended_validation_commands:
  - mvn -f source/pom.xml test (full suite stays green; the local profile is not used by tests)
  release_gates_unchanged: true
  amended_rollback_considerations:
  - Never undo by restoring the literal values; restore at most a placeholder reference.
```

Pre-amendment change record (version 1.0, retained for history; superseded where the amendment above differs):

```yaml
change:
  change_id: CHANGE-AA-011
  sme_amendment_ref: 'AMEND-2026-12-01-004 (see SME Amendment: CHANGE-AA-011; authoritative)'
  disposition: planned
  plan_version: '1.1'
  finding_ids:
  - F-011
  primary_finding_id: F-011
  primary_control_id: AKS-ISTIO-016
  related_control_ids: []
  category: committed_credentials
  severity_from_step2: critical
  assessment_domains:
  - application_code
  - application_configuration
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
    classification_rationale: Credential exposure is a security concern; no failure scenario affecting availability, failover or recovery is established.
  resiliency_related: false
  priority:
    value: P2
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P2-NR-001
    secondary_rule_ids: []
    rationale: 'Non-resiliency security finding: application-local.yml commits working database credentials and ships inside the jar. The weakness is material and warrants planned remediation; non-resiliency findings are capped at P2, so the security impact makes it P2 (P2-NR-001) rather than P3.'
    p0_elevation_evaluation: 'Not evaluated for P0/P1: non-resiliency findings may only use P2 or P3 (P0-SEC-001/P1-SEC-001 are not available to a non-resiliency finding).'
    severity_used_as_sole_input: false
    calculated_priority: P2
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 2
  complexity: low
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-011-01
    approval_pending_target_ids: []
    withdrawn_target_ids:
    - TGT-011-02
    targeted_discovery_target_ids: []
    amended_by: AMEND-2026-12-01-004
    pre_amendment_allowed_target_ids: [TGT-011-01, TGT-011-02]
    rule: Step 4 implements only the allowed_target_ids above; withdrawn targets are never implemented.
  objective: Stop committing database credentials and prevent their return.
  existing_behavior:
    description: application-local.yml (profile local) contains literal db.username and db.password values (redacted in the evidence) next to the dev db.url; the file is packaged under src/main/resources.
    observed_behavior_step2: source/src/main/resources/application-local.yml (profile local) contains literal db.username and db.password values for the dev Azure SQL server alongside a db.url with encrypt=true and trustServerCertificate=true. Values are redacted in this artifact. The file is packaged under src/main/resources.
    risk_statement_step2: Anyone with repository or artifact access can read working database credentials; the file ships inside the application jar.
    required_behavior_step2: No credential values are committed; the local profile reads credentials from environment variables or a developer secret store, and the exposed credentials are rotated.
    validation_expectation_step2: A repository secret scan finds no credential values in configuration files.
    evidence_boundary_step2: The finding concerns the committed secret. The dev host and trustServerCertificate=true are scoped to profile local and are recorded as observations only; the production endpoint and TLS options remain an evidence gap (EG-005, CSF-001).
    evidence:
    - evidence_id: EV-F-011-01
      inventory_evidence_ref: EV-A-039
      evidence_origin: repository_owned
      repository_path: source/src/main/resources/application-local.yml
      symbol: 'db:'
      source_language: yaml
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: redacted_excerpt
        value: a70799ed235d65ba178d4336f9b6a6bc85b5024e2dcb13db9f7408f89178eb51
      source_file_sha256: d3760f0121d44617d2ddcfa4dd9ad1cb7f8234b86439c374fa1c3053f7169c3f
      original_line_range:
        start_line: 5
        end_line: 8
        status: exact
      evidence_purpose: primary
      redaction: db.username and db.password values replaced with <redacted> before hashing
      original_source_excerpt: "db:\r\n url: 'r2dbc:sqlserver://ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433/ocrr-omni-dev-westus-sqldb-01?encrypt=true&trustServerCertificate=true&hostNameInCertificate=*.database.windows.net'\r\n username: <redacted>\r\n password: <redacted>"
      line_numbers_authoritative: false
  proposed_behavior: The local profile reads OCRR_LOCAL_DB_USERNAME and OCRR_LOCAL_DB_PASSWORD from the environment (no default), and CommittedCredentialsTest fails when any src/main/resources configuration file sets a username or password to a literal value. The exposed credentials must be rotated by the database owner.
  what_this_solves: The repository and the jar no longer carry usable database credentials, and a regression is caught by the build.
  operating_scenario_impact: Not a resiliency change; no runtime behavior changes outside the local profile.
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: aks-istio
    effective_scope: in_scope
    step2_scope_record: in_scope (Step 2 finding dependency_context)
    remediation_allowed: true
    source: Step 1 shared_service_scope_resolution preserved in the Step 2 review and the finding dependency_context
  related_step2_items:
  - EG-005
  - OBS-004
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/src/main/resources/application-local.yml
  - source/src/test/java/com/safeway/ocrr/config/CommittedCredentialsTest.java
  new_files:
  - source/src/test/java/com/safeway/ocrr/config/CommittedCredentialsTest.java
  configuration_changes:
  - TGT-011-01
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-011-01
  - TGT-011-02
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-011-01
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/application-local.yml
      symbol: db.username / db.password
      target_state: existing_file
      anchor_evidence_id: EV-F-011-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-A-039
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: redacted_excerpt
        value: a70799ed235d65ba178d4336f9b6a6bc85b5024e2dcb13db9f7408f89178eb51
      original_line_range:
        start_line: 5
        end_line: 8
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-011-01
      original_source_excerpt: "db:\r\n url: 'r2dbc:sqlserver://ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433/ocrr-omni-dev-westus-sqldb-01?encrypt=true&trustServerCertificate=true&hostNameInCertificate=*.database.windows.net'\r\n username: <redacted>\r\n password: <redacted>"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/main/resources/application-local.yml
      target_symbol: db.username / db.password
      replaces_or_updates_evidence_ids:
      - EV-F-011-01
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        # Only the two credential lines change; the db.url line stays as it is.
        db:
         username: ${OCRR_LOCAL_DB_USERNAME}
         password: ${OCRR_LOCAL_DB_PASSWORD}
      narrative_explanation: Keeps the file's one-space indentation under db. No default is given, so a local run without the variables fails at startup instead of using a committed value.
      discovery_required_reason: null
      unresolved_inputs:
      - Developers' local credential source (environment variables or a developer secret store)
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - Developers' local credential source (environment variables or a developer secret store)
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-011-02
    blocked_by: []
    release_gate: null
  - target_id: TGT-011-02
    sme_amendment: {amendment_id: AMEND-2026-12-01-004, disposition: withdrawn, implementation_allowed_after_amendment: false}
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/config/CommittedCredentialsTest.java
      symbol: CommittedCredentialsTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/config/CommittedCredentialsTest.java
      target_symbol: CommittedCredentialsTest
      replaces_or_updates_evidence_ids:
      - EV-F-011-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import org.junit.jupiter.api.Test;

        import java.io.IOException;
        import java.io.UncheckedIOException;
        import java.nio.file.Files;
        import java.nio.file.Path;
        import java.util.List;
        import java.util.regex.Pattern;
        import java.util.stream.Stream;

        import static org.junit.jupiter.api.Assertions.assertTrue;

        class CommittedCredentialsTest {

            // A username or password key whose value is not a ${...} placeholder (YAML "key: value" or properties "key=value").
            private static final Pattern LITERAL_CREDENTIAL = Pattern.compile(
                    "^[ \\t]*(?:[\\w.-]*\\.)?(username|password)[ \\t]*[:=][ \\t]*(?!\\$\\{)[^\\s#]",
                    Pattern.CASE_INSENSITIVE | Pattern.MULTILINE);

            @Test
            void configurationFilesTakeCredentialsFromTheEnvironment() throws IOException {
                try (Stream<Path> files = Files.list(Path.of("src/main/resources"))) {
                    List<String> offenders = files
                            .filter(path -> path.toString().matches(".*\\.(ya?ml|properties)$"))
                            .filter(path -> LITERAL_CREDENTIAL.matcher(read(path)).find())
                            .map(path -> path.getFileName().toString())
                            .toList();
                    // Only file names are reported, never the matched values.
                    assertTrue(offenders.isEmpty(), () -> "Literal credential values in " + offenders);
                }
            }

            private static String read(Path path) {
                try {
                    return Files.readString(path);
                } catch (IOException e) {
                    throw new UncheckedIOException(e);
                }
            }
        }
      narrative_explanation: Scans the packaged configuration files for username or password keys with literal values and reports only file names, so a failure never prints a secret.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-011-01
    validates_target_ids:
    - TGT-011-01
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-011-02
    test_symbol: CommittedCredentialsTest
    validates_target_ids:
    - TGT-011-01
    priority: P2
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - application-local.yml contains no credential values; db.username and db.password reference environment variables.
  - CommittedCredentialsTest passes on the changed files and fails when a literal password is added to a configuration file.
  - The exposed credentials are rotated (external action, recorded as a release gate).
  validation_commands:
  - mvn -f source/pom.xml -Dtest=CommittedCredentialsTest test
  risks:
  - Developers using the local profile must set OCRR_LOCAL_DB_USERNAME and OCRR_LOCAL_DB_PASSWORD; without them the local profile fails at startup.
  - Removing the values does not remove them from history or from previously built artifacts; rotation is required.
  compatibility_considerations:
  - Non-local profiles are unaffected (their credentials are delivered by the Config Server).
  rollback_considerations:
  - Not recommended; developers can supply the values through environment variables instead.
  depends_on_change_ids: []
  required_by_change_ids: []
  release_gates:
  - Database owner rotates the exposed dev credentials (external).
  approval_summary: []
  open_questions:
  - id: OQ-3A-011
    question: Who rotates the exposed dev database credentials, and by when?
    owner: database_owner
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

### CHANGE-AA-012: Add the deployment region to every metric as a common tag and the region and instance to every log line, both only when the deployment provides them, so log lines stay unchanged while they are unset.

* **Disposition: rejected by Human SME (AMEND-2026-12-01-003); implementation_status not_approved. No target of this change may be implemented; it appears in no priority, wave or Step 4 selector index.**
* Finding `F-012` (non_resiliency, severity medium), primary control `APP-AA-015`; priority **P3** under `P3-NR-001` (retained for history, not scheduled); wave none (was 2); complexity low.
* Allowed now: none (pre-amendment: TGT-012-01, TGT-012-02, TGT-012-03). Approval pending: none. Targeted discovery: none.
* Depends on: none. Required by: none.

```yaml
sme_amendment:
  change_id: CHANGE-AA-012
  amendment_ids: [AMEND-2026-12-01-003]
  disposition: rejected
  implementation_status: not_approved
  implementation_allowed_after_amendment: false
  allowed_target_ids: []
  rejected_target_ids: [TGT-012-01, TGT-012-02, TGT-012-03]
  withdrawn_release_gates: all release gates of this change
  step2_finding_status_changed: false
  controls_remaining_non_compliant: [APP-AA-015, AKS-ISTIO-013]
  approved_by: Human SME reviewer
  approved_at: '2026-12-01'
```

Pre-amendment change record (version 1.0, retained for history; not approved for implementation):

```yaml
change:
  change_id: CHANGE-AA-012
  disposition: rejected
  implementation_status_after_amendment: not_approved
  implementation_allowed_after_amendment: false
  sme_amendment_ref: AMEND-2026-12-01-003
  plan_version: '1.1'
  finding_ids:
  - F-012
  primary_finding_id: F-012
  primary_control_id: APP-AA-015
  related_control_ids:
  - AKS-ISTIO-013
  category: telemetry_identity
  severity_from_step2: medium
  assessment_domains:
  - application_code
  - application_configuration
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
    non_resiliency_category: other
    classification_rationale: Telemetry improvements default to non_resiliency; repository evidence does not show that the gap prevents failure detection or failover verification, because platform enrichment may supply the region.
  resiliency_related: false
  priority:
    value: P3
    policy_id: AA-REMEDIATION-PRIORITY
    policy_version: 1.3.0
    rule_id: P3-NR-001
    secondary_rule_ids: []
    rationale: 'Non-resiliency telemetry enhancement: logs and metrics carry no region or instance identity, but platform log collectors may add it and the evidence does not show that failure detection depends on it (Step 2 classification non_resiliency). P3-NR-001 covers telemetry enhancement when no material impact requiring P2 is established.'
    p0_elevation_evaluation: 'Not evaluated for P0/P1: non-resiliency findings may only use P2 or P3.'
    severity_used_as_sole_input: false
    calculated_priority: P3
    override_applied: false
    override_priority: null
    override_reason: null
    override_approved_by: null
    override_approved_at: null
  implementation_wave: 2
  complexity: low
  implementation_status: proposed
  implementation_allowed_in_planning_phase: false
  implementation_allowed: true
  implementation_allowed_scope:
    allowed_target_ids:
    - TGT-012-01
    - TGT-012-02
    - TGT-012-03
    approval_pending_target_ids: []
    targeted_discovery_target_ids: []
    rule: Step 4 implements only targets whose change_boundary.implementation_allowed is true; gated and discovery targets wait for their approval or decision record.
  objective: Make application telemetry attributable to a region and instance after a regional switchover, with bounded cardinality.
  existing_behavior:
    description: application.yml defines no logging pattern, MDC field or meter tag; no code reads a region or instance value.
    observed_behavior_step2: application.yml defines no logging pattern, MDC field or meter tag; MDC use count is 0 and no code reads a region or instance value. Log lines identify requestId, uuid and source only.
    risk_statement_step2: Without platform-side enrichment, logs and metrics from westus2 and westus cannot be told apart by the application's own telemetry after a regional switchover.
    required_behavior_step2: Telemetry includes a deployment-injected region (and instance) dimension with bounded cardinality.
    validation_expectation_step2: A logging test shows the region value from configuration appears in log output.
    evidence_boundary_step2: Platform log collectors may add cluster or region metadata; that is external and not asserted.
    evidence:
    - evidence_id: EV-F-012-01
      inventory_evidence_ref: EV-H-010
      evidence_origin: repository_owned
      repository_path: source/src/main/resources/application.yml
      symbol: application.yml (whole file)
      source_language: yaml
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: c2c4096c4ece3e626dda8d11186134e3bb633dee978e663481ec7da1042ecd9b
      source_file_sha256: ebc0ed1bdffd917663ebd96edc92b585cd382761bd59a31de2e24b4d6ab05a43
      original_line_range:
        start_line: 1
        end_line: 27
        status: exact
      evidence_purpose: primary
      redaction: none
      original_source_excerpt: "spring:\r\n  application:\r\n    name: ocrr-refund-qualification\r\nserver:\r\n  compression:\r\n    enabled: true\r\n    min-response-size: 1024\r\n  port: 7878\r\n\r\n\r\nrefund-qualification:\r\n  sla-days: 2\r\n  cohort-mapping:\r\n    Standard: Low\r\n    Moderate: Medium\r\n    Restricted: High\r\n  log-sampling-enabled: false\r\n  log-sample-rate: 0.1\r\n  polciy-approved-reason-codes:\r\n    '1000016' : 'NO_SHOW'\r\n    '1000040' : 'CUSTOMER_ CANCELLED'\r\n    '1000045' : 'DELIVERED_WRONG_ADDRESS'\r\n    '1000041' : 'UNDELIVERABLE'\r\n\r\npoolInitialSize: 1\r\npoolMaxSize: 10\r\nmaxIdleTime: 20"
      line_numbers_authoritative: false
    - evidence_id: EV-F-012-02
      inventory_evidence_ref: EV-B-025
      evidence_origin: repository_owned
      repository_path: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
      symbol: onErrorResume
      source_language: java
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: 9857c82c342cf5bb0d77734c8f91ffc4ba522de9a9639d12bc7f396a962cc9c8
      source_file_sha256: 2e92bf33e090efa90e731c1a92d77e61a8ddeba6be05932dd5f3fe59cdeb3d22
      original_line_range:
        start_line: 45
        end_line: 67
        status: exact
      evidence_purpose: supporting
      redaction: none
      original_source_excerpt: "    public Mono<CustomerCohortResponse> getCustomerCohort(String requestId, String source, String uuid) {\r\n        if (isBlank(requestId) || isBlank(source) || isBlank(uuid)) {\r\n            log.error(\"Cohort validation failed for \" + SUFFIX, requestId, uuid, source);\r\n            return Mono.error(new IllegalArgumentException(\"Invalid cohort request parameters\"));\r\n        }\r\n\r\n        log.info(FETCHING_COHORT_MSG, requestId, uuid, source);\r\n        Instant startTime = Instant.now();\r\n\r\n        return cohortRepository.findByCustomerUuid(uuid)\r\n                .map(entity -> toCohortResponse(requestId, entity))\r\n                .doOnNext(resp -> log.info(SUCCESS_COHORT_MSG, requestId, uuid, source))\r\n                .switchIfEmpty(Mono.fromCallable(() -> defaultCohortResponse(requestId, uuid, source))\r\n                        .doOnNext(resp -> log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source)))\r\n                .onErrorResume(throwable -> {\r\n                    log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());\r\n                    return Mono.just(defaultCohortResponse(requestId, uuid, source));\r\n                })\r\n                .doFinally(signalType -> {\r\n                    long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();\r\n                    log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);\r\n                });\r\n    }"
      line_numbers_authoritative: false
  proposed_behavior: ocrr.telemetry.region (OCRR_REGION) and ocrr.telemetry.instance (HOSTNAME, the pod name on Kubernetes) are bound from the deployment. A MeterFilter adds the tag region to every meter when the region is set. logging.pattern.level appends region=<region> and instance=<instance> after the level, each only when set, so the log format is unchanged while both are blank.
  what_this_solves: Metrics and logs from the two regions can be told apart by the application's own telemetry after a switchover.
  operating_scenario_impact: Not a resiliency change. After a switchover from westus2 to westus, telemetry shows which region served each request once OCRR_REGION is set per region; no region name is hard-coded.
  kafka_scenario_context: null
  kafka_scenario_note: 'Kafka is not used (Step 1 and Step 2: kafka_scenario not_applicable); no Kafka scenario is preserved or changed.'
  remediation_scope_validation:
  - service_key: not_applicable
    effective_scope: not_applicable
    remediation_allowed: true
    source: The finding names no shared service (Step 2 dependency_context not_applicable); the change touches repository-owned code and configuration only.
  related_step2_items:
  - EG-002
  - EG-007
  controls_not_remediated_by_this_change: []
  affected_files:
  - source/src/main/java/com/safeway/ocrr/config/TelemetryConfig.java
  - source/src/main/resources/application.yml
  - source/src/test/java/com/safeway/ocrr/config/TelemetryConfigTest.java
  new_files:
  - source/src/main/java/com/safeway/ocrr/config/TelemetryConfig.java
  - source/src/test/java/com/safeway/ocrr/config/TelemetryConfigTest.java
  configuration_changes:
  - TGT-012-02
  dependency_changes: []
  illustrative_code_blocks:
  - TGT-012-01
  - TGT-012-02
  - TGT-012-03
  target_record_collection: proposed_implementations
  proposed_implementations:
  - target_id: TGT-012-01
    target_kind: source
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/java/com/safeway/ocrr/config/TelemetryConfig.java
      symbol: TelemetryConfig.regionTagMeterFilter
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/main/java/com/safeway/ocrr/config/TelemetryConfig.java
      target_symbol: TelemetryConfig.regionTagMeterFilter
      replaces_or_updates_evidence_ids:
      - EV-F-012-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import io.micrometer.core.instrument.Tags;
        import io.micrometer.core.instrument.config.MeterFilter;
        import org.springframework.beans.factory.annotation.Value;
        import org.springframework.context.annotation.Bean;
        import org.springframework.context.annotation.Configuration;
        import org.springframework.util.StringUtils;

        @Configuration
        public class TelemetryConfig {

            /** Adds the deployment region to every meter; without a region the filter leaves meters unchanged. */
            @Bean
            public MeterFilter regionTagMeterFilter(@Value("${ocrr.telemetry.region:}") String region) {
                if (StringUtils.hasText(region)) {
                    return MeterFilter.commonTags(Tags.of("region", region));
                }
                // A filter with only default methods neither renames nor accepts or denies meters.
                return new MeterFilter() {
                };
            }
        }
      narrative_explanation: Spring Boot applies MeterFilter beans to every meter registry. The no-region branch returns a neutral filter rather than MeterFilter.accept(), which would override deny filters configured elsewhere. Instance identity is left to the scrape target labels and the log pattern to keep metric cardinality bounded.
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      capability: metrics
      approved_library: micrometer
      approval_source: approved_libraries_governance
      approval_status: approved
      repository_availability: available
      version_source: parent_pom
      dependency_change_required: false
      unresolved_inputs: []
    depends_on_target_ids: []
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-012-03
    blocked_by: []
    release_gate: null
  - target_id: TGT-012-02
    target_kind: configuration
    assessment_domain: application_configuration
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/main/resources/application.yml
      symbol: ocrr.telemetry.region / instance; logging.pattern.level
      target_state: existing_file
      anchor_evidence_id: EV-F-012-01
      anchor_evidence_source: step2_review
      inventory_evidence_ref: EV-H-010
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
        - Source files use CRLF line terminators; original_source_excerpt preserves them exactly (YAML double-quoted scalar) and excludes the terminator of the final line.
      source_fingerprint:
        algorithm: sha256
        normalization: exact_utf8_excerpt
        fingerprint_scope: exact_excerpt
        value: c2c4096c4ece3e626dda8d11186134e3bb633dee978e663481ec7da1042ecd9b
      original_line_range:
        start_line: 1
        end_line: 27
        status: exact
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: EV-F-012-01
      original_source_excerpt: "spring:\r\n  application:\r\n    name: ocrr-refund-qualification\r\nserver:\r\n  compression:\r\n    enabled: true\r\n    min-response-size: 1024\r\n  port: 7878\r\n\r\n\r\nrefund-qualification:\r\n  sla-days: 2\r\n  cohort-mapping:\r\n    Standard: Low\r\n    Moderate: Medium\r\n    Restricted: High\r\n  log-sampling-enabled: false\r\n  log-sample-rate: 0.1\r\n  polciy-approved-reason-codes:\r\n    '1000016' : 'NO_SHOW'\r\n    '1000040' : 'CUSTOMER_ CANCELLED'\r\n    '1000045' : 'DELIVERED_WRONG_ADDRESS'\r\n    '1000041' : 'UNDELIVERABLE'\r\n\r\npoolInitialSize: 1\r\npoolMaxSize: 10\r\nmaxIdleTime: 20"
    proposed_implementation:
      illustrative_code_status: generated
      source_language: yaml
      target_repository_path: source/src/main/resources/application.yml
      target_symbol: ocrr.telemetry.region / instance; logging.pattern.level
      replaces_or_updates_evidence_ids:
      - EV-F-012-01
      label: Illustrative proposal only.
      illustrative_code: |
        # Illustrative proposal only.
        # Added at the root of application.yml.
        ocrr:
          telemetry:
            region: ${OCRR_REGION:}
            instance: ${HOSTNAME:}
        logging:
          pattern:
            # Each %replace removes its own "key=" when the value is blank, so with both unset the pattern renders as %5p.
            level: "%replace(%replace(%5p region=${ocrr.telemetry.region:}){' region=$', ''} instance=${ocrr.telemetry.instance:}){' instance=$', ''}"
      narrative_explanation: 'Region and instance come only from the deployment (OCRR_REGION, and HOSTNAME which Kubernetes sets to the pod name); nothing is hard-coded. Precedence basis: Config Server values for logging.pattern.level or ocrr.telemetry.* would override these repository values.'
      discovery_required_reason: null
      unresolved_inputs:
      - OCRR_REGION value per region in the deployment values
    change_boundary:
      classification: supporting_configuration
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs:
      - OCRR_REGION value per region in the deployment values
    library_resolution:
      applicability: not_applicable
      reason: Uses only libraries the application already uses as its platform (Spring Boot, Spring Framework, Reactor operators, R2DBC SPI and r2dbc-pool settings, Caffeine, Lombok, JUnit, Mockito, AssertJ); no governed resiliency, observability or testing capability library is selected (PLAN-INTERP-001).
    depends_on_target_ids:
    - TGT-012-01
    validates_target_ids: []
    validated_by_test_target_ids:
    - TGT-012-03
    blocked_by: []
    release_gate: null
  - target_id: TGT-012-03
    target_kind: test
    assessment_domain: application_code
    repository_ownership: repository_owned
    external_config_owned: false
    target:
      repository_path: source/src/test/java/com/safeway/ocrr/config/TelemetryConfigTest.java
      symbol: TelemetryConfigTest
      target_state: new_file
      anchor_evidence_id: not_applicable
      anchor_evidence_source: not_applicable
      assessment_snapshot:
        type: workspace_snapshot
        identifier: sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496
        provenance: workspace_generated
        git_commit_sha: not_applicable
        dirty_worktree: not_applicable
        captured_at: '2026-11-19T13:02:19-08:00'
        limitations:
        - No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created.
        - Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer.
      source_fingerprint: not_applicable
      original_line_range: not_applicable
      line_numbers_authoritative: false
      targeting_precedence:
      - repository_path
      - symbol
      - original_source_excerpt
      - source_fingerprint
      - assessment_snapshot
      - original_line_range
    current_implementation:
      evidence_id: not_applicable
      original_source_excerpt: not_applicable
      evidence_note: New file; no current implementation exists.
    proposed_implementation:
      illustrative_code_status: generated
      source_language: java
      target_repository_path: source/src/test/java/com/safeway/ocrr/config/TelemetryConfigTest.java
      target_symbol: TelemetryConfigTest
      replaces_or_updates_evidence_ids:
      - EV-F-012-01
      label: Illustrative proposal only.
      illustrative_code: |
        // Illustrative proposal only.
        package com.safeway.ocrr.config;

        import ch.qos.logback.classic.Level;
        import ch.qos.logback.classic.LoggerContext;
        import ch.qos.logback.classic.PatternLayout;
        import ch.qos.logback.classic.spi.LoggingEvent;
        import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
        import org.junit.jupiter.api.Test;
        import org.slf4j.LoggerFactory;
        import org.springframework.boot.env.YamlPropertySourceLoader;
        import org.springframework.core.env.MapPropertySource;
        import org.springframework.core.env.MutablePropertySources;
        import org.springframework.core.env.StandardEnvironment;
        import org.springframework.core.io.ClassPathResource;

        import java.io.IOException;
        import java.util.Map;

        import static org.assertj.core.api.Assertions.assertThat;

        class TelemetryConfigTest {

            @Test
            void metersCarryTheDeploymentRegion() {
                SimpleMeterRegistry registry = new SimpleMeterRegistry();
                registry.config().meterFilter(new TelemetryConfig().regionTagMeterFilter("region-a"));
                registry.counter("ocrr.test").increment();

                assertThat(registry.get("ocrr.test").counter().getId().getTag("region")).isEqualTo("region-a");
            }

            @Test
            void metersHaveNoRegionTagWhenTheRegionIsNotSet() {
                SimpleMeterRegistry registry = new SimpleMeterRegistry();
                registry.config().meterFilter(new TelemetryConfig().regionTagMeterFilter(""));
                registry.counter("ocrr.test").increment();

                assertThat(registry.get("ocrr.test").counter().getId().getTag("region")).isNull();
            }

            @Test
            void logLinesCarryRegionAndInstanceOnlyWhenSet() throws IOException {
                assertThat(render(Map.of("OCRR_REGION", "region-a", "HOSTNAME", "pod-1"))).isEqualTo(" INFO region=region-a instance=pod-1 hello");
                assertThat(render(Map.of("HOSTNAME", "pod-1"))).isEqualTo(" INFO instance=pod-1 hello");
                assertThat(render(Map.of())).isEqualTo(" INFO hello");
            }

            private static String render(Map<String, Object> deploymentValues) throws IOException {
                StandardEnvironment environment = new StandardEnvironment();
                MutablePropertySources sources = environment.getPropertySources();
                sources.remove(StandardEnvironment.SYSTEM_ENVIRONMENT_PROPERTY_SOURCE_NAME);
                sources.remove(StandardEnvironment.SYSTEM_PROPERTIES_PROPERTY_SOURCE_NAME);
                sources.addFirst(new MapPropertySource("deployment", deploymentValues));
                new YamlPropertySourceLoader().load("application.yml", new ClassPathResource("application.yml")).forEach(sources::addLast);

                LoggerContext context = (LoggerContext) LoggerFactory.getILoggerFactory();
                PatternLayout layout = new PatternLayout();
                layout.setContext(context);
                layout.setPattern(environment.getProperty("logging.pattern.level") + " %m");
                layout.start();
                LoggingEvent event = new LoggingEvent("test", context.getLogger("test"), Level.INFO, "hello", null, null);
                return layout.doLayout(event);
            }
        }
      narrative_explanation: Checks the meter tag with and without a region and renders the repository's level pattern through Logback with region and instance set, only instance set, and neither set (identical to the default %5p).
      discovery_required_reason: null
      unresolved_inputs: []
    change_boundary:
      classification: test_only
      existing_business_behavior_preserved: true
      security_and_privacy_behavior_preserved: true
      external_interaction_pattern_changed: false
      approval_required: false
      approval:
        status: not_required
        decision_id: not_applicable
        approved_by: not_applicable
        approved_at: not_applicable
        required_approvers: []
        approval_reason: null
      implementation_allowed: true
      unresolved_inputs: []
    library_resolution:
      capability: metrics
      approved_library: micrometer
      approval_source: approved_libraries_governance
      approval_status: approved
      repository_availability: available
      version_source: parent_pom
      dependency_change_required: false
      unresolved_inputs: []
    depends_on_target_ids:
    - TGT-012-01
    - TGT-012-02
    validates_target_ids:
    - TGT-012-01
    - TGT-012-02
    validated_by_test_target_ids: []
    blocked_by: []
    release_gate: null
  proposed_tests:
  - test_target_id: TGT-012-03
    test_symbol: TelemetryConfigTest
    validates_target_ids:
    - TGT-012-01
    - TGT-012-02
    priority: P3
    priority_basis: behavior_validation_tests_inherit_behavior_priority
    implementation_allowed: true
    blocked_by: []
  acceptance_criteria:
  - With OCRR_REGION set, every meter has the tag region with that value; unset adds no tag.
  - With region and instance set, log lines contain 'region=<value> instance=<value>' after the level; with both blank, the level pattern renders exactly like Spring Boot's default %5p.
  validation_commands:
  - mvn -f source/pom.xml -Dtest=TelemetryConfigTest test
  risks:
  - If ocrr-common-core supplies its own Logback configuration (EG-007), the level pattern may not be used; the metric tag still applies.
  - Server-delivered logging.* values, if any, override the repository pattern (Config Server precedence).
  compatibility_considerations:
  - Log format is unchanged while OCRR_REGION and HOSTNAME are blank; metric names are unchanged.
  rollback_considerations:
  - Unset OCRR_REGION, or remove the logging.pattern.level key and the MeterFilter bean.
  depends_on_change_ids: []
  required_by_change_ids: []
  release_gates:
  - OCRR_REGION set per region in the deployment values (external).
  approval_summary: []
  open_questions: []
  targeted_implementation_discovery_required: false
  targeted_discovery_scope: none
```

## 5. Illustrative Code Proposals

All code is inside the change records of section 4 (`proposed_implementations[].proposed_implementation.illustrative_code`), one record per target, each labeled `Illustrative proposal only.` **Plan version 1.1:** for revised and added targets the authoritative code is in the `SME Amendment` record of the change (`sme_amendment.target_amendments[].illustrative_code`); the version 1.0 code beside it is history.

```yaml
illustrative_code_coverage:
  plan_version: '1.1'
  amended_by: [AMEND-2026-12-01-003, AMEND-2026-12-01-004]
  targets_total_including_rejected_and_withdrawn: 67
  targets_added_by_amendment: [TGT-002-03, TGT-003-07, TGT-003-08]
  targets_in_rejected_changes: 17
  targets_withdrawn_in_planned_changes: 7
  targets_in_scope_for_planned_changes: 43
  targets_requiring_illustrative_code: 43
  targets_with_generated_code: 42
  targets_with_targeted_discovery_required: 1
  targets_not_applicable: 0
  narrative_only_generated_proposals: 0
  coverage_complete: true
  targets_by_kind_in_scope:
    source: 16
    configuration: 7
    build: 1
    test: 18
    test_configuration: 1
  implementation_allowed_targets: 34
  approval_gated_targets: 8
  targeted_discovery_targets: 1
  amended_code_compiled_at_amendment_time: false
  amended_code_compilation_note: The SME-approved code and the tests revised to follow it were not compiled during the amendment (no repository source or scratch build in this workspace); Step 4 compiles and runs them. The planning-time verification below applies to version 1.0 code only.
  pre_amendment:
    source_or_configuration_change_count: 64
    targets_requiring_illustrative_code: 64
    targets_with_generated_code: 62
    targets_with_targeted_discovery_required: 2
    targets_by_kind: {source: 26, configuration: 9, build: 2, test: 25, test_configuration: 2}
    implementation_allowed_targets: 52
    approval_gated_targets: 10
    targeted_discovery_targets: 2
```

#### Amended target index (plan version 1.1)

| Target | Change | Priority | Kind | Path (under source/src/ unless noted) | Disposition | Code status | Implementation allowed |
|---|---|---|---|---|---|---|---|
| TGT-001-01 | CHANGE-AA-001 | P1 | source | main/java/com/safeway/ocrr/properties/DatabaseHealthProperties.java | withdrawn | not applicable | no |
| TGT-001-02 | CHANGE-AA-001 | P1 | source | main/java/com/safeway/ocrr/config/DatabaseHealthIndicator.java | withdrawn | not applicable | no |
| TGT-001-03 | CHANGE-AA-001 | P1 | source | main/java/com/safeway/ocrr/config/R2dbcConfig.java (remove r2dbcHealthIndicator) | revised | generated | yes |
| TGT-001-04 | CHANGE-AA-001 | P1 | configuration | main/resources/application.yml (management.endpoint.health.*) | revised | generated | yes |
| TGT-001-05 | CHANGE-AA-001 | P1 | configuration | main/resources/application.yml (readiness include r2dbc) | revised text, gate unchanged | generated | no (APR-3A-001) |
| TGT-001-06 | CHANGE-AA-001 | P1 | test | test/java/com/safeway/ocrr/config/R2dbcHealthContributorTest.java | revised (new path) | generated | yes |
| TGT-001-07 | CHANGE-AA-001 | P1 | test | test/java/com/safeway/ocrr/config/ProbeGroupsConfigurationTest.java | retained | generated | yes |
| TGT-001-08 | CHANGE-AA-001 | P1 | test | test/java/com/safeway/ocrr/config/ReadinessIncludesDatabaseTest.java | retained, gate unchanged | generated | no (APR-3A-001) |
| TGT-002-01 | CHANGE-AA-002 | P1 | source | main/java/com/safeway/ocrr/service/CustomerCohortService.java | revised | generated | yes |
| TGT-002-02 | CHANGE-AA-002 | P1 | test | test/java/com/safeway/ocrr/service/CustomerCohortServiceFallbackMetricsTest.java | retained | generated | yes |
| TGT-002-03 | CHANGE-AA-002 | P1 | test | test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java | added | generated | yes |
| TGT-003-01 | CHANGE-AA-003 | P2 | source | main/java/com/safeway/ocrr/service/PolicyConfigService.java | revised | generated | yes |
| TGT-003-02 | CHANGE-AA-003 | P2 | source | main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java (cause logging) | retained | generated | yes |
| TGT-003-03 | CHANGE-AA-003 | P2 | source | main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java (status mapping) | revised, gate unchanged | generated | no (APR-3A-002) |
| TGT-003-04 | CHANGE-AA-003 | P2 | test | test/java/com/safeway/ocrr/service/PolicyConfigServiceErrorCauseTest.java | revised | generated | yes |
| TGT-003-05 | CHANGE-AA-003 | P2 | test | test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerDependencyFailureTest.java | revised, gate unchanged | generated | no (APR-3A-002) |
| TGT-003-06 | CHANGE-AA-003 | P2 | test | test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerCauseLoggingTest.java | retained | generated | yes |
| TGT-003-07 | CHANGE-AA-003 | P2 | source | main/java/com/safeway/ocrr/exception/InvalidRequestException.java | added | generated | no (APR-3A-002) |
| TGT-003-08 | CHANGE-AA-003 | P2 | source | main/java/com/safeway/ocrr/service/CustomerCohortService.java and RefundQualificationService.java (request checks) | added | generated | no (APR-3A-002) |
| TGT-004-01 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java | revised | generated | yes |
| TGT-004-02 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/utils/QualificationUtils.java (getDefaultRetry / getRetry) | revised | generated | yes |
| TGT-004-03 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/service/ChannelConfigService.java | revised | generated | yes |
| TGT-004-04 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/service/PolicyConfigService.java | revised | generated | yes |
| TGT-004-05 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/service/RefundQualificationService.java | revised | generated | yes |
| TGT-004-06 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/controller/CustomerCohortController.java | revised, gate unchanged | generated | no (APR-3A-004) |
| TGT-004-07 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/controller/ChannelConfigController.java | withdrawn | not applicable | no |
| TGT-004-08 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/controller/PolicyConfigController.java | withdrawn | not applicable | no |
| TGT-004-09 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/cache/ChannelCache.java | withdrawn | not applicable | no |
| TGT-004-10 | CHANGE-AA-004 | P1 | source | main/java/com/safeway/ocrr/cache/PolicyCache.java | withdrawn | not applicable | no |
| TGT-004-11 | CHANGE-AA-004 | P1 | configuration | main/resources/application.yml (ocrr.database.*) | revised | generated | yes |
| TGT-004-12 | CHANGE-AA-004 | P1 | test | test/java/com/safeway/ocrr/properties/DatabaseResiliencePropertiesTest.java | revised | generated | yes |
| TGT-004-13 | CHANGE-AA-004 | P1 | test | test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java | revised | generated | yes |
| TGT-004-14 | CHANGE-AA-004 | P1 | test | test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java (retry schedule) | retained | generated | yes |
| TGT-004-15 | CHANGE-AA-004 | P1 | test | test/java/com/safeway/ocrr/service/DatabaseOperationTimeoutTest.java | revised (new path) | generated | yes |
| TGT-004-16 | CHANGE-AA-004 | P1 | test | test/java/com/safeway/ocrr/service/ConfigServicesRetrySettingsTest.java | revised | generated | yes |
| TGT-004-17 | CHANGE-AA-004 | P1 | test | test/java/com/safeway/ocrr/service/WarmUpReadDeadlineTest.java | revised (new path) | generated | yes |
| TGT-004-18 | CHANGE-AA-004 | P1 | test | test/java/com/safeway/ocrr/controller/CohortEndpointDeadlineTest.java | retained, gate unchanged | generated | no (APR-3A-004) |
| TGT-005-01 | CHANGE-AA-005 | P1 | source | main/java/com/safeway/ocrr/utils/QualificationUtils.java (isTransientError) | revised | generated | yes |
| TGT-005-02 | CHANGE-AA-005 | P1 | test | test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java (classification) | retained | generated | yes |
| TGT-006-01 | CHANGE-AA-006 | P2 | source | main/java/com/safeway/ocrr/properties/DatabasePoolProperties.java | revised | generated | yes |
| TGT-006-02 | CHANGE-AA-006 | P2 | source | main/java/com/safeway/ocrr/config/R2dbcConfig.java (pool validation) | revised | generated | yes |
| TGT-006-03 | CHANGE-AA-006 | P2 | configuration | main/resources/application.yml (ocrr.database.pool.*) | revised | generated | yes |
| TGT-006-04 | CHANGE-AA-006 | P2 | test | test/java/com/safeway/ocrr/config/R2dbcPoolConfigurationTest.java | targeted discovery | targeted_discovery_required | no (OQ-3A-014) |
| TGT-007-01 | CHANGE-AA-007 | P0 | configuration | main/resources/bootstrap.yml | revised | generated | yes |
| TGT-007-02 | CHANGE-AA-007 | P0 | build | source/pom.xml (spring-retry, spring-boot-starter-aop) | revised, discovery resolved | generated | yes |
| TGT-007-03 | CHANGE-AA-007 | P0 | configuration | main/resources/bootstrap.yml (spring.cloud.config.retry.*) | revised, discovery resolved | generated (in TGT-007-01 file) | yes |
| TGT-007-04 | CHANGE-AA-007 | P0 | test_configuration | test/resources/bootstrap.yml | retained | generated | yes |
| TGT-007-05 | CHANGE-AA-007 | P0 | test | test/java/com/safeway/ocrr/config/BootstrapConfigurationTest.java | revised | generated | yes |
| TGT-008-01 to TGT-008-05 | CHANGE-AA-008 | not scheduled | build, test_configuration, test | see version 1.0 index | rejected | historical | no |
| TGT-009-01 to TGT-009-04 | CHANGE-AA-009 | not scheduled | source, configuration, test | see version 1.0 index | rejected | historical | no |
| TGT-010-01 to TGT-010-05 | CHANGE-AA-010 | not scheduled | source, test | see version 1.0 index | rejected | historical | no |
| TGT-011-01 | CHANGE-AA-011 | P2 | configuration | main/resources/application-local.yml | retained | generated | yes |
| TGT-011-02 | CHANGE-AA-011 | P2 | test | test/java/com/safeway/ocrr/config/CommittedCredentialsTest.java | withdrawn | not applicable | no |
| TGT-012-01 to TGT-012-03 | CHANGE-AA-012 | not scheduled | source, configuration, test | see version 1.0 index | rejected | historical | no |

Shared-file coordination for the P0 and P1 scope: `application.yml` receives the `management` block (TGT-001-04) and the `ocrr.database` block (TGT-004-11) at its root; `QualificationUtils.java` receives the retry methods (TGT-004-02) and the classification (TGT-005-01); `CustomerCohortService.java` receives the counter (TGT-002-01); `R2dbcConfig.java` loses the health bean (TGT-001-03); `bootstrap.yml` and `pom.xml` belong to CHANGE-AA-007 only.

#### Version 1.0 target index (historical, superseded)

| Target | Change | Kind | Path (under source/src/) | Symbol | State | Language | Code status | Implementation allowed |
|---|---|---|---|---|---|---|---|---|
| TGT-001-01 | CHANGE-AA-001 | source | main/java/com/safeway/ocrr/properties/DatabaseHealthProperties.java | DatabaseHealthProperties | new_file | java | generated | yes |
| TGT-001-02 | CHANGE-AA-001 | source | main/java/com/safeway/ocrr/config/DatabaseHealthIndicator.java | DatabaseHealthIndicator | new_file | java | generated | yes |
| TGT-001-03 | CHANGE-AA-001 | source | main/java/com/safeway/ocrr/config/R2dbcConfig.java | R2dbcConfig.r2dbcHealthIndicator | existing_file | java | generated | yes |
| TGT-001-04 | CHANGE-AA-001 | configuration | main/resources/application.yml | management.endpoint.health.probes / group.liveness / group.readiness; ocrr.health.database.timeout | existing_file | yaml | generated | yes |
| TGT-001-05 | CHANGE-AA-001 | configuration | main/resources/application.yml | management.endpoint.health.group.readiness.include | existing_file | yaml | generated | no (APR-3A-001) |
| TGT-001-06 | CHANGE-AA-001 | test | test/java/com/safeway/ocrr/config/DatabaseHealthIndicatorTest.java | DatabaseHealthIndicatorTest | new_file | java | generated | yes |
| TGT-001-07 | CHANGE-AA-001 | test | test/java/com/safeway/ocrr/config/ProbeGroupsConfigurationTest.java | ProbeGroupsConfigurationTest | new_file | java | generated | yes |
| TGT-001-08 | CHANGE-AA-001 | test | test/java/com/safeway/ocrr/config/ReadinessIncludesDatabaseTest.java | ReadinessIncludesDatabaseTest | new_file | java | generated | no (APR-3A-001) |
| TGT-002-01 | CHANGE-AA-002 | source | main/java/com/safeway/ocrr/service/CustomerCohortService.java | CustomerCohortService.getCustomerCohort | existing_file | java | generated | yes |
| TGT-002-02 | CHANGE-AA-002 | test | test/java/com/safeway/ocrr/service/CustomerCohortServiceFallbackMetricsTest.java | CustomerCohortServiceFallbackMetricsTest | new_file | java | generated | yes |
| TGT-003-01 | CHANGE-AA-003 | source | main/java/com/safeway/ocrr/service/PolicyConfigService.java | PolicyConfigService.getPoliciesWithCache | existing_file | java | generated | yes |
| TGT-003-02 | CHANGE-AA-003 | source | main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java | GlobalExceptionHandler.handleNoChannelConfig / handleNoPolicyConfig (log statements) | existing_file | java | generated | yes |
| TGT-003-03 | CHANGE-AA-003 | source | main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java | GlobalExceptionHandler dependency-failure, deadline and invalid-input handlers | existing_file | java | generated | no (APR-3A-002) |
| TGT-003-04 | CHANGE-AA-003 | test | test/java/com/safeway/ocrr/service/PolicyConfigServiceErrorCauseTest.java | PolicyConfigServiceErrorCauseTest | new_file | java | generated | yes |
| TGT-003-05 | CHANGE-AA-003 | test | test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerDependencyFailureTest.java | GlobalExceptionHandlerDependencyFailureTest | new_file | java | generated | no (APR-3A-002) |
| TGT-003-06 | CHANGE-AA-003 | test | test/java/com/safeway/ocrr/exception/GlobalExceptionHandlerCauseLoggingTest.java | GlobalExceptionHandlerCauseLoggingTest | new_file | java | generated | yes |
| TGT-004-01 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java | DatabaseResilienceProperties | new_file | java | generated | yes |
| TGT-004-02 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/utils/QualificationUtils.java | QualificationUtils.getDefaultRetry / getRetry | existing_file | java | generated | yes |
| TGT-004-03 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/service/ChannelConfigService.java | ChannelConfigService.getChannelConfig (retry) | existing_file | java | generated | yes |
| TGT-004-04 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/service/PolicyConfigService.java | PolicyConfigService.getPoliciesWithCache (retry) | existing_file | java | generated | yes |
| TGT-004-05 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/service/RefundQualificationService.java | RefundQualificationService.getRefundQualification (timeout) | existing_file | java | generated | yes |
| TGT-004-06 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/controller/CustomerCohortController.java | CustomerCohortController.getCustomerCohort | existing_file | java | generated | no (APR-3A-004) |
| TGT-004-07 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/controller/ChannelConfigController.java | ChannelConfigController.getChannelConfig | existing_file | java | generated | yes |
| TGT-004-08 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/controller/PolicyConfigController.java | PolicyConfigController.getPolicyGroupt | existing_file | java | generated | yes |
| TGT-004-09 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/cache/ChannelCache.java | ChannelCache.loadChannelConfigs | existing_file | java | generated | yes |
| TGT-004-10 | CHANGE-AA-004 | source | main/java/com/safeway/ocrr/cache/PolicyCache.java | PolicyCache.loadAllPolicies | existing_file | java | generated | yes |
| TGT-004-11 | CHANGE-AA-004 | configuration | main/resources/application.yml | ocrr.database.eligibility-timeout / operation-timeout / retry.* | existing_file | yaml | generated | yes |
| TGT-004-12 | CHANGE-AA-004 | test | test/java/com/safeway/ocrr/properties/DatabaseResiliencePropertiesTest.java | DatabaseResiliencePropertiesTest | new_file | java | generated | yes |
| TGT-004-13 | CHANGE-AA-004 | test | test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java | RefundQualificationServiceTest (deadline tests) | existing_file | java | generated | yes |
| TGT-004-14 | CHANGE-AA-004 | test | test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java | QualificationUtilsTest (configured retry schedule) | existing_file | java | generated | yes |
| TGT-004-15 | CHANGE-AA-004 | test | test/java/com/safeway/ocrr/controller/DatabaseOperationTimeoutTest.java | DatabaseOperationTimeoutTest | new_file | java | generated | yes |
| TGT-004-16 | CHANGE-AA-004 | test | test/java/com/safeway/ocrr/service/ConfigServicesRetrySettingsTest.java | ConfigServicesRetrySettingsTest | new_file | java | generated | yes |
| TGT-004-17 | CHANGE-AA-004 | test | test/java/com/safeway/ocrr/cache/CacheWarmUpDeadlineTest.java | CacheWarmUpDeadlineTest | new_file | java | generated | yes |
| TGT-004-18 | CHANGE-AA-004 | test | test/java/com/safeway/ocrr/controller/CohortEndpointDeadlineTest.java | CohortEndpointDeadlineTest | new_file | java | generated | no (APR-3A-004) |
| TGT-005-01 | CHANGE-AA-005 | source | main/java/com/safeway/ocrr/utils/QualificationUtils.java | QualificationUtils.isTransientError | existing_file | java | generated | yes |
| TGT-005-02 | CHANGE-AA-005 | test | test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java | QualificationUtilsTest (type-based classification) | existing_file | java | generated | yes |
| TGT-006-01 | CHANGE-AA-006 | source | main/java/com/safeway/ocrr/properties/DatabasePoolProperties.java | DatabasePoolProperties | new_file | java | generated | yes |
| TGT-006-02 | CHANGE-AA-006 | source | main/java/com/safeway/ocrr/config/R2dbcConfig.java | R2dbcConfig.connectionFactory / poolConfiguration | existing_file | java | generated | yes |
| TGT-006-03 | CHANGE-AA-006 | configuration | main/resources/application.yml | ocrr.database.pool.validation-query / max-validation-time | existing_file | yaml | generated | yes |
| TGT-006-04 | CHANGE-AA-006 | test | test/java/com/safeway/ocrr/config/R2dbcPoolConfigurationTest.java | R2dbcPoolConfigurationTest | new_file | java | generated | yes |
| TGT-007-01 | CHANGE-AA-007 | configuration | main/resources/bootstrap.yml | spring.cloud.config.uri / fail-fast / request-connect-timeout / request-read-timeout | existing_file | yaml | generated | yes |
| TGT-007-02 | CHANGE-AA-007 | build | source/pom.xml | spring-retry and spring-boot-starter-aop dependencies | existing_file | xml | targeted_discovery_required | no (DISC-3A-001) |
| TGT-007-03 | CHANGE-AA-007 | configuration | main/resources/bootstrap.yml | spring.cloud.config.retry.* | existing_file | yaml | targeted_discovery_required | no (DISC-3A-001) |
| TGT-007-04 | CHANGE-AA-007 | test_configuration | test/resources/bootstrap.yml | spring.cloud.config.enabled (tests) | new_file | yaml | generated | yes |
| TGT-007-05 | CHANGE-AA-007 | test | test/java/com/safeway/ocrr/config/BootstrapConfigurationTest.java | BootstrapConfigurationTest | new_file | java | generated | yes |
| TGT-008-01 | CHANGE-AA-008 | build | source/pom.xml | testcontainers mssqlserver, junit-jupiter and mssql-jdbc test dependencies | existing_file | xml | generated | no (APR-3A-003) |
| TGT-008-02 | CHANGE-AA-008 | test_configuration | test/resources/container-license-acceptance.txt | container-license-acceptance.txt | new_file | text | generated | no (APR-3A-003) |
| TGT-008-03 | CHANGE-AA-008 | test | test/java/com/safeway/ocrr/support/AzureSqlContainerSupport.java | AzureSqlContainerSupport | new_file | java | generated | no (APR-3A-003) |
| TGT-008-04 | CHANGE-AA-008 | test | test/java/com/safeway/ocrr/DatabaseFailoverContainerTest.java | DatabaseFailoverContainerTest | new_file | java | generated | no (APR-3A-003) |
| TGT-008-05 | CHANGE-AA-008 | test | test/java/com/safeway/ocrr/StartupWithoutDatabaseTest.java | StartupWithoutDatabaseTest | new_file | java | generated | yes |
| TGT-009-01 | CHANGE-AA-009 | source | main/java/com/safeway/ocrr/properties/ConfigCacheProperties.java | ConfigCacheProperties | new_file | java | generated | yes |
| TGT-009-02 | CHANGE-AA-009 | source | main/java/com/safeway/ocrr/config/CacheConfig.java | CacheConfig.policyConfigCache / channelConfigCache / buildCache | existing_file | java | generated | yes |
| TGT-009-03 | CHANGE-AA-009 | configuration | main/resources/application.yml | ocrr.cache.policy-config.* / ocrr.cache.channel-config.* | existing_file | yaml | generated | yes |
| TGT-009-04 | CHANGE-AA-009 | test | test/java/com/safeway/ocrr/config/CacheConfigTest.java | CacheConfigTest | new_file | java | generated | yes |
| TGT-010-01 | CHANGE-AA-010 | source | main/java/com/safeway/ocrr/utils/SingleFlight.java | SingleFlight | new_file | java | generated | yes |
| TGT-010-02 | CHANGE-AA-010 | source | main/java/com/safeway/ocrr/service/ChannelConfigService.java | ChannelConfigService.getChannelConfig (coalescing) | existing_file | java | generated | yes |
| TGT-010-03 | CHANGE-AA-010 | source | main/java/com/safeway/ocrr/service/PolicyConfigService.java | PolicyConfigService.getPoliciesWithCache (coalescing) | existing_file | java | generated | yes |
| TGT-010-04 | CHANGE-AA-010 | test | test/java/com/safeway/ocrr/utils/SingleFlightTest.java | SingleFlightTest | new_file | java | generated | yes |
| TGT-010-05 | CHANGE-AA-010 | test | test/java/com/safeway/ocrr/service/ConfigServicesCoalescingTest.java | ConfigServicesCoalescingTest | new_file | java | generated | yes |
| TGT-011-01 | CHANGE-AA-011 | configuration | main/resources/application-local.yml | db.username / db.password | existing_file | yaml | generated | yes |
| TGT-011-02 | CHANGE-AA-011 | test | test/java/com/safeway/ocrr/config/CommittedCredentialsTest.java | CommittedCredentialsTest | new_file | java | generated | yes |
| TGT-012-01 | CHANGE-AA-012 | source | main/java/com/safeway/ocrr/config/TelemetryConfig.java | TelemetryConfig.regionTagMeterFilter | new_file | java | generated | yes |
| TGT-012-02 | CHANGE-AA-012 | configuration | main/resources/application.yml | ocrr.telemetry.region / instance; logging.pattern.level | existing_file | yaml | generated | yes |
| TGT-012-03 | CHANGE-AA-012 | test | test/java/com/safeway/ocrr/config/TelemetryConfigTest.java | TelemetryConfigTest | new_file | java | generated | yes |

### Planning-Time Verification of the Illustrative Code

The illustrative Java, YAML and test code was compiled and run at planning time in a scratch copy outside the repository (no repository file was changed). Library versions: the cached Spring Boot 3.5.4 jars (the repository declares 3.5.3, EG-011), Spring Framework 6.2.11, Reactor 3.7.8, r2dbc-spi and r2dbc-pool 1.0.0.RELEASE, spring-cloud-config-client 4.1.1, Caffeine 3.2, Micrometer 1.15, JUnit 5.12 and Mockito 5.17. The ocrr-common-core types (ChannelConfig, PolicyConfig and their entities) are not available offline (EG-007) and were replaced by field-compatible stand-ins; DecisionHelper was stubbed. Container tests (Testcontainers mssqlserver is not cached) and the full-application context test were not run.


| Run | Scope | javac | Tests passed | Tests failed |
|---|---|---|---|---|
| allowed | every implementation-allowed target | 0 | 79 | 0 |
| final | every generated target, including approval-gated ones | 0 | 89 | 0 |

Mutation check: 27 of 27 single-behavior reverts made their named test fail (each reverted the planned behavior of one target and still compiled).

Facts verified against the jars and used in the proposals: user-defined liveness and readiness groups replace Spring Boot's probe groups (AvailabilityProbesHealthEndpointGroups); r2dbc-pool 1.0.0 invalidates a connection whose validation query fails and retries acquisition acquireRetry times, and signals an acquisition timeout as R2dbcTimeoutException; Spring wraps connection-acquisition failures in DataAccessResourceFailureException('Failed to obtain R2DBC Connection'); the Config client binds request-connect-timeout and request-read-timeout to int (an empty value stops startup) with defaults 10000 ms and 185000 ms in 4.1.1, 4.2.1 and 4.3.0, and its fail-fast error reads 'Could not locate PropertySource and the fail fast property is set, failing'; the WebFlux health endpoint (ReactiveHealthEndpointWebExtension) serves the probe groups including reactive contributors; Reactor's cache() keeps its source subscribed when every subscriber cancels, while publish().refCount(1) cancels it with the last subscriber (and a per-caller doOnCancel that removes the shared entry keeps later callers off a read that may be stuck: with one stuck read and a caller every 20 ms, each with a 100 ms deadline, the helper served 96 of 100 callers, against 99 of 100 without sharing and 0 of 100 without the per-caller removal); an error returned from an @ExceptionHandler is not handled again by the advice and ends in a 500 response; Flux.timeout(Duration) bounds the wait for each element, not the whole read; Binder keeps an unresolvable ${...} placeholder as text, so a missing Config Server address ends in the Config client's fail-fast error.


## 6. Proposed Test Changes

Tests that prove a behavior stay in that behavior's change and inherit its priority. **Plan version 1.1:** TGT-007-05 inherits P0 from CHANGE-AA-007 (AMEND-2026-12-01-001); TGT-006-04 inherits P2 from CHANGE-AA-006 (AMEND-2026-12-01-002) and needs targeted discovery; the standalone assurance change CHANGE-AA-008 and the tests of CHANGE-AA-009, CHANGE-AA-010 and CHANGE-AA-012 are rejected (AMEND-2026-12-01-003); TGT-001-06 and TGT-011-02 are revised or withdrawn with their behaviors (AMEND-2026-12-01-004).

```yaml
test_index:
  plan_version: '1.1'
  in_scope_test_targets: 19
  by_priority:
    P0: [TGT-007-04, TGT-007-05]
    P1: [TGT-001-06, TGT-001-07, TGT-001-08, TGT-002-02, TGT-002-03, TGT-004-12, TGT-004-13, TGT-004-14, TGT-004-15, TGT-004-16, TGT-004-17, TGT-004-18, TGT-005-02]
    P2: [TGT-003-04, TGT-003-05, TGT-003-06, TGT-006-04]
    P3: []
  implementation_allowed: [TGT-001-06, TGT-001-07, TGT-002-02, TGT-002-03, TGT-003-04, TGT-003-06, TGT-004-12, TGT-004-13, TGT-004-14, TGT-004-15, TGT-004-16, TGT-004-17, TGT-005-02, TGT-007-04, TGT-007-05]
  approval_gated: [TGT-001-08, TGT-003-05, TGT-004-18]
  targeted_discovery: [TGT-006-04]
  withdrawn: [TGT-011-02]
  rejected: [TGT-008-02, TGT-008-03, TGT-008-04, TGT-008-05, TGT-009-04, TGT-010-04, TGT-010-05, TGT-012-03]
  count_note: in_scope_test_targets counts test and test_configuration targets of planned changes (18 test + TGT-007-04); TGT-001-06 is revised in place rather than withdrawn.
```

| Test target | Change | Test | Validates | Priority | Allowed | What it proves (plan version 1.1) |
|---|---|---|---|---|---|---|
| TGT-001-06 | CHANGE-AA-001 | R2dbcHealthContributorTest (revised; replaces DatabaseHealthIndicatorTest) | TGT-001-03 | P1 | yes | R2dbcConfig no longer declares r2dbcHealthIndicator, and Spring Boot registers its non-blocking ConnectionFactoryHealthIndicator as the r2dbc component. |
| TGT-001-07 | CHANGE-AA-001 | ProbeGroupsConfigurationTest | TGT-001-04 | P1 | yes | Unchanged: liveness contains livenessState and never r2dbc; readiness contains readinessState. |
| TGT-001-08 | CHANGE-AA-001 | ReadinessIncludesDatabaseTest | TGT-001-05 | P1 | after APR-3A-001 | Unchanged: readiness follows the database check and recovers without restart; liveness unaffected. |
| TGT-002-02 | CHANGE-AA-002 | CustomerCohortServiceFallbackMetricsTest | TGT-002-01 | P1 | yes | Unchanged: default cohort still returned; lookup_error and not_found counted separately; stored cohort not counted. |
| TGT-002-03 | CHANGE-AA-002 | CustomerCohortServiceTest (added registry) | TGT-002-01 | P1 | yes | Existing error-path tests keep returning the default cohort now that MeterRegistry is a required injection. |
| TGT-003-04 | CHANGE-AA-003 | PolicyConfigServiceErrorCauseTest (revised setUp) | TGT-003-01 | P2 | yes | Database failure kept as cause with the same type and message; empty table still reported as missing configuration. |
| TGT-003-05 | CHANGE-AA-003 | GlobalExceptionHandlerDependencyFailureTest (revised) | TGT-003-03, TGT-003-07, TGT-003-08 | P2 | after APR-3A-002 | 503 for deadline and database unavailability; 400 only for InvalidRequestException; any other IllegalArgumentException keeps 500. |
| TGT-003-06 | CHANGE-AA-003 | GlobalExceptionHandlerCauseLoggingTest | TGT-003-02 | P2 | yes | Unchanged. |
| TGT-004-12 | CHANGE-AA-004 | DatabaseResiliencePropertiesTest (revised) | TGT-004-01, TGT-004-11 | P1 | yes | Required settings, illustrative application.yml defaults, and startup failure when a value is missing or a deadline does not exceed the nominal backoff. |
| TGT-004-13 | CHANGE-AA-004 | RefundQualificationServiceTest (revised) | TGT-004-05 | P1 | yes | Populated settings spy for every test; the configured eligibility deadline is honored. |
| TGT-004-14 | CHANGE-AA-004 | QualificationUtilsTest (configured retry schedule) | TGT-004-02 | P1 | yes | Unchanged. |
| TGT-004-15 | CHANGE-AA-004 | DatabaseOperationTimeoutTest (revised, service package) | TGT-004-01, TGT-004-03, TGT-004-04 | P1 | yes | Channel and policy service reads end a stalled query at the operation deadline. |
| TGT-004-16 | CHANGE-AA-004 | ConfigServicesRetrySettingsTest (revised helper) | TGT-004-03, TGT-004-04 | P1 | yes | Both reads use the configured retry count. |
| TGT-004-17 | CHANGE-AA-004 | WarmUpReadDeadlineTest (revised; replaces CacheWarmUpDeadlineTest) | TGT-004-03, TGT-004-04 | P1 | yes | The warm-up reads give up and cancel a stalled query at the operation deadline. |
| TGT-004-18 | CHANGE-AA-004 | CohortEndpointDeadlineTest | TGT-004-06 | P1 | after APR-3A-004 | Unchanged. |
| TGT-005-02 | CHANGE-AA-005 | QualificationUtilsTest (type-based classification) | TGT-005-01 | P1 | yes | Unchanged. |
| TGT-006-04 | CHANGE-AA-006 | R2dbcPoolConfigurationTest | TGT-006-01, TGT-006-02, TGT-006-03 | P2 | after OQ-3A-014 decision | Targeted discovery: the SME inline pool configuration has no unit-test seam. |
| TGT-007-04 | CHANGE-AA-007 | test bootstrap.yml | TGT-007-01 | P0 | yes | Unchanged: context-starting tests never contact a Config Server. |
| TGT-007-05 | CHANGE-AA-007 | BootstrapConfigurationTest (revised) | TGT-007-01, TGT-007-02, TGT-007-03, TGT-007-04 | P0 | yes | No built-in address, fail-fast by default, bounded and overridable retry, retry libraries on the classpath, immediate fail-fast error at the locator. |
| TGT-011-02 | CHANGE-AA-011 | CommittedCredentialsTest | TGT-011-01 | P2 | withdrawn | Not implemented. |

Version 1.0 test table (historical, superseded):

| Test target | Change | Test | Validates | Priority | Allowed | What it proves |
|---|---|---|---|---|---|---|
| TGT-001-06 | CHANGE-AA-001 | DatabaseHealthIndicatorTest | TGT-001-01, TGT-001-02, TGT-001-03 | P1 | yes | Proves the bound with virtual time: a stalled query yields DOWN exactly at the timeout and the connection is closed; success and failure keep the existing detail messages; an unset timeout keeps today's wait; the health bean takes the timeout bound from ocrr.health.database.timeout, and a blank value binds as unset. |
| TGT-001-07 | CHANGE-AA-001 | ProbeGroupsConfigurationTest | TGT-001-04 | P1 | yes | Loads the repository application.yml into a minimal actuator context and checks the declared group members; it does not pin whether readiness contains the database check, so it stays valid before and after the approval-gated readiness change. |
| TGT-001-08 | CHANGE-AA-001 | ReadinessIncludesDatabaseTest | TGT-001-05 | P1 | after APR-3A-001 | Uses the reactive health endpoint that serves the probe paths: once r2dbc is a readiness member, readiness answers 503 while the database check is DOWN, liveness keeps answering 200, and readiness answers 200 again after the check recovers, in the same context without a restart. |
| TGT-002-02 | CHANGE-AA-002 | CustomerCohortServiceFallbackMetricsTest | TGT-002-01 | P1 | yes | Pins the business decision (the default cohort is still returned on a database failure) and proves the new signal: one lookup_error count per failure, a separate not_found count for missing cohorts and no count for stored cohorts. |
| TGT-003-04 | CHANGE-AA-003 | PolicyConfigServiceErrorCauseTest | TGT-003-01 | P2 | yes | Shows that a database failure now travels as the cause while the exception type and message stay the same, and that an empty table is still reported as missing configuration. |
| TGT-003-05 | CHANGE-AA-003 | GlobalExceptionHandlerDependencyFailureTest | TGT-003-03 | P2 | after APR-3A-002 | Proves the approved mapping end to end through the controller advice: deadline expiry and database unavailability answer 503 whether thrown directly or wrapped; grammar failures and rejected logins keep 500 in both forms; missing configuration keeps 500; invalid input answers 400. |
| TGT-003-06 | CHANGE-AA-003 | GlobalExceptionHandlerCauseLoggingTest | TGT-003-02 | P2 | yes | Pins the logging helper (root-cause type, SQL state and error code, never the message) and shows that the response for genuinely missing configuration stays 500 with the same error text. |
| TGT-004-12 | CHANGE-AA-004 | DatabaseResiliencePropertiesTest | TGT-004-01, TGT-004-11 | P1 | yes | Shows that blank deployment values (also through the repository application.yml) bind as unset and keep today's values, that a consistent schedule is accepted, and that a deadline shorter than the retry schedule (or not positive) stops startup. |
| TGT-004-13 | CHANGE-AA-004 | RefundQualificationServiceTest (deadline tests) | TGT-004-05 | P1 | yes | Adds a spied settings object (Mockito injects it into the service) and two virtual-time tests: the configured deadline is honored, and the unconfigured deadline is still 5 s. Existing tests are unchanged. |
| TGT-004-14 | CHANGE-AA-004 | QualificationUtilsTest (configured retry schedule) | TGT-004-02 | P1 | yes | Uses a network failure that both the current and the type-based classification treat as transient, so the schedule test is independent of the classification change. |
| TGT-004-15 | CHANGE-AA-004 | DatabaseOperationTimeoutTest | TGT-004-01, TGT-004-07, TGT-004-08 | P1 | yes | Proves the optional endpoint deadline on the configuration endpoints: a stalled read and a read whose rows arrive slowly both end at the configured deadline, and an endpoint without configuration still waits as today. |
| TGT-004-16 | CHANGE-AA-004 | ConfigServicesRetrySettingsTest | TGT-004-03, TGT-004-04 | P1 | yes | Shows that both cache-aside reads take their retry count and backoff from the bound settings: with one configured retry, a persistent network failure is read twice and then reported as today. |
| TGT-004-17 | CHANGE-AA-004 | CacheWarmUpDeadlineTest | TGT-004-09, TGT-004-10 | P1 | yes | Shows that both fire-and-forget warm-ups give up a stalled read at the configured operation deadline (the read is cancelled) and keep waiting as before when no deadline is configured. |
| TGT-004-18 | CHANGE-AA-004 | CohortEndpointDeadlineTest | TGT-004-06 | P1 | after APR-3A-004 | Shows the approved cohort-endpoint behavior: a stalled lookup ends at the configured deadline. If the owner chooses the counted default cohort instead of an error, the assertion changes to the default response. |
| TGT-005-02 | CHANGE-AA-005 | QualificationUtilsTest (type-based classification) | TGT-005-01 | P1 | yes | Covers the type-based rules including the wrapped pool acquisition timeout that Spring raises during a failover, and the retry behavior end to end with virtual time. |
| TGT-006-04 | CHANGE-AA-006 | R2dbcPoolConfigurationTest | TGT-006-01, TGT-006-02, TGT-006-03 | P1 | yes | Builds a real r2dbc pool from R2dbcConfig's configuration with mocked connections: with the validation query, a connection whose SELECT 1 fails is closed and a new one is handed out; with a blank query, today's local validation hands out the stale connection without running a query. The broken-session scenario against a real server is part of the container suite after its approval. |
| TGT-007-05 | CHANGE-AA-007 | BootstrapConfigurationTest | TGT-007-01, TGT-007-04 | P1 | yes | Reads the production bootstrap.yml from the source tree (the test classpath copy disables the client): the address has no default and a missing address stops startup through fail-fast, fail-fast is on by default, unset timeouts keep the client defaults, and an unreachable server fails immediately with the client's fail-fast error. |
| TGT-008-03 | CHANGE-AA-008 | AzureSqlContainerSupport | change-level behavior | P2 | after APR-3A-003 | Shared container base: one SQL Server container per test class, the db.* properties pointed at it, and a helper that runs administrative statements outside the application's pool. Credentials come from the container at run time. |
| TGT-008-04 | CHANGE-AA-008 | DatabaseFailoverContainerTest | change-level behavior | P2 | after APR-3A-003 | Kills the application's pooled sessions and expects the stored cohort (High via the existing Restricted mapping) on the next read, which only works when stale connections are validated and replaced; freezes the database and expects a bounded DOWN, unaffected liveness and recovery to UP without a restart. Durations here are test fixtures, not production values. |
| TGT-008-05 | CHANGE-AA-008 | StartupWithoutDatabaseTest | change-level behavior | P2 | yes | Runs in the standard build without Docker: the application starts while the database port is closed (warm-ups do not block startup), liveness stays UP and the aggregate health reports DOWN. Readiness is not asserted because whether readiness follows the database is a separate, approval-gated decision. |
| TGT-009-04 | CHANGE-AA-009 | CacheConfigTest | TGT-009-01, TGT-009-02, TGT-009-03 | P2 | yes | Uses a fake ticker to show the configured staleness bound and that unset settings keep today's caches. |
| TGT-010-04 | CHANGE-AA-010 | SingleFlightTest | TGT-010-01 | P2 | yes | Proves sharing, that finished and failed loads are not reused, that the database read is cancelled only when the last waiting caller leaves, and that once one caller gives up while another still waits, a new caller gets a fresh read (two reads in total) while the earlier read is cancelled only when its last caller leaves. |
| TGT-010-05 | CHANGE-AA-010 | ConfigServicesCoalescingTest | TGT-010-02, TGT-010-03 | P2 | yes | Shows the end-to-end effect on both services: five simultaneous misses for one channel, or for all policies, produce one repository call and five identical results. |
| TGT-011-02 | CHANGE-AA-011 | CommittedCredentialsTest | TGT-011-01 | P2 | yes | Scans the packaged configuration files for username or password keys with literal values and reports only file names, so a failure never prints a secret. |
| TGT-012-03 | CHANGE-AA-012 | TelemetryConfigTest | TGT-012-01, TGT-012-02 | P3 | yes | Checks the meter tag with and without a region and renders the repository's level pattern through Logback with region and instance set, only instance set, and neither set (identical to the default %5p). |

## 7. Engineering Backlog

Plan version 1.1 (AMEND-2026-12-01). Ordered by priority, then wave. Rejected changes are listed last for traceability and are not backlog items.

| Change | Priority | Wave | Complexity | Finding | Disposition | Allowed targets | Approvals / discovery | Depends on | Release gates |
|---|---|---|---|---|---|---|---|---|---|
| CHANGE-AA-007 | P0 (SME override; calculated P1) | 1 | low | F-007 | planned | 5 | none (DISC-3A-001 resolved by SME) | none | CONFIG_SERVER_ENDPOINT confirmed for every environment and region; the named Config Server reachable from each region and available during a regional failover; total retry time fits the startup probe budget. |
| CHANGE-AA-001 | P1 | 1 | low | F-001 | planned | 4 | APR-3A-001 | none | Liveness and readiness probes call /actuator/health/liveness and /actuator/health/readiness in every region (EG-004); no conflicting server-delivered management.* keys, and management.health.r2dbc.enabled=true if defaults are disabled (EG-002). |
| CHANGE-AA-002 | P1 | 1 | low | F-002 | planned | 3 | none | none | Dashboards or alerts on ocrr.cohort.default.responses{reason=lookup_error} defined by the operations owner (external). |
| CHANGE-AA-004 | P1 | 1 | medium | F-004 | planned | 12 | APR-3A-004 | none | OCRR_DATABASE_* values agreed with caller and gateway budgets or the illustrative defaults accepted (EG-009); eligibility deadline at or above the pool acquisition bound (UD-3A-001). |
| CHANGE-AA-005 | P1 | 1 | low | F-005 | planned | 2 | none | none | none |
| CHANGE-AA-006 | P2 (SME override; calculated P1) | 1 | low | F-006 | planned | 3 | TGT-006-04 discovery (OQ-3A-014) | none | OCRR_DATABASE_POOL_MAX_VALIDATION_TIME confirmed or the 2s default accepted; production host is the failover-group listener (EG-005, EG-006). |
| CHANGE-AA-003 | P2 | 2 | medium | F-003 | planned | 4 | APR-3A-002 | CHANGE-AA-004 | After approval APR-3A-002: callers of the four endpoints informed of the 503/400 contract. |
| CHANGE-AA-011 | P2 | 2 | low | F-011 | planned | 1 | none | none | Database owner rotates the exposed dev credentials (external). |
| CHANGE-AA-008 | not scheduled (was P2) | none (was 2) | high | F-008 | rejected (AMEND-2026-12-01-003) | 0 | APR-3A-003 withdrawn | n/a | none |
| CHANGE-AA-009 | not scheduled (was P2) | none (was 2) | low | F-009 | rejected (AMEND-2026-12-01-003) | 0 | none | n/a | none |
| CHANGE-AA-010 | not scheduled (was P2) | none (was 3) | medium | F-010 | rejected (AMEND-2026-12-01-003) | 0 | none | n/a | none |
| CHANGE-AA-012 | not scheduled (was P3) | none (was 2) | low | F-012 | rejected (AMEND-2026-12-01-003) | 0 | none | n/a | none |

Version 1.0 backlog (historical, superseded):

| Change | Priority | Wave | Complexity | Finding | Allowed targets | Approvals / discovery | Depends on | Release gates |
|---|---|---|---|---|---|---|---|---|
| CHANGE-AA-001 | P1 | 1 | medium | F-001 | 6 | APR-3A-001 | none | OCRR_HEALTH_DATABASE_TIMEOUT set per environment below the external readiness and liveness probe timeouts (EG-004).; Config Server configuration confirmed to deliver no conflicting management.endpoint.health.* keys, or the same values placed there (EG-002). |
| CHANGE-AA-002 | P1 | 1 | low | F-002 | 2 | none | none | Dashboards or alerts on ocrr.cohort.default.responses{reason=lookup_error} defined by the operations owner (external). |
| CHANGE-AA-003 | P2 | 2 | medium | F-003 | 4 | APR-3A-002 | CHANGE-AA-004 | After approval APR-3A-002: callers of POST /refund/eligibility, GET /cohort/{uuid}, GET /channel-config/{channel} and GET /policy-config/all informed of the 503/400 contract. |
| CHANGE-AA-004 | P1 | 1 | medium | F-004 | 16 | APR-3A-004 | none | Deployment values for OCRR_DATABASE_ELIGIBILITY_TIMEOUT, OCRR_DATABASE_OPERATION_TIMEOUT, OCRR_DATABASE_RETRY_MAX_ATTEMPTS and OCRR_DATABASE_RETRY_BACKOFF agreed with the caller and gateway timeout budgets (EG-009).; Decision UD-3A-001: OCRR_DATABASE_ELIGIBILITY_TIMEOUT is not set below the pool acquisition bound (maxAcquireTimeSeconds) so that a cohort-lookup failure still returns the default cohort within the eligibility deadline, as today. |
| CHANGE-AA-005 | P1 | 1 | low | F-005 | 2 | none | none | none |
| CHANGE-AA-006 | P1 | 1 | low | F-006 | 4 | none | none | OCRR_DATABASE_POOL_MAX_VALIDATION_TIME value chosen per environment below the request deadline. |
| CHANGE-AA-007 | P1 | 1 | low | F-007 | 3 | DISC-3A-001 | none | CONFIG_SERVER_ENDPOINT confirmed in the deployment values of every environment and region before release (external deployment configuration). |
| CHANGE-AA-008 | P2 | 2 | high | F-008 | 1 | APR-3A-003 | CHANGE-AA-001, CHANGE-AA-006, CHANGE-AA-007 | After approval APR-3A-003: a build environment with Docker runs DatabaseFailoverContainerTest before releases that change the database client, pool or health code (release gate, not a priority elevation). |
| CHANGE-AA-009 | P2 | 2 | low | F-009 | 4 | none | none | Application owner chooses the staleness bound with the outage trade-off in mind (OQ-3A-010). |
| CHANGE-AA-010 | P2 | 3 | medium | F-010 | 5 | none | CHANGE-AA-003, CHANGE-AA-004 | none |
| CHANGE-AA-011 | P2 | 2 | low | F-011 | 2 | none | none | Database owner rotates the exposed dev credentials (external). |
| CHANGE-AA-012 | P3 | 2 | low | F-012 | 3 | none | none | OCRR_REGION set per region in the deployment values (external). |

## 8. Implementation Waves

Plan version 1.1 (AMEND-2026-12-01). Priority overrides did not move any wave: CHANGE-AA-007 (now P0) and CHANGE-AA-006 (now P2) stay in wave 1. Rejected changes leave every index; wave 3 is empty and removed.

```yaml
implementation_scope_index:
  plan_version: '1.1'
  amendment_ids: [AMEND-2026-12-01-001, AMEND-2026-12-01-002, AMEND-2026-12-01-003, AMEND-2026-12-01-004]
  by_priority:
    P0:
    - CHANGE-AA-007
    P1:
    - CHANGE-AA-001
    - CHANGE-AA-002
    - CHANGE-AA-004
    - CHANGE-AA-005
    P2:
    - CHANGE-AA-003
    - CHANGE-AA-006
    - CHANGE-AA-011
    P3: []
  by_wave:
    '1':
    - CHANGE-AA-001
    - CHANGE-AA-002
    - CHANGE-AA-004
    - CHANGE-AA-005
    - CHANGE-AA-006
    - CHANGE-AA-007
    '2':
    - CHANGE-AA-003
    - CHANGE-AA-011
  rejected_not_indexed:
  - CHANGE-AA-008
  - CHANGE-AA-009
  - CHANGE-AA-010
  - CHANGE-AA-012
  counts:
    planned_changes: 8
    by_priority: {P0: 1, P1: 4, P2: 3, P3: 0}
    by_wave: {'1': 6, '2': 2}
    rejected_changes: 4
  p0_p1_selection:
    selectors: {priorities: [P0, P1]}
    resolved_change_ids: [CHANGE-AA-007, CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-004, CHANGE-AA-005]
    waves_touched: ['1']
    prerequisites_outside_selection: []
    implementation_allowed_target_ids: [TGT-007-01, TGT-007-02, TGT-007-03, TGT-007-04, TGT-007-05, TGT-001-03, TGT-001-04, TGT-001-06, TGT-001-07, TGT-002-01, TGT-002-02, TGT-002-03, TGT-004-01, TGT-004-02, TGT-004-03, TGT-004-04, TGT-004-05, TGT-004-11, TGT-004-12, TGT-004-13, TGT-004-14, TGT-004-15, TGT-004-16, TGT-004-17, TGT-005-01, TGT-005-02]
    approval_gated_target_ids: [TGT-001-05, TGT-001-08, TGT-004-06, TGT-004-18]
    withdrawn_target_ids: [TGT-001-01, TGT-001-02, TGT-004-07, TGT-004-08, TGT-004-09, TGT-004-10]
implementation_waves:
  '1':
    change_ids:
    - CHANGE-AA-001
    - CHANGE-AA-002
    - CHANGE-AA-004
    - CHANGE-AA-005
    - CHANGE-AA-006
    - CHANGE-AA-007
    parallel_groups:
    - - CHANGE-AA-001
      - CHANGE-AA-002
      - CHANGE-AA-004
      - CHANGE-AA-005
      - CHANGE-AA-006
      - CHANGE-AA-007
    rationale: 'Runtime changes independent of each other (different files, or different members of application.yml, QualificationUtils.java and R2dbcConfig.java) and of wave 2. Recommended order inside the wave for a P0 and P1 run is CHANGE-AA-007 first (P0), then CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-004 and CHANGE-AA-005.'
    decisions_required:
    - APR-3A-001
    - APR-3A-004
  '2':
    change_ids:
    - CHANGE-AA-003
    - CHANGE-AA-011
    parallel_groups:
    - - CHANGE-AA-003
      - CHANGE-AA-011
    rationale: P2 changes; CHANGE-AA-003 composes the configurable retry and operation deadline of CHANGE-AA-004.
    decisions_required:
    - APR-3A-002
pre_amendment_index:
  by_priority: {P0: [], P1: [CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-004, CHANGE-AA-005, CHANGE-AA-006, CHANGE-AA-007], P2: [CHANGE-AA-003, CHANGE-AA-008, CHANGE-AA-009, CHANGE-AA-010, CHANGE-AA-011], P3: [CHANGE-AA-012]}
  by_wave: {'1': [CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-004, CHANGE-AA-005, CHANGE-AA-006, CHANGE-AA-007], '2': [CHANGE-AA-003, CHANGE-AA-008, CHANGE-AA-009, CHANGE-AA-011, CHANGE-AA-012], '3': [CHANGE-AA-010]}
```

Priority and wave are independent: wave order follows dependencies and release safety; no prerequisite inherits a downstream priority.

Version 1.0 waves (historical, superseded; do not use for Step 4):

```yaml
superseded_implementation_scope_index:
  by_priority:
    P0: []
    P1:
    - CHANGE-AA-001
    - CHANGE-AA-002
    - CHANGE-AA-004
    - CHANGE-AA-005
    - CHANGE-AA-006
    - CHANGE-AA-007
    P2:
    - CHANGE-AA-003
    - CHANGE-AA-008
    - CHANGE-AA-009
    - CHANGE-AA-010
    - CHANGE-AA-011
    P3:
    - CHANGE-AA-012
  by_wave:
    '1':
    - CHANGE-AA-001
    - CHANGE-AA-002
    - CHANGE-AA-004
    - CHANGE-AA-005
    - CHANGE-AA-006
    - CHANGE-AA-007
    '2':
    - CHANGE-AA-003
    - CHANGE-AA-008
    - CHANGE-AA-009
    - CHANGE-AA-011
    - CHANGE-AA-012
    '3':
    - CHANGE-AA-010
superseded_implementation_waves:
  '1':
    change_ids:
    - CHANGE-AA-001
    - CHANGE-AA-002
    - CHANGE-AA-004
    - CHANGE-AA-005
    - CHANGE-AA-006
    - CHANGE-AA-007
    parallel_groups:
    - - CHANGE-AA-001
      - CHANGE-AA-002
      - CHANGE-AA-004
      - CHANGE-AA-005
      - CHANGE-AA-006
      - CHANGE-AA-007
    rationale: P1 runtime changes; independent of each other (different files or different members of the same file) and of later waves.
    decisions_required:
    - APR-3A-001
    - APR-3A-004
    - DISC-3A-001
  '2':
    change_ids:
    - CHANGE-AA-003
    - CHANGE-AA-008
    - CHANGE-AA-009
    - CHANGE-AA-011
    - CHANGE-AA-012
    parallel_groups:
    - - CHANGE-AA-003
      - CHANGE-AA-008
      - CHANGE-AA-009
      - CHANGE-AA-011
      - CHANGE-AA-012
    rationale: P2/P3 changes and the shared failure-verification change; CHANGE-AA-003 composes the configurable retry of CHANGE-AA-004 and CHANGE-AA-008 tests the wave-1 behaviors.
    decisions_required:
    - APR-3A-002
    - APR-3A-003
  '3':
    change_ids:
    - CHANGE-AA-010
    parallel_groups:
    - - CHANGE-AA-010
    rationale: CHANGE-AA-010 rewrites the two cache-aside methods composed with CHANGE-AA-003 and CHANGE-AA-004.
    decisions_required: []
```

Priority and wave are independent: wave order follows dependencies and release safety; no prerequisite inherits a downstream priority.

## 9. Validation Strategy

All commands run from the workspace root with Maven against `source/pom.xml`. Commands labeled `After approval ... only:` run only once that approval is recorded and the gated targets are implemented. The full suite (`mvn -f source/pom.xml test`) must stay green after every wave. **Plan version 1.1:** the amended validation below is authoritative; the per-change detail is in each change's `SME Amendment` record. The version 1.0 validation block that follows is history.

```yaml
validation_plan_version: '1.1'
full_suite_command: mvn -f source/pom.xml test
p0_p1_selection_validation_command: mvn -f source/pom.xml -Dtest=BootstrapConfigurationTest,R2dbcHealthContributorTest,ProbeGroupsConfigurationTest,CustomerCohortServiceFallbackMetricsTest,CustomerCohortServiceTest,DatabaseResiliencePropertiesTest,RefundQualificationServiceTest,QualificationUtilsTest,DatabaseOperationTimeoutTest,ConfigServicesRetrySettingsTest,WarmUpReadDeadlineTest test
amended_per_change_validation:
  CHANGE-AA-007:
    priority: P0
    validation_commands: see SME Amendment CHANGE-AA-007 amended_validation_commands
    acceptance_criteria: see SME Amendment CHANGE-AA-007 amended_acceptance_criteria
    release_gates: see SME Amendment CHANGE-AA-007 amended_release_gates
    closure_evidence: Passing BootstrapConfigurationTest, spring-retry and spring-boot-starter-aop in the dependency tree, bootstrap.yml without the dev westus default, and the external CONFIG_SERVER_ENDPOINT confirmation per region.
  CHANGE-AA-001:
    priority: P1
    validation_commands: see SME Amendment CHANGE-AA-001 amended_validation_commands
    acceptance_criteria: see SME Amendment CHANGE-AA-001 amended_acceptance_criteria
    release_gates: see SME Amendment CHANGE-AA-001 amended_release_gates
    closure_evidence: Passing R2dbcHealthContributorTest and ProbeGroupsConfigurationTest, no r2dbcHealthIndicator bean in R2dbcConfig, the management block in application.yml, and the external probe-path confirmation per region.
  CHANGE-AA-002:
    priority: P1
    validation_commands: see SME Amendment CHANGE-AA-002 amended_validation_commands
    acceptance_criteria: see SME Amendment CHANGE-AA-002 amended_acceptance_criteria
    release_gates:
    - Dashboards or alerts on ocrr.cohort.default.responses{reason=lookup_error} defined by the operations owner (external).
    closure_evidence: Passing CustomerCohortServiceFallbackMetricsTest and CustomerCohortServiceTest, and the counter in CustomerCohortService.
  CHANGE-AA-004:
    priority: P1
    validation_commands: see SME Amendment CHANGE-AA-004 amended_validation_commands
    acceptance_criteria: see SME Amendment CHANGE-AA-004 amended_acceptance_criteria
    release_gates: see SME Amendment CHANGE-AA-004 amended_release_gates
    closure_evidence: Passing CHANGE-AA-004 tests, the validated properties class, the ocrr.database block in application.yml, and the deadline inside the three services.
  CHANGE-AA-005:
    priority: P1
    validation_commands: [mvn -f source/pom.xml -Dtest=QualificationUtilsTest test]
    acceptance_criteria: version 1.0 criteria unchanged
    release_gates: []
    closure_evidence: Passing QualificationUtilsTest and the type-based isTransientError.
  CHANGE-AA-006:
    priority: P2
    validation_commands: see SME Amendment CHANGE-AA-006 amended_validation_commands
    acceptance_criteria: see SME Amendment CHANGE-AA-006 amended_acceptance_criteria
    release_gates: see SME Amendment CHANGE-AA-006 amended_release_gates
  CHANGE-AA-003:
    priority: P2
    validation_commands: see SME Amendment CHANGE-AA-003 amended_validation_commands
    acceptance_criteria: see SME Amendment CHANGE-AA-003 amended_acceptance_criteria
  CHANGE-AA-011:
    priority: P2
    validation_commands: see SME Amendment CHANGE-AA-011 amended_validation_commands
    acceptance_criteria: see SME Amendment CHANGE-AA-011 amended_acceptance_criteria
  CHANGE-AA-008: {disposition: rejected, validation: none}
  CHANGE-AA-009: {disposition: rejected, validation: none}
  CHANGE-AA-010: {disposition: rejected, validation: none}
  CHANGE-AA-012: {disposition: rejected, validation: none}
amended_external_config_closure_rule: No finding depends on a mirror-sourced key; repository-local management.* declarations do not close the not_assessed controls of EG-002 (PLAN-INTERP-003).
step5_closure_note: Findings F-008, F-009, F-010 and F-012 are rejected for remediation; Step 5 reports them as not remediated by SME decision, not as open implementation gaps.
```

Version 1.0 validation (historical, superseded):

```yaml
superseded_full_suite_command: mvn -f source/pom.xml test
superseded_per_change_validation:
  CHANGE-AA-001:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=DatabaseHealthIndicatorTest,ProbeGroupsConfigurationTest test
    - 'After approval APR-3A-001 only: mvn -f source/pom.xml -Dtest=ReadinessIncludesDatabaseTest test'
    acceptance_criteria:
    - With ocrr.health.database.timeout set, a stalled validation query makes the r2dbc component DOWN no later than the timeout and the connection is closed (returned to the pool).
    - With the timeout unset, the r2dbc component waits for the database as before, without occupying a boundedElastic thread.
    - The r2dbc component keeps its id, detail key r2dbc and the messages 'Validation query is successful.' / 'Validation query failed.'.
    - The liveness group contains livenessState and never r2dbc; the readiness group contains readinessState.
    - 'After approval APR-3A-001 only: readiness contains r2dbc, reports DOWN while the database check is DOWN, and returns to UP after the database check recovers without a restart.'
    release_gates:
    - OCRR_HEALTH_DATABASE_TIMEOUT set per environment below the external readiness and liveness probe timeouts (EG-004).
    - Config Server configuration confirmed to deliver no conflicting management.endpoint.health.* keys, or the same values placed there (EG-002).
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-002:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=CustomerCohortServiceFallbackMetricsTest test
    acceptance_criteria:
    - A repository error still returns the default cohort (Low, zero metrics) with the same response shape and completes successfully.
    - That error increments ocrr.cohort.default.responses{reason=lookup_error,error=<exception type>} once and logs one structured warning that names the fallback.
    - An empty repository result increments ocrr.cohort.default.responses{reason=not_found,error=none} and no lookup_error counter.
    - A stored cohort increments no counter.
    - 'No new customer identifier is written to logs: the warning carries requestId, source and the exception type only.'
    release_gates:
    - Dashboards or alerts on ocrr.cohort.default.responses{reason=lookup_error} defined by the operations owner (external).
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-003:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=PolicyConfigServiceErrorCauseTest,GlobalExceptionHandlerCauseLoggingTest test
    - 'After approval APR-3A-002 only: mvn -f source/pom.xml -Dtest=GlobalExceptionHandlerDependencyFailureTest test'
    acceptance_criteria:
    - A repository error on the policy path produces NoPolicyConfigException with the database failure as cause and the unchanged message 'No policy group found in db'.
    - An empty policy table still produces NoPolicyConfigException without a cause and the same message.
    - The NoChannelConfig and NoPolicyConfig handler log lines include the root-cause type (and SQL state and error code for R2DBC exceptions); response bodies are unchanged.
    - 'After approval APR-3A-002 only: a TimeoutException or an unavailable or slow database answers 503 with error ''Database unavailable or did not respond in time''; grammar and permission failures keep 500, whether thrown directly or as the cause of another exception; an IllegalArgumentException answers 400; a missing configuration row still answers 500 ''No channel config found in db'' / ''No policy config found in db''.'
    release_gates:
    - 'After approval APR-3A-002: callers of POST /refund/eligibility, GET /cohort/{uuid}, GET /channel-config/{channel} and GET /policy-config/all informed of the 503/400 contract.'
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-004:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=DatabaseResiliencePropertiesTest,RefundQualificationServiceTest,QualificationUtilsTest,DatabaseOperationTimeoutTest,ConfigServicesRetrySettingsTest,CacheWarmUpDeadlineTest test
    - 'After approval APR-3A-004 only: mvn -f source/pom.xml -Dtest=CohortEndpointDeadlineTest test'
    acceptance_criteria:
    - With no ocrr.database.* value set, the eligibility deadline is 5 s, retries are 3 with a 2 s initial backoff, and the other endpoints have no deadline (today's behavior).
    - A configured eligibility timeout replaces the 5 s deadline; a configured operation timeout makes GET /channel-config/{channel}, GET /policy-config/all and both warm-ups fail with a TimeoutException when the whole read does not finish in time (also when rows keep arriving slowly).
    - 'After approval APR-3A-004 only: the same operation timeout ends a stalled GET /cohort/{uuid} lookup as the owner decided (error shown; counted default cohort as the alternative).'
    - A configured retry schedule is used by the channel and policy reads and completes inside its deadline.
    - Startup fails with a message naming ocrr.database.* when a configured deadline (or the eligibility deadline whenever the retry schedule is configured) is not longer than the nominal backoff total; setting only the operation deadline is checked against the schedule, not against the built-in 5 s eligibility deadline.
    release_gates:
    - Deployment values for OCRR_DATABASE_ELIGIBILITY_TIMEOUT, OCRR_DATABASE_OPERATION_TIMEOUT, OCRR_DATABASE_RETRY_MAX_ATTEMPTS and OCRR_DATABASE_RETRY_BACKOFF agreed with the caller and gateway timeout budgets (EG-009).
    - 'Decision UD-3A-001: OCRR_DATABASE_ELIGIBILITY_TIMEOUT is not set below the pool acquisition bound (maxAcquireTimeSeconds) so that a cohort-lookup failure still returns the default cohort within the eligibility deadline, as today.'
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-005:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=QualificationUtilsTest test
    acceptance_criteria:
    - R2dbcTransientResourceException, R2dbcTimeoutException, R2dbcRollbackException, TransientDataAccessResourceException and QueryTimeoutException are retryable.
    - DataAccessResourceFailureException caused by R2dbcTimeoutException (pool acquisition timeout) or by a ConnectException is retryable.
    - Grammar, permission and authentication failures are not retryable, also when wrapped or when the type is transient but the message reports a login failure.
    - The existing three classification tests keep passing.
    - A transient failure is retried up to the configured attempts and then succeeds; an authentication failure is attempted once.
    release_gates: []
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-006:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=R2dbcPoolConfigurationTest test
    acceptance_criteria:
    - With the validation query configured (default SELECT 1), a pooled connection whose validation query fails is closed and another connection is handed out instead.
    - With OCRR_DATABASE_POOL_MAX_VALIDATION_TIME set, the pool applies that limit to the validation; unset keeps the r2dbc-pool default.
    - With a blank validation query, the pool keeps today's local validation (a connection that the driver reports as open is handed out without a query).
    - Existing pool settings (initial and maximum size, idle, lifetime, acquire and create times, acquire retry) are unchanged.
    release_gates:
    - OCRR_DATABASE_POOL_MAX_VALIDATION_TIME value chosen per environment below the request deadline.
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-007:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=BootstrapConfigurationTest test
    acceptance_criteria:
    - 'With CONFIG_SERVER_ENDPOINT unset, no built-in host is used: the address stays an unresolved placeholder and, with fail-fast on (the default), startup stops with the Config client''s fail-fast error.'
    - With CONFIG_SERVER_ENDPOINT set, spring.cloud.config.uri equals that value.
    - fail-fast resolves to true unless CONFIG_SERVER_FAIL_FAST is false.
    - Unset request timeout variables keep the Config client defaults.
    - With fail-fast and an unreachable Config Server, property-source location fails immediately with the client's fail-fast error.
    - Tests that start a Spring context no longer contact a Config Server.
    release_gates:
    - CONFIG_SERVER_ENDPOINT confirmed in the deployment values of every environment and region before release (external deployment configuration).
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-008:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=StartupWithoutDatabaseTest test
    - 'After approval APR-3A-003 only: mvn -f source/pom.xml -Dtest=DatabaseFailoverContainerTest test'
    acceptance_criteria:
    - 'StartupWithoutDatabaseTest passes in the standard build: the context starts, /actuator/health/liveness answers 200 UP and /actuator/health answers 503 DOWN while the database is unreachable.'
    - 'After approval APR-3A-003 only: with Docker available, killing all application sessions is followed by a cohort read that returns the stored cohort (not the default) without a restart.'
    - 'After approval APR-3A-003 only: a paused database makes /actuator/health DOWN within the configured health timeout and UP again after unpausing, without a restart.'
    - Without Docker the container suite is skipped, not failed.
    release_gates:
    - 'After approval APR-3A-003: a build environment with Docker runs DatabaseFailoverContainerTest before releases that change the database client, pool or health code (release gate, not a priority elevation).'
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-009:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=CacheConfigTest test
    acceptance_criteria:
    - With expire-after-write set, an entry is present just before the bound and absent after it (fake ticker).
    - With nothing set, entries never expire and the maximum size is 10.
    - A configured maximum size is applied.
    release_gates:
    - Application owner chooses the staleness bound with the outage trade-off in mind (OQ-3A-010).
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-010:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=SingleFlightTest,ConfigServicesCoalescingTest test
    acceptance_criteria:
    - Five concurrent misses for one key cause one repository call and all five callers receive the same rules.
    - After a read finishes, the next miss reads again (only the cache stores results).
    - When the last waiting caller cancels, the shared database read is cancelled (as an unshared read is today) and the next caller starts a new read; while another caller still waits, the read continues.
    - When one caller gives up while another still waits, a caller arriving afterwards starts its own read (two reads in total) instead of joining the possibly stuck one; the earlier read is cancelled when its last caller leaves.
    - Errors, retries and messages of both services are unchanged.
    release_gates: []
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-011:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=CommittedCredentialsTest test
    acceptance_criteria:
    - application-local.yml contains no credential values; db.username and db.password reference environment variables.
    - CommittedCredentialsTest passes on the changed files and fails when a literal password is added to a configuration file.
    - The exposed credentials are rotated (external action, recorded as a release gate).
    release_gates:
    - Database owner rotates the exposed dev credentials (external).
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
  CHANGE-AA-012:
    validation_commands:
    - mvn -f source/pom.xml -Dtest=TelemetryConfigTest test
    acceptance_criteria:
    - With OCRR_REGION set, every meter has the tag region with that value; unset adds no tag.
    - With region and instance set, log lines contain 'region=<value> instance=<value>' after the level; with both blank, the level pattern renders exactly like Spring Boot's default %5p.
    release_gates:
    - OCRR_REGION set per region in the deployment values (external).
    closure_evidence: Passing tests listed above in the standard build, the changed repository files at the planned symbols, and for settings the deployment values named in the release gates (external).
external_config_closure_rule: No finding depends on a mirror-sourced key; repository-local management.* and logging.* declarations do not close the not_assessed controls of EG-002 (PLAN-INTERP-003).
```

## 10. Risks, Assumptions, and Open Questions

**Plan version 1.1:** the amendment register below records what changed; the registers in the following block are updated in place where Step 4 reads them (approval register, targeted discovery register, approval-required targets, library exceptions, priority overrides) and keep their version 1.0 entries otherwise.

```yaml
amended_risk_and_question_register:
  amendment_ids: [AMEND-2026-12-01-001, AMEND-2026-12-01-002, AMEND-2026-12-01-003, AMEND-2026-12-01-004]
  risks_withdrawn:
  - {id: RISK-3A-003, reason: no health timeout setting after the CHANGE-AA-001 revision}
  - {id: RISK-3A-014, reason: an illustrative max-validation-time applies by default}
  - {id: RISK-3A-017, reason: bounded Config client startup retry is now planned}
  - {id: RISK-3A-018, reason: CHANGE-AA-008 rejected}
  - {id: RISK-3A-019, reason: CHANGE-AA-008 rejected}
  - {id: RISK-3A-020, reason: CHANGE-AA-008 rejected}
  - {id: RISK-3A-021, reason: CHANGE-AA-009 rejected}
  - {id: RISK-3A-022, reason: CHANGE-AA-010 rejected}
  - {id: RISK-3A-025, reason: CHANGE-AA-012 rejected}
  - {id: RISK-3A-026, reason: CHANGE-AA-012 rejected}
  risks_added:
  - id: RISK-3A-029
    change_id: CHANGE-AA-001
    risk: Spring Boot's R2DBC indicator has no time limit; a stalled query is bounded only by the caller. A probe on the aggregate endpoint still times out instead of receiving DOWN, so the probe-path release gate is required.
  - id: RISK-3A-030
    change_id: CHANGE-AA-004
    risk: Every read path changes behavior on deployment (5 s default operation deadline on channel and policy reads and warm-ups; eligibility retry 2 x 500 ms instead of 3 x 2 s). Confirm the illustrative defaults with the application owner before release.
  - id: RISK-3A-031
    change_id: CHANGE-AA-004
    risk: isRetryInsideDeadlines computes 1L << retryMaxAttempts; values of 63 or more overflow Duration.multipliedBy, so validation fails with an ArithmeticException instead of the constraint message.
  - id: RISK-3A-032
    change_id: CHANGE-AA-004
    risk: Required @Autowired settings make every unit test that builds ChannelConfigService, PolicyConfigService or RefundQualificationService without Spring supply a populated DatabaseResilienceProperties.
  - id: RISK-3A-033
    change_id: CHANGE-AA-007
    risk: Fail-fast does not let a pod start without the Config Server; startup in both regions, including standby pods scaled up for a failover, still depends on the Config Server that CONFIG_SERVER_ENDPOINT names.
  - id: RISK-3A-034
    change_id: CHANGE-AA-002
    risk: MeterRegistry is a required injection; any test or slice that builds CustomerCohortService without a registry fails on the default-cohort paths (TGT-002-03 covers the existing test class).
  risks_carried_with_changed_context:
  - {id: RISK-3A-011, note: 'The container suite of rejected CHANGE-AA-008 no longer exercises a broken-connection scenario; confirm driver exception types against a real failover.'}
  open_questions_closed_or_withdrawn:
  - {id: OQ-3A-002, status: withdrawn, reason: no OCRR_HEALTH_DATABASE_TIMEOUT setting}
  - {id: OQ-3A-007, status: closed, reason: Spring Retry approved by the SME (AMEND-2026-12-01-004)}
  - {id: OQ-3A-008, status: withdrawn, reason: request-timeout keys withdrawn}
  - {id: OQ-3A-009, status: withdrawn, reason: CHANGE-AA-008 rejected}
  - {id: OQ-3A-010, status: withdrawn, reason: CHANGE-AA-009 rejected}
  open_questions_added:
  - {id: OQ-3A-013, change_id: CHANGE-AA-001, owner: platform_owner, question: Confirm per region that the liveness and readiness probes call the group paths under the effective port and base path.}
  - {id: OQ-3A-014, change_id: CHANGE-AA-006, owner: application_owner_or_sme, question: 'TGT-006-04: reintroduce the package-private poolConfiguration seam (a) or accept CHANGE-AA-006 without a unit test (b)?'}
  - {id: OQ-3A-015, change_id: CHANGE-AA-007, owner: platform_governance, question: Record the spring-retry exception for Config client bootstrap retry in the approved-libraries governance (non-blocking).}
  open_questions_unchanged: [OQ-3A-001, OQ-3A-003, OQ-3A-004, OQ-3A-005, OQ-3A-006, OQ-3A-011, OQ-3A-012]
  assumptions_changed:
  - {id: ASM-3A-002, note: 'Request timeout defaults are no longer restated in configuration; the retry defaults (6, 1000 ms, 1.1, 2000 ms) equal the Config client RetryProperties defaults.'}
```

```yaml
risk_register:
- id: RISK-3A-001
  change_id: CHANGE-AA-001
  risk: 'Repository-local management.endpoint.health.* values are effective only while the Config Server delivers no value for the same keys (Spring Cloud Config precedence: remote property sources override application.yml); EG-002 stays open until the server-side configuration is supplied.'
- id: RISK-3A-002
  change_id: CHANGE-AA-001
  risk: Explicit groups inherit the health endpoint's show-details setting (delivered externally, EG-002); with show-details always the probe responses would list their member components.
- id: RISK-3A-003
  change_id: CHANGE-AA-001
  risk: The timeout value must stay below every probe timeout that calls the health endpoint; probe timings are external (EG-004).
- id: RISK-3A-004
  change_id: CHANGE-AA-002
  risk: The response for database failures stays success-shaped by business decision AF-003; APP-REACT-003, APP-CORRECT-002 and AKS-ISTIO-015 remain non-compliant in Step 5 terms unless an accepted-risk record is created for that decision.
- id: RISK-3A-005
  change_id: CHANGE-AA-002
  risk: Tag error carries exception simple names; cardinality is bounded by the exception types the repository path can raise.
- id: RISK-3A-006
  change_id: CHANGE-AA-003
  risk: Changing 500 to 503/400 changes the meaning of HTTP statuses for every caller of the four endpoints; it is gated on the API owner (APR-3A-002) and must be communicated to callers before release.
- id: RISK-3A-007
  change_id: CHANGE-AA-003
  risk: Exception messages are not added to logs; only the root-cause class, SQL state and error code are logged, so no new data reaches the logs (EG-014 classification unchanged).
- id: RISK-3A-008
  change_id: CHANGE-AA-004
  risk: On GET /cohort/{uuid} a deadline would turn a stalled lookup into an error (today the call waits and a database failure returns the default cohort); because decision UD-3A-001 keeps the cohort behavior, that target is gated on the application owner (APR-3A-004).
- id: RISK-3A-009
  change_id: CHANGE-AA-004
  risk: The startup check uses the nominal backoff (before Reactor's jitter of up to 50 percent); deadlines should leave headroom above it.
- id: RISK-3A-010
  change_id: CHANGE-AA-004
  risk: Values must be chosen against caller and gateway budgets, which are external (EG-009).
- id: RISK-3A-011
  change_id: CHANGE-AA-005
  risk: Which exception types r2dbc-mssql 1.0.0 raises for each Azure SQL failover error was not verified at runtime (Step 2 boundary); the container suite of the test-assurance change exercises a broken-connection scenario after approval.
- id: RISK-3A-012
  change_id: CHANGE-AA-006
  risk: Each acquisition now costs one round trip for SELECT 1; with the pool maximum of 10 this adds per-request latency of one short query.
- id: RISK-3A-013
  change_id: CHANGE-AA-006
  risk: acquireRetry(2) bounds how many stale connections one acquisition can discard; with more stale connections than that, one request can still fail before the pool is clean (later acquisitions continue to evict).
- id: RISK-3A-014
  change_id: CHANGE-AA-006
  risk: Without OCRR_DATABASE_POOL_MAX_VALIDATION_TIME a stalled validation query is bounded only by the request deadline.
- id: RISK-3A-015
  change_id: CHANGE-AA-007
  risk: Every deployment and every developer run must now set CONFIG_SERVER_ENDPOINT; deployment values live in external Helm or Actionsfile parameters (disabled domains) and must be confirmed before release.
- id: RISK-3A-016
  change_id: CHANGE-AA-007
  risk: Local runs that relied on reaching the dev Config Server by default, or that started without it, now need CONFIG_SERVER_ENDPOINT and, when the server is unreachable, CONFIG_SERVER_FAIL_FAST=false.
- id: RISK-3A-017
  change_id: CHANGE-AA-007
  risk: Without the retry decision, a short Config Server outage during pod start fails the pod immediately; Kubernetes restarts it with its own backoff.
- id: RISK-3A-018
  change_id: CHANGE-AA-008
  risk: The full-context test also loads ocrr-common-core auto-configuration, whose contents are unknown (EG-007); it may need additional test properties.
- id: RISK-3A-019
  change_id: CHANGE-AA-008
  risk: The SQL Server container image is licensed separately; accepting it for build use is the approval APR-3A-003 and Docker availability in the build environment is external (CI is a disabled domain).
- id: RISK-3A-020
  change_id: CHANGE-AA-008
  risk: The container test schema is a test fixture derived from CohortEntity, not the production DDL.
- id: RISK-3A-021
  change_id: CHANGE-AA-009
  risk: An expired entry is read again from Azure SQL; during a database outage, requests that would have been served from a cached entry then fail. Today's never-expiring cache masks database outages for cached keys (Step 2 evidence boundary), so choosing the bound is a design trade-off for the application owner.
- id: RISK-3A-022
  change_id: CHANGE-AA-010
  risk: 'A caller that gives up while others still wait does not cancel the shared read: the read keeps its connection until the last caller that joined it leaves, bounded by those callers'' own deadlines, and all of them fail with it where today only the request on the stuck connection fails. From the first give-up on, new callers start a fresh read instead of joining it, so a stuck read never holds later requests; under repeated give-ups one key can have several reads in flight, never more than one per request as today.'
- id: RISK-3A-023
  change_id: CHANGE-AA-011
  risk: Developers using the local profile must set OCRR_LOCAL_DB_USERNAME and OCRR_LOCAL_DB_PASSWORD; without them the local profile fails at startup.
- id: RISK-3A-024
  change_id: CHANGE-AA-011
  risk: Removing the values does not remove them from history or from previously built artifacts; rotation is required.
- id: RISK-3A-025
  change_id: CHANGE-AA-012
  risk: If ocrr-common-core supplies its own Logback configuration (EG-007), the level pattern may not be used; the metric tag still applies.
- id: RISK-3A-026
  change_id: CHANGE-AA-012
  risk: Server-delivered logging.* values, if any, override the repository pattern (Config Server precedence).
- id: RISK-3A-027
  change_id: CHANGE-AA-004
  risk: An eligibility deadline shorter than the pool acquisition bound (maxAcquireTimeSeconds, 5 s by default) would turn cohort-lookup failures that return the default cohort today into deadline errors; the release gate keeps the eligibility deadline at or above that bound.
- id: RISK-3A-028
  change_id: CHANGE-AA-007
  risk: With CONFIG_SERVER_FAIL_FAST=false and no CONFIG_SERVER_ENDPOINT the client continues without remote configuration (the placeholder stays unresolved); non-local profiles then stop at connectionFactory because db.url is server-delivered, so fail-fast should stay on outside local development.
assumptions:
- id: ASM-3A-001
  assumption: Spring Boot 3.5.3 behaves like the cached 3.5.4 jars used to verify the health, binding and probe-group facts (EG-011).
- id: ASM-3A-002
  assumption: The resolved spring-cloud-config-client is 4.1.1 to 4.3.0; all three versions have the same request timeout defaults (10000 ms connect, 185000 ms read) and the same fail-fast behavior.
- id: ASM-3A-003
  assumption: ocrr-common-core (EG-007) contributes no health indicator, Logback configuration or exception handler that overrides the planned ones.
- id: ASM-3A-004
  assumption: Probes call /actuator/health/liveness and /actuator/health/readiness or the aggregate endpoint; which one is external (EG-004).
open_questions:
- id: OQ-3A-001
  change_id: CHANGE-AA-001
  question: 'AF-001 architecture decision: should the active region''s readiness withdraw on sustained Azure SQL loss under the shared failover-group listener (enables TGT-001-05 and TGT-001-08)?'
  owner: architecture_governance_review
- id: OQ-3A-002
  change_id: CHANGE-AA-001
  question: Value of OCRR_HEALTH_DATABASE_TIMEOUT per environment, below the external probe timeouts.
  owner: platform_owner
- id: OQ-3A-003
  change_id: CHANGE-AA-002
  question: Should the AF-003 decision to keep the success-shaped default be recorded as an accepted risk for APP-REACT-003, APP-CORRECT-002 and AKS-ISTIO-015 (owner and review date)?
  owner: application_owner
- id: OQ-3A-004
  change_id: CHANGE-AA-003
  question: Which status codes does the API owner approve for database unavailability and deadline expiry (503 is proposed for both) and for invalid input (400 proposed)?
  owner: api_owner
- id: OQ-3A-005
  change_id: CHANGE-AA-004
  question: Per-environment values for the eligibility deadline, the operation deadline and the retry schedule, aligned with caller and gateway budgets (EG-009).
  owner: application_owner
- id: OQ-3A-012
  change_id: CHANGE-AA-004
  question: Does decision UD-3A-001 extend to a stalled GET /cohort/{uuid} lookup, and should an expired cohort-endpoint deadline answer with an error (shown in TGT-004-06) or with the counted default cohort (APR-3A-004)?
  owner: application_owner
- id: OQ-3A-006
  change_id: CHANGE-AA-006
  question: Value of OCRR_DATABASE_POOL_MAX_VALIDATION_TIME per environment.
  owner: application_owner
- id: OQ-3A-007
  change_id: CHANGE-AA-007
  question: Approve Spring Retry (with spring-boot-starter-aop) for Spring Cloud Config client bootstrap retry, and the retry attempts and intervals (targets TGT-007-02 and TGT-007-03)?
  owner: platform_governance
- id: OQ-3A-008
  change_id: CHANGE-AA-007
  question: Values of CONFIG_SERVER_REQUEST_CONNECT_TIMEOUT and CONFIG_SERVER_REQUEST_READ_TIMEOUT per environment (unset keeps the client defaults).
  owner: platform_owner
- id: OQ-3A-009
  change_id: CHANGE-AA-008
  question: Approve use of the Microsoft SQL Server container image (license acceptance) and Docker in the build environment for the container suite (APR-3A-003), and confirm the image and tag?
  owner: platform_owner_and_legal
- id: OQ-3A-010
  change_id: CHANGE-AA-009
  question: Which staleness bound (expire-after-write) is acceptable for policy and channel rules, given that expired entries are not available during a database outage?
  owner: application_owner
- id: OQ-3A-011
  change_id: CHANGE-AA-011
  question: Who rotates the exposed dev database credentials, and by when?
  owner: database_owner
approval_register:
- id: APR-3A-001
  kind: approval
  subject: Readiness gating on Azure SQL under the shared failover-group read-write listener
  required_approvers:
  - architecture_governance_review
  step2_reference: AF-001
  status: not_available
  reason: Adding the database check to readiness changes traffic eligibility of the active region; Step 2 routed this decision (AF-001) to architecture governance because the listener is shared by both regions and cached configuration plus the default cohort can still answer requests.
  target_ids:
  - TGT-001-05
  - TGT-001-08
- id: APR-3A-002
  kind: approval
  subject: HTTP status contract for database failures, deadline expiry and invalid input
  required_approvers:
  - api_owner_partner_contract
  step2_reference: F-003 evidence boundary
  status: not_available
  reason: 'Answering 503 or 400 instead of today''s 500 changes the meaning of HTTP status codes for every caller (partner-contract change); the status values themselves need owner approval. The approval also covers the classification rule: only a failure whose cause chain shows an unavailable or slow database (timeout, Spring transient or resource-failure types, R2DBC transient or non-transient-resource types) and contains no grammar or permission failure answers 503, whether it is thrown directly or wrapped in a configuration exception; every other database failure keeps today''s 500 response.'
  target_ids:
  - TGT-003-03
  - TGT-003-05
  - TGT-003-07
  - TGT-003-08
  target_ids_added_by: AMEND-2026-12-01-004 (TGT-003-07, TGT-003-08)
- id: APR-3A-003
  kind: approval
  subject: SQL Server container image license acceptance and Docker in the build environment
  required_approvers:
  - platform_owner_and_legal
  step2_reference: F-008 evidence boundary
  status: withdrawn_change_rejected
  status_amendment_id: AMEND-2026-12-01-003
  pre_amendment_status: not_available
  reason: The Testcontainers SQL Server module starts the Microsoft SQL Server image only after its license is accepted in the repository; accepting a third-party license and running Docker in the external build environment are owner decisions.
  target_ids:
  - TGT-008-01
  - TGT-008-02
  - TGT-008-03
  - TGT-008-04
- id: APR-3A-004
  kind: approval
  subject: 'Deadline on GET /cohort/{uuid}: error or counted default cohort when the deadline expires'
  required_approvers:
  - application_owner
  step2_reference: AF-003 / UD-3A-001
  status: not_available
  reason: Decision UD-3A-001 keeps today's cohort behavior for database failures; a deadline on the cohort endpoint would end a stalled lookup with an error (or, alternatively, with the default cohort), which changes what that caller receives during a database stall. The application owner must confirm which outcome applies before the endpoint gets a deadline.
  target_ids:
  - TGT-004-06
  - TGT-004-18
- id: DISC-3A-001
  kind: discovery
  subject: Spring Retry for Spring Cloud Config client bootstrap retry
  required_approvers:
  - platform_governance
  step2_reference: F-007 required behavior
  status: resolved_by_human_sme_amendment
  status_amendment_id: AMEND-2026-12-01-004
  decided_by: Human SME reviewer
  decided_at: '2026-12-01'
  decision: Spring Retry with spring-boot-starter-aop approved for Spring Cloud Config client bootstrap retry only, with illustrative retry values (6 attempts, 1000 ms, 1.1, 2000 ms); Resilience4j stays the approved retry library for application code.
  pre_amendment_status: not_available
  reason: approved-libraries.yml approves resilience4j for retry and prohibits unapproved substitution; the Config client supports bootstrap retry only through Spring Retry, so the library decision and the retry values must come from platform governance.
  target_ids:
  - TGT-007-02
  - TGT-007-03
targeted_discovery_register:
- target_id: TGT-006-04
  change_id: CHANGE-AA-006
  repository_path: source/src/test/java/com/safeway/ocrr/config/R2dbcPoolConfigurationTest.java
  symbol: R2dbcPoolConfigurationTest
  discovery_required_reason: The SME-approved inline pool configuration (TGT-006-02) has no package-private poolConfiguration seam, so the planned mocked-pool test has no entry point.
  unresolved_inputs:
  - 'OQ-3A-014: reintroduce the seam (a) or accept the change without a unit test (b)'
  decision_register_id: OQ-3A-014
  added_by: AMEND-2026-12-01-004
- target_id: TGT-007-02
  status: resolved_by_human_sme_amendment (AMEND-2026-12-01-004)
  change_id: CHANGE-AA-007
  repository_path: source/pom.xml
  symbol: spring-retry and spring-boot-starter-aop dependencies
  discovery_required_reason: grounding/governance/approved-libraries.yml (lifecycle_status approved) lists resilience4j as the approved retry library and prohibits unapproved substitution, while the Spring Cloud Config client supports bootstrap retry only through Spring Retry. Adding Spring Retry is a platform-governance library decision that this plan must not make.
  unresolved_inputs:
  - Platform-governance decision to approve Spring Retry (and spring-boot-starter-aop) for Config client bootstrap retry
  decision_register_id: DISC-3A-001
- target_id: TGT-007-03
  status: resolved_by_human_sme_amendment (AMEND-2026-12-01-004)
  change_id: CHANGE-AA-007
  repository_path: source/src/main/resources/bootstrap.yml
  symbol: spring.cloud.config.retry.*
  discovery_required_reason: The retry keys have no effect without the Spring Retry dependency (TGT-007-02), whose approval is a pending platform-governance decision; the retry attempts and intervals also have no approved values.
  unresolved_inputs:
  - Spring Retry approval (DISC-3A-001)
  - Approved retry attempts and intervals for Config client bootstrap
  decision_register_id: DISC-3A-001
approval_required_targets:
- TGT-001-05
- TGT-001-08
- TGT-003-03
- TGT-003-05
- TGT-003-07
- TGT-003-08
- TGT-004-06
- TGT-004-18
pre_amendment_approval_required_targets:
- TGT-001-05
- TGT-001-08
- TGT-003-03
- TGT-003-05
- TGT-004-06
- TGT-004-18
- TGT-008-01
- TGT-008-02
- TGT-008-03
- TGT-008-04
approved_library_resolution_exceptions:
- target_ids:
  - TGT-007-02
  - TGT-007-03
  library: spring-retry (with spring-boot-starter-aop)
  status: approved_by_human_sme
  scope: Spring Cloud Config client bootstrap retry only
  handling: implementation_allowed (DISC-3A-001 resolved by AMEND-2026-12-01-004); governance record follow-up OQ-3A-015
  pre_amendment_status: not_approved
  pre_amendment_handling: targeted_discovery_required (DISC-3A-001)
priority_overrides:
- change_id: CHANGE-AA-007
  finding_id: F-007
  calculated_priority: P1
  calculated_rule_id: P1-RCV-006
  override_priority: P0
  override_type: human_sme
  decision_id: AMEND-2026-12-01-001
  approved_by: Human SME reviewer
  approved_at: '2026-12-01'
- change_id: CHANGE-AA-006
  finding_id: F-006
  calculated_priority: P1
  calculated_rule_id: P1-RCV-005
  override_priority: P2
  override_type: human_sme
  decision_id: AMEND-2026-12-01-002
  approved_by: Human SME reviewer
  approved_at: '2026-12-01'
disposition_amendments:
- {change_ids: [CHANGE-AA-008, CHANGE-AA-009, CHANGE-AA-010, CHANGE-AA-012], disposition: rejected, decision_id: AMEND-2026-12-01-003, approved_by: Human SME reviewer, approved_at: '2026-12-01'}
step2_evidence_gaps_and_follow_ups_carried:
- EG-001
- EG-002
- EG-003
- EG-004
- EG-005
- EG-006
- EG-007
- EG-008
- EG-009
- EG-010
- EG-011
- EG-012
- EG-013
- EG-014
- AF-001
- AF-002
- AF-003
- AF-004
- AF-005
not_planned_research_items_see_log: .copilot-tracking/plans/logs/2026-11-19/ocrr-refund-qualification-remediation-plan-log.md
```

## 11. Step 3B Report Handoff Contract

```yaml
report_handoff:
  artifact_role: authoritative_report_input
  next_phase: assessment_report_generation
  next_prompt: 03B-create-code-level-resiliency-assessment-report-schema-governed.prompt.md
  inventory_reuse_required: true
  review_reuse_required: true
  remediation_plan_reuse_required: true
  re_inventory_allowed: false
  reassessment_allowed: false
  new_findings_allowed: false
  report_must_preserve_finding_status: true
  report_must_preserve_priority: true
  illustrative_code_must_be_labeled: true
  infrastructure_findings_allowed: false
  pcf_findings_allowed: false
  report_preferences_from_scope: all priorities, testing_output_mode hidden (presentation only; tests stay authoritative here)
  plan_version: '1.1'
  amended_report_status:
    human_final_report: .copilot-tracking/plans/reports/12-01-2026-ocrr-refund-qualification-code-level-resiliency-assessment-final.md
    human_final_report_sha256: 6980a7e4a1f0228c4937d047c42e51b777678aa4bb2f9a18ab63aa64856d3755
    reconciles_with_plan_version: '1.1'
    reconciliation: 'Final report display IDs map to P0-001=CHANGE-AA-007, P1-001=CHANGE-AA-001, P1-002=CHANGE-AA-002, P1-003=CHANGE-AA-004, P1-004=CHANGE-AA-005, P2-001=CHANGE-AA-006, P2-002=CHANGE-AA-003, P2-003=CHANGE-AA-011; counts P0 1, P1 4, P2 3 (1 resiliency, 2 non-resiliency), total 8; rejected F-008, F-009, F-010 and F-012 are omitted.'
    superseded_report: .copilot-tracking/plans/reports/11-19-2026-ocrr-refund-qualification-code-level-resiliency-assessment.md
    superseded_report_handoff: .copilot-tracking/plans/handoffs/03B-report-summary.yml (pre-amendment; display IDs and counts no longer current)
    regeneration: The amendment procedure calls for rerunning Step 3B from this plan; until it is rerun, the human final report is the presentation artifact. Neither report is Step 4 implementation authority.
```

## 12. Step 4 Task Implementor Handoff Contract

```yaml
handoff:
  artifact_role: authoritative_remediation_plan
  next_phase: implementation
  next_agent: task-implementor
  approved_change_selectors_supported:
  - priorities
  - waves
  - change_ids
  approved_change_ids_required: false
  re_inventory_allowed: false
  reassessment_allowed: false
  unrelated_refactoring_allowed: false
  source_modification_allowed_in_next_phase: true
  illustrative_code_is_authoritative_patch: false
  implementation_must_validate_repository_context: true
  deviations_must_be_recorded: true
  new_findings_allowed: false
  infrastructure_changes_allowed: false
  pcf_changes_allowed: false
  implementable_without_further_approval: targets listed in the amended change-level implementation_allowed_scope.allowed_target_ids (see the SME Amendment record of each change)
  gated_targets_require: an approval record for APR-3A-001, APR-3A-002 or APR-3A-004, or the OQ-3A-014 decision for TGT-006-04
  plan_version: '1.1'
  implementation_authority:
    authoritative_plan_version: '1.1'
    superseded_plan_versions: ['1.0']
    step_4_must_use:
      plan_path: .copilot-tracking/plans/2026-11-19/ocrr-refund-qualification-remediation-plan.instructions.md
      plan_version: '1.1'
    step_4_must_not_use:
    - superseded plan copies (.copilot-tracking/plans/2026-11-19/superseded/, .copilot/prompt3a-Enhancements/)
    - Step 3B report priorities or code (11-19-2026 report and 12-01-2026 final report)
    - pre-amendment handoff summaries (superseded/03A-planning-summary-v1.0.yml, 03B-report-summary.yml)
    - SME review comments not incorporated into this plan
  amendment_ids:
  - AMEND-2026-12-01-001
  - AMEND-2026-12-01-002
  - AMEND-2026-12-01-003
  - AMEND-2026-12-01-004
  sme_amendment_precedence: For each change, the SME Amendment record (sme_amendment) and the amended implementation_allowed_scope are authoritative; target-level sme_amendment pointers override the version 1.0 change_boundary.implementation_allowed and illustrative code; version 1.0 content is history.
  rejected_change_ids_never_selectable:
  - CHANGE-AA-008
  - CHANGE-AA-009
  - CHANGE-AA-010
  - CHANGE-AA-012
  amended_available_selectors:
    priorities:
    - P0
    - P1
    - P2
    waves:
    - '1'
    - '2'
    change_ids:
    - CHANGE-AA-001
    - CHANGE-AA-002
    - CHANGE-AA-003
    - CHANGE-AA-004
    - CHANGE-AA-005
    - CHANGE-AA-006
    - CHANGE-AA-007
    - CHANGE-AA-011
  recommended_selection:
    selectors:
      priorities: [P0, P1]
    resolved_change_ids: [CHANGE-AA-007, CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-004, CHANGE-AA-005]
    implementation_order: [CHANGE-AA-007, CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-004, CHANGE-AA-005]
    implementation_allowed_target_count: 26
    approval_gated_target_ids_excluded_until_approved: [TGT-001-05, TGT-001-08, TGT-004-06, TGT-004-18]
    withdrawn_target_ids_never_implemented: [TGT-001-01, TGT-001-02, TGT-004-07, TGT-004-08, TGT-004-09, TGT-004-10]
    illustrative_code_compiled_before_step_4: false
  superseded_available_selectors:
    priorities:
    - P1
    - P2
    - P3
    waves:
    - '1'
    - '2'
    - '3'
    change_ids:
    - CHANGE-AA-001
    - CHANGE-AA-002
    - CHANGE-AA-003
    - CHANGE-AA-004
    - CHANGE-AA-005
    - CHANGE-AA-006
    - CHANGE-AA-007
    - CHANGE-AA-008
    - CHANGE-AA-009
    - CHANGE-AA-010
    - CHANGE-AA-011
    - CHANGE-AA-012
```
