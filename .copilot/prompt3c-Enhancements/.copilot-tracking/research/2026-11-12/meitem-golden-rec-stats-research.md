<!-- markdownlint-disable-file -->
# Spring Boot Active-Active Application Inventory

Authoritative Step 1 inventory for meitem-golden-rec-stats (MSP Golden Record Dashboard; assessment run meitem-golden-rec-stats-2026-11-12-001). This artifact is discovery only. It composes seven topic research documents (A-G) under composer decisions K1-K28, keeps every topic evidence item, evidence gap and uncertainty with its original identifier, and keeps approved architecture context separate from repository-observed behavior. The user asked for health emphasis; see `### Health and Probe Inventory` and `### Health Probe Control Catalog for Step 2` under `## Health and Traffic Eligibility`.

## Inventory Metadata

Run identity, snapshot, assessment scope, supplied context and input provenance. Evidence paths are workspace-relative; the application source root is `source`.

```yaml
schema_version: '1.1'
assessment_run_id: meitem-golden-rec-stats-2026-11-12-001
phase: inventory
inventory_status: complete
inventory_agent: task-researcher
repository_root: source
re_inventory_required: false
task_slug: meitem-golden-rec-stats
run_date: '2026-11-12'
generated_at: '2026-11-12T23:32:14Z'
inventory_artifact: .copilot-tracking/research/2026-11-12/meitem-golden-rec-stats-research.md
handoff_summary: .copilot-tracking/research/handoffs/01-inventory-summary.yml
evidence_path_convention: Evidence file paths are workspace-relative exactly as the topic documents recorded them (source/..., application-context/..., grounding/...); repository_root names the application source root.
evidence_id_convention: EV-<topic letter>-NNN evidence items, EG-<topic>-NNN evidence gaps, UNC-<topic>-NNN uncertainties; topic letters A-G identify the topic research documents; these are Step 1 inventory IDs, stable and never renumbered.
line_number_convention: start_line and end_line are 1-based and were computed by script against raw source bytes; original_line_range.status is exact unless marked advisory.
agent_model: Claude Opus 5.5 (copilot)
agent_model_scope: orchestrator, topic subagents A-G and the composer
composition: seven topic research documents (A-G) composed under composer decisions K1-K28
```

### Assessment Snapshot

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

### Assessment Scope Resolution

The scope context and the scope schema are distinct artifacts and both validated. Only `application_code` and `application_configuration` are enabled; disabled-domain files are recorded as presence only.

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

```yaml
disabled_domain_presence:
  rule: Paths and counts only; contents not quoted or assessed.
  files:
  - path: source/Dockerfile
    domain: container_build
    size_bytes: 1061
    token_presence_counts: {}
  - path: source/.github/workflows/build-on-commit.yml
    domain: cicd_pipeline
    size_bytes: 1276
    token_presence_counts:
      aks: 2
  - path: source/.github/workflows/deploy-nonprod.yml
    domain: cicd_pipeline
    size_bytes: 6317
    token_presence_counts:
      helm: 4
      aks: 13
      region: 12
  - path: source/.github/workflows/deploy-prod.yml
    domain: cicd_pipeline
    size_bytes: 1363
    token_presence_counts:
      helm: 1
      aks: 3
      region: 3
  - path: source/.github/workflows/nightly_veracode_scan.yml
    domain: cicd_pipeline
    size_bytes: 485
    token_presence_counts: {}
  - path: source/.github/workflows/oneclick-cicd-nonprod.yml
    domain: cicd_pipeline
    size_bytes: 9301
    token_presence_counts:
      helm: 5
      aks: 17
      region: 15
  - path: source/Actionsfile/dev
    domain: cicd_pipeline
    size_bytes: 396
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/dev2
    domain: cicd_pipeline
    size_bytes: 399
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/dev3
    domain: cicd_pipeline
    size_bytes: 399
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/dev4
    domain: cicd_pipeline
    size_bytes: 399
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/perf1
    domain: cicd_pipeline
    size_bytes: 402
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/perf1-dr
    domain: cicd_pipeline
    size_bytes: 412
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/perf2
    domain: cicd_pipeline
    size_bytes: 402
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/prod
    domain: cicd_pipeline
    size_bytes: 399
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/qa1
    domain: cicd_pipeline
    size_bytes: 396
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/qa2
    domain: cicd_pipeline
    size_bytes: 396
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/qa3
    domain: cicd_pipeline
    size_bytes: 396
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/qa4
    domain: cicd_pipeline
    size_bytes: 396
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/qa5
    domain: cicd_pipeline
    size_bytes: 396
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/qa6
    domain: cicd_pipeline
    size_bytes: 396
    token_presence_counts:
      helm: 1
  - path: source/Actionsfile/stage
    domain: cicd_pipeline
    size_bytes: 402
    token_presence_counts:
      helm: 1
  - path: source/Scripts/deploy_status_check.sh
    domain: deployment_configuration
    size_bytes: 1490
    token_presence_counts:
      aks: 6
  total_files: 22
  dockerfile_token_counts:
    run.sh: 0
    opentelemetry-javaagent: 2
    pyroscope: 2
    JAVA_OPTS: 0
    JAVA_TOOL_OPTIONS: 0
    -Xmx: 0
    MaxRAMPercentage: 0
    ENTRYPOINT: 0
    CMD: 2
    HEALTHCHECK: 0
    EXPOSE: 1
  helm_chart_files_present: false
  kubernetes_manifest_files_present: false
```

```yaml
disabled_domain_presence_B:
- path: source/Dockerfile
  size_bytes: 1061
  excluding_domain: container_build
  classification: container image definition
  content_inventoried: false
- path: source/run.sh
  size_bytes: 433
  excluding_domain: container_build
  classification: container launch script (absolute container paths); classified by reading, content not inventoried
  content_inventoried: false
- path: source/Scripts/deploy_status_check.sh
  size_bytes: 1490
  excluding_domain: deployment_configuration
  classification: deployment verification script (cluster pod readiness polling); classified by reading, content not inventoried
  content_inventoried: false
- path: source/Actionsfile/
  file_count: 15
  files:
  - dev
  - dev2
  - dev3
  - dev4
  - perf1
  - perf1-dr
  - perf2
  - prod
  - qa1
  - qa2
  - qa3
  - qa4
  - qa5
  - qa6
  - stage
  excluding_domain: cicd_pipeline
  classification: per-environment deployment parameter files
  content_inventoried: false
- path: source/.github/workflows/
  file_count: 5
  files:
  - build-on-commit.yml
  - deploy-nonprod.yml
  - deploy-prod.yml
  - nightly_veracode_scan.yml
  - oneclick-cicd-nonprod.yml
  excluding_domain: cicd_pipeline
  classification: GitHub Actions workflows (build, deploy, scan)
  content_inventoried: false
```

```yaml
disabled_domain_presence_D:
- domain: frontend_application
  status: disabled
  file: source/src/main/resources/templates/golden-record-view.ftlh
  presence: dashboard calls message-count for three topic names and polls image-change counts every 8 s
  evidence:
  - EV-D-043
  - EV-D-044
- domain: deployment_configuration
  status: disabled
  presence: KAFKA_* and GOLDEN_PUBLISH_CDC_TOPIC values are injected outside application code (application.yml comment names the Helm chart); values not inspected
  evidence:
  - EV-D-003
```

### Supplied Architecture Context

Approved application architecture context 1.0.0 (lifecycle approved, no context_id). The Kafka source scenario (active_standby) and the target scenario (independent_regional_active_active) are recorded separately. No solution architecture context was supplied.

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

### Input Artifacts

```yaml
input_artifacts:
- path: application-context/application-architecture-context.yml
  sha256: 2a259b854c76c7698e0b0dbbc4431d8ca4d693227ca98c72eb57a2ea6cebad64
  size_bytes: 15334
  line_count: 334
  line_endings: CRLF
- path: application-context/assessment-scope-context.yml
  sha256: 1e4abddf7f1cd35cc3e3ae0709c776e543285d62fdec27ae266989b7f2e4c209
  size_bytes: 1682
  line_count: 52
  line_endings: CRLF
- path: application-context/assessment-context.md
  sha256: 79e1005eefa988dd95eb662b32c8cfc433732ceb626fbb5c8afc45a98e6eded7
  size_bytes: 412
  line_count: 22
  line_endings: CRLF
- path: application-context/reference-architecture-registry.yml
  sha256: abf1950649e75b386bcf509743ad26a07bf30b1871dbfae16d0961c02581068e
  size_bytes: 11157
  line_count: 221
  line_endings: CRLF
- path: application-context/designs/Atlas-design.md
  sha256: 3bed1d14782e811345e97910041ace2c21aab28f851d2bc0dce024df5d1efa7a
  size_bytes: 7779
  line_count: 61
  line_endings: CRLF
- path: application-context/designs/Kafka-design.md
  sha256: d5d748d9897b25a7d264ce3d1fb00a8a78c81ddbe428f8272287b6e8adccb02a
  size_bytes: 5663
  line_count: 60
  line_endings: CRLF
- path: application-context/designs/Processing-design.md
  sha256: 3f6ed42ddf53d924fca6777ab8ed5f254ff3c5dacc9a88611a9d5685de471e32
  size_bytes: 7198
  line_count: 59
  line_endings: CRLF
- path: application-context/config-mirrors/README.md
  sha256: 76eeb874836033ddc11ed80ba2b12f8f7212c927479f4a5b1ee7abad4bd88db8
  size_bytes: 3792
  line_count: 81
  line_endings: CRLF
- path: grounding/registry/dependency-standard-registry.yml
  sha256: 7300787783c088eb50bcdbf7a3e4b6750c030f5a84dd2177edcd12ff801c6913
  size_bytes: 25100
  line_count: 705
  line_endings: CRLF
- path: grounding/registry/assessment-domain-standard-registry-additions.yml
  sha256: 4d961cee433c29670bc7944b9db923c957ef2fa6d255b794c38fe2953ab14eab
  size_bytes: 2278
  line_count: 72
  line_endings: CRLF
- path: grounding/governance/assessment-scope-schema.yml
  sha256: 9dce01ff03ea76aa633de9a9d301f5cc926686e3fc491acba02d3607f12cd275
  size_bytes: 6181
  line_count: 162
  line_endings: CRLF
- path: grounding/governance/shared-service-assessment-scope-schema.yml
  sha256: 9f96c76157917adf72659123d4ab7d6296a5e42d32b802d60f0c4e422d90fd1b
  size_bytes: 5729
  line_count: 117
  line_endings: CRLF
- path: grounding/governance/shared-service-operating-model-policy.yml
  sha256: abb81fb4862314b966f2879f7290c32000fc17e0c82440870db35f2ec7dfdf77
  size_bytes: 4430
  line_count: 83
  line_endings: CRLF
- path: grounding/governance/kafka-operating-scenario-policy.yml
  sha256: f7e1524055f46d3203226bab7c8e5aad9ef84da09e98c7ee9241d2b8c73ba3c8
  size_bytes: 19220
  line_count: 409
  line_endings: CRLF
- path: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  sha256: fb4a764254eabf9b08cd09e8d87ba64d0e1efdacc8ac9ecbabeb4e99c7ad34aa
  size_bytes: 7033
  line_count: 116
  line_endings: CRLF
- path: grounding/governance/cosmos-mongodb-variant-policy.yml
  sha256: 4d11a62b87d0c7ba1d566f00bb2f9fd9bb6a1cb9c9f569f7dea44ca5d1970ff3
  size_bytes: 9869
  line_count: 150
  line_endings: CRLF
- path: grounding/governance/dse-cassandra-operating-scenario-policy.yml
  sha256: 6c952203ce76db1f5b7067332cb896986194f46bb42738d7129acd4ee07f57ff
  size_bytes: 12728
  line_count: 305
  line_endings: CRLF
- path: grounding/governance/external-configuration-resolution-policy.yml
  sha256: f6a1ad2947933f35ba4b36915d3e7af457d6e1001a6455f638867984bfff20b4
  size_bytes: 9539
  line_count: 190
  line_endings: CRLF
- path: grounding/governance/resiliency-finding-qualification-policy.yml
  sha256: 86605bbd8185acf1f7f2f8c0c3b3bc8de9631697b47ca7f07f5e55e7dabdf798
  size_bytes: 4862
  line_count: 122
  line_endings: CRLF
- path: grounding/governance/phase-handoff-schema.yml
  sha256: 5cf2c9aee5a1d2f483cf8762df24bbde91c94fa86585507da8de6a08260d76ae
  size_bytes: 7948
  line_count: 282
  line_endings: CRLF
- path: grounding/exclusions/pcf-code-assessment-exclusion.md
  sha256: 475b9380c4a2397cf07362d7f02bc282c49f9e7aaef44651176243c15e816a5e
  size_bytes: 929
  line_count: 18
  line_endings: CRLF
- path: prompts/01-create-inventory-hve-task-researcher.prompt.md
  sha256: 662e32011acbb61a09fe1ecf7e7191bc0cbccbb7d979cde8f58a5fb309524ed3
  size_bytes: 54753
  line_count: 1010
  line_endings: CRLF
- path: .github/prompts/01-inventory.prompt.md
  sha256: 6d2ad6f8b134240a29f85fb6eefb9ce48b08314f1b2e3036d6ecee271d9c3bf3
  size_bytes: 4530
  line_count: 61
  line_endings: CRLF
- path: .github/copilot-instructions.md
  sha256: 61e2ef62aafd3412fc7202002839c964cc559c56d6232bbfe862033fc9882dcd
  size_bytes: 23684
  line_count: 555
  line_endings: CRLF
- path: tools/validate_atlas_kafka_scenario.py
  sha256: 58b49f6476067f0044c7f28203a3268e933f09df96dfc271c14b5730bfa70874
  size_bytes: 9877
  line_count: 179
  line_endings: CRLF
- path: tools/validate_external_configuration_sources.py
  sha256: 3b0ad24a4502b77ce86347cd1ebef37c047d982f2b6a78c8b3aba97e131feefb
  size_bytes: 16959
  line_count: 309
  line_endings: CRLF
inputs_not_present:
- application-context/solution-architecture-context.yml
non_input_context_files:
  application-context/Samples:
  - application-architecture-context-CosmosDB-NoSQL.yml
  - application-architecture-context-SQL+CosmosDB.yml
  - application-architecture-context-SQL-NoCosmosDB.yml
  - application-architecture-context-dse-cassandra-kafka-active-active.yml
  - application-architecture-context-mongodb-atlas-global-kafka-active-active copy.yml
  - application-architecture-context-mongodb-atlas-global-kafka-active-active.yml
  - application-architecture-context-noDB-Kafka.yml
  note: Samples and Templates folders are examples; not read as inputs.
```

```yaml
composer_input_artifacts:
- path: .copilot-tracking/research/subagents/2026-11-12/01-composer-decisions.md
  sha256: 3142c442b208090a12861b0d49f84f687cada22fde4031d58a2073940864db8e
  size_bytes: 21259
- path: .copilot-tracking/research/subagents/2026-11-12/00-orchestration-plan.md
  sha256: 63f273e271c47dc577ca3319536d90028966f1fa09aa1061c47929481b3c5e12
  size_bytes: 2482
- path: prompts/01-create-inventory-hve-task-researcher.prompt.md
  sha256: 662e32011acbb61a09fe1ecf7e7191bc0cbccbb7d979cde8f58a5fb309524ed3
  size_bytes: 54753
- path: .github/prompts/01-inventory.prompt.md
  sha256: 6d2ad6f8b134240a29f85fb6eefb9ce48b08314f1b2e3036d6ecee271d9c3bf3
  size_bytes: 4530
- path: .github/copilot-instructions.md
  sha256: 61e2ef62aafd3412fc7202002839c964cc559c56d6232bbfe862033fc9882dcd
  size_bytes: 23684
- path: grounding/governance/phase-handoff-schema.yml
  sha256: 5cf2c9aee5a1d2f483cf8762df24bbde91c94fa86585507da8de6a08260d76ae
  size_bytes: 7948
- path: grounding/registry/dependency-standard-registry.yml
  sha256: 7300787783c088eb50bcdbf7a3e4b6750c030f5a84dd2177edcd12ff801c6913
  size_bytes: 25100
- path: grounding/governance/kafka-operating-scenario-policy.yml
  sha256: f7e1524055f46d3203226bab7c8e5aad9ef84da09e98c7ee9241d2b8c73ba3c8
  size_bytes: 19220
- path: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  sha256: fb4a764254eabf9b08cd09e8d87ba64d0e1efdacc8ac9ecbabeb4e99c7ad34aa
  size_bytes: 7033
```

### Topic Research Documents

```yaml
topic_research_documents:
- topic: A
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-golden-rec-stats-topic-A-research.md
  subject: governance, scope, registry, scenario policy, snapshot, external configuration, PCF, workloads, qualification inputs
  sha256: 903c39d8cc09623edc511509d6633ea30cfeee48635e7043aee8324a1354d02a
  size_bytes: 216817
- topic: B
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-golden-rec-stats-topic-B-research.md
  subject: build, runtime, configuration, security and session, observability, JVM
  sha256: c341cb309bb98b2732278fc6717a4193153c5073e83d57a3866c29ca5d06a65b
  size_bytes: 135277
- topic: C
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-golden-rec-stats-topic-C-research.md
  subject: data stores (MongoDB, IBM DB2 SIMS, Spring Session), state, consistency
  sha256: 7cc90dff4b344006b6577207fa53d0fbe5f8d71e2d52aff6f0815c3d25ff5354
  size_bytes: 132380
- topic: D
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-golden-rec-stats-topic-D-research.md
  subject: Kafka consumers, AdminClient, scenario inputs, Rule 006 facts
  sha256: fd93aff73cb422060628d1e0c83f7acf92228aca7568dd04942225093ecd9a70
  size_bytes: 68471
- topic: E
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-golden-rec-stats-topic-E-research.md
  subject: HTTP inbound and outbound, SMTP, authentication, tests
  sha256: 388f1a1e0135e401bb926c1dee5dbcdcffe1660da377e6509f86d999ab7c0f64
  size_bytes: 183760
- topic: F
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-golden-rec-stats-topic-F-research.md
  subject: async work, scheduling, executors, lifecycle, local state, multi-instance matrix, regional awareness
  sha256: a5192da36612ce71e86e9c122cc49b0fd1cfc122a089c2349c4d87768a105648
  size_bytes: 75811
- topic: G
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-golden-rec-stats-topic-G-research.md
  subject: health checks, probes, actuator, graceful shutdown
  sha256: 8431be85eddc1b861d5145bbd9644b4ac0ef37647198ef961810f4038f89b649
  size_bytes: 96888
```

```yaml
topic_c_metadata:
  topic: C
  title: 'Data stores: MongoDB Atlas (golden record and MEITEM source), IBM DB2 (SIMS), Spring Session store'
  assessment_workspace: meitem-golden-rec-stats-11122026
  repository_root: source
  phase: inventory
  id_prefixes:
    evidence: EV-C-
    evidence_gap: EG-C-
    uncertainty: UNC-C-
    mongodb_integration: MDB-INT-
    write_site: WS-C-
    side_effect: SE-C-
    context_match_observation: CMO-C-
  governing_inputs_read:
  - .github/copilot-instructions.md
  - prompts/01-create-inventory-hve-task-researcher.prompt.md
  - application-context/application-architecture-context.yml
  - application-context/designs/Atlas-design.md
  - application-context/designs/Processing-design.md
  - grounding/governance/shared-service-assessment-scope-schema.yml
  - grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  - grounding/governance/cosmos-mongodb-variant-policy.yml
  - grounding/dependencies/springboot-mongodb.md
  - grounding/registry/dependency-standard-registry.yml
  framework_verification_sources:
  - '~/.m2 spring-boot-dependencies 3.4.12 BOM (nearest cached to plugin 3.4.13): mongodb.version 5.2.1, spring-session.version 3.4.6, db2-jdbc.version 11.5.9.0'
  - '~/.m2 spring-boot-autoconfigure 3.4.12 jar: configuration metadata and session auto-configuration class constants'
  - '~/.m2 mongodb-driver-core 5.2.1 and bson 5.2.1 jars: MongoClientSettings defaults printed by a Java 21 source-launcher program'
  scan_method: os.walk filesystem scans plus comment-stripped Java token scans and script-verified evidence ranges
  scanned_text_files: 126
  main_java_files: 60
  test_java_files: 0
  disabled_domain_files_used: none (Dockerfile, Actionsfile and Scripts were not inspected for this topic)
```

```yaml
topic_e_metadata:
  topic: E
  topic_title: HTTP inbound and outbound, SMTP mail, authentication flows, APIM and ingress indicators, test inventory
  assessment_date: '2026-11-12'
  application: MSP Golden Record Dashboard
  repository_name: meitem-golden-rec-stats
  repository_root: source
  assessment_snapshot_type: workspace_snapshot
  framework: Spring Boot 3.4.13 (plugin), Java 17, Spring MVC + FreeMarker
  discovery_method:
  - os.walk over source/ excluding .git, build, .gradle, bin, out, target
  - comment- and string-stripped scans for mapping annotations, client construction, and call sites
  - brace-matched handler ranges; anchor-resolved evidence ranges verified against raw file lines by script (symbol tokens present, first and last lines dumped)
  - library defaults read from cached jar bytecode and POMs in the local Maven cache (no build executed)
  counts:
    main_java_files: 60
    controller_classes: 14
    rest_controllers: 12
    mvc_view_controllers: 2
    handler_methods: 73
    path_bindings: 76
    handlers_by_http_method:
      GET: 58
      POST: 9
      PUT: 1
      PATCH: 4
      DELETE: 1
    state_changing_handlers: 17
    handlers_with_catch_exception: 42
    controller_advice_classes: 0
    outbound_http_dependencies: 3
    outbound_http_client_instances: 3
    smtp_send_call_sites: 2
    test_java_files: 0
    test_resource_files: 1
    evidence_items: 131
  ownership_boundaries:
    mongo_db2_state_and_session_store_internals: topic C
    kafka_consumers_and_admin_client: topic D
    executors_async_and_lifecycle: topic F
    health_and_probes: topic G
    build_and_configuration_absence: topic B
    governance_registry_scope: topic A
  disabled_domain_handling: 'Dockerfile, Actionsfile, .github workflows, Scripts, run.sh: presence-only boolean scans; no values quoted'
```

```yaml
topic_f_scope:
  topic: F
  subjects:
  - async_and_executors
  - scheduling_and_background_workloads
  - lifecycle_startup_shutdown
  - local_in_memory_state
  - multi_instance_execution_matrix
  - regional_and_standby_awareness
  assessed_root: source
  scan_basis:
    production_java_root: source/src/main/java
    production_java_files_walked: 60
    resource_root: source/src/main/resources
    resource_files:
    - source/src/main/resources/META-INF/additional-spring-configuration-metadata.json
    - source/src/main/resources/application-local.yml.example
    - source/src/main/resources/application.yml
    - source/src/main/resources/static/chatbot.png
    - source/src/main/resources/templates/golden-record-view.ftl
    - source/src/main/resources/templates/golden-record-view.ftlh
    - source/src/main/resources/templates/login.ftlh
    - source/src/main/resources/templates/login.html
    test_java_files_walked: 0
    excluded_directories:
    - .git
    - .gradle
    - bin
    - build
    - out
    - target
    comment_handling: line and block comments stripped before annotation and call counting
    gitignore_note: workspace search honors source/.gitignore; counts and absence claims use os.walk
  boot_metadata_basis:
    declared_boot_version: 3.4.13
    cached_metadata_versions_read:
    - 3.4.12
    - 3.4.6
    - 3.2.0
    note: Boot 3.4.13 jars are not in the local Maven cache; 3.4.12 and 3.4.6 metadata agree on every key cited here and bracket the declared version.
    evidence_refs:
    - EV-F-057
  disabled_domains_presence_only:
  - container_build
  - cicd_pipeline
  - deployment_configuration
  - frontend_application
  - infrastructure_as_code
  - deployed_infrastructure
  approved_context_echo:
    source_deployment:
      operating_model: active_standby
      traffic_model: single_active
      regions:
      - region: westus
        role: primary
        processing_state: active
      - region: eastus
        role: disaster_recovery
        processing_state: standby
    target_deployment:
      operating_model: active_active
      traffic_model: multi_active
      regions:
      - region: westus2
        processing_state: active
      - region: westus
        processing_state: active
      same_application_artifact_across_regions: true
    kafka_target: independent_regional_active_active (KAFKA-SCENARIO-006 expected), cluster per region, not stretched
    mongodb_target: Atlas Global Cluster (single primary per shard)
    note: Approved intent is echoed for orientation only and is kept separate from repository observations below.
```

```yaml
topic_g_metadata:
  topic: G
  status: complete
  evidence_items: 66
  library_metadata_facts: 29
  health_controls_loadable_catalog: 43
  health_controls_other_standards: 22
  evidence_gaps: 5
  uncertainties: 4
  boot_version_declared: 3.4.13
  boot_metadata_bracket: 3.4.12 and 3.5.4
```

### Phase Handoff Schema Reference

```yaml
phase_handoff_schema:
  path: grounding/governance/phase-handoff-schema.yml
  schema_id: ASSESSMENT-PHASE-HANDOFF
  schema_version: 1.4.0
  inventory_handoff_location: .copilot-tracking/research/handoffs/
  inventory_handoff_file: .copilot-tracking/research/handoffs/01-inventory-summary.yml
  evidence_refs:
  - EV-A-088
  - EV-A-089
```

## Application Profile

One deployable workload: a Java 17 Spring Boot 3.4.13 servlet service with FreeMarker server-rendered views, built with Gradle (single project). The runtime platform `aks` comes from approved context and is labelled with that provenance. Frontend detection was skipped by scope.

```yaml
application_profile:
  application_name: meitem-golden-rec-stats
  context_application_name: MSP Golden Record Dashboard
  language: java
  java_version: '17'
  java_version_basis: sourceCompatibility and targetCompatibility JavaVersion.VERSION_17 (no toolchain)
  framework: spring-boot
  framework_version: 3.4.13
  framework_version_basis: org.springframework.boot Gradle plugin 3.4.13 with io.spring.dependency-management 1.1.4
  build_tool: gradle
  web_stack: servlet (embedded Tomcat) with FreeMarker server-rendered views
  runtime_platform: aks
  runtime_platform_provenance: approved_context
  runtime_platform_basis: approved context runtime_expectations.jvm-runtime execution_platform aks (source and target); not observed in enabled-domain repository files
  repository_root: source
  modules:
  - meitem-goldenrec-stats (single Gradle project)
  frontend:
    detection_status: skipped_by_scope
    framework: none
    framework_version: unknown
    version_basis: unknown
    data_layers: []
    ssr_detected: unknown
    ssr_mode: none
    basis: frontend_application disabled; no package.json under source/ (topic A)
  evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-021
  - EV-B-023
  - EV-A-005
```

```yaml
workloads:
- id: meitem-golden-rec-stats-service
  kind: service
  language: java
  language_version: '17'
  framework: spring-boot
  framework_version: 3.4.13
  version_basis: gradle_plugin_declaration
  root: source
  build_system: gradle (single project)
  build_file: source/build.gradle
  project_name: meitem-goldenrec-stats
  main_class: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  main_java_files: 60
  test_java_files: 0
  server_side_templates:
  - source/src/main/resources/templates/golden-record-view.ftl
  - source/src/main/resources/templates/golden-record-view.ftlh
  - source/src/main/resources/templates/login.ftlh
  - source/src/main/resources/templates/login.html
  server_side_template_note: FreeMarker templates are rendered inside the same Spring Boot process; no separate server_rendering workload.
  api_documentation_libraries: springdoc-openapi-starter-webmvc-ui 2.8.14 and springfox artifacts declared (usage owned by topic B)
  evidence_refs:
  - EV-A-142
  - EV-A-143
  - EV-A-158
  - EV-A-159
  - EV-A-160
  - EV-A-152
  - EV-A-156
repository_model:
  deployable_workloads: 1
  exception_required: false
frontend_detection:
  status: skipped_by_scope
  frontend_application_scope: disabled
  package_json_found: false
  lockfiles_or_tsconfig_found: []
  browser_assets_present_presence_only:
  - source/figma-prototype.html [documentation]
  - source/GoldenRecordViewer.md_files/chart.umd.min.js [documentation]
  - source/src/main/resources/static/chatbot.png [production static asset]
  ssr_detected: not_evaluated_frontend_disabled
non_deployable_items:
- path: source/create_test_user.py
  kind: developer utility script
  evidence_refs:
  - EV-A-205
- path: source/run.sh
  kind: launch script (container entry candidate; see UNC-A-011)
  evidence_refs:
  - EV-A-206
- path: source/src/main/resources/application-local.yml.example
  kind: example configuration not loaded by Spring
  evidence_refs:
  - EV-A-204
- path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/test.code-workspace
  kind: IDE workspace file inside src/main
- path: source/libs/
  kind: binary jars (contentone SDK, db2 license, OpenTelemetry agent, Pyroscope agent) not referenced as Gradle file dependencies
```

### Build and Bootstrap

```yaml
build_profile_B:
  build_tool: gradle
  gradle_wrapper_version: '8.9'
  gradle_wrapper_network_timeout_ms: 10000
  project_name: meitem-goldenrec-stats
  group: com.albertsons.meitem
  version: 0.0.1-SNAPSHOT
  java_source_compatibility: '17'
  java_target_compatibility: '17'
  gradle_toolchain_declared: false
  spring_boot_plugin_version: 3.4.13
  dependency_management_plugin_version: 1.1.4
  other_plugins:
  - java
  - jacoco
  - org.sonarqube 5.1.0.4882
  - com.gorylenko.gradle-git-properties 2.4.1
  packaging: executable Spring Boot jar from the org.springframework.boot plugin defaults (no war plugin, no bootJar or jar customization)
  bom_imports_declared: none beyond the Boot plugin; ext springCloudVersion and springCloudGcpVersion are set but not read by any dependencyManagement block
  resolution_strategy_forces:
  - de.flapdoodle.embed:de.flapdoodle.embed.mongo:4.21.0
  - org.apache.commons:commons-compress:1.27.1
  - commons-io:commons-io:2.18.0
  process_resources_extra: GRAttributesFromLegacyEG.xlsx copied from the project root to the classpath root
  quality_tooling: jacoco report excludes com/albertsons/meitem/goldenrecord/** classes; SonarQube excludes **/*.java from analysis and test analysis
  jvm_flags_in_enabled_domain_files: none (no -Xmx, -Xms, RAM percentage, GC, container-support or JAVA_TOOL_OPTIONS tokens in build.gradle, gradle.properties (absent), application config or main code)
  evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-003
  - EV-B-004
  - EV-B-020
  - EV-B-019
  - EV-B-016
  - EV-B-017
  - EV-B-018
  - EV-B-021
  - EV-B-022
```

```yaml
application_profile_B:
  language: java
  java_language_level: '17'
  framework: spring-boot
  framework_version: 3.4.13
  framework_version_basis: org.springframework.boot Gradle plugin version in build.gradle
  web_stack: servlet (spring-boot-starter-web with embedded Tomcat) plus FreeMarker server-side views
  packaging: executable Spring Boot jar
  main_class: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  application_name: meitem-golden-rec-stats
  server_port: 8080
  servlet_context_path: /msp-golden-record
  main_class_annotations:
  - '@EnableCaching'
  - '@SpringBootApplication(exclude MongoAutoConfiguration, MongoDataAutoConfiguration, MongoReactiveAutoConfiguration, MongoReactiveDataAutoConfiguration, DataSourceAutoConfiguration, DataSourceTransactionManagerAutoConfiguration)'
  - '@ComponentScan(basePackages com.albertsons.meitem)'
  - '@EnableMongoRepositories(repository package, mongoTemplateRef meitemGoldenrecordMongoTemplate)'
  - '@EnableConfigurationProperties(MeitemGoldenRecordPropertiesConfig, MeitemDevPropertiesConfig, SimsDb2PropertiesConfig)'
  enable_annotations_absent_in_main_code:
  - '@EnableScheduling'
  - '@EnableAsync'
  - '@EnableMongoHttpSession'
  - '@EnableRetry'
  - '@EnableKafka'
  scheduling_present: false
  async_annotations_present: false
  virtual_threads_enabled: false
  controllers:
    rest_controllers: 12
    mvc_view_controllers: 2
  frontend_detection: skipped by scope (frontend_application disabled); FreeMarker templates are server-rendered views of this Spring Boot service
  evidence_refs:
  - EV-B-023
  - EV-B-024
  - EV-B-025
  - EV-B-027
  - EV-B-109
```

### Architecture Relationship Context

Approved context declares no upstream or downstream dependency keys and records external side effects as unknown. Repository-observed side effects are kept separately under `## State and Consistency` (OBS-001).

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

### Repository-Observed Interactions

Direct interactions observed in repository code only: inbound contracts, outbound dependencies and endpoint aliases (topic E), consumed events (topic D; nothing is produced), self-started workloads (topic F), state stores (topic C) and secret sources as environment variable names only (topics E and B).

```yaml
repository_observed_interactions:
  evidence_scope: repository_observed
  composition_sources:
    inbound_contracts: E
    direct_outbound_dependencies: E
    produced_events: D
    consumed_events: D
    scheduled_workloads: F
    direct_state_stores: C
    direct_secret_sources: E and B (environment variable names only)
    unresolved_endpoint_aliases: E
  inbound_contracts:
  - contract_ref: IN-E-001
    method: GET
    paths:
    - /auth/login
    handler: AuthenticationController.showLoginPage
    state_mutation: none
    evidence_refs:
    - EV-E-101
  - contract_ref: IN-E-002
    method: POST
    paths:
    - /auth/login
    handler: AuthenticationController.handleLogin
    state_mutation: state_changing
    evidence_refs:
    - EV-E-102
  - contract_ref: IN-E-003
    method: POST
    paths:
    - /auth/signup
    handler: AuthenticationController.handleSignup
    state_mutation: state_changing
    evidence_refs:
    - EV-E-103
  - contract_ref: IN-E-004
    method: GET
    paths:
    - /auth/logout
    handler: AuthenticationController.logout
    state_mutation: state_changing
    evidence_refs:
    - EV-E-104
  - contract_ref: IN-E-005
    method: GET
    paths:
    - /api/v1/data-compare/nutritionInfo
    handler: DataCompareController.compareNutritionInfo
    state_mutation: none
    evidence_refs:
    - EV-E-105
  - contract_ref: IN-E-006
    method: GET
    paths:
    - /api/v1/division-expansion/status
    handler: DivisionExpansionController.getStatus
    state_mutation: none
    evidence_refs:
    - EV-E-106
  - contract_ref: IN-E-007
    method: GET
    paths:
    - /api/v1/division-expansion
    handler: DivisionExpansionController.getDivisionExpansions
    state_mutation: none
    evidence_refs:
    - EV-E-107
  - contract_ref: IN-E-008
    method: POST
    paths:
    - /api/v1/reports/new-item-summary/send
    handler: EmailReportController.sendNewItemSummaryReport
    state_mutation: state_changing
    evidence_refs:
    - EV-E-108
  - contract_ref: IN-E-009
    method: POST
    paths:
    - /api/v1/reports/health-claims-csv/send
    handler: EmailReportController.sendHealthClaimsCsv
    state_mutation: state_changing
    evidence_refs:
    - EV-E-109
  - contract_ref: IN-E-010
    method: GET
    paths:
    - /api/v1/golden-records
    handler: GoldenItemRecordController.getAllRecords
    state_mutation: none
    evidence_refs:
    - EV-E-110
  - contract_ref: IN-E-011
    method: GET
    paths:
    - /api/v1/golden-records/{id}
    handler: GoldenItemRecordController.getRecordById
    state_mutation: none
    evidence_refs:
    - EV-E-111
  - contract_ref: IN-E-012
    method: GET
    paths:
    - /api/v1/golden-records/upc/{upc}
    handler: GoldenItemRecordController.getRecordByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-112
  - contract_ref: IN-E-013
    method: GET
    paths:
    - /api/v1/golden-records/smic-groups
    handler: GoldenItemRecordController.getSmicGroups
    state_mutation: none
    evidence_refs:
    - EV-E-113
  - contract_ref: IN-E-014
    method: GET
    paths:
    - /api/v1/golden-records/combined/upc/{upc}
    handler: GoldenItemRecordController.getCombinedDataByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-114
  - contract_ref: IN-E-015
    method: GET
    paths:
    - /api/v1/golden-records/ods/upc/{upc}
    handler: GoldenItemRecordController.getOdsDataByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-115
  - contract_ref: IN-E-016
    method: GET
    paths:
    - /api/v1/golden-records/mapping/gr-ods-paths
    handler: GoldenItemRecordController.getGrOdsMappingPaths
    state_mutation: none
    evidence_refs:
    - EV-E-116
  - contract_ref: IN-E-017
    method: GET
    paths:
    - /api/v1/golden-records/mapping/unique-msp-goldenrecord-attributes
    handler: GoldenItemRecordController.getUniqueMspGoldenRecordAttributesByGroupCategory
    state_mutation: none
    evidence_refs:
    - EV-E-117
  - contract_ref: IN-E-018
    method: GET
    paths:
    - /api/v1/golden-records/upc-all/{upc}
    handler: GoldenItemRecordController.getAllRecordsByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-118
  - contract_ref: IN-E-019
    method: GET
    paths:
    - /api/v1/golden-records/item/{itemId}
    handler: GoldenItemRecordController.getRecordByItemId
    state_mutation: none
    evidence_refs:
    - EV-E-119
  - contract_ref: IN-E-020
    method: GET
    paths:
    - /api/v1/golden-records/item-all/{itemId}
    handler: GoldenItemRecordController.getAllRecordsByItemId
    state_mutation: none
    evidence_refs:
    - EV-E-120
  - contract_ref: IN-E-021
    method: POST
    paths:
    - /api/v1/golden-records
    handler: GoldenItemRecordController.createRecord
    state_mutation: state_changing
    evidence_refs:
    - EV-E-121
  - contract_ref: IN-E-022
    method: PUT
    paths:
    - /api/v1/golden-records/{id}
    handler: GoldenItemRecordController.updateRecord
    state_mutation: state_changing
    evidence_refs:
    - EV-E-122
  - contract_ref: IN-E-023
    method: PATCH
    paths:
    - /api/v1/golden-records/{id}/attribute
    handler: GoldenItemRecordController.updateRecordAttribute
    state_mutation: state_changing
    evidence_refs:
    - EV-E-123
  - contract_ref: IN-E-024
    method: PATCH
    paths:
    - /api/v1/golden-records/{id}/attributes
    handler: GoldenItemRecordController.updateRecordAttributes
    state_mutation: state_changing
    evidence_refs:
    - EV-E-124
  - contract_ref: IN-E-025
    method: PATCH
    paths:
    - /api/v1/golden-records/upc/{upc}/attribute
    handler: GoldenItemRecordController.updateRecordAttributeByUpc
    state_mutation: state_changing
    evidence_refs:
    - EV-E-125
  - contract_ref: IN-E-026
    method: PATCH
    paths:
    - /api/v1/golden-records/item/{itemId}/attribute
    handler: GoldenItemRecordController.updateRecordAttributeByItemId
    state_mutation: state_changing
    evidence_refs:
    - EV-E-126
  - contract_ref: IN-E-027
    method: DELETE
    paths:
    - /api/v1/golden-records/{id}
    handler: GoldenItemRecordController.deleteRecord
    state_mutation: state_changing
    evidence_refs:
    - EV-E-127
  - contract_ref: IN-E-028
    method: GET
    paths:
    - /api/v1/golden-records/health
    handler: GoldenItemRecordController.health
    state_mutation: none
    evidence_refs:
    - EV-E-128
  - contract_ref: IN-E-029
    method: GET
    paths:
    - /item-view
    handler: GoldenItemRecordViewController.viewByUpc
    state_mutation: state_changing
    evidence_refs:
    - EV-E-129
  - contract_ref: IN-E-030
    method: POST
    paths:
    - /item-view/update
    handler: GoldenItemRecordViewController.updateAttributeByUpc
    state_mutation: state_changing
    evidence_refs:
    - EV-E-130
  - contract_ref: IN-E-031
    method: GET
    paths:
    - /api/v1/gr-stats
    handler: GoldenRecordStatisticsController.getStats
    state_mutation: none
    evidence_refs:
    - EV-E-131
  - contract_ref: IN-E-032
    method: GET
    paths:
    - /api/v1/gr-stats/groups
    handler: GoldenRecordStatisticsController.getGroupStats
    state_mutation: none
    evidence_refs:
    - EV-E-132
  - contract_ref: IN-E-033
    method: GET
    paths:
    - /api/v1/item-overview/upc/{upc}
    handler: ItemOverviewController.getByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-133
  - contract_ref: IN-E-034
    method: GET
    paths:
    - /api/v1/item-overview/item/{itemId}
    handler: ItemOverviewController.getByItemId
    state_mutation: none
    evidence_refs:
    - EV-E-134
  - contract_ref: IN-E-035
    method: GET
    paths:
    - /api/v1/item-overview/count
    handler: ItemOverviewController.getCount
    state_mutation: none
    evidence_refs:
    - EV-E-135
  - contract_ref: IN-E-036
    method: GET
    paths:
    - /api/v1/item-overview/originator-source-stats
    handler: ItemOverviewController.getOriginatorSourceStats
    state_mutation: none
    evidence_refs:
    - EV-E-136
  - contract_ref: IN-E-037
    method: GET
    paths:
    - /api/v1/item-overview/navigation-type-stats
    handler: ItemOverviewController.getNavigationTypeStats
    state_mutation: none
    evidence_refs:
    - EV-E-137
  - contract_ref: IN-E-038
    method: GET
    paths:
    - /api/v1/item-overview/sims-new-item-stats
    handler: ItemOverviewController.getSimsNewItemStats
    state_mutation: none
    evidence_refs:
    - EV-E-138
  - contract_ref: IN-E-039
    method: GET
    paths:
    - /api/v1/item-overview/sims-new-item-stats-summary
    handler: ItemOverviewController.getSimsNewItemStatsSummary
    state_mutation: none
    evidence_refs:
    - EV-E-139
  - contract_ref: IN-E-040
    method: GET
    paths:
    - /api/v1/item-overview/msp-new-item-stats
    handler: ItemOverviewController.getMspNewItemStats
    state_mutation: none
    evidence_refs:
    - EV-E-140
  - contract_ref: IN-E-041
    method: GET
    paths:
    - /api/v1/item-overview/msp-new-item-stats-summary
    handler: ItemOverviewController.getMspNewItemStatsSummary
    state_mutation: none
    evidence_refs:
    - EV-E-141
  - contract_ref: IN-E-042
    method: GET
    paths:
    - /api/v1/item-overview/new-item-creation
    handler: ItemOverviewController.getNewItemCreation
    state_mutation: none
    evidence_refs:
    - EV-E-142
  - contract_ref: IN-E-043
    method: GET
    paths:
    - /api/v1/item-overview/new-item-creation-summary
    handler: ItemOverviewController.getNewItemCreationSummary
    state_mutation: none
    evidence_refs:
    - EV-E-143
  - contract_ref: IN-E-044
    method: GET
    paths:
    - /api/v1/item-overview/last-updated-category-stats
    handler: ItemOverviewController.getLastUpdatedCategoryStats
    state_mutation: none
    evidence_refs:
    - EV-E-144
  - contract_ref: IN-E-045
    method: GET
    paths:
    - /api/v1/item-overview/nutrition-facts-stats
    handler: ItemOverviewController.getNutritionFactsStats
    state_mutation: none
    evidence_refs:
    - EV-E-145
  - contract_ref: IN-E-046
    method: GET
    paths:
    - /api/v1/item-overview/nutrition-facts-category-stats
    handler: ItemOverviewController.getNutritionFactsCategoryStats
    state_mutation: none
    evidence_refs:
    - EV-E-146
  - contract_ref: IN-E-047
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-stats
    handler: ItemOverviewController.getHealthClaimsStats
    state_mutation: none
    evidence_refs:
    - EV-E-147
  - contract_ref: IN-E-048
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-count
    handler: ItemOverviewController.getHealthClaimsCount
    state_mutation: none
    evidence_refs:
    - EV-E-148
  - contract_ref: IN-E-049
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-count-estimate
    handler: ItemOverviewController.getHealthClaimsCountEstimate
    state_mutation: none
    evidence_refs:
    - EV-E-149
  - contract_ref: IN-E-050
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-group-codes
    handler: ItemOverviewController.getHealthClaimsGroupCodes
    state_mutation: none
    evidence_refs:
    - EV-E-150
  - contract_ref: IN-E-051
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-diff-count
    handler: ItemOverviewController.getHealthClaimsDiffCount
    state_mutation: none
    evidence_refs:
    - EV-E-151
  - contract_ref: IN-E-052
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-stats-diff-only
    handler: ItemOverviewController.getHealthClaimsStatsDiffOnly
    state_mutation: none
    evidence_refs:
    - EV-E-152
  - contract_ref: IN-E-053
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-stats-norank-only
    handler: ItemOverviewController.getHealthClaimsStatsNoRankOnly
    state_mutation: none
    evidence_refs:
    - EV-E-153
  - contract_ref: IN-E-054
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-stats-notingr-only
    handler: ItemOverviewController.getHealthClaimsStatsNotInGrOnly
    state_mutation: none
    evidence_refs:
    - EV-E-154
  - contract_ref: IN-E-055
    method: GET
    paths:
    - /api/v1/item-overview/ods-health-claims
    handler: ItemOverviewController.getOdsHealthClaims
    state_mutation: none
    evidence_refs:
    - EV-E-155
  - contract_ref: IN-E-056
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-sources
    handler: ItemOverviewController.getHealthClaimsSources
    state_mutation: none
    evidence_refs:
    - EV-E-156
  - contract_ref: IN-E-057
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-csv-chunk
    handler: ItemOverviewController.getHealthClaimsCsvChunk
    state_mutation: none
    evidence_refs:
    - EV-E-157
  - contract_ref: IN-E-058
    method: GET
    paths:
    - /api/v1/item-overview/all
    handler: ItemOverviewController.getAll
    state_mutation: none
    evidence_refs:
    - EV-E-158
  - contract_ref: IN-E-059
    method: GET
    paths:
    - /api/v1/kafka/message-count
    handler: KafkaController.getMessageCount
    state_mutation: none
    evidence_refs:
    - EV-E-159
  - contract_ref: IN-E-060
    method: GET
    paths:
    - /api/v1/kafka/image-change-count-24h
    handler: KafkaController.getImageChangeCount24Hours
    state_mutation: none
    evidence_refs:
    - EV-E-160
  - contract_ref: IN-E-061
    method: GET
    paths:
    - /api/v1/kafka/image-change-count-7d
    handler: KafkaController.getImageChangeCount7Days
    state_mutation: none
    evidence_refs:
    - EV-E-161
  - contract_ref: IN-E-062
    method: GET
    paths:
    - /api/v1/kafka/image-change-items-7d
    handler: KafkaController.getImageChangeItems7Days
    state_mutation: none
    evidence_refs:
    - EV-E-162
  - contract_ref: IN-E-063
    method: GET
    paths:
    - /api/v1/kafka/debug/image-change-item-messages
    handler: KafkaController.getDebugImageChangeItemMessages
    state_mutation: none
    evidence_refs:
    - EV-E-163
  - contract_ref: IN-E-064
    method: POST
    paths:
    - /api/v1/enriched-attributes/legacy-eg
    handler: LegacyEgEnrichedAttributesController.loadFromLegacyEg
    state_mutation: state_changing
    evidence_refs:
    - EV-E-164
  - contract_ref: IN-E-065
    method: GET
    paths:
    - /api/v1/enriched-attributes/config
    handler: LegacyEgEnrichedAttributesController.getConfig
    state_mutation: none
    evidence_refs:
    - EV-E-165
  - contract_ref: IN-E-066
    method: GET
    paths:
    - /api/v1/meitem-dev/collections
    handler: MeitemDevMetadataController.listCollections
    state_mutation: none
    evidence_refs:
    - EV-E-166
  - contract_ref: IN-E-067
    method: GET
    paths:
    - /api/v1/meitem-dev/collections/{collection}/sample-fields
    handler: MeitemDevMetadataController.getSampleFields
    state_mutation: none
    evidence_refs:
    - EV-E-167
  - contract_ref: IN-E-068
    method: GET
    paths:
    - /api/v1/ods-attributes/search
    - /api/v1/msp-ods/search
    handler: MspOdsAttributesController.searchMspOdsData
    state_mutation: none
    evidence_refs:
    - EV-E-168
  - contract_ref: IN-E-069
    method: GET
    paths:
    - /api/v1/ods-attributes/collections
    - /api/v1/msp-ods/collections
    handler: MspOdsAttributesController.getAvailableCollections
    state_mutation: none
    evidence_refs:
    - EV-E-169
  - contract_ref: IN-E-070
    method: POST
    paths:
    - /api/v1/ods-attributes/update
    - /api/v1/msp-ods/update
    handler: MspOdsAttributesController.updateOdsData
    state_mutation: state_changing
    evidence_refs:
    - EV-E-170
  - contract_ref: IN-E-071
    method: POST
    paths:
    - /api/v1/publish
    handler: PublishGoldenRecordController.publish
    state_mutation: state_changing
    evidence_refs:
    - EV-E-171
  - contract_ref: IN-E-072
    method: GET
    paths:
    - /api/v1/publish/config
    handler: PublishGoldenRecordController.getConfig
    state_mutation: none
    evidence_refs:
    - EV-E-172
  - contract_ref: IN-E-073
    method: GET
    paths:
    - /test
    handler: TestController.test
    state_mutation: none
    evidence_refs:
    - EV-E-173
  direct_outbound_dependencies:
  - dependency_ref: OD-E-001
    name: GoldenRecord publish API
    protocol: http
    method: POST
    endpoint_alias_ref: UA-E-001
    mutating: true
    evidence_refs:
    - EV-E-006
    - EV-E-008
    - EV-E-010
    - EV-E-011
    - EV-E-012
  - dependency_ref: OD-E-002
    name: Legacy EG OAuth token endpoint
    protocol: http
    method: POST
    endpoint_alias_ref: UA-E-002
    mutating: false
    evidence_refs:
    - EV-E-007
    - EV-E-009
    - EV-E-013
    - EV-E-014
    - EV-E-015
    - EV-E-016
  - dependency_ref: OD-E-003
    name: GoldenRecord service enriched attributes from Legacy EG
    protocol: http
    method: POST
    endpoint_alias_ref: UA-E-001
    mutating: true
    evidence_refs:
    - EV-E-008
    - EV-E-017
  - dependency_ref: OD-E-004
    name: SMTP mail relay
    protocol: smtp
    method: JavaMailSender.send(MimeMessage)
    endpoint_alias_ref: UA-E-003
    mutating: true
    evidence_refs:
    - EV-E-004
    - EV-E-018
    - EV-E-020
    - EV-E-021
  produced_events: []
  produced_events_basis: the publish proxy forwards kafkaTopicName values to the remote GoldenRecord service over HTTP; any Kafka production happens in that remote service (SE-D-001)
  consumed_events:
  - ref: CE-D-001
    topic: MEITEM-GOLDEN-RECORD
    interaction: consumer
    consumer: kafka-listener-24h-MEITEM-GOLDEN-RECORD
  - ref: CE-D-002
    topic: MEITEM-GOLDEN-RECORD
    interaction: consumer
    consumer: kafka-listener-7d-MEITEM-GOLDEN-RECORD
  - ref: CE-D-003
    topic: MEITEM-GOLDEN-RECORD
    interaction: consumer_on_demand
    consumer: debug_on_demand_consumer (HTTP request thread)
  - ref: CE-D-004
    topic: caller-supplied topic name; MEITEM-goldenpublish-cdc maps to kafka.connection.topic.golden-publish-cdc (env GOLDEN_PUBLISH_CDC_TOPIC)
    interaction: admin_offset_query
    consumer: none (AdminClient metadata and offsets only)
  scheduled_workloads:
  - workload_ref: SCHED-F-001
    trigger_type: startup_continuous_loop
    interaction: consumes MEITEM-GOLDEN-RECORD (read-only, no commits) into in-memory 24h state
    evidence_refs:
    - EV-F-003
    - EV-F-005
    - EV-F-006
  - workload_ref: SCHED-F-002
    trigger_type: startup_continuous_loop
    interaction: consumes MEITEM-GOLDEN-RECORD (read-only, no commits) into in-memory 7-day state
    evidence_refs:
    - EV-F-008
    - EV-F-009
  - workload_ref: SCHED-F-003
    trigger_type: startup_one_shot
    interaction: creates golden-record collection gr_stats_audit when absent
    evidence_refs:
    - EV-F-017
  - workload_ref: SCHED-F-004
    trigger_type: startup_one_shot
    interaction: creates golden-record collection ods_stats_audit when absent
    evidence_refs:
    - EV-F-018
  - workload_ref: SCHED-F-005
    trigger_type: startup_one_shot
    interaction: reads gr_goldenitemrecord aggregations into in-memory caches
    evidence_refs:
    - EV-F-019
  - workload_ref: SCHED-F-006
    trigger_type: startup_one_shot
    interaction: reads gr_attributeMapping into in-memory maps
    evidence_refs:
    - EV-F-039
  - workload_ref: SCHED-F-007
    trigger_type: startup_one_shot
    interaction: reads the packaged workbook into memory
    evidence_refs:
    - EV-F-040
  cron_scheduled_workloads: []
  direct_state_stores:
  - store: mongodb
    integration: MDB-INT-001
    database: golden record (${MEITEM_GOLDENRECORD_MONGODB_DBNAME})
    access: read_write
    evidence_refs:
    - EV-C-002
    - EV-C-003
  - store: mongodb
    integration: MDB-INT-002
    database: MEITEM source (${MEITEM_SOURCE_MONGODB_DBNAME})
    access: read_write (one write path)
    evidence_refs:
    - EV-C-004
    - EV-C-005
    - EV-C-079
  - store: ibm-db2
    integration: simsDb2DataSource
    database: SIMS (SQLDAT3 schema)
    access: read_only_conditional
    evidence_refs:
    - EV-C-101
    - EV-C-105
  direct_secret_sources:
  - id: SEC-E-001
    source: environment variable
    names:
    - EG_TOKEN_CLIENT_ID
    - EG_TOKEN_CLIENT_SECRET
    repository_default: empty
    consumer: OD-E-002
    evidence_refs:
    - EV-E-007
  - id: SEC-E-002
    source: environment variable
    names:
    - MAIL_SMTP_USERNAME
    - MAIL_SMTP_PASSWORD
    repository_default: username literal address; password empty
    consumer: OD-E-004
    evidence_refs:
    - EV-E-004
  - id: SEC-E-003
    source: environment variable
    names:
    - SPRING_SECURITY_USER_NAME
    - SPRING_SECURITY_USER_PASSWORD
    repository_default: literal defaults for both (values not quoted)
    consumer: property-defined Spring Security user (AUTH-E-006)
    evidence_refs:
    - EV-E-003
  additional_secret_environment_variables_B:
    credential_environment_variables:
    - EG_TOKEN_CLIENT_ID
    - EG_TOKEN_CLIENT_SECRET
    - KAFKA_PASSWORD
    - KAFKA_USERNAME
    - MAIL_SMTP_PASSWORD
    - MAIL_SMTP_USERNAME
    - MEITEM_GOLDENRECORD_MONGODB_PWD
    - MEITEM_GOLDENRECORD_MONGODB_USER_NAME
    - MEITEM_SOURCE_MONGODB_PWD
    - MEITEM_SOURCE_MONGODB_USER_NAME
    - SIMS_DB2_PASSWORD
    - SIMS_DB2_USERNAME
    - SPRING_SECURITY_USER_NAME
    - SPRING_SECURITY_USER_PASSWORD
    endpoint_environment_variables:
    - EG_TOKEN_GENERATION_URL
    - GOLDENRECORD_PUBLISH_BASE_URL
    - KAFKA_BOOTSTRAP_SERVERS
    - MAIL_SMTP_HOST
    - MEITEM_GOLDENRECORD_MONGODB_HOST
    - MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX
    - MEITEM_SOURCE_MONGODB_HOST
    - MEITEM_SOURCE_MONGODB_URL_PREFIX
    - SIMS_DB2_URL
    values_recorded: false
  unresolved_endpoint_aliases:
  - id: UA-E-001
    alias: GOLDENRECORD_PUBLISH_BASE_URL (goldenrecord.publish.base-url) with GOLDENRECORD_PUBLISH_CONTEXT_PATH
    used_by:
    - OD-E-001
    - OD-E-003
    repository_default: 'present: a development westus AKS hostname'
    deployed_value: not in enabled scope (deployment configuration disabled)
    regional_selection: single value per deployment; no region-aware selection in code
    evidence_refs:
    - EV-E-006
  - id: UA-E-002
    alias: EG_TOKEN_GENERATION_URL (eg.auth.egTokenGenerationUrl)
    used_by:
    - OD-E-002
    repository_default: empty
    deployed_value: not in enabled scope
    regional_selection: none
    evidence_refs:
    - EV-E-007
  - id: UA-E-003
    alias: MAIL_SMTP_HOST and MAIL_SMTP_PORT (spring.mail.host, spring.mail.port)
    used_by:
    - OD-E-004
    repository_default: 'present: corporate mail-router hostname and port 25'
    deployed_value: not in enabled scope
    regional_selection: none
    evidence_refs:
    - EV-E-004
  secret_store_clients: none (no Key Vault or credential client in source)
  external_side_effect_refs:
  - SE-E-001
  - SE-E-002
  - SE-E-003
  - SE-E-004
  - SE-C-001
  - SE-C-002
  - SE-C-003
  - SE-D-001
```

```yaml
repository_observed_interactions_preliminary_A:
  provenance: topic_a_walk_preliminary
  authoritative_owner: topics C, D, E
  items:
  - interaction: two MongoDB clients created with MongoClients.create (golden record, meitemdev)
    evidence_refs:
    - EV-A-164
    - EV-A-165
  - interaction: Kafka KafkaConsumer threads and AdminClient against kafka.connection bootstrap servers
    evidence_refs:
    - EV-A-171
    - EV-A-176
    - EV-A-175
  - interaction: outbound HTTP through RestClient in PublishGoldenRecordService, LegacyEgOAuthTokenService, LegacyEgEnrichedAttributesService
    evidence_refs:
    - EV-A-178
    - EV-A-179
    - EV-A-180
  - interaction: SMTP send through JavaMailSender in EmailReportService
    evidence_refs:
    - EV-A-181
    - EV-A-182
  - interaction: IBM DB2 JdbcTemplate created only when simsdb2.enabled=true (default false)
    evidence_refs:
    - EV-A-183
    - EV-A-184
    - EV-A-185
    - EV-A-193
  not_named_in_context_narrative:
  - Legacy EG OAuth token endpoint
  - Legacy EG enriched attributes endpoint
```

### Inbound Controller Catalog

```yaml
inbound_controller_catalog:
- id: IN-E-001
  http_method: GET
  paths:
  - /auth/login
  handler: AuthenticationController.showLoginPage
  handler_line_range:
    start_line: 27
    end_line: 34
  controller_stereotype: Controller
  response_type: login (FreeMarker template login.ftlh)
  produces: framework default (not declared)
  auth_requirement: permitAll (/auth/**)
  state_mutation: none
  data_dependencies: HTTP session read
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Redirects to /item-view when the session already holds a user.
  evidence_refs:
  - EV-E-101
- id: IN-E-002
  http_method: POST
  paths:
  - /auth/login
  handler: AuthenticationController.handleLogin
  handler_line_range:
    start_line: 36
    end_line: 65
  controller_stereotype: Controller
  response_type: redirect:/item-view or login
  produces: framework default (not declared)
  auth_requirement: permitAll (/auth/**)
  state_mutation: writes session attributes (user, username, fullName, role); may re-save the user profile with a BCrypt hash (EV-E-025)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) userprofiles; session repository
  idempotency_facts: repeatable; each success rewrites session attributes
  request_thread_work: BCrypt verification on the request thread
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Mongo errors inside authenticate() are swallowed and render the invalid-credentials view.
  evidence_refs:
  - EV-E-102
  - EV-E-025
- id: IN-E-003
  http_method: POST
  paths:
  - /auth/signup
  handler: AuthenticationController.handleSignup
  handler_line_range:
    start_line: 67
    end_line: 92
  controller_stereotype: Controller
  response_type: redirect:/item-view#signup or /auth/login
  produces: framework default (not declared)
  auth_requirement: permitAll (/auth/**)
  state_mutation: inserts a user profile (EV-E-026)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) userprofiles
  idempotency_facts: check-then-insert by username and email; no unique index declared in this repository
  request_thread_work: BCrypt encode on the request thread
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: 'In-handler gate: session user required and role maintainer; otherwise redirect with a session message.'
  evidence_refs:
  - EV-E-103
  - EV-E-026
- id: IN-E-004
  http_method: GET
  paths:
  - /auth/logout
  handler: AuthenticationController.logout
  handler_line_range:
    start_line: 94
    end_line: 98
  controller_stereotype: Controller
  response_type: redirect:/auth/login
  produces: framework default (not declared)
  auth_requirement: permitAll (/auth/**)
  state_mutation: session.invalidate() (deletes the session record)
  data_dependencies: session repository
  idempotency_facts: repeatable
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: State change on GET.
  evidence_refs:
  - EV-E-104
- id: IN-E-005
  http_method: GET
  paths:
  - /api/v1/data-compare/nutritionInfo
  handler: DataCompareController.compareNutritionInfo
  handler_line_range:
    start_line: 19
    end_line: 26
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) gr_legacyEG_comparison
  idempotency_facts: safe read
  request_thread_work: paged find (page, size from caller, size unbounded)
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: DataCompareService logs and rethrows; no handler catch.
  evidence_refs:
  - EV-E-105
- id: IN-E-006
  http_method: GET
  paths:
  - /api/v1/division-expansion/status
  handler: DivisionExpansionController.getStatus
  handler_line_range:
    start_line: 28
    end_line: 36
  controller_stereotype: RestController
  response_type: ResponseEntity<Map<String, Object>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: none (bean presence check)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-106
- id: IN-E-007
  http_method: GET
  paths:
  - /api/v1/division-expansion
  handler: DivisionExpansionController.getDivisionExpansions
  handler_line_range:
    start_line: 38
    end_line: 59
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: SIMS IBM DB2 via JdbcTemplate (EV-E-037)
  idempotency_facts: safe read
  request_thread_work: DB2 SQL on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body; IllegalStateException returns 503
  cacheable: false
  notes: IllegalStateException maps to 503 when DB2 is not configured.
  evidence_refs:
  - EV-E-107
  - EV-E-037
- id: IN-E-008
  http_method: POST
  paths:
  - /api/v1/reports/new-item-summary/send
  handler: EmailReportController.sendNewItemSummaryReport
  handler_line_range:
    start_line: 25
    end_line: 57
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: sends one SMTP email (external side effect SE-E-003)
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview reads; optional SIMS DB2
  idempotency_facts: no idempotency key or dedupe; a repeated request sends another email
  request_thread_work: Mongo reads, optional DB2 query, and synchronous SMTP send on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body; IllegalStateException returns 503
  cacheable: false
  notes: Recipients come from the request body field emails (comma list). IllegalStateException maps to 503.
  evidence_refs:
  - EV-E-108
  - EV-E-021
- id: IN-E-009
  http_method: POST
  paths:
  - /api/v1/reports/health-claims-csv/send
  handler: EmailReportController.sendHealthClaimsCsv
  handler_line_range:
    start_line: 59
    end_line: 98
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: sends one SMTP email per chunk, up to 1000 (external side effect SE-E-004)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) health-claims cursor reads
  idempotency_facts: no idempotency key; a retry after partial failure resends from part 1
  request_thread_work: chunk loop of Mongo reads plus SMTP sends on the request thread (EV-E-020)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body; IllegalStateException returns 400
  cacheable: false
  notes: Recipients from the request body (comma, semicolon, or whitespace separated); chunkSize caller-controlled with default 10000. IllegalStateException maps to 400.
  evidence_refs:
  - EV-E-109
  - EV-E-019
  - EV-E-020
- id: IN-E-010
  http_method: GET
  paths:
  - /api/v1/golden-records
  handler: GoldenItemRecordController.getAllRecords
  handler_line_range:
    start_line: 77
    end_line: 87
  controller_stereotype: RestController
  response_type: ResponseEntity<List<GoldenItemRecord>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) via GoldenItemRecordRepository.findAll()
  idempotency_facts: safe read
  request_thread_work: unbounded findAll of the collection into memory
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-110
- id: IN-E-011
  http_method: GET
  paths:
  - /api/v1/golden-records/{id}
  handler: GoldenItemRecordController.getRecordById
  handler_line_range:
    start_line: 92
    end_line: 107
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-111
- id: IN-E-012
  http_method: GET
  paths:
  - /api/v1/golden-records/upc/{upc}
  handler: GoldenItemRecordController.getRecordByUpc
  handler_line_range:
    start_line: 112
    end_line: 127
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: true
  notes: '@Cacheable grByUpc on the controller method caches the ResponseEntity, including 404 responses, in the default in-process cache (EV-E-029).'
  evidence_refs:
  - EV-E-112
  - EV-E-029
- id: IN-E-013
  http_method: GET
  paths:
  - /api/v1/golden-records/smic-groups
  handler: GoldenItemRecordController.getSmicGroups
  handler_line_range:
    start_line: 132
    end_line: 187
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) (collection name from the caller)
  idempotency_facts: safe read
  request_thread_work: aggregation over the whole collection named by the caller
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-113
- id: IN-E-014
  http_method: GET
  paths:
  - /api/v1/golden-records/combined/upc/{upc}
  handler: GoldenItemRecordController.getCombinedDataByUpc
  handler_line_range:
    start_line: 192
    end_line: 262
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: two CompletableFuture.supplyAsync calls on the common ForkJoinPool joined without timeout, then a per-request ForkJoinPool for ODS collections (EV-E-036)
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: true
  notes: '@Cacheable combinedByUpc caches the ResponseEntity, including 404 responses.'
  evidence_refs:
  - EV-E-114
  - EV-E-036
- id: IN-E-015
  http_method: GET
  paths:
  - /api/v1/golden-records/ods/upc/{upc}
  handler: GoldenItemRecordController.getOdsDataByUpc
  handler_line_range:
    start_line: 267
    end_line: 288
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: per-request ForkJoinPool fan-out with unbounded get() (EV-E-036)
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: true
  notes: '@Cacheable odsDataByUpc caches the ResponseEntity, including 404 responses.'
  evidence_refs:
  - EV-E-115
  - EV-E-036
- id: IN-E-016
  http_method: GET
  paths:
  - /api/v1/golden-records/mapping/gr-ods-paths
  handler: GoldenItemRecordController.getGrOdsMappingPaths
  handler_line_range:
    start_line: 293
    end_line: 309
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: in-memory mapping loaded by AttributeMappingService
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: true
  notes: '@Cacheable grOdsMappingPaths.'
  evidence_refs:
  - EV-E-116
- id: IN-E-017
  http_method: GET
  paths:
  - /api/v1/golden-records/mapping/unique-msp-goldenrecord-attributes
  handler: GoldenItemRecordController.getUniqueMspGoldenRecordAttributesByGroupCategory
  handler_line_range:
    start_line: 314
    end_line: 411
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) (collection name from the caller)
  idempotency_facts: safe read
  request_thread_work: find of every matching document with no limit, then per-path ODS name lookups
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: The only try block catches NumberFormatException; other exceptions propagate.
  evidence_refs:
  - EV-E-117
- id: IN-E-018
  http_method: GET
  paths:
  - /api/v1/golden-records/upc-all/{upc}
  handler: GoldenItemRecordController.getAllRecordsByUpc
  handler_line_range:
    start_line: 716
    end_line: 725
  controller_stereotype: RestController
  response_type: ResponseEntity<List<GoldenItemRecord>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-118
- id: IN-E-019
  http_method: GET
  paths:
  - /api/v1/golden-records/item/{itemId}
  handler: GoldenItemRecordController.getRecordByItemId
  handler_line_range:
    start_line: 730
    end_line: 744
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-119
- id: IN-E-020
  http_method: GET
  paths:
  - /api/v1/golden-records/item-all/{itemId}
  handler: GoldenItemRecordController.getAllRecordsByItemId
  handler_line_range:
    start_line: 749
    end_line: 758
  controller_stereotype: RestController
  response_type: ResponseEntity<List<GoldenItemRecord>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-120
- id: IN-E-021
  http_method: POST
  paths:
  - /api/v1/golden-records
  handler: GoldenItemRecordController.createRecord
  handler_line_range:
    start_line: 763
    end_line: 773
  controller_stereotype: RestController
  response_type: ResponseEntity<GoldenItemRecord>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: inserts or replaces a golden item record (repository.save, EV-E-030)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: not idempotent without a client-supplied id; with an id, save replaces the document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: No role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-121
  - EV-E-030
- id: IN-E-022
  http_method: PUT
  paths:
  - /api/v1/golden-records/{id}
  handler: GoldenItemRecordController.updateRecord
  handler_line_range:
    start_line: 778
    end_line: 795
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: full document replacement after findById (EV-E-030)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: same body yields the same end state; no version or precondition check
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: No role check and no audit entry.
  evidence_refs:
  - EV-E-122
  - EV-E-030
- id: IN-E-023
  http_method: PATCH
  paths:
  - /api/v1/golden-records/{id}/attribute
  handler: GoldenItemRecordController.updateRecordAttribute
  handler_line_range:
    start_line: 800
    end_line: 829
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on the golden item record, then an audit insert into gr_stats_audit with source api/id/attribute (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: repeated identical request yields the same field values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: HttpSession used only to read the username and role for the audit entry; no role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-123
  - EV-E-032
- id: IN-E-024
  http_method: PATCH
  paths:
  - /api/v1/golden-records/{id}/attributes
  handler: GoldenItemRecordController.updateRecordAttributes
  handler_line_range:
    start_line: 834
    end_line: 860
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on the golden item record, then an audit insert into gr_stats_audit with source api/id/attributes (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: repeated identical request yields the same field values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: HttpSession used only to read the username and role for the audit entry; no role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-124
  - EV-E-032
- id: IN-E-025
  http_method: PATCH
  paths:
  - /api/v1/golden-records/upc/{upc}/attribute
  handler: GoldenItemRecordController.updateRecordAttributeByUpc
  handler_line_range:
    start_line: 865
    end_line: 894
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on the golden item record, then an audit insert into gr_stats_audit with source api/upc/attribute (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: repeated identical request yields the same field values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: HttpSession used only to read the username and role for the audit entry; no role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-125
  - EV-E-031
  - EV-E-032
- id: IN-E-026
  http_method: PATCH
  paths:
  - /api/v1/golden-records/item/{itemId}/attribute
  handler: GoldenItemRecordController.updateRecordAttributeByItemId
  handler_line_range:
    start_line: 899
    end_line: 928
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on the golden item record, then an audit insert into gr_stats_audit with source api/item/attribute (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: repeated identical request yields the same field values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: HttpSession used only to read the username and role for the audit entry; no role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-126
  - EV-E-032
- id: IN-E-027
  http_method: DELETE
  paths:
  - /api/v1/golden-records/{id}
  handler: GoldenItemRecordController.deleteRecord
  handler_line_range:
    start_line: 933
    end_line: 947
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: deletes a golden item record (EV-E-033)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: second delete returns 404
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: No role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-127
  - EV-E-033
- id: IN-E-028
  http_method: GET
  paths:
  - /api/v1/golden-records/health
  handler: GoldenItemRecordController.health
  handler_line_range:
    start_line: 988
    end_line: 997
  controller_stereotype: RestController
  response_type: ResponseEntity<Map<String, String>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: none
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Static UP response; no dependency check (health detail belongs to topic G).
  evidence_refs:
  - EV-E-128
- id: IN-E-029
  http_method: GET
  paths:
  - /item-view
  handler: GoldenItemRecordViewController.viewByUpc
  handler_line_range:
    start_line: 38
    end_line: 115
  controller_stereotype: Controller
  response_type: golden-record-view (FreeMarker template golden-record-view.ftlh) or redirect:/auth/login
  produces: framework default (not declared)
  auth_requirement: authenticated (SecurityConfig requestMatchers /item-view and /item-view/**; unauthenticated requests redirect to /msp-golden-record/auth/login)
  state_mutation: removes the one-time session attribute message
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate); session repository
  idempotency_facts: safe read apart from the session message removal
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Spring Security requires authentication; the handler also checks the session user.
  evidence_refs:
  - EV-E-129
- id: IN-E-030
  http_method: POST
  paths:
  - /item-view/update
  handler: GoldenItemRecordViewController.updateAttributeByUpc
  handler_line_range:
    start_line: 117
    end_line: 161
  controller_stereotype: Controller
  response_type: redirect:/item-view with message parameters
  produces: framework default (not declared)
  auth_requirement: authenticated (SecurityConfig requestMatchers /item-view and /item-view/**; unauthenticated requests redirect to /msp-golden-record/auth/login)
  state_mutation: updateFirst $set then audit insert with source item-view/add or item-view/update (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate); session repository
  idempotency_facts: repeated identical request yields the same values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Authenticated plus in-handler admin or maintainer role check; CSRF protection disabled (EV-E-022).
  evidence_refs:
  - EV-E-130
  - EV-E-031
  - EV-E-032
- id: IN-E-031
  http_method: GET
  paths:
  - /api/v1/gr-stats
  handler: GoldenRecordStatisticsController.getStats
  handler_line_range:
    start_line: 33
    end_line: 65
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) gr_goldenrecordStatistics
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-131
- id: IN-E-032
  http_method: GET
  paths:
  - /api/v1/gr-stats/groups
  handler: GoldenRecordStatisticsController.getGroupStats
  handler_line_range:
    start_line: 67
    end_line: 92
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) gr_goldenrecordStatistics
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-132
- id: IN-E-033
  http_method: GET
  paths:
  - /api/v1/item-overview/upc/{upc}
  handler: ItemOverviewController.getByUpc
  handler_line_range:
    start_line: 45
    end_line: 70
  controller_stereotype: RestController
  response_type: ResponseEntity<ItemOverview>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with an empty body
  cacheable: false
  evidence_refs:
  - EV-E-133
- id: IN-E-034
  http_method: GET
  paths:
  - /api/v1/item-overview/item/{itemId}
  handler: ItemOverviewController.getByItemId
  handler_line_range:
    start_line: 72
    end_line: 97
  controller_stereotype: RestController
  response_type: ResponseEntity<ItemOverview>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with an empty body
  cacheable: false
  evidence_refs:
  - EV-E-134
- id: IN-E-035
  http_method: GET
  paths:
  - /api/v1/item-overview/count
  handler: ItemOverviewController.getCount
  handler_line_range:
    start_line: 99
    end_line: 113
  controller_stereotype: RestController
  response_type: ResponseEntity<Map<String, Object>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with an empty body
  cacheable: false
  evidence_refs:
  - EV-E-135
- id: IN-E-036
  http_method: GET
  paths:
  - /api/v1/item-overview/originator-source-stats
  handler: ItemOverviewController.getOriginatorSourceStats
  handler_line_range:
    start_line: 115
    end_line: 136
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-136
- id: IN-E-037
  http_method: GET
  paths:
  - /api/v1/item-overview/navigation-type-stats
  handler: ItemOverviewController.getNavigationTypeStats
  handler_line_range:
    start_line: 138
    end_line: 157
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-137
- id: IN-E-038
  http_method: GET
  paths:
  - /api/v1/item-overview/sims-new-item-stats
  handler: ItemOverviewController.getSimsNewItemStats
  handler_line_range:
    start_line: 159
    end_line: 182
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-138
- id: IN-E-039
  http_method: GET
  paths:
  - /api/v1/item-overview/sims-new-item-stats-summary
  handler: ItemOverviewController.getSimsNewItemStatsSummary
  handler_line_range:
    start_line: 184
    end_line: 199
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-139
- id: IN-E-040
  http_method: GET
  paths:
  - /api/v1/item-overview/msp-new-item-stats
  handler: ItemOverviewController.getMspNewItemStats
  handler_line_range:
    start_line: 201
    end_line: 226
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-140
- id: IN-E-041
  http_method: GET
  paths:
  - /api/v1/item-overview/msp-new-item-stats-summary
  handler: ItemOverviewController.getMspNewItemStatsSummary
  handler_line_range:
    start_line: 228
    end_line: 245
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-141
- id: IN-E-042
  http_method: GET
  paths:
  - /api/v1/item-overview/new-item-creation
  handler: ItemOverviewController.getNewItemCreation
  handler_line_range:
    start_line: 247
    end_line: 273
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-142
- id: IN-E-043
  http_method: GET
  paths:
  - /api/v1/item-overview/new-item-creation-summary
  handler: ItemOverviewController.getNewItemCreationSummary
  handler_line_range:
    start_line: 275
    end_line: 293
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-143
- id: IN-E-044
  http_method: GET
  paths:
  - /api/v1/item-overview/last-updated-category-stats
  handler: ItemOverviewController.getLastUpdatedCategoryStats
  handler_line_range:
    start_line: 295
    end_line: 310
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-144
- id: IN-E-045
  http_method: GET
  paths:
  - /api/v1/item-overview/nutrition-facts-stats
  handler: ItemOverviewController.getNutritionFactsStats
  handler_line_range:
    start_line: 312
    end_line: 332
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-145
- id: IN-E-046
  http_method: GET
  paths:
  - /api/v1/item-overview/nutrition-facts-category-stats
  handler: ItemOverviewController.getNutritionFactsCategoryStats
  handler_line_range:
    start_line: 334
    end_line: 352
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-146
- id: IN-E-047
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-stats
  handler: ItemOverviewController.getHealthClaimsStats
  handler_line_range:
    start_line: 354
    end_line: 374
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-147
- id: IN-E-048
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-count
  handler: ItemOverviewController.getHealthClaimsCount
  handler_line_range:
    start_line: 376
    end_line: 390
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-148
- id: IN-E-049
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-count-estimate
  handler: ItemOverviewController.getHealthClaimsCountEstimate
  handler_line_range:
    start_line: 392
    end_line: 408
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-149
- id: IN-E-050
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-group-codes
  handler: ItemOverviewController.getHealthClaimsGroupCodes
  handler_line_range:
    start_line: 410
    end_line: 425
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-150
- id: IN-E-051
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-diff-count
  handler: ItemOverviewController.getHealthClaimsDiffCount
  handler_line_range:
    start_line: 427
    end_line: 442
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none (in-process result cache)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate) via HealthClaimsComparisonService
  idempotency_facts: safe read
  request_thread_work: comparison work on a fixed worker pool owned by HealthClaimsComparisonService; request thread waits for the result (executor detail belongs to topic F)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-151
- id: IN-E-052
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-stats-diff-only
  handler: ItemOverviewController.getHealthClaimsStatsDiffOnly
  handler_line_range:
    start_line: 444
    end_line: 461
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none (in-process result cache)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate) via HealthClaimsComparisonService
  idempotency_facts: safe read
  request_thread_work: comparison work on a fixed worker pool owned by HealthClaimsComparisonService; request thread waits for the result (executor detail belongs to topic F)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-152
- id: IN-E-053
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-stats-norank-only
  handler: ItemOverviewController.getHealthClaimsStatsNoRankOnly
  handler_line_range:
    start_line: 463
    end_line: 480
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none (in-process result cache)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate) via HealthClaimsComparisonService
  idempotency_facts: safe read
  request_thread_work: comparison work on a fixed worker pool owned by HealthClaimsComparisonService; request thread waits for the result (executor detail belongs to topic F)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-153
- id: IN-E-054
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-stats-notingr-only
  handler: ItemOverviewController.getHealthClaimsStatsNotInGrOnly
  handler_line_range:
    start_line: 482
    end_line: 499
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none (in-process result cache)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate) via HealthClaimsComparisonService
  idempotency_facts: safe read
  request_thread_work: comparison work on a fixed worker pool owned by HealthClaimsComparisonService; request thread waits for the result (executor detail belongs to topic F)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-154
- id: IN-E-055
  http_method: GET
  paths:
  - /api/v1/item-overview/ods-health-claims
  handler: ItemOverviewController.getOdsHealthClaims
  handler_line_range:
    start_line: 501
    end_line: 516
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-155
- id: IN-E-056
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-sources
  handler: ItemOverviewController.getHealthClaimsSources
  handler_line_range:
    start_line: 518
    end_line: 533
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-156
- id: IN-E-057
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-csv-chunk
  handler: ItemOverviewController.getHealthClaimsCsvChunk
  handler_line_range:
    start_line: 535
    end_line: 567
  controller_stereotype: RestController
  response_type: ResponseEntity<byte[]>
  produces: text/csv
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read (cursor afterId)
  request_thread_work: builds a CSV of up to chunkSize UPCs in memory (caller-controlled, default 10000, no upper bound in the handler)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  notes: Response headers X-Last-Id, X-Has-More, X-Upc-Count; produces text/csv.
  evidence_refs:
  - EV-E-157
- id: IN-E-058
  http_method: GET
  paths:
  - /api/v1/item-overview/all
  handler: ItemOverviewController.getAll
  handler_line_range:
    start_line: 569
    end_line: 585
  controller_stereotype: RestController
  response_type: ResponseEntity<List<ItemOverview>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: loads every document (findAll) then truncates to limit
  error_handling: try/catch(Exception) in the handler returns 500 with an empty body
  cacheable: false
  evidence_refs:
  - EV-E-158
- id: IN-E-059
  http_method: GET
  paths:
  - /api/v1/kafka/message-count
  handler: KafkaController.getMessageCount
  handler_line_range:
    start_line: 39
    end_line: 80
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: Kafka brokers via AdminClient (EV-E-038)
  idempotency_facts: safe read
  request_thread_work: AdminClient calls on the request thread, each bounded at 30 s
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body; IllegalArgumentException returns 404
  cacheable: false
  evidence_refs:
  - EV-E-159
  - EV-E-038
- id: IN-E-060
  http_method: GET
  paths:
  - /api/v1/kafka/image-change-count-24h
  handler: KafkaController.getImageChangeCount24Hours
  handler_line_range:
    start_line: 82
    end_line: 112
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: in-memory counters maintained by background Kafka consumers (topic D)
  idempotency_facts: safe read
  request_thread_work: none observed in the handler
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-160
- id: IN-E-061
  http_method: GET
  paths:
  - /api/v1/kafka/image-change-count-7d
  handler: KafkaController.getImageChangeCount7Days
  handler_line_range:
    start_line: 114
    end_line: 144
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: in-memory counters maintained by background Kafka consumers (topic D)
  idempotency_facts: safe read
  request_thread_work: none observed in the handler
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-161
- id: IN-E-062
  http_method: GET
  paths:
  - /api/v1/kafka/image-change-items-7d
  handler: KafkaController.getImageChangeItems7Days
  handler_line_range:
    start_line: 146
    end_line: 186
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: in-memory counters maintained by background Kafka consumers (topic D)
  idempotency_facts: safe read
  request_thread_work: none observed in the handler
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-162
- id: IN-E-063
  http_method: GET
  paths:
  - /api/v1/kafka/debug/image-change-item-messages
  handler: KafkaController.getDebugImageChangeItemMessages
  handler_line_range:
    start_line: 188
    end_line: 222
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: Kafka brokers via a per-request KafkaConsumer (EV-E-039)
  idempotency_facts: safe read
  request_thread_work: consumer creation and polling on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-163
  - EV-E-039
- id: IN-E-064
  http_method: POST
  paths:
  - /api/v1/enriched-attributes/legacy-eg
  handler: LegacyEgEnrichedAttributesController.loadFromLegacyEg
  handler_line_range:
    start_line: 39
    end_line: 74
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: triggers a downstream enriched-attributes load (external side effect SE-E-002)
  data_dependencies: remote GoldenRecord service plus EG OAuth token endpoint (OD-E-002, OD-E-003)
  idempotency_facts: no idempotency key; a repeated request resubmits
  request_thread_work: synchronous token fetch (when not cached) and downstream POST on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  notes: Requires groupCodes or upcs; catch(Exception) returns 500 with the exception message.
  evidence_refs:
  - EV-E-164
  - EV-E-014
  - EV-E-017
- id: IN-E-065
  http_method: GET
  paths:
  - /api/v1/enriched-attributes/config
  handler: LegacyEgEnrichedAttributesController.getConfig
  handler_line_range:
    start_line: 78
    end_line: 87
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: none
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Returns the resolved downstream base URL, context path, and endpoint.
  evidence_refs:
  - EV-E-165
- id: IN-E-066
  http_method: GET
  paths:
  - /api/v1/meitem-dev/collections
  handler: MeitemDevMetadataController.listCollections
  handler_line_range:
    start_line: 30
    end_line: 41
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-166
- id: IN-E-067
  http_method: GET
  paths:
  - /api/v1/meitem-dev/collections/{collection}/sample-fields
  handler: MeitemDevMetadataController.getSampleFields
  handler_line_range:
    start_line: 43
    end_line: 73
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) (collection from the path)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-167
- id: IN-E-068
  http_method: GET
  paths:
  - /api/v1/ods-attributes/search
  - /api/v1/msp-ods/search
  handler: MspOdsAttributesController.searchMspOdsData
  handler_line_range:
    start_line: 51
    end_line: 110
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) (collection from the caller)
  idempotency_facts: safe read
  request_thread_work: findOne with case-insensitive regex criteria built from the caller id
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-168
- id: IN-E-069
  http_method: GET
  paths:
  - /api/v1/ods-attributes/collections
  - /api/v1/msp-ods/collections
  handler: MspOdsAttributesController.getAvailableCollections
  handler_line_range:
    start_line: 115
    end_line: 133
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-169
- id: IN-E-070
  http_method: POST
  paths:
  - /api/v1/ods-attributes/update
  - /api/v1/msp-ods/update
  handler: MspOdsAttributesController.updateOdsData
  handler_line_range:
    start_line: 139
    end_line: 276
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on an ODS document plus audit inserts into ods_stats_audit (EV-E-034, EV-E-035)
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) (collection from the caller); audit in golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: a repeated identical request modifies 0 documents and returns 500 Failed to update document
  request_thread_work: none
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  notes: In-handler admin or maintainer role check returns 403; /api/** is permitAll at the filter chain.
  evidence_refs:
  - EV-E-170
  - EV-E-034
  - EV-E-035
- id: IN-E-071
  http_method: POST
  paths:
  - /api/v1/publish
  handler: PublishGoldenRecordController.publish
  handler_line_range:
    start_line: 45
    end_line: 75
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: triggers a remote publish of golden records to the Kafka topics named in the request (external side effect SE-E-001)
  data_dependencies: remote GoldenRecord publish API (OD-E-001)
  idempotency_facts: no idempotency key or request identifier; a repeated request republishes
  request_thread_work: synchronous downstream POST on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  notes: Requires kafkaTopicName; catch(Exception) returns 500 with the exception message.
  evidence_refs:
  - EV-E-171
  - EV-E-011
- id: IN-E-072
  http_method: GET
  paths:
  - /api/v1/publish/config
  handler: PublishGoldenRecordController.getConfig
  handler_line_range:
    start_line: 79
    end_line: 88
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: none
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Returns the resolved downstream base URL, context path, and endpoint.
  evidence_refs:
  - EV-E-172
- id: IN-E-073
  http_method: GET
  paths:
  - /test
  handler: TestController.test
  handler_line_range:
    start_line: 9
    end_line: 12
  controller_stereotype: RestController
  response_type: String
  produces: framework default (not declared)
  auth_requirement: permitAll (/test)
  state_mutation: none
  data_dependencies: none
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Fixed string; explicitly permitted.
  evidence_refs:
  - EV-E-173
  - EV-E-053
```

```yaml
inbound_counts:
  controller_files: 14
  handler_methods: 73
  path_bindings: 76
  multi_path_handlers: MspOdsAttributesController class-level mapping lists /api/v1/ods-attributes and /api/v1/msp-ods, so 3 handlers bind 6 paths
  by_http_method:
    GET: 58
    POST: 9
    PUT: 1
    PATCH: 4
    DELETE: 1
  state_changing_handlers:
  - IN-E-002
  - IN-E-003
  - IN-E-004
  - IN-E-008
  - IN-E-009
  - IN-E-021
  - IN-E-022
  - IN-E-023
  - IN-E-024
  - IN-E-025
  - IN-E-026
  - IN-E-027
  - IN-E-029
  - IN-E-030
  - IN-E-064
  - IN-E-070
  - IN-E-071
  framework_provided_endpoints: 3
  reconciliation: 73 handler methods = 73 mapping annotations on methods; 76 path bindings = 73 + 3 extra class-level paths; counted by script from comment-stripped sources
```

### Target Architecture Elements and Credible Failure Scenarios

Inputs for Step 2 resiliency qualification. Step 1 does not classify any control result.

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

## Confirmed Dependencies

Dependencies whose production use is shown by repository code. IBM DB2 (conditional) and SMTP mail are confirmed but have no registry entry (see `dependency_standard_gaps`). Kafka production use is raw kafka-clients recorded under the approved-context service key confluent-kafka (K10).

```yaml
confirmed_dependencies:
- id: mongodb
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: mongodb
  effective_scope: in_scope
  summary: Two native MongoDB clients (golden record and MEITEM source) with MongoTemplate and MongoRepository data access; Spring Session MongoDB store on the golden record client
  binding_refs:
  - MDB-INT-001
  - MDB-INT-002
  evidence_refs:
  - EV-C-002
  - EV-C-003
  - EV-C-004
  - EV-C-005
  - EV-C-023
  - EV-C-036
  - EV-C-071
  topic: C
- id: confluent-kafka
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: confluent-kafka
  effective_scope: in_scope
  service_identity_basis: approved_context_service_key
  client_library: org.apache.kafka:kafka-clients 3.7.0 (pinned)
  summary: 'Consumer and AdminClient only: two continuous consumer threads on MEITEM-GOLDEN-RECORD, an on-demand debug consumer, AdminClient offset and metadata queries; no producer'
  evidence_refs:
  - EV-D-002
  - EV-D-005
  - EV-D-011
  - EV-D-013
  - EV-D-018
  - EV-D-025
  - EV-D-029
  topic: D
- id: http-client
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: http-client
  effective_scope: not_applicable
  summary: Three RestClient instances built with RestClient.builder() for the publish API, Legacy EG token and enriched attributes
  evidence_refs:
  - EV-E-010
  - EV-E-011
  - EV-E-013
  - EV-E-014
  - EV-E-017
  topic: E
- id: jvm-runtime
  classification: confirmed
  activation_signal: repository_pattern_evidence
  registry_standard: jvm-runtime
  effective_scope: not_applicable
  summary: Java 17 Spring Boot 3.4.13 Gradle build with one @SpringBootApplication
  evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-021
  - EV-B-023
  - EV-B-024
  topic: B
- id: ibm-db2
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: 'none (dependency_standard_gaps: ibm-db2)'
  effective_scope: not_declared_in_context
  activation_condition: simsdb2.enabled=true (default false)
  summary: Conditional DriverManagerDataSource and JdbcTemplate; one read-only query used by division expansion and the new-item summary report
  evidence_refs:
  - EV-C-101
  - EV-C-102
  - EV-C-105
  - EV-C-106
  - EV-C-108
  topic: C
- id: smtp-mail
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: 'none (dependency_standard_gaps: smtp-mail)'
  effective_scope: not_declared_in_context
  summary: Boot JavaMailSender; HTTP-triggered new-item summary and chunked health-claims CSV emails
  evidence_refs:
  - EV-E-018
  - EV-E-020
  - EV-E-021
  - EV-B-094
  topic: E
```

```yaml
kafka_client_library:
  library: org.apache.kafka:kafka-clients
  declared_version: 3.7.0
  declaration_evidence:
  - EV-D-002
  version_management:
    spring_boot_plugin_version: 3.4.13
    dependency_management_plugin_version: 1.1.4
    evidence:
    - EV-D-001
    boot_bom_reference:
      cached_bom_version: 3.4.12
      kafka_version_property: 3.8.1
      spring_kafka_version_property: 3.3.11
      basis: spring-boot-dependencies-3.4.12.pom in the local Maven cache; the 3.4.13 BOM is not cached
    resolved_version_status: not_verified_by_build
    resolved_version_note: kafka-clients carries an explicit 3.7.0 version while the Boot BOM line manages kafka.version 3.8.x; the io.spring.dependency-management plugin honors a version declared directly on a dependency by default, so 3.7.0 is the expected resolution, not confirmed by a dependency report (UNC-D-002)
  spring_kafka_present: false
  kafka_streams_present: false
  confluent_artifacts_present: false
  spring_boot_kafka_auto_configuration: not_active_spring_kafka_absent
  build_scan_counts:
    spring-kafka: 0
    kafka-streams: 0
    reactor-kafka: 0
    io.confluent: 0
    kafka-clients: 1
    testcontainers: 0
    spring-kafka-test: 0
  scan_basis: os.walk of source/ (build.gradle text); main resources scanned for spring.kafka and schema.registry keys (0 occurrences)
```

```yaml
registry_activation_facts:
  service_key: confluent-kafka
  registry_inventory_dependencies:
  - confluent-kafka
  - spring-kafka
  registry_repository_patterns:
  - KafkaTemplate
  - KafkaListener
  - spring.kafka.bootstrap-servers
  - schema.registry.url
  literal_pattern_matches:
    KafkaTemplate: 0
    KafkaListener: 0
    spring.kafka.bootstrap-servers: 0
    schema.registry.url: 0
  spring_kafka_dependency_present: false
  production_kafka_use_observed: true
  production_kafka_use_basis: raw kafka-clients KafkaConsumer constructions (3) and AdminClient.create (1) in main code
  approved_context_identity: dependency_expectations confluent-kafka required; shared_service_assessment_scope confluent-kafka in_scope
  activation_route_note: activation through the inventory dependency confluent-kafka by normalizing raw kafka-clients production use to the approved-context service identity is a composer decision (UNC-D-004)
  evidence:
  - EV-D-054
  - EV-D-049
  - EV-D-002
```

```yaml
kafka_hosting_provider:
  repository_established: false
  value: unknown
  repository_signals:
  - SASL_SSL default security protocol
  - SCRAM-SHA-512 default mechanism with ScramLoginModule
  - raw Apache kafka-clients library
  confluent_specific_signals_found:
    io_confluent: 0
    schema_registry: 0
    confluent_cloud: 0
    PlainLoginModule: 0
    OAuthBearer: 0
  note: SCRAM over SASL_SSL is offered by several Kafka distributions and services, so it does not identify a provider; the approved context states the provider is not established (EV-D-045)
  evidence:
  - EV-D-003
  - EV-D-006
  - EV-D-029
  - EV-D-045
```

### Build Declarations

```yaml
declared_dependencies_B:
  count: 39
  parse_basis: regex over every dependency declaration line in source/build.gradle (string and map notation)
  entries:
  - {line: 45, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-mail, version: bom_managed, evidence_ref: EV-B-005}
  - {line: 46, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-jdbc, version: bom_managed, evidence_ref: EV-B-005}
  - {line: 47, configuration: implementation, group: com.ibm.db2, artifact: jcc, version: 11.5.9.0, evidence_ref: EV-B-005}
  - {line: 48, configuration: implementation, group: org.apache.kafka, artifact: kafka-clients, version: 3.7.0, evidence_ref: EV-B-005}
  - {line: 49, configuration: implementation, group: org.apache.poi, artifact: poi-ooxml, version: 5.4.1, evidence_ref: EV-B-005}
  - {line: 50, configuration: implementation, group: net.javacrumbs.shedlock, artifact: shedlock-spring, version: 5.12.0, evidence_ref: EV-B-006}
  - {line: 51, configuration: implementation, group: net.javacrumbs.shedlock, artifact: shedlock-provider-mongo, version: 5.12.0, evidence_ref: EV-B-006}
  - {line: 52, configuration: implementation, group: org.apache.commons, artifact: commons-lang3, version: 3.14.0, evidence_ref: EV-B-007}
  - {line: 53, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-web, version: bom_managed, evidence_ref: EV-B-007}
  - {line: 54, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-actuator, version: bom_managed, evidence_ref: EV-B-007}
  - {line: 55, configuration: implementation, group: io.springfox, artifact: springfox-swagger2, version: 2.9.2, evidence_ref: EV-B-008}
  - {line: 56, configuration: implementation, group: io.springfox, artifact: springfox-swagger-ui, version: 3.0.0, evidence_ref: EV-B-008}
  - {line: 57, configuration: implementation, group: io.springfox, artifact: springfox-swagger-common, version: 2.9.2, evidence_ref: EV-B-008}
  - {line: 58, configuration: implementation, group: org.projectlombok, artifact: lombok, version: 1.18.24, evidence_ref: EV-B-009}
  - {line: 59, configuration: annotationProcessor, group: org.projectlombok, artifact: lombok, version: 1.18.24, evidence_ref: EV-B-009}
  - {line: 60, configuration: implementation, group: org.apache.commons, artifact: commons-lang3, version: 3.12.0, evidence_ref: EV-B-010}
  - {line: 61, configuration: implementation, group: org.mongodb, artifact: mongodb-driver-reactivestreams, version: bom_managed, evidence_ref: EV-B-010}
  - {line: 62, configuration: implementation, group: commons-io, artifact: commons-io, version: 2.18.0, evidence_ref: EV-B-010}
  - {line: 63, configuration: implementation, group: org.springframework.security, artifact: spring-security-crypto, version: 6.4.4, evidence_ref: EV-B-011}
  - {line: 64, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-security, version: bom_managed, evidence_ref: EV-B-011}
  - {line: 65, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-freemarker, version: bom_managed, evidence_ref: EV-B-011}
  - {line: 66, configuration: implementation, group: io.jsonwebtoken, artifact: jjwt-api, version: 0.12.5, evidence_ref: EV-B-012}
  - {line: 67, configuration: runtimeOnly, group: io.jsonwebtoken, artifact: jjwt-impl, version: 0.12.5, evidence_ref: EV-B-012}
  - {line: 68, configuration: runtimeOnly, group: io.jsonwebtoken, artifact: jjwt-jackson, version: 0.12.5, evidence_ref: EV-B-012}
  - {line: 69, configuration: implementation, group: jakarta.persistence, artifact: jakarta.persistence-api, version: bom_managed, evidence_ref: EV-B-013}
  - {line: 70, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-data-mongodb, version: bom_managed, evidence_ref: EV-B-013}
  - {line: 71, configuration: implementation, group: org.springframework.session, artifact: spring-session-data-mongodb, version: bom_managed, evidence_ref: EV-B-013}
  - {line: 72, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-validation, version: bom_managed, evidence_ref: EV-B-013}
  - {line: 73, configuration: implementation, group: com.microsoft.graph, artifact: microsoft-graph, version: 5.+, evidence_ref: EV-B-014}
  - {line: 74, configuration: implementation, group: com.azure, artifact: azure-identity, version: 1.+, evidence_ref: EV-B-014}
  - {line: 75, configuration: implementation, group: org.springdoc, artifact: springdoc-openapi-starter-webmvc-ui, version: 2.8.14, evidence_ref: EV-B-014}
  - {line: 76, configuration: testImplementation, group: de.flapdoodle.embed, artifact: de.flapdoodle.embed.mongo, version: 4.21.0, evidence_ref: EV-B-015}
  - {line: 77, configuration: testImplementation, group: org.springframework.boot, artifact: spring-boot-starter-test, version: bom_managed, evidence_ref: EV-B-015}
  - {line: 78, configuration: testImplementation, group: org.junit.jupiter, artifact: junit-jupiter-api, version: bom_managed, evidence_ref: EV-B-015}
  - {line: 79, configuration: testImplementation, group: org.junit.jupiter, artifact: junit-jupiter-engine, version: bom_managed, evidence_ref: EV-B-015}
  - {line: 80, configuration: testImplementation, group: org.springframework.security, artifact: spring-security-test, version: bom_managed, evidence_ref: EV-B-015}
  - {line: 81, configuration: testImplementation, group: org.mockito, artifact: mockito-inline, version: 2.13.0, evidence_ref: EV-B-015}
  - {line: 82, configuration: testImplementation, group: org.mockito, artifact: mockito-inline, version: 3.12.4, evidence_ref: EV-B-015}
  - {line: 83, configuration: testImplementation, group: junit, artifact: junit, version: '4.12', evidence_ref: EV-B-015}
```

```yaml
bom_comparison_B:
  declared_boot_version: 3.4.13
  bom_resolution_basis: spring-boot-dependencies 3.4.13 is not in ~/.m2 and ~/.gradle/caches does not exist; values below are read from cached BOM POMs 3.4.0, 3.4.3, 3.4.5, 3.4.6, 3.4.12 (nearest lower) and 3.5.0 (nearest higher); 3.4.13 values are expected to match the 3.4.x line but are not verified
  managed_properties:
  - bom_property: kafka.version
    values_by_cached_bom:
      3.4.0: 3.8.1
      3.4.3: 3.8.1
      3.4.5: 3.8.1
      3.4.6: 3.8.1
      3.4.12: 3.8.1
      3.5.0: 3.9.1
  - bom_property: spring-security.version
    values_by_cached_bom:
      3.4.0: 6.4.1
      3.4.3: 6.4.3
      3.4.5: 6.4.5
      3.4.6: 6.4.6
      3.4.12: 6.4.13
      3.5.0: 6.5.0
  - bom_property: spring-session.version
    values_by_cached_bom:
      3.4.0: 3.4.0
      3.4.3: 3.4.2
      3.4.5: 3.4.3
      3.4.6: 3.4.3
      3.4.12: 3.4.6
      3.5.0: 3.5.0
  - bom_property: lombok.version
    values_by_cached_bom:
      3.4.0: 1.18.36
      3.4.3: 1.18.36
      3.4.5: 1.18.38
      3.4.6: 1.18.38
      3.4.12: 1.18.42
      3.5.0: 1.18.38
  - bom_property: commons-lang3.version
    values_by_cached_bom:
      3.4.0: 3.17.0
      3.4.3: 3.17.0
      3.4.5: 3.17.0
      3.4.6: 3.17.0
      3.4.12: 3.17.0
      3.5.0: 3.17.0
  - bom_property: mongodb.version
    values_by_cached_bom:
      3.4.0: 5.2.1
      3.4.3: 5.2.1
      3.4.5: 5.2.1
      3.4.6: 5.2.1
      3.4.12: 5.2.1
      3.5.0: 5.4.0
  - bom_property: db2-jdbc.version
    values_by_cached_bom:
      3.4.0: 11.5.9.0
      3.4.3: 11.5.9.0
      3.4.5: 11.5.9.0
      3.4.6: 11.5.9.0
      3.4.12: 11.5.9.0
      3.5.0: 12.1.0.0
  - bom_property: jakarta-persistence.version
    values_by_cached_bom:
      3.4.0: 3.1.0
      3.4.3: 3.1.0
      3.4.5: 3.1.0
      3.4.6: 3.1.0
      3.4.12: 3.1.0
      3.5.0: 3.1.0
  - bom_property: junit.version
    values_by_cached_bom:
      3.4.0: 4.13.2
      3.4.3: 4.13.2
      3.4.5: 4.13.2
      3.4.6: 4.13.2
      3.4.12: 4.13.2
      3.5.0: 4.13.2
  - bom_property: mockito.version
    values_by_cached_bom:
      3.4.0: 5.14.2
      3.4.3: 5.14.2
      3.4.5: 5.14.2
      3.4.6: 5.14.2
      3.4.12: 5.14.2
      3.5.0: 5.17.0
  - bom_property: freemarker.version
    values_by_cached_bom:
      3.4.0: 2.3.33
      3.4.3: 2.3.34
      3.4.5: 2.3.34
      3.4.6: 2.3.34
      3.4.12: 2.3.34
      3.5.0: 2.3.34
  - bom_property: tomcat.version
    values_by_cached_bom:
      3.4.0: 10.1.33
      3.4.3: 10.1.36
      3.4.5: 10.1.40
      3.4.6: 10.1.41
      3.4.12: 10.1.49
      3.5.0: 10.1.41
  - bom_property: micrometer.version
    values_by_cached_bom:
      3.4.0: 1.14.1
      3.4.3: 1.14.4
      3.4.5: 1.14.6
      3.4.6: 1.14.7
      3.4.12: 1.14.13
      3.5.0: 1.15.0
  - bom_property: logback.version
    values_by_cached_bom:
      3.4.0: 1.5.12
      3.4.3: 1.5.16
      3.4.5: 1.5.18
      3.4.6: 1.5.18
      3.4.12: 1.5.21
      3.5.0: 1.5.18
  explicit_pins_compared:
  - dependency: org.apache.kafka:kafka-clients
    declared: 3.7.0
    managed_property: kafka.version
    managed_3_4_12: 3.8.1
    relation: declared version is lower than the managed version in every cached 3.4.x BOM
  - dependency: org.springframework.security:spring-security-crypto
    declared: 6.4.4
    managed_property: spring-security.version
    managed_3_4_12: 6.4.13
    relation: declared version is lower than the managed Spring Security line used by spring-boot-starter-security
  - dependency: org.projectlombok:lombok
    declared: 1.18.24
    managed_property: lombok.version
    managed_3_4_12: 1.18.42
    relation: declared version is lower than managed
  - dependency: org.apache.commons:commons-lang3
    declared: 3.14.0 and 3.12.0 (two declarations)
    managed_property: commons-lang3.version
    managed_3_4_12: 3.17.0
    relation: both declared versions are lower than managed
  - dependency: junit:junit
    declared: 4.12 (test)
    managed_property: junit.version
    managed_3_4_12: 4.13.2
    relation: declared version is lower than managed (test scope)
  - dependency: org.mockito:mockito-inline
    declared: 2.13.0 and 3.12.4 (test, two declarations)
    managed_property: mockito.version
    managed_3_4_12: 5.14.2
    relation: mockito-inline is not listed in the cached 3.4.12 BOM; the managed mockito line is 5.x (test scope)
  - dependency: com.ibm.db2:jcc
    declared: 11.5.9.0
    managed_property: db2-jdbc.version
    managed_3_4_12: 11.5.9.0
    relation: declared version equals managed
  - dependency: com.microsoft.graph:microsoft-graph and com.azure:azure-identity
    declared: 5.+ and 1.+
    managed_property: none
    managed_3_4_12: not_managed
    relation: dynamic version ranges resolve at build time to the newest matching release
  evidence_refs:
  - EV-B-005
  - EV-B-007
  - EV-B-009
  - EV-B-010
  - EV-B-011
  - EV-B-014
  - EV-B-015
```

```yaml
local_jars_B:
  build_gradle_references_libs_dir: false
  basis: build.gradle contains no flatDir, fileTree or files() reference to libs (the libs tokens at lines 26 and 34 are Artifactory URL segments; fileTree and files() at the jacoco block are report inputs)
  gitignore_negation_entries_ref:
  - EV-B-059
  jars:
  - path: source/libs/contentone-java-sdk-3.1.20.jar
    size_bytes: 1050586
    sha256: 55F4590E8CF1637DA6DA07AF04477E6D212CCE50F93EC304B091DE7E42326295
    manifest_attributes:
    - none of Implementation-Title, Implementation-Version, Premain-Class present
    referenced_by_build_gradle: false
    main_code_reference: false
    role: library jar (version 3.1.20 from the file name); no com.albertsons non-meitem import and no contentone token in main code
  - path: source/libs/db2jcc_license_cisuz.jar
    size_bytes: 2068
    sha256: 306FDB0A30527BF8BE32C7BF17D149C42A72433015ACFEA693A59772C9A9833A
    manifest_attributes:
    - none of Implementation-Title, Implementation-Version, Premain-Class present
    referenced_by_build_gradle: false
    main_code_reference: false
    role: DB2 license jar (7 entries); the DB2 driver itself comes from the com.ibm.db2:jcc Maven dependency
  - path: source/libs/opentelemetry-javaagent.jar
    size_bytes: 18187353
    sha256: 2A2AF4C5E57DE5E6F688B9921DF5DDA5CDA4EDA9626EE5F34DDC5852F84C45D0
    manifest_attributes:
    - 'Implementation-Title: javaagent'
    - 'Implementation-Version: 1.32.0'
    - 'Implementation-Vendor: OpenTelemetry'
    - 'Agent-Class: io.opentelemetry.javaagent.OpenTelemetryAgent'
    - 'Premain-Class: io.opentelemetry.javaagent.OpenTelemetryAgent'
    referenced_by_build_gradle: false
    main_code_reference: false
    role: Java agent (Premain-Class); attachment is defined outside enabled domains (EG-B-003)
  - path: source/libs/pyroscope.jar
    size_bytes: 10017620
    sha256: AAF236741C2F0F59CB1780D4490E13C263C380CDE594F766C36BA88B2E7BDABC
    manifest_attributes:
    - 'Premain-Class: io.pyroscope.javaagent.PyroscopeAgent'
    referenced_by_build_gradle: false
    main_code_reference: false
    role: Java agent (Premain-Class io.pyroscope.javaagent.PyroscopeAgent); attachment is defined outside enabled domains (EG-B-003)
  - path: source/opentelemetry-javaagent.jar
    size_bytes: 18187353
    sha256: 2A2AF4C5E57DE5E6F688B9921DF5DDA5CDA4EDA9626EE5F34DDC5852F84C45D0
    manifest_attributes:
    - 'Implementation-Title: javaagent'
    - 'Implementation-Version: 1.32.0'
    - 'Implementation-Vendor: OpenTelemetry'
    - 'Agent-Class: io.opentelemetry.javaagent.OpenTelemetryAgent'
    - 'Premain-Class: io.opentelemetry.javaagent.OpenTelemetryAgent'
    referenced_by_build_gradle: false
    main_code_reference: false
    role: byte-identical copy (same SHA-256) of source/libs/opentelemetry-javaagent.jar at the source root
```

## Declared-Only Dependencies

Libraries declared in the build without production use (topic B classification). A declared-only dependency activates no standard.

```yaml
declared_only_dependencies:
- library: net.javacrumbs.shedlock:shedlock-spring
  version: 5.12.0 (not BOM-managed)
  usage_status: declared_only
  basis: no import, annotation or LockProvider bean in main code
  evidence_refs:
  - EV-B-006
  activates_standard: false
- library: net.javacrumbs.shedlock:shedlock-provider-mongo
  version: 5.12.0 (not BOM-managed)
  usage_status: declared_only
  basis: no import in main code
  evidence_refs:
  - EV-B-006
  activates_standard: false
- library: io.springfox:springfox-swagger2
  version: 2.9.2 (not BOM-managed)
  usage_status: declared_only
  basis: no springfox import or annotation in main code
  evidence_refs:
  - EV-B-008
  activates_standard: false
- library: io.springfox:springfox-swagger-ui
  version: 3.0.0 (not BOM-managed)
  usage_status: declared_only
  basis: no springfox import in main code
  evidence_refs:
  - EV-B-008
  activates_standard: false
- library: io.springfox:springfox-swagger-common
  version: 2.9.2 (not BOM-managed)
  usage_status: declared_only
  basis: no springfox import in main code
  evidence_refs:
  - EV-B-008
  activates_standard: false
- library: org.mongodb:mongodb-driver-reactivestreams
  version: bom_managed (5.2.1 in cached 3.4.x BOMs)
  usage_status: declared_only
  basis: no reactive import; reactive Mongo auto-configurations excluded on the main class
  evidence_refs:
  - EV-B-010
  - EV-B-023
  activates_standard: false
- library: commons-io:commons-io
  version: 2.18.0 (not BOM-managed)
  usage_status: declared_only
  basis: no main-code import
  evidence_refs:
  - EV-B-010
  - EV-B-020
  activates_standard: false
- library: io.jsonwebtoken:jjwt-api
  version: 0.12.5 (not BOM-managed)
  usage_status: declared_only
  basis: no main-code import
  evidence_refs:
  - EV-B-012
  activates_standard: false
- library: io.jsonwebtoken:jjwt-impl
  version: 0.12.5 (not BOM-managed)
  usage_status: declared_only
  basis: runtime-only companion of jjwt-api
  evidence_refs:
  - EV-B-012
  activates_standard: false
- library: io.jsonwebtoken:jjwt-jackson
  version: 0.12.5 (not BOM-managed)
  usage_status: declared_only
  basis: runtime-only companion of jjwt-api
  evidence_refs:
  - EV-B-012
  activates_standard: false
- library: jakarta.persistence:jakarta.persistence-api
  version: bom_managed (3.1.0 in cached 3.4.x BOMs)
  usage_status: declared_only
  basis: no main-code import
  evidence_refs:
  - EV-B-013
  activates_standard: false
- library: org.springframework.boot:spring-boot-starter-validation
  version: bom_managed
  usage_status: declared_only
  basis: no jakarta.validation import in main code
  evidence_refs:
  - EV-B-013
  activates_standard: false
- library: com.microsoft.graph:microsoft-graph
  version: 5.+ (dynamic range, not BOM-managed)
  usage_status: declared_only
  basis: no main-code import
  evidence_refs:
  - EV-B-014
  activates_standard: false
- library: com.azure:azure-identity
  version: 1.+ (dynamic range, not BOM-managed)
  usage_status: declared_only
  basis: no main-code import; no credential builder
  evidence_refs:
  - EV-B-014
  activates_standard: false
  classpath_effect_note: Expected to bring reactor-netty-http transitively, which can select the RestClient request factory; kept declared-only for activation (K13, UNC-E-001, EG-E-004)
other_non_production_classifications:
- library: org.springframework.boot:spring-boot-starter-jdbc
  classification: conditional_production_code
  evidence_refs:
  - EV-B-098
  - EV-B-034
- library: com.ibm.db2:jcc
  classification: conditional_production_code
  evidence_refs:
  - EV-B-098
- library: org.springframework.boot:spring-boot-starter-actuator
  classification: configuration_only
  evidence_refs:
  - EV-B-040
- library: org.projectlombok:lombok
  classification: compile_time_annotation_processing
  evidence_refs:
  - EV-B-009
  - EV-B-076
- library: org.springframework.session:spring-session-data-mongodb
  classification: configuration_binding
  evidence_refs:
  - EV-B-028
  - EV-B-066
  - EV-B-068
```

### Library Usage Catalog

```yaml
library_usage_B:
  entries:
  - dependency: org.springframework.boot:spring-boot-starter-mail
    configuration: implementation
    version: bom_managed
    classification: production_code_evidence
    main_files_matching_scan: 1
    scan_pattern_scope: main Java import or usage lines
    basis: JavaMailSender injected into EmailReportService; spring.mail.* keys set
    evidence_refs:
    - EV-B-094
    - EV-B-030
  - dependency: org.springframework.boot:spring-boot-starter-jdbc
    configuration: implementation
    version: bom_managed
    classification: conditional_production_code
    main_files_matching_scan: 2
    scan_pattern_scope: main Java import or usage lines
    basis: DriverManagerDataSource and JdbcTemplate beans only when simsdb2.enabled=true (default false); DataSourceAutoConfiguration excluded
    evidence_refs:
    - EV-B-098
    - EV-B-034
  - dependency: com.ibm.db2:jcc
    configuration: implementation
    version: 11.5.9.0 (equals cached 3.4.x BOM db2-jdbc.version 11.5.9.0)
    classification: conditional_production_code
    main_files_matching_scan: 1
    scan_pattern_scope: main Java import or usage lines
    basis: DB2Driver class name in SimsDb2DataSourceConfig, conditional on simsdb2.enabled
    evidence_refs:
    - EV-B-098
  - dependency: org.apache.kafka:kafka-clients
    configuration: implementation
    version: 3.7.0 (cached 3.4.x BOMs manage kafka.version 3.8.1)
    classification: production_code_evidence
    main_files_matching_scan: 2
    scan_pattern_scope: main Java import or usage lines
    basis: AdminClient bean and KafkaConsumer threads (preliminary; topic D owns Kafka)
    evidence_refs:
    - EV-B-099
    - EV-B-084
  - dependency: org.apache.poi:poi-ooxml
    configuration: implementation
    version: 5.4.1 (not BOM-managed)
    classification: production_code_evidence
    main_files_matching_scan: 1
    scan_pattern_scope: main Java import or usage lines
    basis: LegacyEGAttributesService reads GRAttributesFromLegacyEG.xlsx
    evidence_refs:
    - EV-B-019
    - EV-B-097
  - dependency: net.javacrumbs.shedlock:shedlock-spring
    configuration: implementation
    version: 5.12.0 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no import, annotation or LockProvider bean in main code
    evidence_refs:
    - EV-B-006
  - dependency: net.javacrumbs.shedlock:shedlock-provider-mongo
    configuration: implementation
    version: 5.12.0 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no import in main code
    evidence_refs:
    - EV-B-006
  - dependency: org.apache.commons:commons-lang3
    configuration: implementation (declared twice)
    version: 3.14.0 and 3.12.0 (cached 3.4.x BOMs manage 3.17.0)
    classification: production_code_evidence
    main_files_matching_scan: 1
    scan_pattern_scope: main Java import or usage lines
    basis: StringUtils in DataCompareService
    evidence_refs:
    - EV-B-007
    - EV-B-010
  - dependency: org.springframework.boot:spring-boot-starter-web
    configuration: implementation
    version: bom_managed
    classification: production_code_evidence
    main_files_matching_scan: 18
    scan_pattern_scope: main Java import or usage lines
    basis: REST and MVC controllers, RestClient
    evidence_refs:
    - EV-B-072
    - EV-B-091
  - dependency: org.springframework.boot:spring-boot-starter-actuator
    configuration: implementation
    version: bom_managed
    classification: configuration_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no main-code import; management.* keys configure endpoints (topic G owns health)
    evidence_refs:
    - EV-B-040
  - dependency: io.springfox:springfox-swagger2
    configuration: implementation
    version: 2.9.2 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no springfox import or annotation in main code
    evidence_refs:
    - EV-B-008
  - dependency: io.springfox:springfox-swagger-ui
    configuration: implementation
    version: 3.0.0 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no springfox import in main code
    evidence_refs:
    - EV-B-008
  - dependency: io.springfox:springfox-swagger-common
    configuration: implementation
    version: 2.9.2 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no springfox import in main code
    evidence_refs:
    - EV-B-008
  - dependency: org.projectlombok:lombok
    configuration: implementation and annotationProcessor
    version: 1.18.24 (cached 3.4.12 BOM manages 1.18.42)
    classification: compile_time_annotation_processing
    main_files_matching_scan: 20
    scan_pattern_scope: main Java import or usage lines
    basis: Lombok annotations in main code
    evidence_refs:
    - EV-B-009
    - EV-B-076
  - dependency: org.mongodb:mongodb-driver-reactivestreams
    configuration: implementation
    version: bom_managed (5.2.1 in cached 3.4.x BOMs)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no reactive import; reactive Mongo auto-configurations excluded on the main class
    evidence_refs:
    - EV-B-010
    - EV-B-023
  - dependency: commons-io:commons-io
    configuration: implementation (also forced)
    version: 2.18.0 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no main-code import
    evidence_refs:
    - EV-B-010
    - EV-B-020
  - dependency: org.springframework.security:spring-security-crypto
    configuration: implementation
    version: 6.4.4 (cached 3.4.12 BOM manages spring-security 6.4.13)
    classification: production_code_evidence
    main_files_matching_scan: 1
    scan_pattern_scope: main Java import or usage lines
    basis: BCryptPasswordEncoder in UserAuthenticationService
    evidence_refs:
    - EV-B-070
  - dependency: org.springframework.boot:spring-boot-starter-security
    configuration: implementation
    version: bom_managed
    classification: production_code_evidence
    main_files_matching_scan: 3
    scan_pattern_scope: main Java import or usage lines
    basis: SecurityFilterChain and session authentication filter
    evidence_refs:
    - EV-B-062
  - dependency: org.springframework.boot:spring-boot-starter-freemarker
    configuration: implementation
    version: bom_managed
    classification: production_code_evidence
    main_files_matching_scan: 2
    scan_pattern_scope: main Java import or usage lines
    basis: controllers return FreeMarker view names; .ftlh templates present
    evidence_refs:
    - EV-B-109
    - EV-B-110
  - dependency: io.jsonwebtoken:jjwt-api
    configuration: implementation
    version: 0.12.5 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no main-code import
    evidence_refs:
    - EV-B-012
  - dependency: io.jsonwebtoken:jjwt-impl
    configuration: runtimeOnly
    version: 0.12.5 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: runtime-only companion of jjwt-api
    evidence_refs:
    - EV-B-012
  - dependency: io.jsonwebtoken:jjwt-jackson
    configuration: runtimeOnly
    version: 0.12.5 (not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: runtime-only companion of jjwt-api
    evidence_refs:
    - EV-B-012
  - dependency: jakarta.persistence:jakarta.persistence-api
    configuration: implementation
    version: bom_managed (3.1.0 in cached 3.4.x BOMs)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no main-code import
    evidence_refs:
    - EV-B-013
  - dependency: org.springframework.boot:spring-boot-starter-data-mongodb
    configuration: implementation
    version: bom_managed
    classification: production_code_evidence
    main_files_matching_scan: 23
    scan_pattern_scope: main Java import or usage lines
    basis: MongoTemplate and MongoDatabaseFactory beans, repositories (preliminary; topic C owns Mongo)
    evidence_refs:
    - EV-B-106
    - EV-B-023
  - dependency: org.springframework.session:spring-session-data-mongodb
    configuration: implementation
    version: bom_managed (spring-session 3.4.6 in cached 3.4.12 BOM)
    classification: configuration_binding
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no main-code import; spring.session.timeout and spring.session.mongodb.collection-name are bound Boot keys; HttpSession used by controllers and the authentication filter (UNC-B-002)
    evidence_refs:
    - EV-B-028
    - EV-B-066
    - EV-B-068
  - dependency: org.springframework.boot:spring-boot-starter-validation
    configuration: implementation
    version: bom_managed
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no jakarta.validation import in main code
    evidence_refs:
    - EV-B-013
  - dependency: com.microsoft.graph:microsoft-graph
    configuration: implementation
    version: 5.+ (dynamic range, not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no main-code import
    evidence_refs:
    - EV-B-014
  - dependency: com.azure:azure-identity
    configuration: implementation
    version: 1.+ (dynamic range, not BOM-managed)
    classification: declared_only
    main_files_matching_scan: 0
    scan_pattern_scope: main Java import or usage lines
    basis: no main-code import; no credential builder
    evidence_refs:
    - EV-B-014
  - dependency: org.springdoc:springdoc-openapi-starter-webmvc-ui
    configuration: implementation
    version: 2.8.14 (not BOM-managed)
    classification: production_code_evidence
    main_files_matching_scan: 7
    scan_pattern_scope: main Java import or usage lines
    basis: OpenAPI bean and swagger v3 annotations
    evidence_refs:
    - EV-B-107
    - EV-B-108
  counts_by_classification:
    production_code_evidence: 10
    conditional_production_code: 2
    declared_only: 14
    configuration_only: 1
    compile_time_annotation_processing: 1
    configuration_binding: 1
  test_only_dependencies:
  - de.flapdoodle.embed:de.flapdoodle.embed.mongo:4.21.0
  - org.springframework.boot:spring-boot-starter-test (bom_managed)
  - org.junit.jupiter:junit-jupiter-api (bom_managed)
  - org.junit.jupiter:junit-jupiter-engine (bom_managed)
  - org.springframework.security:spring-security-test (bom_managed)
  - org.mockito:mockito-inline:2.13.0
  - org.mockito:mockito-inline:3.12.4
  - junit:junit:4.12 (cached 3.4.12 BOM manages junit 4.13.2)
  transitive_libraries_used_in_main_code:
  - library: org.mongodb:mongodb-driver-sync (via spring-boot-starter-data-mongodb)
    main_files_matching_scan: 5
    evidence_refs:
    - EV-B-106
  - library: com.fasterxml.jackson (via spring-boot-starter-web)
    main_files_matching_scan: 4
    evidence_refs: []
  not_declared_and_not_used:
  - spring-kafka
  - micrometer-registry-prometheus
  - micrometer-tracing bridges
  - resilience4j
  - spring-retry
  - spring-cloud-starter-config
  - azure-security-keyvault-secrets
  - spring-cloud-azure
  - caffeine or any other cache provider
  - logstash or JSON log encoders
```

## Architecture-Activated Standards

aks-istio activates through the approved target-platform capability route and loads in repository_verifiable_controls_only mode; Istio participation is not evidenced in the repository.

```yaml
architecture_activated_standards:
- id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  integration_status: unconfirmed_in_repository
  capability_declared: 'runtime_platform: aks'
  context_declaration: 'runtime_expectations.jvm-runtime source and target execution_platform: aks; platform_capability_expectations.aks-istio: optional; shared_service_assessment_scope aks-istio in_scope'
  key_mapping_note: 'execution_platform: aks is interpreted as the registry capability runtime_platform: aks (K11, CD-A-002)'
  registry_capability_activation_allowed: true
  shared_service_effective_scope: in_scope
  istio_repository_evidence: not_observed (no VirtualService, DestinationRule, sidecar or injection token in 136 files)
  integration_dependent_controls: not_assessed
  evidence_refs:
  - EV-A-004
  - EV-A-005
  - EV-A-030
  - EV-G-066
capability_route_notes:
- id: appgateway-glb
  candidate_status: not_activated
  exclusion_reason: no_signal_matched
  basis: no repository pattern; approved context marks it out_of_scope and not_expected
  evidence_refs:
  - EV-E-057
  - EV-E-058
- id: apim
  candidate_status: not_activated
  exclusion_reason: no_signal_matched
  basis: no repository pattern; approved context marks it out_of_scope and not_expected
  evidence_refs:
  - EV-E-057
  - EV-E-058
```

## Resilience Mechanisms

Client construction, timeouts, retries and executors as observed. No circuit breaker, bulkhead, rate limiter or retry library is present.

### Outbound HTTP Clients and SMTP

```yaml
outbound_http_client_construction:
- id: CL-E-001
  owner: PublishGoldenRecordService
  client: org.springframework.web.client.RestClient
  construction: RestClient.builder().build() in the constructor
  boot_builder_used: false
  explicit_timeouts: none
  request_factory_selection: 'Request factory is chosen at runtime by classpath detection in this order: Apache HttpClient 5, Jetty client, Reactor Netty, JDK HttpClient, SimpleClientHttpRequestFactory.
    build.gradle declares no Apache HttpClient 5 or Jetty client; azure-identity 1.+ depends on azure-core-http-netty, which depends on reactor-netty-http (cached POMs 1.16.3 and 1.15.7), so the expected
    factory is ReactorClientHttpRequestFactory.'
  effective_defaults:
    expected_request_factory: ReactorClientHttpRequestFactory
    response_timeout: 10 s (HttpClient.create().compress(true).responseTimeout(10s) default initializer)
    exchange_timeout: not set (null)
    connect_timeout: Reactor Netty default, documented as 30 s (not verified from bytecode in this run)
    connection_pool: Reactor Netty global default connection provider (documented default; not verified)
    alternative_if_reactor_netty_absent: 'JdkClientHttpRequestFactory with HttpClient.newHttpClient(): no connect timeout and no read timeout'
    basis: spring-web 6.2.14 bytecode (DefaultRestClientBuilder.initRequestFactory and static initializer; ReactorClientHttpRequestFactory default initializer) from the local Maven cache; Boot 3.4.13 resolves
      Spring Framework 6.2.x
  interceptors_or_default_headers: none
  evidence_refs:
  - EV-E-010
  - EV-E-041
  - EV-E-042
- id: CL-E-002
  owner: LegacyEgOAuthTokenService
  client: org.springframework.web.client.RestClient
  construction: RestClient.builder().build() in the constructor
  boot_builder_used: false
  explicit_timeouts: none
  request_factory_selection: same detection as CL-E-001
  effective_defaults: same as CL-E-001
  interceptors_or_default_headers: none
  evidence_refs:
  - EV-E-013
- id: CL-E-003
  owner: LegacyEgEnrichedAttributesService
  client: org.springframework.web.client.RestClient
  construction: RestClient.builder().build() in the constructor
  boot_builder_used: false
  explicit_timeouts: none
  request_factory_selection: same detection as CL-E-001
  effective_defaults: same as CL-E-001
  interceptors_or_default_headers: none (bearer header set per request)
  evidence_refs:
  - EV-E-017
absent_client_types: No RestTemplate, WebClient, HttpURLConnection, Apache HttpClient, OkHttp, Feign, or JDK HttpClient construction in Java source; no .block() calls; no RestClient.Builder bean or customizer;
  no spring.http.client.* keys (scan)
```

```yaml
outbound_dependencies:
- id: OD-E-001
  name: GoldenRecord publish API
  kind: http
  method: POST
  path: '{base-url}{context-path}/v5/publishGoldenRecord'
  client_ref: CL-E-001
  endpoint_source: goldenrecord.publish.base-url (GOLDENRECORD_PUBLISH_BASE_URL, repository default names a development westus host) + goldenrecord.publish.context-path
  endpoint_alias_ref: UA-E-001
  caller_inbound: IN-E-071
  request_shape: no body; groupCodes, kafkaTopicName, category, upcs, startDate, endDate as query parameters
  auth: none sent
  timeouts: no explicit timeout; library defaults per CL-E-001
  retries: none
  circuit_breaker_or_bulkhead: none
  error_handling: RestClient default status handler raises on 4xx and 5xx; service logs and rethrows; controller returns 500 with the exception message
  operation_identity: no idempotency key, request ID, or correlation header
  mutating: true
  side_effect_ref: SE-E-001
  blocking: synchronous on the Tomcat request thread
  evidence_refs:
  - EV-E-006
  - EV-E-008
  - EV-E-010
  - EV-E-011
  - EV-E-012
- id: OD-E-002
  name: Legacy EG OAuth token endpoint
  kind: http
  method: POST
  path: eg.auth.egTokenGenerationUrl (full URL)
  client_ref: CL-E-002
  endpoint_source: EG_TOKEN_GENERATION_URL (empty default)
  endpoint_alias_ref: UA-E-002
  caller_inbound: IN-E-064
  request_shape: application/x-www-form-urlencoded client_id, client_secret, grant_type=client_credentials
  auth: client credentials in the form body
  token_caching: per-instance volatile cache; refresh when within 2 minutes of expiry; expiry from expires_on, expires_in, or a 55 minute fallback; no invalidation on downstream 401
  refresh_sequencing: 'whole resolve method is synchronized: one token request at a time per instance, and cache reads also take the lock'
  timeouts: no explicit timeout; library defaults per CL-E-001
  retries: none
  circuit_breaker_or_bulkhead: none
  error_handling: missing config or missing access_token raise IllegalStateException; HTTP errors raise RestClient exceptions; both surface as 500 at the caller handler
  operation_identity: not_applicable (token request)
  mutating: false
  blocking: synchronous on the request thread while holding the instance lock
  evidence_refs:
  - EV-E-007
  - EV-E-009
  - EV-E-013
  - EV-E-014
  - EV-E-015
  - EV-E-016
- id: OD-E-003
  name: GoldenRecord service enriched attributes from Legacy EG
  kind: http
  method: POST
  path: '{base-url}{context-path}/v1/enrichedAttributes/from-Legacy-EG'
  client_ref: CL-E-003
  endpoint_source: same base URL and context path as OD-E-001
  endpoint_alias_ref: UA-E-001
  caller_inbound: IN-E-064
  request_shape: JSON body LegacyEgEnrichedAttributesRequest (groupCodes or upcs)
  auth: Bearer token from OD-E-002
  timeouts: no explicit timeout; library defaults per CL-E-001
  retries: none
  circuit_breaker_or_bulkhead: none
  error_handling: RestClient exceptions propagate to the controller, which returns 500 with the exception message; downstream status and body are echoed on success
  operation_identity: no idempotency key, request ID, or correlation header
  mutating: true
  side_effect_ref: SE-E-002
  blocking: synchronous on the request thread
  evidence_refs:
  - EV-E-008
  - EV-E-017
- id: OD-E-004
  name: SMTP mail relay
  kind: smtp
  method: JavaMailSender.send(MimeMessage)
  path: spring.mail.host:port (MAIL_SMTP_HOST default corporate mail-router hostname, MAIL_SMTP_PORT default 25)
  client_ref: Spring Boot auto-configured JavaMailSenderImpl
  endpoint_alias_ref: UA-E-003
  caller_inbound:
  - IN-E-008
  - IN-E-009
  auth: MAIL_SMTP_AUTH default false; STARTTLS default false
  timeouts: connect 5000 ms and read 5000 ms explicit; write timeout not set
  retries: none
  circuit_breaker_or_bulkhead: none
  error_handling: MailException propagates to the controller, which returns 500 with the message
  operation_identity: none (no Message-ID override or dedupe)
  mutating: true
  side_effect_ref: SE-E-003, SE-E-004
  blocking: synchronous on the request thread
  evidence_refs:
  - EV-E-004
  - EV-E-018
  - EV-E-020
  - EV-E-021
request_path_non_http_dependencies:
- dependency: MongoDB golden record and MEITEM source databases
  note: most handlers; owned by topic C
  evidence_refs:
  - EV-E-036
- dependency: IBM DB2 SIMS (JdbcTemplate)
  note: GET /api/v1/division-expansion and the new item summary email; owned by topic C
  evidence_refs:
  - EV-E-037
- dependency: Kafka brokers (AdminClient, per-request KafkaConsumer)
  note: two /api/v1/kafka handlers; owned by topic D
  evidence_refs:
  - EV-E-038
  - EV-E-039
ods_access_observation: ODS data is read from MongoDB collections in the MEITEM source database; no HTTP ODS client exists in source (EV-E-036).
```

```yaml
outbound_resilience_mechanism_summary:
  explicit_http_timeouts: none on any RestClient; effective values come from the request factory chosen by classpath detection (UNC-E-001)
  smtp_timeouts: connect 5000 ms and read 5000 ms explicit; write timeout absent (JavaMail default is no write timeout)
  retries: none (no spring-retry, @Retryable, resilience4j, or manual retry loops around outbound calls)
  circuit_breakers_bulkheads_rate_limiters: none
  fallbacks: none; failures surface as 500 responses (503 or 400 only for IllegalStateException in the email and DB2 handlers)
  idempotency_or_operation_identity_headers: none on any outbound call
  auth_refresh: synchronized cached client-credentials token (OD-E-002); no 401-triggered refresh
  blocking_model: all outbound HTTP and SMTP calls are synchronous on Tomcat request threads; no async isolation
  library_default_basis: spring-web 6.2.14 bytecode (DefaultRestClientBuilder.initRequestFactory and static initializer; ReactorClientHttpRequestFactory default initializer) from the local Maven cache;
    Boot 3.4.13 resolves Spring Framework 6.2.x
```

```yaml
mail_smtp_inventory:
  sender: Spring Boot auto-configured JavaMailSender (spring-boot-starter-mail; no custom JavaMailSender bean)
  configuration_keys:
  - key: spring.mail.host
    env: MAIL_SMTP_HOST
    default: corporate mail-router hostname (repository default)
  - key: spring.mail.port
    env: MAIL_SMTP_PORT
    default: 25
  - key: spring.mail.username
    env: MAIL_SMTP_USERNAME
    default: literal sender address (not quoted)
  - key: spring.mail.password
    env: MAIL_SMTP_PASSWORD
    default: empty
  - key: spring.mail.properties.mail.smtp.auth
    env: MAIL_SMTP_AUTH
    default: false
  - key: spring.mail.properties.mail.smtp.starttls.enable
    env: MAIL_SMTP_STARTTLS
    default: false
  - key: spring.mail.properties.mail.smtp.connectiontimeout
    value_ms: 5000
    status: explicit
  - key: spring.mail.properties.mail.smtp.timeout
    value_ms: 5000
    status: explicit
  - key: spring.mail.properties.mail.smtp.writetimeout
    status: not set; Jakarta Mail default is no write timeout (library documentation basis, not jar-verified)
  - key: report.email.from
    env: REPORT_EMAIL_FROM
    default: literal sender address (not quoted)
  - key: report.email.enabled
    env: REPORT_EMAIL_ENABLED
    default: true
    reader: none in source (no feature switch is applied to sending)
  send_sites:
  - method: EmailReportService.sendNewItemSummaryReport
    messages_per_request: 1
    evidence_refs:
    - EV-E-021
  - method: EmailReportService.sendHealthClaimsCsvReport
    messages_per_request: 1 per chunk, up to 1000
    evidence_refs:
    - EV-E-019
    - EV-E-020
  triggers: 'HTTP only: POST /api/v1/reports/new-item-summary/send and POST /api/v1/reports/health-claims-csv/send; no @Scheduled, @EnableScheduling, @Async, or SchedulerLock usage exists in source (shedlock
    is declared only)'
  recipients: request-supplied recipient list from the JSON body field emails; no configured recipient list
  retries: none
  async_or_queue: none; sends run on the request thread
  health_contribution: Spring Boot actuator registers a mail health indicator when a JavaMailSenderImpl bean exists and management.health.mail.enabled is not false (framework behavior, not jar-verified
    here; topic G owns health detail)
  registry_coverage: no SMTP or mail entry in grounding/registry/dependency-standard-registry.yml (gap candidate GAP-E-001)
  evidence_refs:
  - EV-E-004
  - EV-E-005
  - EV-E-018
  - EV-E-019
  - EV-E-020
  - EV-E-021
  - EV-E-041
```

```yaml
authentication_flows:
- id: AUTH-E-001
  flow: UI login
  steps:
  - POST /auth/login with username and password form fields
  - findOne userprofiles by username (golden record database)
  - BCrypt match, or plain-text equality for legacy stored values
  - on legacy plain-text match, re-encode with BCrypt and save the profile
  - store UserProfile and role attributes in the HTTP session (MongoDB store)
  - redirect to /item-view
  failure_behavior: any Mongo exception is caught in the service and renders the invalid-credentials view
  rate_limit_or_lockout: none observed
  evidence_refs:
  - EV-E-024
  - EV-E-025
  - EV-E-027
  - EV-E-102
- id: AUTH-E-002
  flow: per-request session authentication
  steps:
  - SessionAuthenticationFilter reads the session (getSession(false))
  - UserProfile in session becomes a SessionAuthenticationToken with no authorities
  - Spring Security authorizes /item-view/**; every other path is permitAll
  failure_behavior: session store unavailability affects every request that carries a session cookie (framework behavior; error path not exercised in source)
  evidence_refs:
  - EV-E-022
  - EV-E-023
  - EV-E-002
- id: AUTH-E-003
  flow: user signup
  steps:
  - POST /auth/signup by a session user with role maintainer
  - exists checks on username and email
  - BCrypt encode unless already a BCrypt hash
  - save to userprofiles
  failure_behavior: errors return a generic message in the session; no unique index declared in this repository
  evidence_refs:
  - EV-E-026
  - EV-E-103
- id: AUTH-E-004
  flow: logout
  steps:
  - GET /auth/logout
  - session.invalidate()
  failure_behavior: framework default
  evidence_refs:
  - EV-E-104
- id: AUTH-E-005
  flow: outbound OAuth client credentials to Legacy EG
  steps:
  - resolveBearerToken on each enriched-attributes request
  - cached token reused until 2 minutes before expiry
  - otherwise synchronized POST to EG_TOKEN_GENERATION_URL
  failure_behavior: IllegalStateException or RestClient exception surfaces as 500 at POST /api/v1/enriched-attributes/legacy-eg
  evidence_refs:
  - EV-E-014
  - EV-E-016
- id: AUTH-E-006
  flow: property-defined Spring Security user
  steps:
  - spring.security.user.name and password from SPRING_SECURITY_USER_NAME and SPRING_SECURITY_USER_PASSWORD with repository default literals
  failure_behavior: no formLogin or httpBasic entry point is configured, so no request path authenticates against this user (observation from EV-E-022; not runtime-verified)
  evidence_refs:
  - EV-E-003
  - EV-E-022
api_authentication_note: All /api/** handlers, including state-changing ones, are permitAll at the filter chain; only three handlers apply in-handler role checks.
```

### Kafka Consumers and AdminClient

```yaml
kafka_client_constructions:
- name: kafkaAdminClient
  client_type: org.apache.kafka.clients.admin.AdminClient
  construction: AdminClient.create(props) in a @Lazy @Bean
  cardinality: one singleton per application instance
  created_when: first use through the @Lazy injection proxy (first consumer-thread call or first HTTP request that needs it)
  shared_by:
  - kafka-listener-24h-MEITEM-GOLDEN-RECORD thread
  - kafka-listener-7d-MEITEM-GOLDEN-RECORD thread
  - HTTP request threads (message-count)
  close_behavior: no explicit close; Spring default destroy-method inference applies to AdminClient.close() for the created @Bean
  evidence:
  - EV-D-005
  - EV-D-006
  - EV-D-009
- name: continuous_consumer_24h
  client_type: org.apache.kafka.clients.consumer.KafkaConsumer<String,String>
  construction: new KafkaConsumer<>(buildConsumerProps()) in try-with-resources
  cardinality: one per WATCH_TOPICS entry per instance; reconstructed after every caught exception
  thread: kafka-listener-24h-MEITEM-GOLDEN-RECORD (daemon, started in @PostConstruct)
  partition_strategy: assign all partitions from describeTopics
  close_behavior: try-with-resources close when the inner loop exits or an exception propagates
  evidence:
  - EV-D-011
  - EV-D-013
  - EV-D-029
- name: continuous_consumer_7d
  client_type: org.apache.kafka.clients.consumer.KafkaConsumer<String,String>
  construction: new KafkaConsumer<>(buildConsumerProps()) in try-with-resources
  cardinality: one per WATCH_TOPICS entry per instance; reconstructed after every caught exception
  thread: kafka-listener-7d-MEITEM-GOLDEN-RECORD (daemon, started in @PostConstruct)
  partition_strategy: assign all partitions from describeTopics
  close_behavior: try-with-resources close when the inner loop exits or an exception propagates
  evidence:
  - EV-D-011
  - EV-D-018
  - EV-D-029
- name: debug_on_demand_consumer
  client_type: org.apache.kafka.clients.consumer.KafkaConsumer<String,String>
  construction: new KafkaConsumer<>(buildConsumerProps()) per HTTP request per watched topic
  cardinality: one per concurrent debug request (no limit)
  thread: HTTP request thread
  partition_strategy: assign all partitions; offsetsForTimes(now minus 7 days)
  close_behavior: try-with-resources close at the end of the request
  evidence:
  - EV-D-025
  - EV-D-026
  - EV-D-039
```

```yaml
kafka_client_configuration:
  connection_source:
    binding_prefix: kafka.connection
    binding_class: KafkaConnectionConfig
    environment_variables:
    - KAFKA_BOOTSTRAP_SERVERS
    - KAFKA_SASL_MECHANISM
    - KAFKA_SECURITY_PROTOCOL
    - KAFKA_USERNAME
    - KAFKA_PASSWORD
    - GOLDEN_PUBLISH_CDC_TOPIC
    defaults_in_yaml:
      KAFKA_SASL_MECHANISM: SCRAM-SHA-512
      KAFKA_SECURITY_PROTOCOL: SASL_SSL
    no_default_in_yaml:
    - KAFKA_BOOTSTRAP_SERVERS
    - KAFKA_USERNAME
    - KAFKA_PASSWORD
    - GOLDEN_PUBLISH_CDC_TOPIC
    region_keyed_or_secondary_bootstrap: false
    evidence:
    - EV-D-003
    - EV-D-004
  consumer_explicit_properties:
  - key: bootstrap.servers
    value: kafka.connection.bootstrap-servers from env KAFKA_BOOTSTRAP_SERVERS (no default)
  - key: group.id
    value: image-change-live- plus UUID.randomUUID() per consumer construction
  - key: enable.auto.commit
    value: 'false'
  - key: auto.offset.reset
    value: none
  - key: max.poll.records
    value: '5000'
  - key: fetch.max.bytes
    value: '52428800'
  - key: max.partition.fetch.bytes
    value: '10485760'
  - key: fetch.min.bytes
    value: '1'
  - key: fetch.max.wait.ms
    value: '500'
  - key: request.timeout.ms
    value: '30000'
  - key: default.api.timeout.ms
    value: '30000'
  - key: session.timeout.ms
    value: '30000'
  - key: heartbeat.interval.ms
    value: '10000'
  - key: max.poll.interval.ms
    value: '300000'
  - key: key.deserializer
    value: org.apache.kafka.common.serialization.StringDeserializer
  - key: value.deserializer
    value: org.apache.kafka.common.serialization.StringDeserializer
  - key: security.protocol
    value: kafka.connection.security-protocol from env KAFKA_SECURITY_PROTOCOL (default SASL_SSL)
  - key: sasl.mechanism
    value: kafka.connection.sasl-mechanism from env KAFKA_SASL_MECHANISM (default SCRAM-SHA-512)
  - key: sasl.jaas.config
    value: built at runtime with ScramLoginModule from kafka.connection.username and kafka.connection.password (env KAFKA_USERNAME and KAFKA_PASSWORD); value not recorded
  consumer_explicit_evidence:
  - EV-D-029
  consumer_unset_library_defaults:
  - key: client.id
    library_default: (empty string)
  - key: client.rack
    library_default: (empty string)
  - key: isolation.level
    library_default: read_uncommitted
  - key: retry.backoff.ms
    library_default: '100'
  - key: retry.backoff.max.ms
    library_default: '1000'
  - key: reconnect.backoff.ms
    library_default: '50'
  - key: reconnect.backoff.max.ms
    library_default: '1000'
  - key: metadata.max.age.ms
    library_default: '300000'
  - key: client.dns.lookup
    library_default: use_all_dns_ips
  - key: socket.connection.setup.timeout.ms
    library_default: '10000'
  - key: socket.connection.setup.timeout.max.ms
    library_default: '30000'
  - key: connections.max.idle.ms
    library_default: '540000'
  - key: allow.auto.create.topics
    library_default: 'true'
  - key: ssl.endpoint.identification.algorithm
    library_default: https
  - key: check.crcs
    library_default: 'true'
  - key: group.protocol
    library_default: classic
  admin_explicit_properties:
  - key: bootstrap.servers
    value: kafka.connection.bootstrap-servers from env KAFKA_BOOTSTRAP_SERVERS (no default)
  - key: security.protocol
    value: kafka.connection.security-protocol from env KAFKA_SECURITY_PROTOCOL (default SASL_SSL)
  - key: sasl.mechanism
    value: kafka.connection.sasl-mechanism from env KAFKA_SASL_MECHANISM (default SCRAM-SHA-512)
  - key: sasl.jaas.config
    value: built at runtime with ScramLoginModule from kafka.connection.username and kafka.connection.password; value not recorded
  - key: ssl.endpoint.identification.algorithm
    value: https
  - key: request.timeout.ms
    value: '30000'
  - key: default.api.timeout.ms
    value: '30000'
  admin_explicit_evidence:
  - EV-D-006
  admin_unset_library_defaults:
  - key: client.id
    library_default: (empty string)
  - key: retries
    library_default: '2147483647'
  - key: retry.backoff.ms
    library_default: '100'
  - key: retry.backoff.max.ms
    library_default: '1000'
  - key: reconnect.backoff.ms
    library_default: '50'
  - key: reconnect.backoff.max.ms
    library_default: '1000'
  - key: connections.max.idle.ms
    library_default: '300000'
  - key: metadata.max.age.ms
    library_default: '300000'
  - key: client.dns.lookup
    library_default: use_all_dns_ips
  - key: socket.connection.setup.timeout.ms
    library_default: '10000'
  - key: socket.connection.setup.timeout.max.ms
    library_default: '30000'
  defaults_basis: ConsumerConfig and AdminClientConfig configDef().defaultValues() read by reflection from kafka-clients-3.9.1.jar in the local Maven cache (JDK 21 source launcher, 2026-11-12, probe reported kafka version 3.9.1). The declared 3.7.0 jar is not cached, so equality of these defaults with 3.7.0 is not verified (UNC-D-002).
  group_id_strategy:
    value: random_per_consumer_construction
    pattern: image-change-live-<UUID.randomUUID()>
    stable_across_restarts: false
    shared_across_instances: false
    used_for_group_membership: false
    used_for_offset_commit: false
    basis: consumers call assign() (no subscribe), enable.auto.commit is false, and no commitSync or commitAsync call exists; in assign mode the group id does not create group membership, so session.timeout.ms, heartbeat.interval.ms, and max.poll.interval.ms do not drive a group rebalance (kafka-clients assign semantics)
    evidence:
    - EV-D-029
    - EV-D-013
    - EV-D-018
  auto_offset_reset_none_effect: positions are set explicitly by seek or seekToEnd; if a set position becomes invalid (for example, removed by retention), kafka-clients raises an exception from poll with reset policy none, which the catch-all loop handles as a 15 s restart with a fresh timestamp lookup (kafka-clients semantics, not exercised here)
  placeholder_resolution_note: kafka.connection.* is bound through @ConfigurationProperties while kafka.connection.topic.golden-publish-cdc is read through @Value without a default; behavior when the env variables are absent is framework semantics recorded in UNC-D-003
```

```yaml
kafka_consumption_model:
  execution_model: dedicated_daemon_threads_started_by_postconstruct
  listener_framework: none (raw KafkaConsumer poll loops; no @KafkaListener or listener container)
  threads:
  - name: kafka-listener-24h-MEITEM-GOLDEN-RECORD
    start_position: offset for now minus 24h per partition (seekToEnd when none)
    poll_timeout_ms: 500
    writes_to:
    - 24h timestamp deque
    - 7d timestamp deque
    - 7d item-summary deque
    evidence:
    - EV-D-013
    - EV-D-014
    - EV-D-015
    - EV-D-016
    - EV-D-017
  - name: kafka-listener-7d-MEITEM-GOLDEN-RECORD
    start_position: offset for now minus 7 days per partition (seekToEnd when none)
    poll_timeout_ms: 500
    writes_to:
    - 7d timestamp deque (records older than 24h only)
    - 7d item-summary deque (records older than 24h only)
    evidence:
    - EV-D-018
    - EV-D-019
    - EV-D-020
  on_demand_consumption:
    trigger: GET /api/v1/kafka/debug/image-change-item-messages
    evidence:
    - EV-D-025
    - EV-D-026
    - EV-D-039
  lifecycle:
    start: unconditional in @PostConstruct on every instance; no property, profile, region, role, or leader gate
    startup_blocking: false
    stop: '@PreDestroy sets running=false only'
    wakeup_on_stop: false
    thread_interrupt_on_stop: false
    thread_join_on_stop: false
    daemon_threads: true
    consumer_close: try-with-resources when the loop exits
    evidence:
    - EV-D-011
    - EV-D-012
  offset_management:
    commit_mode: none
    enable_auto_commit: false
    commit_calls_in_main_code: 0
    positioning: timestamp lookup through AdminClient.listOffsets (forTimestamp) on every (re)start, then seek; catch-up target from OffsetSpec.latest()
    assign_or_subscribe: assign
    rebalance_listener: none
    evidence:
    - EV-D-013
    - EV-D-014
    - EV-D-029
  error_handling:
    poll_loop: catch Exception around the whole consumer lifecycle; WARN log with message only; fixed 15 s sleep; full restart
    restart_limit: none
    backoff: fixed 15000 ms
    state_on_restart: deques retained and not cleared; caught-up flag reset to false; the window is re-read and matching records are appended again
    deserialization: StringDeserializer for key and value; JSON parsing happens in hasImageChange and extractItemSummary, and parse failures return false or null without logging
    poison_record_handling: unparseable records are skipped by the match function; no dead-letter topic, quarantine, or retry
    broker_unavailable_after_catch_up: poll returns empty batches; no exception path or status change is triggered by the loop
    broker_unavailable_before_catch_up: consumer.position may time out after default.api.timeout.ms 30000 and the catch-all restarts the consumer after 15 s
    evidence:
    - EV-D-015
    - EV-D-016
    - EV-D-017
    - EV-D-020
    - EV-D-031
  statistics_computed:
  - name: image-change count, last 24h
    match_rule: metaData.lastUpdatedCategory contains imagesAndRichContent
    source: in-memory 24h timestamp deque
    evidence:
    - EV-D-015
    - EV-D-022
  - name: image-change count, last 7 days
    match_rule: same match rule
    source: in-memory 7d timestamp deque (fed by both threads)
    evidence:
    - EV-D-019
    - EV-D-023
  - name: image-change item list, last 7 days
    match_rule: same match rule; items with a non-blank upc
    source: in-memory 7d item-summary deque, page enriched from Golden Record MongoDB
    evidence:
    - EV-D-024
    - EV-D-030
    - EV-D-032
  - name: published message count, 06:00 to 17:00 Pacific today
    match_rule: end offset minus start offset per partition (no payload read)
    source: AdminClient listOffsets on request
    evidence:
    - EV-D-028
    - EV-D-035
  state_location: jvm_memory_only
  state_persisted: false
  mongo_writes_from_kafka_path: 0
  memory_bound: time window only (24h and 7 days); no element-count cap; the 7d item deque retains one map per matching record
  counting_identity: per consumed record; no key, offset, or eventId deduplication
  freshness_signal: cacheFresh and refreshInProgress fields in HTTP responses reflect the caught-up flags of the serving instance; topicLastPollMs is written but never read
  evidence:
  - EV-D-010
  - EV-D-033
```

```yaml
kafka_admin_usage:
  client: kafkaAdminClient singleton (@Lazy bean)
  operations:
  - operation: describeTopics(...).allTopicNames()
    callers:
    - resolvePartitions (consumer start, debug scan)
    - getMessageCountForTimeRange (HTTP)
    bound: Future.get(30, SECONDS)
    evidence:
    - EV-D-021
    - EV-D-028
  - operation: listOffsets(OffsetSpec.forTimestamp)
    callers:
    - runConsumer
    - runConsumer7d
    - getMessageCountForTimeRange
    bound: Future.get(30, SECONDS)
    evidence:
    - EV-D-013
    - EV-D-018
    - EV-D-028
  - operation: listOffsets(OffsetSpec.latest)
    callers:
    - runConsumer
    - runConsumer7d
    - getMessageCountForTimeRange
    bound: Future.get(30, SECONDS)
    evidence:
    - EV-D-013
    - EV-D-018
    - EV-D-028
  operations_not_used:
  - listConsumerGroupOffsets
  - describeConsumerGroups
  - createTopics
  - deleteRecords
  - describeCluster
  client_timeouts:
    request.timeout.ms: 30000
    default.api.timeout.ms: 30000
    retries: library default 2147483647 bounded by default.api.timeout.ms
  per_request_creation: false
  http_path_blocking: message-count runs describeTopics and two listOffsets sequentially on the request thread, each up to 30 s
  topic_name_source_for_http_count: caller-supplied query parameter; MEITEM-goldenpublish-cdc is mapped to the GOLDEN_PUBLISH_CDC_TOPIC value; no allow-list
  close: Spring default destroy-method inference on the created bean
  uncalled_overload:
    method: getMessageCount(topic, hours)
    main_code_callers: 0
    evidence:
    - EV-D-027
  evidence:
  - EV-D-005
  - EV-D-009
  - EV-D-028
```

```yaml
kafka_controller_endpoints:
- method: GET
  path: /msp-golden-record/api/v1/kafka/message-count
  parameters:
  - topic (required)
  triggers: AdminClient describeTopics and listOffsets for the 06:00 to 17:00 Pacific window
  kafka_calls_on_request: true
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: IllegalArgumentException to 404; other exceptions to 500 with exception message
  evidence:
  - EV-D-035
  - EV-D-028
- method: GET
  path: /msp-golden-record/api/v1/kafka/image-change-count-24h
  parameters: []
  triggers: read of in-memory 24h deque
  kafka_calls_on_request: false
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: exception to 500
  evidence:
  - EV-D-036
  - EV-D-022
- method: GET
  path: /msp-golden-record/api/v1/kafka/image-change-count-7d
  parameters: []
  triggers: read of in-memory 7d deque
  kafka_calls_on_request: false
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: exception to 500
  evidence:
  - EV-D-037
  - EV-D-023
- method: GET
  path: /msp-golden-record/api/v1/kafka/image-change-items-7d
  parameters:
  - page (default 0)
  - size (default 10, lower bound only)
  triggers: read of in-memory 7d item deque plus Golden Record MongoDB find for the page
  kafka_calls_on_request: false
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: invalid page or size to 400; exception to 500
  evidence:
  - EV-D-038
  - EV-D-024
  - EV-D-030
- method: GET
  path: /msp-golden-record/api/v1/kafka/debug/image-change-item-messages
  parameters:
  - itemId (required)
  - limit (default 5, clamped 1 to 20)
  - imageChangeOnly (default true)
  triggers: new KafkaConsumer per request scanning up to 7 days of MEITEM-GOLDEN-RECORD
  kafka_calls_on_request: true
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: blank itemId to 400; exception to 500 with exception message
  evidence:
  - EV-D-039
  - EV-D-025
  - EV-D-026
documented_but_absent_endpoint:
  path: /api/v1/kafka/status
  evidence:
  - EV-D-042
controller_evidence:
- EV-D-034
```

```yaml
producer_check:
  produced_events: []
  scan_basis: os.walk over 60 main Java files under source/src/main/java with literal token counts
  token_counts:
    KafkaProducer: 0
    KafkaTemplate: 0
    ProducerRecord: 0
    ProducerConfig: 0
    StreamBridge: 0
    ReactiveKafka: 0
    send_calls: 2
    mailSender_send_calls: 2
  send_call_note: both .send( occurrences are JavaMailSender calls in EmailReportService
  indirect_publication: the publish proxy forwards kafkaTopicName values to the remote GoldenRecord service over HTTP; any Kafka production happens in that remote service (SE-D-001)
  evidence:
  - EV-D-002
  - EV-D-041
```

### MongoDB and IBM DB2 Clients

```yaml
mongodb_client_inventory:
  clients:
  - client_id: MDB-CLIENT-001
    integration_ref: MDB-INT-001
    database_role: golden record database
    factory_bean: meitemGoldenrecordFactory (@Primary MongoDatabaseFactory, SimpleMongoClientDatabaseFactory)
    template_bean: meitemGoldenrecordMongoTemplate (@Primary MongoTemplate)
    mongo_client_bean: none (client created inline inside the factory bean method)
    construction: MongoClients.create(new ConnectionString(scheme + '://' + encoded user:password@ + host + '/?authSource=admin&ssl=true'))
    config_prefix: meitemgoldenrecord.mongodb
    env_placeholders:
    - MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX
    - MEITEM_GOLDENRECORD_MONGODB_DBNAME
    - MEITEM_GOLDENRECORD_MONGODB_HOST
    - MEITEM_GOLDENRECORD_MONGODB_USER_NAME
    - MEITEM_GOLDENRECORD_MONGODB_PWD
    placeholder_defaults: none
    converter: MappingMongoConverter with GoldenItemRecordReadConverter (reading only) and DefaultMongoTypeMapper(null)
    repositories_bound: com.albertsons.meitem.goldenrecord.repository (GoldenItemRecordRepository, UserProfileRepository)
    startup_work: ApplicationRunners create gr_stats_audit and ods_stats_audit when absent; a daemon thread warms health-claims caches; AttributeMappingService reads gr_attributeMapping during bean construction
    evidence_refs:
    - EV-C-001
    - EV-C-002
    - EV-C-003
    - EV-C-006
    - EV-C-007
    - EV-C-008
    - EV-C-009
    - EV-C-010
    - EV-C-011
    - EV-C-012
    - EV-C-014
    - EV-C-016
    - EV-C-085
  - client_id: MDB-CLIENT-002
    integration_ref: MDB-INT-002
    database_role: MEITEM source database (ODS collections)
    factory_bean: meitemDevFactory (MongoDatabaseFactory, not @Primary)
    template_bean: meitemDevMongoTemplate (not @Primary)
    mongo_client_bean: none (client created inline inside the factory bean method)
    construction: same URI builder as MDB-CLIENT-001 with meitemdev.mongodb values
    config_prefix: meitemdev.mongodb
    env_placeholders:
    - MEITEM_SOURCE_MONGODB_URL_PREFIX
    - MEITEM_SOURCE_MONGODB_DBNAME
    - MEITEM_SOURCE_MONGODB_HOST
    - MEITEM_SOURCE_MONGODB_USER_NAME
    - MEITEM_SOURCE_MONGODB_PWD
    placeholder_defaults: none
    converter: MappingMongoConverter with DefaultMongoTypeMapper(null); no custom conversions
    repositories_bound: none
    evidence_refs:
    - EV-C-004
    - EV-C-005
    - EV-C-006
    - EV-C-007
    - EV-C-008
    - EV-C-013
    - EV-C-015
  settings_applied_in_code:
    uri_options_added:
    - authSource=admin
    - ssl=true
    connect_timeout: not set
    socket_read_timeout: not set
    server_selection_timeout: not set
    operation_timeout_ms: not set
    max_pool_size: not set
    min_pool_size: not set
    max_wait_time: not set
    max_connection_idle_time: not set
    retry_writes: not set
    retry_reads: not set
    read_preference: not set
    read_concern: not set
    write_concern: not set (no WriteConcern, WriteConcernResolver or WriteResultChecking on either template)
    app_name: not set
    query_max_time: 'not set (token scan maxTime/maxTimeMS/timeoutMS: 0)'
    env_option_passthrough: 'none: normalizeMongoScheme keeps only the scheme and normalizeHost drops text after the first ''/'''
  driver_default_settings_verified:
    driver_version_basis: mongodb.version 5.2.1 in spring-boot-dependencies 3.4.12 (3.4.13 BOM not cached)
    verification_method: MongoClientSettings.builder().applyConnectionString(...) printed with mongodb-driver-core 5.2.1 for mongodb:// and mongodb+srv:// URIs carrying authSource=admin&ssl=true
    connect_timeout_ms: 10000
    socket_read_timeout_ms: 0
    server_selection_timeout_ms: 30000
    timeout_ms: null (CSOT not enabled)
    pool_max_size: 100
    pool_min_size: 0
    pool_max_wait_ms: 120000
    pool_max_connecting: 2
    max_connection_idle_ms: 0
    max_connection_life_ms: 0
    heartbeat_frequency_ms: 10000
    local_threshold_ms: 15
    retry_writes: true
    retry_reads: true
    read_preference: primary
    read_concern: server default (level null)
    write_concern: server default (w null, wtimeout null, journal null)
    app_name: 'null'
    tls_enabled: true
    srv_txt_note: with mongodb+srv the DNS TXT record of the deployed host can add options; this is outside the repository
  spring_boot_autoconfiguration:
    MongoAutoConfiguration: excluded explicitly (EV-C-001)
    MongoDataAutoConfiguration: excluded explicitly (EV-C-001)
    MongoReactiveAutoConfiguration_and_MongoReactiveDataAutoConfiguration: excluded explicitly (EV-C-001); mongodb-driver-reactivestreams is declared but unused (EV-C-018)
    auto_index_creation: not enabled (MongoMappingContext created without setAutoIndexCreation; no @Indexed annotations, token scan 0)
    type_mapping: DefaultMongoTypeMapper(null) on both templates, so no _class field is written
  build_facts:
    boot_plugin: 3.4.13 with dependency-management 1.1.4 (EV-C-021)
    embedded_mongo: test-only flapdoodle 4.21.0; no Java tests exist (EV-C-022)
  template_injection_sites:
    golden_record_template:
    - GoldenItemRecordService (EV-C-033)
    - GoldenItemRecordController (EV-C-048)
    - UserAuthenticationService (EV-C-065)
    - AttributeMappingService (EV-C-085)
    - KafkaMessageCountService (EV-C-098)
    - MspOdsAttributesController goldenRecordMongoTemplate (EV-C-075)
    - GoldenRecordStatisticsService and DataCompareService (EV-C-083, EV-C-084)
    meitem_source_template:
    - GoldenItemRecordController (EV-C-048)
    - MspOdsAttributesController mongoTemplate (EV-C-075)
    - ItemOverviewService (EV-C-087)
    - ODSRecordService (EV-C-092)
    - OdsHealthClaimsService (EV-C-095)
    - MeitemDevMetadataController (EV-C-097)
  non_production_configuration_artifacts:
  - 'application-local.yml.example: Atlas-style hosts for both databases on two cluster hosts; not loaded under this name (EV-C-111)'
  - 'application-test.yml: keys of another application, not bound by this code (EV-C-112)'
  - 'additional-spring-configuration-metadata.json: declares spring.mongodb.* and spring.data.mongodb.database keys that no code binds (EV-C-113)'
  - 'application.yml mongo-collection key: not read by main code (EV-C-117)'
  connection_failure_behavior_at_startup: factory beans throw IllegalArgumentException only for a missing or empty host/prefix; MongoClients.create starts background server monitoring without blocking bean creation, but AttributeMappingService (constructor read, errors swallowed), two collection runners (errors swallowed) and the warm-up thread issue golden record operations during startup
```

```yaml
ibm_db2_sims:
  driver_dependency: com.ibm.db2:jcc:11.5.9.0 (build.gradle; equal to the Boot BOM db2-jdbc.version); source/libs/db2jcc_license_cisuz.jar is present but not referenced by build.gradle (libs reference scan 0)
  enablement:
    property: simsdb2.enabled
    default: false
    mechanism: '@ConditionalOnProperty(name simsdb2.enabled, havingValue true) on both beans'
    per_environment_value: unresolved (SIMS_DB2_ENABLED)
  datasource:
    bean: simsDb2DataSource
    type: org.springframework.jdbc.datasource.DriverManagerDataSource
    pooling: none (new physical connection per getConnection)
    driver_class: com.ibm.db2.jcc.DB2Driver
    url_key: simsdb2.url (${SIMS_DB2_URL:})
    credentials: simsdb2.username/password as connection properties (values not reproduced)
    login_timeout: not set
    socket_or_query_timeout: not set
    boot_datasource_autoconfiguration: excluded
  jdbc_template:
    bean: simsDb2JdbcTemplate
    query_timeout: not set (JdbcTemplate default -1, driver default applies)
    max_rows: not set
    fetch_size: not set
  transaction_manager: none
  statements:
  - location: DivisionExpansionService.SQL
    type: read (WITH ... SELECT)
    tables:
    - SQLDAT3.SSITMWDS
    - SQLDAT3.SSITMCDS
    - SQLDAT3.SSITMXRF
    - SQLDAT3.ARPMAS
    - SQLDAT3.MEPRDCLF
    parameters: 2
    row_limit: none
  reads: 1
  writes: 0
  insert_update_delete_merge_statements: 0
  usage_sites:
  - entry_point: GET /msp-golden-record/api/v1/division-expansion
    path: DivisionExpansionController -> DivisionExpansionService.findDivisionExpansions
    disabled_behavior: HTTP 503
    error_behavior: HTTP 500
  - entry_point: GET /msp-golden-record/api/v1/division-expansion/status
    path: DivisionExpansionService.isAvailable (bean presence only, no DB2 call)
  - entry_point: POST /new-item-summary/send (EmailReportController)
    path: EmailReportService.sendNewItemSummaryReport -> findDivisionExpansions when available
    error_behavior: WARN log, report sent without the DB2 section
  not_db2: SIMS new-item statistics endpoints (/sims-new-item-stats*) read the MEITEM source Mongo itemoverview collection, not DB2 (EV-C-089, EV-C-110)
  registry_entry: none (no db2 key under standards or assessment_domain_standards)
  evidence_refs:
  - EV-C-001
  - EV-C-020
  - EV-C-101
  - EV-C-102
  - EV-C-103
  - EV-C-104
  - EV-C-105
  - EV-C-106
  - EV-C-107
  - EV-C-108
  - EV-C-109
  - EV-C-110
  - EV-C-116
  - EV-C-118
```

### Executors, Async Execution and JVM Runtime

```yaml
async_sites:
- id: ASY-F-001
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: startContinuousConsumers
  mechanism: new Thread (raw platform thread, daemon) running runConsumer
  executor: none
  thread_count: one per watched topic (1 topic, so 1 thread)
  lifecycle_owner: running AtomicBoolean only; no thread handle retained
  evidence_refs:
  - EV-F-003
  - EV-F-064
- id: ASY-F-002
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: startContinuousConsumers
  mechanism: new Thread (raw platform thread, daemon) running runConsumer7d
  executor: none
  thread_count: one per watched topic (1 thread)
  lifecycle_owner: running AtomicBoolean only
  evidence_refs:
  - EV-F-003
- id: ASY-F-003
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: warmHealthClaimsCaches
  mechanism: new Thread (raw platform thread, daemon) warm-health-claims
  executor: none
  thread_count: 1
  lifecycle_owner: none; thread ends after three calls
  evidence_refs:
  - EV-F-019
- id: ASY-F-004
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: countDifferences
  mechanism: CompletableFuture.supplyAsync(computeUncached, executor); caller blocks with get(30, MINUTES)
  executor: EXE-F-001
  coalescing: per-instance in-flight ConcurrentHashMap
  evidence_refs:
  - EV-F-022
  - EV-F-062
- id: ASY-F-005
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: triggerScanIfNeeded
  mechanism: CompletableFuture.supplyAsync(computeUncached, executor) inside computeIfAbsent; caller returns immediately
  executor: EXE-F-001
  coalescing: per-instance in-flight ConcurrentHashMap
  evidence_refs:
  - EV-F-024
  - EV-F-063
- id: ASY-F-006
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: computeUncached
  mechanism: one CompletableFuture.supplyAsync(classifyUpc, executor) per UPC (chunks of 100), each awaited with get(60, SECONDS) from a task already running on the same pool
  executor: EXE-F-001
  nesting: outer scan task and inner per-UPC tasks share the same 8-thread pool and its queue
  evidence_refs:
  - EV-F-023
- id: ASY-F-007
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: getCombinedDataByUpc
  mechanism: two CompletableFuture.supplyAsync calls without an executor argument; join() without timeout
  executor: EXE-F-003
  evidence_refs:
  - EV-F-033
- id: ASY-F-008
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: triggerHealthClaimsCountRefresh
  mechanism: CompletableFuture.supplyAsync without an executor argument; fire and forget
  executor: EXE-F-003
  coalescing: per-instance in-flight ConcurrentHashMap
  evidence_refs:
  - EV-F-027
  - EV-F-028
- id: ASY-F-009
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: findMappedOdsDataByUpcAndItemId
  mechanism: new ForkJoinPool per call running a parallelStream over the collection set; submit().get() without timeout
  executor: EXE-F-002
  evidence_refs:
  - EV-F-037
executors:
- id: EXE-F-001
  name: HealthClaimsComparisonService.executor
  kind: Executors.newFixedThreadPool (ThreadPoolExecutor)
  spring_bean: false
  core_threads: 8
  max_threads: 8
  queue: LinkedBlockingQueue without capacity (Executors.newFixedThreadPool default, unbounded)
  rejection_policy: AbortPolicy (JDK default; reached only after shutdown because the queue is unbounded)
  thread_names: all threads named hc-diff-worker
  daemon: true
  shutdown_call: none
  await_termination: none
  wait_for_tasks_on_shutdown: not_applicable (not Spring-managed)
  evidence_refs:
  - EV-F-021
- id: EXE-F-002
  name: ODSRecordService per-call ForkJoinPool
  kind: new ForkJoinPool(min(collection count, 8)) per method call
  spring_bean: false
  parallelism: between 1 and 8 per call
  queue: ForkJoinPool work queues (unbounded)
  rejection_policy: not_applicable
  daemon: true
  shutdown_call: pool.shutdown() in finally
  await_termination: none
  evidence_refs:
  - EV-F-037
- id: EXE-F-003
  name: JDK CompletableFuture default async pool
  kind: ForkJoinPool.commonPool when common-pool parallelism is greater than 1; otherwise a new thread per task (JDK CompletableFuture rule)
  spring_bean: false
  parallelism: available processors minus 1 by default; container CPU allotment is not in repository scope (EG-F-002)
  queue: unbounded
  shutdown_call: not_applicable (JVM-wide pool)
  await_termination: none
  users_in_repository:
  - ASY-F-007
  - ASY-F-008
  evidence_refs:
  - EV-F-027
  - EV-F-033
boot_application_task_executor:
  repository_usage: none; no @Async, no @EnableAsync, no reference to applicationTaskExecutor or TaskExecutor, no Executor bean defined in repository code
  auto_configuration: Boot TaskExecutionAutoConfiguration supplies a ThreadPoolTaskExecutor named applicationTaskExecutor when the context has no Executor bean (repository defines none); whether it is instantiated depends on framework consumers such as MVC async support
  keys_in_application_yml: absent (no spring.task.* key)
  metadata_defaults:
    spring.task.execution.pool.core-size: 8
    spring.task.execution.pool.max-size: no declared default in metadata (field initializer, Integer.MAX_VALUE per Boot property docs)
    spring.task.execution.pool.queue-capacity: no declared default in metadata (Integer.MAX_VALUE per Boot property docs)
    spring.task.execution.pool.keep-alive: 60s
    spring.task.execution.pool.allow-core-thread-timeout: true
    spring.task.execution.shutdown.await-termination: false
    spring.task.execution.shutdown.await-termination-period: no default
    spring.task.execution.thread-name-prefix: task-
    spring.task.execution.pool.shutdown.accept-tasks-after-context-close: false
    spring.threads.virtual.enabled: false
  metadata_versions:
  - 3.4.12
  - 3.4.6
  confidence: medium
blocking_waits_without_timeout:
- site: GoldenItemRecordController.getCombinedDataByUpc join()
  evidence_refs:
  - EV-F-033
- site: ODSRecordService.findMappedOdsDataByUpcAndItemId submit().get()
  evidence_refs:
  - EV-F-037
bounded_waits:
- site: HealthClaimsComparisonService.countDifferences get(30, MINUTES) on the calling request thread
  evidence_refs:
  - EV-F-022
- site: HealthClaimsComparisonService.computeUncached get(60, SECONDS) per UPC on a pool thread
  evidence_refs:
  - EV-F-023
- site: KafkaMessageCountService AdminClient listOffsets/describeTopics get(30, SECONDS)
  evidence_refs:
  - EV-F-005
  - EV-F-008
synchronized_sections:
- site: LegacyEgOAuthTokenService.resolveDynamicBearerToken (per-instance monitor around token refresh)
  evidence_refs:
  - EV-F-038
```

```yaml
jvm_runtime_facts_B:
  declared_language_level: '17'
  effective_runtime_jdk: unknown (no toolchain; image in a disabled-domain file)
  runtime_source: build
  container_awareness_flags: none in enabled-domain files
  heap_settings: none in enabled-domain files
  gc_selection: none in enabled-domain files (JVM default applies)
  oom_flags: none in enabled-domain files
  virtual_threads: not_detected (spring.threads.virtual.enabled absent; no ofVirtual or newVirtualThreadPerTaskExecutor)
  available_processors_or_runtime_calls: 0
  system_gc_calls: 0
  jvm_shutdown_hooks: 0
  graceful_shutdown_settings: server.shutdown and spring.lifecycle.timeout-per-shutdown-phase absent; Boot 3.4.12 metadata defaults are graceful and 30s (UNC-B-001)
  platform_thread_creation_sites:
  - site: KafkaMessageCountService @PostConstruct
    threads: 2 daemon threads per watched topic (1 topic)
    stop: '@PreDestroy sets a running flag only'
    evidence_refs:
    - EV-B-084
  - site: MongoDbConfiguration warmHealthClaimsCaches ApplicationRunner
    threads: 1 daemon thread warm-health-claims
    stop: none
    evidence_refs:
    - EV-B-085
  - site: HealthClaimsComparisonService executor
    threads: fixed pool of 8 daemon threads hc-diff-worker, JDK default unbounded queue
    stop: no shutdown call in the class
    evidence_refs:
    - EV-B-077
    - EV-B-078
    - EV-B-079
    - EV-B-080
  - site: ODSRecordService per-call ForkJoinPool
    threads: min(collections, 8) per call; shutdown in finally; submit().get() without a time bound
    stop: pool.shutdown() per call
    evidence_refs:
    - EV-B-081
  common_pool_usage:
  - site: GoldenItemRecordController combined/upc
    calls: 2
    wait: join() without a time bound
    evidence_refs:
    - EV-B-082
  - site: GoldenItemRecordService triggerHealthClaimsCountRefresh
    calls: 1
    wait: fire-and-forget with inflight map
    evidence_refs:
    - EV-B-083
  framework_executors: applicationTaskExecutor auto-configured (core 8, unbounded queue by default) but no @EnableAsync; no scheduler (no @EnableScheduling)
  in_memory_caches: Spring caches grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths with no CacheManager bean or provider dependency (UNC-B-003); service-level ConcurrentHashMap caches in HealthClaimsComparisonService and GoldenItemRecordService; deques in KafkaMessageCountService
  monitor_held_during_io: LegacyEgOAuthTokenService resolves the token inside a synchronized method
  evidence_refs:
  - EV-B-086
  - EV-B-087
  - EV-B-088
  - EV-B-089
  - EV-B-090
  - EV-B-023
```

## Health and Traffic Eligibility

Health, probe and traffic-eligibility facts. Topic G is the authority for health facts (K21); topics B, C and F supply supporting evidence. Management URLs labelled `derived` come from configuration and were not observed at runtime.

### Health and Probe Inventory

Actuator is present through spring-boot-starter-actuator managed by the Boot 3.4.13 plugin (metadata bracket 3.4.12 and 3.5.4). Exposure lists health, info, metrics and prometheus (no Prometheus registry) under base path `/management` with no separate port; derived URLs sit under context path `/msp-golden-record`. The `management.endpoints.health.*` keys are unbound, so Boot defaults apply. Probes are enabled only through the deprecated alias `management.health.probes.enabled`; liveness contains livenessState only and readiness contains readinessState only; there is no startup group and no custom group. Mongo (composite of two MongoTemplate beans), mail and db (only when simsdb2.enabled) contribute to aggregate health only; Kafka consumers, the AdminClient and the three RestClient targets have no indicator. Graceful shutdown keys are absent, so the 3.4.x default graceful/30 s applies. Deployed probe configuration is external: EG-G-001.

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

```yaml
health_and_probe_inventory:
  authority: topic G (K21); topics B, C and F supply supporting evidence for the same management and shutdown facts
  actuator_summary:
    present: true
    artifact: org.springframework.boot:spring-boot-starter-actuator
    declared_version: none (managed)
    plugin_version: 3.4.13
    metadata_bracket: 3.4.12 and 3.5.4 (3.4.13 jars not cached; LM-G-001, UNC-G-001)
  management_summary:
    exposure_include:
    - health
    - info
    - metrics
    - prometheus
    prometheus_registry_present: false
    base_path: /management
    separate_management_port: false
    context_path: /msp-golden-record
    derived_url_label: derived
    unbound_keys: management.endpoints.health.* (show-details, diskspace.enabled, status.http-mapping) are unbound; Boot defaults apply (details hidden, default status mapping)
    probes_enabled_via: management.health.probes.enabled (deprecated alias still read by ProbesCondition)
  probe_groups_summary:
    liveness_group_members:
    - livenessState
    readiness_group_members:
    - readinessState
    startup_group: not_applicable (Spring Boot has no startup health group)
    custom_groups: none
    aggregate_only_contributors:
    - ping
    - mongo (composite of two MongoTemplate beans)
    - mail
    - db (only when simsdb2.enabled)
    disabled_contributors:
    - diskSpace
    no_indicator:
    - Kafka consumers and AdminClient
    - three RestClient targets
    - Spring Session store (no own indicator)
  supporting_evidence_other_topics:
  - EV-B-040
  - EV-B-041
  - EV-B-043
  - EV-C-001
  - EV-F-004
  - EV-F-015
  - EV-F-016
  - EV-F-017
  - EV-F-018
  - EV-F-050
  actuator_dependency:
    artifact: org.springframework.boot:spring-boot-starter-actuator
    declared_version: none (managed)
    managed_version: 3.4.13
    managed_version_basis: Boot Gradle plugin 3.4.13 with io.spring.dependency-management 1.1.4 imports the Boot BOM of the plugin version
    explicit_pins: none for actuator; spring-security-crypto is pinned to 6.4.4 elsewhere in the block
    evidence_refs:
    - EV-G-001
    - EV-G-002
    - EV-G-009
    library_refs:
    - LM-G-001
  management_configuration:
  - key: server.servlet.context-path
    file: source/src/main/resources/application.yml
    line: 3
    value: /msp-golden-record
    binding: bound
    evidence_ref: EV-G-011
    end_line: 3
    library_ref: not_applicable
  - key: server.port
    file: source/src/main/resources/application.yml
    line: 4
    value: '8080'
    binding: bound
    evidence_ref: EV-G-011
    end_line: 4
    library_ref: not_applicable
  - key: management.endpoints.web.exposure.include
    file: source/src/main/resources/application.yml
    line: 92
    value: '[health, info, prometheus, metrics]'
    binding: bound
    evidence_ref: EV-G-015
    library_ref: LM-G-002
    end_line: 92
  - key: management.endpoints.web.base-path
    file: source/src/main/resources/application.yml
    line: 93
    value: /management
    binding: bound
    evidence_ref: EV-G-015
    library_ref: LM-G-003
    end_line: 93
  - key: management.endpoints.health.show-details
    file: source/src/main/resources/application.yml
    line: 95
    value: always
    binding: unbound
    evidence_ref: EV-G-016
    library_ref: LM-G-006
    end_line: 95
  - key: management.endpoints.health.diskspace.enabled
    file: source/src/main/resources/application.yml
    line: 97
    value: 'false'
    binding: unbound
    evidence_ref: EV-G-016
    library_ref: LM-G-006
    end_line: 97
  - key: management.endpoints.health.status.http-mapping
    file: source/src/main/resources/application.yml
    line: 99
    value: UP 200, UNKNOWN 400, DOWN 500, OUT_OF_SERVICE 503
    binding: unbound
    evidence_ref: EV-G-016
    library_ref: LM-G-006
    end_line: 103
  - key: management.info.env.enabled
    file: source/src/main/resources/application.yml
    line: 106
    value: 'true'
    binding: bound
    evidence_ref: EV-G-017
    library_ref: LM-G-028
    end_line: 106
  - key: management.health.diskspace.enabled
    file: source/src/main/resources/application.yml
    line: 109
    value: 'false'
    binding: bound
    evidence_ref: EV-G-018
    library_ref: LM-G-013
    end_line: 109
  - key: management.health.probes.enabled
    file: source/src/main/resources/application.yml
    line: 111
    value: 'true'
    binding: deprecated_alias_honored
    evidence_ref: EV-G-018
    library_ref: LM-G-009
    end_line: 111
  management_configuration_absent_keys:
    file: source/src/main/resources/application.yml
    evidence_ref: EV-G-019
    keys:
    - management.server.port
    - management.endpoint.health.show-details
    - management.endpoint.health.show-components
    - management.endpoint.health.probes.enabled
    - management.endpoint.health.probes.add-additional-paths
    - management.endpoint.health.status.http-mapping
    - management.endpoint.health.status.order
    - management.endpoint.health.group.*
    - management.health.mongo.enabled
    - management.health.db.enabled
    - management.health.mail.enabled
    - management.health.ping.enabled
    - management.health.livenessstate.enabled
    - management.health.readinessstate.enabled
    - server.shutdown
    - spring.lifecycle.timeout-per-shutdown-phase
  non_production_configuration:
  - file: source/src/main/resources/application-local.yml.example
    evidence_ref: EV-G-020
    classification: example file, not loaded by default
    management_keys: management.endpoints.web.exposure.include, management.endpoints.web.base-path, management.health.show-details (unbound), management.health.diskspace.enabled, management.health.probes.enabled
  - file: source/src/test/resources/application-test.yml
    evidence_ref: EV-G-021
    classification: test resource with keys of another application; no Java test loads it
    management_keys: same management block layout as application.yml (keys by line only)
  derived_urls:
  - name: aggregate_health
    path: /msp-golden-record/management/health
    port: 8080
    label: derived
    basis: context-path + base-path + health endpoint id; no management port
    evidence_refs:
    - EV-G-011
    - EV-G-015
    library_refs:
    - LM-G-003
    - LM-G-004
  - name: liveness_group
    path: /msp-golden-record/management/health/liveness
    port: 8080
    label: derived
    basis: probe group liveness under the health endpoint
    evidence_refs:
    - EV-G-011
    - EV-G-015
    - EV-G-018
    library_refs:
    - LM-G-009
    - LM-G-010
  - name: readiness_group
    path: /msp-golden-record/management/health/readiness
    port: 8080
    label: derived
    basis: probe group readiness under the health endpoint
    evidence_refs:
    - EV-G-011
    - EV-G-015
    - EV-G-018
    library_refs:
    - LM-G-009
    - LM-G-010
  - name: documented_health_url
    path: /msp-golden-record/management/health
    port: 8080
    label: documented
    basis: README and setup guide (documentation only)
    evidence_refs:
    - EV-G-063
    - EV-G-064
    library_refs: []
  effective_health_settings:
    exposed_endpoints: health, info, metrics (prometheus listed without a backing endpoint per LM-G-027)
    show_details_effective: never
    show_components_effective: follows show-details (never)
    status_http_mapping_effective: Boot defaults (DOWN and OUT_OF_SERVICE map to 503, others 200)
    status_order_effective: DOWN, OUT_OF_SERVICE, UP, UNKNOWN
    probes_enabled_effective: true (deprecated alias management.health.probes.enabled)
    additional_probe_paths: false (no /livez or /readyz)
    configured_health_groups: none
    health_endpoint_access: unrestricted (default)
    library_refs:
    - LM-G-005
    - LM-G-006
    - LM-G-007
    - LM-G-008
    - LM-G-009
    - LM-G-011
    - LM-G-029
  health_contributors:
  - name: ping
    type: PingHealthIndicator
    registration: auto
    condition: management.health.ping.enabled default true
    groups:
    - aggregate
    checks_dependency: none
    library_refs:
    - LM-G-019
  - name: mongo
    type: CompositeHealthContributor of MongoHealthIndicator
    registration: auto
    condition: MongoTemplate beans present (2)
    members:
    - meitemGoldenrecordMongoTemplate
    - meitemDevMongoTemplate
    groups:
    - aggregate
    checks_dependency: hello command per MongoTemplate
    evidence_refs:
    - EV-G-024
    - EV-G-026
    - EV-G-022
    library_refs:
    - LM-G-014
    - LM-G-015
  - name: mail
    type: MailHealthIndicator
    registration: auto
    condition: JavaMailSenderImpl bean present because spring.mail.host always resolves to a value
    groups:
    - aggregate
    checks_dependency: SMTP testConnection
    evidence_refs:
    - EV-G-003
    - EV-G-013
    - EV-G-035
    library_refs:
    - LM-G-018
  - name: db
    type: DataSourceHealthIndicator
    registration: conditional
    condition: only when simsdb2.enabled resolves to true (default false)
    groups:
    - aggregate
    checks_dependency: DB2 connection isValid through DriverManagerDataSource (new connection per check)
    evidence_refs:
    - EV-G-014
    - EV-G-031
    library_refs:
    - LM-G-017
  - name: livenessState
    type: LivenessStateHealthIndicator
    registration: auto via probes
    condition: ProbesCondition true through management.health.probes.enabled
    groups:
    - aggregate
    - liveness
    checks_dependency: none (application LivenessState)
    evidence_refs:
    - EV-G-018
    library_refs:
    - LM-G-010
    - LM-G-012
  - name: readinessState
    type: ReadinessStateHealthIndicator
    registration: auto via probes
    condition: ProbesCondition true through management.health.probes.enabled
    groups:
    - aggregate
    - readiness
    checks_dependency: none (application ReadinessState)
    evidence_refs:
    - EV-G-018
    library_refs:
    - LM-G-010
    - LM-G-012
  - name: diskSpace
    type: DiskSpaceHealthIndicator
    registration: not registered
    condition: management.health.diskspace.enabled false
    groups: []
    checks_dependency: not_applicable
    evidence_refs:
    - EV-G-018
    library_refs:
    - LM-G-013
  - name: mongo (reactive)
    type: MongoReactiveHealthIndicator
    registration: not registered
    condition: no ReactiveMongoTemplate bean
    groups: []
    checks_dependency: not_applicable
    evidence_refs:
    - EV-G-007
    - EV-G-022
    library_refs:
    - LM-G-016
  - name: kafka
    type: none
    registration: not available
    condition: Boot ships no Kafka health contributor; no custom one exists
    groups: []
    checks_dependency: not_applicable
    evidence_refs:
    - EV-G-005
    library_refs:
    - LM-G-020
  custom_health_types:
    count: 0
    scan: 'os.walk of source/src/main/java for HealthIndicator, ReactiveHealthIndicator, HealthContributor, @Endpoint, @ReadOperation, @WebEndpoint, AvailabilityChangeEvent, ApplicationAvailability, LivenessState, ReadinessState: zero matches'
  health_like_endpoints:
  - path: /msp-golden-record/api/v1/golden-records/health
    method: GET
    classification: static liveness-style response
    checks_dependency: none
    security: permitted (/api/**)
    evidence_refs:
    - EV-G-057
    - EV-G-058
    - EV-G-055
  - path: /msp-golden-record/test
    method: GET
    classification: static test response
    checks_dependency: none
    security: permitted (/test)
    evidence_refs:
    - EV-G-059
    - EV-G-055
  - path: /msp-golden-record/api/v1/division-expansion/status
    method: GET
    classification: configuration status (DB2 bean presence)
    checks_dependency: none (bean presence only)
    security: permitted (/api/**)
    evidence_refs:
    - EV-G-034
    - EV-G-033
  business_health_claims_classification:
    classification: business nutrition health claims, not application health checks
    members:
    - HealthClaimsComparisonService
    - OdsHealthClaimsService
    - ItemOverviewController /health-claims-* endpoints
    - EmailReportController /health-claims-csv/send
    - MongoDbConfiguration.warmHealthClaimsCaches
    evidence_refs:
    - EV-G-050
    - EV-G-051
    - EV-G-052
    - EV-G-030
  dependency_health_coverage:
  - dependency: mongodb
    integration: golden record client (meitemGoldenrecordMongoTemplate, @Primary)
    indicator: mongo/meitemGoldenrecordMongoTemplate
    groups:
    - aggregate
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-024
    - EV-G-025
    - EV-G-023
    library_refs:
    - LM-G-014
    - LM-G-015
    - LM-G-010
  - dependency: mongodb
    integration: MEITEM source client (meitemDevMongoTemplate, also used for ODS reads)
    indicator: mongo/meitemDevMongoTemplate
    groups:
    - aggregate
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-026
    - EV-G-027
    - EV-G-054
    library_refs:
    - LM-G-014
    - LM-G-015
  - dependency: mongodb
    integration: Spring Session HTTP session store (user_sessions collection)
    indicator: no separate indicator; expected to share the golden record client covered by mongo/meitemGoldenrecordMongoTemplate
    groups:
    - aggregate (indirect)
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-012
    - EV-G-006
    - EV-G-024
    library_refs:
    - LM-G-025
    uncertainty_refs:
    - UNC-G-003
  - dependency: confluent-kafka
    integration: two daemon consumer threads (24h and 7-day) on MEITEM-GOLDEN-RECORD
    indicator: none
    groups: []
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-039
    - EV-G-040
    - EV-G-044
    - EV-G-045
    - EV-G-047
    library_refs:
    - LM-G-020
  - dependency: confluent-kafka
    integration: AdminClient (lazy bean)
    indicator: none
    groups: []
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-036
    - EV-G-037
    - EV-G-038
    library_refs:
    - LM-G-020
  - dependency: db2 (SIMS, no registry key)
    integration: simsDb2DataSource and simsDb2JdbcTemplate when simsdb2.enabled is true
    indicator: db (conditional)
    groups:
    - aggregate when present
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-004
    - EV-G-014
    - EV-G-031
    - EV-G-032
    - EV-G-033
    library_refs:
    - LM-G-017
  - dependency: smtp mail (no registry key)
    integration: JavaMailSenderImpl used by EmailReportService
    indicator: mail
    groups:
    - aggregate
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-003
    - EV-G-013
    - EV-G-035
    library_refs:
    - LM-G-018
  - dependency: http-client
    integration: GoldenRecord publish API RestClient
    indicator: none
    groups: []
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-062
    library_refs: []
  - dependency: http-client
    integration: Legacy EG OAuth token RestClient
    indicator: none
    groups: []
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-061
    library_refs: []
  - dependency: http-client
    integration: Legacy EG enriched attributes RestClient
    indicator: none
    groups: []
    liveness: not included
    readiness: not included
    evidence_refs:
    - EV-G-060
    library_refs: []
  security_on_management_paths:
    management_paths_permitted: yes (/management/** permitAll in the application SecurityFilterChain)
    boot_management_security_chain: backed off (ConditionalOnDefaultWebSecurity)
    filters_on_probe_paths: Spring Session repository filter (all requests), Spring Security chain including SessionAuthenticationFilter (getSession(false))
    session_store_touch_on_probe: not expected for a request without a session cookie; unverified
    health_details_exposure: status only (show-details never)
    evidence_refs:
    - EV-G-055
    - EV-G-056
    - EV-G-008
    - EV-G-012
    library_refs:
    - LM-G-026
    - LM-G-025
    - LM-G-005
    uncertainty_refs:
    - UNC-G-002
  graceful_shutdown:
    server_shutdown_configured: absent
    server_shutdown_effective: graceful (Boot default)
    timeout_per_shutdown_phase_configured: absent
    timeout_per_shutdown_phase_effective: 30s (Boot default)
    default_basis: spring-boot-autoconfigure 3.4.12 and 3.5.4 metadata default graceful and 30s; 3.4.13 not cached
    readiness_withdrawal: Boot publishes ReadinessState REFUSING_TRAFFIC at servlet context close, before graceful web server shutdown; readiness group then reports OUT_OF_SERVICE (HTTP 503 by default mapping)
    readiness_withdrawal_basis: class constants in ServletWebServerApplicationContext and ReadinessStateHealthIndicator plus Boot reference behavior
    application_shutdown_hooks:
    - hook: KafkaMessageCountService.stopConsumers (@PreDestroy)
      behavior: sets running false and logs; no wakeup, interrupt, or join
      evidence_refs:
      - EV-G-041
    background_threads_at_shutdown:
    - thread: kafka-listener-24h and kafka-listener-7d (daemon)
      stop_behavior: loop exits after the current poll (500 ms), 15 s retry sleep, or up to 30 s AdminClient wait; consumer closed by try-with-resources if the thread runs before JVM exit; daemon threads do not hold JVM exit
      evidence_refs:
      - EV-G-040
      - EV-G-042
      - EV-G-043
      - EV-G-044
      - EV-G-045
      - EV-G-046
    - thread: hc-diff-worker pool (8 daemon threads)
      stop_behavior: no shutdown call; daemon threads end with the JVM
      evidence_refs:
      - EV-G-049
    - thread: warm-health-claims (daemon)
      stop_behavior: no stop hook; daemon thread ends with the JVM
      evidence_refs:
      - EV-G-030
    - thread: per-call ForkJoinPool for ODS reads
      stop_behavior: shutdown in finally after each call
      evidence_refs:
      - EV-G-053
    custom_lifecycle_types: none (no SmartLifecycle, DisposableBean, ContextClosedEvent listener, or addShutdownHook in production source)
    kafka_offsets_at_shutdown: no commits (auto commit false, random group id per instance); restart re-reads the time window
    evidence_refs:
    - EV-G-019
    - EV-G-041
    - EV-G-048
    - EV-G-065
    library_refs:
    - LM-G-021
    - LM-G-022
    - LM-G-023
  startup_and_readiness_gating:
    bean_initialization_work:
    - work: MongoClient creation for both databases (MongoDbConfiguration factories)
      timing: bean creation, before the web server starts
      failure_effect: missing host or prefix throws and stops startup
      evidence_refs:
      - EV-G-025
      - EV-G-027
    - work: Kafka consumer threads started in @PostConstruct
      timing: bean initialization, threads run asynchronously
      failure_effect: consumer errors loop with 15 s retry; startup and readiness are not affected
      evidence_refs:
      - EV-G-039
      - EV-G-040
      - EV-G-044
    application_runners:
    - runner: ensureGrStatsAuditCollection
      blocking: yes (synchronous Mongo calls)
      failure_effect: caught and logged
      evidence_refs:
      - EV-G-028
    - runner: ensureOdsStatsAuditCollection
      blocking: yes (synchronous Mongo calls)
      failure_effect: caught and logged
      evidence_refs:
      - EV-G-029
    - runner: warmHealthClaimsCaches
      blocking: no (starts a daemon thread)
      failure_effect: caught per step and logged
      evidence_refs:
      - EV-G-030
    readiness_gating: ACCEPTING_TRAFFIC is published after all ApplicationRunner beans return; the two audit-collection runners finish before readiness, the cache warm-up and Kafka catch-up do not gate readiness
    liveness_at_start: LivenessState CORRECT is published at the started event, before runners run
    startup_probe_concept: Spring Boot has no startup probe health group; a Kubernetes startupProbe would target an existing path (EG-G-001)
    other_startup_hooks: none (no CommandLineRunner, ApplicationReadyEvent listener, SmartInitializingSingleton, or @EventListener in production source)
    library_refs:
    - LM-G-024
  health_related_tests:
    java_test_classes: 0
    basis: os.walk of source/src/test finds only resources/application-test.yml
    evidence_refs:
    - EV-G-010
    - EV-G-021
```

```yaml
library_metadata_facts:
- id: LM-G-001
  subject: cached Spring Boot jar selection
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/
  jar_source: directory listing
  observation: Version 3.4.13 (declared plugin version) is not cached in ~/.m2 and ~/.gradle/caches/modules-2/files-2.1 does not exist; facts are bracketed by 3.4.12 (nearest lower, all four jars cached) and 3.5.4 (nearest higher with all four jars), and the two agree on every key recorded here.
  confidence: high
- id: LM-G-002
  subject: management.endpoints.web.exposure.include
  binding: bound
  default_value: '[health]'
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: Bound Set<String>; the repository value adds info, prometheus, and metrics.
  confidence: high
- id: LM-G-003
  subject: management.endpoints.web.base-path
  binding: bound
  default_value: /actuator
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: Bound; the repository value /management replaces the default. The base path is relative to server.servlet.context-path when no management port is set (Boot behavior).
  confidence: medium
- id: LM-G-004
  subject: management.server.port
  binding: bound
  default_value: none (application port)
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: Bound Integer without default; unset in the repository, so actuator endpoints are served on server.port 8080.
  confidence: high
- id: LM-G-005
  subject: management.endpoint.health.show-details
  binding: bound
  default_value: never
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: Bound with default never; the repository sets show-details only at management.endpoints.health.show-details (EV-G-016) and management.health.show-details (EV-G-020), both unbound, so the effective value is never.
  confidence: high
- id: LM-G-006
  subject: management.endpoints.health.show-details; management.endpoints.health.diskspace.enabled; management.endpoints.health.status.http-mapping; management.health.show-details
  binding: unbound
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar ; ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.5.4/spring-boot-actuator-autoconfigure-3.5.4.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: No metadata entry exists for these keys in 3.4.12 or 3.5.4; the bound management.endpoints.* keys are access.*, enabled-by-default, jackson.*, jmx.*, migrate-legacy-ids, and web.* only. Values under these paths have no effect.
  confidence: high
- id: LM-G-007
  subject: management.endpoint.health.status.http-mapping
  binding: bound
  default_value: none (SimpleHttpCodeStatusMapper defaults)
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: Bound map with no default; unset at the bound path, so SimpleHttpCodeStatusMapper DEFAULT_MAPPINGS apply (class constants name DOWN and OUT_OF_SERVICE; Boot documents both as HTTP 503 and every other status as 200).
  confidence: medium
- id: LM-G-008
  subject: management.endpoint.health.status.order
  binding: bound
  default_value: '[DOWN, OUT_OF_SERVICE, UP, UNKNOWN]'
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: Default aggregation order applies; the repository sets no order.
  confidence: high
- id: LM-G-009
  subject: management.endpoint.health.probes.enabled; management.health.probes.enabled
  binding: bound; deprecated alias
  default_value: 'false'
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar ; ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.5.4/spring-boot-actuator-autoconfigure-3.5.4.jar
  jar_source: META-INF/spring-configuration-metadata.json and AvailabilityProbesAutoConfiguration$ProbesCondition.class
  observation: management.endpoint.health.probes.enabled is bound (default false); management.health.probes.enabled is marked deprecated with replacement management.endpoint.health.probes.enabled. ProbesCondition class constants include ENABLED_PROPERTY, DEPRECATED_ENABLED_PROPERTY (management.health.probes.enabled), and KUBERNETES, so the repository alias value true enables probes, and a Kubernetes cloud platform also enables them.
  confidence: high
- id: LM-G-010
  subject: liveness and readiness probe groups
  binding: not_applicable
  default_value: liveness = livenessState; readiness = readinessState
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: AvailabilityProbesHealthEndpointGroups.class
  observation: 'Class constants liveness, livenessState, readiness, readinessState, createProbeGroups, getOrCreateProbeGroup: Boot creates group liveness containing only livenessState and group readiness containing only readinessState unless a group with that name is configured (none configured).'
  confidence: high
- id: LM-G-011
  subject: management.endpoint.health.probes.add-additional-paths
  binding: bound
  default_value: 'false'
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json and AvailabilityProbesHealthEndpointGroupsPostProcessor.class
  observation: Default false and unset; the /livez and /readyz main-port paths (class constants) are not added.
  confidence: high
- id: LM-G-012
  subject: management.health.livenessstate.enabled; management.health.readinessstate.enabled
  binding: bound
  default_value: 'false'
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json and AvailabilityProbesAutoConfiguration.class
  observation: Both default false and unset; AvailabilityProbesAutoConfiguration (ProbesCondition) declares livenessStateHealthIndicator and readinessStateHealthIndicator with ConditionalOnMissingBean, so the probe alias registers both state indicators.
  confidence: high
- id: LM-G-013
  subject: management.health.diskspace.enabled; management.health.ping.enabled; management.health.mongo.enabled; management.health.db.enabled; management.health.mail.enabled; management.health.ssl.enabled; management.health.defaults.enabled
  binding: bound
  default_value: true (each)
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: All default true; the repository sets only management.health.diskspace.enabled false at the bound path, so diskSpace is not registered and ping, mongo, db, mail, and ssl follow their conditions.
  confidence: high
- id: LM-G-014
  subject: MongoHealthContributorAutoConfiguration
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: MongoHealthContributorAutoConfiguration.class; AutoConfiguration.imports
  observation: Listed in AutoConfiguration.imports; class constants show ConditionalOnClass and ConditionalOnBean on MongoTemplate, ConditionalOnEnabledHealthIndicator mongo, ConditionalOnMissingBean mongoHealthIndicator and mongoHealthContributor, CompositeHealthContributorConfiguration over MongoTemplate beans, and createContributor(ConfigurableListableBeanFactory). The repository exclusion of MongoAutoConfiguration and MongoDataAutoConfiguration does not exclude it; with two MongoTemplate beans the contributor mongo is a composite keyed by the bean names.
  confidence: high
- id: LM-G-015
  subject: MongoHealthIndicator
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator/3.4.12/spring-boot-actuator-3.4.12.jar
  jar_source: MongoHealthIndicator.class
  observation: 'Class constants hello: and MongoTemplate: the indicator runs a hello command through each MongoTemplate on the calling request thread; its latency during an outage follows the client server-selection settings (env-supplied connection string).'
  confidence: high
- id: LM-G-016
  subject: MongoReactiveHealthContributorAutoConfiguration
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: MongoReactiveHealthContributorAutoConfiguration.class
  observation: Conditional on a ReactiveMongoTemplate bean; production source defines none and MongoReactiveDataAutoConfiguration is excluded, so no reactive Mongo indicator registers.
  confidence: high
- id: LM-G-017
  subject: DataSourceHealthContributorAutoConfiguration
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: DataSourceHealthContributorAutoConfiguration.class
  observation: Conditional on a DataSource bean; DataSourceHealthIndicator constants include isValid() and JdbcTemplate validation. Only simsDb2DataSource can satisfy the condition (EV-G-031), so the db indicator exists only when simsdb2.enabled is true.
  confidence: high
- id: LM-G-018
  subject: MailHealthContributorAutoConfiguration; MailSenderAutoConfiguration
  binding: not_applicable
  default_value: spring.mail.test-connection false
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar ; ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.4.12/spring-boot-autoconfigure-3.4.12.jar
  jar_source: MailHealthContributorAutoConfiguration.class; MailSenderAutoConfiguration$MailSenderCondition.class
  observation: Mail contributor is conditional on a JavaMailSenderImpl bean; MailSenderCondition matches on the spring.mail.host property (HostProperty) or JNDI name. MailHealthIndicator calls testConnection against the SMTP host. spring.mail.test-connection (startup check) defaults to false and is unset.
  confidence: high
- id: LM-G-019
  subject: PingHealthIndicator
  binding: not_applicable
  default_value: management.health.ping.enabled true
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: HealthContributorAutoConfiguration.class
  observation: pingHealthContributor registers ping, which always reports UP.
  confidence: high
- id: LM-G-020
  subject: Kafka health contributor
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar ; ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.5.4/spring-boot-actuator-autoconfigure-3.5.4.jar
  jar_source: AutoConfiguration.imports
  observation: No KafkaHealthContributorAutoConfiguration class exists in 3.4.12 or 3.5.4 and the imports list has only KafkaMetricsAutoConfiguration for Kafka; Boot provides no Kafka health indicator, and spring-kafka is not declared.
  confidence: high
- id: LM-G-021
  subject: server.shutdown
  binding: bound
  default_value: graceful
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.4.12/spring-boot-autoconfigure-3.4.12.jar ; ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.5.4/spring-boot-autoconfigure-3.5.4.jar
  jar_source: META-INF/spring-configuration-metadata.json (sourceType ServerProperties)
  observation: Default graceful in both bracketing versions (Shutdown enum GRACEFUL, IMMEDIATE); unset in the repository, so the effective value for 3.4.13 is graceful by this bracket.
  confidence: high
- id: LM-G-022
  subject: spring.lifecycle.timeout-per-shutdown-phase
  binding: bound
  default_value: 30s
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.4.12/spring-boot-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: Default 30s; unset in the repository.
  confidence: high
- id: LM-G-023
  subject: readiness withdrawal on context close
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot/3.4.12/spring-boot-3.4.12.jar
  jar_source: ServletWebServerApplicationContext.class
  observation: 'Class constants doClose, REFUSING_TRAFFIC, AvailabilityChangeEvent, and WebServerGracefulShutdownLifecycle: Boot publishes ReadinessState REFUSING_TRAFFIC when the servlet context closes, before lifecycle stop runs the graceful web server shutdown (ordering per Boot source and reference documentation).'
  confidence: medium
- id: LM-G-024
  subject: startup availability events
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot/3.4.12/spring-boot-3.4.12.jar
  jar_source: EventPublishingRunListener.class; SpringApplication.class
  observation: EventPublishingRunListener constants started with LivenessState CORRECT and ready with ReadinessState ACCEPTING_TRAFFIC; SpringApplication has callRunners, started, and ready, so ApplicationRunner beans complete before ACCEPTING_TRAFFIC is published. Before that event the readiness state reports REFUSING_TRAFFIC (ApplicationAvailability default).
  confidence: medium
- id: LM-G-025
  subject: spring.session.store-type; spring.session.timeout; spring.session.mongodb.collection-name
  binding: unbound; bound; bound
  default_value: none; none; sessions
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.4.12/spring-boot-autoconfigure-3.4.12.jar ; ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.5.4/spring-boot-autoconfigure-3.5.4.jar
  jar_source: META-INF/spring-configuration-metadata.json; MongoSessionConfiguration.class
  observation: spring.session.store-type has no metadata entry in 3.4.12 or 3.5.4; spring.session.timeout and spring.session.mongodb.collection-name are bound. MongoSessionConfiguration is ConditionalOnClass MongoIndexedSessionRepository and ConditionalOnBean MongoOperations, so the Mongo session repository activates from classpath and the user MongoTemplate beans.
  confidence: high
- id: LM-G-026
  subject: ManagementWebSecurityAutoConfiguration
  binding: not_applicable
  default_value: not_applicable
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: ManagementWebSecurityAutoConfiguration.class
  observation: Annotated ConditionalOnDefaultWebSecurity; the application declares its own SecurityFilterChain (EV-G-055), so the Boot management security chain backs off and the application chain governs /management/**.
  confidence: high
- id: LM-G-027
  subject: PrometheusMetricsExportAutoConfiguration
  binding: not_applicable
  default_value: management.prometheus.metrics.export.enabled true
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: PrometheusMetricsExportAutoConfiguration.class
  observation: Auto-configuration references io.micrometer.prometheusmetrics.PrometheusMeterRegistry; build.gradle declares no Prometheus registry (EV-G-009), so the prometheus entry in the exposure list has no backing endpoint (transitive classpath not resolved by this topic).
  confidence: medium
- id: LM-G-028
  subject: management.info.env.enabled
  binding: bound
  default_value: 'false'
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: Bound; the repository value true exposes info.* environment properties on the info endpoint.
  confidence: high
- id: LM-G-029
  subject: management.endpoint.health.access; management.endpoint.health.enabled
  binding: bound; deprecated
  default_value: unrestricted; true
  jar_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator/3.4.12/spring-boot-actuator-3.4.12.jar
  jar_source: META-INF/spring-configuration-metadata.json
  observation: management.endpoint.health.enabled is deprecated since 3.4.0 with replacement management.endpoint.health.access (default unrestricted); neither is set, so the health endpoint is available.
  confidence: high
```

```yaml
disabled_domain_presence_G:
  files:
  - source/Dockerfile
  - source/Actionsfile/* (15 environment files)
  - source/.github/workflows/* (5 files)
  - source/Scripts/deploy_status_check.sh
  probe_token_scan: no livenessProbe, readinessProbe, startupProbe, HEALTHCHECK, terminationGracePeriod, or preStop token in any of these files
  content_use: presence only (container_build, cicd_pipeline, deployment_configuration disabled)
```

### Health Probe Control Catalog for Step 2

65 health, probe, shutdown and traffic-eligibility controls located by topic G (43 in loadable standards plus 22 in other standards), annotated with `standard_load_status` from standard_resolution. Controls of not_activated or domain-disabled standards are listed for completeness and are not evaluated in Step 2.

```yaml
health_probe_controls_for_step2:
  catalog:
  - id: HC-G-001
    control_id: APP-AA-007
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 122
    definition: front_matter
    title: Critical regional dependency failure affects readiness
    aspect: readiness
    secondary_aspects:
    - dependency_health
    evidence_refs:
    - EV-G-018
    - EV-G-015
    - EV-G-024
    - EV-G-026
    - EV-G-031
    library_refs:
    - LM-G-010
    - LM-G-014
    note: Readiness group holds readinessState only; Mongo, mail, and db indicators sit in the aggregate only.
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-002
    control_id: APP-AA-008
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 135
    definition: front_matter
    title: Liveness excludes external dependencies
    aspect: liveness
    secondary_aspects: []
    evidence_refs:
    - EV-G-018
    - EV-G-015
    library_refs:
    - LM-G-010
    - LM-G-012
    note: Liveness group holds livenessState only.
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-003
    control_id: APP-AA-009
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 147
    definition: front_matter
    title: Health checks are bounded and representative
    aspect: dependency_health
    secondary_aspects:
    - health_exposure
    evidence_refs:
    - EV-G-016
    - EV-G-024
    - EV-G-026
    - EV-G-013
    - EV-G-031
    library_refs:
    - LM-G-015
    - LM-G-017
    - LM-G-018
    - LM-G-005
    note: No health timeout or caching configured; checks run on the request thread.
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-004
    control_id: APP-AA-013
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 198
    definition: front_matter
    title: Startup tolerates temporary dependency unavailability
    aspect: startup
    secondary_aspects:
    - dependency_health
    evidence_refs:
    - EV-G-025
    - EV-G-027
    - EV-G-028
    - EV-G-029
    - EV-G-030
    - EV-G-039
    library_refs:
    - LM-G-024
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-005
    control_id: APP-AA-017
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 249
    definition: front_matter
    title: Graceful shutdown and traffic draining are implemented
    aspect: graceful_shutdown
    secondary_aspects:
    - traffic_eligibility
    - readiness
    evidence_refs:
    - EV-G-019
    - EV-G-041
    - EV-G-040
    - EV-G-065
    library_refs:
    - LM-G-021
    - LM-G-022
    - LM-G-023
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-006
    control_id: APP-AA-018
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 261
    definition: front_matter
    title: Failure behavior is tested
    aspect: other
    secondary_aspects:
    - graceful_shutdown
    evidence_refs:
    - EV-G-010
    - EV-G-021
    library_refs: []
    note: Test-coverage control; no Java test classes exist.
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-007
    control_id: APP-DISC-002
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 286
    definition: front_matter
    title: Critical discovery state participates in readiness
    aspect: readiness
    secondary_aspects:
    - dependency_health
    evidence_refs: []
    library_refs: []
    note: This topic found no service-discovery client tied to health or readiness.
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-008
    control_id: APP-ACT-001
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 385
    definition: front_matter
    title: Actuator exposure is minimized
    aspect: health_exposure
    secondary_aspects: []
    evidence_refs:
    - EV-G-015
    - EV-G-017
    - EV-G-009
    library_refs:
    - LM-G-002
    - LM-G-027
    - LM-G-028
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-009
    control_id: APP-ACT-002
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 399
    definition: front_matter
    title: Sensitive Actuator endpoints are protected
    aspect: health_exposure
    secondary_aspects: []
    evidence_refs:
    - EV-G-055
    - EV-G-056
    - EV-G-015
    library_refs:
    - LM-G-026
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-010
    control_id: APP-ACT-003
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 411
    definition: front_matter
    title: Health details avoid sensitive disclosure
    aspect: health_exposure
    secondary_aspects: []
    evidence_refs:
    - EV-G-016
    - EV-G-018
    - EV-G-020
    library_refs:
    - LM-G-005
    - LM-G-006
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-011
    control_id: APP-HTTP-001
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 520
    definition: front_matter
    title: Blocking dependency and SDK calls are isolated
    aspect: dependency_health
    secondary_aspects:
    - other
    evidence_refs:
    - EV-G-056
    - EV-G-024
    - EV-G-026
    library_refs:
    - LM-G-015
    note: Health checks execute on servlet request threads.
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-012
    control_id: APP-HTTP-005
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 574
    definition: front_matter
    title: Shared global dependency failure does not drain all regions
    aspect: traffic_eligibility
    secondary_aspects:
    - readiness
    evidence_refs:
    - EV-G-018
    - EV-G-060
    - EV-G-061
    - EV-G-062
    library_refs:
    - LM-G-010
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-013
    control_id: APP-CACHE-005
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 768
    definition: front_matter
    title: Refresh and warm-up are protected during degradation
    aspect: startup
    secondary_aspects:
    - other
    evidence_refs:
    - EV-G-030
    - EV-G-047
    library_refs: []
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-014
    control_id: APP-HEALTH-001
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 792
    definition: front_matter
    title: Health contributor identifiers are verified
    aspect: readiness
    secondary_aspects:
    - dependency_health
    evidence_refs:
    - EV-G-018
    - EV-G-019
    library_refs:
    - LM-G-010
    - LM-G-014
    note: 'Registered contributor ids: ping, mongo (members meitemGoldenrecordMongoTemplate, meitemDevMongoTemplate), mail, livenessState, readinessState, db when DB2 is enabled; no health group keys exist.'
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-015
    control_id: APP-HEALTH-002
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 804
    definition: front_matter
    title: Health state updates after recovery
    aspect: dependency_health
    secondary_aspects: []
    evidence_refs:
    - EV-G-047
    - EV-G-044
    library_refs: []
    note: No cached or scheduled health state; Kafka catch-up flags are not surfaced to health.
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-016
    control_id: APP-OBS-002
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 1123
    definition: front_matter
    title: Business throughput and stuck work are observable
    aspect: other
    secondary_aspects: []
    evidence_refs:
    - EV-G-043
    - EV-G-047
    library_refs: []
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-017
    control_id: APP-PROC-001
    standard_id: springboot-aks-active-active-master
    file: grounding/master/springboot-aks-active-active-master.md
    line: 1165
    definition: front_matter
    title: Required companion processes participate in health and lifecycle
    aspect: other
    secondary_aspects:
    - graceful_shutdown
    evidence_refs:
    - EV-G-039
    - EV-G-040
    library_refs: []
    note: Kafka consumers run as in-process daemon threads; container process model is in a disabled domain (EG-G-003).
    standard_load_status: baseline_master
    step2_evaluation: evaluate
  - id: HC-G-018
    control_id: JVM-010
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 156
    definition: front_matter
    title: Thread and executor bounds
    aspect: graceful_shutdown
    secondary_aspects: []
    evidence_refs:
    - EV-G-049
    - EV-G-053
    - EV-G-040
    - EV-G-030
    library_refs: []
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-019
    control_id: JVM-014
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 214
    definition: front_matter
    title: Safepoints, JIT, and startup
    aspect: startup
    secondary_aspects: []
    evidence_refs:
    - EV-G-028
    - EV-G-029
    - EV-G-030
    - EV-G-039
    library_refs:
    - LM-G-024
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-020
    control_id: JVM-015
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 230
    definition: front_matter
    title: Graceful shutdown signal handling
    aspect: graceful_shutdown
    secondary_aspects: []
    evidence_refs:
    - EV-G-019
    library_refs:
    - LM-G-021
    note: Signal delivery depends on the container entrypoint (EG-G-003).
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-021
    control_id: JVM-016
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 245
    definition: front_matter
    title: Readiness withdrawal and request draining
    aspect: graceful_shutdown
    secondary_aspects:
    - readiness
    - traffic_eligibility
    evidence_refs:
    - EV-G-018
    - EV-G-019
    - EV-G-065
    library_refs:
    - LM-G-023
    - LM-G-021
    - LM-G-022
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-022
    control_id: JVM-017
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 262
    definition: front_matter
    title: Background work and messaging shutdown
    aspect: graceful_shutdown
    secondary_aspects: []
    evidence_refs:
    - EV-G-039
    - EV-G-041
    - EV-G-044
    - EV-G-045
    - EV-G-048
    library_refs: []
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-023
    control_id: JVM-018
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 278
    definition: front_matter
    title: Shutdown hooks and lifecycle ownership
    aspect: graceful_shutdown
    secondary_aspects: []
    evidence_refs:
    - EV-G-041
    library_refs: []
    note: Only one @PreDestroy hook exists in production source.
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-024
    control_id: JVM-019
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 294
    definition: front_matter
    title: Forced termination and recovery
    aspect: graceful_shutdown
    secondary_aspects: []
    evidence_refs:
    - EV-G-041
    - EV-G-048
    library_refs: []
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-025
    control_id: JVM-020
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 310
    definition: front_matter
    title: Runtime observability baseline
    aspect: other
    secondary_aspects: []
    evidence_refs:
    - EV-G-015
    - EV-G-009
    library_refs:
    - LM-G-027
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-026
    control_id: JVM-021
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 325
    definition: front_matter
    title: Resource limits and coordinated budgets
    aspect: graceful_shutdown
    secondary_aspects:
    - startup
    evidence_refs:
    - EV-G-019
    library_refs:
    - LM-G-022
    note: Probe and termination budgets are external (EG-G-001).
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-027
    control_id: JVM-022
    standard_id: jvm-runtime
    file: grounding/dependencies/jvm-runtime-resiliency.md
    line: 342
    definition: front_matter
    title: Validation requirements for runtime changes
    aspect: other
    secondary_aspects: []
    evidence_refs:
    - EV-G-010
    library_refs: []
    note: Test-coverage control.
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-028
    control_id: AKS-ISTIO-001
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 53
    definition: front_matter
    title: Readiness and liveness responsibilities are separated
    aspect: readiness
    secondary_aspects:
    - liveness
    evidence_refs:
    - EV-G-018
    - EV-G-015
    - EV-G-011
    library_refs:
    - LM-G-010
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-029
    control_id: AKS-ISTIO-002
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 68
    definition: front_matter
    title: Startup behavior is explicitly modeled
    aspect: startup
    secondary_aspects: []
    evidence_refs:
    - EV-G-028
    - EV-G-029
    - EV-G-030
    - EV-G-039
    library_refs:
    - LM-G-024
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-030
    control_id: AKS-ISTIO-003
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 82
    definition: front_matter
    title: Health checks represent the actual serving path
    aspect: dependency_health
    secondary_aspects: []
    evidence_refs:
    - EV-G-024
    - EV-G-026
    - EV-G-013
    - EV-G-058
    library_refs:
    - LM-G-014
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-031
    control_id: AKS-ISTIO-004
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 96
    definition: front_matter
    title: Required companion processes participate in health and lifecycle
    aspect: other
    secondary_aspects:
    - graceful_shutdown
    evidence_refs:
    - EV-G-039
    library_refs: []
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-032
    control_id: AKS-ISTIO-011
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 197
    definition: front_matter
    title: Sidecar startup and shutdown dependencies are validated
    aspect: graceful_shutdown
    secondary_aspects:
    - startup
    evidence_refs:
    - EV-G-066
    library_refs: []
    note: Sidecar participation is not established (EG-G-004).
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-033
    control_id: AKS-ISTIO-012
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 210
    definition: front_matter
    title: Graceful shutdown drains traffic and completes bounded in-flight work
    aspect: graceful_shutdown
    secondary_aspects:
    - traffic_eligibility
    evidence_refs:
    - EV-G-019
    - EV-G-041
    - EV-G-065
    library_refs:
    - LM-G-021
    - LM-G-023
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-034
    control_id: AKS-ISTIO-013
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 223
    definition: front_matter
    title: Regional identity and routing outcomes are observable
    aspect: other
    secondary_aspects: []
    evidence_refs:
    - EV-G-017
    library_refs: []
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-035
    control_id: AKS-ISTIO-014
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 237
    definition: front_matter
    title: Business throughput and stuck-work conditions are observable
    aspect: other
    secondary_aspects: []
    evidence_refs:
    - EV-G-047
    - EV-G-043
    library_refs: []
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-036
    control_id: AKS-ISTIO-018
    standard_id: aks-istio
    file: grounding/dependencies/springboot-aks-istio.md
    line: 295
    definition: front_matter
    title: Fault tests cover proxy, dependency, pod, and ownership transitions
    aspect: other
    secondary_aspects:
    - readiness
    evidence_refs:
    - EV-G-010
    library_refs: []
    note: Test-coverage control.
    standard_load_status: loaded_repository_verifiable_only
    step2_evaluation: evaluate_repository_verifiable_controls_only
  - id: HC-G-037
    control_id: MONGO-014
    standard_id: mongodb
    file: grounding/dependencies/springboot-mongodb.md
    line: 280
    definition: front_matter
    title: Critical MongoDB failure affects readiness but not liveness
    aspect: dependency_health
    secondary_aspects:
    - readiness
    - liveness
    evidence_refs:
    - EV-G-018
    - EV-G-024
    - EV-G-026
    - EV-G-012
    library_refs:
    - LM-G-014
    - LM-G-015
    - LM-G-010
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-038
    control_id: KAFKA-007
    standard_id: confluent-kafka
    file: grounding/dependencies/springboot-confluent-kafka.md
    line: 108
    definition: front_matter
    title: Critical client and processor state has scenario-aware readiness and telemetry behavior
    aspect: dependency_health
    secondary_aspects:
    - readiness
    evidence_refs:
    - EV-G-005
    - EV-G-039
    - EV-G-047
    - EV-G-044
    library_refs:
    - LM-G-020
    note: Scenario selection belongs to the Kafka topic.
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-039
    control_id: KAFKA-AA-004
    standard_id: confluent-kafka
    file: grounding/dependencies/springboot-confluent-kafka.md
    line: 231
    definition: front_matter
    title: Regional production and consumption remain locally autonomous
    aspect: dependency_health
    secondary_aspects:
    - readiness
    evidence_refs:
    - EV-G-018
    - EV-G-048
    library_refs:
    - LM-G-010
    note: Applies to the approved target scenario independent_regional_active_active.
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-040
    control_id: KAFKA-AS-008
    standard_id: confluent-kafka
    file: grounding/dependencies/springboot-confluent-kafka.md
    line: 391
    definition: front_matter
    title: Failback prevents reverse duplication and stale ownership
    aspect: other
    secondary_aspects:
    - readiness
    evidence_refs:
    - EV-G-018
    library_refs: []
    note: Active-standby scenario control; the approved context records active_standby only as the current source state.
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-041
    control_id: KAFKA-DI-011
    standard_id: confluent-kafka
    file: grounding/dependencies/springboot-confluent-kafka.md
    line: 1930
    definition: body
    title: Health and telemetry reflect processing rather than database state
    aspect: other
    secondary_aspects:
    - dependency_health
    evidence_refs:
    - EV-G-047
    library_refs: []
    note: Body-defined control for the database_independent_kafka scenario, which the approved context does not select.
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-042
    control_id: HTTP-002
    standard_id: http-client
    file: grounding/dependencies/springboot-http-client.md
    line: 48
    definition: front_matter
    title: Blocking work is isolated
    aspect: other
    secondary_aspects:
    - dependency_health
    evidence_refs:
    - EV-G-049
    - EV-G-053
    library_refs: []
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  - id: HC-G-043
    control_id: HTTP-009
    standard_id: http-client
    file: grounding/dependencies/springboot-http-client.md
    line: 153
    definition: front_matter
    title: Shared dependencies are not blindly added to readiness
    aspect: dependency_health
    secondary_aspects:
    - readiness
    - liveness
    evidence_refs:
    - EV-G-060
    - EV-G-061
    - EV-G-062
    - EV-G-018
    library_refs:
    - LM-G-010
    standard_load_status: loaded_full
    step2_evaluation: evaluate
  other_standard_health_controls:
  - id: HC-G-044
    control_id: GLB-001
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 59
    definition: front_matter
    title: Application exposes Spring Boot readiness and liveness endpoints
    aspect: readiness
    secondary_aspects:
    - liveness
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-045
    control_id: GLB-002
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 77
    definition: front_matter
    title: Critical dependency failure propagates to readiness after bounded retries
    aspect: readiness
    secondary_aspects:
    - dependency_health
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-046
    control_id: GLB-003
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 96
    definition: front_matter
    title: Liveness excludes external dependency health
    aspect: liveness
    secondary_aspects: []
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-047
    control_id: GLB-004
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 112
    definition: front_matter
    title: Health endpoint is fast, local, bounded, and representative
    aspect: dependency_health
    secondary_aspects: []
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-048
    control_id: GLB-007
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 166
    definition: front_matter
    title: Graceful shutdown removes readiness before terminating work
    aspect: graceful_shutdown
    secondary_aspects:
    - readiness
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-049
    control_id: GLB-008
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 184
    definition: front_matter
    title: Tests verify probe transitions, recovery, and regional traffic eligibility
    aspect: other
    secondary_aspects:
    - traffic_eligibility
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-050
    control_id: GLB-009
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 199
    definition: front_matter
    title: Startup behavior is explicit and bounded
    aspect: startup
    secondary_aspects: []
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-051
    control_id: GLB-011
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 239
    definition: front_matter
    title: Long-lived connections define drain and failover behavior
    aspect: graceful_shutdown
    secondary_aspects: []
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-052
    control_id: GLB-012
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 259
    definition: front_matter
    title: Management endpoints are exposed safely behind regional ingress
    aspect: health_exposure
    secondary_aspects: []
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-053
    control_id: GLB-017
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 361
    definition: front_matter
    title: Probe endpoints are stable, predictable, and orchestration-compatible
    aspect: health_exposure
    secondary_aspects:
    - traffic_eligibility
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-054
    control_id: GLB-018
    standard_id: appgateway-glb
    file: grounding/dependencies/springboot-appgateway-glb.md
    line: 380
    definition: front_matter
    title: Readiness transitions and traffic eligibility are observable
    aspect: traffic_eligibility
    secondary_aspects:
    - readiness
    load_note: Approved context scope out_of_scope for appgateway-glb
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-055
    control_id: APIM-007
    standard_id: apim
    file: grounding/dependencies/springboot-apim.md
    line: 151
    definition: front_matter
    title: Critical upstream loss affects readiness only when no degraded mode exists
    aspect: dependency_health
    secondary_aspects:
    - readiness
    load_note: Approved context scope out_of_scope for apim
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-056
    control_id: KV-006
    standard_id: keyvault
    file: grounding/dependencies/springboot-keyvault.md
    line: 93
    definition: front_matter
    title: Sustained Key Vault failure changes readiness for services that cannot operate safely
    aspect: dependency_health
    secondary_aspects:
    - readiness
    load_note: No Key Vault client found by this topic; activation decided by the governance topic
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-057
    control_id: KV-014
    standard_id: keyvault
    file: grounding/dependencies/springboot-keyvault.md
    line: 201
    definition: front_matter
    title: Key Vault readiness participation is topology-aware
    aspect: dependency_health
    secondary_aspects:
    - readiness
    - liveness
    load_note: No Key Vault client found by this topic; activation decided by the governance topic
    evidence_refs: []
    library_refs: []
    standard_load_status: not_activated
    step2_evaluation: not_evaluated (standard not activated)
  - id: HC-G-058
    control_id: K8S-DEPLOY-001
    standard_id: kubernetes-deployment-resiliency
    file: grounding/dependencies/kubernetes-deployment-resiliency.md
    line: 24
    definition: body
    title: Readiness probes represent serving eligibility
    aspect: readiness
    secondary_aspects:
    - traffic_eligibility
    load_note: deployment_configuration domain disabled
    evidence_refs: []
    library_refs: []
    standard_load_status: not_applicable_domain_disabled
    step2_evaluation: not_evaluated (assessment domain disabled)
  - id: HC-G-059
    control_id: K8S-DEPLOY-002
    standard_id: kubernetes-deployment-resiliency
    file: grounding/dependencies/kubernetes-deployment-resiliency.md
    line: 33
    definition: body
    title: Liveness probes exclude external dependency health
    aspect: liveness
    secondary_aspects: []
    load_note: deployment_configuration domain disabled
    evidence_refs: []
    library_refs: []
    standard_load_status: not_applicable_domain_disabled
    step2_evaluation: not_evaluated (assessment domain disabled)
  - id: HC-G-060
    control_id: K8S-DEPLOY-003
    standard_id: kubernetes-deployment-resiliency
    file: grounding/dependencies/kubernetes-deployment-resiliency.md
    line: 42
    definition: body
    title: Startup probes bound slow initialization without masking permanent failure
    aspect: startup
    secondary_aspects: []
    load_note: deployment_configuration domain disabled
    evidence_refs: []
    library_refs: []
    standard_load_status: not_applicable_domain_disabled
    step2_evaluation: not_evaluated (assessment domain disabled)
  - id: HC-G-061
    control_id: K8S-DEPLOY-004
    standard_id: kubernetes-deployment-resiliency
    file: grounding/dependencies/kubernetes-deployment-resiliency.md
    line: 51
    definition: body
    title: Termination permits readiness withdrawal and graceful drain
    aspect: graceful_shutdown
    secondary_aspects:
    - readiness
    load_note: deployment_configuration domain disabled
    evidence_refs: []
    library_refs: []
    standard_load_status: not_applicable_domain_disabled
    step2_evaluation: not_evaluated (assessment domain disabled)
  - id: HC-G-062
    control_id: HK-004
    standard_id: helm-kustomize-resiliency
    file: grounding/dependencies/helm-kustomize-resiliency.md
    line: 58
    definition: front_matter
    title: Values schemas validate safety-critical settings
    aspect: other
    secondary_aspects: []
    load_note: deployment_configuration domain disabled
    evidence_refs: []
    library_refs: []
    standard_load_status: not_applicable_domain_disabled
    step2_evaluation: not_evaluated (assessment domain disabled)
  - id: HC-G-063
    control_id: HK-005
    standard_id: helm-kustomize-resiliency
    file: grounding/dependencies/helm-kustomize-resiliency.md
    line: 72
    definition: front_matter
    title: Overlays do not remove required resiliency behavior
    aspect: other
    secondary_aspects: []
    load_note: deployment_configuration domain disabled
    evidence_refs: []
    library_refs: []
    standard_load_status: not_applicable_domain_disabled
    step2_evaluation: not_evaluated (assessment domain disabled)
  - id: HC-G-064
    control_id: HK-011
    standard_id: helm-kustomize-resiliency
    file: grounding/dependencies/helm-kustomize-resiliency.md
    line: 159
    definition: front_matter
    title: Rendered health probe semantics are complete and regionally consistent
    aspect: readiness
    secondary_aspects:
    - liveness
    - startup
    load_note: deployment_configuration domain disabled
    evidence_refs: []
    library_refs: []
    standard_load_status: not_applicable_domain_disabled
    step2_evaluation: not_evaluated (assessment domain disabled)
  - id: HC-G-065
    control_id: BUILD-008
    standard_id: container-build-resiliency
    file: grounding/dependencies/container-build-resiliency.md
    line: 87
    definition: body
    title: Health behavior is not duplicated incorrectly in the image
    aspect: other
    secondary_aspects: []
    load_note: container_build domain disabled
    evidence_refs: []
    library_refs: []
    standard_load_status: not_applicable_domain_disabled
    step2_evaluation: not_evaluated (assessment domain disabled)
```

```yaml
health_probe_controls_summary:
  source: topic G health_probe_controls_for_step2 counts plus composer load-status annotation from standard_resolution (K23)
  total: 65
  loadable_catalog_total: 43
  other_standards_total: 22
  topic_g_counts:
    loadable_catalog:
      total: 43
      by_standard:
        aks-istio: 9
        confluent-kafka: 4
        http-client: 2
        jvm-runtime: 10
        mongodb: 1
        springboot-aks-active-active-master: 17
      by_aspect:
        dependency_health: 8
        graceful_shutdown: 10
        health_exposure: 3
        liveness: 1
        other: 12
        readiness: 4
        startup: 4
        traffic_eligibility: 1
    other_standards:
      total: 22
      by_standard:
        apim: 1
        appgateway-glb: 11
        container-build-resiliency: 1
        helm-kustomize-resiliency: 3
        keyvault: 2
        kubernetes-deployment-resiliency: 4
      by_aspect:
        dependency_health: 4
        graceful_shutdown: 3
        health_exposure: 2
        liveness: 2
        other: 4
        readiness: 4
        startup: 2
        traffic_eligibility: 1
  by_standard:
    springboot-aks-active-active-master: 17
    jvm-runtime: 10
    aks-istio: 9
    mongodb: 1
    confluent-kafka: 4
    http-client: 2
    appgateway-glb: 11
    apim: 1
    keyvault: 2
    kubernetes-deployment-resiliency: 4
    helm-kustomize-resiliency: 3
    container-build-resiliency: 1
  by_aspect:
    readiness: 8
    liveness: 3
    dependency_health: 12
    startup: 6
    graceful_shutdown: 13
    other: 16
    health_exposure: 5
    traffic_eligibility: 2
  by_load_status:
    baseline_master: 17
    loaded_full: 17
    loaded_repository_verifiable_only: 9
    not_activated: 14
    not_applicable_domain_disabled: 8
  evaluated_in_step2: 43
  not_evaluated_in_step2: 22
```

### Inbound Path and Security

```yaml
inbound_server_configuration:
  servlet_container: embedded Tomcat via spring-boot-starter-web (EV-E-041)
  context_path: /msp-golden-record
  port: 8080
  tomcat_thread_connection_keys: not set in repository configuration
  server_shutdown_key: not set in repository configuration
  async_request_timeout_key: not set
  max_http_request_header_size_key: not set
  multipart_keys: not set
  async_return_types: none (no CompletableFuture, DeferredResult, Callable, SseEmitter, or StreamingResponseBody return types)
  exception_mapping: no @ControllerAdvice or @ExceptionHandler in source; 42 of 73 handlers catch Exception locally (38 put the exception message text in the 500 body, 4 return an empty 500 body); the other
    31 rely on Spring Boot default error handling
  request_filters:
  - SessionAuthenticationFilter (OncePerRequestFilter, every request, EV-E-023)
  - Spring Security filter chain (EV-E-022)
  - Spring Session repository filter (MongoDB store, EV-E-002; auto-configured, topic C)
  response_caching: '@EnableCaching with the default in-process cache; @Cacheable on four controller methods (grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths) caches ResponseEntity objects per instance
    with no TTL observed (EV-E-029)'
  server_rendered_views:
    template_files:
    - login.ftlh
    - golden-record-view.ftlh
    - golden-record-view.ftl
    - login.html
    view_handlers:
    - AuthenticationController.showLoginPage
    - AuthenticationController.handleLogin
    - GoldenItemRecordViewController.viewByUpc
    template_browser_calls:
      fetch_call_count: 54
      api_v1_path_mentions: 54
      note: frontend_application domain disabled; template JavaScript is counted only
  evidence_refs:
  - EV-E-001
  - EV-E-002
  - EV-E-022
  - EV-E-023
  - EV-E-029
```

```yaml
framework_provided_endpoints:
- id: FW-E-001
  paths: /msp-golden-record/management/{health,info,prometheus,metrics}
  source: Spring Boot Actuator exposure list in application.yml (topic G owns health detail)
  auth_requirement: permitAll (/management/**)
  evidence_refs:
  - EV-E-022
- id: FW-E-002
  paths: /msp-golden-record/v3/api-docs and /msp-golden-record/swagger-ui
  source: springdoc-openapi-starter-webmvc-ui 2.8.14 on the classpath with no springdoc keys (library default paths, not runtime-verified)
  auth_requirement: permitAll (anyRequest)
  evidence_refs:
  - EV-E-040
- id: FW-E-003
  paths: /msp-golden-record/error
  source: Spring Boot BasicErrorController (framework default)
  auth_requirement: permitAll (anyRequest)
  evidence_refs: []
```

```yaml
inbound_security_and_session:
  filter_chain:
    authenticated_paths:
    - /item-view
    - /item-view/**
    permit_all_paths:
    - /auth/**
    - /api/**
    - /management/**
    - /test
    - anyRequest
    csrf: disabled
    login_mechanism: custom form POST /auth/login handled by AuthenticationController (no Spring Security formLogin or httpBasic)
    unauthenticated_entry_point: redirect to the absolute path /msp-golden-record/auth/login
    forwarded_header_handling: none configured (no ForwardedHeaderFilter, no server.forward-headers-strategy)
    evidence_refs:
    - EV-E-022
  in_handler_authorization:
  - handler: AuthenticationController.handleSignup
    rule: session user present and role maintainer
    evidence_refs:
    - EV-E-103
  - handler: GoldenItemRecordViewController.updateAttributeByUpc
    rule: session user present and role admin or maintainer
    evidence_refs:
    - EV-E-130
  - handler: MspOdsAttributesController.updateOdsData
    rule: session role admin or maintainer, else 403
    evidence_refs:
    - EV-E-170
  unauthenticated_state_changing_api_handlers:
  - IN-E-008
  - IN-E-009
  - IN-E-021
  - IN-E-022
  - IN-E-023
  - IN-E-024
  - IN-E-025
  - IN-E-026
  - IN-E-027
  - IN-E-064
  - IN-E-071
  session:
    store: MongoDB via Spring Session (spring-session-data-mongodb; store-type mongodb; collection user_sessions)
    timeout: 30m
    per_request_dependency: SessionAuthenticationFilter calls getSession(false) on every request, so requests that carry a session cookie read the session record from MongoDB before the handler runs (framework
      behavior; session repository wiring owned by topic C)
    session_payload: UserProfile object (Serializable, includes the password field) plus username, fullName, role, and one-time message attributes
    evidence_refs:
    - EV-E-002
    - EV-E-023
    - EV-E-028
```

```yaml
security_config_B:
  security_filter_chain_beans: 1
  enable_web_security: true
  custom_filter: SessionAuthenticationFilter (OncePerRequestFilter, constructed with new, added before UsernamePasswordAuthenticationFilter); copies the session user attribute into a SessionAuthenticationToken with no authorities
  authorization_rules:
  - matcher: /item-view, /item-view/**
    rule: authenticated
  - matcher: /auth/**
    rule: permitAll
  - matcher: /api/**
    rule: permitAll
  - matcher: /management/**
    rule: permitAll
  - matcher: /test
    rule: permitAll
  - matcher: anyRequest
    rule: permitAll
  actuator_paths: management.endpoints.web.base-path is /management under servlet context /msp-golden-record, so actuator endpoints are at /msp-golden-record/management/* and fall under the /management/** permitAll rule; there is no /actuator/** matcher (default base path not in use)
  health_paths_permitted: true
  authentication_entry_point: redirect to /msp-golden-record/auth/login (absolute path with hard-coded context path)
  csrf: disabled
  http_basic: not configured
  form_login: not configured (custom controller login)
  session_management_customization: none
  security_headers_customization: none
  password_hashing: BCryptPasswordEncoder constructed in UserAuthenticationService
  in_memory_user_properties: spring.security.user.name and password from env placeholders with literal defaults (redacted); no login mechanism in the filter chain consumes them (UNC-B-008)
  test_endpoint: GET /test returns a constant string without authentication
  evidence_refs:
  - EV-B-062
  - EV-B-063
  - EV-B-064
  - EV-B-065
  - EV-B-066
  - EV-B-067
  - EV-B-070
  - EV-B-072
  - EV-B-029
  - EV-B-040
```

```yaml
session_config_B:
  store_declared: spring.session.store-type mongodb (no Boot 3.x binding)
  store_mechanism: spring-session-data-mongodb on the classpath with Boot SessionAutoConfiguration; no @EnableMongoHttpSession or SessionRepository bean in main code
  session_timeout: 30m (spring.session.timeout)
  servlet_session_timeout_default: 30m (server.servlet.session.timeout absent; framework default)
  collection_name: user_sessions
  mongo_operations_candidates: two MongoTemplate beans (meitemGoldenrecordMongoTemplate is @Primary; meitemDevMongoTemplate); the template used by the session repository is not verified by execution (UNC-B-002)
  cookie_configuration: none in repository (no server.servlet.session.cookie.* or CookieSerializer bean)
  session_attributes_written:
  - user (UserProfile, Serializable)
  - username
  - fullName
  - role
  - message
  session_creation: login handler writes attributes; the filter reads with getSession(false); logout invalidates
  local_example_override: application-local.yml.example sets spring.session.store-type none (example only)
  evidence_refs:
  - EV-B-028
  - EV-B-068
  - EV-B-069
  - EV-B-066
  - EV-B-071
  - EV-B-044
  - EV-B-106
```

```yaml
apim_appgateway_akamai_indicators:
  production_code_and_configuration:
    Ocp-Apim-Subscription-Key: absent
    azure-api.net: absent
    X-Forwarded-* handling: absent
    server.forward-headers-strategy: absent
    ForwardedHeaderFilter: absent
    Akamai or True-Client-IP headers: absent
    request or correlation ID headers: absent
    actuator/health/readiness or liveness literals: absent
    WebClient.Builder or RestClient.Builder or FeignClient: absent (RestClient.builder() static factory only)
    scan_basis: os.walk regex scan of every text file under source/ excluding build output
  documentation_only:
    OpenAPI server URLs: three documentation server entries (local, api.dev, api.prod hosts under /msp-golden-record); not used by any client (EV-E-040)
  test_only:
    subscription-key.authorized-users: key present in application-test.yml line 69-70 (another application template; not read by production code)
  disabled_domain_presence:
    ci_workflow_path_filter_apim: true
    apim_directory_under_source: false
    note: CI domain disabled; presence only (EV-E-054)
  context: apim and appgateway-glb are out_of_scope and not_expected in approved context (EV-E-057, EV-E-058)
  registry_signal_summary:
  - registry_id: http-client
    matched_signal: repository_pattern_evidence and production_code_evidence
    matched: RestClient construction and calls (spring-web)
    evidence_refs:
    - EV-E-010
    - EV-E-013
    - EV-E-017
  - registry_id: apim
    matched_signal: none
    matched: no Ocp-Apim-Subscription-Key, azure-api.net, WebClient.Builder, RestClient.Builder, or FeignClient in production files
    evidence_refs: []
  - registry_id: appgateway-glb
    matched_signal: none
    matched: no server.forward-headers-strategy, ForwardedHeaderFilter, X-Forwarded-For, or actuator readiness/liveness literal in production files; context not_expected
    evidence_refs:
    - EV-E-058
```

## State and Consistency

MongoDB (Atlas per approved context) is the declared authoritative store; the application uses two native MongoDB integrations. IBM DB2 is a conditional read-only source. No architecture conflict is recorded (K14).

### MongoDB Scope Bindings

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

### MongoDB Data Access and Consistency

```yaml
mongodb_repositories:
- repository: GoldenItemRecordRepository
  extends: MongoRepository<GoldenItemRecord, String>
  template: meitemGoldenrecordMongoTemplate (mongoTemplateRef)
  collection: gr_goldenitemrecord
  methods:
  - findByUpc
  - findByItemId
  - findAllByUpc
  - findAllByItemId
  - inherited save/findById/findAll/existsById/deleteById
  custom_queries: none (@Query absent)
  evidence_refs:
  - EV-C-001
  - EV-C-023
- repository: UserProfileRepository
  extends: MongoRepository<UserProfile, String>
  template: meitemGoldenrecordMongoTemplate (mongoTemplateRef)
  collection: userprofiles
  methods:
  - findByUsername
  custom_queries: none
  production_injection: none (UserAuthenticationService uses MongoTemplate)
  evidence_refs:
  - EV-C-024
  - EV-C-065
```

```yaml
mongodb_document_classes:
- class: GoldenItemRecord
  collection: gr_goldenitemrecord
  id: String @Id (ObjectId when generated)
  fields: upc, itemId, rawDocument (org.bson.Document)
  version_field: none
  index_annotations: none
  region_field: none
  evidence_refs:
  - EV-C-025
  - EV-C-026
  - EV-C-016
- class: UserProfile
  collection: userprofiles
  id: String @Id (ObjectId when generated)
  fields: username, password (BCrypt hash or legacy plain text), email, fullName, role, active
  serializable: yes (serialVersionUID 1L, stored in HTTP session)
  version_field: none
  index_annotations: none
  region_field: none
  evidence_refs:
  - EV-C-027
- class: GrStatsAudit
  collection: gr_stats_audit
  used_by_main_code: no (inserts use raw Document)
  evidence_refs:
  - EV-C-028
  - EV-C-040
- class: OdsStatsAudit
  collection: ods_stats_audit
  used_by_main_code: no (inserts use raw Document)
  evidence_refs:
  - EV-C-029
  - EV-C-081
- class: GoldenRecordStatisticsDoc
  collection: gr_goldenrecordStatistics
  used_by_main_code: read only
  evidence_refs:
  - EV-C-030
  - EV-C-083
- class: ItemOverview
  collection: itemOverview (MEITEM source)
  used_by_main_code: read only
  evidence_refs:
  - EV-C-031
  - EV-C-087
- class: ODSRecord
  collection: itemOverview (MEITEM source)
  used_by_main_code: read model
  evidence_refs:
  - EV-C-032
```

```yaml
collection_inventory:
  golden_record_database:
  - collection: gr_goldenitemrecord
    access: read and write
    writers_in_repo:
    - WS-C-001
    - WS-C-002
    - WS-C-003
    - WS-C-004
    - WS-C-005
    - WS-C-006
    other_writers: yes (metaData.goldenRecordUpdatedOn and metaData.lastUpdatedCategory are read but never set by this code)
    evidence_refs:
    - EV-C-025
    - EV-C-047
  - collection: gr_stats_audit
    access: insert only (plus create at startup)
    writers_in_repo:
    - WS-C-007
    - WS-C-012
    evidence_refs:
    - EV-C-009
    - EV-C-040
  - collection: ods_stats_audit
    access: insert only (plus create at startup)
    writers_in_repo:
    - WS-C-011
    - WS-C-013
    evidence_refs:
    - EV-C-010
    - EV-C-081
  - collection: userprofiles
    access: read and write
    writers_in_repo:
    - WS-C-008
    - WS-C-009
    evidence_refs:
    - EV-C-066
    - EV-C-067
  - collection: user_sessions
    access: read and write through Spring Session
    writers_in_repo:
    - WS-C-014
    evidence_refs:
    - EV-C-071
  - collection: gr_goldenrecordStatistics
    access: read only
    evidence_refs:
    - EV-C-083
  - collection: gr_attributeMapping
    access: read only (once at startup)
    evidence_refs:
    - EV-C-085
    - EV-C-086
  - collection: gr_legacyEG_comparison
    access: read only
    evidence_refs:
    - EV-C-084
  - collection: caller-supplied golden record collection
    access: read only (smic-groups, unique attribute endpoints)
    evidence_refs:
    - EV-C-053
    - EV-C-054
  meitem_source_database:
  - collection: itemOverview and itemoverview (both name variants)
    access: read
    evidence_refs:
    - EV-C-031
    - EV-C-088
    - EV-C-089
    - EV-C-091
  - collection: maintain_audit (with $lookup into itemoverview)
    access: read
    evidence_refs:
    - EV-C-090
  - collection: itemoverview_extended (with $lookup into egattributesourceinfo, sellingattributes, healthclaimsmasterdata, healthclaimmasterranking)
    access: read
    evidence_refs:
    - EV-C-096
  - collection: mapped ODS collections (gr_attributeMapping SourceCollection values plus itemoverview, three name variants each)
    access: read
    evidence_refs:
    - EV-C-093
    - EV-C-094
  - collection: caller-supplied collection (search, collection list, sample fields, ODS update, combined ODS lookups)
    access: read and write (WS-C-010)
    evidence_refs:
    - EV-C-055
    - EV-C-076
    - EV-C-077
    - EV-C-079
    - EV-C-097
```

```yaml
data_access_catalog:
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", line: 144, method: ensureGrStatsAuditCollection, template: mongoTemplate, access: template, database: golden_record, operation: collectionExists, rw: read, collections: [gr_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", line: 145, method: ensureGrStatsAuditCollection, template: mongoTemplate, access: template, database: golden_record, operation: createCollection, rw: write, collections: [gr_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", line: 160, method: ensureOdsStatsAuditCollection, template: mongoTemplate, access: template, database: golden_record, operation: collectionExists, rw: read, collections: [ods_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", line: 161, method: ensureOdsStatsAuditCollection, template: mongoTemplate, access: template, database: golden_record, operation: createCollection, rw: write, collections: [ods_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 166, method: getSmicGroups, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 369, method: getUniqueMspGoldenRecordAttributesByGroupCategory, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 520, method: findOneInOdsCollection, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 527, method: findOneInOdsCollection, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 535, method: findOneInOdsCollection, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", line: 32, method: listCollections, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: getCollectionNames, rw: read, collections: [database_metadata]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", line: 37, method: listCollections, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: getDb, rw: read, collections: [database_metadata]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", line: 45, method: getSampleFields, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: getCollection, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", line: 46, method: getSampleFields, template: coll, access: driver_collection, database: meitem_source, operation: find, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 92, method: searchMspOdsData, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 122, method: getAvailableCollections, template: mongoTemplate, access: template, database: meitem_source, operation: getCollectionNames, rw: read, collections: [database_metadata]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 214, method: updateOdsData, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 243, method: updateOdsData, template: mongoTemplate, access: template, database: meitem_source, operation: updateFirst, rw: write, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 329, method: recordOdsAuditEntry, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: getCollection.insertOne, rw: write, collections: [ods_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java", line: 69, method: loadMappingsFromMongo, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: findAll, rw: read, collections: [gr_attributeMapping]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DataCompareService.java", line: 38, method: findNutritionInfoComparisonForUpcs, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_legacyEG_comparison]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java", line: 68, method: findDivisionExpansions, template: simsJdbcTemplate, access: jdbc, database: sims_db2, operation: queryForList, rw: read, collections: [SQLDAT3 tables]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 62, method: findByUpc, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 75, method: findByItemId, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 84, method: findAllByUpc, template: repository, access: repository, database: golden_record, operation: findAllByUpc, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 92, method: findAllByItemId, template: repository, access: repository, database: golden_record, operation: findAllByItemId, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 100, method: findById, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 108, method: getAllRecords, template: repository, access: repository, database: golden_record, operation: findAll, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 116, method: saveRecord, template: repository, access: repository, database: golden_record, operation: save, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 125, method: updateRecordAttribute, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 138, method: updateRecordAttribute, template: mongoTemplate, access: template, database: golden_record, operation: updateFirst, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 141, method: updateRecordAttribute, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 154, method: updateRecordAttributes, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 161, method: updateRecordAttributes, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 178, method: updateRecordAttributes, template: mongoTemplate, access: template, database: golden_record, operation: updateFirst, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 180, method: updateRecordAttributes, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 213, method: updateRecordAttributeByUpc, template: mongoTemplate, access: template, database: golden_record, operation: updateFirst, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 246, method: recordAuditEntry, template: mongoTemplate, access: template, database: golden_record, operation: getCollection.insertOne, rw: write, collections: [gr_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 281, method: updateRecordAttributeByItemId, template: mongoTemplate, access: template, database: golden_record, operation: updateFirst, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 321, method: findLastUpdatedCategoryStats, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 382, method: findNutritionFactsStats, template: mongoTemplate, access: template, database: golden_record, operation: count, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 402, method: findNutritionFactsStats, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 484, method: findNutritionFactsCategoryStats, template: mongoTemplate, access: template, database: golden_record, operation: count, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 548, method: aggregateMissingNutritionFactsByCategory, template: mongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 634, method: findHealthClaimsStats, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 800, method: getHealthClaimsGroupCodes, template: mongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 846, method: getHealthClaimsSources, template: mongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 944, method: getHealthClaimsBatch, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1084, method: getHealthClaimsEstimatedCount, template: mongoTemplate, access: template, database: golden_record, operation: getCollection.estimatedDocumentCount, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1094, method: getHealthClaimsEstimatedCount, template: mongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1120, method: computeAndCacheCount, template: mongoTemplate, access: template, database: golden_record, operation: count, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1181, method: deleteRecord, template: repository, access: repository, database: golden_record, operation: existsById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1182, method: deleteRecord, template: repository, access: repository, database: golden_record, operation: deleteById, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenRecordStatisticsService.java", line: 30, method: getLatestStats, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [gr_goldenrecordStatistics]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenRecordStatisticsService.java", line: 47, method: getRawStats, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [gr_goldenrecordStatistics]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 77, method: findAll, template: mongoTemplate, access: template, database: meitem_source, operation: findAll, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 79, method: findAll, template: mongoTemplate, access: template, database: meitem_source, operation: findAll, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 86, method: count, template: mongoTemplate, access: template, database: meitem_source, operation: count, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 88, method: count, template: mongoTemplate, access: template, database: meitem_source, operation: count, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 113, method: countByOriginatorSource, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 155, method: countByNavigationType, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 198, method: countByInitiatorPersona, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 265, method: findSimsNewItemStats, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 324, method: findSimsNewItemStatsSummary, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 406, method: findSimsNewItemStatsPaged, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 479, method: findMspNewItemStats, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 547, method: findMspNewItemStatsSummary, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 645, method: findMspNewItemStatsPaged, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 732, method: findNewItemCreations, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [maintain_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 798, method: findNewItemCreationSummary, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [maintain_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 876, method: findNewItemCreationsPaged, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [maintain_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 938, method: countAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: count, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 939, method: countAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: count, rw: read, collections: [itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 944, method: findOneAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 946, method: findOneAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java", line: 761, method: enrichItemsWithGoldenDb, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 113, method: findOneInCollection, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [mapped_ods_collections]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 117, method: findOneInCollection, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [mapped_ods_collections]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 122, method: findOneInCollection, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [mapped_ods_collections]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 128, method: findOneInCollection, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [mapped_ods_collections]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 203, method: findOneAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 206, method: findOneAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java", line: 63, method: findHealthClaims, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemoverview_extended]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 35, method: authenticate, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 44, method: authenticate, template: mongoTemplate, access: template, database: golden_record, operation: save, rw: write, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 67, method: findUserByUsername, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 94, method: registerUser, template: mongoTemplate, access: template, database: golden_record, operation: exists, rw: read, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 99, method: registerUser, template: mongoTemplate, access: template, database: golden_record, operation: exists, rw: read, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 115, method: registerUser, template: mongoTemplate, access: template, database: golden_record, operation: save, rw: write, collections: [userprofiles]}
```

```yaml
data_access_cross_references:
- evidence_ref: EV-D-030
  same_site_as: EV-C-099
  note: Kafka item enrichment read-only find on gr_goldenitemrecord; owned by the topic C catalog (K22, RCN-011)
```

```yaml
mongodb_write_site_catalog:
- id: WS-C-001
  operation: repository.save (insert when id null, otherwise full-document replace by _id with upsert semantics)
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - POST /msp-golden-record/api/v1/golden-records (createRecord)
  - PUT /msp-golden-record/api/v1/golden-records/{id} (updateRecord, after findById)
  id_strategy: generated ObjectId when the request omits id; caller-supplied id otherwise (public setter)
  idempotency_facts: a repeated POST without id creates another document; no unique index on upc or itemId is declared in code and finders expect duplicates
  conflict_handling: none (no @Version, PUT replaces the whole document read earlier by another request)
  transaction: none
  audit: no audit entry for POST or PUT
  concurrent_writer_facts: other systems also write this collection (metaData fields); a PUT replaces fields written by them since the read
  mapping_note: GoldenItemRecord maps rawDocument as a stored field (UNC-C-003)
  evidence_refs:
  - EV-C-025
  - EV-C-026
  - EV-C-036
  - EV-C-056
  - EV-C-057
- id: WS-C-002
  operation: updateFirst $set one attribute by _id
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - PATCH /api/v1/golden-records/{id}/attribute
  id_strategy: existing _id (ObjectId or string)
  idempotency_facts: $set of the same value is repeat-safe; the audit insert that follows is not
  conflict_handling: path-exists check on a separate prior read; no prior-value condition
  transaction: none
  audit: WS-C-007 after the update
  concurrent_writer_facts: last writer wins per field
  evidence_refs:
  - EV-C-037
  - EV-C-043
  - EV-C-058
- id: WS-C-003
  operation: updateFirst with several $set by _id
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - PATCH /api/v1/golden-records/{id}/attributes
  id_strategy: existing _id
  idempotency_facts: $set repeat-safe; one audit insert per attribute follows
  conflict_handling: path checks on a prior read; no prior-value condition
  transaction: none
  audit: WS-C-007 per attribute in a loop
  concurrent_writer_facts: last writer wins per field
  evidence_refs:
  - EV-C-038
  - EV-C-059
- id: WS-C-004
  operation: updateFirst $set by the _id of the newest document for a UPC (adds the path when absent)
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - PATCH /api/v1/golden-records/upc/{upc}/attribute
  - POST /item-view/update (FreeMarker UI, admin or maintainer)
  id_strategy: _id resolved by findByUpc (sort metaData.goldenRecordUpdatedOn DESC, limit 1)
  idempotency_facts: $set repeat-safe; audit insert follows
  conflict_handling: none beyond the prior read; target _id chosen from a read that can change if another writer inserts a newer document for the UPC
  transaction: none
  audit: WS-C-007
  cache_interaction: grByUpc and combinedByUpc cache entries are not evicted after the update
  evidence_refs:
  - EV-C-034
  - EV-C-039
  - EV-C-049
  - EV-C-060
  - EV-C-064
- id: WS-C-005
  operation: updateFirst $set by the _id of the newest document for an itemId
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - PATCH /api/v1/golden-records/item/{itemId}/attribute
  id_strategy: _id resolved by findByItemId
  idempotency_facts: $set repeat-safe; audit insert follows
  conflict_handling: path-exists check on prior read
  transaction: none
  audit: WS-C-007
  evidence_refs:
  - EV-C-035
  - EV-C-041
  - EV-C-061
- id: WS-C-006
  operation: repository.existsById then deleteById
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - DELETE /api/v1/golden-records/{id}
  id_strategy: existing _id
  idempotency_facts: a repeated delete returns 404 (existsById false)
  conflict_handling: none
  transaction: none
  audit: none
  evidence_refs:
  - EV-C-042
  - EV-C-062
- id: WS-C-007
  operation: getCollection('gr_stats_audit').insertOne(raw Document)
  database: golden_record
  collection: gr_stats_audit
  entry_points:
  - after WS-C-002, WS-C-003, WS-C-004, WS-C-005
  id_strategy: driver-generated ObjectId per insert
  idempotency_facts: no business operation identity; a client retry of the HTTP request after a lost response writes another audit row
  conflict_handling: not applicable (append only)
  transaction: none; separate from the attribute update
  error_handling: exception logged at WARN and swallowed; the HTTP response still reports success
  fields: upc, itemId, attributePath, previousValue, updatedValue, updatedBy, updatedRole, updatedAt, source
  evidence_refs:
  - EV-C-040
  - EV-C-058
  - EV-C-059
  - EV-C-064
- id: WS-C-008
  operation: mongoTemplate.save(user, 'userprofiles') full replace after a legacy plain-text password match
  database: golden_record
  collection: userprofiles
  entry_points:
  - POST /auth/login
  id_strategy: existing _id
  idempotency_facts: repeat-safe after the first upgrade (hash no longer equals the raw password)
  conflict_handling: none (full replace of the document read in the same call)
  transaction: none
  error_handling: errors logged; login returns failure
  evidence_refs:
  - EV-C-066
  - EV-C-068
- id: WS-C-009
  operation: exists(username), exists(email), then save(new UserProfile)
  database: golden_record
  collection: userprofiles
  entry_points:
  - POST /auth/signup (maintainer session)
  id_strategy: generated ObjectId
  idempotency_facts: a repeated signup is rejected by the exists checks when the first insert is visible
  conflict_handling: uniqueness of username and email relies on two reads before the insert; no unique index is declared in code (index token scan 0)
  transaction: none
  concurrent_writer_facts: two concurrent signups for the same username can both pass the exists reads
  evidence_refs:
  - EV-C-067
  - EV-C-069
- id: WS-C-010
  operation: findOne then updateFirst $set on a caller-supplied collection
  database: meitem_source
  collection: caller-supplied MEITEM source collection
  entry_points:
  - POST /api/v1/ods-attributes/update and /api/v1/msp-ods/update (admin or maintainer session)
  id_strategy: first document matching an $or of exact and case-insensitive regex criteria on upc, itemId, itemID, _id, id
  idempotency_facts: a repeat with the same values matches but modifies nothing and returns HTTP 500 (getModifiedCount check)
  conflict_handling: none; _id, itemLifecycleStatus, updateInfo, auditInfo keys are stripped from the update map
  transaction: none; the audit (WS-C-011) is written to another database with another client
  ownership_fact: the MEITEM source database is read by this application for ODS data and is populated by other systems
  evidence_refs:
  - EV-C-075
  - EV-C-078
  - EV-C-079
  - EV-C-080
- id: WS-C-011
  operation: getCollection('ods_stats_audit').insertOne(raw Document) per updated field
  database: golden_record
  collection: ods_stats_audit
  entry_points:
  - after a modifying WS-C-010
  id_strategy: driver-generated ObjectId
  idempotency_facts: no operation identity
  transaction: none (cross-database relative to WS-C-010)
  error_handling: exception logged at ERROR and swallowed
  evidence_refs:
  - EV-C-081
- id: WS-C-012
  operation: collectionExists then createCollection('gr_stats_audit')
  database: golden_record
  collection: gr_stats_audit
  entry_points:
  - ApplicationRunner at startup on every instance
  idempotency_facts: check-then-create; a concurrent create by another instance raises an error that is logged at WARN and swallowed
  evidence_refs:
  - EV-C-009
- id: WS-C-013
  operation: collectionExists then createCollection('ods_stats_audit')
  database: golden_record
  collection: ods_stats_audit
  entry_points:
  - ApplicationRunner at startup on every instance
  idempotency_facts: same check-then-create pattern as WS-C-012
  evidence_refs:
  - EV-C-010
- id: WS-C-014
  operation: Spring Session MongoIndexedSessionRepository saves, updates and deletes session documents
  database: golden_record (expected, UNC-C-002)
  collection: user_sessions
  entry_points:
  - POST /auth/login (setAttribute user, username, fullName, role)
  - POST /auth/signup and UI flows (message attribute)
  - GET /auth/logout (invalidate)
  - session last-access updates on requests with a session
  id_strategy: session id generated by Spring Session
  conflict_handling: framework default (no application-level control)
  transaction: none
  evidence_refs:
  - EV-C-068
  - EV-C-069
  - EV-C-070
  - EV-C-071
  - EV-C-072
```

```yaml
transactions_and_concurrency:
  transactions:
    mongo_transaction_manager: none
    transactional_annotations: 0
    client_sessions: 0
    db2_transaction_manager: none (DataSourceTransactionManagerAutoConfiguration excluded, EV-C-001)
    multi_write_sequences_without_transaction:
    - WS-C-002..WS-C-005 followed by WS-C-007
    - WS-C-010 (MEITEM source) followed by WS-C-011 (golden record database)
  optimistic_concurrency:
    version_fields: 0
    conditional_updates_on_prior_value: 0
    pattern: read, check, then updateFirst or save in separate operations
  uniqueness:
    index_declarations_in_code: 0
    unique_rules_enforced_in_code: userprofiles username and email by exists() reads (WS-C-009)
    duplicates_expected_by_code: gr_goldenitemrecord per UPC and itemId (finders sort and take the newest)
  identity:
    golden_record_id: ObjectId _id generated on insert or supplied by caller
    audit_ids: driver-generated ObjectId
    operation_or_event_id_fields: 0
    duplicate_key_handling: 0
  retry:
    application_retry: 0
    driver_retry_writes_default: true
    driver_retry_reads_default: true
  read_after_write:
  - PATCH flows re-read the record by _id, UPC or itemId right after updateFirst (EV-C-037, EV-C-039, EV-C-041); read preference is the driver default primary
  - GET /upc/{upc}, /combined/upc/{upc} and /ods/upc/{upc} responses are cached per instance without eviction, so a later GET on any instance can return the pre-update value (EV-C-049, EV-C-050, EV-C-051)
  parallel_data_access: ODSRecordService creates a ForkJoinPool (up to 8 threads) per request for parallel ODS reads (EV-C-093); HealthClaimsComparisonService uses a fixed 8-thread pool (EV-C-100)
```

```yaml
spring_session_store:
  dependency: org.springframework.session:spring-session-data-mongodb (BOM spring-session 3.4.6)
  activation: Boot SessionAutoConfiguration -> MongoSessionConfiguration (@ConditionalOnClass MongoIndexedSessionRepository, @ConditionalOnBean MongoOperations); no @EnableMongoHttpSession in code (scan 0)
  store_type_key: spring.session.store-type mongodb is present but unbound in Boot 3.4 (no effect)
  collection: user_sessions
  timeout: 30m (spring.session.timeout)
  mongo_operations_bean: expected meitemGoldenrecordMongoTemplate (@Primary among two MongoOperations beans); not verified from spring-session bytecode (UNC-C-002)
  serializer: no AbstractMongoSessionConverter bean in code, so the framework default converter applies (JDK serialization in Spring Session MongoDB; jar not cached, EG-C-007)
  session_attributes:
  - name: user
    type: UserProfile (Serializable; includes the password hash, role and active flag)
    set_by: AuthenticationController.handleLogin
  - name: username
    type: String
    set_by: handleLogin
  - name: fullName
    type: String
    set_by: handleLogin
  - name: role
    type: String
    set_by: handleLogin
  - name: message
    type: String
    set_by: handleSignup and UI flows
  readers:
  - SessionAuthenticationFilter on every request with an existing session
  - role checks in AuthenticationController, GoldenItemRecordViewController, MspOdsAttributesController
  - audit user resolution in GoldenItemRecordController
  multi_instance_fact: sessions are stored in the shared golden record database, so any instance can read a session created by another; session documents carry no region field
  evidence_refs:
  - EV-C-017
  - EV-C-027
  - EV-C-063
  - EV-C-068
  - EV-C-069
  - EV-C-070
  - EV-C-071
  - EV-C-072
  - EV-C-073
  - EV-C-074
  - EV-C-082
```

```yaml
atlas_global_cluster_relevant_fields:
  owning_region_or_region_or_zone_tokens_in_main_code: 0
  shard_key_fields_in_documents: none declared (no owningRegion field in GoldenItemRecord, UserProfile or audit documents)
  record_identifier_fields:
    gr_goldenitemrecord: _id, upc, itemId
    gr_stats_audit: upc, itemId
    ods_stats_audit: upc, itemId, collection
    userprofiles: _id, username, email
    user_sessions: session id
  global_uniqueness_mechanisms: none in code (no unique index declarations; userprofiles uses exists() reads)
  write_concern: not set; driver 5.2.1 default (server default write concern)
  read_preference: not set; driver default primary
  read_concern: not set; server default
  causal_consistency_sessions: 0
  read_your_writes_patterns: write then immediate re-read by _id/UPC/itemId on the same client (WS-C-002..WS-C-005)
  server_selection_timeout: driver default 30000 ms (not set)
  operation_identity_or_dedup_fields: 0
  processing_receipt_collection: absent
  cross_zone_lookups_by_secondary_identifier: 'yes: findByUpc and findByItemId read without a region filter (EV-C-034, EV-C-035)'
  multi_database_note: the example profile places the two databases on two different cluster hosts (EV-C-111); whether both belong to the approved Global Cluster target is unresolved (EG-C-009)
  evidence_refs:
  - EV-C-002
  - EV-C-006
  - EV-C-025
  - EV-C-027
  - EV-C-034
  - EV-C-035
  - EV-C-111
```

```yaml
authoritative_state_facts:
  approved_context_declaration: authoritative_state.dependency mongodb, role authoritative_business_state (source active_standby, target active_active)
  state_written_by_this_application:
  - collection: gr_goldenitemrecord
    nature: shared golden record documents; this app creates, replaces, edits attributes and deletes through REST and UI
    write_sites:
    - WS-C-001
    - WS-C-002
    - WS-C-003
    - WS-C-004
    - WS-C-005
    - WS-C-006
  - collection: userprofiles
    nature: application user accounts and roles
    write_sites:
    - WS-C-008
    - WS-C-009
  - collection: gr_stats_audit and ods_stats_audit
    nature: edit audit trails
    write_sites:
    - WS-C-007
    - WS-C-011
    - WS-C-012
    - WS-C-013
  - collection: user_sessions
    nature: HTTP session state
    write_sites:
    - WS-C-014
  - collection: caller-supplied MEITEM source collections
    nature: ODS documents of the MEITEM source database
    write_sites:
    - WS-C-010
  state_read_from_other_writers:
  - 'gr_goldenitemrecord metaData.goldenRecordUpdatedOn and metaData.lastUpdatedCategory (set-scan in main code: 0)'
  - gr_goldenrecordStatistics, gr_attributeMapping, gr_legacyEG_comparison (read only)
  - MEITEM source itemOverview/itemoverview, maintain_audit, itemoverview_extended and mapped ODS collections
  - SIMS DB2 SQLDAT3 tables (optional, read only)
  kafka_path_data_writes: none (the Kafka consumer path only reads gr_goldenitemrecord for enrichment, EV-C-099)
  evidence_refs:
  - EV-C-036
  - EV-C-047
  - EV-C-067
  - EV-C-079
  - EV-C-083
  - EV-C-086
  - EV-C-099
```

```yaml
context_match_observations:
- id: CMO-C-001
  context_statement: uses two MongoDB Atlas databases (golden record and MEITEM source)
  repository_fact: two clients with separate environment variable sets (MDB-INT-001, MDB-INT-002); Atlas identity is not visible in production configuration
  observation: consistent for two databases; provider identity relies on approved context
  evidence_refs:
  - EV-C-003
  - EV-C-005
  - EV-C-012
  - EV-C-013
- id: CMO-C-002
  context_statement: saves golden item records and user profiles
  repository_fact: WS-C-001..WS-C-009
  observation: consistent
  evidence_refs:
  - EV-C-036
  - EV-C-067
- id: CMO-C-003
  context_statement: stores HTTP sessions in MongoDB
  repository_fact: spring-session-data-mongodb with collection user_sessions and timeout 30m; auto-configuration conditions hold
  observation: consistent
  evidence_refs:
  - EV-C-017
  - EV-C-071
- id: CMO-C-004
  context_statement: optionally queries IBM DB2 (SIMS)
  repository_fact: conditional datasource (default disabled) and one read-only SELECT; zero DB2 writes
  observation: consistent with the description
  evidence_refs:
  - EV-C-101
  - EV-C-104
  - EV-C-105
- id: CMO-C-005
  context_statement: description lists golden item records and user profiles as saved data
  repository_fact: the application also updates caller-selected MEITEM source collections (WS-C-010), deletes and replaces golden records, and inserts audit rows
  observation: repository writes not named in the context description; composer decides whether this is a dependency_relationship observation or an architecture conflict
  evidence_refs:
  - EV-C-079
  - EV-C-062
  - EV-C-040
- id: CMO-C-006
  context_statement: authoritative_state mongodb (authoritative_business_state)
  repository_fact: golden record metadata is written by other systems; app-owned state is user accounts, audits, sessions and manual attribute edits
  observation: consistent with MongoDB as the state store; ownership of gr_goldenitemrecord is shared
  evidence_refs:
  - EV-C-047
  - EV-C-099
- id: CMO-C-007
  context_statement: dependency_expectations list no DB2 key
  repository_fact: IBM DB2 JCC driver and a conditional production client exist; the registry has no DB2 entry
  observation: dependency_standard_gaps candidate ibm-db2 with gap_reason entry_missing
  evidence_refs:
  - EV-C-020
  - EV-C-101
```

### Architecture Conflicts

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

### Kafka Scenario Inputs

```yaml
kafka_scenario_inputs:
  confluent_kafka:
    used_by_production_code: true
    interaction_types:
    - consumer
    - admin
    evidence:
    - EV-D-002
    - EV-D-005
    - EV-D-011
    - EV-D-013
    - EV-D-018
    - EV-D-028
  application_database:
    used_by_production_code: true
    evidence_basis:
    - EV-C-002
    - EV-C-003
    - EV-C-023
    - EV-C-036
    - EV-C-040
    - EV-C-067
    - EV-D-030
    kafka_path_note: MongoDB use is inventoried by the data topic; on the Kafka path only a read-only Golden Record find occurs on HTTP requests
    kafka_path_database_writes: none (EV-C-099)
  azure_sql:
    used_by_production_code: false
    role: not_applicable
    evidence: []
    scan_basis: 'jdbc:sqlserver, mssql-jdbc, database.windows.net, SQLServerDataSource: 0 hits; spring.datasource.url key: 0 hits'
  cosmos_db:
    used_by_production_code: false
    api: unknown
    throughput_model: unknown
    throughput_model_resolution_ref: cosmos_mongodb_variant_resolution_status
    role: not_applicable
    multi_region_write_evidence:
      status: not_applicable
      indicators: []
    evidence: []
    scan_basis: 'cosmos.azure.com, documents.azure.com, mongocluster.cosmos, 10255, azure-cosmos, CosmosClient, retrywrites=false, cosmos: 0 hits'
  other_databases:
  - dependency: ibm-db2
    used_by_production_code: true
    enablement: conditional on simsdb2.enabled (default false)
    observed_role: read-only reporting source (division expansion query)
    role_classification: optional
    evidence:
    - EV-C-101
    - EV-C-104
    - EV-C-105
    - EV-C-106
  mongodb_atlas:
    used_by_production_code: true
    provider_evidence:
    - approved context dependency_variants.mongodb source and target provider atlas (context, not repository)
    - non-production *.mongodb.net hosts and Atlas replica-set naming (EV-C-111, EV-C-114, EV-C-115)
    - production URI builder with native detect patterns (EV-C-006, EV-C-008)
    source_deployment_model: replica_set
    target_deployment_model: global_cluster
    deployment_model_source: approved application context
    contract_policy: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
    scope_binding_refs:
    - MDB-INT-001
    - MDB-INT-002
    contract_validation: consistent
    contract_validation_basis: tools/validate_atlas_kafka_scenario.py exit 0, resolution_status consistent (topic A)
  processing_model:
    value: stateless_consumer
    rationale: the application only consumes and reads offsets; it produces nothing (producer scan), transforms nothing to another topic, bridges no topics, triggers no external effect from consumption, and keeps no durable or Kafka-backed state; its counters are non-durable JVM memory rebuilt by timestamp replay at each start
    policy_basis: kafka-operating-scenario-policy.yml lists the processing_model values without definition text (EV-D-055); the value is chosen by label against the observed behavior (UNC-D-001)
    evidence:
    - EV-D-010
    - EV-D-015
    - EV-D-019
    - EV-D-030
    - EV-D-055
  regional_processing_model:
    value: multi_active
    evidence_status: approved_context
    repository_observation: no region or role gate; consumers start on every instance in every deployment that runs the artifact
    source_state_value_from_context: single_active
    evidence:
    - EV-D-046
    - EV-D-011
  external_side_effects:
    value: none
    scope: Kafka consumption path
    evidence:
    - EV-D-015
    - EV-D-019
    - EV-D-030
    context_declaration: approved context declares external_side_effects present unknown (EV-D-050)
    request_driven_effects_outside_kafka:
    - SE-E-001
    - SE-E-002
    - SE-E-003
    - SE-E-004
    - SE-D-001
  kafka_backed_state:
    value: none
    basis: no compacted-topic reads for state, no Kafka Streams store; in-memory only
    evidence:
    - EV-D-010
  kafka_cluster_model:
    value: independent_regional_clusters
    evidence_status: approved_application_context
    stretched_cluster: false
    cluster_per_region: true
    evidence:
    - EV-D-046
    - EV-D-048
```

### Kafka Operating Scenario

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

### Atlas Global Cluster and Kafka Scenario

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

### Scenario Policy Inputs

```yaml
validator_runs:
- tool: tools/validate_atlas_kafka_scenario.py
  command: py -3.14 -B tools/validate_atlas_kafka_scenario.py --workspace . application-context/application-architecture-context.yml
  exit_code: 0
  stderr: empty
  output:
    policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
    policy_version: 1.0.0
    context_version: 1.0.0
    source_provider: atlas
    source_deployment_model: replica_set
    target_provider: atlas
    target_deployment_model: global_cluster
    kafka_rule_id: KAFKA-SCENARIO-006
    kafka_scenario: independent_regional_active_active
    resolution_status: consistent
    architecture_confirmation_required: false
    joint_controls_status: evaluate_when_repository_evidence_available
    scope_bindings:
      mongodb: in_scope
      confluent-kafka: in_scope
    unresolved_inputs: []
    errors: []
    deployed_topology_verified: false
    approval_authenticity_verified: false
    production_integration_verified: false
  tool_boundary: Offline structural check of supplied context; does not authenticate approvals, verify deployments, or confirm production integration.
- tool: tools/validate_external_configuration_sources.py
  command: py -3.14 -B tools/validate_external_configuration_sources.py --workspace .
  exit_code: 0
  stderr: empty
  output:
    policy_id: EXTERNAL-CONFIG-RESOLUTION
    policy_version: 1.1.0
    status: validated
    sources: []
  interpretation: 'Status validated is vacuous: the scope context declares no external_configuration_sources (empty list).'
- tool: tools/validate_microsoft_pattern_registry.py
  command: py -3.14 -B tools/validate_microsoft_pattern_registry.py grounding/registry/microsoft-pattern-registry.yml
  exit_code: 0
  stdout: 'patterns=40 (finding-eligible=40, alignment-only=0) families=23 controls=435

    PASSED'
  note: Run without --check-links (no network); Step 2 input integrity only.
tools_not_run:
- tool: tools/validate_assessment_report.py
  reason: Step 3B report input, not a Step 1 input
- tool: tools/validate_assessment_report_template.py
  reason: Step 3B template input, not a Step 1 input
- tool: tools/test_validate_*.py
  reason: tool self-tests, not assessment inputs
kafka_policy:
  path: grounding/governance/kafka-operating-scenario-policy.yml
  policy_id: KAFKA-OPERATING-SCENARIO
  policy_version: 3.4.0
  schema_version: 3.4.0
  version_lines:
  - EV-A-061 grounding/governance/kafka-operating-scenario-policy.yml:1-4
  - EV-A-062 grounding/governance/kafka-operating-scenario-policy.yml:408-408
  rule_KAFKA_SCENARIO_006:
    lines: EV-A-065 grounding/governance/kafka-operating-scenario-policy.yml:328-347
    description: Approved Atlas Global Cluster authoritative state permits independent regional active-active Kafka processing.
    contract_policy: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
    required_contract_validation: consistent
    validation_status: consistent
    architecture_confirmation_required: false
    repository_only_inference_allowed: false
    precedence: 5
    when_all_check:
    - predicate: authoritative_state.dependency
      expected: mongodb
      actual: mongodb
    - predicate: dependency_variants.mongodb.target.provider
      expected: atlas
      actual: atlas
    - predicate: dependency_variants.mongodb.target.deployment_model
      expected: global_cluster
      actual: global_cluster
    - predicate: shared_service_operating_models.services.mongodb.target.operating_model
      expected: active_active
      actual: active_active
    - predicate: shared_service_operating_models.services.confluent-kafka.target.operating_model
      expected: active_active
      actual: active_active
    - predicate: authoritative_azure-sql_present
      expected: false
      actual: false
      basis: authoritative_state.dependency is mongodb; no Azure SQL in context or repository
    expected_target:
      scenario: independent_regional_active_active
      regional_processing_model: multi_active
      cluster_model:
        type: independent_regional_clusters
        stretched_cluster: false
        cluster_per_region: true
      topic_mirroring_required: true
  quality_rule:
    lines: EV-A-067 grounding/governance/kafka-operating-scenario-policy.yml:377-377
    text: Atlas Rule 006 requires its approved Global Cluster contract; it never reuses the Cosmos RU default or DSE write model.
  otherwise_rule:
    rule_id: KAFKA-SCENARIO-005
    lines: EV-A-066 grounding/governance/kafka-operating-scenario-policy.yml:316-327
    applies: false
  context_validation_checks:
  - rule: document and metadata lifecycle_status both approved
    result: true
  - rule: scenario_policy_id equals KAFKA-OPERATING-SCENARIO
    result: true
  - rule: expected_scenario_rule_id present in policy
    result: true
  - rule: source and target scenarios supported
    result: true
  - rule: source and target regional_processing_model supported
    result: true
  - rule: stretched_cluster false (source and target)
    result: true
  - rule: cluster_per_region true for independent_regional_clusters
    result: true
  - rule: active_standby source uses single_active
    result: true
  - rule: independent_regional_active_active target uses multi_active and independent clusters
    result: true
  context_validation_evidence_ref: EV-A-064
atlas_policy:
  path: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
  policy_version: 1.0.0
  output_record: atlas_kafka_scenario
  output_fields:
  - policy_id
  - policy_version
  - context_version
  - source_provider
  - source_deployment_model
  - target_provider
  - target_deployment_model
  - target_contract
  - kafka_scenario
  - kafka_rule_id
  - scope_bindings
  - resolution_status
  - unresolved_inputs
  - architecture_confirmation_required
  - deployed_topology_verified
  output_fields_lines: EV-A-073 grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml:74-89
  required_target_predicates_check:
    predicates: 17
    all_equal: true
    lines: EV-A-070 grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml:20-37
  required_contract_fields_lines: EV-A-071 grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml:38-50
  source_baseline_rule:
    lines: EV-A-072 grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml:62-71
    text: Record source topology separately; a replica-set or active-standby source is a migration baseline, not another supported Atlas target.
  evidence_boundary_lines: EV-A-075 grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml:110-116
  assessment_block_lines: EV-A-074 grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml:94-109
  operating_model_pairing:
    policy: grounding/governance/shared-service-operating-model-policy.yml
    lines: EV-A-059 grounding/governance/shared-service-operating-model-policy.yml:56-65
  evidence_refs:
  - EV-A-068
  - EV-A-069
  - EV-A-074
  - EV-A-059
dse_policy:
  path: grounding/governance/dse-cassandra-operating-scenario-policy.yml
  policy_id: DSE-CASSANDRA-OPERATING-SCENARIO
  applicability: not_applicable
  basis: authoritative_state.dependency is mongodb; dse-cassandra out_of_scope and not observed
  evidence_refs:
  - EV-A-078
design_contract_anchors:
- path: application-context/designs/Atlas-design.md
  anchor: '#contract'
  heading: '## Contract'
  heading_line: 15
  anchor_exists: true
  status: approved
  version: 2.1.0
  evidence_ref: EV-A-125
- path: application-context/designs/Kafka-design.md
  anchor: '#contract'
  heading: '## Contract'
  heading_line: 15
  anchor_exists: true
  status: approved
  version: 2.1.0
  evidence_ref: EV-A-127
- path: application-context/designs/Processing-design.md
  anchor: '#contract'
  heading: '## Contract'
  heading_line: 15
  anchor_exists: true
  status: approved
  version: 2.1.0
  evidence_ref: EV-A-129
context_references_used:
- application-context/designs/Atlas-design.md#contract
- application-context/designs/Kafka-design.md#contract
- application-context/designs/Processing-design.md#contract
context_references_resolve: all references point to the three design files whose '## Contract' heading exists
provider_aware_scope_binding_rule:
  lines: EV-A-053 grounding/governance/shared-service-assessment-scope-schema.yml:54-71
  variant_to_service_key:
    native_mongodb: mongodb
    cosmos_mongo_ru: cosmosdb
    cosmos_mongo_vcore: cosmosdb
  unknown_provider_behavior:
    evaluation_status: not_assessed
    route_to: architecture_governance_review
```

```yaml
approved_kafka_context:
  source_path: application-context/application-architecture-context.yml
  context_version: 1.0.0
  lifecycle_status: approved
  expected_scenario_rule_id: KAFKA-SCENARIO-006
  source:
    scenario: active_standby
    regional_processing_model: single_active
    cluster_model: independent_regional_clusters
  target:
    scenario: independent_regional_active_active
    regional_processing_model: multi_active
    cluster_model: independent_regional_clusters
  shared_service_operating_model:
    source: active_standby
    target: active_active
  connectivity_target:
    local_region_affinity_required: true
    topic_mirroring_required: true
    offset_translation_required: true
    internal_topics_mirroring_required: false
  assessment_scope: in_scope
  design_contracts:
  - path: application-context/designs/Kafka-design.md
    decision_id: ADR-KAFKA-001
    version: 2.1.0
    status: approved
    evidence:
    - EV-D-051
    - EV-D-052
  - path: application-context/designs/Processing-design.md
    decision_id: ADR-PROCESSING-001
    version: 2.1.0
    status: approved
    evidence:
    - EV-D-053
  offline_validator:
    tool: tools/validate_atlas_kafka_scenario.py
    resolution_status: consistent
    kafka_rule_id: KAFKA-SCENARIO-006
    kafka_scenario: independent_regional_active_active
    scope_bindings:
      mongodb: in_scope
      confluent-kafka: in_scope
    unresolved_inputs: []
    errors: []
    deployed_topology_verified: false
    approval_authenticity_verified: false
    production_integration_verified: false
    exit_code: 0
  rule_006_policy_reference:
  - EV-D-056
  provenance: approved_application_context (not repository evidence)
  evidence:
  - EV-D-045
  - EV-D-046
  - EV-D-047
  - EV-D-048
  - EV-D-049
```

```yaml
rule_006_repository_kafka_facts:
  event_identity:
    observation: 'no record header is read (headers() calls: 0; eventId, originRegion, causationId tokens: 0); the debug response identifies records by topic, partition, offset, and timestamp'
    evidence:
    - EV-D-026
    - EV-D-032
  deduplication:
    observation: none; counters append per record, and a consumer restart re-reads the window into retained deques
    evidence:
    - EV-D-015
    - EV-D-017
  origin_topic_binding:
    observation: one literal topic name MEITEM-GOLDEN-RECORD with no region suffix and no configuration key; the contract naming <logical topic>-<region> with both origin topics bound per region is not represented in code
    evidence:
    - EV-D-007
    - EV-D-051
    - EV-D-052
  local_region_bootstrap_selection:
    observation: one deployment-injected bootstrap list (KAFKA_BOOTSTRAP_SERVERS); no region key, alias, secondary list, or fallback; deployed per-region values are external (EG-D-001)
    evidence:
    - EV-D-003
  offset_recovery:
    observation: committed group offsets are not used; each start positions by timestamp lookup on the connected cluster, so no cross-cluster offset translation is consumed by this code
    evidence:
    - EV-D-013
    - EV-D-014
    - EV-D-018
  loop_prevention:
    observation: no Kafka production in the repository, so received events are never republished
    evidence:
    - EV-D-002
  completion_boundary:
    observation: the consumers do not change authoritative state (no Mongo write); the Processing design receipt and offset-completion rules address listeners that change authoritative state
    evidence:
    - EV-D-030
    - EV-D-053
  ordering_dependence:
    observation: counts do not depend on ordering; deque front pruning assumes ascending timestamps although two threads append to the 7d deques
    evidence:
    - EV-D-019
  remote_cluster_dependence:
    observation: no second cluster is referenced, so local processing does not depend on a remote cluster
    evidence:
    - EV-D-003
    - EV-D-029
```

```yaml
multi_instance_behavior:
  per_instance_consumers: 2
  group_coordination: none; each consumer uses assign() with a random group id, so instances never split partitions
  reads_per_instance: every instance reads all partitions of MEITEM-GOLDEN-RECORD twice (24h and 7d threads) from its own start position
  startup_replay_per_instance: each instance start or consumer restart re-reads up to 7 days (7d thread) and 24h (24h thread) of the topic from the configured cluster
  state_sharing: none; counts and item lists live in each JVM, so two instances can return different values and freshness flags for the same request
  region_awareness: none; main Java has 0 occurrences of region tokens and no role, leader, or lease gate around consumption
  cluster_selection: one bootstrap list per deployment from KAFKA_BOOTSTRAP_SERVERS; the code has no secondary cluster or fallback list
  cross_region_aggregation: none; an instance reports only what its configured cluster holds for the literal topic name
  scheduling_or_locking: no @Scheduled or @SchedulerLock in main Java; shedlock dependencies are declared in build.gradle but not used on the Kafka path
  on_demand_scans: each debug request creates its own consumer on the serving instance; parallel requests create parallel consumers
  token_counts:
    region_token_ci: 0
    standby_or_active_role_ci: 0
    Scheduled: 0
    SchedulerLock: 0
  standby_or_role_token_files: []
  evidence:
  - EV-D-003
  - EV-D-007
  - EV-D-011
  - EV-D-013
  - EV-D-018
  - EV-D-029
  - EV-D-022
```

```yaml
consumed_events:
- id: CE-D-001
  topic: MEITEM-GOLDEN-RECORD
  topic_source: compile-time literal WATCH_TOPICS (no property or environment variable)
  interaction: consumer
  consumer: kafka-listener-24h-MEITEM-GOLDEN-RECORD
  consumer_group: image-change-live-<random UUID> (no commits, no membership)
  deserializer: StringDeserializer
  payload_fields_read:
  - metaData.lastUpdatedCategory
  - core.upc
  - upc
  - itemId
  - metaData.goldenRecordUpdatedOn
  - event time fields
  headers_read: []
  effect: in-memory counters and item summaries only
  evidence:
  - EV-D-007
  - EV-D-013
  - EV-D-015
  - EV-D-029
  - EV-D-032
- id: CE-D-002
  topic: MEITEM-GOLDEN-RECORD
  topic_source: compile-time literal WATCH_TOPICS
  interaction: consumer
  consumer: kafka-listener-7d-MEITEM-GOLDEN-RECORD
  consumer_group: image-change-live-<random UUID> (no commits, no membership)
  deserializer: StringDeserializer
  payload_fields_read:
  - metaData.lastUpdatedCategory
  - core.upc
  - upc
  - itemId
  - metaData.goldenRecordUpdatedOn
  - event time fields
  headers_read: []
  effect: in-memory counters and item summaries only
  evidence:
  - EV-D-018
  - EV-D-019
- id: CE-D-003
  topic: MEITEM-GOLDEN-RECORD
  topic_source: compile-time literal WATCH_TOPICS
  interaction: consumer_on_demand
  consumer: debug_on_demand_consumer (HTTP request thread)
  consumer_group: image-change-live-<random UUID> (no commits, no membership)
  deserializer: StringDeserializer
  payload_fields_read:
  - raw payload substring match on itemId
  - metaData.lastUpdatedCategory
  headers_read: []
  effect: HTTP response with raw payloads; no state change
  evidence:
  - EV-D-025
  - EV-D-026
- id: CE-D-004
  topic: caller-supplied topic name; MEITEM-goldenpublish-cdc maps to kafka.connection.topic.golden-publish-cdc (env GOLDEN_PUBLISH_CDC_TOPIC)
  topic_source: HTTP query parameter and @Value property
  interaction: admin_offset_query
  consumer: none (AdminClient metadata and offsets only)
  consumer_group: not_applicable
  deserializer: not_applicable
  payload_fields_read: []
  headers_read: []
  effect: HTTP response with an offset difference
  evidence:
  - EV-D-008
  - EV-D-028
  - EV-D-035
```

### External Side Effects (Repository-Observed)

Repository-observed side effects (evidence scope repository_observed). The approved context value `external_side_effects.present: unknown` is not overwritten (OBS-001).

```yaml
external_side_effects_summary:
  evidence_scope: repository_observed
  approved_context_value: present unknown, types [] (not overwritten)
  http_and_smtp:
  - SE-E-001
  - SE-E-002
  - SE-E-003
  - SE-E-004
  data:
  - SE-C-001
  - SE-C-002
  - SE-C-003
  kafka_related_http:
  - SE-D-001
  kafka_consumption_path_side_effects: none (topic D)
  idempotency_keys_observed: 0
  observation_ref: OBS-001
```

```yaml
external_side_effect_candidates:
- id: SE-E-001
  operation: POST /v5/publishGoldenRecord on the remote GoldenRecord service (publishes golden records to Kafka topics named by the caller)
  outbound_ref: OD-E-001
  trigger: IN-E-071
  idempotency_key_present: false
  operation_identity: none
  duplicate_execution_behavior: a repeated or retried request triggers another publish; no dedupe evidence in this repository
  ambiguous_outcome_handling: a timeout or connection error returns 500 to the caller; no status lookup or reconciliation call exists
  evidence_refs:
  - EV-E-011
  - EV-E-012
- id: SE-E-002
  operation: POST /v1/enrichedAttributes/from-Legacy-EG on the remote GoldenRecord service (downstream load, response may say submitted)
  outbound_ref: OD-E-003
  trigger: IN-E-064
  idempotency_key_present: false
  operation_identity: none
  duplicate_execution_behavior: a repeated request resubmits the load
  ambiguous_outcome_handling: timeout or error returns 500; no status lookup
  evidence_refs:
  - EV-E-017
- id: SE-E-003
  operation: SMTP send of the new item summary report
  outbound_ref: OD-E-004
  trigger: IN-E-008
  idempotency_key_present: false
  operation_identity: none
  duplicate_execution_behavior: a repeated request sends another email
  ambiguous_outcome_handling: a read timeout after DATA returns 500 although the relay may have accepted the message
  evidence_refs:
  - EV-E-021
- id: SE-E-004
  operation: SMTP send of chunked health-claims CSV exports (up to 1000 messages per request)
  outbound_ref: OD-E-004
  trigger: IN-E-009
  idempotency_key_present: false
  operation_identity: none (part numbers only in subject and file name)
  duplicate_execution_behavior: a retry after a mid-loop failure resends earlier parts
  ambiguous_outcome_handling: partial completion returns 500 with no record of parts already sent
  evidence_refs:
  - EV-E-020
context_comparison: Approved context records external_side_effects present unknown with no types (EV-E-056) and describes publish proxying and SMTP reports (EV-E-055); repository evidence shows the four
  candidates above. Recorded as an observation for the composer, not an architecture conflict.
```

```yaml
data_side_effects:
- id: SE-C-001
  type: cross_system_data_mutation
  description: Admin or maintainer users update fields of caller-selected collections in the MEITEM source database (populated by other systems) through /api/v1/ods-attributes/update; the audit goes to another database.
  write_sites:
  - WS-C-010
  - WS-C-011
  evidence_refs:
  - EV-C-078
  - EV-C-079
  - EV-C-081
- id: SE-C-002
  type: shared_state_mutation
  description: REST and UI writes create, replace, edit and delete gr_goldenitemrecord documents that other writers also maintain.
  write_sites:
  - WS-C-001
  - WS-C-002
  - WS-C-003
  - WS-C-004
  - WS-C-005
  - WS-C-006
  evidence_refs:
  - EV-C-047
  - EV-C-056
  - EV-C-057
  - EV-C-062
- id: SE-C-003
  type: report_with_optional_db2_read
  description: The new-item summary report combines MEITEM source Mongo reads and the optional DB2 query, then sends email (SMTP send is inventoried by topic E).
  evidence_refs:
  - EV-C-108
  - EV-C-109
```

```yaml
kafka_side_effects:
  consumption_path_side_effects: []
  consumption_path_basis: the consumer loops write only JVM memory; KafkaMessageCountService issues no Mongo write, HTTP call, email, or Kafka send (EV-D-015, EV-D-019, EV-D-030)
  related_effects_outside_kafka_consumption:
  - id: SE-D-001
    type: remote_http_mutation_request
    trigger: POST from PublishGoldenRecordController to PublishGoldenRecordService.publish (HTTP initiated, not Kafka initiated)
    target: remote GoldenRecord service POST /v5/publishGoldenRecord
    kafka_relevance: request carries kafkaTopicName values; the remote service performs any Kafka publication
    operation_identity: none observed in the request URI
    owner_topic_for_http_detail: E
    evidence:
    - EV-D-041
```

### Local State and Regional Awareness

```yaml
data_loaded_local_state:
- state: '@Cacheable grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths'
  scope: per instance
  expiry: none configured (no spring.cache keys, no cache provider dependency; Boot falls back to the simple in-memory cache manager)
  eviction: none (@CacheEvict/@CachePut scan 0)
  evidence_refs:
  - EV-C-001
  - EV-C-049
  - EV-C-050
  - EV-C-051
  - EV-C-052
- state: health-claims count, estimate, group-code and source caches
  scope: per instance
  expiry: 5 minutes
  evidence_refs:
  - EV-C-044
  - EV-C-045
  - EV-C-046
- state: health-claims comparison results
  scope: per instance
  expiry: 10 minutes
  evidence_refs:
  - EV-C-100
- state: ODS collection-name variant cache
  scope: per instance
  expiry: none (unbounded)
  evidence_refs:
  - EV-C-092
- state: GR-to-ODS attribute mappings from gr_attributeMapping
  scope: per instance
  expiry: loaded once at bean construction; not reloaded
  evidence_refs:
  - EV-C-085
  - EV-C-086
```

```yaml
local_state:
- id: LS-F-001
  holder: KafkaMessageCountService.topicTimestamps
  content: timestamps of matched records in the last 24h
  bound: time window 24h; no entry count cap
  rebuilt_on_restart: yes, by 24h Kafka replay (cleared in @PostConstruct)
  lost_on_failover: yes; the new instance rebuilds from the Kafka cluster it is configured for
  cross_instance_divergence: each replica holds its own copy; values differ while one replica is catching up or after a restart; API reads only the serving replica
  evidence_refs:
  - EV-F-002
  - EV-F-006
  - EV-F-011
- id: LS-F-002
  holder: KafkaMessageCountService.topicTimestamps7d and topicItems7d
  content: timestamps and item summary maps (upc, itemId, category, status, timestamps) of matched records in the last 7 days
  bound: time window 7 days; no entry count cap
  rebuilt_on_restart: yes, by 7-day Kafka replay
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica; paging over the 7-day item list depends on which replica serves each page request
  evidence_refs:
  - EV-F-002
  - EV-F-009
  - EV-F-012
- id: LS-F-003
  holder: KafkaMessageCountService.topicCaughtUp, topicCaughtUp7d, topicLastPollMs, running
  content: catch-up flags, last poll time, run flag
  bound: one entry per topic
  rebuilt_on_restart: yes (reset to false at start)
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica
  note: topicLastPollMs is written but never read (topic_last_poll_refs 4, topic_last_poll_reads 0)
  evidence_refs:
  - EV-F-002
  - EV-F-006
- id: LS-F-004
  holder: HealthClaimsComparisonService.cache and inflight
  content: scan progress and results with diff, no-rank and not-in-GR item lists per filter key
  bound: 10 min TTL checked on read; no size cap; up to 100000 UPCs per scan
  rebuilt_on_restart: no; rebuilt on next request
  lost_on_failover: yes, including scans in progress
  cross_instance_divergence: per replica; a poll that lands on another replica sees no entry and starts a separate scan there
  evidence_refs:
  - EV-F-021
  - EV-F-024
  - EV-F-025
- id: LS-F-005
  holder: GoldenItemRecordService.healthClaimsCountCache and healthClaimsCountInflight
  content: UPC counts per filter key
  bound: 5 min TTL; no size cap
  rebuilt_on_restart: no; on demand
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica
  evidence_refs:
  - EV-F-026
  - EV-F-027
- id: LS-F-006
  holder: GoldenItemRecordService group-code and source caches (volatile fields)
  content: aggregation results
  bound: 5 min TTL; single value each
  rebuilt_on_restart: yes, by SCHED-F-005 warm-up
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica
  evidence_refs:
  - EV-F-029
  - EV-F-030
- id: LS-F-007
  holder: GoldenItemRecordService.healthClaimsEstimateCache
  content: sampled count estimates per filter key and sample size
  bound: 5 min TTL; no size cap
  rebuilt_on_restart: partly, by SCHED-F-005 (default filter only)
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica ($sample results differ per run)
  evidence_refs:
  - EV-F-031
- id: LS-F-008
  holder: Spring cache abstraction caches grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths
  content: ResponseEntity objects (including 404 responses) per UPC, and the mapping-path response
  bound: no TTL, no eviction annotation, no size cap in repository configuration; provider not configured (no spring.cache.* key, no cache library declared), so Boot falls back to an in-memory ConcurrentMapCacheManager when no other provider is on the runtime classpath (UNC-F-002)
  rebuilt_on_restart: no; empty at start
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica; a replica returns the first cached response for a UPC until restart, while other replicas may hold a different or no entry
  evidence_refs:
  - EV-F-020
  - EV-F-032
  - EV-F-033
  - EV-F-034
  - EV-F-035
  confidence: medium
- id: LS-F-009
  holder: ODSRecordService.collectionNameCache
  content: resolved collection-name variant per requested collection
  bound: no TTL; bounded by collection names
  rebuilt_on_restart: no; on demand
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica
  evidence_refs:
  - EV-F-036
- id: LS-F-010
  holder: LegacyEgOAuthTokenService.cachedAccessToken and cachedExpiresAt
  content: OAuth bearer token for the legacy EG API
  bound: single token; refreshed 2 min before expiry
  rebuilt_on_restart: no; fetched on first use
  lost_on_failover: 'yes'
  cross_instance_divergence: each replica holds its own token
  evidence_refs:
  - EV-F-038
- id: LS-F-011
  holder: AttributeMappingService maps
  content: GR-to-ODS path and collection mappings
  bound: loaded once
  rebuilt_on_restart: yes (constructor load)
  lost_on_failover: not_applicable (reloaded from MongoDB)
  cross_instance_divergence: replicas started at different times hold the mapping set present at their start; a replica whose load failed holds none until restart
  evidence_refs:
  - EV-F-039
- id: LS-F-012
  holder: LegacyEGAttributesService.attributes
  content: legacy attribute catalog from the packaged workbook
  bound: loaded once
  rebuilt_on_restart: 'yes'
  lost_on_failover: not_applicable (artifact resource)
  cross_instance_divergence: none expected with the same artifact
  evidence_refs:
  - EV-F-040
- id: LS-F-013
  holder: HTTP session attributes (user, username, fullName, role, message)
  content: authenticated user identity and role
  bound: session timeout 30m
  storage: configured for Spring Session MongoDB (collection user_sessions); not a pod-local map in repository code
  rebuilt_on_restart: not_applicable (external store when the Mongo session repository is active)
  lost_on_failover: depends on the session store activation (UNC-F-003) and on the Atlas target topology (topic C)
  cross_instance_divergence: none from repository code when the MongoDB session store is active
  evidence_refs:
  - EV-F-049
  - EV-F-058
  - EV-F-060
  confidence: medium
static_mutable_state:
  count: 0
  scan_basis: static non-final assignments 0; the two static final collections are immutable (List.of, Set.of)
  evidence_refs:
  - EV-F-001
```

```yaml
regional_awareness:
  region_properties_in_code:
    status: absent
    scan_basis: region_zone_tokens 0 in main Java; no REGION, AZURE_REGION or zone property, no region-specific bean or profile
  region_properties_in_application_yml:
    status: absent
    scan_basis: no region key in application.yml; lines with region tokens are listed under Scan Counts
    evidence_refs:
    - EV-F-052
  profile_per_region:
    status: absent
    detail: spring.profiles.active from env SPRING_PROFILES_ACTIVE; main resources hold application.yml and application-local.yml.example only
    evidence_refs:
    - EV-F-051
  regional_endpoint_selection:
    mechanism: environment variables only
    kafka: KAFKA_BOOTSTRAP_SERVERS (no default)
    mongodb: MEITEM_GOLDENRECORD_MONGODB_HOST and MEITEM_SOURCE_MONGODB_HOST (no default)
    publish_api: GOLDENRECORD_PUBLISH_BASE_URL, with an in-file default host name that contains the token westus
    values_resolved_in_repository: false
    evidence_refs:
    - EV-F-052
    - EV-F-053
    - EV-F-054
  region_tagging_of_state_or_telemetry:
    status: absent in application code and application.yml
    note: no region field is added to in-memory state, Mongo writes or logs by repository code; telemetry resource attributes are supplied outside the enabled scope (EG-F-004)
  active_role_or_standby_gate:
    status: absent
    scan_basis: role_or_leader_gate_tokens 0, shedlock_usage 0; no autoStartup flag (consumers are raw KafkaConsumer threads started in @PostConstruct)
    evidence_refs:
    - EV-F-003
  time_zone_usage:
    value: America/Los_Angeles
    use: display formatting of report timestamps only
    count: 23
  disabled_domain_presence_only:
    note: contents not inventoried; boolean token presence only
    deployment_workflows_with_region_tokens: 3
    actionsfile_environment_files: 15
    actionsfile_files_with_dr_suffix: 1
    actionsfile_region_or_replica_tokens: absent
    dockerfile_mentions_run_sh: false
```

## Lifecycle and Recovery

Startup and shutdown behavior, self-started workloads (no cron, fixed-rate or fixed-delay work), the multi-instance execution matrix and Kafka restart and replay behavior (see kafka_consumption_model).

```yaml
startup_sequence:
- order: 1
  phase: context_refresh_bean_construction
  work: MongoDbConfiguration builds two MongoClients inline (MongoClients.create) for the golden-record and MEITEM source databases
  blocks_context_refresh: true
  evidence_refs:
  - EV-F-015
  - EV-F-016
  note: Driver connection behavior (lazy server selection) belongs to topic C.
- order: 2
  phase: context_refresh_bean_construction
  work: AttributeMappingService constructor reads gr_attributeMapping (SCHED-F-006); a failure leaves zero mappings for the life of the process
  blocks_context_refresh: true
  evidence_refs:
  - EV-F-039
- order: 3
  phase: context_refresh_bean_construction
  work: LegacyEGAttributesService constructor reads the packaged workbook (SCHED-F-007)
  blocks_context_refresh: true
  evidence_refs:
  - EV-F-040
- order: 4
  phase: context_refresh_post_construct
  work: KafkaMessageCountService @PostConstruct starts the 24h and 7-day daemon loop threads (SCHED-F-001, SCHED-F-002); the @Lazy AdminClient bean is created on first use from those threads
  blocks_context_refresh: false
  evidence_refs:
  - EV-F-003
  - EV-F-041
- order: 5
  phase: after_refresh_application_runners
  work: ensureGrStatsAuditCollection and ensureOdsStatsAuditCollection run synchronously (SCHED-F-003, SCHED-F-004)
  blocks_application_ready_event: true
  evidence_refs:
  - EV-F-017
  - EV-F-018
  note: Boot calls ApplicationRunner beans after ApplicationStartedEvent and before ApplicationReadyEvent; Boot publishes ReadinessState.ACCEPTING_TRAFFIC with the ready event, so readiness stays REFUSING_TRAFFIC until these runners return (framework behavior; topic G owns probe interpretation).
- order: 6
  phase: after_refresh_application_runners
  work: warmHealthClaimsCaches starts the warm-health-claims daemon thread and returns (SCHED-F-005)
  blocks_application_ready_event: false
  evidence_refs:
  - EV-F-019
startup_facts:
  kafka_catch_up_gating: The 24h and 7-day caught-up flags are exposed only as cacheFresh and refreshInProgress fields in API responses; no HealthIndicator, readiness state change or startup wait reads them (health_indicator_types 0).
  kafka_catch_up_replay_volume: Every process start replays 24 hours (24h loop) and 7 days (7-day loop) of MEITEM-GOLDEN-RECORD from all partitions; every consumer error restart repeats the replay for that loop.
  index_creation_at_startup: none in repository code (index_creation_calls 0); no spring.data.mongodb.* key in application.yml
  db2_at_startup: SIMS DB2 beans exist only when simsdb2.enabled=true (default false); DriverManagerDataSource opens no connection at startup and no startup query exists
  cache_warm_up: SCHED-F-005 fills per-instance health-claims caches in the background; Spring @Cacheable caches start empty on every start
  lazy_initialization: spring.main.lazy-initialization not declared (metadata default false)
  evidence_refs:
  - EV-F-011
  - EV-F-042
  - EV-F-043
  - EV-F-055
shutdown_behavior:
  server_shutdown_key:
    declared_in_application_yml: false
    boot_metadata_default_3_4_12: graceful
    boot_metadata_default_3_4_6: graceful
    interpretation_owner: topic G
    evidence_refs:
    - EV-F-050
  lifecycle_timeout_per_shutdown_phase:
    declared_in_application_yml: false
    boot_metadata_default: 30s
  repository_shutdown_hooks:
  - hook: KafkaMessageCountService.stopConsumers (@PreDestroy)
    action: sets running=false and logs
    consumer_wakeup: absent
    thread_interrupt: absent
    thread_join: absent
    derived_exit_path: a loop thread inside poll returns within the 500 ms poll timeout, sees running=false, exits the loops and closes the consumer through try-with-resources; a loop thread inside the 15 s error back-off sleep is not interrupted and exits after the sleep ends
    thread_type: daemon (JVM exit does not wait for these threads)
    evidence_refs:
    - EV-F-004
    - EV-F-006
    - EV-F-007
    - EV-F-010
  resources_without_repository_close:
  - resource: EXE-F-001 fixed pool (8 daemon threads)
    close_path: none; in-flight scans are abandoned at JVM exit
    evidence_refs:
    - EV-F-021
  - resource: golden-record and MEITEM source MongoClients
    close_path: none in repository code; SimpleMongoClientDatabaseFactory(MongoClient, String) passes mongoInstanceCreated=false, and MongoDatabaseFactorySupport.destroy() closes the client only when that flag is true (javap of cached spring-data-mongodb 4.4.12)
    evidence_refs:
    - EV-F-015
    - EV-F-016
    confidence: high
  - resource: JDK default async pool tasks (EXE-F-003)
    close_path: not managed by the application
    evidence_refs:
    - EV-F-027
    - EV-F-033
  resources_closed_by_framework:
  - resource: Kafka AdminClient @Bean (when created)
    close_path: Spring @Bean inferred destroy method (public close()) at context close; no explicit destroyMethod
    confidence: medium
    evidence_refs:
    - EV-F-041
  - resource: EXE-F-002 per-call ForkJoinPool
    close_path: shutdown() in finally after each call, no awaitTermination
    evidence_refs:
    - EV-F-037
  absent_lifecycle_mechanisms:
    smart_lifecycle: 0
    context_closed_event_listeners: 0
    disposable_bean: 0
    jvm_shutdown_hooks: 0
    wakeup_calls: 0
    scan_basis: Scan Counts over all main Java files
  in_flight_http_work_at_shutdown: email sends, health-claims scans and on-demand Kafka searches run on request or pool threads; no repository code tracks or drains them beyond the servlet container shutdown mode (topic G)
```

```yaml
scheduled_workloads:
- id: SCHED-F-001
  name: kafka-image-change-24h-loop
  trigger_type: startup_continuous_loop
  trigger: '@PostConstruct startContinuousConsumers; no cron, rate or delay; runs until running=false'
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: runConsumer
    start_line: 134
    end_line: 223
  thread: one raw platform daemon thread per watched topic (kafka-listener-24h-MEITEM-GOLDEN-RECORD); not a Spring scheduler or executor
  work: replays the last 24h of MEITEM-GOLDEN-RECORD from every partition (assign plus seek by timestamp), then tails it; counts records whose metaData.lastUpdatedCategory contains imagesAndRichContent into in-memory deques
  reads:
  - Kafka topic MEITEM-GOLDEN-RECORD (all partitions)
  - Kafka AdminClient listOffsets and describeTopics
  writes:
  - in-memory deques only (LS-F-001, LS-F-002, LS-F-003)
  external_side_effects: none
  offset_commits: none (enable.auto.commit=false, offset_commit_calls 0 in main Java, random group.id)
  single_owner_gating:
    status: absent
    scan_basis: 'no ShedLock, lock provider, leader election, role, region or standby gate token in main Java (Scan Counts: shedlock_usage 0, role_or_leader_gate_tokens 0, region_zone_tokens 0)'
  evidence_refs:
  - EV-F-003
  - EV-F-005
  - EV-F-006
  - EV-F-007
  - EV-F-014
  - EV-F-064
- id: SCHED-F-002
  name: kafka-image-change-7d-loop
  trigger_type: startup_continuous_loop
  trigger: '@PostConstruct startContinuousConsumers; runs until running=false'
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: runConsumer7d
    start_line: 227
    end_line: 312
  thread: one raw platform daemon thread per watched topic (kafka-listener-7d-MEITEM-GOLDEN-RECORD)
  work: replays the last 7 days of the topic from every partition and tails it; stores matched records older than 24h into the 7-day timestamp and item deques
  reads:
  - Kafka topic MEITEM-GOLDEN-RECORD (all partitions)
  - Kafka AdminClient listOffsets and describeTopics
  writes:
  - in-memory deques only (LS-F-002, LS-F-003)
  external_side_effects: none
  offset_commits: none
  single_owner_gating:
    status: absent
    scan_basis: same scan basis as SCHED-F-001
  evidence_refs:
  - EV-F-003
  - EV-F-008
  - EV-F-009
  - EV-F-010
- id: SCHED-F-003
  name: ensure-gr-stats-audit-collection
  trigger_type: startup_one_shot
  trigger: ApplicationRunner bean ensureGrStatsAuditCollection, once per process start
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: ensureGrStatsAuditCollection
    start_line: 141
    end_line: 154
  thread: main startup thread (SpringApplication callRunners)
  work: collectionExists then createCollection gr_stats_audit
  reads:
  - golden-record MongoDB collection list
  writes:
  - 'golden-record MongoDB: creates collection gr_stats_audit when absent'
  external_side_effects: none
  single_owner_gating:
    status: absent
    scan_basis: check-then-create without lock; exceptions caught and logged
  evidence_refs:
  - EV-F-017
- id: SCHED-F-004
  name: ensure-ods-stats-audit-collection
  trigger_type: startup_one_shot
  trigger: ApplicationRunner bean ensureOdsStatsAuditCollection, once per process start
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: ensureOdsStatsAuditCollection
    start_line: 157
    end_line: 170
  thread: main startup thread (SpringApplication callRunners)
  work: collectionExists then createCollection ods_stats_audit
  reads:
  - golden-record MongoDB collection list
  writes:
  - 'golden-record MongoDB: creates collection ods_stats_audit when absent'
  external_side_effects: none
  single_owner_gating:
    status: absent
    scan_basis: check-then-create without lock; exceptions caught and logged
  evidence_refs:
  - EV-F-018
- id: SCHED-F-005
  name: warm-health-claims-caches
  trigger_type: startup_one_shot
  trigger: ApplicationRunner bean warmHealthClaimsCaches starts a daemon thread once per process start
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: warmHealthClaimsCaches
    start_line: 173
    end_line: 202
  thread: raw platform daemon thread warm-health-claims
  work: runs the group-code aggregation, the source aggregation and a $sample (20000) estimate aggregation on gr_goldenitemrecord to fill per-instance caches
  reads:
  - golden-record MongoDB gr_goldenitemrecord (3 aggregations)
  writes:
  - in-memory caches only (LS-F-006, LS-F-007)
  external_side_effects: none
  single_owner_gating:
    status: not_applicable
    scan_basis: per-instance cache fill; no shared write
  evidence_refs:
  - EV-F-019
  - EV-F-029
  - EV-F-030
  - EV-F-031
- id: SCHED-F-006
  name: attribute-mapping-load
  trigger_type: startup_one_shot
  trigger: AttributeMappingService constructor during context refresh
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java
    symbol: loadMappingsFromMongo
    start_line: 57
    end_line: 99
  thread: main startup thread (bean construction)
  work: findAll on gr_attributeMapping into in-memory maps; Throwable caught, service continues with zero mappings; no reload
  reads:
  - golden-record MongoDB gr_attributeMapping
  writes:
  - in-memory maps only (LS-F-011)
  external_side_effects: none
  single_owner_gating:
    status: not_applicable
    scan_basis: read-only per-instance load
  evidence_refs:
  - EV-F-039
- id: SCHED-F-007
  name: legacy-attribute-workbook-load
  trigger_type: startup_one_shot
  trigger: LegacyEGAttributesService constructor during context refresh
  cron_or_property_key: legacy.attributes.path (application.yml value classpath:GRAttributesFromLegacyEG.xlsx)
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEGAttributesService.java
    symbol: initializeAttributes
    start_line: 57
    end_line: 81
  thread: main startup thread (bean construction)
  work: reads the packaged workbook into an in-memory list; 4-entry fallback on failure
  reads:
  - classpath resource (packaged in the artifact)
  writes:
  - in-memory list only (LS-F-012)
  external_side_effects: none
  single_owner_gating:
    status: not_applicable
    scan_basis: local resource read
  evidence_refs:
  - EV-F-040
cron_fixed_rate_fixed_delay_workloads:
  count: 0
  scan_basis: at_scheduled_annotations 0, at_enable_scheduling 0, task_scheduler_refs 0, scheduled_executor_service_refs 0, java_util_timer 0 over all main Java files
scheduling_infrastructure:
  spring_scheduler_bean: not_created_by_repository_code; Boot TaskSchedulingAutoConfiguration creates its scheduler only when @EnableScheduling registers the scheduled-annotation processor, which is absent
  spring_task_scheduling_pool_size:
    key_in_application_yml: absent
    boot_metadata_default: 1
    metadata_versions:
    - 3.4.12
    - 3.4.6
    relevance: not exercised because no scheduler is created
  shedlock:
    build_declaration: shedlock-spring 5.12.0 and shedlock-provider-mongo 5.12.0
    main_java_usage: 0
    classification: declared_only
    evidence_refs:
    - EV-F-056
  test_only_cron_key:
    key: user.report.cron
    location: source/src/test/resources/application-test.yml
    main_java_readers: 0
    evidence_refs:
    - EV-F-059
  report_email_enabled_key:
    key: report.email.enabled
    env_var: REPORT_EMAIL_ENABLED
    main_java_readers: 0
    evidence_refs:
    - EV-F-048
http_triggered_email_reports:
- endpoint: POST /api/v1/reports/new-item-summary/send
  execution: synchronous on the servlet request thread; one SMTP send per call
  scheduled_trigger: none
  dedupe_or_send_ledger: absent
  evidence_refs:
  - EV-F-044
  - EV-F-047
- endpoint: POST /api/v1/reports/health-claims-csv/send
  execution: synchronous on the servlet request thread; one SMTP send per chunk, cursor paging, cap 1000 parts
  scheduled_trigger: none
  dedupe_or_send_ledger: absent
  evidence_refs:
  - EV-F-045
  - EV-F-046
```

```yaml
multi_instance_execution_matrix:
- id: MIX-F-001
  workload: SCHED-F-001 24h Kafka read loop
  per_replica_behavior: every replica starts one loop at bean init with a random group.id and assigns all partitions
  n_replicas_one_region: N independent full-topic readers of the same regional cluster; no partition sharing, no offset commits; each replica builds its own counts
  two_active_regions_target: 2N readers; each region reads the cluster named by its KAFKA_BOOTSTRAP_SERVERS value, so region counts reflect that cluster content (local plus mirrored topics per the approved mirroring contract)
  source_active_standby: code has no role, region or standby gate; any running eastus replica starts the loop the same way
  duplicate_side_effects: none (read-only, in-memory aggregation)
  duplicate_reads: yes, every replica reads the full 24h window
  evidence_refs:
  - EV-F-003
  - EV-F-005
  - EV-F-014
  - EV-F-053
- id: MIX-F-002
  workload: SCHED-F-002 7-day Kafka read loop
  per_replica_behavior: same as MIX-F-001 with a 7-day window
  n_replicas_one_region: N full 7-day replays at each rollout or restart
  two_active_regions_target: 2N replays, each against its regional cluster
  source_active_standby: no gate in code
  duplicate_side_effects: none
  duplicate_reads: 'yes'
  evidence_refs:
  - EV-F-008
  - EV-F-009
- id: MIX-F-003
  workload: SCHED-F-003 and SCHED-F-004 collection creation runners
  per_replica_behavior: every process start runs collectionExists then createCollection
  n_replicas_one_region: concurrent starts can both see the collection as absent; the later createCollection raises an error that the runner catches and logs at warn
  two_active_regions_target: both regions write to the same Atlas Global Cluster database, so the same race applies across regions
  source_active_standby: same per start
  duplicate_side_effects: no duplicate collection (database rejects it); a warn log on the losing replica
  evidence_refs:
  - EV-F-017
  - EV-F-018
- id: MIX-F-004
  workload: SCHED-F-005 warm-up thread
  per_replica_behavior: three aggregations on gr_goldenitemrecord per start
  n_replicas_one_region: N times three aggregations during a rollout
  two_active_regions_target: 2N times three aggregations against the shared cluster when both regions roll out together
  source_active_standby: same per start
  duplicate_side_effects: none (read-only)
  evidence_refs:
  - EV-F-019
- id: MIX-F-005
  workload: SCHED-F-006 mapping load
  per_replica_behavior: one findAll per start; no refresh
  n_replicas_one_region: replicas may hold different mapping sets if gr_attributeMapping changes between their starts
  two_active_regions_target: same, across regions
  source_active_standby: same
  duplicate_side_effects: none
  evidence_refs:
  - EV-F-039
- id: MIX-F-006
  workload: HTTP-triggered email reports
  per_replica_behavior: a POST is executed by the one replica that receives it
  n_replicas_one_region: replica count does not multiply sends (no scheduled trigger); a repeated POST from a client, proxy or gateway retry sends the emails again because no send ledger or idempotency key exists
  two_active_regions_target: same; region routing only selects which replica sends
  source_active_standby: same
  duplicate_side_effects: possible only through repeated requests (external SMTP side effect)
  evidence_refs:
  - EV-F-044
  - EV-F-045
  - EV-F-046
  - EV-F-047
- id: MIX-F-007
  workload: HTTP-triggered health-claims diff scan (ASY-F-004 to ASY-F-006)
  per_replica_behavior: coalescing is per instance only
  n_replicas_one_region: the same filter requested on different replicas runs one scan per replica (up to 100000 UPCs each, each UPC calling ODS); polling pages served by different replicas show different progress
  two_active_regions_target: one scan per replica per region for the same filter
  source_active_standby: same within the active region
  duplicate_side_effects: none (read-only); duplicate database load
  evidence_refs:
  - EV-F-022
  - EV-F-023
  - EV-F-024
  - EV-F-062
  - EV-F-063
- id: MIX-F-008
  workload: Background count refresh (ASY-F-008)
  per_replica_behavior: per-instance coalescing
  n_replicas_one_region: one count query per replica per filter per 5 min window
  two_active_regions_target: same in both regions
  source_active_standby: same
  duplicate_side_effects: none
  evidence_refs:
  - EV-F-027
  - EV-F-028
- id: MIX-F-009
  workload: Spring @Cacheable responses (LS-F-008)
  per_replica_behavior: first response per UPC cached until restart
  n_replicas_one_region: the same UPC request can return different cached bodies (or a cached 404) depending on the serving replica
  two_active_regions_target: same across regions
  source_active_standby: same
  duplicate_side_effects: none
  evidence_refs:
  - EV-F-032
  - EV-F-033
  - EV-F-034
- id: MIX-F-010
  workload: Legacy EG OAuth token (LS-F-010)
  per_replica_behavior: each replica requests its own token
  n_replicas_one_region: N token requests per expiry cycle
  two_active_regions_target: 2N
  source_active_standby: same
  duplicate_side_effects: token issuance per replica
  evidence_refs:
  - EV-F-038
- id: MIX-F-011
  workload: On-demand Kafka item search
  per_replica_behavior: one temporary consumer per request on the request thread
  n_replicas_one_region: no shared state; load scales with requests
  two_active_regions_target: each region reads its configured cluster
  source_active_standby: same
  duplicate_side_effects: none
  evidence_refs:
  - EV-F-013
  - EV-F-061
```

```yaml
scan_counts:
  file_path_prefix_omitted: source/src/main/java/com/albertsons/meitem/
  counts:
    at_scheduled_annotations:
      count: 0
      files: []
    at_enable_scheduling:
      count: 0
      files: []
    at_enable_async:
      count: 0
      files: []
    at_async_annotations:
      count: 0
      files: []
    task_scheduler_refs:
      count: 0
      files: []
    thread_pool_task_executor_refs:
      count: 0
      files: []
    thread_pool_task_scheduler_refs:
      count: 0
      files: []
    scheduled_executor_service_refs:
      count: 0
      files: []
    executors_factory_calls:
      count: 1
      files:
      - goldenrecord/service/HealthClaimsComparisonService.java
    executor_service_refs:
      count: 2
      files:
      - goldenrecord/service/HealthClaimsComparisonService.java
    new_thread_constructions:
      count: 4
      files:
      - goldenrecord/config/MongoDbConfiguration.java
      - goldenrecord/service/HealthClaimsComparisonService.java
      - goldenrecord/service/KafkaMessageCountService.java
    completable_future_async_calls:
      count: 6
      files:
      - goldenrecord/controller/GoldenItemRecordController.java
      - goldenrecord/service/GoldenItemRecordService.java
      - goldenrecord/service/HealthClaimsComparisonService.java
    parallel_stream_calls:
      count: 1
      files:
      - goldenrecord/service/ODSRecordService.java
    at_post_construct:
      count: 1
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    at_pre_destroy:
      count: 1
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    application_runner_refs:
      count: 4
      files:
      - goldenrecord/config/MongoDbConfiguration.java
    command_line_runner_refs:
      count: 0
      files: []
    lifecycle_or_smart_lifecycle_refs:
      count: 0
      files: []
    at_event_listener:
      count: 0
      files: []
    application_ready_event_refs:
      count: 0
      files: []
    context_closed_event_refs:
      count: 0
      files: []
    disposable_bean_refs:
      count: 0
      files: []
    initializing_bean_refs:
      count: 0
      files: []
    jvm_shutdown_hooks:
      count: 0
      files: []
    java_util_timer:
      count: 0
      files: []
    spring_cache_annotations:
      count: 5
      files:
      - MeitemGoldenRecStatsApplication.java
      - goldenrecord/controller/GoldenItemRecordController.java
    caffeine_refs:
      count: 0
      files: []
    concurrent_hash_map_refs:
      count: 23
      files:
      - goldenrecord/service/GoldenItemRecordService.java
      - goldenrecord/service/HealthClaimsComparisonService.java
      - goldenrecord/service/KafkaMessageCountService.java
      - goldenrecord/service/ODSRecordService.java
    atomic_type_refs:
      count: 13
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    volatile_fields:
      count: 6
      files:
      - goldenrecord/service/GoldenItemRecordService.java
      - goldenrecord/service/LegacyEgOAuthTokenService.java
    synchronized_keywords:
      count: 1
      files:
      - goldenrecord/service/LegacyEgOAuthTokenService.java
    shedlock_or_lock_provider_refs:
      count: 0
      files: []
    reentrant_lock_semaphore_latch_refs:
      count: 0
      files: []
    leader_election_refs:
      count: 0
      files: []
    thread_sleep_calls:
      count: 2
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    interrupt_refs:
      count: 2
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    executor_shutdown_or_await_calls:
      count: 1
      files:
      - goldenrecord/service/ODSRecordService.java
    report_email_enabled_readers:
      count: 0
      files: []
    user_report_cron_readers:
      count: 0
      files: []
    index_creation_calls:
      count: 0
      files: []
    health_indicator_types:
      count: 0
      files: []
    cache_evict_annotations:
      count: 0
      files: []
    executor_bean_methods:
      count: 0
      files: []
    region_zone_tokens:
      count: 0
      files: []
    topic_last_poll_reads:
      count: 0
      files: []
    topic_last_poll_refs:
      count: 4
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    shedlock_usage:
      count: 0
      files: []
    wakeup_calls:
      count: 0
      files: []
    join_or_await_termination:
      count: 2
      files:
      - goldenrecord/controller/GoldenItemRecordController.java
    virtual_threads:
      count: 0
      files: []
    role_or_leader_gate_tokens:
      count: 0
      files: []
    timezone_la:
      count: 23
      files:
      - goldenrecord/controller/DivisionExpansionController.java
      - goldenrecord/controller/ItemOverviewController.java
      - goldenrecord/controller/KafkaController.java
      - goldenrecord/service/EmailReportService.java
      - goldenrecord/service/KafkaMessageCountService.java
    offset_commit_calls:
      count: 0
      files: []
  application_yml_absent_key_prefixes:
    server.shutdown: absent
    spring.lifecycle: absent
    spring.task: absent
    spring.cache: absent
    spring.threads: absent
    spring.main: absent
    spring.data.mongodb: absent
    management.endpoint.health.group: absent
    region: absent
  application_yml_flattened_key_count: 57
  application_yml_lines_with_region_tokens:
  - 63
  notes:
  - region_zone_tokens counts only main Java; America/Los_Angeles is a display time zone for report timestamps, not region selection.
  - 'completable_future_async_calls counts supplyAsync call lines (6): 2 in GoldenItemRecordController, 1 in GoldenItemRecordService, 3 in HealthClaimsComparisonService.'
  - 'new_thread_constructions (4): two Kafka loop threads, one warm-up thread, one ThreadFactory lambda inside HealthClaimsComparisonService.'
  - shedlock_usage in main Java is 0 while the build declares two ShedLock artifacts (EV-F-056).
  - 'Reference counts (application_runner_refs, concurrent_hash_map_refs, atomic_type_refs, executor_service_refs) include import lines: application_runner_refs 4 is 1 import plus 3 runner bean methods; spring_cache_annotations 5 is 1 @EnableCaching plus 4 @Cacheable.'
  - enclosing_method spans under scheduled_workloads describe whole methods and may exceed 60 lines; cited evidence items stay within 60 lines.
```

## Observability

```yaml
observability_B:
  logging_framework: SLF4J with Spring Boot default Logback (spring-boot-starter-logging via starters); no logback.xml, logback-spring.xml or log4j2 file in the repository
  logging_keys_in_application_yml: none (no logging.level, logging.pattern or logging.structured keys); the local example sets com.mongodb and io.netty to WARN
  logger_declaring_main_files: 29
  logger_call_sites:
    total: 255
    by_level:
      info: 139
      error: 59
      warn: 53
      debug: 4
    files: 28
    pattern: log/logger/LOGGER .trace/.debug/.info/.warn/.error( on non-comment lines
  system_out_print_lines: 2
  mdc_or_correlation_id_usage_files: 0
  micrometer_meter_registry_usage_files: 0
  custom_health_indicator_files: 0
  actuator_exposure: health, info, prometheus, metrics under /management
  prometheus_registry_dependency: not declared (no micrometer-registry-prometheus); the prometheus id in the exposure list has no backing registry dependency
  tracing: no Micrometer tracing bridge declared; OpenTelemetry Java agent jar 1.32.0 is present in source/libs and source root; attachment is outside enabled domains
  profiling_agent: pyroscope.jar Java agent present in source/libs; attachment is outside enabled domains
  region_or_zone_tags: none in metrics or logs (no management.metrics.tags or observation key-values; region tokens in main code are only America/Los_Angeles ZoneId display formatting)
  git_properties: com.gorylenko.gradle-git-properties plugin generates git.properties; management.info.env.enabled true (topic G owns info/health)
  notable_log_content: AdminClient creation logs bootstrap servers; login success and failure print the submitted username to stdout
  evidence_refs:
  - EV-B-075
  - EV-B-076
  - EV-B-074
  - EV-B-073
  - EV-B-040
  - EV-B-042
  - EV-B-049
  - EV-B-001
```

```yaml
kafka_health_telemetry_tests:
  kafka_health_indicator: false
  micrometer_kafka_metrics: false
  lag_metric: false
  token_counts:
    HealthIndicator: 0
    MeterRegistry: 0
    KafkaClientMetrics: 0
  readiness_participation: none; consumer failure or lag is not reflected in actuator health
  logging: INFO on start and catch-up completion; WARN with exception message on consumer restart
  http_freshness_fields: cacheFresh and refreshInProgress in image-change responses
  unused_signal: topicLastPollMs is written and never read
  tests:
    test_java_files: 0
    kafka_test_libraries_declared: false
    test_yaml_kafka_keys_bound_by_main_code: false
  evidence:
  - EV-D-033
  - EV-D-040
  - EV-D-022
```

## Test Coverage

The repository has zero Java test classes. `application-test.yml` belongs to another application's key families and is never loaded by main code; credential-bearing values in it are cited by line only. Health test facts are in `health_and_probe_inventory.health_related_tests`.

```yaml
test_coverage:
  test_source_tree:
    root: source/src/test
    files:
    - source/src/test/resources/application-test.yml
    java_test_files: 0
    scan_basis: os.walk of source/src/test and of the whole source tree for *Test.java, *Tests.java, *IT.java
  test_resources:
    file: source/src/test/resources/application-test.yml
    top_level_keys:
    - logging
    - mongodb
    - mongo-collection
    - spring.mvc
    - server.servlet
    - togglz
    - management
    - partner-domain-service-host
    - ENV_PROFILES_ACTIVE
    - subscription-key
    - userReportAzureBlob*
    - sasToken
    - user.report
    - kafka
    - app
    - de.flapdoodle
    production_key_alignment: none of meitemgoldenrecord.*, meitemdev.*, spring.mail.*, goldenrecord.publish.*, eg.auth.*, kafka.connection.* appears; the file is never loaded because no test class exists
    credential_lines: mongodb.password (line 9), userReportAzureBlobConnectionString (line 72), sasToken (line 75), kafka.consumer.password (line 103) hold literal values; not reproduced
    evidence_refs:
    - EV-E-047
    - EV-E-048
    - EV-E-049
    - EV-E-050
  build_test_configuration:
    test_dependencies: EV-E-043
    test_task: JUnit Platform, no filters or timeouts (EV-E-046)
    coverage_exclusions: JaCoCo excludes the whole goldenrecord package; Sonar excludes all Java (EV-E-044, EV-E-045)
  resiliency_test_inventory:
    fault_injection_tests: absent
    timeout_tests: absent
    retry_tests: absent
    health_or_probe_tests: absent
    http_client_stub_tests: absent
    smtp_tests: absent
    basis: zero Java test files under source/ (os.walk); no WireMock, MockWebServer, GreenMail, Testcontainers, or Toxiproxy dependency
  test_named_production_artifacts:
  - artifact: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/TestController.java
    role: production controller serving GET /test
    evidence_refs:
    - EV-E-053
  - artifact: source/create_test_user.py
    role: standalone Python helper that inserts test users into userprofiles with hard-coded MongoDB credentials (not part of the build)
    evidence_refs:
    - EV-E-051
    - EV-E-052
  - artifact: source/src/main/java/com/albertsons/meitem/goldenrecord/service/test.code-workspace
    role: VS Code workspace file inside the main source tree; not compiled
    evidence_refs: []
```

```yaml
test_config_keys_B:
  file: source/src/test/resources/application-test.yml
  values_recorded: false
  redaction_notice: credential-bearing values present (mongodb.password, userReportAzureBlobConnectionString, sasToken, kafka.consumer.password, app.msp-userprofile.jaasTemplate); never reproduced
  main_code_readers: none of these key families (togglz, userReportAzureBlob, kafka.consumer, app.msp-userprofile, mongodb.*) is read by main code; the file resembles configuration from another application
  key_count: 62
  keys:
  - {line: 3, key: logging.level.root}
  - {line: 5, key: mongodb.urlPrefix}
  - {line: 6, key: mongodb.name}
  - {line: 7, key: mongodb.host}
  - {line: 8, key: mongodb.username}
  - {line: 9, key: mongodb.password}
  - {line: 11, key: mongo-collection}
  - {line: 16, key: spring.mvc.pathmatch.matching-strategy}
  - {line: 19, key: server.servlet.context-path}
  - {line: 21, key: togglz.enabled}
  - {line: 22, key: togglz.feature-enums}
  - {line: 23, key: togglz.feature-manager-name}
  - {line: 26, key: togglz.cache.enabled}
  - {line: 27, key: togglz.cache.time-to-live}
  - {line: 28, key: togglz.cache.time-unit}
  - {line: 30, key: togglz.console.enabled}
  - {line: 31, key: togglz.console.secured}
  - {line: 32, key: togglz.console.path}
  - {line: 34, key: togglz.console.use-management-port}
  - {line: 35, key: togglz.console.validate-c-s-r-f-token}
  - {line: 37, key: togglz.endpoint.id}
  - {line: 38, key: togglz.endpoint.enabled}
  - {line: 39, key: togglz.endpoint.sensitive}
  - {line: 45, key: management.endpoints.web.exposure.include}
  - {line: 46, key: management.endpoints.web.base-path}
  - {line: 48, key: management.endpoints.health.show-details}
  - {line: 50, key: management.endpoints.health.diskspace.enabled}
  - {line: 53, key: management.endpoints.health.status.http-mapping.UP}
  - {line: 54, key: management.endpoints.health.status.http-mapping.UNKNOWN}
  - {line: 55, key: management.endpoints.health.status.http-mapping.DOWN}
  - {line: 56, key: management.endpoints.health.status.http-mapping.OUT_OF_SERVICE}
  - {line: 59, key: management.info.env.enabled}
  - {line: 62, key: management.health.diskspace.enabled}
  - {line: 64, key: management.health.probes.enabled}
  - {line: 66, key: partner-domain-service-host}
  - {line: 67, key: ENV_PROFILES_ACTIVE}
  - {line: 70, key: subscription-key.authorized-users}
  - {line: 72, key: userReportAzureBlobConnectionString}
  - {line: 73, key: userReportAzureBlobContainerName}
  - {line: 74, key: userReportAzureBlobFolderName}
  - {line: 75, key: sasToken}
  - {line: 78, key: user.report.cron}
  - {line: 79, key: user.report.minutesToBackTrace}
  - {line: 83, key: kafka.producer.bootstrap-servers}
  - {line: 85, key: kafka.backoff.interval}
  - {line: 86, key: kafka.backoff.max_failure}
  - {line: 88, key: kafka.group.id}
  - {line: 91, key: kafka.max.poll.interval}
  - {line: 92, key: kafka.max.poll.records}
  - {line: 94, key: kafka.session.timeout}
  - {line: 96, key: kafka.heartbeat.interval}
  - {line: 98, key: kafka.request.timeout}
  - {line: 100, key: kafka.factory.concurrancy}
  - {line: 102, key: kafka.consumer.username}
  - {line: 103, key: kafka.consumer.password}
  - {line: 105, key: kafka.security.protocol}
  - {line: 106, key: kafka.security.mechanism}
  - {line: 110, key: kafka.user.report.batch.size}
  - {line: 114, key: app.msp-userprofile.topic}
  - {line: 116, key: app.msp-userprofile.producer.group}
  - {line: 117, key: app.msp-userprofile.jaasTemplate}
  - {line: 122, key: de.flapdoodle.mongodb.embedded.version}
```

## External Configuration Sources

No Spring Cloud Config client was detected and no external configuration source is declared. The effective configuration lists all 57 application.yml leaf keys from topic B with repo_owned or unresolved provenance. `application-local.yml.example` (packaged into the jar) and `application-test.yml` contain literal credential values; they are recorded by path and line only.

```yaml
external_configuration_resolution:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  config_client_detected: false
  detection_evidence: []
  sources: []
  effective_configuration_scope_note: All 57 application.yml leaf keys from topic B (configuration_entries_B); provenance repo_owned or unresolved; credential and address values redacted
  effective_configuration:
  - id: CFG-B-001
    key: server.servlet.context-path
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 3
      end_line: 3
      status: exact
    value: /msp-golden-record
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-025
  - id: CFG-B-002
    key: server.port
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 4
      end_line: 4
      status: exact
    value: '8080'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default 8080) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-025
  - id: CFG-B-003
    key: spring.profiles.active
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 7
      end_line: 7
      status: exact
    value: ${SPRING_PROFILES_ACTIVE:}
    source_form: env_placeholder_with_empty_default
    env_var: SPRING_PROFILES_ACTIVE
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-026
  - id: CFG-B-004
    key: spring.application.name
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 9
      end_line: 9
      status: exact
    value: meitem-golden-rec-stats
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-027
  - id: CFG-B-005
    key: spring.session.store-type
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 11
      end_line: 11
      status: exact
    value: mongodb
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-028
  - id: CFG-B-006
    key: spring.session.timeout
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 12
      end_line: 12
      status: exact
    value: 30m
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-028
  - id: CFG-B-007
    key: spring.session.mongodb.collection-name
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 14
      end_line: 14
      status: exact
    value: user_sessions
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default "sessions") in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-028
  - id: CFG-B-008
    key: spring.security.user.name
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 17
      end_line: 17
      status: exact
    value: redacted; placeholder SPRING_SECURITY_USER_NAME with a literal default
    source_form: env_placeholder_with_default
    env_var: SPRING_SECURITY_USER_NAME
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default "user") in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-029
  - id: CFG-B-009
    key: spring.security.user.password
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 18
      end_line: 18
      status: exact
    value: redacted; placeholder SPRING_SECURITY_USER_PASSWORD with a literal default
    source_form: env_placeholder_with_default
    env_var: SPRING_SECURITY_USER_PASSWORD
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-029
  - id: CFG-B-010
    key: spring.mail.host
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 20
      end_line: 20
      status: exact
    value: ${MAIL_SMTP_HOST:mailrouter.safeway.com}
    source_form: env_placeholder_with_default
    env_var: MAIL_SMTP_HOST
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-030
  - id: CFG-B-011
    key: spring.mail.port
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 21
      end_line: 21
      status: exact
    value: ${MAIL_SMTP_PORT:25}
    source_form: env_placeholder_with_default
    env_var: MAIL_SMTP_PORT
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-030
  - id: CFG-B-012
    key: spring.mail.username
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 22
      end_line: 22
      status: exact
    value: redacted; placeholder MAIL_SMTP_USERNAME with a literal default
    source_form: env_placeholder_with_default
    env_var: MAIL_SMTP_USERNAME
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-030
  - id: CFG-B-013
    key: spring.mail.password
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 23
      end_line: 23
      status: exact
    value: redacted; placeholder MAIL_SMTP_PASSWORD with empty default
    source_form: env_placeholder_with_empty_default
    env_var: MAIL_SMTP_PASSWORD
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-030
  - id: CFG-B-014
    key: spring.mail.properties.mail.smtp.auth
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 25
      end_line: 25
      status: exact
    value: ${MAIL_SMTP_AUTH:false}
    source_form: env_placeholder_with_default
    env_var: MAIL_SMTP_AUTH
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: map entry under spring.mail.properties in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-030
  - id: CFG-B-015
    key: spring.mail.properties.mail.smtp.starttls.enable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 26
      end_line: 26
      status: exact
    value: ${MAIL_SMTP_STARTTLS:false}
    source_form: env_placeholder_with_default
    env_var: MAIL_SMTP_STARTTLS
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: map entry under spring.mail.properties in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-030
  - id: CFG-B-016
    key: spring.mail.properties.mail.smtp.connectiontimeout
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 27
      end_line: 27
      status: exact
    value: '5000'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: map entry under spring.mail.properties in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-030
  - id: CFG-B-017
    key: spring.mail.properties.mail.smtp.timeout
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 28
      end_line: 28
      status: exact
    value: '5000'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: map entry under spring.mail.properties in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-030
  - id: CFG-B-018
    key: meitemgoldenrecord.mongodb.urlPrefix
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 32
      end_line: 32
      status: exact
    value: ${MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX}
    source_form: env_placeholder_without_default
    env_var: MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemGoldenRecordPropertiesConfig
    reader_evidence_refs:
    - EV-B-103
    overridden_values: []
    evidence_ref: EV-B-031
  - id: CFG-B-019
    key: meitemgoldenrecord.mongodb.database
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 33
      end_line: 33
      status: exact
    value: ${MEITEM_GOLDENRECORD_MONGODB_DBNAME}
    source_form: env_placeholder_without_default
    env_var: MEITEM_GOLDENRECORD_MONGODB_DBNAME
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemGoldenRecordPropertiesConfig
    reader_evidence_refs:
    - EV-B-103
    overridden_values: []
    evidence_ref: EV-B-031
  - id: CFG-B-020
    key: meitemgoldenrecord.mongodb.host
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 34
      end_line: 34
      status: exact
    value: ${MEITEM_GOLDENRECORD_MONGODB_HOST}
    source_form: env_placeholder_without_default
    env_var: MEITEM_GOLDENRECORD_MONGODB_HOST
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemGoldenRecordPropertiesConfig
    reader_evidence_refs:
    - EV-B-103
    overridden_values: []
    evidence_ref: EV-B-031
  - id: CFG-B-021
    key: meitemgoldenrecord.mongodb.username
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 35
      end_line: 35
      status: exact
    value: redacted; placeholder MEITEM_GOLDENRECORD_MONGODB_USER_NAME
    source_form: env_placeholder_without_default
    env_var: MEITEM_GOLDENRECORD_MONGODB_USER_NAME
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemGoldenRecordPropertiesConfig
    reader_evidence_refs:
    - EV-B-103
    overridden_values: []
    evidence_ref: EV-B-031
  - id: CFG-B-022
    key: meitemgoldenrecord.mongodb.password
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 36
      end_line: 36
      status: exact
    value: redacted; placeholder MEITEM_GOLDENRECORD_MONGODB_PWD
    source_form: env_placeholder_without_default
    env_var: MEITEM_GOLDENRECORD_MONGODB_PWD
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemGoldenRecordPropertiesConfig
    reader_evidence_refs:
    - EV-B-103
    overridden_values: []
    evidence_ref: EV-B-031
  - id: CFG-B-023
    key: mongo-collection
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 37
      end_line: 37
      status: exact
    value: gr_goldenitemrecord
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: no main-code reader found by script
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-032
  - id: CFG-B-024
    key: report.email.from
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 41
      end_line: 41
      status: exact
    value: redacted; placeholder REPORT_EMAIL_FROM with a literal address default
    source_form: env_placeholder_with_default
    env_var: REPORT_EMAIL_FROM
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: EmailReportService @Value
    reader_evidence_refs:
    - EV-B-095
    overridden_values: []
    evidence_ref: EV-B-033
  - id: CFG-B-025
    key: report.email.enabled
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 42
      end_line: 42
      status: exact
    value: ${REPORT_EMAIL_ENABLED:true}
    source_form: env_placeholder_with_default
    env_var: REPORT_EMAIL_ENABLED
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: no main-code reader found by script
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-033
  - id: CFG-B-026
    key: simsdb2.enabled
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 45
      end_line: 45
      status: exact
    value: ${SIMS_DB2_ENABLED:false}
    source_form: env_placeholder_with_default
    env_var: SIMS_DB2_ENABLED
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: SimsDb2PropertiesConfig
    reader_evidence_refs:
    - EV-B-105
    overridden_values: []
    evidence_ref: EV-B-034
  - id: CFG-B-027
    key: simsdb2.url
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 46
      end_line: 46
      status: exact
    value: ${SIMS_DB2_URL:}
    source_form: env_placeholder_with_empty_default
    env_var: SIMS_DB2_URL
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: SimsDb2PropertiesConfig
    reader_evidence_refs:
    - EV-B-105
    overridden_values: []
    evidence_ref: EV-B-034
  - id: CFG-B-028
    key: simsdb2.username
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 47
      end_line: 47
      status: exact
    value: redacted; placeholder SIMS_DB2_USERNAME with empty default
    source_form: env_placeholder_with_empty_default
    env_var: SIMS_DB2_USERNAME
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: SimsDb2PropertiesConfig
    reader_evidence_refs:
    - EV-B-105
    overridden_values: []
    evidence_ref: EV-B-034
  - id: CFG-B-029
    key: simsdb2.password
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 48
      end_line: 48
      status: exact
    value: redacted; placeholder SIMS_DB2_PASSWORD with empty default
    source_form: env_placeholder_with_empty_default
    env_var: SIMS_DB2_PASSWORD
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: SimsDb2PropertiesConfig
    reader_evidence_refs:
    - EV-B-105
    overridden_values: []
    evidence_ref: EV-B-034
  - id: CFG-B-030
    key: meitemdev.mongodb.urlPrefix
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 52
      end_line: 52
      status: exact
    value: ${MEITEM_SOURCE_MONGODB_URL_PREFIX}
    source_form: env_placeholder_without_default
    env_var: MEITEM_SOURCE_MONGODB_URL_PREFIX
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemDevPropertiesConfig
    reader_evidence_refs:
    - EV-B-104
    overridden_values: []
    evidence_ref: EV-B-035
  - id: CFG-B-031
    key: meitemdev.mongodb.database
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 53
      end_line: 53
      status: exact
    value: ${MEITEM_SOURCE_MONGODB_DBNAME}
    source_form: env_placeholder_without_default
    env_var: MEITEM_SOURCE_MONGODB_DBNAME
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemDevPropertiesConfig
    reader_evidence_refs:
    - EV-B-104
    overridden_values: []
    evidence_ref: EV-B-035
  - id: CFG-B-032
    key: meitemdev.mongodb.host
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 54
      end_line: 54
      status: exact
    value: ${MEITEM_SOURCE_MONGODB_HOST}
    source_form: env_placeholder_without_default
    env_var: MEITEM_SOURCE_MONGODB_HOST
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemDevPropertiesConfig
    reader_evidence_refs:
    - EV-B-104
    overridden_values: []
    evidence_ref: EV-B-035
  - id: CFG-B-033
    key: meitemdev.mongodb.username
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 55
      end_line: 55
      status: exact
    value: redacted; placeholder MEITEM_SOURCE_MONGODB_USER_NAME
    source_form: env_placeholder_without_default
    env_var: MEITEM_SOURCE_MONGODB_USER_NAME
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemDevPropertiesConfig
    reader_evidence_refs:
    - EV-B-104
    overridden_values: []
    evidence_ref: EV-B-035
  - id: CFG-B-034
    key: meitemdev.mongodb.password
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 56
      end_line: 56
      status: exact
    value: redacted; placeholder MEITEM_SOURCE_MONGODB_PWD
    source_form: env_placeholder_without_default
    env_var: MEITEM_SOURCE_MONGODB_PWD
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: MeitemDevPropertiesConfig
    reader_evidence_refs:
    - EV-B-104
    overridden_values: []
    evidence_ref: EV-B-035
  - id: CFG-B-035
    key: goldenrecord.publish.base-url
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 63
      end_line: 63
      status: exact
    value: ${GOLDENRECORD_PUBLISH_BASE_URL:https://meitem.dev.westus.aks.az.albertsons.com}
    source_form: env_placeholder_with_default
    env_var: GOLDENRECORD_PUBLISH_BASE_URL
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: GoldenRecordPublishConfig
    reader_evidence_refs:
    - EV-B-101
    overridden_values: []
    evidence_ref: EV-B-036
  - id: CFG-B-036
    key: goldenrecord.publish.context-path
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 64
      end_line: 64
      status: exact
    value: ${GOLDENRECORD_PUBLISH_CONTEXT_PATH:/enterpriseomniitem/itemgoldenrecord}
    source_form: env_placeholder_with_default
    env_var: GOLDENRECORD_PUBLISH_CONTEXT_PATH
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: GoldenRecordPublishConfig
    reader_evidence_refs:
    - EV-B-101
    overridden_values: []
    evidence_ref: EV-B-036
  - id: CFG-B-037
    key: eg.auth.egTokenGenerationUrl
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 68
      end_line: 68
      status: exact
    value: ${EG_TOKEN_GENERATION_URL:}
    source_form: env_placeholder_with_empty_default
    env_var: EG_TOKEN_GENERATION_URL
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: LegacyEgAuthConfig
    reader_evidence_refs:
    - EV-B-102
    overridden_values: []
    evidence_ref: EV-B-037
  - id: CFG-B-038
    key: eg.auth.egTokenClientId
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 69
      end_line: 69
      status: exact
    value: redacted; placeholder EG_TOKEN_CLIENT_ID with empty default
    source_form: env_placeholder_with_empty_default
    env_var: EG_TOKEN_CLIENT_ID
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: LegacyEgAuthConfig
    reader_evidence_refs:
    - EV-B-102
    overridden_values: []
    evidence_ref: EV-B-037
  - id: CFG-B-039
    key: eg.auth.egTokenClientSecret
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 70
      end_line: 70
      status: exact
    value: redacted; placeholder EG_TOKEN_CLIENT_SECRET with empty default
    source_form: env_placeholder_with_empty_default
    env_var: EG_TOKEN_CLIENT_SECRET
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: LegacyEgAuthConfig
    reader_evidence_refs:
    - EV-B-102
    overridden_values: []
    evidence_ref: EV-B-037
  - id: CFG-B-040
    key: kafka.connection.bootstrap-servers
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 75
      end_line: 75
      status: exact
    value: ${KAFKA_BOOTSTRAP_SERVERS}
    source_form: env_placeholder_without_default
    env_var: KAFKA_BOOTSTRAP_SERVERS
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: KafkaConnectionConfig
    reader_evidence_refs:
    - EV-B-100
    overridden_values: []
    evidence_ref: EV-B-038
  - id: CFG-B-041
    key: kafka.connection.sasl-mechanism
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 76
      end_line: 76
      status: exact
    value: ${KAFKA_SASL_MECHANISM:SCRAM-SHA-512}
    source_form: env_placeholder_with_default
    env_var: KAFKA_SASL_MECHANISM
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: KafkaConnectionConfig
    reader_evidence_refs:
    - EV-B-100
    overridden_values: []
    evidence_ref: EV-B-038
  - id: CFG-B-042
    key: kafka.connection.security-protocol
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 77
      end_line: 77
      status: exact
    value: ${KAFKA_SECURITY_PROTOCOL:SASL_SSL}
    source_form: env_placeholder_with_default
    env_var: KAFKA_SECURITY_PROTOCOL
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: KafkaConnectionConfig
    reader_evidence_refs:
    - EV-B-100
    overridden_values: []
    evidence_ref: EV-B-038
  - id: CFG-B-043
    key: kafka.connection.username
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 78
      end_line: 78
      status: exact
    value: redacted; placeholder KAFKA_USERNAME
    source_form: env_placeholder_without_default
    env_var: KAFKA_USERNAME
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: KafkaConnectionConfig
    reader_evidence_refs:
    - EV-B-100
    overridden_values: []
    evidence_ref: EV-B-038
  - id: CFG-B-044
    key: kafka.connection.password
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 79
      end_line: 79
      status: exact
    value: redacted; placeholder KAFKA_PASSWORD
    source_form: env_placeholder_without_default
    env_var: KAFKA_PASSWORD
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: KafkaConnectionConfig
    reader_evidence_refs:
    - EV-B-100
    overridden_values: []
    evidence_ref: EV-B-038
  - id: CFG-B-045
    key: kafka.connection.topic.golden-publish-cdc
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 81
      end_line: 81
      status: exact
    value: ${GOLDEN_PUBLISH_CDC_TOPIC}
    source_form: env_placeholder_without_default
    env_var: GOLDEN_PUBLISH_CDC_TOPIC
    provenance: unresolved
    source_id: not_applicable
    binding: application property
    reader: KafkaMessageCountService @Value
    reader_evidence_refs:
    - EV-B-096
    overridden_values: []
    evidence_ref: EV-B-038
  - id: CFG-B-046
    key: legacy.attributes.path
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 86
      end_line: 86
      status: exact
    value: classpath:GRAttributesFromLegacyEG.xlsx
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: application property
    reader: LegacyEGAttributesService @Value
    reader_evidence_refs:
    - EV-B-097
    overridden_values: []
    evidence_ref: EV-B-039
  - id: CFG-B-047
    key: management.endpoints.web.exposure.include
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 92
      end_line: 92
      status: exact
    value: '[health, info, prometheus, metrics]'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-actuator-autoconfigure, default ["health"]) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-040
  - id: CFG-B-048
    key: management.endpoints.web.base-path
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 93
      end_line: 93
      status: exact
    value: /management
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-actuator-autoconfigure, default "/actuator") in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-040
  - id: CFG-B-049
    key: management.endpoints.health.show-details
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 95
      end_line: 95
      status: exact
    value: always
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-041
  - id: CFG-B-050
    key: management.endpoints.health.diskspace.enabled
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 97
      end_line: 97
      status: exact
    value: 'false'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-041
  - id: CFG-B-051
    key: management.endpoints.health.status.http-mapping.UP
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 100
      end_line: 100
      status: exact
    value: '200'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-041
  - id: CFG-B-052
    key: management.endpoints.health.status.http-mapping.UNKNOWN
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 101
      end_line: 101
      status: exact
    value: '400'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-041
  - id: CFG-B-053
    key: management.endpoints.health.status.http-mapping.DOWN
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 102
      end_line: 102
      status: exact
    value: '500'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-041
  - id: CFG-B-054
    key: management.endpoints.health.status.http-mapping.OUT_OF_SERVICE
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 103
      end_line: 103
      status: exact
    value: '503'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-041
  - id: CFG-B-055
    key: management.info.env.enabled
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 106
      end_line: 106
      status: exact
    value: 'true'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-actuator-autoconfigure, default false) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-042
  - id: CFG-B-056
    key: management.health.diskspace.enabled
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 109
      end_line: 109
      status: exact
    value: 'false'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: bound (spring-boot-actuator-autoconfigure, default true) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-043
  - id: CFG-B-057
    key: management.health.probes.enabled
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 111
      end_line: 111
      status: exact
    value: 'true'
    source_form: literal
    env_var: none
    provenance: repo_owned
    source_id: not_applicable
    binding: 'spring boot property: deprecated alias bound (spring-boot-actuator-autoconfigure, default false, replacement management.endpoint.health.probes.enabled) in 3.4.12 and 3.5.4 metadata'
    reader: spring boot auto-configuration
    reader_evidence_refs: []
    overridden_values: []
    evidence_ref: EV-B-043
  key_counts_by_provenance:
    repo_owned: 43
    config_server_local_equivalent: 0
    unresolved: 14
  conflicts: []
  inventory_exceptions: []
  validator_note: tools/validate_external_configuration_sources.py returned validated vacuously (no declared sources)
```

```yaml
external_configuration_detection:
  detection_observations:
  - signal_class: build
    signals:
    - spring-cloud-starter-config
    - spring-cloud-config-client
    hits: 0
    note: build.gradle sets springCloudVersion and springCloudGcpVersion ext values but declares no Spring Cloud dependency
    evidence_refs:
    - EV-A-144
  - signal_class: files
    signals:
    - bootstrap.yml
    - bootstrap.yaml
    - bootstrap.properties
    - bootstrap-{profile}.yml
    hits: 0
  - signal_class: configuration_keys
    signals:
    - 'spring.config.import: configserver:'
    - spring.cloud.config.*
    hits: 0
  - signal_class: resolution_inputs
    observed:
    - key: spring.profiles.active
      file: source/src/main/resources/application.yml
      line: 7
    - key: spring.application.name
      file: source/src/main/resources/application.yml
      line: 9
    evidence_refs:
    - EV-A-187
    - EV-A-186
  files_walked:
    yaml_config_files:
    - source/src/main/resources/application-local.yml.example [non_runtime_in_src_main]
    - source/src/main/resources/application.yml [production]
    - source/src/test/resources/application-test.yml [test]
    properties_files:
    - source/gradle/wrapper/gradle-wrapper.properties [build_tooling]
    - source/src/main/wro/wro.properties [production]
    gitignored_files_included: true
  declared_sources_in_scope_context: none (external_configuration_sources key absent; schema default [])
  credential_bearing_keys_with_in_file_defaults:
  - key: spring.security.user.password
    file: source/src/main/resources/application.yml
    note: environment placeholder with an in-file default value (redacted); topic B owns the key record
    evidence_refs:
    - EV-A-189
  config_mirrors_directory:
    path: application-context/config-mirrors
    contents:
    - README.md
    readme_summary: Generic cart-service mirror preparation instructions (copy authentic server-side files, complete CFG-SRC-001 declaration, run the validator, refresh Step 1 after changes); no mirror files present; refers to another application.
    uncertainty_ref: UNC-A-010
    evidence_refs:
    - EV-A-136
    - EV-A-137
    - EV-A-138
  validator_result:
    exit_code: 0
    status: validated
    sources: []
  evidence_refs:
  - EV-A-079
  - EV-A-080
  - EV-A-081
  - EV-A-049
```

```yaml
config_files_B:
- path: source/src/main/resources/application.yml
  role: production application configuration (only one)
  domain: application_configuration
  leaf_keys: 57
- path: source/src/main/resources/application-local.yml.example
  role: local example file; not loaded by Spring Boot (extension .example); packaged into the jar because it sits under src/main/resources
  domain: application_configuration (non-production example)
  evidence_refs:
  - EV-B-044
  - EV-B-045
  - EV-B-046
  - EV-B-047
  - EV-B-048
  - EV-B-049
  - EV-B-060
- path: source/src/main/resources/META-INF/additional-spring-configuration-metadata.json
  role: IDE metadata for custom keys (no runtime effect)
  domain: application_configuration
  evidence_refs:
  - EV-B-055
  - EV-B-056
- path: source/src/main/wro/wro.xml
  role: wro4j resource group definition; no wro4j plugin or webjar dependency in build.gradle
  domain: application_code (inert)
  evidence_refs:
  - EV-B-057
- path: source/src/main/wro/wro.properties
  role: wro4j processor settings
  domain: application_code (inert)
  evidence_refs:
  - EV-B-058
- path: source/src/test/resources/application-test.yml
  role: test configuration (keys listed, values never recorded)
  domain: tests
  evidence_refs:
  - EV-B-050
  - EV-B-051
  - EV-B-052
  - EV-B-053
  - EV-B-054
```

```yaml
external_configuration_B:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  config_client_detected: false
  detection_basis: no spring-cloud-starter-config or spring-cloud-config-client dependency, no bootstrap.yml/yaml/properties file, no spring.config.import or spring.cloud.config.* key in any repository configuration file (filesystem walk and token scan)
  declared_sources: assessment-scope-context.yml has no external_configuration_sources key; application-context/config-mirrors/ contains README.md only
  sources: []
  conflicts: []
  inventory_exceptions: []
```

```yaml
key_counts_by_provenance_B:
  repo_owned: 43
  config_server_local_equivalent: 0
  unresolved: 14
  total_leaf_keys: 57
```

```yaml
absent_configuration_keys_B:
  basis: key absent from every repository configuration file; framework default read from cached spring-boot 3.4.12 metadata
  keys:
  - {key: server.shutdown, present_in_repository_config: false, framework_default_3_4_12: '"graceful"', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.lifecycle.timeout-per-shutdown-phase, present_in_repository_config: false, framework_default_3_4_12: '"30s"', metadata_jar: spring-boot-autoconfigure}
  - {key: server.tomcat.threads.max, present_in_repository_config: false, framework_default_3_4_12: '200', metadata_jar: spring-boot-autoconfigure}
  - {key: server.tomcat.threads.min-spare, present_in_repository_config: false, framework_default_3_4_12: '10', metadata_jar: spring-boot-autoconfigure}
  - {key: server.tomcat.accept-count, present_in_repository_config: false, framework_default_3_4_12: '100', metadata_jar: spring-boot-autoconfigure}
  - {key: server.tomcat.max-connections, present_in_repository_config: false, framework_default_3_4_12: '8192', metadata_jar: spring-boot-autoconfigure}
  - {key: server.tomcat.connection-timeout, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure}
  - {key: server.tomcat.keep-alive-timeout, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure}
  - {key: server.forward-headers-strategy, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure}
  - {key: server.max-http-request-header-size, present_in_repository_config: false, framework_default_3_4_12: '"8KB"', metadata_jar: spring-boot-autoconfigure}
  - {key: server.servlet.session.timeout, present_in_repository_config: false, framework_default_3_4_12: '"30m"', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.session.servlet.filter-order, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.task.execution.pool.core-size, present_in_repository_config: false, framework_default_3_4_12: '8', metadata_jar: spring-boot-autoconfigure, note: applicationTaskExecutor is auto-configured but main code has no @EnableAsync; MVC async uses it when applicable}
  - {key: spring.task.execution.pool.max-size, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.task.execution.pool.queue-capacity, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.task.execution.shutdown.await-termination, present_in_repository_config: false, framework_default_3_4_12: 'false', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.task.execution.shutdown.await-termination-period, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.task.scheduling.pool.size, present_in_repository_config: false, framework_default_3_4_12: '1', metadata_jar: spring-boot-autoconfigure, note: no @EnableScheduling in main code; scheduler not created by the application}
  - {key: spring.task.scheduling.shutdown.await-termination, present_in_repository_config: false, framework_default_3_4_12: 'false', metadata_jar: spring-boot-autoconfigure, note: no @EnableScheduling in main code}
  - {key: spring.threads.virtual.enabled, present_in_repository_config: false, framework_default_3_4_12: 'false', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.mvc.async.request-timeout, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.cache.type, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure, note: '@EnableCaching with no CacheManager bean and no cache provider declared (UNC-B-003)'}
  - {key: spring.mail.test-connection, present_in_repository_config: false, framework_default_3_4_12: 'false', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.main.lazy-initialization, present_in_repository_config: false, framework_default_3_4_12: 'false', metadata_jar: spring-boot}
  - {key: spring.jmx.enabled, present_in_repository_config: false, framework_default_3_4_12: 'false', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.freemarker.suffix, present_in_repository_config: false, framework_default_3_4_12: '".ftlh"', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.freemarker.template-loader-path, present_in_repository_config: false, framework_default_3_4_12: '["classpath:/templates/"]', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.freemarker.cache, present_in_repository_config: false, framework_default_3_4_12: 'false', metadata_jar: spring-boot-autoconfigure}
  - {key: spring.kafka.bootstrap-servers, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure, note: 'not applicable at runtime: spring-kafka is not declared, so Boot Kafka auto-configuration is inactive'}
  - {key: spring.data.mongodb.uri, present_in_repository_config: false, framework_default_3_4_12: '"mongodb://localhost/test"', metadata_jar: spring-boot-autoconfigure, note: 'not applicable at runtime: MongoAutoConfiguration and MongoDataAutoConfiguration are excluded on the main class'}
  - {key: spring.datasource.url, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-autoconfigure, note: 'not applicable at runtime: DataSourceAutoConfiguration is excluded on the main class'}
  - {key: management.endpoint.health.show-details, present_in_repository_config: false, framework_default_3_4_12: '"never"', metadata_jar: spring-boot-actuator-autoconfigure}
  - {key: management.endpoint.health.probes.enabled, present_in_repository_config: false, framework_default_3_4_12: 'false', metadata_jar: spring-boot-actuator-autoconfigure}
  - {key: management.endpoint.health.status.http-mapping, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-actuator-autoconfigure}
  - {key: management.health.mongo.enabled, present_in_repository_config: false, framework_default_3_4_12: 'true', metadata_jar: spring-boot-actuator-autoconfigure}
  - {key: management.health.mail.enabled, present_in_repository_config: false, framework_default_3_4_12: 'true', metadata_jar: spring-boot-actuator-autoconfigure}
  - {key: management.health.db.enabled, present_in_repository_config: false, framework_default_3_4_12: 'true', metadata_jar: spring-boot-actuator-autoconfigure}
  - {key: management.metrics.tags, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-actuator-autoconfigure}
  - {key: management.observations.key-values, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-actuator-autoconfigure}
  - {key: management.tracing.enabled, present_in_repository_config: false, framework_default_3_4_12: 'true', metadata_jar: spring-boot-actuator-autoconfigure, note: no Micrometer tracing bridge dependency is declared}
  - {key: management.otlp.tracing.endpoint, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot-actuator-autoconfigure, note: no Micrometer tracing bridge dependency is declared}
  - {key: management.prometheus.metrics.export.enabled, present_in_repository_config: false, framework_default_3_4_12: 'true', metadata_jar: spring-boot-actuator-autoconfigure, note: no Prometheus registry dependency is declared}
  - {key: logging.pattern.level, present_in_repository_config: false, framework_default_3_4_12: '"%5p"', metadata_jar: spring-boot}
  - {key: logging.pattern.console, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot}
  - {key: logging.structured.format.console, present_in_repository_config: false, framework_default_3_4_12: 'null', metadata_jar: spring-boot}
```

```yaml
library_metadata_basis_B:
  declared_boot_version: 3.4.13
  metadata_jars_read:
  - ~/.m2/repository/org/springframework/boot/spring-boot/3.4.12/spring-boot-3.4.12.jar
  - ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.4.12/spring-boot-autoconfigure-3.4.12.jar
  - ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
  - the same three artifacts at 3.5.4 (cross-check)
  not_cached:
  - spring-boot 3.4.13 artifacts
  - spring-session-data-mongodb and spring-session-core (any version)
  - com.ibm.db2:jcc
  - Gradle module cache (~/.gradle/caches/modules-2 absent)
  session_autoconfiguration_class_facts: spring-boot-autoconfigure-3.4.12.jar AutoConfiguration.imports lists SessionAutoConfiguration; MongoSessionConfiguration class constants reference ConditionalOnClass, ConditionalOnMissingBean(SessionRepository), ConditionalOnBean, MongoOperations, MongoIndexedSessionRepository and MongoSessionProperties; SessionAutoConfiguration orders itself after MongoDataAutoConfiguration
  version_bracket_note: every key checked has the same binding result in 3.4.12 and 3.5.4 metadata
```

```yaml
local_example_keys_B:
  file: source/src/main/resources/application-local.yml.example
  loaded_by_spring_boot: false
  packaged_into_jar: expected (src/main/resources default resource set; no exclude in build.gradle)
  literal_credential_values_present: true
  credential_value_handling: values of the security user password and both Mongo username/password pairs are literal strings; redacted here
  keys:
  - {line: 3, key: server.servlet.context-path, credential_shaped: false, value_recorded: false}
  - {line: 4, key: server.port, credential_shaped: false, value_recorded: false}
  - {line: 8, key: spring.application.name, credential_shaped: false, value_recorded: false}
  - {line: 10, key: spring.session.store-type, credential_shaped: false, value_recorded: false}
  - {line: 13, key: spring.security.user.name, credential_shaped: false, value_recorded: false}
  - {line: 14, key: spring.security.user.password, credential_shaped: true, value_recorded: false}
  - {line: 18, key: meitemgoldenrecord.mongodb.urlPrefix, credential_shaped: false, value_recorded: false}
  - {line: 19, key: meitemgoldenrecord.mongodb.database, credential_shaped: false, value_recorded: false}
  - {line: 20, key: meitemgoldenrecord.mongodb.host, credential_shaped: false, value_recorded: false}
  - {line: 21, key: meitemgoldenrecord.mongodb.username, credential_shaped: true, value_recorded: false}
  - {line: 22, key: meitemgoldenrecord.mongodb.password, credential_shaped: true, value_recorded: false}
  - {line: 23, key: mongo-collection, credential_shaped: false, value_recorded: false}
  - {line: 27, key: meitemdev.mongodb.urlPrefix, credential_shaped: false, value_recorded: false}
  - {line: 28, key: meitemdev.mongodb.database, credential_shaped: false, value_recorded: false}
  - {line: 29, key: meitemdev.mongodb.host, credential_shaped: false, value_recorded: false}
  - {line: 30, key: meitemdev.mongodb.username, credential_shaped: true, value_recorded: false}
  - {line: 31, key: meitemdev.mongodb.password, credential_shaped: true, value_recorded: false}
  - {line: 35, key: eg.auth.egTokenGenerationUrl, credential_shaped: false, value_recorded: false}
  - {line: 36, key: eg.auth.egTokenClientId, credential_shaped: true, value_recorded: false}
  - {line: 37, key: eg.auth.egTokenClientSecret, credential_shaped: true, value_recorded: false}
  - {line: 43, key: management.endpoints.web.exposure.include, credential_shaped: false, value_recorded: false}
  - {line: 44, key: management.endpoints.web.base-path, credential_shaped: false, value_recorded: false}
  - {line: 46, key: management.health.show-details, credential_shaped: false, value_recorded: false}
  - {line: 48, key: management.health.diskspace.enabled, credential_shaped: false, value_recorded: false}
  - {line: 50, key: management.health.probes.enabled, credential_shaped: false, value_recorded: false}
  - {line: 54, key: logging.level.com.mongodb, credential_shaped: false, value_recorded: false}
  - {line: 55, key: logging.level.io.netty, credential_shaped: false, value_recorded: false}
```

```yaml
secret_sources_B:
  credential_environment_variables:
  - EG_TOKEN_CLIENT_ID
  - EG_TOKEN_CLIENT_SECRET
  - KAFKA_PASSWORD
  - KAFKA_USERNAME
  - MAIL_SMTP_PASSWORD
  - MAIL_SMTP_USERNAME
  - MEITEM_GOLDENRECORD_MONGODB_PWD
  - MEITEM_GOLDENRECORD_MONGODB_USER_NAME
  - MEITEM_SOURCE_MONGODB_PWD
  - MEITEM_SOURCE_MONGODB_USER_NAME
  - SIMS_DB2_PASSWORD
  - SIMS_DB2_USERNAME
  - SPRING_SECURITY_USER_NAME
  - SPRING_SECURITY_USER_PASSWORD
  endpoint_environment_variables:
  - EG_TOKEN_GENERATION_URL
  - GOLDENRECORD_PUBLISH_BASE_URL
  - KAFKA_BOOTSTRAP_SERVERS
  - MAIL_SMTP_HOST
  - MEITEM_GOLDENRECORD_MONGODB_HOST
  - MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX
  - MEITEM_SOURCE_MONGODB_HOST
  - MEITEM_SOURCE_MONGODB_URL_PREFIX
  - SIMS_DB2_URL
  credential_placeholders_with_literal_defaults:
  - SPRING_SECURITY_USER_NAME
  - SPRING_SECURITY_USER_PASSWORD (default value redacted)
  credential_placeholders_with_empty_defaults:
  - MAIL_SMTP_PASSWORD
  - SIMS_DB2_USERNAME
  - SIMS_DB2_PASSWORD
  - EG_TOKEN_CLIENT_ID
  - EG_TOKEN_CLIENT_SECRET
  oauth_client_secret_source: EG_TOKEN_CLIENT_SECRET via eg.auth.egTokenClientSecret (LegacyEgAuthConfig)
  kafka_sasl_source: KAFKA_USERNAME and KAFKA_PASSWORD via kafka.connection.* (SCRAM JAAS string built in KafkaAdminConfig)
  key_vault_client_presence: 'none: filesystem walk of source/ (java, yml, yaml, gradle, properties, json, xml) found no azure-security-keyvault, SecretClient, spring-cloud-azure, spring.cloud.azure or AZURE_KEYVAULT token; azure-identity is declared but unused'
  context_expectation_note: approved context dependency_expectations lists keyvault as required while shared_service_assessment_scope marks keyvault out_of_scope (platform-side injection not in repository scope)
  literal_credentials_in_repository_files:
  - file: source/src/main/resources/application-local.yml.example
    keys: spring.security.user.password, meitemgoldenrecord.mongodb.username/password, meitemdev.mongodb.username/password
    values_recorded: false
    evidence_refs:
    - EV-B-045
    - EV-B-046
  - file: source/src/test/resources/application-test.yml
    keys: mongodb.password, userReportAzureBlobConnectionString, sasToken, kafka.consumer.password, app.msp-userprofile.jaasTemplate
    values_recorded: false
    evidence_refs:
    - EV-B-050
    - EV-B-053
    - EV-B-054
  injection_mechanism: environment variables; the kafka.connection comment names the Helm chart as the source of KAFKA_BOOTSTRAP_SERVERS (deployment_configuration disabled; EG-B-005)
  evidence_refs:
  - EV-B-031
  - EV-B-035
  - EV-B-038
  - EV-B-034
  - EV-B-030
  - EV-B-037
  - EV-B-029
  - EV-B-099
  - EV-B-102
```

```yaml
web_resources_B:
  openapi:
    library: springdoc-openapi-starter-webmvc-ui 2.8.14
    bean: OpenApiConfig.customOpenAPI (static info, 3 server URLs)
    springdoc_keys_in_config: none (defaults apply)
    swagger_annotated_files: 6
    access: springdoc paths fall under anyRequest permitAll
    springfox: declared only, no usage
    evidence_refs:
    - EV-B-107
    - EV-B-108
    - EV-B-008
  freemarker:
    starter: spring-boot-starter-freemarker
    freemarker_keys_in_config: none; framework defaults suffix .ftlh and template path classpath:/templates/
    templates:
    - path: source/src/main/resources/templates/golden-record-view.ftl
      size_bytes: 68542
      resolved_by_default_suffix: false
    - path: source/src/main/resources/templates/golden-record-view.ftlh
      size_bytes: 528823
      resolved_by_default_suffix: true
    - path: source/src/main/resources/templates/login.ftlh
      size_bytes: 7526
      resolved_by_default_suffix: true
    - path: source/src/main/resources/templates/login.html
      size_bytes: 6414
      resolved_by_default_suffix: false
    evidence_refs:
    - EV-B-109
    - EV-B-110
  static_resources:
  - path: source/src/main/resources/static/chatbot.png
    size_bytes: 16065
  wro4j_files: present but inert (no plugin)
  workspace_file_in_main_tree:
    path: source/src/main/java/com/albertsons/meitem/goldenrecord/service/test.code-workspace
    evidence_refs:
    - EV-B-061
```

## Historical PCF References

No Pivotal Cloud Foundry reference exists in the 136 scanned files. Informational only.

```yaml
historical_pcf_references:
  policy:
    path: grounding/exclusions/pcf-code-assessment-exclusion.md
    lifecycle_status: retired
    repository_reference_behavior: historical_information_only
    evidence_ref: EV-A-090
  files_scanned: 136
  disabled_domain_files_scanned_presence_only: 22
  manifest_files: []
  patterns:
  - manifest.yml
  - manifest.yaml
  - VCAP_
  - cloudfoundry
  - cloud foundry
  - pivotal
  - cf push
  - PCF (word)
  - java-cfenv
  - tanzu
  hits: []
  total_hits: 0
  classification: informational_only
  pcf_records_allowed: false
```

```yaml
pcf_hints_B:
  scan: VCAP_, cloudfoundry, cf push, PCF, manifest.yml over build.gradle, settings.gradle, application.yml, application-local.yml.example, application-test.yml, additional metadata JSON and all main Java files
  hits: []
  owner: topic A owns the repository-wide PCF scan
```

## Uncertainties

All evidence gaps and uncertainties from topics A-G, the composer adjustment, reconciliation and observation records, the resolved composer requests from topic A, and the unresolved items most relevant to Step 2.

```yaml
unresolved_items:
- ref: EG-G-001
  type: evidence_gap
  summary: Deployed probe paths, thresholds, terminationGracePeriodSeconds and preStop are externally owned; deployment_configuration disabled; nothing inferred
- ref: EG-G-002
  type: evidence_gap
  summary: Per-environment SIMS_DB2_ENABLED and MAIL_SMTP_HOST values decide whether the db indicator exists and which SMTP host the mail indicator contacts
  related:
  - UNC-C-005
- ref: EG-C-009
  type: evidence_gap
  summary: Whether the MEITEM source cluster belongs to the approved Atlas Global Cluster target (architecture question)
- ref: ibm-db2
  type: dependency_standard_gap
  summary: No registry entry; controls not_assessed_until_governance_resolved; conditional on simsdb2.enabled
- ref: smtp-mail
  type: dependency_standard_gap
  summary: No registry entry; controls not_assessed_until_governance_resolved
- ref: UNC-D-004
  type: uncertainty
  summary: Registry vocabulary for raw kafka-clients use; confluent-kafka activation rests on the normalized dependency ID (K10)
  related:
  - UNC-A-007
- ref: EG-D-002
  type: evidence_gap
  summary: Kafka hosting provider and cluster identity are not established by the repository
- ref: UNC-A-017
  type: uncertainty
  summary: Single literal topic MEITEM-GOLDEN-RECORD versus the design expecting both regional origin topics
- ref: UNC-A-001
  type: uncertainty
  summary: keyvault dependency_expectations required versus scope out_of_scope with no Key Vault client
- ref: UNC-A-009
  type: uncertainty
  summary: Scope context keys not declared by the scope schema
- ref: UNC-E-001
  type: uncertainty
  summary: Effective RestClient request factory and timeouts depend on the unresolved runtime classpath
  related:
  - EG-E-004
  - UNC-E-002
- ref: EG-A-001
  type: evidence_gap
  summary: Deployed Atlas zones, shards, electable nodes and quorum (deployed_topology_verified false)
  related:
  - EG-A-002
  - EG-D-003
- ref: EG-A-003
  type: evidence_gap
  summary: Authenticity of context and design approvals (approval_authenticity_verified false)
```

```yaml
composer_adjustments:
- id: ADJ-001
  what: 'Register block keys renamed to topic-suffixed names: A evidence->evidence_A; A evidence_gaps->evidence_gaps_A; A uncertainties->uncertainties_A; D evidence_items->evidence_D; D evidence_gaps->evidence_gaps_D; D uncertainties->uncertainties_D; F evidence->evidence_F; F evidence_gaps->evidence_gaps_F; F uncertainties->uncertainties_F; G evidence->evidence_G; G evidence_gaps->evidence_gaps_G; G uncertainties->uncertainties_G; disabled_domain_presence blocks of topics D and G renamed disabled_domain_presence_D and disabled_domain_presence_G'
  why: Unique top-level keys in the composed inventory (K24); item lists, IDs, ranges, symbols and observations are unchanged
  evidence:
  - EV-A-001
  - EV-D-001
  - EV-F-001
  - EV-G-001
- id: ADJ-002
  what: 'shared_service_scope_resolution: draft production_use_status values (awaiting topics C and D, plus not_applicable_platform_capability and not_observed_in_production) replaced with K8 values and confirming-topic evidence; mongodb_scope_bindings_draft not emitted (replaced by the topic C bindings, RCN-001)'
  why: K8 and K18; topic C and D confirmed production use
  evidence:
  - EV-C-003
  - EV-C-005
  - EV-D-005
  - EV-D-013
- id: ADJ-003
  what: 'standard_resolution: per-record draft placeholders (production_code_evidence awaiting topics B, C, D and E) replaced with production_code_evidence_refs lists of topic EV IDs; draft-only field alternative_if_normalization_rejected dropped; scenario_ref and provider_binding_ref now name the final records; activation_signal added to every record; topic A draft summary and draft load list superseded by the composed lists'
  why: 'K9: replace draft placeholders with real topic EV IDs and drop draft-only fields; counts kept as topic A drafted (4/1/11/8)'
  evidence:
  - EV-C-003
  - EV-D-013
  - EV-E-010
  - EV-B-001
- id: ADJ-004
  what: 'architecture_relationship_context: topic A repository_observed_interactions_preliminary moved out of the approved-context record into repository_observed_interactions_preliminary_A next to the composed repository_observed_interactions; declaration_status not_declared_in_approved_context added'
  why: 'K6: approved-context relationships and repository-observed interactions stay separate'
  evidence:
  - EV-A-164
  - EV-A-176
  - EV-A-178
- id: ADJ-005
  what: Scenario policy block of topic A emitted without kafka_operating_scenario_draft and atlas_kafka_scenario_draft; the final kafka_operating_scenario and atlas_kafka_scenario records are composed under K15 and K16 (draft processing_model and kafka_backed_state placeholders resolved by topic D)
  why: K15, K16
  evidence:
  - EV-D-010
  - EV-D-055
  - EV-A-065
- id: ADJ-006
  what: cosmos_mongodb_variant_resolution objects drafted by topics A and C (resolution_status not_applicable) are not emitted; cosmos_mongodb_variant_resolution_status not_applicable with its basis, policy reference and scan counts is recorded instead
  why: 'K17: do not emit the RU object when Cosmos production use is absent'
  evidence:
  - EV-A-076
  - EV-A-077
  - EV-A-011
- id: ADJ-007
  what: 'EV-E-054 re-verification mismatch: symbol on.push.paths, cited source/.github/workflows/build-on-commit.yml:13-13; the cited line is an entry of the path-exclusion filter key declared at line 11, not of a key named paths, so the last symbol segment matches only as a prefix of that key. Evidence item kept unchanged (disabled-domain file, presence only)'
  why: Composer re-verification of every topic evidence item against disk (3-tier symbol check); topic evidence is never edited
  evidence:
  - EV-E-054
- id: ADJ-008
  what: 'external_configuration_resolution.effective_configuration: the value of CFG-B-024 (an address literal default) redacted; other topic B configuration entry fields unchanged'
  why: 'K27: never quote email addresses'
  evidence:
  - EV-B-033
  - EV-E-005
- id: ADJ-009
  what: Topic A external_configuration_resolution draft (zero key counts, empty effective configuration, owner note) replaced by the composed record built from topic B configuration entries; topic A detection facts kept as external_configuration_detection
  why: 'K25: effective_configuration from topic B with key counts computed from entries'
  evidence:
  - EV-B-025
  - EV-B-038
- id: ADJ-010
  what: 'composer_decision_requests_A CD-A-007 topic_a_draft wording: a placeholder word replaced with awaiting topic D'
  why: Placeholder vocabulary check; meaning unchanged
  evidence:
  - EV-D-010
```

```yaml
composer_reconciliations:
- id: RCN-001
  subject: MongoDB binding identifiers (CD-A-006, K18)
  topics:
  - A
  - C
  member_ids:
  - MDB-INT-001
  - MDB-INT-002
  conflict: Topic A drafted three binding identifiers (mongodb-goldenrecord-client, mongodb-meitem-source-client, mongodb-http-session-store); topic C issued two integration IDs and treats the session store as a use of the golden record client
  resolution: mongodb-goldenrecord-client maps to MDB-INT-001; mongodb-meitem-source-client maps to MDB-INT-002; mongodb-http-session-store is a use of MDB-INT-001 (UNC-C-002 and the Spring Session wiring reconciliation); topic C IDs are authoritative
  evidence:
  - EV-C-003
  - EV-C-005
  - EV-C-071
  - EV-A-188
- id: RCN-002
  subject: Health and management facts (K21)
  topics:
  - B
  - C
  - F
  - G
  member_ids:
  - EV-B-041
  - EV-F-050
  - EV-G-016
  - EV-G-019
  conflict: none in values; B, F and G all record management exposure, probe keys, unbound show-details and absent shutdown keys
  resolution: 'Topic G wording is used in ### Health and Probe Inventory; topic B, C and F evidence is cited as supporting evidence'
  evidence:
  - EV-G-016
  - EV-G-018
  - EV-B-041
  - EV-F-050
- id: RCN-003
  subject: Mail health indicator (UNC-E-005)
  topics:
  - E
  - G
  member_ids:
  - UNC-E-005
  conflict: Topic E left the mail health contribution unverified
  resolution: 'Resolved by topic G: the mail indicator is registered in aggregate health because spring.mail.host always resolves to a value (EV-G-013); UNC-E-005 is kept unchanged as recorded by topic E'
  evidence:
  - EV-G-003
  - EV-G-013
  - EV-E-004
- id: RCN-004
  subject: Boot 3.4.13 jars and BOM not cached
  topics:
  - B
  - C
  - E
  - F
  - G
  member_ids:
  - UNC-B-001
  - EG-B-002
  - EG-C-008
  - UNC-F-001
  - UNC-G-001
  - EG-E-004
  conflict: none; topics bracket with cached 3.4.x and 3.5.x metadata and agree on recorded defaults
  resolution: Merged as one uncertainty group; members keep their IDs and wording
  evidence:
  - EV-B-001
  - EV-G-001
- id: RCN-005
  subject: Spring Session repository wiring and template
  topics:
  - B
  - C
  - E
  - F
  - G
  member_ids:
  - UNC-B-002
  - UNC-C-002
  - UNC-E-003
  - UNC-F-003
  - UNC-G-002
  - UNC-G-003
  - EG-C-007
  conflict: none; all topics expect the @Primary golden record template and classpath selection, unverified from spring-session bytecode
  resolution: 'Merged as one uncertainty group (related: UNC-A-016)'
  evidence:
  - EV-C-071
  - EV-G-024
  - EV-B-028
- id: RCN-006
  subject: Spring cache provider
  topics:
  - B
  - F
  member_ids:
  - UNC-B-003
  - UNC-F-002
  conflict: none
  resolution: Merged; simple ConcurrentMapCacheManager fallback inferred, not verified
  evidence:
  - EV-E-029
  - EV-F-020
- id: RCN-007
  subject: run.sh entrypoint
  topics:
  - B
  - F
  member_ids:
  - UNC-B-006
  - UNC-F-004
  conflict: none
  resolution: 'Merged (related: UNC-A-011, EG-G-003); container_build disabled, presence only'
  evidence:
  - EV-B-001
- id: RCN-008
  subject: RestClient request factory and defaults
  topics:
  - E
  member_ids:
  - UNC-E-001
  - UNC-E-002
  conflict: none
  resolution: Merged; depends on the unresolved runtime classpath (EG-E-004)
  evidence:
  - EV-E-010
  - EV-E-042
- id: RCN-009
  subject: Resolved kafka-clients version
  topics:
  - B
  - D
  member_ids:
  - UNC-D-002
  - UNC-B-005
  conflict: none; declared 3.7.0, cached BOM manages 3.8.1, defaults read from 3.9.1
  resolution: Merged (UNC-B-005 Kafka part only)
  evidence:
  - EV-D-002
  - EV-B-005
- id: RCN-010
  subject: Scheduling and executor counts (K20)
  topics:
  - B
  - E
  - F
  member_ids:
  - SCHED-F-001
  - SCHED-F-007
  - EXE-F-001
  - ASY-F-001
  conflict: none; topics B, E and F agree there is no @Scheduled, @EnableScheduling or @EnableAsync and that email reports are HTTP-triggered; topic B counts 4 platform thread creation sites and 2 common-pool sites, topic F lists 9 async sites and 3 executors with a different scan basis
  resolution: Both scan bases kept; repository_observed_interactions.scheduled_workloads uses SCHED-F-001..007
  evidence:
  - EV-F-020
  - EV-B-084
  - EV-F-044
  - EV-F-045
- id: RCN-011
  subject: Kafka path Mongo read (K22)
  topics:
  - C
  - D
  member_ids:
  - EV-D-030
  - EV-C-099
  conflict: none; the same read-only find on gr_goldenitemrecord is cited by both topics
  resolution: Merged into the topic C data-access catalog by cross-reference (data_access_cross_references); no new ID
  evidence:
  - EV-D-030
  - EV-C-099
- id: RCN-012
  subject: kafka_scenario_inputs composition
  topics:
  - C
  - D
  member_ids:
  - EV-D-030
  - EV-C-099
  conflict: Topic D owns the Kafka fields and topic C the data-store fields; both recorded application_database
  resolution: 'Composed: confluent_kafka, processing_model, regional_processing_model, external_side_effects, kafka_backed_state and kafka_cluster_model from topic D; application_database merged (C plus D evidence); azure_sql, cosmos_db, other_databases and mongodb_atlas from topic C with contract_validation consistent from topic A; cosmos_db.throughput_model_resolution_ref points to cosmos_mongodb_variant_resolution_status because the resolution object is not emitted (K17)'
  evidence:
  - EV-D-002
  - EV-C-002
  - EV-C-101
```

```yaml
composer_observations:
- id: OBS-001
  subject: External side effects declaration
  context_statement: approved context external_side_effects present unknown with no types (EV-A-032, EV-E-056)
  repository_fact: repository shows mutating outbound HTTP calls (SE-E-001, SE-E-002, SE-D-001), SMTP sends (SE-E-003, SE-E-004) and Mongo writes to shared collections (SE-C-001, SE-C-002) without idempotency keys or operation identity
  classification: observation_not_conflict
  evidence:
  - EV-A-032
  - EV-E-056
  - EV-E-011
  - EV-E-020
  - EV-E-021
  - EV-C-079
- id: OBS-002
  subject: ODS access path
  context_statement: approved context description says the application handles ODS data (EV-E-055)
  repository_fact: ODS data is read from MEITEM source MongoDB collections only; no HTTP ODS client exists (EV-E-036)
  classification: observation_not_conflict
  evidence:
  - EV-E-055
  - EV-E-036
- id: OBS-003
  subject: Golden record deletes, admin source updates and audit rows
  context_statement: approved context description names golden record read and write and MEITEM source as a data source (CMO-C-005)
  repository_fact: the application also deletes and replaces golden records, runs an admin updateFirst on caller-selected MEITEM source collections and writes audit rows; MongoDB remains the declared authoritative state, so no dependency-identity conflict
  classification: observation_not_conflict
  evidence:
  - EV-C-062
  - EV-C-079
  - EV-C-040
  - EV-C-081
```

```yaml
composer_decision_requests_A:
- id: CD-A-001
  decision: Accept normalization of Apache kafka-clients production use to registry key confluent-kafka (approved-context service identity) so confluent-kafka activates through production_code_evidence; otherwise record not_activated no_signal_matched plus a dependency_standard_gap entry_invalid for the Kafka registry vocabulary.
  topic_a_draft: normalization accepted in the draft
  resolution: 'K10: confluent-kafka recorded as the normalized dependency ID; production_dependency via inventory_dependencies'
- id: CD-A-002
  decision: 'Accept mapping of approved context runtime_expectations execution_platform aks to registry capability runtime_platform: aks for aks-istio capability activation (repository_verifiable_controls_only).'
  topic_a_draft: mapping accepted in the draft
  resolution: 'K11: mapping accepted; aks-istio activated repository_verifiable_controls_only'
- id: CD-A-003
  decision: Final disposition of gap candidates GAP-A-001 (ibm-db2), GAP-A-002 (smtp-mail), GAP-A-003 (spring-session-mongodb), GAP-A-004 (freemarker) after topics C and E report production use.
  topic_a_draft: all four listed as candidates
  resolution: 'K12: ibm-db2 and smtp-mail recorded as gaps; spring-session-mongodb and freemarker no gap'
- id: CD-A-004
  decision: Whether UNC-A-001 (keyvault required versus out_of_scope) stays an uncertainty or becomes an architecture_conflict record (affected_area dependency_relationship).
  topic_a_draft: uncertainty only; no conflict record drafted
  resolution: 'K7, K14: stays an uncertainty; no architecture conflict record'
- id: CD-A-005
  decision: Use shared_service_effective_scope not_applicable for http-client and jvm-runtime (no shared service declared by the standard; gate passes).
  topic_a_draft: not_applicable
  resolution: 'K9: shared_service_effective_scope not_applicable for http-client and jvm-runtime'
- id: CD-A-006
  decision: Map draft Mongo binding identifiers (mongodb-goldenrecord-client, mongodb-meitem-source-client, mongodb-http-session-store) to topic C integration IDs.
  topic_a_draft: draft identifiers only
  resolution: 'K18: mapped to MDB-INT-001 and MDB-INT-002 (RCN-001)'
- id: CD-A-007
  decision: Kafka scenario repository_validation status and processing_model, regional processing, kafka_backed_state values after topic D.
  topic_a_draft: consistent (preliminary); processing_model awaiting topic D
  resolution: 'K15: consistent; stateless_consumer; multi_active approved_context; kafka_backed_state none'
```

### Topic A Evidence Gaps and Uncertainties

```yaml
evidence_gaps_A:
- id: EG-A-001
  gap: Deployed Atlas Global Cluster zones, shards, electable nodes, quorum, and failover behavior
  boundary: external_evidence
  evidence_refs:
  - EV-A-075
  - EV-A-018
- id: EG-A-002
  gap: Deployed Kafka clusters per region, cluster links or replication, mirror topics, permissions, and offset translation state
  boundary: external_evidence
  evidence_refs:
  - EV-A-075
  - EV-A-019
- id: EG-A-003
  gap: Authenticity of the context and design approvals (validator reports approval_authenticity_verified false)
  boundary: external_evidence
  evidence_refs:
  - EV-A-002
  - EV-A-124
- id: EG-A-004
  gap: Kafka hosting provider and bootstrap endpoints per region (all from KAFKA_* environment variables)
  boundary: external_configuration
  evidence_refs:
  - EV-A-197
  - EV-A-003
- id: EG-A-005
  gap: Observed MongoDB provider identity (URL prefix and host from environment variables without defaults); Atlas identity rests on approved context
  boundary: external_configuration
  evidence_refs:
  - EV-A-191
  - EV-A-194
  - EV-A-166
- id: EG-A-006
  gap: AKS deployment manifests, Helm chart, and Istio mesh configuration (not in repository; workflows reference Helm presence-only; deployment_configuration disabled)
  boundary: external_or_disabled_domain
  evidence_refs:
  - EV-A-023
  - EV-A-139
- id: EG-A-007
  gap: Effective runtime JVM version and launch options (context runtime_version unknown; Dockerfile disabled)
  boundary: disabled_domain_and_external
  evidence_refs:
  - EV-A-004
  - EV-A-206
- id: EG-A-008
  gap: Per-environment values of every ${VAR} placeholder (no Config Server client, no mirror)
  boundary: external_configuration
  evidence_refs:
  - EV-A-197
  - EV-A-195
  - EV-A-196
- id: EG-A-009
  gap: Upstream producers of MEITEM-GOLDEN-RECORD and downstream consumers of this service are not declared in context
  boundary: architecture_context
  evidence_refs:
  - EV-A-003
  - EV-A-032
- id: EG-A-010
  gap: Whether SIMS DB2 is enabled in any environment (SIMS_DB2_ENABLED default false)
  boundary: external_configuration
  evidence_refs:
  - EV-A-193
  - EV-A-183
- id: EG-A-011
  gap: SMTP relay identity and availability characteristics (MAIL_SMTP_* variables)
  boundary: external_configuration
  evidence_refs:
  - EV-A-190
- id: EG-A-012
  gap: Source control provenance (no Git metadata)
  boundary: snapshot
  evidence_refs:
  - EV-A-161
```

```yaml
uncertainties_A:
- id: UNC-A-001
  topic: keyvault expectation versus scope
  observation: dependency_expectations.keyvault is required while the shared_service_assessment_scope entry is out_of_scope with the rationale that no Key Vault client exists; the walk
    found no Key Vault signal. Expectations guide discovery and do not override repository evidence.
  resolution: not_resolved_in_topic_a
  evidence_refs:
  - EV-A-029
  - EV-A-025
  - EV-A-035
- id: UNC-A-002
  topic: business_role value
  observation: metadata.business_role is 'MEITEM Team', identical to context_owner; it names a team rather than a business role.
  resolution: recorded_as_declared
  evidence_refs:
  - EV-A-002
- id: UNC-A-003
  topic: approval chronology
  observation: metadata.approved_at is 2024-06-06 while approval_reference points to Atlas-design.md#contract whose design approved_at is 2026-11-04.
  resolution: recorded_as_declared
  evidence_refs:
  - EV-A-002
  - EV-A-124
- id: UNC-A-004
  topic: relationship declarations
  observation: upstream_dependencies and downstream_dependencies keys are absent; external_side_effects present is unknown with empty types while the description names a proxied publish
    API and email reports; Legacy EG endpoints used in code are not named in the context.
  resolution: recorded_as_declared
  evidence_refs:
  - EV-A-003
  - EV-A-032
  - EV-A-179
  - EV-A-180
- id: UNC-A-005
  topic: non-registry dependencies named in context narrative
  observation: The description names IBM DB2 (SIMS) and SMTP; neither has a registry key, neither appears in dependency_expectations or the scope block.
  resolution: gap_candidates_GAP-A-001_GAP-A-002
  evidence_refs:
  - EV-A-003
  - EV-A-029
- id: UNC-A-006
  topic: aks-istio declaration shape
  observation: aks-istio is platform expectation optional and scope in_scope; the AKS capability is declared as runtime_expectations execution_platform aks rather than a runtime_platform
    key; the scope rationale cites repository workflows (cicd_pipeline disabled) and says Istio participation is not established.
  resolution: composer_decision_CD-A-002
  evidence_refs:
  - EV-A-005
  - EV-A-030
  - EV-A-023
- id: UNC-A-007
  topic: Kafka registry vocabulary
  observation: Production code uses raw Apache kafka-clients; registry inventory_dependencies (confluent-kafka, spring-kafka) and repository_patterns do not literally match.
  resolution: composer_decision_CD-A-001
  evidence_refs:
  - EV-A-147
  - EV-A-176
  - EV-A-109
- id: UNC-A-008
  topic: Atlas source contract text
  observation: atlas_global_cluster_contract.source.description reads like template guidance to replace with the actual current topology; the policy allows the source contract to remain
    unresolved.
  resolution: recorded_as_declared
  evidence_refs:
  - EV-A-012
  - EV-A-072
- id: UNC-A-009
  topic: scope context keys outside the schema
  observation: scope_rules, the report_preferences container, excluded_priority_behavior, nested finding_classification_output, and non_resiliency_allowed_priorities are not declared
    by the schema; all declared values that the schema does govern validate.
  resolution: no_validation_error_recorded
  evidence_refs:
  - EV-A-038
  - EV-A-039
  - EV-A-041
  - EV-A-048
- id: UNC-A-010
  topic: config-mirrors README leftover
  observation: README describes a cart-service mirror and a CFG-SRC-001 declaration that does not exist in the scope context; the cart-service directory is absent.
  resolution: no_source_declared
  evidence_refs:
  - EV-A-136
  - EV-A-137
  - EV-A-138
- id: UNC-A-011
  topic: launch path
  observation: run.sh launches /app/mevend-sharedservices.jar with an OpenTelemetry -javaagent, while the Dockerfile (presence-only) contains zero run.sh references; which entrypoint
    runs in AKS is unknown.
  resolution: question_for_topic_b
  evidence_refs:
  - EV-A-206
- id: UNC-A-012
  topic: unused Spring Cloud version properties
  observation: build.gradle ext sets springCloudVersion 2023.0.0 and springCloudGcpVersion without any Spring Cloud dependency or BOM import.
  resolution: recorded
  evidence_refs:
  - EV-A-144
- id: UNC-A-013
  topic: test configuration provenance
  observation: src/test/resources/application-test.yml configures togglz, blob, subscription-key, and Mongo keys for libraries or clients absent from the build, and no Java test class
    exists to load it; credential material in it is redacted here.
  resolution: recorded
  evidence_refs:
  - EV-A-200
  - EV-A-202
  - EV-A-201
  - EV-A-199
  - EV-A-203
  - EV-A-157
- id: UNC-A-014
  topic: registry additions file
  observation: assessment-domain-standard-registry-additions.yml carries version 1.0.0 for kubernetes-deployment-resiliency and helm-kustomize-resiliency versus 1.1.0 in the registry;
    the registry is the single authority and both domains are disabled.
  resolution: registry_used
  evidence_refs:
  - EV-A-123
  - EV-A-121
- id: UNC-A-015
  topic: qualification policy file shape
  observation: The qualification policy declares purpose twice and comments out timeout_management from approved_resiliency_domains.
  resolution: recorded
  evidence_refs:
  - EV-A-087
  - EV-A-084
- id: UNC-A-016
  topic: session store key
  observation: application.yml sets spring.session.store-type mongodb; whether this key is bound by the Boot 3.4 session auto-configuration, and which MongoOperations bean the session
    repository uses with Mongo auto-configuration excluded, is not established here.
  resolution: question_for_topics_b_and_c
  evidence_refs:
  - EV-A-188
  - EV-A-159
- id: UNC-A-017
  topic: consumer topic binding
  observation: KafkaMessageCountService hardcodes the single topic MEITEM-GOLDEN-RECORD while kafka.connection.topic.golden-publish-cdc is configured; the Kafka design expects consumers
    to bind both origin topics. Recorded as an inventory fact for topic D and Step 2, not as an architecture conflict.
  resolution: question_for_topic_d
  evidence_refs:
  - EV-A-174
  - EV-A-197
  - EV-A-133
- id: UNC-A-018
  topic: context grounding version
  observation: Context runtime_expectations binds JVM-RUNTIME-RESILIENCY version 1.0.0 while the registry jvm-runtime standard version is 1.1.0.
  resolution: registry_used
  evidence_refs:
  - EV-A-006
  - EV-A-114
```

### Topic B Evidence Gaps and Uncertainties

```yaml
evidence_gaps_B:
- id: EG-B-001
  description: Effective values of the environment placeholders without defaults (both Mongo blocks, KAFKA_BOOTSTRAP_SERVERS, KAFKA_USERNAME, KAFKA_PASSWORD, GOLDEN_PUBLISH_CDC_TOPIC) are supplied outside the repository; the kafka.connection comment names the Helm chart (deployment_configuration disabled).
  evidence_refs:
  - EV-B-031
  - EV-B-035
  - EV-B-038
- id: EG-B-002
  description: Spring Boot 3.4.13 BOM and jars are not cached and no Gradle resolution was run; managed versions, binding metadata and defaults are bracketed with cached 3.4.x and 3.5.x artifacts, and the resolved runtime classpath (explicit pins kafka-clients 3.7.0, spring-security-crypto 6.4.4, lombok 1.18.24, two commons-lang3 versions, dynamic microsoft-graph 5.+ and azure-identity 1.+) is not determined.
  evidence_refs:
  - EV-B-001
  - EV-B-005
  - EV-B-011
  - EV-B-014
- id: EG-B-003
  description: JVM runtime image and JDK version, heap, GC, container-awareness and OOM flags, and the attachment of the OpenTelemetry and pyroscope agent jars live in disabled-domain files (Dockerfile and run.sh in container_build; workflows and Actionsfile in cicd_pipeline); not evaluated.
  evidence_refs:
  - EV-B-002
  - EV-B-059
- id: EG-B-004
  description: No logging configuration file and no logging keys in application.yml; the effective deployed log format, levels and any agent-side log or trace export are external.
  evidence_refs:
  - EV-B-049
  - EV-B-075
- id: EG-B-005
  description: Secret injection mechanism (Kubernetes secrets, Key Vault CSI or other) is external; the repository reads plain environment variables and contains no Key Vault client.
  evidence_refs:
  - EV-B-038
  - EV-B-029
- id: EG-B-006
  description: Deployed SPRING_PROFILES_ACTIVE value is external; no profile-specific configuration file exists in the repository.
  evidence_refs:
  - EV-B-026
- id: EG-B-007
  description: Whether contentone-java-sdk-3.1.20.jar and db2jcc_license_cisuz.jar reach the runtime classpath is defined outside enabled domains (build.gradle does not reference source/libs).
  evidence_refs:
  - EV-B-059
```

```yaml
uncertainties_B:
- id: UNC-B-001
  description: Boot 3.4.13 defaults are taken from 3.4.12 metadata (server.shutdown graceful, spring.lifecycle.timeout-per-shutdown-phase 30s, server.tomcat.threads.max 200, spring.session.mongodb.collection-name default sessions); 3.4.13 is a patch release of the same line, confidence medium-high.
  evidence_refs:
  - EV-B-001
- id: UNC-B-002
  description: Spring Session Mongo repository activation relies on Boot auto-configuration (no @EnableMongoHttpSession); with two MongoTemplate beans, the @Primary meitemGoldenrecordMongoTemplate is the expected MongoOperations, so sessions are expected in the golden record database collection user_sessions; not verified by execution (topic C).
  evidence_refs:
  - EV-B-028
  - EV-B-106
  - EV-B-023
- id: UNC-B-003
  description: '@EnableCaching with no CacheManager bean and no declared cache provider is expected to fall back to the simple ConcurrentMapCacheManager (no size bound, no expiry); a transitive provider from dynamic-version dependencies is not ruled out without classpath resolution.'
  evidence_refs:
  - EV-B-023
  - EV-B-086
- id: UNC-B-004
  description: 'springfox 2.9.2/3.0.0 jars on the runtime classpath alongside Boot 3.4 and springdoc: startup effect not verified.'
  evidence_refs:
  - EV-B-008
- id: UNC-B-005
  description: Effective versions of spring-security-crypto, commons-lang3, kafka-clients and lombok under dependency-management plugin 1.1.4 with direct version declarations are not resolved.
  evidence_refs:
  - EV-B-011
  - EV-B-007
  - EV-B-010
  - EV-B-005
- id: UNC-B-006
  description: Whether run.sh is the container entrypoint is not determined (the Dockerfile is a disabled-domain file; a token scan found no run.sh reference in it).
  evidence_refs: []
- id: UNC-B-007
  description: 'GOLDEN_PUBLISH_CDC_TOPIC unset: the @Value placeholder is expected to fail context startup; unset Mongo and Kafka @ConfigurationProperties placeholders are expected to bind as literal ${...} text; not verified by execution.'
  evidence_refs:
  - EV-B-096
  - EV-B-038
  - EV-B-100
- id: UNC-B-008
  description: Boot UserDetailsServiceAutoConfiguration is expected to create an in-memory user from spring.security.user.* (no UserDetailsService bean in main code); the filter chain has no httpBasic or formLogin, so no login path consumes it.
  evidence_refs:
  - EV-B-029
  - EV-B-062
```

### Topic C Evidence Gaps and Uncertainties

```yaml
evidence_gaps_C:
- id: EG-C-001
  subject: Deployed MongoDB hosts, database names and provider
  detail: All meitemgoldenrecord.mongodb and meitemdev.mongodb values are environment placeholders without defaults; the deployed provider (Atlas) and topology cannot be read from production configuration.
  evidence_refs:
  - EV-C-012
  - EV-C-013
- id: EG-C-002
  subject: SRV TXT options and server-side defaults
  detail: mongodb+srv TXT records and cluster default read and write concerns are external; the application sets neither.
  evidence_refs:
  - EV-C-006
- id: EG-C-003
  subject: Deployed indexes
  detail: Unique, TTL and shard-key indexes on gr_goldenitemrecord, userprofiles, audit collections and user_sessions are not defined in the repository.
  evidence_refs:
  - EV-C-025
  - EV-C-027
- id: EG-C-004
  subject: Global Cluster zones and owningRegion routing
  detail: Zone-to-shard mapping, electable nodes and failover behavior are external per the Atlas design.
  evidence_refs: []
- id: EG-C-005
  subject: Other writers of shared collections
  detail: The services that write gr_goldenitemrecord metadata, gr_goldenrecordStatistics, gr_attributeMapping, gr_legacyEG_comparison and the MEITEM source collections are outside this repository.
  evidence_refs:
  - EV-C-047
  - EV-C-083
- id: EG-C-006
  subject: DB2 runtime settings
  detail: SIMS_DB2_ENABLED and SIMS_DB2_URL per environment and the JCC driver login and socket timeout defaults are not in the repository.
  evidence_refs:
  - EV-C-101
  - EV-C-104
- id: EG-C-007
  subject: Spring Session MongoDB bytecode
  detail: spring-session-data-mongodb 3.4.6 is not cached locally, so its converter, index creation and MongoOperations injection were not verified from the jar.
  evidence_refs:
  - EV-C-017
- id: EG-C-008
  subject: Boot 3.4.13 BOM
  detail: Only the 3.4.12 BOM is cached; the driver version 5.2.1 and spring-session 3.4.6 come from it.
  evidence_refs:
  - EV-C-021
- id: EG-C-009
  subject: MEITEM source cluster membership
  detail: Whether the MEITEM source database belongs to the approved Atlas Global Cluster target (the example profile shows a different cluster host) is not stated in approved context.
  evidence_refs:
  - EV-C-111
```

```yaml
uncertainties_C:
- ref: UNC-C-001
  subject: Observed variant versus observed provider
  detail: Production code matches native MongoDB detect patterns, but Atlas identity appears only in non-production files; recorded as observed_variant native_mongodb and observed_provider unknown.
  evidence_refs:
  - EV-C-006
  - EV-C-008
  - EV-C-111
- ref: UNC-C-002
  subject: Session store template
  detail: With two MongoOperations beans, the session repository is expected to receive the @Primary golden record template; not verified from spring-session bytecode.
  evidence_refs:
  - EV-C-002
  - EV-C-071
- ref: UNC-C-003
  subject: Stored shape of POST and PUT golden records
  detail: GoldenItemRecord has no writing converter and a non-transient rawDocument field, so saved documents are expected to nest data under rawDocument; the rawDocument criteria in a read endpoint corroborate this. Medium confidence.
  evidence_refs:
  - EV-C-026
  - EV-C-054
- ref: UNC-C-004
  subject: Record-scoped classification
  detail: Which collections are record-scoped under the Atlas design (gr_goldenitemrecord and audit rows carry record identifiers; userprofiles and user_sessions are user data) is a governance decision.
  evidence_refs:
  - EV-C-025
  - EV-C-028
  - EV-C-027
- ref: UNC-C-005
  subject: DB2 enablement in each environment
  detail: simsdb2.enabled defaults to false; whether production enables it is unknown, which decides whether the DB2 client and DataSource-based framework beans exist at runtime.
  evidence_refs:
  - EV-C-104
```

### Topic D Evidence Gaps and Uncertainties

```yaml
evidence_gaps_D:
- id: EG-D-001
  subject: Per-region KAFKA_BOOTSTRAP_SERVERS values and whether each regional deployment points at its local cluster
  owner: Kafka platform and deployment owners
  reason: deployment configuration domain disabled; values are injected at deploy time
  related_evidence:
  - EV-D-003
  - EV-D-048
- id: EG-D-002
  subject: Kafka hosting provider and cluster identity
  owner: Kafka platform team
  reason: no provider-specific signal in repository; approved context states it is not established
  related_evidence:
  - EV-D-045
- id: EG-D-003
  subject: Deployed origin and mirror topics for the logical topic consumed as MEITEM-GOLDEN-RECORD in each region, cluster links, and replication lag
  owner: Kafka platform team
  reason: external evidence under the Kafka design
  related_evidence:
  - EV-D-007
  - EV-D-051
- id: EG-D-004
  subject: External producer conformance for eventId and originRegion headers on MEITEM-GOLDEN-RECORD
  owner: producing application owners
  reason: producer is outside this repository
  related_evidence:
  - EV-D-052
- id: EG-D-005
  subject: Topic retention for MEITEM-GOLDEN-RECORD relative to the 7-day replay window
  owner: Kafka platform team
  reason: topic configuration is not in the repository
  related_evidence:
  - EV-D-018
- id: EG-D-006
  subject: ACLs for the SCRAM principal (describe, offsets, and read on topics that the message-count parameter can name)
  owner: Kafka platform team
  reason: broker authorization is external
  related_evidence:
  - EV-D-028
  - EV-D-035
- id: EG-D-007
  subject: Deployed GOLDEN_PUBLISH_CDC_TOPIC value
  owner: deployment owners
  reason: environment variable without a default; deployment domain disabled
  related_evidence:
  - EV-D-003
  - EV-D-008
- id: EG-D-008
  subject: Replica count per region, which multiplies full-topic readers and replay load
  owner: deployment owners
  reason: deployment configuration domain disabled
  related_evidence:
  - EV-D-011
```

```yaml
uncertainties_D:
- id: UNC-D-001
  subject: processing_model value definition
  detail: the scenario policy lists processing_model values without definitions; stateless_consumer is chosen by label for a consumer that keeps only non-durable in-memory counters
  evidence:
  - EV-D-055
  - EV-D-010
  resolution_path: composer confirmation or governance clarification
- id: UNC-D-002
  subject: Resolved kafka-clients version and default equality
  detail: declared 3.7.0; cached Boot 3.4.12 BOM manages 3.8.1; the 3.4.13 BOM and 3.7.0 jar are not cached; defaults were read from 3.9.1
  evidence:
  - EV-D-001
  - EV-D-002
  resolution_path: gradle dependencies report on a build host
- id: UNC-D-003
  subject: Startup behavior when Kafka environment variables are absent
  detail: '@ConfigurationProperties binding of an unresolved ${KAFKA_BOOTSTRAP_SERVERS} and @Value resolution of ${GOLDEN_PUBLISH_CDC_TOPIC} without a default follow Spring placeholder semantics that were not executed here'
  evidence:
  - EV-D-003
  - EV-D-004
  - EV-D-008
  resolution_path: context startup test without the variables
- id: UNC-D-004
  subject: Registry activation route for raw kafka-clients use
  detail: none of the registry repository_patterns matches and spring-kafka is absent, while production code uses KafkaConsumer and AdminClient and the approved context declares confluent-kafka required and in_scope
  evidence:
  - EV-D-054
  - EV-D-049
  resolution_path: composer or topic A activation decision
- id: UNC-D-005
  subject: Count accuracy under restarts and dual writers
  detail: code reading shows re-append after restart and non-monotonic 7d deque order; magnitude depends on restart frequency and traffic, which are runtime facts
  evidence:
  - EV-D-017
  - EV-D-019
  resolution_path: runtime observation
```

### Topic E Evidence Gaps and Uncertainties

```yaml
evidence_gaps_E:
- id: EG-E-001
  topic: endpoint resolution
  gap: Deployed values of GOLDENRECORD_PUBLISH_BASE_URL, EG_TOKEN_GENERATION_URL, and MAIL_SMTP_HOST per environment and region are not in enabled scope; the repository default for the publish base URL
    names a development westus host.
  needed_from: deployment configuration owner
  related:
  - UA-E-001
  - UA-E-002
  - UA-E-003
- id: EG-E-002
  topic: remote publish idempotency
  gap: Whether the remote /v5/publishGoldenRecord and /v1/enrichedAttributes/from-Legacy-EG operations deduplicate repeated requests is defined in another repository.
  needed_from: GoldenRecord service owner
  related:
  - SE-E-001
  - SE-E-002
- id: EG-E-003
  topic: inbound topology
  gap: The ingress path in front of /msp-golden-record (Istio ingress, App Gateway, APIM, or other) and its forwarded-header behavior are external; the OpenAPI api.dev and api.prod hosts are documentation
    strings only.
  needed_from: platform team
  related:
  - EV-E-040
- id: EG-E-004
  topic: runtime classpath
  gap: The resolved versions of azure-identity 1.+ and microsoft-graph 5.+ (and therefore the presence of reactor-netty-http) are not computed without a build; the effective RestClient request factory depends
    on it.
  needed_from: build owner (dependency resolution report)
  related:
  - UNC-E-001
  - CL-E-001
- id: EG-E-005
  topic: SMTP relay behavior
  gap: Relay acceptance limits, attachment size limits, and regional relay availability are external.
  needed_from: messaging platform owner
  related:
  - OD-E-004
- id: EG-E-006
  topic: EG token endpoint
  gap: Token lifetime, rate limits, and the token response field set (expires_on or expires_in) are external.
  needed_from: Legacy EG identity owner
  related:
  - OD-E-002
```

```yaml
uncertainties_E:
- id: UNC-E-001
  item: effective RestClient request factory and timeouts
  detail: Expected ReactorClientHttpRequestFactory (10 s response timeout, Reactor Netty connect default) when reactor-netty-http resolves through azure-identity; JdkClientHttpRequestFactory (no connect
    or read timeout) otherwise. Dynamic versions were not resolved.
  evidence_refs:
  - EV-E-010
  - EV-E-042
  confidence: medium
- id: UNC-E-002
  item: Reactor Netty connect timeout and pool defaults
  detail: The 30 s connect timeout and the global connection provider limits are documented Reactor Netty defaults; they were not read from bytecode in this run.
  evidence_refs:
  - EV-E-010
  confidence: medium
- id: UNC-E-003
  item: Spring Session repository wiring
  detail: spring.session.store-type is not a Spring Boot 3.x binding; session repository selection is by classpath (spring-session-data-mongodb) and the @Primary golden record MongoTemplate. Not runtime-verified
    here; topic C owns.
  evidence_refs:
  - EV-E-002
  confidence: medium
- id: UNC-E-004
  item: property-defined Spring Security user reachability
  detail: With a custom SecurityFilterChain and no formLogin or httpBasic, no path authenticates with spring.security.user; inferred from EV-E-022, not runtime-verified.
  evidence_refs:
  - EV-E-003
  - EV-E-022
  confidence: medium
- id: UNC-E-005
  item: mail health indicator
  detail: Actuator mail health contribution is framework behavior that depends on management.health.mail.enabled (absent) and the auto-configured JavaMailSenderImpl; not jar-verified here.
  evidence_refs:
  - EV-E-004
  confidence: medium
- id: UNC-E-006
  item: springdoc default endpoints
  detail: springdoc 2.8.14 default paths /v3/api-docs and /swagger-ui are library defaults; springfox 2.9.2 and 3.0.0 artifacts are also declared, and their interaction on Boot 3.4 was not evaluated.
  evidence_refs:
  - EV-E-040
  confidence: low
```

### Topic F Evidence Gaps and Uncertainties

```yaml
evidence_gaps_F:
- id: EG-F-001
  subject: replica count per region and whether source eastus (standby) pods run with the application started
  reason: deployment_configuration disabled; deployed state out of scope
  affects:
  - MIX-F-001
  - MIX-F-002
  - MIX-F-003
  evidence_needed: approved deployment descriptors or platform evidence
- id: EG-F-002
  subject: container CPU allotment
  reason: deployment_configuration and container_build disabled
  affects:
  - EXE-F-003
  evidence_needed: pod resource limits; they set the JDK common-pool parallelism and whether CompletableFuture uses the common pool or a thread per task
- id: EG-F-003
  subject: pod termination grace period and preStop behavior
  reason: deployment_configuration disabled
  affects:
  - shutdown_behavior
  evidence_needed: deployment descriptors (topic G interprets)
- id: EG-F-004
  subject: regional values of KAFKA_BOOTSTRAP_SERVERS, Mongo host variables, GOLDENRECORD_PUBLISH_BASE_URL and telemetry resource attributes
  reason: values supplied by environment outside repository scope
  affects:
  - regional_awareness
  - MIX-F-001
  evidence_needed: per-region environment configuration
```

```yaml
uncertainties_F:
- id: UNC-F-001
  subject: Boot 3.4.13 property defaults
  detail: jars for 3.4.13 are not cached; 3.4.12 and 3.4.6 metadata agree (server.shutdown graceful, timeout-per-shutdown-phase 30s, scheduling pool size 1, execution core size 8, await-termination false)
  confidence: medium
- id: UNC-F-002
  subject: effective Spring cache provider
  detail: no spring.cache.* key and no cache library is declared in build.gradle; without a resolved runtime classpath, the simple ConcurrentMapCacheManager fallback is inferred, not verified
  owner: topic B (classpath)
  confidence: medium
- id: UNC-F-003
  subject: Spring Session MongoDB activation
  detail: spring.session.store-type is not a bound key in Boot 3.4 metadata; the Mongo session repository is selected by classpath and a MongoOperations bean while MongoAutoConfiguration and MongoDataAutoConfiguration are excluded
  owner: topic C
  confidence: medium
- id: UNC-F-004
  subject: source/run.sh launcher
  detail: repository script that exec-launches java with an OpenTelemetry agent and a jar name different from the application name; the Dockerfile does not mention run.sh (boolean scan); container_build is disabled, so use at runtime is not inventoried
  confidence: low
- id: UNC-F-005
  subject: exact spring-data-mongodb patch under Boot 3.4.13
  detail: destroy-without-close behavior verified in cached 4.4.12 bytecode; Boot 3.4.13 manages a 4.4.x patch that is not cached
  confidence: medium
- id: UNC-F-006
  subject: consumer close ordering at JVM exit
  detail: loop threads are daemon threads; whether KafkaConsumer.close completes before JVM exit depends on timing after @PreDestroy (runtime behavior, not observable from code)
  confidence: low
```

### Topic G Evidence Gaps and Uncertainties

```yaml
evidence_gaps_G:
- id: EG-G-001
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
- id: EG-G-002
  topic: Environment values that shape health contributors
  observation: SIMS_DB2_ENABLED decides whether the db indicator exists; MAIL_SMTP_HOST decides which SMTP host the mail indicator contacts; MEITEM_GOLDENRECORD_MONGODB_* and MEITEM_SOURCE_MONGODB_* values (including any URI options) decide Mongo hello latency during an outage; SPRING_PROFILES_ACTIVE may load profile files that are not in the repository.
  evidence_needed: Per-environment env values or Helm values for these variables
  affects:
  - HC-G-003
  - HC-G-004
  - HC-G-037
  affects_control_ids:
  - APP-AA-009
  - APP-AA-013
  - MONGO-014
- id: EG-G-003
  topic: Process model and signal delivery
  observation: The container entrypoint is defined in source/Dockerfile, which is in the disabled container_build domain (presence only); whether SIGTERM reaches the JVM directly is not established by enabled-scope evidence.
  evidence_needed: Container entrypoint form and pod process model
  affects:
  - HC-G-017
  - HC-G-020
  - HC-G-031
  - HC-G-065
  affects_control_ids:
  - APP-PROC-001
  - JVM-015
  - AKS-ISTIO-004
  - BUILD-008
- id: EG-G-004
  topic: Ingress, gateway, and mesh routing of management paths
  observation: Whether /msp-golden-record/management/** is reachable through ingress or only in-cluster, and whether an Istio sidecar participates, is not established; approved context states mesh participation is not established (EV-G-066).
  evidence_needed: Ingress, gateway, and mesh configuration per region
  affects:
  - HC-G-008
  - HC-G-009
  - HC-G-032
  affects_control_ids:
  - APP-ACT-001
  - APP-ACT-002
  - AKS-ISTIO-011
- id: EG-G-005
  topic: Runtime cloud platform detection
  observation: Boot also enables probes when it detects Kubernetes (ProbesCondition KUBERNETES); the repository already enables probes through the deprecated alias, so detection does not change probe registration, and other Kubernetes-specific defaults depend on the runtime environment.
  evidence_needed: Runtime environment variables of the pod
  affects:
  - HC-G-028
  affects_control_ids:
  - AKS-ISTIO-001
```

```yaml
uncertainties_G:
- id: UNC-G-001
  topic: Exact Boot 3.4.13 metadata
  observation: 3.4.13 jars are not cached; facts come from 3.4.12 and 3.5.4, which agree on every recorded key (LM-G-001).
  resolution_path: Resolve the 3.4.13 jars from the build cache and repeat the metadata read
- id: UNC-G-002
  topic: Session store access on probe requests
  observation: Spring Session (Mongo) wraps every request; SessionAuthenticationFilter calls getSession(false) (EV-G-056). A request without a session cookie is expected to cause no session store read, but the spring-session jar behavior was not verified from a cached jar by this topic.
  resolution_path: Read SessionRepositoryFilter in the resolved spring-session-core jar or a request trace
- id: UNC-G-003
  topic: Mongo template used by the session repository
  observation: MongoSessionConfiguration needs a MongoOperations bean; with two MongoTemplate beans the @Primary meitemGoldenrecordMongoTemplate is the expected injection target (EV-G-024), so session storage shares the golden record client.
  resolution_path: Data-topic confirmation or a context bean graph
- id: UNC-G-004
  topic: Health endpoint latency during dependency outage
  observation: No health timeout or caching is configured; the aggregate health call runs Mongo hello for two clients, SMTP testConnection, and DB2 isValid when enabled, each bounded only by client defaults or env-supplied options.
  resolution_path: Env Mongo URI options and SMTP host behavior (EG-G-002)
```

## Dependency Standards to Load

Shared-service scope, the 24 registry candidate resolutions, the five activated dependency standards, the baseline master standard, assessment-domain standards (none) and dependency standard gaps.

### Shared-Service Scope Resolution

```yaml
shared_service_scope_resolution:
- record_id: SSR-A-001
  service_key: mongodb
  canonical_registry_key: true
  registry_section: standards
  production_use_status: confirmed
  production_use_confirming_topic: C
  production_use_note: Two native MongoDB integrations (MDB-INT-001 golden record, MDB-INT-002 MEITEM source); the Spring Session store is a use of MDB-INT-001 (UNC-C-002).
  production_use_preliminary_basis: Walk shows MongoClients.create in two factories, two MongoRepository interfaces, and MongoTemplate in 14 production files.
  production_use_evidence_refs:
  - EV-C-002
  - EV-C-003
  - EV-C-004
  - EV-C-005
  - EV-C-023
  - EV-C-036
  - EV-A-164
  - EV-A-165
  - EV-A-168
  - EV-A-169
  effective_scope: in_scope
  scope_source: application_context
  rationale: Production use confirmed. MongoDbConfiguration creates clients for the golden record and MEITEM source Atlas databases, and Spring Session stores HTTP sessions in MongoDB. Joint Atlas Global Cluster/Kafka behavior is included after target approval.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: true
  observations_allowed: true
  findings_allowed: true
  remediation_allowed: true
  implementation_allowed: true
  conflicts: []
  evidence_refs:
  - EV-A-021
- record_id: SSR-A-002
  service_key: confluent-kafka
  canonical_registry_key: true
  registry_section: standards
  production_use_status: confirmed_consumer_and_admin
  production_use_confirming_topic: D
  production_use_note: 'Raw kafka-clients 3.7.0: two continuous KafkaConsumer threads, an on-demand debug consumer and an AdminClient bean; no producer (K10).'
  production_use_preliminary_basis: Walk shows KafkaConsumer construction in KafkaMessageCountService and AdminClient.create in KafkaAdminConfig (kafka-clients 3.7.0; no spring-kafka).
  production_use_evidence_refs:
  - EV-D-002
  - EV-D-005
  - EV-D-011
  - EV-D-013
  - EV-D-018
  - EV-D-028
  - EV-A-176
  - EV-A-171
  - EV-A-147
  effective_scope: in_scope
  scope_source: application_context
  rationale: Production use confirmed. KafkaMessageCountService runs continuous consumers on MEITEM-GOLDEN-RECORD and KafkaAdminConfig creates an AdminClient over SASL_SSL. The application does not produce messages. Repository source does not establish the Kafka hosting provider.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: true
  observations_allowed: true
  findings_allowed: true
  remediation_allowed: true
  implementation_allowed: true
  conflicts: []
  evidence_refs:
  - EV-A-022
- record_id: SSR-A-003
  service_key: aks-istio
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed_in_repository
  production_use_confirming_topic: A
  production_use_note: Capability route only; Istio participation is not evidenced in the repository (K11).
  production_use_preliminary_basis: Platform capability; application code has no AKS or Istio client; mesh and deployment manifests are not in an enabled domain.
  production_use_evidence_refs: []
  effective_scope: in_scope
  scope_source: application_context
  rationale: Repository workflows deploy the application to AKS through Helm. Istio mesh participation is not established by repository evidence.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: true
  observations_allowed: true
  findings_allowed: true
  remediation_allowed: true
  implementation_allowed: true
  conflicts:
  - UNC-A-006
  evidence_refs:
  - EV-A-023
- record_id: SSR-A-004
  service_key: apim
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-024
- record_id: SSR-A-005
  service_key: appgateway-glb
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-024
- record_id: SSR-A-006
  service_key: azure-functions
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-024
- record_id: SSR-A-007
  service_key: azure-managed-redis
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-024
- record_id: SSR-A-008
  service_key: azure-sql
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-024
- record_id: SSR-A-009
  service_key: cosmosdb
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-024
- record_id: SSR-A-010
  service_key: dse-cassandra
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-024
- record_id: SSR-A-011
  service_key: eventhubs
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-024
- record_id: SSR-A-012
  service_key: keyvault
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: B
  production_use_note: No Key Vault client in source (topic B secret source scan); credentials come from environment variables.
  production_use_preliminary_basis: No SecretClient, CertificateClient, KeyClient, spring.cloud.azure.keyvault key, or AZURE_KEYVAULT_URI in any of the 136 files; no Key Vault import or keyvault token in production, build, test, or disabled-domain files; azure-identity is declared in build.gradle without imports.
  production_use_evidence_refs:
  - EV-B-029
  - EV-B-037
  - EV-A-155
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No Key Vault client found in repository source. Secrets are read from environment variables; platform-side Key Vault injection is not in repository scope.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts:
  - UNC-A-001
  evidence_refs:
  - EV-A-025
- record_id: SSR-A-013
  service_key: postgresql
  canonical_registry_key: true
  registry_section: standards
  production_use_status: not_observed
  production_use_confirming_topic: A
  production_use_note: No repository signal (topic A registry scan).
  production_use_preliminary_basis: No registry pattern, dependency, or import for this service in the repository walk.
  production_use_evidence_refs: []
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: No production client, configuration, or deployment evidence found in repository source.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-026
- record_id: SSR-A-014
  service_key: storage-blob
  canonical_registry_key: true
  registry_section: standards
  production_use_status: test_configuration_only
  production_use_confirming_topic: B
  production_use_note: Blob keys exist only in src/test/resources/application-test.yml; no main-code reader.
  production_use_preliminary_basis: Blob connection-string, container, folder, and SAS keys exist only in src/test/resources/application-test.yml; no blob SDK dependency or import.
  production_use_evidence_refs:
  - EV-B-053
  - EV-E-048
  - EV-A-202
  effective_scope: out_of_scope
  scope_source: application_context
  rationale: Blob settings appear only in test configuration and are not read by production code.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  control_evaluation_allowed: false
  observations_allowed: false
  findings_allowed: false
  remediation_allowed: false
  implementation_allowed: false
  conflicts: []
  evidence_refs:
  - EV-A-027
shared_service_scope_schema_checks:
  schema_path: grounding/governance/shared-service-assessment-scope-schema.yml
  schema_version: 1.1.0
  context_root_valid: passed
  context_root_required_common_fields:
    contract_version: 1.0.0
    default_scope: in_scope
    canonical_key_source: dependency_standard_registry
    services_count: 14
  scope_values_valid: passed
  service_keys_canonical: passed
  service_keys_canonical_detail: 14 of 14 service keys are registry standards entries; no mongo-atlas key.
  required_fields_present: passed
  non_in_scope_services_not_control_evaluated: deferred_to_step_2
  non_in_scope_services_not_prioritized: deferred_to_step_3a
  scope_summary_reconciles: passed
  status: passed
  rule_checks:
  - rule_id: SCOPE-001
    result: recorded_for_downstream
    note: Only mongodb, confluent-kafka, aks-istio are in_scope.
  - rule_id: SCOPE-002
    result: passed
    note: All 14 services stay listed in this inventory.
  - rule_id: SCOPE-003
    result: not_applicable
    note: No informational_only entries.
  - rule_id: SCOPE-004
    result: passed
    note: Repository observations of IBM DB2 and SMTP have no canonical key and do not add scope entries.
  - rule_id: SCOPE-005
    result: passed
    note: No scope conflict routed; expectation mismatch for keyvault recorded as UNC-A-001.
  - rule_id: SCOPE-006
    result: passed
    note: Every key is canonical.
  atlas_kafka_active_active_scope_rule:
    required_in_scope_services:
    - mongodb
    - confluent-kafka
    mongodb: in_scope
    confluent-kafka: in_scope
    joint_scope_status: both_in_scope
  operating_model_policy:
    path: grounding/governance/shared-service-operating-model-policy.yml
    rule: scope resolved independently from operating and connectivity models; MongoDB driver integrations use provider_aware_scope_binding
    evidence_refs:
    - EV-A-058
    - EV-A-060
  evidence_refs:
  - EV-A-050
  - EV-A-051
  - EV-A-052
  - EV-A-054
  - EV-A-055
  - EV-A-056
  - EV-A-057
  - EV-A-020
  - EV-A-028
```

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

### Registry Candidates

```yaml
registry_facts:
  registry_path: grounding/registry/dependency-standard-registry.yml
  schema_version: '2.4'
  registry_type: dependency_standard_registry
  standards_entries: 20
  assessment_domain_standards_entries: 4
  total_candidates: 24
  standards_ids:
  - keyvault
  - cosmosdb
  - mongodb
  - eventhubs
  - storage-blob
  - azure-sql
  - postgresql
  - apim
  - appgateway-glb
  - http-client
  - confluent-kafka
  - dse-cassandra
  - azure-managed-redis
  - aks-istio
  - azure-functions
  - jvm-runtime
  - frontend-web-client
  - angular-rxjs
  - react-ui
  - frontend-ssr-server
  assessment_domain_standards_ids:
  - cicd-pipeline-resiliency
  - container-build-resiliency
  - kubernetes-deployment-resiliency
  - helm-kustomize-resiliency
  grounding_files_all_exist: true
  allowed_exclusion_reasons:
    lines: grounding/registry/dependency-standard-registry.yml:671-684
    values:
    - none
    - no_signal_matched
    - declared_only_dependency
    - pattern_match_not_production_evidence
    - pattern_not_dependency_specific
    - assessment_domain_disabled
    - additional_gate_not_met
    - required_standard_not_activated
    - capability_activation_not_accepted_by_registry
    - capability_context_not_approved
    - shared_service_not_in_scope
    - shared_service_scope_unresolved
    - registry_entry_invalid
    evidence_ref: EV-A-092
  allowed_candidate_status:
  - activated
  - not_activated
  - not_applicable
  allowed_activation_route:
  - production_dependency
  - approved_target_platform_capability
  - assessment_domain_scope
  - none
  repository_pattern_excluded_matches:
  - test_only
  - documentation_only
  - generated_or_build_output
  - generic_pattern_without_dependency_specific_corroboration
  capability_supported_entry_rule: an entry with capability_activation_allowed true whose capability is declared in approved context must be activated or carry an exclusion_reason other
    than no_signal_matched
  additions_file:
    path: grounding/registry/assessment-domain-standard-registry-additions.yml
    role: not referenced as an authority; registry_rules single_authority true
    version_differences:
    - - kubernetes-deployment-resiliency
      - version
      - 1.0.0
      - 1.1.0
    - - helm-kustomize-resiliency
      - version
      - 1.0.0
      - 1.1.0
    evidence_ref: EV-A-123
  pattern_scan_method: os.walk over source/ (gitignored files included), 136 files, each pattern matched as a literal substring in text files and as a filename glob for patterns with
    '*'; dotted patterns also matched against flattened YAML/properties keys; files classified production, production_build, test, documentation, build_tooling, launch_script, non_runtime_in_src_main,
    other, or disabled-domain.
  evidence_refs:
  - EV-A-091
  - EV-A-092
  - EV-A-093
  - EV-A-094
  - EV-A-095
  - EV-A-096
  - EV-A-097
  - EV-A-098
```

```yaml
registry_candidates_topic_c:
- id: mongodb
  candidate_status: activated
  activation_route: production_dependency
  activation_signal: production_code_evidence
  matched: MongoTemplate beans, MongoRepository, org.springframework.data.mongodb, spring-boot-starter-data-mongodb
  shared_service_effective_scope: in_scope
  evaluation_mode: full
  evidence_refs:
  - EV-C-002
  - EV-C-003
  - EV-C-017
  - EV-C-023
- id: cosmosdb
  candidate_status: not_activated
  activation_route: none
  exclusion_reason: no_signal_matched
  rationale: no azure-cosmos dependency and no CosmosClientBuilder/CosmosAsyncClient/ChangeFeedProcessor/spring.cloud.azure.cosmos pattern (whole-tree Cosmos scan 0); Mongo driver use resolves to native_mongodb
- id: azure-sql
  candidate_status: not_activated
  activation_route: none
  exclusion_reason: no_signal_matched
  rationale: no mssql-jdbc, jdbc:sqlserver, SQLServerDataSource or spring.datasource.url (scans 0); DB2 uses simsdb2.url
- id: postgresql
  candidate_status: not_activated
  activation_route: none
  exclusion_reason: no_signal_matched
  rationale: no PostgreSQL driver, URL or PGHOST (scan 0)
- id: ibm-db2
  registry_entry: absent
  dependency_standard_gap_candidate:
    id: ibm-db2
    gap_reason: entry_missing
    registry_path: grounding/registry/dependency-standard-registry.yml
    downstream_action: not_assessed_until_governance_resolved
  evidence_refs:
  - EV-C-020
  - EV-C-101
  - EV-C-105
- id: spring-session-mongodb
  registry_entry: none of its own; covered as a use of the mongodb integration MDB-INT-001
  evidence_refs:
  - EV-C-017
  - EV-C-071
- id: shedlock-provider-mongo
  classification: declared_only (no lock usage)
  evidence_refs:
  - EV-C-019
- id: mongodb-driver-reactivestreams
  classification: declared_only (reactive auto-configuration excluded, no reactive usage)
  evidence_refs:
  - EV-C-018
```

### Standard Resolution

```yaml
standard_resolution:
- id: keyvault
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:4-21
  registry_evidence_ref: EV-A-099
  grounding_file: grounding/dependencies/springboot-keyvault.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No inventory dependency or repository pattern matched; azure-identity in build.gradle is not a Key Vault dependency and has no imports. Context scope out_of_scope; dependency_expectations says required (UNC-A-001).
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-025
  - EV-A-029
  - EV-A-155
  repository_pattern_scan:
  - pattern: SecretClient
    result: no_match
  - pattern: CertificateClient
    result: no_match
  - pattern: KeyClient
    result: no_match
  - pattern: spring.cloud.azure.keyvault
    result: no_match
  - pattern: AZURE_KEYVAULT_URI
    result: no_match
  activation_signal: none
- id: cosmosdb
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:22-45
  registry_evidence_ref: EV-A-100
  grounding_file: grounding/dependencies/springboot-cosmosdb.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Cosmos SDK, hostname, or configuration in any repository file; context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-024
  repository_pattern_scan:
  - pattern: CosmosClientBuilder
    result: no_match
  - pattern: CosmosAsyncClient
    result: no_match
  - pattern: spring.cloud.azure.cosmos
    result: no_match
  - pattern: ChangeFeedProcessor
    result: no_match
  activation_signal: none
- id: mongodb
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:46-86
  registry_evidence_ref: EV-A-101
  grounding_file: grounding/dependencies/springboot-mongodb.md
  grounding_file_exists: true
  standard_version: 1.1.0
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: production_code_evidence
    matched: spring-boot-starter-data-mongodb (inventory_dependencies; mongodb-driver-reactivestreams is also declared, see declared-only candidates); MongoClients.create in two MongoDatabaseFactory beans; MongoRepository interfaces
    evidence: EV-A-164 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:74-90; EV-A-165 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:120-137; EV-A-168 source/src/main/java/com/albertsons/meitem/goldenrecord/repository/GoldenItemRecordRepository.java:14-14; EV-A-154 source/build.gradle:70-71
  - signal: repository_pattern_evidence
    matched: MongoTemplate, MongoRepository, org.springframework.data.mongodb, mongodb://, mongodb+srv:// in production code
    evidence: EV-A-163 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:41-42; EV-A-167 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:255-275
  - signal: production_code_evidence
    matched: Two MongoDatabaseFactory beans built with MongoClients.create, two MongoTemplate beans, MongoRepository interfaces and template writes (topic C)
    evidence: EV-C-002, EV-C-003, EV-C-004, EV-C-005, EV-C-023, EV-C-036
    confirming_topic: C
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Production Mongo clients, repositories, and templates exist; approved context places mongodb in_scope.
  production_code_evidence_refs:
  - EV-C-002
  - EV-C-003
  - EV-C-004
  - EV-C-005
  - EV-C-023
  - EV-C-036
  capability_check:
    registry_inventory_capabilities: []
    result: not_applicable
  scope_gate:
    effective_scope: in_scope
    source: application_context
    result: passed
  additional_gate: none
  requires_standard: none
  metadata_pattern_note:
    pattern: spring.data.mongodb
    observation: hit is a property description in configuration metadata JSON; application.yml has no spring.data.mongodb keys
    evidence_ref: EV-A-170
  provider_binding_ref: mongodb_scope_bindings (MDB-INT-001, MDB-INT-002)
  evidence_refs:
  - EV-A-164
  - EV-A-165
  - EV-A-168
  - EV-A-169
  - EV-A-163
  - EV-A-154
  - EV-A-151
  - EV-A-021
  repository_pattern_scan:
  - pattern: MongoRepository
    production_hits:
    - source/src/main/java/com/albertsons/meitem/goldenrecord/repository/GoldenItemRecordRepository.java:4,14 (2)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/repository/UserProfileRepository.java:4,10 (2)
    non_production_hits:
    - source/LOGIN_IMPLEMENTATION.md (1)
  - pattern: ReactiveMongoRepository
    result: no_match
  - pattern: MongoTemplate
    production_hits:
    - source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java:32 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:10,41,42,43,62,63,65,93 (15)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java:23,67,68,71,72,166,369,520 (10)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java:9,27,28,32,37,45 (6)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java:10,40,41,44,45,329 (6)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java:5,60,62,63,69 (5)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/DataCompareService.java:10,22,23 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java:16,50,51 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenRecordStatisticsService.java:10,22,23 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java:9,37,38 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java:26,72,73,761 (4)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java:8,28,29 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java:9,38,45,48 (4)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java:6,19,22 (3)
    non_production_hits:
    - source/LOGIN_AUTHENTICATION.md (3)
    - source/ODS_INTEGRATION.md (2)
  - pattern: ReactiveMongoTemplate
    result: no_match
  - pattern: MongoClientSettings
    result: no_match
  - pattern: spring.data.mongodb
    production_hits:
    - source/src/main/resources/META-INF/additional-spring-configuration-metadata.json:28,30 (2)
  - pattern: MONGODB_URI
    non_production_hits:
    - source/create_test_user.py (2)
  - pattern: mongodb://
    production_hits:
    - source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:265 (1)
  - pattern: mongodb+srv://
    production_hits:
    - source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:262 (1)
    test_only_hits:
    - source/src/test/resources/application-test.yml:5 (1)
    non_production_hits:
    - source/GOLDEN_RECORD_API.md (2)
    - source/GOLDEN_RECORD_SETUP.md (2)
    - source/IMPLEMENTATION_SUMMARY.md (2)
    - source/QUICK_REFERENCE.md (1)
    - source/create_test_user.py (1)
  - pattern: org.springframework.data.mongodb
    production_hits:
    - source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java:17 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:9,10,11,12,13,14,15,16 (8)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java:23,24,25,26,27 (5)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java:9 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java:10,11,12,233,234 (5)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenItemRecord.java:6,15 (2)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenRecordStatisticsDoc.java:4 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/document/GrStatsAudit.java:4 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/document/OdsStatsAudit.java:4 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java:4 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/model/ItemOverview.java:8 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/model/ODSRecord.java:7 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/repository/GoldenItemRecordRepository.java:4 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/repository/UserProfileRepository.java:4 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java:5 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/DataCompareService.java:10,11,12 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java:13,14,15,16,17,18,19 (7)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenRecordStatisticsService.java:10,11 (2)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java:9,10,11,12,13,14,15,16 (11)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java:26,27,28 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java:8,9,10 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java:9 (1)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java:6,7,8 (3)
  activation_signal: production_code_evidence
- id: eventhubs
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:87-105
  registry_evidence_ref: EV-A-102
  grounding_file: grounding/dependencies/springboot-eventhubs.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Event Hubs dependency or pattern; context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-024
  repository_pattern_scan:
  - pattern: EventHubProducerClient
    result: no_match
  - pattern: EventHubClientBuilder
    result: no_match
  - pattern: EventProcessorClient
    result: no_match
  - pattern: spring.cloud.azure.eventhubs
    result: no_match
  - pattern: BlobCheckpointStore
    result: no_match
  activation_signal: none
- id: storage-blob
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:106-123
  registry_evidence_ref: EV-A-103
  grounding_file: grounding/dependencies/springboot-storage-blob.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No registry pattern matched; blob-related keys exist only in test configuration and are not registry patterns; context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-027
  - EV-A-202
  repository_pattern_scan:
  - pattern: BlobServiceClientBuilder
    result: no_match
  - pattern: BlobContainerClient
    result: no_match
  - pattern: BlobClient
    result: no_match
  - pattern: spring.cloud.azure.storage
    result: no_match
  activation_signal: none
- id: azure-sql
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:124-141
  registry_evidence_ref: EV-A-104
  grounding_file: grounding/dependencies/springboot-azure-sql.md
  grounding_file_exists: true
  standard_version: 2.3.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No SQL Server driver, URL, or spring.datasource.url key; the only JDBC datasource is IBM DB2; context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-024
  - EV-A-183
  repository_pattern_scan:
  - pattern: jdbc:sqlserver
    result: no_match
  - pattern: r2dbc:mssql
    result: no_match
  - pattern: SQLServerDataSource
    result: no_match
  - pattern: spring.datasource.url
    result: no_match
  activation_signal: none
- id: postgresql
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:142-160
  registry_evidence_ref: EV-A-105
  grounding_file: grounding/dependencies/springboot-postgresql.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No PostgreSQL driver, URL, or spring.datasource.url key; context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-026
  repository_pattern_scan:
  - pattern: jdbc:postgresql
    result: no_match
  - pattern: r2dbc:postgresql
    result: no_match
  - pattern: PGSimpleDataSource
    result: no_match
  - pattern: spring.datasource.url
    result: no_match
  - pattern: PGHOST
    result: no_match
  activation_signal: none
- id: apim
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:161-179
  registry_evidence_ref: EV-A-106
  grounding_file: grounding/dependencies/springboot-apim.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Ocp-Apim-Subscription-Key header, azure-api.net host, WebClient.Builder, RestClient.Builder, or FeignClient; RestClient.builder() static calls do not contain the RestClient.Builder token; context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-024
  - EV-A-178
  repository_pattern_scan:
  - pattern: Ocp-Apim-Subscription-Key
    result: no_match
  - pattern: azure-api.net
    result: no_match
  - pattern: WebClient.Builder
    result: no_match
  - pattern: RestClient.Builder
    result: no_match
  - pattern: FeignClient
    result: no_match
  activation_signal: none
- id: appgateway-glb
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:180-199
  registry_evidence_ref: EV-A-107
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No forward-headers strategy, ForwardedHeaderFilter, X-Forwarded-For, or actuator health readiness/liveness path literals; approved context declares no ingress capability (platform expectation not_expected); context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities:
    - 'ingress: application_gateway'
    - 'ingress: global_load_balancer'
    capability_activation_allowed: true
    result: capability_not_declared_in_approved_context
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-024
  - EV-A-030
  repository_pattern_scan:
  - pattern: server.forward-headers-strategy
    result: no_match
  - pattern: ForwardedHeaderFilter
    result: no_match
  - pattern: X-Forwarded-For
    result: no_match
  - pattern: actuator/health/readiness
    result: no_match
  - pattern: actuator/health/liveness
    result: no_match
  activation_signal: none
- id: http-client
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:200-220
  registry_evidence_ref: EV-A-108
  grounding_file: grounding/dependencies/springboot-http-client.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: production_code_evidence
    matched: spring-web (via spring-boot-starter-web) with RestClient instances built in three production services
    evidence: EV-A-178 source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java:30-33; EV-A-179 source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java:33-36; EV-A-180 source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java:24-28; EV-A-149 source/build.gradle:53-54
  - signal: repository_pattern_evidence
    matched: RestClient in three production files
    evidence: EV-A-178 source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java:30-33
  - signal: production_code_evidence
    matched: Three RestClient instances (publish, Legacy EG token, enriched attributes) with synchronous outbound POST calls (topic E)
    evidence: EV-E-010, EV-E-011, EV-E-013, EV-E-014, EV-E-017
    confirming_topic: E
  evaluation_mode: full
  shared_service_effective_scope: not_applicable
  exclusion_reason: none
  rationale: Outbound HTTP clients exist in production code; the standard declares no shared service, so the scope gate passes.
  production_code_evidence_refs:
  - EV-E-010
  - EV-E-011
  - EV-E-013
  - EV-E-014
  - EV-E-017
  generic_pattern_note: RestClient identifies the HTTP client itself (sole registry owner http-client); apim pattern RestClient.Builder has no match.
  capability_check:
    registry_inventory_capabilities: []
    result: not_applicable
  scope_gate:
    effective_scope: not_applicable
    source: standard_declares_no_shared_service
    result: passed
  additional_gate: none
  requires_standard: none
  evidence_refs:
  - EV-A-178
  - EV-A-179
  - EV-A-180
  - EV-A-149
  repository_pattern_scan:
  - pattern: WebClient
    result: no_match
  - pattern: RestClient
    production_hits:
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java:10,22,28 (3)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java:12,28,35,56 (4)
    - source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java:9,28,32 (3)
  - pattern: RestTemplate
    result: no_match
  - pattern: HttpClient
    result: no_match
  - pattern: FeignClient
    result: no_match
  activation_signal: production_code_evidence
- id: confluent-kafka
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:221-247
  registry_evidence_ref: EV-A-109
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  grounding_file_exists: true
  standard_version: 3.2.0
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: production_code_evidence
    matched: Apache kafka-clients KafkaConsumer and AdminClient used by production code; dependency identity normalized to registry key confluent-kafka through the approved-context service key (composer decision CD-A-001)
    evidence: EV-A-176 source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java:134-138; EV-A-171 source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java:36-40; EV-A-147 source/build.gradle:48-48; EV-A-022 application-context/application-architecture-context.yml:216-223
  - signal: production_code_evidence
    matched: KafkaConsumer constructions in KafkaMessageCountService (24h, 7-day and on-demand) and the AdminClient bean in KafkaAdminConfig over SASL_SSL (topic D)
    evidence: EV-D-002, EV-D-005, EV-D-011, EV-D-013, EV-D-018, EV-D-025, EV-D-029
    confirming_topic: D
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Production code constructs Kafka consumers and an AdminClient; registry inventory_dependencies (confluent-kafka, spring-kafka) and repository_patterns (KafkaTemplate, KafkaListener, spring.kafka.bootstrap-servers, schema.registry.url) have no literal match, so activation rests on the normalization decision.
  production_code_evidence_refs:
  - EV-D-002
  - EV-D-005
  - EV-D-011
  - EV-D-013
  - EV-D-018
  - EV-D-025
  - EV-D-029
  literal_registry_match:
    inventory_dependencies: no_literal_match
    repository_patterns: no_match
  capability_check:
    registry_inventory_capabilities: []
    result: not_applicable
  scope_gate:
    effective_scope: in_scope
    source: application_context
    result: passed
  additional_gate: none
  requires_standard: none
  shared_service_scope_required: true
  scenario_ref: kafka_operating_scenario
  evidence_refs:
  - EV-A-176
  - EV-A-171
  - EV-A-172
  - EV-A-173
  - EV-A-174
  - EV-A-177
  - EV-A-147
  - EV-A-022
  repository_pattern_scan:
  - pattern: KafkaTemplate
    result: no_match
  - pattern: KafkaListener
    result: no_match
  - pattern: spring.kafka.bootstrap-servers
    result: no_match
  - pattern: schema.registry.url
    result: no_match
  activation_signal: production_code_evidence
  service_identity_basis: approved_context_service_key
  client_library: org.apache.kafka:kafka-clients 3.7.0 (pinned)
  inventory_dependency_match: confluent-kafka (normalized dependency ID; raw kafka-clients production use recorded under the approved-context service key, K10)
  registry_repository_patterns_literal_match: none (KafkaTemplate, KafkaListener, spring.kafka.bootstrap-servers, schema.registry.url); spring-kafka absent
  uncertainty_refs:
  - UNC-D-004
  - UNC-A-007
  evidence_gap_refs:
  - EG-D-002
- id: dse-cassandra
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:248-273
  registry_evidence_ref: EV-A-110
  grounding_file: grounding/dependencies/springboot-dse-cassandra.md
  grounding_file_exists: true
  standard_version: 2.1.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No DSE or Cassandra dependency or pattern; context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-024
  repository_pattern_scan:
  - pattern: DseSession
    result: no_match
  - pattern: DseCluster
    result: no_match
  - pattern: spring.data.cassandra
    result: no_match
  - pattern: cassandra.contact-points
    result: no_match
  activation_signal: none
- id: azure-managed-redis
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:274-294
  registry_evidence_ref: EV-A-111
  grounding_file: grounding/dependencies/springboot-azure-managed-redis.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Redis dependency or pattern; spring.session.store-type is mongodb, not redis; context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities: []
    capability_activation_allowed: false
    result: not_applicable
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-024
  - EV-A-188
  repository_pattern_scan:
  - pattern: RedisTemplate
    result: no_match
  - pattern: ReactiveRedisTemplate
    result: no_match
  - pattern: RedisCacheManager
    result: no_match
  - pattern: LettuceConnectionFactory
    result: no_match
  - pattern: JedisPool
    result: no_match
  - pattern: RedissonClient
    result: no_match
  - pattern: spring.data.redis
    result: no_match
  - pattern: spring.session.store-type=redis
    result: no_match
  activation_signal: none
- id: aks-istio
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:295-314
  registry_evidence_ref: EV-A-112
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: activated
  activation_route: approved_target_platform_capability
  matched_signals:
  - signal: architecture_declared_capability
    matched: 'registry capability runtime_platform: aks matched to approved context runtime_expectations jvm-runtime execution_platform: aks (key-name mapping, composer decision CD-A-002)'
    evidence: EV-A-005 application-context/application-architecture-context.yml:46-57; EV-A-004 application-context/application-architecture-context.yml:40-45; EV-A-030 application-context/application-architecture-context.yml:305-310
  evaluation_mode: repository_verifiable_controls_only
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Approved context declares AKS as the execution platform and lists aks-istio in_scope; registry sets capability_activation_allowed true; no repository-owned mesh or Kubernetes manifest exists in an enabled domain.
  integration_status: unconfirmed_in_repository
  capability_check:
    registry_inventory_capabilities:
    - 'runtime_platform: aks'
    - 'service_mesh: istio'
    capability_activation_allowed: true
    context_status: approved
    runtime_platform_aks: declared_as_execution_platform_aks
    service_mesh_istio: not_declared (scope rationale says Istio participation is not established)
  repository_pattern_result: no_match (VirtualService, DestinationRule, ServiceEntry, sidecar.istio.io, proxy.istio.io, istio-injection absent from all 136 files)
  capability_supported_entry_rule: satisfied by activation
  scope_gate:
    effective_scope: in_scope
    source: application_context
    result: passed
  additional_gate: none
  requires_standard: none
  evidence_refs:
  - EV-A-004
  - EV-A-005
  - EV-A-030
  - EV-A-023
  - EV-A-096
  - EV-A-093
  repository_pattern_scan:
  - pattern: VirtualService
    result: no_match
  - pattern: DestinationRule
    result: no_match
  - pattern: ServiceEntry
    result: no_match
  - pattern: sidecar.istio.io
    result: no_match
  - pattern: proxy.istio.io
    result: no_match
  - pattern: istio-injection
    result: no_match
  activation_signal: architecture_declared_capability
  capability_key_mapping: 'approved context declares execution_platform: aks under runtime_expectations.jvm-runtime (source and target); interpreted as the registry capability runtime_platform: aks (K11)'
  istio_repository_evidence: not_observed (approved context rationale states the same)
- id: azure-functions
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:315-337
  registry_evidence_ref: EV-A-113
  grounding_file: grounding/dependencies/springboot-azure-function.md
  grounding_file_exists: true
  standard_version: 2.2.0
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Functions artifacts or triggers; approved context declares no azure-function runtime platform (platform expectation not_expected); context scope out_of_scope.
  inventory_dependency_build_match: none
  capability_check:
    registry_inventory_capabilities:
    - 'runtime_platform: azure-function'
    capability_activation_allowed: true
    result: capability_not_declared_in_approved_context
  scope_gate:
    effective_scope: out_of_scope
    source: application_context
    result: not_reached_no_signal
  evidence_refs:
  - EV-A-024
  - EV-A-030
  repository_pattern_scan:
  - pattern: host.json
    result: no_match
  - pattern: function.json
    result: no_match
  - pattern: FunctionName
    result: no_match
  - pattern: HttpTrigger
    result: no_match
  - pattern: TimerTrigger
    result: no_match
  - pattern: QueueTrigger
    result: no_match
  - pattern: ServiceBusTrigger
    result: no_match
  - pattern: EventHubTrigger
    result: no_match
  - pattern: BlobTrigger
    result: no_match
  - pattern: DurableOrchestrationContext
    result: no_match
  activation_signal: none
- id: jvm-runtime
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:338-361
  registry_evidence_ref: EV-A-114
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  grounding_file_exists: true
  standard_version: 1.1.0
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: repository_pattern_evidence
    matched: build.gradle (repository-owned production build file)
    evidence: EV-A-142 source/build.gradle:1-8; EV-A-143 source/build.gradle:13-16
  - signal: repository_pattern_evidence
    matched: 'inventory_capabilities language: java, framework: spring-boot, runtime: jvm against the repository-derived application profile'
    evidence: EV-A-143 source/build.gradle:13-16; EV-A-159 source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java:22-34
  evaluation_mode: full
  shared_service_effective_scope: not_applicable
  exclusion_reason: none
  rationale: Repository-owned Gradle build and Spring Boot main class establish a JVM workload; gradlew JAVA_OPTS and -Xmx hits are build tooling and excluded.
  production_code_evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-021
  - EV-B-023
  - EV-B-024
  capability_check:
    registry_inventory_capabilities:
    - 'runtime: jvm'
    - 'language: java'
    - 'framework: spring-boot'
    capability_activation_allowed: false
    approved_context_declares: runtime_expectations.runtimes.jvm-runtime (runtime_family jvm, required)
    architecture_declared_capability_result: capability_activation_not_accepted_by_registry
    effect: none; production_dependency route already applies
  excluded_pattern_hits:
  - source/gradlew JAVA_OPTS and -Xmx (build tooling, generated_or_build_output class)
  - source/gradlew.bat JAVA_OPTS and -Xmx (build tooling)
  - source/.gitignore pom.xml text (not a build file)
  - documentation mentions of build.gradle
  scope_gate:
    effective_scope: not_applicable
    source: standard_declares_no_shared_service
    result: passed
  additional_gate: none
  requires_standard: none
  context_grounding_binding:
    standard_id: JVM-RUNTIME-RESILIENCY
    context_declared_version: 1.0.0
    registry_standard_version: 1.1.0
  evidence_refs:
  - EV-A-142
  - EV-A-143
  - EV-A-159
  - EV-A-160
  - EV-A-005
  - EV-A-006
  - EV-A-207
  repository_pattern_scan:
  - pattern: pom.xml
    non_production_hits:
    - source/.gitignore (5)
  - pattern: build.gradle
    non_production_hits:
    - source/GOLDEN_RECORD_SETUP.md (1)
    - source/QUICK_REFERENCE.md (1)
    - source/SWAGGER_COMPLETE_GUIDE.md (1)
    - source/SWAGGER_DOCUMENTATION.md (1)
    filename_matches:
    - source/build.gradle [production_build]
  - pattern: build.gradle.kts
    result: no_match
  - pattern: JAVA_TOOL_OPTIONS
    result: no_match
  - pattern: JAVA_OPTS
    non_production_hits:
    - source/gradlew (5)
    - source/gradlew.bat (2)
  - pattern: JDK_JAVA_OPTIONS
    result: no_match
  - pattern: -Xmx
    non_production_hits:
    - source/gradlew (1)
    - source/gradlew.bat (1)
  - pattern: -XX:MaxRAMPercentage
    result: no_match
  - pattern: spring.threads.virtual.enabled
    result: no_match
  - pattern: spring.lifecycle.timeout-per-shutdown-phase
    result: no_match
  activation_signal: repository_pattern_evidence
  corroborating_topic_b_evidence: Gradle Spring Boot 3.4.13 build with Java 17 and a single @SpringBootApplication main class (topic B)
- id: frontend-web-client
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:362-386
  registry_evidence_ref: EV-A-115
  grounding_file: grounding/dependencies/frontend-web-client.md
  grounding_file_exists: true
  standard_version: 1.0.0
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled in assessment scope; procedure step 1 stops here.
  assessment_domain: frontend_application
  requires_standard: none
  additional_gate: none
  evidence_refs:
  - EV-A-037
  - EV-A-045
  repository_pattern_scan:
  - pattern: package.json
    result: no_match
  - pattern: tsconfig.json
    result: no_match
  - pattern: index.html
    non_production_hits:
    - source/README.md (1)
    - source/SWAGGER_DOCUMENTATION.md (1)
    - source/SWAGGER_QUICK_START.md (1)
  - pattern: vite.config
    result: no_match
  - pattern: webpack.config
    result: no_match
  - pattern: angular.json
    result: no_match
  - pattern: next.config
    result: no_match
  activation_signal: none
- id: angular-rxjs
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:387-421
  registry_evidence_ref: EV-A-116
  grounding_file: grounding/dependencies/angular-rxjs.md
  grounding_file_exists: true
  standard_version: 1.0.0
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled in assessment scope; procedure step 1 stops here.
  assessment_domain: frontend_application
  requires_standard: frontend-web-client
  additional_gate: none
  evidence_refs:
  - EV-A-037
  - EV-A-045
  repository_pattern_scan:
  - pattern: angular.json
    result: no_match
  - pattern: '@angular/core'
    result: no_match
  - pattern: bootstrapApplication
    result: no_match
  - pattern: platformBrowserDynamic
    result: no_match
  - pattern: HttpInterceptor
    result: no_match
  - pattern: takeUntilDestroyed
    result: no_match
  - pattern: shareReplay
    result: no_match
  - pattern: switchMap
    result: no_match
  - pattern: .component.ts
    result: no_match
  - pattern: .module.ts
    result: no_match
  activation_signal: none
- id: react-ui
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:422-466
  registry_evidence_ref: EV-A-117
  grounding_file: grounding/dependencies/react-ui.md
  grounding_file_exists: true
  standard_version: 1.0.0
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled in assessment scope; procedure step 1 stops here.
  assessment_domain: frontend_application
  requires_standard: frontend-web-client
  additional_gate: none
  evidence_refs:
  - EV-A-037
  - EV-A-045
  repository_pattern_scan:
  - pattern: from "react"
    result: no_match
  - pattern: useEffect
    result: no_match
  - pattern: useState
    result: no_match
  - pattern: ErrorBoundary
    result: no_match
  - pattern: componentDidCatch
    result: no_match
  - pattern: createBrowserRouter
    result: no_match
  - pattern: useQuery
    result: no_match
  - pattern: useMutation
    result: no_match
  - pattern: createApi
    result: no_match
  - pattern: .tsx
    result: no_match
  activation_signal: none
- id: frontend-ssr-server
  registry_section: standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:467-499
  registry_evidence_ref: EV-A-118
  grounding_file: grounding/dependencies/frontend-ssr-server.md
  grounding_file_exists: true
  standard_version: 1.0.0
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled in assessment scope; procedure step 1 stops here.
  assessment_domain: frontend_application
  requires_standard: frontend-web-client
  additional_gate: ssr_detected
  evidence_refs:
  - EV-A-037
  - EV-A-045
  repository_pattern_scan:
  - pattern: next.config
    result: no_match
  - pattern: getServerSideProps
    result: no_match
  - pattern: ngExpressEngine
    result: no_match
  - pattern: CommonEngine
    result: no_match
  - pattern: provideServerRendering
    result: no_match
  - pattern: renderToPipeableStream
    result: no_match
  - pattern: renderToString
    result: no_match
  - pattern: createRequestHandler
    result: no_match
  - pattern: server.ts
    result: no_match
  activation_signal: none
- id: cicd-pipeline-resiliency
  registry_section: assessment_domain_standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:501-515
  registry_evidence_ref: EV-A-119
  grounding_file: grounding/dependencies/cicd-pipeline-resiliency.md
  grounding_file_exists: true
  standard_version: 1.0.0
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: cicd_pipeline is disabled in assessment scope; matching repository files are recorded presence-only.
  assessment_domain: cicd_pipeline
  repository_owned_artifacts_presence_only: true
  evidence_refs:
  - EV-A-037
  repository_pattern_scan:
  - pattern: .github/workflows/*.yml
    filename_matches:
    - source/.github/workflows/build-on-commit.yml [disabled:cicd_pipeline]
    - source/.github/workflows/deploy-nonprod.yml [disabled:cicd_pipeline]
    - source/.github/workflows/deploy-prod.yml [disabled:cicd_pipeline]
    - source/.github/workflows/nightly_veracode_scan.yml [disabled:cicd_pipeline]
    - source/.github/workflows/oneclick-cicd-nonprod.yml [disabled:cicd_pipeline]
  - pattern: .github/workflows/*.yaml
    result: no_match
  - pattern: azure-pipelines.yml
    result: no_match
  - pattern: azure-pipelines.yaml
    result: no_match
  - pattern: pipelines/*.yml
    result: no_match
  - pattern: pipelines/*.yaml
    result: no_match
  activation_signal: none
- id: container-build-resiliency
  registry_section: assessment_domain_standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:516-528
  registry_evidence_ref: EV-A-120
  grounding_file: grounding/dependencies/container-build-resiliency.md
  grounding_file_exists: true
  standard_version: 1.0.0
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: container_build is disabled in assessment scope; matching repository files are recorded presence-only.
  assessment_domain: container_build
  repository_owned_artifacts_presence_only: true
  evidence_refs:
  - EV-A-037
  repository_pattern_scan:
  - pattern: Dockerfile
    filename_matches:
    - source/Dockerfile [disabled:container_build]
  - pattern: Dockerfile.*
    result: no_match
  - pattern: docker/*.Dockerfile
    result: no_match
  - pattern: container/*.Dockerfile
    result: no_match
  activation_signal: none
- id: kubernetes-deployment-resiliency
  registry_section: assessment_domain_standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:529-547
  registry_evidence_ref: EV-A-121
  grounding_file: grounding/dependencies/kubernetes-deployment-resiliency.md
  grounding_file_exists: true
  standard_version: 1.1.0
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: deployment_configuration is disabled in assessment scope; matching repository files are recorded presence-only.
  assessment_domain: deployment_configuration
  repository_owned_artifacts_presence_only: true
  evidence_refs:
  - EV-A-037
  repository_pattern_scan:
  - pattern: deployment*.yml
    result: no_match
  - pattern: deployment*.yaml
    result: no_match
  - pattern: statefulset*.yml
    result: no_match
  - pattern: statefulset*.yaml
    result: no_match
  - pattern: service*.yml
    result: no_match
  - pattern: service*.yaml
    result: no_match
  - pattern: k8s/**/*.yml
    result: no_match
  - pattern: k8s/**/*.yaml
    result: no_match
  - pattern: manifests/**/*.yml
    result: no_match
  - pattern: manifests/**/*.yaml
    result: no_match
  activation_signal: none
- id: helm-kustomize-resiliency
  registry_section: assessment_domain_standards
  registry_lines: grounding/registry/dependency-standard-registry.yml:548-564
  registry_evidence_ref: EV-A-122
  grounding_file: grounding/dependencies/helm-kustomize-resiliency.md
  grounding_file_exists: true
  standard_version: 1.1.0
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: deployment_configuration is disabled in assessment scope; matching repository files are recorded presence-only.
  assessment_domain: deployment_configuration
  repository_owned_artifacts_presence_only: true
  evidence_refs:
  - EV-A-037
  repository_pattern_scan:
  - pattern: Chart.yaml
    result: no_match
  - pattern: values*.yml
    result: no_match
  - pattern: values*.yaml
    result: no_match
  - pattern: templates/**/*.yaml
    result: no_match
  - pattern: kustomization.yml
    result: no_match
  - pattern: kustomization.yaml
    result: no_match
  - pattern: overlays/**/*.yml
    result: no_match
  - pattern: overlays/**/*.yaml
    result: no_match
  activation_signal: none
```

### Dependency Standards and Assessment-Domain Standards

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

```yaml
baseline_standards:
- id: springboot-aks-active-active-master
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  load_basis: baseline master standard for every Spring Boot active-active assessment
```

```yaml
assessment_domain_standards_to_load: []
```

### Dependency Standard Gaps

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

```yaml
dependency_standard_gap_candidates_A:
- id: ibm-db2
  candidate_id: GAP-A-001
  evidence:
  - EV-A-146
  - EV-A-183
  - EV-A-184
  - EV-A-185
  - EV-A-193
  - EV-A-003
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  preliminary_status: candidate
  production_use_basis: DB2 datasource and JdbcTemplate beans exist only when simsdb2.enabled=true (default false); DivisionExpansionService uses the optional template. Topic C decides production use.
  registry_token_count_db2: 0
  composer_disposition: recorded_as_dependency_standard_gap
- id: smtp-mail
  candidate_id: GAP-A-002
  evidence:
  - EV-A-145
  - EV-A-181
  - EV-A-182
  - EV-A-190
  - EV-A-192
  - EV-A-003
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  preliminary_status: candidate
  production_use_basis: EmailReportService sends through JavaMailSender; report.email.enabled defaults true. Topic E confirms production use.
  registry_token_count_mail: 0
  composer_disposition: recorded_as_dependency_standard_gap
- id: spring-session-mongodb
  candidate_id: GAP-A-003
  evidence:
  - EV-A-154
  - EV-A-188
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  preliminary_status: candidate_likely_covered_by_mongodb
  production_use_basis: spring-session-data-mongodb is declared and spring.session keys select mongodb; the session store runs on the in_scope mongodb service, so the mongodb standard may cover it as a MongoDB integration. Topic C confirms the session repository bean.
  composer_disposition: no_gap_covered_by_mongodb_standard_as_use_of_MDB-INT-001
- id: freemarker
  candidate_id: GAP-A-004
  evidence:
  - EV-A-152
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  preliminary_status: candidate_in_process_library
  production_use_basis: spring-boot-starter-freemarker renders .ftl/.ftlh templates inside the service process; it is not a remote or shared dependency.
  composer_disposition: no_gap_in_process_library
```

```yaml
registry_gap_candidates_E:
- id: GAP-E-001
  dependency: SMTP mail (spring-boot-starter-mail, JavaMailSender)
  production_use: confirmed (two send sites, HTTP-triggered)
  registry_entry: none
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  evidence_refs:
  - EV-E-018
  - EV-E-020
  - EV-E-021
  - EV-E-041
- id: GAP-E-002
  dependency: microsoft-graph and azure-identity
  production_use: declared_only (no usage in source)
  registry_entry: not applicable (no matching registry key; declared-only activates nothing)
  gap_reason: none
  downstream_action: record as declared-only dependency
  evidence_refs:
  - EV-E-042
```

## Inventory Summary

```yaml
inventory_summary:
  evidence_items_by_topic:
    A: 207
    B: 110
    C: 118
    D: 56
    E: 131
    F: 64
    G: 66
  evidence_items_total: 752
  evidence_gaps_by_topic:
    A: 12
    B: 7
    C: 9
    D: 8
    E: 6
    F: 4
    G: 5
  evidence_gaps_total: 51
  uncertainties_by_topic:
    A: 18
    B: 8
    C: 5
    D: 5
    E: 6
    F: 6
    G: 4
  uncertainties_total: 52
  standard_candidates: 24
  standards_by_status:
    not_activated: 11
    activated_production_dependency: 4
    activated_approved_target_platform_capability: 1
    not_applicable: 8
  dependency_standards_to_load:
  - mongodb
  - http-client
  - confluent-kafka
  - aks-istio
  - jvm-runtime
  baseline_standards:
  - springboot-aks-active-active-master
  assessment_domain_standards_to_load: []
  dependency_standard_gaps:
  - ibm-db2
  - smtp-mail
  confirmed_dependencies:
  - mongodb
  - confluent-kafka
  - http-client
  - jvm-runtime
  - ibm-db2
  - smtp-mail
  declared_only_dependency_count: 14
  repository_observed_interactions:
    inbound_contracts: 73
    direct_outbound_dependencies: 4
    produced_events: 0
    consumed_events: 4
    scheduled_workloads: 7
    direct_state_stores: 3
    direct_secret_sources: 3
    unresolved_endpoint_aliases: 3
  health_probe_controls:
    total: 65
    by_load_status:
      baseline_master: 17
      loaded_full: 17
      loaded_repository_verifiable_only: 9
      not_activated: 14
      not_applicable_domain_disabled: 8
  external_side_effect_candidates: 8
  mongodb_scope_bindings:
  - MDB-INT-001
  - MDB-INT-002
  architecture_conflicts: []
  kafka_operating_scenario: independent_regional_active_active (KAFKA-SCENARIO-006, consistent)
  composer_adjustments:
  - ADJ-001
  - ADJ-002
  - ADJ-003
  - ADJ-004
  - ADJ-005
  - ADJ-006
  - ADJ-007
  - ADJ-008
  - ADJ-009
  - ADJ-010
  composer_reconciliations:
  - RCN-001
  - RCN-002
  - RCN-003
  - RCN-004
  - RCN-005
  - RCN-006
  - RCN-007
  - RCN-008
  - RCN-009
  - RCN-010
  - RCN-011
  - RCN-012
  composer_observations:
  - OBS-001
  - OBS-002
  - OBS-003
  scope_domains:
    enabled:
    - application_code
    - application_configuration
    disabled:
    - container_build
    - cicd_pipeline
    - deployment_configuration
    - frontend_application
    - infrastructure_as_code
    - deployed_infrastructure
  snapshot:
    type: workspace_snapshot
    identifier: sha256:8238ba2eb620f3b0c6708d50cd389d90d70c8b5a2b873b91ec4b1812d0aec2fd
    file_count: 136
```

### Evidence Register: Topic A (Governance, Scope, Registry, Scenario, Snapshot)

```yaml
evidence_A:
- id: EV-A-001
  file: application-context/application-architecture-context.yml
  symbol: document_type
  start_line: 2
  end_line: 4
  observation: Front matter declares schema_version 3.1.0, document_type application_architecture_context, and document lifecycle_status approved.
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 4
    status: exact
- id: EV-A-002
  file: application-context/application-architecture-context.yml
  symbol: repository_name
  start_line: 8
  end_line: 18
  observation: metadata declares application_name MSP Golden Record Dashboard, repository_name meitem-golden-rec-stats, business_role MEITEM Team, context_owner MEITEM Team, lifecycle_status
    approved, approval_reference to Atlas-design.md#contract, approved_by MEITEM Team, approved_at 2024-06-06, version 1.0.0, sample_only false, source_state_is_illustrative false; no
    context_id key is present.
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 18
    status: exact
- id: EV-A-003
  file: application-context/application-architecture-context.yml
  symbol: description
  start_line: 19
  end_line: 30
  observation: metadata.description narrates Spring Boot 3.4 / Java 17 with FreeMarker UI and REST APIs, two MongoDB Atlas databases, HTTP sessions in MongoDB, consumption of MEITEM-GOLDEN-RECORD
    over SASL_SSL without producing, proxying publish requests to the remote GoldenRecord publish API, optional IBM DB2 (SIMS) queries, SMTP email reports, and states that repository
    evidence does not establish deployed topology or the Kafka hosting provider.
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 30
    status: exact
- id: EV-A-004
  file: application-context/application-architecture-context.yml
  symbol: execution_platform
  start_line: 40
  end_line: 45
  observation: 'runtime_expectations jvm-runtime source: lifecycle current, runtime_family jvm, runtime_version unknown, execution_platform aks, containerized true.'
  confidence: high
  original_line_range:
    start_line: 40
    end_line: 45
    status: exact
- id: EV-A-005
  file: application-context/application-architecture-context.yml
  symbol: execution_platform
  start_line: 46
  end_line: 57
  observation: 'runtime_expectations jvm-runtime target: approved_target, minimum_runtime_version unknown, execution_platform aks, containerized true, required_capabilities container_awareness,
    bounded_heap_strategy, graceful_shutdown, readiness_withdrawal, runtime_observability all required.'
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 57
    status: exact
- id: EV-A-006
  file: application-context/application-architecture-context.yml
  symbol: registry_id
  start_line: 58
  end_line: 62
  observation: 'jvm-runtime grounding binding: standard_id JVM-RUNTIME-RESILIENCY, registry_id jvm-runtime, path grounding/dependencies/jvm-runtime-resiliency.md, version 1.0.0.'
  confidence: high
  original_line_range:
    start_line: 58
    end_line: 62
    status: exact
- id: EV-A-007
  file: application-context/application-architecture-context.yml
  symbol: active_standby
  start_line: 65
  end_line: 73
  observation: 'deployment_evolution.source: current_baseline, operating_model active_standby, traffic_model single_active, westus primary active and eastus disaster_recovery standby.'
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 73
    status: exact
- id: EV-A-008
  file: application-context/application-architecture-context.yml
  symbol: active_active
  start_line: 74
  end_line: 82
  observation: 'deployment_evolution.target: approved_target_deployment, operating_model active_active, traffic_model multi_active, westus2 and westus both active.'
  confidence: high
  original_line_range:
    start_line: 74
    end_line: 82
    status: exact
- id: EV-A-009
  file: application-context/application-architecture-context.yml
  symbol: source_to_target
  start_line: 83
  end_line: 89
  observation: transition source_to_target with assessment_focus target_state_code_readiness; target must not be reported as current; source and target regions must not be merged; source/target
    difference is not treated as a defect.
  confidence: high
  original_line_range:
    start_line: 83
    end_line: 89
    status: exact
- id: EV-A-010
  file: application-context/application-architecture-context.yml
  symbol: authoritative_business_state
  start_line: 91
  end_line: 96
  observation: 'authoritative_state: dependency mongodb, role authoritative_business_state, source active_standby, target active_active.'
  confidence: high
  original_line_range:
    start_line: 91
    end_line: 96
    status: exact
- id: EV-A-011
  file: application-context/application-architecture-context.yml
  symbol: global_cluster
  start_line: 98
  end_line: 101
  observation: 'dependency_variants declares only mongodb: source provider atlas deployment_model replica_set; target provider atlas deployment_model global_cluster. No cosmosdb variant
    object is declared.'
  confidence: high
  original_line_range:
    start_line: 98
    end_line: 101
    status: exact
- id: EV-A-012
  file: application-context/application-architecture-context.yml
  symbol: current_baseline
  start_line: 105
  end_line: 107
  observation: 'Atlas contract source: contract_status current_baseline with a template-style description sentence.'
  confidence: high
  original_line_range:
    start_line: 105
    end_line: 107
    status: exact
- id: EV-A-013
  file: application-context/application-architecture-context.yml
  symbol: single_primary_per_shard
  start_line: 108
  end_line: 135
  observation: 'Atlas contract target: contract_status approved, single_primary_per_shard true, unrestricted_multi_primary_per_record false, zones westus2-zone and westus-zone with electable
    regions, and all reference fields pointing to Atlas-design.md#contract or Processing-design.md#contract.'
  confidence: high
  original_line_range:
    start_line: 108
    end_line: 135
    status: exact
- id: EV-A-014
  file: application-context/application-architecture-context.yml
  symbol: KAFKA-SCENARIO-006
  start_line: 137
  end_line: 144
  observation: 'kafka_operating_model: scenario_policy_id KAFKA-OPERATING-SCENARIO, expected_scenario_rule_id KAFKA-SCENARIO-006; source scenario active_standby, single_active, independent_regional_clusters,
    stretched_cluster false, cluster_per_region true.'
  confidence: high
  original_line_range:
    start_line: 137
    end_line: 144
    status: exact
- id: EV-A-015
  file: application-context/application-architecture-context.yml
  symbol: independent_regional_active_active
  start_line: 145
  end_line: 149
  observation: 'kafka_operating_model.target: approved_target, scenario independent_regional_active_active, regional_processing_model multi_active, independent_regional_clusters, stretched_cluster
    false, cluster_per_region true.'
  confidence: high
  original_line_range:
    start_line: 145
    end_line: 149
    status: exact
- id: EV-A-016
  file: application-context/application-architecture-context.yml
  symbol: reporting_rule
  start_line: 150
  end_line: 150
  observation: 'reporting_rule: Rule 006 applies to the target only after approval; source is migration context, not an additional supported Atlas target.'
  confidence: high
  original_line_range:
    start_line: 150
    end_line: 150
    status: exact
- id: EV-A-017
  file: application-context/application-architecture-context.yml
  symbol: default_assessment_state
  start_line: 152
  end_line: 166
  observation: shared_service_operating_models 1.1.0, default_assessment_state target; mongodb and confluent-kafka source active_standby, target active_active.
  confidence: high
  original_line_range:
    start_line: 152
    end_line: 166
    status: exact
- id: EV-A-018
  file: application-context/application-architecture-context.yml
  symbol: recover_without_process_restart
  start_line: 170
  end_line: 179
  observation: 'mongodb connectivity: source driver_topology_discovery; target atlas_global_cluster_driver_discovery, topology_discovery_required true, recover_without_process_restart
    true, external_evidence_required deployed_zones_and_shards, electable_nodes_and_quorum, regional_failover_behavior.'
  confidence: high
  original_line_range:
    start_line: 170
    end_line: 179
    status: exact
- id: EV-A-019
  file: application-context/application-architecture-context.yml
  symbol: topic_mirroring_required
  start_line: 180
  end_line: 201
  observation: 'confluent-kafka connectivity: independent_regional_clusters, local_region_affinity_required true, mirroring_contract topic_mirroring_required true, accepted mechanisms
    cluster_linking and approved_replication_platform, business and compacted topics, offset_translation_required true, four references to Kafka-design.md#contract.'
  confidence: high
  original_line_range:
    start_line: 180
    end_line: 201
    status: exact
- id: EV-A-020
  file: application-context/application-architecture-context.yml
  symbol: default_scope
  start_line: 203
  end_line: 206
  observation: 'shared_service_assessment_scope: contract_version 1.0.0, default_scope in_scope, canonical_key_source dependency_standard_registry.'
  confidence: high
  original_line_range:
    start_line: 203
    end_line: 206
    status: exact
- id: EV-A-021
  file: application-context/application-architecture-context.yml
  symbol: in_scope
  start_line: 208
  end_line: 215
  observation: 'mongodb scope entry: in_scope, rationale cites MongoDbConfiguration clients for golden record and MEITEM source Atlas databases and Spring Session in MongoDB, scope_owner
    application_architecture.'
  confidence: high
  original_line_range:
    start_line: 208
    end_line: 215
    status: exact
- id: EV-A-022
  file: application-context/application-architecture-context.yml
  symbol: in_scope
  start_line: 216
  end_line: 223
  observation: 'confluent-kafka scope entry: in_scope, rationale cites KafkaMessageCountService consumers and KafkaAdminConfig AdminClient over SASL_SSL, no production of messages, hosting
    provider not established; scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 216
    end_line: 223
    status: exact
- id: EV-A-023
  file: application-context/application-architecture-context.yml
  symbol: in_scope
  start_line: 224
  end_line: 229
  observation: 'aks-istio scope entry: in_scope, rationale says repository workflows deploy to AKS through Helm and Istio mesh participation is not established; scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 224
    end_line: 229
    status: exact
- id: EV-A-024
  file: application-context/application-architecture-context.yml
  symbol: out_of_scope
  start_line: 230
  end_line: 261
  observation: Eight consecutive out_of_scope entries (apim, appgateway-glb, azure-functions, azure-managed-redis, azure-sql, cosmosdb, dse-cassandra, eventhubs), each with the rationale
    that no production client, configuration, or deployment evidence was found, scope_owner application_architecture.
  confidence: high
  original_line_range:
    start_line: 230
    end_line: 261
    status: exact
- id: EV-A-025
  file: application-context/application-architecture-context.yml
  symbol: out_of_scope
  start_line: 262
  end_line: 268
  observation: 'keyvault scope entry: out_of_scope; rationale says no Key Vault client found, secrets read from environment variables, platform-side Key Vault injection not in repository
    scope.'
  confidence: high
  original_line_range:
    start_line: 262
    end_line: 268
    status: exact
- id: EV-A-026
  file: application-context/application-architecture-context.yml
  symbol: out_of_scope
  start_line: 269
  end_line: 272
  observation: 'postgresql scope entry: out_of_scope with the no-evidence rationale.'
  confidence: high
  original_line_range:
    start_line: 269
    end_line: 272
    status: exact
- id: EV-A-027
  file: application-context/application-architecture-context.yml
  symbol: out_of_scope
  start_line: 273
  end_line: 278
  observation: 'storage-blob scope entry: out_of_scope; rationale says blob settings appear only in test configuration and are not read by production code.'
  confidence: high
  original_line_range:
    start_line: 273
    end_line: 278
    status: exact
- id: EV-A-028
  file: application-context/application-architecture-context.yml
  symbol: render_scope_summary
  start_line: 279
  end_line: 282
  observation: 'scope reporting: render_scope_summary true, non_in_scope_records_are_findings false, non_in_scope_records_receive_priority false.'
  confidence: high
  original_line_range:
    start_line: 279
    end_line: 282
    status: exact
- id: EV-A-029
  file: application-context/application-architecture-context.yml
  symbol: keyvault
  start_line: 294
  end_line: 304
  observation: 'dependency_expectations: mongodb required, confluent-kafka required, keyvault required; azure-managed-redis, azure-sql, cosmosdb, dse-cassandra, eventhubs, postgresql,
    storage-blob not_expected.'
  confidence: high
  original_line_range:
    start_line: 294
    end_line: 304
    status: exact
- id: EV-A-030
  file: application-context/application-architecture-context.yml
  symbol: aks-istio
  start_line: 305
  end_line: 310
  observation: 'platform_capability_expectations: jvm-runtime required, aks-istio optional, apim not_expected, appgateway-glb not_expected, azure-functions not_expected.'
  confidence: high
  original_line_range:
    start_line: 305
    end_line: 310
    status: exact
- id: EV-A-031
  file: application-context/application-architecture-context.yml
  symbol: not_expected
  start_line: 289
  end_line: 293
  observation: 'allowed_expected_statuses: required, optional, not_expected, unknown.'
  confidence: high
  original_line_range:
    start_line: 289
    end_line: 293
    status: exact
- id: EV-A-032
  file: application-context/application-architecture-context.yml
  symbol: present
  start_line: 312
  end_line: 314
  observation: 'external_side_effects: present unknown, types empty.'
  confidence: high
  original_line_range:
    start_line: 312
    end_line: 314
    status: exact
- id: EV-A-033
  file: application-context/application-architecture-context.yml
  symbol: assess_code_against
  start_line: 316
  end_line: 328
  observation: 'assessment_guidance: application context primary authority, repository evidence validates implementation, conflicts route to architecture review, shared-service scope
    interpretation with downstream recalculation prohibited, assess_code_against target, do not merge regions, do not report target as current.'
  confidence: high
  original_line_range:
    start_line: 316
    end_line: 328
    status: exact
- id: EV-A-034
  file: application-context/application-architecture-context.yml
  symbol: infrastructure_findings_allowed
  start_line: 329
  end_line: 334
  observation: 'finding_boundary block: source/target difference excluded, repository evidence required, missing deployed target infrastructure is an evidence gap, context conflict is
    not a code defect, infrastructure records not allowed.'
  confidence: high
  original_line_range:
    start_line: 329
    end_line: 334
    status: exact
- id: EV-A-035
  file: application-context/application-architecture-context.yml
  symbol: Expectations guide discovery
  start_line: 284
  end_line: 287
  observation: Column-0 comment block states that keys must match registry IDs, allowed statuses, and that expectations guide discovery but do not override repository evidence.
  confidence: high
  original_line_range:
    start_line: 284
    end_line: 287
    status: exact
- id: EV-A-036
  file: application-context/assessment-scope-context.yml
  symbol: assessment_scope_context
  start_line: 2
  end_line: 7
  observation: 'Scope context front matter: schema_version 1.1.0, document_type assessment_scope_context, lifecycle_status active, context_id default-assessment-scope, context_version
    1.1.0, owner Cloud Architecture Team.'
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 7
    status: exact
- id: EV-A-037
  file: application-context/assessment-scope-context.yml
  symbol: application_code
  start_line: 9
  end_line: 17
  observation: 'assessment_scope: application_code and application_configuration enabled; container_build, cicd_pipeline, deployment_configuration, frontend_application, infrastructure_as_code,
    deployed_infrastructure disabled.'
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 17
    status: exact
- id: EV-A-038
  file: application-context/assessment-scope-context.yml
  symbol: repository_owned_only
  start_line: 18
  end_line: 24
  observation: 'scope_rules: repository_owned_only true, externally_owned_assets evidence_gap_only, missing_context_behavior use_governed_defaults, unknown_ownership_behavior not_assessed,
    deployed_infrastructure_findings_allowed false, pcf_findings_allowed false (key not declared by the schema).'
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 24
    status: exact
- id: EV-A-039
  file: application-context/assessment-scope-context.yml
  symbol: all_priorities
  start_line: 26
  end_line: 36
  observation: 'report_preferences.finding_selection: mode all_priorities, include_priorities P0-P3, include_conditional_findings true, include_verified_controls false, include_evidence_gaps
    true, excluded_priority_behavior omit_from_filtered_report.'
  confidence: high
  original_line_range:
    start_line: 26
    end_line: 36
    status: exact
- id: EV-A-040
  file: application-context/assessment-scope-context.yml
  symbol: hidden
  start_line: 37
  end_line: 44
  observation: 'report_preferences.testing_output: mode hidden; show_test_findings true; show_test_code, show_validation_commands, show_acceptance_criteria, show_validation_evidence,
    include_consolidated_validation_strategy false.'
  confidence: high
  original_line_range:
    start_line: 37
    end_line: 44
    status: exact
- id: EV-A-041
  file: application-context/assessment-scope-context.yml
  symbol: report_section_order
  start_line: 46
  end_line: 51
  observation: 'report_preferences.finding_classification_output: both classes included, section order resiliency then non_resiliency, priority order P0-P3, non_resiliency_allowed_priorities
    P2 and P3.'
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 51
    status: exact
- id: EV-A-042
  file: grounding/governance/assessment-scope-schema.yml
  symbol: assessment_scope_schema
  start_line: 2
  end_line: 5
  observation: 'Schema front matter: schema_version 1.1.0, document_type assessment_scope_schema, schema_id ASSESSMENT-SCOPE-CONTEXT, lifecycle_status active.'
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 5
    status: exact
- id: EV-A-043
  file: grounding/governance/assessment-scope-schema.yml
  symbol: deployed_infrastructure
  start_line: 8
  end_line: 16
  observation: 'allowed_domains: per-domain allowed values; frontend_application allows inventory_only; infrastructure_as_code allows inventory_only and findings_enabled; deployed_infrastructure
    allows only disabled.'
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 16
    status: exact
- id: EV-A-044
  file: grounding/governance/assessment-scope-schema.yml
  symbol: application_configuration
  start_line: 17
  end_line: 25
  observation: 'defaults: application_code and application_configuration enabled; all other domains disabled.'
  confidence: high
  original_line_range:
    start_line: 17
    end_line: 25
    status: exact
- id: EV-A-045
  file: grounding/governance/assessment-scope-schema.yml
  symbol: disabled_makes_all_frontend_controls_not_applicable
  start_line: 26
  end_line: 40
  observation: 'frontend_application_domain: standards FRONTEND-WEB-CLIENT, ANGULAR-RXJS, REACT-UI, FRONTEND-SSR-SERVER; disabled makes all frontend controls not_applicable.'
  confidence: high
  original_line_range:
    start_line: 26
    end_line: 40
    status: exact
- id: EV-A-046
  file: grounding/governance/assessment-scope-schema.yml
  symbol: roadmap_only
  start_line: 47
  end_line: 73
  observation: 'testing_output_schema: mode required with full, summary, roadmap_only, hidden; boolean flags for the show_* and include_consolidated_validation_strategy keys.'
  confidence: high
  original_line_range:
    start_line: 47
    end_line: 73
    status: exact
- id: EV-A-047
  file: grounding/governance/assessment-scope-schema.yml
  symbol: include_priorities_must_be_unique
  start_line: 75
  end_line: 100
  observation: 'report_finding_selection: allowed modes all_priorities and priority_filter, allowed priorities P0-P3, defaults, and validation_rules (non-empty, unique, allowed values,
    selection does not change Step 2 or Step 3A data).'
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 100
    status: exact
- id: EV-A-048
  file: grounding/governance/assessment-scope-schema.yml
  symbol: report_section_order
  start_line: 101
  end_line: 105
  observation: 'Top-level finding_classification_output: required report_section_order [resiliency, non_resiliency] and priority_order_within_each_class [P0, P1, P2, P3].'
  confidence: high
  original_line_range:
    start_line: 101
    end_line: 105
    status: exact
- id: EV-A-049
  file: grounding/governance/assessment-scope-schema.yml
  symbol: external_configuration_sources
  start_line: 113
  end_line: 117
  observation: 'external_configuration_sources_schema: context_key external_configuration_sources, type list, default [].'
  confidence: high
  original_line_range:
    start_line: 113
    end_line: 117
    status: exact
- id: EV-A-050
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: architecture_only
  start_line: 17
  end_line: 17
  observation: 'allowed_scope_values: in_scope, out_of_scope, informational_only, architecture_only.'
  confidence: high
  original_line_range:
    start_line: 17
    end_line: 17
    status: exact
- id: EV-A-051
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: control_evaluation
  start_line: 27
  end_line: 34
  observation: 'out_of_scope definition: inventory required, architecture_reasoning allowed, control_evaluation, observations, remediation_planning and implementation prohibited.'
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 34
    status: exact
- id: EV-A-052
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: scope_owner
  start_line: 51
  end_line: 53
  observation: 'service_entry_schema required_fields: assessment_scope, rationale, scope_owner.'
  confidence: high
  original_line_range:
    start_line: 51
    end_line: 53
    status: exact
- id: EV-A-053
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: variant_to_service_key
  start_line: 54
  end_line: 71
  observation: 'provider_aware_scope_binding: standard SPRINGBOOT-MONGODB resolved per production_integration; native_mongodb maps to mongodb, cosmos_mongo_ru and cosmos_mongo_vcore
    map to cosmosdb; unknown provider gives not_assessed routed to architecture_governance_review; output fields and rules including URI scheme alone does not establish Atlas and mongo-atlas
    is not canonical.'
  confidence: high
  original_line_range:
    start_line: 54
    end_line: 71
    status: exact
- id: EV-A-054
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: SCOPE-006
  start_line: 72
  end_line: 84
  observation: 'consistency_rules SCOPE-001 through SCOPE-006 (SCOPE-006: service keys must be canonical dependency-standard registry identifiers).'
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 84
    status: exact
- id: EV-A-055
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: missing_service_entry
  start_line: 85
  end_line: 88
  observation: 'default_behavior: missing section gives in_scope with context limitation; missing service entry gives in_scope with scope_source default_scope; invalid entry blocked
    and routed to governance.'
  confidence: high
  original_line_range:
    start_line: 85
    end_line: 88
    status: exact
- id: EV-A-056
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: service_keys_canonical
  start_line: 96
  end_line: 105
  observation: 'validation required_checks: context_root_valid, scope_values_valid, service_keys_canonical, required_fields_present, non_in_scope not evaluated or prioritized, scope_summary_reconciles;
    status values passed, failed, partial.'
  confidence: high
  original_line_range:
    start_line: 96
    end_line: 105
    status: exact
- id: EV-A-057
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: required_in_scope_services
  start_line: 112
  end_line: 116
  observation: 'atlas_kafka_active_active_scope_rule: required_in_scope_services mongodb and confluent-kafka; partial scope gives architecture reasoning only.'
  confidence: high
  original_line_range:
    start_line: 112
    end_line: 116
    status: exact
- id: EV-A-058
  file: grounding/governance/shared-service-operating-model-policy.yml
  symbol: SHARED-SERVICE-OPERATING-MODEL
  start_line: 1
  end_line: 4
  observation: 'Shared-service operating-model policy: schema_version 1.3.0, policy_id SHARED-SERVICE-OPERATING-MODEL, lifecycle active.'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 4
    status: exact
- id: EV-A-059
  file: grounding/governance/shared-service-operating-model-policy.yml
  symbol: global_cluster
  start_line: 56
  end_line: 65
  observation: 'atlas_kafka_active_active_pairing: mongodb and confluent-kafka active_active, provider atlas, deployment_model global_cluster, Kafka scenario independent_regional_active_active,
    multi_active, single_primary_per_shard true.'
  confidence: high
  original_line_range:
    start_line: 56
    end_line: 65
    status: exact
- id: EV-A-060
  file: grounding/governance/shared-service-operating-model-policy.yml
  symbol: provider_aware_scope_binding
  start_line: 49
  end_line: 54
  observation: 'assessment_scope_rules: scope resolved independently from operating/connectivity models; MongoDB driver integrations resolve through provider_aware_scope_binding.'
  confidence: high
  original_line_range:
    start_line: 49
    end_line: 54
    status: exact
- id: EV-A-061
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-OPERATING-SCENARIO
  start_line: 1
  end_line: 4
  observation: 'Kafka policy front lines: schema_version 3.4.0, policy_id KAFKA-OPERATING-SCENARIO, lifecycle active.'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 4
    status: exact
- id: EV-A-062
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: policy_version
  start_line: 408
  end_line: 408
  observation: Kafka policy policy_version 3.4.0 declared on the last line of the file.
  confidence: high
  original_line_range:
    start_line: 408
    end_line: 408
    status: exact
- id: EV-A-063
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: context_id is not required
  start_line: 23
  end_line: 26
  observation: 'context_contract notes: context_id is not required; context_version maps to metadata.version.'
  confidence: high
  original_line_range:
    start_line: 23
    end_line: 26
    status: exact
- id: EV-A-064
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-OPERATING-SCENARIO
  start_line: 177
  end_line: 191
  observation: 'context_validation rules: both lifecycle statuses approved, scenario_policy_id equals KAFKA-OPERATING-SCENARIO, expected rule present in policy, supported scenarios and
    processing models, stretched_cluster false, cluster_per_region true, independent_regional_active_active needs multi_active.'
  confidence: high
  original_line_range:
    start_line: 177
    end_line: 191
    status: exact
- id: EV-A-065
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-006
  start_line: 328
  end_line: 347
  observation: 'KAFKA-SCENARIO-006: approved Atlas Global Cluster authoritative state permits independent regional active-active Kafka; when_all mongodb authoritative, atlas provider,
    global_cluster target, both services active_active, no authoritative azure-sql; contract policy validation consistent; expected target independent_regional_active_active, multi_active,
    independent regional clusters, topic_mirroring_required; validation_status consistent; architecture_confirmation_required false; repository_only_inference_allowed false; precedence
    5.'
  confidence: high
  original_line_range:
    start_line: 328
    end_line: 347
    status: exact
- id: EV-A-066
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-005
  start_line: 316
  end_line: 327
  observation: 'KAFKA-SCENARIO-005 otherwise rule: unresolved scenario, not_assessed, architecture_confirmation_required true, precedence 6.'
  confidence: high
  original_line_range:
    start_line: 316
    end_line: 327
    status: exact
- id: EV-A-067
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: Atlas Rule 006
  start_line: 377
  end_line: 377
  observation: 'Quality rule: Atlas Rule 006 requires its approved Global Cluster contract and never reuses the Cosmos RU default or DSE write model.'
  confidence: high
  original_line_range:
    start_line: 377
    end_line: 377
    status: exact
- id: EV-A-068
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
  start_line: 1
  end_line: 5
  observation: 'Atlas/Kafka policy: policy_id MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO, policy_version 1.0.0, lifecycle active.'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 5
    status: exact
- id: EV-A-069
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-006
  start_line: 8
  end_line: 15
  observation: 'registry_contract: database_service_key mongodb, kafka_service_key confluent-kafka, kafka_rule_id KAFKA-SCENARIO-006.'
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 15
    status: exact
- id: EV-A-070
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: required_target_predicates
  start_line: 20
  end_line: 37
  observation: 'required_target_predicates: 17 dotted context predicates (active_active, multi_active, mongodb authoritative, atlas global_cluster, both services active_active, Kafka
    independent regional clusters, contract approved, single primary per shard).'
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 37
    status: exact
- id: EV-A-071
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: database_kafka_completion_reference
  start_line: 38
  end_line: 50
  observation: 'required_contract_fields: approval_reference, zones, and ten reference fields (shard keys, uniqueness, write concern, read semantics, read-your-writes, election/partition,
    operation identity, event identity, deduplication, database/Kafka completion).'
  confidence: high
  original_line_range:
    start_line: 38
    end_line: 50
    status: exact
- id: EV-A-072
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: migration baseline
  start_line: 62
  end_line: 71
  observation: 'context_contract rules include: source replica-set or active-standby is a migration baseline, not another supported target; the source contract may remain unresolved;
    Atlas identity requires provider evidence or approved context; mongodb+srv alone is insufficient; production integration confirmed before control evaluation.'
  confidence: high
  original_line_range:
    start_line: 62
    end_line: 71
    status: exact
- id: EV-A-073
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: deployed_topology_verified
  start_line: 74
  end_line: 89
  observation: 'resolution.output_fields: policy_id, policy_version, context_version, source_provider, source_deployment_model, target_provider, target_deployment_model, target_contract,
    kafka_scenario, kafka_rule_id, scope_bindings, resolution_status, unresolved_inputs, architecture_confirmation_required, deployed_topology_verified.'
  confidence: high
  original_line_range:
    start_line: 74
    end_line: 89
    status: exact
- id: EV-A-074
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: joint_controls
  start_line: 94
  end_line: 109
  observation: 'assessment block: required in-scope services, common MONGO and KAFKA control lists, active-active controls, joint controls KAFKA-ATLAS-001..003, not_applicable MONGO-012
    and KAFKA-AA-005, Global Cluster rules.'
  confidence: high
  original_line_range:
    start_line: 94
    end_line: 109
    status: exact
- id: EV-A-075
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: external_evidence
  start_line: 110
  end_line: 116
  observation: 'evidence_boundary: repository-verifiable items vs external evidence (deployed zones/shards, quorum, replication, topic mirroring state, offset translation state, recovery
    objectives); missing external evidence is an evidence gap; infrastructure records not allowed.'
  confidence: high
  original_line_range:
    start_line: 110
    end_line: 116
    status: exact
- id: EV-A-076
  file: grounding/governance/cosmos-mongodb-variant-policy.yml
  symbol: native_mongodb_not_eligible
  start_line: 136
  end_line: 138
  observation: 'Cosmos variant validation case native_mongodb_not_eligible: provider mongodb gives model unknown, status not_applicable.'
  confidence: high
  original_line_range:
    start_line: 136
    end_line: 138
    status: exact
- id: EV-A-077
  file: grounding/governance/cosmos-mongodb-variant-policy.yml
  symbol: positive_product_hostname_suffix
  start_line: 67
  end_line: 77
  observation: 'Cosmos repository_signals: RU hostname suffix .mongo.cosmos.azure.com, vCore suffix .mongocluster.cosmos.azure.com.'
  confidence: high
  original_line_range:
    start_line: 67
    end_line: 77
    status: exact
- id: EV-A-078
  file: grounding/governance/dse-cassandra-operating-scenario-policy.yml
  symbol: DSE-CASSANDRA-OPERATING-SCENARIO
  start_line: 3
  end_line: 3
  observation: DSE policy id DSE-CASSANDRA-OPERATING-SCENARIO.
  confidence: high
  original_line_range:
    start_line: 3
    end_line: 3
    status: exact
- id: EV-A-079
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: EXTERNAL-CONFIG-RESOLUTION
  start_line: 4
  end_line: 5
  observation: External configuration policy EXTERNAL-CONFIG-RESOLUTION version 1.1.0.
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 5
    status: exact
- id: EV-A-080
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: external_configuration_sources
  start_line: 14
  end_line: 18
  observation: 'declaration: context_path assessment-scope-context.yml, context_key external_configuration_sources.'
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 18
    status: exact
- id: EV-A-081
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: spring-cloud-starter-config
  start_line: 40
  end_line: 59
  observation: 'detection_signals: build spring-cloud-starter-config and spring-cloud-config-client; bootstrap files; configuration keys spring.config.import configserver and spring.cloud.config.*;
    resolution inputs.'
  confidence: high
  original_line_range:
    start_line: 40
    end_line: 59
    status: exact
- id: EV-A-082
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: RESILIENCY-FINDING-QUALIFICATION
  start_line: 3
  end_line: 4
  observation: Qualification policy RESILIENCY-FINDING-QUALIFICATION version 1.1.0.
  confidence: high
  original_line_range:
    start_line: 3
    end_line: 4
    status: exact
- id: EV-A-083
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: credible failure scenario
  start_line: 16
  end_line: 27
  observation: 'required_classification_gate: five requirements (repository evidence, credible failure scenario, approved resiliency domain, causal material impact, specificity) and
    non_resiliency_rule.'
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 27
    status: exact
- id: EV-A-084
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: regional_failover
  start_line: 29
  end_line: 44
  observation: 'approved_resiliency_domains: availability, recovery, regional_failover, fault_tolerance, dependency_isolation, retry_management, traffic_eligibility, workload_ownership,
    state_recovery, durability, recoverability, failure_observability, overload_protection, graceful_termination; timeout_management is commented out.'
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 44
    status: exact
- id: EV-A-085
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: kafka_topic_mirroring_absent
  start_line: 46
  end_line: 48
  observation: 'qualifying_failure_scenarios: kafka_topic_mirroring_absent with domain regional_failover.'
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 48
    status: exact
- id: EV-A-086
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: missing_deployed_topology_proof
  start_line: 119
  end_line: 121
  observation: 'qualification_boundary: missing deployed topology proof is an evidence gap; repository-owned incompatibility with approved target is a candidate.'
  confidence: high
  original_line_range:
    start_line: 119
    end_line: 121
    status: exact
- id: EV-A-087
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: purpose
  start_line: 8
  end_line: 16
  observation: The policy file declares the top-level purpose key twice (lines with identical meaning); YAML loaders keep the last occurrence.
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 16
    status: exact
- id: EV-A-088
  file: grounding/governance/phase-handoff-schema.yml
  symbol: 1.4.0
  start_line: 1
  end_line: 3
  observation: Phase handoff schema version 1.4.0, schema_id ASSESSMENT-PHASE-HANDOFF.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 3
    status: exact
- id: EV-A-089
  file: grounding/governance/phase-handoff-schema.yml
  symbol: .copilot-tracking/research/handoffs/
  start_line: 22
  end_line: 23
  observation: Inventory handoffs are stored under .copilot-tracking/research/handoffs/.
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 23
    status: exact
- id: EV-A-090
  file: grounding/exclusions/pcf-code-assessment-exclusion.md
  symbol: historical_information_only
  start_line: 4
  end_line: 12
  observation: 'PCF exclusion: aliases, lifecycle retired, assessment enabled false, emit_findings false, finding_behavior suppress_all, repository_reference_behavior historical_information_only.'
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 12
    status: exact
- id: EV-A-091
  file: grounding/registry/dependency-standard-registry.yml
  symbol: dependency_standard_registry
  start_line: 1
  end_line: 2
  observation: Registry schema_version 2.4, registry_type dependency_standard_registry.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 2
    status: exact
- id: EV-A-092
  file: grounding/registry/dependency-standard-registry.yml
  symbol: allowed_exclusion_reasons
  start_line: 671
  end_line: 684
  observation: 'allowed_exclusion_reasons: none, no_signal_matched, declared_only_dependency, pattern_match_not_production_evidence, pattern_not_dependency_specific, assessment_domain_disabled,
    additional_gate_not_met, required_standard_not_activated, capability_activation_not_accepted_by_registry, capability_context_not_approved, shared_service_not_in_scope, shared_service_scope_unresolved,
    registry_entry_invalid.'
  confidence: high
  original_line_range:
    start_line: 671
    end_line: 684
    status: exact
- id: EV-A-093
  file: grounding/registry/dependency-standard-registry.yml
  symbol: capability_supported_entry_rule
  start_line: 685
  end_line: 685
  observation: 'capability_supported_entry_rule: a capability_activation_allowed entry whose capability is declared in approved context is activated or carries an exclusion_reason other
    than no_signal_matched.'
  confidence: high
  original_line_range:
    start_line: 685
    end_line: 685
    status: exact
- id: EV-A-094
  file: grounding/registry/dependency-standard-registry.yml
  symbol: candidate_resolution
  start_line: 647
  end_line: 670
  observation: 'candidate_resolution: required for every standards and assessment_domain_standards entry, silent omission prohibited, record_fields, allowed candidate statuses and activation
    routes.'
  confidence: high
  original_line_range:
    start_line: 647
    end_line: 670
    status: exact
- id: EV-A-095
  file: grounding/registry/dependency-standard-registry.yml
  symbol: excluded_matches
  start_line: 572
  end_line: 581
  observation: 'repository_pattern_evidence signal class: route production_dependency; excluded_matches test_only, documentation_only, generated_or_build_output, generic_pattern_without_dependency_specific_corroboration.'
  confidence: high
  original_line_range:
    start_line: 572
    end_line: 581
    status: exact
- id: EV-A-096
  file: grounding/registry/dependency-standard-registry.yml
  symbol: approved_target_platform_capability
  start_line: 587
  end_line: 610
  observation: 'activation_routes: production_dependency requires repository evidence of production use and in-scope or no shared service; approved_target_platform_capability requires
    approved context capability, capability_activation_allowed true, in_scope, never requires platform SDK, mesh manifest, or deployed state.'
  confidence: high
  original_line_range:
    start_line: 587
    end_line: 610
    status: exact
- id: EV-A-097
  file: grounding/registry/dependency-standard-registry.yml
  symbol: record_dependency_standard_gap
  start_line: 686
  end_line: 694
  observation: 'registry_rules: single authority, no invented grounding paths, missing entry gives record_dependency_standard_gap, disabled domain gives not_applicable.'
  confidence: high
  original_line_range:
    start_line: 686
    end_line: 694
    status: exact
- id: EV-A-098
  file: grounding/registry/dependency-standard-registry.yml
  symbol: in_scope
  start_line: 695
  end_line: 704
  observation: 'shared_service_scope_contract: context path architecture_context.shared_service_assessment_scope.services; control evaluation only when in_scope.'
  confidence: high
  original_line_range:
    start_line: 695
    end_line: 704
    status: exact
- id: EV-A-099
  file: grounding/registry/dependency-standard-registry.yml
  symbol: keyvault
  start_line: 4
  end_line: 21
  observation: 'Registry entry keyvault (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 21
    status: exact
- id: EV-A-100
  file: grounding/registry/dependency-standard-registry.yml
  symbol: cosmosdb
  start_line: 22
  end_line: 45
  observation: 'Registry entry cosmosdb (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 45
    status: exact
- id: EV-A-101
  file: grounding/registry/dependency-standard-registry.yml
  symbol: mongodb
  start_line: 46
  end_line: 86
  observation: 'Registry entry mongodb (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 86
    status: exact
- id: EV-A-102
  file: grounding/registry/dependency-standard-registry.yml
  symbol: eventhubs
  start_line: 87
  end_line: 105
  observation: 'Registry entry eventhubs (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 87
    end_line: 105
    status: exact
- id: EV-A-103
  file: grounding/registry/dependency-standard-registry.yml
  symbol: storage-blob
  start_line: 106
  end_line: 123
  observation: 'Registry entry storage-blob (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 106
    end_line: 123
    status: exact
- id: EV-A-104
  file: grounding/registry/dependency-standard-registry.yml
  symbol: azure-sql
  start_line: 124
  end_line: 141
  observation: 'Registry entry azure-sql (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 124
    end_line: 141
    status: exact
- id: EV-A-105
  file: grounding/registry/dependency-standard-registry.yml
  symbol: postgresql
  start_line: 142
  end_line: 160
  observation: 'Registry entry postgresql (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 142
    end_line: 160
    status: exact
- id: EV-A-106
  file: grounding/registry/dependency-standard-registry.yml
  symbol: apim
  start_line: 161
  end_line: 179
  observation: 'Registry entry apim (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 161
    end_line: 179
    status: exact
- id: EV-A-107
  file: grounding/registry/dependency-standard-registry.yml
  symbol: appgateway-glb
  start_line: 180
  end_line: 199
  observation: 'Registry entry appgateway-glb (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 180
    end_line: 199
    status: exact
- id: EV-A-108
  file: grounding/registry/dependency-standard-registry.yml
  symbol: http-client
  start_line: 200
  end_line: 220
  observation: 'Registry entry http-client (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 200
    end_line: 220
    status: exact
- id: EV-A-109
  file: grounding/registry/dependency-standard-registry.yml
  symbol: confluent-kafka
  start_line: 221
  end_line: 247
  observation: 'Registry entry confluent-kafka (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 221
    end_line: 247
    status: exact
- id: EV-A-110
  file: grounding/registry/dependency-standard-registry.yml
  symbol: dse-cassandra
  start_line: 248
  end_line: 273
  observation: 'Registry entry dse-cassandra (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 248
    end_line: 273
    status: exact
- id: EV-A-111
  file: grounding/registry/dependency-standard-registry.yml
  symbol: azure-managed-redis
  start_line: 274
  end_line: 294
  observation: 'Registry entry azure-managed-redis (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 274
    end_line: 294
    status: exact
- id: EV-A-112
  file: grounding/registry/dependency-standard-registry.yml
  symbol: aks-istio
  start_line: 295
  end_line: 314
  observation: 'Registry entry aks-istio (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 295
    end_line: 314
    status: exact
- id: EV-A-113
  file: grounding/registry/dependency-standard-registry.yml
  symbol: azure-functions
  start_line: 315
  end_line: 337
  observation: 'Registry entry azure-functions (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 315
    end_line: 337
    status: exact
- id: EV-A-114
  file: grounding/registry/dependency-standard-registry.yml
  symbol: jvm-runtime
  start_line: 338
  end_line: 361
  observation: 'Registry entry jvm-runtime (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 338
    end_line: 361
    status: exact
- id: EV-A-115
  file: grounding/registry/dependency-standard-registry.yml
  symbol: frontend-web-client
  start_line: 362
  end_line: 386
  observation: 'Registry entry frontend-web-client (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 362
    end_line: 386
    status: exact
- id: EV-A-116
  file: grounding/registry/dependency-standard-registry.yml
  symbol: angular-rxjs
  start_line: 387
  end_line: 421
  observation: 'Registry entry angular-rxjs (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 387
    end_line: 421
    status: exact
- id: EV-A-117
  file: grounding/registry/dependency-standard-registry.yml
  symbol: react-ui
  start_line: 422
  end_line: 466
  observation: 'Registry entry react-ui (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 422
    end_line: 466
    status: exact
- id: EV-A-118
  file: grounding/registry/dependency-standard-registry.yml
  symbol: frontend-ssr-server
  start_line: 467
  end_line: 499
  observation: 'Registry entry frontend-ssr-server (standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 467
    end_line: 499
    status: exact
- id: EV-A-119
  file: grounding/registry/dependency-standard-registry.yml
  symbol: cicd-pipeline-resiliency
  start_line: 501
  end_line: 515
  observation: 'Registry entry cicd-pipeline-resiliency (assessment_domain_standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 501
    end_line: 515
    status: exact
- id: EV-A-120
  file: grounding/registry/dependency-standard-registry.yml
  symbol: container-build-resiliency
  start_line: 516
  end_line: 528
  observation: 'Registry entry container-build-resiliency (assessment_domain_standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as
    declared.'
  confidence: high
  original_line_range:
    start_line: 516
    end_line: 528
    status: exact
- id: EV-A-121
  file: grounding/registry/dependency-standard-registry.yml
  symbol: kubernetes-deployment-resiliency
  start_line: 529
  end_line: 547
  observation: 'Registry entry kubernetes-deployment-resiliency (assessment_domain_standards): grounding_file, type, activation_evidence_class, activation signals, and standard version
    as declared.'
  confidence: high
  original_line_range:
    start_line: 529
    end_line: 547
    status: exact
- id: EV-A-122
  file: grounding/registry/dependency-standard-registry.yml
  symbol: helm-kustomize-resiliency
  start_line: 548
  end_line: 564
  observation: 'Registry entry helm-kustomize-resiliency (assessment_domain_standards): grounding_file, type, activation_evidence_class, activation signals, and standard version as declared.'
  confidence: high
  original_line_range:
    start_line: 548
    end_line: 564
    status: exact
- id: EV-A-123
  file: grounding/registry/assessment-domain-standard-registry-additions.yml
  symbol: assessment_domain_standards
  start_line: 4
  end_line: 4
  observation: assessment-domain-standard-registry-additions.yml lists the four domain standards; kubernetes-deployment-resiliency and helm-kustomize-resiliency carry version 1.0.0 here
    versus 1.1.0 in the registry.
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 4
    status: exact
- id: EV-A-124
  file: application-context/designs/Atlas-design.md
  symbol: 'status: approved'
  start_line: 4
  end_line: 8
  observation: 'Atlas design front matter: decision_id, status approved, version 2.1.0, approved_by, approved_at 2026-11-04.'
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 8
    status: exact
- id: EV-A-125
  file: application-context/designs/Atlas-design.md
  symbol: '## Contract'
  start_line: 15
  end_line: 15
  observation: 'Atlas design has a ''## Contract'' heading, which the GitHub-style anchor #contract resolves to.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 15
    status: exact
- id: EV-A-126
  file: application-context/designs/Kafka-design.md
  symbol: 'status: approved'
  start_line: 4
  end_line: 8
  observation: 'Kafka design front matter: decision_id, status approved, version 2.1.0, approved_by, approved_at 2026-11-04.'
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 8
    status: exact
- id: EV-A-127
  file: application-context/designs/Kafka-design.md
  symbol: '## Contract'
  start_line: 15
  end_line: 15
  observation: 'Kafka design has a ''## Contract'' heading, which the GitHub-style anchor #contract resolves to.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 15
    status: exact
- id: EV-A-128
  file: application-context/designs/Processing-design.md
  symbol: 'status: approved'
  start_line: 4
  end_line: 8
  observation: 'Processing design front matter: decision_id, status approved, version 2.1.0, approved_by, approved_at 2026-11-04.'
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 8
    status: exact
- id: EV-A-129
  file: application-context/designs/Processing-design.md
  symbol: '## Contract'
  start_line: 15
  end_line: 15
  observation: 'Processing design has a ''## Contract'' heading, which the GitHub-style anchor #contract resolves to.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 15
    status: exact
- id: EV-A-130
  file: application-context/designs/Atlas-design.md
  symbol: Liveness never depends on MongoDB
  start_line: 30
  end_line: 30
  observation: 'Atlas design Readiness row: readiness reflects driver server selection through topology discovery; losing one zone primary does not by itself make every pod unready;
    liveness never depends on MongoDB.'
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 30
    status: exact
- id: EV-A-131
  file: application-context/designs/Atlas-design.md
  symbol: Election and partition
  start_line: 29
  end_line: 29
  observation: 'Atlas design Election and partition row: writes for a zone pause without an electable primary; no universal regional autonomy claim.'
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 29
    status: exact
- id: EV-A-132
  file: application-context/designs/Kafka-design.md
  symbol: both origin topics
  start_line: 22
  end_line: 22
  observation: 'Kafka design Consumers row: consumers in each region subscribe to both origin topics of a logical topic on the local cluster.'
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 22
    status: exact
- id: EV-A-133
  file: application-context/designs/Kafka-design.md
  symbol: Consumer topic settings
  start_line: 37
  end_line: 37
  observation: 'Kafka design applying rule: a consumer topic setting that can name only one topic does not meet the contract.'
  confidence: high
  original_line_range:
    start_line: 37
    end_line: 37
    status: exact
- id: EV-A-134
  file: application-context/designs/Processing-design.md
  symbol: Offset completion
  start_line: 25
  end_line: 25
  observation: 'Processing design Offset completion row: offsets advance only after the transaction commits with majority acknowledgment.'
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 25
    status: exact
- id: EV-A-135
  file: application-context/designs/Processing-design.md
  symbol: Additional effects
  start_line: 30
  end_line: 30
  observation: 'Processing design Additional effects row: outbound events, calls that mutate other services, writes to other databases, and notifications need a separately approved completion
    design.'
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 30
    status: exact
- id: EV-A-136
  file: application-context/config-mirrors/README.md
  symbol: Cart Service
  start_line: 6
  end_line: 6
  observation: Config-mirror README title names Cart Service (another application).
  confidence: high
  original_line_range:
    start_line: 6
    end_line: 6
    status: exact
- id: EV-A-137
  file: application-context/config-mirrors/README.md
  symbol: CFG-SRC-001
  start_line: 14
  end_line: 15
  observation: README instructs completing a CFG-SRC-001 entry in assessment-scope-context.yml; the scope context contains no external_configuration_sources key.
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 15
    status: exact
- id: EV-A-138
  file: application-context/config-mirrors/README.md
  symbol: cart-service
  start_line: 31
  end_line: 31
  observation: README names root_path application-context/config-mirrors/cart-service; that directory does not exist (config-mirrors contains only README.md).
  confidence: high
  original_line_range:
    start_line: 31
    end_line: 31
    status: exact
- id: EV-A-139
  file: application-context/assessment-context.md
  symbol: AKS
  start_line: 12
  end_line: 13
  observation: 'assessment-context.md: Runtime AKS (deployed through Helm).'
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 13
    status: exact
- id: EV-A-140
  file: application-context/assessment-context.md
  symbol: active-active
  start_line: 15
  end_line: 22
  observation: 'assessment-context.md: goal is active-active readiness; do not assess infrastructure; assume shared services comply with enterprise standards.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 22
    status: exact
- id: EV-A-141
  file: application-context/reference-architecture-registry.yml
  symbol: registry_id
  start_line: 11
  end_line: 13
  observation: 'Reference architecture registry: registry_id ECOMMERCE-AZURE-SHARED-SERVICES, lifecycle approved, customer Ecommerce.'
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 13
    status: exact
- id: EV-A-142
  file: source/build.gradle
  symbol: org.springframework.boot
  start_line: 1
  end_line: 8
  observation: 'Gradle plugins: java, org.springframework.boot 3.4.13, io.spring.dependency-management 1.1.4, sonarqube, jacoco, gradle-git-properties.'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 8
    status: exact
- id: EV-A-143
  file: source/build.gradle
  symbol: VERSION_17
  start_line: 13
  end_line: 16
  observation: Java source and target compatibility VERSION_17.
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 16
    status: exact
- id: EV-A-144
  file: source/build.gradle
  symbol: springCloudVersion
  start_line: 18
  end_line: 21
  observation: ext sets springCloudGcpVersion and springCloudVersion 2023.0.0; no Spring Cloud dependency or BOM import uses them.
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 21
    status: exact
- id: EV-A-145
  file: source/build.gradle
  symbol: spring-boot-starter-mail
  start_line: 45
  end_line: 45
  observation: Build declares spring-boot-starter-mail.
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 45
    status: exact
- id: EV-A-146
  file: source/build.gradle
  symbol: com.ibm.db2
  start_line: 46
  end_line: 47
  observation: Build declares spring-boot-starter-jdbc and com.ibm.db2:jcc 11.5.9.0.
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 47
    status: exact
- id: EV-A-147
  file: source/build.gradle
  symbol: kafka-clients
  start_line: 48
  end_line: 48
  observation: Build declares org.apache.kafka:kafka-clients 3.7.0; no spring-kafka or Confluent artifact is declared.
  confidence: high
  original_line_range:
    start_line: 48
    end_line: 48
    status: exact
- id: EV-A-148
  file: source/build.gradle
  symbol: shedlock
  start_line: 50
  end_line: 51
  observation: Build declares shedlock-spring and shedlock-provider-mongo 5.12.0.
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 51
    status: exact
- id: EV-A-149
  file: source/build.gradle
  symbol: spring-boot-starter-web
  start_line: 53
  end_line: 54
  observation: Build declares spring-boot-starter-web and spring-boot-starter-actuator.
  confidence: high
  original_line_range:
    start_line: 53
    end_line: 54
    status: exact
- id: EV-A-150
  file: source/build.gradle
  symbol: springfox
  start_line: 55
  end_line: 57
  observation: Build declares springfox-swagger2, springfox-swagger-ui, springfox-swagger-common.
  confidence: high
  original_line_range:
    start_line: 55
    end_line: 57
    status: exact
- id: EV-A-151
  file: source/build.gradle
  symbol: mongodb-driver-reactivestreams
  start_line: 61
  end_line: 61
  observation: Build declares org.mongodb:mongodb-driver-reactivestreams (version from BOM).
  confidence: high
  original_line_range:
    start_line: 61
    end_line: 61
    status: exact
- id: EV-A-152
  file: source/build.gradle
  symbol: spring-boot-starter-freemarker
  start_line: 63
  end_line: 65
  observation: Build declares spring-security-crypto 6.4.4, spring-boot-starter-security, spring-boot-starter-freemarker.
  confidence: high
  original_line_range:
    start_line: 63
    end_line: 65
    status: exact
- id: EV-A-153
  file: source/build.gradle
  symbol: jjwt
  start_line: 66
  end_line: 69
  observation: Build declares jjwt api/impl/jackson 0.12.5 and jakarta.persistence-api.
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 69
    status: exact
- id: EV-A-154
  file: source/build.gradle
  symbol: spring-session-data-mongodb
  start_line: 70
  end_line: 71
  observation: Build declares spring-boot-starter-data-mongodb and spring-session-data-mongodb.
  confidence: high
  original_line_range:
    start_line: 70
    end_line: 71
    status: exact
- id: EV-A-155
  file: source/build.gradle
  symbol: azure-identity
  start_line: 73
  end_line: 74
  observation: Build declares com.microsoft.graph:microsoft-graph 5.+ and com.azure:azure-identity 1.+ (dynamic versions).
  confidence: high
  original_line_range:
    start_line: 73
    end_line: 74
    status: exact
- id: EV-A-156
  file: source/build.gradle
  symbol: springdoc
  start_line: 75
  end_line: 75
  observation: Build declares springdoc-openapi-starter-webmvc-ui 2.8.14.
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 75
    status: exact
- id: EV-A-157
  file: source/build.gradle
  symbol: testImplementation
  start_line: 76
  end_line: 83
  observation: 'Test-only dependencies: embedded Mongo, spring-boot-starter-test, JUnit Jupiter, spring-security-test, two mockito-inline versions, junit 4.12.'
  confidence: high
  original_line_range:
    start_line: 76
    end_line: 83
    status: exact
- id: EV-A-158
  file: source/settings.gradle
  symbol: rootProject.name
  start_line: 1
  end_line: 1
  observation: settings.gradle rootProject.name meitem-goldenrec-stats; single-project build (no include statements).
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 1
    status: exact
- id: EV-A-159
  file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  symbol: '@SpringBootApplication'
  start_line: 22
  end_line: 34
  observation: 'Application class: @EnableCaching, @SpringBootApplication excluding Mongo, Mongo reactive, Mongo data, DataSource and DataSource transaction auto-configuration, @ComponentScan
    com.albertsons.meitem, @EnableMongoRepositories bound to meitemGoldenrecordMongoTemplate, @EnableConfigurationProperties for both Mongo property classes and SIMS DB2 properties.'
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 34
    status: exact
- id: EV-A-160
  file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  symbol: SpringApplication.run
  start_line: 37
  end_line: 37
  observation: main method starts the Spring application.
  confidence: high
  original_line_range:
    start_line: 37
    end_line: 37
    status: exact
- id: EV-A-161
  file: source/.gitignore
  symbol: .gradle/
  start_line: 2
  end_line: 3
  observation: source/.gitignore ignores build/ and .gradle/ output directories.
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 3
    status: exact
- id: EV-A-162
  file: source/.gitignore
  symbol: application-local.yml
  start_line: 30
  end_line: 30
  observation: source/.gitignore ignores src/main/resources/application-local.yml (only the .example file is present).
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 30
    status: exact
- id: EV-A-163
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: meitemGoldenrecordMongoTemplate
  start_line: 41
  end_line: 42
  observation: Primary MongoTemplate bean meitemGoldenrecordMongoTemplate.
  confidence: high
  original_line_range:
    start_line: 41
    end_line: 42
    status: exact
- id: EV-A-164
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: MongoClients.create
  start_line: 74
  end_line: 90
  observation: Golden record MongoDatabaseFactory builds a connection string from meitemgoldenrecord properties and calls MongoClients.create.
  confidence: high
  original_line_range:
    start_line: 74
    end_line: 90
    status: exact
- id: EV-A-165
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: MongoClients.create
  start_line: 120
  end_line: 137
  observation: MEITEM source (meitemdev) MongoDatabaseFactory builds a second client with MongoClients.create.
  confidence: high
  original_line_range:
    start_line: 120
    end_line: 137
    status: exact
- id: EV-A-166
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: authSource
  start_line: 204
  end_line: 224
  observation: Connection string assembled as prefix://credentials@host/?authSource=admin&ssl=true; no provider-specific hostname literal in code.
  confidence: high
  original_line_range:
    start_line: 204
    end_line: 224
    status: exact
- id: EV-A-167
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: mongodb+srv://
  start_line: 255
  end_line: 275
  observation: Scheme normalization accepts mongodb+srv:// and mongodb:// prefixes supplied through configuration.
  confidence: high
  original_line_range:
    start_line: 255
    end_line: 275
    status: exact
- id: EV-A-168
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/repository/GoldenItemRecordRepository.java
  symbol: MongoRepository
  start_line: 14
  end_line: 14
  observation: GoldenItemRecordRepository extends MongoRepository.
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 14
    status: exact
- id: EV-A-169
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/repository/UserProfileRepository.java
  symbol: MongoRepository
  start_line: 10
  end_line: 10
  observation: UserProfileRepository extends MongoRepository.
  confidence: high
  original_line_range:
    start_line: 10
    end_line: 10
    status: exact
- id: EV-A-170
  file: source/src/main/resources/META-INF/additional-spring-configuration-metadata.json
  symbol: spring.data.mongodb
  start_line: 28
  end_line: 28
  observation: Configuration metadata JSON declares a spring.data.mongodb.database property description (metadata only; application.yml has no spring.data.mongodb keys).
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 28
    status: exact
- id: EV-A-171
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: AdminClient.create
  start_line: 36
  end_line: 40
  observation: '@Lazy AdminClient bean created with AdminClient.create from kafka.connection properties.'
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 40
    status: exact
- id: EV-A-172
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: SECURITY_PROTOCOL_CONFIG
  start_line: 53
  end_line: 59
  observation: 'AdminClient properties: bootstrap servers, security protocol, SASL mechanism, JAAS config built from configured username/password, https endpoint identification, request
    and default API timeouts 30000 ms.'
  confidence: high
  original_line_range:
    start_line: 53
    end_line: 59
    status: exact
- id: EV-A-173
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaConnectionConfig.java
  symbol: kafka.connection
  start_line: 19
  end_line: 26
  observation: KafkaConnectionConfig binds kafka.connection.* (bootstrapServers, saslMechanism default SCRAM-SHA-512, securityProtocol default SASL_SSL, username, password).
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 26
    status: exact
- id: EV-A-174
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: MEITEM-GOLDEN-RECORD
  start_line: 56
  end_line: 57
  observation: KafkaMessageCountService hardcodes WATCH_TOPICS as the single topic MEITEM-GOLDEN-RECORD.
  confidence: high
  original_line_range:
    start_line: 56
    end_line: 57
    status: exact
- id: EV-A-175
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: thread24.start
  start_line: 95
  end_line: 123
  observation: '@PostConstruct startContinuousConsumers clears in-memory maps and starts two daemon threads per topic (24h and 7-day consumers).'
  confidence: high
  original_line_range:
    start_line: 95
    end_line: 123
    status: exact
- id: EV-A-176
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: new KafkaConsumer
  start_line: 134
  end_line: 138
  observation: runConsumer loop constructs a KafkaConsumer from buildConsumerProps and assigns resolved partitions.
  confidence: high
  original_line_range:
    start_line: 134
    end_line: 138
    status: exact
- id: EV-A-177
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: running.set(false)
  start_line: 126
  end_line: 130
  observation: '@PreDestroy stopConsumers sets the running flag false.'
  confidence: high
  original_line_range:
    start_line: 126
    end_line: 130
    status: exact
- id: EV-A-178
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: RestClient.builder()
  start_line: 30
  end_line: 33
  observation: PublishGoldenRecordService builds a RestClient with RestClient.builder() and no customization.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 33
    status: exact
- id: EV-A-179
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: RestClient.builder()
  start_line: 33
  end_line: 36
  observation: LegacyEgOAuthTokenService builds a RestClient with RestClient.builder().build().
  confidence: high
  original_line_range:
    start_line: 33
    end_line: 36
    status: exact
- id: EV-A-180
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java
  symbol: RestClient.builder()
  start_line: 24
  end_line: 28
  observation: LegacyEgEnrichedAttributesService builds a RestClient with RestClient.builder().build().
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 28
    status: exact
- id: EV-A-181
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: JavaMailSender
  start_line: 31
  end_line: 35
  observation: EmailReportService receives a JavaMailSender through its constructor.
  confidence: high
  original_line_range:
    start_line: 31
    end_line: 35
    status: exact
- id: EV-A-182
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: mailSender.send
  start_line: 131
  end_line: 131
  observation: EmailReportService calls mailSender.send.
  confidence: high
  original_line_range:
    start_line: 131
    end_line: 131
    status: exact
- id: EV-A-183
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java
  symbol: com.ibm.db2.jcc.DB2Driver
  start_line: 21
  end_line: 34
  observation: simsDb2DataSource bean, conditional on simsdb2.enabled=true, uses DriverManagerDataSource with driver com.ibm.db2.jcc.DB2Driver.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 34
    status: exact
- id: EV-A-184
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java
  symbol: JdbcTemplate
  start_line: 37
  end_line: 41
  observation: simsDb2JdbcTemplate bean, conditional on simsdb2.enabled=true.
  confidence: high
  original_line_range:
    start_line: 37
    end_line: 41
    status: exact
- id: EV-A-185
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java
  symbol: simsJdbcTemplate
  start_line: 55
  end_line: 68
  observation: DivisionExpansionService injects simsDb2JdbcTemplate optionally and queries it with queryForList when present.
  confidence: high
  original_line_range:
    start_line: 55
    end_line: 68
    status: exact
- id: EV-A-186
  file: source/src/main/resources/application.yml
  symbol: SPRING_PROFILES_ACTIVE
  start_line: 6
  end_line: 7
  observation: spring.profiles.active resolved from SPRING_PROFILES_ACTIVE with an empty default.
  confidence: high
  original_line_range:
    start_line: 6
    end_line: 7
    status: exact
- id: EV-A-187
  file: source/src/main/resources/application.yml
  symbol: meitem-golden-rec-stats
  start_line: 8
  end_line: 9
  observation: spring.application.name meitem-golden-rec-stats.
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 9
    status: exact
- id: EV-A-188
  file: source/src/main/resources/application.yml
  symbol: store-type
  start_line: 10
  end_line: 14
  observation: 'spring.session: store-type mongodb, timeout 30m, mongodb collection-name user_sessions.'
  confidence: high
  original_line_range:
    start_line: 10
    end_line: 14
    status: exact
- id: EV-A-189
  file: source/src/main/resources/application.yml
  symbol: SPRING_SECURITY_USER_PASSWORD
  start_line: 15
  end_line: 18
  observation: spring.security.user name and password resolved from environment variables with in-file defaults (values redacted).
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 18
    status: exact
  redaction: values_not_quoted
- id: EV-A-190
  file: source/src/main/resources/application.yml
  symbol: mail.smtp.timeout
  start_line: 19
  end_line: 28
  observation: spring.mail host, port, username, password from MAIL_SMTP_* variables (defaults present; password default empty), smtp auth/starttls flags, connectiontimeout and timeout
    5000.
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 28
    status: exact
- id: EV-A-191
  file: source/src/main/resources/application.yml
  symbol: urlPrefix
  start_line: 30
  end_line: 36
  observation: meitemgoldenrecord.mongodb urlPrefix, database, host, username, password all from MEITEM_GOLDENRECORD_MONGODB_* variables without defaults.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 36
    status: exact
- id: EV-A-192
  file: source/src/main/resources/application.yml
  symbol: REPORT_EMAIL_ENABLED
  start_line: 39
  end_line: 42
  observation: report.email.from and report.email.enabled (default true) from environment variables.
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 42
    status: exact
- id: EV-A-193
  file: source/src/main/resources/application.yml
  symbol: SIMS_DB2_ENABLED
  start_line: 44
  end_line: 48
  observation: simsdb2.enabled default false; url, username, password from SIMS_DB2_* variables with empty defaults.
  confidence: high
  original_line_range:
    start_line: 44
    end_line: 48
    status: exact
- id: EV-A-194
  file: source/src/main/resources/application.yml
  symbol: urlPrefix
  start_line: 50
  end_line: 56
  observation: meitemdev.mongodb urlPrefix, database, host, username, password from MEITEM_SOURCE_MONGODB_* variables without defaults.
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 56
    status: exact
- id: EV-A-195
  file: source/src/main/resources/application.yml
  symbol: base-url
  start_line: 58
  end_line: 64
  observation: goldenrecord.publish.base-url from GOLDENRECORD_PUBLISH_BASE_URL with a default host under the westus AKS domain; context-path default /enterpriseomniitem/itemgoldenrecord.
  confidence: high
  original_line_range:
    start_line: 58
    end_line: 64
    status: exact
- id: EV-A-196
  file: source/src/main/resources/application.yml
  symbol: egTokenGenerationUrl
  start_line: 66
  end_line: 70
  observation: eg.auth token generation URL, client id, client secret from EG_TOKEN_* variables with empty defaults.
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 70
    status: exact
- id: EV-A-197
  file: source/src/main/resources/application.yml
  symbol: bootstrap-servers
  start_line: 72
  end_line: 81
  observation: kafka.connection bootstrap-servers, sasl-mechanism (default SCRAM-SHA-512), security-protocol (default SASL_SSL), username, password, and topic.golden-publish-cdc from
    environment variables; a comment says the broker list is injected per environment through the Helm chart.
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 81
    status: exact
- id: EV-A-198
  file: source/src/main/resources/application.yml
  symbol: probes
  start_line: 88
  end_line: 111
  observation: 'management: web exposure health, info, prometheus, metrics with base-path /management; health keys and probes enabled (detailed health binding is topic G scope).'
  confidence: high
  original_line_range:
    start_line: 88
    end_line: 111
    status: exact
- id: EV-A-199
  file: source/src/test/resources/application-test.yml
  symbol: mongodb
  start_line: 4
  end_line: 9
  observation: Test config mongodb block (urlPrefix, name, host, username, password); values redacted.
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 9
    status: exact
  redaction: values_not_quoted
- id: EV-A-200
  file: source/src/test/resources/application-test.yml
  symbol: togglz
  start_line: 20
  end_line: 39
  observation: Test config contains a togglz block although no togglz dependency is declared in build.gradle.
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 39
    status: exact
  redaction: values_not_quoted
- id: EV-A-201
  file: source/src/test/resources/application-test.yml
  symbol: subscription-key
  start_line: 69
  end_line: 70
  observation: Test config subscription-key block with authorized-users (values redacted).
  confidence: high
  original_line_range:
    start_line: 69
    end_line: 70
    status: exact
  redaction: values_not_quoted
- id: EV-A-202
  file: source/src/test/resources/application-test.yml
  symbol: userReportAzureBlobConnectionString
  start_line: 72
  end_line: 75
  observation: Test config declares userReportAzureBlobConnectionString, container name, folder name, and sasToken keys (values redacted; connection string and SAS token are credential
    material).
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 75
    status: exact
  redaction: values_not_quoted
- id: EV-A-203
  file: source/src/test/resources/application-test.yml
  symbol: show-details
  start_line: 47
  end_line: 48
  observation: Test config nests show-details, diskspace, and status http-mapping under management.endpoints.health.
  confidence: high
  original_line_range:
    start_line: 47
    end_line: 48
    status: exact
  redaction: values_not_quoted
- id: EV-A-204
  file: source/src/main/resources/application-local.yml.example
  symbol: mongodb
  start_line: 17
  end_line: 17
  observation: application-local.yml.example (example file, not loaded by Spring) contains a Mongo connection placeholder line (value not quoted).
  confidence: high
  original_line_range:
    start_line: 17
    end_line: 17
    status: exact
- id: EV-A-205
  file: source/create_test_user.py
  symbol: MONGODB_URI
  start_line: 16
  end_line: 16
  observation: create_test_user.py utility script reads MONGODB_URI (developer utility, not part of the deployable service).
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 16
    status: exact
- id: EV-A-206
  file: source/run.sh
  symbol: -javaagent
  start_line: 4
  end_line: 4
  observation: run.sh launches java with OpenTelemetry system properties and -javaagent, targeting /app/mevend-sharedservices.jar (a jar name that differs from the project name); Dockerfile
    has zero run.sh references.
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 4
    status: exact
- id: EV-A-207
  file: source/gradlew
  symbol: -Xmx
  start_line: 203
  end_line: 203
  observation: gradlew wrapper script contains the -Xmx token in DEFAULT_JVM_OPTS (Gradle wrapper tooling, not application runtime).
  confidence: high
  original_line_range:
    start_line: 203
    end_line: 203
    status: exact
```

### Evidence Register: Topic B (Build, Configuration, Security, Observability)

```yaml
evidence_B:
- {id: EV-B-001, file: source/build.gradle, symbol: org.springframework.boot, start_line: 1, end_line: 8, observation: 'Gradle plugins: java, org.springframework.boot 3.4.13, io.spring.dependency-management 1.1.4, org.sonarqube 5.1.0.4882, jacoco, com.gorylenko.gradle-git-properties 2.4.1.', confidence: high}
- {id: EV-B-002, file: source/build.gradle, symbol: sourceCompatibility, start_line: 13, end_line: 16, observation: Java language level sourceCompatibility and targetCompatibility JavaVersion.VERSION_17; no Gradle toolchain block is declared anywhere in build.gradle., confidence: high}
- {id: EV-B-003, file: source/build.gradle, symbol: springCloudVersion, start_line: 18, end_line: 21, observation: ext properties springCloudGcpVersion 1.2.8.RELEASE and springCloudVersion 2023.0.0 are set; build.gradle has no dependencyManagement or mavenBom block that reads them., confidence: high}
- {id: EV-B-004, file: source/build.gradle, symbol: artifactory.albertsons.com, start_line: 23, end_line: 42, observation: 'Repositories: mavenCentral, internal Artifactory libs-release and SafewayPublicGroup (each declared twice, once with port 443), and maven.google.com.', confidence: high}
- {id: EV-B-005, file: source/build.gradle, symbol: 'com.ibm.db2:jcc:11.5.9.0', start_line: 45, end_line: 49, observation: 'implementation: spring-boot-starter-mail and spring-boot-starter-jdbc (BOM-managed), com.ibm.db2:jcc 11.5.9.0, org.apache.kafka:kafka-clients 3.7.0, org.apache.poi:poi-ooxml 5.4.1.', confidence: high}
- {id: EV-B-006, file: source/build.gradle, symbol: shedlock-spring, start_line: 50, end_line: 51, observation: 'implementation: net.javacrumbs.shedlock shedlock-spring 5.12.0 and shedlock-provider-mongo 5.12.0.', confidence: high}
- {id: EV-B-007, file: source/build.gradle, symbol: 'commons-lang3:3.14.0', start_line: 52, end_line: 54, observation: 'implementation: commons-lang3 3.14.0, spring-boot-starter-web and spring-boot-starter-actuator (BOM-managed).', confidence: high}
- {id: EV-B-008, file: source/build.gradle, symbol: springfox-swagger2, start_line: 55, end_line: 57, observation: 'implementation: io.springfox springfox-swagger2 2.9.2, springfox-swagger-ui 3.0.0, springfox-swagger-common 2.9.2.', confidence: high}
- {id: EV-B-009, file: source/build.gradle, symbol: 'lombok:1.18.24', start_line: 58, end_line: 59, observation: lombok 1.18.24 declared on both implementation and annotationProcessor configurations., confidence: high}
- {id: EV-B-010, file: source/build.gradle, symbol: 'commons-lang3:3.12.0', start_line: 60, end_line: 62, observation: 'implementation: a second commons-lang3 declaration at 3.12.0, mongodb-driver-reactivestreams (BOM-managed, no version), commons-io 2.18.0.', confidence: high}
- {id: EV-B-011, file: source/build.gradle, symbol: 'spring-security-crypto:6.4.4', start_line: 63, end_line: 65, observation: 'implementation: spring-security-crypto pinned 6.4.4, spring-boot-starter-security and spring-boot-starter-freemarker (BOM-managed).', confidence: high}
- {id: EV-B-012, file: source/build.gradle, symbol: 'jjwt-api:0.12.5', start_line: 66, end_line: 68, observation: jjwt-api 0.12.5 (implementation) with jjwt-impl and jjwt-jackson 0.12.5 (runtimeOnly)., confidence: high}
- {id: EV-B-013, file: source/build.gradle, symbol: spring-session-data-mongodb, start_line: 69, end_line: 72, observation: 'implementation: jakarta.persistence-api, spring-boot-starter-data-mongodb, spring-session-data-mongodb, spring-boot-starter-validation (all without explicit versions).', confidence: high}
- {id: EV-B-014, file: source/build.gradle, symbol: 'springdoc-openapi-starter-webmvc-ui:2.8.14', start_line: 73, end_line: 75, observation: 'implementation: com.microsoft.graph:microsoft-graph 5.+ and com.azure:azure-identity 1.+ (dynamic version ranges) and springdoc-openapi-starter-webmvc-ui 2.8.14.', confidence: high}
- {id: EV-B-015, file: source/build.gradle, symbol: mockito-inline, start_line: 76, end_line: 83, observation: 'testImplementation: flapdoodle embedded mongo 4.21.0, spring-boot-starter-test, junit-jupiter-api, junit-jupiter-engine, spring-security-test, mockito-inline 2.13.0 and 3.12.4 (two declarations), junit 4.12.', confidence: high}
- {id: EV-B-016, file: source/build.gradle, symbol: com/albertsons/meitem/goldenrecord/**, start_line: 86, end_line: 102, observation: jacocoTestReport excludes com/albertsons/meitem/goldenrecord/** class directories from coverage reporting., confidence: high}
- {id: EV-B-017, file: source/build.gradle, symbol: sonar.exclusions, start_line: 108, end_line: 120, observation: SonarQube properties exclude all Java files (sonar.exclusions and sonar.test.exclusions **/*.java) and coverage for the goldenrecord packages., confidence: high}
- {id: EV-B-018, file: source/build.gradle, symbol: useJUnitPlatform, start_line: 122, end_line: 124, observation: Gradle test task uses the JUnit Platform., confidence: high}
- {id: EV-B-019, file: source/build.gradle, symbol: GRAttributesFromLegacyEG.xlsx, start_line: 126, end_line: 131, observation: processResources copies GRAttributesFromLegacyEG.xlsx from the project root into the resources root (classpath)., confidence: high}
- {id: EV-B-020, file: source/build.gradle, symbol: 'commons-compress:1.27.1', start_line: 133, end_line: 139, observation: 'resolutionStrategy forces flapdoodle embed mongo 4.21.0, commons-compress 1.27.1 and commons-io 2.18.0 on all configurations.', confidence: high}
- {id: EV-B-021, file: source/settings.gradle, symbol: rootProject.name, start_line: 1, end_line: 1, observation: Single-project build; rootProject.name = 'meitem-goldenrec-stats'., confidence: high}
- {id: EV-B-022, file: source/gradle/wrapper/gradle-wrapper.properties, symbol: gradle-8.9-bin.zip, start_line: 3, end_line: 4, observation: Gradle wrapper distribution gradle-8.9-bin with networkTimeout 10000., confidence: high}
- {id: EV-B-023, file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java, symbol: MongoAutoConfiguration.class, start_line: 22, end_line: 34, observation: '@EnableCaching; @SpringBootApplication excluding MongoAutoConfiguration, MongoDataAutoConfiguration, MongoReactiveAutoConfiguration, MongoReactiveDataAutoConfiguration, DataSourceAutoConfiguration, DataSourceTransactionManagerAutoConfiguration; @ComponentScan(com.albertsons.meitem); @EnableMongoRepositories(repository package, mongoTemplateRef meitemGoldenrecordMongoTemplate); @EnableConfigurationProperties for the two Mongo property classes and SimsDb2PropertiesConfig. No @EnableScheduling, @EnableAsync or @EnableMongoHttpSession.', confidence: high}
- {id: EV-B-024, file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java, symbol: SpringApplication.run, start_line: 36, end_line: 38, observation: main() calls SpringApplication.run only; no custom SpringApplication settings or shutdown hooks., confidence: high}
- {id: EV-B-025, file: source/src/main/resources/application.yml, symbol: context-path, start_line: 1, end_line: 4, observation: server.servlet.context-path /msp-golden-record and server.port 8080 (literal values)., confidence: high}
- {id: EV-B-026, file: source/src/main/resources/application.yml, symbol: SPRING_PROFILES_ACTIVE, start_line: 6, end_line: 7, observation: 'spring.profiles.active from ${SPRING_PROFILES_ACTIVE:} (empty default, so no profile is active unless the variable is set).', confidence: high}
- {id: EV-B-027, file: source/src/main/resources/application.yml, symbol: meitem-golden-rec-stats, start_line: 8, end_line: 9, observation: spring.application.name meitem-golden-rec-stats (literal)., confidence: high}
- {id: EV-B-028, file: source/src/main/resources/application.yml, symbol: user_sessions, start_line: 10, end_line: 14, observation: 'spring.session.store-type mongodb, spring.session.timeout 30m, spring.session.mongodb.collection-name user_sessions (literal values).', confidence: high}
- {id: EV-B-029, file: source/src/main/resources/application.yml, symbol: SPRING_SECURITY_USER_PASSWORD, start_line: 15, end_line: 18, observation: spring.security.user.name and spring.security.user.password come from SPRING_SECURITY_USER_NAME and SPRING_SECURITY_USER_PASSWORD; both placeholders carry literal defaults (values redacted)., confidence: high}
- {id: EV-B-030, file: source/src/main/resources/application.yml, symbol: mail.smtp.timeout, start_line: 19, end_line: 28, observation: 'spring.mail host, port, username, password from MAIL_SMTP_* variables (host, port and username have defaults; password default empty); mail.smtp.auth and starttls from variables with default false; mail.smtp.connectiontimeout 5000 and mail.smtp.timeout 5000 literal; no mail.smtp.writetimeout key.', confidence: high}
- {id: EV-B-031, file: source/src/main/resources/application.yml, symbol: MEITEM_GOLDENRECORD_MONGODB_PWD, start_line: 30, end_line: 36, observation: 'meitemgoldenrecord.mongodb urlPrefix, database, host, username, password from MEITEM_GOLDENRECORD_MONGODB_* variables with no defaults.', confidence: high}
- {id: EV-B-032, file: source/src/main/resources/application.yml, symbol: mongo-collection, start_line: 37, end_line: 37, observation: Top-level key mongo-collection gr_goldenitemrecord (literal)., confidence: high}
- {id: EV-B-033, file: source/src/main/resources/application.yml, symbol: REPORT_EMAIL_ENABLED, start_line: 39, end_line: 42, observation: report.email.from from REPORT_EMAIL_FROM (default present) and report.email.enabled from REPORT_EMAIL_ENABLED (default true)., confidence: high}
- {id: EV-B-034, file: source/src/main/resources/application.yml, symbol: SIMS_DB2_ENABLED, start_line: 44, end_line: 48, observation: 'simsdb2.enabled from SIMS_DB2_ENABLED (default false); url, username, password from SIMS_DB2_* variables with empty defaults.', confidence: high}
- {id: EV-B-035, file: source/src/main/resources/application.yml, symbol: MEITEM_SOURCE_MONGODB_PWD, start_line: 50, end_line: 56, observation: 'meitemdev.mongodb urlPrefix, database, host, username, password from MEITEM_SOURCE_MONGODB_* variables with no defaults.', confidence: high}
- {id: EV-B-036, file: source/src/main/resources/application.yml, symbol: GOLDENRECORD_PUBLISH_BASE_URL, start_line: 58, end_line: 64, observation: goldenrecord.publish.base-url from GOLDENRECORD_PUBLISH_BASE_URL with a default host that names a dev westus AKS domain; context-path from GOLDENRECORD_PUBLISH_CONTEXT_PATH with a default path., confidence: high}
- {id: EV-B-037, file: source/src/main/resources/application.yml, symbol: EG_TOKEN_CLIENT_SECRET, start_line: 66, end_line: 70, observation: 'eg.auth token URL, client id and client secret from EG_TOKEN_* variables with empty defaults.', confidence: high}
- {id: EV-B-038, file: source/src/main/resources/application.yml, symbol: KAFKA_BOOTSTRAP_SERVERS, start_line: 72, end_line: 81, observation: 'kafka.connection bootstrap-servers, username, password and topic.golden-publish-cdc from variables with no defaults; sasl-mechanism default SCRAM-SHA-512 and security-protocol default SASL_SSL; a comment states the broker list is injected per environment via the Helm chart.', confidence: high}
- {id: EV-B-039, file: source/src/main/resources/application.yml, symbol: GRAttributesFromLegacyEG.xlsx, start_line: 84, end_line: 86, observation: 'legacy.attributes.path classpath:GRAttributesFromLegacyEG.xlsx (literal).', confidence: high}
- {id: EV-B-040, file: source/src/main/resources/application.yml, symbol: base-path, start_line: 88, end_line: 93, observation: 'management.endpoints.web.exposure.include [health, info, prometheus, metrics] and management.endpoints.web.base-path /management.', confidence: high}
- {id: EV-B-041, file: source/src/main/resources/application.yml, symbol: show-details, start_line: 94, end_line: 103, observation: 'Keys placed under management.endpoints.health: show-details always, diskspace.enabled false, status.http-mapping UP 200, UNKNOWN 400, DOWN 500, OUT_OF_SERVICE 503.', confidence: high}
- {id: EV-B-042, file: source/src/main/resources/application.yml, symbol: 'enabled: true', start_line: 104, end_line: 106, observation: management.info.env.enabled true., confidence: high}
- {id: EV-B-043, file: source/src/main/resources/application.yml, symbol: probes, start_line: 107, end_line: 111, observation: management.health.diskspace.enabled false and management.health.probes.enabled true., confidence: high}
- {id: EV-B-044, file: source/src/main/resources/application-local.yml.example, symbol: store-type, start_line: 9, end_line: 10, observation: Example file sets spring.session.store-type none., confidence: high}
- {id: EV-B-045, file: source/src/main/resources/application-local.yml.example, symbol: 'password:', start_line: 11, end_line: 14, observation: Example file sets spring.security.user name and password as literal values (values redacted)., confidence: high}
- {id: EV-B-046, file: source/src/main/resources/application-local.yml.example, symbol: 'meitemdev:', start_line: 16, end_line: 31, observation: 'Example file sets both Mongo blocks (urlPrefix mongodb+srv, database, host, username, password) as literal values; hosts are mongodb.net names containing westus and a pl-0 segment; username and password values are literal credential-shaped strings (redacted).', confidence: high}
- {id: EV-B-047, file: source/src/main/resources/application-local.yml.example, symbol: egTokenClientSecret, start_line: 33, end_line: 37, observation: Example file uses angle-bracket placeholders for the three eg.auth values., confidence: high}
- {id: EV-B-048, file: source/src/main/resources/application-local.yml.example, symbol: probes, start_line: 39, end_line: 50, observation: 'Example file management block: exposure include health, info, prometheus, metrics; base-path /management; management.health.show-details always; diskspace disabled; probes enabled.', confidence: high}
- {id: EV-B-049, file: source/src/main/resources/application-local.yml.example, symbol: io.netty, start_line: 52, end_line: 55, observation: Example file sets logging.level com.mongodb WARN and io.netty WARN; application.yml has no logging keys., confidence: high}
- {id: EV-B-050, file: source/src/test/resources/application-test.yml, symbol: urlPrefix, start_line: 5, end_line: 11, observation: 'Test config defines mongodb.urlPrefix, name, host, username, password and mongo-collection (keys under a mongodb prefix that no main-code class binds); credential-bearing values present and not recorded.', confidence: high}
- {id: EV-B-051, file: source/src/test/resources/application-test.yml, symbol: feature-enums, start_line: 21, end_line: 39, observation: 'Test config defines togglz.* keys (enabled, feature-enums, cache, console, endpoint); build.gradle declares no togglz dependency.', confidence: high}
- {id: EV-B-052, file: source/src/test/resources/application-test.yml, symbol: show-details, start_line: 45, end_line: 64, observation: Test config repeats the management.endpoints.health.* layout and management.health.probes.enabled., confidence: high}
- {id: EV-B-053, file: source/src/test/resources/application-test.yml, symbol: sasToken, start_line: 72, end_line: 75, observation: Test config defines userReportAzureBlob* keys and sasToken (credential-bearing values present and not recorded); no main-code reader., confidence: high}
- {id: EV-B-054, file: source/src/test/resources/application-test.yml, symbol: jaasTemplate, start_line: 83, end_line: 117, observation: 'Test config defines kafka.* consumer/producer keys and app.msp-userprofile.* keys including username, password and a JAAS template (credential-bearing values present and not recorded); main code reads only kafka.connection.*.', confidence: high}
- {id: EV-B-055, file: source/src/main/resources/META-INF/additional-spring-configuration-metadata.json, symbol: spring.mongodb.urlPrefix, start_line: 1, end_line: 31, observation: 'Additional metadata (part 1) declares spring.mongodb.urlPrefix, name, host, username, password and spring.data.mongodb.database with placeholder descriptions; none of these names are keys in application.yml.', confidence: high}
- {id: EV-B-056, file: source/src/main/resources/META-INF/additional-spring-configuration-metadata.json, symbol: mongo-collection, start_line: 33, end_line: 72, observation: 'Additional metadata (part 2) declares mongodb.url-prefix, host, name, username, password, mongo-collection, server.servlet.context-path and spring.mvc.pathmatch.matching-strategy (14 entries in total across the file).', confidence: high}
- {id: EV-B-057, file: source/src/main/wro/wro.xml, symbol: 'webjar:angularjs', start_line: 1, end_line: 8, observation: 'wro4j group angular-bootstrap referencing bootstrap 3.2.0, jquery 2.1.1, angularjs 1.3.8 webjars; build.gradle declares no wro4j plugin or webjar dependency.', confidence: high}
- {id: EV-B-058, file: source/src/main/wro/wro.properties, symbol: less4j, start_line: 1, end_line: 2, observation: 'wro4j pre/post processors lessCssImport, less4j, jsMin.', confidence: high}
- {id: EV-B-059, file: source/.gitignore, symbol: contentone, start_line: 7, end_line: 10, observation: 'Negation entries keep libs jars in version control; two entries spell the jar names differently from the files present (opetelemetry-javaagent.jar, pyyroscope.jar).', confidence: high}
- {id: EV-B-060, file: source/.gitignore, symbol: application-local.yml, start_line: 30, end_line: 30, observation: src/main/resources/application-local.yml is ignored; the .example file is not ignored., confidence: high}
- {id: EV-B-061, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/test.code-workspace, symbol: folders, start_line: 1, end_line: 3, observation: A VS Code workspace file sits inside the main Java source tree (not a Java source; not compiled)., confidence: high}
- {id: EV-B-062, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java, symbol: securityFilterChain, start_line: 11, end_line: 42, observation: 'Single SecurityFilterChain bean under @EnableWebSecurity; no httpBasic, formLogin, oauth2, sessionManagement or headers customization.', confidence: high}
- {id: EV-B-063, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java, symbol: addFilterBefore, start_line: 19, end_line: 19, observation: SessionAuthenticationFilter is constructed with new (not a Spring bean) and added before UsernamePasswordAuthenticationFilter., confidence: high}
- {id: EV-B-064, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java, symbol: /management/**, start_line: 20, end_line: 31, observation: 'Authorization: /item-view and /item-view/** authenticated; /auth/**, /api/**, /management/**, /test permitAll; anyRequest permitAll.', confidence: high}
- {id: EV-B-065, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java, symbol: sendRedirect, start_line: 32, end_line: 38, observation: Authentication entry point redirects to the absolute path /msp-golden-record/auth/login (context path hard-coded); CSRF disabled., confidence: high}
- {id: EV-B-066, file: source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationFilter.java, symbol: getSession(false), start_line: 34, end_line: 44, observation: 'OncePerRequestFilter reads the existing HTTP session (getSession(false)), takes the user attribute (UserProfile) and sets a SessionAuthenticationToken with no authorities into the SecurityContext.', confidence: high}
- {id: EV-B-067, file: source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationToken.java, symbol: setAuthenticated(true), start_line: 18, end_line: 23, observation: Token constructor marks itself authenticated; credentials return the session id., confidence: high}
- {id: EV-B-068, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java, symbol: setAttribute("user", start_line: 52, end_line: 55, observation: 'Login stores user (UserProfile), username, fullName and role as HTTP session attributes.', confidence: high}
- {id: EV-B-069, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java, symbol: invalidate, start_line: 94, end_line: 97, observation: Logout invalidates the HTTP session., confidence: high}
- {id: EV-B-070, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java, symbol: BCryptPasswordEncoder, start_line: 20, end_line: 24, observation: UserAuthenticationService constructs a BCryptPasswordEncoder directly (spring-security-crypto)., confidence: high}
- {id: EV-B-071, file: source/src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java, symbol: Serializable, start_line: 8, end_line: 9, observation: UserProfile (stored as a session attribute) is a Mongo @Document in collection userprofiles and implements Serializable., confidence: high}
- {id: EV-B-072, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/TestController.java, symbol: /test, start_line: 6, end_line: 11, observation: GET /test returns a constant string; permitted without authentication., confidence: high}
- {id: EV-B-073, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java, symbol: System.out.println, start_line: 57, end_line: 62, observation: Login success and failure are written with System.out.println including the submitted username (not through the logging framework)., confidence: high}
- {id: EV-B-074, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java, symbol: getBootstrapServers, start_line: 38, end_line: 39, observation: AdminClient bean creation logs the configured bootstrap servers at INFO., confidence: high}
- {id: EV-B-075, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java, symbol: LoggerFactory.getLogger, start_line: 29, end_line: 29, observation: Example SLF4J logger declaration (29 main files declare a logger by LoggerFactory or @Slf4j)., confidence: high}
- {id: EV-B-076, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DataCompareController.java, symbol: '@Slf4j', start_line: 14, end_line: 14, observation: Example Lombok @Slf4j logger declaration., confidence: high}
- {id: EV-B-077, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java, symbol: newFixedThreadPool, start_line: 40, end_line: 53, observation: 'Instance field executor Executors.newFixedThreadPool(8) with daemon threads named hc-diff-worker (unbounded LinkedBlockingQueue per JDK factory); constants MAX_UPCS 100000, PER_UPC_TIMEOUT_SEC 60; in-memory ConcurrentHashMap cache and inflight maps.', confidence: high}
- {id: EV-B-078, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java, symbol: TimeUnit.MINUTES, start_line: 77, end_line: 86, observation: Request-path waits on the shared computation with a 30-minute bound (coalesced and own future)., confidence: high}
- {id: EV-B-079, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java, symbol: PER_UPC_TIMEOUT_SEC, start_line: 134, end_line: 142, observation: Per-UPC classification tasks run on the fixed executor and are awaited with a 60-second bound each., confidence: high}
- {id: EV-B-080, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java, symbol: supplyAsync, start_line: 292, end_line: 293, observation: A further supplyAsync site submits computeUncached to the same fixed executor., confidence: high}
- {id: EV-B-081, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java, symbol: parallelStream, start_line: 81, end_line: 94, observation: 'Per-call ForkJoinPool sized min(collections, 8) runs a parallelStream over ODS collections; submit().get() has no time bound; pool.shutdown() in finally.', confidence: high}
- {id: EV-B-082, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java, symbol: supplyAsync, start_line: 203, end_line: 209, observation: Two CompletableFuture.supplyAsync calls without an executor argument (ForkJoinPool common pool) joined without a time bound in GET combined/upc., confidence: high}
- {id: EV-B-083, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java, symbol: supplyAsync, start_line: 888, end_line: 897, observation: 'Health-claims count refresh runs CompletableFuture.supplyAsync without an executor argument (common pool), deduplicated by an inflight map.', confidence: high}
- {id: EV-B-084, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java, symbol: setDaemon, start_line: 94, end_line: 130, observation: '@PostConstruct starts two daemon platform threads per watched topic (24h and 7-day consumers); @PreDestroy only sets a running flag to false and logs; no join or close wait.', confidence: high}
- {id: EV-B-085, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java, symbol: setDaemon, start_line: 173, end_line: 200, observation: ApplicationRunner starts a daemon thread warm-health-claims that warms three service caches in the background after startup., confidence: high}
- {id: EV-B-086, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java, symbol: '@Cacheable', start_line: 118, end_line: 118, observation: Spring cache grByUpc keyed by UPC., confidence: high}
- {id: EV-B-087, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java, symbol: '@Cacheable', start_line: 193, end_line: 193, observation: Spring cache combinedByUpc keyed by UPC., confidence: high}
- {id: EV-B-088, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java, symbol: '@Cacheable', start_line: 273, end_line: 273, observation: Spring cache odsDataByUpc keyed by UPC., confidence: high}
- {id: EV-B-089, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java, symbol: '@Cacheable', start_line: 298, end_line: 298, observation: Spring cache grOdsMappingPaths., confidence: high}
- {id: EV-B-090, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java, symbol: synchronized, start_line: 42, end_line: 42, observation: Token resolution is a synchronized method that performs the token HTTP call while holding the monitor (platform threads)., confidence: high}
- {id: EV-B-091, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java, symbol: RestClient.builder(), start_line: 32, end_line: 33, observation: 'RestClient built with RestClient.builder().build(); no request factory, connect timeout or read timeout configured (preliminary; topic E owns HTTP).', confidence: high}
- {id: EV-B-092, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java, symbol: RestClient.builder(), start_line: 35, end_line: 35, observation: Token client RestClient.builder().build() without timeouts (preliminary)., confidence: high}
- {id: EV-B-093, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java, symbol: RestClient.builder(), start_line: 28, end_line: 28, observation: Enriched-attributes client RestClient.builder().build() without timeouts (preliminary)., confidence: high}
- {id: EV-B-094, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java, symbol: JavaMailSender, start_line: 23, end_line: 35, observation: EmailReportService receives the Boot-auto-configured JavaMailSender by constructor injection., confidence: high}
- {id: EV-B-095, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java, symbol: report.email.from, start_line: 28, end_line: 28, observation: '@Value reader of report.email.from with an inline default.', confidence: high}
- {id: EV-B-096, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java, symbol: kafka.connection.topic.golden-publish-cdc, start_line: 61, end_line: 62, observation: '@Value reader of kafka.connection.topic.golden-publish-cdc without an inline default.', confidence: high}
- {id: EV-B-097, file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEGAttributesService.java, symbol: legacy.attributes.path, start_line: 62, end_line: 62, observation: '@Value reader of legacy.attributes.path with an inline default.', confidence: high}
- {id: EV-B-098, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java, symbol: DriverManagerDataSource, start_line: 21, end_line: 41, observation: 'simsDb2DataSource (DriverManagerDataSource, DB2Driver, no connection pool) and simsDb2JdbcTemplate exist only when simsdb2.enabled=true; an unused local string concatenates URL and credentials (not logged).', confidence: high}
- {id: EV-B-099, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java, symbol: DEFAULT_API_TIMEOUT_MS_CONFIG, start_line: 34, end_line: 60, observation: '@Lazy AdminClient bean from kafka.connection.*; SASL JAAS built from username and password; request.timeout.ms and default.api.timeout.ms 30000.', confidence: high}
- {id: EV-B-100, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaConnectionConfig.java, symbol: saslMechanism, start_line: 19, end_line: 26, observation: 'KafkaConnectionConfig binds kafka.connection.* (bootstrapServers, saslMechanism default SCRAM-SHA-512, securityProtocol default SASL_SSL, username, password); no topic field.', confidence: high}
- {id: EV-B-101, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/GoldenRecordPublishConfig.java, symbol: baseUrl, start_line: 9, end_line: 16, observation: GoldenRecordPublishConfig binds goldenrecord.publish base-url and context-path., confidence: high}
- {id: EV-B-102, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/LegacyEgAuthConfig.java, symbol: egTokenClientSecret, start_line: 9, end_line: 19, observation: 'LegacyEgAuthConfig binds eg.auth token URL, client id and client secret.', confidence: high}
- {id: EV-B-103, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemGoldenRecordPropertiesConfig.java, symbol: meitemgoldenrecord.mongodb, start_line: 12, end_line: 18, observation: MeitemGoldenRecordPropertiesConfig binds meitemgoldenrecord.mongodb.* (5 String fields)., confidence: high}
- {id: EV-B-104, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemDevPropertiesConfig.java, symbol: meitemdev.mongodb, start_line: 12, end_line: 18, observation: MeitemDevPropertiesConfig binds meitemdev.mongodb.* (5 String fields)., confidence: high}
- {id: EV-B-105, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2PropertiesConfig.java, symbol: simsdb2, start_line: 9, end_line: 14, observation: 'SimsDb2PropertiesConfig binds simsdb2.* (enabled default false, url, username, password).', confidence: high}
- {id: EV-B-106, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java, symbol: MongoClients.create, start_line: 74, end_line: 90, observation: '@Primary MongoDatabaseFactory built with MongoClients.create(new ConnectionString(...)) from meitemgoldenrecord.mongodb.* (preliminary; topic C owns Mongo).', confidence: high}
- {id: EV-B-107, file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/OpenApiConfig.java, symbol: addServersItem, start_line: 17, end_line: 41, observation: 'OpenAPI bean with static info and three server entries (localhost, api.dev, api.prod hosts with /msp-golden-record).', confidence: high}
- {id: EV-B-108, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java, symbol: '@Tag', start_line: 52, end_line: 52, observation: Example swagger v3 annotation (@Tag) on a REST controller., confidence: high}
- {id: EV-B-109, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordViewController.java, symbol: golden-record-view, start_line: 51, end_line: 51, observation: View name golden-record-view resolved by FreeMarker (template golden-record-view.ftlh)., confidence: high}
- {id: EV-B-110, file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java, symbol: return "login";, start_line: 33, end_line: 33, observation: View name login resolved by FreeMarker (template login.ftlh)., confidence: high}
```

### Evidence Register: Topic C (Data Stores and State)

```yaml
evidence_C:
  - {id: EV-C-001, file: "source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java", symbol: "MongoAutoConfiguration", start_line: 22, end_line: 34, observation: "@SpringBootApplication excludes MongoAutoConfiguration, MongoDataAutoConfiguration, MongoReactiveAutoConfiguration, MongoReactiveDataAutoConfiguration, DataSourceAutoConfiguration and DataSourceTransactionManagerAutoConfiguration; @EnableCaching is on; @EnableMongoRepositories scans com.albertsons.meitem.goldenrecord.repository with mongoTemplateRef meitemGoldenrecordMongoTemplate; @EnableConfigurationProperties registers MeitemGoldenRecordPropertiesConfig, MeitemDevPropertiesConfig and SimsDb2PropertiesConfig.", confidence: high, original_line_range: {start_line: 22, end_line: 34, status: exact}}
  - {id: EV-C-002, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "meitemGoldenrecordMongoTemplate", start_line: 40, end_line: 70, observation: "@Primary bean meitemGoldenrecordMongoTemplate: new MongoTemplate(factory, converter) over meitemGoldenrecordFactory with a MappingMongoConverter (new MongoMappingContext, DefaultDbRefResolver, custom conversion GoldenItemRecordReadConverter, DefaultMongoTypeMapper(null) so no _class field is written). No WriteConcern, WriteConcernResolver, ReadPreference or WriteResultChecking is set on the template; auto-index creation is not enabled on the mapping context.", confidence: high, original_line_range: {start_line: 40, end_line: 70, status: exact}}
  - {id: EV-C-003, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "meitemGoldenrecordFactory", start_line: 72, end_line: 91, observation: "@Primary MongoDatabaseFactory bean: SimpleMongoClientDatabaseFactory(MongoClients.create(new ConnectionString(connectionString)), database). The MongoClient is created inline (not a Spring bean) with no MongoClientSettings builder; it throws IllegalArgumentException at bean creation when the host property is null or empty.", confidence: high, original_line_range: {start_line: 72, end_line: 91, status: exact}}
  - {id: EV-C-004, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "meitemDevMongoTemplate", start_line: 93, end_line: 117, observation: "Bean meitemDevMongoTemplate (not @Primary) over meitemDevFactory with its own MappingMongoConverter and DefaultMongoTypeMapper(null); no custom conversions, no WriteConcern or ReadPreference set.", confidence: high, original_line_range: {start_line: 93, end_line: 117, status: exact}}
  - {id: EV-C-005, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "meitemDevFactory", start_line: 119, end_line: 138, observation: "MongoDatabaseFactory bean meitemDevFactory: a second inline MongoClients.create(new ConnectionString(...)) client (separate connection pool and monitor threads) for the MEITEM source database; same validation and URI builder as the golden record client.", confidence: high, original_line_range: {start_line: 119, end_line: 138, status: exact}}
  - {id: EV-C-006, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "buildMongoConnectionString", start_line: 204, end_line: 225, observation: "Connection string = normalized scheme + '://' + URL-encoded username:password@ + normalized host + '/?authSource=admin&ssl=true'. These two options are the only URI options the application adds; no retryWrites, w, readPreference, appName, timeout or pool option is appended.", confidence: high, original_line_range: {start_line: 204, end_line: 225, status: exact}}
  - {id: EV-C-007, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "normalizeHost", start_line: 227, end_line: 253, observation: "normalizeHost strips any scheme prefix, any credentials before the last '@', and everything from the first '/' of the host property, so URI path or option text placed after a '/' in the host environment variable is discarded.", confidence: high, original_line_range: {start_line: 227, end_line: 253, status: exact}}
  - {id: EV-C-008, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "normalizeMongoScheme", start_line: 255, end_line: 276, observation: "normalizeMongoScheme reduces the urlPrefix property to the bare scheme 'mongodb+srv' or 'mongodb' and rejects other values, so any option text in the prefix environment variable is not carried into the connection string.", confidence: high, original_line_range: {start_line: 255, end_line: 276, status: exact}}
  - {id: EV-C-009, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "ensureGrStatsAuditCollection", start_line: 140, end_line: 154, observation: "ApplicationRunner on meitemGoldenrecordMongoTemplate: collectionExists('gr_stats_audit') then createCollection('gr_stats_audit') when absent; any exception is logged at WARN and swallowed. Runs on every instance at startup.", confidence: high, original_line_range: {start_line: 140, end_line: 154, status: exact}}
  - {id: EV-C-010, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "ensureOdsStatsAuditCollection", start_line: 156, end_line: 170, observation: "ApplicationRunner on meitemGoldenrecordMongoTemplate: collectionExists('ods_stats_audit') then createCollection('ods_stats_audit') when absent; exceptions logged at WARN and swallowed. Check-then-create runs on every instance at startup.", confidence: high, original_line_range: {start_line: 156, end_line: 170, status: exact}}
  - {id: EV-C-011, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "warmHealthClaimsCaches", start_line: 172, end_line: 202, observation: "ApplicationRunner starts a daemon thread 'warm-health-claims' that runs three golden record aggregations (group codes, sources, estimated count) at startup to fill in-memory caches; failures are logged at WARN.", confidence: high, original_line_range: {start_line: 172, end_line: 202, status: exact}}
  - {id: EV-C-012, file: "source/src/main/resources/application.yml", symbol: "MEITEM_GOLDENRECORD_MONGODB_HOST", start_line: 30, end_line: 37, observation: "meitemgoldenrecord.mongodb.urlPrefix/database/host/username/password are environment placeholders without defaults (MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX, _DBNAME, _HOST, _USER_NAME, _PWD); mongo-collection is set to gr_goldenitemrecord.", confidence: high, original_line_range: {start_line: 30, end_line: 37, status: exact}}
  - {id: EV-C-013, file: "source/src/main/resources/application.yml", symbol: "MEITEM_SOURCE_MONGODB_HOST", start_line: 50, end_line: 56, observation: "meitemdev.mongodb.* are environment placeholders without defaults (MEITEM_SOURCE_MONGODB_URL_PREFIX, _DBNAME, _HOST, _USER_NAME, _PWD); host and prefix variables are distinct from the golden record client.", confidence: high, original_line_range: {start_line: 50, end_line: 56, status: exact}}
  - {id: EV-C-014, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemGoldenRecordPropertiesConfig.java", symbol: "meitemgoldenrecord.mongodb", start_line: 9, end_line: 18, observation: "@ConfigurationProperties(prefix meitemgoldenrecord.mongodb) binds only urlPrefix, database, host, username, password.", confidence: high, original_line_range: {start_line: 9, end_line: 18, status: exact}}
  - {id: EV-C-015, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemDevPropertiesConfig.java", symbol: "meitemdev.mongodb", start_line: 9, end_line: 18, observation: "@ConfigurationProperties(prefix meitemdev.mongodb) binds only urlPrefix, database, host, username, password.", confidence: high, original_line_range: {start_line: 9, end_line: 18, status: exact}}
  - {id: EV-C-016, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/converter/GoldenItemRecordReadConverter.java", symbol: "ReadingConverter", start_line: 12, end_line: 38, observation: "@ReadingConverter Document -> GoldenItemRecord: copies _id (toString), upc, itemId and stores the whole source document as rawDocument; no matching writing converter exists.", confidence: high, original_line_range: {start_line: 12, end_line: 38, status: exact}}
  - {id: EV-C-017, file: "source/build.gradle", symbol: "spring-boot-starter-data-mongodb", start_line: 69, end_line: 71, observation: "build.gradle declares jakarta.persistence-api, spring-boot-starter-data-mongodb and spring-session-data-mongodb (versions from the Boot BOM).", confidence: high, original_line_range: {start_line: 69, end_line: 71, status: exact}}
  - {id: EV-C-018, file: "source/build.gradle", symbol: "mongodb-driver-reactivestreams", start_line: 61, end_line: 61, observation: "mongodb-driver-reactivestreams is declared; reactive Mongo auto-configuration is excluded and no ReactiveMongoTemplate or reactive client is used in main code (scan).", confidence: high, original_line_range: {start_line: 61, end_line: 61, status: exact}}
  - {id: EV-C-019, file: "source/build.gradle", symbol: "shedlock-provider-mongo", start_line: 50, end_line: 51, observation: "shedlock-spring and shedlock-provider-mongo 5.12.0 are declared; no SchedulerLock, LockProvider or MongoLockProvider usage exists in main code (scan).", confidence: high, original_line_range: {start_line: 50, end_line: 51, status: exact}}
  - {id: EV-C-020, file: "source/build.gradle", symbol: "com.ibm.db2:jcc", start_line: 46, end_line: 47, observation: "spring-boot-starter-jdbc and the IBM DB2 JCC driver com.ibm.db2:jcc:11.5.9.0 are declared as implementation dependencies.", confidence: high, original_line_range: {start_line: 46, end_line: 47, status: exact}}
  - {id: EV-C-021, file: "source/build.gradle", symbol: "org.springframework.boot", start_line: 3, end_line: 4, observation: "Spring Boot Gradle plugin 3.4.13 with io.spring.dependency-management 1.1.4; managed versions come from the Boot 3.4.13 BOM.", confidence: high, original_line_range: {start_line: 3, end_line: 4, status: exact}}
  - {id: EV-C-022, file: "source/build.gradle", symbol: "de.flapdoodle.embed.mongo", start_line: 76, end_line: 76, observation: "Embedded Mongo (flapdoodle 4.21.0) is a test-only dependency; the repository contains no Java test sources (filesystem walk).", confidence: high, original_line_range: {start_line: 76, end_line: 76, status: exact}}
  - {id: EV-C-023, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/repository/GoldenItemRecordRepository.java", symbol: "MongoRepository", start_line: 13, end_line: 34, observation: "GoldenItemRecordRepository extends MongoRepository<GoldenItemRecord, String> with derived finders findByUpc, findByItemId, findAllByUpc, findAllByItemId; comments state that duplicates per UPC or Item ID can exist.", confidence: high, original_line_range: {start_line: 13, end_line: 34, status: exact}}
  - {id: EV-C-024, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/repository/UserProfileRepository.java", symbol: "findByUsername", start_line: 9, end_line: 11, observation: "UserProfileRepository extends MongoRepository<UserProfile, String> with findByUsername; production code does not inject it (UserAuthenticationService uses MongoTemplate).", confidence: high, original_line_range: {start_line: 9, end_line: 11, status: exact}}
  - {id: EV-C-025, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenItemRecord.java", symbol: "gr_goldenitemrecord", start_line: 15, end_line: 29, observation: "GoldenItemRecord maps collection gr_goldenitemrecord with String @Id, upc and itemId fields and a raw org.bson.Document field rawDocument; no @Version, @Indexed, @CompoundIndex, shard-key or owningRegion field.", confidence: high, original_line_range: {start_line: 15, end_line: 29, status: exact}}
  - {id: EV-C-026, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenItemRecord.java", symbol: "setData", start_line: 88, end_line: 96, observation: "setData(Map) wraps the incoming map as rawDocument; the class has no @Transient on rawDocument, so a save() of this entity maps id, upc, itemId and rawDocument as stored fields.", confidence: medium, original_line_range: {start_line: 88, end_line: 96, status: exact}}
  - {id: EV-C-027, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java", symbol: "Serializable", start_line: 8, end_line: 20, observation: "UserProfile (collection userprofiles) implements Serializable (serialVersionUID 1L) with String @Id and username, password (hash), email, fullName, role, active; no @Indexed(unique) and no @Version.", confidence: high, original_line_range: {start_line: 8, end_line: 20, status: exact}}
  - {id: EV-C-028, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/GrStatsAudit.java", symbol: "gr_stats_audit", start_line: 8, end_line: 22, observation: "GrStatsAudit maps gr_stats_audit (upc, itemId, attributePath, previous/updated value, updatedBy, updatedRole, updatedAt, source); the class is not referenced by other main code (writes use raw Document inserts).", confidence: high, original_line_range: {start_line: 8, end_line: 22, status: exact}}
  - {id: EV-C-029, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/OdsStatsAudit.java", symbol: "ods_stats_audit", start_line: 8, end_line: 23, observation: "OdsStatsAudit maps ods_stats_audit (adds collection field); not referenced by other main code (writes use raw Document inserts).", confidence: high, original_line_range: {start_line: 8, end_line: 23, status: exact}}
  - {id: EV-C-030, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenRecordStatisticsDoc.java", symbol: "gr_goldenrecordStatistics", start_line: 6, end_line: 17, observation: "GoldenRecordStatisticsDoc maps gr_goldenrecordStatistics (coreItemCount, simsupccount, gritemCount, inActiveItemCount, coreandGrItemCountDifference, updatedAt); main code only reads it.", confidence: high, original_line_range: {start_line: 6, end_line: 17, status: exact}}
  - {id: EV-C-031, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/model/ItemOverview.java", symbol: "itemOverview", start_line: 10, end_line: 21, observation: "ItemOverview maps collection itemOverview (id, upc, itemId, data) and is read through meitemDevMongoTemplate.", confidence: high, original_line_range: {start_line: 10, end_line: 21, status: exact}}
  - {id: EV-C-032, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/model/ODSRecord.java", symbol: "itemOverview", start_line: 9, end_line: 19, observation: "ODSRecord also maps collection itemOverview; it is a read model for the MEITEM source database.", confidence: high, original_line_range: {start_line: 9, end_line: 19, status: exact}}
  - {id: EV-C-033, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "meitemGoldenrecordMongoTemplate", start_line: 46, end_line: 51, observation: "GoldenItemRecordService injects GoldenItemRecordRepository and the meitemGoldenrecordMongoTemplate.", confidence: high, original_line_range: {start_line: 46, end_line: 51, status: exact}}
  - {id: EV-C-034, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "findByUpc", start_line: 57, end_line: 64, observation: "findByUpc reads the newest gr_goldenitemrecord document for a UPC: filter upc, sort metaData.goldenRecordUpdatedOn DESC, limit 1 (more than one document per UPC is expected).", confidence: high, original_line_range: {start_line: 57, end_line: 64, status: exact}}
  - {id: EV-C-035, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "findByItemId", start_line: 70, end_line: 77, observation: "findByItemId reads the newest document for an itemId sorted by metaData.goldenRecordUpdatedOn DESC, limit 1.", confidence: high, original_line_range: {start_line: 70, end_line: 77, status: exact}}
  - {id: EV-C-036, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "saveRecord", start_line: 114, end_line: 117, observation: "saveRecord calls repository.save(record): insert when id is null (generated ObjectId), otherwise a full-document replace-by-_id with upsert semantics; no version check.", confidence: high, original_line_range: {start_line: 114, end_line: 117, status: exact}}
  - {id: EV-C-037, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "updateRecordAttribute", start_line: 122, end_line: 146, observation: "updateRecordAttribute: repository.findById, pathExists check on the read copy, then mongoTemplate.updateFirst(_id query, $set attribute) and a re-read by id; the check and the update are separate operations with no condition on the prior value.", confidence: high, original_line_range: {start_line: 122, end_line: 146, status: exact}}
  - {id: EV-C-038, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "updateRecordAttributes", start_line: 151, end_line: 184, observation: "updateRecordAttributes: findById, path checks for every key, then one updateFirst with several $set operations by _id and a re-read; no version or prior-value condition.", confidence: high, original_line_range: {start_line: 151, end_line: 184, status: exact}}
  - {id: EV-C-039, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "updateRecordAttributeByUpc", start_line: 190, end_line: 221, observation: "updateRecordAttributeByUpc: findByUpc (newest document), converts array notation to dot notation, updateFirst $set by that document's _id (adds the path when absent), then re-reads by UPC.", confidence: high, original_line_range: {start_line: 190, end_line: 221, status: exact}}
  - {id: EV-C-040, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "recordAuditEntry", start_line: 223, end_line: 251, observation: "recordAuditEntry inserts a raw Document into gr_stats_audit with getCollection(...).insertOne (driver-generated ObjectId _id; fields upc, itemId, attributePath, previousValue, updatedValue, updatedBy, updatedRole, updatedAt, source); exceptions are logged at WARN and swallowed. It runs after the attribute update, outside any transaction.", confidence: high, original_line_range: {start_line: 223, end_line: 251, status: exact}}
  - {id: EV-C-041, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "updateRecordAttributeByItemId", start_line: 260, end_line: 289, observation: "updateRecordAttributeByItemId: findByItemId, pathExists check, updateFirst $set by _id, re-read by itemId.", confidence: high, original_line_range: {start_line: 260, end_line: 289, status: exact}}
  - {id: EV-C-042, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "deleteRecord", start_line: 1179, end_line: 1187, observation: "deleteRecord: repository.existsById then repository.deleteById (two operations); returns false when the first read finds nothing.", confidence: high, original_line_range: {start_line: 1179, end_line: 1187, status: exact}}
  - {id: EV-C-043, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "buildIdQuery", start_line: 1189, end_line: 1194, observation: "buildIdQuery matches _id as ObjectId when the string is a valid hex ObjectId, otherwise as a string.", confidence: high, original_line_range: {start_line: 1189, end_line: 1194, status: exact}}
  - {id: EV-C-044, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "getHealthClaimsEstimatedCount", start_line: 1073, end_line: 1116, observation: "getHealthClaimsEstimatedCount: estimatedDocumentCount on gr_goldenitemrecord plus a $sample/$match/$count aggregation; result cached per filter key in an instance-local ConcurrentHashMap for HEALTH_CLAIMS_COUNT_TTL_MS (5 minutes).", confidence: high, original_line_range: {start_line: 1073, end_line: 1116, status: exact}}
  - {id: EV-C-045, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "healthClaimsCountCache", start_line: 581, end_line: 586, observation: "Instance-local caches for health-claims counts and in-flight count futures (ConcurrentHashMap) with a 5-minute TTL constant.", confidence: high, original_line_range: {start_line: 581, end_line: 586, status: exact}}
  - {id: EV-C-046, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "getHealthClaimsGroupCodes", start_line: 782, end_line: 819, observation: "getHealthClaimsGroupCodes: aggregation on gr_goldenitemrecord ($match healthClaims.claims, $group by tradeItemClassification.smicGroupCode) cached in volatile instance fields for the same TTL.", confidence: high, original_line_range: {start_line: 782, end_line: 819, status: exact}}
  - {id: EV-C-047, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "goldenRecordUpdatedOn", start_line: 297, end_line: 321, observation: "Dashboard reads filter gr_goldenitemrecord on metaData.lastUpdatedCategory and metaData.goldenRecordUpdatedOn; main code reads these metaData fields but never sets them (scan), so they are populated by another writer.", confidence: high, original_line_range: {start_line: 297, end_line: 321, status: exact}}
  - {id: EV-C-048, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "meitemDevMongoTemplate", start_line: 66, end_line: 72, observation: "GoldenItemRecordController injects both templates directly (goldenRecordMongoTemplate and meitemDevMongoTemplate) in addition to services.", confidence: high, original_line_range: {start_line: 66, end_line: 72, status: exact}}
  - {id: EV-C-049, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "getRecordByUpc", start_line: 112, end_line: 127, observation: "GET /api/v1/golden-records/upc/{upc} is @Cacheable(grByUpc, key #upc); main code has no @CacheEvict or @CachePut (scan) and application.yml configures no cache provider or TTL.", confidence: high, original_line_range: {start_line: 112, end_line: 127, status: exact}}
  - {id: EV-C-050, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "combinedByUpc", start_line: 192, end_line: 193, observation: "GET /combined/upc/{upc} is @Cacheable(combinedByUpc, key #upc).", confidence: high, original_line_range: {start_line: 192, end_line: 193, status: exact}}
  - {id: EV-C-051, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "odsDataByUpc", start_line: 273, end_line: 281, observation: "GET /ods/upc/{upc} is @Cacheable(odsDataByUpc, key #upc): reads the golden record by UPC, then parallel ODS reads in the MEITEM source database.", confidence: high, original_line_range: {start_line: 273, end_line: 281, status: exact}}
  - {id: EV-C-052, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "grOdsMappingPaths", start_line: 298, end_line: 299, observation: "GET /mapping/gr-ods-paths is @Cacheable(grOdsMappingPaths) with no key (one cached entry per instance).", confidence: high, original_line_range: {start_line: 298, end_line: 299, status: exact}}
  - {id: EV-C-053, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "getSmicGroups", start_line: 132, end_line: 187, observation: "GET /smic-groups runs an aggregation on goldenRecordMongoTemplate against a caller-supplied collection name (request parameter).", confidence: high, original_line_range: {start_line: 132, end_line: 187, status: exact}}
  - {id: EV-C-054, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "goldenRecordMongoTemplate.find", start_line: 314, end_line: 369, observation: "GET /mapping/unique-msp-goldenrecord-attributes runs an unbounded find (no limit) on a caller-supplied golden record collection (default gr_goldenitemrecord); the criteria also match rawDocument.tradeItemClassification, which indicates documents stored with a nested rawDocument field.", confidence: high, original_line_range: {start_line: 314, end_line: 369, status: exact}}
  - {id: EV-C-055, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "findOneInOdsCollection", start_line: 519, end_line: 538, observation: "findOneInOdsCollection tries up to three collection-name variants (as given, camelCase, lowercase) with meitemDevMongoTemplate.findOne.", confidence: high, original_line_range: {start_line: 519, end_line: 538, status: exact}}
  - {id: EV-C-056, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "createRecord", start_line: 763, end_line: 773, observation: "POST /api/v1/golden-records saves the request body through service.saveRecord; the request body can carry an id (GoldenItemRecord has a public id setter).", confidence: high, original_line_range: {start_line: 763, end_line: 773, status: exact}}
  - {id: EV-C-057, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecord", start_line: 778, end_line: 795, observation: "PUT /api/v1/golden-records/{id}: findById then saveRecord(record with id set) as a full replace; no audit entry and no version check.", confidence: high, original_line_range: {start_line: 778, end_line: 795, status: exact}}
  - {id: EV-C-058, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecordAttribute", start_line: 800, end_line: 829, observation: "PATCH /{id}/attribute: reads the previous value, calls service.updateRecordAttribute, then service.recordAuditEntry with session-derived user and role.", confidence: high, original_line_range: {start_line: 800, end_line: 829, status: exact}}
  - {id: EV-C-059, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecordAttributes", start_line: 834, end_line: 860, observation: "PATCH /{id}/attributes: one updateFirst for all attributes, then one gr_stats_audit insert per attribute in a loop.", confidence: high, original_line_range: {start_line: 834, end_line: 860, status: exact}}
  - {id: EV-C-060, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecordAttributeByUpc", start_line: 865, end_line: 894, observation: "PATCH /upc/{upc}/attribute: updateRecordAttributeByUpc then recordAuditEntry; the grByUpc cache entry is not evicted.", confidence: high, original_line_range: {start_line: 865, end_line: 894, status: exact}}
  - {id: EV-C-061, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecordAttributeByItemId", start_line: 899, end_line: 928, observation: "PATCH /item/{itemId}/attribute: updateRecordAttributeByItemId then recordAuditEntry.", confidence: high, original_line_range: {start_line: 899, end_line: 928, status: exact}}
  - {id: EV-C-062, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "deleteRecord", start_line: 933, end_line: 947, observation: "DELETE /api/v1/golden-records/{id}: service.deleteRecord; no audit entry is written for deletes.", confidence: high, original_line_range: {start_line: 933, end_line: 947, status: exact}}
  - {id: EV-C-063, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "resolveUsername", start_line: 949, end_line: 965, observation: "resolveUsername reads username or user (UserProfile) from the HTTP session (stored in the Spring Session Mongo collection) for audit fields.", confidence: high, original_line_range: {start_line: 949, end_line: 965, status: exact}}
  - {id: EV-C-064, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordViewController.java", symbol: "updateAttributeByUpc", start_line: 117, end_line: 161, observation: "POST /item-view/update (FreeMarker UI): requires session user and admin or maintainer role, reads the previous value, calls updateRecordAttributeByUpc, then recordAuditEntry with source item-view/add or item-view/update.", confidence: high, original_line_range: {start_line: 117, end_line: 161, status: exact}}
  - {id: EV-C-065, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", symbol: "meitemGoldenrecordMongoTemplate", start_line: 22, end_line: 25, observation: "UserAuthenticationService uses meitemGoldenrecordMongoTemplate and a BCryptPasswordEncoder.", confidence: high, original_line_range: {start_line: 22, end_line: 25, status: exact}}
  - {id: EV-C-066, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", symbol: "authenticate", start_line: 27, end_line: 62, observation: "authenticate: findOne userprofiles by username; on a successful plain-text match it re-encodes the password and calls mongoTemplate.save(user, 'userprofiles') (full replace); errors are logged and return empty.", confidence: high, original_line_range: {start_line: 27, end_line: 62, status: exact}}
  - {id: EV-C-067, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", symbol: "registerUser", start_line: 75, end_line: 122, observation: "registerUser: exists(username) and exists(email) reads on userprofiles, then save(new UserProfile) with a generated id; uniqueness of username and email relies on these two reads (no unique index is declared in code).", confidence: high, original_line_range: {start_line: 75, end_line: 122, status: exact}}
  - {id: EV-C-068, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java", symbol: "handleLogin", start_line: 36, end_line: 65, observation: "POST /auth/login stores attributes user (UserProfile object), username, fullName and role in the HttpSession after authentication.", confidence: high, original_line_range: {start_line: 36, end_line: 65, status: exact}}
  - {id: EV-C-069, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java", symbol: "handleSignup", start_line: 67, end_line: 92, observation: "POST /auth/signup requires a maintainer session, calls registerUser and stores a message attribute in the session.", confidence: high, original_line_range: {start_line: 67, end_line: 92, status: exact}}
  - {id: EV-C-070, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java", symbol: "logout", start_line: 94, end_line: 98, observation: "GET /auth/logout calls session.invalidate().", confidence: high, original_line_range: {start_line: 94, end_line: 98, status: exact}}
  - {id: EV-C-071, file: "source/src/main/resources/application.yml", symbol: "user_sessions", start_line: 10, end_line: 14, observation: "spring.session.store-type mongodb, spring.session.timeout 30m and spring.session.mongodb.collection-name user_sessions; store-type is not a bound key in Boot 3.4 metadata (verified in spring-boot-autoconfigure 3.4.12), timeout and collection-name are bound.", confidence: high, original_line_range: {start_line: 10, end_line: 14, status: exact}}
  - {id: EV-C-072, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationFilter.java", symbol: "doFilterInternal", start_line: 21, end_line: 49, observation: "SessionAuthenticationFilter reads the 'user' session attribute (UserProfile) on every request with getSession(false) and builds a SessionAuthenticationToken; each request with a session cookie triggers a session lookup in the session store.", confidence: high, original_line_range: {start_line: 21, end_line: 49, status: exact}}
  - {id: EV-C-073, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java", symbol: "securityFilterChain", start_line: 15, end_line: 41, observation: "SecurityFilterChain adds SessionAuthenticationFilter, protects /item-view/** and permits /api/**, /auth/**, /management/** and all other requests; CSRF is disabled.", confidence: high, original_line_range: {start_line: 15, end_line: 41, status: exact}}
  - {id: EV-C-074, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationToken.java", symbol: "userProfile", start_line: 13, end_line: 23, observation: "SessionAuthenticationToken holds the UserProfile as principal and the session id as credentials; it is placed in the SecurityContext per request.", confidence: high, original_line_range: {start_line: 13, end_line: 23, status: exact}}
  - {id: EV-C-075, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "meitemDevMongoTemplate", start_line: 39, end_line: 45, observation: "MspOdsAttributesController field mongoTemplate is meitemDevMongoTemplate (MEITEM source database) and goldenRecordMongoTemplate is the golden record template.", confidence: high, original_line_range: {start_line: 39, end_line: 45, status: exact}}
  - {id: EV-C-076, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "mongoTemplate.findOne", start_line: 76, end_line: 92, observation: "GET /search: findOne on a caller-supplied MEITEM source collection with an $or of exact and case-insensitive regex matches on upc, itemId, itemID, _id and id.", confidence: high, original_line_range: {start_line: 76, end_line: 92, status: exact}}
  - {id: EV-C-077, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "getCollectionNames", start_line: 117, end_line: 122, observation: "GET /collections lists collection names of the MEITEM source database.", confidence: high, original_line_range: {start_line: 117, end_line: 122, status: exact}}
  - {id: EV-C-078, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "updateOdsData", start_line: 139, end_line: 161, observation: "POST /api/v1/ods-attributes/update (alias /api/v1/msp-ods/update) takes a collection name, an id and a field map; requires an admin or maintainer role from the session.", confidence: high, original_line_range: {start_line: 139, end_line: 161, status: exact}}
  - {id: EV-C-079, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "updateFirst", start_line: 198, end_line: 243, observation: "The ODS update reads the first matching document (same $or exact/regex criteria), captures previous values, then updateFirst $set on the caller-supplied collection in the MEITEM source database; _id, itemLifecycleStatus, updateInfo and auditInfo keys are removed from the update map first.", confidence: high, original_line_range: {start_line: 198, end_line: 243, status: exact}}
  - {id: EV-C-080, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "getModifiedCount", start_line: 245, end_line: 268, observation: "Success requires getModifiedCount() > 0; a write that matches but changes nothing (same values) returns HTTP 500 'Failed to update document'. Audit entries are written per field only after a modifying update.", confidence: high, original_line_range: {start_line: 245, end_line: 268, status: exact}}
  - {id: EV-C-081, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "recordOdsAuditEntry", start_line: 313, end_line: 335, observation: "recordOdsAuditEntry inserts a raw Document into ods_stats_audit in the golden record database (insertOne, driver-generated _id, updatedAt Instant); exceptions are logged at ERROR and swallowed. The ODS update and this audit insert target two different databases and clients.", confidence: high, original_line_range: {start_line: 313, end_line: 335, status: exact}}
  - {id: EV-C-082, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "isAdmin", start_line: 281, end_line: 304, observation: "isAdmin reads role or user from the HTTP session (admin or maintainer).", confidence: high, original_line_range: {start_line: 281, end_line: 304, status: exact}}
  - {id: EV-C-083, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenRecordStatisticsService.java", symbol: "getLatestStats", start_line: 25, end_line: 39, observation: "getLatestStats: findOne GoldenRecordStatisticsDoc (gr_goldenrecordStatistics) sorted by _id DESC, limit 1; read only.", confidence: high, original_line_range: {start_line: 25, end_line: 39, status: exact}}
  - {id: EV-C-084, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DataCompareService.java", symbol: "findNutritionInfoComparisonForUpcs", start_line: 25, end_line: 43, observation: "findNutritionInfoComparisonForUpcs: paged find on gr_legacyEG_comparison in the golden record database; read only.", confidence: high, original_line_range: {start_line: 25, end_line: 43, status: exact}}
  - {id: EV-C-085, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java", symbol: "loadMappingsFromMongo", start_line: 62, end_line: 65, observation: "AttributeMappingService loads gr_attributeMapping in its constructor (bean creation), so a golden record database read happens during context startup.", confidence: high, original_line_range: {start_line: 62, end_line: 65, status: exact}}
  - {id: EV-C-086, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java", symbol: "loadMappingsFromMongo", start_line: 67, end_line: 99, observation: "loadMappingsFromMongo: findAll on gr_attributeMapping into instance maps; any Throwable is logged and the service starts with no mappings (not reloaded later).", confidence: high, original_line_range: {start_line: 67, end_line: 99, status: exact}}
  - {id: EV-C-087, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "meitemDevMongoTemplate", start_line: 32, end_line: 38, observation: "ItemOverviewService uses meitemDevMongoTemplate (MEITEM source database).", confidence: high, original_line_range: {start_line: 32, end_line: 38, status: exact}}
  - {id: EV-C-088, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "countByOriginatorSource", start_line: 100, end_line: 136, observation: "countByOriginatorSource aggregates over both itemOverview and itemoverview collection names and merges counts.", confidence: high, original_line_range: {start_line: 100, end_line: 136, status: exact}}
  - {id: EV-C-089, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "findSimsNewItemStats", start_line: 228, end_line: 286, observation: "SIMS new item statistics come from the MEITEM source Mongo itemoverview collection (auditInfo.originatorSource = SIMS), not from DB2.", confidence: high, original_line_range: {start_line: 228, end_line: 286, status: exact}}
  - {id: EV-C-090, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "maintain_audit", start_line: 685, end_line: 733, observation: "findNewItemCreations aggregates maintain_audit with a $lookup into itemoverview using the raw driver collection and allowDiskUse(true); read only.", confidence: high, original_line_range: {start_line: 685, end_line: 733, status: exact}}
  - {id: EV-C-091, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "findOneAcrossCollections", start_line: 943, end_line: 954, observation: "findOneAcrossCollections reads itemOverview, then itemoverview when the first returns nothing.", confidence: high, original_line_range: {start_line: 943, end_line: 954, status: exact}}
  - {id: EV-C-092, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", symbol: "collectionNameCache", start_line: 23, end_line: 32, observation: "ODSRecordService uses meitemDevMongoTemplate and an unbounded instance-local cache of resolved collection-name variants.", confidence: high, original_line_range: {start_line: 23, end_line: 32, status: exact}}
  - {id: EV-C-093, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", symbol: "findMappedOdsDataByUpcAndItemId", start_line: 68, end_line: 104, observation: "findMappedOdsDataByUpcAndItemId creates a new ForkJoinPool (up to 8 threads) per call and runs parallel findOne reads across mapped MEITEM source collections; errors are logged at WARN and partial results returned.", confidence: high, original_line_range: {start_line: 68, end_line: 104, status: exact}}
  - {id: EV-C-094, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", symbol: "findOneInCollection", start_line: 106, end_line: 132, observation: "findOneInCollection tries up to three collection-name variants per collection with findOne(limit 1) and caches the winning name.", confidence: high, original_line_range: {start_line: 106, end_line: 132, status: exact}}
  - {id: EV-C-095, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java", symbol: "meitemDevMongoTemplate", start_line: 48, end_line: 50, observation: "OdsHealthClaimsService is backed by meitemDevMongoTemplate.", confidence: high, original_line_range: {start_line: 48, end_line: 50, status: exact}}
  - {id: EV-C-096, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java", symbol: "findHealthClaims", start_line: 52, end_line: 83, observation: "findHealthClaims runs an aggregation on itemoverview_extended (raw driver collection, allowDiskUse) with $lookup stages; failures return an empty list after a WARN log.", confidence: high, original_line_range: {start_line: 52, end_line: 83, status: exact}}
  - {id: EV-C-097, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", symbol: "getCollectionNames", start_line: 27, end_line: 46, observation: "MeitemDevMetadataController lists MEITEM source collections, returns the database name, and reads the first document of a caller-supplied collection.", confidence: high, original_line_range: {start_line: 27, end_line: 46, status: exact}}
  - {id: EV-C-098, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java", symbol: "meitemGoldenrecordMongoTemplate", start_line: 71, end_line: 73, observation: "KafkaMessageCountService injects meitemGoldenrecordMongoTemplate for enrichment reads.", confidence: high, original_line_range: {start_line: 71, end_line: 73, status: exact}}
  - {id: EV-C-099, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java", symbol: "goldenRecordMongoTemplate.find", start_line: 755, end_line: 761, observation: "Kafka enrichment reads gr_goldenitemrecord by itemId/core.itemId and upc/core.upc sorted by metaData.goldenRecordUpdatedOn; no Mongo write is made from the Kafka path.", confidence: high, original_line_range: {start_line: 755, end_line: 761, status: exact}}
  - {id: EV-C-100, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java", symbol: "goldenItemRecordService", start_line: 39, end_line: 58, observation: "HealthClaimsComparisonService compares golden record and ODS health claims on a fixed 8-thread daemon pool with a 10-minute instance-local result cache.", confidence: high, original_line_range: {start_line: 39, end_line: 58, status: exact}}
  - {id: EV-C-101, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java", symbol: "simsDb2DataSource", start_line: 21, end_line: 35, observation: "simsDb2DataSource is created only when simsdb2.enabled=true (@ConditionalOnProperty): a Spring DriverManagerDataSource (new physical connection per getConnection, no pool) with driver com.ibm.db2.jcc.DB2Driver, URL from simsdb2.url and user/password connection properties; no login, socket or query timeout property is set. A local string that concatenates URL and credentials is built but not used.", confidence: high, original_line_range: {start_line: 21, end_line: 35, status: exact}}
  - {id: EV-C-102, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java", symbol: "simsDb2JdbcTemplate", start_line: 37, end_line: 41, observation: "simsDb2JdbcTemplate is a plain JdbcTemplate over simsDb2DataSource (same condition); no setQueryTimeout, fetch size or max rows is configured.", confidence: high, original_line_range: {start_line: 37, end_line: 41, status: exact}}
  - {id: EV-C-103, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2PropertiesConfig.java", symbol: "simsdb2", start_line: 7, end_line: 14, observation: "SimsDb2PropertiesConfig binds simsdb2.enabled (default false), url, username, password.", confidence: high, original_line_range: {start_line: 7, end_line: 14, status: exact}}
  - {id: EV-C-104, file: "source/src/main/resources/application.yml", symbol: "SIMS_DB2_ENABLED", start_line: 44, end_line: 48, observation: "simsdb2.enabled defaults to false through ${SIMS_DB2_ENABLED:false}; url, username and password default to empty strings.", confidence: high, original_line_range: {start_line: 44, end_line: 48, status: exact}}
  - {id: EV-C-105, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java", symbol: "SQLDAT3.SSITMWDS", start_line: 17, end_line: 53, observation: "The only SQL statement in main code is a read-only WITH ... SELECT over SQLDAT3 tables (SSITMWDS, SSITMCDS, SSITMXRF, ARPMAS, MEPRDCLF) with two date bind parameters.", confidence: high, original_line_range: {start_line: 17, end_line: 53, status: exact}}
  - {id: EV-C-106, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java", symbol: "queryForList", start_line: 55, end_line: 75, observation: "DivisionExpansionService injects simsDb2JdbcTemplate optionally; isAvailable() reports whether the bean exists; findDivisionExpansions throws IllegalStateException when DB2 is disabled, otherwise queryForList(SQL, startDate, endDate) with all rows loaded in memory (no row limit).", confidence: high, original_line_range: {start_line: 55, end_line: 75, status: exact}}
  - {id: EV-C-107, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DivisionExpansionController.java", symbol: "divisionExpansionService", start_line: 20, end_line: 53, observation: "GET /api/v1/division-expansion/status reports availability from bean presence only (no connection probe); GET /api/v1/division-expansion returns 503 when DB2 is disabled and 500 on query errors.", confidence: high, original_line_range: {start_line: 20, end_line: 53, status: exact}}
  - {id: EV-C-108, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java", symbol: "divisionExpansionService.findDivisionExpansions", start_line: 304, end_line: 318, observation: "The new-item summary email report reads MSP and SIMS statistics from MEITEM source Mongo and, when DB2 is available, the division expansion query; a DB2 error is logged at WARN and the report continues without that section.", confidence: high, original_line_range: {start_line: 304, end_line: 318, status: exact}}
  - {id: EV-C-109, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java", symbol: "sendNewItemSummaryReport", start_line: 25, end_line: 45, observation: "POST /new-item-summary/send triggers the report (and therefore the optional DB2 read and an SMTP send).", confidence: high, original_line_range: {start_line: 25, end_line: 45, status: exact}}
  - {id: EV-C-110, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java", symbol: "findSimsNewItemStatsPaged", start_line: 159, end_line: 167, observation: "The SIMS new-item endpoints call ItemOverviewService (MEITEM source Mongo), not the DB2 datasource.", confidence: high, original_line_range: {start_line: 159, end_line: 167, status: exact}}
  - {id: EV-C-111, file: "source/src/main/resources/application-local.yml.example", symbol: "mongodb.net", start_line: 16, end_line: 29, observation: "Example local profile (not loaded by Spring under this file name; application-local.yml is git-ignored) uses urlPrefix mongodb+srv and *.mongodb.net hosts for both databases on two different clusters (meitemgolden-dev-westus and meitem-merch-dev-westus); the file also holds credential values (not reproduced here).", confidence: medium, original_line_range: {start_line: 16, end_line: 29, status: exact}}
  - {id: EV-C-112, file: "source/src/test/resources/application-test.yml", symbol: "mongodb+srv", start_line: 4, end_line: 11, observation: "Test resource uses keys of another application (mongodb.*, memsp-toggles, togglz, mevend context path) that this code does not bind; it holds credential values (not reproduced here).", confidence: high, original_line_range: {start_line: 4, end_line: 11, status: exact}}
  - {id: EV-C-113, file: "source/src/main/resources/META-INF/additional-spring-configuration-metadata.json", symbol: "spring.mongodb.urlPrefix", start_line: 1, end_line: 28, observation: "Additional configuration metadata declares spring.mongodb.* and spring.data.mongodb.database keys that no main code binds.", confidence: high, original_line_range: {start_line: 1, end_line: 28, status: exact}}
  - {id: EV-C-114, file: "source/GOLDEN_RECORD_SETUP.md", symbol: "replicaSet", start_line: 49, end_line: 49, observation: "Documentation connection string (credentials not reproduced here) names an Atlas replica set (atlas-*-shard-0) with authSource=admin and readPreference=primary; documentation only.", confidence: medium, original_line_range: {start_line: 49, end_line: 49, status: exact}}
  - {id: EV-C-115, file: "source/create_test_user.py", symbol: "retryWrites", start_line: 12, end_line: 16, observation: "Utility script (not part of the Spring application) connects to a *.mongodb.net host with retryWrites=true, w=majority and appName meitemgolden.", confidence: medium, original_line_range: {start_line: 12, end_line: 16, status: exact}}
  - {id: EV-C-116, file: "source/.gitignore", symbol: "db2jcc_license_cisuz.jar", start_line: 8, end_line: 8, observation: "source/libs/db2jcc_license_cisuz.jar is kept in the repository; build.gradle does not reference the libs directory (scan).", confidence: high, original_line_range: {start_line: 8, end_line: 8, status: exact}}
  - {id: EV-C-117, file: "source/src/main/resources/application.yml", symbol: "mongo-collection", start_line: 37, end_line: 37, observation: "Key mongo-collection is not read by any main Java code (scan); collection names are literals in code.", confidence: high, original_line_range: {start_line: 37, end_line: 37, status: exact}}
  - {id: EV-C-118, file: "source/README.md", symbol: "jdbc:db2", start_line: 111, end_line: 115, observation: "README documents a DB2 JDBC URL on port 447 with currentSchema sqldat3 and placeholder credentials; documentation only.", confidence: medium, original_line_range: {start_line: 111, end_line: 115, status: exact}}
```

### Evidence Register: Topic D (Kafka)

```yaml
evidence_D:
- id: EV-D-001
  file: source/build.gradle
  symbol: org.springframework.boot
  start_line: 3
  end_line: 4
  provenance: repository
  observation: Spring Boot Gradle plugin 3.4.13 and io.spring.dependency-management 1.1.4 are applied, so the Boot BOM manages library versions that are not pinned directly.
  confidence: high
- id: EV-D-002
  file: source/build.gradle
  symbol: kafka-clients
  start_line: 48
  end_line: 48
  provenance: repository
  observation: The only Kafka library is org.apache.kafka:kafka-clients pinned to 3.7.0 on the implementation configuration. No spring-kafka, kafka-streams, reactor-kafka, or io.confluent artifact is declared (walk basis in the client inventory block).
  confidence: high
- id: EV-D-003
  file: source/src/main/resources/application.yml
  symbol: bootstrap-servers
  start_line: 72
  end_line: 81
  provenance: repository
  observation: kafka.connection.* binds bootstrap-servers to ${KAFKA_BOOTSTRAP_SERVERS} (no default), sasl-mechanism to ${KAFKA_SASL_MECHANISM:SCRAM-SHA-512}, security-protocol to ${KAFKA_SECURITY_PROTOCOL:SASL_SSL}, username and password to ${KAFKA_USERNAME} and ${KAFKA_PASSWORD} (no defaults), and kafka.connection.topic.golden-publish-cdc to ${GOLDEN_PUBLISH_CDC_TOPIC} (no default). One bootstrap value exists; there is no region-keyed or secondary cluster key. The comment states the broker list is injected per environment by the Helm chart.
  confidence: high
- id: EV-D-004
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaConnectionConfig.java
  symbol: KafkaConnectionConfig
  start_line: 18
  end_line: 26
  provenance: repository
  observation: '@ConfigurationProperties(prefix = "kafka.connection") class with fields bootstrapServers, saslMechanism (field default SCRAM-SHA-512), securityProtocol (field default SASL_SSL), username, password. The class has no topic field, so kafka.connection.topic.* is not bound here (it is read separately through @Value). No validation annotations.'
  confidence: high
- id: EV-D-005
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: kafkaAdminClient
  start_line: 34
  end_line: 41
  provenance: repository
  observation: One @Lazy singleton AdminClient @Bean is created with AdminClient.create(props) on first use. The bean method declares no destroyMethod, so Spring default destroy-method inference applies to the public close() of AdminClient when the bean was created.
  confidence: high
- id: EV-D-006
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: buildKafkaProperties
  start_line: 45
  end_line: 61
  provenance: repository
  observation: 'AdminClient properties: bootstrap.servers, security.protocol and sasl.mechanism from KafkaConnectionConfig; sasl.jaas.config built at runtime with ScramLoginModule from the username and password properties (values come from KAFKA_USERNAME and KAFKA_PASSWORD; no literal credential in source); ssl.endpoint.identification.algorithm https; request.timeout.ms 30000; default.api.timeout.ms 30000. client.id, retries, retry/reconnect backoff, and metadata settings are unset (library defaults).'
  confidence: high
- id: EV-D-007
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: WATCH_TOPICS
  start_line: 56
  end_line: 57
  provenance: repository
  observation: The continuously consumed topic set is a compile-time literal list with one entry, MEITEM-GOLDEN-RECORD. No configuration key, environment variable, or region suffix supplies this topic name.
  confidence: high
- id: EV-D-008
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: goldenPublishCdcTopic
  start_line: 61
  end_line: 62
  provenance: repository
  observation: '@Value injects kafka.connection.topic.golden-publish-cdc with no default expression. The YAML value is ${GOLDEN_PUBLISH_CDC_TOPIC} with no default (EV-D-003). This field is used only by the offset-count path (EV-D-028).'
  confidence: high
- id: EV-D-009
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: kafkaAdminClient
  start_line: 64
  end_line: 73
  provenance: repository
  observation: The service receives a @Lazy AdminClient (lazy resolution proxy), the KafkaConnectionConfig, and the meitemGoldenrecordMongoTemplate MongoTemplate by field injection.
  confidence: high
- id: EV-D-010
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: topicTimestamps
  start_line: 77
  end_line: 92
  provenance: repository
  observation: 'All consumption results are held in JVM memory: ConcurrentHashMap of ConcurrentLinkedDeque<Long> timestamps (24h and 7d), a deque of item-summary maps for 7 days, AtomicBoolean caught-up flags per window, AtomicLong last-poll times, and an AtomicBoolean running flag. No collection, cache, or topic persists these values.'
  confidence: high
- id: EV-D-011
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: startContinuousConsumers
  start_line: 94
  end_line: 124
  provenance: repository
  observation: '@PostConstruct clears the in-memory maps and, for each WATCH_TOPICS entry, starts two daemon threads with new Thread(...): kafka-listener-24h-<topic> running runConsumer and kafka-listener-7d-<topic> running runConsumer7d. Start is unconditional: no property, profile, region, role, or leader check gates it. Thread start does not wait for Kafka connectivity.'
  confidence: high
- id: EV-D-012
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: stopConsumers
  start_line: 126
  end_line: 130
  provenance: repository
  observation: '@PreDestroy only sets running=false and logs. It does not call consumer.wakeup(), interrupt the threads, or join them. Loops observe the flag after the current poll(500 ms) returns; a thread inside the 15 s restart sleep is not interrupted. Threads are daemon threads, so they do not block JVM exit.'
  confidence: high
- id: EV-D-013
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: runConsumer
  start_line: 134
  end_line: 154
  provenance: repository
  observation: Each outer-loop iteration constructs a new KafkaConsumer in try-with-resources, resolves partitions through the AdminClient, and calls consumer.assign(...) on all partitions (manual assignment, no subscribe and no group membership). Start offsets come from AdminClient.listOffsets with OffsetSpec.forTimestamp(now minus 24h) and catch-up targets from OffsetSpec.latest(), each bounded by get(30, SECONDS).
  confidence: high
- id: EV-D-014
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: seekToEnd
  start_line: 155
  end_line: 169
  provenance: repository
  observation: Per partition the consumer seeks to the timestamp-derived offset, or seekToEnd when no offset exists for that timestamp. The caught-up flag is reset to false on every (re)start. Committed group offsets are never read.
  confidence: high
- id: EV-D-015
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: hasImageChange
  start_line: 171
  end_line: 195
  provenance: repository
  observation: The 24h thread polls every 500 ms while running is true. For each record whose JSON has metaData.lastUpdatedCategory containing imagesAndRichContent, it appends record.timestamp() to the 24h deque and to the 7d deque and appends an item summary to the 7d item deque. Entries are appended per record; there is no key, offset, or event-identifier check, so a record read twice is counted twice. Old entries are pruned from the front of the deques.
  confidence: high
- id: EV-D-016
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: topicCaughtUp
  start_line: 197
  end_line: 208
  provenance: repository
  observation: Until caught up, each iteration compares consumer.position(tp) (no explicit timeout argument, so default.api.timeout.ms 30000 applies) with the end offsets captured at start; when every partition reaches its target the 24h caught-up flag becomes true. After that, broker unavailability is not detected by this loop because poll returns empty batches.
  confidence: high
- id: EV-D-017
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep
  start_line: 212
  end_line: 222
  provenance: repository
  observation: Any Exception from construction, AdminClient calls, seek, poll, or position is caught, logged at WARN with e.getMessage(), followed by a fixed 15 s sleep and a full restart (new consumer, re-resolved partitions, re-seek to now minus 24h). The deques are not cleared on restart, so records already counted inside the window are appended again. There is no retry cap, exponential backoff, or health signal.
  confidence: high
- id: EV-D-018
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: runConsumer7d
  start_line: 227
  end_line: 259
  provenance: repository
  observation: The 7-day thread repeats the 24h pattern with a separate KafkaConsumer (own random group id), manual assign of all partitions, and seek to the offset for now minus 7 days (seekToEnd when none), using AdminClient listOffsets with 30 s bounds.
  confidence: high
- id: EV-D-019
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: oneDayAgo
  start_line: 262
  end_line: 284
  provenance: repository
  observation: The 7-day thread stores only matching records older than 24h (relative to processing time) into the 7d deques; the 24h thread supplies the recent part. Both threads append to topicTimestamps7d and topicItems7d, so deque order is not strictly by timestamp, and pruning removes only from the front until the first in-window entry.
  confidence: high
- id: EV-D-020
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep
  start_line: 301
  end_line: 311
  provenance: repository
  observation: The 7-day thread has the same catch-all, 15 s fixed sleep, and full restart behavior as the 24h thread, without clearing its deques.
  confidence: high
- id: EV-D-021
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: resolvePartitions
  start_line: 314
  end_line: 324
  provenance: repository
  observation: Partitions come from AdminClient.describeTopics(...).allTopicNames().get(30, SECONDS). A missing topic raises IllegalArgumentException, which the consumer loops treat like any other error (15 s restart).
  confidence: high
- id: EV-D-022
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeCountByTopicLast24Hours
  start_line: 328
  end_line: 358
  provenance: repository
  observation: The 24h count API reads only the in-memory deque of the serving instance (size after front pruning) and reports cacheHit true, cacheFresh equal to the caught-up flag, and refreshInProgress as its negation. It performs no Kafka call.
  confidence: high
- id: EV-D-023
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeCountByTopicLast7Days
  start_line: 360
  end_line: 390
  provenance: repository
  observation: The 7-day count API reads only the in-memory 7d deque of the serving instance and the 7d caught-up flag. It performs no Kafka call.
  confidence: high
- id: EV-D-024
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeItemsLast7Days
  start_line: 392
  end_line: 431
  provenance: repository
  observation: The 7-day items API copies matching in-memory item summaries with a non-blank upc, sorts and pages them, then calls enrichItemsWithGoldenDb for the page (Mongo read, EV-D-030). It performs no Kafka call.
  confidence: high
- id: EV-D-025
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: findItemMessagesFromKafkaLast7Days
  start_line: 451
  end_line: 473
  provenance: repository
  observation: On demand (HTTP debug request), a new KafkaConsumer is constructed per request on the request thread, assigned all partitions of each WATCH_TOPICS topic, positioned with offsetsForTimes(now minus 7 days, 30 s) or seekToEnd, and endOffsets(30 s) is captured. The consumer is closed by try-with-resources.
  confidence: high
- id: EV-D-026
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: idlePolls
  start_line: 475
  end_line: 505
  provenance: repository
  observation: The debug scan polls in 500 ms steps, matches records by raw substring payload.contains(itemId), and returns topic, partition, offset, Kafka timestamp, and raw payload. It stops at the limit, when every partition reaches the captured end offsets, or after 20 consecutive empty polls. The scan reads up to 7 days of the topic per request; no concurrency guard limits parallel requests.
  confidence: high
- id: EV-D-027
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getMessageCount
  start_line: 521
  end_line: 524
  provenance: repository
  observation: getMessageCount(topic, hours) delegates to the offset-range count. No caller of this overload was found in main code (the controller calls getMessageCountForTimeRange).
  confidence: high
- id: EV-D-028
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getMessageCountForTimeRange
  start_line: 530
  end_line: 566
  provenance: repository
  observation: 'Offset-based count for any topic name: the literal MEITEM-goldenpublish-cdc is replaced by the configured GOLDEN_PUBLISH_CDC_TOPIC value; other names pass through unchanged. It runs describeTopics plus two listOffsets calls, each bounded by get(30, SECONDS), on the calling HTTP thread, and sums end minus start offsets per partition. No record payload is read.'
  confidence: high
- id: EV-D-029
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: buildConsumerProps
  start_line: 570
  end_line: 594
  provenance: repository
  observation: 'Consumer properties: group.id "image-change-live-" plus UUID.randomUUID() (new value per consumer construction), enable.auto.commit false, auto.offset.reset none, max.poll.records 5000, fetch.max.bytes 52428800, max.partition.fetch.bytes 10485760, fetch.min.bytes 1, fetch.max.wait.ms 500, request.timeout.ms 30000, default.api.timeout.ms 30000, session.timeout.ms 30000, heartbeat.interval.ms 10000, max.poll.interval.ms 300000, String key and value deserializers, security.protocol and sasl.mechanism from KafkaConnectionConfig, sasl.jaas.config built at runtime from username and password properties. client.id, ssl.endpoint.identification.algorithm, isolation.level, and backoff keys are unset.'
  confidence: high
- id: EV-D-030
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: goldenRecordMongoTemplate.find
  start_line: 755
  end_line: 763
  provenance: repository
  observation: Item enrichment issues a read-only MongoTemplate.find on gr_goldenitemrecord for the itemIds and upcs of one HTTP page. It runs on the HTTP request path, not inside the consumer loops. The enclosing method catches Exception and logs a WARN, leaving the items unenriched. No insert, update, upsert, or delete is issued from KafkaMessageCountService.
  confidence: high
- id: EV-D-031
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: hasImageChange
  start_line: 603
  end_line: 621
  provenance: repository
  observation: Payload match parses JSON with Jackson; for MEITEM-GOLDEN-RECORD it checks metaData.lastUpdatedCategory for imagesAndRichContent. Any parse exception returns false, so malformed or non-JSON records are skipped without logging, retry, or quarantine and do not stop the poll loop. The MEITEM-GOLDEN-RECORD-CHANGE-EVENT branch is unreachable from the consumers because WATCH_TOPICS holds only MEITEM-GOLDEN-RECORD.
  confidence: high
- id: EV-D-032
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: extractItemSummary
  start_line: 623
  end_line: 650
  provenance: repository
  observation: Item summaries keep upc, itemId, lastUpdatedCategory, derived status, derived event time, metaData.goldenRecordUpdatedOn, Kafka message timestamp, and topic. No eventId, originRegion, causationId, or other header value is read; ConsumerRecord.headers() is not called anywhere in main code.
  confidence: high
- id: EV-D-033
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: topicLastPollMs
  start_line: 174
  end_line: 174
  provenance: repository
  observation: The 24h loop records the last poll time per topic. A whole-file token count shows topicLastPollMs is only declared, cleared, initialized, and set; no method reads its value (no exposure through HTTP, health, or metrics).
  confidence: high
- id: EV-D-034
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController
  start_line: 27
  end_line: 37
  provenance: repository
  observation: KafkaController is a @RestController under /api/v1/kafka (servlet context path /msp-golden-record) that delegates to KafkaMessageCountService. It holds no lock, rate limit, or concurrency guard.
  confidence: high
- id: EV-D-035
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getMessageCount
  start_line: 39
  end_line: 80
  provenance: repository
  observation: GET /api/v1/kafka/message-count?topic=... computes the 06:00 to 17:00 America/Los_Angeles window for today and calls the offset-range count with the caller-supplied topic name (no allow-list). IllegalArgumentException maps to 404; any other exception maps to 500 with the exception message in the body.
  confidence: high
- id: EV-D-036
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getImageChangeCount24Hours
  start_line: 82
  end_line: 112
  provenance: repository
  observation: GET /api/v1/kafka/image-change-count-24h returns the in-memory 24h count for MEITEM-GOLDEN-RECORD with cacheFresh and refreshInProgress copied from the service. No Kafka call is made on this request.
  confidence: high
- id: EV-D-037
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getImageChangeCount7Days
  start_line: 114
  end_line: 144
  provenance: repository
  observation: GET /api/v1/kafka/image-change-count-7d returns the in-memory 7-day count for MEITEM-GOLDEN-RECORD. No Kafka call is made on this request.
  confidence: high
- id: EV-D-038
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getImageChangeItems7Days
  start_line: 146
  end_line: 186
  provenance: repository
  observation: GET /api/v1/kafka/image-change-items-7d?page&size returns paged in-memory item summaries enriched from Golden Record MongoDB. size has a lower bound check only (no upper bound).
  confidence: high
- id: EV-D-039
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getDebugImageChangeItemMessages
  start_line: 188
  end_line: 222
  provenance: repository
  observation: GET /api/v1/kafka/debug/image-change-item-messages?itemId&limit&imageChangeOnly clamps limit to 1..20 and runs the per-request 7-day Kafka scan (EV-D-025, EV-D-026) on the request thread; raw payloads are returned in the response.
  confidence: high
- id: EV-D-040
  file: source/src/test/resources/application-test.yml
  symbol: kafka
  start_line: 81
  end_line: 100
  provenance: repository
  observation: Test configuration defines kafka.producer.bootstrap-servers, kafka.backoff.*, kafka.group.id, kafka.max.poll.*, kafka.session.timeout, kafka.heartbeat.interval, kafka.request.timeout, and kafka.factory.concurrancy. Main code binds only kafka.connection.* and kafka.connection.topic.golden-publish-cdc, so none of these test keys are read. The repository has no src/test/java files.
  confidence: high
- id: EV-D-041
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: buildUri
  start_line: 65
  end_line: 82
  provenance: repository
  observation: The publish proxy forwards caller-selected kafkaTopicName values as query parameters on POST /v5/publishGoldenRecord to the remote GoldenRecord service. The application itself does not produce to Kafka; any publication happens in the remote service. No request or operation identifier is added to the URI.
  confidence: high
- id: EV-D-042
  file: source/README.md
  symbol: /api/v1/kafka/status
  start_line: 243
  end_line: 248
  provenance: repository
  observation: README lists GET /api/v1/kafka/status (Kafka connection status). No such mapping exists in KafkaController or elsewhere in main code; the README entry is documentation only.
  confidence: high
- id: EV-D-043
  file: source/src/main/resources/templates/golden-record-view.ftlh
  symbol: fetchTopicStats
  start_line: 9670
  end_line: 9673
  provenance: repository
  observation: 'Presence only (frontend_application domain disabled): the server-rendered dashboard calls message-count for MEITEM-goldenpublish-cdc, MEITEM-GOLDEN-RECORD-CHANGE-EVENT, and MEITEM-GOLDEN-RECORD.'
  confidence: high
- id: EV-D-044
  file: source/src/main/resources/templates/golden-record-view.ftlh
  symbol: setTimeout
  start_line: 7342
  end_line: 7346
  provenance: repository
  observation: 'Presence only (frontend_application domain disabled): while refreshInProgress is true the dashboard re-requests the 24h count every 8 s.'
  confidence: high
- id: EV-D-045
  file: application-context/application-architecture-context.yml
  symbol: MEITEM-GOLDEN-RECORD
  start_line: 19
  end_line: 30
  provenance: approved_application_context
  observation: Approved context states that the application consumes MEITEM-GOLDEN-RECORD over SASL_SSL to report publish statistics, does not produce Kafka messages, and that repository evidence does not establish deployed topology or the Kafka hosting provider.
  confidence: high
- id: EV-D-046
  file: application-context/application-architecture-context.yml
  symbol: KAFKA-SCENARIO-006
  start_line: 137
  end_line: 150
  provenance: approved_application_context
  observation: 'Approved Kafka operating model: expected rule KAFKA-SCENARIO-006; source active_standby with single_active processing; target independent_regional_active_active with multi_active processing; both use independent regional clusters, stretched_cluster false, cluster_per_region true.'
  confidence: high
- id: EV-D-047
  file: application-context/application-architecture-context.yml
  symbol: confluent-kafka
  start_line: 161
  end_line: 166
  provenance: approved_application_context
  observation: 'Approved shared-service operating model for confluent-kafka: source active_standby (current), target active_active (approved_target), scenario paths bound to kafka_operating_model.'
  confidence: high
- id: EV-D-048
  file: application-context/application-architecture-context.yml
  symbol: offset_recovery_reference
  start_line: 180
  end_line: 201
  provenance: approved_application_context
  observation: 'Approved target connectivity: independent regional clusters, local_region_affinity_required true, topic mirroring required (cluster_linking or approved replication platform) for business and compacted topics, offset translation required, references to Kafka-design.md#contract for ownership, direction, loop prevention, and offset recovery.'
  confidence: high
- id: EV-D-049
  file: application-context/application-architecture-context.yml
  symbol: confluent-kafka
  start_line: 216
  end_line: 223
  provenance: approved_application_context
  observation: confluent-kafka assessment_scope in_scope; the rationale names KafkaMessageCountService continuous consumers on MEITEM-GOLDEN-RECORD and the KafkaAdminConfig AdminClient over SASL_SSL, no production, and an unestablished hosting provider.
  confidence: high
- id: EV-D-050
  file: application-context/application-architecture-context.yml
  symbol: external_side_effects
  start_line: 312
  end_line: 314
  provenance: approved_application_context
  observation: Approved context declares external_side_effects present unknown with an empty type list.
  confidence: high
- id: EV-D-051
  file: application-context/designs/Kafka-design.md
  symbol: Consumers
  start_line: 19
  end_line: 28
  provenance: approved_application_context
  observation: 'Approved Kafka design (ADR-KAFKA-001 v2.1.0) contract rows: applications connect only to their own region cluster; one writable origin topic per region named <logical topic>-<region>; read-only mirrors; consumers subscribe to both origin topics on the local cluster; eventId and originRegion headers set once by producers; no republish of received events; ordering only per key within one origin-topic partition; offsets not equivalent across clusters.'
  confidence: high
- id: EV-D-052
  file: application-context/designs/Kafka-design.md
  symbol: Consumer topic settings bind both origin topics
  start_line: 30
  end_line: 40
  provenance: approved_application_context
  observation: 'Applying rules: every consumed topic is a logical topic under the contract; each region points bootstrap at its local cluster; consumer topic settings bind both origin topics; external producer header conformance is external evidence; exceptions need an approved addendum.'
  confidence: high
- id: EV-D-053
  file: application-context/designs/Processing-design.md
  symbol: changes authoritative state
  start_line: 36
  end_line: 36
  provenance: approved_application_context
  observation: Processing design (ADR-PROCESSING-001 v2.1.0) applies its receipt, transaction, and offset-completion rules to Kafka listeners or receivers that change authoritative state.
  confidence: high
- id: EV-D-054
  file: grounding/registry/dependency-standard-registry.yml
  symbol: confluent-kafka
  start_line: 221
  end_line: 234
  provenance: governance_policy
  observation: 'Registry activation for confluent-kafka: inventory_dependencies confluent-kafka or spring-kafka; repository_patterns KafkaTemplate, KafkaListener, spring.kafka.bootstrap-servers, schema.registry.url. None of the four literal patterns occurs in source (walk basis in the registry activation block); production Kafka use is through raw kafka-clients KafkaConsumer and AdminClient.'
  confidence: high
- id: EV-D-055
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: stateless_consumer
  start_line: 268
  end_line: 276
  provenance: governance_policy
  observation: The policy lists processing_model values stateless_producer, stateless_consumer, stream_transformer, topic_bridge, external_side_effect_processor, stateful_stream_processor, mixed, unknown. The policy provides value labels only, with no definition text per value.
  confidence: high
- id: EV-D-056
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-006
  start_line: 328
  end_line: 347
  provenance: governance_policy
  observation: 'Rule 006 predicates: authoritative_state mongodb, Atlas global_cluster target, mongodb and confluent-kafka target active_active, no authoritative Azure SQL, Atlas contract validation consistent; expected target independent_regional_active_active, multi_active, independent clusters, topic mirroring required; repository-only inference not allowed.'
  confidence: high
```

### Evidence Register: Topic E (HTTP, SMTP and Tests)

```yaml
evidence_E:
- id: EV-E-001
  file: source/src/main/resources/application.yml
  symbol: server.servlet.context-path
  start_line: 1
  end_line: 4
  observation: 'Embedded server block: context path /msp-golden-record and port 8080. No server.tomcat.*, server.shutdown, max-http-header-size, multipart, or spring.mvc.async keys exist in repository configuration
    (whole-source scan).'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 4
    status: exact
- id: EV-E-002
  file: source/src/main/resources/application.yml
  symbol: spring.session
  start_line: 10
  end_line: 14
  observation: HTTP sessions are configured for MongoDB storage (store-type mongodb, collection user_sessions) with a 30 minute timeout.
  confidence: high
  original_line_range:
    start_line: 10
    end_line: 14
    status: exact
- id: EV-E-003
  file: source/src/main/resources/application.yml
  symbol: spring.security.user
  start_line: 15
  end_line: 18
  observation: Property-defined Spring Security user from SPRING_SECURITY_USER_NAME and SPRING_SECURITY_USER_PASSWORD; both placeholders carry repository default literals (values not quoted).
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 18
    status: exact
  redaction: default literal credential on the password line; value not reproduced
- id: EV-E-004
  file: source/src/main/resources/application.yml
  symbol: spring.mail
  start_line: 19
  end_line: 28
  observation: 'SMTP settings: host MAIL_SMTP_HOST (default corporate mail-router hostname), port MAIL_SMTP_PORT (default 25), username MAIL_SMTP_USERNAME (default literal address, not quoted), password
    MAIL_SMTP_PASSWORD (empty default), mail.smtp.auth MAIL_SMTP_AUTH (default false), starttls MAIL_SMTP_STARTTLS (default false), mail.smtp.connectiontimeout 5000 and mail.smtp.timeout 5000 set explicitly.
    mail.smtp.writetimeout is not set.'
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 28
    status: exact
  redaction: default sender-address literal on the username line; value not reproduced
- id: EV-E-005
  file: source/src/main/resources/application.yml
  symbol: report.email
  start_line: 39
  end_line: 42
  observation: report.email.from (REPORT_EMAIL_FROM) and report.email.enabled (REPORT_EMAIL_ENABLED, default true). A whole-source scan finds no reader of report.email.enabled; only report.email.from is
    read (EmailReportService @Value).
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 42
    status: exact
  redaction: default sender-address literal; value not reproduced
- id: EV-E-006
  file: source/src/main/resources/application.yml
  symbol: goldenrecord.publish
  start_line: 58
  end_line: 64
  observation: Remote GoldenRecord service base URL GOLDENRECORD_PUBLISH_BASE_URL with a repository default that names a development westus AKS host, and context path GOLDENRECORD_PUBLISH_CONTEXT_PATH with
    a default path. No timeout, retry, or region keys accompany it.
  confidence: high
  original_line_range:
    start_line: 58
    end_line: 64
    status: exact
- id: EV-E-007
  file: source/src/main/resources/application.yml
  symbol: eg.auth
  start_line: 66
  end_line: 70
  observation: 'Legacy EG OAuth token settings: EG_TOKEN_GENERATION_URL, EG_TOKEN_CLIENT_ID, EG_TOKEN_CLIENT_SECRET, each with an empty default.'
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 70
    status: exact
- id: EV-E-008
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/GoldenRecordPublishConfig.java
  symbol: GoldenRecordPublishConfig.getPublishEndpoint
  start_line: 7
  end_line: 27
  observation: '@ConfigurationProperties(prefix goldenrecord.publish) builds two endpoints by string concatenation: baseUrl + contextPath + /v5/publishGoldenRecord and baseUrl + contextPath + /v1/enrichedAttributes/from-Legacy-EG.
    One base URL serves both outbound paths.'
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 27
    status: exact
- id: EV-E-009
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/LegacyEgAuthConfig.java
  symbol: LegacyEgAuthConfig
  start_line: 7
  end_line: 20
  observation: '@ConfigurationProperties(prefix eg.auth) with token URL, client ID, and client secret fields; no timeout or retry fields.'
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 20
    status: exact
- id: EV-E-010
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: PublishGoldenRecordService.<init>
  start_line: 30
  end_line: 34
  observation: RestClient constructed per service with the static RestClient.builder().build(); no requestFactory, timeout, interceptor, or default header is configured, and the Spring Boot RestClient.Builder
    bean is not used.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 34
    status: exact
- id: EV-E-011
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: PublishGoldenRecordService.publish
  start_line: 42
  end_line: 61
  observation: Synchronous POST to the publish endpoint with no request body (all inputs in the query string), retrieve().body(); any exception is logged and rethrown. No retry, idempotency key, request-ID
    header, or timeout override.
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 61
    status: exact
- id: EV-E-012
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: PublishGoldenRecordService.buildUri
  start_line: 65
  end_line: 82
  observation: Query string carries groupCodes, kafkaTopicName, category, upcs (repeated params), startDate and endDate; UriComponentsBuilder.fromHttpUrl(publishConfig.getPublishEndpoint()).
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 82
    status: exact
- id: EV-E-013
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: LegacyEgOAuthTokenService.<init>
  start_line: 25
  end_line: 36
  observation: Token cache held in two volatile fields (cachedAccessToken, cachedExpiresAt) per instance with a 2 minute expiry buffer; RestClient built with RestClient.builder().build() and no request
    factory.
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 36
    status: exact
- id: EV-E-014
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: LegacyEgOAuthTokenService.resolveDynamicBearerToken
  start_line: 42
  end_line: 76
  observation: 'synchronized method: cache check and token fetch both run under the instance lock, so concurrent callers wait for an in-flight token request. client_credentials form POST to EG_TOKEN_GENERATION_URL;
    null or blank access_token raises IllegalStateException. Logs the token URL and client ID, not the secret.'
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 76
    status: exact
- id: EV-E-015
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: LegacyEgOAuthTokenService.validateDynamicTokenConfig
  start_line: 78
  end_line: 85
  observation: Missing token URL, client ID, or secret raises IllegalStateException at call time (not at startup).
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 85
    status: exact
- id: EV-E-016
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: LegacyEgOAuthTokenService.resolveExpiry
  start_line: 87
  end_line: 105
  observation: Token expiry from expires_on (epoch seconds), else expires_in, else a fixed 55 minute fallback. No path clears the cache on a downstream 401.
  confidence: high
  original_line_range:
    start_line: 87
    end_line: 105
    status: exact
- id: EV-E-017
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java
  symbol: LegacyEgEnrichedAttributesService.loadFromLegacyEg
  start_line: 24
  end_line: 43
  observation: Own RestClient (static builder, no request factory). Resolves a bearer token, then POSTs the JSON request to the enriched-attributes endpoint and returns toEntity(String); no try/catch, retry,
    idempotency key, or 401 re-token path.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 43
    status: exact
- id: EV-E-018
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: EmailReportService.<init>
  start_line: 23
  end_line: 39
  observation: JavaMailSender (Spring Boot auto-configured from spring.mail.*) injected by constructor; sender address from report.email.from with a default literal (not quoted).
  confidence: high
  original_line_range:
    start_line: 23
    end_line: 39
    status: exact
  redaction: default sender-address literal; value not reproduced
- id: EV-E-019
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: EmailReportService.sendHealthClaimsCsvReport
  start_line: 75
  end_line: 89
  observation: 'Health-claims email export: count query first; zero UPCs raises IllegalStateException; chunk size defaults to 10000 UPCs.'
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 89
    status: exact
- id: EV-E-020
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: EmailReportService.sendHealthClaimsCsvReport
  start_line: 100
  end_line: 141
  observation: 'Loop on the request thread: per chunk a cursor read from Mongo, CSV build, MimeMessage with attachment, and a synchronous mailSender.send; stops on hasMore false, null cursor, or 1000 parts.
    Messages already sent remain sent if a later chunk fails; no dedupe or resume token.'
  confidence: high
  original_line_range:
    start_line: 100
    end_line: 141
    status: exact
- id: EV-E-021
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: EmailReportService.sendNewItemSummaryReport
  start_line: 304
  end_line: 334
  observation: 'New item summary email: Mongo item-overview reads, optional SIMS DB2 query (failure logged and skipped), HTML build, one synchronous mailSender.send to the request-supplied recipient list.
    A literal filter address appears in the first service call (not quoted).'
  confidence: high
  original_line_range:
    start_line: 304
    end_line: 334
    status: exact
  redaction: literal filter address argument; value not reproduced
- id: EV-E-022
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java
  symbol: SecurityConfig.securityFilterChain
  start_line: 15
  end_line: 41
  observation: 'Filter chain: SessionAuthenticationFilter before UsernamePasswordAuthenticationFilter; /item-view and /item-view/** authenticated; /auth/**, /api/**, /management/**, /test and anyRequest
    permitAll; unauthenticated entry point redirects to the absolute path /msp-golden-record/auth/login; CSRF disabled. No formLogin, httpBasic, oauth2, or forwarded-header configuration.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 41
    status: exact
- id: EV-E-023
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationFilter.java
  symbol: SessionAuthenticationFilter.doFilterInternal
  start_line: 21
  end_line: 49
  observation: 'Runs on every request: request.getSession(false) and, when a session holds a UserProfile under "user", sets a SessionAuthenticationToken with no authorities. Session lookup goes to the configured
    session repository (MongoDB per EV-E-002).'
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 49
    status: exact
- id: EV-E-024
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  symbol: UserAuthenticationService.<init>
  start_line: 22
  end_line: 25
  observation: Uses the golden record MongoTemplate (meitemGoldenrecordMongoTemplate) and a BCryptPasswordEncoder with default strength.
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 25
    status: exact
- id: EV-E-025
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  symbol: UserAuthenticationService.authenticate
  start_line: 27
  end_line: 62
  observation: findOne on userprofiles by username; on success with a legacy plain-text stored password, re-encodes with BCrypt and saves the profile (write during login). Every exception is caught and
    logged and returns Optional.empty(), so a Mongo error presents as a failed login.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 62
    status: exact
- id: EV-E-026
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  symbol: UserAuthenticationService.registerUser
  start_line: 75
  end_line: 122
  observation: 'Signup: exists() checks on username and email, then save() to userprofiles (check-then-write, two reads and one write, no transaction). Errors are caught and returned as a generic message.'
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 122
    status: exact
- id: EV-E-027
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  symbol: UserAuthenticationService.passwordMatches
  start_line: 136
  end_line: 148
  observation: BCrypt comparison for $2a/$2b/$2y hashes; otherwise plain-text equality (legacy fallback).
  confidence: high
  original_line_range:
    start_line: 136
    end_line: 148
    status: exact
- id: EV-E-028
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java
  symbol: UserProfile
  start_line: 8
  end_line: 20
  observation: UserProfile is Serializable (serialVersionUID 1) and is stored whole in the HTTP session attribute "user", including the password field; no @Indexed or unique annotation on username or email
    (no index annotations or index creation calls exist in main source).
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 20
    status: exact
- id: EV-E-029
  file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  symbol: MeitemGoldenRecStatsApplication
  start_line: 22
  end_line: 34
  observation: '@EnableCaching with no CacheManager bean or spring.cache keys in source: the cache is the framework default in-process cache, per instance, with no TTL or size bound observed. Mongo and
    DataSource auto-configuration are excluded.'
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 34
    status: exact
- id: EV-E-030
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: GoldenItemRecordService.saveRecord
  start_line: 114
  end_line: 117
  observation: 'repository.save(record): insert when id is absent, full replacement when id is present; no version field check.'
  confidence: high
  original_line_range:
    start_line: 114
    end_line: 117
    status: exact
- id: EV-E-031
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: GoldenItemRecordService.updateRecordAttributeByUpc
  start_line: 190
  end_line: 221
  observation: Read latest record by UPC, then updateFirst $set on its _id (adds the path when absent); success is matchedCount > 0, so a repeated identical update succeeds again.
  confidence: high
  original_line_range:
    start_line: 190
    end_line: 221
    status: exact
- id: EV-E-032
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: GoldenItemRecordService.recordAuditEntry
  start_line: 223
  end_line: 251
  observation: Audit insertOne into gr_stats_audit after the update, in a separate non-transactional write; failures are logged at WARN and swallowed. A repeated request writes another audit document.
  confidence: high
  original_line_range:
    start_line: 223
    end_line: 251
    status: exact
- id: EV-E-033
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: GoldenItemRecordService.deleteRecord
  start_line: 1179
  end_line: 1187
  observation: existsById then deleteById; a second delete returns false (handler maps it to 404).
  confidence: high
  original_line_range:
    start_line: 1179
    end_line: 1187
    status: exact
- id: EV-E-034
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.updateOdsData
  start_line: 233
  end_line: 275
  observation: 'ODS update: $set of request fields with updateFirst on the MEITEM source database collection named by the caller; success needs modifiedCount > 0, so a repeated identical request returns
    500 "Failed to update document"; per-field audit inserts follow; catch(Exception) returns 500 with the message.'
  confidence: high
  original_line_range:
    start_line: 233
    end_line: 275
    status: exact
- id: EV-E-035
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.recordOdsAuditEntry
  start_line: 313
  end_line: 335
  observation: Audit insertOne into ods_stats_audit on the golden record database (a different database from the updated document); errors logged and swallowed.
  confidence: high
  original_line_range:
    start_line: 313
    end_line: 335
    status: exact
- id: EV-E-036
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: ODSRecordService.findMappedOdsDataByUpcAndItemId
  start_line: 68
  end_line: 95
  observation: ODS data is read from MongoDB collections in the MEITEM source database (meitemDevMongoTemplate), not over HTTP. Each call creates a new ForkJoinPool (up to 8 threads), runs a parallelStream
    of per-collection findOne, waits with an unbounded get(), and shuts the pool down.
  confidence: high
  original_line_range:
    start_line: 68
    end_line: 95
    status: exact
- id: EV-E-037
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java
  symbol: DivisionExpansionService.findDivisionExpansions
  start_line: 55
  end_line: 68
  observation: Optional SIMS DB2 JdbcTemplate; absent bean raises IllegalStateException (handlers map to 503); queryForList runs on the request thread with no query timeout set in this method.
  confidence: high
  original_line_range:
    start_line: 55
    end_line: 68
    status: exact
- id: EV-E-038
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: KafkaMessageCountService.getMessageCountForTimeRange
  start_line: 530
  end_line: 554
  observation: 'Kafka message-count endpoint path: AdminClient describeTopics and listOffsets on the request thread, each bounded by get(30, SECONDS).'
  confidence: high
  original_line_range:
    start_line: 530
    end_line: 554
    status: exact
- id: EV-E-039
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: KafkaMessageCountService.findItemMessagesFromKafkaLast7Days
  start_line: 451
  end_line: 458
  observation: 'Debug endpoint path: a new KafkaConsumer is created per HTTP request (try-with-resources) and polls the topic on the request thread.'
  confidence: high
  original_line_range:
    start_line: 451
    end_line: 458
    status: exact
- id: EV-E-040
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/OpenApiConfig.java
  symbol: OpenApiConfig.customOpenAPI
  start_line: 18
  end_line: 42
  observation: OpenAPI document metadata lists three server URLs (local, an api.dev host, an api.prod host) under the /msp-golden-record path. These are documentation strings only; no code routes through
    them.
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 42
    status: exact
- id: EV-E-041
  file: source/build.gradle
  symbol: dependencies
  start_line: 45
  end_line: 53
  observation: spring-boot-starter-mail and spring-boot-starter-web are declared; no spring-retry, resilience4j, httpclient5, jetty-client, okhttp, or openfeign declaration exists in build.gradle.
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 53
    status: exact
- id: EV-E-042
  file: source/build.gradle
  symbol: dependencies
  start_line: 73
  end_line: 74
  observation: microsoft-graph 5.+ and azure-identity 1.+ are declared with dynamic versions; no GraphServiceClient, credential, or com.azure usage exists in Java source (scan). azure-identity transitively
    brings reactor-netty-http (cached POM chain), which affects RestClient request-factory selection.
  confidence: high
  original_line_range:
    start_line: 73
    end_line: 74
    status: exact
- id: EV-E-043
  file: source/build.gradle
  symbol: dependencies (test)
  start_line: 76
  end_line: 83
  observation: 'Test dependencies: embedded Mongo (flapdoodle 4.21.0), spring-boot-starter-test, JUnit Jupiter api and engine, spring-security-test, mockito-inline 2.13.0 and 3.12.4 (two versions), JUnit
    4.12. No WireMock, MockWebServer, GreenMail, Testcontainers, or Toxiproxy.'
  confidence: high
  original_line_range:
    start_line: 76
    end_line: 83
    status: exact
- id: EV-E-044
  file: source/build.gradle
  symbol: jacocoTestReport
  start_line: 86
  end_line: 102
  observation: JaCoCo report excludes all classes under com/albertsons/meitem/goldenrecord/** from coverage.
  confidence: high
  original_line_range:
    start_line: 86
    end_line: 102
    status: exact
- id: EV-E-045
  file: source/build.gradle
  symbol: sonarqube
  start_line: 108
  end_line: 120
  observation: Sonar excludes all **/*.java from analysis and test analysis and excludes the goldenrecord package from coverage.
  confidence: high
  original_line_range:
    start_line: 108
    end_line: 120
    status: exact
- id: EV-E-046
  file: source/build.gradle
  symbol: test
  start_line: 122
  end_line: 124
  observation: Gradle test task uses the JUnit Platform; no test filtering, retries, or timeouts configured.
  confidence: high
  original_line_range:
    start_line: 122
    end_line: 124
    status: exact
- id: EV-E-047
  file: source/src/test/resources/application-test.yml
  symbol: application-test.yml mongodb
  start_line: 1
  end_line: 11
  observation: 'Test resource keys: logging.level.root, mongodb.urlPrefix/name/host/username/password, mongo-collection. Values are literals, including a credential on the password line (not reproduced).
    These keys do not match the production prefixes meitemgoldenrecord.mongodb and meitemdev.mongodb.'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 11
    status: exact
  redaction: literal credential on the mongodb.password line; value not reproduced
- id: EV-E-048
  file: source/src/test/resources/application-test.yml
  symbol: application-test.yml partner and blob keys
  start_line: 66
  end_line: 79
  observation: Test resource keys partner-domain-service-host, ENV_PROFILES_ACTIVE, subscription-key.authorized-users, userReportAzureBlobConnectionString, userReportAzureBlobContainerName, userReportAzureBlobFolderName,
    sasToken, user.report.cron, user.report.minutesToBackTrace. None is read by production code (scan); connection-string and token lines hold literal values (not reproduced).
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 79
    status: exact
  redaction: literal connection string and token values; not reproduced
- id: EV-E-049
  file: source/src/test/resources/application-test.yml
  symbol: application-test.yml kafka
  start_line: 81
  end_line: 110
  observation: Test resource kafka.* keys (producer bootstrap, backoff, group, poll, session, heartbeat, request timeout, consumer username/password, security protocol/mechanism) do not match the production
    kafka.connection.* prefix; the consumer password line holds a literal (not reproduced).
  confidence: high
  original_line_range:
    start_line: 81
    end_line: 110
    status: exact
  redaction: literal credential on the kafka.consumer.password line; value not reproduced
- id: EV-E-050
  file: source/src/test/resources/application-test.yml
  symbol: application-test.yml app and embedded mongo
  start_line: 112
  end_line: 122
  observation: Test resource keys app.msp-userprofile.* and de.flapdoodle.mongodb.embedded.version. No spring.mail, goldenrecord.publish, or eg.auth key exists in the test resource.
  confidence: high
  original_line_range:
    start_line: 112
    end_line: 122
    status: exact
- id: EV-E-051
  file: source/create_test_user.py
  symbol: create_test_user.py constants
  start_line: 10
  end_line: 16
  observation: Standalone Python helper (not part of the Gradle build) with hard-coded MongoDB user, password, host, and database literals assembled into a mongodb+srv URI (values not reproduced).
  confidence: high
  original_line_range:
    start_line: 10
    end_line: 16
    status: exact
  redaction: hard-coded MongoDB credentials and host; values not reproduced
- id: EV-E-052
  file: source/create_test_user.py
  symbol: create_test_user
  start_line: 18
  end_line: 69
  observation: The helper inserts test user documents into userprofiles with plain-text passwords, which the application accepts through the legacy plain-text fallback (EV-E-027).
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 69
    status: exact
  redaction: test user passwords; values not reproduced
- id: EV-E-053
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/TestController.java
  symbol: TestController.test
  start_line: 6
  end_line: 13
  observation: Production class TestController (not a test) maps GET /test returning a fixed string; SecurityConfig permits /test explicitly.
  confidence: high
  original_line_range:
    start_line: 6
    end_line: 13
    status: exact
- id: EV-E-054
  file: source/.github/workflows/build-on-commit.yml
  symbol: on.push.paths
  start_line: 13
  end_line: 13
  observation: 'Disabled-domain CI workflow (presence only): a path filter entry names apim/**. No apim directory exists under source/ (os.walk).'
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 13
    status: exact
- id: EV-E-055
  file: application-context/application-architecture-context.yml
  symbol: architecture_context.metadata.description
  start_line: 19
  end_line: 30
  observation: 'Approved context (not repository evidence): proxies publish requests to the remote GoldenRecord publish API, optionally queries IBM DB2 (SIMS), and sends email reports over SMTP.'
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 30
    status: exact
  evidence_origin: approved_application_architecture_context
- id: EV-E-056
  file: application-context/application-architecture-context.yml
  symbol: architecture_context.external_side_effects
  start_line: 312
  end_line: 314
  observation: 'Approved context (not repository evidence): external_side_effects present unknown, types empty.'
  confidence: high
  original_line_range:
    start_line: 312
    end_line: 314
    status: exact
  evidence_origin: approved_application_architecture_context
- id: EV-E-057
  file: application-context/application-architecture-context.yml
  symbol: architecture_context.shared_service_assessment_scope.services.apim
  start_line: 230
  end_line: 237
  observation: 'Approved context (not repository evidence): apim and appgateway-glb assessment_scope out_of_scope with rationale "No production client, configuration, or deployment evidence found in repository
    source."'
  confidence: high
  original_line_range:
    start_line: 230
    end_line: 237
    status: exact
  evidence_origin: approved_application_architecture_context
- id: EV-E-058
  file: application-context/application-architecture-context.yml
  symbol: architecture_context.platform_capability_expectations
  start_line: 305
  end_line: 310
  observation: 'Approved context (not repository evidence): apim not_expected and appgateway-glb not_expected in platform capability expectations.'
  confidence: high
  original_line_range:
    start_line: 305
    end_line: 310
    status: exact
  evidence_origin: approved_application_architecture_context
- id: EV-E-101
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: AuthenticationController.showLoginPage
  start_line: 27
  end_line: 34
  observation: GET /auth/login handled by AuthenticationController.showLoginPage; read-only
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 34
    status: exact
- id: EV-E-102
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: AuthenticationController.handleLogin
  start_line: 36
  end_line: 65
  observation: 'POST /auth/login handled by AuthenticationController.handleLogin; state change: writes session attributes (user, username, fullName, role); may re-save the user profile with a BCrypt hash
    (EV-E-025)'
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 65
    status: exact
- id: EV-E-103
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: AuthenticationController.handleSignup
  start_line: 67
  end_line: 92
  observation: 'POST /auth/signup handled by AuthenticationController.handleSignup; state change: inserts a user profile (EV-E-026)'
  confidence: high
  original_line_range:
    start_line: 67
    end_line: 92
    status: exact
- id: EV-E-104
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: AuthenticationController.logout
  start_line: 94
  end_line: 98
  observation: 'GET /auth/logout handled by AuthenticationController.logout; state change: session.invalidate() (deletes the session record)'
  confidence: high
  original_line_range:
    start_line: 94
    end_line: 98
    status: exact
- id: EV-E-105
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DataCompareController.java
  symbol: DataCompareController.compareNutritionInfo
  start_line: 19
  end_line: 26
  observation: GET /api/v1/data-compare/nutritionInfo handled by DataCompareController.compareNutritionInfo; read-only
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 26
    status: exact
- id: EV-E-106
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DivisionExpansionController.java
  symbol: DivisionExpansionController.getStatus
  start_line: 28
  end_line: 36
  observation: GET /api/v1/division-expansion/status handled by DivisionExpansionController.getStatus; read-only
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 36
    status: exact
- id: EV-E-107
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DivisionExpansionController.java
  symbol: DivisionExpansionController.getDivisionExpansions
  start_line: 38
  end_line: 59
  observation: GET /api/v1/division-expansion handled by DivisionExpansionController.getDivisionExpansions; read-only
  confidence: high
  original_line_range:
    start_line: 38
    end_line: 59
    status: exact
- id: EV-E-108
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  symbol: EmailReportController.sendNewItemSummaryReport
  start_line: 25
  end_line: 57
  observation: 'POST /api/v1/reports/new-item-summary/send handled by EmailReportController.sendNewItemSummaryReport; state change: sends one SMTP email (external side effect SE-E-003)'
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 57
    status: exact
- id: EV-E-109
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  symbol: EmailReportController.sendHealthClaimsCsv
  start_line: 59
  end_line: 98
  observation: 'POST /api/v1/reports/health-claims-csv/send handled by EmailReportController.sendHealthClaimsCsv; state change: sends one SMTP email per chunk, up to 1000 (external side effect SE-E-004)'
  confidence: high
  original_line_range:
    start_line: 59
    end_line: 98
    status: exact
- id: EV-E-110
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getAllRecords
  start_line: 77
  end_line: 87
  observation: GET /api/v1/golden-records handled by GoldenItemRecordController.getAllRecords; read-only
  confidence: high
  original_line_range:
    start_line: 77
    end_line: 87
    status: exact
- id: EV-E-111
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getRecordById
  start_line: 92
  end_line: 107
  observation: GET /api/v1/golden-records/{id} handled by GoldenItemRecordController.getRecordById; read-only
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 107
    status: exact
- id: EV-E-112
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getRecordByUpc
  start_line: 112
  end_line: 127
  observation: GET /api/v1/golden-records/upc/{upc} handled by GoldenItemRecordController.getRecordByUpc; read-only
  confidence: high
  original_line_range:
    start_line: 112
    end_line: 127
    status: exact
- id: EV-E-113
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getSmicGroups
  start_line: 132
  end_line: 187
  observation: GET /api/v1/golden-records/smic-groups handled by GoldenItemRecordController.getSmicGroups; read-only
  confidence: high
  original_line_range:
    start_line: 132
    end_line: 187
    status: exact
- id: EV-E-114
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getCombinedDataByUpc
  start_line: 192
  end_line: 209
  observation: GET /api/v1/golden-records/combined/upc/{upc} handled by GoldenItemRecordController.getCombinedDataByUpc; read-only (range covers the mapping annotation through the cited statement; the method
    ends at line 262)
  confidence: high
  original_line_range:
    start_line: 192
    end_line: 209
    status: exact
- id: EV-E-115
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getOdsDataByUpc
  start_line: 267
  end_line: 288
  observation: GET /api/v1/golden-records/ods/upc/{upc} handled by GoldenItemRecordController.getOdsDataByUpc; read-only
  confidence: high
  original_line_range:
    start_line: 267
    end_line: 288
    status: exact
- id: EV-E-116
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getGrOdsMappingPaths
  start_line: 293
  end_line: 309
  observation: GET /api/v1/golden-records/mapping/gr-ods-paths handled by GoldenItemRecordController.getGrOdsMappingPaths; read-only
  confidence: high
  original_line_range:
    start_line: 293
    end_line: 309
    status: exact
- id: EV-E-117
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getUniqueMspGoldenRecordAttributesByGroupCategory
  start_line: 314
  end_line: 369
  observation: GET /api/v1/golden-records/mapping/unique-msp-goldenrecord-attributes handled by GoldenItemRecordController.getUniqueMspGoldenRecordAttributesByGroupCategory; read-only (range covers the
    mapping annotation through the cited statement; the method ends at line 411)
  confidence: high
  original_line_range:
    start_line: 314
    end_line: 369
    status: exact
- id: EV-E-118
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getAllRecordsByUpc
  start_line: 716
  end_line: 725
  observation: GET /api/v1/golden-records/upc-all/{upc} handled by GoldenItemRecordController.getAllRecordsByUpc; read-only
  confidence: high
  original_line_range:
    start_line: 716
    end_line: 725
    status: exact
- id: EV-E-119
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getRecordByItemId
  start_line: 730
  end_line: 744
  observation: GET /api/v1/golden-records/item/{itemId} handled by GoldenItemRecordController.getRecordByItemId; read-only
  confidence: high
  original_line_range:
    start_line: 730
    end_line: 744
    status: exact
- id: EV-E-120
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getAllRecordsByItemId
  start_line: 749
  end_line: 758
  observation: GET /api/v1/golden-records/item-all/{itemId} handled by GoldenItemRecordController.getAllRecordsByItemId; read-only
  confidence: high
  original_line_range:
    start_line: 749
    end_line: 758
    status: exact
- id: EV-E-121
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.createRecord
  start_line: 763
  end_line: 773
  observation: 'POST /api/v1/golden-records handled by GoldenItemRecordController.createRecord; state change: inserts or replaces a golden item record (repository.save, EV-E-030)'
  confidence: high
  original_line_range:
    start_line: 763
    end_line: 773
    status: exact
- id: EV-E-122
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecord
  start_line: 778
  end_line: 795
  observation: 'PUT /api/v1/golden-records/{id} handled by GoldenItemRecordController.updateRecord; state change: full document replacement after findById (EV-E-030)'
  confidence: high
  original_line_range:
    start_line: 778
    end_line: 795
    status: exact
- id: EV-E-123
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecordAttribute
  start_line: 800
  end_line: 829
  observation: 'PATCH /api/v1/golden-records/{id}/attribute handled by GoldenItemRecordController.updateRecordAttribute; state change: updateFirst $set on the golden item record, then an audit insert into
    gr_stats_audit with source api/id/attribute (EV-E-031, EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 800
    end_line: 829
    status: exact
- id: EV-E-124
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecordAttributes
  start_line: 834
  end_line: 860
  observation: 'PATCH /api/v1/golden-records/{id}/attributes handled by GoldenItemRecordController.updateRecordAttributes; state change: updateFirst $set on the golden item record, then an audit insert
    into gr_stats_audit with source api/id/attributes (EV-E-031, EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 834
    end_line: 860
    status: exact
- id: EV-E-125
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecordAttributeByUpc
  start_line: 865
  end_line: 894
  observation: 'PATCH /api/v1/golden-records/upc/{upc}/attribute handled by GoldenItemRecordController.updateRecordAttributeByUpc; state change: updateFirst $set on the golden item record, then an audit
    insert into gr_stats_audit with source api/upc/attribute (EV-E-031, EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 865
    end_line: 894
    status: exact
- id: EV-E-126
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecordAttributeByItemId
  start_line: 899
  end_line: 928
  observation: 'PATCH /api/v1/golden-records/item/{itemId}/attribute handled by GoldenItemRecordController.updateRecordAttributeByItemId; state change: updateFirst $set on the golden item record, then an
    audit insert into gr_stats_audit with source api/item/attribute (EV-E-031, EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 899
    end_line: 928
    status: exact
- id: EV-E-127
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.deleteRecord
  start_line: 933
  end_line: 947
  observation: 'DELETE /api/v1/golden-records/{id} handled by GoldenItemRecordController.deleteRecord; state change: deletes a golden item record (EV-E-033)'
  confidence: high
  original_line_range:
    start_line: 933
    end_line: 947
    status: exact
- id: EV-E-128
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.health
  start_line: 988
  end_line: 997
  observation: GET /api/v1/golden-records/health handled by GoldenItemRecordController.health; read-only
  confidence: high
  original_line_range:
    start_line: 988
    end_line: 997
    status: exact
- id: EV-E-129
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordViewController.java
  symbol: GoldenItemRecordViewController.viewByUpc
  start_line: 38
  end_line: 86
  observation: 'GET /item-view handled by GoldenItemRecordViewController.viewByUpc; state change: removes the one-time session attribute message (range covers the mapping annotation through the cited statement;
    the method ends at line 115)'
  confidence: high
  original_line_range:
    start_line: 38
    end_line: 86
    status: exact
- id: EV-E-130
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordViewController.java
  symbol: GoldenItemRecordViewController.updateAttributeByUpc
  start_line: 117
  end_line: 161
  observation: 'POST /item-view/update handled by GoldenItemRecordViewController.updateAttributeByUpc; state change: updateFirst $set then audit insert with source item-view/add or item-view/update (EV-E-031,
    EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 117
    end_line: 161
    status: exact
- id: EV-E-131
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenRecordStatisticsController.java
  symbol: GoldenRecordStatisticsController.getStats
  start_line: 33
  end_line: 65
  observation: GET /api/v1/gr-stats handled by GoldenRecordStatisticsController.getStats; read-only
  confidence: high
  original_line_range:
    start_line: 33
    end_line: 65
    status: exact
- id: EV-E-132
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenRecordStatisticsController.java
  symbol: GoldenRecordStatisticsController.getGroupStats
  start_line: 67
  end_line: 92
  observation: GET /api/v1/gr-stats/groups handled by GoldenRecordStatisticsController.getGroupStats; read-only
  confidence: high
  original_line_range:
    start_line: 67
    end_line: 92
    status: exact
- id: EV-E-133
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getByUpc
  start_line: 45
  end_line: 70
  observation: GET /api/v1/item-overview/upc/{upc} handled by ItemOverviewController.getByUpc; read-only
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 70
    status: exact
- id: EV-E-134
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getByItemId
  start_line: 72
  end_line: 97
  observation: GET /api/v1/item-overview/item/{itemId} handled by ItemOverviewController.getByItemId; read-only
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 97
    status: exact
- id: EV-E-135
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getCount
  start_line: 99
  end_line: 113
  observation: GET /api/v1/item-overview/count handled by ItemOverviewController.getCount; read-only
  confidence: high
  original_line_range:
    start_line: 99
    end_line: 113
    status: exact
- id: EV-E-136
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getOriginatorSourceStats
  start_line: 115
  end_line: 136
  observation: GET /api/v1/item-overview/originator-source-stats handled by ItemOverviewController.getOriginatorSourceStats; read-only
  confidence: high
  original_line_range:
    start_line: 115
    end_line: 136
    status: exact
- id: EV-E-137
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNavigationTypeStats
  start_line: 138
  end_line: 157
  observation: GET /api/v1/item-overview/navigation-type-stats handled by ItemOverviewController.getNavigationTypeStats; read-only
  confidence: high
  original_line_range:
    start_line: 138
    end_line: 157
    status: exact
- id: EV-E-138
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getSimsNewItemStats
  start_line: 159
  end_line: 182
  observation: GET /api/v1/item-overview/sims-new-item-stats handled by ItemOverviewController.getSimsNewItemStats; read-only
  confidence: high
  original_line_range:
    start_line: 159
    end_line: 182
    status: exact
- id: EV-E-139
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getSimsNewItemStatsSummary
  start_line: 184
  end_line: 199
  observation: GET /api/v1/item-overview/sims-new-item-stats-summary handled by ItemOverviewController.getSimsNewItemStatsSummary; read-only
  confidence: high
  original_line_range:
    start_line: 184
    end_line: 199
    status: exact
- id: EV-E-140
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getMspNewItemStats
  start_line: 201
  end_line: 226
  observation: GET /api/v1/item-overview/msp-new-item-stats handled by ItemOverviewController.getMspNewItemStats; read-only
  confidence: high
  original_line_range:
    start_line: 201
    end_line: 226
    status: exact
- id: EV-E-141
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getMspNewItemStatsSummary
  start_line: 228
  end_line: 245
  observation: GET /api/v1/item-overview/msp-new-item-stats-summary handled by ItemOverviewController.getMspNewItemStatsSummary; read-only
  confidence: high
  original_line_range:
    start_line: 228
    end_line: 245
    status: exact
- id: EV-E-142
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNewItemCreation
  start_line: 247
  end_line: 273
  observation: GET /api/v1/item-overview/new-item-creation handled by ItemOverviewController.getNewItemCreation; read-only
  confidence: high
  original_line_range:
    start_line: 247
    end_line: 273
    status: exact
- id: EV-E-143
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNewItemCreationSummary
  start_line: 275
  end_line: 293
  observation: GET /api/v1/item-overview/new-item-creation-summary handled by ItemOverviewController.getNewItemCreationSummary; read-only
  confidence: high
  original_line_range:
    start_line: 275
    end_line: 293
    status: exact
- id: EV-E-144
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getLastUpdatedCategoryStats
  start_line: 295
  end_line: 310
  observation: GET /api/v1/item-overview/last-updated-category-stats handled by ItemOverviewController.getLastUpdatedCategoryStats; read-only
  confidence: high
  original_line_range:
    start_line: 295
    end_line: 310
    status: exact
- id: EV-E-145
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNutritionFactsStats
  start_line: 312
  end_line: 332
  observation: GET /api/v1/item-overview/nutrition-facts-stats handled by ItemOverviewController.getNutritionFactsStats; read-only
  confidence: high
  original_line_range:
    start_line: 312
    end_line: 332
    status: exact
- id: EV-E-146
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNutritionFactsCategoryStats
  start_line: 334
  end_line: 352
  observation: GET /api/v1/item-overview/nutrition-facts-category-stats handled by ItemOverviewController.getNutritionFactsCategoryStats; read-only
  confidence: high
  original_line_range:
    start_line: 334
    end_line: 352
    status: exact
- id: EV-E-147
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsStats
  start_line: 354
  end_line: 374
  observation: GET /api/v1/item-overview/health-claims-stats handled by ItemOverviewController.getHealthClaimsStats; read-only
  confidence: high
  original_line_range:
    start_line: 354
    end_line: 374
    status: exact
- id: EV-E-148
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsCount
  start_line: 376
  end_line: 390
  observation: GET /api/v1/item-overview/health-claims-count handled by ItemOverviewController.getHealthClaimsCount; read-only
  confidence: high
  original_line_range:
    start_line: 376
    end_line: 390
    status: exact
- id: EV-E-149
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsCountEstimate
  start_line: 392
  end_line: 408
  observation: GET /api/v1/item-overview/health-claims-count-estimate handled by ItemOverviewController.getHealthClaimsCountEstimate; read-only
  confidence: high
  original_line_range:
    start_line: 392
    end_line: 408
    status: exact
- id: EV-E-150
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsGroupCodes
  start_line: 410
  end_line: 425
  observation: GET /api/v1/item-overview/health-claims-group-codes handled by ItemOverviewController.getHealthClaimsGroupCodes; read-only
  confidence: high
  original_line_range:
    start_line: 410
    end_line: 425
    status: exact
- id: EV-E-151
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsDiffCount
  start_line: 427
  end_line: 442
  observation: 'GET /api/v1/item-overview/health-claims-diff-count handled by ItemOverviewController.getHealthClaimsDiffCount; state change: none (in-process result cache)'
  confidence: high
  original_line_range:
    start_line: 427
    end_line: 442
    status: exact
- id: EV-E-152
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsStatsDiffOnly
  start_line: 444
  end_line: 461
  observation: 'GET /api/v1/item-overview/health-claims-stats-diff-only handled by ItemOverviewController.getHealthClaimsStatsDiffOnly; state change: none (in-process result cache)'
  confidence: high
  original_line_range:
    start_line: 444
    end_line: 461
    status: exact
- id: EV-E-153
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsStatsNoRankOnly
  start_line: 463
  end_line: 480
  observation: 'GET /api/v1/item-overview/health-claims-stats-norank-only handled by ItemOverviewController.getHealthClaimsStatsNoRankOnly; state change: none (in-process result cache)'
  confidence: high
  original_line_range:
    start_line: 463
    end_line: 480
    status: exact
- id: EV-E-154
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsStatsNotInGrOnly
  start_line: 482
  end_line: 499
  observation: 'GET /api/v1/item-overview/health-claims-stats-notingr-only handled by ItemOverviewController.getHealthClaimsStatsNotInGrOnly; state change: none (in-process result cache)'
  confidence: high
  original_line_range:
    start_line: 482
    end_line: 499
    status: exact
- id: EV-E-155
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getOdsHealthClaims
  start_line: 501
  end_line: 516
  observation: GET /api/v1/item-overview/ods-health-claims handled by ItemOverviewController.getOdsHealthClaims; read-only
  confidence: high
  original_line_range:
    start_line: 501
    end_line: 516
    status: exact
- id: EV-E-156
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsSources
  start_line: 518
  end_line: 533
  observation: GET /api/v1/item-overview/health-claims-sources handled by ItemOverviewController.getHealthClaimsSources; read-only
  confidence: high
  original_line_range:
    start_line: 518
    end_line: 533
    status: exact
- id: EV-E-157
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsCsvChunk
  start_line: 535
  end_line: 567
  observation: GET /api/v1/item-overview/health-claims-csv-chunk handled by ItemOverviewController.getHealthClaimsCsvChunk; read-only
  confidence: high
  original_line_range:
    start_line: 535
    end_line: 567
    status: exact
- id: EV-E-158
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getAll
  start_line: 569
  end_line: 585
  observation: GET /api/v1/item-overview/all handled by ItemOverviewController.getAll; read-only
  confidence: high
  original_line_range:
    start_line: 569
    end_line: 585
    status: exact
- id: EV-E-159
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getMessageCount
  start_line: 39
  end_line: 80
  observation: GET /api/v1/kafka/message-count handled by KafkaController.getMessageCount; read-only
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 80
    status: exact
- id: EV-E-160
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getImageChangeCount24Hours
  start_line: 82
  end_line: 112
  observation: GET /api/v1/kafka/image-change-count-24h handled by KafkaController.getImageChangeCount24Hours; read-only
  confidence: high
  original_line_range:
    start_line: 82
    end_line: 112
    status: exact
- id: EV-E-161
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getImageChangeCount7Days
  start_line: 114
  end_line: 144
  observation: GET /api/v1/kafka/image-change-count-7d handled by KafkaController.getImageChangeCount7Days; read-only
  confidence: high
  original_line_range:
    start_line: 114
    end_line: 144
    status: exact
- id: EV-E-162
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getImageChangeItems7Days
  start_line: 146
  end_line: 186
  observation: GET /api/v1/kafka/image-change-items-7d handled by KafkaController.getImageChangeItems7Days; read-only
  confidence: high
  original_line_range:
    start_line: 146
    end_line: 186
    status: exact
- id: EV-E-163
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getDebugImageChangeItemMessages
  start_line: 188
  end_line: 222
  observation: GET /api/v1/kafka/debug/image-change-item-messages handled by KafkaController.getDebugImageChangeItemMessages; read-only
  confidence: high
  original_line_range:
    start_line: 188
    end_line: 222
    status: exact
- id: EV-E-164
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/LegacyEgEnrichedAttributesController.java
  symbol: LegacyEgEnrichedAttributesController.loadFromLegacyEg
  start_line: 39
  end_line: 74
  observation: 'POST /api/v1/enriched-attributes/legacy-eg handled by LegacyEgEnrichedAttributesController.loadFromLegacyEg; state change: triggers a downstream enriched-attributes load (external side effect
    SE-E-002)'
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 74
    status: exact
- id: EV-E-165
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/LegacyEgEnrichedAttributesController.java
  symbol: LegacyEgEnrichedAttributesController.getConfig
  start_line: 78
  end_line: 87
  observation: GET /api/v1/enriched-attributes/config handled by LegacyEgEnrichedAttributesController.getConfig; read-only
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 87
    status: exact
- id: EV-E-166
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java
  symbol: MeitemDevMetadataController.listCollections
  start_line: 30
  end_line: 41
  observation: GET /api/v1/meitem-dev/collections handled by MeitemDevMetadataController.listCollections; read-only
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 41
    status: exact
- id: EV-E-167
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java
  symbol: MeitemDevMetadataController.getSampleFields
  start_line: 43
  end_line: 73
  observation: GET /api/v1/meitem-dev/collections/{collection}/sample-fields handled by MeitemDevMetadataController.getSampleFields; read-only
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 73
    status: exact
- id: EV-E-168
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.searchMspOdsData
  start_line: 51
  end_line: 110
  observation: GET /api/v1/ods-attributes/search, /api/v1/msp-ods/search handled by MspOdsAttributesController.searchMspOdsData; read-only
  confidence: high
  original_line_range:
    start_line: 51
    end_line: 110
    status: exact
- id: EV-E-169
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.getAvailableCollections
  start_line: 115
  end_line: 133
  observation: GET /api/v1/ods-attributes/collections, /api/v1/msp-ods/collections handled by MspOdsAttributesController.getAvailableCollections; read-only
  confidence: high
  original_line_range:
    start_line: 115
    end_line: 133
    status: exact
- id: EV-E-170
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.updateOdsData
  start_line: 139
  end_line: 162
  observation: 'POST /api/v1/ods-attributes/update, /api/v1/msp-ods/update handled by MspOdsAttributesController.updateOdsData; state change: updateFirst $set on an ODS document plus audit inserts into
    ods_stats_audit (EV-E-034, EV-E-035) (range covers the mapping annotation through the cited statement; the method ends at line 276)'
  confidence: high
  original_line_range:
    start_line: 139
    end_line: 162
    status: exact
- id: EV-E-171
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/PublishGoldenRecordController.java
  symbol: PublishGoldenRecordController.publish
  start_line: 45
  end_line: 75
  observation: 'POST /api/v1/publish handled by PublishGoldenRecordController.publish; state change: triggers a remote publish of golden records to the Kafka topics named in the request (external side effect
    SE-E-001)'
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 75
    status: exact
- id: EV-E-172
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/PublishGoldenRecordController.java
  symbol: PublishGoldenRecordController.getConfig
  start_line: 79
  end_line: 88
  observation: GET /api/v1/publish/config handled by PublishGoldenRecordController.getConfig; read-only
  confidence: high
  original_line_range:
    start_line: 79
    end_line: 88
    status: exact
- id: EV-E-173
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/TestController.java
  symbol: TestController.test
  start_line: 9
  end_line: 12
  observation: GET /test handled by TestController.test; read-only
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 12
    status: exact
```

### Evidence Register: Topic F (Async, Scheduling, Lifecycle)

```yaml
evidence_F:
- id: EV-F-001
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: WATCH_TOPICS
  start_line: 52
  end_line: 57
  observation: KafkaMessageCountService is a singleton @Service bean; the watched topic list is a static constant holding one topic name (MEITEM-GOLDEN-RECORD), not a configuration key.
  confidence: high
- id: EV-F-002
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: topicTimestamps
  start_line: 77
  end_line: 92
  observation: 'Per-instance in-memory state: ConcurrentHashMap fields hold a 24h timestamp deque, a 7-day timestamp deque, a 7-day item-summary deque, caught-up flags, a last-poll timestamp per topic, and an AtomicBoolean running flag.'
  confidence: high
- id: EV-F-003
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: startContinuousConsumers
  start_line: 94
  end_line: 124
  observation: '@PostConstruct clears all in-memory maps, then for each watched topic starts two platform threads (kafka-listener-24h-<topic>, kafka-listener-7d-<topic>) with setDaemon(true); the method returns without waiting for catch-up.'
  confidence: high
- id: EV-F-004
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: stopConsumers
  start_line: 126
  end_line: 130
  observation: '@PreDestroy only sets running=false and logs; it does not call consumer.wakeup(), interrupt the threads, or join them.'
  confidence: high
- id: EV-F-005
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: runConsumer
  start_line: 134
  end_line: 169
  observation: '24h loop: creates a KafkaConsumer per attempt (try-with-resources), resolves all partitions through the AdminClient, uses consumer.assign (no group subscription), and seeks every partition to the offset for now minus 24 hours (seekToEnd when no offset exists).'
  confidence: high
- id: EV-F-006
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: consumer.poll
  start_line: 171
  end_line: 211
  observation: Inner loop polls with a 500 ms timeout while running is true, records topicLastPollMs, appends matched record timestamps to the 24h and 7-day deques and item summaries to the 7-day item deque, prunes entries older than 24h and 7 days, and sets the caught-up flag once every partition position reaches the end offsets captured at start.
  confidence: high
- id: EV-F-007
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep(15_000)
  start_line: 212
  end_line: 223
  observation: Any exception closes the consumer, logs a warning, sleeps 15 s and restarts the outer loop (new consumer, new 24h seek); an interrupt during the sleep ends the thread. No attempt limit exists.
  confidence: high
- id: EV-F-008
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: runConsumer7d
  start_line: 227
  end_line: 259
  observation: '7-day loop: same pattern as the 24h loop (new KafkaConsumer per attempt, assign all partitions, seek by timestamp) with the start offset at now minus 7 days.'
  confidence: high
- id: EV-F-009
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: oneDayAgo
  start_line: 261
  end_line: 300
  observation: 7-day inner loop polls every 500 ms, stores only matched records older than 24h (the 24h loop feeds the recent part), prunes entries older than 7 days and sets the 7-day caught-up flag when positions reach the captured end offsets.
  confidence: high
- id: EV-F-010
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep(15_000)
  start_line: 301
  end_line: 312
  observation: '7-day loop error path: warn, sleep 15 s, restart with a new consumer and a new 7-day seek; no attempt limit.'
  confidence: high
- id: EV-F-011
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeCountByTopicLast24Hours
  start_line: 328
  end_line: 358
  observation: The 24h count API reads the local deque size of the serving instance and reports cacheFresh/refreshInProgress from the local caught-up flag; no shared store is read.
  confidence: high
- id: EV-F-012
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeItemsLast7Days
  start_line: 392
  end_line: 449
  observation: The 7-day item API pages over the local 7-day item deque of the serving instance, then enriches the returned page with golden-record database reads (enrichItemsWithGoldenDb).
  confidence: high
- id: EV-F-013
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: findItemMessagesFromKafkaLast7Days
  start_line: 451
  end_line: 473
  observation: On-demand item search creates a new KafkaConsumer on the calling (HTTP request) thread, assigns all partitions and seeks to now minus 7 days; it is request-scoped and keeps no state after return.
  confidence: high
- id: EV-F-014
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: GROUP_ID_CONFIG
  start_line: 570
  end_line: 594
  observation: 'Consumer properties: group.id is image-change-live- plus a random UUID per consumer instance, enable.auto.commit=false, auto.offset.reset=none, max.poll.records=5000; there is no shared consumer group across replicas.'
  confidence: high
- id: EV-F-015
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: MongoClients.create
  start_line: 74
  end_line: 91
  observation: Golden-record MongoClient is created inline with MongoClients.create and passed to SimpleMongoClientDatabaseFactory(MongoClient, String); the client itself is not a Spring bean.
  confidence: high
- id: EV-F-016
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: MongoClients.create
  start_line: 120
  end_line: 138
  observation: MEITEM source (dev) MongoClient is created inline the same way; no close hook for either client exists in repository code.
  confidence: high
- id: EV-F-017
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: ensureGrStatsAuditCollection
  start_line: 141
  end_line: 154
  observation: 'ApplicationRunner: collectionExists then createCollection for gr_stats_audit on the golden-record database, synchronously on the startup thread; exceptions are caught and logged at warn.'
  confidence: high
- id: EV-F-018
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: ensureOdsStatsAuditCollection
  start_line: 157
  end_line: 170
  observation: 'ApplicationRunner: same check-then-create pattern for ods_stats_audit; exceptions are caught and logged at warn.'
  confidence: high
- id: EV-F-019
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: warmHealthClaimsCaches
  start_line: 173
  end_line: 202
  observation: ApplicationRunner starts one daemon thread warm-health-claims that calls getHealthClaimsGroupCodes, getHealthClaimsSources and getHealthClaimsEstimatedCount(null, null, false) in sequence, each in its own try/catch; the runner returns immediately.
  confidence: high
- id: EV-F-020
  file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  symbol: '@EnableCaching'
  start_line: 22
  end_line: 34
  observation: 'Application class: @EnableCaching present; @EnableScheduling and @EnableAsync are absent; Mongo, reactive Mongo and DataSource auto-configurations are excluded.'
  confidence: high
- id: EV-F-021
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: Executors.newFixedThreadPool
  start_line: 39
  end_line: 53
  observation: 'Constants: cache TTL 10 min, WORKER_THREADS 8, CHUNK_SIZE 100, MAX_UPCS 100000, per-UPC timeout 60 s. Fields: result cache and in-flight map (ConcurrentHashMap), and a field-owned Executors.newFixedThreadPool(8) whose threads are all named hc-diff-worker and are daemon threads. The executor is not a Spring bean.'
  confidence: high
- id: EV-F-022
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: countDifferences
  start_line: 60
  end_line: 95
  observation: countDifferences coalesces through the per-instance in-flight map (waits up to 30 min on an existing future), otherwise submits computeUncached to the fixed pool and blocks the calling request thread up to 30 min.
  confidence: high
- id: EV-F-023
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: computeUncached
  start_line: 107
  end_line: 155
  observation: computeUncached (itself running on the fixed pool) pages through up to 100000 UPCs in chunks of 100 and submits one classifyUpc task per UPC to the same 8-thread pool, waiting up to 60 s per task; progress is published into the local cache after each chunk.
  confidence: high
- id: EV-F-024
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: triggerScanIfNeeded
  start_line: 283
  end_line: 297
  observation: Paged scan endpoints start a background scan with computeIfAbsent on the per-instance in-flight map and return immediately; one scan per cache key per instance.
  confidence: high
- id: EV-F-025
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: cache.put
  start_line: 172
  end_line: 178
  observation: Final scan result is stored in the per-instance cache with the full diff, no-rank and not-in-GR item lists (no entry count bound; TTL checked on read only).
  confidence: high
- id: EV-F-026
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: healthClaimsCountCache
  start_line: 580
  end_line: 586
  observation: Per-instance count cache and in-flight map (ConcurrentHashMap) with a 5 min TTL constant.
  confidence: high
- id: EV-F-027
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: supplyAsync
  start_line: 888
  end_line: 898
  observation: Background count refresh uses CompletableFuture.supplyAsync without an executor argument (JDK default async pool), coalesced per key through computeIfAbsent on the per-instance in-flight map.
  confidence: high
- id: EV-F-028
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: triggerHealthClaimsCountRefresh
  start_line: 618
  end_line: 622
  observation: findHealthClaimsStats fires the background count refresh when the local count cache is stale and returns without the count.
  confidence: high
- id: EV-F-029
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: healthClaimsGroupCodesCachedValue
  start_line: 775
  end_line: 819
  observation: Volatile per-instance cache of group-code aggregation results with a 5 min TTL; a miss runs a Mongo aggregation on the calling thread (no coalescing).
  confidence: high
- id: EV-F-030
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: healthClaimsSourcesCachedValue
  start_line: 821
  end_line: 863
  observation: Volatile per-instance cache of source aggregation results with a 5 min TTL; a miss runs a Mongo aggregation on the calling thread.
  confidence: high
- id: EV-F-031
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: healthClaimsEstimateCache
  start_line: 1067
  end_line: 1082
  observation: Per-instance estimate cache (ConcurrentHashMap, 5 min TTL, no size bound) for the $sample-based estimate.
  confidence: high
- id: EV-F-032
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: grByUpc
  start_line: 112
  end_line: 127
  observation: '@Cacheable(grByUpc, key upc) on a controller method returning ResponseEntity; no unless/condition, so 404 responses are also cached. No @CacheEvict exists in the repository.'
  confidence: high
- id: EV-F-033
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: combinedByUpc
  start_line: 192
  end_line: 209
  observation: '@Cacheable(combinedByUpc). Two CompletableFuture.supplyAsync calls without an executor argument (JDK default async pool) query the golden-record and ODS databases; join() waits without a timeout.'
  confidence: high
- id: EV-F-034
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: odsDataByUpc
  start_line: 267
  end_line: 288
  observation: '@Cacheable(odsDataByUpc, key upc) on a ResponseEntity-returning method (404 responses cached as well).'
  confidence: high
- id: EV-F-035
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: grOdsMappingPaths
  start_line: 298
  end_line: 309
  observation: '@Cacheable(grOdsMappingPaths) without a key caches the mapping-path response once per instance.'
  confidence: high
- id: EV-F-036
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: collectionNameCache
  start_line: 31
  end_line: 32
  observation: Per-instance ConcurrentHashMap caching resolved collection-name variants (no TTL, no eviction).
  confidence: high
- id: EV-F-037
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: new ForkJoinPool
  start_line: 79
  end_line: 95
  observation: 'Per call: a new ForkJoinPool(min(collections, 8)) runs a parallelStream over the collections; get() waits without a timeout; pool.shutdown() runs in finally without awaitTermination.'
  confidence: high
- id: EV-F-038
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: synchronized
  start_line: 30
  end_line: 76
  observation: Per-instance OAuth token cache (volatile token and expiry) refreshed inside a synchronized method 2 min before expiry; each instance obtains its own token.
  confidence: high
- id: EV-F-039
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java
  symbol: loadMappingsFromMongo
  start_line: 57
  end_line: 99
  observation: 'Constructor-time load: the bean constructor reads all gr_attributeMapping documents once into LinkedHashMap fields; Throwable is caught and the service continues with no mappings. No reload method exists.'
  confidence: high
- id: EV-F-040
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEGAttributesService.java
  symbol: initializeAttributes
  start_line: 57
  end_line: 81
  observation: Constructor-time load of the legacy attribute workbook from the classpath into an ArrayList field, with a 4-entry fallback on failure; no external dependency.
  confidence: high
- id: EV-F-041
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: '@Lazy'
  start_line: 34
  end_line: 41
  observation: '@Bean @Lazy AdminClient; created on first use (the consumer threads call it first). No explicit destroyMethod is declared.'
  confidence: high
- id: EV-F-042
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java
  symbol: DriverManagerDataSource
  start_line: 21
  end_line: 35
  observation: SIMS DB2 DataSource bean exists only when simsdb2.enabled=true; DriverManagerDataSource opens a new connection per getConnection call (no pool, nothing opened at startup in repository code).
  confidence: high
- id: EV-F-043
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java
  symbol: simsJdbcTemplate
  start_line: 55
  end_line: 61
  observation: DB2 JdbcTemplate is optional (required=false); availability is a null check, no startup connection test.
  confidence: high
- id: EV-F-044
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  symbol: sendNewItemSummaryReport
  start_line: 25
  end_line: 45
  observation: New-item summary email is sent only from an HTTP POST handler, synchronously on the request thread.
  confidence: high
- id: EV-F-045
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  symbol: sendHealthClaimsCsv
  start_line: 59
  end_line: 83
  observation: Health-claims CSV email is sent only from an HTTP POST handler, synchronously on the request thread.
  confidence: high
- id: EV-F-046
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: mailSender.send
  start_line: 96
  end_line: 141
  observation: CSV export loop sends one SMTP message per chunk (cursor paging, cap 1000 parts) on the calling thread; there is no send ledger, idempotency key or resume cursor persisted.
  confidence: high
- id: EV-F-047
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: mailSender.send
  start_line: 325
  end_line: 334
  observation: 'Summary report: one SMTP send per call on the calling thread; no dedupe record.'
  confidence: high
- id: EV-F-048
  file: source/src/main/resources/application.yml
  symbol: enabled
  start_line: 42
  end_line: 42
  observation: 'report.email.enabled is declared (env REPORT_EMAIL_ENABLED, default true); no main Java reader of this key was found (scan basis: report.email.enabled and REPORT_EMAIL_ENABLED tokens).'
  confidence: high
- id: EV-F-049
  file: source/src/main/resources/application.yml
  symbol: store-type
  start_line: 10
  end_line: 14
  observation: 'spring.session: store-type mongodb, timeout 30m, mongodb.collection-name user_sessions (HTTP session state configured for MongoDB).'
  confidence: high
- id: EV-F-050
  file: source/src/main/resources/application.yml
  symbol: server
  start_line: 1
  end_line: 4
  observation: server block declares servlet.context-path and port only; server.shutdown is not declared.
  confidence: high
- id: EV-F-051
  file: source/src/main/resources/application.yml
  symbol: SPRING_PROFILES_ACTIVE
  start_line: 6
  end_line: 7
  observation: Active profiles come from env SPRING_PROFILES_ACTIVE (empty default); no profile-specific application-*.yml exists under main resources except a .example file.
  confidence: high
- id: EV-F-052
  file: source/src/main/resources/application.yml
  symbol: base-url
  start_line: 63
  end_line: 63
  observation: Publish API base URL comes from env GOLDENRECORD_PUBLISH_BASE_URL; the in-file default host name contains a region token (westus) and a dev environment token.
  confidence: high
- id: EV-F-053
  file: source/src/main/resources/application.yml
  symbol: KAFKA_BOOTSTRAP_SERVERS
  start_line: 75
  end_line: 75
  observation: Kafka bootstrap servers come only from env KAFKA_BOOTSTRAP_SERVERS (no default); the regional cluster each deployment reaches is set outside the repository.
  confidence: high
- id: EV-F-054
  file: source/src/main/resources/application.yml
  symbol: MEITEM_GOLDENRECORD_MONGODB_HOST
  start_line: 34
  end_line: 34
  observation: Golden-record Mongo host comes only from env MEITEM_GOLDENRECORD_MONGODB_HOST (no default).
  confidence: high
- id: EV-F-055
  file: source/src/main/resources/application.yml
  symbol: SIMS_DB2_ENABLED
  start_line: 45
  end_line: 45
  observation: simsdb2.enabled defaults to false through env SIMS_DB2_ENABLED.
  confidence: high
- id: EV-F-056
  file: source/build.gradle
  symbol: shedlock
  start_line: 50
  end_line: 51
  observation: ShedLock (shedlock-spring and shedlock-provider-mongo 5.12.0) is declared in the build; no ShedLock annotation, LockProvider bean or @EnableSchedulerLock exists in main Java (declared only).
  confidence: high
- id: EV-F-057
  file: source/build.gradle
  symbol: org.springframework.boot
  start_line: 3
  end_line: 3
  observation: Spring Boot Gradle plugin 3.4.13 (Java 17 source/target in the same file).
  confidence: high
- id: EV-F-058
  file: source/build.gradle
  symbol: spring-session-data-mongodb
  start_line: 71
  end_line: 71
  observation: spring-session-data-mongodb is declared, supporting the MongoDB session store configured in application.yml.
  confidence: high
- id: EV-F-059
  file: source/src/test/resources/application-test.yml
  symbol: cron
  start_line: 76
  end_line: 79
  observation: Test-only configuration declares user.report.cron and minutesToBackTrace; no main Java reader and no @Scheduled method exists, so this key drives nothing in production code.
  confidence: high
- id: EV-F-060
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: session.setAttribute
  start_line: 52
  end_line: 55
  observation: Login stores the user profile, username, full name and role as HttpSession attributes (session store configured as MongoDB, EV-F-049).
  confidence: high
- id: EV-F-061
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: findItemMessagesFromKafkaLast7Days
  start_line: 202
  end_line: 202
  observation: HTTP handler call site of the request-scoped Kafka item search.
  confidence: high
- id: EV-F-062
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: countDifferences
  start_line: 435
  end_line: 435
  observation: HTTP handler call site that blocks on the health-claims diff scan.
  confidence: high
- id: EV-F-063
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: getDiffPage
  start_line: 454
  end_line: 454
  observation: HTTP handler call site that triggers a background scan and returns the current local page.
  confidence: high
- id: EV-F-064
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: kafka-listener-24h-
  start_line: 110
  end_line: 112
  observation: 'Thread creation site for the 24h loop: raw platform thread, daemon, no executor and no handle retained in a field.'
  confidence: high
```

### Evidence Register: Topic G (Health and Probes)

```yaml
evidence_G:
- id: EV-G-001
  file: source/build.gradle
  symbol: org.springframework.boot
  start_line: 1
  end_line: 8
  observation: Gradle plugins declare org.springframework.boot version 3.4.13 and io.spring.dependency-management 1.1.4; Boot starters without a version resolve through the Boot dependency management of the plugin version.
  confidence: high
- id: EV-G-002
  file: source/build.gradle
  symbol: spring-boot-starter-actuator
  start_line: 54
  end_line: 54
  observation: spring-boot-starter-actuator is declared without an explicit version, so it is managed at the Boot plugin version 3.4.13.
  confidence: high
- id: EV-G-003
  file: source/build.gradle
  symbol: spring-boot-starter-mail
  start_line: 45
  end_line: 45
  observation: spring-boot-starter-mail is declared; with spring.mail.host set, Boot registers a JavaMailSenderImpl bean.
  confidence: high
- id: EV-G-004
  file: source/build.gradle
  symbol: spring-boot-starter-jdbc
  start_line: 46
  end_line: 47
  observation: spring-boot-starter-jdbc and the IBM DB2 JDBC driver com.ibm.db2:jcc 11.5.9.0 are declared.
  confidence: high
- id: EV-G-005
  file: source/build.gradle
  symbol: kafka-clients
  start_line: 48
  end_line: 48
  observation: Only the plain Apache kafka-clients 3.7.0 library is declared; no org.springframework.kafka coordinate is present.
  confidence: high
- id: EV-G-006
  file: source/build.gradle
  symbol: spring-session-data-mongodb
  start_line: 70
  end_line: 71
  observation: spring-boot-starter-data-mongodb and spring-session-data-mongodb are declared.
  confidence: high
- id: EV-G-007
  file: source/build.gradle
  symbol: mongodb-driver-reactivestreams
  start_line: 61
  end_line: 61
  observation: The reactive streams MongoDB driver is declared; no ReactiveMongoTemplate bean is defined in production source (walk of source/src/main/java).
  confidence: high
- id: EV-G-008
  file: source/build.gradle
  symbol: spring-boot-starter-security
  start_line: 64
  end_line: 64
  observation: spring-boot-starter-security is declared; the application defines its own SecurityFilterChain.
  confidence: high
- id: EV-G-009
  file: source/build.gradle
  symbol: dependencies
  start_line: 44
  end_line: 84
  observation: The dependencies block declares no io.micrometer:micrometer-registry-prometheus, no org.springframework.kafka, and no resilience4j coordinate (script-verified token absence in this range).
  confidence: high
- id: EV-G-010
  file: source/build.gradle
  symbol: spring-boot-starter-test
  start_line: 76
  end_line: 83
  observation: Test dependencies are declared (embedded Mongo, starter-test, security-test, Mockito, JUnit), but the source tree contains no Java test classes; source/src/test holds only resources/application-test.yml (os.walk).
  confidence: high
- id: EV-G-011
  file: source/src/main/resources/application.yml
  symbol: context-path
  start_line: 1
  end_line: 4
  observation: server.servlet.context-path is /msp-golden-record and server.port is 8080; no management.server.port key exists, so management endpoints share port 8080 and the servlet context path.
  confidence: high
- id: EV-G-012
  file: source/src/main/resources/application.yml
  symbol: store-type
  start_line: 10
  end_line: 14
  observation: spring.session.store-type mongodb (key unbound in Boot 3.4 metadata), spring.session.timeout 30m, and spring.session.mongodb.collection-name user_sessions are configured.
  confidence: high
- id: EV-G-013
  file: source/src/main/resources/application.yml
  symbol: host
  start_line: 19
  end_line: 28
  observation: spring.mail.host resolves from MAIL_SMTP_HOST with a non-empty default host, port defaults to 25, and mail.smtp connection and read timeouts are 5000 ms; a host value is always present, so Boot creates JavaMailSenderImpl and the mail health indicator.
  confidence: high
- id: EV-G-014
  file: source/src/main/resources/application.yml
  symbol: enabled
  start_line: 44
  end_line: 48
  observation: simsdb2.enabled resolves from SIMS_DB2_ENABLED with default false; the DB2 DataSource bean exists only when it resolves to true.
  confidence: high
- id: EV-G-015
  file: source/src/main/resources/application.yml
  symbol: base-path
  start_line: 90
  end_line: 93
  observation: management.endpoints.web.exposure.include lists health, info, prometheus, metrics and management.endpoints.web.base-path is /management.
  confidence: high
- id: EV-G-016
  file: source/src/main/resources/application.yml
  symbol: show-details
  start_line: 94
  end_line: 103
  observation: management.endpoints.health.show-details always, management.endpoints.health.diskspace.enabled false, and management.endpoints.health.status.http-mapping (UP 200, UNKNOWN 400, DOWN 500, OUT_OF_SERVICE 503) sit under management.endpoints.health, a prefix with no bound key in Boot 3.4.12 or 3.5.4 metadata.
  confidence: high
- id: EV-G-017
  file: source/src/main/resources/application.yml
  symbol: env
  start_line: 104
  end_line: 106
  observation: management.info.env.enabled is true.
  confidence: high
- id: EV-G-018
  file: source/src/main/resources/application.yml
  symbol: probes
  start_line: 107
  end_line: 111
  observation: management.health.diskspace.enabled is false and management.health.probes.enabled is true (deprecated alias of management.endpoint.health.probes.enabled, read by the Boot ProbesCondition).
  confidence: high
- id: EV-G-019
  file: source/src/main/resources/application.yml
  symbol: management
  start_line: 1
  end_line: 111
  observation: application.yml declares no server.shutdown, no spring.lifecycle.timeout-per-shutdown-phase, no management.endpoint.* key (no health groups, no show-details at the bound path), no management.server.* key, and no management.health.mongo/db/mail/ping/livenessstate/readinessstate keys (script-verified absence).
  confidence: high
- id: EV-G-020
  file: source/src/main/resources/application-local.yml.example
  symbol: probes
  start_line: 39
  end_line: 50
  observation: 'Non-production example file: same exposure and base path; show-details and diskspace sit under management.health (management.health.show-details is unbound), probes alias true.'
  confidence: high
- id: EV-G-021
  file: source/src/test/resources/application-test.yml
  symbol: management
  start_line: 41
  end_line: 64
  observation: 'Test resource file (keys by line only): management block with the same exposure, base path, and management.endpoints.health keys as application.yml; the file also carries keys for another application context path and a Togglz block, and no Java test class loads it.'
  confidence: medium
- id: EV-G-022
  file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  symbol: MongoAutoConfiguration
  start_line: 23
  end_line: 30
  observation: MongoAutoConfiguration, MongoDataAutoConfiguration, MongoReactiveAutoConfiguration, MongoReactiveDataAutoConfiguration, DataSourceAutoConfiguration, and DataSourceTransactionManagerAutoConfiguration are excluded; the Mongo and DataSource health contributor auto-configurations are not excluded.
  confidence: high
- id: EV-G-023
  file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  symbol: mongoTemplateRef
  start_line: 32
  end_line: 32
  observation: Spring Data repositories bind to the meitemGoldenrecordMongoTemplate bean.
  confidence: high
- id: EV-G-024
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: meitemGoldenrecordMongoTemplate
  start_line: 40
  end_line: 70
  observation: '@Primary MongoTemplate bean meitemGoldenrecordMongoTemplate (golden record database) built on the meitemGoldenrecordFactory; this bean name becomes a member key of the mongo composite health contributor.'
  confidence: high
- id: EV-G-025
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: MongoClients.create
  start_line: 72
  end_line: 91
  observation: '@Primary MongoDatabaseFactory creates its own MongoClient from a connection string assembled from env-supplied prefix, host, and credentials; a missing host throws IllegalArgumentException during bean creation.'
  confidence: high
- id: EV-G-026
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: meitemDevMongoTemplate
  start_line: 93
  end_line: 117
  observation: Second MongoTemplate bean meitemDevMongoTemplate (MEITEM source database); with two MongoTemplate beans the Boot mongo health contributor is a composite with one MongoHealthIndicator per bean.
  confidence: high
- id: EV-G-027
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: MongoClients.create
  start_line: 119
  end_line: 138
  observation: MEITEM source MongoDatabaseFactory creates a separate MongoClient from env-supplied values; a missing host throws during bean creation.
  confidence: high
- id: EV-G-028
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: ApplicationRunner
  start_line: 140
  end_line: 154
  observation: ApplicationRunner calls collectionExists and createCollection for gr_stats_audit on the golden record template; exceptions are caught and logged as warnings, so startup continues.
  confidence: high
- id: EV-G-029
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: ApplicationRunner
  start_line: 156
  end_line: 170
  observation: ApplicationRunner performs the same collection check for ods_stats_audit; exceptions are caught and logged.
  confidence: high
- id: EV-G-030
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: setDaemon
  start_line: 172
  end_line: 202
  observation: ApplicationRunner starts a daemon thread warm-health-claims that warms three business health-claims caches (nutrition claim data); the runner returns immediately, so the warm-up does not delay the ready event.
  confidence: high
- id: EV-G-031
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java
  symbol: ConditionalOnProperty
  start_line: 21
  end_line: 35
  observation: simsDb2DataSource is a DriverManagerDataSource (no pool) created only when simsdb2.enabled is true; it is the only DataSource bean in source, so the Boot db health indicator exists only in that case.
  confidence: high
- id: EV-G-032
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java
  symbol: simsDb2JdbcTemplate
  start_line: 37
  end_line: 41
  observation: simsDb2JdbcTemplate is created under the same simsdb2.enabled condition.
  confidence: high
- id: EV-G-033
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java
  symbol: isAvailable
  start_line: 55
  end_line: 61
  observation: isAvailable reports only whether the optional DB2 JdbcTemplate bean exists; it does not contact DB2.
  confidence: high
- id: EV-G-034
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DivisionExpansionController.java
  symbol: /status
  start_line: 28
  end_line: 36
  observation: GET /api/v1/division-expansion/status returns HTTP 200 with available true or false from bean presence only; it is a configuration status endpoint, not a DB2 connectivity probe.
  confidence: high
- id: EV-G-035
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: JavaMailSender
  start_line: 31
  end_line: 39
  observation: EmailReportService requires a JavaMailSender bean by constructor injection.
  confidence: high
- id: EV-G-036
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: '@Lazy'
  start_line: 34
  end_line: 41
  observation: Kafka AdminClient bean is @Lazy and created with AdminClient.create; no health contributor wraps it.
  confidence: high
- id: EV-G-037
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: DEFAULT_API_TIMEOUT_MS_CONFIG
  start_line: 58
  end_line: 59
  observation: AdminClient request and default API timeouts are 30000 ms.
  confidence: high
- id: EV-G-038
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: kafkaAdminClient
  start_line: 65
  end_line: 66
  observation: KafkaMessageCountService injects the AdminClient lazily.
  confidence: high
- id: EV-G-039
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: '@PostConstruct'
  start_line: 91
  end_line: 95
  observation: '@PostConstruct startContinuousConsumers starts two daemon threads (kafka-listener-24h and kafka-listener-7d) per watched topic during bean initialization; a shared AtomicBoolean running flag controls their loops.'
  confidence: high
- id: EV-G-040
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: setDaemon
  start_line: 95
  end_line: 124
  observation: Each consumer thread is created with new Thread, setDaemon(true), and start(); no executor, no thread handle is retained for join.
  confidence: high
- id: EV-G-041
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: '@PreDestroy'
  start_line: 126
  end_line: 130
  observation: '@PreDestroy stopConsumers only sets running to false and logs; it does not call KafkaConsumer.wakeup, interrupt the threads, or wait for them.'
  confidence: high
- id: EV-G-042
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: running.get()
  start_line: 134
  end_line: 146
  observation: The 24h consumer loop runs while running is true, creates a KafkaConsumer in try-with-resources, resolves partitions through the AdminClient, and waits up to 30 s on listOffsets.
  confidence: high
- id: EV-G-043
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: consumer.poll
  start_line: 171
  end_line: 173
  observation: The tail loop polls with a 500 ms timeout and records the last poll time per topic in topicLastPollMs (in-memory only).
  confidence: high
- id: EV-G-044
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep(15_000)
  start_line: 212
  end_line: 222
  observation: On any exception while running, the 24h loop logs a warning, sleeps 15 s, and recreates the consumer; the thread exits only when running is false or on interrupt; consumer errors are not surfaced to any health contributor.
  confidence: high
- id: EV-G-045
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep(15_000)
  start_line: 301
  end_line: 311
  observation: The 7-day loop has the same catch, sleep 15 s, and restart behavior.
  confidence: high
- id: EV-G-046
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: describeTopics
  start_line: 314
  end_line: 324
  observation: Partition resolution calls describeTopics with a 30 s bounded wait and throws when the topic is missing.
  confidence: high
- id: EV-G-047
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: cacheFresh
  start_line: 328
  end_line: 358
  observation: Consumer catch-up state (topicCaughtUp) is exposed only as cacheFresh and refreshInProgress fields in API responses, not through any health contributor.
  confidence: high
- id: EV-G-048
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: SESSION_TIMEOUT_MS_CONFIG
  start_line: 570
  end_line: 594
  observation: Consumers use a random group id per instance (image-change-live- plus UUID), auto commit false, auto.offset.reset none, request and default API timeouts 30000 ms, session timeout 30000 ms, and max poll interval 300000 ms.
  confidence: high
- id: EV-G-049
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: newFixedThreadPool
  start_line: 49
  end_line: 53
  observation: A fixed pool of 8 daemon threads (hc-diff-worker) is a field initializer; source has no shutdown call or lifecycle hook for it.
  confidence: high
- id: EV-G-050
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: HealthClaimsComparisonService
  start_line: 36
  end_line: 45
  observation: Business class comparing product health claims (fields id, rank, derived, onpack) between data sources; the name refers to nutrition health claims, not application health checks.
  confidence: high
- id: EV-G-051
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java
  symbol: OdsHealthClaimsService
  start_line: 41
  end_line: 41
  observation: Business service that aggregates ODS product healthClaimsInfo data; not an application health check.
  confidence: high
- id: EV-G-052
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: health-claims-stats
  start_line: 354
  end_line: 374
  observation: GET /api/v1/item-overview/health-claims-stats and the sibling health-claims endpoints serve business nutrition claim statistics, not application health.
  confidence: high
- id: EV-G-053
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: ForkJoinPool
  start_line: 81
  end_line: 95
  observation: A ForkJoinPool is created per call for parallel ODS collection reads and shut down in a finally block.
  confidence: high
- id: EV-G-054
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: meitemDevMongoTemplate
  start_line: 28
  end_line: 29
  observation: ODS record reads use the meitemDevMongoTemplate (MEITEM source MongoDB client).
  confidence: high
- id: EV-G-055
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java
  symbol: permitAll
  start_line: 15
  end_line: 41
  observation: Custom SecurityFilterChain adds SessionAuthenticationFilter, permits /management/** and /test explicitly and every other path except /item-view, and redirects unauthenticated /item-view requests to the login page; the actuator health paths need no authentication.
  confidence: high
- id: EV-G-056
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationFilter.java
  symbol: getSession(false)
  start_line: 22
  end_line: 49
  observation: SessionAuthenticationFilter runs on every request in the security chain and calls request.getSession(false); it reads a user attribute only when a session already exists.
  confidence: high
- id: EV-G-057
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: /api/v1/golden-records
  start_line: 50
  end_line: 52
  observation: GoldenItemRecordController maps /api/v1/golden-records.
  confidence: high
- id: EV-G-058
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: health()
  start_line: 988
  end_line: 997
  observation: GET /api/v1/golden-records/health returns a static status UP map with HTTP 200 and checks no dependency.
  confidence: high
- id: EV-G-059
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/TestController.java
  symbol: /test
  start_line: 6
  end_line: 13
  observation: GET /test returns a constant string; it checks no dependency and is permitted without authentication.
  confidence: high
- id: EV-G-060
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java
  symbol: RestClient
  start_line: 28
  end_line: 28
  observation: Legacy EG enriched attributes calls use a RestClient built with defaults; no health contributor covers this target.
  confidence: high
- id: EV-G-061
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: RestClient
  start_line: 35
  end_line: 35
  observation: Legacy EG OAuth token calls use a RestClient built with defaults; no health contributor covers this target.
  confidence: high
- id: EV-G-062
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: RestClient
  start_line: 32
  end_line: 33
  observation: The GoldenRecord publish API client is a RestClient; no health contributor covers this target.
  confidence: high
- id: EV-G-063
  file: source/README.md
  symbol: management/health
  start_line: 159
  end_line: 159
  observation: Documentation names the local health URL under /msp-golden-record/management/health (documentation only).
  confidence: medium
- id: EV-G-064
  file: source/GOLDEN_RECORD_SETUP.md
  symbol: /management/health
  start_line: 118
  end_line: 118
  observation: Documentation lists GET /management/health as the application health endpoint (documentation only).
  confidence: medium
- id: EV-G-065
  file: application-context/application-architecture-context.yml
  symbol: readiness_withdrawal
  start_line: 52
  end_line: 57
  observation: Approved context requires graceful_shutdown and readiness_withdrawal (plus container_awareness, bounded_heap_strategy, runtime_observability) for the JVM runtime target on AKS.
  confidence: high
- id: EV-G-066
  file: application-context/application-architecture-context.yml
  symbol: aks-istio
  start_line: 224
  end_line: 229
  observation: Approved context places aks-istio in scope and states that Istio mesh participation is not established by repository evidence.
  confidence: high
```

## Evaluation Handoff Contract

Step 2 (assessment, task-reviewer) reads this inventory as its only authoritative input, evaluates cited evidence only and marks missing evidence not_assessed. Key decisions applied by the composer:

```yaml
key_decisions:
- K1 run meitem-golden-rec-stats-2026-11-12-001; repository_root source; workspace-relative evidence paths
- K2 snapshot from topic A (workspace_snapshot, 136 files, not recomputed)
- K3 all Step 1 agents ran as Claude Opus 5.5 (copilot)
- K8 shared-service production use filled per service; storage-blob test_configuration_only; ibm-db2 and smtp-mail not_declared_in_context
- 'K9 24 candidates: 4 production_dependency, 1 approved capability, 11 not_activated, 8 not_applicable'
- K10 confluent-kafka activated production_dependency through the normalized dependency ID confluent-kafka (approved_context_service_key; raw kafka-clients 3.7.0); no registry repository_patterns match literally and spring-kafka is absent (UNC-D-004, EG-D-002)
- 'K11 aks-istio activated approved_target_platform_capability, repository_verifiable_controls_only, integration unconfirmed in repository; execution_platform: aks mapped to runtime_platform: aks'
- 'K12 dependency_standard_gaps ibm-db2 (conditional on simsdb2.enabled) and smtp-mail, entry_missing; rule: confirmed network-reached dependencies without a registry entry get a gap, in-process libraries do not'
- 'K14 no architecture conflict: DB2 read-only and optional, MongoDB authoritative, Kafka consumer-only as declared; architecture_conflicts []'
- K15 Kafka scenario independent_regional_active_active, KAFKA-SCENARIO-006 consistent, stateless_consumer, multi_active approved_context, kafka_backed_state none, architecture_confirmation_required false
- K16 atlas_kafka_scenario consistent; deployed_topology_verified false
- K17 Cosmos variant resolution not_applicable
- K18 mongodb_scope_bindings MDB-INT-001 and MDB-INT-002 (native_mongodb, in_scope)
- 'K23 health emphasis: ### Health and Probe Inventory and ### Health Probe Control Catalog for Step 2 (65 controls with standard_load_status); EG-G-001 is the external probe and termination gap'
- K24-K28 18 headings, stable IDs, discovery vocabulary, no credential, address or disabled-domain content, LF UTF-8
```

```yaml
handoff:
  artifact_role: authoritative_inventory
  next_phase: evaluation
  next_agent: task-reviewer
  re_inventory_allowed: false
  source_validation_mode: cited_evidence_only
  missing_evidence_status: not_assessed
  infrastructure_assessment_allowed: false
  pcf_findings_allowed: false
```
