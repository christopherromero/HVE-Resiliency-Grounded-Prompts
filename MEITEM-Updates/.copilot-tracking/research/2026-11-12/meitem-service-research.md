<!-- markdownlint-disable-file -->
# Spring Boot Active-Active Application Inventory

Authoritative Step 1 inventory for meitem-service (assessment run meitem-service-2026-11-12-001). This artifact is discovery only. It composes seven topic research documents (A-G) under the composer decisions K1-K27, keeps every topic evidence, evidence-gap and uncertainty record with its original identifier, and separates approved architecture context from repository-observed behavior. The user asked for health emphasis; see `### Health and Probe Inventory` and `### Health Probe Control Catalog for Step 2` under `## Health and Traffic Eligibility`.

## Inventory Metadata

Run identity, snapshot, assessment scope, supplied context and input provenance. Evidence paths are workspace-relative; the application source root is `source`.

```yaml
schema_version: '1.1'
assessment_run_id: meitem-service-2026-11-12-001
phase: inventory
inventory_status: complete
inventory_agent: task-researcher
repository_root: source
re_inventory_required: false
task_slug: meitem-service
run_date: '2026-11-12'
generated_at: '2026-11-12T23:30:00Z'
inventory_artifact: .copilot-tracking/research/2026-11-12/meitem-service-research.md
handoff_summary: .copilot-tracking/research/handoffs/01-inventory-summary.yml
evidence_path_convention: Evidence file paths are workspace-relative exactly as the topic documents recorded them (source/..., application-context/..., grounding/..., tools/..., prompts/...); repository_root names the application source root.
evidence_id_convention: EV-<topic letter>-NNN evidence items, EG-<topic>-NNN evidence gaps, UNC-<topic>-NNN uncertainties; topic letters A-G identify the topic research document; IDs are stable and never renumbered.
line_number_convention: start_line/end_line are 1-based and were computed by script against the raw source bytes; original_line_range.status is exact unless marked advisory.
agent_model: Claude Opus 5.5 (copilot)
agent_model_scope: orchestrator, topic subagents A-G and the composer
composition: seven topic research documents (A-G) composed under composer decisions K1-K27
```

### Assessment Snapshot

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

### Assessment Scope Resolution

The scope context and the scope schema are distinct artifacts and both validated. Only `application_code` and `application_configuration` are enabled; disabled-domain files are recorded as presence only.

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

```yaml
assessment_scope_validation_checks:
- check: context_document_type
  expected: assessment_scope_context
  observed: assessment_scope_context
  result: passed
  evidence: EV-A-001
- check: schema_document_type
  expected: assessment_scope_schema
  observed: assessment_scope_schema
  result: passed
  evidence: EV-A-008
- check: schema_version_alignment
  expected: 1.1.0
  observed: 1.1.0
  result: passed
  evidence:
  - EV-A-001
  - EV-A-008
- check: context_lifecycle_status
  expected: active
  observed: active
  result: passed
  evidence: EV-A-001
- check: domain_status_allowed:application_code
  expected:
  - enabled
  - disabled
  observed: enabled
  result: passed
  evidence:
  - EV-A-002
  - EV-A-009
- check: domain_status_allowed:application_configuration
  expected:
  - enabled
  - disabled
  observed: enabled
  result: passed
  evidence:
  - EV-A-002
  - EV-A-009
- check: domain_status_allowed:container_build
  expected:
  - enabled
  - disabled
  observed: disabled
  result: passed
  evidence:
  - EV-A-002
  - EV-A-009
- check: domain_status_allowed:cicd_pipeline
  expected:
  - enabled
  - disabled
  observed: disabled
  result: passed
  evidence:
  - EV-A-002
  - EV-A-009
- check: domain_status_allowed:deployment_configuration
  expected:
  - enabled
  - disabled
  observed: disabled
  result: passed
  evidence:
  - EV-A-002
  - EV-A-009
- check: domain_status_allowed:frontend_application
  expected:
  - enabled
  - inventory_only
  - disabled
  observed: disabled
  result: passed
  evidence:
  - EV-A-002
  - EV-A-009
- check: domain_status_allowed:infrastructure_as_code
  expected:
  - disabled
  - inventory_only
  - findings_enabled
  observed: disabled
  result: passed
  evidence:
  - EV-A-002
  - EV-A-009
- check: domain_status_allowed:deployed_infrastructure
  expected:
  - disabled
  observed: disabled
  result: passed
  evidence:
  - EV-A-002
  - EV-A-009
- check: no_undeclared_domains
  expected: []
  observed: []
  result: passed
  evidence: EV-A-002
- check: finding_selection_mode_allowed
  expected:
  - all_priorities
  - priority_filter
  observed: all_priorities
  result: passed
  evidence:
  - EV-A-005
  - EV-A-012
- check: include_priorities_allowed_and_unique
  expected:
  - P0
  - P1
  - P2
  - P3
  observed:
  - P0
  - P1
  - P2
  - P3
  result: passed
  evidence:
  - EV-A-005
  - EV-A-012
- check: testing_output_mode_allowed
  expected:
  - full
  - summary
  - roadmap_only
  - hidden
  observed: hidden
  result: passed
  evidence:
  - EV-A-006
  - EV-A-011
- check: testing_output_booleans
  expected: boolean for show_test_findings, show_test_code, show_validation_commands, show_acceptance_criteria, show_validation_evidence, include_consolidated_validation_strategy
  observed:
    show_test_findings: true
    show_test_code: false
    show_validation_commands: false
    show_acceptance_criteria: false
    show_validation_evidence: false
    include_consolidated_validation_strategy: false
  result: passed
  evidence:
  - EV-A-006
  - EV-A-011
- check: classification_output_section_order
  expected:
  - resiliency
  - non_resiliency
  observed:
  - resiliency
  - non_resiliency
  result: passed
  evidence:
  - EV-A-007
  - EV-A-013
- check: classification_output_priority_order
  expected:
  - P0
  - P1
  - P2
  - P3
  observed:
  - P0
  - P1
  - P2
  - P3
  result: passed
  evidence:
  - EV-A-007
  - EV-A-013
- check: classification_output_include_flags_boolean
  expected: boolean
  observed:
    include_resiliency_findings: true
    include_non_resiliency_findings: true
  result: passed
  evidence:
  - EV-A-007
  - EV-A-013
- check: external_configuration_sources_type
  expected: list (schema default [])
  observed: []
  result: passed
  evidence:
  - EV-A-004
  - EV-A-015
assessment_scope_validation_observations:
- observation: report_preferences.finding_classification_output contains key(s) not declared by the schema finding_classification_output block
  keys:
  - non_resiliency_allowed_priorities
  value:
  - P2
  - P3
  treated_as: presentation preference echoed for Step 3B; not a validation error because the schema declares no closed-key rule for this block
  evidence:
  - EV-A-007
  - EV-A-013
- observation: scope_rules block is present in the context and has no corresponding declaration in the schema
  keys:
  - deployed_infrastructure_findings_allowed
  - externally_owned_assets
  - missing_context_behavior
  - pcf_findings_allowed
  - repository_owned_only
  - unknown_ownership_behavior
  treated_as: governance statements consistent with copilot-instructions (repository-owned only, PCF historical only, deployed infrastructure excluded)
  evidence:
  - EV-A-003
- observation: include_verified_controls is false; schema default is true
  treated_as: explicit allowed boolean override
  evidence:
  - EV-A-005
  - EV-A-012
```

```yaml
disabled_domain_presence:
  container_build:
    file_count: 1
    paths:
    - source/Dockerfile
  cicd_pipeline:
    file_count: 15
    paths:
    - source/Jenkinsfile
    - source/.github/workflows/build-on-commit.yml
    - source/.github/workflows/deploy-nonprod.yml
    - source/.github/workflows/deploy-prod.yml
    - source/.github/workflows/nightly_veracode_scan.yml
    - source/.github/workflows/oneclick-cicd-nonprod.yml
    - source/Actionsfile/dev
    - source/Actionsfile/dev2
    - source/Actionsfile/dev3
    - source/Actionsfile/dev4
    - source/Actionsfile/perf1
    - source/Actionsfile/prod
    - source/Actionsfile/qa1
    - source/Actionsfile/qa2
    - source/Actionsfile/stage
  deployment_configuration:
    file_count: 1
    paths:
    - source/Scripts/deploy_status_check.sh
  apim_gateway_definitions:
    file_count: 48
    paths:
    - source/apim/azure/east-us
    - source/apim/azure/west-us
disabled_domain_mapping:
  container_build: source/Dockerfile
  cicd_pipeline: source/Jenkinsfile, source/.github/workflows/*, source/Actionsfile/*
  deployment_configuration: source/Scripts/* (deployment script)
  apim_gateway_definitions: source/apim/** (APIM API definitions and vars; owning disabled domain is a composer decision)
content_policy: presence only; contents not quoted and no runtime behavior derived
```

### Supplied Architecture Context

Approved application architecture context 1.0.0 (lifecycle approved). No solution architecture context was supplied. Context declarations are recorded separately from repository evidence.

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

```yaml
context_validation_checks:
- check: document_type
  expected: application_architecture_context
  observed: application_architecture_context
  result: passed
  evidence: EV-A-016
- check: document_schema_version
  expected: 3.1.0 (present)
  observed: 3.1.0
  result: passed
  evidence: EV-A-016
- check: document_lifecycle_status
  expected: approved
  observed: approved
  result: passed
  evidence: EV-A-016
- check: metadata_lifecycle_status
  expected: approved
  observed: approved
  result: passed
  evidence: EV-A-017
- check: metadata_context_owner_present
  expected: resolved value
  observed: MEITEM Team
  result: passed
  evidence: EV-A-017
- check: metadata_approved_by_present
  expected: resolved value
  observed: MEITEM Team
  result: passed
  evidence: EV-A-017
- check: metadata_approved_at_present
  expected: resolved value
  observed: '2026-11-12'
  result: passed
  evidence: EV-A-017
- check: metadata_version_present
  expected: resolved value
  observed: 1.0.0
  result: passed
  evidence: EV-A-017
- check: metadata_application_name_present
  expected: resolved value
  observed: MEITEM (Merchandising Item)
  result: passed
  evidence: EV-A-017
- check: metadata_repository_name_present
  expected: resolved value
  observed: meitem-service
  result: passed
  evidence: EV-A-017
- check: metadata_approval_reference
  expected: optional (not required by KAFKA-OPERATING-SCENARIO or the Atlas validator)
  observed: not_provided
  result: observation
  evidence: EV-A-017
  note: approval_reference is not_provided; approvals are recorded by approved_by/approved_at only and are not independently verified
- check: metadata_sample_only
  expected: false
  observed: false
  result: passed
  evidence: EV-A-017
- check: metadata_source_state_is_illustrative
  expected: false
  observed: false
  result: passed
  evidence: EV-A-017
- check: context_id_field
  expected: not required (KAFKA-OPERATING-SCENARIO context_contract.notes)
  observed: absent
  result: passed
  evidence:
  - EV-A-017
  - EV-A-142
- check: kafka_policy_required_context_fields
  expected: all present
  observed: all present
  result: passed
  evidence:
  - EV-A-143
- check: kafka_scenario_policy_id
  expected: KAFKA-OPERATING-SCENARIO
  observed: KAFKA-OPERATING-SCENARIO
  result: passed
  evidence: EV-A-026
- check: expected_scenario_rule_exists
  expected:
  - KAFKA-SCENARIO-001
  - KAFKA-SCENARIO-002
  - KAFKA-SCENARIO-003
  - KAFKA-SCENARIO-004
  - KAFKA-SCENARIO-005
  - KAFKA-SCENARIO-006
  observed: KAFKA-SCENARIO-006
  result: passed
  evidence:
  - EV-A-026
  - EV-A-150
- check: kafka_source_scenario_supported
  expected: &id001
  - active_standby
  - independent_regional_active_active
  - database_independent_kafka
  - unresolved
  observed: active_standby
  result: passed
  evidence: EV-A-026
- check: kafka_source_regional_processing_model_supported
  expected: &id002
  - single_active
  - multi_active
  - unresolved
  observed: single_active
  result: passed
  evidence: EV-A-026
- check: kafka_source_stretched_cluster_false
  expected: false
  observed: false
  result: passed
  evidence: EV-A-026
- check: kafka_source_cluster_per_region_true
  expected: true
  observed: true
  result: passed
  evidence: EV-A-026
- check: kafka_target_scenario_supported
  expected: *id001
  observed: independent_regional_active_active
  result: passed
  evidence: EV-A-026
- check: kafka_target_regional_processing_model_supported
  expected: *id002
  observed: multi_active
  result: passed
  evidence: EV-A-026
- check: kafka_target_stretched_cluster_false
  expected: false
  observed: false
  result: passed
  evidence: EV-A-026
- check: kafka_target_cluster_per_region_true
  expected: true
  observed: true
  result: passed
  evidence: EV-A-026
- check: kafka_source_active_standby_single_active
  expected: single_active
  observed: single_active
  result: passed
  evidence:
  - EV-A-026
  - EV-A-144
- check: kafka_target_iraa_multi_active_independent
  expected: multi_active + independent_regional_clusters
  observed: multi_active + independent_regional_clusters
  result: passed
  evidence:
  - EV-A-026
  - EV-A-144
- check: deployment_vs_kafka_validated_independently
  expected: separate values
  observed:
    deployment_target: active_active
    kafka_target: independent_regional_active_active
  result: passed
  evidence:
  - EV-A-020
  - EV-A-026
- check: atlas_contract_validator
  expected: exit 0 and resolution_status consistent
  observed:
    exit_code: 0
    resolution_status: consistent
    errors: []
  result: passed
  evidence:
  - EV-A-195
  - EV-A-025
- check: scope_required_common_fields
  expected:
  - contract_version
  - default_scope
  - canonical_key_source
  - services
  observed:
  - contract_version
  - default_scope
  - canonical_key_source
  - services
  result: passed
  evidence: EV-A-030
- check: scope_service_keys_canonical (SCOPE-006)
  expected: every key is a registry ID
  observed:
  - databricks
  - elasticsearch
  result: failed
  evidence:
  - EV-A-043
  - EV-A-044
  - EV-A-137
- check: scope_service_entry_required_fields
  expected:
  - assessment_scope
  - rationale
  - scope_owner
  observed: all present
  result: passed
  evidence:
  - EV-A-135
- check: scope_values_valid
  expected:
  - in_scope
  - out_of_scope
  - informational_only
  - architecture_only
  observed: all valid
  result: passed
  evidence:
  - EV-A-133
- check: dependency_expectations_keys_canonical_and_status_allowed
  expected: registry IDs with allowed statuses
  observed:
    noncanonical: []
    bad_status: []
  result: passed
  evidence:
  - EV-A-049
  - EV-A-048
- check: platform_capability_expectations_keys_canonical_and_status_allowed
  expected: registry IDs with allowed statuses
  observed:
    noncanonical: []
    bad_status: []
  result: passed
  evidence:
  - EV-A-050
  - EV-A-048
- check: runtime_expectations_grounding_vs_registry
  expected:
    path: grounding/dependencies/jvm-runtime-resiliency.md
    version: 1.1.0
  observed:
    path: grounding/dependencies/jvm-runtime-resiliency.md
    version: 1.0.0
  result: observation
  evidence:
  - EV-A-018
  - EV-A-116
  note: context grounding version differs from registry standard version; registry is the single authority for loading
```

### Input Artifacts

```yaml
input_artifacts:
- path: application-context/assessment-scope-context.yml
  sha256: 31ab1c53f91688dffe5c7f3ce11bc639496148bb8e0c7723d6c9ead9b5f4764a
  size_bytes: 1970
- path: grounding/governance/assessment-scope-schema.yml
  sha256: 9dce01ff03ea76aa633de9a9d301f5cc926686e3fc491acba02d3607f12cd275
  size_bytes: 6181
- path: application-context/application-architecture-context.yml
  sha256: 43bc96952b00bf84d36a0c3ff29639b9227fd9cb6a236fabd7debf6b7f83e0b6
  size_bytes: 15188
- path: application-context/assessment-context.md
  sha256: 75068cfbfc5994a365b795f19173d2f8ec8926c9bbc3a68b69327250b934383a
  size_bytes: 379
- path: application-context/reference-architecture-registry.yml
  sha256: abf1950649e75b386bcf509743ad26a07bf30b1871dbfae16d0961c02581068e
  size_bytes: 11157
- path: application-context/designs/Atlas-design.md
  sha256: 3bed1d14782e811345e97910041ace2c21aab28f851d2bc0dce024df5d1efa7a
  size_bytes: 7779
- path: application-context/designs/Kafka-design.md
  sha256: d5d748d9897b25a7d264ce3d1fb00a8a78c81ddbe428f8272287b6e8adccb02a
  size_bytes: 5663
- path: application-context/designs/Processing-design.md
  sha256: 3f6ed42ddf53d924fca6777ab8ed5f254ff3c5dacc9a88611a9d5685de471e32
  size_bytes: 7198
- path: grounding/registry/dependency-standard-registry.yml
  sha256: 7300787783c088eb50bcdbf7a3e4b6750c030f5a84dd2177edcd12ff801c6913
  size_bytes: 25100
- path: grounding/registry/assessment-domain-standard-registry-additions.yml
  sha256: 4d961cee433c29670bc7944b9db923c957ef2fa6d255b794c38fe2953ab14eab
  size_bytes: 2278
- path: grounding/governance/shared-service-assessment-scope-schema.yml
  sha256: 9f96c76157917adf72659123d4ab7d6296a5e42d32b802d60f0c4e422d90fd1b
  size_bytes: 5729
- path: grounding/governance/kafka-operating-scenario-policy.yml
  sha256: f7e1524055f46d3203226bab7c8e5aad9ef84da09e98c7ee9241d2b8c73ba3c8
  size_bytes: 19220
- path: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  sha256: fb4a764254eabf9b08cd09e8d87ba64d0e1efdacc8ac9ecbabeb4e99c7ad34aa
  size_bytes: 7033
- path: grounding/governance/external-configuration-resolution-policy.yml
  sha256: f6a1ad2947933f35ba4b36915d3e7af457d6e1001a6455f638867984bfff20b4
  size_bytes: 9539
- path: grounding/governance/phase-handoff-schema.yml
  sha256: 5cf2c9aee5a1d2f483cf8762df24bbde91c94fa86585507da8de6a08260d76ae
  size_bytes: 7948
- path: grounding/governance/resiliency-finding-qualification-policy.yml
  sha256: 86605bbd8185acf1f7f2f8c0c3b3bc8de9631697b47ca7f07f5e55e7dabdf798
  size_bytes: 4862
- path: grounding/governance/shared-service-operating-model-policy.yml
  sha256: abb81fb4862314b966f2879f7290c32000fc17e0c82440870db35f2ec7dfdf77
  size_bytes: 4430
- path: grounding/governance/cosmos-mongodb-variant-policy.yml
  sha256: 4d11a62b87d0c7ba1d566f00bb2f9fd9bb6a1cb9c9f569f7dea44ca5d1970ff3
  size_bytes: 9869
- path: grounding/exclusions/pcf-code-assessment-exclusion.md
  sha256: 475b9380c4a2397cf07362d7f02bc282c49f9e7aaef44651176243c15e816a5e
  size_bytes: 929
- path: application-context/config-mirrors/README.md
  sha256: 76eeb874836033ddc11ed80ba2b12f8f7212c927479f4a5b1ee7abad4bd88db8
  size_bytes: 3792
- path: tools/validate_atlas_kafka_scenario.py
  sha256: 58b49f6476067f0044c7f28203a3268e933f09df96dfc271c14b5730bfa70874
  size_bytes: 9877
- path: tools/validate_external_configuration_sources.py
  sha256: 3b0ad24a4502b77ce86347cd1ebef37c047d982f2b6a78c8b3aba97e131feefb
  size_bytes: 16959
- path: prompts/01-create-inventory-hve-task-researcher.prompt.md
  sha256: 662e32011acbb61a09fe1ecf7e7191bc0cbccbb7d979cde8f58a5fb309524ed3
  size_bytes: 54753
- path: .github/copilot-instructions.md
  sha256: 61e2ef62aafd3412fc7202002839c964cc559c56d6232bbfe862033fc9882dcd
  size_bytes: 23684
- path: .github/prompts/01-inventory.prompt.md
  sha256: 6d2ad6f8b134240a29f85fb6eefb9ce48b08314f1b2e3036d6ecee271d9c3bf3
  size_bytes: 4530
- path: grounding/master/springboot-aks-active-active-master.md
  sha256: 95af24d103115b45b37e80ea3af07ff4aa8c460db272dff62c9f4087566c0e63
  size_bytes: 132156
- path: .copilot-tracking/research/subagents/2026-11-12/01-composer-decisions.md
  sha256: 3df5b3f150292df22238f94c1abb106c4291233e061f8b7a0425a2433c324824
  size_bytes: 17618
```

### Topic Research Documents

```yaml
topic_research_documents:
- topic: A
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-service-topic-A-research.md
  subject: governance, context, registry, scope, scenario policy, snapshot, external configuration, PCF, workloads
  sha256: 0b4215f309c7c3ad0725ec96bc1823dbc27270e2808b5f5f7963fe968995356a
  size_bytes: 244333
- topic: B
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-service-topic-B-research.md
  subject: build, runtime, configuration, observability, security, feature flags, JVM
  sha256: 171ec04e1a111932acea9225b6a59ae37a3bb7fb6b8ab4fbec91b43c2973049d
  size_bytes: 244660
- topic: C
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-service-topic-C-research.md
  subject: data stores (MongoDB, IBM Db2), state, consistency, identity
  sha256: 9f96606b119aac464a467a86e4081509fc74d7dc240f83165510e72e9193568d
  size_bytes: 95648
- topic: D
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-service-topic-D-research.md
  subject: Kafka, scenario inputs, Atlas-Kafka joint facts, external side effects
  sha256: 4ba222e944aee3ff693580661dd10ec4e6c05a648cb641ed30bdcf694e183fb1
  size_bytes: 86276
- topic: E
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-service-topic-E-research.md
  subject: HTTP inbound and outbound, APIM, tests
  sha256: 21918f06f3abbb84bf6f5aac59dd6a699767004beac6d03b2f68b64fbe85189c
  size_bytes: 132837
- topic: F
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-service-topic-F-research.md
  subject: Blob Storage, async, scheduling, lifecycle, regional awareness, local state
  sha256: bce660b8696fd76a46a87aa61e7ba1591a7c99d414a2ada5baecb290233efd9b
  size_bytes: 98850
- topic: G
  path: .copilot-tracking/research/subagents/2026-11-12/meitem-service-topic-G-research.md
  subject: health checks, probes, traffic eligibility, graceful shutdown
  sha256: d25ee1b71343e32689171a79dbc6cb185dbdd82d5180a18cc2d12a2dc50b93eb
  size_bytes: 92624
```

```yaml
topic_A_inputs_read:
- application-context/assessment-scope-context.yml
- grounding/governance/assessment-scope-schema.yml
- application-context/application-architecture-context.yml
- application-context/assessment-context.md
- application-context/reference-architecture-registry.yml
- application-context/designs/Atlas-design.md
- application-context/designs/Kafka-design.md
- application-context/designs/Processing-design.md
- grounding/registry/dependency-standard-registry.yml
- grounding/registry/assessment-domain-standard-registry-additions.yml
- grounding/governance/shared-service-assessment-scope-schema.yml
- grounding/governance/kafka-operating-scenario-policy.yml
- grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
- grounding/governance/external-configuration-resolution-policy.yml
- grounding/governance/phase-handoff-schema.yml
- grounding/governance/resiliency-finding-qualification-policy.yml
- grounding/governance/shared-service-operating-model-policy.yml
- grounding/governance/cosmos-mongodb-variant-policy.yml
- grounding/exclusions/pcf-code-assessment-exclusion.md
- application-context/config-mirrors/README.md
- tools/validate_atlas_kafka_scenario.py
- tools/validate_external_configuration_sources.py
- prompts/01-create-inventory-hve-task-researcher.prompt.md
- .github/copilot-instructions.md
```

```yaml
topic_c_metadata:
  topic: C
  title: 'Data stores: MongoDB (primary/secondary) and IBM Db2 (JDBC); state, consistency, concurrency, identity'
  assessment_workspace: meitem-service-11122026
  repository_root: source
  phase: inventory
  evidence_id_prefix: EV-C-
  governing_inputs_read:
  - .github/copilot-instructions.md
  - prompts/01-create-inventory-hve-task-researcher.prompt.md
  - grounding/dependencies/springboot-mongodb.md
  - grounding/governance/shared-service-assessment-scope-schema.yml
  - grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  - application-context/application-architecture-context.yml
  - application-context/designs/Atlas-design.md
  - application-context/designs/Processing-design.md
  scan_method: os.walk filesystem scans (gitignore not honored) plus script-verified anchor ranges
  scanned_file_count: 1582
  main_java_file_count: 1430
  disabled_domain_files_used: none (container, CI/CD, deployment and APIM files were not inspected for this topic)
```

```yaml
topic_e_metadata:
  topic: E
  topic_title: HTTP inbound and outbound, APIM, test inventory
  assessment_date: '2026-11-12'
  repository_root: source
  assessment_snapshot_type: workspace_snapshot
  git_metadata_present: false
  discovery_method:
  - os.walk over source/ excluding .git, build, .gradle, target, out
  - comment-stripped regex scans for annotations and call sites
  - anchor-resolved evidence ranges verified against raw file lines by script
  counts:
    main_java_files: 1430
    controller_classes: 67
    rest_mapping_annotations: 261
    graphql_query_mappings: 1
    webclient_builder_or_create_sites: 22
    block_calls_without_duration: 32
    block_calls_with_duration: 0
    block_files: 21
    test_java_files: 412
    live_test_annotations: 7827
    evidence_items: 121
  disabled_domain_handling: 'apim/ API definitions, Dockerfile, Jenkinsfile, Actionsfile, Scripts: presence and counts only'
  ownership_boundaries:
    kafka_producer_consumer: topic D
    mongo_db2_state: topic C
    azure_blob_clients: topic F
    health_and_probes: topic G
    configuration_absence_inventory: topic B
    governance_registry_scope: topic A
```

```yaml
topic_f_scope:
  topic: F
  subjects:
  - azure_blob_storage
  - async_and_executors
  - scheduling
  - lifecycle_startup_shutdown
  - regional_and_standby_awareness
  - local_in_memory_state
  assessed_root: source
  scan_basis:
    production_java_root: source/src/main/java
    production_java_files_walked: 1430
    resource_root: source/src/main/resources
    excluded_directories:
    - .git
    - build
    - .gradle
    - target
    - out
    - bin
    comment_handling: line and block comments stripped before annotation and call counting
    gitignore_note: workspace search honors source/.gitignore (hides *.properties, *.xml); counts and absence claims use os.walk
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
      - region: eastus
        role: disaster_recovery
        processing_state: standby
    target_deployment:
      operating_model: active_active
      traffic_model: multi_active
      regions:
      - westus2
      - westus
      artifact: same artifact across regions
    storage_blob_scope: in_scope
    storage_blob_rationale: Repository-owned Azure Blob Storage integration for item images and documents (azure-storage-blob)
    note: Approved intent is echoed for orientation only and is kept separate from repository observations below.
```

```yaml
topic_g_scope:
  topic: G
  subjects:
  - actuator presence and version
  - management configuration
  - probe groups
  - health contributors
  - custom health endpoints
  - management endpoint security exposure
  - graceful shutdown and readiness withdrawal
  - health tests
  - health control catalog for Step 2
  configuration_files_parsed:
  - source/src/main/resources/ESAPI.properties
  - source/src/main/resources/Enrichment/DQRuleMessages.yml
  - source/src/main/resources/Enrichment/lookup.yml
  - source/src/main/resources/application-oauth2.properties
  - source/src/main/resources/application.yml
  - source/src/main/resources/division.service.properties
  - source/src/main/resources/errorMessages.properties
  - source/src/main/resources/item.query.properties
  - source/src/main/resources/itemv1.query.properties
  - source/src/main/resources/sql/itemcost.query.properties
  - source/src/main/resources/sql/itemdetail.properties
  - source/src/test/resources/application-test.yml
  - source/src/test/resources/item.query.properties
  - source/src/test/resources/itemv1.query.properties
  configuration_files_parsed_count: 14
  test_java_files_scanned: 412
  live_test_annotations_after_comment_strip: 7827
  disabled_domain_presence_only:
  - source/Dockerfile
  - source/Jenkinsfile
  - source/Actionsfile/*
  - source/.github/workflows/*
  - source/Scripts/deploy_status_check.sh
  - source/apim/**
  disabled_domain_note: source/Scripts/deploy_status_check.sh exists (1490 bytes); its contents were not used to derive probe or deployment facts.
```

### Phase Handoff Schema Reference

```yaml
phase_handoff_schema_reference:
  path: grounding/governance/phase-handoff-schema.yml
  schema_id: ASSESSMENT-PHASE-HANDOFF
  schema_version: 1.4.0
  inventory_handoff_path: .copilot-tracking/research/handoffs/01-inventory-summary.yml
  required_common_sections:
  - phase_metadata
  - authority
  - input_artifacts
  - output_artifacts
  - key_decisions
  - unresolved_items
  - next_phase
  inventory_required_sections:
  - application_profile
  - dependency_summary
  - repository_observed_interactions
  - scenario_summary
  - inventory_exceptions
  phase_metadata_required:
  - schema_id
  - schema_version
  - phase
  - phase_order
  - assessment_run_id
  - generated_at
  - generation_status
  next_phase_required:
  - phase
  - required_authoritative_inputs
  - handoff_summary_path
  additional_preserve_blocks:
    shared_service_assessment_scope_handoff:
    - service_key
    - assessment_scope
    - scope_source
    - rationale
    - scope_owner
    - production_use_status
    - conflicts
    mongodb_provider_and_atlas_handoff:
    - mongodb_scope_bindings
    - atlas_kafka_scenario
    external_configuration_resolution_handoff: preserve list at EV-A-174
  validation_required_checks:
  - handoff_file_exists
  - schema_identity_matches
  - source_artifacts_identified
  - counts_reconcile
  - stable_ids_preserved
  - unresolved_items_preserved
  - no_new_findings_or_decisions
  - next_phase_inputs_identified
  evidence:
  - EV-A-169
  - EV-A-170
  - EV-A-171
  - EV-A-172
  - EV-A-173
  - EV-A-175
  - EV-A-176
  - EV-A-174
  - EV-A-177
```

## Application Profile

One deployable workload: a Java 17 Spring Boot 3.3.4 service built with Gradle (single project `meitem-service`). The runtime platform `aks` comes from approved context and is labelled with that provenance. Frontend detection was skipped by scope.

```yaml
application_profile:
  application_name: meitem-service
  context_application_name: MEITEM (Merchandising Item)
  language: java
  java_version: '17'
  framework: spring-boot
  framework_version: 3.3.4
  framework_version_basis: org.springframework.boot Gradle plugin 3.3.4 (io.spring.dependency-management 1.0.15.RELEASE)
  build_tool: gradle
  runtime_platform: aks
  runtime_platform_provenance: approved_context
  runtime_platform_basis: approved context runtime_expectations.jvm-runtime execution_platform aks (source and target); not observed in repository-owned enabled-domain files
  repository_root: source
  modules:
  - meitem-service (single Gradle project)
  frontend:
    detection_status: skipped_by_scope
    framework: none
    framework_version: unknown
    version_basis: unknown
    data_layers: []
    ssr_detected: unknown
    ssr_mode: none
    basis: frontend_application disabled; os.walk found no package.json under source/
  evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-019
  - EV-A-215
  - EV-A-018
```

```yaml
workloads:
- id: backend
  kind: service
  language: java
  framework: spring-boot
  root: source
  evidence:
  - EV-A-214
  - EV-A-215
  - EV-A-198
  - EV-A-199
workload_detection:
  gradle_build_files:
  - source/build.gradle
  - source/settings.gradle
  settings_includes: []
  springbootapplication_classes:
  - source/src/main/java/com/albertsons/meitem/MeitemApplication.java:12
  pom_xml: []
  package_json: []
  frontend_detection: skipped_by_scope (frontend_application disabled); os.walk found no package.json under source/
  multiple_workload_exception: false
  basis: os.walk over source/ excluding .git, .gradle, build, node_modules, out, target
```

### Build and Bootstrap

```yaml
build_profile:
  build_tool: gradle
  gradle_wrapper_version: 7.6.1
  project_name: meitem-service
  group: com.albertsons.meitem
  version: 0.0.1-SNAPSHOT
  java_source_compatibility: '17'
  java_target_compatibility: '17'
  gradle_toolchain_declared: false
  spring_boot_plugin_version: 3.3.4
  dependency_management_plugin_version: 1.0.15.RELEASE
  other_plugins:
  - java
  - jacoco
  - org.sonarqube 3.4.0.2513
  - com.gorylenko.gradle-git-properties 2.4.1
  - org.springdoc.openapi-gradle-plugin 1.8.0
  jvm_flags_in_enabled_domain_files: none for the application runtime; only -Xmx8192m for the SonarQube analysis JVM in build.gradle
  disabled_domain_build_files_presence_only:
  - path: source/Dockerfile
    excluding_domain: container_build
  - path: source/Jenkinsfile
    excluding_domain: cicd_pipeline
  - path: source/Actionsfile/ (9 files)
    excluding_domain: cicd_pipeline
  - path: source/.github/workflows/ (5 files)
    excluding_domain: cicd_pipeline
  - path: source/Scripts/deploy_status_check.sh
    excluding_domain: deployment_configuration
  - path: source/apim/azure/** (east-us and west-us vars.yml + swagger.yml)
    excluding_domain: deployment_configuration
  evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-003
  - EV-B-019
  - EV-B-020
  - EV-B-017
  - EV-B-018
  - EV-B-016
```

```yaml
application_bootstrap:
  main_class: com.albertsons.meitem.MeitemApplication
  file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java
  annotations:
  - '@SpringBootApplication(exclude = {LiquibaseAutoConfiguration.class})'
  - '@Configuration'
  - '@EnableAspectJAutoProxy(proxyTargetClass = true)'
  - '@EnableScheduling'
  - '@EnableAsync'
  - '@EnableRetry'
  scan_base_packages: default (com.albertsons.meitem and subpackages)
  enable_caching: false
  enable_kafka_location: KafkaConsumerConfig and KafkaPublishConfig
  enable_mongo_repositories_location: MongoConfig and MongoConfigSecondary
  enable_jpa_repositories: false
  enable_async_also_on: AsyncConfig
  command_line_runners:
  - DB2HealthCheck (opens one DataSource connection at startup and logs the outcome)
  evidence_ref: EV-B-021
```

```yaml
configuration_class_index:
  directory: source/src/main/java/com/albertsons/meitem/configuration
  class_count: 39
  classes:
  - class: APIMConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/APIMConfig.java
    declaration_line: 17
    annotations: ['@Data', '@Configuration', '@ConfigurationProperties']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: E
    evidence_ref: EV-B-022
  - class: AppConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/AppConfig.java
    declaration_line: 23
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: jacksonObjectMapper, type: public ObjectMapper, method: jacksonObjectMapper, line: 33}
    - {bean_name: corporateModelMapper, type: public ModelMapper, method: corporateModelMapper, line: 38}
    - {bean_name: modelMapper, type: public ModelMapper, method: modelMapper, line: 60}
    - {bean_name: objectMapperWithIgnoreUnknown, type: public ObjectMapper, method: objectMapperWithIgnoreUnknown, line: 65}
    - {bean_name: objectMapperForDouble, type: public ObjectMapper, method: objectMapperForDouble, line: 71}
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-023
  - class: AsyncConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/AsyncConfig.java
    declaration_line: 16
    annotations: ['@EnableAsync', '@Configuration', '@Slf4j']
    implements_or_extends: implements AsyncConfigurer
    beans: []
    owning_topic_for_semantics: F
    evidence_ref: EV-B-024
  - class: BlobConfiguration
    file: source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java
    declaration_line: 14
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: blobStorageContainerClient, type: public BlobContainerClient, method: blobStorageContainerClient, line: 24}
    owning_topic_for_semantics: F
    evidence_ref: EV-B-025
  - class: CustomDoubleDeserializer
    file: source/src/main/java/com/albertsons/meitem/configuration/CustomDoubleDeserializer.java
    declaration_line: 11
    annotations: []
    implements_or_extends: extends JsonDeserializer<Double>
    beans: []
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-026
  - class: DB2HealthCheck
    file: source/src/main/java/com/albertsons/meitem/configuration/DB2HealthCheck.java
    declaration_line: 12
    annotations: ['@Component', '@Slf4j']
    implements_or_extends: implements CommandLineRunner
    beans: []
    owning_topic_for_semantics: G
    evidence_ref: EV-B-027
  - class: DateScalarConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/DateScalarConfig.java
    declaration_line: 15
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: dateScalar, type: public GraphQLScalarType, method: dateScalar, line: 17}
    owning_topic_for_semantics: E
    evidence_ref: EV-B-028
  - class: Db2DatasourceConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/Db2DatasourceConfig.java
    declaration_line: 14
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: db2DataSource, type: public DataSource, method: dataSource, line: 44}
    - {bean_name: db2TransactionManager, type: public PlatformTransactionManager, method: transactionManager, line: 59}
    owning_topic_for_semantics: C
    evidence_ref: EV-B-029
  - class: DsdDivisionConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/DsdDivisionConfig.java
    declaration_line: 12
    annotations: ['@Data', '@Configuration', '@ConfigurationProperties']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-030
  - class: ExecutionTimeAdvice
    file: source/src/main/java/com/albertsons/meitem/configuration/ExecutionTimeAdvice.java
    declaration_line: 15
    annotations: ['@Aspect', '@Component', '@Slf4j', '@ConditionalOnExpression']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: B
    evidence_ref: EV-B-031
  - class: ExecutorConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java
    declaration_line: 9
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: threadPoolExecutor, type: public TaskExecutor, method: getThreadPoolExecutor, line: 12}
    owning_topic_for_semantics: F
    evidence_ref: EV-B-032
  - class: GraphQLConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/GraphQLConfig.java
    declaration_line: 9
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: runtimeWiringConfigurer, type: public RuntimeWiringConfigurer, method: runtimeWiringConfigurer, line: 18}
    owning_topic_for_semantics: E
    evidence_ref: EV-B-033
  - class: GtinSearchProperties
    file: source/src/main/java/com/albertsons/meitem/configuration/GtinSearchProperties.java
    declaration_line: 15
    annotations: ['@Component', '@ConfigurationProperties', '@Getter', '@Setter']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: C
    evidence_ref: EV-B-034
  - class: ImageDQConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/ImageDQConfig.java
    declaration_line: 21
    annotations: ['@Data', '@Configuration', '@PropertySources', '@PropertySource', '@ConfigurationProperties']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-035
  - class: InterceptorConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/InterceptorConfig.java
    declaration_line: 10
    annotations: ['@Configuration']
    implements_or_extends: implements WebMvcConfigurer
    beans: []
    owning_topic_for_semantics: E
    evidence_ref: EV-B-036
  - class: KafkaConsumerConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
    declaration_line: 41
    annotations: ['@Configuration', '@EnableKafka', '@Slf4j', '@Profile', '@ConditionalOnProperty']
    implements_or_extends: none
    beans:
    - {bean_name: consumerFactory, type: 'public ConsumerFactory<String, String>', method: consumerFactory, line: 98}
    - {bean_name: kafkaListenerContainerFactory, type: 'public ConcurrentKafkaListenerContainerFactory<String, String>', method: kafkaListenerContainerFactory, line: 141}
    - {bean_name: errorHandler, type: DefaultErrorHandler, method: errorHandler, line: 166}
    owning_topic_for_semantics: D
    evidence_ref: EV-B-037
  - class: KafkaPublishConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
    declaration_line: 28
    annotations: ['@Configuration', '@EnableKafka', '@Slf4j', '@Profile']
    implements_or_extends: none
    beans:
    - {bean_name: producerFactory, type: 'public ProducerFactory<String, String>', method: producerFactory, line: 59}
    - {bean_name: kafkaTemplate, type: 'public KafkaTemplate<String, String>', method: kafkaTemplate, line: 81}
    owning_topic_for_semantics: D
    evidence_ref: EV-B-038
  - class: LatencyPerformanceMonitorConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/LatencyPerformanceMonitorConfig.java
    declaration_line: 27
    annotations: ['@Component', '@Getter']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: B
    evidence_ref: EV-B-039
  - class: LiquibaseConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java
    declaration_line: 22
    annotations: ['@Configuration', '@Profile']
    implements_or_extends: none
    beans:
    - {bean_name: liquibase, type: public Liquibase, method: liquibase, line: 41}
    - {bean_name: database, type: public MongoLiquibaseDatabase, method: database, line: 48}
    owning_topic_for_semantics: C
    evidence_ref: EV-B-040
  - class: LiquibaseService
    file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
    declaration_line: 29
    annotations: ['@Component', '@Slf4j', '@Profile']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: C
    evidence_ref: EV-B-041
  - class: MessageValidation
    file: source/src/main/java/com/albertsons/meitem/configuration/MessageValidation.java
    declaration_line: 9
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: messageSource, type: public MessageSource, method: messageSource, line: 12}
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-042
  - class: MongoConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
    declaration_line: 32
    annotations: ['@Configuration', '@EnableMongoRepositories', '@Profile']
    implements_or_extends: none
    beans:
    - {bean_name: mongoClient, type: public MongoClient, method: mongoClient, line: 53}
    - {bean_name: mongoTemplate, type: public MongoTemplate, method: mongoTemplate, line: 61}
    - {bean_name: customConversions, type: public MongoCustomConversions, method: customConversions, line: 73}
    - {bean_name: mongoDatabaseFactory, type: public MongoDatabaseFactory, method: mongoDatabaseFactory, line: 83}
    - {bean_name: mongoTransactionManager, type: public MongoTransactionManager, method: transactionManager, line: 89}
    owning_topic_for_semantics: C
    evidence_ref: EV-B-043
  - class: MongoConfigSecondary
    file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java
    declaration_line: 25
    annotations: ['@Configuration', '@EnableMongoRepositories', '@Profile']
    implements_or_extends: none
    beans:
    - {bean_name: mongoClientSecondary, type: public MongoClient, method: mongoClientSecondary, line: 49}
    - {bean_name: mongoTemplateSecondary, type: public MongoTemplate, method: mongoTemplateSecondary, line: 57}
    - {bean_name: customConversionsSecondary, type: public MongoCustomConversions, method: customConversionsSecondary, line: 68}
    owning_topic_for_semantics: C
    evidence_ref: EV-B-044
  - class: OAuth2SecurityConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/OAuth2SecurityConfig.java
    declaration_line: 25
    annotations: ['@Configuration', '@EnableWebSecurity', '@Profile', '@Order', '@ConditionalOnProperty', '@PropertySource']
    implements_or_extends: none
    beans:
    - {bean_name: config, type: SecurityFilterChain, method: config, line: 31}
    owning_topic_for_semantics: B
    evidence_ref: EV-B-045
  - class: ObservationAspectConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/ObservationAspectConfig.java
    declaration_line: 10
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: observedAspect, type: public ObservedAspect, method: observedAspect, line: 13}
    owning_topic_for_semantics: B
    evidence_ref: EV-B-046
  - class: PartnerPodConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/PartnerPodConfig.java
    declaration_line: 12
    annotations: ['@Getter', '@Setter', '@Configuration', '@ConfigurationProperties']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: E
    evidence_ref: EV-B-047
  - class: ResponseHandler
    file: source/src/main/java/com/albertsons/meitem/configuration/ResponseHandler.java
    declaration_line: 10
    annotations: []
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-048
  - class: RestTemplateConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java
    declaration_line: 12
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: restTemplate, type: public RestTemplate, method: restTemplate, line: 15}
    - {bean_name: workflowRestTemplate, type: public RestTemplate, method: workflowRestTemplate, line: 20}
    owning_topic_for_semantics: E
    evidence_ref: EV-B-049
  - class: SecurityConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/SecurityConfig.java
    declaration_line: 18
    annotations: ['@Configuration', '@EnableWebSecurity', '@Profile', '@ConditionalOnProperty']
    implements_or_extends: none
    beans:
    - {bean_name: config, type: SecurityFilterChain, method: config, line: 20}
    owning_topic_for_semantics: B
    evidence_ref: EV-B-050
  - class: SimsUpdateConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/SimsUpdateConfig.java
    declaration_line: 17
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: maintenanceAttributes, type: 'public Map<String,List<AttributeDefinition>>', method: maintenanceAttributes, line: 24}
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-051
  - class: SwaggerConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/SwaggerConfig.java
    declaration_line: 17
    annotations: ['@Configuration', '@Order']
    implements_or_extends: none
    beans:
    - {bean_name: openAPI, type: public OpenAPI, method: openAPI, line: 19}
    owning_topic_for_semantics: E
    evidence_ref: EV-B-052
  - class: ToggleConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/ToggleConfig.java
    declaration_line: 17
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: getStateRepository, type: public StateRepository, method: getStateRepository, line: 29}
    - {bean_name: getUserProvider, type: public UserProvider, method: getUserProvider, line: 37}
    - {bean_name: featureProvider, type: public FeatureProvider, method: featureProvider, line: 47}
    owning_topic_for_semantics: B
    evidence_ref: EV-B-053
  - class: TrackExecutionTime
    file: source/src/main/java/com/albertsons/meitem/configuration/TrackExecutionTime.java
    declaration_line: 10
    annotations: ['@Target', '@Retention']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: B
    evidence_ref: EV-B-054
  - class: WebClientConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/WebClientConfig.java
    declaration_line: 16
    annotations: ['@Configuration', '@Slf4j']
    implements_or_extends: implements WebFluxConfigurer
    beans:
    - {bean_name: getWebClient, type: public WebClient, method: getWebClient, line: 29}
    - {bean_name: emailSenderWebClient, type: public WebClient, method: emailSenderWebClient, line: 37}
    owning_topic_for_semantics: E
    evidence_ref: EV-B-055
  - class: WorkflowConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowConfig.java
    declaration_line: 17
    annotations: ['@Getter', '@Setter', '@Configuration', '@ConfigurationProperties']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: E
    evidence_ref: EV-B-056
  - class: WorkflowFilterConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowFilterConfig.java
    declaration_line: 15
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: workflowFilterDefinitions, type: public List<WorkflowFilterDefinition>, method: workflowFilterDefinitions, line: 21}
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-057
  - class: WorkflowNotificationConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowNotificationConfig.java
    declaration_line: 20
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: workflowNotifications, type: public List<WorkflowNotification>, method: workflowNotifications, line: 26}
    - {bean_name: workflowTemplateEngine, type: public TemplateEngine, method: workflowTemplateEngine, line: 34}
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-058
  - class: WorkflowProcessor
    file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowProcessor.java
    declaration_line: 29
    annotations: ['@Slf4j', '@Component']
    implements_or_extends: none
    beans: []
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-059
  - class: WorkflowTransitionConfig
    file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowTransitionConfig.java
    declaration_line: 15
    annotations: ['@Configuration']
    implements_or_extends: none
    beans:
    - {bean_name: workflowDefinitions, type: public List<WorkflowDefinition>, method: workflowDefinitions, line: 21}
    owning_topic_for_semantics: B (index only)
    evidence_ref: EV-B-060
```

### Architecture Relationship Context

Approved context declares no upstream or downstream dependency keys and records external side effects as unknown. The repository-observed side-effect catalog is kept separately under `## State and Consistency`.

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

```yaml
architecture_context_echo:
  runtime_expectations:
    jvm-runtime:
      expected_status: required
      production_use_expected: true
      assessment_scope:
      - build_configuration
      - application_lifecycle
      - runtime_tests
      source:
        lifecycle_status: current
        runtime_family: jvm
        runtime_version: unknown
        execution_platform: aks
        containerized: true
      target:
        lifecycle_status: approved_target
        runtime_family: jvm
        minimum_runtime_version: unknown
        execution_platform: aks
        containerized: true
        required_capabilities:
          container_awareness: required
          bounded_heap_strategy: required
          graceful_shutdown: required
          readiness_withdrawal: required
          runtime_observability: required
      grounding:
        standard_id: JVM-RUNTIME-RESILIENCY
        registry_id: jvm-runtime
        path: grounding/dependencies/jvm-runtime-resiliency.md
        version: 1.0.0
    evidence: EV-A-018
  deployment_evolution:
    source:
      state_label: current_baseline
      lifecycle_status: current
      operating_model: active_standby
      traffic_model: single_active
      regions:
      - region: westus
        role: primary
        processing_state: active
      - region: eastus
        role: disaster_recovery
        processing_state: standby
      same_application_artifact_across_regions: true
      evidence: EV-A-019
    target:
      state_label: approved_target_deployment
      lifecycle_status: approved_target
      operating_model: active_active
      traffic_model: multi_active
      regions:
      - region: westus2
        role: active
        processing_state: active
      - region: westus
        role: active
        processing_state: active
      same_application_artifact_across_regions: true
      evidence: EV-A-020
    transition:
      transition_type: source_to_target
      source_to_target_assessment: true
      assessment_focus: target_state_code_readiness
      target_state_must_not_be_reported_as_current: true
      source_and_target_regions_must_not_be_merged: true
      source_target_difference_is_not_a_finding: true
      evidence: EV-A-021
  authoritative_state:
    dependency: mongodb
    role: authoritative_business_state
    source:
      lifecycle_status: current
      operating_model: active_standby
    target:
      lifecycle_status: approved_target
      operating_model: active_active
    reporting_rule: Report application deployment, Atlas shard ownership, and Kafka processing separately.
    evidence: EV-A-022
  dependency_variants:
    mongodb:
      source:
        provider: atlas
        deployment_model: replica_set
      target:
        provider: atlas
        deployment_model: global_cluster
    evidence: EV-A-023
  dependency_expectations:
    mongodb: required
    confluent-kafka: required
    storage-blob: required
    azure-managed-redis: not_expected
    azure-sql: not_expected
    cosmosdb: not_expected
    dse-cassandra: not_expected
    eventhubs: not_expected
    keyvault: not_expected
    postgresql: not_expected
    evidence: EV-A-049
  platform_capability_expectations:
    jvm-runtime: required
    aks-istio: optional
    apim: required
    appgateway-glb: not_expected
    azure-functions: not_expected
    evidence: EV-A-050
  shared_service_operating_models:
    mongodb:
      dependency_standard_id: mongodb
      source:
        operating_model: active_standby
        lifecycle_status: current
      target:
        operating_model: active_active
        lifecycle_status: approved_target
    confluent-kafka:
      dependency_standard_id: confluent-kafka
      source:
        operating_model: active_standby
        lifecycle_status: current
      target:
        operating_model: active_active
        lifecycle_status: approved_target
      scenario_source: architecture_context.kafka_operating_model.source
      scenario_target: architecture_context.kafka_operating_model.target
    evidence: EV-A-027
  shared_service_connectivity_contracts:
    mongodb:
      target_connectivity_model: atlas_global_cluster_driver_discovery
      evidence: EV-A-028
    confluent-kafka:
      target_connectivity_model: independent_regional_clusters
      local_region_affinity_required: true
      evidence: EV-A-029
  assessment_guidance:
    deployment_state_interpretation:
      assess_code_against: target
      describe_current_deployment_from: source
      describe_target_deployment_from: target
      do_not_merge_source_and_target_regions: true
      do_not_report_target_as_current: true
    evidence: EV-A-052
  region_sets_kept_separate:
    source_regions:
    - westus
    - eastus
    target_regions:
    - westus2
    - westus
    atlas_zone_electable_regions_union:
    - eastus
    - westus
    - westus2
    note: eastus appears as an Atlas electable region in both target zones while the target application regions are westus2 and westus
```

### Repository-Observed Interactions

Direct interactions observed in repository code only, assembled from topics E (inbound, outbound HTTP, endpoint aliases), D (events), F (scheduled workloads, Blob outbound), C (state stores) and B (secret sources as environment variable names only).

```yaml
repository_observed_interactions:
  evidence_scope: repository_observed
  composition_sources:
    inbound_contracts: E
    direct_outbound_dependencies: E (OD-E) and F (DOD-F, Blob)
    produced_events: D
    consumed_events: D
    scheduled_workloads: F
    direct_state_stores: C
    direct_secret_sources: B (environment variable names only; values never recorded)
    unresolved_endpoint_aliases: E
  inbound_contracts:
  - contract_id: IN-E-001
    kind: http_rest
    controller_group: controller/item
    controller_count: 27
    controllers:
    - AdvanceSearchController
    - AttributeController
    - CommunicationCommentsController
    - DeleteModifyGtinController
    - DistributionSpreadsheetController
    - EmailItemActionsController
    - FeatureToggleController
    - GdsnController
    - HealthCheckController
    - ImtDataController
    - IngredientAttributesFilesController
    - ItemAttributeController
    - ItemCommentsController
    - ItemController
    - ItemEmailController
    - ItemImageController
    - ItemLockController
    - ItemValidationController
    - MenuItemController
    - RevisionController
    - SellingAttributesController
    - SyncTransientWorkflowController
    - TabClearController
    - ToolTipController
    - UserPreferencesController
    - VendorOnboardingController
    - VendorPermissionsController
    class_level_paths:
    - /
    - /comments
    - /distributionspreadsheet
    - /image
    - /ingredientattributesfiles
    - /tooltip
    - /user/preferences
    - /vendorRolloutConfig
    - /workflow/sync/{itemId}
    - none
    operations:
      DELETE: 15
      GET: 40
      POST: 47
      PUT: 12
    total_operations: 114
    controllers_with_multipart_parameters: 3
    controllers_with_streaming_responses: 2
    servlet_context_path: /item
    evidence_refs:
    - EV-E-021
    - EV-E-023
    - EV-E-024
    - EV-E-030
    - EV-E-035
    notes: Largest group; includes ItemController (26 ops), ItemImageController (/image, multipart, DCAT trigger), HealthCheckController (topic G), FeatureToggleController, ItemLockController, two StreamingResponseBody download endpoints.
  - contract_id: IN-E-002
    kind: http_rest
    controller_group: controller/item/bulkupload
    controller_count: 1
    controllers:
    - BulkItemUploadController
    class_level_paths:
    - none
    operations:
      POST: 1
    total_operations: 1
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-025
    - EV-E-026
    notes: 'POST /v1/bulk-item-upload/{bulkUploadId} returns 202 Accepted; in-process @Async processing (topic D: BulkItemUploadAsyncProcessorImpl, up to 3 attempts, HTTP POST to this service''s /item/v4/createitem); endpoint documentation text mentions Kafka; the Kafka bulk producer and consumer beans are conditional on meitem.kafka.consumer.auto.start=true, which is commented out (dormant).'
  - contract_id: IN-E-003
    kind: http_rest
    controller_group: controller/item/common
    controller_count: 1
    controllers:
    - GtinValidationCommonController
    class_level_paths:
    - /
    operations:
      POST: 1
    total_operations: 1
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-201
  - contract_id: IN-E-004
    kind: http_rest
    controller_group: controller/item/create
    controller_count: 1
    controllers:
    - CreateItemController
    class_level_paths:
    - none
    operations:
      POST: 6
    total_operations: 6
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-202
  - contract_id: IN-E-005
    kind: http_rest
    controller_group: controller/item/digitalassets
    controller_count: 1
    controllers:
    - DigitalAssetsController
    class_level_paths:
    - none
    operations:
      DELETE: 1
      GET: 1
      POST: 1
    total_operations: 3
    controllers_with_multipart_parameters: 1
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-029
  - contract_id: IN-E-006
    kind: http_rest
    controller_group: controller/item/draft
    controller_count: 6
    controllers:
    - ComplianceController
    - DistributionController
    - ItemHierarchyController
    - ItemOverviewController
    - SellingAttributesV2Controller
    - TransientItemController
    class_level_paths:
    - none
    operations:
      DELETE: 5
      GET: 9
      POST: 11
      PUT: 7
    total_operations: 32
    controllers_with_multipart_parameters: 1
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-033
    - EV-E-034
    notes: DSD distribution bulk upload parses Excel and writes to Blob inline in the request thread.
  - contract_id: IN-E-007
    kind: http_rest
    controller_group: controller/item/egw
    controller_count: 4
    controllers:
    - EgAttributeSourceInfoController
    - EnrichmentGatewayController
    - HierarchyGroupController
    - LoadGtinController
    class_level_paths:
    - none
    operations:
      DELETE: 1
      GET: 2
      POST: 6
      PUT: 1
    total_operations: 10
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-203
  - contract_id: IN-E-008
    kind: http_rest
    controller_group: controller/item/ingredients
    controller_count: 1
    controllers:
    - IngredientsController
    class_level_paths:
    - none
    operations:
      DELETE: 2
      GET: 2
      PUT: 1
    total_operations: 5
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-204
  - contract_id: IN-E-009
    kind: http_rest
    controller_group: controller/item/internal
    controller_count: 2
    controllers:
    - CorporateDataController
    - InternalController
    class_level_paths:
    - none
    operations:
      GET: 2
      POST: 3
      PUT: 1
    total_operations: 6
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-205
  - contract_id: IN-E-010
    kind: http_rest
    controller_group: controller/item/maintenance
    controller_count: 9
    controllers:
    - MaintainanceHistoryController
    - MaintainancePreviewController
    - MaintenanceComplianceController
    - MaintenanceDeleteController
    - MaintenanceDistributionController
    - MaintenanceHierarchyController
    - MaintenanceItemOverviewOverviewController
    - MaintenanceMetaDataController
    - ManageItemListEligibleActionsController
    class_level_paths:
    - none
    operations:
      DELETE: 2
      GET: 11
      POST: 7
      PUT: 4
    total_operations: 24
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-206
  - contract_id: IN-E-011
    kind: http_rest
    controller_group: controller/item/masterdata
    controller_count: 2
    controllers:
    - MasterDataController
    - VendorWimSubController
    class_level_paths:
    - /orgmas
    operations:
      DELETE: 1
      GET: 36
      POST: 4
    total_operations: 41
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-022
  - contract_id: IN-E-012
    kind: http_rest
    controller_group: controller/item/nutritioninfo
    controller_count: 1
    controllers:
    - ItemIngredientNutritionInfoController
    class_level_paths:
    - none
    operations:
      GET: 2
      PUT: 1
    total_operations: 3
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-207
  - contract_id: IN-E-013
    kind: http_rest_and_graphql
    controller_group: controller/item/v3Detail
    controller_count: 2
    controllers:
    - ItemDetailV3Controller
    - ItemDetailV3GraphQLController
    class_level_paths:
    - none
    operations:
      GRAPHQL_QUERY: 1
      POST: 1
    total_operations: 2
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-031
    - EV-E-032
    notes: Includes the only GraphQL handler (one @QueryMapping) and a REST v3 detail endpoint; graphiql is enabled in application.yml.
  - contract_id: IN-E-014
    kind: http_rest
    controller_group: controller/item/v3Upload
    controller_count: 2
    controllers:
    - BulkUploadV3Controller
    - DownloadV3Controller
    class_level_paths:
    - none
    operations:
      GET: 2
      POST: 1
    total_operations: 3
    controllers_with_multipart_parameters: 1
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-027
    - EV-E-061
    notes: Multipart bulk upload v3 is forwarded synchronously to the batch service (OD-E-004) inside the request.
  - contract_id: IN-E-015
    kind: http_rest
    controller_group: controller/item/v4Upload
    controller_count: 2
    controllers:
    - BulkUploadV4Controller
    - DownloadV4Controller
    class_level_paths:
    - none
    operations:
      GET: 2
      POST: 1
    total_operations: 3
    controllers_with_multipart_parameters: 1
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-028
    - EV-E-062
    notes: Multipart bulk upload v4 is forwarded synchronously to the batch service (OD-E-004) inside the request.
  - contract_id: IN-E-016
    kind: http_rest
    controller_group: controller/item/validations
    controller_count: 2
    controllers:
    - ItemErrorController
    - SchemaValidationsController
    class_level_paths:
    - none
    operations:
      GET: 2
    total_operations: 2
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-208
  - contract_id: IN-E-017
    kind: http_rest
    controller_group: controller/item/warehouse
    controller_count: 3
    controllers:
    - WarehouseDistributionController
    - WarehouseLikeCicController
    - MaintenanceWareHouseController
    class_level_paths:
    - none
    operations:
      GET: 1
      POST: 2
      PUT: 3
    total_operations: 6
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-209
  inbound_totals:
    controllers: 67
    operations:
      DELETE: 27
      GET: 112
      GRAPHQL_QUERY: 1
      POST: 92
      PUT: 30
    total_rest_operations: 261
    graphql_query_fields: 1
  direct_outbound_dependencies:
  - dependency_id: OD-E-001
    name: workflow-service
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.workflow.baseUrl
    endpoint_alias_ref:
    - UA-E-001
    clients:
    - CL-E-005
    - CL-E-003
    operations:
    - POST draft/start/item/progress/todoitems/eligibleForActions
    - PUT lifecycle/bulk locations/distribution hierarchy
    - GET nextItem/status
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    circuit_breaker: none
    error_handling: 'mixed: draft, start, lifecycle (@Async), progress, addBulkLocations log and continue; eligibleActions, todo, reset rethrow; getNextItem converts every error to empty'
    auth: caller AuthorizationMsp / Authorization headers passed through
    evidence_refs:
    - EV-E-041
    - EV-E-042
    - EV-E-050
    - EV-E-051
    - EV-E-052
    - EV-E-053
    - EV-E-054
    - EV-E-055
    - EV-E-081
  - dependency_id: OD-E-002
    name: meitem-legacy-service (itemlegacy, Db2 writes)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.legacy.legacyServiceToServiceBaseUrl
    endpoint_alias_ref:
    - UA-E-002
    clients:
    - CL-E-003
    operations:
    - POST /itemlegacy/item/{itemId}/cic
    - PUT /itemlegacy/item/{itemId}/cic
    - PATCH /itemlegacy/audit-info/corp-item-codes
    - PUT /itemlegacy/item/end-date
    - PUT /itemlegacy/nutrition/nutrition-info
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    circuit_breaker: none
    error_handling: onStatus(isError) -> RuntimeException; most methods rethrow; SIMS PATCH returns 500 status object on any exception
    idempotency_key: none observed
    evidence_refs:
    - EV-E-043
    - EV-E-056
    - EV-E-057
  - dependency_id: OD-E-003
    name: meitem-api (distribution spreadsheet info)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: fire_and_forget
    base_url_key: meitem.api.baseUrl
    endpoint_alias_ref:
    - UA-E-003
    clients:
    - CL-E-003
    operations:
    - PUT /distributionspreadsheet/spreadsheetinfo
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none; subscribe() not awaited
    retry: none
    error_handling: doOnError log only
    evidence_refs:
    - EV-E-043
    - EV-E-058
  - dependency_id: OD-E-004
    name: meitem-batch service (bulk upload, GTIN load, IMT onboarding)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.batch.baseurl
    endpoint_alias_ref:
    - UA-E-004
    clients:
    - CL-E-003
    operations:
    - POST multipart V3_UPLOAD_URI
    - POST multipart V4 upload URI
    - POST LOAD_GTIN_PATH
    - POST ONBOARD_URI
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    buffer: maxInMemorySize = meitem.batch.buffersize (${WEBCLIENT_BUFFERSIZE}; test profile -1)
    retry: none
    error_handling: 'load GTIN: non-200 -> RuntimeException; others propagate WebClient exceptions'
    evidence_refs:
    - EV-E-043
    - EV-E-061
    - EV-E-062
    - EV-E-063
    - EV-E-064
  - dependency_id: OD-E-005
    name: batch single-email trigger
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response_on_async_thread
    base_url_key: meitem.batch.serviceToServiceBaseUrl + meitem.batch.singlemailurl
    endpoint_alias_ref:
    - UA-E-005
    clients:
    - CL-E-002
    operations:
    - POST /batch/triggersingleemail
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: '@Async method catches RestClientException only; WebClient exceptions are not RestClientException subtypes and reach the async uncaught handler'
    evidence_refs:
    - EV-E-040
    - EV-E-071
    - EV-E-072
  - dependency_id: OD-E-006
    name: IMT service
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.imt.baseurl
    endpoint_alias_ref:
    - UA-E-006
    clients:
    - CL-E-003
    operations:
    - GET desk users
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: exceptions logged; null result returned/continued
    evidence_refs:
    - EV-E-065
    - EV-E-066
  - dependency_id: OD-E-007
    name: Enrichment Gateway
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.enrichmentgateway.baseurl / latesturl
    endpoint_alias_ref:
    - UA-E-007
    - UA-E-020
    clients:
    - CL-E-003
    operations:
    - GET item attributes by GTIN/GLN
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: EGInfo propagates; DeleteModifyGtin existence check maps any error to false
    evidence_refs:
    - EV-E-067
    - EV-E-068
    - EV-E-069
  - dependency_id: OD-E-008
    name: vendor service (MEVEND user/vendor APIs)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: vendor.baseUrl, vendor.environment
    endpoint_alias_ref:
    - UA-E-008
    - UA-E-021
    clients:
    - CL-E-001
    - CL-E-003
    operations:
    - GET user/userAccessDetails
    - GET user/vendor
    - GET vendor list
    - POST vendor-api/vendor/search
    - POST vendor/search
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: 'mixed: email lookup returns empty set on any error; getVendorName returns empty on any error; vendor details 404 -> empty list; vendor search wraps in VendorAPIException'
    auth: caller Authorization header passed through
    evidence_refs:
    - EV-E-046
    - EV-E-059
    - EV-E-060
    - EV-E-075
    - EV-E-076
    - EV-E-077
    - EV-E-078
  - dependency_id: OD-E-009
    name: vendor API permissions
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: vendorApi.baseUrl + vendorApi.permissionUri
    endpoint_alias_ref:
    - UA-E-009
    clients:
    - CL-E-001
    operations:
    - GET user permissions
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: logged and rethrown
    evidence_refs:
    - EV-E-048
    - EV-E-098
  - dependency_id: OD-E-010
    name: partner pod email service
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.partnerpod.baseUrl
    endpoint_alias_ref:
    - UA-E-010
    clients:
    - CL-E-003
    operations:
    - POST /email
    mutating: true
    external_side_effect: email delivery
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    auth: caller Authorization header plus "subscriptionKey" header from meitem.partnerpod.subscriptionKey
    apim_traversal:
      repository_evidence: not determinable (header name is not Ocp-Apim-Subscription-Key)
      context_declared: not declared
    evidence_refs:
    - EV-E-044
    - EV-E-070
  - dependency_id: OD-E-011
    name: 1WorldSync GDSN (ContentOne)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: 1ws.gdsn.baseUrl
    endpoint_alias_ref:
    - UA-E-011
    clients:
    - CL-E-001
    operations:
    - GET /V2/products search and fetch (HMAC hash_code)
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    buffer: webclient.max-in-memory-size
    retry: none
    error_handling: GdsnAPIException / GdsnFetchProductDetailsException -> 500
    evidence_refs:
    - EV-E-045
    - EV-E-040
    - EV-E-073
    - EV-E-074
  - dependency_id: OD-E-012
    name: APIM OAuth token endpoint
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: apim.url
    endpoint_alias_ref:
    - UA-E-012
    clients:
    - CL-E-004
    operations:
    - POST form client credentials (grant_type from apim.grantType)
    mutating: false
    timeouts:
      connect: not set
      read: not set
      overall_deadline: none
    retry: none
    token_cache: none; token requested on every DCAT push
    error_handling: any exception -> empty token string
    apim_traversal:
      repository_evidence: token endpoint key is named apim.url
      context_declared: apim in_scope
    evidence_refs:
    - EV-E-047
    - EV-E-082
    - EV-E-083
  - dependency_id: OD-E-013
    name: DCAT update image API (through APIM)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: dcatUpdateImageURL
    endpoint_alias_ref:
    - UA-E-013
    clients:
    - CL-E-004
    operations:
    - PUT image URLs (vendor media type)
    mutating: true
    timeouts:
      connect: not set
      read: not set
      overall_deadline: none
    retry: none
    auth: Bearer APIM token, Ocp-Apim-Subscription-Key, Client-ID
    error_handling: HttpStatusCodeException parsed into response message; other RestClientException types propagate; outcome stored as egress SUCCESSFUL/FAILURE
    apim_traversal:
      repository_evidence: confirmed (subscription-key header and APIM bearer token)
      context_declared: apim in_scope (DCAT via APIM)
    evidence_refs:
    - EV-E-035
    - EV-E-084
    - EV-E-085
    - EV-E-086
    - EV-E-096
  - dependency_id: OD-E-014
    name: DCAT BPN lookup
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: getBPNFromDCATURL
    endpoint_alias_ref:
    - UA-E-014
    clients:
    - CL-E-004
    operations:
    - POST UPC list -> BPN
    mutating: false
    timeouts:
      connect: not set
      read: not set
      overall_deadline: none
    retry: none
    auth: none set in code
    error_handling: HttpStatusCodeException/URISyntaxException -> null BPN -> ImageTemplateURLException; ResourceAccessException propagates
    apim_traversal:
      repository_evidence: no APIM headers; getBPNFromAPIMURL key is bound but unused
      context_declared: context names DCAT through APIM generally
    evidence_refs:
    - EV-E-087
    - EV-E-088
  - dependency_id: OD-E-015
    name: image URL HEAD validation (image host incl. ADAM)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: adamUrl and per-image URLs
    endpoint_alias_ref:
    - UA-E-015
    clients:
    - CL-E-006
    operations:
    - HEAD image URL
    mutating: false
    timeouts:
      connect: not set
      read: not set
    retry: none
    error_handling: IOException -> ImageTemplateURLException
    evidence_refs:
    - EV-E-089
    - EV-E-095
  - dependency_id: OD-E-016
    name: Azure AD token endpoint (togglz console login)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: azure.token.uri
    endpoint_alias_ref:
    - UA-E-016
    clients:
    - CL-E-001
    activation: security.enabled=true only
    operations:
    - POST authorization code exchange
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    error_handling: onErrorComplete -> null -> 403
    evidence_refs:
    - EV-E-014
    - EV-E-099
  - dependency_id: OD-E-017
    name: token issuer JWKS endpoint
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response_per_inbound_request
    base_url_key: derived at runtime from token issuer claim + /.well-known/keys
    endpoint_alias_ref:
    - UA-E-017
    clients:
    - CL-E-007
    operations:
    - GET JWKS
    mutating: false
    timeouts:
      connect: not set in code
      read: not set in code
    cache: none
    error_handling: any exception -> VendorDetailsNotFoundInRequestException
    evidence_refs:
    - EV-E-010
    - EV-E-009
  - dependency_id: OD-E-018
    name: meitem-service self-call (bulk create item)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response_on_kafka_consumer_thread
    base_url_key: meitem.service.baseUrl
    endpoint_alias_ref:
    - UA-E-018
    clients:
    - CL-E-004
    operations:
    - POST /item/v4/createitem
    - POST /item/v4/warehouse/createitem
    mutating: true
    timeouts:
      connect: not set
      read: not set
    retry: none in this method (Kafka consumer retry is topic D)
    error_handling: HTTP and client errors wrapped in BulkItemUploadException; caller marks item submitted with error
    evidence_refs:
    - EV-E-043
    - EV-E-079
    - EV-E-080
  - dependency_id: OD-E-019
    name: GitHub Actions API (Liquibase deployment detection)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: not_reachable_by_repository_evidence
    base_url_key: gitHubWorkflowUrl, gitHubJobsUrl
    endpoint_alias_ref:
    - UA-E-019
    clients:
    - CL-E-006
    operations:
    - GET workflow runs
    - GET jobs
    mutating: false
    timeouts:
      connect: not set
      read: not set
    notes: '@PostConstruct commented out; LiquibaseService is Profile !test'
    evidence_refs:
    - EV-E-049
    - EV-E-090
    - EV-E-091
  - id: DOD-F-001
    dependency: Azure Blob Storage (container via IMAGE_CONTAINER_URL / IMAGE_CONTAINER_NAME)
    registry_service_key: storage-blob
    classification: confirmed
    activation_signal: production_code_evidence
    client: BLOB-CLI-F-001 singleton BlobContainerClient bean
    protocol: HTTPS REST via azure-storage-blob SDK (synchronous client)
    call_style: blocking calls on request threads, @Async executor threads (reports) and bulk paths
    configured_retry_timeout: none in code (SDK defaults)
    regional_endpoint_selection: single endpoint value from environment; no region-specific selection in code
    evidence_refs:
    - EV-F-001
    - EV-F-002
    - EV-F-012
    - EV-F-018
    - EV-F-023
  - id: DOD-F-002
    dependency: Azure Blob Storage (account via AZURE_STORAGE_CONNECTION_STRING, container AZURE_BLOB_CONTAINER_NAME)
    registry_service_key: storage-blob
    classification: confirmed
    activation_signal: production_code_evidence
    client: BLOB-CLI-F-002 and BLOB-CLI-F-003 per-call clients
    protocol: HTTPS REST via azure-storage-blob SDK
    call_style: blocking calls on request threads
    configured_retry_timeout: none in code (SDK defaults)
    regional_endpoint_selection: connection string from environment; no region-specific selection in code
    evidence_refs:
    - EV-F-003
    - EV-F-005
    - EV-F-006
    - EV-F-029
    - EV-F-031
  - id: DOD-F-003
    dependency: Image consumers outside the service receiving blob URLs with the read-only SAS token (API clients, DCAT partner request)
    registry_service_key: storage-blob
    classification: confirmed
    activation_signal: production_code_evidence
    client: string concatenation of stored URL and configured token
    evidence_refs:
    - EV-F-021
    - EV-F-022
    - EV-F-025
  produced_events:
  - id: PE-D-01
    topic_config_key: meitem.kafka.producer.optiva.topic
    env_placeholder: MEITEM_OPTIVA_TOPIC_NAME
    producer: KafkaPublishService.sendMessage
    trigger: v4 create item and v4 create warehouse item (direct HTTP or bulk loopback) when MSP_OPTIVA_INTEGRATION is active, cic present and navigation type INGREDIENT_MATERIAL
    cardinality: one record per ingredient
    key: none
    headers: []
    payload_format: JSON string {itemId, ingredientId}
    serializer: StringSerializer
    delivery_observation: fire_and_forget_logged
    status: active_in_production_code
    downstream_consumers: not_declared_in_context (external evidence)
    evidence:
    - EV-D-019
    - EV-D-021
    - EV-D-022
  latent_produced_events:
  - id: PE-D-02
    topic_config_key: meitem.kafka.producer.bulkitemupload.topic
    producer: BulkItemUploadKafkaProducerImpl.sendBulkItemMessage
    key: itemId
    status: conditional_bean_without_production_caller
    evidence:
    - EV-D-026
    - EV-D-027
  consumed_events: []
  latent_consumed_events:
  - id: LC-D-01
    topic_config_key: meitem.kafka.producer.bulkitemupload.topic
    listener_id: bulk-item-upload-listener
    group_id_default: meitem-bulk-item-upload-consumer-group
    status: conditional_bean_not_created_with_repository_configuration
    evidence:
    - EV-D-033
    - EV-D-034
  declared_unused_topic_keys:
  - meitem.kafka.producer.topic (MEITEM_TOPIC_NAME)
  scheduled_workloads:
  - id: SCHED-F-001
    kind: scheduled_job
    class: ItemLockServiceImpl
    method: removeStaleLock
    trigger: cron ${item.lock.cron-expression} (env ITEM_LOCK_SCHDLR_CRON, no default)
    data_mutated: 'transient item documents via ItemTransientRepository: lock set to null for lock.lockDate < now - ITEM_LOCK_TIMEOUT minutes'
    write_pattern: query stale list, then repository save(item) per document (full-document save, not a conditional update)
    coordination: none (no distributed lock, no leader election, no role or region gate)
    executes_on: every running instance in every region where the artifact runs
    evidence_refs:
    - EV-F-070
    - EV-F-073
    - EV-F-075
  - id: SCHED-F-002
    kind: scheduled_job
    class: ItemLockServiceImpl
    method: removeStaleLockForCicCreated
    trigger: cron ${item.lock.cron-expression}
    data_mutated: 'item overview documents via CreateItemOverviewRepository: lock set to null when stale'
    write_pattern: query stale list, then save(item) per document
    coordination: none
    executes_on: every running instance in every region where the artifact runs
    evidence_refs:
    - EV-F-070
    - EV-F-074
    - EV-F-075
  - id: SCHED-F-003
    kind: scheduled_job
    class: AttributeServiceImpl
    method: updateAttributeStatus()
    trigger: cron literal '0 0/8 * * * *' (every 8 minutes)
    data_mutated: 'attribute documents: status SCHD -> ACTV where effectiveDate <= now'
    write_pattern: single conditional updateMulti (re-running converges to the same state)
    coordination: none
    executes_on: every running instance in every region where the artifact runs
    evidence_refs:
    - EV-F-076
  - id: SCHED-F-004
    kind: mongo_change_stream_listener
    class: MongoConfigStream / DocumnetMessageListener
    method: onMessage
    trigger: change events on collection attribute (insert/update/replace), autoStartup true
    data_mutated: attribute documents via updateAttributeStatus(attributeId) on qualifying events
    write_pattern: conditional updateMulti per event
    coordination: none; each instance opens its own change stream and receives every event; no resume token persistence (events during downtime are not replayed by this code)
    executes_on: every running instance in every region where the artifact runs
    evidence_refs:
    - EV-F-050
    - EV-F-077
  - id: SCHED-F-005
    kind: in_process_async_job
    class: BulkItemUploadAsyncProcessorImpl
    method: processItemsAsync
    trigger: HTTP bulk submit request (BulkItemUploadServiceImpl)
    data_mutated: per-item creation through BulkItemProcessingService; final error count via BulkUploadCountService
    write_pattern: sequential loop with in-thread retries; no persisted claim/checkpoint in this class
    coordination: runs only on the receiving pod; no cross-instance ownership record
    executes_on: the instance that received the request
    evidence_refs:
    - EV-F-051
    - EV-F-052
    - EV-F-053
    - EV-F-054
  - id: SCHED-F-006
    kind: kafka_listener
    class: BulkItemUploadConsumerImpl
    method: consumeBulkItemMessages
    trigger: Kafka topic ${meitem.kafka.producer.bulkitemupload.topic}
    activation: bean and config exist only when meitem.kafka.consumer.auto.start=true; the key is commented out in application.yml, so not active under repository configuration (deployment value unresolved, UNC-F-006)
    coordination: Kafka consumer group when active (topic D owns detail)
    evidence_refs:
    - EV-F-089
    - EV-F-090
    - EV-F-091
  direct_state_stores:
  - store: MongoDB primary database (${MONGODB_NAME})
    client: mongoClient / mongoTemplate / 102 repositories / raw MongoCollection
    binding_ref: MDB-INT-001
    role_observed: 'authoritative application state: item drafts, live item documents, distributions, workflow and audit history, reference data, counter and lock fields'
    access: read_write
    evidence_refs:
    - EV-C-003
    - EV-C-004
    - EV-C-056
    - EV-C-070
  - store: MongoDB secondary database (${MONGODB_NAME_SECONDARY})
    client: mongoClientSecondary / mongoTemplateSecondary / togglz MongoStateRepository
    binding_ref: MDB-INT-002
    role_observed: schema validation documents, feature-toggle state, toggle audit log
    access: read_write
    evidence_refs:
    - EV-C-009
    - EV-C-012
    - EV-C-081
    - EV-C-083
  - store: MongoDB via Liquibase connection (${mongodb.name})
    client: liquibase-mongodb MongoConnection
    binding_ref: MDB-INT-003
    role_observed: migration connection; no active changeSets
    access: connection_only
    evidence_refs:
    - EV-C-014
    - EV-C-016
  - store: IBM Db2 SIMS (${DB2_HOST}, schema ${DB2_SCHEMA})
    client: db2DataSource (Hikari) / NamedParameterJdbcTemplate / external ItemDB2ServiceV2-V4
    binding_ref: none (no registry key)
    role_observed: legacy item system written at CIC creation and maintenance; CIC source; optional item detail read source
    access: read_write
    evidence_refs:
    - EV-C-020
    - EV-C-033
    - EV-C-035
    - EV-C-045
  direct_secret_sources:
  - key: sasToken
    environment_variable: IMAGE_VIEW_SAS_TOKEN
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-069
  - key: mongodb.primary.password
    environment_variable: MONGODB_PWD
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-070
  - key: mongodb.secondary.password
    environment_variable: MONGODB_PWD_SECONDARY
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-070
  - key: meitem.kafka.producer.password
    environment_variable: PUBLISHER_PASSWORD
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-073
  - key: meitem.partnerpod.subscriptionKey
    environment_variable: PARTNER_POD_SUBSCRIPTION_KEY
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-075
  - key: 1ws.gdsn.appSecret
    environment_variable: APP_SECRET
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-077
  - key: azure.storage.connection-string
    environment_variable: AZURE_STORAGE_CONNECTION_STRING
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-082
  - key: azure.storage.account-key
    environment_variable: AZURE_ACCOUNT_KEY
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-082
  - key: apim.clientSecret
    environment_variable: DCAT_CLIENTSECRET
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-083
  - key: apimApiHeader.Ocp-Apim-Subscription-Key
    environment_variable: OCP_APIM_SUBSCRIPTION_KEY
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-083
  - key: readonlySasToken
    environment_variable: IMAGE_READ_ONLY_SAS_TOKEN
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-084
  - key: liquibase.password
    environment_variable: LIQUIBASE_MONGODB_PWD
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-084
  - key: gitHubToken
    environment_variable: GIT_HUB_TOKEN
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-085
  - key: jdbc.datasource.password
    environment_variable: DB2_PWD
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-087
  - key: spring.security.oauth2.client.registration.aad.client-secret
    environment_variable: AZURE_CLIENT_SECRET
    value_handling: redacted_env_placeholder
    evidence_ref: EV-B-089
  unresolved_endpoint_aliases:
  - alias_id: UA-E-001
    configuration_key: meitem.workflow.baseUrl
    environment_variable: WORKFLOW_SERVICE_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-001
  - alias_id: UA-E-002
    configuration_key: meitem.legacy.legacyServiceToServiceBaseUrl
    environment_variable: LEGACY_SERVICE_TO_SERVICE_BASE_URL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-002
  - alias_id: UA-E-003
    configuration_key: meitem.api.baseUrl
    environment_variable: MEITEM_API_BASE_URL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-003
  - alias_id: UA-E-004
    configuration_key: meitem.batch.baseurl
    environment_variable: MEITEM_BATCH_BASEURL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-004
  - alias_id: UA-E-005
    configuration_key: meitem.batch.serviceToServiceBaseUrl
    environment_variable: BATCH_SERVICE_TO_SERVICE_BASE_URL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-005
  - alias_id: UA-E-006
    configuration_key: meitem.imt.baseurl
    environment_variable: MEITEM_IMT_BASEURL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-006
  - alias_id: UA-E-007
    configuration_key: meitem.enrichmentgateway.baseurl
    environment_variable: MEITEM_ENRICHMENTGATEWAY_BASEURL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-007
  - alias_id: UA-E-008
    configuration_key: vendor.baseUrl
    environment_variable: MEVEND_API_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-008
  - alias_id: UA-E-009
    configuration_key: vendorApi.baseUrl
    environment_variable: MEVENDAPI_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-009
  - alias_id: UA-E-010
    configuration_key: meitem.partnerpod.baseUrl
    environment_variable: PARTNER_POD_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-010
  - alias_id: UA-E-011
    configuration_key: 1ws.gdsn.baseUrl
    environment_variable: GDSN_BASEURL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-011
  - alias_id: UA-E-012
    configuration_key: apim.url
    environment_variable: APIM_AUTH_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-012
  - alias_id: UA-E-013
    configuration_key: dcatUpdateImageURL
    environment_variable: DCAT_UPDATE_IMAGE_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-013
  - alias_id: UA-E-014
    configuration_key: getBPNFromDCATURL
    environment_variable: DCAT_BPN_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-014
  - alias_id: UA-E-015
    configuration_key: adamUrl
    environment_variable: ADAM_IMAGE_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-015
  - alias_id: UA-E-016
    configuration_key: azure.token.uri
    environment_variable: AZURE_TOKEN_URI
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-016
  - alias_id: UA-E-017
    configuration_key: runtime issuer claim
    environment_variable: not_applicable
    repository_default: derived from inbound token
    resolved_value: runtime-derived
    dependency_ref: OD-E-017
  - alias_id: UA-E-018
    configuration_key: meitem.service.baseUrl
    environment_variable: MEITEM_SERVICE_BASE_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-018
  - alias_id: UA-E-019
    configuration_key: gitHubWorkflowUrl / gitHubJobsUrl
    environment_variable: GIT_HUB_WORKFLOW_URL / GIT_HUB_JOBS_URL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-019
  - alias_id: UA-E-020
    configuration_key: meitem.enrichmentgateway.latesturl
    environment_variable: MEITEM_ENRICHMENTGATEWAY_LATESTURL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-007
  - alias_id: UA-E-021
    configuration_key: vendor.environment
    environment_variable: VENDOR_API
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-008
  - alias_id: UA-E-022
    configuration_key: getBPNFromAPIMURL
    environment_variable: GETBPNFROMAPIMURL
    repository_default: none
    resolved_value: unresolved; bound but no production reader
    dependency_ref: none
  external_side_effect_refs:
  - SE-D-01
  - SE-D-02
  - SE-D-03
  - SE-D-04
  - SE-D-05
  - SE-D-06
  - SE-D-07
  - SE-D-08
  - SE-D-09
  - SE-D-10
  - SE-D-11
  - SE-D-12
  external_side_effect_catalog_location: '## State and Consistency, external_side_effects_catalog (evidence_scope repository_observed)'
```

### Inbound Controller Catalog

```yaml
inbound_controller_catalog:
- controller: AdvanceSearchController
  file: source/src/main/java/com/albertsons/meitem/controller/item/AdvanceSearchController.java
  annotation: RestController
  annotation_line: 33
  class_line: 34
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 2
  total: 2
- controller: AttributeController
  file: source/src/main/java/com/albertsons/meitem/controller/item/AttributeController.java
  annotation: RestController
  annotation_line: 31
  class_line: 32
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 3
  total: 6
- controller: CommunicationCommentsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/CommunicationCommentsController.java
  annotation: RestController
  annotation_line: 15
  class_line: 17
  class_level_path: /comments
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: DeleteModifyGtinController
  file: source/src/main/java/com/albertsons/meitem/controller/item/DeleteModifyGtinController.java
  annotation: RestController
  annotation_line: 19
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    PUT: 1
    DELETE: 1
  total: 2
- controller: DistributionSpreadsheetController
  file: source/src/main/java/com/albertsons/meitem/controller/item/DistributionSpreadsheetController.java
  annotation: RestController
  annotation_line: 30
  class_line: 33
  class_level_path: /distributionspreadsheet
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 1
    DELETE: 2
  total: 6
  multipart_file_parameters: 2
  async_or_streaming_returns:
    StreamingResponseBody: 1
- controller: EmailItemActionsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/EmailItemActionsController.java
  annotation: RestController
  annotation_line: 12
  class_line: 14
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: FeatureToggleController
  file: source/src/main/java/com/albertsons/meitem/controller/item/FeatureToggleController.java
  annotation: RestController
  annotation_line: 19
  class_line: 21
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: GdsnController
  file: source/src/main/java/com/albertsons/meitem/controller/item/GdsnController.java
  annotation: RestController
  annotation_line: 24
  class_line: 31
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: HealthCheckController
  file: source/src/main/java/com/albertsons/meitem/controller/item/HealthCheckController.java
  annotation: RestController
  annotation_line: 16
  class_line: 18
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: ImtDataController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ImtDataController.java
  annotation: RestController
  annotation_line: 25
  class_line: 27
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 3
  total: 4
- controller: IngredientAttributesFilesController
  file: source/src/main/java/com/albertsons/meitem/controller/item/IngredientAttributesFilesController.java
  annotation: RestController
  annotation_line: 28
  class_line: 31
  class_level_path: /ingredientattributesfiles
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 1
    DELETE: 2
  total: 6
  multipart_file_parameters: 2
  async_or_streaming_returns:
    StreamingResponseBody: 1
- controller: ItemAttributeController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemAttributeController.java
  annotation: RestController
  annotation_line: 20
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: ItemCommentsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemCommentsController.java
  annotation: RestController
  annotation_line: 19
  class_line: 22
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    POST: 2
    PUT: 1
  total: 5
- controller: ItemController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemController.java
  annotation: RestController
  annotation_line: 91
  class_line: 99
  class_level_path: /
  mapping_source: controller_only
  operations:
    GET: 6
    POST: 17
    PUT: 2
    DELETE: 1
  total: 26
- controller: ItemEmailController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemEmailController.java
  annotation: RestController
  annotation_line: 16
  class_line: 18
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: ItemImageController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemImageController.java
  annotation: RestController
  annotation_line: 47
  class_line: 50
  class_level_path: /image
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 6
    POST: 6
    PUT: 3
    DELETE: 3
  total: 18
  multipart_file_parameters: 17
- controller: ItemLockController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemLockController.java
  annotation: RestController
  annotation_line: 22
  class_line: 27
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
    POST: 1
    PUT: 1
    DELETE: 2
  total: 5
- controller: ItemValidationController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemValidationController.java
  annotation: RestController
  annotation_line: 12
  class_line: 14
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: MenuItemController
  file: source/src/main/java/com/albertsons/meitem/controller/item/MenuItemController.java
  annotation: RestController
  annotation_line: 15
  class_line: 18
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: RevisionController
  file: source/src/main/java/com/albertsons/meitem/controller/item/RevisionController.java
  annotation: RestController
  annotation_line: 15
  class_line: 17
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: SellingAttributesController
  file: source/src/main/java/com/albertsons/meitem/controller/item/SellingAttributesController.java
  annotation: RestController
  annotation_line: 43
  class_line: 45
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    PUT: 2
    DELETE: 2
  total: 6
- controller: SyncTransientWorkflowController
  file: source/src/main/java/com/albertsons/meitem/controller/item/SyncTransientWorkflowController.java
  annotation: RestController
  annotation_line: 21
  class_line: 28
  class_level_path: /workflow/sync/{itemId}
  mapping_source: controller_only
  operations:
    PUT: 1
  total: 1
- controller: TabClearController
  file: source/src/main/java/com/albertsons/meitem/controller/item/TabClearController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    DELETE: 1
  total: 1
- controller: ToolTipController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ToolTipController.java
  annotation: RestController
  annotation_line: 24
  class_line: 27
  class_level_path: /tooltip
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
    DELETE: 1
  total: 3
- controller: UserPreferencesController
  file: source/src/main/java/com/albertsons/meitem/controller/item/UserPreferencesController.java
  annotation: RestController
  annotation_line: 20
  class_line: 23
  class_level_path: /user/preferences
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: VendorOnboardingController
  file: source/src/main/java/com/albertsons/meitem/controller/item/VendorOnboardingController.java
  annotation: RestController
  annotation_line: 23
  class_line: 25
  class_level_path: /vendorRolloutConfig
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 2
    PUT: 1
  total: 6
- controller: VendorPermissionsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/VendorPermissionsController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: BulkItemUploadController
  file: source/src/main/java/com/albertsons/meitem/controller/item/bulkupload/BulkItemUploadController.java
  annotation: RestController
  annotation_line: 23
  class_line: 27
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: GtinValidationCommonController
  file: source/src/main/java/com/albertsons/meitem/controller/item/common/GtinValidationCommonController.java
  annotation: RestController
  annotation_line: 24
  class_line: 32
  class_level_path: /
  mapping_source: controller_only
  operations:
    POST: 1
  total: 1
- controller: CreateItemController
  file: source/src/main/java/com/albertsons/meitem/controller/item/create/CreateItemController.java
  annotation: RestController
  annotation_line: 21
  class_line: 23
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 6
  total: 6
- controller: DigitalAssetsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/digitalassets/DigitalAssetsController.java
  annotation: RestController
  annotation_line: 18
  class_line: 19
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
    DELETE: 1
  total: 3
  multipart_file_parameters: 2
- controller: ComplianceController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/ComplianceController.java
  annotation: RestController
  annotation_line: 21
  class_line: 25
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 1
    PUT: 1
  total: 5
- controller: DistributionController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/DistributionController.java
  annotation: RestController
  annotation_line: 48
  class_line: 51
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    POST: 7
    PUT: 2
    DELETE: 2
  total: 13
  multipart_file_parameters: 4
- controller: ItemHierarchyController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/ItemHierarchyController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    POST: 1
    PUT: 1
    DELETE: 1
  total: 5
- controller: ItemOverviewController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/ItemOverviewController.java
  annotation: RestController
  annotation_line: 39
  class_line: 44
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
    POST: 2
    PUT: 1
  total: 4
- controller: SellingAttributesV2Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/SellingAttributesV2Controller.java
  annotation: RestController
  annotation_line: 19
  class_line: 20
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    PUT: 1
    DELETE: 2
  total: 4
- controller: TransientItemController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/TransientItemController.java
  annotation: RestController
  annotation_line: 27
  class_line: 33
  class_level_path: none
  mapping_source: controller_only
  operations:
    PUT: 1
  total: 1
- controller: EgAttributeSourceInfoController
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/EgAttributeSourceInfoController.java
  annotation: RestController
  annotation_line: 14
  class_line: 16
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: EnrichmentGatewayController
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/EnrichmentGatewayController.java
  annotation: RestController
  annotation_line: 30
  class_line: 31
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 3
    PUT: 1
    DELETE: 1
  total: 5
- controller: HierarchyGroupController
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/HierarchyGroupController.java
  annotation: RestController
  annotation_line: 14
  class_line: 16
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 2
  total: 3
- controller: LoadGtinController
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/LoadGtinController.java
  annotation: RestController
  annotation_line: 19
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: IngredientsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ingredients/IngredientsController.java
  annotation: RestController
  annotation_line: 21
  class_line: 23
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    PUT: 1
    DELETE: 2
  total: 5
- controller: CorporateDataController
  file: source/src/main/java/com/albertsons/meitem/controller/item/internal/CorporateDataController.java
  annotation: RestController
  annotation_line: 13
  class_line: 16
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: InternalController
  file: source/src/main/java/com/albertsons/meitem/controller/item/internal/InternalController.java
  annotation: RestController
  annotation_line: 29
  class_line: 31
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 2
    PUT: 1
  total: 4
- controller: MaintainanceHistoryController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintainanceHistoryController.java
  annotation: RestController
  annotation_line: 12
  class_line: 14
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: MaintainancePreviewController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintainancePreviewController.java
  annotation: RestController
  annotation_line: 17
  class_line: 19
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
  total: 2
- controller: MaintenanceComplianceController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceComplianceController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    PUT: 1
  total: 2
- controller: MaintenanceDeleteController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceDeleteController.java
  annotation: RestController
  annotation_line: 21
  class_line: 23
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    DELETE: 2
  total: 2
- controller: MaintenanceDistributionController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceDistributionController.java
  annotation: RestController
  annotation_line: 16
  class_line: 17
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 2
    PUT: 1
  total: 4
- controller: MaintenanceHierarchyController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceHierarchyController.java
  annotation: RestController
  annotation_line: 26
  class_line: 28
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 4
    PUT: 1
  total: 8
- controller: MaintenanceItemOverviewOverviewController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceItemOverviewOverviewController.java
  annotation: RestController
  annotation_line: 20
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    PUT: 1
  total: 3
- controller: MaintenanceMetaDataController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceMetaDataController.java
  annotation: RestController
  annotation_line: 11
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: ManageItemListEligibleActionsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/ManageItemListEligibleActionsController.java
  annotation: RestController
  annotation_line: 11
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: MasterDataController
  file: source/src/main/java/com/albertsons/meitem/controller/item/masterdata/MasterDataController.java
  annotation: RestController
  annotation_line: 66
  class_line: 75
  class_level_path: /orgmas
  mapping_source: controller_only
  operations:
    GET: 35
    POST: 4
    DELETE: 1
  total: 40
- controller: VendorWimSubController
  file: source/src/main/java/com/albertsons/meitem/controller/item/masterdata/VendorWimSubController.java
  annotation: RestController
  annotation_line: 13
  class_line: 15
  class_level_path: /orgmas
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: ItemIngredientNutritionInfoController
  file: source/src/main/java/com/albertsons/meitem/controller/item/nutritioninfo/ItemIngredientNutritionInfoController.java
  annotation: RestController
  annotation_line: 13
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    PUT: 1
  total: 3
- controller: ItemDetailV3Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Detail/ItemDetailV3Controller.java
  annotation: RestController
  annotation_line: 12
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: ItemDetailV3GraphQLController
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Detail/ItemDetailV3GraphQLController.java
  annotation: Controller
  annotation_line: 12
  class_line: 13
  class_level_path: none
  mapping_source: controller_only
  operations:
    GRAPHQL_QUERY: 1
  total: 1
- controller: BulkUploadV3Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Upload/BulkUploadV3Controller.java
  annotation: RestController
  annotation_line: 11
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
  multipart_file_parameters: 2
- controller: DownloadV3Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Upload/DownloadV3Controller.java
  annotation: RestController
  annotation_line: 17
  class_line: 19
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
  total: 2
- controller: BulkUploadV4Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v4Upload/BulkUploadV4Controller.java
  annotation: RestController
  annotation_line: 11
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
  multipart_file_parameters: 2
- controller: DownloadV4Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v4Upload/DownloadV4Controller.java
  annotation: RestController
  annotation_line: 18
  class_line: 20
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
  total: 2
- controller: ItemErrorController
  file: source/src/main/java/com/albertsons/meitem/controller/item/validations/ItemErrorController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: SchemaValidationsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/validations/SchemaValidationsController.java
  annotation: RestController
  annotation_line: 16
  class_line: 18
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: WarehouseDistributionController
  file: source/src/main/java/com/albertsons/meitem/controller/item/warehouse/WarehouseDistributionController.java
  annotation: RestController
  annotation_line: 18
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 2
    PUT: 1
  total: 3
- controller: WarehouseLikeCicController
  file: source/src/main/java/com/albertsons/meitem/controller/item/warehouse/WarehouseLikeCicController.java
  annotation: RestController
  annotation_line: 20
  class_line: 23
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    PUT: 1
  total: 2
- controller: MaintenanceWareHouseController
  file: source/src/main/java/com/albertsons/meitem/controller/item/warehouse/maintenance/MaintenanceWareHouseController.java
  annotation: RestController
  annotation_line: 13
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    PUT: 1
  total: 1
```

### Target Architecture Elements and Credible Failure Scenarios

Inputs for Step 2 resiliency qualification. Step 1 does not classify any control result.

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

## Confirmed Dependencies

Dependencies whose production use is shown by repository code. IBM Db2, Togglz Mongo state, Liquibase Mongo and GraphQL are confirmed but have no registry entry (see `dependency_standard_gaps`).

```yaml
confirmed_dependencies:
- id: mongodb
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: mongodb
  scope: in_scope
  summary: Two MongoClient beans (primary and secondary) plus a Liquibase Mongo connection; MongoTemplate and MongoRepository data access
  binding_refs:
  - MDB-INT-001
  - MDB-INT-002
  - MDB-INT-003
  evidence_refs:
  - EV-C-001
  - EV-C-003
  - EV-C-004
  - EV-C-009
  - EV-C-062
  topic: C
- id: confluent-kafka
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: confluent-kafka
  scope: in_scope
  summary: 'Producer only: KafkaTemplate publish of Optiva messages after item create; consumer and bulk producer beans are conditional and dormant'
  evidence_refs:
  - EV-D-013
  - EV-D-015
  - EV-D-016
  - EV-D-019
  - EV-D-020
  latent_evidence_refs:
  - EV-D-026
  - EV-D-029
  topic: D
- id: storage-blob
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: storage-blob
  scope: in_scope
  summary: BlobContainerClient bean plus per-call BlobServiceClient constructions for digital assets, spreadsheets, images and reports
  evidence_refs:
  - EV-F-001
  - EV-F-005
  - EV-F-006
  - EV-F-007
  - EV-F-012
  topic: F
- id: apim
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: apim
  scope: in_scope
  summary: DCAT image update path only (DCATUtil.passInfoToDCAT with APIM token and subscription key); DCAT BPN lookup sends no APIM headers
  evidence_refs:
  - EV-E-082
  - EV-E-083
  - EV-E-084
  - EV-E-085
  - EV-E-086
  - EV-E-088
  topic: E
- id: http-client
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: http-client
  scope: not_applicable
  summary: WebClient beans, per-call WebClient builders and RestTemplate beans for 19 outbound HTTP dependencies
  evidence_refs:
  - EV-E-040
  - EV-E-041
  - EV-E-053
  - EV-E-054
  - EV-E-056
  - EV-E-067
  topic: E
- id: jvm-runtime
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: jvm-runtime
  scope: not_applicable
  summary: Java 17 Spring Boot 3.3.4 Gradle build with one @SpringBootApplication
  evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-019
  - EV-A-215
  topic: B
- id: ibm-db2
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: 'none (dependency_standard_gaps: ibm-db2)'
  scope: not_declared_in_approved_context
  summary: Hikari Db2 datasource, NamedParameterJdbcTemplate SIMS INSERT/UPDATE, CIC allocation, @Transactional on db2TransactionManager
  evidence_refs:
  - EV-C-019
  - EV-C-020
  - EV-C-032
  - EV-C-033
  - EV-C-034
  - EV-C-035
  architecture_conflict_ref: ARCH-CONFLICT-001
  topic: C
- id: togglz-mongodb-feature-flags
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: 'none (dependency_standard_gaps: togglz-mongodb-feature-flags)'
  scope: not_applicable
  summary: Togglz feature state in MongoDB (secondary client); feature checks on the inbound filter path
  evidence_refs:
  - EV-C-012
  - EV-B-151
  - EV-G-047
  topic: B, C, G
- id: liquibase-mongodb
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: 'none (dependency_standard_gaps: liquibase-mongodb)'
  scope: not_applicable
  summary: Mongo connection opened at startup by LiquibaseConfig; no active changeSets
  evidence_refs:
  - EV-C-014
  - EV-C-015
  - EV-F-081
  topic: C, F
- id: graphql
  classification: confirmed
  activation_signal: production_code_evidence
  registry_standard: 'none (dependency_standard_gaps: graphql)'
  scope: not_applicable
  summary: One GraphQL query handler bound to schema.graphqls; graphiql enabled
  evidence_refs:
  - EV-E-031
  - EV-E-032
  - EV-B-033
  - EV-E-003
  topic: B, E
```

```yaml
kafka_dependency_facts:
  spring_kafka:
    declared_version: 3.2.4
    declaration: explicit implementation dependency
    evidence:
    - EV-D-001
  kafka_clients:
    declared_version: 3.9.1
    declaration: explicit implementation dependency
    evidence:
    - EV-D-002
    effective_version_note: io.spring.dependency-management 1.0.15.RELEASE lets an explicit dependency version override the Spring Boot 3.3.4 managed version by default; Gradle resolution was not executed in this inventory (UNC-D-001).
  spring_kafka_test:
    declared_version: 3.2.4
    scope: testImplementation
    evidence:
    - EV-D-003
  spring_boot_plugin:
    version: 3.3.4
    dependency_management_plugin: 1.0.15.RELEASE
    evidence:
    - EV-D-004
  kafka_streams_dependency_declared: false
  schema_registry_or_avro_declared: false
  observation: No schema registry, Avro, or Kafka Streams dependency is declared in build.gradle; messages are String-serialized JSON.
```

```yaml
apim_inventory:
  context_declaration:
    source: application-context/application-architecture-context.yml
    service_key: apim
    assessment_scope: in_scope
    platform_capability_expectation: required
    rationale_summary: DCAT APIs through APIM using Ocp-Apim-Subscription-Key (APIMConfig, DCATUtil); APIM API definitions under apim/
    evidence_refs:
    - EV-E-096
    - EV-E-097
  repository_observed_apim_client_usage:
    subscription_key_header_call_sites: 1
    call_site: DCATUtil.setHeaders -> passInfoToDCAT (PUT dcatUpdateImageURL)
    token_endpoint: APIMUtil.getAPIMToken (POST apim.url, default restTemplate, no cache)
    config_binding: APIMConfig root maps apim and apimApiHeader
    dcat_bpn_lookup: no APIM headers; getBPNFromAPIMURL unused
    other_dependencies_traversing_apim: not determinable from repository (EG-E-002)
    evidence_refs:
    - EV-E-047
    - EV-E-082
    - EV-E-083
    - EV-E-084
    - EV-E-085
    - EV-E-086
    - EV-E-087
    - EV-E-088
  context_vs_repository: consistent for DCAT update; context names DCAT generally while the BPN lookup call site carries no APIM headers (recorded, not a conflict)
  apim_definitions_presence:
    assessment_domain: 'deployment_configuration (disabled): presence and counts only'
    root: source/apim/azure
    regions:
      east-us: 11
      west-us: 13
    environments_east_us:
    - dev
    - dev2
    - dev3
    - dev4
    - perf
    - prod
    - qa
    - qa2
    - qa3
    - qa4
    - stage
    environments_west_us:
    - dev
    - dev2
    - dev3
    - dev4
    - perf
    - perf2
    - prod
    - qa
    - qa2
    - qa3
    - qa4
    - qa5
    - stage
    files_total: 48
    vars_yml_files: 24
    swagger_yml_files: 24
    swagger_paths_each: 227
    swagger_operations_each: 248
    api_folder_name_pattern: meitem-service-internal-<env> (west-us/qa5 folder is meitem-service-internal-qa)
    comparison_with_code:
      rest_mapping_annotations: 261
      swagger_operations: 248
      note: counts differ by 13; per-operation reconciliation not performed (disabled domain)
    deployed_gateway_behavior: not derived
```

### Build Declarations

```yaml
declared_dependencies_B:
  count: 78
  parse_basis: regex over every dependency declaration line in source/build.gradle (string-notation coordinates)
  entries:
  - {line: 33, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-aop, version: bom_managed, evidence_ref: EV-B-004}
  - {line: 34, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-web, version: bom_managed, evidence_ref: EV-B-004}
  - {line: 35, configuration: runtimeOnly, group: org.springframework.boot, artifact: spring-boot-devtools, version: bom_managed, evidence_ref: EV-B-004}
  - {line: 36, configuration: runtimeOnly, group: io.micrometer, artifact: micrometer-registry-prometheus, version: bom_managed, evidence_ref: EV-B-004}
  - {line: 41, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-web, version: bom_managed, evidence_ref: EV-B-005}
  - {line: 42, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-data-jpa, version: bom_managed, evidence_ref: EV-B-005}
  - {line: 43, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-data-mongodb, version: bom_managed, evidence_ref: EV-B-005}
  - {line: 44, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-actuator, version: bom_managed, evidence_ref: EV-B-005}
  - {line: 45, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-validation, version: bom_managed, evidence_ref: EV-B-005}
  - {line: 46, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-aop, version: 3.2.5, evidence_ref: EV-B-006}
  - {line: 47, configuration: implementation, group: org.springframework.retry, artifact: spring-retry, version: 1.3.1, evidence_ref: EV-B-006}
  - {line: 48, configuration: implementation, group: org.springframework.kafka, artifact: spring-kafka, version: 3.2.4, evidence_ref: EV-B-006}
  - {line: 49, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-mail, version: bom_managed, evidence_ref: EV-B-007}
  - {line: 50, configuration: implementation, group: com.ibm.db2.jcc, artifact: db2jcc, version: db2jcc4, evidence_ref: EV-B-007}
  - {line: 51, configuration: implementation, group: org.projectlombok, artifact: lombok, version: 1.18.32, evidence_ref: EV-B-007}
  - {line: 52, configuration: implementation, group: org.owasp.encoder, artifact: encoder, version: 1.2.3, evidence_ref: EV-B-008}
  - {line: 53, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-security, version: bom_managed, evidence_ref: EV-B-008}
  - {line: 54, configuration: implementation, group: org.owasp.esapi, artifact: esapi, version: 2.5.3.0, evidence_ref: EV-B-008}
  - {line: 58, configuration: implementation, group: org.modelmapper, artifact: modelmapper, version: 3.1.0, evidence_ref: EV-B-009}
  - {line: 59, configuration: implementation, group: org.apache.commons, artifact: commons-lang3, version: 3.13.0, evidence_ref: EV-B-009}
  - {line: 60, configuration: implementation, group: io.micrometer, artifact: micrometer-registry-prometheus, version: 1.12.5, evidence_ref: EV-B-009}
  - {line: 61, configuration: implementation, group: org.apache.directory.studio, artifact: org.apache.commons.codec, version: '1.8', evidence_ref: EV-B-009}
  - {line: 62, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-webflux, version: bom_managed, evidence_ref: EV-B-010}
  - {line: 63, configuration: implementation, group: io.netty, artifact: netty-handler, version: 4.1.118.Final, evidence_ref: EV-B-010}
  - {line: 64, configuration: implementation, group: org.apache.tomcat.embed, artifact: tomcat-embed-core, version: 10.1.42, evidence_ref: EV-B-010}
  - {line: 65, configuration: implementation, group: org.springframework, artifact: spring-webmvc, version: 6.1.14, evidence_ref: EV-B-010}
  - {line: 66, configuration: implementation, group: org.springframework, artifact: spring-webflux, version: 6.1.14, evidence_ref: EV-B-010}
  - {line: 67, configuration: implementation, group: org.springframework.security, artifact: spring-security-core, version: 6.4.1, evidence_ref: EV-B-010}
  - {line: 68, configuration: implementation, group: org.springframework.security, artifact: spring-security-web, version: 6.3.4, evidence_ref: EV-B-010}
  - {line: 69, configuration: implementation, group: org.json, artifact: json, version: '20240303', evidence_ref: EV-B-011}
  - {line: 70, configuration: implementation, group: com.jayway.jsonpath, artifact: json-path, version: 2.9.0, evidence_ref: EV-B-011}
  - {line: 71, configuration: implementation, group: org.apache.poi, artifact: poi, version: 5.2.3, evidence_ref: EV-B-011}
  - {line: 72, configuration: implementation, group: org.apache.poi, artifact: poi-ooxml, version: 5.2.3, evidence_ref: EV-B-011}
  - {line: 73, configuration: implementation, group: org.apache.poi, artifact: poi-excelant, version: 5.2.3, evidence_ref: EV-B-011}
  - {line: 74, configuration: implementation, group: org.apache.poi, artifact: poi-ooxml-lite, version: 5.2.3, evidence_ref: EV-B-011}
  - {line: 75, configuration: implementation, group: com.google.guava, artifact: guava, version: 33.2.1-jre, evidence_ref: EV-B-011}
  - {line: 76, configuration: implementation, group: org.togglz, artifact: togglz-console, version: 4.4.0, evidence_ref: EV-B-012}
  - {line: 77, configuration: implementation, group: org.togglz, artifact: togglz-mongodb, version: 4.4.0, evidence_ref: EV-B-012}
  - {line: 78, configuration: implementation, group: com.networknt, artifact: json-schema-validator, version: 1.0.79, evidence_ref: EV-B-012}
  - {line: 79, configuration: implementation, group: org.mapstruct, artifact: mapstruct, version: 1.5.5.Final, evidence_ref: EV-B-012}
  - {line: 80, configuration: implementation, group: org.apache.commons, artifact: commons-text, version: 1.10.0, evidence_ref: EV-B-012}
  - {line: 81, configuration: implementation, group: org.liquibase, artifact: liquibase-core, version: 4.15.0, evidence_ref: EV-B-012}
  - {line: 82, configuration: implementation, group: org.liquibase.ext, artifact: liquibase-mongodb, version: 4.15.0, evidence_ref: EV-B-012}
  - {line: 83, configuration: implementation, group: com.azure, artifact: azure-storage-blob, version: 12.23.0, evidence_ref: EV-B-012}
  - {line: 84, configuration: implementation, group: com.fasterxml.uuid, artifact: java-uuid-generator, version: 4.2.0, evidence_ref: EV-B-012}
  - {line: 85, configuration: implementation, group: net.sf.supercsv, artifact: super-csv, version: 2.4.0, evidence_ref: EV-B-012}
  - {line: 86, configuration: implementation, group: com.nimbusds, artifact: nimbus-jose-jwt, version: 9.41.2, evidence_ref: EV-B-012}
  - {line: 87, configuration: implementation, group: org.springframework.security, artifact: spring-security-oauth2-resource-server, version: 6.3.4, evidence_ref: EV-B-013}
  - {line: 88, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-oauth2-client, version: bom_managed, evidence_ref: EV-B-013}
  - {line: 89, configuration: implementation, group: org.togglz, artifact: togglz-spring-boot-starter, version: 4.4.0, evidence_ref: EV-B-013}
  - {line: 90, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-starter-graphql, version: bom_managed, evidence_ref: EV-B-013}
  - {line: 91, configuration: implementation, group: com.graphql-java, artifact: graphql-java-extended-scalars, version: '22.0', evidence_ref: EV-B-013}
  - {line: 92, configuration: implementation, group: org.springframework.boot, artifact: spring-boot-actuator-autoconfigure, version: 3.3.11, evidence_ref: EV-B-013}
  - {line: 93, configuration: implementation, group: org.apache.kafka, artifact: kafka-clients, version: 3.9.1, evidence_ref: EV-B-013}
  - {line: 94, configuration: implementation, group: commons-beanutils, artifact: commons-beanutils, version: 1.11.0, evidence_ref: EV-B-013}
  - {line: 95, configuration: implementation, group: org.springframework.security, artifact: spring-security-crypto, version: 6.3.8, evidence_ref: EV-B-013}
  - {line: 96, configuration: implementation, group: net.minidev, artifact: json-smart, version: 2.5.2, evidence_ref: EV-B-013}
  - {line: 97, configuration: implementation, group: commons-fileupload, artifact: commons-fileupload, version: 1.6.0, evidence_ref: EV-B-013}
  - {line: 98, configuration: implementation, group: com.albertsons, artifact: meitem-core, version: 3.0.9.2-RELEASE-46.0, evidence_ref: EV-B-013}
  - {line: 99, configuration: implementation, group: com.albertsons, artifact: meitem-common-module, version: 1.5.3.8-RELEASE-46.0, evidence_ref: EV-B-013}
  - {line: 101, configuration: testImplementation, group: org.springframework.boot, artifact: spring-boot-starter-test, version: 2.5.4, evidence_ref: EV-B-014}
  - {line: 102, configuration: testImplementation, group: org.springframework.kafka, artifact: spring-kafka-test, version: 3.2.4, evidence_ref: EV-B-014}
  - {line: 103, configuration: testImplementation, group: org.mockito, artifact: mockito-core, version: 4.5.1, evidence_ref: EV-B-014}
  - {line: 104, configuration: testImplementation, group: de.flapdoodle.embed, artifact: de.flapdoodle.embed.mongo, version: 3.5.4, evidence_ref: EV-B-014}
  - {line: 105, configuration: testImplementation, group: io.projectreactor, artifact: reactor-test, version: 3.6.0, evidence_ref: EV-B-014}
  - {line: 106, configuration: testImplementation, group: org.springframework.security, artifact: spring-security-test, version: bom_managed, evidence_ref: EV-B-014}
  - {line: 107, configuration: testImplementation, group: com.squareup.okhttp3, artifact: mockwebserver, version: 4.9.3, evidence_ref: EV-B-014}
  - {line: 108, configuration: testImplementation, group: com.squareup.okhttp3, artifact: okhttp, version: 4.9.3, evidence_ref: EV-B-014}
  - {line: 110, configuration: runtimeOnly, group: com.h2database, artifact: h2, version: 2.2.220, evidence_ref: EV-B-015}
  - {line: 111, configuration: compileOnly, group: org.projectlombok, artifact: lombok, version: 1.18.32, evidence_ref: EV-B-015}
  - {line: 112, configuration: annotationProcessor, group: org.projectlombok, artifact: lombok, version: 1.18.32, evidence_ref: EV-B-015}
  - {line: 113, configuration: implementation, group: fileTree, artifact: libs/*.jar, version: not_applicable, evidence_ref: EV-B-015}
  - {line: 114, configuration: testImplementation, group: org.junit.jupiter, artifact: junit-jupiter-api, version: 5.9.2, evidence_ref: EV-B-015}
  - {line: 115, configuration: testRuntimeOnly, group: org.junit.jupiter, artifact: junit-jupiter-engine, version: 5.9.2, evidence_ref: EV-B-015}
  - {line: 116, configuration: annotationProcessor, group: org.mapstruct, artifact: mapstruct-processor, version: 1.5.5.Final, evidence_ref: EV-B-015}
  - {line: 117, configuration: implementation, group: org.springdoc, artifact: springdoc-openapi-starter-webmvc-ui, version: 2.4.0, evidence_ref: EV-B-015}
  - {line: 118, configuration: testImplementation, group: org.togglz, artifact: togglz-testing, version: 3.1.2, evidence_ref: EV-B-015}
  - {line: 119, configuration: testImplementation, group: org.togglz, artifact: togglz-junit, version: 3.1.2, evidence_ref: EV-B-015}
```

```yaml
version_pins_vs_boot_bom:
  basis: Explicit versions in build.gradle compared with spring-boot-dependencies 3.3.0 and 3.3.8 POMs from the local Maven cache; the 3.3.4 BOM POM is not cached, so the two neighbouring releases bracket the managed value. For spring-boot-* artifacts the comparison is against the plugin version 3.3.4.
  resolved_classpath_status: not_determined (Gradle was not run; io.spring.dependency-management resolution of mixed explicit and managed versions is not reproduced here)
  entries:
  - {coordinates: 'org.springframework.kafka:spring-kafka', declared_version: 3.2.4, build_gradle_line: 48, bom_property: spring-kafka.version, bom_reference_low: 3.2.0, bom_reference_high: 3.2.6, relation: same_minor_line, evidence_ref: EV-B-006}
  - {coordinates: 'org.springframework.kafka:spring-kafka-test', declared_version: 3.2.4, build_gradle_line: 102, bom_property: spring-kafka.version, bom_reference_low: 3.2.0, bom_reference_high: 3.2.6, relation: same_minor_line, evidence_ref: EV-B-014}
  - {coordinates: 'org.apache.kafka:kafka-clients', declared_version: 3.9.1, build_gradle_line: 93, bom_property: kafka.version, bom_reference_low: 3.7.0, bom_reference_high: 3.7.2, relation: newer_minor_than_bom_line, evidence_ref: EV-B-013}
  - {coordinates: 'org.springframework.boot:spring-boot-actuator-autoconfigure', declared_version: 3.3.11, build_gradle_line: 92, bom_property: spring boot plugin, bom_reference_low: 3.3.4, bom_reference_high: 3.3.4, relation: newer_patch_than_plugin, evidence_ref: EV-B-013}
  - {coordinates: 'org.springframework.boot:spring-boot-starter-aop', declared_version: 3.2.5, build_gradle_line: 46, bom_property: spring boot plugin, bom_reference_low: 3.3.4, bom_reference_high: 3.3.4, relation: older_minor_than_plugin, evidence_ref: EV-B-006}
  - {coordinates: 'org.springframework.boot:spring-boot-starter-test', declared_version: 2.5.4, build_gradle_line: 101, bom_property: spring boot plugin, bom_reference_low: 3.3.4, bom_reference_high: 3.3.4, relation: different_major_than_plugin, evidence_ref: EV-B-014}
  - {coordinates: 'org.apache.tomcat.embed:tomcat-embed-core', declared_version: 10.1.42, build_gradle_line: 64, bom_property: tomcat.version, bom_reference_low: 10.1.24, bom_reference_high: 10.1.34, relation: newer_patch_than_bom_line, evidence_ref: EV-B-010}
  - {coordinates: 'org.springframework:spring-webmvc', declared_version: 6.1.14, build_gradle_line: 65, bom_property: spring-framework.version, bom_reference_low: 6.1.8, bom_reference_high: 6.1.16, relation: same_minor_line, evidence_ref: EV-B-010}
  - {coordinates: 'org.springframework:spring-webflux', declared_version: 6.1.14, build_gradle_line: 66, bom_property: spring-framework.version, bom_reference_low: 6.1.8, bom_reference_high: 6.1.16, relation: same_minor_line, evidence_ref: EV-B-010}
  - {coordinates: 'org.springframework.security:spring-security-core', declared_version: 6.4.1, build_gradle_line: 67, bom_property: spring-security.version, bom_reference_low: 6.3.0, bom_reference_high: 6.3.6, relation: newer_minor_than_bom_line, evidence_ref: EV-B-010}
  - {coordinates: 'org.springframework.security:spring-security-web', declared_version: 6.3.4, build_gradle_line: 68, bom_property: spring-security.version, bom_reference_low: 6.3.0, bom_reference_high: 6.3.6, relation: same_minor_line, evidence_ref: EV-B-010}
  - {coordinates: 'org.springframework.security:spring-security-crypto', declared_version: 6.3.8, build_gradle_line: 95, bom_property: spring-security.version, bom_reference_low: 6.3.0, bom_reference_high: 6.3.6, relation: newer_patch_than_bom_line, evidence_ref: EV-B-013}
  - {coordinates: 'org.springframework.security:spring-security-oauth2-resource-server', declared_version: 6.3.4, build_gradle_line: 87, bom_property: spring-security.version, bom_reference_low: 6.3.0, bom_reference_high: 6.3.6, relation: same_minor_line, evidence_ref: EV-B-013}
  - {coordinates: 'io.micrometer:micrometer-registry-prometheus', declared_version: 1.12.5, build_gradle_line: 60, bom_property: micrometer.version, bom_reference_low: 1.13.0, bom_reference_high: 1.13.10, relation: older_minor_than_bom_line, evidence_ref: EV-B-009}
  - {coordinates: 'io.netty:netty-handler', declared_version: 4.1.118.Final, build_gradle_line: 63, bom_property: netty.version, bom_reference_low: 4.1.110.Final, bom_reference_high: 4.1.117.Final, relation: newer_patch_than_bom_line, evidence_ref: EV-B-010}
  - {coordinates: 'org.mockito:mockito-core', declared_version: 4.5.1, build_gradle_line: 103, bom_property: mockito.version, bom_reference_low: 5.11.0, bom_reference_high: 5.11.0, relation: different_major_than_bom_line, evidence_ref: EV-B-014}
  - {coordinates: 'org.springframework.retry:spring-retry', declared_version: 1.3.1, build_gradle_line: 47, bom_property: spring-retry.version, bom_reference_low: 2.0.6, bom_reference_high: 2.0.11, relation: different_major_than_bom_line, evidence_ref: EV-B-006}
  - {coordinates: 'org.projectlombok:lombok', declared_version: 1.18.32, build_gradle_line: 51, bom_property: lombok.version, bom_reference_low: 1.18.32, bom_reference_high: 1.18.36, relation: same_minor_line, evidence_ref: EV-B-007}
  - {coordinates: 'com.jayway.jsonpath:json-path', declared_version: 2.9.0, build_gradle_line: 70, bom_property: json-path.version, bom_reference_low: 2.9.0, bom_reference_high: 2.9.0, relation: equal, evidence_ref: EV-B-011}
  - {coordinates: 'net.minidev:json-smart', declared_version: 2.5.2, build_gradle_line: 96, bom_property: json-smart.version, bom_reference_low: 2.5.1, bom_reference_high: 2.5.1, relation: newer_patch_than_bom_line, evidence_ref: EV-B-013}
  - {coordinates: 'com.h2database:h2', declared_version: 2.2.220, build_gradle_line: 110, bom_property: h2.version, bom_reference_low: 2.2.224, bom_reference_high: 2.2.224, relation: older_patch_than_bom_line, evidence_ref: EV-B-015}
  - {coordinates: 'org.liquibase:liquibase-core', declared_version: 4.15.0, build_gradle_line: 81, bom_property: liquibase.version, bom_reference_low: 4.27.0, bom_reference_high: 4.27.0, relation: older_minor_than_bom_line, evidence_ref: EV-B-012}
  - {coordinates: 'org.apache.commons:commons-lang3', declared_version: 3.13.0, build_gradle_line: 59, bom_property: commons-lang3.version, bom_reference_low: 3.14.0, bom_reference_high: 3.14.0, relation: older_minor_than_bom_line, evidence_ref: EV-B-009}
  - {coordinates: 'org.junit.jupiter:junit-jupiter-api/engine', declared_version: 5.9.2, build_gradle_line: 114, bom_property: junit-jupiter.version, bom_reference_low: 5.10.2, bom_reference_high: 5.10.5, relation: older_minor_than_bom_line, evidence_ref: EV-B-015}
  - {coordinates: 'com.squareup.okhttp3:okhttp / mockwebserver', declared_version: 4.9.3, build_gradle_line: 108, bom_property: okhttp.version, bom_reference_low: 4.12.0, bom_reference_high: 4.12.0, relation: older_minor_than_bom_line, evidence_ref: EV-B-014}
  - {coordinates: 'com.graphql-java:graphql-java-extended-scalars', declared_version: '22.0', build_gradle_line: 91, bom_property: graphql-java.version, bom_reference_low: '22.0', bom_reference_high: '22.3', relation: same_major_as_graphql_java, evidence_ref: EV-B-013}
```

```yaml
local_artifact_cache_B:
  gradle_cache_present: false
  maven_repository_present: true
  spring_boot_dependencies_3_3_4_pom: absent (3.3.0 and 3.3.8 present)
  spring_boot_3_3_x_jars: absent (spring-boot and spring-boot-autoconfigure 3.3.8 POM only; actuator-autoconfigure 3.3.11 POM only); jars present for 3.2.0 and 3.4.x/3.5.x
  spring_kafka_3_2_4_jar: present
  kafka_clients_3_9_1_jar: present
  togglz_artifacts: absent
  db2jcc_artifact: absent
  meitem_core_and_common_module: absent (com/albertsons contains only unrelated loyalty-platform artifacts)
  liquibase_artifacts: absent
```

```yaml
libs_directory_jars:
  jars:
  - jar: source/libs/contentone-java-sdk-3.1.20.jar
    size_bytes: 1050586
    packages: com.oneworldsync.contentone.{api,auth,model}
    manifest_agent_entry: none
    main_code_imports: 3
  - jar: source/libs/db2jcc_license_cisuz.jar
    size_bytes: 2068
    packages: com.ibm.db2.jcc.licenses
    manifest_agent_entry: none
    main_code_imports: 0
  - jar: source/libs/opentelemetry-javaagent.jar
    size_bytes: 18187353
    packages: io.opentelemetry.javaagent (+ inst/ classdata)
    manifest_agent_entry: Premain-Class and Agent-Class io.opentelemetry.javaagent.OpenTelemetryAgent; Implementation-Version 1.32.0
    main_code_imports: 1
  - jar: source/libs/pyroscope.jar
    size_bytes: 10017620
    packages: io.pyroscope.*
    manifest_agent_entry: Premain-Class io.pyroscope.javaagent.PyroscopeAgent
    main_code_imports: 0
  note: 'All four jars are on the compile and runtime classpath through implementation fileTree(dir: libs, include: *.jar). Agent attachment through -javaagent is not evidenced in enabled-domain files; container and CI files that may reference these jars are disabled domains and were not read.'
```

## Declared-Only Dependencies

Libraries declared in the build without production use. A declared-only dependency activates no standard.

```yaml
declared_only_dependencies:
- library: spring-boot-starter-data-jpa
  coordinates: org.springframework.boot:spring-boot-starter-data-jpa
  usage_status: declared_only
  basis: Only jakarta.persistence.Id annotation imports (25 files, Mongo model classes); 0 imports of org.springframework.data.jpa, @Entity or EntityManager. spring.jpa.* keys are present; Boot JPA auto-configuration activation against the DB2 DataSource is a runtime question (topic C).
  evidence_ref: EV-B-135
  activates_standard: false
- library: spring-boot-starter-mail
  coordinates: org.springframework.boot:spring-boot-starter-mail
  usage_status: declared_only
  basis: 0 JavaMailSender/MimeMessage usages; spring.mail.* keys are commented out in application.yml; two @Value references to spring.mail.* are commented out. Email is sent through an HTTP call to the batch service (topic E).
  evidence_ref: EV-B-066
  activates_standard: false
- library: spring-security-oauth2-resource-server
  coordinates: org.springframework.security:spring-security-oauth2-resource-server:6.3.4
  usage_status: declared_only
  basis: 0 imports; no oauth2ResourceServer() DSL; no spring.security.oauth2.resourceserver keys. Inbound JWT checks are custom (JwtTokenFilter, DynamicJwtTokenValidator with nimbus).
  evidence_ref: EV-B-013
  activates_standard: false
- library: spring-security-crypto
  coordinates: org.springframework.security:spring-security-crypto:6.3.8
  usage_status: declared_only
  basis: 0 imports of org.springframework.security.crypto.
  evidence_ref: EV-B-013
  activates_standard: false
- library: graphql-java-extended-scalars
  coordinates: com.graphql-java:graphql-java-extended-scalars:22.0
  usage_status: declared_only
  basis: 0 imports of graphql.scalars / ExtendedScalars; the Date scalar is custom (DateScalarConfig).
  evidence_ref: EV-B-013
  activates_standard: false
- library: h2
  coordinates: com.h2database:h2:2.2.220
  usage_status: declared_only
  basis: Referenced only by test configuration (org.h2.Driver in application-test.yml).
  evidence_ref: EV-B-092
  activates_standard: false
- library: spring-boot-devtools
  coordinates: org.springframework.boot:spring-boot-devtools
  usage_status: declared_only
  basis: Declared on runtimeOnly (not developmentOnly); no code references.
  evidence_ref: EV-B-004
  activates_standard: false
- library: pyroscope (libs jar)
  coordinates: libs/pyroscope.jar
  usage_status: declared_only
  basis: Manifest Premain-Class io.pyroscope.javaagent.PyroscopeAgent; 0 io.pyroscope imports; agent attachment not evidenced in enabled-domain files.
  evidence_ref: EV-B-015
  activates_standard: false
- library: commons-fileupload
  coordinates: commons-fileupload:commons-fileupload:1.6.0
  usage_status: declared_only
  basis: 0 imports of org.apache.commons.fileupload; multipart handled by Spring MultipartFile.
  evidence_ref: EV-B-013
  activates_standard: false
- library: contentone-java-sdk (libs jar)
  coordinates: libs/contentone-java-sdk-3.1.20.jar
  usage_status: model_types_only
  basis: Only model classes imported by 3 gdsn DTO files; no SDK client invoked; no registry gap recorded (K12)
  evidence_ref: EV-B-163
  activates_standard: false
```

### Library Usage Catalog

```yaml
library_usage:
- library: spring-boot-starter-web
  coordinates: org.springframework.boot:spring-boot-starter-web
  gradle_configuration: implementation (declared twice)
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 125
  notes: Servlet MVC controllers, interceptors and filters; embedded Tomcat runtime.
  evidence_ref: EV-B-133
- library: spring-boot-starter-webflux
  coordinates: org.springframework.boot:spring-boot-starter-webflux
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 25
  notes: 'WebClient used as an outbound HTTP client (22 WebClient.builder/create sites in 14 files); application remains servlet-based. Detail: topic E.'
  evidence_ref: EV-B-134
- library: spring-boot-starter-data-jpa
  coordinates: org.springframework.boot:spring-boot-starter-data-jpa
  gradle_configuration: implementation
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 28
  notes: Only jakarta.persistence.Id annotation imports (25 files, Mongo model classes); 0 imports of org.springframework.data.jpa, @Entity or EntityManager. spring.jpa.* keys are present; Boot JPA auto-configuration activation against the DB2 DataSource is a runtime question (topic C).
  evidence_ref: EV-B-135
- library: spring-jdbc (via data-jpa starter)
  coordinates: transitive
  gradle_configuration: transitive
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 16
  notes: 'NamedParameterJdbcTemplate in ItemDB2Repository; HikariDataSource built manually in Db2DatasourceConfig. Detail: topic C.'
  evidence_ref: EV-B-136
- library: spring-boot-starter-data-mongodb
  coordinates: org.springframework.boot:spring-boot-starter-data-mongodb
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 252
  notes: 'MongoTemplate referenced in 67 files; two MongoClient beans (primary, secondary). Detail: topic C.'
  evidence_ref: EV-B-137
- library: spring-boot-starter-actuator
  coordinates: org.springframework.boot:spring-boot-starter-actuator (+ actuator-autoconfigure 3.3.11 pin)
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: configuration_binding
  importing_main_files: 0
  notes: 'No org.springframework.boot.actuate imports in main code; activated through management.* configuration (exposure health/info/prometheus/metrics). No custom HealthIndicator classes. Detail: topic G.'
  evidence_ref: EV-B-062
- library: spring-boot-starter-validation
  coordinates: org.springframework.boot:spring-boot-starter-validation
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 49
  notes: jakarta.validation imports.
  evidence_ref: EV-B-138
- library: spring-boot-starter-aop
  coordinates: org.springframework.boot:spring-boot-starter-aop (unversioned and :3.2.5)
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 6
  notes: AspectJ advices in the aspect package plus ExecutionTimeAdvice; @EnableAspectJAutoProxy(proxyTargetClass = true).
  evidence_ref: EV-B-139
- library: spring-retry
  coordinates: org.springframework.retry:spring-retry:1.3.1
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 10
  notes: '@EnableRetry on the main class; 9 @Retryable sites; no @Recover, no RetryTemplate.'
  evidence_ref: EV-B-140
- library: spring-kafka
  coordinates: org.springframework.kafka:spring-kafka:3.2.4
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 7
  notes: 'KafkaTemplate producer via KafkaPublishConfig (profile !test); consumer config and @KafkaListener gated by meitem.kafka.consumer.auto.start (commented out). Detail: topic D.'
  evidence_ref: EV-B-141
- library: kafka-clients
  coordinates: org.apache.kafka:kafka-clients:3.9.1
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 6
  notes: ProducerConfig/SaslConfigs/CommonClientConfigs imports.
  evidence_ref: EV-B-142
- library: spring-boot-starter-mail
  coordinates: org.springframework.boot:spring-boot-starter-mail
  gradle_configuration: implementation
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 0
  notes: 0 JavaMailSender/MimeMessage usages; spring.mail.* keys are commented out in application.yml; two @Value references to spring.mail.* are commented out. Email is sent through an HTTP call to the batch service (topic E).
  evidence_ref: EV-B-066
- library: db2jcc
  coordinates: com.ibm.db2.jcc:db2jcc:db2jcc4 (+ libs/db2jcc_license_cisuz.jar)
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: configuration_binding
  importing_main_files: 0
  notes: 'No com.ibm.db2 imports; driver selected by jdbc.datasource.driver-class-name=com.ibm.db2.jcc.DB2Driver bound in Db2DatasourceConfig. Detail: topic C.'
  evidence_ref: EV-B-087
- library: lombok
  coordinates: org.projectlombok:lombok:1.18.32
  gradle_configuration: implementation + compileOnly + annotationProcessor
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 905
  notes: Imported in 905 main files; also on the implementation (runtime) configuration.
  evidence_ref: EV-B-143
- library: owasp-encoder
  coordinates: org.owasp.encoder:encoder:1.2.3
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 2
  notes: Encode.forHtml in ExcelSanitizeUtil and RequestWrapper.
  evidence_ref: EV-B-144
- library: owasp-esapi
  coordinates: org.owasp.esapi:esapi:2.5.3.0:jakarta
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 40
  notes: ESAPI.getLogger used in 39 files; ESAPI.properties in main resources.
  evidence_ref: EV-B-145
- library: spring-boot-starter-security
  coordinates: org.springframework.boot:spring-boot-starter-security (+ security-core 6.4.1, security-web 6.3.4 pins)
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 3
  notes: Two mutually exclusive SecurityFilterChain configurations keyed by security.enabled.
  evidence_ref: EV-B-146
- library: spring-security-oauth2-resource-server
  coordinates: org.springframework.security:spring-security-oauth2-resource-server:6.3.4
  gradle_configuration: implementation
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 0
  notes: 0 imports; no oauth2ResourceServer() DSL; no spring.security.oauth2.resourceserver keys. Inbound JWT checks are custom (JwtTokenFilter, DynamicJwtTokenValidator with nimbus).
  evidence_ref: EV-B-013
- library: spring-boot-starter-oauth2-client
  coordinates: org.springframework.boot:spring-boot-starter-oauth2-client
  gradle_configuration: implementation
  usage_status: conditional
  usage_basis: configuration_binding
  importing_main_files: 0
  notes: oauth2Login() and application-oauth2.properties registration keys are active only when security.enabled=true (default false).
  evidence_ref: EV-B-089
- library: spring-security-crypto
  coordinates: org.springframework.security:spring-security-crypto:6.3.8
  gradle_configuration: implementation
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 0
  notes: 0 imports of org.springframework.security.crypto.
  evidence_ref: EV-B-013
- library: nimbus-jose-jwt
  coordinates: com.nimbusds:nimbus-jose-jwt:9.41.2
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 2
  notes: JWKSet.load / RSASSAVerifier in DynamicJwtTokenValidator; JwtTokenFilter imports a nimbus-shaded gson type.
  evidence_ref: EV-B-147
- library: modelmapper
  coordinates: org.modelmapper:modelmapper:3.1.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 42
  notes: ModelMapper beans in AppConfig.
  evidence_ref: EV-B-148
- library: apache-poi
  coordinates: org.apache.poi:poi, poi-ooxml, poi-excelant, poi-ooxml-lite 5.2.3
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 7
  notes: XSSFWorkbook/HSSFWorkbook for uploads; SXSSFWorkbook for report writing.
  evidence_ref: EV-B-149
- library: guava
  coordinates: com.google.guava:guava:33.2.1-jre
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 4
  notes: Iterables helpers in 4 files.
  evidence_ref: EV-B-150
- library: togglz
  coordinates: org.togglz:togglz-console, togglz-mongodb, togglz-spring-boot-starter 4.4.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 99
  notes: FeatureManager injected in 97 files; MongoStateRepository bean in ToggleConfig; console enabled.
  evidence_ref: EV-B-151
- library: json-schema-validator
  coordinates: com.networknt:json-schema-validator:1.0.79
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 1
  notes: JsonSchemaFactory in ValidationService.
  evidence_ref: EV-B-152
- library: mapstruct
  coordinates: org.mapstruct:mapstruct:1.5.5.Final (+ processor)
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 30
  notes: Mapper interfaces in the mapstruct package.
  evidence_ref: EV-B-153
- library: liquibase-core
  coordinates: org.liquibase:liquibase-core:4.15.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 2
  notes: 'Liquibase bean built manually in LiquibaseConfig (LiquibaseAutoConfiguration excluded); LiquibaseService performs update/rollback. Detail: topic C.'
  evidence_ref: EV-B-154
- library: liquibase-mongodb
  coordinates: org.liquibase.ext:liquibase-mongodb:4.15.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 1
  notes: MongoLiquibaseDatabase in LiquibaseConfig.
  evidence_ref: EV-B-155
- library: azure-storage-blob
  coordinates: com.azure:azure-storage-blob:12.23.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 15
  notes: 'BlobContainerClient bean (BlobConfiguration) and Blob clients in 14 files. Detail: topic F.'
  evidence_ref: EV-B-156
- library: java-uuid-generator
  coordinates: com.fasterxml.uuid:java-uuid-generator:4.2.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 2
  notes: Generators.timeBasedGenerator for image file names.
  evidence_ref: EV-B-157
- library: super-csv
  coordinates: net.sf.supercsv:super-csv:2.4.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 2
  notes: CsvBeanWriter in CSV writers.
  evidence_ref: EV-B-158
- library: spring-boot-starter-graphql
  coordinates: org.springframework.boot:spring-boot-starter-graphql
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 4
  notes: RuntimeWiringConfigurer with a custom Date scalar; ItemDetailV3GraphQLController; schema at graphql/schema.graphqls; graphiql enabled.
  evidence_ref: EV-B-159
- library: graphql-java-extended-scalars
  coordinates: com.graphql-java:graphql-java-extended-scalars:22.0
  gradle_configuration: implementation
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 0
  notes: 0 imports of graphql.scalars / ExtendedScalars; the Date scalar is custom (DateScalarConfig).
  evidence_ref: EV-B-013
- library: springdoc-openapi
  coordinates: org.springdoc:springdoc-openapi-starter-webmvc-ui:2.4.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 74
  notes: OpenAPI bean in SwaggerConfig; io.swagger annotations in 74 files; api-docs at /v3/api-docs.
  evidence_ref: EV-B-160
- library: h2
  coordinates: com.h2database:h2:2.2.220
  gradle_configuration: runtimeOnly
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 0
  notes: Referenced only by test configuration (org.h2.Driver in application-test.yml).
  evidence_ref: EV-B-092
- library: spring-boot-devtools
  coordinates: org.springframework.boot:spring-boot-devtools
  gradle_configuration: runtimeOnly
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 0
  notes: Declared on runtimeOnly (not developmentOnly); no code references.
  evidence_ref: EV-B-004
- library: micrometer-registry-prometheus
  coordinates: io.micrometer:micrometer-registry-prometheus (runtimeOnly, managed) and :1.12.5 (implementation)
  gradle_configuration: runtimeOnly + implementation
  usage_status: confirmed
  usage_basis: configuration_binding
  importing_main_files: 0
  notes: No Micrometer core or Prometheus imports; prometheus endpoint exposed via management.endpoints.web.exposure.include.
  evidence_ref: EV-B-062
- library: micrometer-observation
  coordinates: transitive (actuator)
  gradle_configuration: transitive
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 3
  notes: ObservedAspect + PerformanceTrackHandler; 1 @Observed usage.
  evidence_ref: EV-B-161
- library: opentelemetry-javaagent (libs jar)
  coordinates: libs/opentelemetry-javaagent.jar (Implementation-Version 1.32.0)
  gradle_configuration: implementation fileTree
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 1
  notes: LoggingInterceptor imports the agent-shaded Span API; the jar manifest declares Premain-Class/Agent-Class. Agent attachment (-javaagent) is not evidenced in enabled-domain files.
  evidence_ref: EV-B-162
- library: pyroscope (libs jar)
  coordinates: libs/pyroscope.jar
  gradle_configuration: implementation fileTree
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 0
  notes: Manifest Premain-Class io.pyroscope.javaagent.PyroscopeAgent; 0 io.pyroscope imports; agent attachment not evidenced in enabled-domain files.
  evidence_ref: EV-B-015
- library: contentone-java-sdk (libs jar)
  coordinates: libs/contentone-java-sdk-3.1.20.jar
  gradle_configuration: implementation fileTree
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 3
  notes: Jar packages com.oneworldsync.contentone.{api,auth,model}; only model classes imported (3 dto files); 0 api/auth imports.
  evidence_ref: EV-B-163
- library: db2jcc license (libs jar)
  coordinates: libs/db2jcc_license_cisuz.jar
  gradle_configuration: implementation fileTree
  usage_status: confirmed
  usage_basis: configuration_binding
  importing_main_files: 0
  notes: License classes com.ibm.db2.jcc.licenses.* for the DB2 driver.
  evidence_ref: EV-B-015
- library: commons-fileupload
  coordinates: commons-fileupload:commons-fileupload:1.6.0
  gradle_configuration: implementation
  usage_status: declared_only
  usage_basis: no_production_code_evidence
  importing_main_files: 0
  notes: 0 imports of org.apache.commons.fileupload; multipart handled by Spring MultipartFile.
  evidence_ref: EV-B-013
- library: commons-lang3 / commons-text / commons-beanutils / commons-codec
  coordinates: commons-lang3 3.13.0, commons-text 1.10.0, commons-beanutils 1.11.0, org.apache.directory.studio commons.codec 1.8
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 217
  notes: commons-lang3 217 files, commons-text 1 file, commons-beanutils 1 file, commons-codec 0 direct imports.
  evidence_ref: EV-B-164
- library: json libs
  coordinates: org.json 20240303, json-path 2.9.0, json-smart 2.5.2
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 37
  notes: org.json 1 file, json-path 1 file, json-smart (net.minidev) 37 files.
  evidence_ref: EV-B-165
- library: netty-handler / tomcat-embed-core / spring-webmvc / spring-webflux pins
  coordinates: io.netty:netty-handler:4.1.118.Final, tomcat-embed-core:10.1.42, spring-webmvc/webflux 6.1.14
  gradle_configuration: implementation
  usage_status: platform_transitive
  usage_basis: runtime_platform
  importing_main_files: 0
  notes: No direct imports; these pins replace versions of the embedded server and reactive client runtime.
  evidence_ref: EV-B-010
- library: meitem-core (internal)
  coordinates: com.albertsons:meitem-core:3.0.9.2-RELEASE-46.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 510
  notes: Packages com.albertsons.meitem.core.{model,request,response,features,enums,dto,constants,exception} imported in 510 main files; not present in the local Maven cache, so contents are not inspectable.
  evidence_ref: EV-B-166
- library: meitem-common-module (internal)
  coordinates: com.albertsons:meitem-common-module:1.5.3.8-RELEASE-46.0
  gradle_configuration: implementation
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 66
  notes: Packages com.albertsons.meitem.commonlib.{repository,service,utils,helper,mapstruct,validation} imported in 66 main files; MongoConfig/MongoConfigSecondary scan commonlib repository packages; not present in the local Maven cache.
  evidence_ref: EV-B-167
- library: thymeleaf (transitive)
  coordinates: not declared directly
  gradle_configuration: transitive
  usage_status: confirmed
  usage_basis: production_code_evidence
  importing_main_files: 2
  notes: TemplateEngine in WorkflowNotificationConfig and EmailNotificationService; declaring artifact not visible without dependency resolution.
  evidence_ref: EV-B-168
```

## Architecture-Activated Standards

aks-istio activates through the approved target-platform capability route and loads in repository_verifiable_controls_only mode; Istio integration is not evidenced in the repository. appgateway-glb is not activated.

```yaml
architecture_activated_standards:
- id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  integration_status: unconfirmed_in_repository
  capability_declared: 'runtime_platform: aks'
  context_declaration: 'runtime_expectations.jvm-runtime source and target execution_platform: aks; platform_capability_expectations.aks-istio: optional'
  key_mapping_note: 'execution_platform: aks is interpreted as the registry runtime_platform: aks capability'
  registry_capability_activation_allowed: true
  shared_service_effective_scope: in_scope
  istio_repository_evidence: not_observed (approved context rationale states the same)
  integration_dependent_controls: not_assessed
  evidence_refs:
  - EV-A-018
  - EV-A-050
  - EV-A-031
  - EV-A-114
capability_route_not_activated:
- id: appgateway-glb
  candidate_status: not_activated
  exclusion_reason: no_signal_matched
  basis: no repository pattern; approved context platform expectation not_expected and no ingress capability declared; the in_scope scope entry is preserved in scope records only
  evidence_refs:
  - EV-G-057
  - EV-A-109
```

```yaml
capability_route_matching:
- id: aks-istio
  registry_capabilities:
  - 'runtime_platform: aks'
  - 'service_mesh: istio'
  capability_activation_allowed: true
  context_declaration: 'runtime_expectations.runtimes.jvm-runtime.source/target.execution_platform: aks; platform_capability_expectations.aks-istio: optional; service mesh not declared'
  context_status: approved
  route_result: 'approved_target_platform_capability (runtime_platform: aks via execution_platform: aks)'
  evidence:
  - EV-A-018
  - EV-A-050
  - EV-A-114
- id: appgateway-glb
  registry_capabilities:
  - 'ingress: application_gateway'
  - 'ingress: global_load_balancer'
  capability_activation_allowed: true
  context_declaration: 'no ingress capability declared; platform_capability_expectations.appgateway-glb: not_expected; scope entry in_scope'
  context_status: approved
  route_result: no capability match
  evidence:
  - EV-A-050
  - EV-A-033
  - EV-A-109
- id: azure-functions
  registry_capabilities:
  - 'runtime_platform: azure-function'
  capability_activation_allowed: true
  context_declaration: 'execution_platform aks; platform_capability_expectations.azure-functions: not_expected'
  context_status: approved
  route_result: no capability match
  evidence:
  - EV-A-050
  - EV-A-115
- id: jvm-runtime
  registry_capabilities:
  - 'runtime: jvm'
  - 'language: java'
  - 'framework: spring-boot'
  capability_activation_allowed: false
  context_declaration: 'runtime_expectations jvm-runtime required (runtime_family jvm); platform_capability_expectations.jvm-runtime: required'
  context_status: approved
  route_result: capability_activation_not_accepted_by_registry for the capability route; repository-derived profile matches the same capabilities (repository_pattern_evidence)
  evidence:
  - EV-A-018
  - EV-A-116
- id: apim
  registry_capabilities: []
  capability_activation_allowed: false
  context_declaration: 'platform_capability_expectations.apim: required'
  context_status: approved
  route_result: registry entry declares no inventory_capabilities; capability route not available
  evidence:
  - EV-A-050
  - EV-A-108
```

## Resilience Mechanisms

Client construction, timeouts, retries, producer settings, executors and feature flags as observed. No circuit breaker, bulkhead or rate limiter library is present; nine `@Retryable` sites target Mongo exceptions only.

### Outbound HTTP Clients

```yaml
outbound_http_client_construction:
- client_id: CL-E-001
  kind: WebClient bean
  name: getWebClient (@Primary)
  construction: WebClientConfig
  base_url_key: 1ws.gdsn.baseUrl
  codec_max_in_memory_size: webclient.max-in-memory-size
  connector: default (no ClientHttpConnector or ConnectionProvider)
  connect_timeout: not set
  response_timeout: not set
  users:
  - OneWorldSyncServiceImpl (mutated, EncodingMode.NONE)
  - VendorServiceClient (absolute vendor URLs)
  - AbstractDistributionService
  - CommonDistributionServiceImpl field
  - JwtTogglzTokenFilter (Azure AD token)
  evidence_refs:
  - EV-E-040
  - EV-E-059
  - EV-E-073
  - EV-E-074
  - EV-E-014
- client_id: CL-E-002
  kind: WebClient bean
  name: emailSenderWebClient
  construction: WebClientConfig
  base_url_key: meitem.batch.serviceToServiceBaseUrl
  connector: default
  connect_timeout: not set
  response_timeout: not set
  users:
  - ItemEventServiceImpl
  evidence_refs:
  - EV-E-040
  - EV-E-071
  - EV-E-072
- client_id: CL-E-003
  kind: per-call WebClient
  name: WebClient.builder()/WebClient.create() inside methods
  sites: 20
  files:
  - LegacyClientService (5)
  - WorkflowServiceClient (2)
  - EGInfoServiceImpl (2)
  - ImtServiceImpl (2)
  - MeitemApiClientService
  - NotifyItemActionsServiceImpl (create)
  - ItemBatchServiceV3Impl
  - ItemBatchServiceV4Impl
  - DeleteModifyGtinServiceImpl
  - LoadGtinInfoServiceImpl
  - CommonDistributionServiceImpl
  - NationalItemUtility (fallback)
  - VendorUtil
  connector: default for every site
  connect_timeout: not set
  response_timeout: not set
  evidence_refs:
  - EV-E-054
  - EV-E-055
  - EV-E-056
  - EV-E-058
  - EV-E-061
  - EV-E-062
  - EV-E-063
  - EV-E-064
  - EV-E-066
  - EV-E-067
  - EV-E-069
  - EV-E-070
  - EV-E-075
  - EV-E-076
- client_id: CL-E-004
  kind: RestTemplate bean
  name: restTemplate
  construction: 'RestTemplateConfig: new RestTemplate()'
  request_factory: default (SimpleClientHttpRequestFactory semantics; none configured)
  connect_timeout: not set
  read_timeout: not set
  users:
  - APIMUtil
  - DCATUtil
  - ItemImageMetaDataServiceImpl (imageRestTemplate)
  - BulkItemProcessingServiceImpl
  evidence_refs:
  - EV-E-041
  - EV-E-079
  - EV-E-083
  - EV-E-084
  - EV-E-087
- client_id: CL-E-005
  kind: RestTemplate bean
  name: workflowRestTemplate
  construction: 'RestTemplateConfig: new RestTemplateBuilder() (not the Boot-configured builder) with DefaultUriBuilderFactory(meitem.workflow.baseUrl)'
  connect_timeout: not set
  read_timeout: not set
  users:
  - WorkflowServiceClient
  - BulkItemProcessingServiceImpl
  evidence_refs:
  - EV-E-041
  - EV-E-050
  - EV-E-081
- client_id: CL-E-006
  kind: java.net.HttpURLConnection
  name: ImageTemplateUtil HEAD / LiquibaseService GET
  connect_timeout: not set
  read_timeout: not set
  evidence_refs:
  - EV-E-089
  - EV-E-091
- client_id: CL-E-007
  kind: Nimbus JOSE JWKSet.load(URL)
  name: DynamicJwtTokenValidator
  connect_timeout: not set in code
  read_timeout: not set in code
  cache: none
  evidence_refs:
  - EV-E-010
- client_id: CL-E-008
  kind: Azure Storage Blob SDK
  name: BlobServiceClientBuilder (BlobConfiguration, BlobUtil, DigitalAssetsServiceImpl)
  owner: topic F
  evidence_refs:
  - EV-E-034
- client_id: CL-E-009
  kind: vendor SDK jar
  name: libs/contentone-java-sdk-3.1.20.jar
  usage: only com.oneworldsync.contentone.model types in dto/gdsn (12 references); no SDK client class is imported; 1WS HTTP calls go through CL-E-001
  evidence_refs:
  - EV-E-073
```

```yaml
outbound_resilience_mechanism_summary:
  connect_timeout_settings: 0
  response_or_read_timeout_settings: 0
  reactor_mono_timeout_operators_main: 0
  reactor_netty_connection_provider: 0
  block_without_duration: 32
  block_with_duration: 0
  blockFirst_without_duration: 1
  fire_and_forget_subscribe: 1
  reactor_retry_or_retryWhen: 0
  spring_retry_retryable_annotations: 9
  retryable_targets: MongoCommandException, UncategorizedMongoDbException only (saveDraft.retry.maxAttempts default 4, delay 50)
  resilience4j: 0
  hystrix: 0
  circuit_breaker: 0
  bulkhead: 0
  feign: 0
  rest_client_builder: 0
  okhttp_or_apache_httpclient_main: 0
  retry_after_handling: 0
  idempotency_key_headers: 0
  correlation_header_propagation: 0
  onStatus_handlers: 7
  onErrorResume_or_onErrorReturn: 6
  token_cache_for_apim: false
  basis: os.walk regex scans over source/ (.java, .gradle, .yml, .properties, .xml) with comment stripping for Java counts
  evidence_refs:
  - EV-E-040
  - EV-E-041
  - EV-E-092
  - EV-E-093
  - EV-E-094
```

### Kafka Producer and Dormant Consumer

```yaml
kafka_producer_inventory:
  producers:
  - producer_id: PRD-D-01
    class: com.albertsons.meitem.configuration.KafkaPublishConfig
    beans:
    - producerFactory (DefaultKafkaProducerFactory<String,String>)
    - kafkaTemplate (KafkaTemplate<String,String>)
    activation: '@Configuration @EnableKafka @Profile("!test"); no property condition'
    used_by_production_code: true
    explicit_properties:
    - property: bootstrap.servers
      source: meitem.kafka.bootstrap.server -> ${BOOTSTRAP_SERVER}
      evidence:
      - EV-D-014
      - EV-D-015
      - EV-D-011
    - property: key.serializer
      value: StringSerializer
      evidence:
      - EV-D-015
    - property: value.serializer
      value: StringSerializer
      evidence:
      - EV-D-015
    - property: security.protocol
      source: meitem.kafka.security.protocol -> ${SECURITY_PROTOCOL}
      evidence:
      - EV-D-015
      - EV-D-009
    - property: sasl.mechanism
      source: meitem.kafka.security.mechanism -> ${SECURITY_MECHANISM}
      evidence:
      - EV-D-015
      - EV-D-009
    - property: sasl.jaas.config
      source: meitem.kafka.security.login.module + ' required username=' + meitem.kafka.producer.username + ' password=' + quoted-if-special(meitem.kafka.producer.password)
      value: redacted (credential composed at runtime from environment)
      evidence:
      - EV-D-015
      - EV-D-007
    - property: ssl.endpoint.identification.algorithm
      value: empty string
      evidence:
      - EV-D-015
    not_set_in_repository:
    - acks
    - enable.idempotence
    - retries
    - delivery.timeout.ms
    - request.timeout.ms
    - max.block.ms
    - linger.ms
    - batch.size
    - compression.type
    - max.in.flight.requests.per.connection
    - transactional.id
    - retry.backoff.ms
    - retry.backoff.max.ms
    - reconnect.backoff.ms
    - reconnect.backoff.max.ms
    - metadata.max.age.ms
    - buffer.memory
    - client.dns.lookup
    - partitioner.ignore.keys
    - metadata.recovery.strategy
    template_settings:
      default_topic: not_set
      producer_listener: not_set
      observation_enabled: not_set
      transaction_id_prefix: not_set
      evidence:
      - EV-D-016
    latent_commented_settings:
    - setting: ssl.truststore.location/password/type
      evidence:
      - EV-D-017
      - EV-D-010
    evidence:
    - EV-D-013
    - EV-D-014
    - EV-D-015
    - EV-D-016
  producer_client_defaults:
    library: kafka-clients 3.9.1
    verification: ProducerConfig.configDef().defaultValues() executed against ~/.m2 kafka-clients-3.9.1.jar
    values:
      acks: all
      enable.idempotence: 'true'
      retries: '2147483647'
      delivery.timeout.ms: '120000'
      request.timeout.ms: '30000'
      max.block.ms: '60000'
      linger.ms: '0'
      batch.size: '16384'
      compression.type: none
      max.in.flight.requests.per.connection: '5'
      transactional.id: 'null'
      retry.backoff.ms: '100'
      retry.backoff.max.ms: '1000'
      reconnect.backoff.ms: '50'
      reconnect.backoff.max.ms: '1000'
      metadata.max.age.ms: '300000'
      buffer.memory: '33554432'
      client.dns.lookup: use_all_dns_ips
      partitioner.ignore.keys: 'false'
      metadata.recovery.strategy: none
    notes:
    - enable.idempotence defaults to true and no conflicting acks, retries or max.in.flight value is set in the repository; the broker-side effect depends on broker version and IDEMPOTENT_WRITE permission (EG-D-004).
    - max.block.ms bounds how long KafkaTemplate.send can block the calling thread on metadata or buffer space; the Optiva send runs on an @Async executor thread (EV-D-020).
    - These are library defaults; deployed overrides through environment are not visible in repository configuration.
  test_producers:
  - class: src/test TestKafkaConfig
    status: defined_but_unreferenced
    evidence:
    - EV-D-077
  spring_boot_kafka_autoconfiguration_note: Repository beans named producerFactory and kafkaTemplate are present, so Boot KafkaAutoConfiguration's missing-bean producer factory and template are expected to back off; spring.kafka.bootstrap-servers (EV-D-006) remains bound for Boot-managed Kafka beans such as KafkaAdmin (UNC-D-002).
```

```yaml
kafka_publish_call_sites:
- publish_id: PUB-D-01
  sender: KafkaPublishService.sendMessage(String)
  topic_binding:
    config_key: meitem.kafka.producer.optiva.topic
    env_placeholder: MEITEM_OPTIVA_TOPIC_NAME
    default: none
  message_key: none (KafkaTemplate.send(topic, value); null key)
  headers: none added
  payload: 'String JSON {"itemId": <itemId>, "ingredientId": <ingredientId>} built with ObjectMapper.createObjectNode, one message per ingredient'
  send_handling: 'fire_and_forget: returns void, whenComplete logs failure at INFO and success with offset; payload logged in both branches; no .get(), no timeout, no retry wrapper, no outbox'
  exception_handling: synchronous exceptions from sendMessage are caught and logged per ingredient in processAndSendMessage; asynchronous send failures are logged only
  status: active_in_production_code
  evidence:
  - EV-D-018
  - EV-D-019
  - EV-D-021
  callers:
  - business_operation: v4 create item (DSD) and v4 create warehouse item
    entry_points:
    - endpoint_handler: CreateItemController.createItem -> saveItemNew(isDSD=true)
      evidence:
      - EV-D-023
    - endpoint_handler: CreateItemController.createWarehouseItem -> saveItemNew(isDSD=false)
      evidence:
      - EV-D-024
    indirect_entry: bulk upload processing POSTs to the same create item endpoints over HTTP (EV-D-038), so bulk uploads reach this publish path through a new HTTP request
    publish_call_site: source/src/main/java/com/albertsons/meitem/service/mongo/CreateItemProxy.java:178
    publish_gate:
    - Togglz feature MSP_OPTIVA_INTEGRATION active (runtime state external, EG-D-005)
    - create response cic not null
    - item navigation type INGREDIENT_MATERIAL
    - ingredient info present
    state_writes_before_publish: Item creation writes (Mongo, plus legacy CIC creation over HTTP whose service logs DB2 inserts) complete inside saveItemWithHierarchyGroups / saveWarehouseItemWithHierarchyGroups before publish is invoked; write locations and transaction annotations are owned by topic C (EV-D-022, EV-D-025, EV-D-059)
    ordering: state writes and workflow calls -> return to saveItemNew -> @Async Optiva publish (separate thread) -> audit info update and legacy SIMS PATCH (when ENABLE_AUDIT_INFO_AND_SIMS_UPDATE is active) -> jurisdiction population
    in_transaction: saveItemNew has no @Transactional annotation; publish runs on an @Async executor thread outside any caller transaction (EV-D-020, EV-D-022)
    outbox_or_retry: none observed (no outbox token in main code; no @Retryable on the publish path)
    publish_failure_effect_on_response: none; HTTP 201 response is produced independently of publish outcome
- publish_id: PUB-D-02
  sender: BulkItemUploadKafkaProducerImpl.sendBulkItemMessage(KafkaBulkItemMessage)
  topic_binding:
    config_key: meitem.kafka.producer.bulkitemupload.topic
    env_placeholder: MEITEM_BULK_ITEM_UPLOAD_TOPIC (commented out in application.yml)
    default: none in effective configuration
  message_key: itemId
  headers: none added
  payload: JSON of KafkaBulkItemMessage {itemId, authorizationMspToken, authToken, bulkUploadId}
  send_handling: returns the CompletableFuture; whenComplete logs failure at ERROR; serialization errors return a failed future
  status: code_present_conditional_bean_no_production_caller
  evidence:
  - EV-D-026
  - EV-D-027
  - EV-D-028
```

```yaml
declared_unused_kafka_keys:
- key: meitem.kafka.producer.topic
  env_placeholder: MEITEM_TOPIC_NAME
  readers_in_java: 0
  evidence:
  - EV-D-007
  observation: Declared in effective application.yml; no Java @Value or binding reads it (grep with ignored files included).
```

```yaml
kafka_consumer_inventory:
  production_consumer_active_with_repository_configuration: false
  activation_condition: meitem.kafka.consumer.auto.start == true (ConditionalOnProperty matchIfMissing=false on KafkaConsumerConfig, BulkItemUploadConsumerImpl, BulkItemUploadKafkaProducerImpl; listener autoStartup bound to the same key)
  activation_key_in_effective_repository_configuration: absent (commented at application.yml lines 176-178)
  listeners_package_note: listeners/AttributeListener is an AbstractMongoEventListener (BeforeConvertEvent), not Kafka (EV-D-046)
  latent_consumers:
  - consumer_id: LC-D-01
    listener_id: bulk-item-upload-listener
    class: BulkItemUploadConsumerImpl.consumeBulkItemMessages
    topics:
    - ${meitem.kafka.producer.bulkitemupload.topic} (single topic setting)
    group_id: ${meitem.kafka.consumer.group.id:meitem-bulk-item-upload-consumer-group}
    container:
      batch_listener: true
      ack_mode: MANUAL
      concurrency: ${meitem.kafka.consumer.concurrency}
      poll_timeout: ${meitem.kafka.consumer.poll.timeout}
    consumer_properties:
      enable.auto.commit: false
      auto.offset.reset: earliest
      max.poll.records: ${meitem.kafka.consumer.max.poll.records}
      session.timeout.ms: ${meitem.kafka.consumer.session.timeout}
      heartbeat.interval.ms: 10000
      bootstrap: meitem.kafka.bootstrap.server with spring.kafka.bootstrap-servers fallback
    error_handler: DefaultErrorHandler FixedBackOff(${meitem.kafka.backoff.interval}, ${meitem.kafka.backoff.max_failure}); recoverer logs only; no DeadLetterPublishingRecoverer
    acknowledgment_behavior: acknowledges a batch when all records fail to parse and in finally for every batch, independent of per-item outcomes and batch-level exceptions
    per_item_retry: in-listener loop, maxRetryAttempts default 3, Thread.sleep retryDelayMs default 1000
    processing: 'BulkItemProcessingService.processItem: Mongo reads, workflow progress POST, self HTTP POST to /item/v4/createitem or /item/v4/warehouse/createitem, Mongo update on error'
    identity_or_dedup_before_processing: none observed (no event id, no receipt lookup)
    unset_required_properties_if_activated:
    - meitem.kafka.consumer.username
    - meitem.kafka.consumer.password
    - meitem.kafka.consumer.group.id
    - meitem.kafka.consumer.batch.size
    - meitem.kafka.consumer.concurrency
    - meitem.kafka.consumer.max.poll.records
    - meitem.kafka.consumer.session.timeout
    - meitem.kafka.consumer.poll.timeout
    - meitem.kafka.backoff.interval
    - meitem.kafka.backoff.max_failure
    - meitem.kafka.producer.bulkitemupload.topic
    evidence:
    - EV-D-029
    - EV-D-030
    - EV-D-031
    - EV-D-032
    - EV-D-033
    - EV-D-034
    - EV-D-035
    - EV-D-036
    - EV-D-037
    - EV-D-008
  production_bulk_path_without_kafka:
    flow: POST bulk upload endpoint (HTTP 202) -> BulkItemUploadServiceImpl.submitBulkItemUpload -> @Async BulkItemUploadAsyncProcessorImpl.processItemsAsync -> processItemDirect (up to 3 attempts, exponential backoff) -> BulkItemProcessingService.processItem
    kafka_involved: false
    evidence:
    - EV-D-045
    - EV-D-044
    - EV-D-042
    - EV-D-043
    - EV-D-037
    - EV-D-038
    - EV-D-039
    - EV-D-040
    - EV-D-041
```

### MongoDB and IBM Db2 Clients

```yaml
mongodb_client_inventory:
  clients:
  - client_id: MDB-CLIENT-001
    bean: mongoClient (@Primary)
    class: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
    construction: MongoClients.create(new ConnectionString(urlPrefix + username + ':' + password + '@' + host))
    config_keys:
    - mongodb.primary.urlPrefix
    - mongodb.primary.username
    - mongodb.primary.password
    - mongodb.primary.host
    - mongodb.primary.name
    env_placeholders:
    - MONGODB_URL_PREFIX
    - MONGODB_USER_NAME
    - MONGODB_PWD
    - MONGODB_HOST
    - MONGODB_NAME
    templates:
    - mongoTemplate (@Primary, SessionSynchronization.ALWAYS, own internal database factory)
    database_factory_bean: mongoDatabaseFactory (SimpleMongoClientDatabaseFactory, used only by mongoTransactionManager)
    transaction_manager: mongoTransactionManager (@Primary MongoTransactionManager)
    repositories_bound: com.albertsons.meitem.repository.* (except mongoSecondary) and external com.albertsons.meitem.commonlib.repository.* (except validation)
    profile: '!test'
    evidence_refs:
    - EV-C-001
    - EV-C-002
    - EV-C-003
    - EV-C-004
    - EV-C-005
    - EV-C-006
    - EV-C-011
  - client_id: MDB-CLIENT-002
    bean: mongoClientSecondary
    class: source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java
    construction: StringBuilder concatenation of the same pattern, MongoClients.create(new ConnectionString(...))
    config_keys:
    - mongodb.secondary.urlPrefix
    - mongodb.secondary.username
    - mongodb.secondary.password
    - mongodb.secondary.host
    - mongodb.secondary.name
    env_placeholders:
    - MONGODB_URL_PREFIX
    - MONGODB_USER_NAME_SECONDARY
    - MONGODB_PWD_SECONDARY
    - MONGODB_HOST
    - MONGODB_NAME_SECONDARY
    templates:
    - mongoTemplateSecondary (SessionSynchronization.ALWAYS)
    transaction_manager: none declared for the secondary database
    other_consumers:
    - togglz MongoStateRepository (ToggleConfig, collection ${TOGGLE_COLLECTION:feature-toggle}, togglz-mongodb 4.4.0 EV-C-028)
    repositories_bound: com.albertsons.meitem.repository.mongoSecondary.* and external com.albertsons.meitem.commonlib.repository.validation.*
    profile: '!test'
    evidence_refs:
    - EV-C-007
    - EV-C-008
    - EV-C-009
    - EV-C-010
    - EV-C-011
    - EV-C-012
    - EV-C-013
  - client_id: MDB-CLIENT-003
    bean: database (MongoLiquibaseDatabase) and liquibase
    class: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java
    construction: liquibase-mongodb MongoConnection.open(urlPrefix + liquibase.username:password + '@' + mongodb.host + '/' + mongodb.name, MongoClientDriver)
    config_keys:
    - mongodb.primary.urlPrefix
    - liquibase.username
    - liquibase.password
    - mongodb.host
    - mongodb.name
    notes: mongodb.host and mongodb.name have no key in production YAML or properties; changelog has no active changeSets and the update trigger is commented out
    profile: '!test'
    evidence_refs:
    - EV-C-014
    - EV-C-015
    - EV-C-016
    - EV-C-017
  settings_applied_in_code:
    connect_timeout: not set
    socket_timeout: not set
    server_selection_timeout: not set
    max_pool_size: not set
    min_pool_size: not set
    max_wait_time: not set
    max_connection_idle_time: not set
    retry_writes: not set
    retry_reads: not set
    read_preference: not set
    read_concern: not set
    write_concern: not set (template WriteConcern and WriteConcernResolver also absent)
    app_name: not set
    compressors: not set
    tls: not set
    operation_time_limit: maxTime(meitem.gtin-search.max-execution-millis, default 3000 ms) on GTIN search aggregations only (EV-C-078, EV-C-079)
    source_of_values: only the env-supplied MONGODB_URL_PREFIX/MONGODB_HOST string (unresolved) or MongoDB Java driver defaults
  scan_counts:
    MongoClientSettings_builder_or_customizer: 0
    ReadPreference_ReadConcern_WriteConcern_tokens: 0
    ReactiveMongoTemplate_or_reactivestreams: 0
    Mongock: 0
    spring_data_mongodb_keys: 0
  custom_codecs: customcodecs/ DoubleBigDecimalCodec, IntegerDoubleCodec, StringDecimalCodec applied per collection via withCodecRegistry in item-detail reads (EV-C-096); MongoCustomConversions registers converters on both templates (EV-C-005)
  unused_injection: ItemDetailServiceImpl autowires MongoClient (resolves to @Primary client) but does not call it (EV-C-088)
  spring_boot_autoconfiguration:
    MongoAutoConfiguration: expected to back off (user MongoClient beans present; @ConditionalOnMissingBean) - framework behavior, not verified against the Boot 3.3.4 jar (not cached locally)
    MongoDataAutoConfiguration: expected to back off for MongoDatabaseFactory and MongoTemplate (user beans present)
    LiquibaseAutoConfiguration: excluded explicitly (EV-C-018)
    test_profile: MongoConfig, MongoConfigSecondary and LiquibaseConfig are @Profile(!test); tests use TestMongoConfig with an embedded mongodb:// URI (EV-C-092, test-only)
  observability_note: logging.level MongoTemplate DEBUG in production application.yml (EV-C-095)
```

```yaml
db2_datasource:
  bean: db2DataSource (HikariDataSource) in Db2DatasourceConfig
  binding: '@Value on jdbc.datasource.* and jdbc.hikari.* (no @ConfigurationProperties)'
  settings_applied:
    driver_class: com.ibm.db2.jcc.DB2Driver
    jdbc_url: ${DB2_HOST}
    schema: ${DB2_SCHEMA}
    minimum_idle: ${CON_POOL_MIN_IDLE}
    maximum_pool_size: ${CON_POOL_MAX_SIZE}
    connection_timeout_ms: ${CON_POOL_TIME_OUT}
    keepalive_time_ms: ${CON_POOL_KEEP_ALIVE}
  left_to_defaults:
  - maxLifetime
  - idleTimeout
  - validationTimeout
  - initializationFailTimeout
  - leakDetectionThreshold
  - connectionTestQuery
  - driver loginTimeout/socket/query timeouts (unless in DB2_HOST URL)
  transaction_manager: db2TransactionManager (DataSourceTransactionManager)
  jdbc_template: NamedParameterJdbcTemplate from Boot JDBC auto-configuration (no spring.jdbc.template.* keys; query timeout unset)
  spring_datasource_keys: commented out in application.yml; no active spring.datasource.* key
  datasource_autoconfiguration: user DataSource bean present, so DataSourceAutoConfiguration is expected to back off (not jar-verified)
  jpa: spring-boot-starter-data-jpa on classpath; spring.jpa configured with DB2Dialect and ddl-auto none; no @Entity or JpaRepository in production code; an EntityManagerFactory is expected from HibernateJpaAutoConfiguration (UNC-C-003)
  h2: runtimeOnly dependency on production classpath; not referenced by configuration
  health: management.health.db.enabled false; DB2HealthCheck CommandLineRunner logs one startup connection attempt and swallows failure
  evidence_refs:
  - EV-C-019
  - EV-C-020
  - EV-C-021
  - EV-C-022
  - EV-C-023
  - EV-C-024
  - EV-C-025
  - EV-C-026
  - EV-C-027
  - EV-C-031
  - EV-C-032
```

### Azure Blob Storage

```yaml
storage_blob_inventory:
  registry_service_key: storage-blob
  approved_scope: in_scope
  sdk:
    artifact: com.azure:azure-storage-blob
    version: 12.23.0
    evidence_refs:
    - EV-F-033
    other_azure_sdk_usage: azure-core Response and Context types only; no azure-identity credential types (count azure_identity_credentials=0)
    other_azure_sdk_evidence_refs:
    - EV-F-034
  client_constructions:
  - id: BLOB-CLI-F-001
    location: configuration/BlobConfiguration.blobStorageContainerClient
    lifecycle: singleton Spring bean (BlobContainerClient)
    builder_call: new BlobServiceClientBuilder().endpoint(blobStorageUrl).buildClient()
    credential: none passed to builder; any SAS must be embedded in the IMAGE_CONTAINER_URL value (unresolved, UNC-F-001)
    endpoint_config:
      key: blobStorageUrl
      env: IMAGE_CONTAINER_URL
    container_config:
      key: blobContainer
      env: IMAGE_CONTAINER_NAME
    retry_options: not configured in code (SDK defaults apply)
    http_client: not configured in code (SDK default HTTP client)
    timeouts: not configured in code
    consumers:
    - DistributionSpreadsheetService
    - IngredientAttributesFilesService
    - ItemImageFileServiceImpl
    - ItemImageServiceImpl
    - SellingAttributesTabClear
    - PrintingService
    - IngredientsServiceImpl
    evidence_refs:
    - EV-F-001
    - EV-F-002
  - id: BLOB-CLI-F-002
    location: utils/BlobUtil.getBlobContainerClient
    lifecycle: new BlobServiceClient per method call (component method)
    builder_call: new BlobServiceClientBuilder().connectionString(storageConnectionString).buildClient()
    credential: connection string (AZURE_STORAGE_CONNECTION_STRING); account-name/account-key also injected but unused by the method
    container_config:
      key: azure.storage.blob-container-name
      env: AZURE_BLOB_CONTAINER_NAME
    retry_options: not configured
    http_client: not configured
    timeouts: not configured
    consumers:
    - FileServiceImplV3.downloadFileFromBlob
    - FileServiceImplV4.downloadFileFromBlob
    - FileValidation (DSD bulk upload archive)
    - FileServiceImpl (field injection)
    evidence_refs:
    - EV-F-005
    - EV-F-003
    - EV-F-029
    - EV-F-030
    - EV-F-031
  - id: BLOB-CLI-F-003
    location: service/digitalassets/impl/DigitalAssetsServiceImpl.getBlobContainerClient
    lifecycle: new BlobServiceClient per method call (service method)
    builder_call: new BlobServiceClientBuilder().connectionString(storageConnectionString).buildClient()
    credential: connection string (AZURE_STORAGE_CONNECTION_STRING)
    container_config:
      key: azure.storage.blob-container-name
      env: AZURE_BLOB_CONTAINER_NAME
    retry_options: not configured
    http_client: not configured
    timeouts: not configured
    evidence_refs:
    - EV-F-006
  construction_count_new_BlobServiceClientBuilder: 3
  regional_endpoint:
    endpoint_keys:
    - blobStorageUrl (IMAGE_CONTAINER_URL)
    - azure.storage.connection-string (AZURE_STORAGE_CONNECTION_STRING)
    single_endpoint_per_path: true
    secondary_or_ra_grs_endpoint_in_code_or_config: false
    scan_count_secondary_endpoint_tokens: 0
    same_account_for_both_paths: unresolved (UNC-F-002)
    evidence_refs:
    - EV-F-002
    - EV-F-003
  configured_tokens:
  - key: sasToken
    env: IMAGE_VIEW_SAS_TOKEN
    use: injected into ItemImageFileServiceImpl, ItemImageServiceImpl, ItemImageMetaDataServiceImpl; referenced only in commented code
    evidence_refs:
    - EV-F-002
    - EV-F-020
    - EV-F-021
  - key: readonlySasToken
    env: IMAGE_READ_ONLY_SAS_TOKEN
    use: appended as '?<token>' to stored blob URLs returned to API clients and sent to DCAT
    evidence_refs:
    - EV-F-004
    - EV-F-021
    - EV-F-022
    - EV-F-025
  - key: adamUrl
    env: ADAM_IMAGE_URL
    use: external image URL base (not a blob client)
    evidence_refs:
    - EV-F-004
  sas_generation_in_code:
    present: false
    scan_count: 0
  retry_and_client_options_in_code:
    present: false
    scan_count: 0
  lease_usage:
    present: false
    scan_count: 0
  operation_call_counts_main_java:
    upload: 10
    delete_or_deleteIfExists: 9
    exists: 16
    listBlobs_or_listBlobsByHierarchy: 9
    download_or_openInputStream: 5
    setHttpHeaders: 3
    count_note: regex counts over comment-stripped production Java; the upload, delete, list, download and setHttpHeaders site lists in scan_counts_F were reviewed and every site is a blob client call; exists() may also match non-blob calls
  operations_by_business_area:
  - area: digital_assets
    class: DigitalAssetsServiceImpl
    client: BLOB-CLI-F-003
    operations:
    - exists+upload(InputStream,length) when absent
    - delete()
    - exists+openInputStream into byte array + Base64
    blob_naming: <fileLocation>/<itemId>/<fileName> (deterministic from request)
    overwrite_semantics: existing blob kept; upload skipped (check-then-act)
    metadata_store: Mongo via DigitalAssetsMongoService after blob step
    error_handling: IOException on read mapped to DigitalAssetsMetaDataException; delete not wrapped
    evidence_refs:
    - EV-F-007
    - EV-F-008
    - EV-F-009
    - EV-F-010
  - area: distribution_spreadsheet_documents
    class: DistributionSpreadsheetService
    client: BLOB-CLI-F-001
    operations:
    - listBlobsByHierarchy (UPC folder lookup)
    - upload(InputStream,length)
    - openInputStream (streamed to caller)
    - exists+delete
    - listBlobs(options,null) section purge
    blob_naming: <itemId>-<upc>/DistributionSpreadsheet/<section>/<originalFilename>
    overwrite_semantics: SDK upload without overwrite flag; BLOB_ALREADY_EXISTS reported as failed upload
    metadata_store: Mongo metadata delete-then-save after upload; purge deletes blobs before metadata
    evidence_refs:
    - EV-F-012
    - EV-F-013
    - EV-F-014
    - EV-F-015
  - area: ingredient_attribute_documents
    class: IngredientAttributesFilesService / IngredientsServiceImpl
    client: BLOB-CLI-F-001
    operations:
    - listBlobsByHierarchy
    - upload(InputStream,length)
    - openInputStream
    - exists+delete
    - listBlobs(prefix,null) item purge
    blob_naming: <itemId>-<upc>/ingredientattributes/<section>/<originalFilename>
    overwrite_semantics: SDK upload without overwrite flag; BLOB_ALREADY_EXISTS reported as failed upload
    metadata_store: Mongo metadata save after upload; item purge deletes Mongo transient ingredients, then blobs, then metadata
    evidence_refs:
    - EV-F-016
    - EV-F-017
    - EV-F-032
  - area: item_images
    class: ItemImageFileServiceImpl / ItemImageServiceImpl / SellingAttributesTabClear
    client: BLOB-CLI-F-001
    operations:
    - upload(InputStream,length)
    - exists
    - setHttpHeaders(contentType)
    - deleteIfExistsWithResponse(INCLUDE snapshots, null, null, Context.NONE)
    - delete()
    blob_naming: 'legacy: <upc>_<originalFilename>; V3/V4: time-based UUID (+extension)'
    overwrite_semantics: SDK upload without overwrite flag; UUID names make each request a new blob
    sas_url_generation: stored blob URL + '?' + readonlySasToken for VENDOR/GENAI images and DCAT image paths
    metadata_store: Mongo image metadata saved after uploads (saveAll after loop in V3 bulk path)
    error_handling: IOException mapped to ItemImageUploadFailedException; BlobStorageException not caught on the legacy path; delete exceptions logged and swallowed
    evidence_refs:
    - EV-F-018
    - EV-F-019
    - EV-F-020
    - EV-F-021
    - EV-F-022
    - EV-F-023
    - EV-F-024
    - EV-F-025
    - EV-F-026
  - area: reports_and_templates
    class: PrintingService / FileServiceImplV3 / FileServiceImplV4 / FileValidation
    client: BLOB-CLI-F-001 (reports) and BLOB-CLI-F-002 (invalid-GTIN downloads, DSD archive)
    operations:
    - upload(InputStream) report files
    - download(OutputStream) into byte array
    - upload(InputStream) DSD bulk file archive
    blob_naming: 'reports: ToDoListReport_/ManageItemListReport_<yyyy-MM-dd_HH:mm:ss>; DSD archive: original upload filename'
    overwrite_semantics: SDK upload without overwrite flag
    templates_note: bulk-upload Excel templates are classpath resources (meitem.template.*), not blobs
    evidence_refs:
    - EV-F-027
    - EV-F-028
    - EV-F-029
    - EV-F-030
    - EV-F-031
  memory_behavior:
    full_in_memory_reads:
    - DigitalAssetsServiceImpl.getDigitalAsset
    - FileServiceImplV3.downloadFileFromBlob
    - FileServiceImplV4.downloadFileFromBlob
    streamed_reads:
    - DistributionSpreadsheetService.downloadDistributionSpreadsheetFile
    - IngredientAttributesFilesService download
    multipart_limits_context: spring.servlet.multipart max-file-size ${GLOBAL_MAX_FILE_SIZE:100MB}, max-request-size ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB} (topic B owns configuration detail)
    evidence_refs:
    - EV-F-009
    - EV-F-029
    - EV-F-014
  sdk_default_behavior_note:
    statement: With no RequestRetryOptions or HttpClientOptions, the azure-storage-blob 12.x documented defaults apply (exponential retry, 4 tries, no per-try timeout bound by default, default Netty-based HTTP client from azure-core-http-netty).
    confidence: medium
    basis: SDK documentation knowledge; the 12.23.0 jar is not present in the local Maven cache for byte verification
    uncertainty_ref: UNC-F-003
  health_participation:
    blob_health_indicator_in_code: false
    health_indicator_impl_count_main_java: 0
    note: topic G owns health detail
  pod_local_storage:
    local_file_write_calls_main_java: 0
    statement: no production code writes uploaded content to pod-local files; content flows from MultipartFile streams to Blob Storage
```

### Executors and Async Execution

Topics B and F agree on executor and async counts (RCN-004).

```yaml
async_executor_inventory:
  enable_async:
    count: 2
    evidence_refs:
    - EV-F-040
    - EV-F-041
  executors:
  - id: EXE-F-001
    name: AsyncConfig default @Async executor
    type: ThreadPoolTaskExecutor
    bean: false
    created_in: AsyncConfig.getAsyncExecutor()
    core_pool_size: ${ASYNC_CORE_POOL_SIZE:5}
    max_pool_size: ${ASYNC_MAX_POOL_SIZE:20}
    queue_capacity: ${ASYNC_QUEUE_CAPACITY:25}
    thread_name_prefix: Async Executor -
    rejection_policy: not set (ThreadPoolTaskExecutor default AbortPolicy)
    wait_for_tasks_on_shutdown: not set (default false)
    await_termination_seconds: not set
    lifecycle_management: not registered as a bean, so the application context does not destroy or drain it on shutdown (confidence medium)
    uncaught_exception_handler: logs void @Async exceptions
    evidence_refs:
    - EV-F-041
    - EV-F-042
  - id: EXE-F-002
    name: threadPoolExecutor
    type: ThreadPoolTaskExecutor
    bean: true
    core_pool_size: 10
    max_pool_size: 1000
    queue_capacity: not set (default Integer.MAX_VALUE, so pool stays at core size)
    keep_alive_seconds: 120
    thread_name_prefix: Report-task-
    wait_for_tasks_on_shutdown: true
    await_termination_seconds: 600
    users: PrintingService @Async methods (no production caller found)
    evidence_refs:
    - EV-F-043
    - EV-F-028
  - id: EXE-F-003
    name: ManageItemListService.manageItemListExecutor
    type: Executors.newFixedThreadPool(8)
    bean: false
    static: true
    shutdown: never shut down (executor_shutdown_calls in production code = 0)
    users: two parallel Mongo batch lookups per item-list request, joined without timeout
    evidence_refs:
    - EV-F-044
    - EV-F-045
  - id: EXE-F-004
    name: MongoConfigStream change-stream executor
    type: Executors.newSingleThreadExecutor()
    bean: false
    shutdown: not shut down in code; container lifecycle managed by Spring as a bean
    users: DefaultMessageListenerContainer for collection attribute
    evidence_refs:
    - EV-F-050
  - id: EXE-F-005
    name: JVM common ForkJoinPool
    type: implicit
    bean: false
    users: supplyAsync without executor (10 sites) and parallel streams (31 sites)
    evidence_refs:
    - EV-F-046
    - EV-F-047
    - EV-F-048
    - EV-F-060
  async_methods:
  - class: BulkItemUploadAsyncProcessorImpl
    method: processItemsAsync
    return: void
    executor: default (AsyncConfig)
    invocation: via proxy from BulkItemUploadServiceImpl
    work: long-running bulk item processing loop
    evidence_refs:
    - EV-F-051
    - EV-F-054
  - class: ItemAuditLogServiceImpl
    method: doItemAuditLog
    return: void
    executor: default (AsyncConfig)
    invocation: via proxy from controller aspects
    work: audit log Mongo write
    evidence_refs:
    - EV-F-057
  - class: WorkflowServiceClient
    method: updateItemLifecycleStatus
    return: void
    executor: default (AsyncConfig)
    invocation: via proxy from SyncTransientWorkflowService
    work: workflow service PUT
    evidence_refs:
    - EV-F-058
  - class: ItemEventServiceImpl
    method: sendEmailForSingleItem
    return: void
    executor: default (AsyncConfig) when proxied
    invocation: self-invocation inside the class (runs synchronously)
    work: batch email POST with block()
    evidence_refs:
    - EV-F-055
    - EV-F-056
  - class: CreateItemAsyncProxyService / CreateItemV3AsyncProxyService
    method: saveItem and 9 query builders each
    return: CompletableFuture
    executor: default (AsyncConfig)
    invocation: via proxy from create-item transaction services
    work: item creation and Db2 query preparation
    evidence_refs:
    - EV-F-061
  - class: AsyncTodoListPopulationServiceImpl
    method: getItems, updateCreatedAndUpdatedTime
    return: CompletableFuture
    executor: default (AsyncConfig), then nested supplyAsync on common pool
    invocation: via proxy from ToDoNewMongoServiceImpl / ItemSpotlightDashboardServiceImpl
    work: Mongo reads
    evidence_refs:
    - EV-F-048
    - EV-F-049
  - class: ItemDB2ServiceImpl
    method: getTransientItemList, getItemList
    return: CompletableFuture
    executor: none effective
    invocation: self-invocation (runs synchronously)
    work: Mongo/Db2 reads
    evidence_refs:
    - EV-F-062
    - EV-F-063
  - class: ViewListServiceImpl
    method: getItemListAndCountMap
    return: Map
    executor: none effective
    invocation: self-invocation (runs synchronously)
    work: Mongo aggregation
    evidence_refs:
    - EV-F-064
    - EV-F-065
  - class: PrintingService
    method: generateReportToDoInThread, generateReportManageItemList
    return: void
    executor: threadPoolExecutor bean
    invocation: no production caller found by call-site scan
    work: report build and blob upload
    evidence_refs:
    - EV-F-028
    - EV-F-027
  - class: VendorAsyncService / VendorV3AsyncService / OptivaIntegrationServiceImpl / ItemMongoServiceImpl
    method: saveCICCreateItem; publishKafkaMessageForOptivaIntegration; getTransientItemList/getItemList
    return: mixed
    executor: default (AsyncConfig)
    invocation: proxy calls from other beans; ItemMongoServiceImpl list methods are also self-invoked
    work: item creation, Kafka publish, Mongo reads
    evidence_refs:
    - EV-F-061
  completable_future_sites:
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:87
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:90
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:93
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:96
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:99
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:102
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:249
    call: supplyAsync
    explicit_executor_argument: true
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:252
    call: supplyAsync
    explicit_executor_argument: true
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:305
    call: supplyAsync
    explicit_executor_argument: true
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:308
    call: supplyAsync
    explicit_executor_argument: true
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java:110
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java:369
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java:1288
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java:1294
    call: supplyAsync
    explicit_executor_argument: false
  reactor:
    subscribe_fire_and_forget_count: 1
    block_call_count: 32
    schedulers_usage_count: 0
    evidence_refs:
    - EV-F-059
    - EV-F-056
  framework_defaults_note: A TaskExecutor bean (threadPoolExecutor) exists, so Spring Boot's applicationTaskExecutor auto-configuration backs off (confidence medium); no spring.task.* keys are configured (count 0).
  counts:
    async_annotation_active: 36
    async_annotation_with_named_executor: 2
    commented_async_annotations: 2
    supply_or_run_async_calls: 14
    supply_or_run_async_with_executor: 4
    supply_or_run_async_without_executor: 10
    then_async_calls: 0
    parallel_stream_calls: 31
    executors_factory_calls: 2
    new_thread: 0
    executor_shutdown_calls: 0
    thread_pool_task_executor_new: 2
    async_configurer_impl: 1
```

```yaml
jvm_runtime_facts:
  jdk_declared: Java 17 (sourceCompatibility/targetCompatibility); no toolchain; runtime image is a disabled domain
  evidence_ref_jdk: EV-B-002
  jvm_flags_and_heap_settings_in_enabled_domains: none for the application runtime
  system_exit_calls: 0
  runtime_shutdown_hooks: 0
  runtime_getRuntime_calls: 0
  raw_thread_creation_new_Thread: 0
  finalize_methods: 0
  system_gc_calls: 0
  lifecycle_callbacks:
    '@PreDestroy': 0
    DisposableBean: 0
    SmartLifecycle: 0
    ContextClosedEvent: 0
    executor_shutdown_calls: 0
    awaitTermination_calls: 0
    '@PostConstruct': 7
    CommandLineRunner: 1
  executors:
  - name: AsyncConfigurer executor (AsyncConfig.getAsyncExecutor)
    type: ThreadPoolTaskExecutor
    core: ${ASYNC_CORE_POOL_SIZE:5}
    max: ${ASYNC_MAX_POOL_SIZE:20}
    queue: ${ASYNC_QUEUE_CAPACITY:25}
    rejection_policy: not set (framework default)
    spring_bean: false
    shutdown_settings: none set
    evidence_ref: EV-B-024
  - name: threadPoolExecutor (ExecutorConfig)
    type: ThreadPoolTaskExecutor @Bean
    core: 10
    max: 1000
    queue: not set (ThreadPoolTaskExecutor default Integer.MAX_VALUE)
    keep_alive_seconds: 120
    wait_for_tasks_on_shutdown: true
    await_termination_seconds: 600
    consumers: PrintingService @Async(value = threadPoolExecutor) x2
    evidence_refs:
    - EV-B-032
    - EV-B-129
  - name: manageItemListExecutor (ManageItemListService)
    type: Executors.newFixedThreadPool(8) static field
    queue: unbounded (JDK newFixedThreadPool)
    spring_bean: false
    shutdown_calls: 0
    evidence_refs:
    - EV-B-116
    - EV-B-117
  - name: MongoConfigStream change-stream executor
    type: Executors.newSingleThreadExecutor() local
    spring_bean: false
    shutdown_calls: 0
    evidence_ref: EV-B-118
  - name: JDK common pool
    type: ForkJoinPool.commonPool (implicit)
    usage: 10 supplyAsync/runAsync sites without an executor argument in AsyncTodoListPopulationServiceImpl, GtinSearchResolverImpl, WarehouseDistributionServiceImpl; 31 parallel-stream occurrences in 7 files
    evidence_refs:
    - EV-B-119
    - EV-B-128
  - name: Spring scheduler
    type: Boot auto-configured task scheduler (no ThreadPoolTaskScheduler bean, no spring.task.scheduling keys)
    scheduled_methods: 3
    evidence_refs:
    - EV-B-131
    - EV-B-132
    - EV-B-021
  completable_future_async_sites:
    basis: comment-stripped scan for supplyAsync/runAsync calls with parenthesis matching to detect a second (executor) argument
    count: 14
    without_executor: 10
    sites:
    - file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
      line: 87
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
      line: 90
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
      line: 93
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
      line: 96
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
      line: 99
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
      line: 102
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
      line: 249
      method: supplyAsync
      executor_argument: manageItemListExecutor
    - file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
      line: 252
      method: supplyAsync
      executor_argument: manageItemListExecutor
    - file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
      line: 305
      method: supplyAsync
      executor_argument: manageItemListExecutor
    - file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
      line: 308
      method: supplyAsync
      executor_argument: manageItemListExecutor
    - file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java
      line: 110
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java
      line: 369
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java
      line: 1288
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
    - file: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java
      line: 1294
      method: supplyAsync
      executor_argument: none (ForkJoinPool.commonPool)
  async_annotated_methods:
    count: 36
    files: 14
  thread_local_usage:
    count: 1
    site: LoggingInterceptor requestContextThreadLocal (remove only in postHandle)
    evidence_refs:
    - EV-B-097
    - EV-B-099
  synchronized_blocks:
    count: 4
    site: LoggingInterceptor synchronizes on its ThreadLocal instance
  static_mutable_collections:
    count: 2
    sites:
    - ItemAuditLogControllerAspect.EXCEPTION_STATUS_MAP
    - WorkflowStatus.workflowStatusMap
    evidence_refs:
    - EV-B-107
    - EV-B-127
  thread_sleep_sites:
    count: 3
    files: 2
    evidence_refs:
    - EV-B-125
    - EV-B-126
  large_in_memory_processing:
    upload_limits: spring.servlet.multipart max-file-size ${GLOBAL_MAX_FILE_SIZE:100MB}, max-request-size ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB}; item.bulk-row-limit default 101
    poi_in_memory_workbooks:
      XSSFWorkbook_constructions: 6
      HSSFWorkbook_constructions: 3
      files:
      - validation/FileValidation.java
      - utils/v3Upload/FileValidationUtilV3.java
      - utils/v4Upload/FileValidationUtilV4.java
    poi_streaming_writers:
      SXSSFWorkbook_constructions: 3
      files:
      - utils/ExcelWriter.java
      - utils/ManageItemListExcelWriter.java
    streaming_readers: absent (no XSSFReader / SAX event model)
    whole_stream_reads: 4 readAllBytes calls in ItemController
    ByteArrayOutputStream_occurrences: 17
    webclient_max_in_memory_size: ${WEBCLIENT_MAX_IN_MEMORY_SIZE} (no default)
    evidence_refs:
    - EV-B-068
    - EV-B-120
    - EV-B-121
    - EV-B-122
    - EV-B-123
    - EV-B-124
    - EV-B-076
  retry_annotations:
    '@EnableRetry': 1
    '@Retryable': 9
    '@Recover': 0
    RetryTemplate: 0
    reactor_retry_or_timeout_operators: 0
    evidence_ref: EV-B-130
  circuit_breaker_bulkhead_rate_limiter: absent (0 resilience4j/@CircuitBreaker/Bulkhead/RateLimiter references; no resilience4j.* keys)
  devtools: runtimeOnly declaration (packaging behavior not determined without the bootJar task configuration)
  virtual_threads: not configured (no spring.threads.virtual.enabled key; 0 virtual-thread API references in main Java)
```

### Feature Flags

```yaml
feature_flag_inventory:
  framework: Togglz 4.4.0 (spring-boot-starter, console, mongodb)
  feature_enum: com.albertsons.meitem.core.features.ItemFeatures (from the meitem-core library; not in this repository)
  state_repository: MongoStateRepository on the secondary MongoClient (mongoClientSecondary), database ${mongodb.secondary.name}, collection ${TOGGLE_COLLECTION:feature-toggle}
  feature_provider: EnumBasedFeatureProvider(ItemFeatures.class)
  user_provider: anonymous UserProvider returning null
  state_caching: no CachingStateRepository wrapper in ToggleConfig (state read path is the Mongo repository as built)
  feature_manager_injection_files: 97
  isActive_call_sites: 363
  isActive_files: 81
  console:
    enabled: true
    path: /togglz-console
    secured: false
    use_management_port: false
    validate_csrf_token: false
  actuator_endpoint:
    togglz.endpoint.enabled: true
    web_exposed: no (togglz not in management.endpoints.web.exposure.include)
  evidence_refs:
  - EV-B-053
  - EV-B-080
```

## Health and Traffic Eligibility

Health, probe and traffic-eligibility facts. Topic G is the authority for health facts (RCN-005); management paths marked `derived` come from configuration and were not observed at runtime.

### Health and Probe Inventory

Actuator is present (Boot 3.3.4 BOM with an explicit spring-boot-actuator-autoconfigure 3.3.11 pin). Probes are enabled through the deprecated alias `management.health.probes.enabled`; liveness and readiness groups contain only the Boot state indicators, and there is no startup group. MongoDB appears only in aggregate health; DB and disk indicators are disabled; no Kafka, Blob or APIM contributors exist. A custom `GET /health/jdbc` controller and a startup `DB2HealthCheck` runner exist. show-details and status http-mapping keys are unbound, so Boot defaults apply (library metadata facts LM-G). Graceful shutdown keys are absent. Management endpoints are unauthenticated, and `JwtTokenFilter` (which reads Togglz state from the secondary Mongo client) runs on probe paths unless the unresolved `VALIDATION_EXCLUSION_URLS` excludes them (EG-G-002). Deployed probe configuration is external: EG-G-001.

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

```yaml
health_and_probe_inventory:
  actuator:
    present: true
    starter_evidence: EV-G-003
    explicit_autoconfigure_evidence: EV-G-004
    resolved_version: unresolved
    uncertainty_refs:
    - UNC-G-001
  management_endpoints:
    server_port: 8080
    servlet_context_path: /item
    management_server_port: absent (management endpoints share the application port)
    base_path: /management
    exposure_include:
    - health
    - info
    - prometheus
    - metrics
    exposure_exclude: absent
    effective_paths_derived:
    - endpoint: health (aggregate)
      path: /item/management/health
      basis: derived from context-path + base-path
    - endpoint: health liveness group
      path: /item/management/health/liveness
      basis: derived; group exists because probes are enabled
    - endpoint: health readiness group
      path: /item/management/health/readiness
      basis: derived; group exists because probes are enabled
    - endpoint: info
      path: /item/management/info
      basis: derived
    - endpoint: prometheus
      path: /item/management/prometheus
      basis: derived
    - endpoint: metrics
      path: /item/management/metrics
      basis: derived
    additional_probe_paths: management.endpoint.health.probes.add-additional-paths absent; library default false (LM-G-003), so /livez and /readyz are not added on the main server namespace
    info_env_enabled: true
    togglz_actuator_endpoint:
      id: togglz
      enabled_key: togglz.endpoint.enabled true
      web_exposed: false
      basis: togglz is not in management.endpoints.web.exposure.include
    togglz_console:
      path_derived: /item/togglz-console
      use_management_port: false
      secured: false
    evidence_refs:
    - EV-G-014
    - EV-G-015
    - EV-G-021
    - EV-G-023
  probe_groups:
    probes_enabled_key_declared: management.health.probes.enabled
    probes_enabled_value: true
    declared_key_status: deprecated alias; replacement management.endpoint.health.probes.enabled; alias read by the probes condition in 3.2.0 and 3.4.12
    bound_key_declared: false
    kubernetes_auto_enable: the probes condition also enables probes when the Kubernetes cloud platform is detected (LM-G-020)
    liveness_group:
      members:
      - livenessState
      source: library_default
      custom_include: absent
    readiness_group:
      members:
      - readinessState
      source: library_default
      custom_include: absent
    startup_group: none (Spring Boot defines no startup group; startup probes are a platform concern)
    custom_groups: none (no management.endpoint.health.group.* keys in any repository configuration)
    library_metadata_refs:
    - LM-G-001
    - LM-G-002
    - LM-G-019
    - LM-G-020
    - LM-G-021
    evidence_refs:
    - EV-G-019
  health_contributors:
    built_in:
    - name: ping
      status: present (management.health.ping.enabled library default true)
      participates_in:
      - aggregate
    - name: livenessState
      status: present (probes enabled)
      participates_in:
      - aggregate
      - liveness
      library_metadata_refs:
      - LM-G-017
      - LM-G-021
    - name: readinessState
      status: present (probes enabled)
      participates_in:
      - aggregate
      - readiness
      library_metadata_refs:
      - LM-G-018
      - LM-G-021
    - name: mongo
      status: present outside the test profile; composite with child indicators named after MongoTemplate beans
      children_derived:
      - mongoTemplate
      - mongoTemplateSecondary
      participates_in:
      - aggregate
      condition: ConditionalOnBean MongoTemplate; management.health.mongo.enabled absent (library default true)
      probe_operation_basis: 'MongoHealthIndicator runs a server command through MongoTemplate (3.4.12 constant ''{ hello: 1 }''); no indicator-level timeout is configured in the repository'
      evidence_refs:
      - EV-G-039
      - EV-G-040
      - EV-G-041
      library_metadata_refs:
      - LM-G-014
      - LM-G-024
      uncertainty_refs:
      - UNC-G-008
    - name: db
      status: disabled by management.health.db.enabled false
      participates_in: []
      evidence_refs:
      - EV-G-017
      - EV-G-038
      library_metadata_refs:
      - LM-G-013
    - name: diskSpace
      status: disabled by management.health.diskspace.enabled false
      participates_in: []
      evidence_refs:
      - EV-G-018
    - name: mail
      status: absent in production configuration (spring.mail.* commented out; no JavaMailSender bean in production code); present only in test contexts that load application-test.yml
      participates_in: []
      evidence_refs:
      - EV-G-007
      - EV-G-028
      - EV-G-032
      library_metadata_refs:
      - LM-G-015
      - LM-G-025
    - name: ssl
      status: unknown for 3.3.x (class absent in 3.2.0, present in 3.4.12); no spring.ssl.bundle keys in repository configuration
      participates_in: unknown
      library_metadata_refs:
      - LM-G-016
      - LM-G-027
      uncertainty_refs:
      - UNC-G-004
    - name: kafka
      status: none (Spring Boot provides no Kafka health contributor; no custom type)
      participates_in: []
    - name: storage_blob_apim_http_clients
      status: none (no health contributor for Azure Blob, APIM, WebClient targets, or the workflow service)
      participates_in: []
    custom: 'none: no implements HealthIndicator, extends AbstractHealthIndicator, ReactiveHealthIndicator, HealthContributor, CompositeHealthContributor, @Endpoint, @ReadOperation, AvailabilityChangeEvent, ApplicationAvailability, LivenessState, or ReadinessState usage in production code (comment-stripped scan)'
    library_contributed_unknown:
    - com.albertsons:meitem-core
    - com.albertsons:meitem-common-module
    - org.togglz:togglz-spring-boot-starter
    uncertainty_refs:
    - UNC-G-005
    - UNC-G-006
  show_details:
    declared_key: management.health.show-details
    declared_value: always
    bound_key: management.endpoint.health.show-details
    declared_key_present_in_metadata: false
    bound_key_declared_in_repository: false
    effective_value_basis: library default never applies when the bound key is absent (LM-G-005); unbound keys are ignored by binding
    evidence_refs:
    - EV-G-016
    library_metadata_refs:
    - LM-G-004
    - LM-G-005
  status_http_mapping:
    declared_key: management.health.status.http-mapping
    declared_value:
      UP: 200
      UNKNOWN: 400
      DOWN: 500
      OUT_OF_SERVICE: 503
    bound_key: management.endpoint.health.status.http-mapping
    declared_key_present_in_metadata: false
    library_default_mapping: DOWN and OUT_OF_SERVICE map to 503; other statuses map to 200 (documented Spring Boot behavior; confidence medium)
    evidence_refs:
    - EV-G-020
    library_metadata_refs:
    - LM-G-006
    - LM-G-007
  shutdown:
    server_shutdown:
      declared: absent
      library_default_3_3_x: immediate
      confidence: medium
      basis: 3.2.0 metadata default immediate, 3.4.12 metadata default graceful, Boot 3.4 documented default change
      library_metadata_refs:
      - LM-G-008
      uncertainty_refs:
      - UNC-G-003
    timeout_per_shutdown_phase:
      declared: absent
      library_default: 30s
      library_metadata_refs:
      - LM-G-009
    readiness_withdrawal_on_shutdown:
      mechanism: 'library: ServletWebServerApplicationContext.doClose publishes ReadinessState REFUSING_TRAFFIC; the readiness group then reports OUT_OF_SERVICE'
      repository_code: none (no custom availability publication)
      library_metadata_refs:
      - LM-G-022
    readiness_on_startup:
      mechanism: 'library: ACCEPTING_TRAFFIC is published with the ready event, after CommandLineRunner beans complete'
      startup_runner_before_ready: DB2HealthCheck (logs only, does not fail startup)
      evidence_refs:
      - EV-G-037
      library_metadata_refs:
      - LM-G-023
    custom_lifecycle_hooks: none in production code (no @PreDestroy, DisposableBean, SmartLifecycle, ContextClosedEvent, addShutdownHook); servlet Filter.destroy methods only log
    executor_drain:
    - bean: threadPoolExecutor
      wait_for_tasks_on_shutdown: true
      await_termination_seconds: 600
      evidence_refs:
      - EV-G-053
      framework_basis: Spring Framework 6.1 line (EV-G-011)
      uncertainty_refs:
      - UNC-G-011
    - bean: async executor from AsyncConfigurer (not a bean)
      wait_for_tasks_on_shutdown: not set
      evidence_refs:
      - EV-G-054
    approved_context_intent:
      graceful_shutdown: required
      readiness_withdrawal: required
      evidence_refs:
      - EV-G-056
      note: architecture intent only; not implementation evidence
    evidence_refs:
    - EV-G-014
  custom_health_controllers:
  - path: /health/jdbc
    effective_path_derived: /item/health/jdbc
    handler: HealthCheckController.checkJdbcConnection
    type: business servlet REST endpoint (not an actuator contributor and not in any probe group)
    dependency: Db2 via db2DataSource
    check: DataSource.getConnection then Connection.isValid(2)
    responses: 200 'JDBC connection is healthy'; 500 when invalid or on SQLException (body includes the exception message)
    bound: connection acquisition bounded by Hikari connection-timeout from CON_POOL_TIME_OUT (unresolved); isValid timeout 2 s
    evidence_refs:
    - EV-G-034
    - EV-G-035
    - EV-G-038
    - EV-G-027
  non_health_paths_excluded:
  - value: /workflow/{itemId}/status
    reason: outbound workflow-service path in meitem.workflow.workflowStatusPath, not an inbound mapping
    evidence_refs:
    - EV-G-030
  mapping_scan: comment-stripped scan of @*Mapping annotations for quoted /health, /ping, /status, /heartbeat, /alive, /ready, /live, /readiness, /liveness path literals matched only HealthCheckController /health/jdbc
  security_exposure:
    security_selector: security.enabled from SECURITY_ENABLED, default false (EV-G-024)
    chain_when_false: 'SecurityConfig: SecurityFilterChain with no request authorization rules (EV-G-044)'
    chain_when_true: 'OAuth2SecurityConfig: /togglz-console/** authenticated, /** permitAll (EV-G-045); JwtTogglzTokenFilter acts on togglz-console URIs only (EV-G-049)'
    management_paths_under_either_chain: no authentication requirement in repository code
    boot_management_security_chain: backs off when an application SecurityFilterChain bean exists (LM-G-026)
    servlet_filters_on_all_paths:
    - filter: JwtTokenFilter
      order: HIGHEST_PRECEDENCE
      behavior_on_probe_requests: checkForbidden for every request; when the URI does not contain an exclusion-list entry, a token parse is attempted and featureManager.isActive(ENABLE_INGREDIENT_MATERIAL_FLOW) is evaluated (Togglz MongoStateRepository on the secondary MongoClient)
      exclusion_list_source: VALIDATION_EXCLUSION_URLS (unresolved)
      evidence_refs:
      - EV-G-046
      - EV-G-047
      - EV-G-048
      - EV-G-025
      - EV-G-026
      - EV-G-042
    - filter: MaliciousContentFilter
      order: HIGHEST_PRECEDENCE
      behavior_on_probe_requests: GET requests pass straight through
      evidence_refs:
      - EV-G-050
    mvc_interceptor:
      interceptor: LoggingInterceptor
      path_patterns: none (all MVC handler mappings configured through WebMvcConfigurer)
      applies_to_actuator_mapping: unresolved (UNC-G-007)
      applies_to_health_jdbc: true
      evidence_refs:
      - EV-G-051
      - EV-G-052
    test_profile_note: SecurityConfig, OAuth2SecurityConfig, MongoConfig, and MongoConfigSecondary are @Profile("!test")
    evidence_gap_refs:
    - EG-G-002
    - EG-G-005
  tests:
    health_specific_test_classes:
    - class: HealthCheckControllerTest
      live_tests: 3
      style: Mockito unit test of the /health/jdbc controller
      evidence_refs:
      - EV-G-036
    management_path_fixture:
      class: JwtTokenFilterTest
      note: exclusion-list fixture contains /item/management (filter behavior, not health behavior)
      evidence_refs:
      - EV-G-055
      - EV-G-031
    absent: no test references actuator, HealthIndicator, HealthEndpoint, AvailabilityChangeEvent, LivenessState, ReadinessState, ApplicationAvailability, liveness or readiness words, or management/health path requests (comment-stripped scan of all test sources)
    spring_boot_tests: 1 class with @SpringBootTest (ItemSpotlightDashboardServiceImplTest, service-level); no web-environment test exercising actuator endpoints
    scan_counts:
      HealthCheckController: 1
      management_path: 2
      graceful: 1
      SpringBootTest: 1
    health_token_hits:
      HealthIndicator: 0
      AvailabilityChangeEvent: 0
      LivenessState: 0
      ReadinessState: 0
      ApplicationAvailability: 0
      actuator: 0
      liveness_word: 0
      readiness_word: 0
      health_path_literal: 0
  library_metadata_basis:
    property_fact_ids:
    - LM-G-001
    - LM-G-002
    - LM-G-003
    - LM-G-004
    - LM-G-005
    - LM-G-006
    - LM-G-007
    - LM-G-008
    - LM-G-009
    - LM-G-010
    - LM-G-011
    - LM-G-012
    - LM-G-013
    - LM-G-014
    - LM-G-015
    - LM-G-016
    - LM-G-017
    - LM-G-018
    - LM-G-019
    class_constant_fact_ids:
    - LM-G-020
    - LM-G-021
    - LM-G-022
    - LM-G-023
    - LM-G-024
    - LM-G-025
    - LM-G-026
    - LM-G-027
  external_gaps:
  - EG-G-001
  - EG-G-002
  - EG-G-003
  - EG-G-004
  - EG-G-005
  - EG-G-006
  - EG-G-007
  - EG-G-008
  approved_context_platform_expectations:
    aks-istio: optional
    apim: required
    appgateway-glb: not_expected
    evidence_refs:
    - EV-G-057
    note: standard activation is decided by topic A
  startup_dependency_note:
    oauth2_issuer: when security.enabled is true, application-oauth2.properties supplies an issuer-uri (AZURE_ISSUER_URI) for the aad provider
    evidence_refs:
    - EV-G-033
  classpath_context:
    evidence_refs:
    - EV-G-008
    - EV-G-009
    - EV-G-010
    - EV-G-012
    - EV-G-013
    - EV-G-043
    - EV-G-029
```

```yaml
actuator_dependency_facts:
  starter:
    artifact: org.springframework.boot:spring-boot-starter-actuator
    declared_version: bom_managed
    bom_line: 3.3.4 (Spring Boot Gradle plugin)
    evidence_refs:
    - EV-G-001
    - EV-G-002
    - EV-G-003
  explicit_module:
    artifact: org.springframework.boot:spring-boot-actuator-autoconfigure
    declared_version: 3.3.11
    evidence_refs:
    - EV-G-004
  pom_3_3_11_dependencies:
  - org.springframework.boot:spring-boot:3.3.11
  - org.springframework.boot:spring-boot-actuator:3.3.11
  - org.springframework.boot:spring-boot-autoconfigure:3.3.11
  pom_3_3_11_path: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.3.11/spring-boot-actuator-autoconfigure-3.3.11.pom
  resolved_version: unresolved
  resolution_basis: No lockfile, no build output, no Gradle module cache for org.springframework.boot; cached Maven repository holds POM files only for 3.3.8 and 3.3.11.
  prometheus_registry:
    declarations:
    - runtimeOnly bom_managed
    - implementation 1.12.5
    evidence_refs:
    - EV-G-005
    - EV-G-006
  related_classpath:
    mail_starter: EV-G-007
    data_starters: EV-G-008
    security_starter: EV-G-009
    togglz_starter: EV-G-010
    spring_framework_web_pin: EV-G-011
    libs_jars: EV-G-012
    internal_libraries: EV-G-013
  uncertainty_refs:
  - UNC-G-001
  - UNC-G-002
  evidence_gap_refs:
  - EG-G-003
```

```yaml
library_metadata_facts:
  basis: cached jars under ~/.m2/repository/org/springframework/boot (3.2.0 and 3.4.12); no 3.3.x jars cached
  confidence_for_3_3_x: medium (bracketing versions agree unless noted)
  property_metadata:
  - id: LM-G-001
    key: management.health.probes.enabled
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
      deprecated: true
      deprecation:
        replacement: management.endpoint.health.probes.enabled
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
      deprecated: true
      deprecation:
        replacement: management.endpoint.health.probes.enabled
  - id: LM-G-002
    key: management.endpoint.health.probes.enabled
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
  - id: LM-G-003
    key: management.endpoint.health.probes.add-additional-paths
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
  - id: LM-G-004
    key: management.health.show-details
    boot_3_2_0:
      present_in_metadata: false
    boot_3_4_12:
      present_in_metadata: false
  - id: LM-G-005
    key: management.endpoint.health.show-details
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: org.springframework.boot.actuate.endpoint.Show
      default: never
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: org.springframework.boot.actuate.endpoint.Show
      default: never
  - id: LM-G-006
    key: management.health.status.http-mapping
    boot_3_2_0:
      present_in_metadata: false
    boot_3_4_12:
      present_in_metadata: false
  - id: LM-G-007
    key: management.endpoint.health.status.http-mapping
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.util.Map<java.lang.String,java.lang.Integer>
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.util.Map<java.lang.String,java.lang.Integer>
  - id: LM-G-008
    key: server.shutdown
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.2.0/spring-boot-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: org.springframework.boot.web.server.Shutdown
      default: immediate
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.4.12/spring-boot-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: org.springframework.boot.web.server.Shutdown
      default: graceful
  - id: LM-G-009
    key: spring.lifecycle.timeout-per-shutdown-phase
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.2.0/spring-boot-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.time.Duration
      default: 30s
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-autoconfigure/3.4.12/spring-boot-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.time.Duration
      default: 30s
  - id: LM-G-010
    key: management.metrics.export.prometheus.enabled
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      deprecated: true
      deprecation:
        level: error
        replacement: management.prometheus.metrics.export.enabled
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      deprecated: true
      deprecation:
        level: error
        replacement: management.prometheus.metrics.export.enabled
  - id: LM-G-011
    key: management.metrics.export.prometheus.step
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.time.Duration
      deprecated: true
      deprecation:
        level: error
        replacement: management.prometheus.metrics.export.step
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.time.Duration
      deprecated: true
      deprecation:
        level: error
        replacement: management.prometheus.metrics.export.step
  - id: LM-G-012
    key: management.prometheus.metrics.export.step
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.time.Duration
      default: 1m
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.time.Duration
      default: 1m
  - id: LM-G-013
    key: management.health.db.enabled
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: true
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: true
  - id: LM-G-014
    key: management.health.mongo.enabled
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: true
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: true
  - id: LM-G-015
    key: management.health.mail.enabled
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: true
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: true
  - id: LM-G-016
    key: management.health.ssl.enabled
    boot_3_2_0:
      present_in_metadata: false
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: true
  - id: LM-G-017
    key: management.health.livenessstate.enabled
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
  - id: LM-G-018
    key: management.health.readinessstate.enabled
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.lang.Boolean
      default: false
  - id: LM-G-019
    key: management.endpoint.health.group
    boot_3_2_0:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.2.0/spring-boot-actuator-autoconfigure-3.2.0.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.util.Map<java.lang.String,org.springframework.boot.actuate.autoconfigure.health.HealthEndpointProperties$Group>
    boot_3_4_12:
      present_in_metadata: true
      jar: ~/.m2/repository/org/springframework/boot/spring-boot-actuator-autoconfigure/3.4.12/spring-boot-actuator-autoconfigure-3.4.12.jar
      metadata_file: META-INF/spring-configuration-metadata.json
      type: java.util.Map<java.lang.String,org.springframework.boot.actuate.autoconfigure.health.HealthEndpointProperties$Group>
  class_constant_facts:
  - id: LM-G-020
    class: AvailabilityProbesAutoConfiguration$ProbesCondition
    description: Probes condition reads the bound key and the deprecated alias, and also enables probes when the Kubernetes cloud platform is detected.
    boot_3_2_0:
      management.health.probes.enabled: true
      management.endpoint.health.probes.enabled: true
      KUBERNETES: true
    boot_3_4_12:
      management.health.probes.enabled: true
      management.endpoint.health.probes.enabled: true
      KUBERNETES: true
  - id: LM-G-021
    class: AvailabilityProbesHealthEndpointGroups
    description: 'Default probe groups: liveness = livenessState, readiness = readinessState.'
    boot_3_2_0:
      livenessState: true
      readinessState: true
      /readyz: true
    boot_3_4_12:
      livenessState: true
      readinessState: true
      /readyz: true
  - id: LM-G-022
    class: ServletWebServerApplicationContext
    description: On context close the servlet web server context publishes ReadinessState REFUSING_TRAFFIC.
    boot_3_2_0:
      REFUSING_TRAFFIC: true
      doClose: true
      AvailabilityChangeEvent: true
    boot_3_4_12:
      REFUSING_TRAFFIC: true
      doClose: true
      AvailabilityChangeEvent: true
  - id: LM-G-023
    class: EventPublishingRunListener
    description: ReadinessState ACCEPTING_TRAFFIC is published with the ready event (after runners complete).
    boot_3_2_0:
      ACCEPTING_TRAFFIC: true
      ApplicationReadyEvent: true
    boot_3_4_12:
      ACCEPTING_TRAFFIC: true
      ApplicationReadyEvent: true
  - id: LM-G-024
    class: MongoHealthContributorAutoConfiguration
    description: Mongo health contributor is a composite over all MongoTemplate beans (one indicator per template bean name).
    boot_3_2_0:
      CompositeHealthContributorConfiguration: true
      mongoHealthContributor: true
      MongoTemplate: true
    boot_3_4_12:
      CompositeHealthContributorConfiguration: true
      mongoHealthContributor: true
      MongoTemplate: true
  - id: LM-G-025
    class: MailHealthContributorAutoConfiguration
    description: Mail health contributor requires JavaMailSenderImpl beans.
    boot_3_2_0:
      JavaMailSenderImpl: true
    boot_3_4_12:
      JavaMailSenderImpl: true
  - id: LM-G-026
    class: ManagementWebSecurityAutoConfiguration
    description: Boot management security chain applies only under default web security (backs off when an application SecurityFilterChain bean exists).
    boot_3_2_0:
      ConditionalOnDefaultWebSecurity: true
      permitAll: true
    boot_3_4_12:
      ConditionalOnDefaultWebSecurity: true
      permitAll: true
  - id: LM-G-027
    class: SslHealthContributorAutoConfiguration
    description: SSL health contributor class presence differs between bracketing versions.
    boot_3_2_0: class_absent
    boot_3_4_12:
      SslHealthIndicator: true
```

### Health Probe Control Catalog for Step 2

54 health, probe, shutdown and traffic-eligibility controls located in the grounding standards, annotated with the load status from standard_resolution. Controls of a not_activated standard (appgateway-glb) are listed for completeness and are not evaluated in Step 2.

```yaml
health_probe_controls_for_step2:
- control_id: APP-AA-007
  title: Critical regional dependency failure affects readiness
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 122
  definition_location: front_matter
  health_aspect: readiness
  secondary_aspects:
  - dependency_health
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-040
  - EV-G-041
  - EV-G-038
  external_evidence_needed:
    needed: false
    what: none
  note: Readiness group membership comes from Boot defaults (readinessState only); repository-declared dependencies are listed in health_contributors.
  standard_load_status: baseline_master
- control_id: APP-AA-008
  title: Liveness excludes external dependencies
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 135
  definition_location: front_matter
  health_aspect: liveness
  evaluation_basis_hint: library_default
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-015
  external_evidence_needed:
    needed: false
    what: none
  note: No custom liveness group includes; Boot default liveness group contains livenessState only.
  standard_load_status: baseline_master
- control_id: APP-AA-009
  title: Health checks are bounded and representative
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 147
  definition_location: front_matter
  health_aspect: aggregate_health
  secondary_aspects:
  - dependency_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-035
  - EV-G-040
  - EV-G-041
  - EV-G-047
  - EV-G-016
  external_evidence_needed:
    needed: true
    what: Mongo driver timeouts from the env-supplied connection string and Db2 pool timeout values (env)
  standard_load_status: baseline_master
- control_id: APP-AA-013
  title: Startup tolerates temporary dependency unavailability
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 198
  definition_location: front_matter
  health_aspect: startup
  secondary_aspects:
  - dependency_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-037
  - EV-G-038
  - EV-G-027
  - EV-G-033
  external_evidence_needed:
    needed: true
    what: Env values for Db2 pool timeout and OAuth2 issuer availability when security.enabled is true
  standard_load_status: baseline_master
- control_id: APP-AA-017
  title: Graceful shutdown and traffic draining are implemented
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 249
  definition_location: front_matter
  health_aspect: shutdown_drain
  secondary_aspects:
  - traffic_eligibility
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-014
  - EV-G-019
  - EV-G-053
  - EV-G-054
  - EV-G-056
  external_evidence_needed:
    needed: true
    what: terminationGracePeriodSeconds, preStop, and probe periods from externally owned deployment configuration
  standard_load_status: baseline_master
- control_id: APP-AA-018
  title: Failure behavior is tested
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 261
  definition_location: front_matter
  health_aspect: aggregate_health
  secondary_aspects:
  - readiness
  - shutdown_drain
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-036
  - EV-G-055
  external_evidence_needed:
    needed: false
    what: none
  note: Test-coverage control; health-related test inventory is in health_and_probe_inventory.tests.
  standard_load_status: baseline_master
- control_id: APP-DISC-002
  title: Critical discovery state participates in readiness
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 286
  definition_location: front_matter
  health_aspect: readiness
  secondary_aspects:
  - dependency_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  note: Applicability depends on discovery-client usage; this topic found no health or readiness code tied to discovery (other topics own discovery inventory).
  standard_load_status: baseline_master
- control_id: APP-ACT-001
  title: Actuator exposure is minimized
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 385
  definition_location: front_matter
  health_aspect: exposure_security
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-021
  - EV-G-023
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: baseline_master
- control_id: APP-ACT-002
  title: Sensitive Actuator endpoints are protected
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 399
  definition_location: front_matter
  health_aspect: exposure_security
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-044
  - EV-G-045
  - EV-G-046
  - EV-G-048
  - EV-G-024
  - EV-G-025
  external_evidence_needed:
    needed: true
    what: Resolved SECURITY_ENABLED and VALIDATION_EXCLUSION_URLS values per environment
  standard_load_status: baseline_master
- control_id: APP-ACT-003
  title: Health details avoid sensitive disclosure
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 411
  definition_location: front_matter
  health_aspect: exposure_security
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-016
  - EV-G-035
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: baseline_master
- control_id: APP-HTTP-001
  title: Blocking dependency and SDK calls are isolated
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 520
  definition_location: front_matter
  health_aspect: dependency_health
  secondary_aspects:
  - aggregate_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-047
  - EV-G-042
  external_evidence_needed:
    needed: false
    what: none
  note: Probe requests not matched by the exclusion list pass through a Togglz state lookup on the request thread.
  standard_load_status: baseline_master
- control_id: APP-HTTP-005
  title: Shared global dependency failure does not drain all regions
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 574
  definition_location: front_matter
  health_aspect: traffic_eligibility
  secondary_aspects:
  - readiness
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-015
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: baseline_master
- control_id: APP-HEALTH-001
  title: Health contributor identifiers are verified
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 792
  definition_location: front_matter
  health_aspect: readiness
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-019
  external_evidence_needed:
    needed: false
    what: none
  note: No management.endpoint.health.group.* keys exist in repository configuration.
  standard_load_status: baseline_master
- control_id: APP-HEALTH-002
  title: Health state updates after recovery
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 804
  definition_location: front_matter
  health_aspect: dependency_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  note: No cached or scheduled health state was found (no custom HealthIndicator types).
  standard_load_status: baseline_master
- control_id: APP-OBS-002
  title: Business throughput and stuck work are observable
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 1123
  definition_location: front_matter
  health_aspect: health_observability
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  note: Scheduler and async inventories belong to other topics; no throughput-based health signal was found by this topic.
  standard_load_status: baseline_master
- control_id: APP-PROC-001
  title: Required companion processes participate in health and lifecycle
  standard_registry_id: master_baseline_not_in_registry
  grounding_file: grounding/master/springboot-aks-active-active-master.md
  line: 1165
  definition_location: front_matter
  health_aspect: aggregate_health
  secondary_aspects:
  - shutdown_drain
  evaluation_basis_hint: external_platform
  inventory_evidence_refs:
  - EV-G-012
  external_evidence_needed:
    needed: true
    what: Container entrypoint and process model are defined in disabled-domain files (presence only)
  standard_load_status: baseline_master
- control_id: JVM-010
  title: Thread and executor bounds
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 156
  definition_location: front_matter
  health_aspect: shutdown_drain
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-053
  - EV-G-054
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_full
- control_id: JVM-014
  title: Safepoints, JIT, and startup
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 214
  definition_location: front_matter
  health_aspect: startup
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-037
  - EV-G-043
  external_evidence_needed:
    needed: true
    what: Startup probe budget from deployment configuration
  standard_load_status: loaded_full
- control_id: JVM-015
  title: Graceful shutdown signal handling
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 230
  definition_location: front_matter
  health_aspect: shutdown_drain
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-014
  - EV-G-043
  external_evidence_needed:
    needed: true
    what: Signal delivery to the JVM depends on the container entrypoint (disabled domain) and pod spec
  standard_load_status: loaded_full
- control_id: JVM-016
  title: Readiness withdrawal and request draining
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 245
  definition_location: front_matter
  health_aspect: shutdown_drain
  secondary_aspects:
  - readiness
  - traffic_eligibility
  evaluation_basis_hint: library_default
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-014
  - EV-G-056
  external_evidence_needed:
    needed: true
    what: preStop hook and readiness probe period
  standard_load_status: loaded_full
- control_id: JVM-017
  title: Background work and messaging shutdown
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 262
  definition_location: front_matter
  health_aspect: shutdown_drain
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-053
  - EV-G-054
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_full
- control_id: JVM-018
  title: Shutdown hooks and lifecycle ownership
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 278
  definition_location: front_matter
  health_aspect: shutdown_drain
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  note: Scan found no @PreDestroy, DisposableBean, SmartLifecycle, ContextClosedEvent, or addShutdownHook in production code (servlet Filter.destroy methods only log).
  standard_load_status: loaded_full
- control_id: JVM-019
  title: Forced termination and recovery
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 294
  definition_location: front_matter
  health_aspect: shutdown_drain
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  note: In-flight durable work inventories belong to data and messaging topics.
  standard_load_status: loaded_full
- control_id: JVM-020
  title: Runtime observability baseline
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 310
  definition_location: front_matter
  health_aspect: health_observability
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-005
  - EV-G-006
  - EV-G-022
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_full
- control_id: JVM-021
  title: Resource limits and coordinated budgets
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 325
  definition_location: front_matter
  health_aspect: shutdown_drain
  secondary_aspects:
  - startup
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-053
  - EV-G-027
  external_evidence_needed:
    needed: true
    what: terminationGracePeriodSeconds and startupProbe values
  standard_load_status: loaded_full
- control_id: JVM-022
  title: Validation requirements for runtime changes
  standard_registry_id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  line: 342
  definition_location: front_matter
  health_aspect: shutdown_drain
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-036
  external_evidence_needed:
    needed: false
    what: none
  note: Test-coverage control.
  standard_load_status: loaded_full
- control_id: AKS-ISTIO-001
  title: Readiness and liveness responsibilities are separated
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 53
  definition_location: front_matter
  health_aspect: readiness
  secondary_aspects:
  - liveness
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-015
  - EV-G-014
  external_evidence_needed:
    needed: true
    what: Probe path and port wiring in the pod spec
  standard_load_status: loaded_repository_verifiable_only
- control_id: AKS-ISTIO-002
  title: Startup behavior is explicitly modeled
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 68
  definition_location: front_matter
  health_aspect: startup
  evaluation_basis_hint: external_platform
  inventory_evidence_refs:
  - EV-G-037
  - EV-G-038
  external_evidence_needed:
    needed: true
    what: startupProbe and initial delay values
  standard_load_status: loaded_repository_verifiable_only
- control_id: AKS-ISTIO-003
  title: Health checks represent the actual serving path
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 82
  definition_location: front_matter
  health_aspect: aggregate_health
  secondary_aspects:
  - dependency_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-035
  - EV-G-040
  - EV-G-041
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_repository_verifiable_only
- control_id: AKS-ISTIO-004
  title: Required companion processes participate in health and lifecycle
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 96
  definition_location: front_matter
  health_aspect: aggregate_health
  secondary_aspects:
  - shutdown_drain
  evaluation_basis_hint: external_platform
  inventory_evidence_refs:
  - EV-G-012
  external_evidence_needed:
    needed: true
    what: Pod and container process model (disabled domain)
  standard_load_status: loaded_repository_verifiable_only
- control_id: AKS-ISTIO-011
  title: Sidecar startup and shutdown dependencies are validated
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 197
  definition_location: front_matter
  health_aspect: shutdown_drain
  secondary_aspects:
  - startup
  evaluation_basis_hint: external_platform
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: true
    what: Istio sidecar annotations and drain settings; Istio use is not evidenced in the repository per context
  standard_load_status: loaded_repository_verifiable_only
- control_id: AKS-ISTIO-012
  title: Graceful shutdown drains traffic and completes bounded in-flight work
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 210
  definition_location: front_matter
  health_aspect: shutdown_drain
  secondary_aspects:
  - traffic_eligibility
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-014
  - EV-G-053
  - EV-G-019
  external_evidence_needed:
    needed: true
    what: preStop and terminationGracePeriodSeconds
  standard_load_status: loaded_repository_verifiable_only
- control_id: AKS-ISTIO-013
  title: Regional identity and routing outcomes are observable
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 223
  definition_location: front_matter
  health_aspect: health_observability
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-022
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_repository_verifiable_only
- control_id: AKS-ISTIO-014
  title: Business throughput and stuck-work conditions are observable
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 237
  definition_location: front_matter
  health_aspect: health_observability
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_repository_verifiable_only
- control_id: AKS-ISTIO-018
  title: Fault tests cover proxy, dependency, pod, and ownership transitions
  standard_registry_id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  line: 295
  definition_location: front_matter
  health_aspect: shutdown_drain
  secondary_aspects:
  - readiness
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-036
  external_evidence_needed:
    needed: false
    what: none
  note: Test-coverage control.
  standard_load_status: loaded_repository_verifiable_only
- control_id: MONGO-014
  title: Critical MongoDB failure affects readiness but not liveness
  standard_registry_id: mongodb
  grounding_file: grounding/dependencies/springboot-mongodb.md
  line: 280
  definition_location: front_matter
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  - liveness
  evaluation_basis_hint: library_default
  inventory_evidence_refs:
  - EV-G-040
  - EV-G-041
  - EV-G-039
  - EV-G-019
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_full
- control_id: KAFKA-007
  title: Critical client and processor state has scenario-aware readiness and telemetry behavior
  standard_registry_id: confluent-kafka
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  line: 108
  definition_location: front_matter
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  evaluation_basis_hint: library_default
  inventory_evidence_refs:
  - EV-G-019
  external_evidence_needed:
    needed: false
    what: none
  note: Boot provides no Kafka health contributor; no custom Kafka health type exists. Scenario selection belongs to topic D.
  standard_load_status: loaded_full
- control_id: KAFKA-AA-004
  title: Regional production and consumption remain locally autonomous
  standard_registry_id: confluent-kafka
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  line: 231
  definition_location: front_matter
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-019
  external_evidence_needed:
    needed: false
    what: none
  note: Applies only to the independent_regional_active_active scenario.
  standard_load_status: loaded_full
- control_id: KAFKA-DI-011
  title: Health and telemetry reflect processing rather than database state
  standard_registry_id: confluent-kafka
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  line: 1930
  definition_location: body_heading
  health_aspect: health_observability
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  note: Body-defined control; applies only to the database_independent_kafka scenario.
  standard_load_status: loaded_full
- control_id: BLOB-005
  title: Critical storage failure affects readiness only when service cannot operate
  standard_registry_id: storage-blob
  grounding_file: grounding/dependencies/springboot-storage-blob.md
  line: 112
  definition_location: front_matter
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  evaluation_basis_hint: library_default
  inventory_evidence_refs:
  - EV-G-019
  external_evidence_needed:
    needed: false
    what: none
  note: No blob health contributor exists in the repository or Boot auto-configuration.
  standard_load_status: loaded_full
- control_id: APIM-007
  title: Critical upstream loss affects readiness only when no degraded mode exists
  standard_registry_id: apim
  grounding_file: grounding/dependencies/springboot-apim.md
  line: 151
  definition_location: front_matter
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-019
  external_evidence_needed:
    needed: false
    what: none
  note: No upstream API health contributor exists.
  standard_load_status: loaded_full
- control_id: HTTP-002
  title: Blocking work is isolated
  standard_registry_id: http-client
  grounding_file: grounding/dependencies/springboot-http-client.md
  line: 48
  definition_location: front_matter
  health_aspect: aggregate_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-047
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_full
- control_id: HTTP-009
  title: Shared dependencies are not blindly added to readiness
  standard_registry_id: http-client
  grounding_file: grounding/dependencies/springboot-http-client.md
  line: 153
  definition_location: front_matter
  health_aspect: dependency_health
  secondary_aspects:
  - readiness
  - liveness
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-019
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: loaded_full
- control_id: GLB-001
  title: Application exposes Spring Boot readiness and liveness endpoints
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 59
  definition_location: front_matter
  health_aspect: readiness
  secondary_aspects:
  - liveness
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-015
  - EV-G-014
  external_evidence_needed:
    needed: false
    what: none
  note: 'Standard activation for appgateway-glb is decided by topic A (context: not_expected).'
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-002
  title: Critical dependency failure propagates to readiness after bounded retries
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 77
  definition_location: front_matter
  health_aspect: readiness
  secondary_aspects:
  - dependency_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-019
  - EV-G-040
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-003
  title: Liveness excludes external dependency health
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 96
  definition_location: front_matter
  health_aspect: liveness
  evaluation_basis_hint: library_default
  inventory_evidence_refs:
  - EV-G-019
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-004
  title: Health endpoint is fast, local, bounded, and representative
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 112
  definition_location: front_matter
  health_aspect: aggregate_health
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-035
  - EV-G-047
  - EV-G-016
  external_evidence_needed:
    needed: true
    what: Gateway probe interval, timeout, and target path
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-007
  title: Graceful shutdown removes readiness before terminating work
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 166
  definition_location: front_matter
  health_aspect: shutdown_drain
  secondary_aspects:
  - readiness
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-014
  - EV-G-019
  - EV-G-053
  external_evidence_needed:
    needed: true
    what: preStop and gateway drain settings
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-008
  title: Tests verify probe transitions, recovery, and regional traffic eligibility
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 184
  definition_location: front_matter
  health_aspect: traffic_eligibility
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-036
  external_evidence_needed:
    needed: false
    what: none
  note: Test-coverage control.
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-009
  title: Startup behavior is explicit and bounded
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 199
  definition_location: front_matter
  health_aspect: startup
  evaluation_basis_hint: repository_code
  inventory_evidence_refs:
  - EV-G-037
  external_evidence_needed:
    needed: true
    what: Startup probe budget
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-011
  title: Long-lived connections define drain and failover behavior
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 239
  definition_location: front_matter
  health_aspect: shutdown_drain
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  note: Long-lived connection inventory belongs to the HTTP topic.
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-012
  title: Management endpoints are exposed safely behind regional ingress
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 259
  definition_location: front_matter
  health_aspect: exposure_security
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-044
  - EV-G-045
  - EV-G-016
  external_evidence_needed:
    needed: true
    what: Ingress and gateway routing of /item/management paths
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-017
  title: Probe endpoints are stable, predictable, and orchestration-compatible
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 361
  definition_location: front_matter
  health_aspect: traffic_eligibility
  evaluation_basis_hint: repository_config
  inventory_evidence_refs:
  - EV-G-015
  - EV-G-014
  - EV-G-020
  external_evidence_needed:
    needed: false
    what: none
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
- control_id: GLB-018
  title: Readiness transitions and traffic eligibility are observable
  standard_registry_id: appgateway-glb
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  line: 380
  definition_location: front_matter
  health_aspect: health_observability
  secondary_aspects:
  - readiness
  evaluation_basis_hint: repository_code
  inventory_evidence_refs: []
  external_evidence_needed:
    needed: false
    what: none
  note: No availability-state listener or readiness transition telemetry was found.
  standard_load_status: not_activated
  step2_evaluation: not_evaluated (standard not activated)
```

```yaml
health_probe_controls_summary:
  total: 54
  by_standard:
    master_baseline_not_in_registry: 16
    jvm-runtime: 10
    aks-istio: 9
    mongodb: 1
    confluent-kafka: 3
    storage-blob: 1
    apim: 1
    http-client: 2
    appgateway-glb: 11
  by_aspect:
    readiness: 6
    liveness: 2
    aggregate_health: 7
    startup: 4
    shutdown_drain: 14
    exposure_security: 4
    dependency_health: 8
    traffic_eligibility: 3
    health_observability: 6
  external_evidence_needed_count: 18
  empty_evidence_ref_count: 10
  by_load_status:
    baseline_master: 16
    loaded_full: 18
    loaded_repository_verifiable_only: 9
    not_activated: 11
  load_status_basis: 'standard_resolution in ## Dependency Standards to Load (K8, K22)'
```

### Inbound Path and Security

```yaml
inbound_server_configuration:
  source: source/src/main/resources/application.yml
  servlet_container: embedded Tomcat (spring-boot-starter-web; no server.tomcat.* keys in repository configuration)
  port: 8080
  context_path: /item
  max_http_request_header_size: 32KB
  compression:
    enabled: true
    mime_types: application/json
    min_response_size: 4096
  multipart:
    max_file_size: ${GLOBAL_MAX_FILE_SIZE:100MB}
    max_request_size: ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB}
    image_upload_app_limits: sellingattributes.files 5MB / 50MB defaults
  tomcat_thread_and_connection_keys: absent
  spring_mvc_async_request_timeout: absent
  graphiql_enabled: true
  springdoc_api_docs: /v3/api-docs
  togglz_console:
    path: /togglz-console
    secured: false
    use_management_port: false
  management_base_path: /management (topic G)
  evidence_refs:
  - EV-E-001
  - EV-E-002
  - EV-E-003
  - EV-E-004
  - EV-E-006
  - EV-E-007
```

```yaml
inbound_path_components:
  servlet_filters:
  - id: INP-E-001
    component: JwtTokenFilter
    order: Ordered.HIGHEST_PRECEDENCE
    behavior: 403 for meitem.forbidden.urls; OPTIONS answered 200; token claims extracted for URIs outside meitem.token.validation-exclude; JWKS fetched per validation from the token issuer
    outbound_call: JWKSet.load(URL) per token validation (OD-E-017)
    evidence_refs:
    - EV-E-005
    - EV-E-008
    - EV-E-009
    - EV-E-010
  - id: INP-E-002
    component: MaliciousContentFilter
    order: Ordered.HIGHEST_PRECEDENCE
    behavior: buffers full non-multipart POST/PUT body into a String, logs it, rejects XSS/SQL-pattern matches with 400
    evidence_refs:
    - EV-E-011
  - id: INP-E-003
    component: JwtTogglzTokenFilter (Spring Security chain)
    activation: security.enabled=true and profile not test; default ${SECURITY_ENABLED:false}
    behavior: togglz console OAuth code exchange and cookie handling
    outbound_call: Azure AD token endpoint via primary WebClient (OD-E-016)
    evidence_refs:
    - EV-E-013
    - EV-E-014
    - EV-E-099
  mvc_interceptors:
  - id: INP-E-004
    component: LoggingInterceptor
    registration: InterceptorConfig.addInterceptors for all paths
    evidence_refs:
    - EV-E-012
  aspects:
  - AttributeAuditControllerAspect
  - AuditServiceAspect
  - AuthRoleHeaderValidationAspect
  - ItemAuditLogControllerAspect
  - LatencyPerformanceMonitor
  - ExecutionTimeAdvice
  aspect_notes: ItemAuditLogControllerAspect keeps its own exception-to-status map defaulting to 500 for audit records (EV-E-019).
  exception_handling:
    controller_advice: GlobalExceptionHandler (does not extend ResponseEntityExceptionHandler)
    handler_methods: 49
    catch_all: Exception.class -> 500 (OEG NoRecordFoundException by class name -> 404)
    notable_mappings:
      NullPointerException: 400
      IllegalArgumentException: 400
      IndexOutOfBoundsException: 400
      IncorrectResultSizeDataAccessException: 400
      NoLikeCicDataNotFoundException: 200
      FileValidationException: 417
      AuthRoleHeaderException: 417
      HttpMessageNotReadableException: 400
      MethodArgumentNotValidException: 400
    framework_exceptions_without_specific_handler:
    - HttpRequestMethodNotSupportedException
    - HttpMediaTypeNotSupportedException
    - MissingServletRequestParameterException
    - MaxUploadSizeExceededException
    framework_exception_resolution: resolved by the catch-all Exception handler (500) per Spring MVC ExceptionHandlerExceptionResolver ordering; not runtime-verified (UNC-E-003)
    graphql: GraphQLExceptionHandler extends DataFetcherExceptionResolverAdapter
    evidence_refs:
    - EV-E-015
    - EV-E-016
    - EV-E-017
    - EV-E-018
    - EV-E-020
  security_chain:
    enabled_by_default: false
    when_enabled: permitAll for /** ; authenticated for /togglz-console/** ; oauth2Login
    evidence_refs:
    - EV-E-013
  long_running_inbound_paths:
  - path: POST /v1/bulk-item-upload/{bulkUploadId}
    handling: 202 Accepted; in-process @Async processing (topic D); endpoint documentation text mentions Kafka
    evidence_refs:
    - EV-E-025
    - EV-E-026
  - path: bulk upload v3/v4 (multipart)
    handling: synchronous multipart forward to batch service, blocking without deadline
    evidence_refs:
    - EV-E-027
    - EV-E-028
    - EV-E-061
    - EV-E-062
  - path: DSD distribution bulk upload (multipart)
    handling: inline Excel parse and Blob upload, 201
    evidence_refs:
    - EV-E-033
    - EV-E-034
  - path: image upload and DCAT push (/image)
    handling: inline; DCAT push obtains APIM token and PUTs to DCAT in the request
    evidence_refs:
    - EV-E-023
    - EV-E-035
    - EV-E-086
  async_mvc_return_types:
    CompletableFuture: 0
    DeferredResult: 0
    Mono: 0
    Flux: 0
    Callable: 0
    StreamingResponseBody: 2
```

```yaml
security_configuration_inventory:
  security_enabled_key:
    key: security.enabled
    repository_default: 'false'
    env: SECURITY_ENABLED
    evidence_ref: EV-B-086
  filter_chains:
  - class: SecurityConfig
    active_when: security.enabled=false (repository default) and profile is not test
    rules: csrf disabled; X-XSS-Protection and CSP script-src self headers; no authorizeHttpRequests rules, no login mechanism in this chain
    evidence_ref: EV-B-050
  - class: OAuth2SecurityConfig
    active_when: security.enabled=true and profile is not test
    rules: csrf disabled; /togglz-console/** authenticated; swagger paths, /v3/api-docs/** and /** permitAll; oauth2Login with success URL /togglz-console/index; JwtTogglzTokenFilter added before UsernamePasswordAuthenticationFilter
    evidence_ref: EV-B-045
  web_security_customizer: absent
  method_security: absent (@EnableMethodSecurity/@PreAuthorize/@Secured count 0)
  servlet_filters_and_interceptors:
  - class: JwtTokenFilter
    kind: jakarta.servlet.Filter @Component @Order(HIGHEST_PRECEDENCE)
    config: meitem.token.validation-exclude, meitem.forbidden.urls, item.header.authToken
    evidence_refs:
    - EV-B-111
    - EV-B-112
  - class: MaliciousContentFilter
    kind: jakarta.servlet.Filter @Component @Order(HIGHEST_PRECEDENCE)
    config: regex patterns
    evidence_refs:
    - EV-B-113
  - class: JwtTogglzTokenFilter
    kind: OncePerRequestFilter (conditional on security.enabled=true)
    config: AZURE_CLIENT_*, REDIRECT_URI, azure.token.uri, spring.profiles.active.value/env
    evidence_refs:
    - EV-B-114
  - class: LoggingInterceptor
    kind: HandlerInterceptor registered by InterceptorConfig for all MVC handlers
    config: none
    evidence_refs:
    - EV-B-097
    - EV-B-036
  unauthenticated_paths_at_spring_security_level:
    security_enabled_false: all paths, including /item/management/*, /item/togglz-console, /item/graphiql, /item/v3/api-docs (no authorization rules in SecurityConfig); application-level checks are in JwtTokenFilter with an externally supplied exclusion list
    security_enabled_true: all paths except /togglz-console/** (explicit /** permitAll)
  actuator_exposure:
    base_path: /management
    exposed:
    - health
    - info
    - prometheus
    - metrics
    separate_port: false
    evidence_ref: EV-B-062
  graphiql:
    enabled: true
    evidence_ref: EV-B-068
  api_docs:
    path: /v3/api-docs
    enabled: true
    evidence_ref: EV-B-071
  cors:
    global_configuration: absent
    crossorigin_annotations: 5
    evidence_ref: EV-B-115
  csrf: disabled in both filter chains; togglz.console.validate-c-s-r-f-token false
  oauth2_client_properties:
    file: source/src/main/resources/application-oauth2.properties
    loaded_when: security.enabled=true
    evidence_ref: EV-B-089
```

## State and Consistency

MongoDB (Atlas per approved context) is the declared authoritative store. Production code also writes IBM Db2 (SIMS), which approved context does not declare: ARCH-CONFLICT-001. The Kafka scenario stays KAFKA-SCENARIO-006 because no policy predicate covers IBM Db2.

### MongoDB Scope Bindings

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

### MongoDB Data Access and Consistency

```yaml
mongodb_repositories:
  repository_interfaces_in_repo: 104
  mongo_repository_interfaces: 104
  jpa_or_crud_non_mongo_interfaces: 0
  bound_to_primary_template: 102
  bound_to_secondary_template: 2
  secondary_repositories:
  - SchemaValidationSecondaryRepository
  - ItemTogglzAuditlogSecondaryRepository
  custom_impl_or_template_repositories:
  - repository/mongo/impl/CustomItemOverviewRepositoryImpl.java
  - repository/mongo/GtinStoreRepository.java (MongoTemplate aggregate with $search and maxTime)
  - repository/ingredients/IngredientsMongoServiceImpl.java
  external_repository_types_used_for_writes:
  - TransientDistributionRepository
  - ItemCommunicationEventsRepository
  - EgAttributeSourceInfoRepository
  - EgAttributeSourceInfoRepositoryV3
  - ItemWorkflowRepository
  - CommonItemConsumerUnitRepository
  - ItemRepository (Db2, commonlib)
  document_annotations_in_repo_models: 45
  collections_declared_in_repo_models:
  - additionalnutrienttypes
  - attribute
  - attributeauditlog
  - attributeform
  - attributevaluetype
  - brand
  - common-item-attribute
  - communication_comments
  - cscupccrossref
  - distribution_spreadsheet_file_metadata
  - dsdcaterms
  - imtItemInfo
  - ingredient_attributes_file_metadata
  - item_initiator_audit
  - itemattribute
  - itememailtemplates
  - itemerrors
  - itemimagemetadata
  - itemproductionsmic
  - itemtogglzauditlog
  - itemtype
  - maintain_audit
  - maintain_metadata
  - maintain_nonwatchful
  - maintain_pre_live
  - maintain_watchful
  - meitemserviceconfig
  - notification_history
  - requestrevision
  - reviewcomments
  - revisionreasonsquestions
  - sellingattributes
  - tooltipinfo
  - transientsellingattributes
  - user_preferences
  - vendorrolloutconfig
  - vendorwhitelist
  - workflow_history
  external_model_imports:
    com.albertsons.meitem.core.*_import_lines: 2109
    com.albertsons.meitem.commonlib.*_import_lines: 115
  external_model_note: Core write targets (ItemTransientModel, ItemOverviewModel, CreateItemDistributionModel, TransientDistributionModel, ItemLockModel, SchemaValidations and others) come from the meitem-core jar; their @Document, @Indexed, @Version and @Sharded annotations are not visible (EV-C-030, EV-C-061, EV-C-062).
  jakarta_persistence_id_on_mongo_models: 25 Mongo model or DTO classes import jakarta.persistence.Id; no @Entity annotation exists in production code
  files_injecting_mongotemplate: 66
  raw_getcollection_lines: 87
  aggregate_call_lines: 62
  aggregation_query_resources: 'resources/aggregation.queries/*.txt files are not referenced by production code (scan for aggregation.queries and file names: 0 hits)'
```

```yaml
mongodb_write_site_catalog:
  total_write_call_sites: 420
  distinct_files: 83
  by_receiver_kind:
    repository: 375
    mongoTemplate: 22
    driver_collection: 23
  by_operation:
    save: 259
    updateFirst: 6
    updateMulti: 5
    saveAll: 40
    delete: 3
    deleteAll: 3
    deleteBy*: 71
    findAndReplace: 8
    upsert: 1
    findAndRemove: 1
    updateOne: 1
    deleteMany: 16
    bulkWrite: 1
    findOneAndUpdate: 5
  by_business_area:
    item_create_cic:
      count: 129
      files: 14
    draft_transient_save:
      count: 89
      files: 17
    distribution:
      count: 75
      files: 13
    maintenance:
      count: 27
      files: 9
    gtin_delete_modify:
      count: 21
      files: 1
    reference_master_and_config:
      count: 21
      files: 8
    bulk_upload_and_file_metadata:
      count: 17
      files: 6
    enrichment_gateway:
      count: 13
      files: 2
    audit_comments_notifications_toggles:
      count: 11
      files: 9
    digital_assets_and_images:
      count: 11
      files: 3
    item_lock:
      count: 6
      files: 1
  top_write_targets:
  - target: DistributionRepository
    sites: 99
  - target: ItemTransientRepository
    sites: 34
  - target: CreateItemOverviewRepository
    sites: 34
  - target: MongoCollection
    sites: 23
  - target: MongoTemplate
    sites: 22
  - target: CreateItemDistributionRepository
    sites: 21
  - target: SellingAttributesRepository
    sites: 18
  - target: SaveHierarchyRepository
    sites: 11
  - target: TransientSellingAttributesRepository
    sites: 11
  - target: ComplianceRepository
    sites: 10
  - target: IngredientsRepository
    sites: 7
  - target: HierarchyV2Repository
    sites: 7
  - target: CreateItemComplianceRepository
    sites: 7
  - target: TransientDistributionRepository
    sites: 6
  - target: ItemHierarchyRepository
    sites: 6
  conditional_or_atomic_write_patterns:
    upsert_by_business_key:
    - CommonItemAttributeServiceImpl.createCommonItemAttribute upsert + $setOnInsert by itemId (EV-C-064)
    - ImtServiceImpl UpdateOneModel upsert(true) bulkWrite (EV-C-068, EV-C-069)
    conditional_multi_update:
    - AttributeServiceImpl.updateAttributeStatus updateMulti where status SCHD and effectiveDate <= now (EV-C-074)
    atomic_counter:
    - 'counter collection findOneAndUpdate $inc seq on {name: CIC} (mock CIC, 5 call sites) (EV-C-039, EV-C-080)'
    - bulk upload pipeline updateOne $add/$ifNull (EV-C-065)
    whole_document_replace_without_version_predicate:
    - repository.save on loaded documents (259 save sites)
    - findAndReplace by _id or query (8 sites) (EV-C-063, EV-C-067)
    read_modify_write_without_condition:
    - item lock acquire/release (EV-C-056)
    - stale lock cleanup (EV-C-057)
    - bulk upload error count (EV-C-066)
    - brand update (EV-C-067)
    multi_collection_sequences_without_transaction:
    - 'GTIN delete: 16 deleteMany calls across 14 collections (EV-C-070)'
    - EG pipeline two-collection patch (EV-C-071)
    - transient/corporate cleanup deletes (EV-C-073)
  key_write_evidence:
  - EV-C-033
  - EV-C-034
  - EV-C-038
  - EV-C-039
  - EV-C-040
  - EV-C-042
  - EV-C-043
  - EV-C-045
  - EV-C-046
  - EV-C-047
  - EV-C-056
  - EV-C-057
  - EV-C-063
  - EV-C-064
  - EV-C-065
  - EV-C-066
  - EV-C-067
  - EV-C-068
  - EV-C-069
  - EV-C-070
  - EV-C-071
  - EV-C-072
  - EV-C-073
  - EV-C-074
  - EV-C-083
```

```yaml
transactions:
  transaction_managers:
  - bean: mongoTransactionManager
    type: MongoTransactionManager
    primary: true
    factory: mongoDatabaseFactory bean
    evidence_refs:
    - EV-C-006
  - bean: db2TransactionManager
    type: DataSourceTransactionManager
    primary: false
    datasource: db2DataSource
    evidence_refs:
    - EV-C-020
  template_session_synchronization: ALWAYS on both mongoTemplate and mongoTemplateSecondary (EV-C-004, EV-C-010)
  transactional_annotation_count: 33
  transactional_by_manager:
    default_primary(mongoTransactionManager): 27
    mongoTransactionManager: 2
    db2TransactionManager: 4
  programmatic_transactions:
    ClientSession_withTransaction_TransactionTemplate_hits: 0
  notable_boundaries:
  - method: ItemMongoServiceImpl.saveDraft
    manager: default (@Primary Mongo)
    propagation: REQUIRED
    evidence_refs:
    - EV-C-051
  - method: DistributionServiceImpl.saveDistribution
    manager: default (@Primary Mongo)
    propagation: REQUIRED
    retry: '@Retryable Mongo exceptions'
    evidence_refs:
    - EV-C-053
  - method: CreateItemTransactionService.createDistributions / createItem / saveItemDataV3 / generateCICAndUpdateCollection
    manager: default (@Primary Mongo)
    propagation: REQUIRES_NEW
    evidence_refs:
    - EV-C-044
  - method: CreateItemTransactionV3Service.generateCICAndUpdateCollection, saveItemDataV3
    manager: db2TransactionManager
    propagation: REQUIRES_NEW
    evidence_refs:
    - EV-C-038
    - EV-C-040
  - method: CommonItemServiceV3Impl.updateLiveCollections
    manager: mongoTransactionManager
    propagation: NESTED
    evidence_refs:
    - EV-C-041
  - method: DiscontinuedDivisionService.processDiscontinuedDivisionsForSims
    manager: db2TransactionManager
    propagation: REQUIRES_NEW
    evidence_refs:
    - EV-C-045
  - method: MaintenanceSimsService.updateSimsForMaintenance
    manager: db2TransactionManager
    propagation: NESTED
    evidence_refs:
    - EV-C-046
  - method: MaintenanceHierarchyServiceImpl.getTransientDistributionWithIndependentTransaction
    manager: mongoTransactionManager
    propagation: REQUIRES_NEW
    evidence_refs:
    - EV-C-055
  multi_store_write_methods:
  - flow: V2 item create (CreateItemServiceImpl -> CreateItemTransactionService)
    order:
    - 'Db2: generateAndSaveCIC (external ItemDB2ServiceV2)'
    - 'Db2: createCSC / saveData / saveItemV1'
    - 'Mongo: overview, compliance, hierarchy, CSC-UPC, corporate, itemdistribution, transient cleanup'
    - 'Db2 compensation on failure: deleteInvalidCics'
    - 'Mongo compensation on CicGenerationException: deleteCorporateData'
    atomic_across_stores: false
    evidence_refs:
    - EV-C-042
    - EV-C-043
    - EV-C-044
  - flow: V3 item create (CreateItemTransactionV3Service)
    order:
    - 'Db2 tx REQUIRES_NEW: generateAndSaveCIC'
    - 'Db2 tx REQUIRES_NEW: saveData'
    - 'Mongo NESTED inside Db2 tx: updateLiveCollections'
    - 'Mongo: itemWorkflow and itemdistribution filter writes (toggle SIMS_RESALE_STATUS_SYNC)'
    atomic_across_stores: false
    evidence_refs:
    - EV-C-038
    - EV-C-040
    - EV-C-041
  - flow: Vendor submit national indicator (DistributionServiceImpl.updateNationalIndicator)
    order:
    - 'Mongo read: SMIC master data'
    - Db2 UPDATE MEASMOPT national indicator (exception swallowed)
    atomic_across_stores: false
    evidence_refs:
    - EV-C-047
    - EV-C-034
  - flow: Discontinued divisions (DiscontinuedDivisionService)
    order:
    - Db2 deletes DSD/warehouse rows
    - Db2 STATUS_CORP update in SSITMCDS
    atomic_across_stores: single Db2 transaction
    evidence_refs:
    - EV-C-045
  - flow: Item create proxy (CreateItemProxy.saveItemNew)
    order:
    - Db2 + Mongo create (above)
    - 'Kafka: Optiva publish (toggle MSP_OPTIVA_INTEGRATION)'
    - 'HTTP: legacy SIMS user-id update (toggle ENABLE_AUDIT_INFO_AND_SIMS_UPDATE)'
    atomic_across_stores: false
    evidence_refs:
    - EV-C-091
  kafka_handoff_note: Topic D owns producer/consumer semantics; this topic records only the call order around data writes.
```

```yaml
concurrency_and_consistency:
  optimistic_locking:
    version_fields_in_repo_models: 0
    external_models: not visible (EG-C-001)
    conditional_update_predicates_on_version: 0
  item_lock:
    data_model: embedded sub-document lock {lockedBy, lockDate (UTC ZonedDateTime), authRole} on transientitem (ItemTransientModel) and the item overview collection (ItemOverviewModel); models from meitem-core
    acquire: findById -> in-memory check lock == null -> set lock -> repository.save (full document)
    update_release: findById -> in-memory lockedBy check -> save with new lock or lock = null
    stale_cleanup: '@Scheduled(cron = ${item.lock.cron-expression}) x2; query lock.lockDate < now - item.lock.duration minutes; per-document save with lock = null'
    config:
      item.lock.duration: ${ITEM_LOCK_TIMEOUT}
      item.lock.cron-expression: ${ITEM_LOCK_SCHDLR_CRON}
    dedicated_lock_collection: none
    evidence_refs:
    - EV-C-056
    - EV-C-057
    - EV-C-058
    - EV-C-059
    - EV-C-060
    - EV-C-061
  unique_constraints:
    index_annotations_or_index_calls_in_java: 0
    auto_index_creation_key: absent
    manual_index_script: 'resources/db/indexes.txt: 106 createIndex statements, 0 unique, 2 TTL (expireAfterSeconds), 0 owningRegion; not executed by code'
    liquibase_unique_index: sample cubicValueTest unique index in change2.xml, not included by master.xml
    evidence_refs:
    - EV-C-086
    - EV-C-087
  identity_generation:
    corporate_item_code: 'Db2-derived: max/min CIC in group+category range + 1 (CicGenerationService via external ItemRepository) or external ItemDB2ServiceV2/V4.generateAndSaveCIC; compensation deletes CICs on failure'
    mock_cic: 'Mongo counter collection {name: CIC} findOneAndUpdate $inc seq (toggle ENABLE_MOCK_CIC), 5 call sites'
    document_ids: Mongo-assigned ObjectId by default; client-side new ObjectId() for distribution cards; UUID.randomUUID for attributeId, container ids and some ids; time-based UUID (java-uuid-generator) for blob file names
    brand_codes: brand_sequence / subbrand_sequence constants on BrandDataModel; brand codes computed from last inserted brand in BrandMasterDataServiceImpl
    global_uniqueness_relevance: CIC uniqueness depends on Db2 read-then-insert; counter document is a single global document; no owningRegion-prefixed identity exists
    evidence_refs:
    - EV-C-035
    - EV-C-036
    - EV-C-038
    - EV-C-039
    - EV-C-080
    - EV-C-089
    - EV-C-090
  duplicate_key_handling:
    DuplicateKeyException_or_E11000_hits: 0
  retries:
    mechanism: spring-retry @Retryable(value = {MongoCommandException, UncategorizedMongoDbException}, maxAttempts ${saveDraft.retry.maxAttempts:4}, delay ${saveDraft.retry.delay:50} ms)
    sites:
    - service/ItemServiceImpl.java:350
    - service/distribution/impl/DirectStoreDistributionServiceImpl.java:352
    - service/itemv2/MaintenanceDistributionServiceImpl.java:206
    - service/mongo/impl/DistributionServiceImpl.java:307
    - service/mongo/impl/ItemHierarchyServiceImpl.java:204
    - service/mongo/impl/ItemMongoServiceImpl.java:1727
    - service/mongo/impl/SellingAttributesServiceImpl.java:155
    - service/warehouse/impl/MaintenanceDistributionWareHouseServiceImpl.java:128
    - service/warehouse/impl/WarehouseDistributionServiceImpl.java:165
    co_located_with_transactional:
    - DistributionServiceImpl.saveDistribution
    - DirectStoreDistributionServiceImpl:351-352
    - MaintenanceDistributionServiceImpl:205-206
    - ItemHierarchyServiceImpl:203-204
    - MaintenanceDistributionWareHouseServiceImpl:127-128
    db2_retries: none
    evidence_refs:
    - EV-C-052
    - EV-C-053
    - EV-C-054
  read_semantics:
    read_preference_or_concern_in_code_or_config: 0
    secondary_database_reads: schema validations per request (secondary database name, not secondary replica members)
    read_after_write_patterns: save then findById/findByItemId in the same request on the same primary client (e.g. createItem -> UpdateItemOverview); no causal session
    evidence_refs:
    - EV-C-081
  change_streams:
    collection: attribute
    operations:
    - insert
    - update
    - replace
    full_document: UPDATE_LOOKUP
    resume_token_persistence: none
    executor: Executors.newSingleThreadExecutor
    auto_startup: true
    runs_in_every_instance: true
    evidence_refs:
    - EV-C-075
    - EV-C-076
    - EV-C-074
  gridfs: 0
  ttl_indexes: manual script only (indexes.txt); none created by code
  aggregation_usage: 62 aggregate call lines; Atlas Search $search in 9 lines
  operation_time_limits: maxTime only on GTIN search aggregations (default 3000 ms); no maxTimeMS elsewhere; no Db2 query timeout
```

```yaml
atlas_global_cluster_relevant_fields:
  approved_contract: 'application-context/designs/Atlas-design.md#contract (owningRegion field on every record-scoped document, shard key {owningRegion: 1, <record id>: 1}, w: majority, primary + majority reads, causal sessions for write-then-read)'
  owningRegion_or_region_or_zone_fields_in_repo: 0
  shard_key_annotations: 0
  queries_including_owningRegion: 0
  region_specific_connection_selection: 'absent: one MONGODB_HOST and one MONGODB_URL_PREFIX shared by all Mongo clients; no per-region URI keys'
  write_concern_majority_in_code_or_config: 0
  causal_consistency_sessions: 0
  atlas_search_usage: present (Atlas-specific $search stages)
  record_scoped_candidates_observed:
  - transientitem
  - itemoverview
  - corporate (GenericItemModel)
  - itemdistribution
  - transientdistribution
  - sellingattributes
  - transientsellingattributes
  - compliance collections
  - hierarchy collections
  - itemattribute
  - itemimagemetadata
  - workflow_history
  - notification_history
  - maintain_audit
  - item_initiator_audit
  non_record_scoped_candidates_observed:
  - counter
  - attribute
  - attributeform
  - brand
  - tooltipinfo
  - user_preferences
  - maintain_metadata
  - meitemserviceconfig
  - vendorrolloutconfig
  - vendorwhitelist
  - feature-toggle (secondary)
  - schema validations (secondary)
  classification_basis: collection names from repo @Document annotations and collection constants; record-scoped vs reference classification per Atlas-design Applying the Contract is provisional because most models are external (EG-C-001)
  evidence_refs:
  - EV-C-011
  - EV-C-077
  - EV-C-084
  - EV-C-086
```

### IBM Db2 Usage

```yaml
db2_usage:
  used_by_production_code: true
  used_by_production_code_basis: NamedParameterJdbcTemplate update/batchUpdate/query calls in ItemDB2Repository and db2TransactionManager-annotated create, discontinued-division and maintenance flows
  role_observed: legacy SIMS item system written during item creation (CIC assignment and SIMS item/location/UPC rows) and maintenance; read for CIC range lookups and for item detail/cost when simsdatasource=true; MongoDB holds the application's draft and live item documents
  role_classification: unresolved between transactional system of record for corporate item identity (CIC) and downstream legacy synchronization target (UNC-C-004)
  sql_statement_files:
  - source/src/main/resources/itemv1.query.properties (loaded by ItemDB2Repository)
  - source/src/main/resources/sql/itemdetail.properties (loaded)
  - source/src/main/resources/sql/itemcost.query.properties (loaded)
  - source/src/main/resources/item.query.properties (not loaded by repository code)
  sql_counts_by_file:
    item.query.properties:
      INSERT: 5
      SELECT: 4
    itemv1.query.properties:
      INSERT: 5
      SELECT: 4
      UPDATE: 1
    sql/itemcost.query.properties:
      SELECT: 2
    sql/itemdetail.properties:
      SELECT: 3
  sql_write_tables_by_file:
    item.query.properties:
    - SSITMCDS
    - SSITMDSR
    - SSITMDSW
    - SSITMWDS
    - SSITMXRF
    itemv1.query.properties:
    - MEASMOPT
    - SSITMCDS
    - SSITMDSR
    - SSITMDSW
    - SSITMWDS
    - SSITMXRF
    sql/itemcost.query.properties: []
    sql/itemdetail.properties: []
  statements:
  - file: source/src/main/resources/item.query.properties
    key: insertItem1
    line: 1
    verb: INSERT
    tables:
    - SSITMCDS
  - file: source/src/main/resources/item.query.properties
    key: insertToDSW1
    line: 16
    verb: INSERT
    tables:
    - SSITMDSW
  - file: source/src/main/resources/item.query.properties
    key: insertToDSR1
    line: 19
    verb: INSERT
    tables:
    - SSITMDSR
  - file: source/src/main/resources/item.query.properties
    key: insertItemUpcLevelInfo1
    line: 22
    verb: INSERT
    tables:
    - SSITMXRF
  - file: source/src/main/resources/item.query.properties
    key: insertItemLocationLevelQuery1
    line: 25
    verb: INSERT
    tables:
    - SSITMWDS
  - file: source/src/main/resources/item.query.properties
    key: getMinCicQuery1
    line: 31
    verb: SELECT
    tables:
    - SSITMCDS
    - SSITMCHG
  - file: source/src/main/resources/item.query.properties
    key: getCicsBetweenRangeQuery1
    line: 41
    verb: SELECT
    tables:
    - SSITMCDS
  - file: source/src/main/resources/item.query.properties
    key: getRetailSectionQuery
    line: 45
    verb: SELECT
    tables:
    - MEPRDCLF
  - file: source/src/main/resources/item.query.properties
    key: getItemListOnfilter
    line: 49
    verb: SELECT
    tables:
    - APVMAS
    - MEPRDCLF
    - SSITMCDS
    - SSITMROG
    - SSITMURX
    - SSITMVPL
    - SSITMWDS
    - SSITMXRF
  - file: source/src/main/resources/itemv1.query.properties
    key: insertItemV1
    line: 1
    verb: INSERT
    tables:
    - SSITMCDS
  - file: source/src/main/resources/itemv1.query.properties
    key: insertToDSWV1
    line: 16
    verb: INSERT
    tables:
    - SSITMDSW
  - file: source/src/main/resources/itemv1.query.properties
    key: insertToDSRV1
    line: 19
    verb: INSERT
    tables:
    - SSITMDSR
  - file: source/src/main/resources/itemv1.query.properties
    key: insertItemUpcLevelInfoV1
    line: 22
    verb: INSERT
    tables:
    - SSITMXRF
  - file: source/src/main/resources/itemv1.query.properties
    key: insertItemLocationLevelQueryV1
    line: 25
    verb: INSERT
    tables:
    - SSITMWDS
  - file: source/src/main/resources/itemv1.query.properties
    key: getMinCicQueryV1
    line: 31
    verb: SELECT
    tables:
    - SSITMCDS
    - SSITMCHG
  - file: source/src/main/resources/itemv1.query.properties
    key: getCicsBetweenRangeQueryV1
    line: 40
    verb: SELECT
    tables:
    - SSITMCDS
  - file: source/src/main/resources/itemv1.query.properties
    key: getRetailSectionQueryV1
    line: 44
    verb: SELECT
    tables:
    - MEPRDCLF
  - file: source/src/main/resources/itemv1.query.properties
    key: getItemListOnfilterV1
    line: 48
    verb: SELECT
    tables:
    - APVMAS
    - MEPRDCLF
    - SSITMCDS
    - SSITMROG
    - SSITMURX
    - SSITMVPL
    - SSITMWDS
    - SSITMXRF
  - file: source/src/main/resources/itemv1.query.properties
    key: nationalIndUpdateQuery
    line: 107
    verb: UPDATE
    tables:
    - MEASMOPT
  - file: source/src/main/resources/sql/itemcost.query.properties
    key: itemDetailCostQueryForDSDSWithYandPromo
    line: 1
    verb: SELECT
    tables:
    - DSDCADSC
    - DSPENDCC
    - ssitmvcc
  - file: source/src/main/resources/sql/itemcost.query.properties
    key: itemDetailCostQueryForDSDSWithNotYandPromo
    line: 34
    verb: SELECT
    tables:
    - ssitmwds
    - sspenvcc
  - file: source/src/main/resources/sql/itemdetail.properties
    key: itemDetailQuery
    line: 1
    verb: SELECT
    tables:
    - APVMAS
    - CODSTTAB
    - DSDCADSC
    - DSDCASTR
    - DSDPAUTH
    - MEPRDCLF
    - SMBRNDCD
    - SSITMCDS
    - SSITMDSR
    - SSITMDSW
    - SSITMPOS
    - SSITMROG
  - file: source/src/main/resources/sql/itemdetail.properties
    key: itemDetailJurisdictionQuery
    line: 713
    verb: SELECT
    tables:
    - PSJURITM
  - file: source/src/main/resources/sql/itemdetail.properties
    key: itemDetailTareJurisdictionQuery
    line: 736
    verb: SELECT
    tables:
    - psjurtar
    - ssitmxrf
  repository_java_write_call_sites:
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:170 update insertItemV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:171 update insertToDSWV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:172 update insertToDSRV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:179 batchUpdate insertItemUpcLevelInfoV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:185 batchUpdate insertItemLocationLevelQueryV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:532 update nationalIndUpdateQuery
  external_write_entry_points_called:
  - ItemDB2ServiceV2.saveItemV1/generateAndSaveCIC/createCSC/deleteInvalidCics
  - ItemDB2ServiceV3.saveData/getSaveItemQuery and related query builders
  - ItemDB2ServiceV4.saveItemV1/generateAndSaveCIC/saveData/createCSC/deleteInvalidCics/updateAuthEndDate/deleteDiscontinuedDivisionDsdData/deleteDiscontinuedDivisionWhData/updateStatusCorpInSSITMCDS/updateSSITMCDSForItemInternalMaintenace
  - MaintenanceService.updateSimsForMaintenance
  read_paths:
  - CIC range queries (getMinCic, getCicsBetweenRange)
  - item detail and cost queries (ItemDB2ServiceImpl.getItemDetail when simsdatasource=true)
  - item list on filter
  - jurisdiction queries
  timeouts:
    setQueryTimeout_or_QueryHints: 0
    spring_jdbc_template_query_timeout_key: absent
  retries: none on Db2 paths
  read_source_switch: simsdatasource (${ITEM_DATA_SOURCE}) selects Mongo aggregation vs Db2 for getItemDetail
  evidence_refs:
  - EV-C-032
  - EV-C-033
  - EV-C-034
  - EV-C-035
  - EV-C-036
  - EV-C-037
  - EV-C-038
  - EV-C-040
  - EV-C-045
  - EV-C-046
  - EV-C-047
  - EV-C-048
  - EV-C-049
  - EV-C-050
  - EV-C-093
  - EV-C-094
```

### Architecture Conflict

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

### Kafka Scenario Inputs

```yaml
kafka_scenario_inputs:
  confluent_kafka:
    used_by_production_code: true
    interaction_types:
    - produce
    latent_interaction_types:
    - consume (conditional bean, not created with repository configuration)
    - produce to bulk topic (no production caller)
    evidence:
    - EV-D-013
    - EV-D-015
    - EV-D-016
    - EV-D-018
    - EV-D-019
    - EV-D-020
    - EV-D-021
    - EV-D-022
  application_database:
    used_by_production_code: true
    evidence_basis:
    - MongoDB repositories, MongoTemplate and driver writes (topic C)
    - IBM Db2 JDBC writes and reads (topic C)
    - MongoTemplate.updateFirst on transientitem in a processing path (topic D)
    evidence:
    - EV-C-003
    - EV-C-033
    - EV-C-056
    - EV-D-041
    - EV-D-037
  azure_sql:
    used_by_production_code: false
    role: not_applicable
    evidence: []
    evidence_basis:
    - 'os.walk scan for mssql, sqlserver and microsoft.sqlserver tokens in main Java, main resources and build.gradle: 0 hits (topic C)'
    - approved scope marks azure-sql out_of_scope and not_expected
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
    evidence_basis:
    - 'scan for azure-cosmos, com.azure.cosmos, cosmos.azure.com, 10255 and mongocluster tokens: 0 hits (topic C)'
  other_databases:
  - dependency: ibm-db2
    used_by_production_code: true
    observed_role: writes SIMS item records and allocates CIC values
    role_classification: unknown
    declared_in_approved_context: false
    evidence:
    - EV-C-033
    - EV-C-034
    - EV-C-035
    - EV-C-037
    - EV-C-043
    - EV-C-045
    - EV-C-047
    - EV-D-059
    architecture_conflict_ref: ARCH-CONFLICT-001
    uncertainty_ref: UNC-C-004
  mongodb_atlas:
    used_by_production_code: true
    provider_evidence:
    - 'approved_application_context: dependency_variants.mongodb source atlas replica_set, target atlas global_cluster (EV-A-023)'
    - 'repository indicator: Atlas Search $search stages (EV-C-077)'
    - 'repository URI scheme and host: unresolved environment placeholders (EV-C-011)'
    source_deployment_model: replica_set
    target_deployment_model: global_cluster
    contract_policy: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
    contract_validation: consistent
    contract_validation_basis: tools/validate_atlas_kafka_scenario.py exit 0, resolution_status consistent, unresolved_inputs [], approval_authenticity_verified false, deployed_topology_verified false, production_integration_verified false
    scope_binding_refs:
    - MDB-INT-001
    - MDB-INT-002
    - MDB-INT-003
  processing_model:
    value: stateless_producer
    explanation: The only active Kafka interaction is request-driven production after item creation; the application keeps no Kafka-backed state and has no active consumer. Authoritative state lives in MongoDB (not in Kafka). Dormant consumer code, if activated by deployment configuration, would add an external_side_effect_processor role (workflow POST and self create item POST per record), which would make the model mixed.
    evidence:
    - EV-D-019
    - EV-D-022
    - EV-D-033
    - EV-D-037
    - EV-D-038
  regional_processing_model:
    value: multi_active
    evidence_status: approved_context
    approved_context_values:
      source: single_active
      target: multi_active
    repository_observation: No region-aware configuration, region property, active-role flag or conditional gating on the producer path; the producer configuration is active in every non-test profile. os.walk region token scan of main code finds only GDSN DTO field names.
    evidence:
    - EV-D-013
    - EV-D-011
    - EV-D-006
    - EV-A-020
    - EV-A-026
  external_side_effects:
    value: unknown
    explanation: Mutating outbound HTTP calls (email delivery, workflow, legacy CIC and SIMS, DCAT, meitem-api, batch uploads) and the Optiva Kafka publish occur in request and async paths without an idempotency key or operation identifier; whether each remote service treats repeats idempotently is not determinable from this repository (EG-D-007). See external_side_effects_catalog.
    evidence:
    - EV-D-048
    - EV-D-049
    - EV-D-050
    - EV-D-054
    - EV-D-059
    - EV-D-019
  kafka_backed_state:
    value: none
    evidence:
    - EV-D-015
    - EV-D-016
    basis: No Kafka Streams, state store, compacted-topic read-back or table materialization; no kafka-streams dependency declared; no consumer active.
  kafka_cluster_model:
    value: independent_regional_clusters
    evidence_status: approved_application_context
    context_paths:
    - architecture_context.kafka_operating_model.source.cluster_model
    - architecture_context.kafka_operating_model.target.cluster_model
    repository_cluster_selection_evidence: one bootstrap value per deployment from BOOTSTRAP_SERVER (both meitem.kafka.bootstrap.server and spring.kafka.bootstrap-servers); no client-side cluster selection or multi-cluster routing code
    evidence:
    - EV-D-006
    - EV-D-011
    - EV-D-014
```

```yaml
cosmos_mongodb_variant_resolution_status: not_applicable
cosmos_mongodb_variant_resolution_basis: native_mongodb (Atlas) per approved context; no Cosmos hostnames, ports or SDK observed (topic C scan); Cosmos DB for MongoDB production use is not confirmed, so the cosmos_mongodb_variant_resolution object is not emitted
cosmos_mongodb_variant_policy: grounding/governance/cosmos-mongodb-variant-policy.yml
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

### Atlas Global Cluster and Kafka Scenario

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

### Scenario Policy Inputs

```yaml
scenario_policies:
  kafka_operating_scenario_policy:
    path: grounding/governance/kafka-operating-scenario-policy.yml
    policy_id: KAFKA-OPERATING-SCENARIO
    policy_version: 3.4.0
    schema_version: 3.4.0
    lifecycle_status: active
    rules:
    - rule_id: KAFKA-SCENARIO-001
      precedence: 1
      summary: when_any authoritative_state.dependency azure-sql or processing-chain authoritative state contains azure-sql -> active_standby, single_active, independent regional clusters; repository inference inferred with confirmation required
      evidence: EV-A-145
    - rule_id: KAFKA-SCENARIO-002
      precedence: 2
      summary: when_all authoritative cosmosdb, api mongodb, throughput ru (variant resolved), no authoritative azure-sql -> independent_regional_active_active; consistent when multi-region writes confirmed by approved context, conditionally_inferred when repository indicates intent
      evidence: EV-A-146
    - rule_id: KAFKA-SCENARIO-003
      precedence: 4
      summary: when_all Kafka used by production code, no application database used by production code, no processing-chain authoritative database -> database_independent_kafka; processing/regional/side-effect/state classified separately
      evidence: EV-A-147
    - rule_id: KAFKA-SCENARIO-004
      precedence: 3
      summary: when_all authoritative dse-cassandra with dse-cassandra and confluent-kafka target active_active -> independent_regional_active_active with topic mirroring; consistent
      evidence: EV-A-148
    - rule_id: KAFKA-SCENARIO-005
      precedence: 6
      summary: otherwise -> unresolved, not_assessed, confirmation required (missing, conflicting, unsupported, or insufficient evidence)
      evidence: EV-A-149
    - rule_id: KAFKA-SCENARIO-006
      precedence: 5
      summary: when_all authoritative mongodb, mongodb target provider atlas and deployment_model global_cluster, mongodb and confluent-kafka target active_active, no authoritative azure-sql; Atlas contract validation consistent required -> independent_regional_active_active, multi_active, independent clusters, topic mirroring; consistent; repository-only inference not allowed
      evidence: EV-A-150
    evaluation_order: by precedence with otherwise (005) last
    context_validation_rules_evidence: EV-A-144
    quality_rules_evidence: EV-A-151
    conflict_behavior:
      selected_scenario: unresolved
      common_controls_status: evaluate_when_evidence_available
      scenario_controls_status: not_assessed
      emit_code_finding: false
      create_follow_up: architecture_governance_review
      evidence: EV-A-152
    evidence:
    - EV-A-141
    - EV-A-153
  rule_006_predicates_against_context:
  - predicate: authoritative_state.dependency
    expected: mongodb
    observed: mongodb
    result: satisfied
  - predicate: dependency_variants.mongodb.target.provider
    expected: atlas
    observed: atlas
    result: satisfied
  - predicate: dependency_variants.mongodb.target.deployment_model
    expected: global_cluster
    observed: global_cluster
    result: satisfied
  - predicate: shared_service_operating_models.services.mongodb.target.operating_model
    expected: active_active
    observed: active_active
    result: satisfied
  - predicate: shared_service_operating_models.services.confluent-kafka.target.operating_model
    expected: active_active
    observed: active_active
    result: satisfied
  - predicate: authoritative_azure-sql_present
    expected: false
    observed: context authoritative_state.dependency is mongodb; repository Azure SQL signals absent (registry scan); IBM Db2 is written by production code (topic C) but is not Azure SQL and no policy predicate names Db2 (see ARCH-CONFLICT-001)
    result: satisfied
  atlas_kafka_policy:
    path: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
    policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
    policy_version: 1.0.0
    kafka_rule_id: KAFKA-SCENARIO-006
    required_target_predicates_evidence: EV-A-156
    required_contract_fields:
    - approval_reference
    - zones
    - collection_shard_keys_reference
    - global_uniqueness_reference
    - write_concern_reference
    - read_semantics_reference
    - read_your_writes_reference
    - election_and_partition_reference
    - operation_identity_reference
    - event_identity_reference
    - deduplication_reference
    - database_kafka_completion_reference
    zone_required_fields:
    - zone_id
    - highest_priority_region
    - electable_regions
    - data_ownership_reference
    minimum_zones: 2
    required_mirroring_fields:
    - topic_ownership_reference
    - replication_direction_reference
    - loop_prevention_reference
    - offset_recovery_reference
    output_contract:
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
      consistent:
        kafka_rule_id: KAFKA-SCENARIO-006
        scenario: independent_regional_active_active
        architecture_confirmation_required: false
      incomplete_or_conflicting:
        scenario: unresolved
        scenario_controls_status: not_assessed
        route_to: architecture_governance_review
      repository_only_inference_allowed: false
      deployed_topology_verified: false
    assessment_control_sets:
      common_mongodb_controls:
      - MONGO-001
      - MONGO-002
      - MONGO-003
      - MONGO-004
      - MONGO-005
      - MONGO-006
      - MONGO-008
      - MONGO-009
      - MONGO-010
      - MONGO-011
      - MONGO-013
      - MONGO-014
      - MONGO-015
      - MONGO-021
      common_kafka_controls:
      - KAFKA-001
      - KAFKA-002
      - KAFKA-003
      - KAFKA-004
      - KAFKA-005
      - KAFKA-006
      - KAFKA-007
      - KAFKA-008
      - KAFKA-009
      - KAFKA-010
      - KAFKA-011
      - KAFKA-012
      active_active_controls:
      - KAFKA-AA-001
      - KAFKA-AA-002
      - KAFKA-AA-003
      - KAFKA-AA-004
      - KAFKA-AA-006
      joint_controls:
      - KAFKA-ATLAS-001
      - KAFKA-ATLAS-002
      - KAFKA-ATLAS-003
      not_applicable:
      - MONGO-012
      - KAFKA-AA-005
    evidence:
    - EV-A-154
    - EV-A-155
    - EV-A-157
    - EV-A-158
    - EV-A-160
    - EV-A-161
    - EV-A-162
  shared_service_operating_model_policy:
    path: grounding/governance/shared-service-operating-model-policy.yml
    policy_id: SHARED-SERVICE-OPERATING-MODEL
    schema_version: 1.3.0
    assessment_state: target
    atlas_kafka_active_active_pairing: mongodb and confluent-kafka active_active; atlas global_cluster; independent_regional_active_active; multi_active; single_primary_per_shard true
    kafka_active_active_requirements: topic_mirroring_required and offset_failover_strategy_required for independent regional clusters
    context_operating_models:
      mongodb: source active_standby, target active_active
      confluent-kafka: source active_standby, target active_active
    evidence:
    - EV-A-186
    - EV-A-187
    - EV-A-188
    - EV-A-189
    - EV-A-027
```

```yaml
atlas_validator_run:
  tool: tools/validate_atlas_kafka_scenario.py
  cli: positional context path plus optional --workspace (no other modes)
  command: py -3.14 -B tools/validate_atlas_kafka_scenario.py application-context/application-architecture-context.yml --workspace <workspace root>
  working_directory: <workspace root>
  exit_code: 0
  stderr: empty
  result:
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
  evidence: EV-A-195
  other_modes: none documented; tools/test_validate_atlas_kafka_scenario.py is a unit-test module and was not run
external_configuration_validator_run:
  tool: tools/validate_external_configuration_sources.py
  command: py -3.14 -B tools/validate_external_configuration_sources.py --workspace <workspace root>
  exit_code: 0
  result:
    policy_id: EXTERNAL-CONFIG-RESOLUTION
    policy_version: 1.1.0
    status: validated
    sources: []
  interpretation: 'status validated is vacuous: external_configuration_sources is [] and validate_context reports validated when no record is non-authoritative'
  evidence:
  - EV-A-196
  - EV-A-197
  - EV-A-004
```

```yaml
design_contracts:
  atlas_design:
    file: application-context/designs/Atlas-design.md
    decision_id: ADR-ATLAS-001
    status: approved
    version: 2.1.0
    approved_by: Architecture, database, and application owners
    approved_at: '2026-11-04'
    contract_anchor:
      anchor: '#contract'
      heading: '## Contract'
      present: true
      evidence: EV-A-057
    contract_rows:
      Zone ownership: EV-A-058
      Ownership assignment: EV-A-059
      Zones: EV-A-060
      Shard keys: EV-A-061
      Unsharded collections: EV-A-062
      Uniqueness: EV-A-063
      Cross-zone lookups: EV-A-064
      Write durability: EV-A-065
      Read consistency: EV-A-066
      Read-your-writes: EV-A-067
      Election and partition: EV-A-068
      Readiness: EV-A-069
      Recovery: EV-A-070
    applying_the_contract: EV-A-071
    front_matter: EV-A-056
  kafka_design:
    file: application-context/designs/Kafka-design.md
    decision_id: ADR-KAFKA-001
    status: approved
    version: 2.1.0
    approved_by: Kafka platform and application owners
    approved_at: '2026-11-04'
    contract_anchor:
      anchor: '#contract'
      heading: '## Contract'
      present: true
      evidence: EV-A-073
    contract_rows:
      Clusters: EV-A-074
      Topic ownership: EV-A-075
      Replication: EV-A-076
      Consumers: EV-A-077
      Event identity: EV-A-078
      Loop prevention: EV-A-079
      Ordering: EV-A-080
      Producer completion: EV-A-081
      Offset recovery: EV-A-082
      Promotion and failback: EV-A-083
    applying_the_contract: EV-A-084
    front_matter: EV-A-072
  processing_design:
    file: application-context/designs/Processing-design.md
    decision_id: ADR-PROCESSING-001
    status: approved
    version: 2.1.0
    approved_by: Product, application, and database owners
    approved_at: '2026-11-04'
    contract_anchor:
      anchor: '#contract'
      heading: '## Contract'
      present: true
      evidence: EV-A-086
    contract_rows:
      Scope: EV-A-087
      Operation identity: EV-A-088
      Event identity: EV-A-089
      Deduplication: EV-A-090
      Atomic state change: EV-A-091
      Concurrent attempts: EV-A-092
      Offset completion: EV-A-093
      Business skips: EV-A-094
      Ambiguous outcome: EV-A-095
      Poison events: EV-A-096
      Replay: EV-A-097
      Additional effects: EV-A-098
    applying_the_contract: EV-A-099
    front_matter: EV-A-085
contract_subject_map:
  zones:
    design: application-context/designs/Atlas-design.md
    subject: Zones
    line: 21
    evidence: EV-A-060
  zone_ownership:
    design: application-context/designs/Atlas-design.md
    subject: Zone ownership
    line: 19
    evidence: EV-A-058
  shard_keys:
    design: application-context/designs/Atlas-design.md
    subject: Shard keys
    line: 22
    evidence: EV-A-061
  uniqueness:
    design: application-context/designs/Atlas-design.md
    subject: Uniqueness
    line: 24
    evidence: EV-A-063
  write_concern:
    design: application-context/designs/Atlas-design.md
    subject: Write durability
    line: 26
    evidence: EV-A-065
  read_semantics:
    design: application-context/designs/Atlas-design.md
    subject: Read consistency
    line: 27
    evidence: EV-A-066
  read_your_writes:
    design: application-context/designs/Atlas-design.md
    subject: Read-your-writes
    line: 28
    evidence: EV-A-067
  election_and_partition:
    design: application-context/designs/Atlas-design.md
    subject: Election and partition
    line: 29
    evidence: EV-A-068
  readiness:
    design: application-context/designs/Atlas-design.md
    subject: Readiness
    line: 30
    evidence: EV-A-069
  recovery:
    design: application-context/designs/Atlas-design.md
    subject: Recovery
    line: 31
    evidence: EV-A-070
  operation_identity:
    design: application-context/designs/Processing-design.md
    subject: Operation identity
    line: 20
    evidence: EV-A-088
  event_identity:
    design: application-context/designs/Kafka-design.md
    subject: Event identity
    line: 23
    evidence: EV-A-078
  event_identity_processing:
    design: application-context/designs/Processing-design.md
    subject: Event identity
    line: 21
    evidence: EV-A-089
  deduplication:
    design: application-context/designs/Processing-design.md
    subject: Deduplication
    line: 22
    evidence: EV-A-090
  db_kafka_completion:
    design: application-context/designs/Processing-design.md
    subject: Offset completion
    line: 25
    evidence: EV-A-093
  atomic_state_change:
    design: application-context/designs/Processing-design.md
    subject: Atomic state change
    line: 23
    evidence: EV-A-091
  ambiguous_outcome:
    design: application-context/designs/Processing-design.md
    subject: Ambiguous outcome
    line: 27
    evidence: EV-A-095
  topic_ownership:
    design: application-context/designs/Kafka-design.md
    subject: Topic ownership
    line: 20
    evidence: EV-A-075
  replication_direction:
    design: application-context/designs/Kafka-design.md
    subject: Replication
    line: 21
    evidence: EV-A-076
  loop_prevention:
    design: application-context/designs/Kafka-design.md
    subject: Loop prevention
    line: 24
    evidence: EV-A-079
  offset_recovery:
    design: application-context/designs/Kafka-design.md
    subject: Offset recovery
    line: 27
    evidence: EV-A-082
  producer_completion:
    design: application-context/designs/Kafka-design.md
    subject: Producer completion
    line: 26
    evidence: EV-A-081
  promotion_and_failback:
    design: application-context/designs/Kafka-design.md
    subject: Promotion and failback
    line: 28
    evidence: EV-A-083
context_reference_targets:
  atlas_target_references_to_Atlas-design:
  - approval_reference
  - zones[].data_ownership_reference
  - collection_shard_keys_reference
  - global_uniqueness_reference
  - write_concern_reference
  - read_semantics_reference
  - read_your_writes_reference
  - election_and_partition_reference
  atlas_target_references_to_Processing-design:
  - operation_identity_reference
  - event_identity_reference
  - deduplication_reference
  - database_kafka_completion_reference
  kafka_mirroring_references_to_Kafka-design:
  - topic_ownership_reference
  - replication_direction_reference
  - loop_prevention_reference
  - offset_recovery_reference
  anchor_resolution: 'each referenced design file contains a ''## Contract'' heading (GitHub-style slug #contract)'
  evidence:
  - EV-A-025
  - EV-A-029
  - EV-A-057
  - EV-A-073
  - EV-A-086
```

```yaml
relational_store_policy_text:
  statements:
  - source: grounding/governance/kafka-operating-scenario-policy.yml
    rule: KAFKA-SCENARIO-001
    text_summary: Azure SQL authoritative business state selects active_standby
    names_store: azure-sql
    evidence: EV-A-145
  - source: grounding/governance/kafka-operating-scenario-policy.yml
    rule: KAFKA-SCENARIO-006
    text_summary: 'predicate authoritative_azure-sql_present: false'
    names_store: azure-sql
    evidence: EV-A-150
  - source: grounding/governance/kafka-operating-scenario-policy.yml
    rule: KAFKA-SCENARIO-003
    text_summary: application_database_used_by_production_code (any application database) is a Rule 003 predicate only
    names_store: any application database
    evidence: EV-A-147
  - source: grounding/governance/kafka-operating-scenario-policy.yml
    rule: quality_rules
    text_summary: Azure SQL authoritative-state presence takes precedence over Cosmos DB
    names_store: azure-sql
    evidence: EV-A-151
  - source: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
    rule: context_contract.rules
    text_summary: An authoritative Azure SQL processing-chain dependency takes precedence; incompatible Atlas declarations route to architecture review
    names_store: azure-sql
    evidence: EV-A-159
  - source: prompts/01-create-inventory-hve-task-researcher.prompt.md
    rule: Atlas Global Cluster active-active (Rule 006) paragraph
    text_summary: keep SQL authoritative-state precedence (generic wording 'SQL')
    names_store: SQL (unqualified)
    evidence: EV-A-185
  - source: prompts/01-create-inventory-hve-task-researcher.prompt.md
    rule: kafka_scenario_inputs template
    text_summary: 'other_databases: [] slot for databases outside azure_sql / cosmos_db / mongodb_atlas'
    names_store: other databases
    evidence: EV-A-184
  observed_text_position: No policy names IBM Db2 or a generic non-Azure-SQL relational store. Precedence statements in both policies name Azure SQL. The governing prompt says 'SQL' without qualification in the Rule 006 paragraph and provides an other_databases slot.
  repository_relational_signals:
    db2_driver: EV-A-204
    db2_datasource_config: EV-A-220
    db2_datasource_bean: EV-A-223
    data_jpa_starter: EV-A-200
    h2_runtime_only: EV-A-211
    role: written by production code (SIMS INSERT and UPDATE statements, CIC allocation); role_classification unknown (UNC-C-004); recorded in ARCH-CONFLICT-001
    role_evidence:
    - EV-C-033
    - EV-C-034
    - EV-C-035
```

```yaml
approved_kafka_context_D:
  source_path: application-context/application-architecture-context.yml
  context_version: 1.0.0
  lifecycle_status: approved
  kafka_operating_model:
    source:
      scenario: active_standby
      regional_processing_model: single_active
      cluster_model: independent_regional_clusters, stretched_cluster false
    target:
      scenario: independent_regional_active_active
      regional_processing_model: multi_active
      cluster_model: independent_regional_clusters, stretched_cluster false
    expected_scenario_rule_id: KAFKA-SCENARIO-006
  mirroring_contract_reference: application-context/designs/Kafka-design.md#contract (ADR-KAFKA-001 v2.1.0 approved)
  processing_contract_reference: application-context/designs/Processing-design.md#contract (ADR-PROCESSING-001 v2.1.0 approved)
  context_external_side_effects:
    present: unknown
    types: []
  atlas_kafka_validator_result:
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
    unresolved_inputs: []
    deployed_topology_verified: false
    approval_authenticity_verified: false
    production_integration_verified: false
  repository_dependency_consistency: 'Repository production code uses MongoDB (topic C: MDB-INT-001..003) and produces to Kafka; no Azure SQL authoritative state observed. No dependency-level conflict with the approved Atlas plus Kafka pairing is observed by topic D.'
```

### Atlas-Kafka Joint Repository Facts

```yaml
atlas_kafka_joint_facts_D:
- contract_item: operation_identity
  contract_source: Processing-design.md#contract
  repository_status: not_observed
  observation: No operation identifier is generated or propagated on the publish path or the dormant consumer path; the Optiva payload holds itemId and ingredientId only.
  evidence:
  - EV-D-021
  - EV-D-036
- contract_item: event_identity
  contract_source: Kafka-design.md#contract, Processing-design.md#contract
  repository_status: not_observed
  observation: No eventId or originRegion header (0 occurrences of eventId, originRegion, RecordHeader, KafkaHeaders, ProducerRecord in main code); send(topic, value) adds no headers.
  evidence:
  - EV-D-019
- contract_item: deduplication
  contract_source: Processing-design.md#contract
  repository_status: not_observed
  observation: No processing_receipt collection or receipt lookup (0 occurrences of processing_receipt, processingReceipt, owningRegion). The dormant consumer processes each record without a receipt check.
  evidence:
  - EV-D-036
  - EV-D-037
- contract_item: database_kafka_completion
  contract_source: Processing-design.md#contract
  repository_status: observed_for_producer; not_applicable_to_active_consumers
  observation: Publish happens after item-creation writes complete, outside any caller transaction, on an @Async thread, fire-and-forget, with no outbox and no retry; publish failure is logged only. No active consumer offsets exist. Dormant consumer acknowledges every batch in finally regardless of item outcome.
  evidence:
  - EV-D-019
  - EV-D-020
  - EV-D-022
  - EV-D-035
- contract_item: additional_effects_scope
  contract_source: Processing-design.md#contract (Additional effects row)
  repository_status: observed
  observation: The approved Processing design states that outbound events and calls that mutate other services are additional effects needing a separately approved completion design; the Optiva publish and the mutating HTTP calls in external_side_effects_catalog fall in this category. No such additional-effects design is referenced in the application context.
  evidence:
  - EV-D-019
  - EV-D-048
  - EV-D-059
- contract_item: topic_ownership
  contract_source: Kafka-design.md#contract
  repository_status: configuration_binding_only
  observation: Producer writes to one topic name per deployment from MEITEM_OPTIVA_TOPIC_NAME (no default, no region suffix logic in code). Deployed per-region values are external evidence.
  evidence:
  - EV-D-007
  - EV-D-018
- contract_item: replication_direction
  contract_source: Kafka-design.md#contract
  repository_status: not_applicable_to_repository
  observation: Cluster links and mirror topics are external; no repository code addresses replication.
  evidence: []
- contract_item: loop_prevention
  contract_source: Kafka-design.md#contract
  repository_status: not_applicable_to_active_code
  observation: 'No active consumer, so no received event is republished. Dormant path note: a consumed bulk record would reach the create item endpoint over HTTP, which can publish a new Optiva message without a causationId header (different topic).'
  evidence:
  - EV-D-038
  - EV-D-022
- contract_item: offset_recovery
  contract_source: Kafka-design.md#contract
  repository_status: not_applicable_to_active_code
  observation: No active consumer group. Dormant consumer uses auto.offset.reset earliest, manual acknowledgment and a property-bound group id.
  evidence:
  - EV-D-030
  - EV-D-031
- contract_item: ordering_and_key
  contract_source: Kafka-design.md#contract (Ordering row)
  repository_status: observed
  observation: Optiva records are sent with a null key; the dormant bulk producer keys by itemId.
  evidence:
  - EV-D-019
  - EV-D-027
- contract_item: producer_completion
  contract_source: Kafka-design.md#contract (Producer completion row)
  repository_status: observed
  observation: acks and enable.idempotence are not set explicitly (library defaults all and true); the send result is observed only by a logging callback and not returned to the caller.
  evidence:
  - EV-D-015
  - EV-D-019
- contract_item: consumer_topic_binding
  contract_source: Kafka-design.md#contract (Consumers row)
  repository_status: not_applicable_to_active_code
  observation: Dormant listener topic setting names a single topic.
  evidence:
  - EV-D-034
```

### External Side Effects (Repository-Observed)

Repository-observed side effects (evidence scope repository_observed). The approved context value `external_side_effects.present: unknown` is not overwritten.

```yaml
external_side_effects_catalog:
- id: SE-D-01
  target: Kafka Optiva topic (meitem.kafka.producer.optiva.topic)
  type: event_publication
  operation: produce
  classification: mutating
  client_call_site: KafkaPublishService.sendMessage
  callers:
  - service/ingredients/impl/OptivaIntegrationServiceImpl.java:65 (from service/mongo/CreateItemProxy.java:178)
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none (producer library retries only)
  execution_mode: '@Async, fire-and-forget'
  response_handling: callback logs only
  evidence:
  - EV-D-019
  - EV-D-021
  - EV-D-022
- id: SE-D-02
  target: Partner Pod email service (meitem.partnerpod.baseUrl + /email)
  type: email_delivery
  operation: POST
  classification: mutating
  client_call_site: NotifyItemActionsServiceImpl.invokePartnerPodEmailService
  callers:
  - service/NotifyItemActionsServiceImpl.java:137 (sendEmailBasedOnTemplate) <- controller/item/EmailItemActionsController.java:26 (sendEmailForItemActions)
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: synchronous in request thread, blocking
  response_handling: body read as String; errors propagate
  evidence:
  - EV-D-048
  - EV-D-075
- id: SE-D-03
  target: Batch service single email trigger (meitem.batch.baseurl + /batch/triggersingleemail)
  type: email_delivery
  operation: POST
  classification: mutating
  client_call_site: ItemEventServiceImpl.sendEmailForSingleItem
  callers:
  - service/ItemEventServiceImpl.java:166
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: '@Async, blocking inside the async task'
  response_handling: status compared to OK and logged; only RestClientException caught
  evidence:
  - EV-D-049
  - EV-D-073
- id: SE-D-04
  target: SMTP through JavaMailSender
  type: email_delivery
  operation: send
  classification: latent_commented_out
  client_call_site: EmailNotificationService.sendNotification (send lines commented)
  callers:
  - configuration/WorkflowProcessor.java:75
  idempotency_key_or_operation_id: not_applicable
  retry_wrapping: not_applicable
  execution_mode: no send in effective code; history saved as success
  response_handling: not_applicable
  evidence:
  - EV-D-047
  - EV-D-005
- id: SE-D-05
  target: Workflow service (meitem.workflow.baseUrl)
  type: partner_service_mutation
  classification: mutating
  operations:
  - operation: POST draftPath
    client: WorkflowServiceClient.draft
    callers:
    - service/mongo/impl/DsdUploadServiceImpl.java:1684
    error_handling: logged only
    evidence:
    - EV-D-051
  - operation: POST startPath
    client: WorkflowServiceClient.start
    callers:
    - service/mongo/impl/DsdUploadServiceImpl.java:1696
    error_handling: logged only
    evidence:
    - EV-D-055
  - operation: POST progressPath
    client: WorkflowServiceClient.progress
    callers:
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1218
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1272
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1297
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1312
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1315
    - service/warehouse/impl/WarehouseLikeCicServiceImpl.java:418
    error_handling: logged only
    evidence:
    - EV-D-054
    - EV-D-025
  - operation: POST progressPath (bulk processing copy)
    client: BulkItemProcessingServiceImpl.callWorkflowProgress
    callers:
    - service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java (processItem)
    error_handling: logged only
    evidence:
    - EV-D-040
  - operation: PUT lifecyclePath
    client: WorkflowServiceClient.updateItemLifecycleStatus (@Async)
    callers:
    - service/workflow/SyncTransientWorkflowService.java:157
    - service/workflow/SyncTransientWorkflowService.java:174
    - service/workflow/SyncTransientWorkflowService.java:194
    - service/workflow/SyncTransientWorkflowService.java:211
    error_handling: logged only
    evidence:
    - EV-D-053
  - operation: PUT addUpdateBulkLocations
    client: WorkflowServiceClient.addBulkLocations
    callers:
    - service/mongo/impl/DsdUploadServiceImpl.java:397
    error_handling: logged only
    evidence:
    - EV-D-052
  - operation: PUT resetHierarchyPath
    client: WorkflowServiceClient.resetWorkflowDistribution
    callers:
    - service/mongo/impl/DistributionServiceImpl.java:3106
    error_handling: logged and rethrown
    evidence:
    - EV-D-056
  - operation: PUT /workflow/distribution
    client: WorkflowServiceClient.updateWorkflow
    callers:
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1333
    - service/mongo/impl/MaintenanceHierarchyServiceImpl.java:433
    error_handling: logged only
    evidence:
    - EV-D-057
  - operation: DELETE /workflow/csd/distribution/{itemId}/{distributionId}/{spreadsheetId}
    client: WorkflowServiceClient.removeCsdDistribution
    callers:
    - validation/FileValidation.java:190
    error_handling: logged only
    evidence:
    - EV-D-058
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none at the client; caller-level retries exist in the bulk paths (EV-D-036, EV-D-043)
  evidence:
  - EV-D-074
- id: SE-D-06
  target: Legacy item service (meitem.legacy.legacyServiceToServiceBaseUrl), DB2-backed per log text
  type: partner_service_mutation
  classification: mutating
  operations:
  - operation: POST /itemlegacy/item/{itemId}/cic (CIC generation and save)
    client: LegacyClientService.generateAndSaveCic
    callers:
    - service/itemcreate/impl/ExpenseItemCreate.java:111
    - service/itemcreate/impl/IngredientsItemCreate.java:144
    - service/itemcreate/impl/ResaleOtherItemCreate.java:137
    error_handling: logged and rethrown
    evidence:
    - EV-D-059
    - EV-D-072
  - operation: PUT /itemlegacy/item/{itemId}/cic
    client: LegacyClientService.updateCIC
    callers:
    - service/itemcreate/impl/ExpenseItemCreate.java:198
    - service/itemcreate/impl/IngredientsItemCreate.java:314
    - service/itemcreate/impl/ResaleOtherItemCreate.java:274
    error_handling: logged and rethrown
    evidence:
    - EV-D-060
  - operation: PATCH /itemlegacy/audit-info/corp-item-codes (SIMS)
    client: LegacyClientService.updateCreateUserIdInSIMSBasedOnCics
    callers:
    - service/eg/impl/EGInfoServiceImpl.java:626
    - service/mongo/CreateItemProxy.java:183
    - service/mongo/impl/SellingAttributesServiceImpl.java:835
    error_handling: returns INTERNAL_SERVER_ERROR value, not thrown
    evidence:
    - EV-D-061
  - operation: PUT /itemlegacy/item/end-date
    client: LegacyClientService.updateEndDateForOtherItemTypes
    callers:
    - service/mongo/impl/CreateItemV3ServiceImpl.java:905
    - service/mongo/impl/CreateItemV3ServiceImpl.java:921
    error_handling: logged and rethrown
    evidence:
    - EV-D-062
  - operation: PUT /itemlegacy/nutrition/nutrition-info
    client: LegacyClientService.updateNutritionData
    callers:
    - service/nutritioninfo/impl/NutritionInfoServiceImpl.java:104
    error_handling: wrapped and rethrown
    evidence:
    - EV-D-063
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none at the client
  evidence:
  - EV-D-059
- id: SE-D-07
  target: DCAT image update via APIM (dcatUpdateImageURL)
  type: partner_api_mutation
  operation: PUT
  classification: mutating
  client_call_site: DCATUtil.passInfoToDCAT
  callers:
  - service/mongo/impl/ItemImageServiceImpl.java:1066
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: synchronous RestTemplate
  response_handling: status reason copied to response; HttpStatusCodeException body parsed; other RestClientException types propagate
  evidence:
  - EV-D-050
  - EV-D-076
- id: SE-D-08
  target: meitem-api distribution spreadsheet info (meitem.api.baseUrl)
  type: partner_service_mutation
  operation: PUT
  classification: mutating
  client_call_site: MeitemApiClientService.updateDistributionSpreadsheetInfo
  callers:
  - service/distribution/impl/DirectStoreDistributionServiceImplV1.java:506
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: subscribe without blocking (fire-and-forget)
  response_handling: doOnSuccess/doOnError logging only
  evidence:
  - EV-D-064
- id: SE-D-09
  target: Batch service uploads and IMT onboard (meitem.batch.baseurl)
  type: partner_service_mutation
  classification: mutating
  operations:
  - operation: POST multipart V3_UPLOAD_URI
    client: ItemBatchServiceV3Impl
    callers:
    - validation/v3Upload/BulkUploadFileValidationV3.java:32
    evidence:
    - EV-D-066
  - operation: POST multipart V4_UPLOAD_URI
    client: ItemBatchServiceV4Impl
    callers:
    - validation/v4Upload/BulkUploadFileValidationV4.java:32
    evidence:
    - EV-D-067
  - operation: POST ONBOARD_URI
    client: ImtServiceImpl.postImtRequestData
    callers:
    - service/imt/impl/ImtServiceImpl.java:190
    evidence:
    - EV-D-065
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: synchronous, blocking
  evidence:
  - EV-D-066
- id: SE-D-10
  target: This service's own create item endpoints (meitem.service.baseUrl + /item/v4/createitem or /item/v4/warehouse/createitem)
  type: internal_loopback_mutation
  operation: POST
  classification: mutating
  client_call_site: BulkItemProcessingServiceImpl.callCreateItemEndpoint
  callers:
  - service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java:160 (processItemDirect)
  - service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java:238 (dormant consumer)
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: 'caller loops: processItemDirect up to 3 attempts with exponential backoff; dormant consumer up to maxRetryAttempts'
  execution_mode: '@Async loop, synchronous RestTemplate per item'
  response_handling: status field in body checked; HTTP and client errors converted to BulkItemUploadException
  downstream_effects_per_call: item creation writes, legacy CIC POST, workflow POST/PUT, and the Optiva publish (SE-D-01) when its gate is open
  evidence:
  - EV-D-038
  - EV-D-039
  - EV-D-043
- id: SE-D-11
  target: GitHub Actions API (gitHubWorkflowUrl, gitHubJobsUrl)
  type: read_only_lookup
  operation: GET
  classification: read_only_and_latent
  client_call_site: LiquibaseService.getDeploymentList
  callers:
  - liquibaseUpdate (its @PostConstruct is commented out)
  observation: No workflow dispatch is performed; the lookup is not invoked at startup.
  evidence:
  - EV-D-068
  - EV-D-069
- id: SE-D-12
  target: Read-only lookups
  type: read_only_lookup
  classification: read_only
  operations:
  - operation: GET vendor permission
    client: VendorServiceClient
    evidence:
    - EV-D-070
  - operation: GET 1WorldSync GDSN product fetch
    client: OneWorldSyncServiceImpl
    evidence:
    - EV-D-071
  - operation: POST query-style lookups (vendor search, GLN, enrichment gateway GTIN, workflow item/todo/eligible actions, APIM token)
    client: multiple (topic E owns)
    evidence: []
```

```yaml
external_side_effects_summary_for_architecture_relationship:
  approved_context_declaration:
    present: unknown
    types: []
  repository_observed:
    present: true
    types:
    - email_delivery
    - event_publication
    - partner_service_mutation
    - partner_api_mutation
    - internal_loopback_mutation
    idempotency_key_observed_on_any_mutating_call: false
  note: Repository observation and approved declaration are kept separate; the context value unknown is not overwritten.
```

### State Summary, Regional Awareness and Local State

```yaml
state_and_consistency_summary:
  authoritative_state_observed: MongoDB primary database (matches approved authoritative_state.dependency mongodb); Db2 also receives item writes during create and maintenance
  approved_target: Atlas Global Cluster with owningRegion zones (approved context)
  repository_alignment_facts:
  - no owningRegion field or shard-key usage
  - no write/read concern or read preference set; driver/URI defaults
  - no causal sessions
  - no version fields or conditional replace predicates
  - no unique indexes created by code
  - no DuplicateKeyException handling
  - single global counter document for mock CIC
  - CIC derived from Db2 read-then-increment
  - cross-store Db2+Mongo writes without a shared transaction, with compensating deletes
  - attribute change stream without resume token in every instance
  transactions: 33 @Transactional annotations (27 default @Primary Mongo, 2 explicit Mongo, 4 Db2); no programmatic sessions
  retries: 9 @Retryable sites on MongoCommandException/UncategorizedMongoDbException (4 attempts, 50 ms)
  evidence_refs:
  - EV-C-004
  - EV-C-035
  - EV-C-039
  - EV-C-042
  - EV-C-052
  - EV-C-056
  - EV-C-075
  - EV-C-077
```

```yaml
data_loaded_local_state:
  static_or_startup_caches_of_mongo_data: 'none found: no @Cacheable/CacheManager (0 hits); static collections are constants; @PostConstruct methods only parse configuration strings'
  schema_validations: read from the secondary database on every validation call (no cache)
  maintain_metadata: read through MaintainMetadataRepository on demand (TabModel, collection maintain_metadata)
  schema_and_maintain_collection_keys: schema.collection and maintain.metadata.collection declared in application.yml but not read by repository code
  per_request_results_in_singleton_fields:
  - DistributionSpreadsheetService.listFilesResponse (EV-C-097)
  - IngredientAttributesFilesService.listFilesResponse (EV-C-098)
  evidence_refs:
  - EV-C-081
  - EV-C-084
  - EV-C-085
  - EV-C-097
  - EV-C-098
```

```yaml
regional_awareness_inventory:
  region_tokens_in_production_java: 1
  region_token_sites:
  - source/src/main/java/com/albertsons/meitem/utils/ItemImageMetaUtils.java:134
  region_or_zone_config_keys: 0
  drcategory_config_hits:
  - source/src/main/resources/application.yml:37
  - source/src/main/resources/application.yml:58
  active_role_or_standby_config_keys: 0
  region_specific_endpoint_selection: false
  local_region_affinity_in_code: false
  region_tag_in_metrics: false
  owning_region_field_usage: none found in production Java
  disabled_domain_presence_only:
  - source/.github/workflows (region-named cluster credential references; cicd_pipeline disabled)
  - source/apim/azure/east-us and source/apim/azure/west-us folders (deployment_configuration disabled)
  evidence_refs:
  - EV-F-100
  - EV-F-101
  - EV-F-102
```

```yaml
local_state_inventory:
  caches:
    spring_cache_or_cache_libraries: 0
    note: guava is on the classpath but no CacheBuilder/LoadingCache usage in production code
  http_session:
    usage_count: 0
  thread_locals:
    count: 1
    items:
    - class: LoggingInterceptor
      field: requestContextThreadLocal
      content: traceId, authRole, vendorId, vendorNumbers, itemId, userName
      cleanup: remove() in postHandle only
      static_accessor: RequestContextManager.loggingInterceptor (public static)
      evidence_refs:
      - EV-F-110
      - EV-F-111
    mdc_calls: 0
  synchronization:
    synchronized_sites: 4
    jdk_lock_types: 0
    note: all synchronized blocks lock the ThreadLocal holder object in LoggingInterceptor
    evidence_refs:
    - EV-F-110
  singleton_mutable_instance_state:
  - class: DistributionSpreadsheetService
    field: listFilesResponse (ArrayList)
    usage: cleared, filled and returned per upload request
    evidence_refs:
    - EV-F-011
  - class: IngredientAttributesFilesService
    field: listFilesResponse (ArrayList)
    usage: cleared, filled and returned per upload request
    evidence_refs:
    - EV-F-016
  - class: NotifyItemActionsServiceImpl
    field: smic, email, cic, groupDescription, categoryDescription, itemName, userName, vendorName, gtin
    usage: assigned per email request
    evidence_refs:
    - EV-F-112
    - EV-F-113
  - class: InternalserviceImpl
    field: CICToROGsMappingForDistributions, rogToDivisionMapping (HashMap)
    usage: reassigned and filled per call
    evidence_refs:
    - EV-F-114
    - EV-F-115
  - class: AuthRoleHeaderValidationAspect
    field: authRole (String)
    usage: assigned per advised call
    evidence_refs:
    - EV-F-116
  - class: FileServiceImpl
    field: totalCount (Long)
    usage: exposed by getTotalCount (controller callers commented out)
    evidence_refs:
    - EV-F-086
    - EV-F-119
  static_mutable_state:
  - class: ManageItemListService
    field: manageItemListExecutor (static final ExecutorService)
    evidence_refs:
    - EV-F-044
  - class: RequestContextManager
    field: loggingInterceptor (public static, non-final)
    evidence_refs:
    - EV-F-111
  - class: GdsnUtil
    field: algorithm (public static, non-final String)
    evidence_refs:
    - EV-F-118
  configuration_derived_read_only_state:
  - class: ItemAuditLogControllerAspect
    field: spiApiConsumersHashMap
    evidence_refs:
    - EV-F-117
  - class: WorkflowServiceClient
    field: headers (HttpHeaders built in @PostConstruct)
    evidence_refs:
    - EV-F-084
  durable_coordination_state:
  - item: item edit lock (lock.lockedBy/lockDate on Mongo documents)
    acquire_pattern: read, in-memory check, save
    release_pattern: user delete or scheduled stale release
    evidence_refs:
    - EV-F-071
    - EV-F-072
    - EV-F-070
  - item: feature toggles (Togglz MongoStateRepository)
    evidence_refs:
    - EV-F-095
  in_memory_job_tracking:
    bulk_upload_progress: local variables inside processItemsAsync; no shared progress map
    evidence_refs:
    - EV-F-051
  pod_local_files:
    local_file_write_calls: 0
  parallel_stream_shared_collection_example:
    evidence_refs:
    - EV-F-060
```

## Lifecycle and Recovery

Startup and shutdown behavior, scheduling, the attribute change stream, async work, the multi-instance execution matrix, bulk processing and Liquibase.

```yaml
lifecycle_inventory:
  startup_hooks:
  - id: LC-F-001
    type: CommandLineRunner
    class: DB2HealthCheck
    work: open and close one Db2 connection, log result
    failure_effect: exception caught and logged; startup continues
    evidence_refs:
    - EV-F-080
  - id: LC-F-002
    type: '@Bean creation'
    class: LiquibaseConfig.database/liquibase
    work: MongoConnection.open with liquibase credentials (profile !test)
    failure_effect: DatabaseException propagates; context startup fails
    evidence_refs:
    - EV-F-081
  - id: LC-F-003
    type: '@PostConstruct (commented)'
    class: LiquibaseService.liquibaseUpdate
    work: GitHub workflow lookup and Liquibase update/rollback
    failure_effect: not executed
    evidence_refs:
    - EV-F-082
  - id: LC-F-004
    type: '@PostConstruct'
    class: LatencyPerformanceMonitorConfig.init
    work: Class.forName over loggable class names
    failure_effect: RuntimeException on unknown class; startup fails
    evidence_refs:
    - EV-F-083
  - id: LC-F-005
    type: '@PostConstruct'
    class: WorkflowServiceClient.init
    work: build shared HttpHeaders
    failure_effect: none expected
    evidence_refs:
    - EV-F-084
  - id: LC-F-006
    type: '@PostConstruct'
    class: DistributionSpreadsheetService / IngredientAttributesFilesService / IngredientsServiceImpl
    work: split configured lists into sets
    failure_effect: NullPointerException if the property were absent (all have defaults in application.yml)
    evidence_refs:
    - EV-F-085
    - EV-F-094
    - EV-F-093
  - id: LC-F-007
    type: '@PostConstruct'
    class: FileServiceImpl.init
    work: classpath template path map
    failure_effect: none expected
    evidence_refs:
    - EV-F-086
  - id: LC-F-008
    type: '@PostConstruct'
    class: GtinValidationImpl.init
    work: setter back-reference into ItemServiceImpl
    failure_effect: none expected
    evidence_refs:
    - EV-F-087
  - id: LC-F-009
    type: auto-start container
    class: MongoConfigStream.messageListenerContainer
    work: opens Mongo change stream on collection attribute
    failure_effect: not determined from code (container start behavior)
    evidence_refs:
    - EV-F-050
  - id: LC-F-010
    type: '@Bean creation'
    class: BlobConfiguration.blobStorageContainerClient
    work: builds client object only (no network call at build time)
    failure_effect: none expected at startup
    evidence_refs:
    - EV-F-001
  startup_required_placeholders_from_topic_F_keys:
  - IMAGE_CONTAINER_URL
  - IMAGE_CONTAINER_NAME
  - IMAGE_VIEW_SAS_TOKEN
  - IMAGE_READ_ONLY_SAS_TOKEN
  - ADAM_IMAGE_URL
  - AZURE_STORAGE_CONNECTION_STRING
  - AZURE_BLOB_CONTAINER_NAME
  - AZURE_ACCOUNT_NAME
  - AZURE_ACCOUNT_KEY
  - ITEM_LOCK_TIMEOUT
  - ITEM_LOCK_SCHDLR_CRON
  startup_required_placeholders_note: placeholders without defaults that are bound by @Value in topic F classes; an unresolved placeholder fails context startup (Spring default)
  listeners_package:
    files: 1
    class: AttributeListener
    handles: Mongo BeforeConvertEvent<AttributeModel>, delegates to super only
    evidence_refs:
    - EV-F-088
  shutdown_hooks:
    pre_destroy: 0
    disposable_bean: 0
    smart_lifecycle_or_lifecycle_impl: 0
    application_listener_or_event_listener: 0
    lifecycle_event_types_referenced: 0
    jvm_shutdown_hooks: 0
    server_shutdown_config_hits: 0
    timeout_per_shutdown_phase_hits: 0
    framework_default_note: Spring Boot 3.3 default server.shutdown is immediate when unset (confidence medium; Boot 3.4 changed the default)
    evidence_refs:
    - EV-F-092
  in_flight_work_on_shutdown:
  - work: bulk upload loop (SCHED-F-005)
    executor: EXE-F-001
    observed_behavior: loop checks the interrupt flag between items; executor is not context-managed, so no drain; no checkpoint or resume record
    evidence_refs:
    - EV-F-051
    - EV-F-052
    - EV-F-041
  - work: '@Async audit logs, workflow lifecycle sync, create-item proxies'
    executor: EXE-F-001
    observed_behavior: queued tasks live only in executor memory (queue up to 25 by default)
    evidence_refs:
    - EV-F-057
    - EV-F-058
    - EV-F-042
  - work: report generation
    executor: EXE-F-002
    observed_behavior: bean waits up to 600 s for tasks on context close
    evidence_refs:
    - EV-F-043
  - work: item list parallel lookups
    executor: EXE-F-003
    observed_behavior: static pool never shut down
    evidence_refs:
    - EV-F-044
  - work: Reactor subscribe() spreadsheet info PUT
    executor: Reactor Netty
    observed_behavior: fire-and-forget; caller does not await completion
    evidence_refs:
    - EV-F-059
  counts:
    post_construct_active: 7
    commented_post_construct: 1
    command_line_runner: 2
    application_runner: 0
    application_listener_or_event_listener: 0
    lifecycle_events: 0
    smart_lifecycle_impl: 0
    disposable_bean_impl: 0
    pre_destroy: 0
    shutdown_hooks: 0
    mongo_change_stream: 2
  count_note: 'token occurrences: command_line_runner counts the import and implements lines of the single class DB2HealthCheck; mongo_change_stream counts the import and the ChangeStreamRequest builder use in MongoConfigStream'
```

```yaml
scheduler_infrastructure:
  enable_scheduling_count: 1
  scheduled_annotation_count: 3
  task_scheduler_types_in_code: 0
  distributed_lock_library_tokens: 0
  spring_task_scheduling_keys: 0
  assumed_scheduler: Spring Boot auto-configured ThreadPoolTaskScheduler, single thread by default (confidence medium)
```

```yaml
multi_instance_execution_matrix:
- workload: SCHED-F-001 removeStaleLock
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: none found
  shared_state_touched: Mongo transient item lock field
  evidence_refs:
  - EV-F-070
- workload: SCHED-F-002 removeStaleLockForCicCreated
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: none found
  shared_state_touched: Mongo item overview lock field
  evidence_refs:
  - EV-F-070
- workload: SCHED-F-003 attribute status promotion cron
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: none found
  shared_state_touched: Mongo attribute status
  evidence_refs:
  - EV-F-076
- workload: SCHED-F-004 attribute change-stream listener
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: isAutoStartup() hard-coded true
  shared_state_touched: Mongo attribute status
  evidence_refs:
  - EV-F-050
  - EV-F-077
- workload: SCHED-F-005 bulk upload async processing
  every_instance: false
  every_region_where_deployed: the region whose pod received the request
  gating_evidence: request-routed; no ownership record
  shared_state_touched: Mongo item/bulk-upload documents and downstream calls
  evidence_refs:
  - EV-F-051
  - EV-F-054
- workload: SCHED-F-006 bulk upload Kafka listener
  every_instance: only when meitem.kafka.consumer.auto.start=true
  every_region_where_deployed: same condition
  gating_evidence: '@ConditionalOnProperty and autoStartup property (not region-aware)'
  shared_state_touched: Mongo item documents (topic D)
  evidence_refs:
  - EV-F-089
  - EV-F-090
  - EV-F-091
- workload: STARTUP DB2HealthCheck CommandLineRunner
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: none
  shared_state_touched: none (connection probe, failure logged)
  evidence_refs:
  - EV-F-080
- workload: STARTUP Liquibase Mongo connection beans
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: '@Profile("!test") only'
  shared_state_touched: none at startup (update/rollback disabled)
  evidence_refs:
  - EV-F-081
  - EV-F-082
- workload: Togglz feature state
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: n/a
  shared_state_touched: Mongo feature-toggle collection (shared durable flags)
  evidence_refs:
  - EV-F-095
```

```yaml
kafka_admin_lifecycle_observability:
  repository_kafka_admin_or_new_topic_beans: 0
  topic_creation_by_application: none observed (no NewTopic, TopicBuilder or KafkaAdmin in main code)
  producer_shutdown_handling_in_repository: none (no @PreDestroy, flush or close calls in main code)
  framework_shutdown_behavior: DefaultKafkaProducerFactory implements DisposableBean and SmartLifecycle and KafkaTemplate implements DisposableBean (class-file interfaces read from cached spring-kafka-3.2.4.jar); producer close at context shutdown is framework behavior. Whether in-flight @Async publish tasks finish before close depends on the async executor shutdown settings (topic F/B, UNC-D-003).
  kafka_health_indicator: none (no HealthIndicator in main code; Spring Boot provides no built-in Kafka health indicator)
  kafka_client_metrics: none bound in repository (no MicrometerProducerListener, KafkaClientMetrics or observation setting); the custom factory is not a Boot-customized factory (UNC-D-002)
  send_outcome_telemetry: log lines only (INFO for failure and success in KafkaPublishService)
  evidence:
  - EV-D-015
  - EV-D-016
  - EV-D-019
```

```yaml
liquibase:
  target_database: MongoDB via liquibase-mongodb 4.15.0 (not Db2)
  wiring: LiquibaseConfig @Bean liquibase + @Bean database (MongoLiquibaseDatabase); LiquibaseAutoConfiguration excluded; LiquibaseService holds update/rollback logic with GitHub workflow lookups
  runs_at_startup: connection is opened at bean creation; update/rollback does not run because the @PostConstruct annotation on liquibaseUpdate is commented out
  changelog: classpath:/config/liquibase/master.xml with all includes commented out (change1.xml testCollection sample, change2.xml cubicValueTest unique index sample)
  credential_keys:
  - liquibase.username (${LIQUIBASE_MONGODB_USER_NAME})
  - liquibase.password (${LIQUIBASE_MONGODB_PWD})
  host_and_db_keys:
  - mongodb.host (no YAML key)
  - mongodb.name (no YAML key)
  startup_coupling: a third Mongo connection with separate credentials is created during context startup
  evidence_refs:
  - EV-C-014
  - EV-C-015
  - EV-C-016
  - EV-C-017
  - EV-C-018
  - EV-C-029
```

```yaml
scan_counts_F:
  production_java:
    async_annotation_active: 36
    async_annotation_with_named_executor: 2
    enable_async: 2
    thread_pool_task_executor_new: 2
    async_configurer_impl: 1
    supply_or_run_async_calls: 14
    then_async_calls: 0
    parallel_stream_calls: 31
    executors_factory_calls: 2
    new_thread: 0
    executor_shutdown_calls: 0
    reactor_subscribe_calls: 1
    reactor_block_calls: 32
    reactor_schedulers: 0
    enable_scheduling: 1
    scheduled_annotations: 3
    task_scheduler_types: 0
    distributed_lock_libs: 0
    post_construct_active: 7
    pre_destroy: 0
    command_line_runner: 2
    application_runner: 0
    application_listener_or_event_listener: 0
    lifecycle_events: 0
    smart_lifecycle_impl: 0
    disposable_bean_impl: 0
    shutdown_hooks: 0
    mongo_change_stream: 2
    cache_annotations_or_managers: 0
    http_session_usage: 0
    thread_local_fields: 1
    mdc_calls: 0
    synchronized_blocks: 4
    jdk_locks: 0
    local_file_writes: 0
    region_tokens_java: 1
    blob_builder_constructions: 3
    blob_upload_calls: 10
    blob_delete_calls: 9
    blob_exists_calls: 16
    blob_list_calls: 9
    blob_download_calls: 5
    blob_set_http_headers_calls: 3
    blob_generate_sas_calls: 0
    blob_retry_or_client_options: 0
    azure_identity_credentials: 0
    blob_lease_calls: 0
    blob_secondary_endpoint: 0
    health_indicator_impl: 0
    commented_async_annotations: 2
    commented_post_construct: 1
    main_java_files: 1430
    supply_or_run_async_without_executor: 10
    supply_or_run_async_with_executor: 4
  resource_config:
    server_shutdown_key: 0
    lifecycle_timeout_per_shutdown_phase: 0
    spring_task_execution_or_scheduling_keys: 0
    region_or_zone_keys: 0
    drcategory_keys: 2
    active_role_or_standby_keys: 0
  resource_config_sites:
    server_shutdown_key: []
    lifecycle_timeout_per_shutdown_phase: []
    spring_task_execution_or_scheduling_keys: []
    region_or_zone_keys: []
    drcategory_keys:
    - source/src/main/resources/application.yml:37
    - source/src/main/resources/application.yml:58
    active_role_or_standby_keys: []
  production_java_sites:
    async_annotation_with_named_executor:
    - source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java:42
    - source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java:75
    executors_factory_calls:
    - source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:200
    - source/src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java:23
    reactor_subscribe_calls:
    - source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java:80
    scheduled_annotations:
    - source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java:157
    - source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java:168
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java:675
    post_construct_active:
    - source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java:95
    - source/src/main/java/com/albertsons/meitem/configuration/LatencyPerformanceMonitorConfig.java:47
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:79
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:97
    - source/src/main/java/com/albertsons/meitem/service/file/impl/FileServiceImpl.java:117
    - source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinValidationImpl.java:133
    - source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java:96
    synchronized_blocks:
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:58
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:119
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:159
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:166
    thread_local_fields:
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:43
    region_tokens_java:
    - source/src/main/java/com/albertsons/meitem/utils/ItemImageMetaUtils.java:134
    blob_builder_constructions:
    - source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java:25
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:47
    - source/src/main/java/com/albertsons/meitem/utils/BlobUtil.java:33
    blob_upload_calls:
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:59
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:145
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:182
    - source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java:66
    - source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java:91
    - source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java:126
    - source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java:221
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:750
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:960
    - source/src/main/java/com/albertsons/meitem/validation/FileValidation.java:162
    blob_delete_calls:
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:70
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:245
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:285
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:302
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:354
    - source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java:730
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:1020
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:1177
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/SellingAttributesTabClear.java:105
    blob_list_calls:
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:274
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:278
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:415
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:434
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:160
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:343
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:347
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:640
    - source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java:723
    blob_download_calls:
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:83
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:221
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:268
    - source/src/main/java/com/albertsons/meitem/service/file/v3Upload/impl/FileServiceImplV3.java:96
    - source/src/main/java/com/albertsons/meitem/service/file/v4Upload/impl/FileServiceImplV4.java:68
    blob_set_http_headers_calls:
    - source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java:227
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:756
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:966
```

## Observability

```yaml
observability_inventory:
  logging:
    pattern: JSON console pattern with timestamp, trace_id, span_id, trace_flags, parentspanid (bound to span_id) and message from MDC
    mdc_put_calls_in_main_code: 0
    mdc_population_source: not set by application code; expected from the OpenTelemetry Java agent logging instrumentation when attached (not evidenced in enabled domains)
    debug_levels:
    - org.springframework.web
    - org.springframework.data.mongodb.core.MongoTemplate
    - com.albertsons.meitem.interceptor
    - com.albertsons.meitem.aspect
    - com.albertsons.meitem.service.bulkitemupload
    - com.albertsons.meitem.controller.item.bulkupload
    logging_framework_annotations:
      Slf4j_files: 252
      Log4j2_files: 1
    esapi_logger_files: 39
    request_log_includes_all_headers: true
    evidence_refs:
    - EV-B-081
    - EV-B-100
    - EV-B-101
  metrics:
    registry: Prometheus via actuator exposure (prometheus endpoint at /item/management/prometheus)
    common_tags:
      application: ${spring.application.name} (key not set in repository)
      drcategory: dr2
      apm: micrometer
    region_or_zone_tags: absent (scan of all main config files)
    export_keys: management.metrics.export.prometheus.enabled/step use Boot 2 names (error-level deprecated in Boot 3 metadata)
    jvm_process_system_binders: enabled via management.metrics.enable.jvm/process/system true
    histograms: percentiles-histogram for http.server.requests and all meters; percentiles.all 0,0.5,0.75,0.95,0.99,1.0
    custom_meters_in_code:
      MeterRegistry: 0
      Counter: 0
      Timer: 0
      Gauge: 0
      '@Timed': 0
      '@Counted': 0
      '@Observed': 1
    evidence_refs:
    - EV-B-062
    - EV-B-064
    - EV-B-105
  tracing:
    micrometer_tracing_imports: 0
    management_tracing_keys: absent
    opentelemetry_usage: LoggingInterceptor reads trace id through the agent-shaded OpenTelemetry Span API from libs/opentelemetry-javaagent.jar
    evidence_refs:
    - EV-B-097
    - EV-B-098
  aspects:
  - class: LatencyPerformanceMonitor
    behavior: logs latency, return value and arguments of every @Service and repository method at DEBUG (DEBUG enabled for the aspect package)
    evidence_refs:
    - EV-B-102
    - EV-B-103
  - class: ExecutionTimeAdvice
    behavior: '@TrackExecutionTime methods logged at INFO with elapsed ms; conditional on aspect.enabled (default true); 16 annotated methods in 9 files'
    evidence_refs:
    - EV-B-031
  - class: PerformanceTrackHandler (ObservationHandler)
    behavior: logs observation start/error/stop durations at INFO
    evidence_refs:
    - EV-B-104
    - EV-B-046
  - class: ItemAuditLogControllerAspect
    behavior: audit records around many controllers; collects request headers; logs stack traces on exceptions
    evidence_refs:
    - EV-B-106
    - EV-B-107
  - class: AuditServiceAspect
    behavior: audit after @AuditServiceRequest methods
    evidence_refs:
    - EV-B-108
  - class: AttributeAuditControllerAspect
    behavior: audit around AttributeController create/saveDynamicForm
    evidence_refs:
    - EV-B-110
  - class: AuthRoleHeaderValidationAspect
    behavior: '@Before on every @RestController method validating the auth-role header'
    evidence_refs:
    - EV-B-109
  - class: LatencyPerformanceMonitoring / LogToString / AuditServiceRequest
    behavior: marker annotations (no advice)
    evidence_refs: []
  info_endpoint:
    management.info.env.enabled: true
    info_keys:
    - info.application.name
    - info.application.drcategory
    evidence_refs:
    - EV-B-064
    - EV-B-065
  build_info: com.gorylenko.gradle-git-properties plugin is applied (git.properties generation for the info endpoint)
```

## Test Coverage

Test inventory from topic E, Kafka tests from topic D and test configuration from topic B. Health test facts are in `health_and_probe_inventory.tests`.

```yaml
test_coverage:
  test_tree:
    test_java_files: 412
    test_resource_files: 60
    live_test_annotations_after_comment_stripping: 7827
    test_annotations_including_comments: 7917
    files_by_package_area:
      service: 196
      utils: 75
      controller: 67
      clients: 23
      exception: 15
      validation: 8
      repository: 7
      configuration: 6
      interceptor: 6
      aspect: 3
      customcodecs: 3
      filter: 1
      listeners: 1
      wrapper: 1
  whole_file_comment_wrappers:
  - file: source/src/test/java/com/albertsons/meitem/interceptor/TogglzHelperTest.java
    lines: 105
    form: every line prefixed with //
    test_tokens_in_comments: 10
    evidence_refs:
    - EV-E-104
  - file: source/src/test/java/com/albertsons/meitem/service/mongo/impl/BrandMasterDataServiceImplTest.java
    lines: 0
    form: zero-byte file (no class)
    evidence_refs: []
  support_files_without_tests:
  - TestKafkaConfig
  - TestMongoConfig
  - TodoDataGenerator
  - ItemRequestUtil
  frameworks:
    junit5_files: 407
    junit4_files: 0
    mockito_files: 346
    mockito_static_mocking_files: 41
    assertj_files: 62
    mockmvc_files: 24
    spring_security_test_files: 15
    reactor_test_stepverifier_files: 1
    okhttp_mockwebserver_files: 1
    embedded_kafka_live_test_files: 0
    flapdoodle_live_test_files: 0
    togglz_testing_files: 1
    testcontainers: 0
    wiremock: 0
  slice_and_context_annotations:
    ExtendWith: 293
    MockBean: 73
    WebMvcTest: 20
    AutoConfigureMockMvc: 18
    ActiveProfiles: 30
    TestPropertySource: 27
    DataMongoTest: 1
    SpringBootTest: 1
    GraphQlTest: 0
  test_configuration:
    file: source/src/test/resources/application-test.yml
    notes: H2 datasource, embedded mongo version key, token header and exclusions, workflow/vendor base URLs as example hosts; contains protected values (storage account key and SAS signature) that are
      not reproduced here
    evidence_refs:
    - EV-E-115
  build_test_dependency_pins:
    spring_boot_starter_test: 2.5.4
    spring_kafka_test: 3.2.4
    mockito_core: 4.5.1
    flapdoodle_embed_mongo: 3.5.4
    reactor_test: 3.6.0
    okhttp_mockwebserver: 4.9.3
    junit_jupiter: 5.9.2
    togglz_testing_and_junit: 3.1.2
    production_spring_boot: 3.3.4
    evidence_refs:
    - EV-E-100
    - EV-E-101
  fault_oriented_test_signals:
    method: files with live tests whose comment-stripped text matches the category regex; counts are signals, not proof of behavior coverage
    http_client_error_or_5xx:
      files: 19
      examples:
      - WorkflowServiceClientTest (mocked RestTemplate exceptions, 46 live tests)
      - BulkItemProcessingServiceImplTest (HttpServerErrorException stubs)
      - DeleteModifyGtinServiceImplTest
      - DCATUtilTest
      evidence_refs:
      - EV-E-109
      - EV-E-110
    http_timeout_or_connection_failure:
      files: 0
      note: no SocketTimeoutException, ReadTimeoutException, WebClientRequestException, ResourceAccessException, or ConnectException in live tests
    mockwebserver_error_responses:
      files: 0
      note: single MockWebServer user enqueues only HTTP 200
      evidence_refs:
      - EV-E-102
      - EV-E-103
    retry:
      files: 2
      note: Kafka bulk consumer tests only; no HTTP retry tests
      related_topic: D
    kafka_send_failure:
      files: 6
      evidence_refs:
      - EV-E-111
      related_topic: D
    mongo_exception:
      files: 9
      evidence_refs:
      - EV-E-113
      related_topic: C
    db2_jdbc_failure:
      files: 2
      evidence_refs:
      - EV-E-112
      related_topic: C
    concurrency_or_lock:
      files: 30
      note: broad regex (lock, executor, latch, parallel); ItemLockServiceImplTest has 26 live tests
      evidence_refs:
      - EV-E-114
    shutdown:
      files: 6
      note: broad regex; no ContextClosedEvent or graceful shutdown test observed; the ItemEventServiceImplTest match is MockWebServer.shutdown()
    exception_handler_mapping:
      files: 1
      evidence_refs:
      - EV-E-116
    health_actuator:
      files: 1
      note: HealthCheckControllerTest (3 live tests); owned by topic G
  integration_style_tests:
    spring_boot_test_classes: 1
    data_mongo_test_classes: 1
    embedded_kafka_tests: 0
    evidence_refs:
    - EV-E-105
    - EV-E-106
    - EV-E-107
    - EV-E-108
```

```yaml
kafka_tests_D:
  broker_backed_tests: 0
  embedded_kafka_or_container_usage: 0
  unit_tests_with_mocked_template:
  - KafkaPublishServiceTest
  - BulkItemUploadKafkaProducerImplTest
  - BulkItemUploadProducerConsumerIntegrationTest
  consumer_unit_tests:
  - BulkItemUploadConsumerImplTest (dormant consumer class)
  publish_caller_tests:
  - OptivaIntegrationServiceImplTest (mocked KafkaPublishService)
  unreferenced_test_config: TestKafkaConfig
  coverage_exclusion: KafkaPublishService excluded from JaCoCo class directories and Sonar coverage
  test_profile_bootstrap: spring.kafka.bootstrap-servers localhost:9092 in application-test.yml; KafkaPublishConfig and KafkaConsumerConfig are excluded from the test profile
  evidence:
  - EV-D-077
  - EV-D-078
  - EV-D-079
  - EV-D-080
  - EV-D-012
```

```yaml
test_configuration_B:
  file: source/src/test/resources/application-test.yml
  leaf_keys: 113
  notable:
  - spring.datasource H2 in-memory with literal credentials (values not reproduced)
  - literal blobStorageUrl with SAS signature parameters and literal storage connection string with AccountKey (values not reproduced)
  - togglz.feature-enums points at com.albertsons.meitem.features.ItemFeatures (no such main package)
  - logging.level.root ERROR
  - spring.kafka.bootstrap-servers localhost:9092
  - spring.mongodb.embedded.version 4.0.21
  - no management.* keys
  - meitem.token.validation-exclude literal list includes /item/management and /item/togglz
  evidence_refs:
  - EV-B-092
  - EV-B-093
  - EV-B-094
  - EV-B-095
  - EV-B-096
```

## External Configuration Sources

No Spring Cloud Config client was detected and no external configuration source is declared. The effective configuration lists resiliency-relevant keys from topic B with repo_owned or unresolved provenance.

```yaml
external_configuration_detection:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  scan_basis:
    roots:
    - source/ (all files)
    excluded_directories:
    - .git
    - .gradle
    - build
    - node_modules
    - out
    - target
    method: os.walk filename match for bootstrap*.yml/.yaml/.properties; line text scan for spring-cloud-starter-config, spring-cloud-config-client, configserver:; flattened YAML and .properties key scan for spring.config.import and spring.cloud.config.*
  signals:
  - signal_class: build
    patterns:
    - spring-cloud-starter-config
    - spring-cloud-config-client
    result: not_observed
  - signal_class: files
    patterns:
    - bootstrap.yml
    - bootstrap.yaml
    - bootstrap.properties
    - bootstrap-{profile}.yml
    result: not_observed
  - signal_class: configuration_keys
    patterns:
    - 'spring.config.import: configserver:'
    - spring.cloud.config.uri
    - spring.cloud.config.name
    - spring.cloud.config.profile
    - spring.cloud.config.label
    - spring.cloud.config.discovery.enabled
    result: not_observed
  import_scan_spring_cloud_packages_in_main_java: 0
  resolution_inputs_observed:
    spring.application.name: not defined in repository-owned production configuration (referenced as a placeholder only)
    spring.cloud.config.*: absent
    spring.profiles.active: declared as a mapping with value and env subkeys
    evidence:
    - EV-A-218
    - EV-A-217
  config_mirrors_directory:
    path: application-context/config-mirrors/
    contents:
    - README.md
    note: README describes a cart-service CFG-SRC-001 mirror; no declaration exists in the scope context and no mirror files are present
    evidence:
    - EV-A-193
    - EV-A-194
  policy_evidence:
    header: EV-A-163
    merge_semantics: EV-A-166
    conflict_rules: EV-A-167
    tool_boundary: EV-A-168
  evidence:
  - EV-A-164
  - EV-A-165
  - EV-A-004
```

```yaml
external_configuration_resolution:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  config_client_detected: false
  detection_evidence: []
  sources: []
  effective_configuration_scope_note: Resiliency-relevant keys only. No Spring Cloud Config client detection is made by this topic (topic A owns detection); values not present in the repository are expected from externally supplied environment variables.
  effective_configuration:
  - key: server.port
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 2
      end_line: 2
      status: exact
    value: '8080'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.max-http-request-header-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 3
      end_line: 3
      status: exact
    value: 32KB
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.servlet.context-path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 5
      end_line: 5
      status: exact
    value: /item
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.compression.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 7
      end_line: 7
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.compression.mime-types
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 8
      end_line: 8
      status: exact
    value: application/json
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.compression.min-response-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 9
      end_line: 9
      status: exact
    value: '4096'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: management.endpoints.web.exposure.include
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 15
      end_line: 15
      status: exact
    value: '[health, info, prometheus, metrics]'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-062
  - key: management.endpoints.web.base-path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 16
      end_line: 16
      status: exact
    value: /management
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-062
  - key: management.health.show-details
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 18
      end_line: 18
      status: exact
    value: always
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.db.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 20
      end_line: 20
      status: exact
    value: 'false'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.diskspace.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 22
      end_line: 22
      status: exact
    value: 'false'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.probes.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 24
      end_line: 24
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.status.http-mapping.UP
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 27
      end_line: 27
      status: exact
    value: '200'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.status.http-mapping.UNKNOWN
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 28
      end_line: 28
      status: exact
    value: '400'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.status.http-mapping.DOWN
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 29
      end_line: 29
      status: exact
    value: '500'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.status.http-mapping.OUT_OF_SERVICE
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 30
      end_line: 30
      status: exact
    value: '503'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.info.env.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 33
      end_line: 33
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.tags.application
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 36
      end_line: 36
      status: exact
    value: ${spring.application.name}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.tags.drcategory
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 37
      end_line: 37
      status: exact
    value: dr2
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.tags.apm
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 38
      end_line: 38
      status: exact
    value: micrometer
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.export.prometheus.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 41
      end_line: 41
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.export.prometheus.step
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 42
      end_line: 42
      status: exact
    value: '60'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.enable.jvm
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 44
      end_line: 44
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.enable.process
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 45
      end_line: 45
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.enable.system
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 46
      end_line: 46
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.distribution.percentiles-histogram.http.server.requests
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 51
      end_line: 51
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.distribution.percentiles-histogram.all
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 52
      end_line: 52
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.distribution.percentiles.all
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 54
      end_line: 54
      status: exact
    value: 0, 0.5, 0.75, 0.95, 0.99, 1.0
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: info.application.name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 57
      end_line: 57
      status: exact
    value: ${spring.application.name}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-065
  - key: info.application.drcategory
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 58
      end_line: 58
      status: exact
    value: dr2
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-065
  - key: spring.kafka.bootstrap-servers
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 90
      end_line: 90
      status: exact
    value: ${BOOTSTRAP_SERVER}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.hibernate.ddl-auto
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 93
      end_line: 93
      status: exact
    value: none
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.hibernate.naming.implicit-strategy
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 95
      end_line: 95
      status: exact
    value: org.hibernate.boot.model.naming.ImplicitNamingStrategyLegacyHbmImpl
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.hibernate.naming.physical-strategy
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 96
      end_line: 96
      status: exact
    value: org.hibernate.boot.model.naming.PhysicalNamingStrategyStandardImpl
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.properties.hibernate.default_schema
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 99
      end_line: 99
      status: exact
    value: ${DB2_SCHEMA}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.properties.hibernate.dialect
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 100
      end_line: 100
      status: exact
    value: org.hibernate.dialect.DB2Dialect
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.show-sql
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 101
      end_line: 101
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.servlet.multipart.max-file-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 104
      end_line: 104
      status: exact
    value: ${GLOBAL_MAX_FILE_SIZE:100MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-068
  - key: spring.servlet.multipart.max-request-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 105
      end_line: 105
      status: exact
    value: ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-068
  - key: spring.profiles.active.value
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 108
      end_line: 108
      status: exact
    value: ${ENV_PROFILE:dev}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-068
  - key: spring.profiles.active.env
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 109
      end_line: 109
      status: exact
    value: ${ENV_AUDITLOG_PROFILE:dev}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-068
  - key: spring.graphql.graphiql.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 112
      end_line: 112
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-068
  - key: blobStorageUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 114
      end_line: 114
      status: exact
    value: ${IMAGE_CONTAINER_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-069
  - key: blobContainer
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 115
      end_line: 115
      status: exact
    value: ${IMAGE_CONTAINER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-069
  - key: sasToken
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 116
      end_line: 116
      status: exact
    value: redacted; placeholder IMAGE_VIEW_SAS_TOKEN
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-069
  - key: mongodb.primary.urlPrefix
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 120
      end_line: 120
      status: exact
    value: ${MONGODB_URL_PREFIX}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.primary.name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 121
      end_line: 121
      status: exact
    value: ${MONGODB_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.primary.host
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 122
      end_line: 122
      status: exact
    value: ${MONGODB_HOST}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.primary.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 123
      end_line: 123
      status: exact
    value: ${MONGODB_USER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.primary.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 124
      end_line: 124
      status: exact
    value: redacted; placeholder MONGODB_PWD
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.urlPrefix
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 126
      end_line: 126
      status: exact
    value: ${MONGODB_URL_PREFIX}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 127
      end_line: 127
      status: exact
    value: ${MONGODB_NAME_SECONDARY}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.host
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 128
      end_line: 128
      status: exact
    value: ${MONGODB_HOST}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 129
      end_line: 129
      status: exact
    value: ${MONGODB_USER_NAME_SECONDARY}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 130
      end_line: 130
      status: exact
    value: redacted; placeholder MONGODB_PWD_SECONDARY
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: springdoc.api-docs.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 135
      end_line: 135
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-071
  - key: springdoc.api-docs.path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 136
      end_line: 136
      status: exact
    value: /v3/api-docs
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-071
  - key: meitem.service.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 140
      end_line: 140
      status: exact
    value: ${MEITEM_SERVICE_BASE_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.batch.baseurl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 142
      end_line: 142
      status: exact
    value: ${MEITEM_BATCH_BASEURL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.batch.buffersize
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 143
      end_line: 143
      status: exact
    value: ${WEBCLIENT_BUFFERSIZE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.batch.singlemailurl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 144
      end_line: 144
      status: exact
    value: /batch/triggersingleemail
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.batch.serviceToServiceBaseUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 145
      end_line: 145
      status: exact
    value: ${BATCH_SERVICE_TO_SERVICE_BASE_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.legacy.legacyServiceToServiceBaseUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 147
      end_line: 147
      status: exact
    value: ${LEGACY_SERVICE_TO_SERVICE_BASE_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.api.baseUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 149
      end_line: 149
      status: exact
    value: ${MEITEM_API_BASE_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.enrichmentgateway.baseurl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 151
      end_line: 151
      status: exact
    value: ${MEITEM_ENRICHMENTGATEWAY_BASEURL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.enrichmentgateway.latesturl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 152
      end_line: 152
      status: exact
    value: ${MEITEM_ENRICHMENTGATEWAY_LATESTURL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.enrichmentgateway.buffersize
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 153
      end_line: 153
      status: exact
    value: ${WEBCLIENT_BUFFERSIZE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.imt.baseurl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 161
      end_line: 161
      status: exact
    value: ${MEITEM_IMT_BASEURL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.imt.buffersize
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 162
      end_line: 162
      status: exact
    value: ${WEBCLIENT_BUFFERSIZE:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.kafka.producer.topic
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 169
      end_line: 169
      status: exact
    value: ${MEITEM_TOPIC_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.producer.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 170
      end_line: 170
      status: exact
    value: ${PUBLISHER_USER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.producer.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 171
      end_line: 171
      status: exact
    value: redacted; placeholder PUBLISHER_PASSWORD
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.producer.optiva.topic
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 173
      end_line: 173
      status: exact
    value: ${MEITEM_OPTIVA_TOPIC_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.security.mechanism
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 197
      end_line: 197
      status: exact
    value: ${SECURITY_MECHANISM}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.security.protocol
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 198
      end_line: 198
      status: exact
    value: ${SECURITY_PROTOCOL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.security.login.module
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 200
      end_line: 200
      status: exact
    value: ${SECURITY_LOGIN_MODULE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.bootstrap.server
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 207
      end_line: 207
      status: exact
    value: ${BOOTSTRAP_SERVER}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.app.url
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 209
      end_line: 209
      status: exact
    value: ${MEITEM_UI_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-074
  - key: meitem.token.header
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 211
      end_line: 211
      status: exact
    value: ${NEW_AUTH_TOKEN_HEADER}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-074
  - key: meitem.token.validation-exclude
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 212
      end_line: 212
      status: exact
    value: ${VALIDATION_EXCLUSION_URLS}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-074
  - key: meitem.forbidden.urls
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 214
      end_line: 214
      status: exact
    value: ${FORBIDDEN_URLS:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-074
  - key: meitem.workflow.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 216
      end_line: 216
      status: exact
    value: ${WORKFLOW_SERVICE_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-075
  - key: meitem.partnerpod.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 230
      end_line: 230
      status: exact
    value: ${PARTNER_POD_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-075
  - key: meitem.partnerpod.subscriptionKey
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 232
      end_line: 232
      status: exact
    value: redacted; placeholder PARTNER_POD_SUBSCRIPTION_KEY
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-075
  - key: webclient.max-in-memory-size
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 240
      end_line: 240
      status: exact
    value: ${WEBCLIENT_MAX_IN_MEMORY_SIZE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-076
  - key: 1ws.gdsn.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 243
      end_line: 243
      status: exact
    value: ${GDSN_BASEURL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-077
  - key: 1ws.gdsn.appSecret
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 248
      end_line: 248
      status: exact
    value: redacted; placeholder APP_SECRET
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-077
  - key: item.lock.duration
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 256
      end_line: 256
      status: exact
    value: ${ITEM_LOCK_TIMEOUT}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-078
  - key: item.lock.cron-expression
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 257
      end_line: 257
      status: exact
    value: ${ITEM_LOCK_SCHDLR_CRON}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-078
  - key: item.bulk-row-limit
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 258
      end_line: 258
      status: exact
    value: ${BULKUPLOAD_ROW_LIMIT:101}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-078
  - key: simsdatasource
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 259
      end_line: 259
      status: exact
    value: ${ITEM_DATA_SOURCE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-078
  - key: vendor.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 265
      end_line: 265
      status: exact
    value: ${MEVEND_API_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-079
  - key: vendor.maxRecords
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 266
      end_line: 266
      status: exact
    value: ${VENDOR_MAX_RECORDS}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-079
  - key: togglz.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 269
      end_line: 269
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.feature-enums
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 270
      end_line: 270
      status: exact
    value: com.albertsons.meitem.core.features.ItemFeatures
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 272
      end_line: 272
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 273
      end_line: 273
      status: exact
    value: /togglz-console
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.secured
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 274
      end_line: 274
      status: exact
    value: 'false'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.use-management-port
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 275
      end_line: 275
      status: exact
    value: 'false'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.validate-c-s-r-f-token
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 276
      end_line: 276
      status: exact
    value: redacted
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.endpoint.id
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 278
      end_line: 278
      status: exact
    value: togglz
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.endpoint.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 279
      end_line: 279
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.endpoint.sensitive
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 280
      end_line: 280
      status: exact
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.endpoint.collection
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 281
      end_line: 281
      status: exact
    value: ${TOGGLE_COLLECTION:feature-toggle}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-080
  - key: logging.pattern.console
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 284
      end_line: 284
      status: exact
    value: '{"timestamp":"%d{ISO8601}","trace_id":"%X{trace_id}","span_id":"%X{span_id}","trace_flags":"%X{trace_flags}","parentspanid":"%X{span_id}","message":"%m"}%n'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.org.springframework.web
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 288
      end_line: 288
      status: exact
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.org.springframework.data.mongodb.core.MongoTemplate
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 292
      end_line: 292
      status: exact
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.com.albertsons.meitem.interceptor
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 296
      end_line: 296
      status: exact
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.com.albertsons.meitem.aspect
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 297
      end_line: 297
      status: exact
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.com.albertsons.meitem.service.bulkitemupload
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 299
      end_line: 299
      status: exact
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.com.albertsons.meitem.controller.item.bulkupload
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 302
      end_line: 302
      status: exact
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: azure.storage.connection-string
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 305
      end_line: 305
      status: exact
    value: redacted; placeholder AZURE_STORAGE_CONNECTION_STRING
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-082
  - key: azure.storage.blob-container-name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 306
      end_line: 306
      status: exact
    value: ${AZURE_BLOB_CONTAINER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-082
  - key: azure.storage.account-name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 307
      end_line: 307
      status: exact
    value: ${AZURE_ACCOUNT_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-082
  - key: azure.storage.account-key
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 308
      end_line: 308
      status: exact
    value: redacted; placeholder AZURE_ACCOUNT_KEY
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-082
  - key: getBPNFromDCATURL
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 310
      end_line: 310
      status: exact
    value: ${DCAT_BPN_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: dcatUpdateImageURL
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 311
      end_line: 311
      status: exact
    value: ${DCAT_UPDATE_IMAGE_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: getBPNFromAPIMURL
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 312
      end_line: 312
      status: exact
    value: ${GETBPNFROMAPIMURL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apim.url
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 316
      end_line: 316
      status: exact
    value: ${APIM_AUTH_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apim.clientId
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 317
      end_line: 317
      status: exact
    value: ${DCAT_CLIENTID}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apim.clientSecret
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 318
      end_line: 318
      status: exact
    value: redacted; placeholder DCAT_CLIENTSECRET
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apim.grantType
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 319
      end_line: 319
      status: exact
    value: ${GRANTTYPE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apimApiHeader.Ocp-Apim-Subscription-Key
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 321
      end_line: 321
      status: exact
    value: redacted; placeholder OCP_APIM_SUBSCRIPTION_KEY
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apimApiHeader.Client-ID
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 322
      end_line: 322
      status: exact
    value: ${CLIENT_ID}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: readonlySasToken
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 324
      end_line: 324
      status: exact
    value: redacted; placeholder IMAGE_READ_ONLY_SAS_TOKEN
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: adamUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 325
      end_line: 325
      status: exact
    value: ${ADAM_IMAGE_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: vendorApi.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 328
      end_line: 328
      status: exact
    value: ${MEVENDAPI_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: liquibase.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 333
      end_line: 333
      status: exact
    value: ${LIQUIBASE_MONGODB_USER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: liquibase.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 334
      end_line: 334
      status: exact
    value: redacted; placeholder LIQUIBASE_MONGODB_PWD
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: gitHubWorkflowUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 357
      end_line: 357
      status: exact
    value: ${GIT_HUB_WORKFLOW_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-085
  - key: gitHubJobsUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 358
      end_line: 358
      status: exact
    value: ${GIT_HUB_JOBS_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-085
  - key: gitHubToken
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 359
      end_line: 359
      status: exact
    value: redacted; placeholder GIT_HUB_TOKEN
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-085
  - key: security.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 362
      end_line: 362
      status: exact
    value: ${SECURITY_ENABLED:false}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: async.executor.corePoolSize
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 365
      end_line: 365
      status: exact
    value: ${ASYNC_CORE_POOL_SIZE:5}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: async.executor.maxPoolSize
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 366
      end_line: 366
      status: exact
    value: ${ASYNC_MAX_POOL_SIZE:20}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: async.executor.queueCapacity
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 367
      end_line: 367
      status: exact
    value: ${ASYNC_QUEUE_CAPACITY:25}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: saveDraft.retry.maxAttempts
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 377
      end_line: 377
      status: exact
    value: ${SAVEDRAFT_RETRY_MAX_ATTEMPTS:4}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: saveDraft.retry.delay
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 378
      end_line: 378
      status: exact
    value: ${SAVEDRAFT_RETRY_DELAY:50}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: jdbc.datasource.driver-class-name
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 382
      end_line: 382
      status: exact
    value: com.ibm.db2.jcc.DB2Driver
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.datasource.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 383
      end_line: 383
      status: exact
    value: redacted; placeholder DB2_PWD
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.datasource.url
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 384
      end_line: 384
      status: exact
    value: ${DB2_HOST}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.datasource.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 386
      end_line: 386
      status: exact
    value: ${DB2_USERNAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.datasource.schema
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 387
      end_line: 387
      status: exact
    value: ${DB2_SCHEMA}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.hikari.minimum-idle
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 389
      end_line: 389
      status: exact
    value: ${CON_POOL_MIN_IDLE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.hikari.maximum-pool-size
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 390
      end_line: 390
      status: exact
    value: ${CON_POOL_MAX_SIZE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.hikari.connection-timeout
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 391
      end_line: 391
      status: exact
    value: ${CON_POOL_TIME_OUT}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.hikari.keepalive-time
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 392
      end_line: 392
      status: exact
    value: ${CON_POOL_KEEP_ALIVE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: sellingattributes.files.max-file-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 399
      end_line: 399
      status: exact
    value: ${IMAGE_MAX_FILE_SIZE:5MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-088
  - key: sellingattributes.files.max-request-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 400
      end_line: 400
      status: exact
    value: ${IMAGE_MAX_FILE_REQUEST_SIZE:50MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-088
  - key: ingredientattributes.files.max-file-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 407
      end_line: 407
      status: exact
    value: ${INGREDIENT_ATTRIBUTES_FILES_MAX_FILE_SIZE:25MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-088
  - key: distributionspreadsheet.files.max-file-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range:
      start_line: 415
      end_line: 415
      status: exact
    value: ${DISTRIBUTION_SPREADSHEET_FILES_MAX_FILE_SIZE:25MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-088
  - key: spring.security.oauth2.client.registration.aad.client-id
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 1
      end_line: 1
      status: exact
    value: ${AZURE_CLIENT_ID}
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.client-secret
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 2
      end_line: 2
      status: exact
    value: redacted; placeholder AZURE_CLIENT_SECRET
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.client-name
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 3
      end_line: 3
      status: exact
    value: Meitem-service
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.authorization-grant-type
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 4
      end_line: 4
      status: exact
    value: authorization_code
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.client-authentication-method
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 5
      end_line: 5
      status: exact
    value: client_secret_basic
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.scope
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 6
      end_line: 6
      status: exact
    value: openid
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.provider.aad.issuer-uri
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 7
      end_line: 7
      status: exact
    value: ${AZURE_ISSUER_URI}
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.provider.aad.user-name-attribute
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 8
      end_line: 8
      status: exact
    value: name
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.redirect-uri
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 9
      end_line: 9
      status: exact
    value: ${REDIRECT_URI}
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: azure.aad.grant-type
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 11
      end_line: 11
      status: exact
    value: ${GRANT_TYPE:authorization_code}
    resolution: repository_default_applies_when_variable_unset
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: azure.token.uri
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range:
      start_line: 12
      end_line: 12
      status: exact
    value: ${AZURE_TOKEN_URI}
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  key_counts_by_provenance:
    repo_owned: 88
    config_server_local_equivalent: 0
    unresolved: 74
  conflicts: []
  inventory_exceptions: []
  validator_note: tools/validate_external_configuration_sources.py returned validated vacuously (external_configuration_sources is [])
  customer_statement: 'scope context comment: no Spring Cloud Config client; configuration supplied through environment variables from the externally owned Helm configmap'
  evidence:
  - EV-A-004
```

```yaml
configuration_files_B:
- file: source/src/main/resources/application.yml
  role: main application configuration
  text_owner_topic: B
  literal: 96
  placeholder_with_default: 47
  placeholder_without_default: 75
  total_leaf_keys: 218
- file: source/src/main/resources/application-oauth2.properties
  role: conditional OAuth2 client configuration (@PropertySource)
  text_owner_topic: B
  literal: 5
  placeholder_with_default: 1
  placeholder_without_default: 5
  total_leaf_keys: 11
  evidence_ref: EV-B-089
- file: source/src/main/resources/ESAPI.properties
  role: ESAPI library configuration
  text_owner_topic: B
  literal: 13
  placeholder_with_default: 0
  placeholder_without_default: 0
  total_leaf_keys: 13
  evidence_ref: EV-B-090
- file: source/src/main/resources/division.service.properties
  role: '@PropertySource for DivisionMasterDataServiceImpl'
  text_owner_topic: B
  literal: 1
  placeholder_with_default: 0
  placeholder_without_default: 0
  total_leaf_keys: 1
  evidence_ref: EV-B-091
- file: source/src/main/resources/errorMessages.properties
  role: error message catalog (keys counted only)
  text_owner_topic: B
  literal: 84
  placeholder_with_default: 0
  placeholder_without_default: 0
  total_leaf_keys: 84
- file: source/src/main/resources/item.query.properties
  role: SQL query properties (keys counted only)
  text_owner_topic: C
  literal: 3
  placeholder_with_default: 0
  placeholder_without_default: 6
  total_leaf_keys: 9
- file: source/src/main/resources/itemv1.query.properties
  role: SQL query properties loaded by @PropertySource on ItemDB2Repository (keys counted only)
  text_owner_topic: C
  literal: 3
  placeholder_with_default: 0
  placeholder_without_default: 7
  total_leaf_keys: 10
- file: source/src/main/resources/sql/itemcost.query.properties
  role: SQL query properties (keys counted only)
  text_owner_topic: C
  literal: 2
  placeholder_with_default: 0
  placeholder_without_default: 0
  total_leaf_keys: 2
- file: source/src/main/resources/sql/itemdetail.properties
  role: SQL query properties loaded by @PropertySource on ItemDB2Repository (keys counted only)
  text_owner_topic: C
  literal: 3
  placeholder_with_default: 0
  placeholder_without_default: 0
  total_leaf_keys: 3
- file: source/src/main/resources/Enrichment/lookup.yml
  role: image type lookup loaded by @PropertySource on ImageDQConfig
  text_owner_topic: B
  literal: 25
  placeholder_with_default: 0
  placeholder_without_default: 0
  total_leaf_keys: 25
- file: source/src/main/resources/Enrichment/DQRuleMessages.yml
  role: DQ rule messages loaded by @PropertySource on ImageDQConfig
  text_owner_topic: B
  literal: 4
  placeholder_with_default: 0
  placeholder_without_default: 0
  total_leaf_keys: 4
- file: source/src/test/resources/application-test.yml
  role: test configuration (src/test/resources)
  text_owner_topic: B
  literal: 99
  placeholder_with_default: 14
  placeholder_without_default: 0
  total_leaf_keys: 113
  evidence_ref: EV-B-092
```

```yaml
absent_configuration_keys:
- {key: server.shutdown, present_in_main_configuration: false, note: 'not_set; Boot 3.2.0 metadata default immediate, Boot 3.4.12 metadata default graceful; the 3.3.x artifact is not cached locally', scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.lifecycle.timeout-per-shutdown-phase, present_in_main_configuration: false, note: not_set; metadata default 30s, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: server.tomcat.threads, present_in_main_configuration: false, note: not_set (no server.tomcat.threads.max / min-spare), scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: server.tomcat.connection-timeout, present_in_main_configuration: false, note: not_set; the only connection-timeout keys are the commented spring hikari key and jdbc.hikari.connection-timeout, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: server.tomcat.max-connections, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: server.tomcat.accept-count, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: server.tomcat.keep-alive-timeout, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.mvc.async.request-timeout, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.data.mongodb, present_in_main_configuration: false, note: not_set; Mongo is configured through custom mongodb.primary/secondary.* keys, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- key: spring.datasource
  present_in_main_configuration: false
  note: not_set; spring.datasource and spring hikari keys are commented out; DB2 uses custom jdbc.* keys
  scan_basis: yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)
  commented_lines: {file: source/src/main/resources/application.yml, start_line: 78, end_line: 83}
- {key: spring.task.execution, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.task.scheduling, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.threads.virtual.enabled, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.server.port, present_in_main_configuration: false, note: not_set; actuator shares the application port and context path, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.endpoint.health.probes.enabled, present_in_main_configuration: false, note: not_set; the deprecated alias management.health.probes.enabled is set instead, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.endpoint.health.group, present_in_main_configuration: false, note: not_set; no custom liveness/readiness group membership, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.endpoint.health.show-details, present_in_main_configuration: false, note: not_set; management.health.show-details is set instead, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.endpoint.health.status.http-mapping, present_in_main_configuration: false, note: not_set; management.health.status.http-mapping is set instead, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.prometheus.metrics.export, present_in_main_configuration: false, note: not_set; Boot 2 key names management.metrics.export.prometheus.* are set instead, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.tracing, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.otlp, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.metrics.tags.region, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: management.metrics.tags.zone, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.cloud, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.config.import, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: resilience4j, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.application.name, present_in_main_configuration: false, note: 'not_set; referenced as ${spring.application.name} in management.metrics.tags.application and info.application.name', scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.jpa.open-in-view, present_in_main_configuration: false, note: not_set, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.graphql.path, present_in_main_configuration: false, note: not_set (framework default path), scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: spring.codec.max-in-memory-size, present_in_main_configuration: false, note: not_set; custom webclient.max-in-memory-size is used instead, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- {key: logging.config, present_in_main_configuration: false, note: not_set; no logback*.xml or log4j2*.xml in main resources, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
- key: spring.mail
  present_in_main_configuration: false
  note: not_set; commented out
  scan_basis: yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)
  commented_lines: {file: source/src/main/resources/application.yml, start_line: 64, end_line: 77}
- {key: spring.liquibase, present_in_main_configuration: false, note: not_set; custom liquibase.* keys, scan_basis: 'yaml.compose/properties flatten of all 11 main config files under source/src/main/resources (os.walk, excluding .git/build/.gradle/target/out)'}
```

```yaml
boot_property_binding_notes:
  metadata_basis: META-INF/spring-configuration-metadata.json of spring-boot-actuator-autoconfigure and spring-boot-autoconfigure 3.2.0 and 3.4.12 jars in the local Maven cache (3.3.x jars not cached); both versions agree for every row below except server.shutdown.
  entries:
  - {key: management.health.show-details, metadata_status: not_a_boot_property, boot_property: management.endpoint.health.show-details (default never), evidence_ref: EV-B-063}
  - {key: management.health.status.http-mapping.*, metadata_status: not_a_boot_property, boot_property: management.endpoint.health.status.http-mapping, evidence_ref: EV-B-063}
  - {key: management.health.probes.enabled, metadata_status: deprecated_alias_without_error_level, boot_property: management.endpoint.health.probes.enabled (default false), evidence_ref: EV-B-063}
  - {key: management.metrics.export.prometheus.enabled / step, metadata_status: deprecated_error_level, boot_property: management.prometheus.metrics.export.enabled (default true) / step (default 1m), evidence_ref: EV-B-064}
  - {key: management.metrics.tags.*, metadata_status: 'bound_map (deprecated in 3.2.0 metadata, not deprecated in 3.4.12)', boot_property: management.metrics.tags, evidence_ref: EV-B-064}
  - {key: management.metrics.enable.* / distribution.*, metadata_status: bound_map, boot_property: same, evidence_ref: EV-B-064}
  - {key: management.info.env.enabled, metadata_status: bound (default false), boot_property: same, evidence_ref: EV-B-064}
  - {key: server.max-http-request-header-size, metadata_status: bound (default 8KB), boot_property: same, evidence_ref: EV-B-061}
  - {key: spring.profiles.active, metadata_status: 'type java.util.List<java.lang.String>; repository supplies a nested map (value, env)', boot_property: same, evidence_ref: EV-B-068}
  - {key: spring.graphql.graphiql.enabled, metadata_status: bound (default false), boot_property: same, evidence_ref: EV-B-068}
  - {key: server.shutdown (absent), metadata_status: default immediate in 3.2.0 metadata; default graceful in 3.4.12 metadata, boot_property: server.shutdown, evidence_ref: EV-B-061}
  - {key: spring.lifecycle.timeout-per-shutdown-phase (absent), metadata_status: default 30s in both, boot_property: same, evidence_ref: EV-B-061}
```

```yaml
env_placeholder_catalog:
  file: source/src/main/resources/application.yml
  placeholder_occurrences: 122
  distinct_names: 114
  without_default: 75
  with_default: 47
  entries:
  - {name: spring.application.name, key: management.metrics.tags.application, line: 36, has_default: false, default: none}
  - {name: spring.application.name, key: info.application.name, line: 57, has_default: false, default: none}
  - {name: DB2_SCHEMA, key: sql.schema, line: 60, has_default: false, default: none}
  - {name: BOOTSTRAP_SERVER, key: spring.kafka.bootstrap-servers, line: 90, has_default: false, default: none}
  - {name: DB2_SCHEMA, key: spring.jpa.properties.hibernate.default_schema, line: 99, has_default: false, default: none}
  - {name: GLOBAL_MAX_FILE_SIZE, key: spring.servlet.multipart.max-file-size, line: 104, has_default: true, default: 100MB}
  - {name: GLOBAL_MAX_FILE_REQUEST_SIZE, key: spring.servlet.multipart.max-request-size, line: 105, has_default: true, default: 5000MB}
  - {name: ENV_PROFILE, key: spring.profiles.active.value, line: 108, has_default: true, default: dev}
  - {name: ENV_AUDITLOG_PROFILE, key: spring.profiles.active.env, line: 109, has_default: true, default: dev}
  - {name: IMAGE_CONTAINER_URL, key: blobStorageUrl, line: 114, has_default: false, default: none}
  - {name: IMAGE_CONTAINER_NAME, key: blobContainer, line: 115, has_default: false, default: none}
  - {name: IMAGE_VIEW_SAS_TOKEN, key: sasToken, line: 116, has_default: false, default: none}
  - {name: MONGODB_URL_PREFIX, key: mongodb.primary.urlPrefix, line: 120, has_default: false, default: none}
  - {name: MONGODB_NAME, key: mongodb.primary.name, line: 121, has_default: false, default: none}
  - {name: MONGODB_HOST, key: mongodb.primary.host, line: 122, has_default: false, default: none}
  - {name: MONGODB_USER_NAME, key: mongodb.primary.username, line: 123, has_default: false, default: none}
  - {name: MONGODB_PWD, key: mongodb.primary.password, line: 124, has_default: false, default: none}
  - {name: MONGODB_URL_PREFIX, key: mongodb.secondary.urlPrefix, line: 126, has_default: false, default: none}
  - {name: MONGODB_NAME_SECONDARY, key: mongodb.secondary.name, line: 127, has_default: false, default: none}
  - {name: MONGODB_HOST, key: mongodb.secondary.host, line: 128, has_default: false, default: none}
  - {name: MONGODB_USER_NAME_SECONDARY, key: mongodb.secondary.username, line: 129, has_default: false, default: none}
  - {name: MONGODB_PWD_SECONDARY, key: mongodb.secondary.password, line: 130, has_default: false, default: none}
  - {name: MEITEM_USER_ID, key: meitem.userId, line: 138, has_default: true, default: MSP001}
  - {name: MEITEM_SERVICE_BASE_URL, key: meitem.service.baseUrl, line: 140, has_default: false, default: none}
  - {name: MEITEM_BATCH_BASEURL, key: meitem.batch.baseurl, line: 142, has_default: false, default: none}
  - {name: WEBCLIENT_BUFFERSIZE, key: meitem.batch.buffersize, line: 143, has_default: false, default: none}
  - {name: BATCH_SERVICE_TO_SERVICE_BASE_URL, key: meitem.batch.serviceToServiceBaseUrl, line: 145, has_default: true, default: ''}
  - {name: LEGACY_SERVICE_TO_SERVICE_BASE_URL, key: meitem.legacy.legacyServiceToServiceBaseUrl, line: 147, has_default: true, default: ''}
  - {name: MEITEM_API_BASE_URL, key: meitem.api.baseUrl, line: 149, has_default: true, default: ''}
  - {name: MEITEM_ENRICHMENTGATEWAY_BASEURL, key: meitem.enrichmentgateway.baseurl, line: 151, has_default: true, default: ''}
  - {name: MEITEM_ENRICHMENTGATEWAY_LATESTURL, key: meitem.enrichmentgateway.latesturl, line: 152, has_default: true, default: ''}
  - {name: WEBCLIENT_BUFFERSIZE, key: meitem.enrichmentgateway.buffersize, line: 153, has_default: false, default: none}
  - {name: MEITEM_EG_SANITIZATION_EXCLUDED_SOURCES, key: meitem.enrichmentgateway.sanitization.excluded-sources, line: 155, has_default: true, default: LABELINSIGHTS}
  - {name: MEITEM_EG_SANITIZATION_EXEMPT_SECTIONS, key: meitem.enrichmentgateway.sanitization.exempt-sections, line: 156, has_default: true, default: allergens}
  - {name: MEITEM_EG_SANITIZATION_GTIN_GLN_IDENTIFIER, key: meitem.enrichmentgateway.sanitization.gtin-gln-identifier, line: 157, has_default: true, default: gtinGlnIdentifier}
  - {name: MEITEM_EG_SANITIZATION_CORE_SECTION, key: meitem.enrichmentgateway.sanitization.core-section, line: 158, has_default: true, default: core}
  - {name: MEITEM_EG_SANITIZATION_PRESERVED_CORE_FIELDS, key: meitem.enrichmentgateway.sanitization.preserved-core-fields, line: 159, has_default: true, default: 'gtin,upc,upcType,isForConsumerResale'}
  - {name: MEITEM_IMT_BASEURL, key: meitem.imt.baseurl, line: 161, has_default: true, default: ''}
  - {name: WEBCLIENT_BUFFERSIZE, key: meitem.imt.buffersize, line: 162, has_default: true, default: ''}
  - {name: MEITEM_TOPIC_NAME, key: meitem.kafka.producer.topic, line: 169, has_default: false, default: none}
  - {name: PUBLISHER_USER_NAME, key: meitem.kafka.producer.username, line: 170, has_default: false, default: none}
  - {name: PUBLISHER_PASSWORD, key: meitem.kafka.producer.password, line: 171, has_default: false, default: none}
  - {name: MEITEM_OPTIVA_TOPIC_NAME, key: meitem.kafka.producer.optiva.topic, line: 173, has_default: false, default: none}
  - {name: SECURITY_MECHANISM, key: meitem.kafka.security.mechanism, line: 197, has_default: false, default: none}
  - {name: SECURITY_PROTOCOL, key: meitem.kafka.security.protocol, line: 198, has_default: false, default: none}
  - {name: SECURITY_LOGIN_MODULE, key: meitem.kafka.security.login.module, line: 200, has_default: false, default: none}
  - {name: BOOTSTRAP_SERVER, key: meitem.kafka.bootstrap.server, line: 207, has_default: false, default: none}
  - {name: MEITEM_UI_URL, key: meitem.app.url, line: 209, has_default: false, default: none}
  - {name: NEW_AUTH_TOKEN_HEADER, key: meitem.token.header, line: 211, has_default: false, default: none}
  - {name: VALIDATION_EXCLUSION_URLS, key: meitem.token.validation-exclude, line: 212, has_default: false, default: none}
  - {name: FORBIDDEN_URLS, key: meitem.forbidden.urls, line: 214, has_default: true, default: ''}
  - {name: WORKFLOW_SERVICE_URL, key: meitem.workflow.baseUrl, line: 216, has_default: false, default: none}
  - {name: PARTNER_POD_URL, key: meitem.partnerpod.baseUrl, line: 230, has_default: false, default: none}
  - {name: PARTNER_POD_SUBSCRIPTION_KEY, key: meitem.partnerpod.subscriptionKey, line: 232, has_default: false, default: none}
  - {name: DISCONTINUED_ELIGIBLE_ITEM_TYPES, key: meitem.lifecycle.discontinued.eligible-item-types, line: 235, has_default: true, default: 'RSLE,EXPN,INGR'}
  - {name: COMPLIANCE_MANDATORY_PRE_CIC_STATUSES, key: meitem.compliance.mandatory-questions.pre-cic-workflow-statuses, line: 238, has_default: false, default: none}
  - {name: WEBCLIENT_MAX_IN_MEMORY_SIZE, key: webclient.max-in-memory-size, line: 240, has_default: false, default: none}
  - {name: GDSN_BASEURL, key: 1ws.gdsn.baseUrl, line: 243, has_default: false, default: none}
  - {name: APP_ID, key: 1ws.gdsn.appId, line: 245, has_default: false, default: none}
  - {name: APP_SECRET, key: 1ws.gdsn.appSecret, line: 248, has_default: false, default: none}
  - {name: ITEM_LOCK_TIMEOUT, key: item.lock.duration, line: 256, has_default: false, default: none}
  - {name: ITEM_LOCK_SCHDLR_CRON, key: item.lock.cron-expression, line: 257, has_default: false, default: none}
  - {name: BULKUPLOAD_ROW_LIMIT, key: item.bulk-row-limit, line: 258, has_default: true, default: '101'}
  - {name: ITEM_DATA_SOURCE, key: simsdatasource, line: 259, has_default: false, default: none}
  - {name: VENDOR_API, key: vendor.environment, line: 262, has_default: false, default: none}
  - {name: VENDOR_LIST, key: vendor.vendorList, line: 263, has_default: true, default: vendorList}
  - {name: VENDOR_API_VERSION, key: vendor.x-api-version, line: 264, has_default: true, default: '1'}
  - {name: MEVEND_API_URL, key: vendor.baseUrl, line: 265, has_default: false, default: none}
  - {name: VENDOR_MAX_RECORDS, key: vendor.maxRecords, line: 266, has_default: false, default: none}
  - {name: TOGGLE_COLLECTION, key: togglz.endpoint.collection, line: 281, has_default: true, default: feature-toggle}
  - {name: AZURE_STORAGE_CONNECTION_STRING, key: azure.storage.connection-string, line: 305, has_default: false, default: none}
  - {name: AZURE_BLOB_CONTAINER_NAME, key: azure.storage.blob-container-name, line: 306, has_default: false, default: none}
  - {name: AZURE_ACCOUNT_NAME, key: azure.storage.account-name, line: 307, has_default: false, default: none}
  - {name: AZURE_ACCOUNT_KEY, key: azure.storage.account-key, line: 308, has_default: false, default: none}
  - {name: DCAT_BPN_URL, key: getBPNFromDCATURL, line: 310, has_default: false, default: none}
  - {name: DCAT_UPDATE_IMAGE_URL, key: dcatUpdateImageURL, line: 311, has_default: false, default: none}
  - {name: GETBPNFROMAPIMURL, key: getBPNFromAPIMURL, line: 312, has_default: false, default: none}
  - {name: APIM_AUTH_URL, key: apim.url, line: 316, has_default: false, default: none}
  - {name: DCAT_CLIENTID, key: apim.clientId, line: 317, has_default: false, default: none}
  - {name: DCAT_CLIENTSECRET, key: apim.clientSecret, line: 318, has_default: false, default: none}
  - {name: GRANTTYPE, key: apim.grantType, line: 319, has_default: false, default: none}
  - {name: OCP_APIM_SUBSCRIPTION_KEY, key: apimApiHeader.Ocp-Apim-Subscription-Key, line: 321, has_default: false, default: none}
  - {name: CLIENT_ID, key: apimApiHeader.Client-ID, line: 322, has_default: false, default: none}
  - {name: IMAGE_READ_ONLY_SAS_TOKEN, key: readonlySasToken, line: 324, has_default: false, default: none}
  - {name: ADAM_IMAGE_URL, key: adamUrl, line: 325, has_default: false, default: none}
  - {name: MEVENDAPI_URL, key: vendorApi.baseUrl, line: 328, has_default: false, default: none}
  - {name: PERMISSION_URI_WITHOUT_QP, key: vendorApi.permissionUri, line: 329, has_default: true, default: ''}
  - {name: PERMISSION_VERSION, key: vendorApi.permissionVersion, line: 330, has_default: false, default: none}
  - {name: LIQUIBASE_MONGODB_USER_NAME, key: liquibase.username, line: 333, has_default: false, default: none}
  - {name: LIQUIBASE_MONGODB_PWD, key: liquibase.password, line: 334, has_default: false, default: none}
  - {name: SPI_API_CONSUMERS, key: spiApiConsumers, line: 355, has_default: false, default: none}
  - {name: GIT_HUB_WORKFLOW_URL, key: gitHubWorkflowUrl, line: 357, has_default: true, default: ''}
  - {name: GIT_HUB_JOBS_URL, key: gitHubJobsUrl, line: 358, has_default: true, default: ''}
  - {name: GIT_HUB_TOKEN, key: gitHubToken, line: 359, has_default: true, default: ''}
  - {name: SECURITY_ENABLED, key: security.enabled, line: 362, has_default: true, default: 'false'}
  - {name: ASYNC_CORE_POOL_SIZE, key: async.executor.corePoolSize, line: 365, has_default: true, default: '5'}
  - {name: ASYNC_MAX_POOL_SIZE, key: async.executor.maxPoolSize, line: 366, has_default: true, default: '20'}
  - {name: ASYNC_QUEUE_CAPACITY, key: async.executor.queueCapacity, line: 367, has_default: true, default: '25'}
  - {name: SCHEMA_VALIDATION_COLLECTION, key: schema.collection, line: 370, has_default: true, default: schema_validations}
  - {name: MAINTAIN_METADATA_COLLECTION, key: maintain.metadata.collection, line: 373, has_default: true, default: maintain_metadata}
  - {name: SAVEDRAFT_RETRY_MAX_ATTEMPTS, key: saveDraft.retry.maxAttempts, line: 377, has_default: true, default: '4'}
  - {name: SAVEDRAFT_RETRY_DELAY, key: saveDraft.retry.delay, line: 378, has_default: true, default: '50'}
  - {name: DB2_PWD, key: jdbc.datasource.password, line: 383, has_default: false, default: none}
  - {name: DB2_HOST, key: jdbc.datasource.url, line: 384, has_default: false, default: none}
  - {name: DB2_USERNAME, key: jdbc.datasource.username, line: 386, has_default: false, default: none}
  - {name: DB2_SCHEMA, key: jdbc.datasource.schema, line: 387, has_default: false, default: none}
  - {name: CON_POOL_MIN_IDLE, key: jdbc.hikari.minimum-idle, line: 389, has_default: false, default: none}
  - {name: CON_POOL_MAX_SIZE, key: jdbc.hikari.maximum-pool-size, line: 390, has_default: false, default: none}
  - {name: CON_POOL_TIME_OUT, key: jdbc.hikari.connection-timeout, line: 391, has_default: false, default: none}
  - {name: CON_POOL_KEEP_ALIVE, key: jdbc.hikari.keepalive-time, line: 392, has_default: false, default: none}
  - {name: IMAGE_MAX_FILE_SIZE, key: sellingattributes.files.max-file-size, line: 399, has_default: true, default: 5MB}
  - {name: IMAGE_MAX_FILE_REQUEST_SIZE, key: sellingattributes.files.max-request-size, line: 400, has_default: true, default: 50MB}
  - {name: INGREDIENT_ATTRIBUTES_FILES_ALLOWED_SECTIONS, key: ingredientattributes.files.allowed-sections, line: 404, has_default: true, default: 'Organic Certificates,Oil Question,Others,Additional Documents'}
  - {name: INGREDIENT_ATTRIBUTES_FILES_ALLOWED_FILE_EXTENSIONS_ADDITIONAL_DOCUMENTS, key: ingredientattributes.files.allowed-file-extensions-additional-documents, line: 405, has_default: true, default: 'pdf,jpeg,jpg,xls,xlsx,csv,doc,docx'}
  - {name: INGREDIENT_ATTRIBUTES_FILES_ALLOWED_FILE_EXTENSIONS, key: ingredientattributes.files.allowed-file-extensions, line: 406, has_default: true, default: pdf}
  - {name: INGREDIENT_ATTRIBUTES_FILES_MAX_FILE_SIZE, key: ingredientattributes.files.max-file-size, line: 407, has_default: true, default: 25MB}
  - {name: INGREDIENT_ATTRIBUTES_FILES_MAX_FILE_COUNT_PER_SECTION, key: ingredientattributes.files.max-file-count-per-section, line: 408, has_default: true, default: '50'}
  - {name: DISTRIBUTION_SPREADSHEET_FILES_ALLOWED_SECTIONS, key: distributionspreadsheet.files.allowed-sections, line: 412, has_default: true, default: 'National,Regional,Distribution Spreadsheet'}
  - {name: DISTRIBUTION_SPREADSHEET_FILES_ALLOWED_FILE_EXTENSIONS_DISTRIBUTION_SPREADSHEET, key: distributionspreadsheet.files.allowed-file-extensions-distribution-spreadsheet, line: 413, has_default: true, default: 'xls,xlsx,xlsm,xlsb,xltx,xltm,csv'}
  - {name: DISTRIBUTION_SPREADSHEET_FILES_ALLOWED_FILE_EXTENSIONS, key: distributionspreadsheet.files.allowed-file-extensions, line: 414, has_default: true, default: 'xls,xlsx,xlsm,xlsb,xltx,xltm,csv'}
  - {name: DISTRIBUTION_SPREADSHEET_FILES_MAX_FILE_SIZE, key: distributionspreadsheet.files.max-file-size, line: 415, has_default: true, default: 25MB}
  - {name: DISTRIBUTION_SPREADSHEET_FILES_MAX_FILE_COUNT_PER_SECTION, key: distributionspreadsheet.files.max-file-count-per-section, line: 416, has_default: true, default: '50'}
```

```yaml
code_referenced_keys_not_in_repository_config:
  basis: comment-stripped scan of ${...} in @Value/@Scheduled/@Conditional* lines of main Java, compared with keys in application.yml, application-oauth2.properties, division.service.properties and the query .properties files
  count: 21
  entries:
  - {file: source/src/main/java/com/albertsons/meitem/configuration/ExecutionTimeAdvice.java, line: 14, key: aspect.enabled, has_default: true, default: 'true'}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 46, key: meitem.kafka.consumer.username, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 49, key: meitem.kafka.consumer.password, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 61, key: meitem.kafka.consumer.group.id, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 64, key: meitem.kafka.consumer.batch.size, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 67, key: meitem.kafka.consumer.concurrency, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 70, key: meitem.kafka.consumer.max.poll.records, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 73, key: meitem.kafka.consumer.session.timeout, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 76, key: meitem.kafka.consumer.poll.timeout, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 79, key: meitem.kafka.backoff.interval, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, line: 82, key: meitem.kafka.backoff.max_failure, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/LatencyPerformanceMonitorConfig.java, line: 42, key: loggable.classes, has_default: true, default: ''}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java, line: 24, key: mongodb.host, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java, line: 27, key: mongodb.name, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java, line: 63, key: AZURE_CLIENT_SECRET, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java, line: 66, key: AZURE_CLIENT_ID, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java, line: 69, key: REDIRECT_URI, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java, line: 33, key: meitem.kafka.producer.bulkitemupload.topic, has_default: false, default: none}
  - {file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java, line: 36, key: meitem.kafka.consumer.retry.max-attempts, has_default: true, default: '3'}
  - {file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java, line: 39, key: meitem.kafka.consumer.retry.delay-ms, has_default: true, default: '1000'}
  - {file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadKafkaProducerImpl.java, line: 26, key: meitem.kafka.producer.bulkitemupload.topic, has_default: false, default: none}
  note: Keys without defaults here resolve only from externally supplied properties (Spring relaxed binding maps environment variables such as MONGODB_HOST to mongodb.host). Beans gated by meitem.kafka.consumer.auto.start=true or security.enabled=true are inactive with repository defaults.
```

## Historical PCF References

No Pivotal Cloud Foundry configuration is present in enabled-domain files. Scan results are informational only.

```yaml
pcf_reference_scan:
  policy: grounding/exclusions/pcf-code-assessment-exclusion.md
  exclusion_behavior: historical_information_only; no assessment output
  scan_basis:
    roots:
    - source/ (all text files, including disabled-domain files counted as presence only)
    excluded_directories:
    - .git
    - .gradle
    - build
    - node_modules
    - out
    - target
    patterns:
    - manifest.yml / manifest.yaml (file name)
    - VCAP_
    - cloudfoundry
    - CloudFoundry
    - pivotal
    - Pivotal
    - cf push
    - PCF (word-bounded, case-sensitive)
    - java-cfenv
  manifest_files: []
  hits: []
  result: no historical PCF references observed
  evidence:
  - EV-A-192
  - EV-A-003
```

```yaml
pcf_hints_B:
  scan: VCAP_|cloudfoundry|cf push|PCF|manifest.yml over build.gradle, settings.gradle, README.md and the main/test config files; plus VCAP/cloudfoundry scan of main Java
  config_and_build_hits: []
  readme_hits: 0
  main_java_hits: 0
  owner: topic A owns the repository-wide PCF scan
```

## Uncertainties

All evidence gaps and uncertainties from topics A-G, the composer adjustment and reconciliation records, and the unresolved items most relevant to Step 2.

```yaml
unresolved_items:
- ref: ARCH-CONFLICT-001
  type: architecture_conflict
  summary: IBM Db2 written by production code but not declared in approved context; route to architecture governance
  question: Is IBM Db2 (SIMS) the system of record for corporate item identity (CIC) or a downstream legacy synchronization target?
  refs:
  - UNC-C-004
- ref: EG-G-001
  type: evidence_gap
  summary: Deployed Kubernetes/Helm probe configuration (paths, ports, periods, thresholds, terminationGracePeriodSeconds, preStop) is externally owned; deployment_configuration disabled; no deployed state inferred
- ref: EG-G-002
  type: evidence_gap
  summary: 'VALIDATION_EXCLUSION_URLS value unresolved: whether JwtTokenFilter (and its Togglz Mongo lookup) runs on management probe paths'
- ref: ibm-db2
  type: dependency_standard_gap
  summary: No registry entry; Db2 controls not_assessed_until_governance_resolved
- ref: togglz-mongodb-feature-flags
  type: dependency_standard_gap
  summary: No registry entry
- ref: liquibase-mongodb
  type: dependency_standard_gap
  summary: No registry entry
- ref: graphql
  type: dependency_standard_gap
  summary: No registry entry
- ref: databricks
  type: scope_entry_blocked
  summary: Noncanonical shared-service key (SCOPE-006); entry blocked and routed to architecture governance; no production use observed
- ref: elasticsearch
  type: scope_entry_blocked
  summary: Noncanonical shared-service key (SCOPE-006); entry blocked and routed to architecture governance; no production use observed
- ref: kafka-infrastructure
  type: unresolved_infrastructure_fact
  summary: Deployed Kafka topology, mirroring, offset translation, regional bootstrap values and Atlas zones/shards are external evidence (deployed_topology_verified false)
```

```yaml
composer_adjustments:
- id: ADJ-001
  what: 'scenario_policies.rule_006_predicates_against_context[authoritative_azure-sql_present]: draft placeholder wording in observed and result (awaiting topic C) replaced with the topic C outcome and result satisfied'
  why: Topic C confirmed the Db2 role facts; the predicate concerns Azure SQL only (K14); stale draft wording removed
  evidence:
  - EV-A-150
  - EV-C-033
  - EV-C-035
- id: ADJ-002
  what: 'relational_store_policy_text.repository_relational_signals.role: draft placeholder value (awaiting topic C) replaced with the topic C outcome'
  why: Topic C confirmed Db2 production writes; K13/K14 applied
  evidence:
  - EV-C-033
  - EV-C-034
  - EV-C-035
- id: ADJ-003
  what: 'approved_kafka_context_D.repository_dependency_consistency: placeholder ''(from_topic_C)'' replaced with the topic C binding references'
  why: Placeholder resolved by topic C
  evidence:
  - EV-C-001
  - EV-C-003
```

```yaml
composer_reconciliations:
- id: RCN-001
  subject: Bulk item upload v1 hand-off
  topics:
  - D
  - E
  conflict: Topic E described the 202 path as asynchronous via Kafka (endpoint documentation text); topic D shows in-process @Async processing with dormant Kafka bulk beans
  resolution: Topic D is authoritative for the processing path; E's inbound_path_components handling and IN-E-002 notes reworded; EV-E-025 and EV-E-026 observations and ranges unchanged (they quote documentation text)
  evidence:
  - EV-D-026
  - EV-D-029
  - EV-E-025
  - EV-E-026
- id: RCN-002
  subject: kafka_scenario_inputs regional_processing_model
  topics:
  - A
  - D
  conflict: Topic D recorded value unresolved with evidence_status unresolved (no repository region awareness); topic A and the approved context give target multi_active
  resolution: Composed value multi_active with evidence_status approved_context (K15); topic D repository observation kept in repository_observation
  evidence:
  - EV-D-013
  - EV-A-020
  - EV-A-026
- id: RCN-003
  subject: kafka_scenario_inputs data-store fields marked from_topic_C by topic D
  topics:
  - C
  - D
  conflict: Topic D left application_database, azure_sql, cosmos_db, other_databases and mongodb_atlas provider facts as from_topic_C placeholders; topic C recorded Db2 role_classification as 'unresolved (UNC-C-004)'
  resolution: Composed from topic C evidence; Db2 role_classification recorded as unknown (K14) with the conflict and uncertainty references
  evidence:
  - EV-C-003
  - EV-C-033
  - EV-C-077
- id: RCN-004
  subject: Executor and async counts (K20)
  topics:
  - B
  - F
  conflict: none
  resolution: 'Topics B and F agree: 14 supplyAsync/runAsync sites (10 without executor), 31 parallel streams, 36 active @Async methods, AsyncConfigurer executor 5/20/25 not a bean, threadPoolExecutor bean core 10 / max 1000 / unbounded queue / 600 s await, static newFixedThreadPool(8); both scan bases kept'
  evidence:
  - EV-B-119
  - EV-B-128
  - EV-F-041
  - EV-F-043
  - EV-F-044
- id: RCN-005
  subject: Health and management facts (K21)
  topics:
  - B
  - G
  conflict: none in values; B and G both describe management exposure, probe keys and unbound show-details/status mapping keys
  resolution: 'Topic G wording used in ### Health and Probe Inventory; topic B evidence cited only as supporting evidence'
  evidence:
  - EV-G-019
  - EV-B-062
```

### Topic A Evidence Gaps and Uncertainties

```yaml
evidence_gaps_A:
- id: EG-A-001
  gap: Deployed Atlas zones, shards, electable nodes, quorum, and regional failover behavior
  owner: external (database platform)
  evidence:
  - EV-A-028
  - EV-A-162
- id: EG-A-002
  gap: Deployed regional Kafka clusters, topic mirroring state, offset translation and checkpoint state
  owner: external (Kafka platform)
  evidence:
  - EV-A-029
  - EV-A-162
- id: EG-A-003
  gap: Values of environment placeholders supplied by the externally owned Helm configmap (Mongo, Kafka, Db2, Blob, APIM endpoints and settings)
  owner: external (deployment configuration owner)
  evidence:
  - EV-A-004
  - EV-A-221
  - EV-A-220
- id: EG-A-004
  gap: 'Approval authenticity: metadata.approval_reference is not_provided; the Atlas validator does not verify approvals (approval_authenticity_verified false)'
  owner: architecture governance
  evidence:
  - EV-A-017
  - EV-A-195
- id: EG-A-005
  gap: Atlas source contract (current replica-set baseline) is described only by template instruction text
  owner: architecture governance
  evidence:
  - EV-A-024
- id: EG-A-006
  gap: AKS and Istio platform configuration (Helm deployment via a central workflow is external; deployment_configuration disabled)
  owner: external (platform)
  evidence:
  - EV-A-031
  - EV-A-002
- id: EG-A-007
  gap: APIM gateway policies and deployed API definitions (repository APIM definitions are presence-only under a disabled domain)
  owner: external (APIM platform)
  evidence:
  - EV-A-032
  - EV-A-002
- id: EG-A-008
  gap: JVM runtime version and container image runtime settings (context runtime_version unknown; container_build disabled)
  owner: external / disabled domain
  evidence:
  - EV-A-018
  - EV-A-199
- id: EG-A-009
  gap: 'External side effects are declared present: unknown with no types; repository-observed side effects are for topics D/E'
  owner: architecture governance
  evidence:
  - EV-A-051
- id: EG-A-010
  gap: Databricks and Elasticsearch external assessment references are not_provided
  owner: data platform / search platform teams
  evidence:
  - EV-A-043
  - EV-A-044
```

```yaml
uncertainties_A:
- id: UNC-A-001
  item: Role of the IBM Db2 datasource (db2DataSource, db2TransactionManager) relative to the declared authoritative state (mongodb)
  resolution_owner: topic C, then composer
  evidence:
  - EV-A-223
  - EV-A-220
  - EV-A-022
- id: UNC-A-002
  item: Kafka consumption is conditional on meitem.kafka.consumer.auto.start=true (matchIfMissing false) and the consumer keys in application.yml are commented out; production consumption status affects processing_model
  resolution_owner: topic D
  evidence:
  - EV-A-225
  - EV-A-226
  - EV-A-227
- id: UNC-A-003
  item: 'aks-istio capability match maps context execution_platform: aks to registry runtime_platform: aks (different key name, same value)'
  resolution_owner: composer
  evidence:
  - EV-A-018
  - EV-A-114
- id: UNC-A-004
  item: appgateway-glb scope entry is in_scope while platform expectation is not_expected and no ingress capability is declared
  resolution_owner: composer
  evidence:
  - EV-A-033
  - EV-A-050
- id: UNC-A-005
  item: Which disabled domain owns source/apim/** APIM API definitions (deployment_configuration or infrastructure_as_code); both are disabled, so presence-only handling is unaffected
  resolution_owner: composer
  evidence:
  - EV-A-002
- id: UNC-A-006
  item: spring.application.name is not defined in repository-owned production configuration while metrics tags reference it; spring.profiles.active is a mapping with value/env subkeys
  resolution_owner: topic B
  evidence:
  - EV-A-218
  - EV-A-217
- id: UNC-A-007
  item: assessment-domain-standard-registry-additions.yml is not referenced by any prompt, governance, tool, or doc file; it differs from the registry (kubernetes-deployment and helm-kustomize version 1.0.0 vs 1.1.0); the registry is the single authority
  resolution_owner: composer (informational)
  evidence:
  - EV-A-131
  - EV-A-123
  - EV-A-124
- id: UNC-A-008
  item: config-mirrors README is written for cart-service and has no effect because external_configuration_sources is []
  resolution_owner: composer (informational)
  evidence:
  - EV-A-193
  - EV-A-004
- id: UNC-A-009
  item: Qualification policy declares the top-level key 'purpose' twice (equivalent text)
  resolution_owner: composer (informational)
  evidence:
  - EV-A-179
- id: UNC-A-010
  item: Scope context finding_classification_output carries non_resiliency_allowed_priorities [P2, P3], which the schema does not declare (matches the policy report ordering of P2/P3 for non-resiliency)
  resolution_owner: composer
  evidence:
  - EV-A-007
  - EV-A-013
- id: UNC-A-011
  item: Atlas zones list eastus as an electable region for both zones although eastus is not a target application region (it is the source DR region)
  resolution_owner: composer (informational)
  evidence:
  - EV-A-025
  - EV-A-019
  - EV-A-020
- id: UNC-A-012
  item: assessment-context.md has an empty Assessment Goal
  resolution_owner: composer (informational)
  evidence:
  - EV-A-054
- id: UNC-A-013
  item: Governing prompt wording 'keep SQL authoritative-state precedence' is unqualified, while both policies name Azure SQL; Db2 precedence treatment is not specified
  resolution_owner: composer
  evidence:
  - EV-A-185
  - EV-A-159
  - EV-A-151
- id: UNC-A-014
  item: Context runtime_expectations grounding version vs registry jvm-runtime standard version
  resolution_owner: composer (informational)
  evidence:
  - EV-A-018
  - EV-A-116
```

### Topic B Evidence Gaps and Uncertainties

```yaml
evidence_gaps_B:
- id: EG-B-001
  description: Effective values of 75 application.yml placeholders without defaults (Mongo, DB2/Hikari pool sizes and timeouts, Kafka credentials, service base URLs, WEBCLIENT_MAX_IN_MEMORY_SIZE, ITEM_LOCK_* etc.) are supplied outside the repository (Helm configmap/secrets are externally owned).
  evidence_refs:
  - EV-B-087
  - EV-B-070
  - EV-B-076
- id: EG-B-002
  description: spring.application.name is not set in any repository config file; the application metric tag and info.application.name depend on an external SPRING_APPLICATION_NAME value.
  evidence_refs:
  - EV-B-064
  - EV-B-065
- id: EG-B-003
  description: Resolved runtime classpath versions (mixed explicit pins and BOM-managed versions, e.g. actuator-autoconfigure 3.3.11 vs plugin 3.3.4, micrometer-registry-prometheus 1.12.5 vs managed, starter-test 2.5.4) are not determined without a Gradle dependency resolution.
  evidence_refs:
  - EV-B-013
  - EV-B-009
  - EV-B-014
- id: EG-B-004
  description: 'Contents of internal libraries meitem-core and meitem-common-module (ItemFeatures enum, commonlib repositories/services) are not inspectable: artifacts absent from the local cache and repository.'
  evidence_refs:
  - EV-B-166
  - EV-B-167
- id: EG-B-005
  description: JVM runtime image, heap/GC flags, container memory/CPU limits and -javaagent attachment for opentelemetry/pyroscope live in disabled-domain or external artifacts (Dockerfile, CI, Helm); not evaluated.
  evidence_refs:
  - EV-B-015
- id: EG-B-006
  description: Production values of VALIDATION_EXCLUSION_URLS and FORBIDDEN_URLS, which determine which paths (including /management and /togglz-console) bypass JwtTokenFilter, are external.
  evidence_refs:
  - EV-B-074
  - EV-B-112
- id: EG-B-007
  description: Production ENV_PROFILE/ENV_AUDITLOG_PROFILE values and whether any Spring profile becomes active through the nested spring.profiles.active map are not determinable from the repository.
  evidence_refs:
  - EV-B-068
```

```yaml
uncertainties_B:
- id: UNC-B-001
  description: 'Boot 3.3.4 default for server.shutdown: cached metadata shows immediate in 3.2.0 and graceful in 3.4.12; the 3.3.x artifact is not cached. Expected immediate for 3.3.x (graceful became the default in 3.4), confidence medium.'
  evidence_refs:
  - EV-B-061
- id: UNC-B-002
  description: Binding behavior of spring.profiles.active supplied as a map (value/env) against the List<String> property type is not verified by execution; profile activation outcome unknown.
  evidence_refs:
  - EV-B-068
- id: UNC-B-003
  description: Whether Hibernate JPA auto-configuration initializes against the db2DataSource at startup (data-jpa starter present, spring.jpa.* keys set, no entities or JPA repositories) is not verified (topic C).
  evidence_refs:
  - EV-B-067
- id: UNC-B-004
  description: 'Trace-id sourcing: LoggingInterceptor uses the agent-shaded Span API from the libs jar on the application classpath; whether it reports real trace ids depends on agent attachment and class-loader delegation not evidenced in enabled domains.'
  evidence_refs:
  - EV-B-098
- id: UNC-B-005
  description: Whether spring-boot-devtools (runtimeOnly, not developmentOnly) is packaged into the boot jar and how it behaves at runtime is not verified without running the bootJar task.
  evidence_refs:
  - EV-B-004
- id: UNC-B-006
  description: 'Effective Prometheus export settings: Boot 2 key names management.metrics.export.prometheus.* are error-level deprecated in Boot 3 metadata; the effective step is expected to be the Boot default (1m) unless set elsewhere.'
  evidence_refs:
  - EV-B-064
- id: UNC-B-007
  description: With management.health.show-details and status.http-mapping placed outside the management.endpoint.health namespace, the effective health detail exposure and status mapping are expected to be Boot defaults; confirmed only by metadata, not by execution (topic G).
  evidence_refs:
  - EV-B-063
```

### Topic C Evidence Gaps and Uncertainties

```yaml
evidence_gaps_C:
- id: EG-C-001
  subject: External jars meitem-core 3.0.9.2 and meitem-common-module 1.5.3.8
  missing: sources for most Mongo document models (@Document, @Indexed, @Version, shard keys), repositories used for writes (TransientDistributionRepository, ItemWorkflowRepository, ItemCommunicationEventsRepository, EgAttributeSourceInfoRepository*, CommonItemConsumerUnitRepository), Db2 services ItemDB2ServiceV2/V3/V4, ItemRepository, MaintenanceService and any component-scanned configuration
  impact_on_inventory: unique indexes, version fields, Db2 SQL for CIC generation and SIMS writes are not observable; jars are not cached locally
  evidence_refs:
  - EV-C-030
  - EV-C-036
  - EV-C-061
  - EV-C-062
- id: EG-C-002
  subject: MongoDB connection URI
  missing: values of MONGODB_URL_PREFIX and MONGODB_HOST (scheme, replicaSet, retryWrites, w, readPreference, timeouts, maxPoolSize, appName, TLS)
  impact_on_inventory: effective driver options and observed provider remain unresolved
  evidence_refs:
  - EV-C-003
  - EV-C-011
- id: EG-C-003
  subject: Deployed Atlas topology and indexes
  missing: current replica set vs target Global Cluster, zones, shard keys, deployed unique and TTL indexes, Atlas Search index definitions
  impact_on_inventory: external evidence per Atlas-design External Validation
  evidence_refs:
  - EV-C-077
  - EV-C-086
- id: EG-C-004
  subject: Db2 deployment and constraints
  missing: Db2 HA/DR and regional topology, primary key/unique constraint on SSITMCDS.CORP_ITEM_CD, isolation level, JDBC URL properties in DB2_HOST
  impact_on_inventory: CIC uniqueness enforcement point and Db2 failure behavior across regions are unresolved
  evidence_refs:
  - EV-C-021
  - EV-C-035
- id: EG-C-005
  subject: Liquibase host/db keys
  missing: mongodb.host and mongodb.name have no configuration key; values depend on environment variables MONGODB_HOST/MONGODB_NAME
  impact_on_inventory: startup behavior of the Liquibase connection is unresolved
  evidence_refs:
  - EV-C-014
- id: EG-C-006
  subject: Unresolved operational values
  missing: ITEM_LOCK_TIMEOUT, ITEM_LOCK_SCHDLR_CRON, CON_POOL_* values, ITEM_DATA_SOURCE, SAVEDRAFT_RETRY_* overrides
  impact_on_inventory: lock expiry, pool sizes and read-source selection are unknown
  evidence_refs:
  - EV-C-021
  - EV-C-050
  - EV-C-054
  - EV-C-060
```

```yaml
uncertainties_C:
- id: UNC-C-001
  subject: Transaction participation of mongoTemplate
  detail: mongoTemplate is built with its own internal database factory while mongoTransactionManager binds sessions to the separate mongoDatabaseFactory bean; with SessionSynchronization.ALWAYS the template may start its own synchronized session instead of joining the manager session. Exact runtime behavior depends on Spring Data MongoDB resource-key equality and was not executed.
  confidence: low
  evidence_refs:
  - EV-C-004
  - EV-C-006
- id: UNC-C-002
  subject: NESTED propagation with MongoTransactionManager inside a Db2 transaction
  detail: updateLiveCollections requests NESTED on mongoTransactionManager; MongoTransactionManager does not provide savepoints, so the effective behavior (new Mongo transaction vs exception when a Mongo transaction is already active) depends on call context.
  confidence: medium
  evidence_refs:
  - EV-C-040
  - EV-C-041
- id: UNC-C-003
  subject: Boot auto-configuration back-off
  detail: Mongo and DataSource auto-configuration are expected to back off because user beans exist; HibernateJpaAutoConfiguration is expected to create an EntityManagerFactory over db2DataSource with no entities while JpaTransactionManager backs off. Not verified against the Boot 3.3.4 jar (not cached).
  confidence: medium
  evidence_refs:
  - EV-C-003
  - EV-C-020
  - EV-C-023
  - EV-C-026
- id: UNC-C-004
  subject: Role of Db2
  detail: Repository shows Db2 SIMS tables receiving inserts, updates and deletes during item creation, discontinued-division handling and maintenance, and CIC identity derived from Db2. The approved context declares MongoDB as authoritative state and does not list Db2. Whether Db2 is a transactional system of record for corporate item identity or a downstream legacy target needs architecture confirmation.
  confidence: medium
  evidence_refs:
  - EV-C-033
  - EV-C-035
  - EV-C-038
  - EV-C-045
- id: UNC-C-005
  subject: Write-site counts
  detail: Counts are a lower bound based on declared receiver types; writes inside external jars and through other receivers are not counted.
  confidence: medium
  evidence_refs:
  - EV-C-073
- id: UNC-C-006
  subject: Liquibase connection at startup
  detail: Whether MongoConnection.open blocks or fails startup when MongoDB is unreachable or when mongodb.host is unset depends on liquibase-mongodb and driver behavior.
  confidence: low
  evidence_refs:
  - EV-C-014
```

### Topic D Evidence Gaps and Uncertainties

```yaml
evidence_gaps_D:
- id: EG-D-001
  subject: Deployed values of BOOTSTRAP_SERVER, MEITEM_OPTIVA_TOPIC_NAME and MEITEM_TOPIC_NAME per region
  owner: external (Helm configmap, not in repository)
  needed_for: local-cluster affinity and origin-topic ownership under the target contract
  related_evidence:
  - EV-D-006
  - EV-D-007
  - EV-D-011
- id: EG-D-002
  subject: Deployed value of meitem.kafka.consumer.auto.start (and the consumer properties it requires)
  owner: external
  needed_for: confirming that the bulk consumer stays inactive in every region
  related_evidence:
  - EV-D-008
  - EV-D-029
  - EV-D-033
- id: EG-D-003
  subject: Kafka clusters, cluster links, mirror topics, permissions and offset translation
  owner: Kafka platform team (Kafka-design.md External Validation)
  needed_for: KAFKA-AA and KAFKA-ATLAS external items
  related_evidence: []
- id: EG-D-004
  subject: Broker version and IDEMPOTENT_WRITE permission for the producer principal
  owner: Kafka platform team
  needed_for: confirming the effect of the default enable.idempotence true
  related_evidence:
  - EV-D-015
- id: EG-D-005
  subject: Runtime state of Togglz feature MSP_OPTIVA_INTEGRATION (state store via togglz-mongodb)
  owner: external runtime data
  needed_for: whether the Optiva publish path is active
  related_evidence:
  - EV-D-022
- id: EG-D-006
  subject: Consumers of the Optiva topic and their identity or duplicate expectations
  owner: other repositories
  needed_for: downstream impact of null-key, header-free messages
  related_evidence:
  - EV-D-019
- id: EG-D-007
  subject: Idempotency semantics of workflow, legacy CIC and SIMS, Partner Pod email, batch, DCAT and meitem-api mutation endpoints
  owner: owning service teams
  needed_for: external_side_effects classification beyond unknown
  related_evidence:
  - EV-D-048
  - EV-D-049
  - EV-D-050
  - EV-D-059
  - EV-D-064
- id: EG-D-008
  subject: Deployed SECURITY_PROTOCOL and SECURITY_MECHANISM values (effect of the empty ssl.endpoint.identification.algorithm depends on protocol)
  owner: external
  needed_for: connection security posture of the producer
  related_evidence:
  - EV-D-009
  - EV-D-015
```

```yaml
uncertainties_D:
- id: UNC-D-001
  subject: Effective kafka-clients version
  detail: Explicit 3.9.1 is expected to win over the Boot-managed version with the dependency-management plugin defaults, but Gradle resolution was not executed; client defaults are recorded from 3.9.1.
  confidence: medium
- id: UNC-D-002
  subject: Spring Boot Kafka auto-configuration interplay
  detail: Back-off of Boot's producer factory and template, creation of a Boot KafkaAdmin bound to spring.kafka.bootstrap-servers, and absence of Boot client metrics on the custom factory are inferred from framework conditions, not executed.
  confidence: medium
- id: UNC-D-003
  subject: Async executor for the Optiva publish
  detail: Which executor runs @Async OptivaIntegrationServiceImpl and whether queued or in-flight publish tasks complete before the producer factory closes at shutdown (topic F/B own executor facts).
  confidence: low
- id: UNC-D-004
  subject: Retry scopes around mutating calls
  detail: Several Mongo save methods carry @Retryable (saveDraft.retry.*); whether any retried method body includes an external mutating call was not traced by topic D.
  confidence: low
- id: UNC-D-005
  subject: Dormant consumer activation
  detail: If auto.start were set true externally, startup would also need the consumer, backoff and bulk topic properties that are commented out in application.yml; their absence would fail property resolution unless supplied externally.
  confidence: medium
- id: UNC-D-006
  subject: Error propagation in sendEmailForSingleItem
  detail: WebClient errors are not RestClientException subtypes, so they escape the catch inside the @Async task; the async uncaught-exception handling is owned by topic F.
  confidence: medium
- id: UNC-D-007
  subject: kafka-streams class in a test import
  detail: source/src/test/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImplTest.java line 69 statically imports org.apache.kafka.streams.kstream.EmitStrategy.log while no kafka-streams dependency is declared; the transitive source was not resolved. Test-only, no production Kafka Streams use.
  confidence: medium
```

### Topic E Evidence Gaps and Uncertainties

```yaml
evidence_gaps_E:
- id: EG-E-001
  topic: endpoint resolution
  gap: Actual base URLs for all environment-supplied endpoint aliases (UA-E-001..022) are not in the repository; regional endpoint selection per active region cannot be observed.
  needed_from: deployment configuration owner
  related:
  - UA-E-001
- id: EG-E-002
  topic: APIM traversal
  gap: Whether workflow, legacy, batch, IMT, Enrichment Gateway, vendor, partner pod, and DCAT BPN calls traverse APIM, an internal ingress, or direct service DNS cannot be determined from code; only the
    DCAT update call carries APIM headers.
  needed_from: application architecture / platform team
  related:
  - OD-E-001
  - OD-E-014
- id: EG-E-003
  topic: inbound topology
  gap: Inbound traffic path in front of /item (APIM, App Gateway, Istio ingress) is external; apim/ swagger and vars files are a disabled-domain deployment definition and were not used to derive gateway
    behavior.
  needed_from: platform team
- id: EG-E-004
  topic: client library defaults
  gap: Effective Reactor Netty pool size, pending-acquire timeout, idle eviction, and JDK HttpURLConnection timeouts depend on library versions and JVM system properties (reactor.netty.*, sun.net.client.*)
    that are not set in repository configuration; container JVM arguments are in a disabled domain.
  needed_from: runtime configuration owner
  related:
  - CL-E-001
  - CL-E-003
  - CL-E-006
- id: EG-E-005
  topic: servlet container capacity
  gap: Tomcat max threads, accept count, max connections, and connection timeout are not set in application.yml; effective values depend on framework defaults or deployment environment variables.
  needed_from: deployment configuration owner
  related:
  - EV-E-001
- id: EG-E-006
  topic: partner pod subscription key
  gap: Whether the partner pod email endpoint is an APIM product (header named subscriptionKey) is not determinable.
  needed_from: partner pod owner
  related:
  - OD-E-010
- id: EG-E-007
  topic: APIM token lifetime
  gap: APIM token lifetime and rate limits for the token endpoint are external; code requests a token per DCAT push.
  needed_from: APIM owner
  related:
  - OD-E-012
```

```yaml
uncertainties_E:
- id: UNC-E-001
  item: BulkItemProcessingServiceImpl RestTemplate injection
  detail: '@Qualifier on final fields with Lombok @RequiredArgsConstructor and no lombok.config; injection resolves by constructor parameter name (restTemplate, workflowRestTemplate) if compiled with -parameters.
    Not build-verified.'
  evidence_refs:
  - EV-E-079
  confidence: medium
- id: UNC-E-002
  item: JWKSet.load(URL) defaults
  detail: Nimbus JWKSet.load(URL) default connect/read timeouts and size limit were not verified from the jar on the classpath.
  evidence_refs:
  - EV-E-010
  confidence: medium
- id: UNC-E-003
  item: framework exception status mapping
  detail: Resolution of framework exceptions (405, 415, missing parameter, upload size, unknown path NoResourceFoundException in Spring Framework 6.1) by the catch-all Exception handler is inferred from
    Spring MVC resolver ordering, not runtime-verified.
  evidence_refs:
  - EV-E-016
  confidence: medium
- id: UNC-E-004
  item: test classpath resolution
  detail: spring-boot-starter-test 2.5.4 and mockito-core 4.5.1 are declared against a Boot 3.3.4 build; the resolved test classpath versions were not computed (no build executed).
  evidence_refs:
  - EV-E-100
  confidence: medium
- id: UNC-E-005
  item: APIM definitions vs code
  detail: Swagger operation count (248 per environment) differs from controller mapping annotations (261); multi-path mappings, excluded endpoints, or definition lag were not distinguished.
  evidence_refs: []
  confidence: low
- id: UNC-E-006
  item: OAuth2 client registration
  detail: application-oauth2.properties is loaded via @PropertySource on the conditional OAuth2SecurityConfig; whether issuer-uri discovery runs when security.enabled=false was not verified.
  evidence_refs:
  - EV-E-013
  - EV-E-099
  confidence: low
```

### Topic F Evidence Gaps and Uncertainties

```yaml
evidence_gaps_F:
- id: EG-F-001
  subject: Storage account redundancy, secondary (RA-GRS) endpoint, versioning/soft delete and region of the account(s)
  reason: not represented in repository code or configuration; external platform facts
  related_refs:
  - DOD-F-001
  - DOD-F-002
- id: EG-F-002
  subject: Deployed values for IMAGE_CONTAINER_URL, AZURE_STORAGE_CONNECTION_STRING and container names (credential type, SAS scope and expiry)
  reason: environment placeholders only
  related_refs:
  - EV-F-002
  - EV-F-003
  - EV-F-004
- id: EG-F-003
  subject: Replica count per region and whether standby-region pods run today
  reason: deployment_configuration domain disabled; deployed state out of scope
  related_refs:
  - SCHED-F-001
  - SCHED-F-004
- id: EG-F-004
  subject: Pod termination grace period and preStop behavior relative to executor waits (600 s) and immediate server shutdown default
  reason: deployment_configuration domain disabled
  related_refs:
  - EV-F-043
  - EV-F-092
- id: EG-F-005
  subject: 'meitem-core model definitions (ItemTransientModel, ItemOverviewModel, ItemLockModel): collection names, @Version presence'
  reason: external dependency com.albertsons:meitem-core 3.0.9.2-RELEASE-46.0; sources not in repository
  related_refs:
  - EV-F-071
  - EV-F-072
- id: EG-F-006
  subject: Deployed values of ITEM_LOCK_SCHDLR_CRON and ITEM_LOCK_TIMEOUT
  reason: environment placeholders only
  related_refs:
  - EV-F-075
```

```yaml
uncertainties_F:
- id: UNC-F-001
  question: Does IMAGE_CONTAINER_URL embed a SAS query string, or does the bean client rely on anonymous container access?
  impact: credential type of BLOB-CLI-F-001
  confidence_of_current_reading: low
- id: UNC-F-002
  question: Do the endpoint-based path and the connection-string path target the same storage account and container?
  impact: number of blob dependencies and their regional placement
  confidence_of_current_reading: low
- id: UNC-F-003
  question: Exact azure-storage-blob 12.23.0 default retry/timeout and HTTP client values
  impact: effective timeout bounds for all blob calls
  confidence_of_current_reading: medium
- id: UNC-F-004
  question: Whether the external lock-bearing models carry @Version (optimistic locking) that changes save() semantics
  impact: lock acquire/release race behavior
  confidence_of_current_reading: low
- id: UNC-F-005
  question: Whether Spring's AsyncConfigurer executor created outside a bean is shut down by any other mechanism in this application
  impact: drain behavior of EXE-F-001 on shutdown
  confidence_of_current_reading: medium
- id: UNC-F-006
  question: Is meitem.kafka.consumer.auto.start set to true in any deployed environment?
  impact: whether the bulk upload Kafka listener exists at runtime
  confidence_of_current_reading: medium
- id: UNC-F-007
  question: Boot auto-configured scheduler pool size (default 1) applies, so the three cron jobs share one scheduler thread
  impact: job overlap and delay behavior
  confidence_of_current_reading: medium
- id: UNC-F-008
  question: Effective server.shutdown behavior with Boot 3.3.4 when the key is unset (immediate by default)
  impact: in-flight request handling on SIGTERM
  confidence_of_current_reading: medium
- id: UNC-F-009
  question: Do eastus standby pods run the artifact today under the source active_standby model?
  impact: whether scheduled jobs and the change stream already execute in two regions
  confidence_of_current_reading: low
```

### Topic G Evidence Gaps and Uncertainties

```yaml
evidence_gaps_G:
- id: EG-G-001
  subject: Deployed probe configuration
  detail: Kubernetes or Helm liveness, readiness, and startup probe paths, ports, periods, thresholds, terminationGracePeriodSeconds, and preStop are externally owned; deployment_configuration is disabled. No deployed state is inferred.
  affects:
  - probe path wiring
  - startup budget
  - drain budget versus 600 s executor wait and 30 s phase default
  owner: external platform
- id: EG-G-002
  subject: VALIDATION_EXCLUSION_URLS value
  detail: No repository default; whether JwtTokenFilter skips /item/management paths (and the Togglz lookup on probe requests) is unresolved. Test configuration lists /item/management (EV-G-031).
  evidence_refs:
  - EV-G-025
- id: EG-G-003
  subject: Resolved dependency graph
  detail: No lockfile, build output, or Gradle module cache; the resolved spring-boot-actuator and spring-boot-actuator-autoconfigure versions are unproven.
  evidence_refs:
  - EV-G-003
  - EV-G-004
- id: EG-G-004
  subject: Gateway and APIM health probe targets
  detail: Application Gateway, APIM, or other front-door health probe paths and intervals are external; apim/** is presence-only and the approved context lists appgateway-glb as not_expected.
  evidence_refs:
  - EV-G-057
- id: EG-G-005
  subject: SECURITY_ENABLED value per environment
  detail: Selects SecurityConfig or OAuth2SecurityConfig; neither requires authentication for management paths, but the active chain per environment is unresolved.
  evidence_refs:
  - EV-G-024
- id: EG-G-006
  subject: FORBIDDEN_URLS value
  detail: Empty default; checkForbidden runs on every request including probes; deployed value unresolved.
  evidence_refs:
  - EV-G-026
- id: EG-G-007
  subject: Mongo connection settings for health checks
  detail: Connection strings are assembled from environment values; driver connect, socket, and server-selection timeouts that bound the mongo health contributor are unresolved (data topic owns client inventory).
  evidence_refs:
  - EV-G-040
  - EV-G-041
- id: EG-G-008
  subject: Db2 pool timeout values
  detail: CON_POOL_TIME_OUT and pool sizes have no defaults; bounds of /health/jdbc and the startup DB2HealthCheck are unresolved.
  evidence_refs:
  - EV-G-027
  - EV-G-037
```

```yaml
uncertainties_G:
- id: UNC-G-001
  subject: Actuator module version
  detail: BOM-managed starter (3.3.4 line) plus direct spring-boot-actuator-autoconfigure 3.3.11 whose POM requires spring-boot, spring-boot-actuator, and spring-boot-autoconfigure 3.3.11. Gradle normally selects the highest requested version; the effective set is unproven.
  confidence: medium
- id: UNC-G-002
  subject: 3.3.x metadata not cached
  detail: Bindings are inferred from 3.2.0 and 3.4.12 metadata, which agree for every key used by this repository except server.shutdown and the SSL health key.
  confidence: medium
- id: UNC-G-003
  subject: server.shutdown default in 3.3.x
  detail: Recorded as immediate from bracketing metadata (3.2.0 immediate, 3.4.12 graceful) and the documented Boot 3.4 default change.
  confidence: medium
- id: UNC-G-004
  subject: SSL health contributor in 3.3.x
  detail: SslHealthContributorAutoConfiguration is absent in 3.2.0 and present in 3.4.12; presence in the resolved 3.3.x set is unknown.
  confidence: low
- id: UNC-G-005
  subject: Internal library beans
  detail: meitem-core and meitem-common-module jars are not cached; their packages fall under the com.albertsons.meitem component-scan base, so library-contributed health indicators, filters, or lifecycle beans are unknown.
  confidence: low
- id: UNC-G-006
  subject: Togglz starter behavior
  detail: togglz-spring-boot-starter 4.4.0 is not cached; whether the repository StateRepository is wrapped by a cache and whether the starter contributes any health indicator is unknown. JwtTokenFilter evaluates a feature state for every non-excluded request.
  confidence: medium
- id: UNC-G-007
  subject: Interceptor reach
  detail: Documented Spring Boot behavior builds the actuator web endpoint handler mapping separately from WebMvcConfigurer interceptors, so LoggingInterceptor is expected not to run for actuator endpoints; not verified against a 3.3.x jar.
  confidence: medium
- id: UNC-G-008
  subject: Mongo health operation
  detail: 'MongoHealthIndicator runs a server command through each MongoTemplate (3.4.12 constant ''{ hello: 1 }''); the 3.3.x command string and its latency bound (driver settings from env) are unresolved.'
  confidence: medium
- id: UNC-G-009
  subject: Active security chain
  detail: SECURITY_ENABLED defaults to false; the deployed value is unknown (EG-G-005).
  confidence: high
- id: UNC-G-010
  subject: Kubernetes auto-enable
  detail: Probe groups are also enabled when the Kubernetes cloud platform is detected; this does not change the recorded state because the alias key is already true.
  confidence: high
- id: UNC-G-011
  subject: Executor shutdown semantics
  detail: Spring Framework 6.1 executors participate in context lifecycle; with waitForTasksToCompleteOnShutdown true and awaitTerminationSeconds 600, context close can wait up to 600 s for threadPoolExecutor. Exact interaction with the 30 s phase default depends on the resolved spring-context version.
  confidence: medium
```

## Dependency Standards to Load

Shared-service scope, the 24 registry candidate resolutions, the seven activated dependency standards, the baseline master standard, assessment-domain standards (none) and dependency standard gaps.

### Shared-Service Scope Resolution

```yaml
shared_service_scope_resolution:
- service_key: aks-istio
  canonical_registry_key: true
  registry_entry_evidence: EV-A-114
  declared_scope: in_scope
  effective_scope: in_scope
  scope_source: approved_application_architecture_context
  rationale: AKS is the production runtime (Helm deployment via central AKS workflow). Istio use is not evidenced in the repository.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: true
  findings_allowed: true
  control_evaluation_allowed: true
  remediation_allowed: true
  production_use: not_observed_in_repository
  production_use_confirming_topic: A
  repository_signal_summary: Platform capability; no registry repository_patterns matched in production files; Istio not evidenced (context rationale).
  conflicts: []
  evidence_refs:
  - EV-A-031
  production_use_status: not_observed_in_repository
- service_key: apim
  canonical_registry_key: true
  registry_entry_evidence: EV-A-108
  declared_scope: in_scope
  effective_scope: in_scope
  scope_source: approved_application_architecture_context
  rationale: Calls DCAT APIs through APIM using Ocp-Apim-Subscription-Key (APIMConfig, DCATUtil); repository also owns APIM API definitions under apim/.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: true
  findings_allowed: true
  control_evaluation_allowed: true
  remediation_allowed: true
  production_use: confirmed_dcat_update_path_only
  production_use_confirming_topic: E
  repository_signal_summary: Registry pattern Ocp-Apim-Subscription-Key observed in production code and configuration (DCATUtil.setHeaders, apimApiHeader).
  conflicts: []
  evidence_refs:
  - EV-A-032
  production_use_status: confirmed_dcat_update_path_only
  production_use_evidence:
  - EV-E-083
  - EV-E-084
  - EV-E-085
  - EV-E-086
  production_use_note: APIM subscription-key and bearer-token headers are sent only on the DCAT image update path (DCATUtil.passInfoToDCAT); the DCAT BPN lookup does not send APIM headers (EV-E-088).
- service_key: appgateway-glb
  canonical_registry_key: true
  registry_entry_evidence: EV-A-109
  declared_scope: in_scope
  effective_scope: in_scope
  scope_source: approved_application_architecture_context
  rationale: Included in the application code-level resiliency assessment when production use is confirmed.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: true
  findings_allowed: true
  control_evaluation_allowed: true
  remediation_allowed: true
  production_use: not_observed_in_repository
  production_use_confirming_topic: A
  repository_signal_summary: No registry repository_patterns matched in repository-owned files.
  conflicts: []
  evidence_refs:
  - EV-A-033
  production_use_status: not_observed_in_repository
- service_key: azure-functions
  canonical_registry_key: true
  registry_entry_evidence: EV-A-115
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Not used by meitem-service; no production integration found in repository evidence. Route to architecture review if Step 1 detects production use.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: No registry patterns or com.microsoft.azure.functions imports observed.
  conflicts: []
  evidence_refs:
  - EV-A-034
  production_use_status: not_observed
- service_key: azure-managed-redis
  canonical_registry_key: true
  registry_entry_evidence: EV-A-113
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Not used by meitem-service; no production integration found in repository evidence. Route to architecture review if Step 1 detects production use.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: No registry Redis patterns observed (case-insensitive 'redis' import-scan hits are 'Redistribution' identifiers, not Redis).
  conflicts: []
  evidence_refs:
  - EV-A-035
  production_use_status: not_observed
- service_key: azure-sql
  canonical_registry_key: true
  registry_entry_evidence: EV-A-106
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Not used by meitem-service; no production integration found in repository evidence. Route to architecture review if Step 1 detects production use.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: Only a test-only spring.datasource.url (H2) match; no sqlserver/mssql signals.
  conflicts: []
  evidence_refs:
  - EV-A-036
  production_use_status: not_observed
- service_key: cosmosdb
  canonical_registry_key: true
  registry_entry_evidence: EV-A-102
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Not used by meitem-service; no production integration found in repository evidence. Route to architecture review if Step 1 detects production use.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: No Cosmos SDK patterns or com.azure.cosmos imports; no .mongo.cosmos.azure.com hostname literal.
  conflicts: []
  evidence_refs:
  - EV-A-037
  production_use_status: not_observed
- service_key: dse-cassandra
  canonical_registry_key: true
  registry_entry_evidence: EV-A-112
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Not used by meitem-service; no production integration found in repository evidence. Route to architecture review if Step 1 detects production use.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: No DSE/Cassandra patterns or imports.
  conflicts: []
  evidence_refs:
  - EV-A-038
  production_use_status: not_observed
- service_key: eventhubs
  canonical_registry_key: true
  registry_entry_evidence: EV-A-104
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Not used by meitem-service; no production integration found in repository evidence. Route to architecture review if Step 1 detects production use.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: No Event Hubs patterns or imports.
  conflicts: []
  evidence_refs:
  - EV-A-039
  production_use_status: not_observed
- service_key: keyvault
  canonical_registry_key: true
  registry_entry_evidence: EV-A-101
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Not used by meitem-service; no Key Vault SDK integration found. Secrets are supplied through environment variables.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: No Key Vault patterns or com.azure.security.keyvault imports.
  conflicts: []
  evidence_refs:
  - EV-A-040
  production_use_status: not_observed
- service_key: postgresql
  canonical_registry_key: true
  registry_entry_evidence: EV-A-107
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Not used by meitem-service; no production integration found in repository evidence. Route to architecture review if Step 1 detects production use.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: No PostgreSQL patterns or imports.
  conflicts: []
  evidence_refs:
  - EV-A-041
  production_use_status: not_observed
- service_key: storage-blob
  canonical_registry_key: true
  registry_entry_evidence: EV-A-105
  declared_scope: in_scope
  effective_scope: in_scope
  scope_source: approved_application_architecture_context
  rationale: Repository-owned Azure Blob Storage integration for item images and documents (azure-storage-blob).
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: true
  findings_allowed: true
  control_evaluation_allowed: true
  remediation_allowed: true
  production_use: confirmed
  production_use_confirming_topic: F
  repository_signal_summary: azure-storage-blob declared; com.azure.storage.blob imported in 14 production files; BlobServiceClientBuilder in BlobConfiguration.
  conflicts: []
  evidence_refs:
  - EV-A-042
  production_use_status: confirmed
  production_use_evidence:
  - EV-F-001
  - EV-F-005
  - EV-F-006
  - EV-F-007
- service_key: databricks
  canonical_registry_key: false
  registry_entry_evidence: not_applicable
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Databricks is used by the solution but assessed separately by the data platform team.
  scope_owner: data_platform_team
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: 'Case-insensitive ''databricks'' text scan: production 0, test 0, other 0.'
  conflicts:
  - rule_id: SCOPE-006
    description: '''databricks'' is not a dependency-standard registry identifier; default_behavior.invalid_entry applies to this entry only'
    evidence:
    - EV-A-137
    - EV-A-138
  evidence_refs:
  - EV-A-043
  - EV-A-137
  - EV-A-138
  external_assessment_reference: not_provided
  entry_validation: invalid_noncanonical_service_key
  rule_id: SCOPE-006
  evaluation_status: blocked
  route_to: architecture_governance_review
  production_use_status: not_observed
- service_key: elasticsearch
  canonical_registry_key: false
  registry_entry_evidence: not_applicable
  declared_scope: out_of_scope
  effective_scope: out_of_scope
  scope_source: approved_application_architecture_context
  rationale: Elasticsearch usage is retained for dependency context, but controls are not evaluated.
  scope_owner: search_platform_team
  architecture_reasoning_allowed: true
  observations_allowed: false
  findings_allowed: false
  control_evaluation_allowed: false
  remediation_allowed: false
  production_use: not_observed
  production_use_confirming_topic: A
  repository_signal_summary: 'Case-insensitive ''elasticsearch'' text scan: production 0, test 0, other 0.'
  conflicts:
  - rule_id: SCOPE-006
    description: '''elasticsearch'' is not a dependency-standard registry identifier; default_behavior.invalid_entry applies to this entry only'
    evidence:
    - EV-A-137
    - EV-A-138
  evidence_refs:
  - EV-A-044
  - EV-A-137
  - EV-A-138
  external_assessment_reference: not_provided
  entry_validation: invalid_noncanonical_service_key
  rule_id: SCOPE-006
  evaluation_status: blocked
  route_to: architecture_governance_review
  production_use_status: not_observed
- service_key: mongodb
  canonical_registry_key: true
  registry_entry_evidence: EV-A-103
  declared_scope: in_scope
  effective_scope: in_scope
  scope_source: approved_application_architecture_context
  rationale: Repository-owned Atlas integration and joint Atlas Global Cluster/Kafka behavior are included after target approval.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: true
  findings_allowed: true
  control_evaluation_allowed: true
  remediation_allowed: true
  production_use: confirmed
  production_use_confirming_topic: C
  repository_signal_summary: spring-boot-starter-data-mongodb declared; org.springframework.data.mongodb imported in 223 production files; MongoTemplate bean in MongoConfig.
  conflicts: []
  evidence_refs:
  - EV-A-045
  production_use_status: confirmed
  production_use_evidence:
  - EV-C-001
  - EV-C-003
  - EV-C-004
  - EV-C-009
  - EV-C-062
- service_key: confluent-kafka
  canonical_registry_key: true
  registry_entry_evidence: EV-A-111
  declared_scope: in_scope
  effective_scope: in_scope
  scope_source: approved_application_architecture_context
  rationale: Repository-owned Kafka integration and joint Atlas Global Cluster/Kafka behavior are included after target approval.
  scope_owner: application_architecture
  architecture_reasoning_allowed: true
  observations_allowed: true
  findings_allowed: true
  control_evaluation_allowed: true
  remediation_allowed: true
  production_use: confirmed_producer_only
  production_use_confirming_topic: D
  repository_signal_summary: spring-kafka declared; org.springframework.kafka imported in 7 production files; KafkaTemplate bean; the only @KafkaListener class and the consumer configuration are conditional on meitem.kafka.consumer.auto.start=true.
  conflicts: []
  evidence_refs:
  - EV-A-046
  production_use_status: confirmed_producer_only
  production_use_evidence:
  - EV-D-015
  - EV-D-016
  - EV-D-019
  - EV-D-020
  production_use_note: Active production use is the Optiva producer only; consumer and bulk producer beans are conditional and dormant (topic D).
```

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

### Registry Candidates

```yaml
registry_metadata:
  path: grounding/registry/dependency-standard-registry.yml
  schema_version: '2.4'
  registry_type: dependency_standard_registry
  top_level_keys:
  - schema_version
  - registry_type
  - standards
  - assessment_domain_standards
  - activation_signals
  - candidate_resolution
  - registry_rules
  - shared_service_scope_contract
  standards_count: 20
  assessment_domain_standards_count: 4
  per_entry_shared_service_assessment_scope_blocks: 0
  entries_with_shared_service_scope_required:
  - confluent-kafka
  - dse-cassandra
  additions_file:
    path: grounding/registry/assessment-domain-standard-registry-additions.yml
    referenced_by: no prompt, governance, tool, context, docs, examples, readme, or quickstart file references it
    differences_vs_registry:
    - - kubernetes-deployment-resiliency
      - version
      - 1.0.0
      - 1.1.0
    - - helm-kustomize-resiliency
      - version
      - 1.0.0
      - 1.1.0
    status: unmerged merge-source copy; registry is the single authority
    evidence: EV-A-131
  evidence:
  - EV-A-100
  - EV-A-129
  - EV-A-130
```

```yaml
candidate_resolution_rules:
  required_for:
  - every entry under standards
  - every entry under assessment_domain_standards
  silent_omission_prohibited: true
  record_fields:
  - id
  - registry_section
  - candidate_status
  - activation_route
  - matched_signals
  - evaluation_mode
  - shared_service_effective_scope
  - exclusion_reason
  - rationale
  allowed_candidate_status:
  - activated
  - not_activated
  - not_applicable
  allowed_activation_route:
  - production_dependency
  - approved_target_platform_capability
  - assessment_domain_scope
  - none
  allowed_exclusion_reasons:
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
  capability_supported_entry_rule: an entry with capability_activation_allowed true whose capability is declared in approved context must be activated or carry an exclusion_reason other than no_signal_matched
  evidence: EV-A-128
activation_route_rules:
  capability_activation_default: false
  resolution_rule: activate_when_any_is_an_or_across_all_signal_classes
  multi_route_behavior: record_both_routes_and_use_production_dependency_as_primary
  declared_only_dependency_behavior: standard_not_activated_and_recorded
  excluded_matches:
  - test_only
  - documentation_only
  - generated_or_build_output
  - generic_pattern_without_dependency_specific_corroboration
  evidence:
  - EV-A-125
  - EV-A-126
  - EV-A-127
```

```yaml
registry_candidate_catalog:
- id: keyvault
  registry_section: standards
  registry_lines: 4-22
  registry_evidence: EV-A-101
  display_name: Azure Key Vault
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-keyvault.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - keyvault
  - azure-keyvault
  repository_patterns:
  - SecretClient
  - CertificateClient
  - KeyClient
  - spring.cloud.azure.keyvault
  - AZURE_KEYVAULT_URI
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: cosmosdb
  registry_section: standards
  registry_lines: 22-46
  registry_evidence: EV-A-102
  display_name: Azure Cosmos DB
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-cosmosdb.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - cosmosdb
  - azure-cosmos
  repository_patterns:
  - CosmosClientBuilder
  - CosmosAsyncClient
  - spring.cloud.azure.cosmos
  - ChangeFeedProcessor
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys:
  - api_behavior_standards
  - api_routing_rule
  - default_standard_activation_requires
  - mongodb_api_activation
- id: mongodb
  registry_section: standards
  registry_lines: 46-87
  registry_evidence: EV-A-103
  display_name: MongoDB and Atlas
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-mongodb.md
  grounding_file_exists: true
  standard_version: 1.1.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - mongodb
  - spring-boot-starter-data-mongodb
  - spring-data-mongodb
  - mongodb-driver-sync
  - mongodb-driver-reactivestreams
  repository_patterns:
  - MongoRepository
  - ReactiveMongoRepository
  - MongoTemplate
  - ReactiveMongoTemplate
  - MongoClientSettings
  - spring.data.mongodb
  - MONGODB_URI
  - mongodb://
  - mongodb+srv://
  - org.springframework.data.mongodb
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys:
  - api_variant_detection
  - atlas_scenario_policy
  - scope_binding
- id: eventhubs
  registry_section: standards
  registry_lines: 87-106
  registry_evidence: EV-A-104
  display_name: Azure Event Hubs
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-eventhubs.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - eventhubs
  - azure-messaging-eventhubs
  repository_patterns:
  - EventHubProducerClient
  - EventHubClientBuilder
  - EventProcessorClient
  - spring.cloud.azure.eventhubs
  - BlobCheckpointStore
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: storage-blob
  registry_section: standards
  registry_lines: 106-124
  registry_evidence: EV-A-105
  display_name: Azure Blob Storage
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-storage-blob.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - storage-blob
  - azure-storage-blob
  repository_patterns:
  - BlobServiceClientBuilder
  - BlobContainerClient
  - BlobClient
  - spring.cloud.azure.storage
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: azure-sql
  registry_section: standards
  registry_lines: 124-142
  registry_evidence: EV-A-106
  display_name: Azure SQL
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-azure-sql.md
  grounding_file_exists: true
  standard_version: 2.3.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - azure-sql
  - mssql-jdbc
  - r2dbc-mssql
  repository_patterns:
  - jdbc:sqlserver
  - r2dbc:mssql
  - SQLServerDataSource
  - spring.datasource.url
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: postgresql
  registry_section: standards
  registry_lines: 142-161
  registry_evidence: EV-A-107
  display_name: PostgreSQL
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-postgresql.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - postgresql
  - postgres
  repository_patterns:
  - jdbc:postgresql
  - r2dbc:postgresql
  - PGSimpleDataSource
  - spring.datasource.url
  - PGHOST
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: apim
  registry_section: standards
  registry_lines: 161-180
  registry_evidence: EV-A-108
  display_name: Azure API Management Client Behavior
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-apim.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - apim
  - azure-api-management
  repository_patterns:
  - Ocp-Apim-Subscription-Key
  - azure-api.net
  - WebClient.Builder
  - RestClient.Builder
  - FeignClient
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: appgateway-glb
  registry_section: standards
  registry_lines: 180-200
  registry_evidence: EV-A-109
  display_name: Application Gateway and Global Load Balancer Behavior
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-appgateway-glb.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: architecture_declared_capability
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies: []
  repository_patterns:
  - server.forward-headers-strategy
  - ForwardedHeaderFilter
  - X-Forwarded-For
  - actuator/health/readiness
  - actuator/health/liveness
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities:
  - 'ingress: application_gateway'
  - 'ingress: global_load_balancer'
  capability_activation_allowed: true
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: http-client
  registry_section: standards
  registry_lines: 200-221
  registry_evidence: EV-A-110
  display_name: HTTP Client Behavior
  type: cross_cutting_client_standard
  grounding_file: grounding/dependencies/springboot-http-client.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - spring-web
  - spring-webflux
  - apache-httpclient
  - okhttp
  - openfeign
  repository_patterns:
  - WebClient
  - RestClient
  - RestTemplate
  - HttpClient
  - FeignClient
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: confluent-kafka
  registry_section: standards
  registry_lines: 221-248
  registry_evidence: EV-A-111
  display_name: Confluent Kafka
  type: scenario_aware_dependency_standard
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  grounding_file_exists: true
  standard_version: 3.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - confluent-kafka
  - spring-kafka
  repository_patterns:
  - KafkaTemplate
  - KafkaListener
  - spring.kafka.bootstrap-servers
  - schema.registry.url
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: true
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys:
  - architecture_context_required
  - context_sources
  - scenario_policy
  - shared_service_scope_required
- id: dse-cassandra
  registry_section: standards
  registry_lines: 248-274
  registry_evidence: EV-A-112
  display_name: DSE Cassandra
  type: scenario_aware_dependency_standard
  grounding_file: grounding/dependencies/springboot-dse-cassandra.md
  grounding_file_exists: true
  standard_version: 2.1.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - dse-cassandra
  repository_patterns:
  - DseSession
  - DseCluster
  - spring.data.cassandra
  - cassandra.contact-points
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: true
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys:
  - architecture_context_required
  - context_sources
  - scenario_policy
  - shared_service_scope_required
- id: azure-managed-redis
  registry_section: standards
  registry_lines: 274-295
  registry_evidence: EV-A-113
  display_name: Azure Managed Redis
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-azure-managed-redis.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: production_code_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies:
  - azure-managed-redis
  - redis
  repository_patterns:
  - RedisTemplate
  - ReactiveRedisTemplate
  - RedisCacheManager
  - LettuceConnectionFactory
  - JedisPool
  - RedissonClient
  - spring.data.redis
  - spring.session.store-type=redis
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: aks-istio
  registry_section: standards
  registry_lines: 295-315
  registry_evidence: EV-A-114
  display_name: Azure AKS with Istio
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: architecture_declared_capability
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies: []
  repository_patterns:
  - VirtualService
  - DestinationRule
  - ServiceEntry
  - sidecar.istio.io
  - proxy.istio.io
  - istio-injection
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities:
  - 'runtime_platform: aks'
  - 'service_mesh: istio'
  capability_activation_allowed: true
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: azure-functions
  registry_section: standards
  registry_lines: 315-338
  registry_evidence: EV-A-115
  display_name: Azure Function
  type: dependency_standard
  grounding_file: grounding/dependencies/springboot-azure-function.md
  grounding_file_exists: true
  standard_version: 2.2.0
  activation_evidence_class: architecture_declared_capability
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies: []
  repository_patterns:
  - host.json
  - function.json
  - FunctionName
  - HttpTrigger
  - TimerTrigger
  - QueueTrigger
  - ServiceBusTrigger
  - EventHubTrigger
  - BlobTrigger
  - DurableOrchestrationContext
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities:
  - 'runtime_platform: azure-function'
  capability_activation_allowed: true
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: jvm-runtime
  registry_section: standards
  registry_lines: 338-362
  registry_evidence: EV-A-116
  display_name: JVM Runtime Resiliency
  type: dependency_standard
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  grounding_file_exists: true
  standard_version: 1.1.0
  activation_evidence_class: repository_pattern_evidence
  activate_when: not_declared
  assessment_domain: not_declared
  inventory_dependencies: []
  repository_patterns:
  - pom.xml
  - build.gradle
  - build.gradle.kts
  - JAVA_TOOL_OPTIONS
  - JAVA_OPTS
  - JDK_JAVA_OPTIONS
  - -Xmx
  - -XX:MaxRAMPercentage
  - spring.threads.virtual.enabled
  - spring.lifecycle.timeout-per-shutdown-phase
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities:
  - 'runtime: jvm'
  - 'language: java'
  - 'framework: spring-boot'
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: frontend-web-client
  registry_section: standards
  registry_lines: 362-387
  registry_evidence: EV-A-117
  display_name: Frontend Web Client Behavior
  type: cross_cutting_client_standard
  grounding_file: grounding/dependencies/frontend-web-client.md
  grounding_file_exists: true
  standard_version: 1.0.0
  activation_evidence_class: repository_pattern_evidence
  activate_when:
    scope_status: enabled
  assessment_domain: frontend_application
  inventory_dependencies: []
  repository_patterns:
  - package.json
  - tsconfig.json
  - index.html
  - vite.config
  - webpack.config
  - angular.json
  - next.config
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities:
  - 'language: typescript'
  - 'language: javascript'
  - 'workload_kind: browser_client'
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: angular-rxjs
  registry_section: standards
  registry_lines: 387-422
  registry_evidence: EV-A-118
  display_name: Angular and RxJS
  type: dependency_standard
  grounding_file: grounding/dependencies/angular-rxjs.md
  grounding_file_exists: true
  standard_version: 1.0.0
  activation_evidence_class: production_code_evidence
  activate_when:
    scope_status: enabled
  assessment_domain: frontend_application
  inventory_dependencies:
  - '@angular/core'
  - '@angular/common'
  - '@angular/router'
  - rxjs
  - '@ngrx/store'
  repository_patterns:
  - angular.json
  - '@angular/core'
  - bootstrapApplication
  - platformBrowserDynamic
  - HttpInterceptor
  - takeUntilDestroyed
  - shareReplay
  - switchMap
  - .component.ts
  - .module.ts
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: frontend-web-client
  other_keys:
  - version_detection
- id: react-ui
  registry_section: standards
  registry_lines: 422-467
  registry_evidence: EV-A-119
  display_name: React UI
  type: dependency_standard
  grounding_file: grounding/dependencies/react-ui.md
  grounding_file_exists: true
  standard_version: 1.0.0
  activation_evidence_class: production_code_evidence
  activate_when:
    scope_status: enabled
  assessment_domain: frontend_application
  inventory_dependencies:
  - react
  - react-dom
  - react-router-dom
  - '@tanstack/react-query'
  - react-query
  - '@reduxjs/toolkit'
  - swr
  - axios
  repository_patterns:
  - from "react"
  - useEffect
  - useState
  - ErrorBoundary
  - componentDidCatch
  - createBrowserRouter
  - useQuery
  - useMutation
  - createApi
  - .tsx
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: frontend-web-client
  other_keys:
  - data_layer_detection
  - version_detection
- id: frontend-ssr-server
  registry_section: standards
  registry_lines: 467-499
  registry_evidence: EV-A-120
  display_name: Frontend Server-Side Rendering Workload
  type: dependency_standard
  grounding_file: grounding/dependencies/frontend-ssr-server.md
  grounding_file_exists: true
  standard_version: 1.0.0
  activation_evidence_class: production_code_evidence
  activate_when:
    scope_status: enabled
    additional_gate: ssr_detected
    gate_behavior: not_applicable_when_ssr_absent
  assessment_domain: frontend_application
  inventory_dependencies:
  - next
  - '@angular/ssr'
  - '@nguniversal/express-engine'
  - '@remix-run/node'
  - '@remix-run/server-runtime'
  repository_patterns:
  - next.config
  - getServerSideProps
  - ngExpressEngine
  - CommonEngine
  - provideServerRendering
  - renderToPipeableStream
  - renderToString
  - createRequestHandler
  - server.ts
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: ssr_detected
  gate_behavior: not_applicable_when_ssr_absent
  requires_standard: frontend-web-client
  other_keys:
  - workload_kind
- id: cicd-pipeline-resiliency
  registry_section: assessment_domain_standards
  registry_lines: 501-516
  registry_evidence: EV-A-121
  display_name: CI/CD Pipeline Resiliency
  type: assessment_domain_standard
  grounding_file: grounding/dependencies/cicd-pipeline-resiliency.md
  grounding_file_exists: true
  standard_version: 1.0.0
  activation_evidence_class: not_declared
  activate_when:
    scope_status: enabled
  assessment_domain: cicd_pipeline
  inventory_dependencies: []
  repository_patterns:
  - .github/workflows/*.yml
  - .github/workflows/*.yaml
  - azure-pipelines.yml
  - azure-pipelines.yaml
  - pipelines/*.yml
  - pipelines/*.yaml
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: container-build-resiliency
  registry_section: assessment_domain_standards
  registry_lines: 516-529
  registry_evidence: EV-A-122
  display_name: Container Build Resiliency
  type: assessment_domain_standard
  grounding_file: grounding/dependencies/container-build-resiliency.md
  grounding_file_exists: true
  standard_version: 1.0.0
  activation_evidence_class: not_declared
  activate_when:
    scope_status: enabled
  assessment_domain: container_build
  inventory_dependencies: []
  repository_patterns:
  - Dockerfile
  - Dockerfile.*
  - docker/*.Dockerfile
  - container/*.Dockerfile
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: kubernetes-deployment-resiliency
  registry_section: assessment_domain_standards
  registry_lines: 529-548
  registry_evidence: EV-A-123
  display_name: Kubernetes Deployment Resiliency
  type: assessment_domain_standard
  grounding_file: grounding/dependencies/kubernetes-deployment-resiliency.md
  grounding_file_exists: true
  standard_version: 1.1.0
  activation_evidence_class: not_declared
  activate_when:
    scope_status: enabled
  assessment_domain: deployment_configuration
  inventory_dependencies: []
  repository_patterns:
  - deployment*.yml
  - deployment*.yaml
  - statefulset*.yml
  - statefulset*.yaml
  - service*.yml
  - service*.yaml
  - k8s/**/*.yml
  - k8s/**/*.yaml
  - manifests/**/*.yml
  - manifests/**/*.yaml
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
- id: helm-kustomize-resiliency
  registry_section: assessment_domain_standards
  registry_lines: 548-564
  registry_evidence: EV-A-124
  display_name: Helm and Kustomize Resiliency
  type: assessment_domain_standard
  grounding_file: grounding/dependencies/helm-kustomize-resiliency.md
  grounding_file_exists: true
  standard_version: 1.1.0
  activation_evidence_class: not_declared
  activate_when:
    scope_status: enabled
  assessment_domain: deployment_configuration
  inventory_dependencies: []
  repository_patterns:
  - Chart.yaml
  - values*.yml
  - values*.yaml
  - templates/**/*.yaml
  - kustomization.yml
  - kustomization.yaml
  - overlays/**/*.yml
  - overlays/**/*.yaml
  excluded_matches_source: activation_signals.signal_classes.repository_pattern_evidence.excluded_matches
  inventory_capabilities: []
  capability_activation_allowed: false
  shared_service_assessment_scope_block: false
  shared_service_scope_required: false
  additional_gate: none
  gate_behavior: none
  requires_standard: none
  other_keys: []
```

```yaml
pattern_scan_basis:
  roots:
  - source/build.gradle
  - source/settings.gradle
  - source/src/main/**
  classification_roots_reported_separately:
  - source/src/test/** (test)
  - disabled-domain files (presence counts only)
  - source/gradlew, source/gradlew.bat (build tooling)
  - source/README.md, source/pull_request_template.md (documentation)
  excluded_directories:
  - .git
  - .gradle
  - build
  - node_modules
  - out
  - target
  binary_extensions_skipped:
  - .xlsx
  - .xls
  - .jar
  - .png
  - .jpg
  - .jpeg
  - .gif
  - .class
  - .zip
  match_semantics: case-sensitive substring per line; dotted configuration patterns also matched against flattened YAML keys (yaml.compose line numbers) and .properties keys; filename/glob patterns matched against repository-relative paths
  file_counts_by_class:
    other: 1
    disabled:container_build: 1
    disabled:cicd_pipeline: 15
    documentation: 2
    production_build: 2
    build_tooling: 4
    disabled:deployment_configuration: 1
    disabled:apim_gateway_definitions: 48
    build_input_binary: 4
    production: 1581
    test: 472
```

```yaml
repository_pattern_scan:
- id: keyvault
  patterns:
  - pattern: SecretClient
    match_class: no_match
  - pattern: CertificateClient
    match_class: no_match
  - pattern: KeyClient
    match_class: no_match
  - pattern: spring.cloud.azure.keyvault
    match_class: no_match
  - pattern: AZURE_KEYVAULT_URI
    match_class: no_match
- id: cosmosdb
  patterns:
  - pattern: CosmosClientBuilder
    match_class: no_match
  - pattern: CosmosAsyncClient
    match_class: no_match
  - pattern: spring.cloud.azure.cosmos
    match_class: no_match
  - pattern: ChangeFeedProcessor
    match_class: no_match
- id: mongodb
  patterns:
  - pattern: MongoRepository
    match_class: dependency_specific
    production_files: 110
    production_hits: 236
    production_samples:
    - source/src/main/java/com/albertsons/meitem/repository/ItemDistributionRepository.java:4
    - source/src/main/java/com/albertsons/meitem/repository/ItemPosInfoRepository.java:4
    - source/src/main/java/com/albertsons/meitem/repository/eg/EgInfoUpdatedRepository.java:4
    flattened_key_matches: []
    filename_matches: []
    test_files: 10
    disabled_domain_presence: {}
    representative_evidence: EV-A-236
    note: substring match; one hit is a SonarQube exclusion path string in build.gradle; Java hits are repository interfaces
  - pattern: ReactiveMongoRepository
    match_class: no_match
  - pattern: MongoTemplate
    match_class: dependency_specific
    production_files: 68
    production_hits: 139
    production_samples:
    - source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java:17
    - source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java:14
    - source/src/main/java/com/albertsons/meitem/repository/ingredients/IngredientsMongoServiceImpl.java:10
    flattened_key_matches: []
    filename_matches: []
    test_files: 69
    disabled_domain_presence: {}
    representative_evidence: EV-A-230
  - pattern: ReactiveMongoTemplate
    match_class: no_match
  - pattern: MongoClientSettings
    match_class: dependency_specific
    production_files: 1
    production_hits: 2
    production_samples:
    - source/src/main/java/com/albertsons/meitem/utils/ItemSearchUtil.java:9
    flattened_key_matches: []
    filename_matches: []
    test_files: 0
    disabled_domain_presence: {}
    representative_evidence: EV-A-231
    note: codec registry use, not client construction
  - pattern: spring.data.mongodb
    match_class: no_match
  - pattern: MONGODB_URI
    match_class: no_match
  - pattern: mongodb://
    match_class: no_match
  - pattern: mongodb+srv://
    match_class: no_match
  - pattern: org.springframework.data.mongodb
    match_class: dependency_specific
    production_files: 224
    production_hits: 416
    production_samples:
    - source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java:13
    - source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java:13
    - source/src/main/java/com/albertsons/meitem/dto/SmicImt.java:10
    flattened_key_matches: []
    filename_matches: []
    test_files: 72
    disabled_domain_presence: {}
    representative_evidence: EV-A-235
- id: eventhubs
  patterns:
  - pattern: EventHubProducerClient
    match_class: no_match
  - pattern: EventHubClientBuilder
    match_class: no_match
  - pattern: EventProcessorClient
    match_class: no_match
  - pattern: spring.cloud.azure.eventhubs
    match_class: no_match
  - pattern: BlobCheckpointStore
    match_class: no_match
- id: storage-blob
  patterns:
  - pattern: BlobServiceClientBuilder
    match_class: dependency_specific
    production_files: 3
    production_hits: 8
    production_samples:
    - source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java:11
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:11
    - source/src/main/java/com/albertsons/meitem/utils/BlobUtil.java:5
    flattened_key_matches: []
    filename_matches: []
    test_files: 4
    disabled_domain_presence: {}
    representative_evidence: EV-A-229
  - pattern: BlobContainerClient
    match_class: dependency_specific
    production_files: 13
    production_hits: 29
    production_samples:
    - source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java:9
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:9
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:14
    flattened_key_matches: []
    filename_matches: []
    test_files: 12
    disabled_domain_presence: {}
    representative_evidence: EV-A-237
  - pattern: BlobClient
    match_class: dependency_specific
    production_files: 12
    production_hits: 41
    production_samples:
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:8
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:13
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:22
    flattened_key_matches: []
    filename_matches: []
    test_files: 11
    disabled_domain_presence: {}
    representative_evidence: EV-A-238
  - pattern: spring.cloud.azure.storage
    match_class: no_match
- id: azure-sql
  patterns:
  - pattern: jdbc:sqlserver
    match_class: no_match
  - pattern: r2dbc:mssql
    match_class: no_match
  - pattern: SQLServerDataSource
    match_class: no_match
  - pattern: spring.datasource.url
    match_class: test_only
    production_files: 0
    production_hits: 0
    production_samples: []
    flattened_key_matches:
    - source/src/test/resources/application-test.yml:11 (spring.datasource.url, test)
    filename_matches: []
    test_files: 0
    disabled_domain_presence: {}
    shared_with:
    - postgresql
    representative_evidence: EV-A-243
- id: postgresql
  patterns:
  - pattern: jdbc:postgresql
    match_class: no_match
  - pattern: r2dbc:postgresql
    match_class: no_match
  - pattern: PGSimpleDataSource
    match_class: no_match
  - pattern: spring.datasource.url
    match_class: test_only
    production_files: 0
    production_hits: 0
    production_samples: []
    flattened_key_matches:
    - source/src/test/resources/application-test.yml:11 (spring.datasource.url, test)
    filename_matches: []
    test_files: 0
    disabled_domain_presence: {}
    shared_with:
    - azure-sql
    representative_evidence: EV-A-243
  - pattern: PGHOST
    match_class: no_match
- id: apim
  patterns:
  - pattern: Ocp-Apim-Subscription-Key
    match_class: dependency_specific
    production_files: 2
    production_hits: 2
    production_samples:
    - source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java:103
    - source/src/main/resources/application.yml:321
    flattened_key_matches: []
    filename_matches: []
    test_files: 2
    disabled_domain_presence: {}
    representative_evidence: EV-A-224
    note: also bound in application.yml apimApiHeader
  - pattern: azure-api.net
    match_class: no_match
  - pattern: WebClient.Builder
    match_class: test_only
    production_files: 0
    production_hits: 0
    production_samples: []
    flattened_key_matches: []
    filename_matches: []
    test_files: 10
    disabled_domain_presence: {}
    shared_with:
    - WebClient (http-client)
  - pattern: RestClient.Builder
    match_class: no_match
  - pattern: FeignClient
    match_class: no_match
- id: appgateway-glb
  patterns:
  - pattern: server.forward-headers-strategy
    match_class: no_match
  - pattern: ForwardedHeaderFilter
    match_class: no_match
  - pattern: X-Forwarded-For
    match_class: no_match
  - pattern: actuator/health/readiness
    match_class: no_match
  - pattern: actuator/health/liveness
    match_class: no_match
- id: http-client
  patterns:
  - pattern: WebClient
    match_class: dependency_specific
    production_files: 23
    production_hits: 75
    production_samples:
    - source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java:16
    - source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java:17
    - source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java:17
    flattened_key_matches: []
    filename_matches: []
    test_files: 24
    disabled_domain_presence: {}
    shared_with:
    - WebClient.Builder (apim)
    representative_evidence: EV-A-232
  - pattern: RestClient
    match_class: dependency_specific
    production_files: 4
    production_hits: 19
    production_samples:
    - source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java:45
    - source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java:195
    - source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java:47
    flattened_key_matches: []
    filename_matches: []
    test_files: 2
    disabled_domain_presence: {}
    shared_with:
    - RestClient.Builder (apim)
    note: substring match (may include RestClientException-style identifiers); token-level confirmation by topic E
  - pattern: RestTemplate
    match_class: dependency_specific
    production_files: 8
    production_hits: 29
    production_samples:
    - source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java:46
    - source/src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java:3
    - source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java:48
    flattened_key_matches: []
    filename_matches: []
    test_files: 7
    disabled_domain_presence: {}
    representative_evidence: EV-A-233
  - pattern: HttpClient
    match_class: dependency_specific
    production_files: 2
    production_hits: 4
    production_samples:
    - source/src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java:40
    - source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java:72
    flattened_key_matches: []
    filename_matches: []
    test_files: 4
    disabled_domain_presence: {}
    note: substring match; token-level confirmation by topic E
  - pattern: FeignClient
    match_class: no_match
- id: confluent-kafka
  patterns:
  - pattern: KafkaTemplate
    match_class: dependency_specific
    production_files: 3
    production_hits: 7
    production_samples:
    - source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java:15
    - source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadKafkaProducerImpl.java:10
    - source/src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java:6
    flattened_key_matches: []
    filename_matches: []
    test_files: 4
    disabled_domain_presence: {}
    representative_evidence: EV-A-228
  - pattern: KafkaListener
    match_class: dependency_specific
    production_files: 2
    production_hits: 6
    production_samples:
    - source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java:16
    - source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java:12
    flattened_key_matches: []
    filename_matches: []
    test_files: 0
    disabled_domain_presence: {}
    representative_evidence: EV-A-227
    note: listener and consumer configuration classes are @ConditionalOnProperty meitem.kafka.consumer.auto.start=true (matchIfMissing false)
  - pattern: spring.kafka.bootstrap-servers
    match_class: dependency_specific
    production_files: 1
    production_hits: 1
    production_samples:
    - source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java:43
    flattened_key_matches:
    - source/src/main/resources/application.yml:90 (spring.kafka.bootstrap-servers, production)
    - source/src/test/resources/application-test.yml:14 (spring.kafka.bootstrap-servers, test)
    filename_matches: []
    test_files: 0
    disabled_domain_presence: {}
    representative_evidence: EV-A-216
  - pattern: schema.registry.url
    match_class: no_match
- id: dse-cassandra
  patterns:
  - pattern: DseSession
    match_class: no_match
  - pattern: DseCluster
    match_class: no_match
  - pattern: spring.data.cassandra
    match_class: no_match
  - pattern: cassandra.contact-points
    match_class: no_match
- id: azure-managed-redis
  patterns:
  - pattern: RedisTemplate
    match_class: no_match
  - pattern: ReactiveRedisTemplate
    match_class: no_match
  - pattern: RedisCacheManager
    match_class: no_match
  - pattern: LettuceConnectionFactory
    match_class: no_match
  - pattern: JedisPool
    match_class: no_match
  - pattern: RedissonClient
    match_class: no_match
  - pattern: spring.data.redis
    match_class: no_match
  - pattern: spring.session.store-type=redis
    match_class: no_match
- id: aks-istio
  patterns:
  - pattern: VirtualService
    match_class: no_match
  - pattern: DestinationRule
    match_class: no_match
  - pattern: ServiceEntry
    match_class: no_match
  - pattern: sidecar.istio.io
    match_class: no_match
  - pattern: proxy.istio.io
    match_class: no_match
  - pattern: istio-injection
    match_class: no_match
- id: azure-functions
  patterns:
  - pattern: host.json
    match_class: no_match
  - pattern: function.json
    match_class: no_match
  - pattern: FunctionName
    match_class: no_match
  - pattern: HttpTrigger
    match_class: no_match
  - pattern: TimerTrigger
    match_class: no_match
  - pattern: QueueTrigger
    match_class: no_match
  - pattern: ServiceBusTrigger
    match_class: no_match
  - pattern: EventHubTrigger
    match_class: no_match
  - pattern: BlobTrigger
    match_class: no_match
  - pattern: DurableOrchestrationContext
    match_class: no_match
- id: jvm-runtime
  patterns:
  - pattern: pom.xml
    match_class: no_match
  - pattern: build.gradle
    match_class: dependency_specific
    production_files: 0
    production_hits: 0
    production_samples: []
    flattened_key_matches: []
    filename_matches:
    - source/build.gradle (production_build)
    test_files: 0
    disabled_domain_presence: {}
    representative_evidence: EV-A-198
  - pattern: build.gradle.kts
    match_class: no_match
  - pattern: JAVA_TOOL_OPTIONS
    match_class: no_match
  - pattern: JAVA_OPTS
    match_class: no_match
  - pattern: JDK_JAVA_OPTIONS
    match_class: no_match
  - pattern: -Xmx
    match_class: build_tool_setting_not_runtime
    production_files: 1
    production_hits: 1
    production_samples:
    - source/build.gradle:168
    flattened_key_matches: []
    filename_matches: []
    test_files: 0
    disabled_domain_presence: {}
    representative_evidence: EV-A-213
    note: only match is the sonar.gradle.jvmArgs analysis property (build tool setting, not runtime heap)
  - pattern: -XX:MaxRAMPercentage
    match_class: no_match
  - pattern: spring.threads.virtual.enabled
    match_class: no_match
  - pattern: spring.lifecycle.timeout-per-shutdown-phase
    match_class: no_match
- id: frontend-web-client
  patterns:
  - pattern: package.json
    match_class: no_match
  - pattern: tsconfig.json
    match_class: no_match
  - pattern: index.html
    match_class: no_match
  - pattern: vite.config
    match_class: no_match
  - pattern: webpack.config
    match_class: no_match
  - pattern: angular.json
    match_class: no_match
  - pattern: next.config
    match_class: no_match
- id: angular-rxjs
  patterns:
  - pattern: angular.json
    match_class: no_match
  - pattern: '@angular/core'
    match_class: no_match
  - pattern: bootstrapApplication
    match_class: no_match
  - pattern: platformBrowserDynamic
    match_class: no_match
  - pattern: HttpInterceptor
    match_class: no_match
  - pattern: takeUntilDestroyed
    match_class: no_match
  - pattern: shareReplay
    match_class: no_match
  - pattern: switchMap
    match_class: no_match
  - pattern: .component.ts
    match_class: no_match
  - pattern: .module.ts
    match_class: no_match
- id: react-ui
  patterns:
  - pattern: from "react"
    match_class: no_match
  - pattern: useEffect
    match_class: no_match
  - pattern: useState
    match_class: no_match
  - pattern: ErrorBoundary
    match_class: no_match
  - pattern: componentDidCatch
    match_class: no_match
  - pattern: createBrowserRouter
    match_class: no_match
  - pattern: useQuery
    match_class: no_match
  - pattern: useMutation
    match_class: no_match
  - pattern: createApi
    match_class: no_match
  - pattern: .tsx
    match_class: no_match
- id: frontend-ssr-server
  patterns:
  - pattern: next.config
    match_class: no_match
  - pattern: getServerSideProps
    match_class: no_match
  - pattern: ngExpressEngine
    match_class: no_match
  - pattern: CommonEngine
    match_class: no_match
  - pattern: provideServerRendering
    match_class: no_match
  - pattern: renderToPipeableStream
    match_class: no_match
  - pattern: renderToString
    match_class: no_match
  - pattern: createRequestHandler
    match_class: no_match
  - pattern: server.ts
    match_class: no_match
- id: cicd-pipeline-resiliency
  patterns:
  - pattern: .github/workflows/*.yml
    match_class: disabled_domain_presence_only
    production_files: 0
    production_hits: 0
    production_samples: []
    flattened_key_matches: []
    filename_matches:
    - source/.github/workflows/build-on-commit.yml (disabled:cicd_pipeline)
    - source/.github/workflows/deploy-nonprod.yml (disabled:cicd_pipeline)
    - source/.github/workflows/deploy-prod.yml (disabled:cicd_pipeline)
    - source/.github/workflows/nightly_veracode_scan.yml (disabled:cicd_pipeline)
    - source/.github/workflows/oneclick-cicd-nonprod.yml (disabled:cicd_pipeline)
    test_files: 0
    disabled_domain_presence: {}
  - pattern: .github/workflows/*.yaml
    match_class: no_match
  - pattern: azure-pipelines.yml
    match_class: no_match
  - pattern: azure-pipelines.yaml
    match_class: no_match
  - pattern: pipelines/*.yml
    match_class: no_match
  - pattern: pipelines/*.yaml
    match_class: no_match
- id: container-build-resiliency
  patterns:
  - pattern: Dockerfile
    match_class: disabled_domain_presence_only
    production_files: 0
    production_hits: 0
    production_samples: []
    flattened_key_matches: []
    filename_matches:
    - source/Dockerfile (disabled:container_build)
    test_files: 0
    disabled_domain_presence:
      source/Jenkinsfile: 1
  - pattern: Dockerfile.*
    match_class: no_match
  - pattern: docker/*.Dockerfile
    match_class: no_match
  - pattern: container/*.Dockerfile
    match_class: no_match
- id: kubernetes-deployment-resiliency
  patterns:
  - pattern: deployment*.yml
    match_class: no_match
  - pattern: deployment*.yaml
    match_class: no_match
  - pattern: statefulset*.yml
    match_class: no_match
  - pattern: statefulset*.yaml
    match_class: no_match
  - pattern: service*.yml
    match_class: no_match
  - pattern: service*.yaml
    match_class: no_match
  - pattern: k8s/**/*.yml
    match_class: no_match
  - pattern: k8s/**/*.yaml
    match_class: no_match
  - pattern: manifests/**/*.yml
    match_class: no_match
  - pattern: manifests/**/*.yaml
    match_class: no_match
- id: helm-kustomize-resiliency
  patterns:
  - pattern: Chart.yaml
    match_class: no_match
  - pattern: values*.yml
    match_class: no_match
  - pattern: values*.yaml
    match_class: no_match
  - pattern: templates/**/*.yaml
    match_class: no_match
  - pattern: kustomization.yml
    match_class: no_match
  - pattern: kustomization.yaml
    match_class: no_match
  - pattern: overlays/**/*.yml
    match_class: no_match
  - pattern: overlays/**/*.yaml
    match_class: no_match
```

```yaml
inventory_dependency_build_matches:
  matches:
  - standard: mongodb
    dependency: spring-boot-starter-data-mongodb
    line: source/build.gradle:43
    evidence: EV-A-201
  - standard: confluent-kafka
    dependency: spring-kafka
    line: source/build.gradle:48
    evidence: EV-A-202
    related:
      kafka-clients 3.9.1: EV-A-210
  - standard: storage-blob
    dependency: azure-storage-blob
    line: source/build.gradle:83
    evidence: EV-A-208
    related_configuration: EV-A-222
  - standard: http-client
    dependency: spring-webflux
    line: source/build.gradle:66 (org.springframework:spring-webflux:6.1.14)
    related:
      spring-boot-starter-webflux: EV-A-205
  - standard: http-client
    dependency: okhttp
    line: source/build.gradle:108
    note: testImplementation only
  rule: a build dependency alone is declared_only and activates nothing; it supports production-code confirmation by the owning topic
  kafka_bootstrap_binding_in_code: EV-A-239
```

### Standard Resolution

```yaml
standard_resolution:
- id: keyvault
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No inventory dependency, repository pattern, or capability matched; scope entry out_of_scope; context expectation not_expected.
  activation_signal: none
- id: cosmosdb
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Cosmos SDK pattern or dependency; Mongo driver use alone does not activate Cosmos SDK controls; scope out_of_scope.
  activation_signal: none
- id: mongodb
  registry_section: standards
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: repository_pattern_evidence
    matched: MongoTemplate
    evidence: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java (EV-A-230)
  - signal: repository_pattern_evidence
    matched: MongoRepository
    evidence: EV-A-236
  - signal: repository_pattern_evidence
    matched: org.springframework.data.mongodb
    evidence: EV-A-235
  - signal: production_code_evidence
    matched: MongoClient and MongoTemplate beans, Mongo repositories (topic C)
    evidence: EV-C-001, EV-C-003, EV-C-004, EV-C-009, EV-C-062
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Dependency-specific production patterns observed; native MongoDB (Atlas per approved context) binds to mongodb scope (in_scope).
  activation_signal: production_code_evidence
  production_code_evidence_refs:
  - EV-C-001
  - EV-C-003
  - EV-C-004
  - EV-C-009
  - EV-C-062
- id: eventhubs
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Event Hubs signal; scope out_of_scope.
  activation_signal: none
- id: storage-blob
  registry_section: standards
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: repository_pattern_evidence
    matched: BlobServiceClientBuilder
    evidence: EV-A-229
  - signal: repository_pattern_evidence
    matched: BlobContainerClient
    evidence: EV-A-237
  - signal: repository_pattern_evidence
    matched: BlobClient
    evidence: EV-A-238
  - signal: production_code_evidence
    matched: BlobServiceClientBuilder constructions and Blob client calls (topic F)
    evidence: EV-F-001, EV-F-005, EV-F-006, EV-F-007
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Dependency-specific production patterns observed; scope in_scope; context expectation required.
  activation_signal: production_code_evidence
  production_code_evidence_refs:
  - EV-F-001
  - EV-F-005
  - EV-F-006
  - EV-F-007
- id: azure-sql
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals:
  - signal: repository_pattern_evidence
    matched: spring.datasource.url
    evidence: source/src/test/resources/application-test.yml:11 (EV-A-243)
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: pattern_match_not_production_evidence
  rationale: Only match is test configuration (H2 URL) and the pattern is generic (shared with postgresql); no jdbc:sqlserver, mssql-jdbc, or SQLServerDataSource; scope out_of_scope.
  activation_signal: none
- id: postgresql
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals:
  - signal: repository_pattern_evidence
    matched: spring.datasource.url
    evidence: source/src/test/resources/application-test.yml:11 (EV-A-243)
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: pattern_match_not_production_evidence
  rationale: Only match is test configuration (H2 URL); generic pattern; no PostgreSQL driver or URL; scope out_of_scope.
  activation_signal: none
- id: apim
  registry_section: standards
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: repository_pattern_evidence
    matched: Ocp-Apim-Subscription-Key
    evidence: DCATUtil.setHeaders (EV-A-224); application.yml apimApiHeader (EV-A-219)
  - signal: production_code_evidence
    matched: DCATUtil.passInfoToDCAT PUT with Ocp-Apim-Subscription-Key and APIM bearer token (topic E)
    evidence: EV-E-083, EV-E-084, EV-E-085, EV-E-086
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Dependency-specific APIM header pattern in production code and configuration; scope in_scope; platform expectation required. The registry entry declares no inventory_capabilities, so the capability route is not available.
  activation_signal: production_code_evidence
  production_code_evidence_refs:
  - EV-E-083
  - EV-E-084
  - EV-E-085
  - EV-E-086
- id: appgateway-glb
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: in_scope
  exclusion_reason: no_signal_matched
  rationale: No repository pattern matched (no forward-headers strategy, ForwardedHeaderFilter, X-Forwarded-For, or actuator/health/readiness literal); approved context declares no ingress capability and sets platform expectation not_expected, so the capability_supported_entry_rule is not triggered. Scope entry is in_scope conditional on production use.
  activation_signal: none
- id: http-client
  registry_section: standards
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: repository_pattern_evidence
    matched: WebClient
    evidence: EV-A-232
  - signal: repository_pattern_evidence
    matched: RestTemplate
    evidence: EV-A-233
  - signal: production_code_evidence
    matched: WebClient and RestTemplate bean and per-call constructions with outbound calls (topic E)
    evidence: EV-E-040, EV-E-041, EV-E-053, EV-E-054, EV-E-056
  evaluation_mode: full
  shared_service_effective_scope: not_applicable
  exclusion_reason: none
  rationale: Cross-cutting client standard; WebClient and RestTemplate observed in production code; standard declares no shared service, so the scope gate passes.
  activation_signal: production_code_evidence
  production_code_evidence_refs:
  - EV-E-040
  - EV-E-041
  - EV-E-053
  - EV-E-054
  - EV-E-056
- id: confluent-kafka
  registry_section: standards
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: repository_pattern_evidence
    matched: KafkaTemplate
    evidence: EV-A-228
  - signal: repository_pattern_evidence
    matched: spring.kafka.bootstrap-servers
    evidence: application.yml:90 (EV-A-216)
  - signal: repository_pattern_evidence
    matched: KafkaListener
    evidence: conditional listener (EV-A-227, EV-A-226)
  - signal: production_code_evidence
    matched: KafkaPublishConfig producer factory and KafkaTemplate used by KafkaPublishService.sendMessage (topic D)
    evidence: EV-D-013, EV-D-015, EV-D-016, EV-D-019, EV-D-020
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Dependency-specific Kafka patterns in production code and configuration; scope in_scope; context expectation required; scenario from approved context (Rule 006 draft).
  activation_signal: production_code_evidence
  production_code_evidence_refs:
  - EV-D-013
  - EV-D-015
  - EV-D-016
  - EV-D-019
  - EV-D-020
- id: dse-cassandra
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No DSE/Cassandra signal; scope out_of_scope.
  activation_signal: none
- id: azure-managed-redis
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Redis signal; scope out_of_scope.
  activation_signal: none
- id: aks-istio
  registry_section: standards
  candidate_status: activated
  activation_route: approved_target_platform_capability
  matched_signals:
  - signal: architecture_declared_capability
    matched: 'runtime_platform: aks'
    evidence: 'application-architecture-context.yml runtime_expectations jvm-runtime source/target execution_platform: aks (EV-A-018); platform_capability_expectations aks-istio optional (EV-A-050)'
  evaluation_mode: repository_verifiable_controls_only
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Approved context declares AKS execution; registry entry sets capability_activation_allowed true; scope in_scope. No repository Istio or mesh pattern matched; integration-dependent controls remain not_assessed.
  activation_signal: architecture_declared_capability
  integration_status: unconfirmed_in_repository
  capability_key_mapping: 'approved context declares execution_platform: aks under runtime_expectations.jvm-runtime (source and target); interpreted as the registry runtime_platform: aks capability (K9)'
- id: azure-functions
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Azure Functions pattern; context declares no runtime_platform azure-function (expectation not_expected); scope out_of_scope.
  activation_signal: none
- id: jvm-runtime
  registry_section: standards
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: repository_pattern_evidence
    matched: build.gradle
    evidence: source/build.gradle (EV-A-198)
  - signal: repository_pattern_evidence
    matched: 'inventory_capabilities language: java / framework: spring-boot / runtime: jvm via repository-derived profile'
    evidence: EV-A-199, EV-A-215
  - signal: production_code_evidence
    matched: Gradle Spring Boot 3.3.4 build with Java 17 and a single @SpringBootApplication (topic B)
    evidence: EV-B-001, EV-B-002, EV-B-019, EV-A-215
  evaluation_mode: full
  shared_service_effective_scope: not_applicable
  exclusion_reason: none
  rationale: Repository build element and repository-derived Java/Spring Boot profile; registry entry does not set capability_activation_allowed, so the context jvm-runtime required expectation alone is capability_activation_not_accepted_by_registry; standard declares no shared service.
  activation_signal: production_code_evidence
  production_code_evidence_refs:
  - EV-B-001
  - EV-B-002
  - EV-B-019
  - EV-A-215
- id: frontend-web-client
  registry_section: standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled; no package.json in source/.
  activation_signal: none
- id: angular-rxjs
  registry_section: standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled.
  activation_signal: none
- id: react-ui
  registry_section: standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled.
  activation_signal: none
- id: frontend-ssr-server
  registry_section: standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled (ssr gate not evaluated).
  activation_signal: none
- id: cicd-pipeline-resiliency
  registry_section: assessment_domain_standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: cicd_pipeline is disabled; repository contains .github/workflows/*.yml (5 files), presence only.
  activation_signal: none
- id: container-build-resiliency
  registry_section: assessment_domain_standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: container_build is disabled; source/Dockerfile present, presence only.
  activation_signal: none
- id: kubernetes-deployment-resiliency
  registry_section: assessment_domain_standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: deployment_configuration is disabled; no matching manifest paths.
  activation_signal: none
- id: helm-kustomize-resiliency
  registry_section: assessment_domain_standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: deployment_configuration is disabled; no Chart.yaml, values*, or kustomization files.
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

## Inventory Summary

```yaml
inventory_summary:
  evidence_items_by_topic:
    A: 243
    B: 168
    C: 98
    D: 80
    E: 121
    F: 97
    G: 57
  evidence_items_total: 864
  evidence_gaps_by_topic:
    A: 10
    B: 7
    C: 6
    D: 8
    E: 7
    F: 6
    G: 8
  evidence_gaps_total: 52
  uncertainties_by_topic:
    A: 14
    B: 7
    C: 6
    D: 7
    E: 6
    F: 9
    G: 11
  uncertainties_total: 60
  standard_candidates: 24
  standards_by_status:
    not_activated: 9
    activated_production_dependency: 6
    activated_approved_target_platform_capability: 1
    not_applicable: 8
  dependency_standards_to_load:
  - mongodb
  - storage-blob
  - apim
  - http-client
  - confluent-kafka
  - aks-istio
  - jvm-runtime
  baseline_standards:
  - springboot-aks-active-active-master
  assessment_domain_standards_to_load: []
  dependency_standard_gaps:
  - ibm-db2
  - togglz-mongodb-feature-flags
  - liquibase-mongodb
  - graphql
  confirmed_dependencies:
  - mongodb
  - confluent-kafka
  - storage-blob
  - apim
  - http-client
  - jvm-runtime
  - ibm-db2
  - togglz-mongodb-feature-flags
  - liquibase-mongodb
  - graphql
  declared_only_dependency_count: 10
  repository_observed_interactions:
    inbound_contracts: 17
    inbound_rest_operations: 261
    inbound_graphql_query_fields: 1
    direct_outbound_dependencies: 22
    produced_events: 1
    consumed_events: 0
    scheduled_workloads: 6
    direct_state_stores: 4
    direct_secret_sources: 15
    unresolved_endpoint_aliases: 22
  health_probe_controls:
    total: 54
    by_load_status:
      baseline_master: 16
      loaded_full: 18
      loaded_repository_verifiable_only: 9
      not_activated: 11
  external_side_effects: 12
  mongodb_scope_bindings:
  - MDB-INT-001
  - MDB-INT-002
  - MDB-INT-003
  architecture_conflicts:
  - ARCH-CONFLICT-001
  kafka_operating_scenario: independent_regional_active_active (KAFKA-SCENARIO-006, consistent)
  composer_adjustments:
  - ADJ-001
  - ADJ-002
  - ADJ-003
  composer_reconciliations:
  - RCN-001
  - RCN-002
  - RCN-003
  - RCN-004
  - RCN-005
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
    identifier: sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550
    file_count: 2131
```

### Evidence Register: Topic A (Governance, Scope, Registry, Scenario, Snapshot)

```yaml
evidence_A:
- id: EV-A-001
  file: application-context/assessment-scope-context.yml
  symbol: assessment_scope_context
  start_line: 2
  end_line: 7
  observation: Front matter declares schema_version 1.1.0, document_type assessment_scope_context, lifecycle_status active, context_id default-assessment-scope, context_version 1.1.0, owner Cloud Architecture Team.
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 7
    status: exact
- id: EV-A-002
  file: application-context/assessment-scope-context.yml
  symbol: assessment_scope
  start_line: 9
  end_line: 17
  observation: application_code and application_configuration are enabled; container_build, cicd_pipeline, deployment_configuration, frontend_application, infrastructure_as_code, and deployed_infrastructure are disabled.
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 17
    status: exact
- id: EV-A-003
  file: application-context/assessment-scope-context.yml
  symbol: scope_rules
  start_line: 18
  end_line: 24
  observation: 'scope_rules: repository_owned_only true, externally_owned_assets evidence_gap_only, missing_context_behavior use_governed_defaults, unknown_ownership_behavior not_assessed, deployed_infrastructure_findings_allowed false, pcf_findings_allowed false.'
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 24
    status: exact
- id: EV-A-004
  file: application-context/assessment-scope-context.yml
  symbol: external_configuration_sources
  start_line: 25
  end_line: 28
  observation: Comment states meitem-service has no Spring Cloud Config client and configuration is supplied through environment variables from the externally owned Helm configmap; external_configuration_sources is an empty list.
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 28
    status: exact
- id: EV-A-005
  file: application-context/assessment-scope-context.yml
  symbol: finding_selection
  start_line: 30
  end_line: 40
  observation: finding_selection mode all_priorities with include_priorities P0, P1, P2, P3; include_conditional_findings true, include_verified_controls false, include_evidence_gaps true, excluded_priority_behavior omit_from_filtered_report.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 40
    status: exact
- id: EV-A-006
  file: application-context/assessment-scope-context.yml
  symbol: testing_output
  start_line: 41
  end_line: 48
  observation: testing_output mode hidden; show_test_findings true; show_test_code, show_validation_commands, show_acceptance_criteria, show_validation_evidence, include_consolidated_validation_strategy false.
  confidence: high
  original_line_range:
    start_line: 41
    end_line: 48
    status: exact
- id: EV-A-007
  file: application-context/assessment-scope-context.yml
  symbol: finding_classification_output
  start_line: 50
  end_line: 55
  observation: finding_classification_output includes both classes, report_section_order [resiliency, non_resiliency], priority_order_within_each_class [P0, P1, P2, P3], and an extra key non_resiliency_allowed_priorities [P2, P3].
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 55
    status: exact
- id: EV-A-008
  file: grounding/governance/assessment-scope-schema.yml
  symbol: assessment_scope_schema
  start_line: 2
  end_line: 6
  observation: 'Schema front matter: schema_version 1.1.0, document_type assessment_scope_schema, schema_id ASSESSMENT-SCOPE-CONTEXT, lifecycle_status active.'
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 6
    status: exact
- id: EV-A-009
  file: grounding/governance/assessment-scope-schema.yml
  symbol: allowed_domains
  start_line: 8
  end_line: 16
  observation: Allowed status values per domain; frontend_application allows inventory_only; infrastructure_as_code allows disabled, inventory_only, findings_enabled; deployed_infrastructure allows only disabled.
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 16
    status: exact
- id: EV-A-010
  file: grounding/governance/assessment-scope-schema.yml
  symbol: defaults
  start_line: 17
  end_line: 25
  observation: 'Schema defaults: application_code and application_configuration enabled; all other domains disabled.'
  confidence: high
  original_line_range:
    start_line: 17
    end_line: 25
    status: exact
- id: EV-A-011
  file: grounding/governance/assessment-scope-schema.yml
  symbol: testing_output_schema
  start_line: 47
  end_line: 73
  observation: 'testing_output_schema: mode required with allowed values full, summary, roadmap_only, hidden; the show_* and include_consolidated_validation_strategy fields are booleans.'
  confidence: high
  original_line_range:
    start_line: 47
    end_line: 73
    status: exact
- id: EV-A-012
  file: grounding/governance/assessment-scope-schema.yml
  symbol: report_finding_selection
  start_line: 75
  end_line: 100
  observation: report_finding_selection allowed_modes all_priorities and priority_filter; allowed_priorities P0-P3; validation rules require unique allowed priorities.
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 100
    status: exact
- id: EV-A-013
  file: grounding/governance/assessment-scope-schema.yml
  symbol: finding_classification_output
  start_line: 101
  end_line: 105
  observation: Schema finding_classification_output declares include_resiliency_findings, include_non_resiliency_findings, report_section_order required [resiliency, non_resiliency], priority_order_within_each_class required [P0, P1, P2, P3]; no non_resiliency_allowed_priorities key is declared.
  confidence: high
  original_line_range:
    start_line: 101
    end_line: 105
    status: exact
- id: EV-A-014
  file: grounding/governance/assessment-scope-schema.yml
  symbol: shared_service_scope_boundary
  start_line: 107
  end_line: 111
  observation: Shared-service scope is governed by shared-service-assessment-scope-schema.yml at architecture_context.shared_service_assessment_scope and is separate from artifact-domain scope.
  confidence: high
  original_line_range:
    start_line: 107
    end_line: 111
    status: exact
- id: EV-A-015
  file: grounding/governance/assessment-scope-schema.yml
  symbol: external_configuration_sources_schema
  start_line: 113
  end_line: 161
  observation: external_configuration_sources is a list with default []; item fields and validation rules for declared mirrors.
  confidence: high
  original_line_range:
    start_line: 113
    end_line: 161
    status: exact
- id: EV-A-016
  file: application-context/application-architecture-context.yml
  symbol: application_architecture_context
  start_line: 2
  end_line: 4
  observation: 'Context front matter: schema_version 3.1.0, document_type application_architecture_context, lifecycle_status approved.'
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 4
    status: exact
- id: EV-A-017
  file: application-context/application-architecture-context.yml
  symbol: metadata
  start_line: 7
  end_line: 22
  observation: 'metadata: application_name MEITEM (Merchandising Item), repository_name meitem-service, business_role, context_owner MEITEM Team, lifecycle_status approved, approval_reference not_provided, approved_by MEITEM Team, approved_at 2026-11-12, version 1.0.0, sample_only false, source_state_is_illustrative false; no context_id field.'
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 22
    status: exact
- id: EV-A-018
  file: application-context/application-architecture-context.yml
  symbol: runtime_expectations
  start_line: 24
  end_line: 54
  observation: 'runtime_expectations: jvm-runtime required; source and target execution_platform aks, containerized true, runtime_version and minimum_runtime_version unknown; target required_capabilities container_awareness, bounded_heap_strategy, graceful_shutdown, readiness_withdrawal, runtime_observability.'
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 54
    status: exact
- id: EV-A-019
  file: application-context/application-architecture-context.yml
  symbol: source
  start_line: 57
  end_line: 65
  observation: 'Source (current_baseline): operating_model active_standby, traffic_model single_active, regions westus primary active and eastus disaster_recovery standby.'
  confidence: high
  original_line_range:
    start_line: 57
    end_line: 65
    status: exact
- id: EV-A-020
  file: application-context/application-architecture-context.yml
  symbol: target
  start_line: 66
  end_line: 74
  observation: 'Target (approved_target_deployment): operating_model active_active, traffic_model multi_active, regions westus2 active and westus active.'
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 74
    status: exact
- id: EV-A-021
  file: application-context/application-architecture-context.yml
  symbol: transition
  start_line: 75
  end_line: 81
  observation: 'transition: source_to_target, assessment_focus target_state_code_readiness, source and target regions must not be merged; source/target difference is not a defect by itself.'
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 81
    status: exact
- id: EV-A-022
  file: application-context/application-architecture-context.yml
  symbol: authoritative_state
  start_line: 83
  end_line: 88
  observation: 'authoritative_state: dependency mongodb, role authoritative_business_state, source active_standby, target active_active.'
  confidence: high
  original_line_range:
    start_line: 83
    end_line: 88
    status: exact
- id: EV-A-023
  file: application-context/application-architecture-context.yml
  symbol: dependency_variants
  start_line: 90
  end_line: 93
  observation: 'dependency_variants.mongodb: source provider atlas deployment_model replica_set; target provider atlas deployment_model global_cluster. No cosmosdb variant declared.'
  confidence: high
  original_line_range:
    start_line: 90
    end_line: 93
    status: exact
- id: EV-A-024
  file: application-context/application-architecture-context.yml
  symbol: source
  start_line: 97
  end_line: 99
  observation: 'Atlas source contract: contract_status current_baseline with a description that reads as template instruction text (replace with the actual current topology).'
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 99
    status: exact
- id: EV-A-025
  file: application-context/application-architecture-context.yml
  symbol: target
  start_line: 100
  end_line: 127
  observation: 'Atlas target contract: contract_status approved, approval_reference Atlas-design.md#contract, single_primary_per_shard true, unrestricted_multi_primary_per_record false, zones westus2-zone and westus-zone (electable regions include eastus), shard-key, uniqueness, write-concern, read, read-your-writes, election references to Atlas-design.md#contract; operation/event identity, dedup, DB-Kafka completion references to Processing-design.md#contract.'
  confidence: high
  original_line_range:
    start_line: 100
    end_line: 127
    status: exact
- id: EV-A-026
  file: application-context/application-architecture-context.yml
  symbol: kafka_operating_model
  start_line: 129
  end_line: 142
  observation: 'kafka_operating_model: scenario_policy_id KAFKA-OPERATING-SCENARIO, expected_scenario_rule_id KAFKA-SCENARIO-006; source active_standby single_active; target independent_regional_active_active multi_active; both independent_regional_clusters, stretched_cluster false, cluster_per_region true.'
  confidence: high
  original_line_range:
    start_line: 129
    end_line: 142
    status: exact
- id: EV-A-027
  file: application-context/application-architecture-context.yml
  symbol: shared_service_operating_models
  start_line: 144
  end_line: 158
  observation: 'shared_service_operating_models (contract 1.1.0, default_assessment_state target): mongodb and confluent-kafka source active_standby, target active_active.'
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 158
    status: exact
- id: EV-A-028
  file: application-context/application-architecture-context.yml
  symbol: mongodb
  start_line: 162
  end_line: 171
  observation: 'MongoDB connectivity: source driver_topology_discovery; target atlas_global_cluster_driver_discovery with topology discovery required, recover_without_process_restart true, external evidence required for deployed zones/shards, electable nodes/quorum, regional failover.'
  confidence: high
  original_line_range:
    start_line: 162
    end_line: 171
    status: exact
- id: EV-A-029
  file: application-context/application-architecture-context.yml
  symbol: confluent-kafka
  start_line: 172
  end_line: 193
  observation: 'Kafka connectivity: independent_regional_clusters with local_region_affinity_required; mirroring_contract topic_mirroring_required true, mechanisms cluster_linking or approved_replication_platform, business and compacted topics, offset_translation_required true, failover_requires_topic_availability true, references to Kafka-design.md#contract.'
  confidence: high
  original_line_range:
    start_line: 172
    end_line: 193
    status: exact
- id: EV-A-030
  file: application-context/application-architecture-context.yml
  symbol: default_scope
  start_line: 196
  end_line: 198
  observation: 'shared_service_assessment_scope header: contract_version 1.0.0, default_scope in_scope, canonical_key_source dependency_standard_registry.'
  confidence: high
  original_line_range:
    start_line: 196
    end_line: 198
    status: exact
- id: EV-A-031
  file: application-context/application-architecture-context.yml
  symbol: aks-istio
  start_line: 200
  end_line: 204
  observation: 'Scope entry aks-istio: assessment_scope in_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 200
    end_line: 204
    status: exact
- id: EV-A-032
  file: application-context/application-architecture-context.yml
  symbol: apim
  start_line: 205
  end_line: 209
  observation: 'Scope entry apim: assessment_scope in_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 205
    end_line: 209
    status: exact
- id: EV-A-033
  file: application-context/application-architecture-context.yml
  symbol: appgateway-glb
  start_line: 210
  end_line: 214
  observation: 'Scope entry appgateway-glb: assessment_scope in_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 210
    end_line: 214
    status: exact
- id: EV-A-034
  file: application-context/application-architecture-context.yml
  symbol: azure-functions
  start_line: 215
  end_line: 219
  observation: 'Scope entry azure-functions: assessment_scope out_of_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 215
    end_line: 219
    status: exact
- id: EV-A-035
  file: application-context/application-architecture-context.yml
  symbol: azure-managed-redis
  start_line: 220
  end_line: 224
  observation: 'Scope entry azure-managed-redis: assessment_scope out_of_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 220
    end_line: 224
    status: exact
- id: EV-A-036
  file: application-context/application-architecture-context.yml
  symbol: azure-sql
  start_line: 225
  end_line: 229
  observation: 'Scope entry azure-sql: assessment_scope out_of_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 225
    end_line: 229
    status: exact
- id: EV-A-037
  file: application-context/application-architecture-context.yml
  symbol: cosmosdb
  start_line: 230
  end_line: 234
  observation: 'Scope entry cosmosdb: assessment_scope out_of_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 230
    end_line: 234
    status: exact
- id: EV-A-038
  file: application-context/application-architecture-context.yml
  symbol: dse-cassandra
  start_line: 235
  end_line: 239
  observation: 'Scope entry dse-cassandra: assessment_scope out_of_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 235
    end_line: 239
    status: exact
- id: EV-A-039
  file: application-context/application-architecture-context.yml
  symbol: eventhubs
  start_line: 240
  end_line: 244
  observation: 'Scope entry eventhubs: assessment_scope out_of_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 240
    end_line: 244
    status: exact
- id: EV-A-040
  file: application-context/application-architecture-context.yml
  symbol: keyvault
  start_line: 245
  end_line: 249
  observation: 'Scope entry keyvault: assessment_scope out_of_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 245
    end_line: 249
    status: exact
- id: EV-A-041
  file: application-context/application-architecture-context.yml
  symbol: postgresql
  start_line: 250
  end_line: 254
  observation: 'Scope entry postgresql: assessment_scope out_of_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 250
    end_line: 254
    status: exact
- id: EV-A-042
  file: application-context/application-architecture-context.yml
  symbol: storage-blob
  start_line: 255
  end_line: 259
  observation: 'Scope entry storage-blob: assessment_scope in_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 255
    end_line: 259
    status: exact
- id: EV-A-043
  file: application-context/application-architecture-context.yml
  symbol: databricks
  start_line: 260
  end_line: 265
  observation: 'Scope entry databricks: assessment_scope out_of_scope, scope_owner data_platform_team, external_assessment_reference not_provided.'
  confidence: high
  original_line_range:
    start_line: 260
    end_line: 265
    status: exact
- id: EV-A-044
  file: application-context/application-architecture-context.yml
  symbol: elasticsearch
  start_line: 266
  end_line: 271
  observation: 'Scope entry elasticsearch: assessment_scope out_of_scope, scope_owner search_platform_team, external_assessment_reference not_provided.'
  confidence: high
  original_line_range:
    start_line: 266
    end_line: 271
    status: exact
- id: EV-A-045
  file: application-context/application-architecture-context.yml
  symbol: mongodb
  start_line: 272
  end_line: 275
  observation: 'Scope entry mongodb: assessment_scope in_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 272
    end_line: 275
    status: exact
- id: EV-A-046
  file: application-context/application-architecture-context.yml
  symbol: confluent-kafka
  start_line: 276
  end_line: 279
  observation: 'Scope entry confluent-kafka: assessment_scope in_scope, scope_owner application_architecture.'
  confidence: high
  original_line_range:
    start_line: 276
    end_line: 279
    status: exact
- id: EV-A-047
  file: application-context/application-architecture-context.yml
  symbol: reporting
  start_line: 280
  end_line: 283
  observation: 'Scope reporting: render_scope_summary true; non-in-scope records are not defects and receive no priority.'
  confidence: high
  original_line_range:
    start_line: 280
    end_line: 283
    status: exact
- id: EV-A-048
  file: application-context/application-architecture-context.yml
  symbol: allowed_expected_statuses
  start_line: 290
  end_line: 294
  observation: 'Allowed expectation statuses: required, optional, not_expected, unknown.'
  confidence: high
  original_line_range:
    start_line: 290
    end_line: 294
    status: exact
- id: EV-A-049
  file: application-context/application-architecture-context.yml
  symbol: dependency_expectations
  start_line: 295
  end_line: 305
  observation: 'dependency_expectations: mongodb, confluent-kafka, storage-blob required; azure-managed-redis, azure-sql, cosmosdb, dse-cassandra, eventhubs, keyvault, postgresql not_expected.'
  confidence: high
  original_line_range:
    start_line: 295
    end_line: 305
    status: exact
- id: EV-A-050
  file: application-context/application-architecture-context.yml
  symbol: platform_capability_expectations
  start_line: 306
  end_line: 311
  observation: 'platform_capability_expectations: jvm-runtime required, aks-istio optional, apim required, appgateway-glb not_expected, azure-functions not_expected.'
  confidence: high
  original_line_range:
    start_line: 306
    end_line: 311
    status: exact
- id: EV-A-051
  file: application-context/application-architecture-context.yml
  symbol: external_side_effects
  start_line: 313
  end_line: 315
  observation: 'external_side_effects: present unknown, types [].'
  confidence: high
  original_line_range:
    start_line: 313
    end_line: 315
    status: exact
- id: EV-A-052
  file: application-context/application-architecture-context.yml
  symbol: assessment_guidance
  start_line: 317
  end_line: 329
  observation: 'assessment_guidance: context is primary architecture authority; repository evidence validates implementation; conflicts route to architecture review; assess code against target; do not merge source and target regions.'
  confidence: high
  original_line_range:
    start_line: 317
    end_line: 329
    status: exact
- id: EV-A-053
  file: application-context/application-architecture-context.yml
  symbol: finding_boundary
  start_line: 330
  end_line: 335
  observation: 'Boundary: repository evidence required; missing deployed target infrastructure is an evidence gap; context conflict is not a code defect; infrastructure_findings_allowed false.'
  confidence: high
  original_line_range:
    start_line: 330
    end_line: 335
    status: exact
- id: EV-A-054
  file: application-context/assessment-context.md
  symbol: Assessment Goal
  start_line: 1
  end_line: 15
  observation: assessment-context.md states Application MEITEM (Merchandising Item) - meitem-service, Language Java 17, Framework Spring Boot 3.3, Runtime AKS; the Assessment Goal line has no value.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 15
    status: exact
- id: EV-A-055
  file: application-context/reference-architecture-registry.yml
  symbol: registry_id
  start_line: 9
  end_line: 15
  observation: 'Reference architecture registry: registry_id ECOMMERCE-AZURE-SHARED-SERVICES, lifecycle_status approved; consumed by Prompt 3B (presentation input, not repository evidence).'
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 15
    status: exact
- id: EV-A-056
  file: application-context/designs/Atlas-design.md
  symbol: decision_id
  start_line: 2
  end_line: 8
  observation: 'Design front matter: decision_id ADR-ATLAS-001, status approved, version 2.1.0, approved_by Architecture, database, and application owners, approved_at 2026-11-04.'
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 8
    status: exact
- id: EV-A-057
  file: application-context/designs/Atlas-design.md
  symbol: '## Contract'
  start_line: 15
  end_line: 15
  observation: 'Heading ''## Contract'' exists, providing the #contract anchor referenced by the architecture context.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 15
    status: exact
- id: EV-A-058
  file: application-context/designs/Atlas-design.md
  symbol: Zone ownership
  start_line: 19
  end_line: 19
  observation: Contract row 'Zone ownership'.
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 19
    status: exact
- id: EV-A-059
  file: application-context/designs/Atlas-design.md
  symbol: Ownership assignment
  start_line: 20
  end_line: 20
  observation: Contract row 'Ownership assignment'.
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 20
    status: exact
- id: EV-A-060
  file: application-context/designs/Atlas-design.md
  symbol: Zones
  start_line: 21
  end_line: 21
  observation: Contract row 'Zones'.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 21
    status: exact
- id: EV-A-061
  file: application-context/designs/Atlas-design.md
  symbol: Shard keys
  start_line: 22
  end_line: 22
  observation: Contract row 'Shard keys'.
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 22
    status: exact
- id: EV-A-062
  file: application-context/designs/Atlas-design.md
  symbol: Unsharded collections
  start_line: 23
  end_line: 23
  observation: Contract row 'Unsharded collections'.
  confidence: high
  original_line_range:
    start_line: 23
    end_line: 23
    status: exact
- id: EV-A-063
  file: application-context/designs/Atlas-design.md
  symbol: Uniqueness
  start_line: 24
  end_line: 24
  observation: Contract row 'Uniqueness'.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 24
    status: exact
- id: EV-A-064
  file: application-context/designs/Atlas-design.md
  symbol: Cross-zone lookups
  start_line: 25
  end_line: 25
  observation: Contract row 'Cross-zone lookups'.
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 25
    status: exact
- id: EV-A-065
  file: application-context/designs/Atlas-design.md
  symbol: Write durability
  start_line: 26
  end_line: 26
  observation: Contract row 'Write durability'.
  confidence: high
  original_line_range:
    start_line: 26
    end_line: 26
    status: exact
- id: EV-A-066
  file: application-context/designs/Atlas-design.md
  symbol: Read consistency
  start_line: 27
  end_line: 27
  observation: Contract row 'Read consistency'.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 27
    status: exact
- id: EV-A-067
  file: application-context/designs/Atlas-design.md
  symbol: Read-your-writes
  start_line: 28
  end_line: 28
  observation: Contract row 'Read-your-writes'.
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 28
    status: exact
- id: EV-A-068
  file: application-context/designs/Atlas-design.md
  symbol: Election and partition
  start_line: 29
  end_line: 29
  observation: Contract row 'Election and partition'.
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 29
    status: exact
- id: EV-A-069
  file: application-context/designs/Atlas-design.md
  symbol: Readiness
  start_line: 30
  end_line: 30
  observation: Contract row 'Readiness'.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 30
    status: exact
- id: EV-A-070
  file: application-context/designs/Atlas-design.md
  symbol: Recovery
  start_line: 31
  end_line: 31
  observation: Contract row 'Recovery'.
  confidence: high
  original_line_range:
    start_line: 31
    end_line: 31
    status: exact
- id: EV-A-071
  file: application-context/designs/Atlas-design.md
  symbol: Applying the Contract
  start_line: 33
  end_line: 41
  observation: 'Applying the Contract: generic rules mapping any application''s collections/topics/flows to the contract; exceptions require an approved addendum referenced from the application context.'
  confidence: high
  original_line_range:
    start_line: 33
    end_line: 41
    status: exact
- id: EV-A-072
  file: application-context/designs/Kafka-design.md
  symbol: decision_id
  start_line: 2
  end_line: 8
  observation: 'Design front matter: decision_id ADR-KAFKA-001, status approved, version 2.1.0, approved_by Kafka platform and application owners, approved_at 2026-11-04.'
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 8
    status: exact
- id: EV-A-073
  file: application-context/designs/Kafka-design.md
  symbol: '## Contract'
  start_line: 15
  end_line: 15
  observation: 'Heading ''## Contract'' exists, providing the #contract anchor referenced by the architecture context.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 15
    status: exact
- id: EV-A-074
  file: application-context/designs/Kafka-design.md
  symbol: Clusters
  start_line: 19
  end_line: 19
  observation: Contract row 'Clusters'.
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 19
    status: exact
- id: EV-A-075
  file: application-context/designs/Kafka-design.md
  symbol: Topic ownership
  start_line: 20
  end_line: 20
  observation: Contract row 'Topic ownership'.
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 20
    status: exact
- id: EV-A-076
  file: application-context/designs/Kafka-design.md
  symbol: Replication
  start_line: 21
  end_line: 21
  observation: Contract row 'Replication'.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 21
    status: exact
- id: EV-A-077
  file: application-context/designs/Kafka-design.md
  symbol: Consumers
  start_line: 22
  end_line: 22
  observation: Contract row 'Consumers'.
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 22
    status: exact
- id: EV-A-078
  file: application-context/designs/Kafka-design.md
  symbol: Event identity
  start_line: 23
  end_line: 23
  observation: Contract row 'Event identity'.
  confidence: high
  original_line_range:
    start_line: 23
    end_line: 23
    status: exact
- id: EV-A-079
  file: application-context/designs/Kafka-design.md
  symbol: Loop prevention
  start_line: 24
  end_line: 24
  observation: Contract row 'Loop prevention'.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 24
    status: exact
- id: EV-A-080
  file: application-context/designs/Kafka-design.md
  symbol: Ordering
  start_line: 25
  end_line: 25
  observation: Contract row 'Ordering'.
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 25
    status: exact
- id: EV-A-081
  file: application-context/designs/Kafka-design.md
  symbol: Producer completion
  start_line: 26
  end_line: 26
  observation: Contract row 'Producer completion'.
  confidence: high
  original_line_range:
    start_line: 26
    end_line: 26
    status: exact
- id: EV-A-082
  file: application-context/designs/Kafka-design.md
  symbol: Offset recovery
  start_line: 27
  end_line: 27
  observation: Contract row 'Offset recovery'.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 27
    status: exact
- id: EV-A-083
  file: application-context/designs/Kafka-design.md
  symbol: Promotion and failback
  start_line: 28
  end_line: 28
  observation: Contract row 'Promotion and failback'.
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 28
    status: exact
- id: EV-A-084
  file: application-context/designs/Kafka-design.md
  symbol: Applying the Contract
  start_line: 30
  end_line: 40
  observation: 'Applying the Contract: generic rules mapping any application''s collections/topics/flows to the contract; exceptions require an approved addendum referenced from the application context.'
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 40
    status: exact
- id: EV-A-085
  file: application-context/designs/Processing-design.md
  symbol: decision_id
  start_line: 2
  end_line: 8
  observation: 'Design front matter: decision_id ADR-PROCESSING-001, status approved, version 2.1.0, approved_by Product, application, and database owners, approved_at 2026-11-04.'
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 8
    status: exact
- id: EV-A-086
  file: application-context/designs/Processing-design.md
  symbol: '## Contract'
  start_line: 15
  end_line: 15
  observation: 'Heading ''## Contract'' exists, providing the #contract anchor referenced by the architecture context.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 15
    status: exact
- id: EV-A-087
  file: application-context/designs/Processing-design.md
  symbol: Scope
  start_line: 19
  end_line: 19
  observation: Contract row 'Scope'.
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 19
    status: exact
- id: EV-A-088
  file: application-context/designs/Processing-design.md
  symbol: Operation identity
  start_line: 20
  end_line: 20
  observation: Contract row 'Operation identity'.
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 20
    status: exact
- id: EV-A-089
  file: application-context/designs/Processing-design.md
  symbol: Event identity
  start_line: 21
  end_line: 21
  observation: Contract row 'Event identity'.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 21
    status: exact
- id: EV-A-090
  file: application-context/designs/Processing-design.md
  symbol: Deduplication
  start_line: 22
  end_line: 22
  observation: Contract row 'Deduplication'.
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 22
    status: exact
- id: EV-A-091
  file: application-context/designs/Processing-design.md
  symbol: Atomic state change
  start_line: 23
  end_line: 23
  observation: Contract row 'Atomic state change'.
  confidence: high
  original_line_range:
    start_line: 23
    end_line: 23
    status: exact
- id: EV-A-092
  file: application-context/designs/Processing-design.md
  symbol: Concurrent attempts
  start_line: 24
  end_line: 24
  observation: Contract row 'Concurrent attempts'.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 24
    status: exact
- id: EV-A-093
  file: application-context/designs/Processing-design.md
  symbol: Offset completion
  start_line: 25
  end_line: 25
  observation: Contract row 'Offset completion'.
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 25
    status: exact
- id: EV-A-094
  file: application-context/designs/Processing-design.md
  symbol: Business skips
  start_line: 26
  end_line: 26
  observation: Contract row 'Business skips'.
  confidence: high
  original_line_range:
    start_line: 26
    end_line: 26
    status: exact
- id: EV-A-095
  file: application-context/designs/Processing-design.md
  symbol: Ambiguous outcome
  start_line: 27
  end_line: 27
  observation: Contract row 'Ambiguous outcome'.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 27
    status: exact
- id: EV-A-096
  file: application-context/designs/Processing-design.md
  symbol: Poison events
  start_line: 28
  end_line: 28
  observation: Contract row 'Poison events'.
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 28
    status: exact
- id: EV-A-097
  file: application-context/designs/Processing-design.md
  symbol: Replay
  start_line: 29
  end_line: 29
  observation: Contract row 'Replay'.
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 29
    status: exact
- id: EV-A-098
  file: application-context/designs/Processing-design.md
  symbol: Additional effects
  start_line: 30
  end_line: 30
  observation: Contract row 'Additional effects'.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 30
    status: exact
- id: EV-A-099
  file: application-context/designs/Processing-design.md
  symbol: Applying the Contract
  start_line: 32
  end_line: 40
  observation: 'Applying the Contract: generic rules mapping any application''s collections/topics/flows to the contract; exceptions require an approved addendum referenced from the application context.'
  confidence: high
  original_line_range:
    start_line: 32
    end_line: 40
    status: exact
- id: EV-A-100
  file: grounding/registry/dependency-standard-registry.yml
  symbol: registry_type
  start_line: 1
  end_line: 2
  observation: Registry schema_version 2.4, registry_type dependency_standard_registry.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 2
    status: exact
- id: EV-A-101
  file: grounding/registry/dependency-standard-registry.yml
  symbol: keyvault
  start_line: 4
  end_line: 21
  observation: Registry entry keyvault (standards).
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 21
    status: exact
- id: EV-A-102
  file: grounding/registry/dependency-standard-registry.yml
  symbol: cosmosdb
  start_line: 22
  end_line: 45
  observation: Registry entry cosmosdb (standards).
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 45
    status: exact
- id: EV-A-103
  file: grounding/registry/dependency-standard-registry.yml
  symbol: mongodb
  start_line: 46
  end_line: 86
  observation: Registry entry mongodb (standards).
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 86
    status: exact
- id: EV-A-104
  file: grounding/registry/dependency-standard-registry.yml
  symbol: eventhubs
  start_line: 87
  end_line: 105
  observation: Registry entry eventhubs (standards).
  confidence: high
  original_line_range:
    start_line: 87
    end_line: 105
    status: exact
- id: EV-A-105
  file: grounding/registry/dependency-standard-registry.yml
  symbol: storage-blob
  start_line: 106
  end_line: 123
  observation: Registry entry storage-blob (standards).
  confidence: high
  original_line_range:
    start_line: 106
    end_line: 123
    status: exact
- id: EV-A-106
  file: grounding/registry/dependency-standard-registry.yml
  symbol: azure-sql
  start_line: 124
  end_line: 141
  observation: Registry entry azure-sql (standards).
  confidence: high
  original_line_range:
    start_line: 124
    end_line: 141
    status: exact
- id: EV-A-107
  file: grounding/registry/dependency-standard-registry.yml
  symbol: postgresql
  start_line: 142
  end_line: 160
  observation: Registry entry postgresql (standards).
  confidence: high
  original_line_range:
    start_line: 142
    end_line: 160
    status: exact
- id: EV-A-108
  file: grounding/registry/dependency-standard-registry.yml
  symbol: apim
  start_line: 161
  end_line: 179
  observation: Registry entry apim (standards).
  confidence: high
  original_line_range:
    start_line: 161
    end_line: 179
    status: exact
- id: EV-A-109
  file: grounding/registry/dependency-standard-registry.yml
  symbol: appgateway-glb
  start_line: 180
  end_line: 199
  observation: Registry entry appgateway-glb (standards).
  confidence: high
  original_line_range:
    start_line: 180
    end_line: 199
    status: exact
- id: EV-A-110
  file: grounding/registry/dependency-standard-registry.yml
  symbol: http-client
  start_line: 200
  end_line: 220
  observation: Registry entry http-client (standards).
  confidence: high
  original_line_range:
    start_line: 200
    end_line: 220
    status: exact
- id: EV-A-111
  file: grounding/registry/dependency-standard-registry.yml
  symbol: confluent-kafka
  start_line: 221
  end_line: 247
  observation: Registry entry confluent-kafka (standards).
  confidence: high
  original_line_range:
    start_line: 221
    end_line: 247
    status: exact
- id: EV-A-112
  file: grounding/registry/dependency-standard-registry.yml
  symbol: dse-cassandra
  start_line: 248
  end_line: 273
  observation: Registry entry dse-cassandra (standards).
  confidence: high
  original_line_range:
    start_line: 248
    end_line: 273
    status: exact
- id: EV-A-113
  file: grounding/registry/dependency-standard-registry.yml
  symbol: azure-managed-redis
  start_line: 274
  end_line: 294
  observation: Registry entry azure-managed-redis (standards).
  confidence: high
  original_line_range:
    start_line: 274
    end_line: 294
    status: exact
- id: EV-A-114
  file: grounding/registry/dependency-standard-registry.yml
  symbol: aks-istio
  start_line: 295
  end_line: 314
  observation: Registry entry aks-istio (standards).
  confidence: high
  original_line_range:
    start_line: 295
    end_line: 314
    status: exact
- id: EV-A-115
  file: grounding/registry/dependency-standard-registry.yml
  symbol: azure-functions
  start_line: 315
  end_line: 337
  observation: Registry entry azure-functions (standards).
  confidence: high
  original_line_range:
    start_line: 315
    end_line: 337
    status: exact
- id: EV-A-116
  file: grounding/registry/dependency-standard-registry.yml
  symbol: jvm-runtime
  start_line: 338
  end_line: 361
  observation: Registry entry jvm-runtime (standards).
  confidence: high
  original_line_range:
    start_line: 338
    end_line: 361
    status: exact
- id: EV-A-117
  file: grounding/registry/dependency-standard-registry.yml
  symbol: frontend-web-client
  start_line: 362
  end_line: 386
  observation: Registry entry frontend-web-client (standards).
  confidence: high
  original_line_range:
    start_line: 362
    end_line: 386
    status: exact
- id: EV-A-118
  file: grounding/registry/dependency-standard-registry.yml
  symbol: angular-rxjs
  start_line: 387
  end_line: 421
  observation: Registry entry angular-rxjs (standards).
  confidence: high
  original_line_range:
    start_line: 387
    end_line: 421
    status: exact
- id: EV-A-119
  file: grounding/registry/dependency-standard-registry.yml
  symbol: react-ui
  start_line: 422
  end_line: 466
  observation: Registry entry react-ui (standards).
  confidence: high
  original_line_range:
    start_line: 422
    end_line: 466
    status: exact
- id: EV-A-120
  file: grounding/registry/dependency-standard-registry.yml
  symbol: frontend-ssr-server
  start_line: 467
  end_line: 499
  observation: Registry entry frontend-ssr-server (standards).
  confidence: high
  original_line_range:
    start_line: 467
    end_line: 499
    status: exact
- id: EV-A-121
  file: grounding/registry/dependency-standard-registry.yml
  symbol: cicd-pipeline-resiliency
  start_line: 501
  end_line: 515
  observation: Registry entry cicd-pipeline-resiliency (assessment_domain_standards).
  confidence: high
  original_line_range:
    start_line: 501
    end_line: 515
    status: exact
- id: EV-A-122
  file: grounding/registry/dependency-standard-registry.yml
  symbol: container-build-resiliency
  start_line: 516
  end_line: 528
  observation: Registry entry container-build-resiliency (assessment_domain_standards).
  confidence: high
  original_line_range:
    start_line: 516
    end_line: 528
    status: exact
- id: EV-A-123
  file: grounding/registry/dependency-standard-registry.yml
  symbol: kubernetes-deployment-resiliency
  start_line: 529
  end_line: 547
  observation: Registry entry kubernetes-deployment-resiliency (assessment_domain_standards).
  confidence: high
  original_line_range:
    start_line: 529
    end_line: 547
    status: exact
- id: EV-A-124
  file: grounding/registry/dependency-standard-registry.yml
  symbol: helm-kustomize-resiliency
  start_line: 548
  end_line: 564
  observation: Registry entry helm-kustomize-resiliency (assessment_domain_standards).
  confidence: high
  original_line_range:
    start_line: 548
    end_line: 564
    status: exact
- id: EV-A-125
  file: grounding/registry/dependency-standard-registry.yml
  symbol: signal_classes
  start_line: 566
  end_line: 586
  observation: Signal classes production_code_evidence, repository_pattern_evidence (with excluded_matches test_only, documentation_only, generated_or_build_output, generic_pattern_without_dependency_specific_corroboration), architecture_declared_capability.
  confidence: high
  original_line_range:
    start_line: 566
    end_line: 586
    status: exact
- id: EV-A-126
  file: grounding/registry/dependency-standard-registry.yml
  symbol: activation_routes
  start_line: 587
  end_line: 610
  observation: Routes production_dependency (requires repository evidence of production use and in-scope or no shared service) and approved_target_platform_capability (approved context declares capability, capability_activation_allowed true, in scope; restricted mode).
  confidence: high
  original_line_range:
    start_line: 587
    end_line: 610
    status: exact
- id: EV-A-127
  file: grounding/registry/dependency-standard-registry.yml
  symbol: capability_activation_default
  start_line: 611
  end_line: 628
  observation: capability_activation_default false; resolution_rule OR across signal classes; multi-route uses production_dependency as primary; restricted_mode_rules.
  confidence: high
  original_line_range:
    start_line: 611
    end_line: 628
    status: exact
- id: EV-A-128
  file: grounding/registry/dependency-standard-registry.yml
  symbol: candidate_resolution
  start_line: 647
  end_line: 685
  observation: 'candidate_resolution: required for every standards and assessment_domain_standards entry; allowed statuses, routes, and exclusion reasons; capability_supported_entry_rule.'
  confidence: high
  original_line_range:
    start_line: 647
    end_line: 685
    status: exact
- id: EV-A-129
  file: grounding/registry/dependency-standard-registry.yml
  symbol: registry_rules
  start_line: 686
  end_line: 694
  observation: 'registry_rules: single authority, no invented grounding paths, missing_entry_behavior record_dependency_standard_gap, disabled_domain_behavior not_applicable.'
  confidence: high
  original_line_range:
    start_line: 686
    end_line: 694
    status: exact
- id: EV-A-130
  file: grounding/registry/dependency-standard-registry.yml
  symbol: shared_service_scope_contract
  start_line: 695
  end_line: 704
  observation: 'shared_service_scope_contract: context_path architecture_context.shared_service_assessment_scope.services; control evaluation only when in_scope; scope conflicts to architecture_governance_review.'
  confidence: high
  original_line_range:
    start_line: 695
    end_line: 704
    status: exact
- id: EV-A-131
  file: grounding/registry/assessment-domain-standard-registry-additions.yml
  symbol: Merge this block
  start_line: 1
  end_line: 2
  observation: Additions file header instructs merging the block into dependency-standard-registry.yml; it is a merge source, not a second registry.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 2
    status: exact
- id: EV-A-132
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: SHARED-SERVICE-ASSESSMENT-SCOPE
  start_line: 2
  end_line: 6
  observation: Schema SHARED-SERVICE-ASSESSMENT-SCOPE version 1.1.0, lifecycle active.
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 6
    status: exact
- id: EV-A-133
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: allowed_scope_values
  start_line: 17
  end_line: 17
  observation: Allowed scope values in_scope, out_of_scope, informational_only, architecture_only.
  confidence: high
  original_line_range:
    start_line: 17
    end_line: 17
    status: exact
- id: EV-A-134
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: scope_definitions
  start_line: 18
  end_line: 50
  observation: Per-scope permissions for inventory, architecture reasoning, control evaluation, observations, planning, implementation.
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 50
    status: exact
- id: EV-A-135
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: service_entry_schema
  start_line: 51
  end_line: 53
  observation: Service entry required fields assessment_scope, rationale, scope_owner; optional external_assessment_reference, limitations, lifecycle_status, approved_by, approved_at.
  confidence: high
  original_line_range:
    start_line: 51
    end_line: 53
    status: exact
- id: EV-A-136
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: provider_aware_scope_binding
  start_line: 54
  end_line: 71
  observation: 'provider_aware_scope_binding: native_mongodb -> mongodb, cosmos_mongo_ru/vcore -> cosmosdb; unknown provider -> not_assessed and architecture_governance_review; URI scheme alone does not establish Atlas.'
  confidence: high
  original_line_range:
    start_line: 54
    end_line: 71
    status: exact
- id: EV-A-137
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: consistency_rules
  start_line: 72
  end_line: 84
  observation: Consistency rules SCOPE-001..SCOPE-006; SCOPE-006 service keys must be canonical dependency-standard registry identifiers.
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 84
    status: exact
- id: EV-A-138
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: default_behavior
  start_line: 85
  end_line: 88
  observation: 'default_behavior: missing_section in_scope with limitation; missing_service_entry in_scope with scope_source default_scope; invalid_entry evaluation_status blocked, route_to architecture_governance_review.'
  confidence: high
  original_line_range:
    start_line: 85
    end_line: 88
    status: exact
- id: EV-A-139
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: handoff_rules
  start_line: 92
  end_line: 95
  observation: 'handoff_rules: Step 1 inventory is source of truth; downstream recalculation prohibited; preserve service_key, assessment_scope, scope_source, rationale, scope_owner, production_use_status, conflicts.'
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 95
    status: exact
- id: EV-A-140
  file: grounding/governance/shared-service-assessment-scope-schema.yml
  symbol: atlas_kafka_active_active_scope_rule
  start_line: 112
  end_line: 116
  observation: Atlas/Kafka joint rule requires mongodb and confluent-kafka in scope; partial scope is architecture reasoning only.
  confidence: high
  original_line_range:
    start_line: 112
    end_line: 116
    status: exact
- id: EV-A-141
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-OPERATING-SCENARIO
  start_line: 1
  end_line: 4
  observation: Kafka policy KAFKA-OPERATING-SCENARIO schema_version 3.4.0, lifecycle active.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 4
    status: exact
- id: EV-A-142
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: notes
  start_line: 23
  end_line: 32
  observation: 'Notes: context_id is not required (application_name and repository_name are the identity); context_version maps to metadata.version.'
  confidence: high
  original_line_range:
    start_line: 23
    end_line: 32
    status: exact
- id: EV-A-143
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: required_context_fields
  start_line: 39
  end_line: 61
  observation: Required approved-context fields (metadata, deployment_evolution source/target, authoritative_state.dependency, kafka_operating_model fields).
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 61
    status: exact
- id: EV-A-144
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: rules
  start_line: 177
  end_line: 191
  observation: 'Context validation rules: document and metadata lifecycle approved; policy ID; expected rule exists; supported scenario/processing values; stretched_cluster false; cluster_per_region true for independent clusters; active_standby single_active; independent_regional_active_active multi_active.'
  confidence: high
  original_line_range:
    start_line: 177
    end_line: 191
    status: exact
- id: EV-A-145
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-001
  start_line: 204
  end_line: 220
  observation: Consistency rule KAFKA-SCENARIO-001.
  confidence: high
  original_line_range:
    start_line: 204
    end_line: 220
    status: exact
- id: EV-A-146
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-002
  start_line: 221
  end_line: 254
  observation: Consistency rule KAFKA-SCENARIO-002.
  confidence: high
  original_line_range:
    start_line: 221
    end_line: 254
    status: exact
- id: EV-A-147
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-003
  start_line: 255
  end_line: 291
  observation: Consistency rule KAFKA-SCENARIO-003.
  confidence: high
  original_line_range:
    start_line: 255
    end_line: 291
    status: exact
- id: EV-A-148
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-004
  start_line: 292
  end_line: 315
  observation: Consistency rule KAFKA-SCENARIO-004.
  confidence: high
  original_line_range:
    start_line: 292
    end_line: 315
    status: exact
- id: EV-A-149
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-005
  start_line: 316
  end_line: 327
  observation: Consistency rule KAFKA-SCENARIO-005.
  confidence: high
  original_line_range:
    start_line: 316
    end_line: 327
    status: exact
- id: EV-A-150
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-006
  start_line: 328
  end_line: 347
  observation: Consistency rule KAFKA-SCENARIO-006.
  confidence: high
  original_line_range:
    start_line: 328
    end_line: 347
    status: exact
- id: EV-A-151
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: quality_rules
  start_line: 370
  end_line: 387
  observation: 'Quality rules include: Azure SQL authoritative-state presence takes precedence over Cosmos DB; evaluate rules by precedence with otherwise last; Atlas Rule 006 requires its approved Global Cluster contract; stretched clusters unsupported.'
  confidence: high
  original_line_range:
    start_line: 370
    end_line: 387
    status: exact
- id: EV-A-152
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: conflict_behavior
  start_line: 157
  end_line: 162
  observation: 'conflict_behavior: selected_scenario unresolved, scenario controls not_assessed, no code defect record, architecture_governance_review.'
  confidence: high
  original_line_range:
    start_line: 157
    end_line: 162
    status: exact
- id: EV-A-153
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: policy_version
  start_line: 408
  end_line: 408
  observation: Trailing policy_version 3.4.0.
  confidence: high
  original_line_range:
    start_line: 408
    end_line: 408
    status: exact
- id: EV-A-154
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
  start_line: 1
  end_line: 5
  observation: Atlas policy MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO policy_version 1.0.0, lifecycle active.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 5
    status: exact
- id: EV-A-155
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: registry_contract
  start_line: 8
  end_line: 15
  observation: 'registry_contract: database_service_key mongodb, kafka_service_key confluent-kafka, kafka_rule_id KAFKA-SCENARIO-006.'
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 15
    status: exact
- id: EV-A-156
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: required_target_predicates
  start_line: 20
  end_line: 37
  observation: Required target predicates for Rule 006 pairing.
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 37
    status: exact
- id: EV-A-157
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: required_contract_fields
  start_line: 38
  end_line: 61
  observation: Required Atlas contract fields, zone fields, minimum two zones and two distinct highest-priority regions, Kafka mirroring predicates and fields.
  confidence: high
  original_line_range:
    start_line: 38
    end_line: 61
    status: exact
- id: EV-A-158
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: rules
  start_line: 62
  end_line: 71
  observation: 'Atlas policy rules: approvals not independently verified; source recorded separately; mongodb+srv alone insufficient; production integration confirmation before control evaluation; authoritative Azure SQL processing-chain dependency takes precedence.'
  confidence: high
  original_line_range:
    start_line: 62
    end_line: 71
    status: exact
- id: EV-A-159
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: Azure SQL
  start_line: 71
  end_line: 71
  observation: The only relational-store precedence statement in the Atlas policy names Azure SQL specifically.
  confidence: high
  original_line_range:
    start_line: 71
    end_line: 71
    status: exact
- id: EV-A-160
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: resolution
  start_line: 72
  end_line: 93
  observation: resolution output_record atlas_kafka_scenario with output_fields; consistent -> KAFKA-SCENARIO-006; incomplete -> unresolved; deployed_topology_verified false; repository_only_inference_allowed false.
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 93
    status: exact
- id: EV-A-161
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: assessment
  start_line: 94
  end_line: 109
  observation: 'assessment: required in-scope services mongodb and confluent-kafka; common, active-active, joint control lists; MONGO-012 and KAFKA-AA-005 not_applicable.'
  confidence: high
  original_line_range:
    start_line: 94
    end_line: 109
    status: exact
- id: EV-A-162
  file: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  symbol: evidence_boundary
  start_line: 110
  end_line: 116
  observation: 'evidence_boundary: repository-verifiable vs external evidence lists; missing external evidence is an evidence gap; infrastructure_findings_allowed false.'
  confidence: high
  original_line_range:
    start_line: 110
    end_line: 116
    status: exact
- id: EV-A-163
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: EXTERNAL-CONFIG-RESOLUTION
  start_line: 2
  end_line: 7
  observation: EXTERNAL-CONFIG-RESOLUTION policy_version 1.1.0, lifecycle active.
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 7
    status: exact
- id: EV-A-164
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: detection_signals
  start_line: 40
  end_line: 59
  observation: 'detection_signals: build artifacts spring-cloud-starter-config / spring-cloud-config-client; files bootstrap.yml/.yaml/.properties/bootstrap-{profile}.yml; configuration keys spring.config.import configserver:, spring.cloud.config.*; resolution_inputs.'
  confidence: high
  original_line_range:
    start_line: 40
    end_line: 59
    status: exact
- id: EV-A-165
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: source_activation
  start_line: 20
  end_line: 38
  observation: source_activation default_mode detected_config_client; customer_declared_mirror requires owner, reference, application_name, profiles, origin, present local equivalent.
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 38
    status: exact
- id: EV-A-166
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: merge_semantics
  start_line: 110
  end_line: 124
  observation: merge_semantics model spring_cloud_config_client with mirror precedence order and override flags.
  confidence: high
  original_line_range:
    start_line: 110
    end_line: 124
    status: exact
- id: EV-A-167
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: conflict_rules
  start_line: 141
  end_line: 158
  observation: Conflict rules ECR-CONFLICT-001..003.
  confidence: high
  original_line_range:
    start_line: 141
    end_line: 158
    status: exact
- id: EV-A-168
  file: grounding/governance/external-configuration-resolution-policy.yml
  symbol: validation_tool
  start_line: 107
  end_line: 108
  observation: 'Tool boundary: validates declarations, observations, YAML syntax, integrity; does not discover clients or build effective configuration.'
  confidence: high
  original_line_range:
    start_line: 107
    end_line: 108
    status: exact
- id: EV-A-169
  file: grounding/governance/phase-handoff-schema.yml
  symbol: ASSESSMENT-PHASE-HANDOFF
  start_line: 1
  end_line: 3
  observation: Phase handoff schema ASSESSMENT-PHASE-HANDOFF schema_version 1.4.0.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 3
    status: exact
- id: EV-A-170
  file: grounding/governance/phase-handoff-schema.yml
  symbol: storage
  start_line: 16
  end_line: 41
  observation: 'Storage: inventory handoffs under .copilot-tracking/research/handoffs/; file_name_pattern {phase_order}-{phase_name}-summary.yml.'
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 41
    status: exact
- id: EV-A-171
  file: grounding/governance/phase-handoff-schema.yml
  symbol: required_common_sections
  start_line: 43
  end_line: 50
  observation: Required common sections phase_metadata, authority, input_artifacts, output_artifacts, key_decisions, unresolved_items, next_phase.
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 50
    status: exact
- id: EV-A-172
  file: grounding/governance/phase-handoff-schema.yml
  symbol: common_contract
  start_line: 52
  end_line: 80
  observation: Common contract required fields per section.
  confidence: high
  original_line_range:
    start_line: 52
    end_line: 80
    status: exact
- id: EV-A-173
  file: grounding/governance/phase-handoff-schema.yml
  symbol: inventory
  start_line: 103
  end_line: 110
  observation: Inventory handoff file 01-inventory-summary.yml with required sections application_profile, dependency_summary, repository_observed_interactions, scenario_summary, inventory_exceptions.
  confidence: high
  original_line_range:
    start_line: 103
    end_line: 110
    status: exact
- id: EV-A-174
  file: grounding/governance/phase-handoff-schema.yml
  symbol: external_configuration_resolution_handoff
  start_line: 197
  end_line: 235
  observation: external_configuration_resolution_handoff preserve list and prohibited behaviors.
  confidence: high
  original_line_range:
    start_line: 197
    end_line: 235
    status: exact
- id: EV-A-175
  file: grounding/governance/phase-handoff-schema.yml
  symbol: shared_service_assessment_scope_handoff
  start_line: 237
  end_line: 251
  observation: shared_service_assessment_scope_handoff preserve list and prohibited behaviors.
  confidence: high
  original_line_range:
    start_line: 237
    end_line: 251
    status: exact
- id: EV-A-176
  file: grounding/governance/phase-handoff-schema.yml
  symbol: mongodb_provider_and_atlas_handoff
  start_line: 254
  end_line: 264
  observation: mongodb_provider_and_atlas_handoff preserves mongodb_scope_bindings and atlas_kafka_scenario.
  confidence: high
  original_line_range:
    start_line: 254
    end_line: 264
    status: exact
- id: EV-A-177
  file: grounding/governance/phase-handoff-schema.yml
  symbol: resiliency_qualification_handoff
  start_line: 181
  end_line: 195
  observation: resiliency_qualification_handoff preserve list.
  confidence: high
  original_line_range:
    start_line: 181
    end_line: 195
    status: exact
- id: EV-A-178
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: RESILIENCY-FINDING-QUALIFICATION
  start_line: 1
  end_line: 5
  observation: RESILIENCY-FINDING-QUALIFICATION policy_version 1.1.0, lifecycle active.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 5
    status: exact
- id: EV-A-179
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: purpose
  start_line: 8
  end_line: 14
  observation: The policy declares the top-level key 'purpose' twice with equivalent text (duplicate YAML key; safe_load keeps the second).
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 14
    status: exact
- id: EV-A-180
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: required_classification_gate
  start_line: 16
  end_line: 27
  observation: Classification gate requirements (credible scenario, approved domain, causal material impact).
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 27
    status: exact
- id: EV-A-181
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: approved_resiliency_domains
  start_line: 29
  end_line: 44
  observation: Approved resiliency domains list (timeout_management is commented out).
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 44
    status: exact
- id: EV-A-182
  file: grounding/governance/resiliency-finding-qualification-policy.yml
  symbol: qualifying_failure_scenarios
  start_line: 46
  end_line: 48
  observation: 'qualifying_failure_scenarios: kafka_topic_mirroring_absent with domain regional_failover.'
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 48
    status: exact
- id: EV-A-183
  file: prompts/01-create-inventory-hve-task-researcher.prompt.md
  symbol: credible failure scenarios
  start_line: 995
  end_line: 995
  observation: 'Governing prompt Step 1 phase-specific rule: inventory target architecture elements and credible failure scenarios for Step 2 without classifying.'
  confidence: high
  original_line_range:
    start_line: 995
    end_line: 995
    status: exact
- id: EV-A-184
  file: prompts/01-create-inventory-hve-task-researcher.prompt.md
  symbol: other_databases
  start_line: 407
  end_line: 407
  observation: Governing prompt kafka_scenario_inputs template includes an other_databases list.
  confidence: high
  original_line_range:
    start_line: 407
    end_line: 407
    status: exact
- id: EV-A-185
  file: prompts/01-create-inventory-hve-task-researcher.prompt.md
  symbol: SQL authoritative-state precedence
  start_line: 547
  end_line: 547
  observation: 'Governing prompt Rule 006 paragraph: keep SQL authoritative-state precedence; do not infer pairing from Mongo dependencies or URI syntax.'
  confidence: high
  original_line_range:
    start_line: 547
    end_line: 547
    status: exact
- id: EV-A-186
  file: grounding/governance/shared-service-operating-model-policy.yml
  symbol: SHARED-SERVICE-OPERATING-MODEL
  start_line: 1
  end_line: 3
  observation: SHARED-SERVICE-OPERATING-MODEL schema_version 1.3.0, assessment_state target.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 3
    status: exact
- id: EV-A-187
  file: grounding/governance/shared-service-operating-model-policy.yml
  symbol: rules
  start_line: 10
  end_line: 27
  observation: Operating-model rules (resolve per service from target; common controls regardless of model; source/target differences are migration context).
  confidence: high
  original_line_range:
    start_line: 10
    end_line: 27
    status: exact
- id: EV-A-188
  file: grounding/governance/shared-service-operating-model-policy.yml
  symbol: active_active_requirements
  start_line: 29
  end_line: 37
  observation: Kafka independent regional clusters require topic mirroring and an offset failover strategy.
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 37
    status: exact
- id: EV-A-189
  file: grounding/governance/shared-service-operating-model-policy.yml
  symbol: atlas_kafka_active_active_pairing
  start_line: 56
  end_line: 65
  observation: 'Atlas/Kafka pairing: mongodb and confluent-kafka active_active, atlas global_cluster, independent_regional_active_active, multi_active, single_primary_per_shard true.'
  confidence: high
  original_line_range:
    start_line: 56
    end_line: 65
    status: exact
- id: EV-A-190
  file: grounding/governance/cosmos-mongodb-variant-policy.yml
  symbol: COSMOS-MONGODB-VARIANT
  start_line: 1
  end_line: 4
  observation: COSMOS-MONGODB-VARIANT policy_version 1.0.0.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 4
    status: exact
- id: EV-A-191
  file: grounding/governance/cosmos-mongodb-variant-policy.yml
  symbol: native_mongodb_not_eligible
  start_line: 136
  end_line: 138
  observation: 'Validation case native_mongodb_not_eligible: native MongoDB provider yields resolution_status not_applicable.'
  confidence: high
  original_line_range:
    start_line: 136
    end_line: 138
    status: exact
- id: EV-A-192
  file: grounding/exclusions/pcf-code-assessment-exclusion.md
  symbol: historical_information_only
  start_line: 2
  end_line: 12
  observation: 'PCF exclusion: lifecycle retired, assessment disabled, emit_findings false, repository_reference_behavior historical_information_only.'
  confidence: high
  original_line_range:
    start_line: 2
    end_line: 12
    status: exact
- id: EV-A-193
  file: application-context/config-mirrors/README.md
  symbol: Cart Service
  start_line: 6
  end_line: 6
  observation: Config-mirrors README is titled for cart-service and describes a CFG-SRC-001 declaration; no mirror files are present.
  confidence: high
  original_line_range:
    start_line: 6
    end_line: 6
    status: exact
- id: EV-A-194
  file: application-context/config-mirrors/README.md
  symbol: cart-service
  start_line: 31
  end_line: 31
  observation: README declares root_path application-context/config-mirrors/cart-service (another application).
  confidence: high
  original_line_range:
    start_line: 31
    end_line: 31
    status: exact
- id: EV-A-195
  file: tools/validate_atlas_kafka_scenario.py
  symbol: add_argument
  start_line: 157
  end_line: 161
  observation: 'Atlas validator CLI: positional context path and optional --workspace.'
  confidence: high
  original_line_range:
    start_line: 157
    end_line: 161
    status: exact
- id: EV-A-196
  file: tools/validate_external_configuration_sources.py
  symbol: add_argument
  start_line: 273
  end_line: 279
  observation: 'External-config validator CLI: --workspace, --context (default assessment-scope-context.yml), --observed-bindings.'
  confidence: high
  original_line_range:
    start_line: 273
    end_line: 279
    status: exact
- id: EV-A-197
  file: tools/validate_external_configuration_sources.py
  symbol: '"validated"'
  start_line: 270
  end_line: 270
  observation: validate_context returns status validated when no record is non-authoritative, so an empty sources list yields validated.
  confidence: high
  original_line_range:
    start_line: 270
    end_line: 270
    status: exact
- id: EV-A-198
  file: source/build.gradle
  symbol: org.springframework.boot
  start_line: 1
  end_line: 9
  observation: Gradle plugins include org.springframework.boot 3.3.4 and io.spring.dependency-management 1.0.15.RELEASE.
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 9
    status: exact
- id: EV-A-199
  file: source/build.gradle
  symbol: sourceCompatibility
  start_line: 13
  end_line: 14
  observation: sourceCompatibility and targetCompatibility 17.
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 14
    status: exact
- id: EV-A-200
  file: source/build.gradle
  symbol: spring-boot-starter-data-jpa
  start_line: 42
  end_line: 42
  observation: Declares spring-boot-starter-data-jpa.
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 42
    status: exact
- id: EV-A-201
  file: source/build.gradle
  symbol: spring-boot-starter-data-mongodb
  start_line: 43
  end_line: 43
  observation: Declares spring-boot-starter-data-mongodb (registry mongodb inventory_dependency).
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 43
    status: exact
- id: EV-A-202
  file: source/build.gradle
  symbol: spring-kafka
  start_line: 48
  end_line: 48
  observation: Declares spring-kafka 3.2.4 (registry confluent-kafka inventory_dependency).
  confidence: high
  original_line_range:
    start_line: 48
    end_line: 48
    status: exact
- id: EV-A-203
  file: source/build.gradle
  symbol: spring-boot-starter-mail
  start_line: 49
  end_line: 49
  observation: Declares spring-boot-starter-mail.
  confidence: high
  original_line_range:
    start_line: 49
    end_line: 49
    status: exact
- id: EV-A-204
  file: source/build.gradle
  symbol: db2jcc
  start_line: 50
  end_line: 50
  observation: Declares IBM Db2 JDBC driver com.ibm.db2.jcc:db2jcc:db2jcc4.
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 50
    status: exact
- id: EV-A-205
  file: source/build.gradle
  symbol: spring-boot-starter-webflux
  start_line: 62
  end_line: 62
  observation: Declares spring-boot-starter-webflux.
  confidence: high
  original_line_range:
    start_line: 62
    end_line: 62
    status: exact
- id: EV-A-206
  file: source/build.gradle
  symbol: togglz-mongodb
  start_line: 76
  end_line: 77
  observation: Declares togglz-console and togglz-mongodb 4.4.0.
  confidence: high
  original_line_range:
    start_line: 76
    end_line: 77
    status: exact
- id: EV-A-207
  file: source/build.gradle
  symbol: liquibase-mongodb
  start_line: 81
  end_line: 82
  observation: Declares liquibase-core and liquibase-mongodb 4.15.0.
  confidence: high
  original_line_range:
    start_line: 81
    end_line: 82
    status: exact
- id: EV-A-208
  file: source/build.gradle
  symbol: azure-storage-blob
  start_line: 83
  end_line: 83
  observation: Declares azure-storage-blob 12.23.0 (registry storage-blob inventory_dependency).
  confidence: high
  original_line_range:
    start_line: 83
    end_line: 83
    status: exact
- id: EV-A-209
  file: source/build.gradle
  symbol: graphql
  start_line: 90
  end_line: 91
  observation: Declares spring-boot-starter-graphql and graphql-java-extended-scalars 22.0.
  confidence: high
  original_line_range:
    start_line: 90
    end_line: 91
    status: exact
- id: EV-A-210
  file: source/build.gradle
  symbol: kafka-clients
  start_line: 93
  end_line: 93
  observation: Declares kafka-clients 3.9.1.
  confidence: high
  original_line_range:
    start_line: 93
    end_line: 93
    status: exact
- id: EV-A-211
  file: source/build.gradle
  symbol: h2database
  start_line: 110
  end_line: 110
  observation: Declares H2 as runtimeOnly.
  confidence: high
  original_line_range:
    start_line: 110
    end_line: 110
    status: exact
- id: EV-A-212
  file: source/build.gradle
  symbol: fileTree
  start_line: 113
  end_line: 113
  observation: Adds every jar under libs/ as an implementation dependency (libs contains contentone-java-sdk, db2jcc_license_cisuz, opentelemetry-javaagent, pyroscope jars).
  confidence: high
  original_line_range:
    start_line: 113
    end_line: 113
    status: exact
- id: EV-A-213
  file: source/build.gradle
  symbol: -Xmx
  start_line: 168
  end_line: 168
  observation: The only '-Xmx' match in repository production build files is the SonarQube analysis jvmArgs property, a build-tool setting rather than a runtime heap setting.
  confidence: high
  original_line_range:
    start_line: 168
    end_line: 168
    status: exact
- id: EV-A-214
  file: source/settings.gradle
  symbol: rootProject.name
  start_line: 1
  end_line: 1
  observation: settings.gradle declares rootProject.name meitem-service and no include statements (single Gradle project).
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 1
    status: exact
- id: EV-A-215
  file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java
  symbol: '@SpringBootApplication'
  start_line: 12
  end_line: 18
  observation: Single @SpringBootApplication class MeitemApplication excludes LiquibaseAutoConfiguration and enables AspectJ proxies, scheduling, async, and retry.
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 18
    status: exact
- id: EV-A-216
  file: source/src/main/resources/application.yml
  symbol: bootstrap-servers
  start_line: 89
  end_line: 90
  observation: spring.kafka.bootstrap-servers is bound to ${BOOTSTRAP_SERVER} (registry confluent-kafka pattern spring.kafka.bootstrap-servers via flattened key).
  confidence: high
  original_line_range:
    start_line: 89
    end_line: 90
    status: exact
- id: EV-A-217
  file: source/src/main/resources/application.yml
  symbol: active
  start_line: 106
  end_line: 109
  observation: spring.profiles.active is declared as a mapping with value ${ENV_PROFILE:dev} and env ${ENV_AUDITLOG_PROFILE:dev} subkeys.
  confidence: high
  original_line_range:
    start_line: 106
    end_line: 109
    status: exact
- id: EV-A-218
  file: source/src/main/resources/application.yml
  symbol: spring.application.name
  start_line: 36
  end_line: 36
  observation: management.metrics.tags.application references ${spring.application.name}; no spring.application.name key is defined in repository-owned production configuration (flattened-key scan).
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 36
    status: exact
- id: EV-A-219
  file: source/src/main/resources/application.yml
  symbol: Ocp-Apim-Subscription-Key
  start_line: 320
  end_line: 322
  observation: apimApiHeader.Ocp-Apim-Subscription-Key bound to ${OCP_APIM_SUBSCRIPTION_KEY} (registry apim pattern).
  confidence: high
  original_line_range:
    start_line: 320
    end_line: 322
    status: exact
- id: EV-A-220
  file: source/src/main/resources/application.yml
  symbol: DB2Driver
  start_line: 380
  end_line: 392
  observation: jdbc.datasource declares driver-class-name com.ibm.db2.jcc.DB2Driver with url ${DB2_HOST} and hikari pool settings from environment placeholders.
  confidence: high
  original_line_range:
    start_line: 380
    end_line: 392
    status: exact
- id: EV-A-221
  file: source/src/main/resources/application.yml
  symbol: urlPrefix
  start_line: 118
  end_line: 130
  observation: mongodb.primary and mongodb.secondary connection parts (urlPrefix, name, host, credentials) are environment placeholders; no mongodb:// or mongodb+srv:// literal.
  confidence: high
  original_line_range:
    start_line: 118
    end_line: 130
    status: exact
- id: EV-A-222
  file: source/src/main/resources/application.yml
  symbol: connection-string
  start_line: 303
  end_line: 308
  observation: azure.storage connection-string, blob-container-name, account-name, account-key bound to environment placeholders.
  confidence: high
  original_line_range:
    start_line: 303
    end_line: 308
    status: exact
- id: EV-A-223
  file: source/src/main/java/com/albertsons/meitem/configuration/Db2DatasourceConfig.java
  symbol: db2DataSource
  start_line: 43
  end_line: 60
  observation: Db2DatasourceConfig builds a HikariDataSource bean db2DataSource from jdbc.datasource.* and a DataSourceTransactionManager bean db2TransactionManager.
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 60
    status: exact
- id: EV-A-224
  file: source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java
  symbol: Ocp-Apim-Subscription-Key
  start_line: 97
  end_line: 106
  observation: DCATUtil.setHeaders sets the Ocp-Apim-Subscription-Key and Client-ID headers from APIM configuration.
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 106
    status: exact
- id: EV-A-225
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: ConditionalOnProperty
  start_line: 40
  end_line: 41
  observation: KafkaConsumerConfig is conditional on meitem.kafka.consumer.auto.start=true with matchIfMissing false.
  confidence: high
  original_line_range:
    start_line: 40
    end_line: 41
    status: exact
- id: EV-A-226
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: ConditionalOnProperty
  start_line: 27
  end_line: 28
  observation: BulkItemUploadConsumerImpl is conditional on meitem.kafka.consumer.auto.start=true with matchIfMissing false.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 28
    status: exact
- id: EV-A-227
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: '@KafkaListener'
  start_line: 50
  end_line: 54
  observation: BulkItemUploadConsumerImpl declares a @KafkaListener using containerFactory kafkaListenerContainerFactory.
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 54
    status: exact
- id: EV-A-228
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: KafkaTemplate
  start_line: 81
  end_line: 83
  observation: KafkaPublishConfig declares a KafkaTemplate bean.
  confidence: high
  original_line_range:
    start_line: 81
    end_line: 83
    status: exact
- id: EV-A-229
  file: source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java
  symbol: BlobServiceClientBuilder
  start_line: 25
  end_line: 25
  observation: BlobConfiguration builds a BlobServiceClient with BlobServiceClientBuilder.
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 25
    status: exact
- id: EV-A-230
  file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
  symbol: MongoTemplate
  start_line: 61
  end_line: 61
  observation: MongoConfig declares MongoTemplate usage (first non-import occurrence).
  confidence: high
  original_line_range:
    start_line: 61
    end_line: 61
    status: exact
- id: EV-A-231
  file: source/src/main/java/com/albertsons/meitem/utils/ItemSearchUtil.java
  symbol: MongoClientSettings
  start_line: 64
  end_line: 64
  observation: ItemSearchUtil uses MongoClientSettings.getDefaultCodecRegistry (codec use, not client construction).
  confidence: high
  original_line_range:
    start_line: 64
    end_line: 64
    status: exact
- id: EV-A-232
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: WebClient
  start_line: 16
  end_line: 16
  observation: VendorServiceClient imports WebClient.
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 16
    status: exact
- id: EV-A-233
  file: source/src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java
  symbol: RestTemplate
  start_line: 8
  end_line: 8
  observation: RestTemplateConfig imports RestTemplate.
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 8
    status: exact
- id: EV-A-234
  file: source/src/main/java/com/albertsons/meitem/service/email/EmailNotificationService.java
  symbol: JavaMailSender
  start_line: 42
  end_line: 42
  observation: The first JavaMailSender reference in EmailNotificationService is a commented-out field; every JavaMailSender reference in this file (lines 42, 59, 65, 98-104) is commented out.
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 42
    status: exact
- id: EV-A-235
  file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
  symbol: org.springframework.data.mongodb
  start_line: 13
  end_line: 13
  observation: MongoConfig imports org.springframework.data.mongodb types.
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 13
    status: exact
- id: EV-A-236
  file: source/src/main/java/com/albertsons/meitem/repository/ItemDistributionRepository.java
  symbol: MongoRepository
  start_line: 10
  end_line: 10
  observation: ItemDistributionRepository extends MongoRepository.
  confidence: high
  original_line_range:
    start_line: 10
    end_line: 10
    status: exact
- id: EV-A-237
  file: source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java
  symbol: BlobContainerClient
  start_line: 24
  end_line: 24
  observation: BlobConfiguration declares a BlobContainerClient.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 24
    status: exact
- id: EV-A-238
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: BlobClient
  start_line: 54
  end_line: 54
  observation: DigitalAssetsServiceImpl obtains a BlobClient.
  confidence: high
  original_line_range:
    start_line: 54
    end_line: 54
    status: exact
- id: EV-A-239
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: spring.kafka.bootstrap-servers
  start_line: 43
  end_line: 43
  observation: KafkaConsumerConfig binds bootstrap servers from meitem.kafka.bootstrap.server with fallback to spring.kafka.bootstrap-servers.
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 43
    status: exact
- id: EV-A-240
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java
  symbol: liquibase
  start_line: 3
  end_line: 3
  observation: LiquibaseConfig imports liquibase classes.
  confidence: high
  original_line_range:
    start_line: 3
    end_line: 3
    status: exact
- id: EV-A-241
  file: source/src/main/java/com/albertsons/meitem/configuration/GraphQLConfig.java
  symbol: graphql
  start_line: 3
  end_line: 3
  observation: GraphQLConfig imports GraphQL configuration types.
  confidence: high
  original_line_range:
    start_line: 3
    end_line: 3
    status: exact
- id: EV-A-242
  file: source/src/main/java/com/albertsons/meitem/dto/gdsn/ImportClassification.java
  symbol: contentone
  start_line: 3
  end_line: 3
  observation: A gdsn DTO imports ContentOne SDK types (libs/contentone-java-sdk jar).
  confidence: high
  original_line_range:
    start_line: 3
    end_line: 3
    status: exact
- id: EV-A-243
  file: source/src/test/resources/application-test.yml
  symbol: url
  start_line: 11
  end_line: 11
  observation: Test-only configuration declares spring.datasource.url (registry azure-sql/postgresql generic pattern; test_only).
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 11
    status: exact
```

### Evidence Register: Topic B (Build, Configuration, Observability, Security)

```yaml
evidence_B:
  - {id: EV-B-001, file: source/build.gradle, symbol: org.springframework.boot, start_line: 1, end_line: 9, observation: 'Gradle plugins: java, jacoco, org.sonarqube 3.4.0.2513, org.springframework.boot 3.3.4, io.spring.dependency-management 1.0.15.RELEASE, com.gorylenko.gradle-git-properties 2.4.1, org.springdoc.openapi-gradle-plugin 1.8.0.', confidence: high, original_line_range: {start_line: 1, end_line: 9, status: exact}}
  - {id: EV-B-002, file: source/build.gradle, symbol: sourceCompatibility, start_line: 13, end_line: 14, observation: Java language level declared as sourceCompatibility '17' and targetCompatibility '17'; no Gradle toolchain block is declared., confidence: high, original_line_range: {start_line: 13, end_line: 14, status: exact}}
  - {id: EV-B-003, file: source/build.gradle, symbol: artifactory.albertsons.com, start_line: 16, end_line: 26, observation: 'Repositories: mavenCentral plus two internal Artifactory repositories (libs-release and SafewayPublicGroup).', confidence: high, original_line_range: {start_line: 16, end_line: 26, status: exact}}
  - {id: EV-B-004, file: source/build.gradle, symbol: spring-boot-devtools, start_line: 33, end_line: 36, observation: 'Dependency block commented as added for JVM metrics observability: starter-aop and starter-web (implementation), spring-boot-devtools and micrometer-registry-prometheus (runtimeOnly, BOM-managed versions).', confidence: high, original_line_range: {start_line: 33, end_line: 36, status: exact}}
  - {id: EV-B-005, file: source/build.gradle, symbol: spring-boot-starter-data-mongodb, start_line: 41, end_line: 45, observation: 'BOM-managed starters: web (declared a second time), data-jpa, data-mongodb, actuator, validation.', confidence: high, original_line_range: {start_line: 41, end_line: 45, status: exact}}
  - {id: EV-B-006, file: source/build.gradle, symbol: 'spring-kafka:3.2.4', start_line: 46, end_line: 48, observation: 'Explicit version pins: spring-boot-starter-aop 3.2.5 (a second declaration of starter-aop), spring-retry 1.3.1, spring-kafka 3.2.4.', confidence: high, original_line_range: {start_line: 46, end_line: 48, status: exact}}
  - {id: EV-B-007, file: source/build.gradle, symbol: db2jcc, start_line: 49, end_line: 51, observation: 'starter-mail (BOM-managed), com.ibm.db2.jcc:db2jcc:db2jcc4 (version string ''db2jcc4''), lombok 1.18.32 on the implementation configuration.', confidence: high, original_line_range: {start_line: 49, end_line: 51, status: exact}}
  - {id: EV-B-008, file: source/build.gradle, symbol: esapi, start_line: 52, end_line: 57, observation: 'owasp encoder 1.2.3, spring-boot-starter-security (BOM-managed), owasp esapi 2.5.3.0:jakarta with servlet-api and slf4j-api excluded.', confidence: high, original_line_range: {start_line: 52, end_line: 57, status: exact}}
  - {id: EV-B-009, file: source/build.gradle, symbol: 'micrometer-registry-prometheus:1.12.5', start_line: 58, end_line: 61, observation: 'modelmapper 3.1.0, commons-lang3 3.13.0, micrometer-registry-prometheus 1.12.5 on implementation (also declared runtimeOnly without version), org.apache.directory.studio commons.codec 1.8.', confidence: high, original_line_range: {start_line: 58, end_line: 61, status: exact}}
  - {id: EV-B-010, file: source/build.gradle, symbol: 'tomcat-embed-core:10.1.42', start_line: 62, end_line: 68, observation: 'starter-webflux (BOM-managed) plus explicit pins netty-handler 4.1.118.Final, tomcat-embed-core 10.1.42, spring-webmvc 6.1.14, spring-webflux 6.1.14, spring-security-core 6.4.1, spring-security-web 6.3.4.', confidence: high, original_line_range: {start_line: 62, end_line: 68, status: exact}}
  - {id: EV-B-011, file: source/build.gradle, symbol: poi-ooxml, start_line: 69, end_line: 75, observation: 'org.json 20240303, json-path 2.9.0, Apache POI 5.2.3 (poi, poi-ooxml, poi-excelant, poi-ooxml-lite), guava 33.2.1-jre.', confidence: high, original_line_range: {start_line: 69, end_line: 75, status: exact}}
  - {id: EV-B-012, file: source/build.gradle, symbol: togglz-mongodb, start_line: 76, end_line: 86, observation: 'togglz-console 4.4.0, togglz-mongodb 4.4.0, json-schema-validator 1.0.79, mapstruct 1.5.5.Final, commons-text 1.10.0, liquibase-core 4.15.0, liquibase-mongodb 4.15.0, azure-storage-blob 12.23.0, java-uuid-generator 4.2.0, super-csv 2.4.0, nimbus-jose-jwt 9.41.2.', confidence: high, original_line_range: {start_line: 76, end_line: 86, status: exact}}
  - {id: EV-B-013, file: source/build.gradle, symbol: 'kafka-clients:3.9.1', start_line: 87, end_line: 99, observation: 'oauth2-resource-server 6.3.4, starter-oauth2-client, togglz-spring-boot-starter 4.4.0, starter-graphql, graphql-java-extended-scalars 22.0, spring-boot-actuator-autoconfigure 3.3.11, kafka-clients 3.9.1, commons-beanutils 1.11.0, spring-security-crypto 6.3.8, json-smart 2.5.2, commons-fileupload 1.6.0, internal libraries meitem-core 3.0.9.2-RELEASE-46.0 and meitem-common-module 1.5.3.8-RELEASE-46.0.', confidence: high, original_line_range: {start_line: 87, end_line: 99, status: exact}}
  - {id: EV-B-014, file: source/build.gradle, symbol: 'spring-boot-starter-test:2.5.4', start_line: 101, end_line: 108, observation: 'Test dependencies: spring-boot-starter-test 2.5.4, spring-kafka-test 3.2.4, mockito-core 4.5.1, flapdoodle embedded mongo 3.5.4, reactor-test 3.6.0, spring-security-test, okhttp3 mockwebserver/okhttp 4.9.3.', confidence: high, original_line_range: {start_line: 101, end_line: 108, status: exact}}
  - {id: EV-B-015, file: source/build.gradle, symbol: 'fileTree(dir: ''libs''', start_line: 110, end_line: 119, observation: 'h2 2.2.220 runtimeOnly; lombok compileOnly and annotationProcessor; implementation fileTree(dir: ''libs'', include: ''*.jar''); junit-jupiter 5.9.2; mapstruct-processor; springdoc-openapi-starter-webmvc-ui 2.4.0; togglz-testing/togglz-junit 3.1.2 (test).', confidence: high, original_line_range: {start_line: 110, end_line: 119, status: exact}}
  - {id: EV-B-016, file: source/build.gradle, symbol: org.graalvm.js, start_line: 122, end_line: 124, observation: 'Global exclusion of org.graalvm.js:js from all configurations.', confidence: high, original_line_range: {start_line: 122, end_line: 124, status: exact}}
  - {id: EV-B-017, file: source/build.gradle, symbol: sonar.gradle.jvmArgs, start_line: 167, end_line: 168, observation: 'Only heap flag in enabled-domain build files: -Xmx8192m passed to the SonarQube Gradle analysis JVM (build tooling, not the application runtime).', confidence: high, original_line_range: {start_line: 167, end_line: 168, status: exact}}
  - {id: EV-B-018, file: source/build.gradle, symbol: useJUnitPlatform, start_line: 199, end_line: 201, observation: Gradle test task uses the JUnit Platform., confidence: high, original_line_range: {start_line: 199, end_line: 201, status: exact}}
  - {id: EV-B-019, file: source/settings.gradle, symbol: rootProject.name, start_line: 1, end_line: 1, observation: Single-project build; rootProject.name = 'meitem-service'., confidence: high, original_line_range: {start_line: 1, end_line: 1, status: exact}}
  - {id: EV-B-020, file: source/gradle/wrapper/gradle-wrapper.properties, symbol: gradle-7.6.1, start_line: 3, end_line: 3, observation: Gradle wrapper distribution gradle-7.6.1-bin., confidence: high, original_line_range: {start_line: 3, end_line: 3, status: exact}}
  - {id: EV-B-021, file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java, symbol: MeitemApplication, start_line: 12, end_line: 23, observation: '@SpringBootApplication(exclude = LiquibaseAutoConfiguration) with @Configuration, @EnableAspectJAutoProxy(proxyTargetClass = true), @EnableScheduling, @EnableAsync, @EnableRetry; no scanBasePackages, @EnableCaching, @EnableKafka, @EnableJpaRepositories or @EnableMongoRepositories on the main class; main() calls SpringApplication.run only.', confidence: high, original_line_range: {start_line: 12, end_line: 23, status: exact}}
  - {id: EV-B-022, file: source/src/main/java/com/albertsons/meitem/configuration/APIMConfig.java, symbol: APIMConfig, start_line: 12, end_line: 20, observation: 'Class APIMConfig in configuration package; annotations: @Data, @Configuration, @ConfigurationProperties; @Bean methods: none.', confidence: high, original_line_range: {start_line: 12, end_line: 20, status: exact}}
  - {id: EV-B-023, file: source/src/main/java/com/albertsons/meitem/configuration/AppConfig.java, symbol: AppConfig, start_line: 22, end_line: 78, observation: 'Class AppConfig in configuration package; annotations: @Configuration; @Bean methods: public ObjectMapper jacksonObjectMapper (line 33), public ModelMapper corporateModelMapper (line 38), public ModelMapper modelMapper (line 60), public ObjectMapper objectMapperWithIgnoreUnknown (line 65), public ObjectMapper objectMapperForDouble (line 71).', confidence: high, original_line_range: {start_line: 22, end_line: 78, status: exact}}
  - {id: EV-B-024, file: source/src/main/java/com/albertsons/meitem/configuration/AsyncConfig.java, symbol: AsyncConfig, start_line: 13, end_line: 42, observation: 'Class AsyncConfig in configuration package; annotations: @EnableAsync, @Configuration, @Slf4j; implements AsyncConfigurer; @Bean methods: none.', confidence: high, original_line_range: {start_line: 13, end_line: 42, status: exact}}
  - {id: EV-B-025, file: source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java, symbol: BlobConfiguration, start_line: 13, end_line: 31, observation: 'Class BlobConfiguration in configuration package; annotations: @Configuration; @Bean methods: public BlobContainerClient blobStorageContainerClient (line 24).', confidence: high, original_line_range: {start_line: 13, end_line: 31, status: exact}}
  - {id: EV-B-026, file: source/src/main/java/com/albertsons/meitem/configuration/CustomDoubleDeserializer.java, symbol: CustomDoubleDeserializer, start_line: 11, end_line: 20, observation: 'Class CustomDoubleDeserializer in configuration package; annotations: none; extends JsonDeserializer<Double>; @Bean methods: none.', confidence: high, original_line_range: {start_line: 11, end_line: 20, status: exact}}
  - {id: EV-B-027, file: source/src/main/java/com/albertsons/meitem/configuration/DB2HealthCheck.java, symbol: DB2HealthCheck, start_line: 10, end_line: 28, observation: 'Class DB2HealthCheck in configuration package; annotations: @Component, @Slf4j; implements CommandLineRunner; @Bean methods: none.', confidence: high, original_line_range: {start_line: 10, end_line: 28, status: exact}}
  - {id: EV-B-028, file: source/src/main/java/com/albertsons/meitem/configuration/DateScalarConfig.java, symbol: DateScalarConfig, start_line: 14, end_line: 52, observation: 'Class DateScalarConfig in configuration package; annotations: @Configuration; @Bean methods: public GraphQLScalarType dateScalar (line 17).', confidence: high, original_line_range: {start_line: 14, end_line: 52, status: exact}}
  - {id: EV-B-029, file: source/src/main/java/com/albertsons/meitem/configuration/Db2DatasourceConfig.java, symbol: Db2DatasourceConfig, start_line: 13, end_line: 62, observation: 'Class Db2DatasourceConfig in configuration package; annotations: @Configuration; @Bean methods: public DataSource db2DataSource (line 44), public PlatformTransactionManager db2TransactionManager (line 59).', confidence: high, original_line_range: {start_line: 13, end_line: 62, status: exact}}
  - {id: EV-B-030, file: source/src/main/java/com/albertsons/meitem/configuration/DsdDivisionConfig.java, symbol: DsdDivisionConfig, start_line: 9, end_line: 14, observation: 'Class DsdDivisionConfig in configuration package; annotations: @Data, @Configuration, @ConfigurationProperties; @Bean methods: none.', confidence: high, original_line_range: {start_line: 9, end_line: 14, status: exact}}
  - {id: EV-B-031, file: source/src/main/java/com/albertsons/meitem/configuration/ExecutionTimeAdvice.java, symbol: ExecutionTimeAdvice, start_line: 11, end_line: 27, observation: 'Class ExecutionTimeAdvice in configuration package; annotations: @Aspect, @Component, @Slf4j, @ConditionalOnExpression; @Bean methods: none.', confidence: high, original_line_range: {start_line: 11, end_line: 27, status: exact}}
  - {id: EV-B-032, file: source/src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java, symbol: ExecutorConfig, start_line: 8, end_line: 24, observation: 'Class ExecutorConfig in configuration package; annotations: @Configuration; @Bean methods: public TaskExecutor threadPoolExecutor (line 12).', confidence: high, original_line_range: {start_line: 8, end_line: 24, status: exact}}
  - {id: EV-B-033, file: source/src/main/java/com/albertsons/meitem/configuration/GraphQLConfig.java, symbol: GraphQLConfig, start_line: 8, end_line: 21, observation: 'Class GraphQLConfig in configuration package; annotations: @Configuration; @Bean methods: public RuntimeWiringConfigurer runtimeWiringConfigurer (line 18).', confidence: high, original_line_range: {start_line: 8, end_line: 21, status: exact}}
  - {id: EV-B-034, file: source/src/main/java/com/albertsons/meitem/configuration/GtinSearchProperties.java, symbol: GtinSearchProperties, start_line: 11, end_line: 45, observation: 'Class GtinSearchProperties in configuration package; annotations: @Component, @ConfigurationProperties, @Getter, @Setter; @Bean methods: none.', confidence: high, original_line_range: {start_line: 11, end_line: 45, status: exact}}
  - {id: EV-B-035, file: source/src/main/java/com/albertsons/meitem/configuration/ImageDQConfig.java, symbol: ImageDQConfig, start_line: 15, end_line: 51, observation: 'Class ImageDQConfig in configuration package; annotations: @Data, @Configuration, @PropertySources, @PropertySource, @ConfigurationProperties; @Bean methods: none.', confidence: high, original_line_range: {start_line: 15, end_line: 51, status: exact}}
  - {id: EV-B-036, file: source/src/main/java/com/albertsons/meitem/configuration/InterceptorConfig.java, symbol: InterceptorConfig, start_line: 9, end_line: 21, observation: 'Class InterceptorConfig in configuration package; annotations: @Configuration; implements WebMvcConfigurer; @Bean methods: none.', confidence: high, original_line_range: {start_line: 9, end_line: 21, status: exact}}
  - {id: EV-B-037, file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, symbol: KafkaConsumerConfig, start_line: 36, end_line: 41, observation: 'Class KafkaConsumerConfig in configuration package; annotations: @Configuration, @EnableKafka, @Slf4j, @Profile, @ConditionalOnProperty; @Bean methods: public ConsumerFactory<String, String> consumerFactory (line 98), public ConcurrentKafkaListenerContainerFactory<String, String> kafkaListenerContainerFactory (line 141), DefaultErrorHandler errorHandler (line 166).', confidence: high, original_line_range: {start_line: 36, end_line: 41, status: exact}}
  - {id: EV-B-038, file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java, symbol: KafkaPublishConfig, start_line: 24, end_line: 28, observation: 'Class KafkaPublishConfig in configuration package; annotations: @Configuration, @EnableKafka, @Slf4j, @Profile; @Bean methods: public ProducerFactory<String, String> producerFactory (line 59), public KafkaTemplate<String, String> kafkaTemplate (line 81).', confidence: high, original_line_range: {start_line: 24, end_line: 28, status: exact}}
  - {id: EV-B-039, file: source/src/main/java/com/albertsons/meitem/configuration/LatencyPerformanceMonitorConfig.java, symbol: LatencyPerformanceMonitorConfig, start_line: 25, end_line: 64, observation: 'Class LatencyPerformanceMonitorConfig in configuration package; annotations: @Component, @Getter; @Bean methods: none.', confidence: high, original_line_range: {start_line: 25, end_line: 64, status: exact}}
  - {id: EV-B-040, file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java, symbol: LiquibaseConfig, start_line: 20, end_line: 57, observation: 'Class LiquibaseConfig in configuration package; annotations: @Configuration, @Profile; @Bean methods: public Liquibase liquibase (line 41), public MongoLiquibaseDatabase database (line 48).', confidence: high, original_line_range: {start_line: 20, end_line: 57, status: exact}}
  - {id: EV-B-041, file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java, symbol: LiquibaseService, start_line: 26, end_line: 29, observation: 'Class LiquibaseService in configuration package; annotations: @Component, @Slf4j, @Profile; @Bean methods: none.', confidence: high, original_line_range: {start_line: 26, end_line: 29, status: exact}}
  - {id: EV-B-042, file: source/src/main/java/com/albertsons/meitem/configuration/MessageValidation.java, symbol: MessageValidation, start_line: 8, end_line: 20, observation: 'Class MessageValidation in configuration package; annotations: @Configuration; @Bean methods: public MessageSource messageSource (line 12).', confidence: high, original_line_range: {start_line: 8, end_line: 20, status: exact}}
  - {id: EV-B-043, file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java, symbol: MongoConfig, start_line: 29, end_line: 32, observation: 'Class MongoConfig in configuration package; annotations: @Configuration, @EnableMongoRepositories, @Profile; @Bean methods: public MongoClient mongoClient (line 53), public MongoTemplate mongoTemplate (line 61), public MongoCustomConversions customConversions (line 73), public MongoDatabaseFactory mongoDatabaseFactory (line 83), public MongoTransactionManager mongoTransactionManager (line 89).', confidence: high, original_line_range: {start_line: 29, end_line: 32, status: exact}}
  - {id: EV-B-044, file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java, symbol: MongoConfigSecondary, start_line: 22, end_line: 78, observation: 'Class MongoConfigSecondary in configuration package; annotations: @Configuration, @EnableMongoRepositories, @Profile; @Bean methods: public MongoClient mongoClientSecondary (line 49), public MongoTemplate mongoTemplateSecondary (line 57), public MongoCustomConversions customConversionsSecondary (line 68).', confidence: high, original_line_range: {start_line: 22, end_line: 78, status: exact}}
  - {id: EV-B-045, file: source/src/main/java/com/albertsons/meitem/configuration/OAuth2SecurityConfig.java, symbol: OAuth2SecurityConfig, start_line: 17, end_line: 48, observation: 'Class OAuth2SecurityConfig in configuration package; annotations: @Configuration, @EnableWebSecurity, @Profile, @Order, @ConditionalOnProperty, @PropertySource; @Bean methods: SecurityFilterChain config (line 31).', confidence: high, original_line_range: {start_line: 17, end_line: 48, status: exact}}
  - {id: EV-B-046, file: source/src/main/java/com/albertsons/meitem/configuration/ObservationAspectConfig.java, symbol: ObservationAspectConfig, start_line: 9, end_line: 17, observation: 'Class ObservationAspectConfig in configuration package; annotations: @Configuration; @Bean methods: public ObservedAspect observedAspect (line 13).', confidence: high, original_line_range: {start_line: 9, end_line: 17, status: exact}}
  - {id: EV-B-047, file: source/src/main/java/com/albertsons/meitem/configuration/PartnerPodConfig.java, symbol: PartnerPodConfig, start_line: 8, end_line: 16, observation: 'Class PartnerPodConfig in configuration package; annotations: @Getter, @Setter, @Configuration, @ConfigurationProperties; @Bean methods: none.', confidence: high, original_line_range: {start_line: 8, end_line: 16, status: exact}}
  - {id: EV-B-048, file: source/src/main/java/com/albertsons/meitem/configuration/ResponseHandler.java, symbol: ResponseHandler, start_line: 10, end_line: 22, observation: 'Class ResponseHandler in configuration package; annotations: none; @Bean methods: none.', confidence: high, original_line_range: {start_line: 10, end_line: 22, status: exact}}
  - {id: EV-B-049, file: source/src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java, symbol: RestTemplateConfig, start_line: 11, end_line: 27, observation: 'Class RestTemplateConfig in configuration package; annotations: @Configuration; @Bean methods: public RestTemplate restTemplate (line 15), public RestTemplate workflowRestTemplate (line 20).', confidence: high, original_line_range: {start_line: 11, end_line: 27, status: exact}}
  - {id: EV-B-050, file: source/src/main/java/com/albertsons/meitem/configuration/SecurityConfig.java, symbol: SecurityConfig, start_line: 12, end_line: 31, observation: 'Class SecurityConfig in configuration package; annotations: @Configuration, @EnableWebSecurity, @Profile, @ConditionalOnProperty; @Bean methods: SecurityFilterChain config (line 20).', confidence: high, original_line_range: {start_line: 12, end_line: 31, status: exact}}
  - {id: EV-B-051, file: source/src/main/java/com/albertsons/meitem/configuration/SimsUpdateConfig.java, symbol: SimsUpdateConfig, start_line: 16, end_line: 33, observation: 'Class SimsUpdateConfig in configuration package; annotations: @Configuration; @Bean methods: public Map<String,List<AttributeDefinition>> maintenanceAttributes (line 24).', confidence: high, original_line_range: {start_line: 16, end_line: 33, status: exact}}
  - {id: EV-B-052, file: source/src/main/java/com/albertsons/meitem/configuration/SwaggerConfig.java, symbol: SwaggerConfig, start_line: 15, end_line: 31, observation: 'Class SwaggerConfig in configuration package; annotations: @Configuration, @Order; @Bean methods: public OpenAPI openAPI (line 19).', confidence: high, original_line_range: {start_line: 15, end_line: 31, status: exact}}
  - {id: EV-B-053, file: source/src/main/java/com/albertsons/meitem/configuration/ToggleConfig.java, symbol: ToggleConfig, start_line: 16, end_line: 50, observation: 'Class ToggleConfig in configuration package; annotations: @Configuration; @Bean methods: public StateRepository getStateRepository (line 29), public UserProvider getUserProvider (line 37), public FeatureProvider featureProvider (line 47).', confidence: high, original_line_range: {start_line: 16, end_line: 50, status: exact}}
  - {id: EV-B-054, file: source/src/main/java/com/albertsons/meitem/configuration/TrackExecutionTime.java, symbol: TrackExecutionTime, start_line: 8, end_line: 11, observation: 'Class TrackExecutionTime in configuration package; annotations: @Target, @Retention; @Bean methods: none.', confidence: high, original_line_range: {start_line: 8, end_line: 11, status: exact}}
  - {id: EV-B-055, file: source/src/main/java/com/albertsons/meitem/configuration/WebClientConfig.java, symbol: WebClientConfig, start_line: 14, end_line: 43, observation: 'Class WebClientConfig in configuration package; annotations: @Configuration, @Slf4j; implements WebFluxConfigurer; @Bean methods: public WebClient getWebClient (line 29), public WebClient emailSenderWebClient (line 37).', confidence: high, original_line_range: {start_line: 14, end_line: 43, status: exact}}
  - {id: EV-B-056, file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowConfig.java, symbol: WorkflowConfig, start_line: 13, end_line: 33, observation: 'Class WorkflowConfig in configuration package; annotations: @Getter, @Setter, @Configuration, @ConfigurationProperties; @Bean methods: none.', confidence: high, original_line_range: {start_line: 13, end_line: 33, status: exact}}
  - {id: EV-B-057, file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowFilterConfig.java, symbol: WorkflowFilterConfig, start_line: 14, end_line: 29, observation: 'Class WorkflowFilterConfig in configuration package; annotations: @Configuration; @Bean methods: public List<WorkflowFilterDefinition> workflowFilterDefinitions (line 21).', confidence: high, original_line_range: {start_line: 14, end_line: 29, status: exact}}
  - {id: EV-B-058, file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowNotificationConfig.java, symbol: WorkflowNotificationConfig, start_line: 19, end_line: 49, observation: 'Class WorkflowNotificationConfig in configuration package; annotations: @Configuration; @Bean methods: public List<WorkflowNotification> workflowNotifications (line 26), public TemplateEngine workflowTemplateEngine (line 34).', confidence: high, original_line_range: {start_line: 19, end_line: 49, status: exact}}
  - {id: EV-B-059, file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowProcessor.java, symbol: WorkflowProcessor, start_line: 27, end_line: 29, observation: 'Class WorkflowProcessor in configuration package; annotations: @Slf4j, @Component; @Bean methods: none.', confidence: high, original_line_range: {start_line: 27, end_line: 29, status: exact}}
  - {id: EV-B-060, file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowTransitionConfig.java, symbol: WorkflowTransitionConfig, start_line: 14, end_line: 29, observation: 'Class WorkflowTransitionConfig in configuration package; annotations: @Configuration; @Bean methods: public List<WorkflowDefinition> workflowDefinitions (line 21).', confidence: high, original_line_range: {start_line: 14, end_line: 29, status: exact}}
  - {id: EV-B-061, file: source/src/main/resources/application.yml, symbol: max-http-request-header-size, start_line: 1, end_line: 9, observation: 'server.port 8080, server.max-http-request-header-size 32KB, server.servlet.context-path /item, server.compression enabled for application/json above 4096 bytes. No server.shutdown or server.tomcat.* keys in this block.', confidence: high, original_line_range: {start_line: 1, end_line: 9, status: exact}}
  - {id: EV-B-062, file: source/src/main/resources/application.yml, symbol: exposure, start_line: 11, end_line: 16, observation: 'Actuator web exposure include [health, info, prometheus, metrics] with base-path /management (endpoints under /item/management/*). No management.server.port.', confidence: high, original_line_range: {start_line: 11, end_line: 16, status: exact}}
  - {id: EV-B-063, file: source/src/main/resources/application.yml, symbol: show-details, start_line: 17, end_line: 30, observation: 'Keys under management.health: show-details always, db.enabled false, diskspace.enabled false, probes.enabled true, status.http-mapping UP 200 / UNKNOWN 400 / DOWN 500 / OUT_OF_SERVICE 503. Boot metadata places show-details and status.http-mapping under management.endpoint.health.*, so these two keys are not in the management.health namespace (see boot_property_binding_notes).', confidence: high, original_line_range: {start_line: 17, end_line: 30, status: exact}}
  - {id: EV-B-064, file: source/src/main/resources/application.yml, symbol: percentiles-histogram, start_line: 31, end_line: 54, observation: 'management.info.env.enabled true; metrics tags application=${spring.application.name}, drcategory=dr2, apm=micrometer; management.metrics.export.prometheus.enabled true and step 60 (Boot 2 key names); metrics enable jvm/process/system true; percentiles-histogram for http.server.requests and all; percentiles.all 0,0.5,0.75,0.95,0.99,1.0. No region or zone tag keys.', confidence: high, original_line_range: {start_line: 31, end_line: 54, status: exact}}
  - {id: EV-B-065, file: source/src/main/resources/application.yml, symbol: drcategory, start_line: 55, end_line: 58, observation: 'info.application.name=${spring.application.name}, info.application.drcategory=dr2.', confidence: high, original_line_range: {start_line: 55, end_line: 58, status: exact}}
  - {id: EV-B-066, file: source/src/main/resources/application.yml, symbol: datasource, start_line: 61, end_line: 88, observation: 'Under spring: the main.allow-bean-definition-overriding, mail.*, datasource.* and hikari.* keys are all commented out (lines prefixed with #); no active spring.datasource or spring.mail keys.', confidence: high, original_line_range: {start_line: 61, end_line: 88, status: exact}}
  - {id: EV-B-067, file: source/src/main/resources/application.yml, symbol: show-sql, start_line: 89, end_line: 101, observation: 'spring.kafka.bootstrap-servers=${BOOTSTRAP_SERVER}; spring.jpa.hibernate.ddl-auto none, naming strategies, hibernate.default_schema=${DB2_SCHEMA}, dialect DB2Dialect, spring.jpa.show-sql true.', confidence: high, original_line_range: {start_line: 89, end_line: 101, status: exact}}
  - {id: EV-B-068, file: source/src/main/resources/application.yml, symbol: max-request-size, start_line: 102, end_line: 112, observation: 'spring.servlet.multipart.max-file-size ${GLOBAL_MAX_FILE_SIZE:100MB}, max-request-size ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB}; spring.profiles.active is a map with children value=${ENV_PROFILE:dev} and env=${ENV_AUDITLOG_PROFILE:dev} (not a scalar or list); spring.graphql.graphiql.enabled true.', confidence: high, original_line_range: {start_line: 102, end_line: 112, status: exact}}
  - {id: EV-B-069, file: source/src/main/resources/application.yml, symbol: sasToken, start_line: 114, end_line: 116, observation: 'blobStorageUrl=${IMAGE_CONTAINER_URL}, blobContainer=${IMAGE_CONTAINER_NAME}, sasToken=${IMAGE_VIEW_SAS_TOKEN} (placeholders only; no literal values).', confidence: high, original_line_range: {start_line: 114, end_line: 116, status: exact}}
  - {id: EV-B-070, file: source/src/main/resources/application.yml, symbol: urlPrefix, start_line: 118, end_line: 130, observation: 'Custom mongodb.primary.* and mongodb.secondary.* keys (urlPrefix, name, host, username, password), all ${VAR} placeholders without defaults; credentials are placeholders (no literal values).', confidence: high, original_line_range: {start_line: 118, end_line: 130, status: exact}}
  - {id: EV-B-071, file: source/src/main/resources/application.yml, symbol: api-docs, start_line: 132, end_line: 136, observation: 'springdoc.version ''@springdoc.version@'' (literal token, not filtered by Gradle), springdoc.api-docs.enabled true, path /v3/api-docs.', confidence: high, original_line_range: {start_line: 132, end_line: 136, status: exact}}
  - {id: EV-B-072, file: source/src/main/resources/application.yml, symbol: buffersize, start_line: 137, end_line: 166, observation: 'meitem.* service base URLs (service, batch, legacy, api, enrichmentgateway, imt) and WebClient buffer sizes ${WEBCLIENT_BUFFERSIZE} (meitem.imt.buffersize has an empty default); enrichment-gateway sanitization keys with defaults.', confidence: high, original_line_range: {start_line: 137, end_line: 166, status: exact}}
  - {id: EV-B-073, file: source/src/main/resources/application.yml, symbol: bootstrap, start_line: 167, end_line: 207, observation: 'meitem.kafka.producer topic/username/password/optiva.topic and security mechanism/protocol/login.module placeholders; the bulkitemupload topic, consumer.* (auto.start, group, batch, concurrency, max.poll, session, poll), backoff.* and ssl.truststore.* blocks are commented out; meitem.kafka.bootstrap.server=${BOOTSTRAP_SERVER}.', confidence: high, original_line_range: {start_line: 167, end_line: 207, status: exact}}
  - {id: EV-B-074, file: source/src/main/resources/application.yml, symbol: validation-exclude, start_line: 208, end_line: 214, observation: 'meitem.app.url=${MEITEM_UI_URL}; meitem.token.header=${NEW_AUTH_TOKEN_HEADER}; meitem.token.validation-exclude=${VALIDATION_EXCLUSION_URLS} (no default); meitem.forbidden.urls=${FORBIDDEN_URLS:} (empty default).', confidence: high, original_line_range: {start_line: 208, end_line: 214, status: exact}}
  - {id: EV-B-075, file: source/src/main/resources/application.yml, symbol: baseUrl, start_line: 215, end_line: 238, observation: 'meitem.workflow.baseUrl=${WORKFLOW_SERVICE_URL} with literal path keys; meitem.partnerpod.baseUrl=${PARTNER_POD_URL}, subscriptionKey placeholder; lifecycle and compliance keys.', confidence: high, original_line_range: {start_line: 215, end_line: 238, status: exact}}
  - {id: EV-B-076, file: source/src/main/resources/application.yml, symbol: max-in-memory-size, start_line: 239, end_line: 240, observation: 'webclient.max-in-memory-size=${WEBCLIENT_MAX_IN_MEMORY_SIZE} (no default), read by WebClientConfig.', confidence: high, original_line_range: {start_line: 239, end_line: 240, status: exact}}
  - {id: EV-B-077, file: source/src/main/resources/application.yml, symbol: gdsn, start_line: 241, end_line: 250, observation: '1ws.gdsn.baseUrl=${GDSN_BASEURL}, appId/appSecret placeholders, literal productFetchUrl/searchType/accessMdm and a JSONPath gln.path.', confidence: high, original_line_range: {start_line: 241, end_line: 250, status: exact}}
  - {id: EV-B-078, file: source/src/main/resources/application.yml, symbol: cron-expression, start_line: 252, end_line: 259, observation: 'item.header.authToken Authorization; item.lock.duration=${ITEM_LOCK_TIMEOUT} and item.lock.cron-expression=${ITEM_LOCK_SCHDLR_CRON} (no defaults); item.bulk-row-limit default 101; simsdatasource=${ITEM_DATA_SOURCE}.', confidence: high, original_line_range: {start_line: 252, end_line: 259, status: exact}}
  - {id: EV-B-079, file: source/src/main/resources/application.yml, symbol: maxRecords, start_line: 261, end_line: 266, observation: 'vendor.* keys: environment, vendorList (default), x-api-version (default 1), baseUrl=${MEVEND_API_URL}, maxRecords=${VENDOR_MAX_RECORDS}.', confidence: high, original_line_range: {start_line: 261, end_line: 266, status: exact}}
  - {id: EV-B-080, file: source/src/main/resources/application.yml, symbol: secured, start_line: 268, end_line: 281, observation: 'togglz.enabled true; feature-enums com.albertsons.meitem.core.features.ItemFeatures; console enabled at /togglz-console with secured false, use-management-port false, validate-c-s-r-f-token false; endpoint id togglz enabled true sensitive true; custom collection key ${TOGGLE_COLLECTION:feature-toggle}.', confidence: high, original_line_range: {start_line: 268, end_line: 281, status: exact}}
  - {id: EV-B-081, file: source/src/main/resources/application.yml, symbol: trace_id, start_line: 282, end_line: 302, observation: 'logging.pattern.console is a JSON layout with timestamp, MDC keys trace_id, span_id, trace_flags, parentspanid (mapped to %X{span_id}) and message; DEBUG levels for org.springframework.web, MongoTemplate, com.albertsons.meitem.interceptor, aspect, service.bulkitemupload, controller.item.bulkupload. No logging.config or logback file in main resources.', confidence: high, original_line_range: {start_line: 282, end_line: 302, status: exact}}
  - {id: EV-B-082, file: source/src/main/resources/application.yml, symbol: connection-string, start_line: 303, end_line: 308, observation: 'azure.storage connection-string, blob-container-name, account-name, account-key as ${VAR} placeholders without defaults (no literal secret values).', confidence: high, original_line_range: {start_line: 303, end_line: 308, status: exact}}
  - {id: EV-B-083, file: source/src/main/resources/application.yml, symbol: clientSecret, start_line: 310, end_line: 322, observation: 'DCAT/APIM URLs, recordToBePrintedImmediately 1000, recordToBePrintedInThread 20000, apim.url/clientId/clientSecret/grantType and apimApiHeader subscription key placeholders.', confidence: high, original_line_range: {start_line: 310, end_line: 322, status: exact}}
  - {id: EV-B-084, file: source/src/main/resources/application.yml, symbol: liquibase, start_line: 324, end_line: 334, observation: readonlySasToken and adamUrl placeholders; vendorApi.baseUrl/permissionUri/permissionVersion; custom liquibase.username/password placeholders (not spring.liquibase.*)., confidence: high, original_line_range: {start_line: 324, end_line: 334, status: exact}}
  - {id: EV-B-085, file: source/src/main/resources/application.yml, symbol: gitHubToken, start_line: 355, end_line: 359, observation: 'spiApiConsumers=${SPI_API_CONSUMERS}; gitHubWorkflowUrl, gitHubJobsUrl, gitHubToken with empty defaults (read by LiquibaseService).', confidence: high, original_line_range: {start_line: 355, end_line: 359, status: exact}}
  - {id: EV-B-086, file: source/src/main/resources/application.yml, symbol: queueCapacity, start_line: 361, end_line: 378, observation: 'security.enabled ${SECURITY_ENABLED:false}; async.executor corePoolSize 5, maxPoolSize 20, queueCapacity 25 (defaults); schema/maintain collection names; saveDraft.retry.maxAttempts default 4 and delay default 50.', confidence: high, original_line_range: {start_line: 361, end_line: 378, status: exact}}
  - {id: EV-B-087, file: source/src/main/resources/application.yml, symbol: maximum-pool-size, start_line: 380, end_line: 392, observation: 'Custom jdbc.datasource.* (driver com.ibm.db2.jcc.DB2Driver literal; url/username/password/schema placeholders) and jdbc.hikari minimum-idle, maximum-pool-size, connection-timeout, keepalive-time placeholders without defaults.', confidence: high, original_line_range: {start_line: 380, end_line: 392, status: exact}}
  - {id: EV-B-088, file: source/src/main/resources/application.yml, symbol: max-file-size, start_line: 397, end_line: 416, observation: 'Application-specific upload limits with defaults: sellingattributes 5MB/50MB; ingredientattributes 25MB and 50 files per section; distributionspreadsheet 25MB and 50 files per section; error.message literal precedes this block.', confidence: high, original_line_range: {start_line: 397, end_line: 416, status: exact}}
  - {id: EV-B-089, file: source/src/main/resources/application-oauth2.properties, symbol: client-secret, start_line: 1, end_line: 12, observation: 'spring.security.oauth2.client.registration.aad.* (client-id, client-secret, redirect-uri as placeholders; authorization_code grant; scope openid) and provider issuer-uri placeholder; azure.aad.grant-type default authorization_code; azure.token.uri placeholder. Loaded only through @PropertySource on OAuth2SecurityConfig.', confidence: high, original_line_range: {start_line: 1, end_line: 12, status: exact}}
  - {id: EV-B-090, file: source/src/main/resources/ESAPI.properties, symbol: Logger.MaxLogFileSize, start_line: 1, end_line: 16, observation: 'ESAPI properties: Slf4J log factory, application name meitem-service, LogServerIP true, MaxLogFileSize 10000000, FileBasedAuthenticator, AES/CBC/PKCS5Padding cipher transformation.', confidence: high, original_line_range: {start_line: 1, end_line: 16, status: exact}}
  - {id: EV-B-091, file: source/src/main/resources/division.service.properties, symbol: currentlyActiveDateString, start_line: 1, end_line: 1, observation: 'Single key currentlyActiveDateString, loaded by @PropertySource on DivisionMasterDataServiceImpl.', confidence: high, original_line_range: {start_line: 1, end_line: 1, status: exact}}
  - {id: EV-B-092, file: source/src/test/resources/application-test.yml, symbol: h2, start_line: 1, end_line: 52, observation: 'application-test.yml: logging.level.root ERROR; spring.datasource with org.h2.Driver and in-memory URL (credential literal present, value not reproduced); spring.kafka localhost:9092; embedded Mongo version 4.0.21; H2 console enabled; jpa ddl_auto update; spring.mail test values; multipart defaults identical to main.', confidence: high, original_line_range: {start_line: 1, end_line: 52, status: exact}}
  - {id: EV-B-093, file: source/src/test/resources/application-test.yml, symbol: blobStorageUrl, start_line: 54, end_line: 54, observation: Test blobStorageUrl is a literal storage URL that carries SAS query parameters including a signature; value not reproduced in this document., confidence: high, original_line_range: {start_line: 54, end_line: 54, status: exact}}
  - {id: EV-B-094, file: source/src/test/resources/application-test.yml, symbol: connection-string, start_line: 135, end_line: 135, observation: Test azure.storage.connection-string is a literal connection string containing an AccountKey value; value not reproduced in this document., confidence: high, original_line_range: {start_line: 135, end_line: 135, status: exact}}
  - {id: EV-B-095, file: source/src/test/resources/application-test.yml, symbol: feature-enums, start_line: 120, end_line: 132, observation: 'Test togglz.feature-enums names com.albertsons.meitem.features.ItemFeatures, a package that does not exist in source/src/main/java (main config uses com.albertsons.meitem.core.features.ItemFeatures).', confidence: high, original_line_range: {start_line: 120, end_line: 132, status: exact}}
  - {id: EV-B-096, file: source/src/test/resources/application-test.yml, symbol: validation-exclude, start_line: 84, end_line: 86, observation: 'Test meitem.token.validation-exclude lists /item/togglz, item/swagger, /item/management, /item/v3/api-docs, /item/v1/detail, /item/v1/detail/search, /item/v1/detail/db2; forbidden.urls default /item/togglz-console/edit. Production values come from VALIDATION_EXCLUSION_URLS (not in repository).', confidence: high, original_line_range: {start_line: 84, end_line: 86, status: exact}}
  - {id: EV-B-097, file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java, symbol: ThreadLocal, start_line: 37, end_line: 43, observation: 'LoggingInterceptor (HandlerInterceptor, @Component) imports io.opentelemetry.javaagent.shaded.io.opentelemetry.api.trace.Span (a class packaged inside libs/opentelemetry-javaagent.jar) and holds a per-instance ThreadLocal<Map<String,Object>> request context.', confidence: high, original_line_range: {start_line: 37, end_line: 43, status: exact}}
  - {id: EV-B-098, file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java, symbol: Span.current, start_line: 52, end_line: 66, observation: 'preHandle stores startTime, reads Span.current().getSpanContext().getTraceId() into the ThreadLocal map and logs it at INFO; no SLF4J MDC.put call (trace_id/span_id in the log pattern come from MDC populated outside this code).', confidence: high, original_line_range: {start_line: 52, end_line: 66, status: exact}}
  - {id: EV-B-099, file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java, symbol: requestContextThreadLocal.remove, start_line: 70, end_line: 75, observation: ThreadLocal.remove() is called only in postHandle; afterCompletion (the callback that also runs when the handler throws) has no remove() call., confidence: high, original_line_range: {start_line: 70, end_line: 75, status: exact}}
  - {id: EV-B-100, file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java, symbol: getHeaderKeyValuePairs, start_line: 87, end_line: 105, observation: 'afterCompletion logs one latency line per request (requestUri, method, httpStatus, headers, requestLatencyMillis, exception and root-cause class/message) at INFO or ERROR.', confidence: high, original_line_range: {start_line: 87, end_line: 105, status: exact}}
  - {id: EV-B-101, file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java, symbol: getHeaderKeyValuePairs, start_line: 206, end_line: 220, observation: 'getHeaderKeyValuePairs appends every request header name and value without filtering; the result is included in the per-request log line, so Authorization-style header values are part of logged output.', confidence: high, original_line_range: {start_line: 206, end_line: 220, status: exact}}
  - {id: EV-B-102, file: source/src/main/java/com/albertsons/meitem/aspect/LatencyPerformanceMonitor.java, symbol: measureMethodExecutionTime, start_line: 37, end_line: 71, observation: 'LatencyPerformanceMonitor @Around advice on all @Service classes, all methods under com.albertsons.meitem..repository.., and @LatencyPerformanceMonitoring types; measures wall-clock latency with System.currentTimeMillis.', confidence: high, original_line_range: {start_line: 37, end_line: 71, status: exact}}
  - {id: EV-B-103, file: source/src/main/java/com/albertsons/meitem/aspect/LatencyPerformanceMonitor.java, symbol: createArgsMessage, start_line: 74, end_line: 97, observation: 'Latency record emitted only when DEBUG is enabled; it includes target class/method, latency, exception root-cause message, return value (truncated) and method arguments. application.yml sets com.albertsons.meitem.aspect to DEBUG.', confidence: high, original_line_range: {start_line: 74, end_line: 97, status: exact}}
  - {id: EV-B-104, file: source/src/main/java/com/albertsons/meitem/aspect/PerformanceTrackHandler.java, symbol: onStop, start_line: 9, end_line: 57, observation: 'PerformanceTrackHandler is a Micrometer ObservationHandler that logs start, error and stop with a StopWatch duration at INFO; registered on the ObservationRegistry by ObservationAspectConfig.', confidence: high, original_line_range: {start_line: 9, end_line: 57, status: exact}}
  - {id: EV-B-105, file: source/src/main/java/com/albertsons/meitem/controller/item/egw/EnrichmentGatewayController.java, symbol: Observed, start_line: 46, end_line: 46, observation: 'Single @Observed usage in main code (EnrichmentGatewayController), observation name Performance.Track.Handler.observer.', confidence: high, original_line_range: {start_line: 46, end_line: 46, status: exact}}
  - {id: EV-B-106, file: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java, symbol: getHeader, start_line: 231, end_line: 248, observation: 'ItemAuditLogControllerAspect @AfterThrowing over many controller pointcuts reads the auth token header, collects request headers into a map and logs the full exception stack trace.', confidence: high, original_line_range: {start_line: 231, end_line: 248, status: exact}}
  - {id: EV-B-107, file: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java, symbol: EXCEPTION_STATUS_MAP, start_line: 192, end_line: 192, observation: Static final HashMap EXCEPTION_STATUS_MAP (exception class to HTTP status) in the audit aspect., confidence: high, original_line_range: {start_line: 192, end_line: 192, status: exact}}
  - {id: EV-B-108, file: source/src/main/java/com/albertsons/meitem/aspect/AuditServiceAspect.java, symbol: AuditServiceRequest, start_line: 53, end_line: 62, observation: AuditServiceAspect @AfterReturning on @AuditServiceRequest methods reads the auth token header and request headers into a map for audit., confidence: high, original_line_range: {start_line: 53, end_line: 62, status: exact}}
  - {id: EV-B-109, file: source/src/main/java/com/albertsons/meitem/aspect/AuthRoleHeaderValidationAspect.java, symbol: RestController, start_line: 16, end_line: 34, observation: AuthRoleHeaderValidationAspect @Before advice on every @RestController method (auth-role header validation using FeatureManager)., confidence: high, original_line_range: {start_line: 16, end_line: 34, status: exact}}
  - {id: EV-B-110, file: source/src/main/java/com/albertsons/meitem/aspect/AttributeAuditControllerAspect.java, symbol: createAttribute, start_line: 29, end_line: 65, observation: 'AttributeAuditControllerAspect pointcuts on AttributeController.createAttribute and saveDynamicForm with @AfterThrowing, @Around and @AfterReturning advices for audit records.', confidence: high, original_line_range: {start_line: 29, end_line: 65, status: exact}}
  - {id: EV-B-111, file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java, symbol: HIGHEST_PRECEDENCE, start_line: 42, end_line: 45, observation: JwtTokenFilter is a @Component servlet Filter with @Order(Ordered.HIGHEST_PRECEDENCE); as a Filter bean it is registered by Spring Boot for all request paths (detail owned by topic E)., confidence: high, original_line_range: {start_line: 42, end_line: 45, status: exact}}
  - {id: EV-B-112, file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java, symbol: validation-exclude, start_line: 58, end_line: 61, observation: JwtTokenFilter constructor binds meitem.token.validation-exclude and meitem.forbidden.urls as List<String> and item.header.authToken; the exclusion list itself is externally supplied (VALIDATION_EXCLUSION_URLS)., confidence: high, original_line_range: {start_line: 58, end_line: 61, status: exact}}
  - {id: EV-B-113, file: source/src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java, symbol: HIGHEST_PRECEDENCE, start_line: 29, end_line: 32, observation: MaliciousContentFilter is a second @Component Filter with @Order(Ordered.HIGHEST_PRECEDENCE) (regex-based SQL injection / XSS screening; detail owned by topic E)., confidence: high, original_line_range: {start_line: 29, end_line: 32, status: exact}}
  - {id: EV-B-114, file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java, symbol: security.enabled, start_line: 42, end_line: 79, observation: 'JwtTogglzTokenFilter (OncePerRequestFilter) exists only when security.enabled=true; it binds AZURE_CLIENT_SECRET, AZURE_CLIENT_ID and REDIRECT_URI directly as property names without defaults, plus spring.profiles.active.value and spring.profiles.active.env (the nested map keys in application.yml).', confidence: high, original_line_range: {start_line: 42, end_line: 79, status: exact}}
  - {id: EV-B-115, file: source/src/main/java/com/albertsons/meitem/document/item/v3Upload/DownloadV3APIDocument.java, symbol: CrossOrigin, start_line: 27, end_line: 27, observation: '@CrossOrigin(GlobalConstants.CORS_DOMAIN) on an API documentation interface; 5 @CrossOrigin annotations in 3 files and no global CORS configuration (CorsConfiguration/addCorsMappings) in main code.', confidence: high, original_line_range: {start_line: 27, end_line: 27, status: exact}}
  - {id: EV-B-116, file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java, symbol: newFixedThreadPool, start_line: 200, end_line: 200, observation: Static ExecutorService from Executors.newFixedThreadPool(8) (unbounded LinkedBlockingQueue by JDK definition) held in a static final field; no shutdown call exists in main code., confidence: high, original_line_range: {start_line: 200, end_line: 200, status: exact}}
  - {id: EV-B-117, file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java, symbol: manageItemListExecutor, start_line: 248, end_line: 252, observation: CompletableFuture.supplyAsync calls submit batch Mongo lookups to manageItemListExecutor., confidence: high, original_line_range: {start_line: 248, end_line: 252, status: exact}}
  - {id: EV-B-118, file: source/src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java, symbol: newSingleThreadExecutor, start_line: 19, end_line: 38, observation: 'MongoConfigStream defines a DefaultMessageListenerContainer bean (isAutoStartup true) with an Executors.newSingleThreadExecutor() executor for a change stream on collection ''attribute''; the executor is a local, not a bean (detail owned by topic C/F).', confidence: high, original_line_range: {start_line: 19, end_line: 38, status: exact}}
  - {id: EV-B-119, file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java, symbol: supplyAsync, start_line: 78, end_line: 105, observation: Up to six CompletableFuture.supplyAsync calls without an executor argument (ForkJoinPool.commonPool by JDK definition) followed by allOf(...).join() with no timeout argument., confidence: high, original_line_range: {start_line: 78, end_line: 105, status: exact}}
  - {id: EV-B-120, file: source/src/main/java/com/albertsons/meitem/validation/FileValidation.java, symbol: XSSFWorkbook, start_line: 336, end_line: 337, observation: Uploaded spreadsheets are opened with in-memory HSSFWorkbook/XSSFWorkbook from the multipart input stream (no streaming reader)., confidence: high, original_line_range: {start_line: 336, end_line: 337, status: exact}}
  - {id: EV-B-121, file: source/src/main/java/com/albertsons/meitem/utils/v3Upload/FileValidationUtilV3.java, symbol: XSSFWorkbook, start_line: 82, end_line: 95, observation: v3 upload validation opens HSSFWorkbook/XSSFWorkbook from the multipart input stream., confidence: high, original_line_range: {start_line: 82, end_line: 95, status: exact}}
  - {id: EV-B-122, file: source/src/main/java/com/albertsons/meitem/utils/v4Upload/FileValidationUtilV4.java, symbol: XSSFWorkbook, start_line: 69, end_line: 82, observation: v4 upload validation opens HSSFWorkbook/XSSFWorkbook from the multipart input stream., confidence: high, original_line_range: {start_line: 69, end_line: 82, status: exact}}
  - {id: EV-B-123, file: source/src/main/java/com/albertsons/meitem/utils/ExcelWriter.java, symbol: SXSSFWorkbook, start_line: 57, end_line: 57, observation: Report writers use streaming SXSSFWorkbook(100) (ExcelWriter also SXSSFWorkbook(1); ManageItemListExcelWriter SXSSFWorkbook(100))., confidence: high, original_line_range: {start_line: 57, end_line: 57, status: exact}}
  - {id: EV-B-124, file: source/src/main/java/com/albertsons/meitem/controller/item/ItemController.java, symbol: readAllBytes, start_line: 356, end_line: 356, observation: 'ItemController reads a whole generated report stream into a byte[] (4 occurrences in this controller).', confidence: high, original_line_range: {start_line: 356, end_line: 356, status: exact}}
  - {id: EV-B-125, file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java, symbol: Thread.sleep, start_line: 185, end_line: 185, observation: Thread.sleep-based backoff inside the bulk upload async processor (2 occurrences in this file; 1 in BulkItemUploadConsumerImpl)., confidence: high, original_line_range: {start_line: 185, end_line: 185, status: exact}}
  - {id: EV-B-126, file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java, symbol: meitem.kafka.consumer.auto.start, start_line: 27, end_line: 27, observation: Bulk upload consumer exists only when meitem.kafka.consumer.auto.start=true; that key is commented out in application.yml (same condition on KafkaConsumerConfig and BulkItemUploadKafkaProducerImpl)., confidence: high, original_line_range: {start_line: 27, end_line: 27, status: exact}}
  - {id: EV-B-127, file: source/src/main/java/com/albertsons/meitem/enums/WorkflowStatus.java, symbol: workflowStatusMap, start_line: 22, end_line: 22, observation: Static final HashMap lookup in an enum (fixed-size reverse lookup)., confidence: high, original_line_range: {start_line: 22, end_line: 22, status: exact}}
  - {id: EV-B-128, file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemDetailServiceImpl.java, symbol: parallelStream, start_line: 258, end_line: 258, observation: Example parallelStream on a request path (31 parallel stream occurrences across 7 main files use the JDK common pool)., confidence: high, original_line_range: {start_line: 258, end_line: 258, status: exact}}
  - {id: EV-B-129, file: source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java, symbol: threadPoolExecutor, start_line: 42, end_line: 42, observation: PrintingService @Async methods target the 'threadPoolExecutor' bean from ExecutorConfig (2 occurrences); other @Async methods use the AsyncConfigurer executor., confidence: high, original_line_range: {start_line: 42, end_line: 42, status: exact}}
  - {id: EV-B-130, file: source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java, symbol: maxAttemptsExpression, start_line: 350, end_line: 351, observation: '@Retryable on Mongo command exceptions with maxAttemptsExpression ${saveDraft.retry.maxAttempts} (9 @Retryable sites in 9 files; no @Recover, RetryTemplate or reactor retry).', confidence: high, original_line_range: {start_line: 350, end_line: 351, status: exact}}
  - {id: EV-B-131, file: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java, symbol: item.lock.cron-expression, start_line: 157, end_line: 157, observation: '@Scheduled cron from item.lock.cron-expression (ITEM_LOCK_SCHDLR_CRON, no default); 2 occurrences in this class (detail owned by topic F).', confidence: high, original_line_range: {start_line: 157, end_line: 157, status: exact}}
  - {id: EV-B-132, file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java, symbol: 0 0/8, start_line: 675, end_line: 675, observation: '@Scheduled literal cron every 8 minutes (detail owned by topic F).', confidence: high, original_line_range: {start_line: 675, end_line: 675, status: exact}}
  - {id: EV-B-133, file: source/src/main/java/com/albertsons/meitem/configuration/InterceptorConfig.java, symbol: InterceptorRegistry, start_line: 6, end_line: 6, observation: Example main-code import for spring-boot-starter-web (125 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 6, end_line: 6, status: exact}}
  - {id: EV-B-134, file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java, symbol: WebClient, start_line: 16, end_line: 16, observation: Example main-code import for spring-boot-starter-webflux (25 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 16, end_line: 16, status: exact}}
  - {id: EV-B-135, file: source/src/main/java/com/albertsons/meitem/dto/mongo/DistributionCard.java, symbol: Id, start_line: 3, end_line: 3, observation: Example main-code import for spring-boot-starter-data-jpa (28 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 3, end_line: 3, status: exact}}
  - {id: EV-B-136, file: source/src/main/java/com/albertsons/meitem/configuration/DB2HealthCheck.java, symbol: DataSource, start_line: 8, end_line: 8, observation: Example main-code import for spring-jdbc (via data-jpa starter) (16 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 8, end_line: 8, status: exact}}
  - {id: EV-B-137, file: source/src/main/java/com/albertsons/meitem/configuration/LatencyPerformanceMonitorConfig.java, symbol: ObjectId, start_line: 6, end_line: 6, observation: Example main-code import for spring-boot-starter-data-mongodb (252 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 6, end_line: 6, status: exact}}
  - {id: EV-B-138, file: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java, symbol: ConstraintViolationException, start_line: 28, end_line: 28, observation: Example main-code import for spring-boot-starter-validation (49 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 28, end_line: 28, status: exact}}
  - {id: EV-B-139, file: source/src/main/java/com/albertsons/meitem/aspect/AttributeAuditControllerAspect.java, symbol: JoinPoint, start_line: 12, end_line: 12, observation: Example main-code import for spring-boot-starter-aop (6 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 12, end_line: 12, status: exact}}
  - {id: EV-B-140, file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java, symbol: EnableRetry, start_line: 8, end_line: 8, observation: Example main-code import for spring-retry (10 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 8, end_line: 8, status: exact}}
  - {id: EV-B-141, file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, symbol: EnableKafka, start_line: 15, end_line: 15, observation: Example main-code import for spring-kafka (7 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 15, end_line: 15, status: exact}}
  - {id: EV-B-142, file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java, symbol: CommonClientConfigs, start_line: 5, end_line: 5, observation: Example main-code import for kafka-clients (6 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 5, end_line: 5, status: exact}}
  - {id: EV-B-143, file: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java, symbol: Log4j2, start_line: 29, end_line: 29, observation: Example main-code import for lombok (905 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 29, end_line: 29, status: exact}}
  - {id: EV-B-144, file: source/src/main/java/com/albertsons/meitem/utils/ExcelSanitizeUtil.java, symbol: Encode, start_line: 5, end_line: 5, observation: Example main-code import for owasp-encoder (2 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 5, end_line: 5, status: exact}}
  - {id: EV-B-145, file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java, symbol: ESAPI, start_line: 30, end_line: 30, observation: Example main-code import for owasp-esapi (40 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 30, end_line: 30, status: exact}}
  - {id: EV-B-146, file: source/src/main/java/com/albertsons/meitem/configuration/OAuth2SecurityConfig.java, symbol: Customizer, start_line: 11, end_line: 11, observation: Example main-code import for spring-boot-starter-security (3 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 11, end_line: 11, status: exact}}
  - {id: EV-B-147, file: source/src/main/java/com/albertsons/meitem/interceptor/DynamicJwtTokenValidator.java, symbol: JWSObject, start_line: 4, end_line: 4, observation: Example main-code import for nimbus-jose-jwt (2 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 4, end_line: 4, status: exact}}
  - {id: EV-B-148, file: source/src/main/java/com/albertsons/meitem/configuration/AppConfig.java, symbol: AbstractConverter, start_line: 9, end_line: 9, observation: Example main-code import for modelmapper (42 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 9, end_line: 9, status: exact}}
  - {id: EV-B-149, file: source/src/main/java/com/albertsons/meitem/service/mongo/DsdUploadService.java, symbol: Workbook, start_line: 5, end_line: 5, observation: Example main-code import for apache-poi (7 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 5, end_line: 5, status: exact}}
  - {id: EV-B-150, file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/DistributionServiceImpl.java, symbol: Iterables, start_line: 91, end_line: 91, observation: Example main-code import for guava (4 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 91, end_line: 91, status: exact}}
  - {id: EV-B-151, file: source/src/main/java/com/albertsons/meitem/aspect/AuthRoleHeaderValidationAspect.java, symbol: FeatureManager, start_line: 13, end_line: 13, observation: Example main-code import for togglz (99 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 13, end_line: 13, status: exact}}
  - {id: EV-B-152, file: source/src/main/java/com/albertsons/meitem/service/mongo/ValidationService.java, symbol: JsonSchema, start_line: 10, end_line: 10, observation: Example main-code import for json-schema-validator (1 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 10, end_line: 10, status: exact}}
  - {id: EV-B-153, file: source/src/main/java/com/albertsons/meitem/mapstruct/AttributeMapper.java, symbol: Mapper, start_line: 5, end_line: 5, observation: Example main-code import for mapstruct (30 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 5, end_line: 5, status: exact}}
  - {id: EV-B-154, file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java, symbol: Liquibase, start_line: 3, end_line: 3, observation: Example main-code import for liquibase-core (2 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 3, end_line: 3, status: exact}}
  - {id: EV-B-155, file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java, symbol: MongoClientDriver, start_line: 5, end_line: 5, observation: Example main-code import for liquibase-mongodb (1 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 5, end_line: 5, status: exact}}
  - {id: EV-B-156, file: source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java, symbol: BlobContainerClient, start_line: 9, end_line: 9, observation: Example main-code import for azure-storage-blob (15 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 9, end_line: 9, status: exact}}
  - {id: EV-B-157, file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java, symbol: Generators, start_line: 39, end_line: 39, observation: Example main-code import for java-uuid-generator (2 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 39, end_line: 39, status: exact}}
  - {id: EV-B-158, file: source/src/main/java/com/albertsons/meitem/utils/CSVWriter.java, symbol: CsvBeanWriter, start_line: 14, end_line: 14, observation: Example main-code import for super-csv (2 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 14, end_line: 14, status: exact}}
  - {id: EV-B-159, file: source/src/main/java/com/albertsons/meitem/configuration/GraphQLConfig.java, symbol: RuntimeWiringConfigurer, start_line: 6, end_line: 6, observation: Example main-code import for spring-boot-starter-graphql (4 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 6, end_line: 6, status: exact}}
  - {id: EV-B-160, file: source/src/main/java/com/albertsons/meitem/configuration/SwaggerConfig.java, symbol: Components, start_line: 3, end_line: 3, observation: Example main-code import for springdoc-openapi (74 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 3, end_line: 3, status: exact}}
  - {id: EV-B-161, file: source/src/main/java/com/albertsons/meitem/aspect/PerformanceTrackHandler.java, symbol: Observation, start_line: 3, end_line: 3, observation: Example main-code import for micrometer-observation (3 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 3, end_line: 3, status: exact}}
  - {id: EV-B-162, file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java, symbol: Span, start_line: 6, end_line: 6, observation: Example main-code import for opentelemetry-javaagent (libs jar) (1 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 6, end_line: 6, status: exact}}
  - {id: EV-B-163, file: source/src/main/java/com/albertsons/meitem/dto/gdsn/ImportClassification.java, symbol: CodifiedValue, start_line: 3, end_line: 3, observation: Example main-code import for contentone-java-sdk (libs jar) (3 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 3, end_line: 3, status: exact}}
  - {id: EV-B-164, file: source/src/main/java/com/albertsons/meitem/aspect/AttributeAuditControllerAspect.java, symbol: StringUtils, start_line: 11, end_line: 11, observation: Example main-code import for commons-lang3 / commons-text / commons-beanutils / commons-codec (217 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 11, end_line: 11, status: exact}}
  - {id: EV-B-165, file: source/src/main/java/com/albertsons/meitem/aspect/AuditServiceAspect.java, symbol: ParseException, start_line: 12, end_line: 12, observation: Example main-code import for json libs (37 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 12, end_line: 12, status: exact}}
  - {id: EV-B-166, file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java, symbol: NutritionInfo, start_line: 4, end_line: 4, observation: Example main-code import for meitem-core (internal) (510 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 4, end_line: 4, status: exact}}
  - {id: EV-B-167, file: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java, symbol: ItemOverviewRepository, start_line: 4, end_line: 4, observation: Example main-code import for meitem-common-module (internal) (66 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 4, end_line: 4, status: exact}}
  - {id: EV-B-168, file: source/src/main/java/com/albertsons/meitem/configuration/WorkflowNotificationConfig.java, symbol: TemplateEngine, start_line: 10, end_line: 10, observation: Example main-code import for thymeleaf (transitive) (2 importing main files by import-line scan)., confidence: high, original_line_range: {start_line: 10, end_line: 10, status: exact}}
```

### Evidence Register: Topic C (Data Stores and State)

```yaml
evidence_C:
  - {id: EV-C-001, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "EnableMongoRepositories", start_line: 30, end_line: 32, observation: "Primary Mongo repositories: @EnableMongoRepositories scans com.albertsons.meitem.repository and the external package com.albertsons.meitem.commonlib.repository (excluding mongoSecondary and commonlib validation), bound to mongoTemplateRef mongoTemplate; configuration is @Profile(!test).", confidence: high, original_line_range: {start_line: 30, end_line: 32, status: exact}}
  - {id: EV-C-002, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "mongodb.primary.urlPrefix", start_line: 34, end_line: 47, observation: "Primary client inputs are five @Value keys mongodb.primary.host/name/username/password/urlPrefix; no other Mongo client option key is read.", confidence: high, original_line_range: {start_line: 34, end_line: 47, status: exact}}
  - {id: EV-C-003, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "mongoClient", start_line: 51, end_line: 56, observation: "@Primary MongoClient bean built by string concatenation urlPrefix + username + ':' + password + '@' + host and MongoClients.create(new ConnectionString(...)); no MongoClientSettings builder, so timeouts, pool sizes, retryWrites/retryReads, read preference, read concern, write concern, appName, compressors and TLS come only from the env-supplied URL prefix/host text or driver defaults.", confidence: high, original_line_range: {start_line: 51, end_line: 56, status: exact}}
  - {id: EV-C-004, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "SessionSynchronization.ALWAYS", start_line: 58, end_line: 69, observation: "@Primary mongoTemplate is created with new MongoTemplate(mongoClient(), mongoDbName) (its own internal database factory), sets SessionSynchronization.ALWAYS, map-key dot replacement and custom conversions; no WriteConcern, ReadPreference or WriteResultChecking is set on the template.", confidence: high, original_line_range: {start_line: 58, end_line: 69, status: exact}}
  - {id: EV-C-005, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "customConversions", start_line: 71, end_line: 80, observation: "Primary custom conversions register ZonedDateTime read/write, LocalDate-to-UTC Date, PreparationState and NutritionValueCode converters (customcodecs/ codec classes are not registered here).", confidence: high, original_line_range: {start_line: 71, end_line: 80, status: exact}}
  - {id: EV-C-006, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "MongoTransactionManager", start_line: 82, end_line: 91, observation: "A separate MongoDatabaseFactory bean (SimpleMongoClientDatabaseFactory over the primary client) backs the @Primary bean mongoTransactionManager; this factory instance is not the one used inside the mongoTemplate bean.", confidence: high, original_line_range: {start_line: 82, end_line: 91, status: exact}}
  - {id: EV-C-007, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java", symbol: "mongoTemplateSecondary", start_line: 23, end_line: 25, observation: "Secondary Mongo repositories: package repository.mongoSecondary plus external commonlib.repository.validation bound to mongoTemplateSecondary; @Profile(!test).", confidence: high, original_line_range: {start_line: 23, end_line: 25, status: exact}}
  - {id: EV-C-008, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java", symbol: "mongodb.secondary.name", start_line: 28, end_line: 43, observation: "Secondary client inputs are mongodb.secondary.host/name/username/password/urlPrefix.", confidence: high, original_line_range: {start_line: 28, end_line: 43, status: exact}}
  - {id: EV-C-009, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java", symbol: "mongoClientSecondary", start_line: 48, end_line: 54, observation: "Second MongoClient bean mongoClientSecondary built by the same concatenation pattern (StringBuilder) and MongoClients.create(new ConnectionString(...)); no MongoClientSettings; separate connection pool from the primary client.", confidence: high, original_line_range: {start_line: 48, end_line: 54, status: exact}}
  - {id: EV-C-010, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java", symbol: "mongoTemplateSecondary", start_line: 56, end_line: 65, observation: "mongoTemplateSecondary over mongoClientSecondary and mongodb.secondary.name with SessionSynchronization.ALWAYS; no transaction manager bean is declared for the secondary database.", confidence: high, original_line_range: {start_line: 56, end_line: 65, status: exact}}
  - {id: EV-C-011, file: "source/src/main/resources/application.yml", symbol: "MONGODB_URL_PREFIX", start_line: 118, end_line: 130, observation: "Both mongodb.primary and mongodb.secondary use the same ${MONGODB_URL_PREFIX} and ${MONGODB_HOST}; only database name (MONGODB_NAME vs MONGODB_NAME_SECONDARY) and credentials differ. All values are unresolved environment placeholders.", confidence: high, original_line_range: {start_line: 118, end_line: 130, status: exact}}
  - {id: EV-C-012, file: "source/src/main/java/com/albertsons/meitem/configuration/ToggleConfig.java", symbol: "MongoStateRepository", start_line: 18, end_line: 33, observation: "Togglz feature state is stored through MongoStateRepository using the mongoClientSecondary client, the secondary database name and collection togglz.endpoint.collection.", confidence: high, original_line_range: {start_line: 18, end_line: 33, status: exact}}
  - {id: EV-C-013, file: "source/src/main/resources/application.yml", symbol: "TOGGLE_COLLECTION", start_line: 281, end_line: 281, observation: "Togglz collection name defaults to feature-toggle when TOGGLE_COLLECTION is unset.", confidence: high, original_line_range: {start_line: 281, end_line: 281, status: exact}}
  - {id: EV-C-014, file: "source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java", symbol: "MongoLiquibaseDatabase", start_line: 24, end_line: 56, observation: "A third Mongo connection is opened at bean creation: Liquibase MongoConnection.open over urlPrefix + liquibase.username:password + '@' + ${mongodb.host} + '/' + ${mongodb.name}; mongodb.host and mongodb.name have no key in application.yml (resolution relies on environment variables MONGODB_HOST/MONGODB_NAME through relaxed property lookup).", confidence: medium, original_line_range: {start_line: 24, end_line: 56, status: exact}}
  - {id: EV-C-015, file: "source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java", symbol: "liquibaseUpdate", start_line: 46, end_line: 48, observation: "The @PostConstruct trigger for liquibaseUpdate is commented out, so no changelog update or rollback runs at startup from this class.", confidence: high, original_line_range: {start_line: 46, end_line: 48, status: exact}}
  - {id: EV-C-016, file: "source/src/main/resources/config/liquibase/master.xml", symbol: "change1.xml", start_line: 4, end_line: 9, observation: "master.xml includes for emptyChangeSet, change1.xml and change2.xml are all commented out; the changelog has no active changeSets.", confidence: high, original_line_range: {start_line: 4, end_line: 9, status: exact}}
  - {id: EV-C-017, file: "source/src/main/resources/application.yml", symbol: "LIQUIBASE_MONGODB_USER_NAME", start_line: 332, end_line: 334, observation: "Liquibase Mongo credentials come from LIQUIBASE_MONGODB_USER_NAME / LIQUIBASE_MONGODB_PWD (unresolved).", confidence: high, original_line_range: {start_line: 332, end_line: 334, status: exact}}
  - {id: EV-C-018, file: "source/src/main/java/com/albertsons/meitem/MeitemApplication.java", symbol: "LiquibaseAutoConfiguration", start_line: 12, end_line: 18, observation: "LiquibaseAutoConfiguration is excluded; the application enables scheduling, async and spring-retry (@EnableRetry). Component scanning covers com.albertsons.meitem.* including packages delivered by the external meitem-core and meitem-common-module jars.", confidence: high, original_line_range: {start_line: 12, end_line: 18, status: exact}}
  - {id: EV-C-019, file: "source/src/main/java/com/albertsons/meitem/configuration/Db2DatasourceConfig.java", symbol: "jdbc.hikari.maximum-pool-size", start_line: 16, end_line: 41, observation: "Db2 datasource inputs bind jdbc.datasource.url/username/password/schema/driver-class-name and jdbc.hikari.minimum-idle/maximum-pool-size/connection-timeout/keepalive-time through @Value (no @ConfigurationProperties class).", confidence: high, original_line_range: {start_line: 16, end_line: 41, status: exact}}
  - {id: EV-C-020, file: "source/src/main/java/com/albertsons/meitem/configuration/Db2DatasourceConfig.java", symbol: "HikariDataSource", start_line: 43, end_line: 61, observation: "db2DataSource is a HikariDataSource with driver class, URL, credentials, minimumIdle, maximumPoolSize, connectionTimeout, keepaliveTime and schema set; maxLifetime, idleTimeout, validationTimeout, initializationFailTimeout and driver socket/query timeouts are left at defaults. db2TransactionManager is a DataSourceTransactionManager over it (not @Primary).", confidence: high, original_line_range: {start_line: 43, end_line: 61, status: exact}}
  - {id: EV-C-021, file: "source/src/main/resources/application.yml", symbol: "CON_POOL_MAX_SIZE", start_line: 380, end_line: 392, observation: "jdbc.datasource.* and jdbc.hikari.* values are all environment placeholders (DB2_HOST, DB2_USERNAME, DB2_PWD, DB2_SCHEMA, CON_POOL_MIN_IDLE, CON_POOL_MAX_SIZE, CON_POOL_TIME_OUT, CON_POOL_KEEP_ALIVE); driver class com.ibm.db2.jcc.DB2Driver.", confidence: high, original_line_range: {start_line: 380, end_line: 392, status: exact}}
  - {id: EV-C-022, file: "source/src/main/resources/application.yml", symbol: "datasource", start_line: 78, end_line: 88, observation: "spring.datasource.* and hikari keys are commented out; Boot datasource properties are not used for Db2.", confidence: high, original_line_range: {start_line: 78, end_line: 88, status: exact}}
  - {id: EV-C-023, file: "source/src/main/resources/application.yml", symbol: "DB2Dialect", start_line: 91, end_line: 101, observation: "spring.jpa configured with ddl-auto none, DB2 schema ${DB2_SCHEMA}, org.hibernate.dialect.DB2Dialect and show-sql true although no @Entity class exists in production code.", confidence: high, original_line_range: {start_line: 91, end_line: 101, status: exact}}
  - {id: EV-C-024, file: "source/src/main/resources/application.yml", symbol: "db", start_line: 17, end_line: 24, observation: "management.health.db.enabled is false, so no Boot datasource health indicator contributes Db2 state to health groups.", confidence: high, original_line_range: {start_line: 17, end_line: 24, status: exact}}
  - {id: EV-C-025, file: "source/src/main/java/com/albertsons/meitem/configuration/DB2HealthCheck.java", symbol: "CommandLineRunner", start_line: 12, end_line: 26, observation: "DB2HealthCheck is a CommandLineRunner that borrows one connection at startup and only logs success or failure; the failure is swallowed.", confidence: high, original_line_range: {start_line: 12, end_line: 26, status: exact}}
  - {id: EV-C-026, file: "source/build.gradle", symbol: "spring-boot-starter-data-jpa", start_line: 42, end_line: 43, observation: "Build declares spring-boot-starter-data-jpa and spring-boot-starter-data-mongodb.", confidence: high, original_line_range: {start_line: 42, end_line: 43, status: exact}}
  - {id: EV-C-027, file: "source/build.gradle", symbol: "db2jcc", start_line: 50, end_line: 50, observation: "Build declares the IBM Db2 JDBC driver (libs/db2jcc_license_cisuz.jar also present).", confidence: high, original_line_range: {start_line: 50, end_line: 50, status: exact}}
  - {id: EV-C-028, file: "source/build.gradle", symbol: "togglz-mongodb", start_line: 77, end_line: 77, observation: "Build declares togglz-mongodb 4.4.0.", confidence: high, original_line_range: {start_line: 77, end_line: 77, status: exact}}
  - {id: EV-C-029, file: "source/build.gradle", symbol: "liquibase-mongodb", start_line: 81, end_line: 82, observation: "Build declares liquibase-core 4.15.0 and liquibase-mongodb 4.15.0.", confidence: high, original_line_range: {start_line: 81, end_line: 82, status: exact}}
  - {id: EV-C-030, file: "source/build.gradle", symbol: "meitem-core", start_line: 98, end_line: 99, observation: "Build depends on external jars meitem-core 3.0.9.2 and meitem-common-module 1.5.3.8, which supply most Mongo document models, several repositories and the ItemDB2ServiceV2/V3/V4 Db2 services; their sources are not in the repository.", confidence: high, original_line_range: {start_line: 98, end_line: 99, status: exact}}
  - {id: EV-C-031, file: "source/build.gradle", symbol: "h2", start_line: 110, end_line: 110, observation: "H2 is runtimeOnly on the production classpath.", confidence: high, original_line_range: {start_line: 110, end_line: 110, status: exact}}
  - {id: EV-C-032, file: "source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java", symbol: "NamedParameterJdbcTemplate", start_line: 56, end_line: 71, observation: "ItemDB2Repository loads SQL from itemv1.query.properties, sql/itemdetail.properties and sql/itemcost.query.properties, extends external commonlib NativeRepository and uses the auto-configured NamedParameterJdbcTemplate.", confidence: high, original_line_range: {start_line: 56, end_line: 71, status: exact}}
  - {id: EV-C-033, file: "source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java", symbol: "batchUpdate", start_line: 168, end_line: 190, observation: "saveItem executes three INSERT updates (item, DSW, DSR) and two batchUpdate INSERTs (UPC level, location level) on Db2 with no explicit transaction annotation, no query timeout and no retry; any exception becomes ProductCreateException.", confidence: high, original_line_range: {start_line: 168, end_line: 190, status: exact}}
  - {id: EV-C-034, file: "source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java", symbol: "nationalIndUpdateQuery", start_line: 526, end_line: 538, observation: "updateNationalInd executes the nationalIndUpdateQuery UPDATE on Db2 by group and category code.", confidence: high, original_line_range: {start_line: 526, end_line: 538, status: exact}}
  - {id: EV-C-035, file: "source/src/main/java/com/albertsons/meitem/service/db2/impl/CicGenerationService.java", symbol: "getMinCic", start_line: 36, end_line: 70, observation: "Corporate item code (CIC) generation reads the current minimum CIC in a group/category range from Db2 and returns minCic + 1 (or the first free slot); this is a read-then-compute sequence with no lock, sequence object or unique-violation retry in this class.", confidence: high, original_line_range: {start_line: 36, end_line: 70, status: exact}}
  - {id: EV-C-036, file: "source/src/main/java/com/albertsons/meitem/service/db2/impl/CicGenerationService.java", symbol: "ItemRepository", start_line: 8, end_line: 23, observation: "CIC range queries go through the external commonlib ItemRepository (source not in repository).", confidence: high, original_line_range: {start_line: 8, end_line: 23, status: exact}}
  - {id: EV-C-037, file: "source/src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java", symbol: "saveItemV1", start_line: 96, end_line: 103, observation: "V1 Db2 save generates the CIC then inserts the item rows into Db2.", confidence: high, original_line_range: {start_line: 96, end_line: 103, status: exact}}
  - {id: EV-C-038, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionV3Service.java", symbol: "generateAndSaveCIC", start_line: 680, end_line: 688, observation: "V3 item create generates and saves the CIC in Db2 inside a db2TransactionManager REQUIRES_NEW transaction through external ItemDB2ServiceV4, unless toggle ENABLE_MOCK_CIC selects the Mongo counter.", confidence: high, original_line_range: {start_line: 680, end_line: 688, status: exact}}
  - {id: EV-C-039, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionV3Service.java", symbol: "findOneAndUpdate", start_line: 716, end_line: 722, observation: "Mock CIC path increments a single document {name: CIC} in collection counter with findOneAndUpdate $inc seq (global counter document, returns pre-increment document).", confidence: high, original_line_range: {start_line: 716, end_line: 722, status: exact}}
  - {id: EV-C-040, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionV3Service.java", symbol: "updateLiveCollections", start_line: 870, end_line: 879, observation: "saveItemDataV3 runs in a db2TransactionManager REQUIRES_NEW transaction: Db2 saveData (external ItemDB2ServiceV4) first, then Mongo live-collection updates; the two stores are not covered by one atomic transaction.", confidence: high, original_line_range: {start_line: 870, end_line: 879, status: exact}}
  - {id: EV-C-041, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemServiceV3Impl.java", symbol: "mongoTransactionManager", start_line: 402, end_line: 403, observation: "updateLiveCollections requests mongoTransactionManager with Propagation.NESTED while called from a db2TransactionManager transaction.", confidence: high, original_line_range: {start_line: 402, end_line: 403, status: exact}}
  - {id: EV-C-042, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemServiceImpl.java", symbol: "deleteInvalidCics", start_line: 664, end_line: 694, observation: "V2 create flow: CICs are generated in Db2 first, then Mongo create runs; on partial or total failure the code compensates by deleting created CICs from Db2 (deleteInvalidCics) and deleting Mongo corporate data.", confidence: high, original_line_range: {start_line: 664, end_line: 694, status: exact}}
  - {id: EV-C-043, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionService.java", symbol: "saveItemV1", start_line: 503, end_line: 540, observation: "corporateSave writes Db2 first (itemDb2ServiceV2.saveItemV1) and then Mongo overview, compliance, hierarchy, CSC/UPC and corporate item documents; the Mongo cleanup on failure is commented out.", confidence: high, original_line_range: {start_line: 503, end_line: 540, status: exact}}
  - {id: EV-C-044, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionService.java", symbol: "corporateSave", start_line: 189, end_line: 192, observation: "createDistributions runs under the default (@Primary Mongo) transaction manager with REQUIRES_NEW and calls corporateSave, so Db2 inserts execute inside a Mongo transaction scope but outside any Db2 transaction.", confidence: high, original_line_range: {start_line: 189, end_line: 192, status: exact}}
  - {id: EV-C-045, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/DiscontinuedDivisionService.java", symbol: "processDiscontinuedDivisionsForSims", start_line: 49, end_line: 67, observation: "Discontinued-division handling deletes DSD/warehouse rows and updates STATUS_CORP in Db2 (SSITMCDS) under db2TransactionManager REQUIRES_NEW via external ItemDB2ServiceV4.", confidence: high, original_line_range: {start_line: 49, end_line: 67, status: exact}}
  - {id: EV-C-046, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/MaintenanceSimsService.java", symbol: "updateSimsForMaintenance", start_line: 18, end_line: 20, observation: "Maintenance updates to SIMS Db2 run through external MaintenanceService under db2TransactionManager NESTED.", confidence: high, original_line_range: {start_line: 18, end_line: 20, status: exact}}
  - {id: EV-C-047, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/DistributionServiceImpl.java", symbol: "updateNationalInd", start_line: 2907, end_line: 2923, observation: "Vendor submit path reads SMIC master data from Mongo and updates the Db2 national indicator; any exception is logged and swallowed.", confidence: high, original_line_range: {start_line: 2907, end_line: 2923, status: exact}}
  - {id: EV-C-048, file: "source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java", symbol: "simsDataSource", start_line: 194, end_line: 195, observation: "Boolean simsdatasource switch selects the item-detail read source.", confidence: high, original_line_range: {start_line: 194, end_line: 195, status: exact}}
  - {id: EV-C-049, file: "source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java", symbol: "itemDb2Service", start_line: 215, end_line: 221, observation: "getItemDetail reads from the Mongo corporate aggregation when simsdatasource is false and from Db2 when true.", confidence: high, original_line_range: {start_line: 215, end_line: 221, status: exact}}
  - {id: EV-C-050, file: "source/src/main/resources/application.yml", symbol: "ITEM_DATA_SOURCE", start_line: 259, end_line: 259, observation: "simsdatasource value is ${ITEM_DATA_SOURCE} (unresolved).", confidence: high, original_line_range: {start_line: 259, end_line: 259, status: exact}}
  - {id: EV-C-051, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemMongoServiceImpl.java", symbol: "saveDraft", start_line: 342, end_line: 343, observation: "Draft save is @Transactional with no qualifier, which resolves to the @Primary mongoTransactionManager.", confidence: high, original_line_range: {start_line: 342, end_line: 343, status: exact}}
  - {id: EV-C-052, file: "source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java", symbol: "Retryable", start_line: 350, end_line: 352, observation: "saveDraft retries on MongoCommandException and UncategorizedMongoDbException with maxAttempts ${saveDraft.retry.maxAttempts} and fixed delay ${saveDraft.retry.delay}; the same annotation appears on 9 production methods.", confidence: high, original_line_range: {start_line: 350, end_line: 352, status: exact}}
  - {id: EV-C-053, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/DistributionServiceImpl.java", symbol: "saveDistribution", start_line: 306, end_line: 309, observation: "saveDistribution combines @Transactional (Mongo) with @Retryable on Mongo exceptions.", confidence: high, original_line_range: {start_line: 306, end_line: 309, status: exact}}
  - {id: EV-C-054, file: "source/src/main/resources/application.yml", symbol: "SAVEDRAFT_RETRY_MAX_ATTEMPTS", start_line: 375, end_line: 378, observation: "Retry defaults: 4 attempts, 50 ms delay.", confidence: high, original_line_range: {start_line: 375, end_line: 378, status: exact}}
  - {id: EV-C-055, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/MaintenanceHierarchyServiceImpl.java", symbol: "getTransientDistributionWithIndependentTransaction", start_line: 832, end_line: 837, observation: "A read runs in its own REQUIRES_NEW Mongo transaction.", confidence: high, original_line_range: {start_line: 832, end_line: 837, status: exact}}
  - {id: EV-C-056, file: "source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java", symbol: "insertLockDetails", start_line: 37, end_line: 68, observation: "Item lock is an embedded lock sub-document {lockedBy, lockDate, authRole} on the transientitem (ItemTransientModel) or itemoverview (ItemOverviewModel) document; acquisition reads the document, checks lock == null in memory and then saves the whole document with repository.save (no conditional update, no version check).", confidence: high, original_line_range: {start_line: 37, end_line: 68, status: exact}}
  - {id: EV-C-057, file: "source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java", symbol: "removeStaleLock", start_line: 156, end_line: 177, observation: "Stale-lock cleanup (two @Scheduled methods on item.lock.cron-expression) queries lock.lockDate < now - item.lock.duration minutes and clears the lock by full-document save of each loaded document.", confidence: high, original_line_range: {start_line: 156, end_line: 177, status: exact}}
  - {id: EV-C-058, file: "source/src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java", symbol: "findStaleItems", start_line: 48, end_line: 49, observation: "Stale-lock query on transientitem by lock.lockDate.", confidence: high, original_line_range: {start_line: 48, end_line: 49, status: exact}}
  - {id: EV-C-059, file: "source/src/main/java/com/albertsons/meitem/repository/mongo/CreateItemOverviewRepository.java", symbol: "findStaleItems", start_line: 24, end_line: 25, observation: "Stale-lock query on the item overview collection by lock.lockDate.", confidence: high, original_line_range: {start_line: 24, end_line: 25, status: exact}}
  - {id: EV-C-060, file: "source/src/main/resources/application.yml", symbol: "ITEM_LOCK_TIMEOUT", start_line: 255, end_line: 257, observation: "item.lock.duration and item.lock.cron-expression are unresolved env placeholders.", confidence: high, original_line_range: {start_line: 255, end_line: 257, status: exact}}
  - {id: EV-C-061, file: "source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java", symbol: "ItemLockModel", start_line: 3, end_line: 5, observation: "The lock and document models used for writes come from the external meitem-core jar (com.albertsons.meitem.core.model.mongo).", confidence: high, original_line_range: {start_line: 3, end_line: 5, status: exact}}
  - {id: EV-C-062, file: "source/src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java", symbol: "ItemTransientModel", start_line: 3, end_line: 17, observation: "ItemTransientRepository (MongoRepository) is typed on the external ItemTransientModel; @Document mapping, @Indexed and @Version annotations of that model are not visible in this repository.", confidence: high, original_line_range: {start_line: 3, end_line: 17, status: exact}}
  - {id: EV-C-063, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java", symbol: "findAndReplace", start_line: 207, end_line: 214, observation: "Attribute update uses findAndReplace (whole-document replace, returnNew, no upsert, no version predicate).", confidence: high, original_line_range: {start_line: 207, end_line: 214, status: exact}}
  - {id: EV-C-064, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemAttributeServiceImpl.java", symbol: "upsert", start_line: 30, end_line: 37, observation: "Common item attribute uses upsert keyed by itemId with $setOnInsert (idempotent create by business key; no unique index visible).", confidence: high, original_line_range: {start_line: 30, end_line: 37, status: exact}}
  - {id: EV-C-065, file: "source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkUploadCountServiceImpl.java", symbol: "updateOne", start_line: 28, end_line: 42, observation: "Bulk upload counter increments with a pipeline updateOne ($add + $ifNull) on the bulk upload process document by ObjectId; errors are logged and swallowed.", confidence: high, original_line_range: {start_line: 28, end_line: 42, status: exact}}
  - {id: EV-C-066, file: "source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkUploadCountServiceImpl.java", symbol: "updateFirst", start_line: 51, end_line: 77, observation: "Error count is computed from a findOne read and written back with updateFirst $set (read-modify-write without a condition on the read values).", confidence: high, original_line_range: {start_line: 51, end_line: 77, status: exact}}
  - {id: EV-C-067, file: "source/src/main/java/com/albertsons/meitem/service/mongo/orgmas/impl/BrandMasterDataServiceImpl.java", symbol: "findAndReplace", start_line: 317, end_line: 321, observation: "Brand update loads the document, modifies it in memory and replaces it by _id with findAndReplace (last writer wins).", confidence: high, original_line_range: {start_line: 317, end_line: 321, status: exact}}
  - {id: EV-C-068, file: "source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java", symbol: "upsert", start_line: 829, end_line: 829, observation: "IMT user-preference sync builds UpdateOneModel with upsert(true).", confidence: high, original_line_range: {start_line: 829, end_line: 829, status: exact}}
  - {id: EV-C-069, file: "source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java", symbol: "bulkWrite", start_line: 852, end_line: 858, observation: "IMT bulk path issues mongoTemplate.getCollection(...).bulkWrite(updates) (default ordered bulk, driver write concern).", confidence: high, original_line_range: {start_line: 852, end_line: 858, status: exact}}
  - {id: EV-C-070, file: "source/src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java", symbol: "deleteMany", start_line: 372, end_line: 406, observation: "GTIN delete issues 16 sequential raw-driver deleteMany calls across 14 collections per matched item; the class has no @Transactional annotation.", confidence: high, original_line_range: {start_line: 372, end_line: 406, status: exact}}
  - {id: EV-C-071, file: "source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java", symbol: "updateMulti", start_line: 1262, end_line: 1282, observation: "Enrichment Gateway pipeline patches transientitem with updateFirst and transientsellingattributes with updateMulti as two separate writes.", confidence: high, original_line_range: {start_line: 1262, end_line: 1282, status: exact}}
  - {id: EV-C-072, file: "source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java", symbol: "updateFirst", start_line: 204, end_line: 215, observation: "Bulk processing marks a transient item with cicCreationError via updateFirst $set; failures are logged and swallowed.", confidence: high, original_line_range: {start_line: 204, end_line: 215, status: exact}}
  - {id: EV-C-073, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemServiceImpl.java", symbol: "deleteByItemId", start_line: 239, end_line: 258, observation: "Transient and corporate cleanup issue sequential repository deletes across compliance, hierarchy, hierarchy v2, selling attributes, transient item and overview collections.", confidence: high, original_line_range: {start_line: 239, end_line: 258, status: exact}}
  - {id: EV-C-074, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java", symbol: "updateMulti", start_line: 655, end_line: 678, observation: "Attribute status SCHD->ACTV is applied with updateMulti filtered on effectiveDate <= now and status SCHD (idempotent conditional update); a @Scheduled every-8-minutes job and the change-stream listener both call it.", confidence: high, original_line_range: {start_line: 655, end_line: 678, status: exact}}
  - {id: EV-C-075, file: "source/src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java", symbol: "ChangeStreamRequest", start_line: 21, end_line: 38, observation: "A DefaultMessageListenerContainer (auto-startup, single-thread executor) opens a change stream on collection attribute for insert/update/replace with UPDATE_LOOKUP on the primary mongoTemplate; no resume token is stored or supplied, so every running instance receives every event and restarts resume from the current point.", confidence: high, original_line_range: {start_line: 21, end_line: 38, status: exact}}
  - {id: EV-C-076, file: "source/src/main/java/com/albertsons/meitem/service/streams/DocumnetMessageListener.java", symbol: "updateAttributeStatus", start_line: 28, end_line: 51, observation: "Change-stream listener calls attributeService.updateAttributeStatus(attributeId) for updates of attribute.effectiveDate and for replace events with status SCHD.", confidence: high, original_line_range: {start_line: 28, end_line: 51, status: exact}}
  - {id: EV-C-077, file: "source/src/main/java/com/albertsons/meitem/utils/query/GtinSearchQueryFormation.java", symbol: "OP_SEARCH", start_line: 39, end_line: 62, observation: "GTIN search builds $search stages with named search indexes and autocomplete operators (Atlas Search aggregation stage).", confidence: high, original_line_range: {start_line: 39, end_line: 62, status: exact}}
  - {id: EV-C-078, file: "source/src/main/java/com/albertsons/meitem/repository/mongo/GtinStoreRepository.java", symbol: "maxTime", start_line: 131, end_line: 144, observation: "GTIN search aggregations apply maxTime(maxExecutionMillis) when positive; this is the only server-side operation time limit found in production code.", confidence: high, original_line_range: {start_line: 131, end_line: 144, status: exact}}
  - {id: EV-C-079, file: "source/src/main/java/com/albertsons/meitem/configuration/GtinSearchProperties.java", symbol: "maxExecutionMillis", start_line: 44, end_line: 44, observation: "meitem.gtin-search.max-execution-millis defaults to 3000 ms.", confidence: high, original_line_range: {start_line: 44, end_line: 44, status: exact}}
  - {id: EV-C-080, file: "source/src/main/java/com/albertsons/meitem/service/itemcreate/impl/ExpenseItemCreate.java", symbol: "counter", start_line: 277, end_line: 284, observation: "Same mock-CIC counter pattern on collection counter (also present in IngredientsItemCreate, ResaleOtherItemCreate and CreateItemTransactionService).", confidence: high, original_line_range: {start_line: 277, end_line: 284, status: exact}}
  - {id: EV-C-081, file: "source/src/main/java/com/albertsons/meitem/service/mongo/ValidationService.java", symbol: "getJsonSchemaByNameAndVersion", start_line: 33, end_line: 44, observation: "JSON schema documents are read from the secondary database on every validation call (no in-memory cache in this class); a missing schema raises SchemaValidationsException.", confidence: high, original_line_range: {start_line: 33, end_line: 44, status: exact}}
  - {id: EV-C-082, file: "source/src/main/java/com/albertsons/meitem/repository/mongoSecondary/SchemaValidationSecondaryRepository.java", symbol: "SchemaValidationSecondaryRepository", start_line: 9, end_line: 9, observation: "Secondary-database repository for SchemaValidations (external model).", confidence: high, original_line_range: {start_line: 9, end_line: 9, status: exact}}
  - {id: EV-C-083, file: "source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java", symbol: "itemTogglzAuditlogSecondaryRepository", start_line: 180, end_line: 181, observation: "Togglz console edits write an ItemTogglzAuditlog document to the secondary database.", confidence: high, original_line_range: {start_line: 180, end_line: 181, status: exact}}
  - {id: EV-C-084, file: "source/src/main/java/com/albertsons/meitem/model/mongo/maintenance/TabModel.java", symbol: "maintain_metadata", start_line: 18, end_line: 18, observation: "TabModel maps collection maintain_metadata (primary database, read via MaintainMetadataRepository).", confidence: high, original_line_range: {start_line: 18, end_line: 18, status: exact}}
  - {id: EV-C-085, file: "source/src/main/resources/application.yml", symbol: "SCHEMA_VALIDATION_COLLECTION", start_line: 369, end_line: 373, observation: "schema.collection (default schema_validations) and maintain.metadata.collection (default maintain_metadata) are declared; no production class in this repository reads these keys (consumers, if any, are in external jars).", confidence: high, original_line_range: {start_line: 369, end_line: 373, status: exact}}
  - {id: EV-C-086, file: "source/src/main/resources/db/indexes.txt", symbol: "expireAfterSeconds", start_line: 17, end_line: 17, observation: "db/indexes.txt is a manual script (not loaded by code) listing non-unique secondary indexes and a TTL index on itemauditlog.created_date (90 days); it contains no unique index and no owningRegion key.", confidence: high, original_line_range: {start_line: 17, end_line: 17, status: exact}}
  - {id: EV-C-087, file: "source/src/main/resources/config/liquibase/change2.xml", symbol: "unique", start_line: 14, end_line: 19, observation: "The only unique index definition in the repository is a sample changeSet on cubicValueTest in change2.xml, which master.xml does not include.", confidence: high, original_line_range: {start_line: 14, end_line: 19, status: exact}}
  - {id: EV-C-088, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemDetailServiceImpl.java", symbol: "mongoclient", start_line: 209, end_line: 210, observation: "A MongoClient field is autowired (resolves to the @Primary client) but item-detail reads go through mongoTemplate.", confidence: high, original_line_range: {start_line: 209, end_line: 210, status: exact}}
  - {id: EV-C-089, file: "source/src/main/java/com/albertsons/meitem/service/distribution/impl/DirectStoreDistributionServiceImplV1.java", symbol: "ObjectId", start_line: 453, end_line: 453, observation: "Distribution card identifiers are generated client-side as new ObjectId strings (other paths use UUID.randomUUID and Mongo-assigned _id).", confidence: high, original_line_range: {start_line: 453, end_line: 453, status: exact}}
  - {id: EV-C-090, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java", symbol: "UUID", start_line: 112, end_line: 112, observation: "Attribute business identifier is a random UUID generated in the request path.", confidence: high, original_line_range: {start_line: 112, end_line: 112, status: exact}}
  - {id: EV-C-091, file: "source/src/main/java/com/albertsons/meitem/service/mongo/CreateItemProxy.java", symbol: "publishKafkaMessageForOptivaIntegration", start_line: 174, end_line: 183, observation: "After item create returns (Db2 + Mongo writes complete), the proxy publishes an Optiva Kafka message (toggle MSP_OPTIVA_INTEGRATION) and then calls the legacy SIMS HTTP service (toggle ENABLE_AUDIT_INFO_AND_SIMS_UPDATE); none of these are inside the Mongo or Db2 transactions.", confidence: high, original_line_range: {start_line: 174, end_line: 183, status: exact}}
  - {id: EV-C-092, file: "source/src/test/java/com/albertsons/meitem/configuration/TestMongoConfig.java", symbol: "CONNECTION_STRING", start_line: 25, end_line: 25, observation: "Test-only embedded Mongo configuration uses a mongodb:// URI (not production evidence).", confidence: high, original_line_range: {start_line: 25, end_line: 25, status: exact}}
  - {id: EV-C-093, file: "source/src/main/resources/itemv1.query.properties", symbol: "insertItemV1", start_line: 1, end_line: 1, observation: "insertItemV1 is an INSERT statement into the Db2 item table.", confidence: high, original_line_range: {start_line: 1, end_line: 1, status: exact}}
  - {id: EV-C-094, file: "source/src/main/resources/itemv1.query.properties", symbol: "nationalIndUpdateQuery", start_line: 107, end_line: 107, observation: "nationalIndUpdateQuery is an UPDATE statement.", confidence: high, original_line_range: {start_line: 107, end_line: 107, status: exact}}
  - {id: EV-C-095, file: "source/src/main/resources/application.yml", symbol: "MongoTemplate", start_line: 292, end_line: 292, observation: "MongoTemplate logging is set to DEBUG (query text logged).", confidence: high, original_line_range: {start_line: 292, end_line: 292, status: exact}}
  - {id: EV-C-096, file: "source/src/main/java/com/albertsons/meitem/utils/ItemSearchUtil.java", symbol: "getCodecRegistry", start_line: 62, end_line: 66, observation: "Custom codecs (DoubleBigDecimalCodec, IntegerDoubleCodec, StringDecimalCodec) are applied per collection via withCodecRegistry on item-detail reads, not on the client.", confidence: high, original_line_range: {start_line: 62, end_line: 66, status: exact}}
  - {id: EV-C-097, file: "source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java", symbol: "listFilesResponse", start_line: 71, end_line: 71, observation: "Instance-level list in a singleton service holds per-request upload results (cleared at the start of each upload call and returned to the caller); concurrent uploads share this list.", confidence: high, original_line_range: {start_line: 71, end_line: 71, status: exact}}
  - {id: EV-C-098, file: "source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java", symbol: "listFilesResponse", start_line: 80, end_line: 80, observation: "Same shared instance-level per-request result list pattern for ingredient attribute file metadata uploads.", confidence: high, original_line_range: {start_line: 80, end_line: 80, status: exact}}
```

### Evidence Register: Topic D (Kafka and Side Effects)

```yaml
evidence_D:
- id: EV-D-001
  file: source/build.gradle
  symbol: spring-kafka:3.2.4
  start_line: 48
  end_line: 48
  observation: spring-kafka is declared as an implementation dependency with an explicit version 3.2.4.
  confidence: high
  original_line_range:
    start_line: 48
    end_line: 48
    status: exact
- id: EV-D-002
  file: source/build.gradle
  symbol: kafka-clients:3.9.1
  start_line: 93
  end_line: 93
  observation: kafka-clients is declared with an explicit version 3.9.1, separate from the Spring Boot managed version.
  confidence: high
  original_line_range:
    start_line: 93
    end_line: 93
    status: exact
- id: EV-D-003
  file: source/build.gradle
  symbol: spring-kafka-test:3.2.4
  start_line: 102
  end_line: 102
  observation: spring-kafka-test 3.2.4 is a test-only dependency.
  confidence: high
  original_line_range:
    start_line: 102
    end_line: 102
    status: exact
- id: EV-D-004
  file: source/build.gradle
  symbol: 3.3.4
  start_line: 5
  end_line: 6
  observation: Spring Boot Gradle plugin 3.3.4 with io.spring.dependency-management 1.0.15.RELEASE manages dependency versions.
  confidence: high
  original_line_range:
    start_line: 5
    end_line: 6
    status: exact
- id: EV-D-005
  file: source/build.gradle
  symbol: spring-boot-starter-mail
  start_line: 49
  end_line: 49
  observation: spring-boot-starter-mail is declared; repository code that would send through JavaMailSender is commented out (see EV-D-047).
  confidence: high
  original_line_range:
    start_line: 49
    end_line: 49
    status: exact
- id: EV-D-006
  file: source/src/main/resources/application.yml
  symbol: bootstrap-servers
  start_line: 89
  end_line: 90
  observation: spring.kafka.bootstrap-servers resolves from the BOOTSTRAP_SERVER environment variable (no default); the custom factories do not read spring.kafka.* except as the consumer fallback in EV-D-030.
  confidence: high
  original_line_range:
    start_line: 89
    end_line: 90
    status: exact
- id: EV-D-007
  file: source/src/main/resources/application.yml
  symbol: optiva
  start_line: 167
  end_line: 173
  observation: meitem.kafka.producer declares topic (MEITEM_TOPIC_NAME), username (PUBLISHER_USER_NAME), password (PUBLISHER_PASSWORD) and optiva.topic (MEITEM_OPTIVA_TOPIC_NAME), all environment placeholders without defaults. No Java code reads meitem.kafka.producer.topic.
  confidence: high
  original_line_range:
    start_line: 167
    end_line: 173
    status: exact
- id: EV-D-008
  file: source/src/main/resources/application.yml
  symbol: bulkitemupload
  start_line: 174
  end_line: 195
  observation: The bulkitemupload topic, the whole meitem.kafka.consumer block (auto.start false, group id, batch, concurrency, max poll records, session and poll timeouts) and meitem.kafka.backoff are commented out. Commented configuration is not effective configuration (latent observation).
  confidence: high
  original_line_range:
    start_line: 174
    end_line: 195
    status: exact
- id: EV-D-009
  file: source/src/main/resources/application.yml
  symbol: mechanism
  start_line: 196
  end_line: 200
  observation: meitem.kafka.security.mechanism, protocol and login.module resolve from SECURITY_MECHANISM, SECURITY_PROTOCOL and SECURITY_LOGIN_MODULE environment variables without defaults.
  confidence: high
  original_line_range:
    start_line: 196
    end_line: 200
    status: exact
- id: EV-D-010
  file: source/src/main/resources/application.yml
  symbol: truststore
  start_line: 201
  end_line: 205
  observation: The meitem.kafka.ssl.truststore block is commented out (latent observation).
  confidence: high
  original_line_range:
    start_line: 201
    end_line: 205
    status: exact
- id: EV-D-011
  file: source/src/main/resources/application.yml
  symbol: server
  start_line: 206
  end_line: 207
  observation: meitem.kafka.bootstrap.server resolves from the same BOOTSTRAP_SERVER environment variable as spring.kafka.bootstrap-servers; one bootstrap value per deployment, no region-specific key.
  confidence: high
  original_line_range:
    start_line: 206
    end_line: 207
    status: exact
- id: EV-D-012
  file: source/src/test/resources/application-test.yml
  symbol: bootstrap-servers
  start_line: 14
  end_line: 14
  observation: The test profile sets spring.kafka.bootstrap-servers to localhost:9092 (test-only configuration).
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 14
    status: exact
- id: EV-D-013
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: KafkaPublishConfig
  start_line: 24
  end_line: 28
  observation: KafkaPublishConfig is active in every profile except test and carries @EnableKafka; it is not gated by any property.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 28
    status: exact
- id: EV-D-014
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: bootstrapServer
  start_line: 30
  end_line: 46
  observation: Producer bootstrap servers, SASL username/password, mechanism, protocol and JAAS login module are injected from meitem.kafka.* properties.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 46
    status: exact
- id: EV-D-015
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: producerFactory
  start_line: 59
  end_line: 77
  observation: The only production ProducerFactory sets bootstrap servers, String key/value serializers, security.protocol, sasl.mechanism, sasl.jaas.config (login module + username + password) and ssl.endpoint.identification.algorithm set to empty. acks, enable.idempotence, retries, delivery.timeout.ms, request.timeout.ms, max.block.ms, linger.ms, batch.size, compression.type, max.in.flight.requests.per.connection and transactional.id are not set, so kafka-clients defaults apply (see producer_client_defaults).
  confidence: high
  original_line_range:
    start_line: 59
    end_line: 77
    status: exact
- id: EV-D-016
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: kafkaTemplate
  start_line: 81
  end_line: 83
  observation: A single KafkaTemplate<String, String> bean is built on the producer factory with no default topic, no producer listener, no observation setting and no transaction id prefix.
  confidence: high
  original_line_range:
    start_line: 81
    end_line: 83
    status: exact
- id: EV-D-017
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: SSL_TRUSTSTORE_LOCATION_CONFIG
  start_line: 72
  end_line: 75
  observation: Producer truststore settings are commented out (latent observation).
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 75
    status: exact
- id: EV-D-018
  file: source/src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java
  symbol: KafkaPublishService
  start_line: 12
  end_line: 20
  observation: KafkaPublishService (bean name item) publishes to meitem.kafka.producer.optiva.topic; it has no profile or property condition.
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 20
    status: exact
- id: EV-D-019
  file: source/src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java
  symbol: sendMessage
  start_line: 22
  end_line: 32
  observation: sendMessage calls kafkaTemplate.send(topic, message) with no key (null key) and no headers, returns void, and attaches whenComplete that logs failure at INFO level and success with offset; the payload is logged in both branches. The caller does not receive the send result (fire-and-forget).
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 32
    status: exact
- id: EV-D-020
  file: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java
  symbol: publishKafkaMessageForOptivaIntegration
  start_line: 30
  end_line: 37
  observation: publishKafkaMessageForOptivaIntegration is @Async and publishes only when the create response has a non-null cic and the item navigation type is INGREDIENT_MATERIAL.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 37
    status: exact
- id: EV-D-021
  file: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java
  symbol: processAndSendMessage
  start_line: 57
  end_line: 69
  observation: One JSON message {itemId, ingredientId} is built per ingredient and sent through sendMessage; any synchronous exception is caught and logged. No event identifier, operation identifier, origin region or correlation header is added.
  confidence: high
  original_line_range:
    start_line: 57
    end_line: 69
    status: exact
- id: EV-D-022
  file: source/src/main/java/com/albertsons/meitem/service/mongo/CreateItemProxy.java
  symbol: saveItemNew
  start_line: 169
  end_line: 183
  observation: saveItemNew performs item creation first (saveItemWithHierarchyGroups or saveWarehouseItemWithHierarchyGroups) and then, when the MSP_OPTIVA_INTEGRATION toggle is active, calls the @Async Optiva publish; it then calls the audit-info update and the legacy SIMS PATCH when ENABLE_AUDIT_INFO_AND_SIMS_UPDATE is active. saveItemNew carries no @Transactional annotation.
  confidence: high
  original_line_range:
    start_line: 169
    end_line: 183
    status: exact
- id: EV-D-023
  file: source/src/main/java/com/albertsons/meitem/controller/item/create/CreateItemController.java
  symbol: createItem
  start_line: 67
  end_line: 71
  observation: The create item endpoint calls saveItemNew with isDSD true and returns HTTP 201.
  confidence: high
  original_line_range:
    start_line: 67
    end_line: 71
    status: exact
- id: EV-D-024
  file: source/src/main/java/com/albertsons/meitem/controller/item/create/CreateItemController.java
  symbol: createWarehouseItem
  start_line: 75
  end_line: 79
  observation: The warehouse create item endpoint calls saveItemNew with isDSD false; both endpoints reach the Optiva publish path.
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 79
    status: exact
- id: EV-D-025
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemV3ServiceImpl.java
  symbol: createItem
  start_line: 1198
  end_line: 1241
  observation: createItem (parallel CIC path) calls the workflow progress POST before saving distributions, then saves distributions (Mongo writes and legacy CIC creation, owned by topic C), then calls updateWorkflow (PUT). The Optiva publish in EV-D-022 runs after this method returns.
  confidence: high
  original_line_range:
    start_line: 1198
    end_line: 1241
    status: exact
- id: EV-D-026
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadKafkaProducerImpl.java
  symbol: BulkItemUploadKafkaProducerImpl
  start_line: 20
  end_line: 27
  observation: BulkItemUploadKafkaProducerImpl is created only when meitem.kafka.consumer.auto.start is true (matchIfMissing false); it reads meitem.kafka.producer.bulkitemupload.topic, which is commented out in application.yml.
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 27
    status: exact
- id: EV-D-027
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadKafkaProducerImpl.java
  symbol: sendBulkItemMessage
  start_line: 39
  end_line: 64
  observation: sendBulkItemMessage keys records by itemId, logs failure at ERROR in whenComplete and returns the future. An os.walk caller scan finds no production caller of sendBulkItemMessage (only the interface declaration and tests).
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 64
    status: exact
- id: EV-D-028
  file: source/src/main/java/com/albertsons/meitem/request/createitem/KafkaBulkItemMessage.java
  symbol: KafkaBulkItemMessage
  start_line: 11
  end_line: 29
  observation: The bulk message payload carries itemId, authorizationMspToken, authToken and bulkUploadId; the class comment names topic MEITEM-Bulk-Item-Upload-{ENV}.
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 29
    status: exact
- id: EV-D-029
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: KafkaConsumerConfig
  start_line: 36
  end_line: 41
  observation: KafkaConsumerConfig is active only outside the test profile and only when meitem.kafka.consumer.auto.start is true (matchIfMissing false).
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 41
    status: exact
- id: EV-D-030
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: consumerFactory
  start_line: 98
  end_line: 137
  observation: 'Consumer factory: bootstrap from meitem.kafka.bootstrap.server with spring.kafka.bootstrap-servers fallback, String deserializers, group id from property, max.poll.records from property, enable.auto.commit false, session timeout from property, heartbeat 10000 ms, auto.offset.reset earliest, SASL settings as the producer.'
  confidence: high
  original_line_range:
    start_line: 98
    end_line: 137
    status: exact
- id: EV-D-031
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: kafkaListenerContainerFactory
  start_line: 141
  end_line: 162
  observation: Batch listener container factory with concurrency from property, AckMode.MANUAL, poll timeout from property and the DefaultErrorHandler bean.
  confidence: high
  original_line_range:
    start_line: 141
    end_line: 162
    status: exact
- id: EV-D-032
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: errorHandler
  start_line: 166
  end_line: 199
  observation: DefaultErrorHandler with FixedBackOff(interval, maxAttempts) and a recoverer that only logs (no dead-letter publishing); SocketTimeoutException is retryable and several exception types are not retryable.
  confidence: high
  original_line_range:
    start_line: 166
    end_line: 199
    status: exact
- id: EV-D-033
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: BulkItemUploadConsumerImpl
  start_line: 24
  end_line: 28
  observation: The only @KafkaListener class is created only when meitem.kafka.consumer.auto.start is true; the property is not set in effective application.yml (EV-D-008), so no listener bean is created with repository configuration.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 28
    status: exact
- id: EV-D-034
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: KafkaListener
  start_line: 50
  end_line: 59
  observation: Listener id bulk-item-upload-listener subscribes to the single topic ${meitem.kafka.producer.bulkitemupload.topic}, group id default meitem-bulk-item-upload-consumer-group, autoStartup bound to the same auto.start property, batch signature with manual Acknowledgment.
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 59
    status: exact
- id: EV-D-035
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: logBatchAcknowledgment
  start_line: 75
  end_line: 107
  observation: The batch is acknowledged when all records fail to parse, and the finally block acknowledges every batch regardless of per-item results or batch-level exceptions; batch-level exceptions are caught and logged.
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 107
    status: exact
- id: EV-D-036
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: processMessage
  start_line: 230
  end_line: 280
  observation: Each message is processed with an in-listener retry loop (maxRetryAttempts default 3, Thread.sleep retryDelayMs default 1000) before a failure result is returned; no event id or receipt check precedes processItem.
  confidence: high
  original_line_range:
    start_line: 230
    end_line: 280
    status: exact
- id: EV-D-037
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: processItem
  start_line: 106
  end_line: 156
  observation: processItem reads transient distributions from Mongo, builds the full distribution data, then calls the workflow progress POST (approve_distribution) before the create call; an empty lookup result is recorded as an item error.
  confidence: high
  original_line_range:
    start_line: 106
    end_line: 156
    status: exact
- id: EV-D-038
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callCreateItemEndpoint
  start_line: 172
  end_line: 178
  observation: processItem POSTs to this service's own /item/v4/createitem or /item/v4/warehouse/createitem over HTTP (meitem.service.baseUrl) and marks the transient item with an error when the result is not successful.
  confidence: high
  original_line_range:
    start_line: 172
    end_line: 178
    status: exact
- id: EV-D-039
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callCreateItemEndpoint
  start_line: 265
  end_line: 300
  observation: callCreateItemEndpoint uses restTemplate.exchange POST without an idempotency key header; HTTP and client errors are converted into BulkItemUploadException; success updates bulk upload counts.
  confidence: high
  original_line_range:
    start_line: 265
    end_line: 300
    status: exact
- id: EV-D-040
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callWorkflowProgress
  start_line: 379
  end_line: 410
  observation: callWorkflowProgress POSTs WorkflowProgressRequest to workflowConfig.progressPath through workflowRestTemplate; RestClientException is logged and processing continues.
  confidence: high
  original_line_range:
    start_line: 379
    end_line: 410
    status: exact
- id: EV-D-041
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: updateTransientItemOnError
  start_line: 204
  end_line: 215
  observation: On failure the transientitem document is updated with isSubmitted true and cicCreationError fields (Mongo write).
  confidence: high
  original_line_range:
    start_line: 204
    end_line: 215
    status: exact
- id: EV-D-042
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: processItemsAsync
  start_line: 21
  end_line: 47
  observation: The production bulk upload path processes items directly through BulkItemProcessingService in an @Async method; the class comment states that it bypasses Kafka.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 47
    status: exact
- id: EV-D-043
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: processItemDirect
  start_line: 147
  end_line: 186
  observation: processItemDirect builds a KafkaBulkItemMessage object in memory (not sent to Kafka) and retries processItem up to 3 times with exponential backoff for retryable failures.
  confidence: high
  original_line_range:
    start_line: 147
    end_line: 186
    status: exact
- id: EV-D-044
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadServiceImpl.java
  symbol: submitBulkItemUpload
  start_line: 30
  end_line: 37
  observation: submitBulkItemUpload copies the auth headers from the HTTP request and hands off to the async processor.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 37
    status: exact
- id: EV-D-045
  file: source/src/main/java/com/albertsons/meitem/controller/item/bulkupload/BulkItemUploadController.java
  symbol: bulkItemUpload
  start_line: 32
  end_line: 43
  observation: The bulk upload endpoint returns HTTP 202 after submitting asynchronous processing.
  confidence: high
  original_line_range:
    start_line: 32
    end_line: 43
    status: exact
- id: EV-D-046
  file: source/src/main/java/com/albertsons/meitem/listeners/AttributeListener.java
  symbol: AttributeListener
  start_line: 11
  end_line: 15
  observation: The only class in the listeners package is a Spring Data Mongo AbstractMongoEventListener (BeforeConvertEvent) that only delegates to super; it is not a Kafka listener.
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 15
    status: exact
- id: EV-D-047
  file: source/src/main/java/com/albertsons/meitem/service/email/EmailNotificationService.java
  symbol: javaMailSender
  start_line: 97
  end_line: 105
  observation: Workflow email rendering runs, but the MimeMessage construction and javaMailSender.send are commented out; notification history is still saved as success (latent observation, no SMTP send in effective code).
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 105
    status: exact
- id: EV-D-048
  file: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
  symbol: invokePartnerPodEmailService
  start_line: 211
  end_line: 225
  observation: Item-action email is sent by POST to the Partner Pod email service (baseUrl + /email) with subject and recipients as query parameters and an APIM subscription key header; a WebClient is created per call, the call blocks, and no idempotency key is sent.
  confidence: high
  original_line_range:
    start_line: 211
    end_line: 225
    status: exact
- id: EV-D-049
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: sendEmailForSingleItem
  start_line: 259
  end_line: 279
  observation: sendEmailForSingleItem is @Async and POSTs the communication event to the batch service /batch/triggersingleemail, blocking for the status; only RestClientException is caught (WebClient errors are WebClientException types).
  confidence: high
  original_line_range:
    start_line: 259
    end_line: 279
    status: exact
- id: EV-D-050
  file: source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java
  symbol: passInfoToDCAT
  start_line: 43
  end_line: 72
  observation: passInfoToDCAT sends PUT to dcatUpdateImageURL through APIM headers (Ocp-Apim-Subscription-Key, Client-ID); HttpStatusCodeException is parsed into the response; no idempotency key.
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 72
    status: exact
- id: EV-D-051
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: draft
  start_line: 103
  end_line: 124
  observation: Workflow draft POST; non-201 and RestClientException are logged only.
  confidence: high
  original_line_range:
    start_line: 103
    end_line: 124
    status: exact
- id: EV-D-052
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: addBulkLocations
  start_line: 128
  end_line: 139
  observation: Workflow bulk locations PUT; errors are logged only.
  confidence: high
  original_line_range:
    start_line: 128
    end_line: 139
    status: exact
- id: EV-D-053
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: updateItemLifecycleStatus
  start_line: 144
  end_line: 160
  observation: Workflow lifecycle status PUT runs @Async; errors are logged only.
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 160
    status: exact
- id: EV-D-054
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: progress
  start_line: 166
  end_line: 190
  observation: Workflow progress POST forwards the caller's MSP authorization header; errors are logged only and the rethrow is commented out.
  confidence: high
  original_line_range:
    start_line: 166
    end_line: 190
    status: exact
- id: EV-D-055
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: start
  start_line: 220
  end_line: 243
  observation: Workflow start POST with apiAction MDS_DRAFT; any Exception is logged only.
  confidence: high
  original_line_range:
    start_line: 220
    end_line: 243
    status: exact
- id: EV-D-056
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: resetWorkflowDistribution
  start_line: 442
  end_line: 456
  observation: Workflow distribution hierarchy reset PUT through a per-call WebClient; failures are logged and rethrown.
  confidence: high
  original_line_range:
    start_line: 442
    end_line: 456
    status: exact
- id: EV-D-057
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: updateWorkflow
  start_line: 494
  end_line: 518
  observation: Workflow distribution PUT to /workflow/distribution; errors are logged only.
  confidence: high
  original_line_range:
    start_line: 494
    end_line: 518
    status: exact
- id: EV-D-058
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: removeCsdDistribution
  start_line: 522
  end_line: 546
  observation: Workflow CSD distribution DELETE; errors are logged only.
  confidence: high
  original_line_range:
    start_line: 522
    end_line: 546
    status: exact
- id: EV-D-059
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: generateAndSaveCic
  start_line: 36
  end_line: 59
  observation: generateAndSaveCic POSTs /itemlegacy/item/{itemId}/cic to the legacy service (log text states the data is inserted into DB2); per-call WebClient, blocking, failures rethrown, no idempotency key.
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 59
    status: exact
- id: EV-D-060
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateCIC
  start_line: 65
  end_line: 87
  observation: updateCIC PUTs /itemlegacy/item/{itemId}/cic; failures rethrown.
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 87
    status: exact
- id: EV-D-061
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateCreateUserIdInSIMSBasedOnCics
  start_line: 92
  end_line: 126
  observation: SIMS audit-info PATCH /itemlegacy/audit-info/corp-item-codes; failures are converted to a returned 500 status value (not thrown).
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 126
    status: exact
- id: EV-D-062
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateEndDateForOtherItemTypes
  start_line: 131
  end_line: 152
  observation: Legacy end-date PUT /itemlegacy/item/end-date; failures rethrown.
  confidence: high
  original_line_range:
    start_line: 131
    end_line: 152
    status: exact
- id: EV-D-063
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateNutritionData
  start_line: 158
  end_line: 179
  observation: Legacy nutrition PUT /itemlegacy/nutrition/nutrition-info; failures wrapped and rethrown.
  confidence: high
  original_line_range:
    start_line: 158
    end_line: 179
    status: exact
- id: EV-D-064
  file: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java
  symbol: updateDistributionSpreadsheetInfo
  start_line: 40
  end_line: 80
  observation: meitem-api spreadsheet info PUT is subscribed without blocking (fire-and-forget); outcome only logged in doOnSuccess/doOnError.
  confidence: high
  original_line_range:
    start_line: 40
    end_line: 80
    status: exact
- id: EV-D-065
  file: source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java
  symbol: postImtRequestData
  start_line: 403
  end_line: 414
  observation: IMT onboard data is POSTed to the batch service (ONBOARD_URI) and the call blocks for the response.
  confidence: high
  original_line_range:
    start_line: 403
    end_line: 414
    status: exact
- id: EV-D-066
  file: source/src/main/java/com/albertsons/meitem/service/batch/v3Upload/impl/ItemBatchServiceV3Impl.java
  symbol: V3_UPLOAD_URI
  start_line: 61
  end_line: 71
  observation: Bulk file upload v3 is forwarded as multipart POST to the batch service; blocking, no idempotency key.
  confidence: high
  original_line_range:
    start_line: 61
    end_line: 71
    status: exact
- id: EV-D-067
  file: source/src/main/java/com/albertsons/meitem/service/batch/v4Upload/impl/ItemBatchServiceV4Impl.java
  symbol: V4_UPLOAD_URI
  start_line: 54
  end_line: 60
  observation: Bulk file upload v4 is forwarded as multipart POST to the batch service; blocking, no idempotency key.
  confidence: high
  original_line_range:
    start_line: 54
    end_line: 60
    status: exact
- id: EV-D-068
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: liquibaseUpdate
  start_line: 46
  end_line: 48
  observation: The @PostConstruct on liquibaseUpdate is commented out, so the GitHub workflow-run lookup is not invoked at startup (latent observation).
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 48
    status: exact
- id: EV-D-069
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: setRequestMethod
  start_line: 97
  end_line: 100
  observation: The GitHub integration uses GET requests with a bearer token (read-only lookup), not a workflow dispatch.
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 100
    status: exact
- id: EV-D-070
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: vendorPermissionUri
  start_line: 107
  end_line: 117
  observation: Vendor permission lookup is a GET (read-only).
  confidence: high
  original_line_range:
    start_line: 107
    end_line: 117
    status: exact
- id: EV-D-071
  file: source/src/main/java/com/albertsons/meitem/service/gdsn/impl/OneWorldSyncServiceImpl.java
  symbol: getUnEncodedWebClient
  start_line: 63
  end_line: 65
  observation: 1WorldSync GDSN product fetch is a GET (read-only).
  confidence: high
  original_line_range:
    start_line: 63
    end_line: 65
    status: exact
- id: EV-D-072
  file: source/src/main/java/com/albertsons/meitem/service/itemcreate/impl/IngredientsItemCreate.java
  symbol: generateAndSaveCic
  start_line: 144
  end_line: 144
  observation: 'Representative legacy CIC creation call site inside the ingredient item create flow (3 production call sites by os.walk scan: ExpenseItemCreate, IngredientsItemCreate, ResaleOtherItemCreate).'
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 144
    status: exact
- id: EV-D-073
  file: source/src/main/resources/application.yml
  symbol: singlemailurl
  start_line: 141
  end_line: 144
  observation: meitem.batch.baseurl (MEITEM_BATCH_BASEURL) and singlemailurl /batch/triggersingleemail configure the batch email trigger.
  confidence: high
  original_line_range:
    start_line: 141
    end_line: 144
    status: exact
- id: EV-D-074
  file: source/src/main/resources/application.yml
  symbol: progressPath
  start_line: 215
  end_line: 228
  observation: Workflow service base URL (WORKFLOW_SERVICE_URL) and mutation paths (draft, start, lifecycle, progress, hierarchy reset, bulk locations) are configured.
  confidence: high
  original_line_range:
    start_line: 215
    end_line: 228
    status: exact
- id: EV-D-075
  file: source/src/main/resources/application.yml
  symbol: emailServicePath
  start_line: 229
  end_line: 232
  observation: Partner Pod base URL (PARTNER_POD_URL), emailServicePath /email and subscription key placeholder.
  confidence: high
  original_line_range:
    start_line: 229
    end_line: 232
    status: exact
- id: EV-D-076
  file: source/src/main/resources/application.yml
  symbol: dcatUpdateImageURL
  start_line: 311
  end_line: 311
  observation: DCAT image update URL resolves from DCAT_UPDATE_IMAGE_URL.
  confidence: high
  original_line_range:
    start_line: 311
    end_line: 311
    status: exact
- id: EV-D-077
  file: source/src/test/java/com/albertsons/meitem/configuration/TestKafkaConfig.java
  symbol: TestKafkaConfig
  start_line: 12
  end_line: 27
  observation: TestKafkaConfig builds an embedded-broker producer, but an os.walk scan finds no test that imports it or declares @EmbeddedKafka.
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 27
    status: exact
- id: EV-D-078
  file: source/src/test/java/com/albertsons/meitem/service/kafka/KafkaPublishServiceTest.java
  symbol: testSendMessage_KafkaTemplateReturnsFailure
  start_line: 53
  end_line: 61
  observation: KafkaPublishService tests mock KafkaTemplate; the failure-path test has no assertion.
  confidence: high
  original_line_range:
    start_line: 53
    end_line: 61
    status: exact
- id: EV-D-079
  file: source/src/test/java/com/albertsons/meitem/service/bulkitemupload/BulkItemUploadProducerConsumerIntegrationTest.java
  symbol: BulkItemUploadProducerConsumerIntegrationTest
  start_line: 35
  end_line: 43
  observation: The bulk producer-consumer integration test uses a Mockito-mocked KafkaTemplate and captured messages; no broker is involved.
  confidence: high
  original_line_range:
    start_line: 35
    end_line: 43
    status: exact
- id: EV-D-080
  file: source/build.gradle
  symbol: KafkaPublishService.class
  start_line: 140
  end_line: 140
  observation: KafkaPublishService is excluded from JaCoCo coverage class directories (a matching Sonar exclusion for KafkaPublishService.java also exists in build.gradle).
  confidence: high
  original_line_range:
    start_line: 140
    end_line: 140
    status: exact
```

### Evidence Register: Topic E (HTTP and Tests)

```yaml
evidence_E:
- id: EV-E-001
  file: source/src/main/resources/application.yml
  symbol: context-path
  start_line: 1
  end_line: 9
  observation: 'Server block: port 8080, max-http-request-header-size 32KB, servlet context-path /item, response compression enabled for application/json above 4096 bytes. No server.tomcat.* thread, connection,
    or accept-count keys are present in this file.'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 9
    status: exact
- id: EV-E-002
  file: source/src/main/resources/application.yml
  symbol: max-request-size
  start_line: 103
  end_line: 105
  observation: 'Global multipart limits: max-file-size ${GLOBAL_MAX_FILE_SIZE:100MB} and max-request-size ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB} (5000MB default request size).'
  confidence: high
  original_line_range:
    start_line: 103
    end_line: 105
    status: exact
- id: EV-E-003
  file: source/src/main/resources/application.yml
  symbol: graphiql
  start_line: 110
  end_line: 112
  observation: spring.graphql.graphiql.enabled is true in the base application.yml (no profile-specific override file exists under src/main/resources).
  confidence: high
  original_line_range:
    start_line: 110
    end_line: 112
    status: exact
- id: EV-E-004
  file: source/src/main/resources/application.yml
  symbol: api-docs
  start_line: 132
  end_line: 136
  observation: springdoc api-docs enabled at /v3/api-docs.
  confidence: high
  original_line_range:
    start_line: 132
    end_line: 136
    status: exact
- id: EV-E-005
  file: source/src/main/resources/application.yml
  symbol: validation-exclude
  start_line: 210
  end_line: 214
  observation: Inbound token header name (meitem.token.header), validation-exclude URL list, and forbidden URL list are all supplied by environment variables; FORBIDDEN_URLS defaults to empty.
  confidence: high
  original_line_range:
    start_line: 210
    end_line: 214
    status: exact
- id: EV-E-006
  file: source/src/main/resources/application.yml
  symbol: console
  start_line: 268
  end_line: 281
  observation: 'Togglz console enabled at /togglz-console with secured: false, use-management-port: false, validate-c-s-r-f-token: false; togglz actuator endpoint enabled.'
  confidence: high
  original_line_range:
    start_line: 268
    end_line: 281
    status: exact
- id: EV-E-007
  file: source/src/main/resources/application.yml
  symbol: max-file-size
  start_line: 397
  end_line: 400
  observation: Application-level image upload limits sellingattributes.files.max-file-size 5MB default and max-request-size 50MB default.
  confidence: high
  original_line_range:
    start_line: 397
    end_line: 400
    status: exact
- id: EV-E-008
  file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java
  symbol: JwtTokenFilter
  start_line: 42
  end_line: 66
  observation: JwtTokenFilter is a servlet Filter at Ordered.HIGHEST_PRECEDENCE; constructor binds meitem.token.header, meitem.token.validation-exclude, meitem.forbidden.urls, and item.header.authToken.
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 66
    status: exact
- id: EV-E-009
  file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java
  symbol: doFilter
  start_line: 74
  end_line: 88
  observation: doFilter returns 403 for URIs in the forbidden list, answers OPTIONS with 200, otherwise extracts auth role and vendor claims from the token (DynamicJwtTokenValidator) for non-excluded URIs,
    then continues the chain.
  confidence: high
  original_line_range:
    start_line: 74
    end_line: 88
    status: exact
- id: EV-E-010
  file: source/src/main/java/com/albertsons/meitem/interceptor/DynamicJwtTokenValidator.java
  symbol: JWKSet.load
  start_line: 24
  end_line: 50
  observation: validateJwt derives the JWKS URL from the token issuer claim and calls JWKSet.load(URL) on every validation; no cache, connect timeout, or read timeout is set in this code. Any exception
    is rethrown as VendorDetailsNotFoundInRequestException.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 50
    status: exact
- id: EV-E-011
  file: source/src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java
  symbol: MaliciousContentFilter
  start_line: 29
  end_line: 79
  observation: MaliciousContentFilter (HIGHEST_PRECEDENCE servlet Filter) reads the full request body into a String for POST/PUT requests that are not multipart, logs it, and rejects XSS/SQL-pattern matches
    with 400; GET requests pass through a RequestWrapper.
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 79
    status: exact
- id: EV-E-012
  file: source/src/main/java/com/albertsons/meitem/configuration/InterceptorConfig.java
  symbol: addInterceptors
  start_line: 9
  end_line: 18
  observation: InterceptorConfig registers LoggingInterceptor for all MVC handler paths.
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 18
    status: exact
- id: EV-E-013
  file: source/src/main/java/com/albertsons/meitem/configuration/OAuth2SecurityConfig.java
  symbol: SecurityFilterChain
  start_line: 17
  end_line: 46
  observation: Spring Security filter chain is active only when security.enabled=true (application.yml default ${SECURITY_ENABLED:false}) and not in profile test; it permits /** and requires authentication
    only for /togglz-console/**, with oauth2Login and JwtTogglzTokenFilter.
  confidence: high
  original_line_range:
    start_line: 17
    end_line: 46
    status: exact
- id: EV-E-014
  file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java
  symbol: getIdToken
  start_line: 138
  end_line: 153
  observation: Togglz console login exchanges the authorization code at azure.token.uri through the injected primary WebClient bean; errors are completed silently (onErrorComplete) and blockFirst() has
    no Duration argument.
  confidence: high
  original_line_range:
    start_line: 138
    end_line: 153
    status: exact
- id: EV-E-015
  file: source/src/main/java/com/albertsons/meitem/exception/GlobalExceptionHandler.java
  symbol: GlobalExceptionHandler
  start_line: 27
  end_line: 43
  observation: '@ControllerAdvice GlobalExceptionHandler maps HttpMessageNotReadableException to 400 and InvalidIdException to 400.'
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 43
    status: exact
- id: EV-E-016
  file: source/src/main/java/com/albertsons/meitem/exception/GlobalExceptionHandler.java
  symbol: handleException
  start_line: 113
  end_line: 123
  observation: Catch-all @ExceptionHandler(Exception.class) returns 500 for every exception without a more specific handler (only the OEG NoRecordFoundException class name is mapped to 404). Framework exceptions
    such as HttpRequestMethodNotSupportedException, MissingServletRequestParameterException, and HttpMediaTypeNotSupportedException have no specific handler in this class, so they resolve to this method.
  confidence: high
  original_line_range:
    start_line: 113
    end_line: 123
    status: exact
- id: EV-E-017
  file: source/src/main/java/com/albertsons/meitem/exception/GlobalExceptionHandler.java
  symbol: handleNullPointerException
  start_line: 349
  end_line: 375
  observation: IndexOutOfBoundsException, NullPointerException, IncorrectResultSizeDataAccessException, and IllegalArgumentException are all mapped to 400 BAD_REQUEST.
  confidence: high
  original_line_range:
    start_line: 349
    end_line: 375
    status: exact
- id: EV-E-018
  file: source/src/main/java/com/albertsons/meitem/exception/GlobalExceptionHandler.java
  symbol: handleNoLikeCicDataNotFoundException
  start_line: 331
  end_line: 334
  observation: NoLikeCicDataNotFoundException is mapped to HTTP 200 OK with an ApplicationError body.
  confidence: high
  original_line_range:
    start_line: 331
    end_line: 334
    status: exact
- id: EV-E-019
  file: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java
  symbol: EXCEPTION_STATUS_MAP
  start_line: 195
  end_line: 218
  observation: Audit-log aspect keeps its own exception-to-status map; unmapped exception classes default to INTERNAL_SERVER_ERROR for audit records.
  confidence: high
  original_line_range:
    start_line: 195
    end_line: 218
    status: exact
- id: EV-E-020
  file: source/src/main/java/com/albertsons/meitem/exception/GraphQLExceptionHandler.java
  symbol: DataFetcherExceptionResolverAdapter
  start_line: 7
  end_line: 11
  observation: GraphQL errors are resolved by a DataFetcherExceptionResolverAdapter subclass (GraphQLExceptionHandler).
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 11
    status: exact
- id: EV-E-021
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemController.java
  symbol: ItemController
  start_line: 91
  end_line: 99
  observation: ItemController (class-level path "/") carries 26 mapping annotations (6 GET, 17 POST, 2 PUT, 1 DELETE) declared directly on the class.
  confidence: high
  original_line_range:
    start_line: 91
    end_line: 99
    status: exact
- id: EV-E-022
  file: source/src/main/java/com/albertsons/meitem/controller/item/masterdata/MasterDataController.java
  symbol: MasterDataController
  start_line: 66
  end_line: 75
  observation: MasterDataController under class-level path /orgmas carries 40 mapping annotations (35 GET, 4 POST, 1 DELETE).
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 75
    status: exact
- id: EV-E-023
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemImageController.java
  symbol: uploadItemImage
  start_line: 82
  end_line: 107
  observation: ItemImageController (/image) accepts List<MultipartFile> uploads and single-file validation; request and file sizes are checked in controller helpers.
  confidence: high
  original_line_range:
    start_line: 82
    end_line: 107
    status: exact
- id: EV-E-024
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemImageController.java
  symbol: validateFileSizeAndRequestSize
  start_line: 216
  end_line: 231
  observation: Controller-level file size checks for image uploads (validateFileSize and validateFileSizeAndRequestSize).
  confidence: high
  original_line_range:
    start_line: 216
    end_line: 231
    status: exact
- id: EV-E-025
  file: source/src/main/java/com/albertsons/meitem/document/item/bulkupload/BulkItemUploadAPIDocument.java
  symbol: bulkItemUpload
  start_line: 24
  end_line: 30
  observation: POST /v1/bulk-item-upload/{bulkUploadId} is documented as 202 Accepted (items submitted for CIC creation via Kafka).
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 30
    status: exact
- id: EV-E-026
  file: source/src/main/java/com/albertsons/meitem/controller/item/bulkupload/BulkItemUploadController.java
  symbol: bulkItemUpload
  start_line: 32
  end_line: 43
  observation: Bulk item upload v1 is accepted inline and returns HTTP 202 after bulkItemUploadService.submitBulkItemUpload (Kafka-backed async processing owned by topic D).
  confidence: high
  original_line_range:
    start_line: 32
    end_line: 43
    status: exact
- id: EV-E-027
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Upload/BulkUploadV3Controller.java
  symbol: bulkUploadV3
  start_line: 11
  end_line: 23
  observation: Bulk upload v3 controller returns a BulkItemResponse synchronously from fileLevelValidationV3, which forwards the multipart file to the batch service in the same request thread (see EV-E-061).
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 23
    status: exact
- id: EV-E-028
  file: source/src/main/java/com/albertsons/meitem/controller/item/v4Upload/BulkUploadV4Controller.java
  symbol: bulkUploadV4
  start_line: 11
  end_line: 23
  observation: Bulk upload v4 controller returns a BulkItemResponse synchronously (multipart forward to batch service, EV-E-062).
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 23
    status: exact
- id: EV-E-029
  file: source/src/main/java/com/albertsons/meitem/document/DigitalAssetsAPIDocument.java
  symbol: uploadDigitalAssets
  start_line: 34
  end_line: 41
  observation: 'Digital assets upload: POST /digitalAssests/{itemId} consumes multipart/form-data with a required file part (blob write owned by topic F).'
  confidence: high
  original_line_range:
    start_line: 34
    end_line: 41
    status: exact
- id: EV-E-030
  file: source/src/main/java/com/albertsons/meitem/controller/item/DistributionSpreadsheetController.java
  symbol: StreamingResponseBody
  start_line: 45
  end_line: 45
  observation: DistributionSpreadsheetController returns a StreamingResponseBody for file download (one of two controllers with streaming responses; the other is IngredientAttributesFilesController).
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 45
    status: exact
- id: EV-E-031
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Detail/ItemDetailV3GraphQLController.java
  symbol: QueryMapping
  start_line: 12
  end_line: 22
  observation: 'Only GraphQL handler: ItemDetailV3GraphQLController with one @QueryMapping.'
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 22
    status: exact
- id: EV-E-032
  file: source/src/main/resources/graphql/schema.graphqls
  symbol: itemDetailV3GraphQL
  start_line: 311
  end_line: 313
  observation: GraphQL schema declares one Query field (itemDetailV3GraphQL) and no Mutation or Subscription types.
  confidence: high
  original_line_range:
    start_line: 311
    end_line: 313
    status: exact
- id: EV-E-033
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/DistributionController.java
  symbol: dsdDistributionBulkUpload
  start_line: 187
  end_line: 193
  observation: DSD distribution bulk upload accepts a multipart Excel file and returns 201 after fileValidation.dsdDistributionBulkUpload (workbook parse plus blob upload, EV-E-034) in the request thread.
  confidence: high
  original_line_range:
    start_line: 187
    end_line: 193
    status: exact
- id: EV-E-034
  file: source/src/main/java/com/albertsons/meitem/validation/FileValidation.java
  symbol: blobClient.upload
  start_line: 160
  end_line: 162
  observation: DSD bulk upload writes the uploaded file to Azure Blob storage inline (blobClient.upload of the request input stream); blob client ownership is topic F.
  confidence: high
  original_line_range:
    start_line: 160
    end_line: 162
    status: exact
- id: EV-E-035
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemImageController.java
  symbol: imageUrlsToDCAT
  start_line: 201
  end_line: 202
  observation: 'Inbound entry for the APIM-fronted DCAT call: ItemImageController.imageUrlsToDCAT returns 200 with the DCAT update result from itemImageService.imageUrlsToDCAT (synchronous in the request
    thread).'
  confidence: high
  original_line_range:
    start_line: 201
    end_line: 202
    status: exact
- id: EV-E-040
  file: source/src/main/java/com/albertsons/meitem/configuration/WebClientConfig.java
  symbol: getWebClient
  start_line: 14
  end_line: 43
  observation: 'Two WebClient beans: @Primary getWebClient (baseUrl 1ws.gdsn.baseUrl, maxInMemorySize webclient.max-in-memory-size) and emailSenderWebClient (baseUrl meitem.batch.serviceToServiceBaseUrl).
    Neither sets a ClientHttpConnector, ConnectionProvider, connect timeout, or response timeout.'
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 43
    status: exact
- id: EV-E-041
  file: source/src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java
  symbol: workflowRestTemplate
  start_line: 11
  end_line: 27
  observation: 'RestTemplate beans: "restTemplate" = new RestTemplate() and "workflowRestTemplate" = new RestTemplateBuilder() with default headers and DefaultUriBuilderFactory(meitem.workflow.baseUrl).
    No request factory, connect timeout, or read timeout is configured.'
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 27
    status: exact
- id: EV-E-042
  file: source/src/main/resources/application.yml
  symbol: WORKFLOW_SERVICE_URL
  start_line: 215
  end_line: 228
  observation: meitem.workflow.baseUrl = ${WORKFLOW_SERVICE_URL} plus 12 relative paths (todo, draft, start, item, nextItem, lifecycle, maintain progress, progress, eligibleForActions, distribution hierarchy,
    status, bulk locations).
  confidence: high
  original_line_range:
    start_line: 215
    end_line: 228
    status: exact
- id: EV-E-043
  file: source/src/main/resources/application.yml
  symbol: legacyServiceToServiceBaseUrl
  start_line: 139
  end_line: 162
  observation: 'Service-to-service base URLs: meitem.service.baseUrl (self), meitem.batch.baseurl, meitem.batch.serviceToServiceBaseUrl, meitem.legacy.legacyServiceToServiceBaseUrl, meitem.api.baseUrl,
    meitem.enrichmentgateway.baseurl/latesturl, meitem.imt.baseurl; buffer sizes come from ${WEBCLIENT_BUFFERSIZE}.'
  confidence: high
  original_line_range:
    start_line: 139
    end_line: 162
    status: exact
- id: EV-E-044
  file: source/src/main/resources/application.yml
  symbol: subscriptionKey
  start_line: 229
  end_line: 232
  observation: 'Partner pod email service: baseUrl ${PARTNER_POD_URL}, emailServicePath /email, subscriptionKey ${PARTNER_POD_SUBSCRIPTION_KEY} (value supplied by environment).'
  confidence: high
  original_line_range:
    start_line: 229
    end_line: 232
    status: exact
- id: EV-E-045
  file: source/src/main/resources/application.yml
  symbol: max-in-memory-size
  start_line: 239
  end_line: 248
  observation: webclient.max-in-memory-size from ${WEBCLIENT_MAX_IN_MEMORY_SIZE}; 1WS GDSN base URL ${GDSN_BASEURL} with appId/appSecret from environment.
  confidence: high
  original_line_range:
    start_line: 239
    end_line: 248
    status: exact
- id: EV-E-046
  file: source/src/main/resources/application.yml
  symbol: MEVEND_API_URL
  start_line: 261
  end_line: 266
  observation: vendor.environment ${VENDOR_API}, vendor.baseUrl ${MEVEND_API_URL}, vendor.x-api-version default 1, vendor.maxRecords from environment.
  confidence: high
  original_line_range:
    start_line: 261
    end_line: 266
    status: exact
- id: EV-E-047
  file: source/src/main/resources/application.yml
  symbol: Ocp-Apim-Subscription-Key
  start_line: 310
  end_line: 322
  observation: 'DCAT and APIM keys: getBPNFromDCATURL ${DCAT_BPN_URL}, dcatUpdateImageURL ${DCAT_UPDATE_IMAGE_URL}, getBPNFromAPIMURL ${GETBPNFROMAPIMURL}, apim.url/clientId/clientSecret/grantType, apimApiHeader
    Ocp-Apim-Subscription-Key ${OCP_APIM_SUBSCRIPTION_KEY} and Client-ID ${CLIENT_ID}. All values are environment placeholders.'
  confidence: high
  original_line_range:
    start_line: 310
    end_line: 322
    status: exact
- id: EV-E-048
  file: source/src/main/resources/application.yml
  symbol: permissionUri
  start_line: 327
  end_line: 330
  observation: vendorApi.baseUrl ${MEVENDAPI_URL}, permissionUri (default empty), permissionVersion.
  confidence: high
  original_line_range:
    start_line: 327
    end_line: 330
    status: exact
- id: EV-E-049
  file: source/src/main/resources/application.yml
  symbol: gitHubWorkflowUrl
  start_line: 357
  end_line: 359
  observation: GitHub workflow/jobs URLs and token keys (defaults empty) used only by LiquibaseService.
  confidence: high
  original_line_range:
    start_line: 357
    end_line: 359
    status: exact
- id: EV-E-050
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: workflowRestTemplate
  start_line: 84
  end_line: 92
  observation: WorkflowServiceClient uses the qualified workflowRestTemplate bean for its RestTemplate calls.
  confidence: high
  original_line_range:
    start_line: 84
    end_line: 92
    status: exact
- id: EV-E-051
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: draft
  start_line: 103
  end_line: 126
  observation: 'Workflow draft POST: non-201 status and RestClientException are logged and not propagated to the caller.'
  confidence: high
  original_line_range:
    start_line: 103
    end_line: 126
    status: exact
- id: EV-E-052
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: updateItemLifecycleStatus
  start_line: 144
  end_line: 164
  observation: updateItemLifecycleStatus is @Async; lifecycle PUT failures (RestClientException) are logged only.
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 164
    status: exact
- id: EV-E-053
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: eligibleActions
  start_line: 196
  end_line: 216
  observation: eligibleActions performs a blocking RestTemplate POST to baseUrl + eligibleForActions path and wraps the result in Mono.just; RestClientException is rethrown.
  confidence: high
  original_line_range:
    start_line: 196
    end_line: 216
    status: exact
- id: EV-E-054
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: getNextItem
  start_line: 421
  end_line: 434
  observation: getNextItem builds a new WebClient per call (WebClient.builder().build()), swallows every error with onErrorResume(e -> Mono.empty()), and calls block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 421
    end_line: 434
    status: exact
- id: EV-E-055
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: resetWorkflowDistribution
  start_line: 442
  end_line: 459
  observation: resetWorkflowDistribution builds a per-call WebClient for the workflow base URL, PUTs, and calls block() without a Duration; exceptions are rethrown.
  confidence: high
  original_line_range:
    start_line: 442
    end_line: 459
    status: exact
- id: EV-E-056
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: generateAndSaveCic
  start_line: 35
  end_line: 62
  observation: 'generateAndSaveCic: per-call WebClient.builder() for meitem.legacy base URL, POST /itemlegacy/item/{itemId}/cic, onStatus(isError) maps body to RuntimeException, block() without Duration,
    exception rethrown.'
  confidence: high
  original_line_range:
    start_line: 35
    end_line: 62
    status: exact
- id: EV-E-057
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateCreateUserIdInSIMSBasedOnCics
  start_line: 92
  end_line: 126
  observation: 'updateCreateUserIdInSIMSBasedOnCics: PATCH /itemlegacy/audit-info/corp-item-codes; any exception is caught and returned as HttpStatus.INTERNAL_SERVER_ERROR.'
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 126
    status: exact
- id: EV-E-058
  file: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java
  symbol: updateDistributionSpreadsheetInfo
  start_line: 39
  end_line: 80
  observation: updateDistributionSpreadsheetInfo issues a PUT to meitem.api base URL /distributionspreadsheet/spreadsheetinfo with subscribe() (fire-and-forget, result not awaited by the caller); errors
    are only logged in doOnError.
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 80
    status: exact
- id: EV-E-059
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: getVendorEmails
  start_line: 59
  end_line: 89
  observation: VendorServiceClient is constructed with the @Primary WebClient bean and calls absolute vendor URLs on it; getVendorEmails returns Set.of() on any exception.
  confidence: high
  original_line_range:
    start_line: 59
    end_line: 89
    status: exact
- id: EV-E-060
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: getVendorDetails
  start_line: 126
  end_line: 143
  observation: getVendorDetails maps 404 (WebClientResponseException.NotFound) to an empty list via onErrorResume and calls block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 126
    end_line: 143
    status: exact
- id: EV-E-061
  file: source/src/main/java/com/albertsons/meitem/service/batch/v3Upload/impl/ItemBatchServiceV3Impl.java
  symbol: getBulkItemV3UploadResponse
  start_line: 39
  end_line: 71
  observation: Bulk upload v3 forwards the multipart file to meitem.batch.baseurl (V3_UPLOAD_URI) with a per-call WebClient whose maxInMemorySize = meitem.batch.buffersize (${WEBCLIENT_BUFFERSIZE}); block()
    without a Duration.
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 71
    status: exact
- id: EV-E-062
  file: source/src/main/java/com/albertsons/meitem/service/batch/v4Upload/impl/ItemBatchServiceV4Impl.java
  symbol: getBulkItemV4UploadResponse
  start_line: 35
  end_line: 60
  observation: Bulk upload v4 forwards the multipart file to the batch service with a per-call WebClient (maxInMemorySize = meitem.batch.buffersize); block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 35
    end_line: 60
    status: exact
- id: EV-E-063
  file: source/src/main/java/com/albertsons/meitem/service/eg/impl/LoadGtinInfoServiceImpl.java
  symbol: triggerOneTimeLoadAPI
  start_line: 36
  end_line: 54
  observation: triggerOneTimeLoadAPI (admin only) POSTs to batch LOAD_GTIN_PATH; any non-200 status throws RuntimeException; block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 54
    status: exact
- id: EV-E-064
  file: source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java
  symbol: postImtRequestData
  start_line: 403
  end_line: 414
  observation: postImtRequestData POSTs IMT onboarding data to meitem.batch.baseurl (ONBOARD_URI) with a per-call WebClient; block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 403
    end_line: 414
    status: exact
- id: EV-E-065
  file: source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java
  symbol: fetchAndSaveSmicDetails
  start_line: 727
  end_line: 743
  observation: fetchAndSaveSmicDetails GETs IMT desk users from meitem.imt.baseurl; exceptions are logged and processing continues with a null list.
  confidence: high
  original_line_range:
    start_line: 727
    end_line: 743
    status: exact
- id: EV-E-066
  file: source/src/main/java/com/albertsons/meitem/utils/NationalItemUtility.java
  symbol: fetchDataFromImt
  start_line: 92
  end_line: 115
  observation: fetchDataFromImt builds a WebClient for meitem.imt.baseurl when none is injected; exceptions are logged and null is returned.
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 115
    status: exact
- id: EV-E-067
  file: source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java
  symbol: fetchExternalApiData
  start_line: 957
  end_line: 967
  observation: 'Enrichment Gateway GET: assigns a new WebClient.builder().build() to the webClient field on every call and calls block() without a Duration.'
  confidence: high
  original_line_range:
    start_line: 957
    end_line: 967
    status: exact
- id: EV-E-068
  file: source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java
  symbol: meitem.enrichmentgateway.baseurl
  start_line: 152
  end_line: 155
  observation: Enrichment Gateway base and latest URLs are injected from meitem.enrichmentgateway.*.
  confidence: high
  original_line_range:
    start_line: 152
    end_line: 155
    status: exact
- id: EV-E-069
  file: source/src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java
  symbol: onErrorReturn
  start_line: 435
  end_line: 448
  observation: DeleteModifyGtin EG existence check maps any error (including timeouts or 5xx) to false via onErrorReturn(false).
  confidence: high
  original_line_range:
    start_line: 435
    end_line: 448
    status: exact
- id: EV-E-070
  file: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
  symbol: invokePartnerPodEmailService
  start_line: 211
  end_line: 225
  observation: 'Partner pod email: WebClient.create(partnerpod baseUrl) per call, POST with Authorization pass-through and a "subscriptionKey" header from meitem.partnerpod.subscriptionKey; block() without
    a Duration.'
  confidence: high
  original_line_range:
    start_line: 211
    end_line: 225
    status: exact
- id: EV-E-071
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: sendEmailForSingleItem
  start_line: 259
  end_line: 281
  observation: sendEmailForSingleItem (@Async) POSTs to the batch single-mail URL via emailSenderWebClient and blocks; the catch clause handles only RestClientException.
  confidence: high
  original_line_range:
    start_line: 259
    end_line: 281
    status: exact
- id: EV-E-072
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: emailSenderWebClient
  start_line: 117
  end_line: 119
  observation: ItemEventServiceImpl injects the emailSenderWebClient bean.
  confidence: high
  original_line_range:
    start_line: 117
    end_line: 119
    status: exact
- id: EV-E-073
  file: source/src/main/java/com/albertsons/meitem/service/gdsn/impl/OneWorldSyncServiceImpl.java
  symbol: fetchProduct
  start_line: 59
  end_line: 71
  observation: 1WS GDSN fetch uses the @Primary WebClient (mutated with a non-encoding URI factory) and maps any exception to GdsnAPIException; block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 59
    end_line: 71
    status: exact
- id: EV-E-074
  file: source/src/main/java/com/albertsons/meitem/utils/GdsnUtil.java
  symbol: getUnEncodedWebClient
  start_line: 98
  end_line: 102
  observation: getUnEncodedWebClient mutates the injected WebClient with DefaultUriBuilderFactory EncodingMode.NONE (inherits the shared connector).
  confidence: high
  original_line_range:
    start_line: 98
    end_line: 102
    status: exact
- id: EV-E-075
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java
  symbol: getVendorName
  start_line: 1244
  end_line: 1254
  observation: getVendorName creates a new WebClient per call and converts every error to empty (onErrorResume(e -> Mono.empty())) before block().
  confidence: high
  original_line_range:
    start_line: 1244
    end_line: 1254
    status: exact
- id: EV-E-076
  file: source/src/main/java/com/albertsons/meitem/utils/VendorUtil.java
  symbol: getVendorName
  start_line: 65
  end_line: 82
  observation: VendorUtil.getVendorName repeats the per-call WebClient plus onErrorResume(e -> Mono.empty()) pattern.
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 82
    status: exact
- id: EV-E-077
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemMongoServiceImpl.java
  symbol: getVendorDetails
  start_line: 1683
  end_line: 1700
  observation: Vendor search POST maps 404 to empty Flux, other WebClientResponseException to error, and wraps any exception in VendorAPIException; collectList().block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 1683
    end_line: 1700
    status: exact
- id: EV-E-078
  file: source/src/main/java/com/albertsons/meitem/service/distribution/AbstractDistributionService.java
  symbol: isGLNExistForVendor
  start_line: 452
  end_line: 463
  observation: GLN lookup POSTs vendor-api/vendor/search through the injected WebClient with block() and no Duration.
  confidence: high
  original_line_range:
    start_line: 452
    end_line: 463
    status: exact
- id: EV-E-079
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: workflowRestTemplate
  start_line: 61
  end_line: 65
  observation: BulkItemProcessingServiceImpl declares @Qualifier on final fields with Lombok @RequiredArgsConstructor; no lombok.config exists in the repository (os.walk), so constructor injection resolves
    the two RestTemplate beans by parameter name.
  confidence: medium
  original_line_range:
    start_line: 61
    end_line: 65
    status: exact
- id: EV-E-080
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callCreateItemEndpoint
  start_line: 265
  end_line: 318
  observation: Kafka-driven bulk processing calls this same service over HTTP (meitem.service.baseUrl + /item/v4/createitem or /item/v4/warehouse/createitem) with the default "restTemplate" bean; HttpStatusCodeException
    and RestClientException are wrapped in BulkItemUploadException.
  confidence: high
  original_line_range:
    start_line: 265
    end_line: 318
    status: exact
- id: EV-E-081
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callWorkflowProgress
  start_line: 379
  end_line: 412
  observation: callWorkflowProgress POSTs the workflow progress path with workflowRestTemplate; RestClientException is logged and item processing continues.
  confidence: high
  original_line_range:
    start_line: 379
    end_line: 412
    status: exact
- id: EV-E-082
  file: source/src/main/java/com/albertsons/meitem/configuration/APIMConfig.java
  symbol: APIMConfig
  start_line: 12
  end_line: 19
  observation: 'APIMConfig binds two root-level maps from configuration: apim (token endpoint url, clientId, clientSecret, grantType) and apimApiHeader (Ocp-Apim-Subscription-Key, Client-ID).'
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 19
    status: exact
- id: EV-E-083
  file: source/src/main/java/com/albertsons/meitem/utils/APIMUtil.java
  symbol: getAPIMToken
  start_line: 30
  end_line: 58
  observation: getAPIMToken POSTs a form (client_id, client_secret, grant_type from the apim map) to apim.url with the default "restTemplate" bean on every call; no token cache; any exception is logged
    and an empty token string is returned.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 58
    status: exact
- id: EV-E-084
  file: source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java
  symbol: passInfoToDCAT
  start_line: 43
  end_line: 72
  observation: passInfoToDCAT PUTs image URLs to dcatUpdateImageURL with the default "restTemplate" bean; only HttpStatusCodeException is caught (ResourceAccessException and other RestClientException types
    propagate).
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 72
    status: exact
- id: EV-E-085
  file: source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java
  symbol: Ocp-Apim-Subscription-Key
  start_line: 97
  end_line: 106
  observation: 'DCAT update headers: Authorization Bearer <APIM token>, Ocp-Apim-Subscription-Key and Client-ID from apimApiHeader, vendor media type application/vnd.safeway.config.master.product.v1+json.
    This is the only repository call site that sets the APIM subscription-key header.'
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 106
    status: exact
- id: EV-E-086
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: imageUrlsToDCAT
  start_line: 1059
  end_line: 1077
  observation: imageUrlsToDCAT (toggle-gated) obtains a new APIM token and calls passInfoToDCAT in the same request; the DCAT outcome is stored as egress info (SUCCESSFUL/FAILURE).
  confidence: high
  original_line_range:
    start_line: 1059
    end_line: 1077
    status: exact
- id: EV-E-087
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageMetaDataServiceImpl.java
  symbol: getBPNFromAPIMURL
  start_line: 60
  end_line: 68
  observation: 'ItemImageMetaDataServiceImpl injects the default restTemplate as imageRestTemplate; getBPNFromAPIMURL is bound from configuration but has no reader in production code (2 occurrences: annotation
    and field).'
  confidence: high
  original_line_range:
    start_line: 60
    end_line: 68
    status: exact
- id: EV-E-088
  file: source/src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java
  symbol: getBPNFromDCAT
  start_line: 44
  end_line: 68
  observation: getBPNFromDCAT POSTs to getBPNFromDCATURL (${DCAT_BPN_URL}) without APIM subscription-key or bearer headers; catches HttpStatusCodeException and URISyntaxException only and returns null bpn
    on those.
  confidence: high
  original_line_range:
    start_line: 44
    end_line: 68
    status: exact
- id: EV-E-089
  file: source/src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java
  symbol: validateImageTemplateUrlCommon
  start_line: 164
  end_line: 179
  observation: Image URL validation uses java.net.HttpURLConnection HEAD with no setConnectTimeout/setReadTimeout calls.
  confidence: high
  original_line_range:
    start_line: 164
    end_line: 179
    status: exact
- id: EV-E-090
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: liquibaseUpdate
  start_line: 46
  end_line: 48
  observation: LiquibaseService (Profile !test) has its @PostConstruct commented out, so the GitHub HttpURLConnection calls in getDeploymentList are not reached at startup by repository evidence.
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 48
    status: exact
- id: EV-E-091
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: openConnection
  start_line: 89
  end_line: 101
  observation: getDeploymentList opens HttpURLConnection to gitHubWorkflowUrl with a bearer token and no timeouts.
  confidence: high
  original_line_range:
    start_line: 89
    end_line: 101
    status: exact
- id: EV-E-092
  file: source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java
  symbol: Retryable
  start_line: 350
  end_line: 350
  observation: The only declarative retries in production code are 9 @Retryable annotations on Mongo exception types (MongoCommandException, UncategorizedMongoDbException) using saveDraft.retry.*; none
    target HTTP client exceptions.
  confidence: high
  original_line_range:
    start_line: 350
    end_line: 350
    status: exact
- id: EV-E-093
  file: source/build.gradle
  symbol: spring-boot-starter-webflux
  start_line: 47
  end_line: 66
  observation: Build declares spring-retry 1.3.1, spring-boot-starter-webflux, and spring-webflux 6.1.14 explicitly; no resilience4j, Hystrix, Feign, OkHttp (main), or Apache HttpClient client dependency
    is declared (absence by os.walk scan).
  confidence: high
  original_line_range:
    start_line: 47
    end_line: 66
    status: exact
- id: EV-E-094
  file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java
  symbol: EnableRetry
  start_line: 16
  end_line: 17
  observation: Application enables @Async and spring-retry (@EnableRetry).
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 17
    status: exact
- id: EV-E-095
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageMetaDataServiceImpl.java
  symbol: validateImageTemplateUrl
  start_line: 191
  end_line: 191
  observation: Image template URL validation (HttpURLConnection HEAD, EV-E-089) is called per image URL from ItemImageMetaDataServiceImpl.
  confidence: high
  original_line_range:
    start_line: 191
    end_line: 191
    status: exact
- id: EV-E-096
  file: application-context/application-architecture-context.yml
  symbol: Ocp-Apim-Subscription-Key
  start_line: 205
  end_line: 209
  observation: 'Approved context (not repository implementation evidence) declares apim in_scope with rationale: calls DCAT APIs through APIM using Ocp-Apim-Subscription-Key (APIMConfig, DCATUtil); repository
    owns APIM API definitions under apim/.'
  confidence: high
  original_line_range:
    start_line: 205
    end_line: 209
    status: exact
- id: EV-E-097
  file: application-context/application-architecture-context.yml
  symbol: 'apim: required'
  start_line: 306
  end_line: 311
  observation: 'Approved context platform capability expectations: jvm-runtime required, aks-istio optional, apim required, appgateway-glb not_expected, azure-functions not_expected.'
  confidence: high
  original_line_range:
    start_line: 306
    end_line: 311
    status: exact
- id: EV-E-098
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: callVendorPermissionApi
  start_line: 91
  end_line: 123
  observation: callVendorPermissionApi GETs vendorApi.baseUrl + permissionUri on the @Primary WebClient with the caller Authorization header and an API version header; block() without a Duration; exceptions
    are logged and rethrown.
  confidence: high
  original_line_range:
    start_line: 91
    end_line: 123
    status: exact
- id: EV-E-099
  file: source/src/main/resources/application-oauth2.properties
  symbol: azure.token.uri
  start_line: 7
  end_line: 12
  observation: 'OAuth2 client properties (loaded by OAuth2SecurityConfig @PropertySource only when that configuration is active): issuer-uri ${AZURE_ISSUER_URI}, redirect-uri, azure.aad.grant-type default
    authorization_code, azure.token.uri ${AZURE_TOKEN_URI}.'
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 12
    status: exact
- id: EV-E-100
  file: source/build.gradle
  symbol: spring-boot-starter-test
  start_line: 101
  end_line: 108
  observation: 'Test dependency pins: spring-boot-starter-test 2.5.4 (declared against Boot 3.3.4 production plugin), spring-kafka-test 3.2.4, mockito-core 4.5.1, flapdoodle embed mongo 3.5.4, reactor-test
    3.6.0, spring-security-test, okhttp3 mockwebserver/okhttp 4.9.3.'
  confidence: high
  original_line_range:
    start_line: 101
    end_line: 108
    status: exact
- id: EV-E-101
  file: source/build.gradle
  symbol: junit-jupiter-api
  start_line: 114
  end_line: 119
  observation: JUnit Jupiter 5.9.2 api/engine; springdoc webmvc-ui 2.4.0; togglz-testing and togglz-junit 3.1.2 (togglz runtime is 4.4.0).
  confidence: high
  original_line_range:
    start_line: 114
    end_line: 119
    status: exact
- id: EV-E-102
  file: source/src/test/java/com/albertsons/meitem/service/ItemEventServiceImplTest.java
  symbol: MockWebServer
  start_line: 128
  end_line: 137
  observation: MockWebServer is started once per class in ItemEventServiceImplTest (the only MockWebServer usage in the test tree).
  confidence: high
  original_line_range:
    start_line: 128
    end_line: 137
    status: exact
- id: EV-E-103
  file: source/src/test/java/com/albertsons/meitem/service/ItemEventServiceImplTest.java
  symbol: setResponseCode
  start_line: 715
  end_line: 716
  observation: The only enqueued MockWebServer response is HTTP 200; no 5xx, delay, or disconnect responses are enqueued.
  confidence: high
  original_line_range:
    start_line: 715
    end_line: 716
    status: exact
- id: EV-E-104
  file: source/src/test/java/com/albertsons/meitem/interceptor/TogglzHelperTest.java
  symbol: package com.albertsons.meitem.interceptor
  start_line: 1
  end_line: 3
  observation: TogglzHelperTest is commented out line-by-line from line 1 (no live class; 10 @Test tokens all inside comments).
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 3
    status: exact
- id: EV-E-105
  file: source/src/test/java/com/albertsons/meitem/configuration/TestKafkaConfig.java
  symbol: EmbeddedKafkaBroker
  start_line: 9
  end_line: 20
  observation: TestKafkaConfig references EmbeddedKafkaBroker for a producer factory; the file has no @Test methods and no test class in the tree uses @EmbeddedKafka.
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 20
    status: exact
- id: EV-E-106
  file: source/src/test/java/com/albertsons/meitem/configuration/TestMongoConfig.java
  symbol: MongodStarter
  start_line: 4
  end_line: 9
  observation: TestMongoConfig wires flapdoodle embedded Mongo; it contains no @Test methods.
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 9
    status: exact
- id: EV-E-107
  file: source/src/test/java/com/albertsons/meitem/repository/mongo/GenericItemRepositoryTest.java
  symbol: DataMongoTest
  start_line: 27
  end_line: 27
  observation: GenericItemRepositoryTest is the single live @DataMongoTest class.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 27
    status: exact
- id: EV-E-108
  file: source/src/test/java/com/albertsons/meitem/service/ItemSpotlightDashboardServiceImplTest.java
  symbol: SpringBootTest
  start_line: 49
  end_line: 49
  observation: ItemSpotlightDashboardServiceImplTest is the single live @SpringBootTest class.
  confidence: high
  original_line_range:
    start_line: 49
    end_line: 49
    status: exact
- id: EV-E-109
  file: source/src/test/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClientTest.java
  symbol: StepVerifier
  start_line: 361
  end_line: 361
  observation: WorkflowServiceClientTest (46 live tests) uses mocked RestTemplate responses and exceptions plus StepVerifier; it is the only StepVerifier user.
  confidence: high
  original_line_range:
    start_line: 361
    end_line: 361
    status: exact
- id: EV-E-110
  file: source/src/test/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImplTest.java
  symbol: HttpServerErrorException
  start_line: 337
  end_line: 337
  observation: BulkItemProcessingServiceImplTest stubs mocked RestTemplate calls with HttpServerErrorException (5xx) for the create-item self-call path.
  confidence: high
  original_line_range:
    start_line: 337
    end_line: 337
    status: exact
- id: EV-E-111
  file: source/src/test/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadKafkaProducerImplTest.java
  symbol: failedFuture
  start_line: 214
  end_line: 214
  observation: Kafka producer tests complete the send future exceptionally (mocked KafkaTemplate).
  confidence: high
  original_line_range:
    start_line: 214
    end_line: 214
    status: exact
- id: EV-E-112
  file: source/src/test/java/com/albertsons/meitem/repository/db2/ItemDB2RepositoryTest.java
  symbol: DataAccessException
  start_line: 84
  end_line: 101
  observation: ItemDB2RepositoryTest (96 live tests) mocks NamedParameterJdbcTemplate; this example stubs successful JDBC returns and asserts ProductCreateException from saveItem. Most DataAccessException
    mentions in the class are throws clauses rather than injected JDBC failures.
  confidence: medium
  original_line_range:
    start_line: 84
    end_line: 101
    status: exact
- id: EV-E-113
  file: source/src/test/java/com/albertsons/meitem/service/mongo/impl/ItemMongoServiceImplTest.java
  symbol: DuplicateKeyException
  start_line: 966
  end_line: 966
  observation: ItemMongoServiceImplTest stubs a DuplicateKeyException from a mocked request getter to drive an error path (not a repository write failure).
  confidence: medium
  original_line_range:
    start_line: 966
    end_line: 966
    status: exact
- id: EV-E-114
  file: source/src/test/java/com/albertsons/meitem/service/ItemLockServiceImplTest.java
  symbol: ItemLock
  start_line: 37
  end_line: 37
  observation: ItemLockServiceImplTest (26 live tests) covers item lock service behavior with mocked repositories.
  confidence: medium
  original_line_range:
    start_line: 37
    end_line: 37
    status: exact
- id: EV-E-115
  file: source/src/test/resources/application-test.yml
  symbol: validation-exclude
  start_line: 82
  end_line: 86
  observation: Test profile sets the token header to authorization-msp and lists validation-exclude URLs; forbidden URLs default to /item/togglz-console/edit.
  confidence: high
  original_line_range:
    start_line: 82
    end_line: 86
    status: exact
- id: EV-E-116
  file: source/src/test/java/com/albertsons/meitem/exception/GlobalExceptionHandlerTest.java
  symbol: GlobalExceptionHandler
  start_line: 27
  end_line: 27
  observation: GlobalExceptionHandlerTest (22 live tests) exercises handler-to-status mappings directly.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 27
    status: exact
- id: EV-E-201
  file: source/src/main/java/com/albertsons/meitem/controller/item/common/GtinValidationCommonController.java
  symbol: GtinValidationCommonController
  start_line: 24
  end_line: 32
  observation: 'Representative controller for group common: GtinValidationCommonController (RestController; class-level path /; 1 operations: 1 POST).'
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 32
    status: exact
- id: EV-E-202
  file: source/src/main/java/com/albertsons/meitem/controller/item/create/CreateItemController.java
  symbol: CreateItemController
  start_line: 21
  end_line: 23
  observation: 'Representative controller for group create: CreateItemController (RestController; class-level path none; 6 operations: 6 POST).'
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 23
    status: exact
- id: EV-E-203
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/EnrichmentGatewayController.java
  symbol: EnrichmentGatewayController
  start_line: 30
  end_line: 31
  observation: 'Representative controller for group egw: EnrichmentGatewayController (RestController; class-level path none; 5 operations: 3 POST, 1 PUT, 1 DELETE).'
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 31
    status: exact
- id: EV-E-204
  file: source/src/main/java/com/albertsons/meitem/controller/item/ingredients/IngredientsController.java
  symbol: IngredientsController
  start_line: 21
  end_line: 23
  observation: 'Representative controller for group ingredients: IngredientsController (RestController; class-level path none; 5 operations: 2 GET, 1 PUT, 2 DELETE).'
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 23
    status: exact
- id: EV-E-205
  file: source/src/main/java/com/albertsons/meitem/controller/item/internal/InternalController.java
  symbol: InternalController
  start_line: 29
  end_line: 31
  observation: 'Representative controller for group internal: InternalController (RestController; class-level path none; 4 operations: 1 GET, 2 POST, 1 PUT).'
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 31
    status: exact
- id: EV-E-206
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceHierarchyController.java
  symbol: MaintenanceHierarchyController
  start_line: 26
  end_line: 28
  observation: 'Representative controller for group maintenance: MaintenanceHierarchyController (RestController; class-level path none; 8 operations: 3 GET, 4 POST, 1 PUT).'
  confidence: high
  original_line_range:
    start_line: 26
    end_line: 28
    status: exact
- id: EV-E-207
  file: source/src/main/java/com/albertsons/meitem/controller/item/nutritioninfo/ItemIngredientNutritionInfoController.java
  symbol: ItemIngredientNutritionInfoController
  start_line: 13
  end_line: 15
  observation: 'Representative controller for group nutritioninfo: ItemIngredientNutritionInfoController (RestController; class-level path none; 3 operations: 2 GET, 1 PUT).'
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 15
    status: exact
- id: EV-E-208
  file: source/src/main/java/com/albertsons/meitem/controller/item/validations/ItemErrorController.java
  symbol: ItemErrorController
  start_line: 14
  end_line: 15
  observation: 'Representative controller for group validations: ItemErrorController (RestController; class-level path none; 1 operations: 1 GET).'
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 15
    status: exact
- id: EV-E-209
  file: source/src/main/java/com/albertsons/meitem/controller/item/warehouse/WarehouseDistributionController.java
  symbol: WarehouseDistributionController
  start_line: 18
  end_line: 21
  observation: 'Representative controller for group warehouse: WarehouseDistributionController (RestController; class-level path none; 3 operations: 2 POST, 1 PUT).'
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 21
    status: exact
```

### Evidence Register: Topic F (Blob, Async, Scheduling, Lifecycle)

```yaml
evidence_F:
- id: EV-F-001
  file: source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java
  symbol: blobStorageContainerClient
  start_line: 13
  end_line: 27
  observation: Singleton BlobContainerClient bean built once with new BlobServiceClientBuilder().endpoint(blobStorageUrl).buildClient(); no credential, retryOptions, httpClient or clientOptions call on the builder; container name from blobContainer; prints to System.out on creation.
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 27
    status: exact
- id: EV-F-002
  file: source/src/main/resources/application.yml
  symbol: blobStorageUrl
  start_line: 114
  end_line: 116
  observation: Bean client endpoint and container come from env placeholders IMAGE_CONTAINER_URL and IMAGE_CONTAINER_NAME; sasToken bound to IMAGE_VIEW_SAS_TOKEN; no defaults, single endpoint key, no secondary endpoint key.
  confidence: high
  original_line_range:
    start_line: 114
    end_line: 116
    status: exact
- id: EV-F-003
  file: source/src/main/resources/application.yml
  symbol: connection-string
  start_line: 303
  end_line: 308
  observation: azure.storage.connection-string, blob-container-name, account-name and account-key bound to env placeholders AZURE_STORAGE_CONNECTION_STRING, AZURE_BLOB_CONTAINER_NAME, AZURE_ACCOUNT_NAME, AZURE_ACCOUNT_KEY (values not in repository).
  confidence: high
  original_line_range:
    start_line: 303
    end_line: 308
    status: exact
- id: EV-F-004
  file: source/src/main/resources/application.yml
  symbol: readonlySasToken
  start_line: 324
  end_line: 325
  observation: readonlySasToken bound to IMAGE_READ_ONLY_SAS_TOKEN and adamUrl to ADAM_IMAGE_URL, both env placeholders without defaults.
  confidence: high
  original_line_range:
    start_line: 324
    end_line: 325
    status: exact
- id: EV-F-005
  file: source/src/main/java/com/albertsons/meitem/utils/BlobUtil.java
  symbol: getBlobContainerClient
  start_line: 18
  end_line: 35
  observation: BlobUtil.getBlobContainerClient() constructs a new BlobServiceClient from the connection string on every call; account-name and account-key are injected but not used by this method; the declared blobServiceClientBuilder field is not used by this method.
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 35
    status: exact
- id: EV-F-006
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: getBlobContainerClient
  start_line: 36
  end_line: 48
  observation: DigitalAssetsServiceImpl.getBlobContainerClient() builds a new BlobServiceClient via connectionString(storageConnectionString) on each invocation (per-call client construction, connection-string credential).
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 48
    status: exact
- id: EV-F-007
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: uploadDigitalAssets
  start_line: 52
  end_line: 62
  observation: 'Digital asset upload: exists() check then upload(InputStream, size) only when absent (check-then-act, two calls); an existing blob is kept and logged; Mongo metadata save follows the blob step without a shared transaction.'
  confidence: high
  original_line_range:
    start_line: 52
    end_line: 62
    status: exact
- id: EV-F-008
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: deleteDigitalAssets
  start_line: 66
  end_line: 74
  observation: 'Digital asset delete: blobClient.delete() (throws when absent) runs before the Mongo metadata status update; no try/catch around the blob call in this method.'
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 74
    status: exact
- id: EV-F-009
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: copyToByteArray
  start_line: 78
  end_line: 85
  observation: 'Digital asset read: exists() then openInputStream(), whole blob copied into a byte array (StreamUtils.copyToByteArray) and Base64-encoded in memory before returning.'
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 85
    status: exact
- id: EV-F-010
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: getUniqueFileName
  start_line: 99
  end_line: 102
  observation: Digital asset blob name = <fileLocation>/<itemId>/<fileName> taken from request fields (deterministic name; repeat uploads target the same blob name).
  confidence: high
  original_line_range:
    start_line: 99
    end_line: 102
    status: exact
- id: EV-F-011
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: listFilesResponse
  start_line: 71
  end_line: 88
  observation: Singleton @Service holds an instance-level ArrayList listFilesResponse that each upload request clear()s, fills and returns; the list is shared by all concurrent requests on the instance (no synchronization).
  confidence: high
  original_line_range:
    start_line: 71
    end_line: 88
    status: exact
- id: EV-F-012
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: processFileUpload
  start_line: 133
  end_line: 155
  observation: 'Distribution spreadsheet upload: listBlobsByHierarchy lookup for an existing UPC folder, name <itemId>-<upc>/DistributionSpreadsheet/<section>/<originalFilename>, upload(InputStream,size) without overwrite flag; BlobStorageException BLOB_ALREADY_EXISTS mapped to an upload-failed status message.'
  confidence: high
  original_line_range:
    start_line: 133
    end_line: 155
    status: exact
- id: EV-F-013
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: findByFileNameAndFileExtensionAndUpcAndSection
  start_line: 172
  end_line: 192
  observation: After a successful blob upload the existing Mongo metadata row (same name/extension/UPC/section) is deleted and a new row saved; blob write and metadata write are separate non-transactional steps.
  confidence: high
  original_line_range:
    start_line: 172
    end_line: 192
    status: exact
- id: EV-F-014
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: openInputStream
  start_line: 212
  end_line: 221
  observation: Spreadsheet download returns blobClient.openInputStream() to the caller (stream handed out, not buffered here) after an exists() check.
  confidence: high
  original_line_range:
    start_line: 212
    end_line: 221
    status: exact
- id: EV-F-015
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: listBlobsByHierarchy
  start_line: 274
  end_line: 294
  observation: 'Section delete: listBlobsByHierarchy then listBlobs(options, null) per folder (null timeout argument), exists() then delete() per blob, then Mongo metadata deleteAll; blobs are removed before metadata.'
  confidence: high
  original_line_range:
    start_line: 274
    end_line: 294
    status: exact
- id: EV-F-016
  file: source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java
  symbol: listFilesResponse
  start_line: 80
  end_line: 108
  observation: IngredientAttributesFilesService keeps the same instance-level shared ArrayList listFilesResponse pattern, cleared per upload request; @PostConstruct parses allowed sections/extensions.
  confidence: high
  original_line_range:
    start_line: 80
    end_line: 108
    status: exact
- id: EV-F-017
  file: source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java
  symbol: listBlobsByHierarchy
  start_line: 158
  end_line: 192
  observation: 'Ingredient attribute file upload: prefix listing to reuse an existing UPC folder, name <itemId>-<upc>/ingredientattributes/<section>/<originalFilename>, upload(InputStream,size) without overwrite flag, BLOB_ALREADY_EXISTS mapped to a failed status.'
  confidence: high
  original_line_range:
    start_line: 158
    end_line: 192
    status: exact
- id: EV-F-018
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
  symbol: uploadItemImage
  start_line: 77
  end_line: 105
  observation: Item image upload names the blob <upc>_<originalFilename>; upload(InputStream,size) without overwrite flag then exists(); only IOException is caught (BlobStorageException propagates).
  confidence: high
  original_line_range:
    start_line: 77
    end_line: 105
    status: exact
- id: EV-F-019
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
  symbol: timeBasedGenerator
  start_line: 218
  end_line: 228
  observation: V3 image upload names each blob with a time-based UUID plus extension (unique per attempt); upload, then exists(), then a separate setHttpHeaders(contentType) call; a repeated request writes a new blob name.
  confidence: high
  original_line_range:
    start_line: 218
    end_line: 228
    status: exact
- id: EV-F-020
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
  symbol: readonlySasToken
  start_line: 70
  end_line: 74
  observation: ItemImageFileServiceImpl injects both sasToken (IMAGE_VIEW_SAS_TOKEN) and readonlySasToken (IMAGE_READ_ONLY_SAS_TOKEN) as static configuration strings.
  confidence: high
  original_line_range:
    start_line: 70
    end_line: 74
    status: exact
- id: EV-F-021
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
  symbol: readonlySasToken
  start_line: 273
  end_line: 274
  observation: Client-facing image URLs are built by appending the configured read-only SAS token string to the stored blob URL; the sasToken variant appears only inside a commented block; no runtime SAS generation.
  confidence: high
  original_line_range:
    start_line: 273
    end_line: 274
    status: exact
- id: EV-F-022
  file: source/src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java
  symbol: encodeImageUrl
  start_line: 249
  end_line: 257
  observation: encodeImageUrl appends ?<readonlySasToken> to VENDOR and GENAI image URLs returned to callers (static pre-issued token, no expiry handling in code).
  confidence: high
  original_line_range:
    start_line: 249
    end_line: 257
    status: exact
- id: EV-F-023
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: setHttpHeaders
  start_line: 748
  end_line: 757
  observation: 'ItemImageServiceImpl image update path: time-based UUID blob name, upload(InputStream,size), exists(), setHttpHeaders; the metadata save follows outside any blob/Mongo transaction.'
  confidence: high
  original_line_range:
    start_line: 748
    end_line: 757
    status: exact
- id: EV-F-024
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: deleteIfExistsWithResponse
  start_line: 1010
  end_line: 1024
  observation: Blob delete with snapshots uses deleteIfExistsWithResponse(INCLUDE, null, null, Context.NONE) (null request conditions and null timeout); blob name derived by splitting the stored URL; every exception is caught and logged.
  confidence: high
  original_line_range:
    start_line: 1010
    end_line: 1024
    status: exact
- id: EV-F-025
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: readonlySasToken
  start_line: 1029
  end_line: 1044
  observation: Image URLs sent to the DCAT partner request carry the configured read-only SAS token appended to the stored blob URL.
  confidence: high
  original_line_range:
    start_line: 1029
    end_line: 1044
    status: exact
- id: EV-F-026
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/SellingAttributesTabClear.java
  symbol: delete
  start_line: 97
  end_line: 114
  observation: Selling-attribute tab clear deletes image blobs by last URL segment with delete() then exists(); exceptions are caught and logged per image (no retry, no reconciliation record).
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 114
    status: exact
- id: EV-F-027
  file: source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java
  symbol: uploadFile
  start_line: 64
  end_line: 72
  observation: Report upload uses upload(InputStream) without length or overwrite flag on the bean container client; report names are ToDoListReport_/ManageItemListReport_<yyyy-MM-dd_HH:mm:ss> (second resolution).
  confidence: high
  original_line_range:
    start_line: 64
    end_line: 72
    status: exact
- id: EV-F-028
  file: source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java
  symbol: generateReportToDoInThread
  start_line: 42
  end_line: 56
  observation: Report generation methods are @Async on the named threadPoolExecutor bean; the repository-wide call-site scan found no production caller of generateReportToDoInThread or generateReportManageItemList.
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 56
    status: exact
- id: EV-F-029
  file: source/src/main/java/com/albertsons/meitem/service/file/v3Upload/impl/FileServiceImplV3.java
  symbol: download
  start_line: 93
  end_line: 97
  observation: V3 invalid-GTIN download builds a per-call client via BlobUtil and buffers the whole blob into a ByteArrayOutputStream (download(OutputStream)).
  confidence: high
  original_line_range:
    start_line: 93
    end_line: 97
    status: exact
- id: EV-F-030
  file: source/src/main/java/com/albertsons/meitem/service/file/v4Upload/impl/FileServiceImplV4.java
  symbol: download
  start_line: 65
  end_line: 69
  observation: V4 invalid-GTIN download repeats the per-call BlobUtil client and full in-memory buffering pattern.
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 69
    status: exact
- id: EV-F-031
  file: source/src/main/java/com/albertsons/meitem/validation/FileValidation.java
  symbol: upload
  start_line: 160
  end_line: 169
  observation: 'DSD bulk-upload file archive: per-call BlobUtil client, blob name = original upload filename (no item/time prefix), upload(InputStream) without overwrite flag, then Mongo file metadata save.'
  confidence: high
  original_line_range:
    start_line: 160
    end_line: 169
    status: exact
- id: EV-F-032
  file: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java
  symbol: listBlobs
  start_line: 723
  end_line: 732
  observation: Ingredients delete lists blobs by <itemId>- prefix with listBlobs(options, null) (null timeout) and deletes each after exists(); runs after the transient ingredients Mongo delete.
  confidence: high
  original_line_range:
    start_line: 723
    end_line: 732
    status: exact
- id: EV-F-033
  file: source/build.gradle
  symbol: azure-storage-blob
  start_line: 83
  end_line: 83
  observation: Production dependency com.azure:azure-storage-blob 12.23.0 (no explicit azure-core-http-* or azure-identity dependency declared).
  confidence: high
  original_line_range:
    start_line: 83
    end_line: 83
    status: exact
- id: EV-F-034
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: com.azure.core
  start_line: 36
  end_line: 39
  observation: Other Azure SDK usage in production code is limited to azure-core types (Response, Context) used with the blob client; no azure-identity credential types imported.
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 39
    status: exact
- id: EV-F-040
  file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java
  symbol: EnableAsync
  start_line: 12
  end_line: 18
  observation: Application class enables scheduling, async and retry and excludes LiquibaseAutoConfiguration.
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 18
    status: exact
- id: EV-F-041
  file: source/src/main/java/com/albertsons/meitem/configuration/AsyncConfig.java
  symbol: getAsyncExecutor
  start_line: 16
  end_line: 40
  observation: 'AsyncConfigurer default @Async executor: ThreadPoolTaskExecutor created and initialized inside getAsyncExecutor() (not declared as @Bean), core/max/queue from async.executor.*, prefix ''Async Executor -'', no rejection handler, no waitForTasksToCompleteOnShutdown or awaitTermination setting; uncaught void-method exceptions are logged.'
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 40
    status: exact
- id: EV-F-042
  file: source/src/main/resources/application.yml
  symbol: corePoolSize
  start_line: 363
  end_line: 367
  observation: async.executor corePoolSize/maxPoolSize/queueCapacity bound to ASYNC_CORE_POOL_SIZE (default 5), ASYNC_MAX_POOL_SIZE (default 20), ASYNC_QUEUE_CAPACITY (default 25).
  confidence: high
  original_line_range:
    start_line: 363
    end_line: 367
    status: exact
- id: EV-F-043
  file: source/src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java
  symbol: threadPoolExecutor
  start_line: 11
  end_line: 22
  observation: 'Named TaskExecutor bean threadPoolExecutor: core 10, max 1000, keepAlive 120 s, no queueCapacity call (ThreadPoolTaskExecutor default is an unbounded queue), awaitTerminationSeconds 600 and waitForTasksToCompleteOnShutdown true.'
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 22
    status: exact
- id: EV-F-044
  file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
  symbol: newFixedThreadPool
  start_line: 200
  end_line: 200
  observation: Static Executors.newFixedThreadPool(8) held in a static final field of a singleton service; no shutdown call exists anywhere in production code.
  confidence: high
  original_line_range:
    start_line: 200
    end_line: 200
    status: exact
- id: EV-F-045
  file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
  symbol: manageItemListExecutor
  start_line: 248
  end_line: 262
  observation: Item list request fans out two Mongo batch lookups with supplyAsync(..., manageItemListExecutor) and blocks the request thread with join() (no timeout).
  confidence: high
  original_line_range:
    start_line: 248
    end_line: 262
    status: exact
- id: EV-F-046
  file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
  symbol: supplyAsync
  start_line: 78
  end_line: 105
  observation: GTIN search fans out up to six Mongo store queries with CompletableFuture.supplyAsync(supplier) without an executor argument (JVM common ForkJoinPool) and joins without a timeout.
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 105
    status: exact
- id: EV-F-047
  file: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java
  symbol: supplyAsync
  start_line: 1288
  end_line: 1303
  observation: Warehouse distribution runs two mongoTemplate.find queries via supplyAsync without executor (common pool) and joins without timeout.
  confidence: high
  original_line_range:
    start_line: 1288
    end_line: 1303
    status: exact
- id: EV-F-048
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java
  symbol: getItems
  start_line: 99
  end_line: 110
  observation: '@Async getItems (default async executor) itself returns CompletableFuture.supplyAsync(...) without executor, so the work is handed again to the common ForkJoinPool.'
  confidence: high
  original_line_range:
    start_line: 99
    end_line: 110
    status: exact
- id: EV-F-049
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java
  symbol: updateCreatedAndUpdatedTime
  start_line: 367
  end_line: 369
  observation: '@Async updateCreatedAndUpdatedTime repeats the nested supplyAsync-without-executor pattern.'
  confidence: high
  original_line_range:
    start_line: 367
    end_line: 369
    status: exact
- id: EV-F-050
  file: source/src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java
  symbol: newSingleThreadExecutor
  start_line: 21
  end_line: 38
  observation: Mongo change-stream DefaultMessageListenerContainer bean with isAutoStartup() true, its own Executors.newSingleThreadExecutor() (not a bean, never shut down), subscribed to collection 'attribute' for insert/update/replace with UPDATE_LOOKUP; no resumeAfter/startAfter token configured.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 38
    status: exact
- id: EV-F-051
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: processItemsAsync
  start_line: 46
  end_line: 69
  observation: Bulk item upload processing runs as a void @Async method on the default async executor in the pod that received the request; progress counters are local variables; the loop checks the interrupt flag between items.
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 69
    status: exact
- id: EV-F-052
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: updateErrorItemCount
  start_line: 133
  end_line: 137
  observation: Final error-count reconciliation is written only when the loop ends; any Throwable is caught and logged; there is no persisted job claim, checkpoint or resume marker in this class.
  confidence: high
  original_line_range:
    start_line: 133
    end_line: 137
    status: exact
- id: EV-F-053
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: MAX_RETRY_ATTEMPTS
  start_line: 144
  end_line: 185
  observation: 'Per-item in-thread retry: up to 3 attempts with Thread.sleep backoff from 1000 ms doubling, on the async executor thread.'
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 185
    status: exact
- id: EV-F-054
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadServiceImpl.java
  symbol: processItemsAsync
  start_line: 30
  end_line: 37
  observation: Bulk submit captures request auth headers and hands them to the async processor; the HTTP request returns while processing continues in-process.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 37
    status: exact
- id: EV-F-055
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: sendEmailForSingleItem
  start_line: 162
  end_line: 166
  observation: sendEmailForSingleItem is invoked from inside the same class (self-invocation), which bypasses the Spring @Async proxy, so the email call runs synchronously on the caller thread.
  confidence: high
  original_line_range:
    start_line: 162
    end_line: 166
    status: exact
- id: EV-F-056
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: sendEmailForSingleItem
  start_line: 259
  end_line: 272
  observation: '@Async sendEmailForSingleItem performs a WebClient POST and block() with no explicit timeout in this method.'
  confidence: high
  original_line_range:
    start_line: 259
    end_line: 272
    status: exact
- id: EV-F-057
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemAuditLogServiceImpl.java
  symbol: doItemAuditLog
  start_line: 31
  end_line: 33
  observation: Audit logging (called from controller aspects) is @Async void on the default async executor; queued audit writes exist only in executor memory.
  confidence: high
  original_line_range:
    start_line: 31
    end_line: 33
    status: exact
- id: EV-F-058
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: updateItemLifecycleStatus
  start_line: 144
  end_line: 145
  observation: Workflow lifecycle sync call is @Async void (fire-and-forget from SyncTransientWorkflowService callers); failures are logged inside the method.
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 145
    status: exact
- id: EV-F-059
  file: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java
  symbol: subscribe
  start_line: 60
  end_line: 80
  observation: 'Reactor fire-and-forget: PUT /distributionspreadsheet/spreadsheetinfo is triggered with subscribe(); errors are only logged in doOnError; the caller does not await the result.'
  confidence: high
  original_line_range:
    start_line: 60
    end_line: 80
    status: exact
- id: EV-F-060
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java
  symbol: parallelStream
  start_line: 262
  end_line: 266
  observation: 'Example parallel-stream site: a local java.util.HashMap catGroupRespMap is filled from parallelStream().forEach (writes from common ForkJoinPool worker threads into a non-concurrent map).'
  confidence: high
  original_line_range:
    start_line: 262
    end_line: 266
    status: exact
- id: EV-F-061
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemAsyncProxyService.java
  symbol: saveItem
  start_line: 38
  end_line: 39
  observation: Item creation proxy methods (10 in this class, 10 in the V3 proxy) are @Async on the default async executor.
  confidence: high
  original_line_range:
    start_line: 38
    end_line: 39
    status: exact
- id: EV-F-062
  file: source/src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java
  symbol: getTransientItemList
  start_line: 183
  end_line: 183
  observation: '@Async getTransientItemList is called from inside the same class (self-invocation), so it runs synchronously on the caller thread.'
  confidence: high
  original_line_range:
    start_line: 183
    end_line: 183
    status: exact
- id: EV-F-063
  file: source/src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java
  symbol: getTransientItemList
  start_line: 248
  end_line: 249
  observation: '@Async annotation on getTransientItemList returning CompletableFuture.'
  confidence: high
  original_line_range:
    start_line: 248
    end_line: 249
    status: exact
- id: EV-F-064
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ViewListServiceImpl.java
  symbol: getItemListAndCountMap
  start_line: 71
  end_line: 71
  observation: '@Async getItemListAndCountMap is called from the same class (self-invocation, runs synchronously).'
  confidence: high
  original_line_range:
    start_line: 71
    end_line: 71
    status: exact
- id: EV-F-065
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ViewListServiceImpl.java
  symbol: getItemListAndCountMap
  start_line: 94
  end_line: 95
  observation: '@Async annotation on a method returning Map (not a Future type).'
  confidence: high
  original_line_range:
    start_line: 94
    end_line: 95
    status: exact
- id: EV-F-070
  file: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
  symbol: removeStaleLock
  start_line: 156
  end_line: 175
  observation: 'Two @Scheduled(cron=${item.lock.cron-expression}) jobs: removeStaleLock and removeStaleLockForCicCreated find documents with lock.lockDate older than now-ITEM_LOCK_TIMEOUT minutes and save each with lock=null (full-document save per item); no distributed lock, role check, profile or feature flag.'
  confidence: high
  original_line_range:
    start_line: 156
    end_line: 175
    status: exact
- id: EV-F-071
  file: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
  symbol: insertLockDetails
  start_line: 37
  end_line: 53
  observation: Item edit lock acquisition reads the document, checks getLock() in memory, then saves (read-check-write without a conditional update in this code).
  confidence: high
  original_line_range:
    start_line: 37
    end_line: 53
    status: exact
- id: EV-F-072
  file: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
  symbol: saveLock
  start_line: 58
  end_line: 64
  observation: saveLock sets lockDate=now(UTC), lockedBy and authRole on the model and persists with repository save(); the lock is durable state in Mongo, not in process memory.
  confidence: high
  original_line_range:
    start_line: 58
    end_line: 64
    status: exact
- id: EV-F-073
  file: source/src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java
  symbol: findStaleItems
  start_line: 48
  end_line: 49
  observation: 'Stale-lock selection query on transient items: lock.lockDate < cutoff (selection only; release is a separate save).'
  confidence: high
  original_line_range:
    start_line: 48
    end_line: 49
    status: exact
- id: EV-F-074
  file: source/src/main/java/com/albertsons/meitem/repository/mongo/CreateItemOverviewRepository.java
  symbol: findStaleItems
  start_line: 24
  end_line: 25
  observation: Same stale-lock selection query on item overview documents.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 25
    status: exact
- id: EV-F-075
  file: source/src/main/resources/application.yml
  symbol: cron-expression
  start_line: 255
  end_line: 257
  observation: item.lock.duration=${ITEM_LOCK_TIMEOUT} and item.lock.cron-expression=${ITEM_LOCK_SCHDLR_CRON}, env placeholders without defaults (values not in repository).
  confidence: high
  original_line_range:
    start_line: 255
    end_line: 257
    status: exact
- id: EV-F-076
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java
  symbol: updateMulti
  start_line: 654
  end_line: 677
  observation: updateAttributeStatus promotes attribute documents from SCHD to ACTV with one conditional updateMulti (status SCHD and effectiveDate <= now); a @Scheduled(cron='0 0/8 * * * *') literal runs it every 8 minutes for all attributes.
  confidence: high
  original_line_range:
    start_line: 654
    end_line: 677
    status: exact
- id: EV-F-077
  file: source/src/main/java/com/albertsons/meitem/service/streams/DocumnetMessageListener.java
  symbol: onMessage
  start_line: 28
  end_line: 51
  observation: Change-stream listener calls attributeService.updateAttributeStatus(attributeId) on update events touching attribute.effectiveDate and on replace events with status SCHD; prints every message to System.out and logs raw message bodies.
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 51
    status: exact
- id: EV-F-080
  file: source/src/main/java/com/albertsons/meitem/configuration/DB2HealthCheck.java
  symbol: CommandLineRunner
  start_line: 12
  end_line: 24
  observation: 'Only startup runner: CommandLineRunner opens one Db2 DataSource connection at startup and logs success or failure; exceptions are swallowed so startup continues.'
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 24
    status: exact
- id: EV-F-081
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java
  symbol: connection.open
  start_line: 21
  end_line: 55
  observation: Outside the test profile, Liquibase beans open a MongoDB connection during bean creation (MongoConnection.open with liquibase.username/password); a DatabaseException there aborts context startup.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 55
    status: exact
- id: EV-F-082
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: liquibaseUpdate
  start_line: 46
  end_line: 48
  observation: The @PostConstruct on liquibaseUpdate is commented out, so no changelog update/rollback or GitHub API call runs at startup.
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 48
    status: exact
- id: EV-F-083
  file: source/src/main/java/com/albertsons/meitem/configuration/LatencyPerformanceMonitorConfig.java
  symbol: Class.forName
  start_line: 47
  end_line: 62
  observation: '@PostConstruct resolves loggable class names with Class.forName and throws RuntimeException on an unknown name (startup failure from configuration loggable.classes).'
  confidence: high
  original_line_range:
    start_line: 47
    end_line: 62
    status: exact
- id: EV-F-084
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: init
  start_line: 95
  end_line: 99
  observation: '@PostConstruct builds a shared HttpHeaders instance reused by all workflow calls (in-memory, set once).'
  confidence: high
  original_line_range:
    start_line: 95
    end_line: 99
    status: exact
- id: EV-F-085
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: init
  start_line: 79
  end_line: 83
  observation: '@PostConstruct parses configured section and extension lists into immutable sets (no I/O).'
  confidence: high
  original_line_range:
    start_line: 79
    end_line: 83
    status: exact
- id: EV-F-086
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/FileServiceImpl.java
  symbol: templateMap
  start_line: 107
  end_line: 122
  observation: FileServiceImpl singleton has a mutable Long totalCount field (exposed by getTotalCount) and a templateMap filled in @PostConstruct with classpath template paths (no I/O).
  confidence: high
  original_line_range:
    start_line: 107
    end_line: 122
    status: exact
- id: EV-F-087
  file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinValidationImpl.java
  symbol: setGtinValidationService
  start_line: 133
  end_line: 135
  observation: '@PostConstruct wires this bean into ItemServiceImpl via a setter (manual back-reference, no I/O).'
  confidence: high
  original_line_range:
    start_line: 133
    end_line: 135
    status: exact
- id: EV-F-088
  file: source/src/main/java/com/albertsons/meitem/listeners/AttributeListener.java
  symbol: onBeforeConvert
  start_line: 12
  end_line: 15
  observation: The single class in the listeners package is a Mongo AbstractMongoEventListener<AttributeModel> whose onBeforeConvert only delegates to super (no side effect).
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 15
    status: exact
- id: EV-F-089
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: ConditionalOnProperty
  start_line: 36
  end_line: 41
  observation: Kafka consumer configuration is created only when meitem.kafka.consumer.auto.start=true (matchIfMissing false) and outside the test profile.
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 41
    status: exact
- id: EV-F-090
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: autoStartup
  start_line: 50
  end_line: 55
  observation: Bulk item upload @KafkaListener bean is conditional on the same property and its autoStartup defaults to false; no region-role property participates.
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 55
    status: exact
- id: EV-F-091
  file: source/src/main/resources/application.yml
  symbol: start
  start_line: 176
  end_line: 178
  observation: The meitem.kafka.consumer block (including auto.start) is commented out in application.yml, so repository configuration does not create the consumer beans.
  confidence: high
  original_line_range:
    start_line: 176
    end_line: 178
    status: exact
- id: EV-F-092
  file: source/src/main/resources/application.yml
  symbol: context-path
  start_line: 1
  end_line: 9
  observation: server block sets port, header size, context path and compression; no server.shutdown key (scan of all main resource yml/properties found none).
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 9
    status: exact
- id: EV-F-093
  file: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java
  symbol: init
  start_line: 96
  end_line: 99
  observation: '@PostConstruct parses allowed sections (no I/O).'
  confidence: high
  original_line_range:
    start_line: 96
    end_line: 99
    status: exact
- id: EV-F-094
  file: source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java
  symbol: init
  start_line: 97
  end_line: 102
  observation: '@PostConstruct parses allowed sections/extensions (no I/O).'
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 102
    status: exact
- id: EV-F-095
  file: source/src/main/java/com/albertsons/meitem/configuration/ToggleConfig.java
  symbol: MongoStateRepository
  start_line: 28
  end_line: 33
  observation: Togglz feature state is stored in Mongo (secondary client, collection from togglz.endpoint.collection) through MongoStateRepository; feature flags are shared durable state, not per-pod memory in this configuration.
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 33
    status: exact
- id: EV-F-100
  file: source/src/main/resources/application.yml
  symbol: drcategory
  start_line: 35
  end_line: 38
  observation: 'Metrics common tags: application, drcategory: dr2 (static literal), apm; no region or zone tag key.'
  confidence: high
  original_line_range:
    start_line: 35
    end_line: 38
    status: exact
- id: EV-F-101
  file: source/src/main/resources/application.yml
  symbol: drcategory
  start_line: 55
  end_line: 58
  observation: 'info.application.drcategory: dr2 static literal; the only DR/region-related configuration values in application.yml.'
  confidence: high
  original_line_range:
    start_line: 55
    end_line: 58
    status: exact
- id: EV-F-102
  file: source/src/main/java/com/albertsons/meitem/utils/ItemImageMetaUtils.java
  symbol: zone
  start_line: 134
  end_line: 134
  observation: The only region/zone token in production Java is this comment about a time-zone id; no region, zone, active-role or standby property is read anywhere in production code.
  confidence: high
  original_line_range:
    start_line: 134
    end_line: 134
    status: exact
- id: EV-F-110
  file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java
  symbol: requestContextThreadLocal
  start_line: 43
  end_line: 74
  observation: Per-request context (traceId, authRole, vendor numbers, itemId, userName) is held in an instance ThreadLocal map guarded by synchronized(requestContextThreadLocal); remove() runs only in postHandle.
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 74
    status: exact
- id: EV-F-111
  file: source/src/main/java/com/albertsons/meitem/utils/RequestContextManager.java
  symbol: loggingInterceptor
  start_line: 7
  end_line: 16
  observation: RequestContextManager exposes the interceptor through a public static field assigned in the constructor; static getValue() reads the calling thread's ThreadLocal (empty on @Async/common-pool threads).
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 16
    status: exact
- id: EV-F-112
  file: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
  symbol: cic
  start_line: 71
  end_line: 79
  observation: Singleton NotifyItemActionsServiceImpl declares per-request data (smic, email, cic, descriptions, itemName, userName, vendorName, gtin) as mutable instance fields.
  confidence: high
  original_line_range:
    start_line: 71
    end_line: 79
    status: exact
- id: EV-F-113
  file: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
  symbol: gtin
  start_line: 96
  end_line: 97
  observation: The request handler assigns those instance fields per call (state shared across concurrent requests on the instance).
  confidence: high
  original_line_range:
    start_line: 96
    end_line: 97
    status: exact
- id: EV-F-114
  file: source/src/main/java/com/albertsons/meitem/service/internal/impl/InternalServiceImpl.java
  symbol: rogToDivisionMapping
  start_line: 78
  end_line: 79
  observation: Singleton InternalserviceImpl holds two mutable HashMap instance fields used as per-request working state.
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 79
    status: exact
- id: EV-F-115
  file: source/src/main/java/com/albertsons/meitem/service/internal/impl/InternalServiceImpl.java
  symbol: rogToDivisionMapping
  start_line: 523
  end_line: 524
  observation: The maps are reassigned per invocation (shared instance fields reset per call).
  confidence: high
  original_line_range:
    start_line: 523
    end_line: 524
    status: exact
- id: EV-F-116
  file: source/src/main/java/com/albertsons/meitem/aspect/AuthRoleHeaderValidationAspect.java
  symbol: authRole
  start_line: 22
  end_line: 29
  observation: Singleton aspect stores the current request authRole in a mutable instance field before validating it.
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 29
    status: exact
- id: EV-F-117
  file: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java
  symbol: spiApiConsumersHashMap
  start_line: 221
  end_line: 227
  observation: ConcurrentHashMap built once from spiApiConsumers configuration in the constructor; read-only lookup afterwards (configuration-derived, identical per pod).
  confidence: high
  original_line_range:
    start_line: 221
    end_line: 227
    status: exact
- id: EV-F-118
  file: source/src/main/java/com/albertsons/meitem/utils/GdsnUtil.java
  symbol: algorithm
  start_line: 41
  end_line: 41
  observation: Non-final public static String algorithm (mutable static field, constant value in source).
  confidence: high
  original_line_range:
    start_line: 41
    end_line: 41
    status: exact
- id: EV-F-119
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/FileServiceImpl.java
  symbol: totalCount
  start_line: 176
  end_line: 177
  observation: getTotalCount returns the instance field; the only callers in controllers are commented out.
  confidence: high
  original_line_range:
    start_line: 176
    end_line: 177
    status: exact
```

### Evidence Register: Topic G (Health and Probes)

```yaml
evidence_G:
  - {id: EV-G-001, file: source/build.gradle, symbol: org.springframework.boot, start_line: 5, end_line: 5, observation: Spring Boot Gradle plugin 3.3.4 applied; the plugin BOM manages Spring Boot module versions for starters declared without a version., confidence: high, original_line_range: {start_line: 5, end_line: 5, status: exact}}
  - {id: EV-G-002, file: source/build.gradle, symbol: io.spring.dependency-management, start_line: 6, end_line: 6, observation: io.spring.dependency-management plugin 1.0.15.RELEASE applies the Boot BOM as dependency management., confidence: high, original_line_range: {start_line: 6, end_line: 6, status: exact}}
  - {id: EV-G-003, file: source/build.gradle, symbol: spring-boot-starter-actuator, start_line: 44, end_line: 44, observation: 'spring-boot-starter-actuator declared without a version (BOM-managed, Boot 3.3.4 line).', confidence: high, original_line_range: {start_line: 44, end_line: 44, status: exact}}
  - {id: EV-G-004, file: source/build.gradle, symbol: spring-boot-actuator-autoconfigure, start_line: 92, end_line: 92, observation: 'spring-boot-actuator-autoconfigure declared directly with explicit version 3.3.11, a different patch level than the BOM-managed starter.', confidence: high, original_line_range: {start_line: 92, end_line: 92, status: exact}}
  - {id: EV-G-005, file: source/build.gradle, symbol: micrometer-registry-prometheus, start_line: 36, end_line: 36, observation: Prometheus registry declared runtimeOnly without a version (backs the exposed prometheus endpoint)., confidence: high, original_line_range: {start_line: 36, end_line: 36, status: exact}}
  - {id: EV-G-006, file: source/build.gradle, symbol: micrometer-registry-prometheus, start_line: 60, end_line: 60, observation: Prometheus registry also declared as implementation with explicit version 1.12.5., confidence: high, original_line_range: {start_line: 60, end_line: 60, status: exact}}
  - {id: EV-G-007, file: source/build.gradle, symbol: spring-boot-starter-mail, start_line: 49, end_line: 49, observation: spring-boot-starter-mail on the production classpath; a mail health contributor exists only when a JavaMailSenderImpl bean exists., confidence: high, original_line_range: {start_line: 49, end_line: 49, status: exact}}
  - {id: EV-G-008, file: source/build.gradle, symbol: spring-boot-starter-data-mongodb, start_line: 42, end_line: 43, observation: data-jpa and data-mongodb starters on the classpath (DataSource and MongoTemplate health auto-configuration candidates)., confidence: high, original_line_range: {start_line: 42, end_line: 43, status: exact}}
  - {id: EV-G-009, file: source/build.gradle, symbol: spring-boot-starter-security, start_line: 53, end_line: 53, observation: Spring Security starter on the classpath; management endpoint access is governed by the repository SecurityFilterChain beans., confidence: high, original_line_range: {start_line: 53, end_line: 53, status: exact}}
  - {id: EV-G-010, file: source/build.gradle, symbol: togglz-spring-boot-starter, start_line: 89, end_line: 89, observation: Togglz Spring Boot starter 4.4.0 (contributes the togglz actuator endpoint and console)., confidence: high, original_line_range: {start_line: 89, end_line: 89, status: exact}}
  - {id: EV-G-011, file: source/build.gradle, symbol: spring-webmvc, start_line: 65, end_line: 65, observation: Spring Framework web modules pinned to 6.1.14 (Spring Framework 6.1 line; executor lifecycle semantics follow 6.1)., confidence: high, original_line_range: {start_line: 65, end_line: 65, status: exact}}
  - {id: EV-G-012, file: source/build.gradle, symbol: fileTree, start_line: 113, end_line: 113, observation: 'All jars under source/libs are on the compile/runtime classpath (contentone-java-sdk, db2jcc license, opentelemetry-javaagent, pyroscope); how agents are attached is defined in disabled-domain files and is not inferred.', confidence: high, original_line_range: {start_line: 113, end_line: 113, status: exact}}
  - {id: EV-G-013, file: source/build.gradle, symbol: meitem-common-module, start_line: 98, end_line: 99, observation: Internal libraries meitem-core and meitem-common-module are production dependencies; their bean contributions are not visible in the repository., confidence: high, original_line_range: {start_line: 98, end_line: 99, status: exact}}
  - {id: EV-G-014, file: source/src/main/resources/application.yml, symbol: context-path, start_line: 1, end_line: 5, observation: server.port 8080 and server.servlet.context-path /item; no server.shutdown key in this block or anywhere in source/src configuration., confidence: high, original_line_range: {start_line: 1, end_line: 5, status: exact}}
  - {id: EV-G-015, file: source/src/main/resources/application.yml, symbol: base-path, start_line: 12, end_line: 16, observation: 'Web exposure include list [health, info, prometheus, metrics]; management base path /management; no management.server.port, so management endpoints share the application port and servlet context.', confidence: high, original_line_range: {start_line: 12, end_line: 16, status: exact}}
  - {id: EV-G-016, file: source/src/main/resources/application.yml, symbol: show-details, start_line: 18, end_line: 18, observation: 'show-details: always is declared under management.health, not under management.endpoint.health.', confidence: high, original_line_range: {start_line: 18, end_line: 18, status: exact}}
  - {id: EV-G-017, file: source/src/main/resources/application.yml, symbol: 'db:', start_line: 19, end_line: 20, observation: management.health.db.enabled false (DataSource health contributor disabled)., confidence: high, original_line_range: {start_line: 19, end_line: 20, status: exact}}
  - {id: EV-G-018, file: source/src/main/resources/application.yml, symbol: diskspace, start_line: 21, end_line: 22, observation: management.health.diskspace.enabled false (disk space health contributor disabled)., confidence: high, original_line_range: {start_line: 21, end_line: 22, status: exact}}
  - {id: EV-G-019, file: source/src/main/resources/application.yml, symbol: probes, start_line: 23, end_line: 24, observation: management.health.probes.enabled true (deprecated alias of management.endpoint.health.probes.enabled; still read by the probes condition in bracketing Boot versions)., confidence: high, original_line_range: {start_line: 23, end_line: 24, status: exact}}
  - {id: EV-G-020, file: source/src/main/resources/application.yml, symbol: http-mapping, start_line: 25, end_line: 30, observation: 'Status mapping UP 200, UNKNOWN 400, DOWN 500, OUT_OF_SERVICE 503 declared under management.health.status.http-mapping (the bound key is management.endpoint.health.status.http-mapping).', confidence: high, original_line_range: {start_line: 25, end_line: 30, status: exact}}
  - {id: EV-G-021, file: source/src/main/resources/application.yml, symbol: info, start_line: 31, end_line: 33, observation: management.info.env.enabled true (info endpoint exposes info.* environment properties)., confidence: high, original_line_range: {start_line: 31, end_line: 33, status: exact}}
  - {id: EV-G-022, file: source/src/main/resources/application.yml, symbol: prometheus, start_line: 39, end_line: 42, observation: 'Prometheus export keys declared under management.metrics.export.prometheus (error-level deprecated, replacement management.prometheus.metrics.export.*).', confidence: high, original_line_range: {start_line: 39, end_line: 42, status: exact}}
  - {id: EV-G-023, file: source/src/main/resources/application.yml, symbol: use-management-port, start_line: 268, end_line: 281, observation: 'Togglz console at /togglz-console on the application port (use-management-port false, secured false); togglz actuator endpoint id togglz enabled, but togglz is not in the web exposure include list.', confidence: high, original_line_range: {start_line: 268, end_line: 281, status: exact}}
  - {id: EV-G-024, file: source/src/main/resources/application.yml, symbol: SECURITY_ENABLED, start_line: 361, end_line: 362, observation: security.enabled resolves from SECURITY_ENABLED with default false; it selects which SecurityFilterChain configuration loads., confidence: high, original_line_range: {start_line: 361, end_line: 362, status: exact}}
  - {id: EV-G-025, file: source/src/main/resources/application.yml, symbol: VALIDATION_EXCLUSION_URLS, start_line: 212, end_line: 212, observation: JwtTokenFilter exclusion list resolves from VALIDATION_EXCLUSION_URLS with no default (value unresolved in the repository)., confidence: high, original_line_range: {start_line: 212, end_line: 212, status: exact}}
  - {id: EV-G-026, file: source/src/main/resources/application.yml, symbol: FORBIDDEN_URLS, start_line: 214, end_line: 214, observation: Forbidden URL list resolves from FORBIDDEN_URLS with an empty default., confidence: high, original_line_range: {start_line: 214, end_line: 214, status: exact}}
  - {id: EV-G-027, file: source/src/main/resources/application.yml, symbol: connection-timeout, start_line: 388, end_line: 392, observation: Db2 Hikari pool sizes and connection-timeout resolve from environment variables without defaults (bounds for the /health/jdbc check and the startup Db2 check are unresolved)., confidence: high, original_line_range: {start_line: 388, end_line: 392, status: exact}}
  - {id: EV-G-028, file: source/src/main/resources/application.yml, symbol: 'mail:', start_line: 64, end_line: 77, observation: spring.mail.* block is commented out; no spring.mail.host or spring.mail.jndi-name is active in production configuration., confidence: high, original_line_range: {start_line: 64, end_line: 77, status: exact}}
  - {id: EV-G-029, file: source/src/main/resources/application.yml, symbol: datasource, start_line: 78, end_line: 83, observation: spring.datasource.* block is commented out; the Db2 DataSource is built by Db2DatasourceConfig from jdbc.* keys., confidence: high, original_line_range: {start_line: 78, end_line: 83, status: exact}}
  - {id: EV-G-030, file: source/src/main/resources/application.yml, symbol: workflowStatusPath, start_line: 227, end_line: 227, observation: '/workflow/{itemId}/status is an outbound workflow-service path, not an inbound health endpoint.', confidence: high, original_line_range: {start_line: 227, end_line: 227, status: exact}}
  - {id: EV-G-031, file: source/src/test/resources/application-test.yml, symbol: /item/management, start_line: 84, end_line: 84, observation: Test configuration exclusion list includes /item/management (test value only; the production value is unresolved)., confidence: high, original_line_range: {start_line: 84, end_line: 84, status: exact}}
  - {id: EV-G-032, file: source/src/test/resources/application-test.yml, symbol: host, start_line: 33, end_line: 46, observation: 'Test configuration sets spring.mail.host, so a JavaMailSenderImpl (and mail health contributor) can exist in test contexts only; test configuration has no management.* keys.', confidence: high, original_line_range: {start_line: 33, end_line: 46, status: exact}}
  - {id: EV-G-033, file: source/src/main/resources/application-oauth2.properties, symbol: issuer-uri, start_line: 7, end_line: 7, observation: OAuth2 provider issuer-uri from AZURE_ISSUER_URI; this property source loads only with OAuth2SecurityConfig (security.enabled true)., confidence: high, original_line_range: {start_line: 7, end_line: 7, status: exact}}
  - {id: EV-G-034, file: source/src/main/java/com/albertsons/meitem/controller/item/HealthCheckController.java, symbol: HealthCheckController, start_line: 16, end_line: 22, observation: Custom REST controller injects the db2DataSource bean., confidence: high, original_line_range: {start_line: 16, end_line: 22, status: exact}}
  - {id: EV-G-035, file: source/src/main/java/com/albertsons/meitem/controller/item/HealthCheckController.java, symbol: /health/jdbc, start_line: 24, end_line: 37, observation: 'GET /health/jdbc (effective /item/health/jdbc, derived) borrows a Db2 connection and calls isValid(2); returns 200 or 500 and includes the exception message in the 500 body. It is a business-servlet endpoint, not an actuator health contributor.', confidence: high, original_line_range: {start_line: 24, end_line: 37, status: exact}}
  - {id: EV-G-036, file: source/src/test/java/com/albertsons/meitem/controller/item/HealthCheckControllerTest.java, symbol: HealthCheckControllerTest, start_line: 32, end_line: 39, observation: 'Mockito unit test of HealthCheckController (3 live @Test methods: valid, invalid, SQLException).', confidence: high, original_line_range: {start_line: 32, end_line: 39, status: exact}}
  - {id: EV-G-037, file: source/src/main/java/com/albertsons/meitem/configuration/DB2HealthCheck.java, symbol: CommandLineRunner, start_line: 10, end_line: 28, observation: DB2HealthCheck CommandLineRunner opens one DataSource connection at startup and only logs success or failure; it does not fail startup and does not publish an availability state., confidence: high, original_line_range: {start_line: 10, end_line: 28, status: exact}}
  - {id: EV-G-038, file: source/src/main/java/com/albertsons/meitem/configuration/Db2DatasourceConfig.java, symbol: db2DataSource, start_line: 43, end_line: 56, observation: Single HikariDataSource bean db2DataSource (connection-timeout and pool sizes from jdbc.hikari.*)., confidence: high, original_line_range: {start_line: 43, end_line: 56, status: exact}}
  - {id: EV-G-039, file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java, symbol: Profile, start_line: 29, end_line: 31, observation: Primary Mongo configuration is active outside the test profile only., confidence: high, original_line_range: {start_line: 29, end_line: 31, status: exact}}
  - {id: EV-G-040, file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java, symbol: mongoTemplate, start_line: 51, end_line: 69, observation: '@Primary MongoClient and MongoTemplate bean named mongoTemplate (primary database).', confidence: high, original_line_range: {start_line: 51, end_line: 69, status: exact}}
  - {id: EV-G-041, file: source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java, symbol: mongoTemplateSecondary, start_line: 48, end_line: 65, observation: Second MongoClient and MongoTemplate bean named mongoTemplateSecondary (secondary database)., confidence: high, original_line_range: {start_line: 48, end_line: 65, status: exact}}
  - {id: EV-G-042, file: source/src/main/java/com/albertsons/meitem/configuration/ToggleConfig.java, symbol: MongoStateRepository, start_line: 24, end_line: 34, observation: Togglz StateRepository is a MongoStateRepository on the secondary MongoClient; no caching wrapper is declared in the repository., confidence: high, original_line_range: {start_line: 24, end_line: 34, status: exact}}
  - {id: EV-G-043, file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java, symbol: LiquibaseAutoConfiguration, start_line: 12, end_line: 22, observation: 'Application class excludes LiquibaseAutoConfiguration and enables scheduling, async, and retry; component scan base is com.albertsons.meitem (includes library packages under that prefix).', confidence: high, original_line_range: {start_line: 12, end_line: 22, status: exact}}
  - {id: EV-G-044, file: source/src/main/java/com/albertsons/meitem/configuration/SecurityConfig.java, symbol: security.enabled, start_line: 12, end_line: 29, observation: 'When security.enabled is false (default), a SecurityFilterChain with no request authorization rules is registered (all paths, including /management/**, pass without authentication).', confidence: high, original_line_range: {start_line: 12, end_line: 29, status: exact}}
  - {id: EV-G-045, file: source/src/main/java/com/albertsons/meitem/configuration/OAuth2SecurityConfig.java, symbol: permitAll, start_line: 17, end_line: 47, observation: 'When security.enabled is true, only /togglz-console/** requires authentication; /** (which includes /management/**) is permitAll.', confidence: high, original_line_range: {start_line: 17, end_line: 47, status: exact}}
  - {id: EV-G-046, file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java, symbol: validation-exclude, start_line: 42, end_line: 67, observation: 'JwtTokenFilter is a @Component servlet Filter at HIGHEST_PRECEDENCE (auto-registered for all request paths, including management paths); exclusion list from meitem.token.validation-exclude.', confidence: high, original_line_range: {start_line: 42, end_line: 67, status: exact}}
  - {id: EV-G-047, file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java, symbol: featureManager.isActive, start_line: 75, end_line: 99, observation: 'For every request not matched by the exclusion list, doFilter evaluates featureManager.isActive(ENABLE_INGREDIENT_MATERIAL_FLOW) (Togglz state lookup) after an optional token parse; checkForbidden runs for every request first.', confidence: high, original_line_range: {start_line: 75, end_line: 99, status: exact}}
  - {id: EV-G-048, file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java, symbol: shouldSkipFilter, start_line: 246, end_line: 249, observation: Skip decision is a substring match of the request URI against the exclusion list., confidence: high, original_line_range: {start_line: 246, end_line: 249, status: exact}}
  - {id: EV-G-049, file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java, symbol: security.enabled, start_line: 42, end_line: 47, observation: JwtTogglzTokenFilter exists only when security.enabled is true and acts only on togglz-console URIs., confidence: high, original_line_range: {start_line: 42, end_line: 47, status: exact}}
  - {id: EV-G-050, file: source/src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java, symbol: MaliciousContentFilter, start_line: 29, end_line: 57, observation: MaliciousContentFilter is a @Component Filter at HIGHEST_PRECEDENCE for all paths; GET requests (probe method) pass straight through., confidence: high, original_line_range: {start_line: 29, end_line: 57, status: exact}}
  - {id: EV-G-051, file: source/src/main/java/com/albertsons/meitem/configuration/InterceptorConfig.java, symbol: addInterceptor, start_line: 9, end_line: 19, observation: LoggingInterceptor is registered without path patterns (applies to all MVC handler mappings configured through WebMvcConfigurer)., confidence: high, original_line_range: {start_line: 9, end_line: 19, status: exact}}
  - {id: EV-G-052, file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java, symbol: preHandle, start_line: 52, end_line: 66, observation: 'LoggingInterceptor.preHandle records start time, trace id, and auth attributes, then always returns true.', confidence: high, original_line_range: {start_line: 52, end_line: 66, status: exact}}
  - {id: EV-G-053, file: source/src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java, symbol: setAwaitTerminationSeconds, start_line: 11, end_line: 23, observation: 'threadPoolExecutor bean: waitForTasksToCompleteOnShutdown true with awaitTerminationSeconds 600 (context close can wait up to 600 s for this pool).', confidence: high, original_line_range: {start_line: 11, end_line: 23, status: exact}}
  - {id: EV-G-054, file: source/src/main/java/com/albertsons/meitem/configuration/AsyncConfig.java, symbol: getAsyncExecutor, start_line: 27, end_line: 35, observation: '@Async executor is created inside AsyncConfigurer.getAsyncExecutor (not a bean); no shutdown wait settings are set on it.', confidence: high, original_line_range: {start_line: 27, end_line: 35, status: exact}}
  - {id: EV-G-055, file: source/src/test/java/com/albertsons/meitem/interceptor/JwtTokenFilterTest.java, symbol: /item/management, start_line: 155, end_line: 156, observation: JwtTokenFilterTest injects an exclusion list containing /item/management (test fixture only)., confidence: high, original_line_range: {start_line: 155, end_line: 156, status: exact}}
  - {id: EV-G-056, file: application-context/application-architecture-context.yml, symbol: readiness_withdrawal, start_line: 44, end_line: 49, observation: 'Approved context requires graceful_shutdown and readiness_withdrawal capabilities for the JVM runtime target (architecture intent, not implementation evidence).', confidence: high, original_line_range: {start_line: 44, end_line: 49, status: exact}}
  - {id: EV-G-057, file: application-context/application-architecture-context.yml, symbol: appgateway-glb, start_line: 306, end_line: 311, observation: 'Approved context: aks-istio optional, apim required, appgateway-glb not_expected (standard activation is decided by topic A).', confidence: high, original_line_range: {start_line: 306, end_line: 311, status: exact}}
```

## Evaluation Handoff Contract

Step 2 (assessment, task-reviewer) reads this inventory as its only authoritative input, evaluates cited evidence only and marks missing evidence not_assessed. Key decisions applied by the composer:

```yaml
key_decisions:
- K1 run meitem-service-2026-11-12-001; repository_root source; workspace-relative evidence paths
- K2 snapshot reused from topic A (workspace_snapshot, not recomputed)
- K3 all Step 1 agents Claude Opus 5.5 (copilot)
- K4 scope context and schema valid; UNC-A-010 kept as an uncertainty
- K5 approved context 1.0.0, context_id not_provided; solution context not_provided
- K6 approved context declares no upstream/downstream dependencies; repository side effects kept separate
- K7 databricks and elasticsearch blocked by SCOPE-006; production_use filled per service
- 'K8 24 candidates: 6 production_dependency, 1 approved capability, 9 not_activated, 8 not_applicable'
- 'K9 aks-istio via approved_target_platform_capability (execution_platform: aks mapped to runtime_platform: aks), repository_verifiable_controls_only'
- K10 appgateway-glb not_activated (no_signal_matched)
- K11 declared-only libraries activate nothing
- K12 gaps ibm-db2, togglz-mongodb-feature-flags, liquibase-mongodb, graphql; contentone-sdk and spring-mail-smtp without gap
- K13 ARCH-CONFLICT-001 (IBM Db2 dependency_relationship), unresolved, routed to architecture governance
- K14 Db2 recorded under kafka_scenario_inputs.other_databases; no Kafka scenario conflict
- K15 Kafka scenario independent_regional_active_active, KAFKA-SCENARIO-006 consistent, architecture_confirmation_required false
- K16 atlas_kafka_scenario consistent; deployed_topology_verified false
- K17 Cosmos variant resolution not_applicable
- K18 mongodb_scope_bindings MDB-INT-001..003 (native_mongodb, in_scope)
- K19 RCN-001 bulk upload v1 is in-process @Async
- K20 executor counts agree between B and F (RCN-004)
- K21 topic G authoritative for health facts (RCN-005)
- 'K22 health emphasis: Health and Probe Inventory, 54-control catalog, EG-G-001'
- K23-K27 18 headings, stable IDs, discovery vocabulary, no credential or disabled-domain content, LF UTF-8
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
