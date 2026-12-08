<!-- markdownlint-disable-file -->
# Spring Boot Active-Active Assessment Review: ocrr-refund-qualification

Authoritative Step 2 review for the `ocrr-refund-qualification` microservice. It evaluates the controls of the standards listed by the Step 1 inventory, records evidence-backed findings with repository-agnostic source evidence, and classifies each finding as resiliency or non_resiliency. It assigns no remediation priority (Step 3A governs priority) and performs no re-inventory.

Approved target (approved context, not repository evidence): active-standby, single-active traffic, westus2 primary and westus disaster recovery, Azure SQL authoritative state through R2DBC and a failover-group read-write listener, no Kafka.

## Review Metadata

```yaml
review_metadata:
  schema_version: '1.0'
  phase: assessment
  phase_order: '02'
  assessment_run_id: ocrr-refund-qualification-2026-11-19-001
  run_date: '2026-11-19'
  task_slug: ocrr-refund-qualification
  generated_at: '2026-11-19T15:30:00-08:00'
  review_artifact: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md
  handoff_artifact: .copilot-tracking/reviews/handoffs/02-assessment-summary.yml
  governing_prompt: prompts/02-generate-findings-from-hve-research.prompt.md
  wrapper_prompt: .github/prompts/02-findings.prompt.md
  repository_governance: .github/copilot-instructions.md
  model_policy: Claude Opus 5.5 (copilot) for this step; no subagent was delegated
  user_emphasis: 'Health checks and probes: every health-related control listed by Step 1 is evaluated and summarized in the Health and Probe Coverage Summary; evidence requirements are unchanged.'
  inventory_artifact: .copilot-tracking/research/2026-11-19/ocrr-refund-qualification-research.md
  inventory_sha256: b32dd3e08e68c354da95de54df6b1347e9b30951e70e56f767e2a841703952c3
  inventory_handoff: .copilot-tracking/research/handoffs/01-inventory-summary.yml
  inventory_handoff_contract:
    artifact_role: authoritative_inventory
    next_phase: evaluation
    re_inventory_allowed: false
  evidence_id_convention: EV-F-NNN-MM = Step 2 repository evidence item MM of finding F-NNN; inventory_evidence_ref keeps the Step 1 EV-A/EV-B/EV-H identifier. FD-* are framework default facts (never repository evidence). EG-* evidence gaps, AF-* architecture or evidence follow-ups, OBS-* observations without a finding.
```
### Assessment Execution

```yaml
assessment_execution:
  inventory_artifact: .copilot-tracking/research/2026-11-19/ocrr-refund-qualification-research.md
  inventory_agent: task-researcher
  evaluator_agent: task-reviewer
  re_inventory_performed: false
  researcher_invoked_during_evaluation: false
  targeted_evidence_validation_performed: true
  targeted_evidence_validation_scope: Opened only files and line ranges cited by inventory evidence records (R2dbcConfig, RefundQualificationService, ChannelConfigService, PolicyConfigService, CustomerCohortService, QualificationUtils, GlobalExceptionHandler, CacheController, ChannelCache, CacheConfig, application-local.yml, plus the cited pom.xml and YAML ranges) to confirm behavior and to capture exact CRLF-preserving excerpts.
  source_code_modified: false
  inventory_modified: false
  standards_loaded:
  - id: springboot-aks-active-active-master
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    version: 4.0.0
    standard_class: master
    activation_route: always_loaded_master
    activation_signal: not_applicable
    evaluation_mode: full
  - id: azure-sql
    grounding_file: grounding/dependencies/springboot-azure-sql.md
    version: 2.3.0
    standard_class: dependency
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
  - id: jvm-runtime
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    version: 1.1.0
    standard_class: dependency
    activation_route: production_dependency
    activation_signal: repository_pattern_evidence
    evaluation_mode: full
  - id: aks-istio
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    version: 2.2.0
    standard_class: dependency
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
  - id: pcf-code-assessment-exclusion
    grounding_file: grounding/exclusions/pcf-code-assessment-exclusion.md
    version: 1.0.0
    standard_class: exclusion
    activation_route: always_loaded_exclusion
    activation_signal: not_applicable
    evaluation_mode: suppress_all
  assessment_domain_standards_loaded: []
  governance_read:
  - grounding/governance/resiliency-finding-qualification-policy.yml (1.1.0)
  - grounding/governance/phase-handoff-schema.yml (1.4.0)
  - grounding/governance/external-configuration-resolution-policy.yml (1.1.0)
  not_loaded_policies: 'kafka-operating-scenario-policy, cosmos-mongodb-variant-policy, mongodb-atlas-kafka-operating-scenario-policy and dse-cassandra-operating-scenario-policy are not applied: Step 1 records Kafka, Cosmos DB, MongoDB and DSE Cassandra as not used.'
  control_count_note: azure-sql front matter lists SQL-001 to SQL-016; SQL-017 to SQL-020 are evaluated from the standard body because the approved target connectivity model is failover_group_listener.
  subagents_used: []
  model: Claude Opus 5.5 (copilot)
```
## Preserved Step 1 Records

The following records are copied from the authoritative inventory without recalculation. The inventory remains the source of truth.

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
architecture_relationship_context:
  source_path: application-context/application-architecture-context.yml
  context_status: approved
  business_role: Refund qualification (eligibility) decision API for OCRR refund requests
  upstream_dependencies: []
  upstream_dependencies_note: not declared in approved context
  downstream_dependencies: []
  downstream_dependencies_note: not declared in approved context
  external_side_effects:
    present: false
    types: []
  deployment_evolution:
    source:
      operating_model: active_standby
      traffic_model: single_active
      regions:
      - region: westus
        role: primary
        processing_state: active
      - region: eastus
        role: disaster_recovery
        processing_state: standby
    target:
      operating_model: active_standby
      traffic_model: single_active
      regions:
      - region: westus2
        role: primary
        processing_state: active
      - region: westus
        role: disaster_recovery
        processing_state: standby
    assessment_focus: target_state_code_readiness
    source_and_target_regions_merged: false
  solution_architecture_context: not_provided
architecture_conflict:
  detected: false
  affected_area: other
  context_source: application_context
  context_declaration: none conflicting
  repository_evidence: []
  policy_evidence: []
  resolution_status: not_applicable
  assessment_action:
    common_controls: evaluate_when_evidence_available
    scenario_specific_controls: not_applicable
    code_finding_created_for_conflict: false
    route_to: none
  consistency_checks:
  - Context description (read-only, no Kafka, no outbound HTTP, Config Server-delivered SQL connection) matches repository evidence.
  - Context external_side_effects present false matches repository observation (no writes, publishes, or partner calls).
  - Context authoritative_state azure-sql is consistent with read-only repository access; the writer is outside the repository.
  - Context runtime_expectations grounding.version 1.0.0 differs from the registry jvm-runtime standard version 1.1.0; the registry is the single standard authority (observation only, UNC-015).
```
```yaml
kafka_scenario_resolution:
  kafka_confirmed_in_production_code: false
  kafka_dependency_or_pattern_matches: 0
  context_expectation: 'confluent-kafka: not_expected (context line 102); kafka_operating_model not declared (context lines 284-287)'
  scenario_evaluation: not_applicable
  policy_id: KAFKA-OPERATING-SCENARIO
  policy_version: 3.4.0
  rule_reference_if_kafka_is_added: KAFKA-SCENARIO-001
  rule_reference_basis: authoritative_state.dependency azure-sql; approved context comment states Rule 001 applies if Kafka is added
  kafka_scenario_inputs: not_applicable
cosmos_mongodb_variant_resolution: not_applicable
atlas_kafka_scenario: not_applicable
dse_kafka_scenario: not_applicable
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
customer_stated_facts:
- id: CSF-001
  statement: Production db.url targets server-specific hosts ocrr-omni-prod-westus-sqlsrv-01 and ocrr-omni-prod-eastus-sqlsrv-01, not a failover-group listener, with trustServerCertificate=true.
  provenance: customer_stated_in_approved_context
  source_path: application-context/application-architecture-context.yml
  source_lines: 259-261
  stated_on: '2026-11-19'
  evidence_class: customer_stated_context
  repository_evidence: false
  related_evidence_gap: UNC-002
  related_source_id: CFG-SRC-001
  use_restriction: Context only. It does not establish the production db.url value, does not by itself establish a repository defect, and is not cited as repository evidence.
- id: CSF-002
  statement: Current source regions westus (primary, active) and eastus (disaster recovery, standby); regional roles are customer-stated.
  provenance: customer_stated_in_approved_context
  source_path: application-context/application-architecture-context.yml
  source_lines: 46-56
  evidence_class: customer_stated_context
  repository_evidence: false
```
Shared-service scope records (one line per service):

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
Dependency Standards to Load:
- id: azure-sql
  grounding_file: grounding/dependencies/springboot-azure-sql.md
  standard_version: 2.3.0
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  evidence: source/pom.xml:95-100 io.r2dbc:r2dbc-mssql (EV-A-019); source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:50-81 ConnectionFactory/ConnectionPool bean (EV-B-004); ReactiveCrudRepository read paths (EV-B-020, EV-B-021, EV-B-022)
  connectivity_contract: target failover_group_listener (approved context lines 255-282)
- id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  standard_version: 1.1.0
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  shared_service_effective_scope: not_applicable
  evidence: source/pom.xml (repository-owned Maven build file, java.version 17, EV-A-001, EV-A-003); application profile language java, framework spring-boot
- id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  standard_version: 2.2.0
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  shared_service_effective_scope: in_scope
  evidence: 'application-architecture-context.yml runtime_expectations execution_platform: aks (lines 299, 305); platform_capability_expectations.aks-istio: required (line 116)'
  integration_status: unconfirmed_in_repository
assessment_domain_standards_to_load: []
dependency_standard_gaps:
- id: spring-cloud-config-server
  evidence:
  - EV-A-025
  - EV-A-026
  - EV-A-035
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  note: Applies only to a dependency-specific Config Server standard. Master-standard configuration controls (for example APP-CONF-011) remain evaluable because Step 2 always loads the master standard.
inventory_exceptions: []
```
Standard resolution records (preserved, one line each):

```yaml
standard_resolution:
  - {id: keyvault, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: cosmosdb, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: mongodb, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: eventhubs, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: storage-blob, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: azure-sql, registry_section: standards, candidate_status: activated, activation_route: production_dependency, evaluation_mode: full, shared_service_effective_scope: in_scope, exclusion_reason: none}
  - {id: postgresql, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: apim, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: appgateway-glb, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: http-client, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: declared_only_dependency}
  - {id: confluent-kafka, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: dse-cassandra, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: azure-managed-redis, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: aks-istio, registry_section: standards, candidate_status: activated, activation_route: approved_target_platform_capability, evaluation_mode: repository_verifiable_controls_only, shared_service_effective_scope: in_scope, exclusion_reason: none}
  - {id: azure-functions, registry_section: standards, candidate_status: not_activated, activation_route: none, evaluation_mode: none, shared_service_effective_scope: in_scope, exclusion_reason: no_signal_matched}
  - {id: jvm-runtime, registry_section: standards, candidate_status: activated, activation_route: production_dependency, evaluation_mode: full, shared_service_effective_scope: not_applicable, exclusion_reason: none}
  - {id: frontend-web-client, registry_section: standards, candidate_status: not_applicable, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: assessment_domain_disabled}
  - {id: angular-rxjs, registry_section: standards, candidate_status: not_applicable, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: assessment_domain_disabled}
  - {id: react-ui, registry_section: standards, candidate_status: not_applicable, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: assessment_domain_disabled}
  - {id: frontend-ssr-server, registry_section: standards, candidate_status: not_applicable, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: assessment_domain_disabled}
  - {id: cicd-pipeline-resiliency, registry_section: assessment_domain_standards, candidate_status: not_applicable, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: assessment_domain_disabled}
  - {id: container-build-resiliency, registry_section: assessment_domain_standards, candidate_status: not_applicable, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: assessment_domain_disabled}
  - {id: kubernetes-deployment-resiliency, registry_section: assessment_domain_standards, candidate_status: not_applicable, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: assessment_domain_disabled}
  - {id: helm-kustomize-resiliency, registry_section: assessment_domain_standards, candidate_status: not_applicable, activation_route: none, evaluation_mode: none, shared_service_effective_scope: not_applicable, exclusion_reason: assessment_domain_disabled}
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
## Control Results

Every control of every loaded standard has exactly one status. `finding_ref` links a non_compliant control to the root-cause finding (primary or related). Capability-activated aks-istio controls carry their `capability_control_class`.

### springboot-aks-active-active-master (grounding/master/springboot-aks-active-active-master.md, always_loaded_master, full)

Controls: 86. compliant 9, non_compliant 20, not_assessed 16, not_applicable 41, accepted_risk 0.

| Control | Title | Severity | Status | Finding | Basis |
|---|---|---|---|---|---|
| APP-AA-001 | One immutable artifact supports both regions | high | compliant |  | evidence: EV-B-059, EV-A-002, EV-A-048 |
| APP-AA-002 | Regional endpoints are externally configured | critical | non_compliant | F-007 (related) | evidence: EV-A-035, EV-A-045, EV-B-059 |
| APP-AA-003 | Local-region dependency affinity is explicit | critical | not_assessed |  | external_configuration_unresolved |
| APP-AA-004 | Dependency calls have bounded timeouts | critical | non_compliant | F-004 (related) | evidence: EV-B-030, EV-B-023, EV-B-025, EV-B-004 |
| APP-AA-005 | Transient failures use bounded retry with backoff | high | non_compliant | F-005 (related) | evidence: EV-B-038, EV-B-023, EV-B-028 |
| APP-AA-006 | Repeated failures are isolated | high | compliant |  | evidence: EV-B-004, EV-H-015, EV-B-058 |
| APP-AA-007 | Critical regional dependency failure affects readiness | critical | not_assessed |  | external_configuration_unresolved |
| APP-AA-008 | Liveness excludes external dependencies | critical | not_assessed |  | external_configuration_unresolved |
| APP-AA-009 | Health checks are bounded and representative | high | non_compliant | F-001 (related) | evidence: EV-B-005, EV-H-016 |
| APP-AA-010 | Application state is region independent | critical | compliant |  | evidence: EV-B-009, EV-B-023, EV-B-028, EV-B-037 |
| APP-AA-011 | Mutating operations are idempotent | critical | not_applicable |  | no_mutating_operations |
| APP-AA-012 | Concurrency and conflict behavior is defined | high | not_applicable |  | no_writes |
| APP-AA-013 | Startup tolerates temporary dependency unavailability | high | non_compliant | F-007 (related) | evidence: EV-A-035, EV-A-042, EV-H-018, EV-H-019 |
| APP-AA-014 | Dependency recovery occurs without restart | high | compliant |  | evidence: EV-B-004, EV-B-023, EV-B-028 |
| APP-AA-015 | Regional identity is present in telemetry | medium | non_compliant | F-012 (primary) | evidence: EV-H-010, EV-B-025, EV-B-059 |
| APP-AA-016 | Failures generate actionable signals | critical | non_compliant | F-003 (related) | evidence: EV-B-028, EV-B-045 |
| APP-AA-017 | Graceful shutdown and traffic draining are implemented | high | not_assessed |  | external_configuration_unresolved |
| APP-AA-018 | Failure behavior is tested | critical | non_compliant | F-008 (primary) | evidence: EV-B-063, EV-B-065, EV-B-068, EV-B-061 |
| APP-DISC-001 | Discovery endpoint and regional selection are configurable | critical | not_applicable |  | no_discovery_client |
| APP-DISC-002 | Critical discovery state participates in readiness | high | not_applicable |  | no_discovery_client |
| APP-CONF-010 | Runtime refresh behavior is defined and safe | high | not_assessed |  | external_configuration_unresolved |
| APP-REACT-001 | Reactive side effects execute once | critical | not_applicable |  | no_reactive_side_effects |
| APP-REACT-002 | Reactive business chains avoid detached subscriptions | critical | compliant |  | evidence: EV-B-010, EV-B-011, EV-B-030 |
| APP-REACT-003 | Reactive error handling preserves failure semantics | high | non_compliant | F-002 (primary) | evidence: EV-B-025, EV-B-027 |
| APP-CACHE-001 | Cache TTL and refresh intervals are configurable | medium | non_compliant | F-009 (related) | evidence: EV-B-009 |
| APP-CACHE-002 | Cache size and eviction are configurable and bounded | high | non_compliant | F-009 (related) | evidence: EV-B-009 |
| APP-CACHE-003 | Cache contents do not create regional correctness dependency | high | compliant |  | evidence: EV-B-023, EV-B-028 |
| APP-ACT-001 | Actuator exposure is minimized | high | not_assessed |  | external_configuration_unresolved |
| APP-ACT-002 | Sensitive Actuator endpoints are protected | critical | not_assessed |  | external_configuration_unresolved |
| APP-ACT-003 | Health details avoid sensitive disclosure | medium | not_assessed |  | external_configuration_unresolved |
| APP-LOG-001 | Credentials and sensitive payment data are not logged | critical | not_assessed |  | evidence_insufficient |
| APP-LOG-002 | Sensitive objects are masked during serialization | high | not_assessed |  | external_configuration_unresolved |
| APP-WEB-001 | Exception advice matches servlet or reactive model | high | non_compliant | F-003 (related) | evidence: EV-B-045, EV-B-039 |
| APP-WEB-002 | Dependency failures map to stable caller-visible semantics | high | non_compliant | F-003 (primary) | evidence: EV-B-028, EV-B-023, EV-B-044, EV-B-045 |
| APP-CONF-011 | Spring Cloud Config bootstrap has bounded fail-fast behavior | critical | non_compliant | F-007 (primary) | evidence: EV-A-035, EV-A-025, EV-A-050 |
| APP-CONF-012 | Required configuration properties have validated invariants | high | not_assessed |  | evidence_insufficient |
| APP-CONF-013 | Bound resiliency properties are actually consumed | high | compliant |  | evidence: EV-A-041, EV-A-043 |
| APP-HTTP-001 | Blocking dependency and SDK calls are isolated | critical | non_compliant | F-001 (related) | evidence: EV-B-005 |
| APP-HTTP-002 | Dependencies use isolated client pools and timeout profiles | high | not_applicable |  | single_downstream_dependency |
| APP-HTTP-003 | Retry classification covers transient conditions and server guidance | high | not_applicable |  | no_http_client |
| APP-HTTP-004 | Authentication recovery is sequenced inside retry | high | not_applicable |  | no_token_authentication |
| APP-HTTP-005 | Shared global dependency failure does not drain all regions | high | not_assessed |  | external_configuration_unresolved |
| APP-TOKEN-001 | Token acquisition has bounded last-known-good fallback | high | not_applicable |  | no_token_acquisition |
| APP-TOKEN-002 | Token refresh is concurrency safe | high | not_applicable |  | no_token_cache |
| APP-STATE-001 | Durable workflow state transitions are ordered and observable | critical | not_applicable |  | no_durable_workflow_state |
| APP-STATE-002 | Retry exhaustion reaches a durable terminal state | high | not_applicable |  | no_durable_workflow_state |
| APP-ASYNC-001 | Async infrastructure is explicitly enabled | high | not_applicable |  | no_async |
| APP-ASYNC-002 | Executor capacity, rejection, and blocking behavior are bounded | high | not_applicable |  | no_custom_executor |
| APP-KAFKA-001 | Consumer startup is region-role controlled | critical | not_applicable |  | kafka_not_used |
| APP-KAFKA-002 | Consumer acknowledgment follows successful processing | critical | not_applicable |  | kafka_not_used |
| APP-KAFKA-003 | Consumer errors have finite retry and dead-letter routing | high | not_applicable |  | kafka_not_used |
| APP-KAFKA-004 | Consumer lag and assignment are observable | high | not_applicable |  | kafka_not_used |
| APP-KAFKA-005 | Producer delivery is awaited and durable | critical | not_applicable |  | kafka_not_used |
| APP-KAFKA-006 | Kafka records carry stable dedupe identity | high | not_applicable |  | kafka_not_used |
| APP-KAFKA-007 | Bound Kafka client properties are applied | high | not_applicable |  | kafka_not_used |
| APP-CACHE-004 | Cache loading coalesces concurrent misses | high | non_compliant | F-010 (primary) | evidence: EV-B-023, EV-B-028 |
| APP-CACHE-005 | Refresh and warm-up are protected during degradation | high | compliant |  | evidence: EV-H-018, EV-H-019, EV-H-020, EV-H-021 |
| APP-CACHE-006 | Cache null and stale semantics are explicit | high | non_compliant | F-009 (primary) | evidence: EV-B-009, EV-B-014, EV-B-023 |
| APP-HEALTH-001 | Health contributor identifiers are verified | high | not_assessed |  | external_configuration_unresolved |
| APP-HEALTH-002 | Health state updates after recovery | high | not_applicable |  | no_cached_health_state |
| APP-API-001 | State-changing endpoints use safe methods and authorization | high | not_assessed |  | evidence_insufficient |
| APP-SUPPLY-001 | Shared dependency upgrades have regression tests | medium | non_compliant | F-008 (related) | evidence: EV-A-001, EV-A-004, EV-B-063 |
| APP-SUPPLY-002 | Runtime base image is immutable | high | not_assessed |  | assessment_domain_disabled |
| APP-OBS-001 | Trace export and correlation are operationally complete | medium | not_assessed |  | evidence_insufficient |
| APP-CONF-014 | Operationally variable constants are externalized or documented | low | not_applicable |  | no_partner_constants |
| APP-WORKLOAD-001 | Workload failover model matches its execution model | critical | not_applicable |  | request_driven_only |
| APP-WORKLOAD-002 | Single-active workload activation is fail-safe | critical | not_applicable |  | request_driven_only |
| APP-SCHED-001 | Scheduled work uses distributed ownership | critical | not_applicable |  | no_scheduler |
| APP-SCHED-002 | Scheduled reprocessing atomically claims and completes work | critical | not_applicable |  | no_scheduler |
| APP-BATCH-001 | Batch exit status reflects terminal completion | critical | not_applicable |  | no_batch |
| APP-BATCH-002 | Batch runs have durable idempotent run identity | high | not_applicable |  | no_batch |
| APP-BATCH-003 | Business output is durable before success | critical | not_applicable |  | no_batch |
| APP-BATCH-004 | Large result sets are streamed or bounded | high | not_applicable |  | no_batch |
| APP-FIN-001 | Irreversible financial effects follow a durable intent boundary | critical | not_applicable |  | no_financial_effect |
| APP-FIN-002 | Partial financial workflows define compensation and reconciliation | critical | not_applicable |  | no_financial_effect |
| APP-FIN-003 | Payment identity is stable across retries and regions | critical | not_applicable |  | no_financial_effect |
| APP-FIN-004 | Synthetic success is backed by durable recoverable state | critical | not_applicable |  | no_financial_effect |
| APP-DB-001 | Reactive database transaction boundaries are effective | critical | not_applicable |  | no_writes |
| APP-DB-003 | Cross-store writes have reconciliation | critical | not_applicable |  | no_writes |
| APP-CORRECT-001 | Reactive contracts never return null | critical | compliant |  | evidence: EV-B-015, EV-B-016, EV-B-017, EV-B-018 |
| APP-CORRECT-002 | Required business-data failures cannot silently default | critical | non_compliant | F-002 (related) | evidence: EV-B-025, EV-B-030 |
| APP-FALLBACK-001 | Fallback paths are independently reliable and observable | critical | non_compliant | F-002 (related) | evidence: EV-B-025, EV-B-027 |
| APP-OBS-002 | Business throughput and stuck work are observable | high | not_applicable |  | request_driven_only |
| APP-OBS-003 | Correlation propagates across durable and external boundaries | high | not_applicable |  | no_external_boundary |
| APP-ENDPOINT-001 | Durable work stores logical destinations, not stale physical endpoints | high | not_applicable |  | no_durable_destinations |
| APP-PROC-001 | Required companion processes participate in health and lifecycle | high | not_applicable |  | single_process |

### azure-sql (grounding/dependencies/springboot-azure-sql.md, production_dependency, full)

Controls: 20. compliant 1, non_compliant 11, not_assessed 3, not_applicable 5, accepted_risk 0.

| Control | Title | Severity | Status | Finding | Basis |
|---|---|---|---|---|---|
| SQL-001 | JDBC connection string is deployment-injected and points to the regional/listener endpoint | critical | not_assessed |  | external_configuration_unresolved |
| SQL-002 | Pool, connect, socket, query, and transaction timeouts are bounded | critical | non_compliant | F-004 (related) | evidence: EV-B-004, EV-H-015, EV-B-025 |
| SQL-003 | Transient SQL failures use bounded retry at safe transaction boundaries | critical | non_compliant | F-005 (primary) | evidence: EV-B-038 |
| SQL-004 | Transactions are idempotent or protected by business uniqueness | critical | not_applicable |  | no_writes |
| SQL-005 | Connection pool evicts broken connections and recovers without restart | high | non_compliant | F-006 (related) | evidence: EV-H-014 |
| SQL-006 | Database unavailability affects readiness but not liveness | critical | not_assessed |  | external_configuration_unresolved |
| SQL-007 | Application handles optimistic concurrency and deadlocks | high | not_applicable |  | no_writes |
| SQL-008 | Tests cover connection loss, failover, unknown commit outcome, retry, and recovery | critical | non_compliant | F-008 (related) | evidence: EV-B-063, EV-B-068 |
| SQL-009 | R2DBC connection acquisition, statement execution, and overall operations are bounded | critical | non_compliant | F-004 (primary) | evidence: EV-B-030, EV-B-006, EV-B-025, EV-B-023 |
| SQL-010 | R2DBC pool remotely validates connections and recovers after failover | critical | non_compliant | F-006 (primary) | evidence: EV-H-014, EV-H-015 |
| SQL-011 | Reactive transaction boundaries cover publisher execution and subscription | critical | not_applicable |  | no_writes |
| SQL-012 | Retry handles transient and ambiguous SQL outcomes safely | critical | compliant |  | evidence: EV-B-038, EV-B-020, EV-B-021, EV-B-022 |
| SQL-013 | Cross-store SQL workflows have durable reconciliation | critical | not_applicable |  | no_cross_store_workflow |
| SQL-014 | R2DBC driver and pool behavior are supported and regression-tested | high | non_compliant | F-008 (related) | evidence: EV-A-018, EV-A-019, EV-A-020 |
| SQL-015 | Database readiness checks are bounded and topology-aware | critical | non_compliant | F-001 (primary) | evidence: EV-B-005, EV-H-016, EV-H-015 |
| SQL-016 | R2DBC failover and unknown-outcome behavior is tested | critical | non_compliant | F-008 (related) | evidence: EV-B-063, EV-B-065, EV-B-068 |
| SQL-017 | Read-write connectivity uses the approved failover-group listener | critical | not_assessed |  | external_configuration_unresolved |
| SQL-018 | Read-only listener use is explicitly isolated | high | not_applicable |  | no_mutating_work |
| SQL-019 | Pools recover through listener redirection without restart | critical | non_compliant | F-006 (related) | evidence: EV-H-014 |
| SQL-020 | Tests prove FOG listener failover and ambiguous-commit safety | critical | non_compliant | F-008 (related) | evidence: EV-B-063 |

### jvm-runtime (grounding/dependencies/jvm-runtime-resiliency.md, production_dependency, full)

Controls: 22. compliant 2, non_compliant 0, not_assessed 13, not_applicable 7, accepted_risk 0.

| Control | Title | Severity | Status | Finding | Basis |
|---|---|---|---|---|---|
| JVM-001 | Supported runtime and flag compatibility | critical | compliant |  | evidence: EV-A-003, EV-A-001 |
| JVM-002 | Container awareness | critical | not_assessed |  | assessment_domain_disabled |
| JVM-003 | Heap sizing against total container memory | critical | not_assessed |  | assessment_domain_disabled |
| JVM-004 | Heap stability and leak detection | high | compliant |  | evidence: EV-B-009, EV-B-037 |
| JVM-005 | Garbage collector selection | high | not_assessed |  | assessment_domain_disabled |
| JVM-006 | GC configuration safety | high | not_assessed |  | assessment_domain_disabled |
| JVM-007 | GC observability | medium | not_assessed |  | assessment_domain_disabled |
| JVM-008 | Out-of-memory behavior and diagnostics | critical | not_assessed |  | assessment_domain_disabled |
| JVM-009 | Native and off-heap memory | high | not_assessed |  | assessment_domain_disabled |
| JVM-010 | Thread and executor bounds | critical | not_applicable |  | no_application_thread_pools |
| JVM-011 | Virtual-thread eligibility | high | not_applicable |  | virtual_threads_not_used |
| JVM-012 | Virtual-thread pinning and compatibility | high | not_applicable |  | virtual_threads_not_used |
| JVM-013 | Virtual-thread observability and context | medium | not_applicable |  | virtual_threads_not_used |
| JVM-014 | Safepoints, JIT, and startup | medium | not_assessed |  | external_evidence_required |
| JVM-015 | Graceful shutdown signal handling | critical | not_assessed |  | assessment_domain_disabled |
| JVM-016 | Readiness withdrawal and request draining | critical | not_assessed |  | external_configuration_unresolved |
| JVM-017 | Background work and messaging shutdown | critical | not_applicable |  | request_driven_only |
| JVM-018 | Shutdown hooks and lifecycle ownership | high | not_assessed |  | evidence_insufficient |
| JVM-019 | Forced termination and recovery | critical | not_applicable |  | no_durable_work |
| JVM-020 | Runtime observability baseline | high | not_assessed |  | external_configuration_unresolved |
| JVM-021 | Resource limits and coordinated budgets | critical | not_assessed |  | external_evidence_required |
| JVM-022 | Validation requirements for runtime changes | high | not_applicable |  | no_runtime_change |

### aks-istio (grounding/dependencies/springboot-aks-istio.md, approved_target_platform_capability, repository_verifiable_controls_only)

Controls: 18. compliant 0, non_compliant 4, not_assessed 7, not_applicable 7, accepted_risk 0.

| Control | Title | Severity | Status | Finding | Basis |
|---|---|---|---|---|---|
| AKS-ISTIO-001 | Readiness and liveness responsibilities are separated | critical | not_assessed |  | external_configuration_unresolved |
| AKS-ISTIO-002 | Startup behavior is explicitly modeled | high | not_applicable |  | startup_not_long_running |
| AKS-ISTIO-003 | Health checks represent the actual serving path | critical | not_assessed |  | external_configuration_unresolved |
| AKS-ISTIO-004 | Required companion processes participate in health and lifecycle | high | not_applicable |  | no_companion_process |
| AKS-ISTIO-005 | Workload execution model determines regional failover behavior | critical | not_applicable |  | request_driven_only |
| AKS-ISTIO-006 | Single-active workloads prevent split-brain execution | critical | not_applicable |  | request_driven_only |
| AKS-ISTIO-007 | Application and mesh timeout budgets are coordinated | critical | not_assessed |  | integration_unconfirmed_in_repository |
| AKS-ISTIO-008 | Application and mesh retries do not amplify one another | critical | not_assessed |  | integration_unconfirmed_in_repository |
| AKS-ISTIO-009 | Circuit breaking and connection limits isolate dependencies | high | not_assessed |  | integration_unconfirmed_in_repository |
| AKS-ISTIO-010 | Istio host and application target contracts are consistent | critical | not_applicable |  | no_repository_manifest |
| AKS-ISTIO-011 | Sidecar startup and shutdown dependencies are validated | high | not_assessed |  | integration_unconfirmed_in_repository |
| AKS-ISTIO-012 | Graceful shutdown drains traffic and completes bounded in-flight work | critical | not_assessed |  | external_configuration_unresolved |
| AKS-ISTIO-013 | Regional identity and routing outcomes are observable | medium | non_compliant | F-012 (related) | evidence: EV-H-010, EV-B-025 |
| AKS-ISTIO-014 | Business throughput and stuck-work conditions are observable | high | not_applicable |  | request_driven_only |
| AKS-ISTIO-015 | Fallback paths are independently bounded, durable, and observable | critical | non_compliant | F-002 (related) | evidence: EV-B-025 |
| AKS-ISTIO-016 | Repository-owned workload security avoids embedded credentials and sensitive telemetry | critical | non_compliant | F-011 (primary) | evidence: EV-A-039 |
| AKS-ISTIO-017 | Repository-owned topology and disruption settings are evidence items, not assumed facts | high | not_applicable |  | no_repository_manifest |
| AKS-ISTIO-018 | Fault tests cover proxy, dependency, pod, and ownership transitions | critical | non_compliant | F-008 (related) | evidence: EV-B-063, EV-B-065 |

### Control Results Register

```yaml
control_results:
- control_id: APP-AA-001
  title: One immutable artifact supports both regions
  standard: springboot-aks-active-active-master
  control_severity: high
  category: deployability
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: 'The same artifact serves both regions: no region-aware Java code (count 0) and no region-specific profile or artifact selection; the only region literal is the overridable Config Server URI default, evaluated under APP-CONF-011.'
  inventory_evidence:
  - EV-B-059
  - EV-A-002
  - EV-A-048
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-002
  title: Regional endpoints are externally configured
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: configuration
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-007
  finding_role: related
  health_relation: none
  rationale: db.url is externalized through DbProperties (compliant sub-criterion), but bootstrap.yml hardcodes a dev westus Config Server host as the default of spring.cloud.config.uri. Same root cause as F-007.
  inventory_evidence:
  - EV-A-035
  - EV-A-045
  - EV-B-059
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-003
  title: Local-region dependency affinity is explicit
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: regional-affinity
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: none
  rationale: Regional endpoint values for Azure SQL and the Config Server are delivered externally; repository code has no region selection. Whether normal operation can use a remote-region dependency depends on the unresolved production db.url and CONFIG_SERVER_ENDPOINT.
  inventory_evidence:
  - EV-A-042
  - EV-A-035
  framework_defaults: []
  evidence_gaps:
  - EG-001
  - EG-005
  sub_criteria_not_assessed: []
- control_id: APP-AA-004
  title: Dependency calls have bounded timeouts
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: resilience
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-004
  finding_role: related
  health_relation: none
  rationale: Only the eligibility orchestration has an operation deadline (timeout 5s). Cohort, channel and policy endpoints and statement execution have no repository-owned bound. Same root cause as F-004.
  inventory_evidence:
  - EV-B-030
  - EV-B-023
  - EV-B-025
  - EV-B-004
  framework_defaults:
  - FD-B-001
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-005
  title: Transient failures use bounded retry with backoff
  standard: springboot-aks-active-active-master
  control_severity: high
  category: resilience
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-005
  finding_role: related
  health_relation: none
  rationale: Retry is bounded with exponential backoff (Retry.backoff 3, 2s) but classifies transient conditions by message text and SocketException only, so R2DBC transient exception types and timeouts are never retried. Same root cause as F-005.
  inventory_evidence:
  - EV-B-038
  - EV-B-023
  - EV-B-028
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-006
  title: Repeated failures are isolated
  standard: springboot-aks-active-active-master
  control_severity: high
  category: resilience
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: Azure SQL is the only runtime dependency and the r2dbc-pool bounds concurrency (maxSize 10) and acquisition wait (maxAcquireTime 5s default, acquireRetry 2), so one dependency cannot exhaust request threads.
  inventory_evidence:
  - EV-B-004
  - EV-H-015
  - EV-B-058
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-007
  title: Critical regional dependency failure affects readiness
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: health
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: Repository code and configuration add no readiness contributor; with framework defaults the readiness group holds only readinessState, so readiness stays UP during an Azure SQL outage. Server-delivered management.* provenance is unresolved (CFG-SRC-001). Readiness gating on the shared failover-group listener also requires architecture review (AF-001).
  inventory_evidence:
  - EV-H-010
  - EV-H-011
  - EV-H-016
  framework_defaults:
  - FD-H-005
  - FD-H-007
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: APP-AA-008
  title: Liveness excludes external dependencies
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: health
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: No repository code or configuration places a dependency in liveness; with framework defaults liveness holds only livenessState. Server-delivered management.* provenance is unresolved (CFG-SRC-001). Whether Kubernetes liveness probes target the aggregate /actuator/health (which includes the r2dbc component) is external.
  inventory_evidence:
  - EV-H-010
  - EV-H-016
  framework_defaults:
  - FD-H-007
  - FD-H-008
  - FD-H-016
  evidence_gaps:
  - EG-002
  - EG-004
  sub_criteria_not_assessed: []
- control_id: APP-AA-009
  title: Health checks are bounded and representative
  standard: springboot-aks-active-active-master
  control_severity: high
  category: health
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-001
  finding_role: related
  health_relation: primary
  rationale: The custom r2dbcHealthIndicator calls block() with no timeout; once a connection is acquired, the SELECT 1 execution has no bound. Same root cause as F-001.
  inventory_evidence:
  - EV-B-005
  - EV-H-016
  framework_defaults:
  - FD-H-012
  - FD-H-013
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-010
  title: Application state is region independent
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: state
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: Authoritative state is Azure SQL; in-process Caffeine caches are rebuildable from the database on a miss and no session, mutable static or ThreadLocal state exists.
  inventory_evidence:
  - EV-B-009
  - EV-B-023
  - EV-B-028
  - EV-B-037
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-011
  title: Mutating operations are idempotent
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: consistency
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_mutating_operations
  health_relation: none
  rationale: No operation mutates durable or external state; cache eviction endpoints change in-process state only and are idempotent.
  inventory_evidence:
  - EV-B-018
  - EV-B-013
  - EV-B-014
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-012
  title: Concurrency and conflict behavior is defined
  standard: springboot-aks-active-active-master
  control_severity: high
  category: consistency
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_writes
  health_relation: none
  rationale: No concurrent writes are possible. The repository performs read-only derived queries; save/insert/update/delete counts are 0 and no transaction API is used.
  inventory_evidence:
  - EV-B-020
  - EV-B-021
  - EV-B-022
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-013
  title: Startup tolerates temporary dependency unavailability
  standard: springboot-aks-active-active-master
  control_severity: high
  category: startup
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-007
  finding_role: related
  health_relation: primary
  rationale: 'Azure SQL unavailability at startup is tolerated (warm-ups subscribe without blocking). Config Server unavailability is not handled in a bounded way: fail-fast and retry are not configured, and without a remote db.url the connectionFactory bean fails creation. Same root cause as F-007.'
  inventory_evidence:
  - EV-A-035
  - EV-A-042
  - EV-H-018
  - EV-H-019
  framework_defaults:
  - FD-H-019
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-014
  title: Dependency recovery occurs without restart
  standard: springboot-aks-active-active-master
  control_severity: high
  category: recovery
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: 'Recovery does not need a restart: the pool creates new connections on demand (acquireRetry 2) and recycles connections after maxLifeTime; failed cache-aside loads are not cached, so the next request reloads from the database. Stale-connection eligibility is evaluated under SQL-010 (F-006).'
  inventory_evidence:
  - EV-B-004
  - EV-B-023
  - EV-B-028
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-015
  title: Regional identity is present in telemetry
  standard: springboot-aks-active-active-master
  control_severity: medium
  category: observability
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-012
  finding_role: primary
  health_relation: none
  rationale: Logs carry requestId, uuid and source but no region or instance identity; MDC use count is 0 and no logging pattern or meter tag adds region identity.
  inventory_evidence:
  - EV-H-010
  - EV-B-025
  - EV-B-059
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-016
  title: Failures generate actionable signals
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: observability
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-003
  finding_role: related
  health_relation: none
  rationale: Database failures on the policy path are replaced by NoPolicyConfigException without the original cause and reported as 'No policy config found in db', so an outage is not distinguishable from missing data. Same root cause as F-003.
  inventory_evidence:
  - EV-B-028
  - EV-B-045
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-AA-017
  title: Graceful shutdown and traffic draining are implemented
  standard: springboot-aks-active-active-master
  control_severity: high
  category: lifecycle
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: No repository setting for server.shutdown or the shutdown phase timeout exists; framework defaults (graceful, 30s, readiness REFUSING_TRAFFIC before lifecycle stop) apply only when the server delivers no value. No background work needs draining.
  inventory_evidence:
  - EV-H-010
  - EV-H-011
  - EV-H-026
  framework_defaults:
  - FD-H-020
  - FD-H-021
  - FD-H-022
  evidence_gaps:
  - EG-003
  - EG-004
  sub_criteria_not_assessed: []
- control_id: APP-AA-018
  title: Failure behavior is tested
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: testing
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-008
  finding_role: primary
  health_relation: adjacent
  rationale: 'Tests are unit-level with mocks: no test exercises the 5s timeout, a retry sequence, the health indicator, probe groups, pool recovery, startup with the database unavailable, or graceful shutdown.'
  inventory_evidence:
  - EV-B-063
  - EV-B-065
  - EV-B-068
  - EV-B-061
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-DISC-001
  title: Discovery endpoint and regional selection are configurable
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: service-discovery
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_discovery_client
  health_relation: none
  rationale: No DiscoveryClient or service registry is used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-DISC-002
  title: Critical discovery state participates in readiness
  standard: springboot-aks-active-active-master
  control_severity: high
  category: service-discovery
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_discovery_client
  health_relation: primary
  rationale: No discovery client is used, so no discovery state is critical. Spring Cloud discovery health contributors, if created, do not participate in probe groups by default.
  inventory_evidence: []
  framework_defaults:
  - FD-H-027
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CONF-010
  title: Runtime refresh behavior is defined and safe
  standard: springboot-aks-active-active-master
  control_severity: high
  category: configuration
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: none
  rationale: '@RefreshScope beans exist (QualificationProperties, PolicyApprovedReasonCodesCache) and re-copy values on refresh, but no repository configuration exposes a refresh trigger and pool settings are not refresh-scoped. Server-delivered management.* provenance is unresolved (CFG-SRC-001).'
  inventory_evidence:
  - EV-A-046
  - EV-A-047
  - EV-B-036
  - EV-B-067
  framework_defaults: []
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: APP-REACT-001
  title: Reactive side effects execute once
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: reactive
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_reactive_side_effects
  health_relation: none
  rationale: Reactive chains perform no external or durable side effects; the only side effect is an idempotent in-process cache put.
  inventory_evidence:
  - EV-B-023
  - EV-B-028
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-REACT-002
  title: Reactive business chains avoid detached subscriptions
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: reactive
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: Request-path chains are returned to the caller. The two @PostConstruct subscribe() calls only prime caches; their failures are logged and later requests reload lazily, so no business work is detached.
  inventory_evidence:
  - EV-B-010
  - EV-B-011
  - EV-B-030
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-REACT-003
  title: Reactive error handling preserves failure semantics
  standard: springboot-aks-active-active-master
  control_severity: high
  category: reactive
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-002
  finding_role: primary
  health_relation: none
  rationale: CustomerCohortService.getCustomerCohort turns any repository error into a successful default cohort response.
  inventory_evidence:
  - EV-B-025
  - EV-B-027
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CACHE-001
  title: Cache TTL and refresh intervals are configurable
  standard: springboot-aks-active-active-master
  control_severity: medium
  category: cache
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-009
  finding_role: related
  health_relation: none
  rationale: Neither cache defines a TTL or refresh interval; entries live until per-instance eviction or size eviction. Same root cause as F-009.
  inventory_evidence:
  - EV-B-009
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CACHE-002
  title: Cache size and eviction are configurable and bounded
  standard: springboot-aks-active-active-master
  control_severity: high
  category: cache
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-009
  finding_role: related
  health_relation: none
  rationale: Caches are bounded (maximumSize 10) but the size is a code literal that cannot be tuned. Same root cause as F-009.
  inventory_evidence:
  - EV-B-009
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CACHE-003
  title: Cache contents do not create regional correctness dependency
  standard: springboot-aks-active-active-master
  control_severity: high
  category: cache
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: Cached channel and policy configuration is reloaded from Azure SQL on a miss; correctness does not require pod-local or region-local cache contents.
  inventory_evidence:
  - EV-B-023
  - EV-B-028
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-ACT-001
  title: Actuator exposure is minimized
  standard: springboot-aks-active-active-master
  control_severity: high
  category: management-security
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: Repository files add no actuator exposure (framework default exposes health only). Server-delivered management.* provenance is unresolved (CFG-SRC-001).
  inventory_evidence:
  - EV-H-010
  - EV-H-011
  - EV-H-002
  framework_defaults:
  - FD-H-001
  - FD-H-024
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: APP-ACT-002
  title: Sensitive Actuator endpoints are protected
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: management-security
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: With repository configuration only health is exposed; whether sensitive endpoints are exposed or protected depends on unresolved server-delivered exposure and on ocrr-common-core contents.
  inventory_evidence:
  - EV-H-002
  framework_defaults:
  - FD-H-001
  evidence_gaps:
  - EG-002
  - EG-007
  sub_criteria_not_assessed: []
- control_id: APP-ACT-003
  title: Health details avoid sensitive disclosure
  standard: springboot-aks-active-active-master
  control_severity: medium
  category: management-security
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: show-details defaults to never, which hides the r2dbc DOWN exception text; a server-delivered show-details value would expose it. Server-delivered management.* provenance is unresolved (CFG-SRC-001).
  inventory_evidence:
  - EV-B-005
  framework_defaults:
  - FD-H-004
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: APP-LOG-001
  title: Credentials and sensitive payment data are not logged
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: logging-security
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: evidence_insufficient
  health_relation: none
  rationale: No credential, connection string or payment field is logged in cited code (pool settings log excludes the URL). Identifier logging (customer uuid, orderId) depends on a data-classification decision that is not available.
  inventory_evidence:
  - EV-B-004
  - EV-B-025
  - EV-B-030
  framework_defaults: []
  evidence_gaps:
  - EG-014
  - EG-007
  sub_criteria_not_assessed: []
- control_id: APP-LOG-002
  title: Sensitive objects are masked during serialization
  standard: springboot-aks-active-active-master
  control_severity: high
  category: logging-security
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: none
  rationale: DbProperties binds db.username and db.password; serialization exposure through actuator configprops/env depends on unresolved exposure configuration.
  inventory_evidence:
  - EV-A-045
  framework_defaults: []
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: APP-WEB-001
  title: Exception advice matches servlet or reactive model
  standard: springboot-aks-active-active-master
  control_severity: high
  category: web-error-handling
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-003
  finding_role: related
  health_relation: none
  rationale: The @RestControllerAdvice uses the reactive request type, but TimeoutException, IllegalArgumentException and R2DBC errors have no handler and fall through to the framework default 500. Same root cause as F-003.
  inventory_evidence:
  - EV-B-045
  - EV-B-039
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-WEB-002
  title: Dependency failures map to stable caller-visible semantics
  standard: springboot-aks-active-active-master
  control_severity: high
  category: web-error-handling
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-003
  finding_role: primary
  health_relation: none
  rationale: Database outages on the channel and policy paths surface as 500 'No ... config found in db', the eligibility timeout surfaces as an unmapped 500, and the policy path drops the cause.
  inventory_evidence:
  - EV-B-028
  - EV-B-023
  - EV-B-044
  - EV-B-045
  - EV-B-039
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CONF-011
  title: Spring Cloud Config bootstrap has bounded fail-fast behavior
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: configuration-bootstrap
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-007
  finding_role: primary
  health_relation: adjacent
  rationale: bootstrap.yml defaults spring.cloud.config.uri to a dev westus Config Server host and sets no fail-fast, retry or request timeout keys; spring-retry is not declared.
  inventory_evidence:
  - EV-A-035
  - EV-A-025
  - EV-A-050
  framework_defaults:
  - FD-H-019
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CONF-012
  title: Required configuration properties have validated invariants
  standard: springboot-aks-active-active-master
  control_severity: high
  category: configuration-bootstrap
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: evidence_insufficient
  health_relation: none
  rationale: No @Validated constraints guard db.* or pool keys. A missing db.url fails bean creation at startup; whether out-of-range pool values reach the pool depends on r2dbc-pool builder assertions that were not verified.
  inventory_evidence:
  - EV-A-041
  - EV-A-045
  - EV-B-055
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CONF-013
  title: Bound resiliency properties are actually consumed
  standard: springboot-aks-active-active-master
  control_severity: high
  category: configuration
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: Every declared pool resiliency key (poolInitialSize, poolMaxSize, maxIdleTime, maxAcquireTimeSeconds, maxCreateConnectionTimeSeconds, maxLifeTimeMinutes) is applied to the ConnectionPoolConfiguration builder.
  inventory_evidence:
  - EV-A-041
  - EV-A-043
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-HTTP-001
  title: Blocking dependency and SDK calls are isolated
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: dependency-client
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-001
  finding_role: related
  health_relation: adjacent
  rationale: The only blocking call in src/main is block() inside the custom health indicator, which runs on the shared boundedElastic scheduler through the reactive health adapter. Same root cause as F-001.
  inventory_evidence:
  - EV-B-005
  framework_defaults:
  - FD-H-012
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-HTTP-002
  title: Dependencies use isolated client pools and timeout profiles
  standard: springboot-aks-active-active-master
  control_severity: high
  category: http-client
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: single_downstream_dependency
  health_relation: none
  rationale: Only one runtime downstream dependency (Azure SQL) exists; the Config Server is contacted at bootstrap only and no outbound HTTP client is used.
  inventory_evidence:
  - EV-A-011
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-HTTP-003
  title: Retry classification covers transient conditions and server guidance
  standard: springboot-aks-active-active-master
  control_severity: high
  category: http-client
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_http_client
  health_relation: none
  rationale: No HTTP client or HTTP retry exists (http-client declared_only_dependency).
  inventory_evidence:
  - EV-A-011
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-HTTP-004
  title: Authentication recovery is sequenced inside retry
  standard: springboot-aks-active-active-master
  control_severity: high
  category: http-client
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_token_authentication
  health_relation: none
  rationale: No token-authenticated outbound calls exist.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-HTTP-005
  title: Shared global dependency failure does not drain all regions
  standard: springboot-aks-active-active-master
  control_severity: high
  category: health
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: No shared dependency is placed in readiness by repository configuration; the clientConfigServer indicator makes no remote call. Server-delivered management.* provenance is unresolved (CFG-SRC-001). Readiness use of the shared failover-group listener is routed to architecture review (AF-001).
  inventory_evidence:
  - EV-H-010
  framework_defaults:
  - FD-H-018
  - FD-H-007
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: APP-TOKEN-001
  title: Token acquisition has bounded last-known-good fallback
  standard: springboot-aks-active-active-master
  control_severity: high
  category: authentication-resilience
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_token_acquisition
  health_relation: none
  rationale: No OAuth token acquisition exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-TOKEN-002
  title: Token refresh is concurrency safe
  standard: springboot-aks-active-active-master
  control_severity: high
  category: authentication-resilience
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_token_cache
  health_relation: none
  rationale: No token cache exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-STATE-001
  title: Durable workflow state transitions are ordered and observable
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: durable-state
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_durable_workflow_state
  health_relation: none
  rationale: No workflow status is persisted. The repository performs read-only derived queries; save/insert/update/delete counts are 0 and no transaction API is used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-STATE-002
  title: Retry exhaustion reaches a durable terminal state
  standard: springboot-aks-active-active-master
  control_severity: high
  category: durable-state
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_durable_workflow_state
  health_relation: none
  rationale: Retries wrap read-only queries; no durable work exists.
  inventory_evidence:
  - EV-B-038
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-ASYNC-001
  title: Async infrastructure is explicitly enabled
  standard: springboot-aks-active-active-master
  control_severity: high
  category: async-execution
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_async
  health_relation: none
  rationale: '@Async is not used.'
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-ASYNC-002
  title: Executor capacity, rejection, and blocking behavior are bounded
  standard: springboot-aks-active-active-master
  control_severity: high
  category: async-execution
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_custom_executor
  health_relation: none
  rationale: No custom executor or scheduler exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-KAFKA-001
  title: Consumer startup is region-role controlled
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: messaging
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: kafka_not_used
  health_relation: none
  rationale: Kafka is not used (registry and pattern scan count 0; context dependency_expectations.confluent-kafka not_expected).
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-KAFKA-002
  title: Consumer acknowledgment follows successful processing
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: messaging
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: kafka_not_used
  health_relation: none
  rationale: Kafka is not used (registry and pattern scan count 0; context dependency_expectations.confluent-kafka not_expected).
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-KAFKA-003
  title: Consumer errors have finite retry and dead-letter routing
  standard: springboot-aks-active-active-master
  control_severity: high
  category: messaging
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: kafka_not_used
  health_relation: none
  rationale: Kafka is not used (registry and pattern scan count 0; context dependency_expectations.confluent-kafka not_expected).
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-KAFKA-004
  title: Consumer lag and assignment are observable
  standard: springboot-aks-active-active-master
  control_severity: high
  category: messaging
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: kafka_not_used
  health_relation: none
  rationale: Kafka is not used (registry and pattern scan count 0; context dependency_expectations.confluent-kafka not_expected).
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-KAFKA-005
  title: Producer delivery is awaited and durable
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: messaging
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: kafka_not_used
  health_relation: none
  rationale: Kafka is not used (registry and pattern scan count 0; context dependency_expectations.confluent-kafka not_expected).
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-KAFKA-006
  title: Kafka records carry stable dedupe identity
  standard: springboot-aks-active-active-master
  control_severity: high
  category: messaging
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: kafka_not_used
  health_relation: none
  rationale: Kafka is not used (registry and pattern scan count 0; context dependency_expectations.confluent-kafka not_expected).
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-KAFKA-007
  title: Bound Kafka client properties are applied
  standard: springboot-aks-active-active-master
  control_severity: high
  category: messaging
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: kafka_not_used
  health_relation: none
  rationale: Kafka is not used (registry and pattern scan count 0; context dependency_expectations.confluent-kafka not_expected).
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CACHE-004
  title: Cache loading coalesces concurrent misses
  standard: springboot-aks-active-active-master
  control_severity: high
  category: cache
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-010
  finding_role: primary
  health_relation: none
  rationale: Cache-aside loads use getIfPresent followed by put after the query completes, with no loader or in-flight sharing, so concurrent misses each query the database (with retries).
  inventory_evidence:
  - EV-B-023
  - EV-B-028
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CACHE-005
  title: Refresh and warm-up are protected during degradation
  standard: springboot-aks-active-active-master
  control_severity: high
  category: cache
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: adjacent
  rationale: Warm-up runs once per startup; the channel warm-up has no retry and the policy warm-up uses the bounded 3-attempt retry. No periodic refresh repeatedly calls a failing database.
  inventory_evidence:
  - EV-H-018
  - EV-H-019
  - EV-H-020
  - EV-H-021
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CACHE-006
  title: Cache null and stale semantics are explicit
  standard: springboot-aks-active-active-master
  control_severity: high
  category: cache
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-009
  finding_role: primary
  health_relation: none
  rationale: Remote configuration is cached without expiry or refresh; staleness is bounded only by a manual per-instance DELETE. Empty results are not cached (explicit).
  inventory_evidence:
  - EV-B-009
  - EV-B-014
  - EV-B-023
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-HEALTH-001
  title: Health contributor identifiers are verified
  standard: springboot-aks-active-active-master
  control_severity: high
  category: health
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: Repository configuration defines no custom health groups (framework validate-group-membership defaults to true). Server-delivered management.* provenance is unresolved (CFG-SRC-001).
  inventory_evidence:
  - EV-H-010
  - EV-H-011
  framework_defaults:
  - FD-H-025
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: APP-HEALTH-002
  title: Health state updates after recovery
  standard: springboot-aks-active-active-master
  control_severity: high
  category: health
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_cached_health_state
  health_relation: primary
  rationale: 'No repository-owned cached health state exists: r2dbcHealthIndicator runs its query on every call. The framework clientConfigServer indicator caches only local property-source names.'
  inventory_evidence:
  - EV-B-005
  framework_defaults:
  - FD-H-018
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-API-001
  title: State-changing endpoints use safe methods and authorization
  standard: springboot-aks-active-active-master
  control_severity: high
  category: api-security
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: evidence_insufficient
  health_relation: none
  rationale: Cache administration uses DELETE (safe-method sub-criterion compliant) and GET /cache/show/* is read-only, but no authorization is visible in the repository. ocrr-common-core may contribute WebFilters and the ingress path is unknown, so authorization cannot be established either way.
  inventory_evidence:
  - EV-B-013
  - EV-B-014
  framework_defaults: []
  evidence_gaps:
  - EG-007
  - EG-009
  sub_criteria_not_assessed: []
- control_id: APP-SUPPLY-001
  title: Shared dependency upgrades have regression tests
  standard: springboot-aks-active-active-master
  control_severity: medium
  category: dependency-governance
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-008
  finding_role: related
  health_relation: none
  rationale: The Spring Boot parent BOM and the shared ocrr-common-core models can change data-access and resilience behavior, and no integration or regression test covers the R2DBC path. Same root cause as F-008.
  inventory_evidence:
  - EV-A-001
  - EV-A-004
  - EV-B-063
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-SUPPLY-002
  title: Runtime base image is immutable
  standard: springboot-aks-active-active-master
  control_severity: high
  category: supply-chain
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: none
  rationale: A Dockerfile exists but container_build is disabled in assessment scope (presence only).
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed: []
- control_id: APP-OBS-001
  title: Trace export and correlation are operationally complete
  standard: springboot-aks-active-active-master
  control_severity: medium
  category: observability
  status: not_assessed
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: evidence_insufficient
  health_relation: none
  rationale: micrometer-tracing with the OTel bridge is declared with no exporter dependency in the repository; ocrr-common-core contents and server-delivered tracing keys are unresolved.
  inventory_evidence:
  - EV-A-008
  - EV-A-010
  framework_defaults: []
  evidence_gaps:
  - EG-007
  - EG-002
  sub_criteria_not_assessed: []
- control_id: APP-CONF-014
  title: Operationally variable constants are externalized or documented
  standard: springboot-aks-active-active-master
  control_severity: low
  category: configuration-hygiene
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_partner_constants
  health_relation: none
  rationale: No partner contract constants exist. The hard-coded timeout and retry constants are evaluated under SQL-009 (F-004).
  inventory_evidence:
  - EV-B-006
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-WORKLOAD-001
  title: Workload failover model matches its execution model
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: workload-model
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: request_driven_only
  health_relation: none
  rationale: 'The workload is request-driven only: no @Scheduled, @Async, executors, runners, polling, batch or messaging consumers exist; startup cache warm-ups are not business work.'
  inventory_evidence:
  - EV-B-001
  - EV-A-048
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-WORKLOAD-002
  title: Single-active workload activation is fail-safe
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: workload-model
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: request_driven_only
  health_relation: none
  rationale: 'No work requires single-region ownership. The workload is request-driven only: no @Scheduled, @Async, executors, runners, polling, batch or messaging consumers exist; startup cache warm-ups are not business work.'
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-SCHED-001
  title: Scheduled work uses distributed ownership
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: scheduler
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_scheduler
  health_relation: none
  rationale: No scheduled work exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-SCHED-002
  title: Scheduled reprocessing atomically claims and completes work
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: scheduler
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_scheduler
  health_relation: none
  rationale: No reprocessor exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-BATCH-001
  title: Batch exit status reflects terminal completion
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: batch
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_batch
  health_relation: none
  rationale: Not a batch application.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-BATCH-002
  title: Batch runs have durable idempotent run identity
  standard: springboot-aks-active-active-master
  control_severity: high
  category: batch
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_batch
  health_relation: none
  rationale: Not a batch application.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-BATCH-003
  title: Business output is durable before success
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: batch-output
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_batch
  health_relation: none
  rationale: No job output is produced.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-BATCH-004
  title: Large result sets are streamed or bounded
  standard: springboot-aks-active-active-master
  control_severity: high
  category: batch-memory
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_batch
  health_relation: none
  rationale: No batch job reads result sets.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-FIN-001
  title: Irreversible financial effects follow a durable intent boundary
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: financial-integrity
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_financial_effect
  health_relation: none
  rationale: The service computes refund eligibility decisions only; it executes no financial effect (approved context external_side_effects present false).
  inventory_evidence:
  - EV-B-018
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-FIN-002
  title: Partial financial workflows define compensation and reconciliation
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: financial-integrity
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_financial_effect
  health_relation: none
  rationale: No workflow spans a provider and durable stores.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-FIN-003
  title: Payment identity is stable across retries and regions
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: financial-integrity
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_financial_effect
  health_relation: none
  rationale: No financial operation is executed or retried by this service.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-FIN-004
  title: Synthetic success is backed by durable recoverable state
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: financial-integrity
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_financial_effect
  health_relation: none
  rationale: No synthetic or deferred approval is persisted or executed; degraded decisions from the cohort default are evaluated under F-002.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-DB-001
  title: Reactive database transaction boundaries are effective
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: database-consistency
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_writes
  health_relation: none
  rationale: No related reactive writes exist. The repository performs read-only derived queries; save/insert/update/delete counts are 0 and no transaction API is used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-DB-003
  title: Cross-store writes have reconciliation
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: database-consistency
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_writes
  health_relation: none
  rationale: No operation writes multiple stores. The repository performs read-only derived queries; save/insert/update/delete counts are 0 and no transaction API is used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CORRECT-001
  title: Reactive contracts never return null
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: correctness
  status: compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: Cited reactive service and controller methods return Mono/Flux values or Mono.error; no null return appears in the cited request paths.
  inventory_evidence:
  - EV-B-015
  - EV-B-016
  - EV-B-017
  - EV-B-018
  - EV-B-023
  - EV-B-025
  - EV-B-028
  - EV-B-030
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-CORRECT-002
  title: Required business-data failures cannot silently default
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: correctness
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-002
  finding_role: related
  health_relation: none
  rationale: A cohort lookup failure becomes default cohort data (Low, zero metrics) and the eligibility decision continues. Same root cause as F-002.
  inventory_evidence:
  - EV-B-025
  - EV-B-030
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-FALLBACK-001
  title: Fallback paths are independently reliable and observable
  standard: springboot-aks-active-active-master
  control_severity: critical
  category: fallback
  status: non_compliant
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-002
  finding_role: related
  health_relation: none
  rationale: The default-cohort fallback is indistinguishable from a real cohort to callers (no flag, status or metric). Same root cause as F-002.
  inventory_evidence:
  - EV-B-025
  - EV-B-027
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-OBS-002
  title: Business throughput and stuck work are observable
  standard: springboot-aks-active-active-master
  control_severity: high
  category: observability
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: request_driven_only
  health_relation: adjacent
  rationale: No batch, scheduler or reprocessor exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-OBS-003
  title: Correlation propagates across durable and external boundaries
  standard: springboot-aks-active-active-master
  control_severity: high
  category: observability
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_external_boundary
  health_relation: none
  rationale: No durable or outbound boundary exists beyond the database read; the service publishes no events and calls no HTTP dependency.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-ENDPOINT-001
  title: Durable work stores logical destinations, not stale physical endpoints
  standard: springboot-aks-active-active-master
  control_severity: high
  category: regional-affinity
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_durable_destinations
  health_relation: none
  rationale: No durable record stores destination URLs.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: APP-PROC-001
  title: Required companion processes participate in health and lifecycle
  standard: springboot-aks-active-active-master
  control_severity: high
  category: process-model
  status: not_applicable
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: single_process
  health_relation: primary
  rationale: One Java process; no ProcessBuilder, supervisor or companion process exists in enabled-domain evidence.
  inventory_evidence:
  - EV-B-001
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-001
  title: JDBC connection string is deployment-injected and points to the regional/listener endpoint
  standard: azure-sql
  control_severity: critical
  category: configuration
  status: not_assessed
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: none
  rationale: The code externalizes db.url through DbProperties and builds no URL itself (compliant sub-criterion). The production value is server-delivered and unresolved; CSF-001 is customer-stated context only. The local-profile dev host in application-local.yml is scoped to profile local and is not the production read-write path.
  inventory_evidence:
  - EV-A-042
  - EV-A-045
  - EV-A-039
  framework_defaults: []
  evidence_gaps:
  - EG-001
  - EG-005
  sub_criteria_not_assessed: []
- control_id: SQL-002
  title: Pool, connect, socket, query, and transaction timeouts are bounded
  standard: azure-sql
  control_severity: critical
  category: resilience
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-004
  finding_role: related
  health_relation: none
  rationale: Pool acquisition is bounded (5s default) and the driver connect timeout defaults to 30s, but no statement, query or overall operation timeout exists outside the eligibility orchestration. Same root cause as F-004 (SQL-009 primary).
  inventory_evidence:
  - EV-B-004
  - EV-H-015
  - EV-B-025
  framework_defaults:
  - FD-B-001
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-003
  title: Transient SQL failures use bounded retry at safe transaction boundaries
  standard: azure-sql
  control_severity: critical
  category: resilience
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-005
  finding_role: primary
  health_relation: none
  rationale: Retry wraps idempotent reads, but transient classification ignores R2DBC transient and timeout exception types.
  inventory_evidence:
  - EV-B-038
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-004
  title: Transactions are idempotent or protected by business uniqueness
  standard: azure-sql
  control_severity: critical
  category: consistency
  status: not_applicable
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_writes
  health_relation: none
  rationale: No transactions or writes exist. The repository performs read-only derived queries; save/insert/update/delete counts are 0 and no transaction API is used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-005
  title: Connection pool evicts broken connections and recovers without restart
  standard: azure-sql
  control_severity: high
  category: recovery
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-006
  finding_role: related
  health_relation: none
  rationale: No connection validation is configured, so broken pooled connections are detected only when a query fails. Same root cause as F-006 (SQL-010 primary).
  inventory_evidence:
  - EV-H-014
  framework_defaults:
  - FD-B-002
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-006
  title: Database unavailability affects readiness but not liveness
  standard: azure-sql
  control_severity: critical
  category: health
  status: not_assessed
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: The r2dbc component is in aggregate health only; readiness and liveness hold availability state only under framework defaults. Server-delivered management.* provenance is unresolved (CFG-SRC-001). Readiness gating on the shared listener is routed to architecture review (AF-001).
  inventory_evidence:
  - EV-H-016
  - EV-H-010
  framework_defaults:
  - FD-H-007
  - FD-H-009
  evidence_gaps:
  - EG-002
  - EG-004
  sub_criteria_not_assessed: []
- control_id: SQL-007
  title: Application handles optimistic concurrency and deadlocks
  standard: azure-sql
  control_severity: high
  category: consistency
  status: not_applicable
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_writes
  health_relation: none
  rationale: No writes; optimistic concurrency and deadlock handling do not apply. The repository performs read-only derived queries; save/insert/update/delete counts are 0 and no transaction API is used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-008
  title: Tests cover connection loss, failover, unknown commit outcome, retry, and recovery
  standard: azure-sql
  control_severity: critical
  category: testing
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-008
  finding_role: related
  health_relation: none
  rationale: No test covers connection loss, failover, retry execution or recovery. Same root cause as F-008.
  inventory_evidence:
  - EV-B-063
  - EV-B-068
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-009
  title: R2DBC connection acquisition, statement execution, and overall operations are bounded
  standard: azure-sql
  control_severity: critical
  category: resilience
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-004
  finding_role: primary
  health_relation: none
  rationale: Only the eligibility orchestration has a deadline (hard-coded 5s); other database paths and statement execution are unbounded, and the hard-coded retry schedule is not aligned with the deadline.
  inventory_evidence:
  - EV-B-030
  - EV-B-006
  - EV-B-025
  - EV-B-023
  - EV-B-004
  framework_defaults:
  - FD-B-001
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-010
  title: R2DBC pool remotely validates connections and recovers after failover
  standard: azure-sql
  control_severity: critical
  category: recovery
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-006
  finding_role: primary
  health_relation: adjacent
  rationale: The pool sets no validationQuery or validationDepth (library default LOCAL, no remote validation, maxValidationTime unbounded).
  inventory_evidence:
  - EV-H-014
  - EV-H-015
  framework_defaults:
  - FD-B-002
  - FD-B-003
  evidence_gaps:
  - EG-013
  sub_criteria_not_assessed: []
- control_id: SQL-011
  title: Reactive transaction boundaries cover publisher execution and subscription
  standard: azure-sql
  control_severity: critical
  category: consistency
  status: not_applicable
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_writes
  health_relation: none
  rationale: No reactive transactions exist. The repository performs read-only derived queries; save/insert/update/delete counts are 0 and no transaction API is used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-012
  title: Retry handles transient and ambiguous SQL outcomes safely
  standard: azure-sql
  control_severity: critical
  category: resilience
  status: compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: Retries are limited to classified conditions and wrap idempotent reads only; no commit exists, so no ambiguous commit outcome can be retried.
  inventory_evidence:
  - EV-B-038
  - EV-B-020
  - EV-B-021
  - EV-B-022
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-013
  title: Cross-store SQL workflows have durable reconciliation
  standard: azure-sql
  control_severity: critical
  category: consistency
  status: not_applicable
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_cross_store_workflow
  health_relation: none
  rationale: No cross-store workflow exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-014
  title: R2DBC driver and pool behavior are supported and regression-tested
  standard: azure-sql
  control_severity: high
  category: compatibility
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-008
  finding_role: related
  health_relation: none
  rationale: r2dbc-mssql and r2dbc-pool are pinned to 1.0.0.RELEASE while spring-data-r2dbc follows the Boot BOM, and no regression test covers driver or pool failover, timeout or recovery behavior. Support status of the pinned versions is not asserted. Same root cause as F-008.
  inventory_evidence:
  - EV-A-018
  - EV-A-019
  - EV-A-020
  framework_defaults: []
  evidence_gaps:
  - EG-011
  sub_criteria_not_assessed: []
- control_id: SQL-015
  title: Database readiness checks are bounded and topology-aware
  standard: azure-sql
  control_severity: critical
  category: health
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-001
  finding_role: primary
  health_relation: primary
  rationale: The database health check (SELECT 1 with block() and no timeout) is unbounded. Readiness and liveness participation is not_assessed (management.* unresolved).
  inventory_evidence:
  - EV-B-005
  - EV-H-016
  - EV-H-015
  framework_defaults:
  - FD-H-009
  - FD-H-012
  - FD-H-013
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed:
  - participation in liveness (management.* unresolved)
  - readiness gating justification (AF-001)
- control_id: SQL-016
  title: R2DBC failover and unknown-outcome behavior is tested
  standard: azure-sql
  control_severity: critical
  category: testing
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-008
  finding_role: related
  health_relation: none
  rationale: No test demonstrates bounded failure, pool recovery, retry or restoration without restart for the R2DBC path. Same root cause as F-008.
  inventory_evidence:
  - EV-B-063
  - EV-B-065
  - EV-B-068
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-017
  title: Read-write connectivity uses the approved failover-group listener
  standard: azure-sql
  control_severity: critical
  category: connectivity
  status: not_assessed
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: none
  rationale: Applicable (target connectivity failover_group_listener). The repository constructs no hostname for production; the production endpoint is server-delivered and unresolved. CSF-001 states server-specific hosts but is customer-stated context, not repository evidence. The local-profile dev host is scoped to profile local.
  inventory_evidence:
  - EV-A-042
  - EV-A-039
  framework_defaults: []
  evidence_gaps:
  - EG-001
  - EG-005
  - EG-006
  sub_criteria_not_assessed: []
- control_id: SQL-018
  title: Read-only listener use is explicitly isolated
  standard: azure-sql
  control_severity: high
  category: connectivity-and-consistency
  status: not_applicable
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_mutating_work
  health_relation: none
  rationale: The application performs no mutating or read-after-write work, so read-only listener routing cannot misroute mutating work; no applicationIntent option is set in code.
  inventory_evidence:
  - EV-B-004
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: SQL-019
  title: Pools recover through listener redirection without restart
  standard: azure-sql
  control_severity: critical
  category: recovery
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-006
  finding_role: related
  health_relation: none
  rationale: Redirected-listener recovery depends on stale-connection eviction; the pool performs no remote validation, so connections broken by failover stay eligible until a query fails. Same root cause as F-006. Listener usage itself is not_assessed (EG-005).
  inventory_evidence:
  - EV-H-014
  framework_defaults:
  - FD-B-002
  evidence_gaps:
  - EG-005
  - EG-006
  sub_criteria_not_assessed:
  - production endpoint is the failover-group listener (EG-005)
- control_id: SQL-020
  title: Tests prove FOG listener failover and ambiguous-commit safety
  standard: azure-sql
  control_severity: critical
  category: testing
  status: non_compliant
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: F-008
  finding_role: related
  health_relation: none
  rationale: No test covers listener failover, stale-pool eviction or bounded reconnect. Same root cause as F-008.
  inventory_evidence:
  - EV-B-063
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: JVM-001
  title: Supported runtime and flag compatibility
  standard: jvm-runtime
  control_severity: critical
  category: runtime-compatibility
  status: compliant
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: java.version 17 is declared explicitly and is supported by Spring Boot 3.5.3; no JVM flags, agents or preview features appear in enabled-domain files. The container base image is in a disabled domain (sub-criterion not_assessed).
  inventory_evidence:
  - EV-A-003
  - EV-A-001
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed:
  - container base image (container_build disabled)
- control_id: JVM-002
  title: Container awareness
  standard: jvm-runtime
  control_severity: critical
  category: container-awareness
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: none
  rationale: No container-support or processor-count flag appears in enabled-domain files; effective JVM options live in disabled-domain artifacts or the platform.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed: []
- control_id: JVM-003
  title: Heap sizing against total container memory
  standard: jvm-runtime
  control_severity: critical
  category: memory-sizing
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: none
  rationale: No heap sizing appears in enabled-domain files; container and runtime declarations are in disabled domains.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed: []
- control_id: JVM-004
  title: Heap stability and leak detection
  standard: jvm-runtime
  control_severity: high
  category: memory-stability
  status: compliant
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  health_relation: none
  rationale: Caches are bounded (maximumSize 10); no unbounded collection, queue, ThreadLocal or retained request context exists in cited code.
  inventory_evidence:
  - EV-B-009
  - EV-B-037
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: JVM-005
  title: Garbage collector selection
  standard: jvm-runtime
  control_severity: high
  category: garbage-collection
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: none
  rationale: The collector is relied on by default; JVM options are outside enabled-domain evidence.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed: []
- control_id: JVM-006
  title: GC configuration safety
  standard: jvm-runtime
  control_severity: high
  category: garbage-collection
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: none
  rationale: No GC flags in enabled-domain files; JVM options are outside enabled-domain evidence.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed: []
- control_id: JVM-007
  title: GC observability
  standard: jvm-runtime
  control_severity: medium
  category: observability
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: none
  rationale: GC logging configuration is outside enabled-domain evidence.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed: []
- control_id: JVM-008
  title: Out-of-memory behavior and diagnostics
  standard: jvm-runtime
  control_severity: critical
  category: failure-behavior
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: none
  rationale: OOM flags and dump paths are outside enabled-domain evidence.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed: []
- control_id: JVM-009
  title: Native and off-heap memory
  standard: jvm-runtime
  control_severity: high
  category: native-memory
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: none
  rationale: Netty direct buffers are used by WebFlux and r2dbc-mssql; MaxDirectMemorySize and RSS observation are outside enabled-domain evidence.
  inventory_evidence:
  - EV-A-011
  - EV-A-019
  framework_defaults: []
  evidence_gaps:
  - EG-008
  - EG-002
  sub_criteria_not_assessed: []
- control_id: JVM-010
  title: Thread and executor bounds
  standard: jvm-runtime
  control_severity: critical
  category: concurrency
  status: not_applicable
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_application_thread_pools
  health_relation: none
  rationale: The application creates no platform-thread pool, scheduler or queue.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: JVM-011
  title: Virtual-thread eligibility
  standard: jvm-runtime
  control_severity: high
  category: concurrency
  status: not_applicable
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: virtual_threads_not_used
  health_relation: none
  rationale: Virtual threads are not enabled or proposed in repository files.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: JVM-012
  title: Virtual-thread pinning and compatibility
  standard: jvm-runtime
  control_severity: high
  category: concurrency
  status: not_applicable
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: virtual_threads_not_used
  health_relation: none
  rationale: Virtual threads are not used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: JVM-013
  title: Virtual-thread observability and context
  standard: jvm-runtime
  control_severity: medium
  category: observability
  status: not_applicable
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: virtual_threads_not_used
  health_relation: none
  rationale: Virtual threads are not used.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: JVM-014
  title: Safepoints, JIT, and startup
  standard: jvm-runtime
  control_severity: medium
  category: startup
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_evidence_required
  health_relation: primary
  rationale: Startup work is non-blocking (warm-ups subscribe) and readiness is not gated by warm-up; startup-probe budget and startup duration evidence are external.
  inventory_evidence:
  - EV-H-018
  - EV-H-019
  - EV-H-026
  framework_defaults:
  - FD-H-023
  evidence_gaps:
  - EG-004
  sub_criteria_not_assessed: []
- control_id: JVM-015
  title: Graceful shutdown signal handling
  standard: jvm-runtime
  control_severity: critical
  category: lifecycle
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: assessment_domain_disabled
  health_relation: primary
  rationale: The entrypoint is in the Dockerfile, which is presence-only because container_build is disabled.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-008
  sub_criteria_not_assessed: []
- control_id: JVM-016
  title: Readiness withdrawal and request draining
  standard: jvm-runtime
  control_severity: critical
  category: health
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: Framework behavior publishes REFUSING_TRAFFIC before lifecycle stop (repository adds no override), but server.shutdown and the phase timeout are unresolved server-delivered keys and the termination grace period is external.
  inventory_evidence:
  - EV-H-010
  - EV-H-026
  framework_defaults:
  - FD-H-020
  - FD-H-021
  - FD-H-022
  evidence_gaps:
  - EG-003
  - EG-004
  sub_criteria_not_assessed: []
- control_id: JVM-017
  title: Background work and messaging shutdown
  standard: jvm-runtime
  control_severity: critical
  category: lifecycle
  status: not_applicable
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: request_driven_only
  health_relation: primary
  rationale: 'The workload is request-driven only: no @Scheduled, @Async, executors, runners, polling, batch or messaging consumers exist; startup cache warm-ups are not business work.'
  inventory_evidence:
  - EV-B-001
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: JVM-018
  title: Shutdown hooks and lifecycle ownership
  standard: jvm-runtime
  control_severity: high
  category: lifecycle
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: evidence_insufficient
  health_relation: primary
  rationale: The repository registers no explicit cleanup; the ConnectionPool relies on Spring's inferred close method, which was not verified at runtime.
  inventory_evidence:
  - EV-B-004
  framework_defaults: []
  evidence_gaps:
  - EG-013
  sub_criteria_not_assessed: []
- control_id: JVM-019
  title: Forced termination and recovery
  standard: jvm-runtime
  control_severity: critical
  category: recovery
  status: not_applicable
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_durable_work
  health_relation: adjacent
  rationale: No durable, non-idempotent or externally visible work can be in flight; requests are read-only decisions.
  inventory_evidence:
  - EV-B-018
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: JVM-020
  title: Runtime observability baseline
  standard: jvm-runtime
  control_severity: high
  category: observability
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: none
  rationale: micrometer-registry-prometheus is on the runtime classpath (JVM metrics auto-configured), but metric endpoint exposure is unresolved.
  inventory_evidence:
  - EV-A-009
  - EV-H-003
  framework_defaults:
  - FD-H-024
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: JVM-021
  title: Resource limits and coordinated budgets
  standard: jvm-runtime
  control_severity: critical
  category: budget-coordination
  status: not_assessed
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_evidence_required
  health_relation: adjacent
  rationale: Adjacent budgets (caller timeout, termination grace, startup-probe budget) are external, so the repository 5s deadline and shutdown defaults cannot be compared with them.
  inventory_evidence:
  - EV-B-030
  framework_defaults: []
  evidence_gaps:
  - EG-004
  - EG-009
  sub_criteria_not_assessed: []
- control_id: JVM-022
  title: Validation requirements for runtime changes
  standard: jvm-runtime
  control_severity: high
  category: testing
  status: not_applicable
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_runtime_change
  health_relation: adjacent
  rationale: No runtime flag, memory, GC, concurrency or lifecycle change is evidenced in the assessed snapshot.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-001
  title: Readiness and liveness responsibilities are separated
  standard: aks-istio
  control_severity: critical
  category: health
  status: not_assessed
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: 'Application side: no dependency is placed in liveness by code; with framework defaults liveness and readiness are distinct availability-state signals and readiness withdraws only on shutdown. Server-delivered management.* provenance is unresolved (CFG-SRC-001). Probe targets are manifest-only sub-criteria.'
  inventory_evidence:
  - EV-H-010
  - EV-H-016
  framework_defaults:
  - FD-H-005
  - FD-H-006
  - FD-H-007
  evidence_gaps:
  - EG-002
  - EG-012
  sub_criteria_not_assessed:
  - readinessProbe/livenessProbe targets (manifest-only)
- control_id: AKS-ISTIO-002
  title: Startup behavior is explicitly modeled
  standard: aks-istio
  control_severity: high
  category: lifecycle
  status: not_applicable
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: none
  finding_role: not_applicable
  status_reason: startup_not_long_running
  health_relation: primary
  rationale: 'No repository evidence shows startup work that can exceed liveness thresholds: warm-ups are non-blocking and no migration or blocking dependency call runs at startup. Config Server bootstrap behavior is evaluated under APP-CONF-011. Probe delays are manifest-only sub-criteria.'
  inventory_evidence:
  - EV-H-018
  - EV-H-019
  - EV-B-005
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed:
  - startupProbe/initialDelaySeconds (manifest-only)
- control_id: AKS-ISTIO-003
  title: Health checks represent the actual serving path
  standard: aks-istio
  control_severity: critical
  category: health
  status: not_assessed
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: The aggregate health includes the r2dbc component, so it represents the SQL path; the readiness group composition is unresolved (Server-delivered management.* provenance is unresolved (CFG-SRC-001).) and readiness gating on the shared listener is routed to AF-001.
  inventory_evidence:
  - EV-H-016
  framework_defaults:
  - FD-H-007
  - FD-H-009
  evidence_gaps:
  - EG-002
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-004
  title: Required companion processes participate in health and lifecycle
  standard: aks-istio
  control_severity: high
  category: process-model
  status: not_applicable
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_companion_process
  health_relation: primary
  rationale: The application depends on no companion process or local proxy; Istio use is unconfirmed.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-005
  title: Workload execution model determines regional failover behavior
  standard: aks-istio
  control_severity: critical
  category: workload-model
  status: not_applicable
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: none
  finding_role: not_applicable
  status_reason: request_driven_only
  health_relation: none
  rationale: 'The workload is request-driven only: no @Scheduled, @Async, executors, runners, polling, batch or messaging consumers exist; startup cache warm-ups are not business work.'
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-006
  title: Single-active workloads prevent split-brain execution
  standard: aks-istio
  control_severity: critical
  category: workload-ownership
  status: not_applicable
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: none
  finding_role: not_applicable
  status_reason: request_driven_only
  health_relation: none
  rationale: No single-active scheduled or polling work exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-007
  title: Application and mesh timeout budgets are coordinated
  standard: aks-istio
  control_severity: critical
  category: traffic-management
  status: not_assessed
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: integration_dependent
  finding_ref: none
  finding_role: not_applicable
  status_reason: integration_unconfirmed_in_repository
  health_relation: none
  rationale: integration_unconfirmed_in_repository
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-010
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-008
  title: Application and mesh retries do not amplify one another
  standard: aks-istio
  control_severity: critical
  category: traffic-management
  status: not_assessed
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: integration_dependent
  finding_ref: none
  finding_role: not_applicable
  status_reason: integration_unconfirmed_in_repository
  health_relation: none
  rationale: integration_unconfirmed_in_repository
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-010
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-009
  title: Circuit breaking and connection limits isolate dependencies
  standard: aks-istio
  control_severity: high
  category: traffic-management
  status: not_assessed
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: integration_dependent
  finding_ref: none
  finding_role: not_applicable
  status_reason: integration_unconfirmed_in_repository
  health_relation: none
  rationale: integration_unconfirmed_in_repository
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-010
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-010
  title: Istio host and application target contracts are consistent
  standard: aks-istio
  control_severity: critical
  category: egress-contract
  status: not_applicable
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: repository_manifest_conditional
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_repository_manifest
  health_relation: none
  rationale: 'repository_manifest_conditional: no repository-owned Istio or Kubernetes manifest exists (deployment_configuration disabled).'
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-011
  title: Sidecar startup and shutdown dependencies are validated
  standard: aks-istio
  control_severity: high
  category: lifecycle
  status: not_assessed
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: integration_dependent
  finding_ref: none
  finding_role: not_applicable
  status_reason: integration_unconfirmed_in_repository
  health_relation: primary
  rationale: integration_unconfirmed_in_repository
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps:
  - EG-010
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-012
  title: Graceful shutdown drains traffic and completes bounded in-flight work
  standard: aks-istio
  control_severity: critical
  category: lifecycle
  status: not_assessed
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: none
  finding_role: not_applicable
  status_reason: external_configuration_unresolved
  health_relation: primary
  rationale: 'Application side: no background work or messages need draining; graceful shutdown depends on unresolved server.shutdown and phase-timeout keys. preStop and terminationGracePeriodSeconds are manifest-only sub-criteria.'
  inventory_evidence:
  - EV-H-010
  - EV-H-026
  framework_defaults:
  - FD-H-020
  - FD-H-021
  - FD-H-022
  evidence_gaps:
  - EG-003
  - EG-004
  sub_criteria_not_assessed:
  - preStop and terminationGracePeriodSeconds (manifest-only)
- control_id: AKS-ISTIO-013
  title: Regional identity and routing outcomes are observable
  standard: aks-istio
  control_severity: medium
  category: observability
  status: non_compliant
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: F-012
  finding_role: related
  health_relation: adjacent
  rationale: Application logs and health events carry no region, cluster or workload identity. Same root cause as F-012.
  inventory_evidence:
  - EV-H-010
  - EV-B-025
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-014
  title: Business throughput and stuck-work conditions are observable
  standard: aks-istio
  control_severity: high
  category: observability
  status: not_applicable
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: none
  finding_role: not_applicable
  status_reason: request_driven_only
  health_relation: adjacent
  rationale: No batch, scheduler, event consumer or reprocessor exists.
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-015
  title: Fallback paths are independently bounded, durable, and observable
  standard: aks-istio
  control_severity: critical
  category: fallback
  status: non_compliant
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: F-002
  finding_role: related
  health_relation: none
  rationale: The cohort fallback converts a required dependency failure into success without any recovery state or distinguishable outcome. Same root cause as F-002.
  inventory_evidence:
  - EV-B-025
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-016
  title: Repository-owned workload security avoids embedded credentials and sensitive telemetry
  standard: aks-istio
  control_severity: critical
  category: security
  status: non_compliant
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: F-011
  finding_role: primary
  health_relation: none
  rationale: application-local.yml commits database username and password values.
  inventory_evidence:
  - EV-A-039
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-017
  title: Repository-owned topology and disruption settings are evidence items, not assumed facts
  standard: aks-istio
  control_severity: high
  category: availability
  status: not_applicable
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: repository_manifest_conditional
  finding_ref: none
  finding_role: not_applicable
  status_reason: no_repository_manifest
  health_relation: none
  rationale: 'repository_manifest_conditional: no repository-owned Helm or Kubernetes manifest exists (deployment_configuration disabled).'
  inventory_evidence: []
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
- control_id: AKS-ISTIO-018
  title: Fault tests cover proxy, dependency, pod, and ownership transitions
  standard: aks-istio
  control_severity: critical
  category: testing
  status: non_compliant
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  finding_ref: F-008
  finding_role: related
  health_relation: adjacent
  rationale: No test covers dependency failure transitions, readiness transition or graceful termination. Same root cause as F-008.
  inventory_evidence:
  - EV-B-063
  - EV-B-065
  framework_defaults: []
  evidence_gaps: []
  sub_criteria_not_assessed: []
```
## Findings

Findings are deduplicated by root cause. Severity is the declared severity of the primary control. All findings are `verified` (repository evidence demonstrates the behavior); no scenario-conditional finding applies because Kafka is not used and the Azure SQL target is approved. Remediation priority is not assigned in this phase.

| Finding | Title | Primary control | Severity | Classification | Status |
|---|---|---|---|---|---|
| F-001 | Custom Azure SQL health indicator blocks without a deadline on the shared scheduler | SQL-015 | critical | resiliency | verified |
| F-002 | Cohort lookup turns any database failure into a successful default cohort used for eligibility decisions | APP-REACT-003 | high | resiliency | verified |
| F-003 | Database outages and timeouts are reported as missing configuration or unmapped server errors | APP-WEB-002 | high | non_resiliency | verified |
| F-004 | Database operation deadlines are partial, hard-coded and inconsistent with the retry schedule | SQL-009 | critical | resiliency | verified |
| F-005 | Transient SQL failures are classified by message text and ignore R2DBC transient and timeout types | SQL-003 | critical | resiliency | verified |
| F-006 | R2DBC pool keeps stale connections eligible after failover because it performs no remote validation | SQL-010 | critical | resiliency | verified |
| F-007 | Config Server bootstrap defaults to a dev westus host and has no fail-fast or retry configuration | APP-CONF-011 | critical | resiliency | verified |
| F-008 | Database failure, deadline, health and shutdown behavior is not tested | APP-AA-018 | critical | resiliency | verified |
| F-009 | Configuration caches never expire and their size is hard-coded | APP-CACHE-006 | high | non_resiliency | verified |
| F-010 | Cache-aside loads do not coalesce concurrent misses | APP-CACHE-004 | high | non_resiliency | verified |
| F-011 | Database credentials are committed in the local-profile configuration file | AKS-ISTIO-016 | critical | non_resiliency | verified |
| F-012 | Logs and telemetry carry no region or instance identity | APP-AA-015 | medium | non_resiliency | verified |

### F-001: Custom Azure SQL health indicator blocks without a deadline on the shared scheduler

**Observed behavior.** R2dbcConfig.r2dbcHealthIndicator is an imperative HealthIndicator that acquires a pooled connection, runs SELECT 1 and calls block() with no timeout. Because the bean name is r2dbcHealthIndicator, Spring Boot's own R2DBC health contributor backs off (FD-H-009). In the reactive stack the indicator runs through HealthIndicatorReactiveAdapter on the shared boundedElastic scheduler with no timeout operator (FD-H-012), and Spring Boot provides no general health timeout (FD-H-013). Connection acquisition is bounded by the pool (maxAcquireTime 5s and maxCreateConnectionTime 10s code defaults), but once a connection is acquired the statement execution and result read have no bound in code.

**Risk.** When Azure SQL becomes slow or a connection stalls after acquisition (CFS-002, or mid-failover under CFS-001), each /actuator/health call holds a boundedElastic thread for as long as the statement stalls and the HTTP health response does not complete. Concurrent health calls also take connections from the same 10-connection pool used by request traffic. A probe that targets the aggregate health endpoint then times out instead of receiving a prompt DOWN, so traffic-eligibility decisions depend on probe timeouts rather than on a bounded health result.

**Required behavior.** The database health check completes within a configurable bound that is shorter than the probe timeout and returns DOWN when the bound expires, without blocking a shared scheduler thread (for example a ReactiveHealthIndicator with a timeout operator, or Boot's contributor with a validation query and an explicit timeout).

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-001-01` (EV-B-005, primary): `source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java` lines 83-99, symbol `r2dbcHealthIndicator`

```java
    // Enable R2DBC health check for /actuator/health
    @Bean
    public HealthIndicator r2dbcHealthIndicator(ConnectionFactory connectionFactory) {
        return () -> {
            try {
                Mono.usingWhen(
                        connectionFactory.create(),
                        conn -> Mono.from(conn.createStatement("SELECT 1").execute())
                                .flatMap(result -> Mono.from(result.map((row, meta) -> row.get(0)))),
                        Connection::close
                ).block();
                return Health.up().withDetail(R2DBC, QUERY_OK).build();
            } catch (Exception e) {
                return Health.down(e).withDetail(R2DBC, QUERY_FAILED).build();
            }
        };
    }
```

`EV-F-001-02` (EV-H-015, supporting): `source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java` lines 41-48, symbol `R2dbcConfig maxAcquireTimeSeconds / maxCreateConnectionTimeSeconds / maxLifeTimeMinutes`

```java
    @Value("${maxAcquireTimeSeconds:5}")
    private int maxAcquireTimeSeconds;

    @Value("${maxCreateConnectionTimeSeconds:10}")
    private int maxCreateConnectionTimeSeconds;

    @Value("${maxLifeTimeMinutes:30}")
    private int maxLifeTimeMinutes;
```

```yaml
finding:
  finding_id: F-001
  title: Custom Azure SQL health indicator blocks without a deadline on the shared scheduler
  finding_status: verified
  primary_control: SQL-015
  primary_control_title: Database readiness checks are bounded and topology-aware
  standard: azure-sql
  severity: critical
  severity_basis: declared severity of primary control SQL-015
  category: health
  related_controls:
  - APP-AA-009
  - APP-HTTP-001
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: azure-sql
    shared_service_effective_scope: in_scope
    operating_model_target: active_standby
    connectivity_model_target: failover_group_listener
    authoritative_state: true
    kafka_operating_scenario: not_applicable
  context_references:
  - TAE-002
  - TAE-006
  - CFS-002
  observed_behavior: R2dbcConfig.r2dbcHealthIndicator is an imperative HealthIndicator that acquires a pooled connection, runs SELECT 1 and calls block() with no timeout. Because the bean name is r2dbcHealthIndicator, Spring Boot's own R2DBC health contributor backs off (FD-H-009). In the reactive stack the indicator runs through HealthIndicatorReactiveAdapter on the shared boundedElastic scheduler with no timeout operator (FD-H-012), and Spring Boot provides no general health timeout (FD-H-013). Connection acquisition is bounded by the pool (maxAcquireTime 5s and maxCreateConnectionTime 10s code defaults), but once a connection is acquired the statement execution and result read have no bound in code.
  risk_statement: When Azure SQL becomes slow or a connection stalls after acquisition (CFS-002, or mid-failover under CFS-001), each /actuator/health call holds a boundedElastic thread for as long as the statement stalls and the HTTP health response does not complete. Concurrent health calls also take connections from the same 10-connection pool used by request traffic. A probe that targets the aggregate health endpoint then times out instead of receiving a prompt DOWN, so traffic-eligibility decisions depend on probe timeouts rather than on a bounded health result.
  required_behavior: The database health check completes within a configurable bound that is shorter than the probe timeout and returns DOWN when the bound expires, without blocking a shared scheduler thread (for example a ReactiveHealthIndicator with a timeout operator, or Boot's contributor with a validation query and an explicit timeout).
  validation_expectation: A test with a stalled connection (for example a delayed publisher or a proxy that holds the socket) shows the health component returns DOWN within the configured bound and releases the connection.
  evidence_boundary: Repository code only. Readiness or liveness participation of the component depends on unresolved server-delivered management.* keys (EG-002) and on external probe definitions (EG-004); those parts are not asserted.
  evidence_gaps:
  - EG-002
  framework_defaults_cited:
  - id: FD-H-009
    fact: Boot's R2DBC health auto-configuration (ConnectionFactoryHealthContributorAutoConfiguration) requires @ConditionalOnClass(ConnectionFactory), @ConditionalOnBean(ConnectionFactory) and @ConditionalOnEnabledHealthIndicator("r2dbc"), and its r2dbcHealthContributor bean is @ConditionalOnMissingBean(name = {"r2dbcHealthIndicator", "r2dbcHealthContributor"}). The repository bean named r2dbcHealthIndicator (EV-H-016) therefore takes the place of Boot's ConnectionFactoryHealthIndicator. management.health.r2dbc.enabled has no metadata entry in 3.5.4; enablement follows management.health.defaults.enabled (default true) unless the key is set.
    evidence_class: framework_default_not_repository_evidence
  - id: FD-H-011
    fact: Health contributor IDs are bean names with a trailing 'healthindicator' / 'healthcontributor' suffix removed (case-insensitive). Bean r2dbcHealthIndicator becomes component 'r2dbc'; Spring Cloud Config bean clientConfigServerHealthIndicator becomes 'clientConfigServer'.
    evidence_class: framework_default_not_repository_evidence
  - id: FD-H-012
    fact: In a reactive application an imperative HealthIndicator is adapted by HealthIndicatorReactiveAdapter as Mono.fromCallable(delegate::health).subscribeOn(Schedulers.boundedElastic()); the adapter adds no timeout operator.
    evidence_class: framework_default_not_repository_evidence
  - id: FD-H-013
    fact: Boot 3.5 exposes no general timeout property for health contributors. management.endpoint.health.logging.slow-indicator-threshold (default 10s) only logs a warning for slow indicators (HealthEndpointSupport compares elapsed time and calls Log.warn). Indicator-specific timeouts exist only for couchbase and elasticsearch.
    evidence_class: framework_default_not_repository_evidence
  - id: FD-B-001
    fact: r2dbc-mssql 1.0.0.RELEASE MssqlConnectionConfiguration.DEFAULT_CONNECT_TIMEOUT is Duration.ofSeconds(30); it applies unless the connection URL or options carry connectTimeout.
    evidence_class: framework_default_not_repository_evidence
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: resiliency
    qualification_status: qualified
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
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-002: Cohort lookup turns any database failure into a successful default cohort used for eligibility decisions

**Observed behavior.** CustomerCohortService.getCustomerCohort maps any error from cohortRepository.findByCustomerUuid to defaultCohortResponse (cohort Low, all metrics zero) with onErrorResume, logging only the message. RefundQualificationService zips this result with channel and policy configuration and builds the eligibility decision from it. GET /cohort/{uuid} returns the same default with a success status. The existing test CustomerCohortServiceTest asserts the default for TimeoutException and RuntimeException, so the behavior is intentional in code, but callers cannot tell a default produced by a database failure from a real cohort.

**Risk.** During an Azure SQL outage or failover (CFS-001, CFS-002), POST /refund/eligibility keeps returning success responses whose decisions are computed from the default cohort instead of the customer's stored profile, and GET /cohort/{uuid} returns default data as success. Channel and policy configuration usually come from never-expiring caches, so the request path appears healthy while the authoritative-state read is failing, and the degraded decisions are not distinguishable or recoverable afterwards.

**Required behavior.** A database failure on the cohort path is surfaced distinctly from a cohort that does not exist: either propagated as a dependency failure, or returned as an explicitly marked degraded result with a metric and an approved business rule. The not-found default for a missing row can stay.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-002-01` (EV-B-025, primary): `source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java` lines 45-67, symbol `onErrorResume`

```java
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
                        .doOnNext(resp -> log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source)))
                .onErrorResume(throwable -> {
                    log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());
                    return Mono.just(defaultCohortResponse(requestId, uuid, source));
                })
                .doFinally(signalType -> {
                    long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();
                    log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);
                });
    }
```

`EV-F-002-02` (EV-B-027, supporting): `source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java` lines 102-117, symbol `defaultCohortResponse`

```java
    private CustomerCohortResponse defaultCohortResponse(String requestId, String uuid, String source) {
        log.info(RETURNING_DEFAULT_COHORT_MSG, requestId, uuid, source);
        return CustomerCohortResponse.builder()
                .requestId(requestId)
                .updatedDate(now(UTC).toString())
                .customer(Customer.builder()
                        .customeruuid(uuid)
                        .customerCohort(DEFAULT_COHORT)
                        .build())
                .metrics(Metric.builder()
                        .totalSales(BigDecimal.ZERO)
                        .totalOrdersRefundedPercent(BigDecimal.ZERO)
                        .totalAmountRefundedPercent(BigDecimal.ZERO)
                        .build())
                .build();
    }
```

`EV-F-002-03` (EV-B-030, supporting): `source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java` lines 52-78, symbol `timeout`

```java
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
                .timeout(ofSeconds(TIMEOUT_SECONDS))
                .onErrorResume(throwable -> {
                    log.error(ERROR_PROCESSING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin, throwable);
                    return handleError(refundId, refundOrigin, customerUuid, throwable);
                });
    }
```

`EV-F-002-04` (EV-B-063, supporting): `source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java` lines 59-84, symbol `TimeoutException`

```java
    @Test
    public void testGetCustomerCohort_Timeout() {
        String requestId = "req123";
        String source = "testSource";
        String uuid = "uuidTimeout";
        Mockito.when(cohortRepository.findByCustomerUuid(uuid))
                .thenReturn(Mono.error(new TimeoutException("Timeout")));
        StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))
                .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && "Low".equals(resp.getCustomer().getCustomerCohort()))
                .expectComplete()
                .verify();
    }

    @Test
    public void testGetCustomerCohort_OtherError() {
        String requestId = "req123";
        String source = "testSource";
        String uuid = "uuidError";
        RuntimeException runtimeException = new RuntimeException("DB error");
        Mockito.when(cohortRepository.findByCustomerUuid(uuid))
                .thenReturn(Mono.error(runtimeException));
        StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))
                .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && "Low".equals(resp.getCustomer().getCustomerCohort()))
                .expectComplete()
                .verify();
    }
```

```yaml
finding:
  finding_id: F-002
  title: Cohort lookup turns any database failure into a successful default cohort used for eligibility decisions
  finding_status: verified
  primary_control: APP-REACT-003
  primary_control_title: Reactive error handling preserves failure semantics
  standard: springboot-aks-active-active-master
  severity: high
  severity_basis: declared severity of primary control APP-REACT-003
  category: reactive
  related_controls:
  - APP-CORRECT-002
  - APP-FALLBACK-001
  - AKS-ISTIO-015
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: azure-sql
    shared_service_effective_scope: in_scope
    operating_model_target: active_standby
    connectivity_model_target: failover_group_listener
    authoritative_state: true
    kafka_operating_scenario: not_applicable
  context_references:
  - TAE-002
  - CFS-001
  - CFS-002
  observed_behavior: CustomerCohortService.getCustomerCohort maps any error from cohortRepository.findByCustomerUuid to defaultCohortResponse (cohort Low, all metrics zero) with onErrorResume, logging only the message. RefundQualificationService zips this result with channel and policy configuration and builds the eligibility decision from it. GET /cohort/{uuid} returns the same default with a success status. The existing test CustomerCohortServiceTest asserts the default for TimeoutException and RuntimeException, so the behavior is intentional in code, but callers cannot tell a default produced by a database failure from a real cohort.
  risk_statement: During an Azure SQL outage or failover (CFS-001, CFS-002), POST /refund/eligibility keeps returning success responses whose decisions are computed from the default cohort instead of the customer's stored profile, and GET /cohort/{uuid} returns default data as success. Channel and policy configuration usually come from never-expiring caches, so the request path appears healthy while the authoritative-state read is failing, and the degraded decisions are not distinguishable or recoverable afterwards.
  required_behavior: 'A database failure on the cohort path is surfaced distinctly from a cohort that does not exist: either propagated as a dependency failure, or returned as an explicitly marked degraded result with a metric and an approved business rule. The not-found default for a missing row can stay.'
  validation_expectation: Tests show that a repository error produces the agreed failure or degraded marker (not an unmarked default), while an empty result still produces the not-found default.
  evidence_boundary: Changing the response for database failures alters caller-visible business behavior; the acceptable outcome is a product decision (AF-003). Business-logic approval is a separate Step 3A dimension.
  evidence_gaps: []
  framework_defaults_cited: []
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: resiliency
    qualification_status: qualified
    resiliency_domains:
    - fault_tolerance
    - failure_observability
    failure_scenario: 'CFS-001/CFS-002: Azure SQL outage, slowness or failover-group failover while pods keep serving.'
    target_architecture_element: TAE-002 Azure SQL authoritative business state
    causal_mechanism: onErrorResume replaces every repository error with a success-shaped default cohort that feeds the decision
    material_impact: Eligibility decisions during a database failure are computed from default data and returned as success, hiding the failure of the authoritative-state read from callers and preventing them from retrying or holding the request.
    non_resiliency_category: not_applicable
    classification_rationale: The failure scenario (authoritative-state outage or failover) causally produces undetectable degraded decisions; impact is specific to failure handling of the authoritative dependency, not a general correctness concern.
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-003: Database outages and timeouts are reported as missing configuration or unmapped server errors

**Observed behavior.** PolicyConfigService.getPoliciesWithCache replaces every terminal error, including connection and timeout failures, with a new NoPolicyConfigException that does not carry the cause. ChannelConfigService wraps errors in NoChannelConfigException (cause kept). GlobalExceptionHandler maps both to HTTP 500 with the text 'No policy config found in db' or 'No channel config found in db'. TimeoutException from the 5s eligibility deadline, IllegalArgumentException from request validation and R2DBC exceptions have no handler and fall through to the framework default 500 (handleError re-emits them unchanged).

**Risk.** Callers receive the same 500 for invalid input, missing configuration rows, database outage and deadline expiry, so they cannot apply retry or back-off rules to transient dependency failures, and operators see 'not found in db' messages without the underlying database exception on the policy path.

**Required behavior.** Dependency failures and deadline expiry map to a stable, documented dependency-failure status distinct from missing data and from invalid input, and the original cause is kept for logging on every path.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-003-01` (EV-B-028, primary): `source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java` lines 32-49, symbol `getPoliciesWithCache`

```java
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
                .retryWhen(getDefaultRetry())
                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));
    }
```

`EV-F-003-02` (EV-B-023, supporting): `source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java` lines 30-47, symbol `retryWhen`

```java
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
                .retryWhen(getDefaultRetry())
                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
    }
```

`EV-F-003-03` (EV-B-044, supporting): `source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java` lines 46-68, symbol `handleNoChannelConfig`

```java
    @ExceptionHandler(IncorrectResultSizeDataAccessException.class)
    public ResponseEntity<Map<String, Object>> handleIncorrectResultSize(IncorrectResultSizeDataAccessException ex, ServerHttpRequest request) {
        log.error("GlobalExceptionHandler: Handling IncorrectResultSizeDataAccessException for path: {}, message: {}", request.getPath().value(), ex.getMessage());
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", OffsetDateTime.now().toString());
        body.put("path", request.getPath().value());
        body.put("status", 500);
        body.put("error", "Non-unique result returned from database query");
        body.put("details", ex.getMessage());
        return ResponseEntity.status(500).body(body);
    }

    @ExceptionHandler(NoChannelConfigException.class)
    public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {
        log.error("GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}", request.getPath().value(), ex.getMessage());
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", OffsetDateTime.now().toString());
        body.put("path", request.getPath().value());
        body.put("status", 500);
        body.put("error", "No channel config found in db");
        body.put("details", ex.getMessage());
        return ResponseEntity.status(500).body(body);
    }
```

`EV-F-003-04` (EV-B-045, supporting): `source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java` lines 70-92, symbol `handleInvalidRuleExpression`

```java
    @ExceptionHandler(NoPolicyConfigException.class)
    public ResponseEntity<Map<String, Object>> handleNoPolicyConfig(NoPolicyConfigException ex, ServerHttpRequest request) {
        log.error("GlobalExceptionHandler: Handling NoPolicyConfigException for path: {}, message: {}", request.getPath().value(), ex.getMessage());
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", OffsetDateTime.now().toString());
        body.put("path", request.getPath().value());
        body.put("status", 500);
        body.put("error", "No policy config found in db");
        body.put("details", ex.getMessage());
        return ResponseEntity.status(500).body(body);
    }

    @ExceptionHandler(InvalidRuleExpresionException.class)
    public ResponseEntity<Map<String, Object>> handleInvalidRuleExpression(InvalidRuleExpresionException ex, ServerHttpRequest request) {
        log.error("GlobalExceptionHandler: Handling InvalidRuleExpressionException for path: {}, message: {}", request.getPath().value(), ex.getMessage());
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", OffsetDateTime.now().toString());
        body.put("path", request.getPath().value());
        body.put("status", 500);
        body.put("error", "Invalid rule expression in configuration");
        body.put("details", ex.getMessage());
        return ResponseEntity.status(500).body(body);
    }
```

`EV-F-003-05` (EV-B-039, supporting): `source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java` lines 83-109, symbol `handleError`

```java
    /**
     * Handles errors and logs them appropriately.
     * Returns a Mono error with the correct exception type.
     */
    public static <T> Mono<T> handleError(String requestId, String source, String uuid, Throwable throwable) {
        if (throwable instanceof BadSqlGrammarException) {
            logError(requestId, source, uuid, throwable, BAD_SQL_GRAMMAR);
            return Mono.error(new DBException(requestId, BAD_SQL_GRAMMAR));
        }
        if (throwable instanceof TimeoutException) {
            logError(requestId, source, uuid, throwable, TIMEOUT_EXCEPTION);
            return Mono.error(throwable);
        }
        if (throwable instanceof IncorrectResultSizeDataAccessException) {
            logError(requestId, source, uuid, throwable, NON_UNIQUE_RESULT_EXCEPTION);
            return Mono.error(throwable);
        }
        logError(requestId, source, uuid, throwable, UNEXPECTED_EXCEPTION);
        return Mono.error(throwable);
    }

    /**
     * Centralized error logging for DB operations.
     */
    public static void logError(String requestId, String source, String uuid, Throwable throwable, String message) {
        log.error(ERROR_LOG_PATTERN, requestId, source, uuid, message, throwable != null ? throwable.getMessage() : EMPTY);
    }
```

```yaml
finding:
  finding_id: F-003
  title: Database outages and timeouts are reported as missing configuration or unmapped server errors
  finding_status: verified
  primary_control: APP-WEB-002
  primary_control_title: Dependency failures map to stable caller-visible semantics
  standard: springboot-aks-active-active-master
  severity: high
  severity_basis: declared severity of primary control APP-WEB-002
  category: web-error-handling
  related_controls:
  - APP-WEB-001
  - APP-AA-016
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: azure-sql
    shared_service_effective_scope: in_scope
    operating_model_target: active_standby
    connectivity_model_target: failover_group_listener
    authoritative_state: true
    kafka_operating_scenario: not_applicable
  context_references:
  - TAE-002
  observed_behavior: PolicyConfigService.getPoliciesWithCache replaces every terminal error, including connection and timeout failures, with a new NoPolicyConfigException that does not carry the cause. ChannelConfigService wraps errors in NoChannelConfigException (cause kept). GlobalExceptionHandler maps both to HTTP 500 with the text 'No policy config found in db' or 'No channel config found in db'. TimeoutException from the 5s eligibility deadline, IllegalArgumentException from request validation and R2DBC exceptions have no handler and fall through to the framework default 500 (handleError re-emits them unchanged).
  risk_statement: Callers receive the same 500 for invalid input, missing configuration rows, database outage and deadline expiry, so they cannot apply retry or back-off rules to transient dependency failures, and operators see 'not found in db' messages without the underlying database exception on the policy path.
  required_behavior: Dependency failures and deadline expiry map to a stable, documented dependency-failure status distinct from missing data and from invalid input, and the original cause is kept for logging on every path.
  validation_expectation: Handler tests (WebTestClient) assert the status and body for a database error, a timeout, an invalid request and a genuinely empty configuration table.
  evidence_boundary: Changes caller-visible status codes (partner contract). Repository code only.
  evidence_gaps: []
  framework_defaults_cited: []
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: non_resiliency
    qualification_status: not_qualified
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: contract
    classification_rationale: The violation is evidence-backed, but failures remain visible as 500 responses and error logs, so no failure scenario is left undetected or unrecoverable; the impact is caller contract and diagnosability. Retained as non_resiliency.
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-004: Database operation deadlines are partial, hard-coded and inconsistent with the retry schedule

**Observed behavior.** Only RefundQualificationService.getRefundQualification applies a deadline: timeout(ofSeconds(TIMEOUT_SECONDS)) over the zipped cohort, channel and policy lookups, where TIMEOUT_SECONDS = 5 is a compile-time constant. GET /cohort/{uuid}, GET /channel-config/{channel}, GET /policy-config/all and the startup warm-ups run database queries without any timeout operator. R2dbcConfig sets no statement, query or lock-wait timeout (such options could only arrive through the unresolved db.url). Inside the 5s deadline the channel and policy lookups use Retry.backoff(MAX_RETRY_ATTEMPTS = 3, RETRY_BACKOFF_SECONDS = 2), whose three exponential backoff delays (about 2s, 4s and 8s before jitter) alone add up to more than 5 seconds, so the full retry schedule cannot complete inside the deadline. None of these values can be changed without a code release.

**Risk.** When Azure SQL is slow or a connection stalls after acquisition (CFS-002), requests to the cohort, channel and policy endpoints have no repository-owned upper bound and hold connections from the 10-connection pool, and the configured retries on the eligibility path cannot all run within its deadline. The deadline and retry budget cannot be aligned with caller or gateway budgets without redeploying.

**Required behavior.** Every database operation path has a configurable overall deadline that includes acquisition, execution and retries; retry attempts and backoff are configurable and fit inside that deadline. No numeric values are prescribed here.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-004-01` (EV-B-030, primary): `source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java` lines 52-78, symbol `timeout`

```java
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
                .timeout(ofSeconds(TIMEOUT_SECONDS))
                .onErrorResume(throwable -> {
                    log.error(ERROR_PROCESSING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin, throwable);
                    return handleError(refundId, refundOrigin, customerUuid, throwable);
                });
    }
```

`EV-F-004-02` (EV-B-006, supporting): `source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java` lines 3-6, symbol `TIMEOUT_SECONDS`

```java
public class QualificationConstants {
    public static final int TIMEOUT_SECONDS = 5;
    public static final int MAX_RETRY_ATTEMPTS = 3;
    public static final int RETRY_BACKOFF_SECONDS = 2;
```

`EV-F-004-03` (EV-B-025, supporting): `source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java` lines 45-67, symbol `onErrorResume`

```java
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
                        .doOnNext(resp -> log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source)))
                .onErrorResume(throwable -> {
                    log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());
                    return Mono.just(defaultCohortResponse(requestId, uuid, source));
                })
                .doFinally(signalType -> {
                    long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();
                    log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);
                });
    }
```

`EV-F-004-04` (EV-B-023, supporting): `source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java` lines 30-47, symbol `retryWhen`

```java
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
                .retryWhen(getDefaultRetry())
                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
    }
```

`EV-F-004-05` (EV-B-004, supporting): `source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java` lines 50-81, symbol `ConnectionPoolConfiguration`

```java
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

        ConnectionPoolConfiguration configuration = ConnectionPoolConfiguration.builder(connectionFactory)
                .initialSize(poolInitialSize)
                .maxSize(poolMaxSize)
                .maxIdleTime(Duration.ofMinutes(maxIdleTime))
                .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.
                .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))
                .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))
                .acquireRetry(2)
                .build();
        return new ConnectionPool(configuration);
    }
```

```yaml
finding:
  finding_id: F-004
  title: Database operation deadlines are partial, hard-coded and inconsistent with the retry schedule
  finding_status: verified
  primary_control: SQL-009
  primary_control_title: R2DBC connection acquisition, statement execution, and overall operations are bounded
  standard: azure-sql
  severity: critical
  severity_basis: declared severity of primary control SQL-009
  category: resilience
  related_controls:
  - SQL-002
  - APP-AA-004
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: azure-sql
    shared_service_effective_scope: in_scope
    operating_model_target: active_standby
    connectivity_model_target: failover_group_listener
    authoritative_state: true
    kafka_operating_scenario: not_applicable
  context_references:
  - TAE-002
  - CFS-002
  observed_behavior: 'Only RefundQualificationService.getRefundQualification applies a deadline: timeout(ofSeconds(TIMEOUT_SECONDS)) over the zipped cohort, channel and policy lookups, where TIMEOUT_SECONDS = 5 is a compile-time constant. GET /cohort/{uuid}, GET /channel-config/{channel}, GET /policy-config/all and the startup warm-ups run database queries without any timeout operator. R2dbcConfig sets no statement, query or lock-wait timeout (such options could only arrive through the unresolved db.url). Inside the 5s deadline the channel and policy lookups use Retry.backoff(MAX_RETRY_ATTEMPTS = 3, RETRY_BACKOFF_SECONDS = 2), whose three exponential backoff delays (about 2s, 4s and 8s before jitter) alone add up to more than 5 seconds, so the full retry schedule cannot complete inside the deadline. None of these values can be changed without a code release.'
  risk_statement: When Azure SQL is slow or a connection stalls after acquisition (CFS-002), requests to the cohort, channel and policy endpoints have no repository-owned upper bound and hold connections from the 10-connection pool, and the configured retries on the eligibility path cannot all run within its deadline. The deadline and retry budget cannot be aligned with caller or gateway budgets without redeploying.
  required_behavior: Every database operation path has a configurable overall deadline that includes acquisition, execution and retries; retry attempts and backoff are configurable and fit inside that deadline. No numeric values are prescribed here.
  validation_expectation: Virtual-time tests (StepVerifier.withVirtualTime) show each endpoint path fails within its configured deadline when the repository publisher never completes, and that the retry schedule completes inside the deadline.
  evidence_boundary: Repository code and configuration only. Driver-level options in the server-delivered db.url are an evidence gap (EG-001).
  evidence_gaps:
  - EG-001
  framework_defaults_cited:
  - id: FD-B-001
    fact: r2dbc-mssql 1.0.0.RELEASE MssqlConnectionConfiguration.DEFAULT_CONNECT_TIMEOUT is Duration.ofSeconds(30); it applies unless the connection URL or options carry connectTimeout.
    evidence_class: framework_default_not_repository_evidence
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: resiliency
    qualification_status: qualified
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
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-005: Transient SQL failures are classified by message text and ignore R2DBC transient and timeout types

**Observed behavior.** QualificationUtils.isTransientError returns true only for java.net.SocketException or messages containing 'connection reset', 'connection unexpectedly closed', 'connection has been closed by peer' or 'connection closed'. It returns false for any message containing 'password', 'login failed', 'authentication failed' or 'invalid credentials'. It does not check the R2DBC SPI transient exception types (R2dbcTransientException and its subclasses) or timeout exceptions, so pool-acquisition timeouts and transient server errors whose text does not match are treated as terminal on the first attempt.

**Risk.** During a failover-group failover (CFS-001), connections are dropped and new connections can fail with server errors or acquisition timeouts until the listener points to the new primary. Only failures whose message happens to match the listed substrings are retried; the rest fail the request immediately, so the bounded retry does not cover the failover window it is meant to absorb.

**Required behavior.** Transient classification uses exception types (R2DBC transient and timeout types) and documented transient SQL error codes in addition to, or instead of, message text, while still excluding authentication and grammar failures.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-005-01` (EV-B-038, primary): `source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java` lines 42-74, symbol `getDefaultRetry`

```java
    /**
     * Determines if an error is transient and worth retrying.
     * Returns false for SQL grammar errors and authentication failures.
     * Returns true for network-related errors.
     */
    public static boolean isTransientError(Throwable throwable) {
        // Do not retry for bad SQL grammar
        if (throwable instanceof BadSqlGrammarException) {
            return false;
        }
        String message = Optional.ofNullable(throwable.getMessage()).orElse(EMPTY).toLowerCase();
        // Do not retry for authentication failures
        if (message.contains("login failed") ||
                message.contains("authentication failed") ||
                message.contains("password") ||
                message.contains("invalid credentials")) {
            return false;
        }
        // Retry for network-related errors
        return throwable instanceof java.net.SocketException
                || message.contains("connection reset")
                || message.contains("connection unexpectedly closed")
                || message.contains("connection has been closed by peer")
                || message.contains("connection closed");
    }

    public static Retry getDefaultRetry() {
        return Retry.backoff(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS))
                .doBeforeRetry(retrySignal ->
                        log.warn("Retrying DB operation, attempt {} due to error: {}", retrySignal.totalRetries() + 1, retrySignal.failure().toString())
                )
                .filter(QualificationUtils::isTransientError);
    }
```

`EV-F-005-02` (EV-B-023, supporting): `source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java` lines 30-47, symbol `retryWhen`

```java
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
                .retryWhen(getDefaultRetry())
                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
    }
```

`EV-F-005-03` (EV-B-028, supporting): `source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java` lines 32-49, symbol `getPoliciesWithCache`

```java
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
                .retryWhen(getDefaultRetry())
                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));
    }
```

```yaml
finding:
  finding_id: F-005
  title: Transient SQL failures are classified by message text and ignore R2DBC transient and timeout types
  finding_status: verified
  primary_control: SQL-003
  primary_control_title: Transient SQL failures use bounded retry at safe transaction boundaries
  standard: azure-sql
  severity: critical
  severity_basis: declared severity of primary control SQL-003
  category: resilience
  related_controls:
  - APP-AA-005
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: azure-sql
    shared_service_effective_scope: in_scope
    operating_model_target: active_standby
    connectivity_model_target: failover_group_listener
    authoritative_state: true
    kafka_operating_scenario: not_applicable
  context_references:
  - TAE-002
  - TAE-003
  - CFS-001
  observed_behavior: QualificationUtils.isTransientError returns true only for java.net.SocketException or messages containing 'connection reset', 'connection unexpectedly closed', 'connection has been closed by peer' or 'connection closed'. It returns false for any message containing 'password', 'login failed', 'authentication failed' or 'invalid credentials'. It does not check the R2DBC SPI transient exception types (R2dbcTransientException and its subclasses) or timeout exceptions, so pool-acquisition timeouts and transient server errors whose text does not match are treated as terminal on the first attempt.
  risk_statement: During a failover-group failover (CFS-001), connections are dropped and new connections can fail with server errors or acquisition timeouts until the listener points to the new primary. Only failures whose message happens to match the listed substrings are retried; the rest fail the request immediately, so the bounded retry does not cover the failover window it is meant to absorb.
  required_behavior: Transient classification uses exception types (R2DBC transient and timeout types) and documented transient SQL error codes in addition to, or instead of, message text, while still excluding authentication and grammar failures.
  validation_expectation: Unit tests for isTransientError cover R2dbcTransientResourceException, R2dbcTimeoutException, a pool acquisition timeout and authentication failures; a retry test shows a transient type is retried and an authentication failure is not.
  evidence_boundary: Repository code only. Which exact exception types and messages the effective r2dbc-mssql version raises for each Azure SQL failover error was not verified at runtime; the defect is that type-based classification is absent.
  evidence_gaps: []
  framework_defaults_cited: []
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: resiliency
    qualification_status: qualified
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
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-006: R2DBC pool keeps stale connections eligible after failover because it performs no remote validation

**Observed behavior.** R2dbcConfig builds ConnectionPoolConfiguration with initialSize, maxSize, maxIdleTime (20 minutes from application.yml), maxLifeTime (30 minutes code default), maxAcquireTime, maxCreateConnectionTime and acquireRetry(2). It sets no validationQuery, validationDepth or maxValidationTime, so the r2dbc-pool 1.0.0.RELEASE defaults apply: local validation only, no validation query and no validation time limit (FD-B-002). tcpKeepAlive is set on the driver options.

**Risk.** After a failover-group failover (CFS-001), idle pooled connections to the old primary pass local validation and are handed to requests; each such connection fails on first use, and connections can stay in the pool for up to the configured idle and lifetime limits. Recovery therefore happens one failed request at a time rather than by eviction, which lengthens the error window after the listener has moved.

**Required behavior.** The pool validates connections against the database path when they are acquired (or evicts them on a failover signal) within a configurable validation time, and idle, lifetime and validation settings are configurable.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-006-01` (EV-H-014, primary): `source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java` lines 71-80, symbol `R2dbcConfig#connectionFactory ConnectionPool`

```java
        ConnectionPoolConfiguration configuration = ConnectionPoolConfiguration.builder(connectionFactory)
                .initialSize(poolInitialSize)
                .maxSize(poolMaxSize)
                .maxIdleTime(Duration.ofMinutes(maxIdleTime))
                .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.
                .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))
                .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))
                .acquireRetry(2)
                .build();
        return new ConnectionPool(configuration);
```

`EV-F-006-02` (EV-H-015, supporting): `source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java` lines 41-48, symbol `R2dbcConfig maxAcquireTimeSeconds / maxCreateConnectionTimeSeconds / maxLifeTimeMinutes`

```java
    @Value("${maxAcquireTimeSeconds:5}")
    private int maxAcquireTimeSeconds;

    @Value("${maxCreateConnectionTimeSeconds:10}")
    private int maxCreateConnectionTimeSeconds;

    @Value("${maxLifeTimeMinutes:30}")
    private int maxLifeTimeMinutes;
```

```yaml
finding:
  finding_id: F-006
  title: R2DBC pool keeps stale connections eligible after failover because it performs no remote validation
  finding_status: verified
  primary_control: SQL-010
  primary_control_title: R2DBC pool remotely validates connections and recovers after failover
  standard: azure-sql
  severity: critical
  severity_basis: declared severity of primary control SQL-010
  category: recovery
  related_controls:
  - SQL-005
  - SQL-019
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: azure-sql
    shared_service_effective_scope: in_scope
    operating_model_target: active_standby
    connectivity_model_target: failover_group_listener
    authoritative_state: true
    kafka_operating_scenario: not_applicable
  context_references:
  - TAE-003
  - CFS-001
  observed_behavior: 'R2dbcConfig builds ConnectionPoolConfiguration with initialSize, maxSize, maxIdleTime (20 minutes from application.yml), maxLifeTime (30 minutes code default), maxAcquireTime, maxCreateConnectionTime and acquireRetry(2). It sets no validationQuery, validationDepth or maxValidationTime, so the r2dbc-pool 1.0.0.RELEASE defaults apply: local validation only, no validation query and no validation time limit (FD-B-002). tcpKeepAlive is set on the driver options.'
  risk_statement: After a failover-group failover (CFS-001), idle pooled connections to the old primary pass local validation and are handed to requests; each such connection fails on first use, and connections can stay in the pool for up to the configured idle and lifetime limits. Recovery therefore happens one failed request at a time rather than by eviction, which lengthens the error window after the listener has moved.
  required_behavior: The pool validates connections against the database path when they are acquired (or evicts them on a failover signal) within a configurable validation time, and idle, lifetime and validation settings are configurable.
  validation_expectation: An integration test (for example Testcontainers SQL Server with a proxy) breaks pooled connections and shows the next acquisition gets a valid connection and the request succeeds without restart.
  evidence_boundary: Repository code only. Deployment of the failover group and whether production uses the listener are external (EG-005, EG-006). Effective background eviction is unverified (EG-013).
  evidence_gaps:
  - EG-005
  - EG-006
  - EG-013
  framework_defaults_cited:
  - id: FD-B-002
    fact: 'r2dbc-pool 1.0.0.RELEASE ConnectionPoolConfiguration builder defaults: validationDepth LOCAL, no validationQuery, maxValidationTime NO_TIMEOUT.'
    evidence_class: framework_default_not_repository_evidence
  - id: FD-B-003
    fact: r2dbc-pool 1.0.0.RELEASE backgroundEvictionInterval builder field default is NO_TIMEOUT and the builder applies library defaults at build time; the effective background eviction behavior for this configuration was not verified.
    evidence_class: framework_default_not_repository_evidence
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: resiliency
    qualification_status: qualified
    resiliency_domains:
    - regional_failover
    - recovery
    failure_scenario: 'CFS-001: Azure SQL regional outage or failover-group failover while pods keep running.'
    target_architecture_element: 'TAE-003 failover-group listener connectivity: reconnect without redeploy, configuration change or restart'
    causal_mechanism: no remote validation, so connections broken by failover remain eligible until a request fails on them
    material_impact: Requests keep failing after the listener has moved, delaying recovery of the active region.
    non_resiliency_category: not_applicable
    classification_rationale: Repository configuration demonstrates the gap the target connectivity contract requires the application to handle.
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-007: Config Server bootstrap defaults to a dev westus host and has no fail-fast or retry configuration

**Observed behavior.** bootstrap.yml sets spring.cloud.config.enabled true and spring.cloud.config.uri ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}, so an unset environment variable silently points any region and environment at a dev westus Config Server. spring.cloud.config.fail-fast, retry and request timeout keys are not set (fail-fast defaults to false, FD-H-019), and spring-retry is not declared. The SQL connection (db.url, credentials) is delivered by the Config Server for non-local profiles; R2dbcConfig.connectionFactory parses db.url at bean creation.

**Risk.** When the Config Server is unreachable at pod start or during a regional event (CFS-003), the client continues without remote configuration, connectionFactory creation then fails because db.url is absent, and the pod exits and restarts without bounded retry or a clear fail-fast reason. If CONFIG_SERVER_ENDPOINT is missing in a target region, the pod loads configuration from the dev westus server instead of failing.

**Required behavior.** The Config Server location has no environment-specific default (a missing value fails fast), and bootstrap uses explicit fail-fast with bounded, configurable retry and per-attempt timeouts.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-007-01` (EV-A-035, primary): `source/src/main/resources/bootstrap.yml` lines 1-7, symbol `name: ocrr-refund-qualification`

```yml
spring:
  application:
    name: ocrr-refund-qualification
  cloud:
    config:
      enabled: true
      uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}
```

`EV-F-007-02` (EV-A-042, supporting): `source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java` lines 50-59, symbol `connectionFactory`

```java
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
```

`EV-F-007-03` (EV-A-025, supporting): `source/pom.xml` lines 125-129, symbol `spring-cloud-starter-config`

```xml
        <dependency>
            <groupId>org.springframework.cloud</groupId>
            <artifactId>spring-cloud-starter-config</artifactId>
            <version>4.1.1</version>
        </dependency>
```

```yaml
finding:
  finding_id: F-007
  title: Config Server bootstrap defaults to a dev westus host and has no fail-fast or retry configuration
  finding_status: verified
  primary_control: APP-CONF-011
  primary_control_title: Spring Cloud Config bootstrap has bounded fail-fast behavior
  standard: springboot-aks-active-active-master
  severity: critical
  severity_basis: declared severity of primary control APP-CONF-011
  category: configuration-bootstrap
  related_controls:
  - APP-AA-002
  - APP-AA-013
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: not_applicable
    shared_service_effective_scope: not_applicable
    kafka_operating_scenario: not_applicable
  context_references:
  - TAE-005
  - CFS-003
  observed_behavior: bootstrap.yml sets spring.cloud.config.enabled true and spring.cloud.config.uri ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}, so an unset environment variable silently points any region and environment at a dev westus Config Server. spring.cloud.config.fail-fast, retry and request timeout keys are not set (fail-fast defaults to false, FD-H-019), and spring-retry is not declared. The SQL connection (db.url, credentials) is delivered by the Config Server for non-local profiles; R2dbcConfig.connectionFactory parses db.url at bean creation.
  risk_statement: When the Config Server is unreachable at pod start or during a regional event (CFS-003), the client continues without remote configuration, connectionFactory creation then fails because db.url is absent, and the pod exits and restarts without bounded retry or a clear fail-fast reason. If CONFIG_SERVER_ENDPOINT is missing in a target region, the pod loads configuration from the dev westus server instead of failing.
  required_behavior: The Config Server location has no environment-specific default (a missing value fails fast), and bootstrap uses explicit fail-fast with bounded, configurable retry and per-attempt timeouts.
  validation_expectation: A startup test with an unreachable Config Server shows bounded retries followed by a clear fail-fast error; a test without CONFIG_SERVER_ENDPOINT shows startup fails instead of using a default host.
  evidence_boundary: Repository bootstrap configuration only. Config Server deployment and its regional placement are external. Effective request timeout defaults of config-client 4.1.1 are not verified (EG-011).
  evidence_gaps:
  - EG-011
  framework_defaults_cited:
  - id: FD-H-019
    fact: spring.cloud.config.fail-fast defaults to false (startup continues without remote configuration when the Config Server is unreachable). Metadata lists request-connect-timeout and request-read-timeout with defaultValue 0; the effective field initializers were not verified from bytecode.
    evidence_class: framework_default_not_repository_evidence
  - id: FD-H-018
    fact: ConfigServerHealthIndicator.doHealthCheck makes no call to the Config Server. It reads local Environment property sources whose names start with 'configClient', 'bootstrapProperties-' or 'configserver:' (cached for health.config.time-to-live). It reports UP with detail propertySources when any are found, and UNKNOWN with detail error='no property sources located' when none are found. Combined with FD-H-016, a Config Server that was unreachable at startup yields UNKNOWN for this component, which does not lower an UP aggregate; later Config Server outages do not change it.
    evidence_class: framework_default_not_repository_evidence
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: resiliency
    qualification_status: qualified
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
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-008: Database failure, deadline, health and shutdown behavior is not tested

**Observed behavior.** The six test classes (89 test methods) are unit tests with mocked collaborators. QualificationUtilsTest only asserts that getDefaultRetry() is not null and checks three classification inputs; RefundQualificationServiceTest checks error propagation without exercising the 5s timeout; CustomerCohortServiceTest asserts the default cohort for mocked errors. No @SpringBootTest, @DataR2dbcTest or Testcontainers test exists (count 0), and no test covers the health indicator, probe groups, pool recovery, startup with the database or Config Server unavailable, or graceful shutdown. Two classes use JUnit 4 without a vintage engine (execution unverified, UNC-011).

**Risk.** The behaviors in F-001 and F-004 to F-007, and any change made to fix them, cannot be shown to work under database failover, slowness or Config Server loss, and Boot BOM or pinned r2dbc upgrades can change pool and driver behavior without detection.

**Required behavior.** Automated tests cover deadline expiry, retry execution and classification, health indicator bounds, pool recovery after broken connections, startup with dependencies unavailable and graceful shutdown on the reactive stack.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-008-01` (EV-B-068, primary): `source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java` lines 13-37, symbol `testGetDefaultRetry`

```java
class QualificationUtilsTest {

    @Test
    void testIsTransientError_socketException() {
        Throwable t = new java.net.SocketException("Connection reset");
        assertTrue(QualificationUtils.isTransientError(t));
    }

    @Test
    void testIsTransientError_authenticationFailure() {
        Throwable t = new RuntimeException("login failed");
        assertFalse(QualificationUtils.isTransientError(t));
    }

    @Test
    void testIsTransientError_otherError() {
        Throwable t = new RuntimeException("some other error");
        assertFalse(QualificationUtils.isTransientError(t));
    }

    @Test
    void testGetDefaultRetry() {
        Retry retry = QualificationUtils.getDefaultRetry();
        assertNotNull(retry);
    }
```

`EV-F-008-02` (EV-B-065, supporting): `source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java` lines 80-89, symbol `testMonoZipError`

```java
    @Test
    void testMonoZipError() {
        when(cohortService.getCustomerCohort(anyString(), anyString(), anyString())).thenReturn(Mono.error(new RuntimeException("fail")));
        when(channelConfigService.getChannelConfigurationByChannel(anyString())).thenReturn(reactor.core.publisher.Flux.fromIterable(channels));
        when(policyConfigService.getAllPolicy()).thenReturn(reactor.core.publisher.Flux.fromIterable(policies));

        StepVerifier.create(service.getRefundQualification(request))
                .expectErrorMatches(e -> e instanceof RuntimeException && e.getMessage().contains("fail"))
                .verify();
    }
```

`EV-F-008-03` (EV-B-063, supporting): `source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java` lines 59-84, symbol `TimeoutException`

```java
    @Test
    public void testGetCustomerCohort_Timeout() {
        String requestId = "req123";
        String source = "testSource";
        String uuid = "uuidTimeout";
        Mockito.when(cohortRepository.findByCustomerUuid(uuid))
                .thenReturn(Mono.error(new TimeoutException("Timeout")));
        StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))
                .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && "Low".equals(resp.getCustomer().getCustomerCohort()))
                .expectComplete()
                .verify();
    }

    @Test
    public void testGetCustomerCohort_OtherError() {
        String requestId = "req123";
        String source = "testSource";
        String uuid = "uuidError";
        RuntimeException runtimeException = new RuntimeException("DB error");
        Mockito.when(cohortRepository.findByCustomerUuid(uuid))
                .thenReturn(Mono.error(runtimeException));
        StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))
                .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && "Low".equals(resp.getCustomer().getCustomerCohort()))
                .expectComplete()
                .verify();
    }
```

`EV-F-008-04` (EV-B-061, supporting): `source/src/test/java/com/safeway/ocrr/controller/CustomerCohortControllerTest.java` lines 17-27, symbol `@WebFluxTest`

```java
@WebFluxTest(CustomerCohortController.class)
@RunWith(MockitoJUnitRunner.class)
public class CustomerCohortControllerTest {
    @Autowired
    private WebTestClient webTestClient;

    @Mock
    private CustomerCohortService customerCohortService;

    @InjectMocks
    private CustomerCohortController customerCohortController;
```

```yaml
finding:
  finding_id: F-008
  title: Database failure, deadline, health and shutdown behavior is not tested
  finding_status: verified
  primary_control: APP-AA-018
  primary_control_title: Failure behavior is tested
  standard: springboot-aks-active-active-master
  severity: critical
  severity_basis: declared severity of primary control APP-AA-018
  category: testing
  related_controls:
  - SQL-008
  - SQL-014
  - SQL-016
  - SQL-020
  - AKS-ISTIO-018
  - APP-SUPPLY-001
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: azure-sql
    shared_service_effective_scope: in_scope
    operating_model_target: active_standby
    connectivity_model_target: failover_group_listener
    authoritative_state: true
    kafka_operating_scenario: not_applicable
  context_references:
  - CFS-001
  - CFS-002
  - CFS-003
  - CFS-004
  observed_behavior: The six test classes (89 test methods) are unit tests with mocked collaborators. QualificationUtilsTest only asserts that getDefaultRetry() is not null and checks three classification inputs; RefundQualificationServiceTest checks error propagation without exercising the 5s timeout; CustomerCohortServiceTest asserts the default cohort for mocked errors. No @SpringBootTest, @DataR2dbcTest or Testcontainers test exists (count 0), and no test covers the health indicator, probe groups, pool recovery, startup with the database or Config Server unavailable, or graceful shutdown. Two classes use JUnit 4 without a vintage engine (execution unverified, UNC-011).
  risk_statement: The behaviors in F-001 and F-004 to F-007, and any change made to fix them, cannot be shown to work under database failover, slowness or Config Server loss, and Boot BOM or pinned r2dbc upgrades can change pool and driver behavior without detection.
  required_behavior: Automated tests cover deadline expiry, retry execution and classification, health indicator bounds, pool recovery after broken connections, startup with dependencies unavailable and graceful shutdown on the reactive stack.
  validation_expectation: The listed tests run in the standard build and fail when the corresponding behavior regresses.
  evidence_boundary: Testing only. Platform topology is simulated, not provisioned.
  evidence_gaps:
  - EG-011
  framework_defaults_cited: []
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: resiliency
    qualification_status: qualified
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
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-009: Configuration caches never expire and their size is hard-coded

**Observed behavior.** CacheConfig builds policyConfigCache and channelConfigCache with Caffeine.newBuilder().maximumSize(10).build(): no expireAfterWrite, expireAfterAccess or refreshAfterWrite (count 0), and the size is a literal. Entries are replaced only by size eviction or by DELETE /cache/clear/... on the single instance that receives the request; the service code puts non-empty results only.

**Risk.** Rule and channel configuration changed in Azure SQL is not picked up until each pod is evicted separately or restarted, so different pods and regions can apply different rules for an unbounded period.

**Required behavior.** Each cache has a documented, configurable staleness bound (TTL or refresh) and a configurable size.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-009-01` (EV-B-009, primary): `source/src/main/java/com/safeway/ocrr/config/CacheConfig.java` lines 13-30, symbol `maximumSize`

```java
@Configuration
@EnableCaching
public class CacheConfig {


    @Bean
    public Cache<String, List<PolicyConfig>> policyConfigCache() {
        return Caffeine.newBuilder()
                .maximumSize(10)
                .build();
    }

    @Bean
    public Cache<String, List<ChannelConfig>> channelConfigCache() {
        return Caffeine.newBuilder()
                .maximumSize(10)
                .build();
    }
```

`EV-F-009-02` (EV-B-014, supporting): `source/src/main/java/com/safeway/ocrr/controller/CacheController.java` lines 43-63, symbol `evictCache`

```java
    @DeleteMapping("/cache/clear/policy-config/{cacheName}")
    public ResponseEntity<String> evictPolicyCache(@PathVariable String cacheName) {
        return evictCache(policyConfigCache, cacheName);
    }

    @GetMapping("/cache/show/channel-config")
    public ResponseEntity<?> showChannelConfigCache() {
        return ResponseEntity.ok(channelConfigCache.asMap());
    }

    @GetMapping("/cache/show/policy-config")
    public ResponseEntity<?> showPolicyConfigCache() {
        return ResponseEntity.ok(policyConfigCache.asMap());
    }

    private ResponseEntity<String> evictCache(Cache<String, ?> cache, String cacheName) {
        cache.invalidate(cacheName);
        String response = cacheName + " cache eviction requested";
        log.info(response);
        return ResponseEntity.ok(response);
    }
```

`EV-F-009-03` (EV-B-023, supporting): `source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java` lines 30-47, symbol `retryWhen`

```java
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
                .retryWhen(getDefaultRetry())
                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
    }
```

```yaml
finding:
  finding_id: F-009
  title: Configuration caches never expire and their size is hard-coded
  finding_status: verified
  primary_control: APP-CACHE-006
  primary_control_title: Cache null and stale semantics are explicit
  standard: springboot-aks-active-active-master
  severity: high
  severity_basis: declared severity of primary control APP-CACHE-006
  category: cache
  related_controls:
  - APP-CACHE-001
  - APP-CACHE-002
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: not_applicable
    shared_service_effective_scope: not_applicable
    kafka_operating_scenario: not_applicable
  context_references:
  - CFS-006
  observed_behavior: 'CacheConfig builds policyConfigCache and channelConfigCache with Caffeine.newBuilder().maximumSize(10).build(): no expireAfterWrite, expireAfterAccess or refreshAfterWrite (count 0), and the size is a literal. Entries are replaced only by size eviction or by DELETE /cache/clear/... on the single instance that receives the request; the service code puts non-empty results only.'
  risk_statement: Rule and channel configuration changed in Azure SQL is not picked up until each pod is evicted separately or restarted, so different pods and regions can apply different rules for an unbounded period.
  required_behavior: Each cache has a documented, configurable staleness bound (TTL or refresh) and a configurable size.
  validation_expectation: Tests with a fake ticker show entries expire or refresh after the configured bound.
  evidence_boundary: Repository code only. The current behavior also keeps cached configuration available during a database outage; a staleness bound must preserve the intended degraded-mode behavior, which is a design decision.
  evidence_gaps: []
  framework_defaults_cited:
  - id: FD-H-015
    fact: 'Boot provides no cache health indicator: there is no management.health.*cache* key, and the only cache-related auto-configurations are CachesEndpointAutoConfiguration (caches endpoint, not in default web exposure) and CacheMetricsAutoConfiguration. The Caffeine Cache beans in this repository therefore contribute nothing to health.'
    evidence_class: framework_default_not_repository_evidence
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: non_resiliency
    qualification_status: not_qualified
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: correctness
    classification_rationale: 'No credible failure scenario turns this into a failover, recovery or availability impact: a database failure is masked by the cache rather than caused by it, and stale rules are a consistency and maintainability concern. Retained as non_resiliency.'
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-010: Cache-aside loads do not coalesce concurrent misses

**Observed behavior.** ChannelConfigService.getChannelConfig and PolicyConfigService.getPoliciesWithCache read with getIfPresent and, on a miss, run the database query and put the list only after it completes. There is no loader (Cache.get with a mapping function, AsyncCache) or shared in-flight publisher, so every concurrent miss for the same key runs its own query with up to 3 retries.

**Risk.** After startup before warm-up completes, after a failed warm-up, or after a manual eviction, concurrent requests for the same key each query the database; the 10-connection pool bounds the concurrency per pod.

**Required behavior.** Concurrent misses for the same key share one load.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-010-01` (EV-B-023, primary): `source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java` lines 30-47, symbol `retryWhen`

```java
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
                .retryWhen(getDefaultRetry())
                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
    }
```

`EV-F-010-02` (EV-B-028, supporting): `source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java` lines 32-49, symbol `getPoliciesWithCache`

```java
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
                .retryWhen(getDefaultRetry())
                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));
    }
```

```yaml
finding:
  finding_id: F-010
  title: Cache-aside loads do not coalesce concurrent misses
  finding_status: verified
  primary_control: APP-CACHE-004
  primary_control_title: Cache loading coalesces concurrent misses
  standard: springboot-aks-active-active-master
  severity: high
  severity_basis: declared severity of primary control APP-CACHE-004
  category: cache
  related_controls: []
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: not_applicable
    shared_service_effective_scope: not_applicable
    kafka_operating_scenario: not_applicable
  context_references:
  - CFS-005
  observed_behavior: ChannelConfigService.getChannelConfig and PolicyConfigService.getPoliciesWithCache read with getIfPresent and, on a miss, run the database query and put the list only after it completes. There is no loader (Cache.get with a mapping function, AsyncCache) or shared in-flight publisher, so every concurrent miss for the same key runs its own query with up to 3 retries.
  risk_statement: After startup before warm-up completes, after a failed warm-up, or after a manual eviction, concurrent requests for the same key each query the database; the 10-connection pool bounds the concurrency per pod.
  required_behavior: Concurrent misses for the same key share one load.
  validation_expectation: A concurrency test shows N simultaneous misses cause one repository call.
  evidence_boundary: Repository code only.
  evidence_gaps: []
  framework_defaults_cited: []
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: non_resiliency
    qualification_status: not_qualified
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: performance
    classification_rationale: The duplicate load is bounded by the 10-connection pool per pod against small configuration tables; no material availability or recovery impact is established. Retained as non_resiliency.
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-011: Database credentials are committed in the local-profile configuration file

**Observed behavior.** source/src/main/resources/application-local.yml (profile local) contains literal db.username and db.password values for the dev Azure SQL server alongside a db.url with encrypt=true and trustServerCertificate=true. Values are redacted in this artifact. The file is packaged under src/main/resources.

**Risk.** Anyone with repository or artifact access can read working database credentials; the file ships inside the application jar.

**Required behavior.** No credential values are committed; the local profile reads credentials from environment variables or a developer secret store, and the exposed credentials are rotated.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-011-01` (EV-A-039, primary): `source/src/main/resources/application-local.yml` lines 5-8, symbol `db:`

```yml
db:
 url: 'r2dbc:sqlserver://ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433/ocrr-omni-dev-westus-sqldb-01?encrypt=true&trustServerCertificate=true&hostNameInCertificate=*.database.windows.net'
 username: <redacted>
 password: <redacted>
```

```yaml
finding:
  finding_id: F-011
  title: Database credentials are committed in the local-profile configuration file
  finding_status: verified
  primary_control: AKS-ISTIO-016
  primary_control_title: Repository-owned workload security avoids embedded credentials and sensitive telemetry
  standard: aks-istio
  severity: critical
  severity_basis: declared severity of primary control AKS-ISTIO-016
  category: security
  related_controls: []
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  capability_control_class: application_side
  dependency_context:
    dependency: aks-istio
    shared_service_effective_scope: in_scope
    kafka_operating_scenario: not_applicable
  context_references: []
  observed_behavior: source/src/main/resources/application-local.yml (profile local) contains literal db.username and db.password values for the dev Azure SQL server alongside a db.url with encrypt=true and trustServerCertificate=true. Values are redacted in this artifact. The file is packaged under src/main/resources.
  risk_statement: Anyone with repository or artifact access can read working database credentials; the file ships inside the application jar.
  required_behavior: No credential values are committed; the local profile reads credentials from environment variables or a developer secret store, and the exposed credentials are rotated.
  validation_expectation: A repository secret scan finds no credential values in configuration files.
  evidence_boundary: The finding concerns the committed secret. The dev host and trustServerCertificate=true are scoped to profile local and are recorded as observations only; the production endpoint and TLS options remain an evidence gap (EG-005, CSF-001).
  evidence_gaps:
  - EG-005
  framework_defaults_cited: []
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: non_resiliency
    qualification_status: not_qualified
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: security
    classification_rationale: Credential exposure is a security concern; no failure scenario affecting availability, failover or recovery is established.
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
### F-012: Logs and telemetry carry no region or instance identity

**Observed behavior.** application.yml defines no logging pattern, MDC field or meter tag; MDC use count is 0 and no code reads a region or instance value. Log lines identify requestId, uuid and source only.

**Risk.** Without platform-side enrichment, logs and metrics from westus2 and westus cannot be told apart by the application's own telemetry after a regional switchover.

**Required behavior.** Telemetry includes a deployment-injected region (and instance) dimension with bounded cardinality.

Repository evidence (display copy with LF line endings; the authoritative excerpt is `original_source_excerpt` in the record below):

`EV-F-012-01` (EV-H-010, primary): `source/src/main/resources/application.yml` lines 1-27, symbol `application.yml (whole file)`

```yml
spring:
  application:
    name: ocrr-refund-qualification
server:
  compression:
    enabled: true
    min-response-size: 1024
  port: 7878


refund-qualification:
  sla-days: 2
  cohort-mapping:
    Standard: Low
    Moderate: Medium
    Restricted: High
  log-sampling-enabled: false
  log-sample-rate: 0.1
  polciy-approved-reason-codes:
    '1000016' : 'NO_SHOW'
    '1000040' : 'CUSTOMER_ CANCELLED'
    '1000045' : 'DELIVERED_WRONG_ADDRESS'
    '1000041' : 'UNDELIVERABLE'

poolInitialSize: 1
poolMaxSize: 10
maxIdleTime: 20
```

`EV-F-012-02` (EV-B-025, supporting): `source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java` lines 45-67, symbol `onErrorResume`

```java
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
                        .doOnNext(resp -> log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source)))
                .onErrorResume(throwable -> {
                    log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());
                    return Mono.just(defaultCohortResponse(requestId, uuid, source));
                })
                .doFinally(signalType -> {
                    long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();
                    log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);
                });
    }
```

```yaml
finding:
  finding_id: F-012
  title: Logs and telemetry carry no region or instance identity
  finding_status: verified
  primary_control: APP-AA-015
  primary_control_title: Regional identity is present in telemetry
  standard: springboot-aks-active-active-master
  severity: medium
  severity_basis: declared severity of primary control APP-AA-015
  category: observability
  related_controls:
  - AKS-ISTIO-013
  activation_route: always_loaded_master
  activation_signal: not_applicable
  evaluation_mode: full
  capability_control_class: not_applicable
  dependency_context:
    dependency: not_applicable
    shared_service_effective_scope: not_applicable
    kafka_operating_scenario: not_applicable
  context_references:
  - TAE-001
  observed_behavior: application.yml defines no logging pattern, MDC field or meter tag; MDC use count is 0 and no code reads a region or instance value. Log lines identify requestId, uuid and source only.
  risk_statement: Without platform-side enrichment, logs and metrics from westus2 and westus cannot be told apart by the application's own telemetry after a regional switchover.
  required_behavior: Telemetry includes a deployment-injected region (and instance) dimension with bounded cardinality.
  validation_expectation: A logging test shows the region value from configuration appears in log output.
  evidence_boundary: Platform log collectors may add cluster or region metadata; that is external and not asserted.
  evidence_gaps:
  - EG-002
  framework_defaults_cited: []
  finding_classification:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: 1.1.0
    type: non_resiliency
    qualification_status: not_qualified
    resiliency_domains: []
    failure_scenario: not_applicable
    target_architecture_element: not_applicable
    causal_mechanism: not_applicable
    material_impact: not_applicable
    non_resiliency_category: other
    classification_rationale: Telemetry improvements default to non_resiliency; repository evidence does not show that the gap prevents failure detection or failover verification, because platform enrichment may supply the region.
  remediation_priority: not_assigned_in_step_2
  repository_evidence:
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
```
## Health and Probe Coverage Summary

User emphasis: health checks and probes. All 38 health-related controls that Step 1 lists for evaluation are covered below with their outcome, evidence and external evidence gap; the 14 traceability-only controls from standards that are not loaded stay not_applicable. Evidence requirements were not lowered.

Key health facts (repository evidence unless marked FD):

* The only repository health contributor is the imperative `r2dbcHealthIndicator` (SELECT 1, `block()` with no timeout), which replaces Spring Boot's R2DBC contributor (EV-B-005, EV-H-016, FD-H-009). Its unbounded execution is finding F-001.
* Repository configuration sets no `management.*` key. Under framework defaults the liveness and readiness groups hold only availability state, so Azure SQL appears only in aggregate `/actuator/health` (FD-H-005 to FD-H-008). Server-delivered `management.*` keys are unresolved (CFG-SRC-001, EG-002), so readiness and liveness composition stays not_assessed.
* No probe definition exists in the repository; probe targets, timings, termination grace and preStop are in external Helm values (EG-004).
* Startup warm-ups subscribe without blocking and do not gate readiness (EV-H-018, EV-H-019, FD-H-023). Config Server bootstrap has no fail-fast or retry and defaults to a dev westus host (F-007).
* Shutdown relies on framework defaults (graceful, 30s per phase, REFUSING_TRAFFIC before lifecycle stop: FD-H-020 to FD-H-022); `server.shutdown` and the phase timeout are unresolved server-delivered keys (EG-003).

### Health Controls Evaluated (38)

| Control | Standard | Relation | Outcome | Finding | Evidence IDs | External evidence gap |
|---|---|---|---|---|---|---|
| APP-AA-007 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, EV-H-011, EV-H-016, FD-H-005, FD-H-007 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-AA-008 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, EV-H-016, FD-H-007, FD-H-008, FD-H-016 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement); EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| APP-AA-009 | springboot-aks-active-active-master | primary | non_compliant | F-001 (related) | EV-B-005, EV-H-016, FD-H-012, FD-H-013 | none |
| APP-AA-013 | springboot-aks-active-active-master | primary | non_compliant | F-007 (related) | EV-A-035, EV-A-042, EV-H-018, EV-H-019, FD-H-019 | none |
| APP-AA-017 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, EV-H-011, EV-H-026, FD-H-020, FD-H-021, FD-H-022 | EG-003 Server-delivered server.shutdown and spring.lifecycle.timeout-per-shutdown-phase; EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| APP-DISC-002 | springboot-aks-active-active-master | primary | not_applicable (no_discovery_client) |  | FD-H-027 | none |
| APP-HTTP-005 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, FD-H-018, FD-H-007 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-ACT-001 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, EV-H-011, EV-H-002, FD-H-001, FD-H-024 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-ACT-002 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) |  | EV-H-002, FD-H-001 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement); EG-007 ocrr-common-core rc-1.1-20261012-12 contents |
| APP-ACT-003 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) |  | EV-B-005, FD-H-004 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-HEALTH-001 | springboot-aks-active-active-master | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, EV-H-011, FD-H-025 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| APP-HEALTH-002 | springboot-aks-active-active-master | primary | not_applicable (no_cached_health_state) |  | EV-B-005, FD-H-018 | none |
| APP-PROC-001 | springboot-aks-active-active-master | primary | not_applicable (single_process) |  | EV-B-001 | none |
| APP-AA-018 | springboot-aks-active-active-master | adjacent | non_compliant | F-008 (primary) | EV-B-063, EV-B-065, EV-B-068, EV-B-061 | none |
| APP-HTTP-001 | springboot-aks-active-active-master | adjacent | non_compliant | F-001 (related) | EV-B-005, FD-H-012 | none |
| APP-CACHE-005 | springboot-aks-active-active-master | adjacent | compliant |  | EV-H-018, EV-H-019, EV-H-020, EV-H-021 | none |
| APP-CONF-011 | springboot-aks-active-active-master | adjacent | non_compliant | F-007 (primary) | EV-A-035, EV-A-025, EV-A-050, FD-H-019 | none |
| APP-OBS-002 | springboot-aks-active-active-master | adjacent | not_applicable (request_driven_only) |  | none | none |
| SQL-006 | azure-sql | primary | not_assessed (external_configuration_unresolved) |  | EV-H-016, EV-H-010, FD-H-007, FD-H-009 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement); EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| SQL-015 | azure-sql | primary | non_compliant | F-001 (primary) | EV-B-005, EV-H-016, EV-H-015, FD-H-009, FD-H-012, FD-H-013 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| SQL-010 | azure-sql | adjacent | non_compliant | F-006 (primary) | EV-H-014, EV-H-015, FD-B-002, FD-B-003 | EG-013 ConnectionPool close at context shutdown and effective background eviction |
| JVM-014 | jvm-runtime | primary | not_assessed (external_evidence_required) |  | EV-H-018, EV-H-019, EV-H-026, FD-H-023 | EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| JVM-015 | jvm-runtime | primary | not_assessed (assessment_domain_disabled) |  | none | EG-008 JVM options, container entrypoint and base image |
| JVM-016 | jvm-runtime | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, EV-H-026, FD-H-020, FD-H-021, FD-H-022 | EG-003 Server-delivered server.shutdown and spring.lifecycle.timeout-per-shutdown-phase; EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| JVM-017 | jvm-runtime | primary | not_applicable (request_driven_only) |  | EV-B-001 | none |
| JVM-018 | jvm-runtime | primary | not_assessed (evidence_insufficient) |  | EV-B-004 | EG-013 ConnectionPool close at context shutdown and effective background eviction |
| JVM-019 | jvm-runtime | adjacent | not_applicable (no_durable_work) |  | EV-B-018 | none |
| JVM-021 | jvm-runtime | adjacent | not_assessed (external_evidence_required) |  | EV-B-030 | EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop; EG-009 Inbound ingress path and caller timeout budgets |
| JVM-022 | jvm-runtime | adjacent | not_applicable (no_runtime_change) |  | none | none |
| AKS-ISTIO-001 | aks-istio | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, EV-H-016, FD-H-005, FD-H-006, FD-H-007 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement); EG-012 Effective server.port and APP_CONTEXT_PATH |
| AKS-ISTIO-002 | aks-istio | primary | not_applicable (startup_not_long_running) |  | EV-H-018, EV-H-019, EV-B-005 | none |
| AKS-ISTIO-003 | aks-istio | primary | not_assessed (external_configuration_unresolved) |  | EV-H-016, FD-H-007, FD-H-009 | EG-002 Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement) |
| AKS-ISTIO-004 | aks-istio | primary | not_applicable (no_companion_process) |  | none | none |
| AKS-ISTIO-011 | aks-istio | primary | not_assessed (integration_unconfirmed_in_repository) |  | none | EG-010 Istio service mesh use |
| AKS-ISTIO-012 | aks-istio | primary | not_assessed (external_configuration_unresolved) |  | EV-H-010, EV-H-026, FD-H-020, FD-H-021, FD-H-022 | EG-003 Server-delivered server.shutdown and spring.lifecycle.timeout-per-shutdown-phase; EG-004 Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop |
| AKS-ISTIO-013 | aks-istio | adjacent | non_compliant | F-012 (related) | EV-H-010, EV-B-025 | none |
| AKS-ISTIO-014 | aks-istio | adjacent | not_applicable (request_driven_only) |  | none | none |
| AKS-ISTIO-018 | aks-istio | adjacent | non_compliant | F-008 (related) | EV-B-063, EV-B-065 | none |

### Traceability-Only Health Controls from Standards Not Loaded (14)

| Control | Standard | Relation | Outcome | Reason |
|---|---|---|---|---|
| GLB-001 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-002 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-003 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-004 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-007 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-008 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-009 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-012 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-017 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-018 | springboot-appgateway-glb.md | primary | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| GLB-011 | springboot-appgateway-glb.md | adjacent | not_applicable | not loaded: appgateway-glb not activated (no_signal_matched) |
| HTTP-009 | springboot-http-client.md | primary | not_applicable | not loaded: http-client not activated (declared_only_dependency) |
| HTTP-002 | springboot-http-client.md | adjacent | not_applicable | not loaded: http-client not activated (declared_only_dependency) |
| APIM-007 | springboot-apim.md | primary | not_applicable | not loaded: apim not activated (no_signal_matched) |

```yaml
health_probe_coverage_summary:
  source: inventory health_probe_controls_for_step2
  listed: 52
  evaluated: 38
  traceability_only_not_loaded: 14
  evaluated_by_status:
    compliant: 1
    non_compliant: 9
    not_assessed: 18
    not_applicable: 10
    accepted_risk: 0
  evaluated_primary_by_status:
    compliant: 0
    non_compliant: 3
    not_assessed: 17
    not_applicable: 6
    accepted_risk: 0
  evaluated_adjacent_by_status:
    compliant: 1
    non_compliant: 6
    not_assessed: 1
    not_applicable: 4
    accepted_risk: 0
  traceability_only_by_status:
    not_applicable: 14
  health_findings:
  - F-001
  - F-006
  - F-007
  - F-008
  - F-012
  external_evidence_gaps:
  - EG-002
  - EG-003
  - EG-004
  - EG-007
  - EG-008
  - EG-009
  - EG-010
  - EG-012
  - EG-013
  architecture_follow_ups:
  - AF-001
  - AF-004
```
## Evidence Gaps, Follow-Ups, and Observations

Evidence gaps make the affected controls or sub-criteria not_assessed; they never create findings. CSF-001 is approved-context provenance and appears only here and in control rationales, never in repository evidence.

```yaml
evidence_gaps:
- id: EG-001
  ref: UNC-002
  source_id: CFG-SRC-001
  subject: Server-delivered db.url, db.username and db.password for non-local profiles
  detail: No Config Server mirror is supplied (user decision). The production endpoint, its driver options (connectTimeout, lockWaitTimeout, applicationIntent) and the credentials remain not_assessed evidence gaps.
  affects:
  - SQL-001
  - SQL-017
  - SQL-019
  - APP-AA-003
  resolution: Accepted evidence gap; supply a declared Config Server mirror to resolve.
- id: EG-002
  ref: UNC-002
  source_id: CFG-SRC-001
  subject: Server-delivered management.* keys (web exposure, health groups, probes, show-details, health indicator enablement)
  detail: Step 1 records management.* with provenance unresolved. Repository files set none of these keys, so Spring Boot defaults apply unless the Config Server delivers values. Health-group membership, exposure and detail visibility therefore stay not_assessed.
  affects:
  - APP-AA-007
  - APP-AA-008
  - APP-HTTP-005
  - APP-ACT-001
  - APP-ACT-002
  - APP-ACT-003
  - APP-HEALTH-001
  - SQL-006
  - AKS-ISTIO-001
  - AKS-ISTIO-003
  - APP-CONF-010
  - APP-LOG-002
  - JVM-020
  - APP-OBS-001
  resolution: Supply the server-delivered configuration (mirror) or the deployed effective configuration.
- id: EG-003
  ref: UNC-002
  source_id: CFG-SRC-001
  subject: Server-delivered server.shutdown and spring.lifecycle.timeout-per-shutdown-phase
  detail: Step 1 records both keys with provenance unresolved. Framework defaults (graceful, 30s) apply only when the server delivers no value.
  affects:
  - APP-AA-017
  - JVM-016
  - AKS-ISTIO-012
  resolution: Supply the server-delivered configuration (mirror).
- id: EG-004
  ref: UNC-005
  source_id: not_applicable
  subject: Kubernetes liveness, readiness and startup probe definitions, termination grace period and preStop
  detail: Probe definitions are not in the repository (presence scan count 0); deployment parameter files reference external Helm values (deployment_configuration disabled). Whether probes target /actuator/health/liveness and /readiness or the aggregate /actuator/health is unknown.
  affects:
  - APP-AA-008
  - JVM-014
  - JVM-016
  - JVM-021
  - AKS-ISTIO-001
  - AKS-ISTIO-012
  resolution: External deployment evidence (Helm values) from the platform owner.
- id: EG-005
  ref: CSF-001
  source_id: CFG-SRC-001
  subject: Customer-stated production db.url targets server-specific hosts with trustServerCertificate=true
  detail: CSF-001 (approved-context provenance, not repository evidence) states that production db.url uses ocrr-omni-prod-westus-sqlsrv-01 / ocrr-omni-prod-eastus-sqlsrv-01 rather than a failover-group listener, with trustServerCertificate=true. It establishes applicability of SQL-001, SQL-017 and SQL-019 and is recorded as an assumption; it produces no non_compliant result by itself.
  affects:
  - SQL-001
  - SQL-017
  - SQL-019
  resolution: Supply a declared mirror of the server-side configuration or an approved evidence handoff for the production db.url.
- id: EG-006
  ref: UNC-012
  source_id: not_applicable
  subject: Azure SQL failover group deployment, listener DNS name, database membership and failover policy
  detail: Approved context lists these as external evidence required. Absence is not a code defect.
  affects:
  - SQL-017
  - SQL-019
  resolution: External evidence from the database platform owner.
- id: EG-007
  ref: UNC-001
  source_id: not_applicable
  subject: ocrr-common-core rc-1.1-20261012-12 contents
  detail: The internal library is not in the repository or local Maven cache. It may contribute WebFilters, security, health contributors, tracing exporters or auto-configuration.
  affects:
  - APP-API-001
  - APP-ACT-002
  - APP-OBS-001
  - APP-LOG-001
  resolution: Customer to supply the artifact or its source.
- id: EG-008
  ref: disabled_domain_artifacts
  source_id: not_applicable
  subject: JVM options, container entrypoint and base image
  detail: JVM option tokens count 0 in enabled-domain files. JVM options and the entrypoint can only live in the Dockerfile (container_build disabled), Actionsfile parameter files (deployment_configuration disabled) or the platform.
  affects:
  - JVM-002
  - JVM-003
  - JVM-005
  - JVM-006
  - JVM-007
  - JVM-008
  - JVM-009
  - JVM-015
  - APP-SUPPLY-002
  resolution: Enable container_build/deployment_configuration in assessment scope or supply external runtime evidence.
- id: EG-009
  ref: UNC-007
  source_id: not_applicable
  subject: Inbound ingress path and caller timeout budgets
  detail: APIM, Application Gateway or Global Load Balancer use is unknown in approved context; caller and gateway timeouts are unknown.
  affects:
  - JVM-021
  - APP-API-001
  resolution: Architecture confirmation.
- id: EG-010
  ref: UNC-008
  source_id: not_applicable
  subject: Istio service mesh use
  detail: aks-istio is capability-activated; Istio patterns count 0 and mesh use is unconfirmed.
  affects:
  - AKS-ISTIO-007
  - AKS-ISTIO-008
  - AKS-ISTIO-009
  - AKS-ISTIO-011
  resolution: Architecture confirmation.
- id: EG-011
  ref: UNC-006
  source_id: not_applicable
  subject: Resolved Spring Boot and Spring Cloud artifact versions
  detail: Framework default facts were verified on Spring Boot 3.5.4 and Spring Cloud 4.3.0/4.2.1 artifacts; the declared 3.5.3 and 4.1.1 artifacts are not cached and no dependency tree was produced.
  affects:
  - APP-CONF-011
  - SQL-014
  resolution: Build-environment dependency tree.
- id: EG-012
  ref: UNC-004
  source_id: CFG-SRC-001
  subject: Effective server.port and APP_CONTEXT_PATH
  detail: Two repository values exist for server.port (7878 and ${SERVER_PORT:8080}); the health and probe URL depends on the effective port and base path.
  affects:
  - AKS-ISTIO-001
  resolution: Deployment configuration (external).
- id: EG-013
  ref: UNC-010
  source_id: not_applicable
  subject: ConnectionPool close at context shutdown and effective background eviction
  detail: The pool is closed only through Spring's inferred destroy method (not verified at runtime); r2dbc-pool background eviction for this configuration is unverified (FD-B-003, medium confidence).
  affects:
  - JVM-018
  - SQL-010
  resolution: Runtime verification.
- id: EG-014
  ref: not_applicable
  source_id: not_applicable
  subject: Data classification of identifiers written to logs
  detail: Log statements include requestId, customer uuid, orderId, refundId and source. Whether the customer uuid is personal data under the organization's classification is not stated in approved context, and the full log-statement catalog was not inventoried.
  affects:
  - APP-LOG-001
  resolution: Data-classification decision from the application owner.
```
```yaml
architecture_and_evidence_follow_ups:
- id: AF-001
  type: architecture_governance
  route_to: architecture_governance_review
  subject: Readiness gating on Azure SQL under a shared failover-group listener
  detail: The target uses one failover-group read-write listener for both regions (active-standby). SQL-015 and APP-HTTP-005 caveats require architecture review before Azure SQL gates readiness. Decide whether the active region's readiness should withdraw on sustained SQL loss given that cached configuration and the cohort default still answer requests.
  related:
  - APP-AA-007
  - SQL-006
  - SQL-015
  - APP-HTTP-005
  - AKS-ISTIO-003
- id: AF-002
  type: evidence_required
  route_to: customer_evidence_handoff
  subject: Production db.url endpoint and TLS options
  detail: Confirm whether production db.url uses the approved failover-group read-write listener. CSF-001 states server-specific hosts with trustServerCertificate=true; until a mirror or approved evidence is supplied, SQL-001, SQL-017 and SQL-019 endpoint sub-criteria stay not_assessed.
  related:
  - SQL-001
  - SQL-017
  - SQL-019
- id: AF-003
  type: product_decision
  route_to: application_owner
  subject: Acceptability of eligibility decisions computed from the default cohort during a database failure
  detail: F-002 records that any cohort lookup failure yields a successful default cohort that feeds the eligibility decision. Whether degraded decisions are acceptable, must be flagged, or must fail is a business decision for Step 3A approval.
  related:
  - APP-REACT-003
  - APP-CORRECT-002
  - APP-FALLBACK-001
- id: AF-004
  type: evidence_required
  route_to: platform_owner
  subject: External probe definitions and termination budget
  detail: Supply the Helm values for liveness, readiness and startup probes, terminationGracePeriodSeconds and preStop so that probe-target and shutdown-budget controls can be evaluated.
  related:
  - APP-AA-008
  - JVM-016
  - JVM-021
  - AKS-ISTIO-001
  - AKS-ISTIO-012
- id: AF-005
  type: evidence_required
  route_to: customer_evidence_handoff
  subject: ocrr-common-core artifact
  detail: Supply the internal library to evaluate endpoint authorization, tracing export and any contributed health indicators.
  related:
  - APP-API-001
  - APP-OBS-001
  - APP-ACT-002
```
```yaml
observations:
- id: OBS-001
  subject: Two repository values for server.port
  detail: application.yml sets 7878 and bootstrap.yml sets ${SERVER_PORT:8080}; the effective port (and so the health URL) is unresolved (UNC-004).
  ev:
  - EV-A-032
  - EV-A-037
- id: OBS-002
  subject: spring-boot-maven-plugin version differs from the parent
  detail: The plugin is pinned to 3.3.0 while the parent is 3.5.3; no control maps this build hygiene item.
  ev:
  - EV-A-029
  - EV-A-001
- id: OBS-003
  subject: Spring Cloud starters pinned below the imported BOM
  detail: spring-cloud-starter-config and -bootstrap are pinned to 4.1.1 while the Spring Cloud BOM 2025.0.1 is imported; resolved transitive versions are unverified (UNC-006).
  ev:
  - EV-A-025
  - EV-A-026
  - EV-A-027
- id: OBS-004
  subject: Local profile targets a regional dev server with trustServerCertificate=true
  detail: application-local.yml (profile local only) names ocrr-omni-dev-westus-sqlsrv-01 with trustServerCertificate=true. Scoped to the local profile, it is not the production read-write path and produces no SQL-001/SQL-017 result; CSF-001 production statements remain context (EG-005).
  ev:
  - EV-A-039
- id: OBS-005
  subject: JUnit 4 classes without a vintage engine
  detail: Two test classes use JUnit 4 runners and the pom declares no junit-vintage-engine; whether they execute is unverified (UNC-011). CustomerCohortControllerTest expects 404 on an empty Mono although src/main has no empty-to-404 mapping.
  ev:
  - EV-B-060
  - EV-B-061
  - EV-B-062
- id: OBS-006
  subject: CohortRepository ID type differs from the entity @Id type
  detail: CohortRepository declares ID type String while CohortEntity @Id household_id is Long; only the derived findByCustomerUuid query is used.
  ev:
  - EV-B-019
  - EV-B-020
```
```yaml
inventory_exceptions: []
evaluation_exceptions: []
handoff_exceptions: []
dependency_standard_gaps_preserved:
- spring-cloud-config-server
registry_gap_handling: spring-cloud-config-server has no dependency standard (entry_missing); no substitute standard was loaded. APP-CONF-011 is a master control and was evaluated.
```
### JVM Runtime Assessment

```yaml
jvm_runtime_assessment:
  effective_jdk: '17'
  runtime_source: build
  container_awareness: not_assessed
  heap_strategy: unknown
  garbage_collector: unknown
  virtual_threads:
    status: not_detected
    applicability: not_applicable
  graceful_shutdown:
    status: not_assessed
    platform_budget_alignment: unknown
  evidence_gaps:
  - EG-003
  - EG-004
  - EG-008
  applicable_controls:
  - JVM-001
  - JVM-002
  - JVM-003
  - JVM-004
  - JVM-005
  - JVM-006
  - JVM-007
  - JVM-008
  - JVM-009
  - JVM-014
  - JVM-015
  - JVM-016
  - JVM-018
  - JVM-020
  - JVM-021
  not_assessed_controls:
  - JVM-002
  - JVM-003
  - JVM-005
  - JVM-006
  - JVM-007
  - JVM-008
  - JVM-009
  - JVM-014
  - JVM-015
  - JVM-016
  - JVM-018
  - JVM-020
  - JVM-021
```
## Scorecard

Assessed compliance = compliant / (compliant + non_compliant). Controls that are not_assessed or not_applicable are excluded from the ratio and reported separately; the ratio is not a readiness score.

| Standard | Controls | Compliant | Non-compliant | Not assessed | Not applicable | Accepted risk | Assessed compliance |
|---|---|---|---|---|---|---|---|
| springboot-aks-active-active-master | 86 | 9 | 20 | 16 | 41 | 0 | 31.0% |
| azure-sql | 20 | 1 | 11 | 3 | 5 | 0 | 8.3% |
| jvm-runtime | 22 | 2 | 0 | 13 | 7 | 0 | 100.0% |
| aks-istio | 18 | 0 | 4 | 7 | 7 | 0 | 0.0% |
| total | 146 | 12 | 35 | 39 | 60 | 0 | 25.5% |

| Severity | Resiliency | Non-resiliency | Total |
|---|---|---|---|
| critical | 6 | 1 | 7 |
| high | 1 | 3 | 4 |
| medium | 0 | 1 | 1 |
| low | 0 | 0 | 0 |
| total | 7 | 5 | 12 |

```yaml
scorecard:
  by_standard:
  - standard: springboot-aks-active-active-master
    controls: 86
    compliant: 9
    non_compliant: 20
    not_assessed: 16
    not_applicable: 41
    accepted_risk: 0
    assessed_compliance: 31.0%
  - standard: azure-sql
    controls: 20
    compliant: 1
    non_compliant: 11
    not_assessed: 3
    not_applicable: 5
    accepted_risk: 0
    assessed_compliance: 8.3%
  - standard: jvm-runtime
    controls: 22
    compliant: 2
    non_compliant: 0
    not_assessed: 13
    not_applicable: 7
    accepted_risk: 0
    assessed_compliance: 100.0%
  - standard: aks-istio
    controls: 18
    compliant: 0
    non_compliant: 4
    not_assessed: 7
    not_applicable: 7
    accepted_risk: 0
    assessed_compliance: 0.0%
  total:
    controls: 146
    compliant: 12
    non_compliant: 35
    not_assessed: 39
    not_applicable: 60
    accepted_risk: 0
    assessed_compliance: 25.5%
  findings:
    total: 12
    verified: 12
    conditional: 0
    by_severity:
      critical: 7
      high: 4
      medium: 1
      low: 0
    by_classification:
      resiliency: 7
      non_resiliency: 5
    by_classification_and_severity:
      resiliency:
        critical: 6
        high: 1
        medium: 0
        low: 0
      non_resiliency:
        critical: 1
        high: 3
        medium: 1
        low: 0
  health_probe_controls:
    evaluated: 38
    compliant: 1
    non_compliant: 9
    not_assessed: 18
    not_applicable: 10
    accepted_risk: 0
```
## Assessment Summary

The service is a read-only reactive (WebFlux + R2DBC) refund-eligibility API whose only runtime dependency is Azure SQL; configuration, including the SQL connection, comes from a Spring Cloud Config Server at bootstrap. 146 controls were evaluated across the master, azure-sql, jvm-runtime and aks-istio standards: 12 compliant, 35 non_compliant, 39 not_assessed and 60 not_applicable.

Twelve root-cause findings were recorded, all verified: 7 resiliency (F-001, F-002, F-004, F-005, F-006, F-007, F-008) and 5 non_resiliency (F-003, F-009, F-010, F-011, F-012). The resiliency findings concern the unbounded custom database health check (F-001), the cohort fallback that hides database failures behind successful decisions (F-002), partial and hard-coded database deadlines (F-004), message-based transient classification (F-005), missing remote pool validation for failover recovery (F-006), Config Server bootstrap without fail-fast or retry and with a dev westus default (F-007), and the absence of failure-path tests (F-008).

Health and probes: of the 38 health-related controls, 9 are non_compliant, 1 compliant, 18 not_assessed and 10 not_applicable. Most not_assessed results come from server-delivered `management.*`, `server.shutdown` and phase-timeout keys whose provenance Step 1 left unresolved (CFG-SRC-001) and from probe definitions held in external Helm values. Whether Azure SQL should gate readiness at all under the shared failover-group listener is routed to architecture review (AF-001).

Production `db.url`, `db.username` and `db.password` remain not_assessed evidence gaps (EG-001). The customer-stated server-specific production hosts with trustServerCertificate=true (CSF-001) set the applicability of SQL-001, SQL-017 and SQL-019 and are recorded as an assumption (EG-005); they produced no finding. The local-profile file is repository evidence only for the local profile: its committed credentials are finding F-011, and its dev host is an observation (OBS-004).

```yaml
assessment_summary:
  assessment_run_id: ocrr-refund-qualification-2026-11-19-001
  workload_classification: api_request_driven
  controls_evaluated: 146
  control_status_counts:
    compliant: 12
    non_compliant: 35
    not_assessed: 39
    not_applicable: 60
    accepted_risk: 0
  findings_total: 12
  verified_findings: 12
  conditional_findings: 0
  finding_ids:
  - F-001
  - F-002
  - F-003
  - F-004
  - F-005
  - F-006
  - F-007
  - F-008
  - F-009
  - F-010
  - F-011
  - F-012
  resiliency_finding_ids:
  - F-001
  - F-002
  - F-004
  - F-005
  - F-006
  - F-007
  - F-008
  non_resiliency_finding_ids:
  - F-003
  - F-009
  - F-010
  - F-011
  - F-012
  findings_by_severity:
    critical: 7
    high: 4
    medium: 1
    low: 0
  not_assessed_count: 39
  evidence_gap_ids:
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
  follow_up_ids:
  - AF-001
  - AF-002
  - AF-003
  - AF-004
  - AF-005
  architecture_conflicts: 0
  inventory_exceptions: 0
  registry_gaps:
  - spring-cloud-config-server
  kafka_scenario: not_applicable
  infrastructure_findings: 0
  pcf_findings: 0
  remediation_priority_assigned: false
  next_phase:
    phase: remediation_planning
    command: /03a-plan runDate=2026-11-19 taskSlug=ocrr-refund-qualification planSlug=<plan-slug>
    required_authoritative_inputs:
    - .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md
    - .copilot-tracking/research/2026-11-19/ocrr-refund-qualification-research.md
```
### Completion Validation

```yaml
completion_validation:
  validator: '%TEMP%/s2ocrr/validate.py (run against the staged text, then against the written file)'
  checks_total: 47
  checks_passed: 47
  status: passed
  checks:
  - id: C01_inventory_sha_matches
    result: passed
  - id: C02_inventory_handoff_contract
    result: passed
  - id: C03_all_yaml_blocks_parse
    result: passed
  - id: C04_required_sections_in_order
    result: passed
  - id: C05_control_catalog_complete
    result: passed
  - id: C06_one_valid_status_each
    result: passed
  - id: C07_control_severity_matches_standard
    result: passed
  - id: C08_reason_on_not_assessed_and_not_applicable
    result: passed
  - id: C09_activation_fields_everywhere
    result: passed
  - id: C10_aks_classes
    result: passed
  - id: C11_aks_integration_dependent_not_assessed
    result: passed
  - id: C12_aks_manifest_conditional_not_applicable
    result: passed
  - id: C13_aks_application_side_not_blocked_by_missing_manifest
    result: passed
  - id: C14_finding_ids_unique_sequential
    result: passed
  - id: C15_non_compliant_controls_reference_existing_finding
    result: passed
  - id: C16_non_noncompliant_controls_have_no_finding
    result: passed
  - id: C17_finding_maps_to_noncompliant_primary
    result: passed
  - id: C18_related_controls_reconcile
    result: passed
  - id: C19_finding_severity_from_primary
    result: passed
  - id: C20_findings_verified_status
    result: passed
  - id: C21_classification_contract_complete
    result: passed
  - id: C22_evidence_contract_and_excerpts
    result: passed
  - id: C23_evidence_ids_unique
    result: passed
  - id: C24_display_copies_match_excerpts
    result: passed
  - id: C25_no_credential_values_leaked
    result: passed
  - id: C26_no_pipe_placeholders
    result: passed
  - id: C27_no_priority_assigned
    result: passed
  - id: C28_no_infrastructure_pcf_or_disabled_domain_findings
    result: passed
  - id: C29_csf_001_only_as_gap_or_assumption
    result: passed
  - id: C30_server_delivered_keys_are_gaps
    result: passed
  - id: C31_health_rows_match_inventory_list
    result: passed
  - id: C32_health_outcomes_equal_control_results
    result: passed
  - id: C33_health_summary_counts
    result: passed
  - id: C34_all_references_resolve
    result: passed
  - id: C35_gap_affects_known_controls
    result: passed
  - id: C36_control_gap_refs_defined
    result: passed
  - id: C37_scorecard_reconciles
    result: passed
  - id: C38_scorecard_per_standard
    result: passed
  - id: C39_step1_records_preserved
    result: passed
  - id: C40_execution_metadata
    result: passed
  - id: C41_jvm_runtime_assessment_concrete
    result: passed
  - id: C42_run_id_carried
    result: passed
  - id: C43_no_priority_labels_in_narrative
    result: passed
  - id: C44_finding_evidence_linked_to_primary_control
    result: passed
  - id: C45_compliant_and_noncompliant_cite_evidence
    result: passed
  - id: C46_control_tables_match_register
    result: passed
  - id: C47_completion_block_consistent
    result: passed
```
