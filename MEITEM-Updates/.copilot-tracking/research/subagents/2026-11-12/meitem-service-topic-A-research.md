<!-- markdownlint-disable-file -->
# Topic A: Governance, Context, Registry, Scope, Scenario Policy, Snapshot, External Configuration, PCF, and Workloads

## Topic Scope and Method

Topic A of the governed Step 1 inventory for `meitem-service` (repository root `source/`). The topic reads the governance, context, registry, and policy inputs, scans the repository with Python (`py -3.14 -B`, PyYAML 6.0.3), and runs the two offline validators. Every evidence range was resolved by script against raw file lines (anchor or YAML node positions) and checked for symbol presence and the 60-line limit. Absence statements come from `os.walk` scans with the stated basis. This document is discovery only.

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

## 1. Assessment Scope Resolution

The context and schema are distinct artifacts with the expected `document_type` values. All domain statuses use allowed values. Only `application_code` and `application_configuration` are enabled. Report preferences select all priorities (P0-P3) with testing output hidden. `external_configuration_sources` is an empty list, which matches the schema default.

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

## 2. Supplied Architecture Context

The approved application architecture context (schema 3.1.0) carries approved document and metadata lifecycle status. Its stable identity is application_name plus repository_name, because no context_id field exists and the Kafka policy does not require one. The context version is metadata.version 1.0.0. The declared Kafka scenario is active_standby for the source state and independent_regional_active_active for the target state, and assessment guidance selects the target. No solution architecture context is supplied.

```yaml
supplied_architecture_context:
  context_status: provided
  source_path: application-context/application-architecture-context.yml
  context_id: not_applicable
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
solution_architecture_context:
  path: application-context/solution-architecture-context.yml
  status: not_provided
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

## 3. Architecture Relationship Context

The context declares a business role and external_side_effects present: unknown. It does not declare upstream_dependencies or downstream_dependencies keys, so both lists are empty. Repository-observed interactions belong to topics C-F and are kept separate. Source and target deployment states are echoed separately, with their region sets.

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

## 4. Shared-Service Scope Resolution

The context has 16 service entries. Fourteen are canonical registry identifiers. `databricks` and `elasticsearch` are not registry identifiers, so SCOPE-006 and `default_behavior.invalid_entry` apply to those two entries only. Production use is left for the owning topic to confirm, except where registry patterns and import scans found no signal.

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
  production_use: not_applicable_platform_capability
  production_use_confirming_topic: none
  repository_signal_summary: Platform capability; no registry repository_patterns matched in production files; Istio not evidenced (context rationale).
  conflicts: []
  evidence_refs:
  - EV-A-031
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
  production_use: pending_topic_confirmation
  production_use_confirming_topic: E
  repository_signal_summary: Registry pattern Ocp-Apim-Subscription-Key observed in production code and configuration (DCATUtil.setHeaders, apimApiHeader).
  conflicts: []
  evidence_refs:
  - EV-A-032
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: No registry repository_patterns matched in repository-owned files.
  conflicts: []
  evidence_refs:
  - EV-A-033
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: No registry patterns or com.microsoft.azure.functions imports observed.
  conflicts: []
  evidence_refs:
  - EV-A-034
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: No registry Redis patterns observed (case-insensitive 'redis' import-scan hits are 'Redistribution' identifiers, not Redis).
  conflicts: []
  evidence_refs:
  - EV-A-035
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: Only a test-only spring.datasource.url (H2) match; no sqlserver/mssql signals.
  conflicts: []
  evidence_refs:
  - EV-A-036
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: No Cosmos SDK patterns or com.azure.cosmos imports; no .mongo.cosmos.azure.com hostname literal.
  conflicts: []
  evidence_refs:
  - EV-A-037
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: No DSE/Cassandra patterns or imports.
  conflicts: []
  evidence_refs:
  - EV-A-038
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: No Event Hubs patterns or imports.
  conflicts: []
  evidence_refs:
  - EV-A-039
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: No Key Vault patterns or com.azure.security.keyvault imports.
  conflicts: []
  evidence_refs:
  - EV-A-040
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
  repository_signal_summary: No PostgreSQL patterns or imports.
  conflicts: []
  evidence_refs:
  - EV-A-041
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
  production_use: pending_topic_confirmation
  production_use_confirming_topic: F
  repository_signal_summary: azure-storage-blob declared; com.azure.storage.blob imported in 14 production files; BlobServiceClientBuilder in BlobConfiguration.
  conflicts: []
  evidence_refs:
  - EV-A-042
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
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
  production_use: no_repository_signal
  production_use_confirming_topic: none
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
  production_use: pending_topic_confirmation
  production_use_confirming_topic: C
  repository_signal_summary: spring-boot-starter-data-mongodb declared; org.springframework.data.mongodb imported in 223 production files; MongoTemplate bean in MongoConfig.
  conflicts: []
  evidence_refs:
  - EV-A-045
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
  production_use: pending_topic_confirmation
  production_use_confirming_topic: D
  repository_signal_summary: spring-kafka declared; org.springframework.kafka imported in 7 production files; KafkaTemplate bean; the only @KafkaListener class and the consumer configuration are conditional on meitem.kafka.consumer.auto.start=true.
  conflicts: []
  evidence_refs:
  - EV-A-046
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

```yaml
mongodb_scope_binding_draft:
- integration_id: to_be_assigned_by_topic_C
  standard_id: SPRINGBOOT-MONGODB
  api_variant: native_mongodb
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_application_architecture_context
  provider_basis: approved context dependency_variants.mongodb source/target provider atlas; repository connection parts are environment placeholders (urlPrefix ${MONGODB_URL_PREFIX}) with no URI literal
  repository_observations_for_topic_C:
  - mongodb.primary and mongodb.secondary blocks in application.yml
  - MongoConfig and MongoConfigSecondary configuration classes
  - togglz-mongodb and liquibase-mongodb libraries declared
  cosmos_variant_resolution:
    status: not_applicable
    basis: native MongoDB provider (cosmos-mongodb-variant-policy validation case native_mongodb_not_eligible)
    evidence:
    - EV-A-190
    - EV-A-191
  evidence_refs:
  - EV-A-023
  - EV-A-045
  - EV-A-136
  - EV-A-221
  - EV-A-230
```

## 5. Registry Candidate Catalog and Draft Standard Resolution

The registry (schema 2.4) has 20 `standards` entries and 4 `assessment_domain_standards` entries, which makes 24 candidates. Every grounding file exists. Pattern matching covers repository-owned production files only: `source/build.gradle`, `source/settings.gradle`, and `source/src/main/**`. Test and disabled-domain hits are reported separately.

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

```yaml
standard_resolution_draft:
- id: keyvault
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No inventory dependency, repository pattern, or capability matched; scope entry out_of_scope; context expectation not_expected.
  draft_confirmation_status: not_required
  confirming_topic: none
- id: cosmosdb
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Cosmos SDK pattern or dependency; Mongo driver use alone does not activate Cosmos SDK controls; scope out_of_scope.
  draft_confirmation_status: not_required
  confirming_topic: none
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
    matched: spring-boot-starter-data-mongodb with MongoTemplate bean
    evidence: pending topic C
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Dependency-specific production patterns observed; native MongoDB (Atlas per approved context) binds to mongodb scope (in_scope).
  draft_confirmation_status: pending_topic_confirmation
  confirming_topic: C
- id: eventhubs
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Event Hubs signal; scope out_of_scope.
  draft_confirmation_status: not_required
  confirming_topic: none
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
    matched: azure-storage-blob client usage
    evidence: pending topic F
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Dependency-specific production patterns observed; scope in_scope; context expectation required.
  draft_confirmation_status: pending_topic_confirmation
  confirming_topic: F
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
  draft_confirmation_status: not_required
  confirming_topic: none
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
  draft_confirmation_status: not_required
  confirming_topic: none
- id: apim
  registry_section: standards
  candidate_status: activated
  activation_route: production_dependency
  matched_signals:
  - signal: repository_pattern_evidence
    matched: Ocp-Apim-Subscription-Key
    evidence: DCATUtil.setHeaders (EV-A-224); application.yml apimApiHeader (EV-A-219)
  - signal: production_code_evidence
    matched: HTTP calls carrying the APIM subscription key
    evidence: pending topic E
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Dependency-specific APIM header pattern in production code and configuration; scope in_scope; platform expectation required. The registry entry declares no inventory_capabilities, so the capability route is not available.
  draft_confirmation_status: pending_topic_confirmation
  confirming_topic: E
- id: appgateway-glb
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: in_scope
  exclusion_reason: no_signal_matched
  rationale: No repository pattern matched (no forward-headers strategy, ForwardedHeaderFilter, X-Forwarded-For, or actuator/health/readiness literal); approved context declares no ingress capability and sets platform expectation not_expected, so the capability_supported_entry_rule is not triggered. Scope entry is in_scope conditional on production use.
  draft_confirmation_status: not_required
  confirming_topic: none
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
    matched: spring-webflux / spring-web outbound clients
    evidence: pending topic E
  evaluation_mode: full
  shared_service_effective_scope: not_applicable
  exclusion_reason: none
  rationale: Cross-cutting client standard; WebClient and RestTemplate observed in production code; standard declares no shared service, so the scope gate passes.
  draft_confirmation_status: pending_topic_confirmation
  confirming_topic: E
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
    matched: KafkaTemplate producer use
    evidence: pending topic D
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Dependency-specific Kafka patterns in production code and configuration; scope in_scope; context expectation required; scenario from approved context (Rule 006 draft).
  draft_confirmation_status: pending_topic_confirmation
  confirming_topic: D
- id: dse-cassandra
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No DSE/Cassandra signal; scope out_of_scope.
  draft_confirmation_status: not_required
  confirming_topic: none
- id: azure-managed-redis
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Redis signal; scope out_of_scope.
  draft_confirmation_status: not_required
  confirming_topic: none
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
  draft_confirmation_status: composer_decision_on_key_mapping
  confirming_topic: composer
- id: azure-functions
  registry_section: standards
  candidate_status: not_activated
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: out_of_scope
  exclusion_reason: no_signal_matched
  rationale: No Azure Functions pattern; context declares no runtime_platform azure-function (expectation not_expected); scope out_of_scope.
  draft_confirmation_status: not_required
  confirming_topic: none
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
  evaluation_mode: full
  shared_service_effective_scope: not_applicable
  exclusion_reason: none
  rationale: Repository build element and repository-derived Java/Spring Boot profile; registry entry does not set capability_activation_allowed, so the context jvm-runtime required expectation alone is capability_activation_not_accepted_by_registry; standard declares no shared service.
  draft_confirmation_status: composer_confirms_application_profile
  confirming_topic: B
- id: frontend-web-client
  registry_section: standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled; no package.json in source/.
  draft_confirmation_status: not_required
  confirming_topic: none
- id: angular-rxjs
  registry_section: standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled.
  draft_confirmation_status: not_required
  confirming_topic: none
- id: react-ui
  registry_section: standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled.
  draft_confirmation_status: not_required
  confirming_topic: none
- id: frontend-ssr-server
  registry_section: standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: frontend_application is disabled (ssr gate not evaluated).
  draft_confirmation_status: not_required
  confirming_topic: none
- id: cicd-pipeline-resiliency
  registry_section: assessment_domain_standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: cicd_pipeline is disabled; repository contains .github/workflows/*.yml (5 files), presence only.
  draft_confirmation_status: not_required
  confirming_topic: none
- id: container-build-resiliency
  registry_section: assessment_domain_standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: container_build is disabled; source/Dockerfile present, presence only.
  draft_confirmation_status: not_required
  confirming_topic: none
- id: kubernetes-deployment-resiliency
  registry_section: assessment_domain_standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: deployment_configuration is disabled; no matching manifest paths.
  draft_confirmation_status: not_required
  confirming_topic: none
- id: helm-kustomize-resiliency
  registry_section: assessment_domain_standards
  candidate_status: not_applicable
  activation_route: none
  matched_signals: []
  evaluation_mode: none
  shared_service_effective_scope: not_applicable
  exclusion_reason: assessment_domain_disabled
  rationale: deployment_configuration is disabled; no Chart.yaml, values*, or kustomization files.
  draft_confirmation_status: not_required
  confirming_topic: none
```

```yaml
candidate_counts:
  standards: 20
  assessment_domain_standards: 4
  total_candidates: 24
  draft_activated_production_dependency:
  - mongodb
  - storage-blob
  - apim
  - http-client
  - confluent-kafka
  - jvm-runtime
  draft_activated_approved_capability:
  - aks-istio
  draft_not_activated:
  - keyvault
  - cosmosdb
  - eventhubs
  - azure-sql
  - postgresql
  - appgateway-glb
  - dse-cassandra
  - azure-managed-redis
  - azure-functions
  draft_not_applicable:
  - frontend-web-client
  - angular-rxjs
  - react-ui
  - frontend-ssr-server
  - cicd-pipeline-resiliency
  - container-build-resiliency
  - kubernetes-deployment-resiliency
  - helm-kustomize-resiliency
```

## 6. Dependency Standard Gaps (Draft)

The registry has no entry for IBM Db2, GraphQL, mail/SMTP, Togglz, Liquibase, or the ContentOne SDK. Each item stays a draft until the owning topic confirms production use.

```yaml
dependency_standard_gaps_draft:
- id: ibm-db2
  evidence:
  - EV-A-204
  - EV-A-220
  - EV-A-223
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  draft_status: pending_production_use_confirmation
  confirming_topic: C
  basis: registry text contains 'db2' 0 times, 'ibm' 0, 'jcc' 0; Db2DatasourceConfig defines db2DataSource and db2TransactionManager beans
- id: graphql
  evidence:
  - EV-A-209
  - EV-A-241
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  draft_status: composer_decision
  confirming_topic: E
  basis: registry text contains 'graphql' 0 times; inbound API framework (not an outbound shared service)
- id: spring-mail-smtp
  evidence:
  - EV-A-203
  - EV-A-234
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  draft_status: likely_declared_only
  confirming_topic: E
  basis: registry text contains 'mail' 0 times; every JavaMailSender reference in EmailNotificationService is commented out; spring.mail keys in application.yml are commented out
- id: togglz
  evidence:
  - EV-A-206
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  draft_status: composer_decision
  confirming_topic: C
  basis: registry text contains 'togglz' 0 times; togglz-mongodb stores feature state in MongoDB, which the mongodb standard may cover
- id: liquibase-mongodb
  evidence:
  - EV-A-207
  - EV-A-240
  - EV-A-215
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  draft_status: composer_decision
  confirming_topic: C
  basis: registry text contains 'liquibase' 0 times; LiquibaseAutoConfiguration is excluded and a LiquibaseConfig class exists
- id: contentone-sdk
  evidence:
  - EV-A-212
  - EV-A-242
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  draft_status: pending_production_use_confirmation
  confirming_topic: E
  basis: registry text contains 'contentone' 0 times; libs/contentone-java-sdk-3.1.20.jar on the implementation classpath; gdsn DTOs import com.oneworldsync.contentone types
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

## 7. Kafka and Atlas Scenario Policy Inputs

The Atlas validator, run against the approved context, exited 0 with resolution_status consistent and Rule 006. Every Rule 006 context predicate matches. The Azure SQL predicate also depends on repository confirmation, because the repository has an IBM Db2 datasource whose role topic C determines. Neither policy names Db2. This topic does not decide the final scenario.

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
    observed: context authoritative_state.dependency is mongodb; repository Azure SQL signals absent (registry scan); Db2 role pending topic C
    result: satisfied_by_context_pending_repository_validation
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
    role: pending topic C
```

```yaml
kafka_operating_scenario_draft:
  value: independent_regional_active_active
  draft_status: proposed_pending_repository_validation_by_topics_C_and_D
  declaration:
    source_type: approved_application_architecture_context
    source_path: application-context/application-architecture-context.yml
    context_id: not_applicable
    context_version: 1.0.0
    approval_status: approved
  policy_validation:
    policy_id: KAFKA-OPERATING-SCENARIO
    policy_version: 3.4.0
    rule_id: KAFKA-SCENARIO-006
    status: consistent
    basis: context predicates satisfied and Atlas contract validator exit 0 resolution_status consistent
  repository_validation:
    status: pending_topic_confirmation
    observed_dependencies:
    - mongodb (topic C)
    - confluent-kafka (topic D)
    - ibm-db2 datasource (topic C)
    - storage-blob (topic F)
    conflicting_evidence: []
  processing_model: pending_topic_D
  regional_processing_model:
    value: multi_active
    evidence_status: approved_context
  external_side_effects: 'unknown (context present: unknown)'
  kafka_backed_state: pending_topic_D
  selected_assessment_state: target
  source_state:
    scenario: active_standby
    regional_processing_model: single_active
    reporting_label: current
  architecture_confirmation_required: false
  conditional_assumptions: []
  unresolved_infrastructure_facts:
  - deployed regional Kafka clusters per region
  - topic mirroring (cluster linking or approved replication platform) state
  - offset translation and checkpoint procedure state
  - deployed Atlas zones, shards, electable nodes and quorum
  evidence_refs:
  - EV-A-026
  - EV-A-022
  - EV-A-023
  - EV-A-027
  - EV-A-150
  - EV-A-195
atlas_kafka_scenario_draft:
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
  kafka_scenario: independent_regional_active_active
  kafka_rule_id: KAFKA-SCENARIO-006
  scope_bindings:
    mongodb: in_scope
    confluent-kafka: in_scope
  resolution_status: consistent
  unresolved_inputs: []
  architecture_confirmation_required: false
  deployed_topology_verified: false
  approval_authenticity_verified: false
  production_integration_verified: false
  mirroring_contract_evidence: EV-A-029
  draft_status: contract validated offline; production integration pending topics C and D
composer_inputs_needed:
- from_topic: C
  fact: MongoDB production use, integrations (primary and secondary clients), collection roles, write concern/read preference settings; integration IDs for mongodb_scope_bindings
- from_topic: C
  fact: Db2 datasource production use and data role (authoritative business state, reference/lookup, reporting, or unused); whether any repository/JdbcTemplate uses db2DataSource
- from_topic: D
  fact: Kafka producer production use, topics and keys; whether the conditional consumer (meitem.kafka.consumer.auto.start) is active in any repository-owned configuration; processing_model and kafka_backed_state
- from_topic: E
  fact: outbound HTTP calls through APIM and others (external side effects such as DCAT image update, partner pod email, workflow service mutations)
- from_topic: F
  fact: Blob Storage client usage and scheduled workloads
```

## 8. Assessment Snapshot

No `.git` directory or file exists in the workspace tree or any ancestor, so the snapshot is a workspace snapshot identified by a source fingerprint.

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

## 9. External Configuration

The scan found no Spring Cloud Config client signal: no build artifact, no bootstrap file, and no `spring.config.import` or `spring.cloud.config.*` key. The scope context declares no sources. The validator reports `validated` only because the source list is empty.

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
external_configuration_resolution:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  config_client_detected: false
  detection_evidence: []
  sources: []
  effective_configuration: []
  effective_configuration_owner: topic B produces key-level effective configuration (repo_owned / unresolved provenance)
  key_counts_by_provenance:
    repo_owned: pending_topic_B
    config_server_local_equivalent: 0
    unresolved: pending_topic_B
  conflicts: []
  inventory_exceptions: []
  customer_statement: 'scope context comment: no Spring Cloud Config client; configuration supplied through environment variables from the externally owned Helm configmap'
  evidence:
  - EV-A-004
```

## 10. Historical PCF References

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

## 11. Workloads

The repository has one Gradle project, one `@SpringBootApplication` class, and no `package.json`, so it has one service workload.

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

## 12. Phase Handoff Schema Reference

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

## 13. Resiliency Qualification Inputs

This section lists target architecture elements and credible failure scenarios for Step 2. Each item is tied to a context, design, or policy line. Nothing is classified here.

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

## Disabled-Domain Presence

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

## Evidence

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

## Evidence Gaps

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

## Uncertainties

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

## Composer Notes

Each note records a composer decision with a proposed resolution and its rationale.

```yaml
composer_notes_A:
- id: CN-A-01
  decision: Noncanonical scope keys databricks and elasticsearch
  proposal: 'Apply SCOPE-006 with default_behavior.invalid_entry to these two entries only: evaluation blocked, no control evaluation, route to architecture_governance_review; keep them in inventory; do not block other services or the scenario.'
  rationale: SCOPE-006 and invalid_entry are entry-scoped; neither service has a registry standard; repository text scans show no production use.
- id: CN-A-02
  decision: Kafka operating scenario
  proposal: Use the approved context declaration (Rule 006, consistent) when topics C and D confirm MongoDB as the authoritative store and Kafka production use; if topic C shows Db2 holding authoritative business state, emit an architecture_conflict (affected_area authoritative_state) and set the scenario unresolved under the conflict behavior; otherwise record Db2 under kafka_scenario_inputs.other_databases.
  rationale: Rule 006 requires authoritative mongodb and no authoritative Azure SQL; no policy names Db2; the prompt Rule 006 paragraph says 'SQL' without qualification.
- id: CN-A-03
  decision: Standard resolution set
  proposal: '24 candidates: 7 activated (mongodb, storage-blob, apim, http-client, confluent-kafka, jvm-runtime via production_dependency; aks-istio via approved_target_platform_capability in restricted mode), 9 not_activated, 8 not_applicable.'
  rationale: Registry signals and scope gates as recorded in standard_resolution_draft.
- id: CN-A-04
  decision: aks-istio key mapping
  proposal: 'Accept execution_platform: aks in runtime_expectations as the runtime_platform: aks capability declaration and record the key-name difference.'
  rationale: Approved context, registry capability_activation_allowed true, scope in_scope; the prompt forbids requiring platform manifests.
- id: CN-A-05
  decision: appgateway-glb
  proposal: not_activated with no_signal_matched; note the in_scope entry is conditional on production use and the expectation is not_expected; no scope conflict record (SCOPE-004 not triggered).
  rationale: No ingress capability declared and no repository pattern; the capability_supported_entry_rule applies only when the capability is declared.
- id: CN-A-06
  decision: Dependency standard gaps
  proposal: Record ibm-db2 as entry_missing once topic C confirms production use; record graphql, togglz, liquibase-mongodb, contentone-sdk per topic confirmation; treat spring-mail as declared_only if topic E confirms no active JavaMailSender use.
  rationale: registry_rules.missing_entry_behavior record_dependency_standard_gap applies to confirmed dependencies only.
- id: CN-A-07
  decision: Snapshot identifier
  proposal: Reuse sha256:6ff06337047c21281e7361e555d14a971a7d5483393a3c228c715d6f0146e550 unless source/ changes before composition; recompute with the identical method if needed.
  rationale: Workspace is not a Git repository.
- id: CN-A-08
  decision: External configuration
  proposal: config_client_detected false, sources [], effective_configuration from topic B with repo_owned/unresolved provenance; record the validator 'validated' result as vacuous.
  rationale: No detection signal observed; scope context declares no sources.
- id: CN-A-09
  decision: APIM definitions domain label
  proposal: Label source/apim/** as deployment_configuration presence-only (APIM API definitions).
  rationale: Both candidate domains are disabled; label affects presentation only.
- id: CN-A-10
  decision: Context runtime grounding version
  proposal: Load jvm-runtime from the registry version; record the context version difference as informational.
  rationale: registry_rules.single_authority true.
```
