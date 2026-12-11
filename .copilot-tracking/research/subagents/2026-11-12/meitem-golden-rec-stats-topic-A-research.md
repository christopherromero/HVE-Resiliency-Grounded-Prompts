<!-- markdownlint-disable-file -->
# Topic A: Governance, Scope, Registry Candidates, Scenario Validation, Snapshot, External Configuration, PCF, Workloads, and Qualification Inputs

## Topic Scope and Method

* Application: MSP Golden Record Dashboard, repository meitem-golden-rec-stats, source root `source/`.
* Run date 2026-11-12; draft assessment_run_id `meitem-golden-rec-stats-2026-11-12-001` (composer confirms).
* Discovery only. This document carries no control outcomes, priorities, or change proposals.
* Inputs read in full: the governing Step 1 prompt, `.github/copilot-instructions.md`, `.github/prompts/01-inventory.prompt.md`, the application architecture context, scope context, assessment-context.md, the three design files, the config-mirror README, the reference architecture registry, the dependency-standard registry, and every governance policy and schema listed in section 11.
* Repository walk: `os.walk` over `source/` including gitignored files (136 files); excluded directory names ['.git', '.gradle', 'bin', 'build', 'out', 'target'] (none present). Workspace search tools were not used for absence claims.
* Every evidence range was computed and verified by script (symbol present in range, non-blank boundaries, range at most 60 lines). Credential values are never quoted.
* Disabled-domain files (Dockerfile, `.github/workflows/*`, `Actionsfile/*`, `Scripts/*`) are recorded as paths and token counts only.
* Kit: `%TEMP%\s1grs_A` (lib.py, analyze.py, ev_a.py, gen_doc.py, run.py runpy wrapper).

## 1. Assessment Scope Resolution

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

## 2. Supplied Architecture Context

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

## 3. Architecture Relationship Context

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
  repository_observed_interactions_preliminary:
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
```

## 4. Shared-Service Scope Resolution

```yaml
shared_service_scope_resolution:
- record_id: SSR-A-001
  service_key: mongodb
  canonical_registry_key: true
  registry_section: standards
  production_use_status: pending_topic_c
  production_use_preliminary_basis: Walk shows MongoClients.create in two factories, two MongoRepository interfaces, and MongoTemplate in 14 production files.
  production_use_evidence_refs:
  - EV-A-164
  - EV-A-165
  - EV-A-168
  - EV-A-169
  effective_scope: in_scope
  scope_source: application_context
  rationale: Production use confirmed. MongoDbConfiguration creates clients for the golden record and MEITEM source Atlas databases, and Spring Session stores HTTP sessions in MongoDB.
    Joint Atlas Global Cluster/Kafka behavior is included after target approval.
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
  production_use_status: pending_topic_d
  production_use_preliminary_basis: Walk shows KafkaConsumer construction in KafkaMessageCountService and AdminClient.create in KafkaAdminConfig (kafka-clients 3.7.0; no spring-kafka).
  production_use_evidence_refs:
  - EV-A-176
  - EV-A-171
  - EV-A-147
  effective_scope: in_scope
  scope_source: application_context
  rationale: Production use confirmed. KafkaMessageCountService runs continuous consumers on MEITEM-GOLDEN-RECORD and KafkaAdminConfig creates an AdminClient over SASL_SSL. The application
    does not produce messages. Repository source does not establish the Kafka hosting provider.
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
  production_use_status: not_applicable_platform_capability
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
  production_use_preliminary_basis: No SecretClient, CertificateClient, KeyClient, spring.cloud.azure.keyvault key, or AZURE_KEYVAULT_URI in any of the 136 files; no Key Vault import
    or keyvault token in production, build, test, or disabled-domain files; azure-identity is declared in build.gradle without imports.
  production_use_evidence_refs:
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
  production_use_status: not_observed_in_production
  production_use_preliminary_basis: Blob connection-string, container, folder, and SAS keys exist only in src/test/resources/application-test.yml; no blob SDK dependency or import.
  production_use_evidence_refs:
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
schema_checks:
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
shared_service_assessment_scope_summary:
  default_scope: in_scope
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
  render_scope_summary: true
mongodb_scope_bindings_draft:
  note: Draft bindings from approved context plus topic A walk; topic C owns integration identifiers and production-use confirmation.
  bindings:
  - integration_id: mongodb-goldenrecord-client
    standard_id: SPRINGBOOT-MONGODB
    api_variant: native_mongodb
    service_key: mongodb
    assessment_scope: in_scope
    scope_source: application_context
    provider_basis: approved_context dependency_variants.mongodb (provider atlas)
    observed_provider: unknown
    evidence_refs:
    - EV-A-164
    - EV-A-163
    - EV-A-191
    - EV-A-011
    - EV-A-021
  - integration_id: mongodb-meitem-source-client
    standard_id: SPRINGBOOT-MONGODB
    api_variant: native_mongodb
    service_key: mongodb
    assessment_scope: in_scope
    scope_source: application_context
    provider_basis: approved_context dependency_variants.mongodb (provider atlas); scope rationale names the MEITEM source Atlas database
    observed_provider: unknown
    evidence_refs:
    - EV-A-165
    - EV-A-194
    - EV-A-011
    - EV-A-021
  - integration_id: mongodb-http-session-store
    standard_id: SPRINGBOOT-MONGODB
    api_variant: native_mongodb
    service_key: mongodb
    assessment_scope: in_scope
    scope_source: application_context
    provider_basis: approved_context; which MongoOperations bean backs the session repository is pending topic C
    observed_provider: unknown
    evidence_refs:
    - EV-A-188
    - EV-A-154
    - EV-A-021
  binding_rules_applied:
  - native_mongodb maps to mongodb
  - URI scheme alone does not establish Atlas
  - unknown provider never defaults to in_scope
  rule_evidence_refs:
  - EV-A-053
  - EV-A-072
```

## 5. Registry Candidate Catalog and Draft Standard Resolution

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
standard_resolution_draft_summary:
  candidates: 24
  activated_production_dependency:
  - mongodb
  - http-client
  - confluent-kafka
  - jvm-runtime
  activated_approved_capability:
  - aks-istio
  not_activated:
  - keyvault
  - cosmosdb
  - eventhubs
  - storage-blob
  - azure-sql
  - postgresql
  - apim
  - appgateway-glb
  - dse-cassandra
  - azure-managed-redis
  - azure-functions
  not_applicable:
  - frontend-web-client
  - angular-rxjs
  - react-ui
  - frontend-ssr-server
  - cicd-pipeline-resiliency
  - container-build-resiliency
  - kubernetes-deployment-resiliency
  - helm-kustomize-resiliency
  counts_by_status:
    not_activated: 11
    activated: 5
    not_applicable: 8
  pending_confirmation:
    mongodb: topic C
    confluent-kafka: topic D
    http-client: topic E
    jvm-runtime: topic B
```

### 5.1 Draft standard_resolution records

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
  rationale: No inventory dependency or repository pattern matched; azure-identity in build.gradle is not a Key Vault dependency and has no imports. Context scope out_of_scope; dependency_expectations
    says required (UNC-A-001).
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
    matched: spring-boot-starter-data-mongodb (inventory_dependencies; mongodb-driver-reactivestreams is also declared, see declared-only candidates); MongoClients.create in two MongoDatabaseFactory
      beans; MongoRepository interfaces
    evidence: EV-A-164 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:74-90; EV-A-165 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:120-137;
      EV-A-168 source/src/main/java/com/albertsons/meitem/goldenrecord/repository/GoldenItemRecordRepository.java:14-14; EV-A-154 source/build.gradle:70-71
  - signal: repository_pattern_evidence
    matched: MongoTemplate, MongoRepository, org.springframework.data.mongodb, mongodb://, mongodb+srv:// in production code
    evidence: EV-A-163 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:41-42; EV-A-167 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:255-275
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Production Mongo clients, repositories, and templates exist; approved context places mongodb in_scope.
  production_code_evidence: pending topic C (preliminary walk hits listed)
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
  provider_binding_ref: mongodb_scope_bindings_draft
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
  rationale: No Ocp-Apim-Subscription-Key header, azure-api.net host, WebClient.Builder, RestClient.Builder, or FeignClient; RestClient.builder() static calls do not contain the RestClient.Builder
    token; context scope out_of_scope.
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
  rationale: No forward-headers strategy, ForwardedHeaderFilter, X-Forwarded-For, or actuator health readiness/liveness path literals; approved context declares no ingress capability
    (platform expectation not_expected); context scope out_of_scope.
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
    evidence: EV-A-178 source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java:30-33; EV-A-179 source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java:33-36;
      EV-A-180 source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java:24-28; EV-A-149 source/build.gradle:53-54
  - signal: repository_pattern_evidence
    matched: RestClient in three production files
    evidence: EV-A-178 source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java:30-33
  evaluation_mode: full
  shared_service_effective_scope: not_applicable
  exclusion_reason: none
  rationale: Outbound HTTP clients exist in production code; the standard declares no shared service, so the scope gate passes.
  production_code_evidence: pending topic E (preliminary walk hits listed)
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
    matched: Apache kafka-clients KafkaConsumer and AdminClient used by production code; dependency identity normalized to registry key confluent-kafka through the approved-context service
      key (composer decision CD-A-001)
    evidence: EV-A-176 source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java:134-138; EV-A-171 source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java:36-40;
      EV-A-147 source/build.gradle:48-48; EV-A-022 application-context/application-architecture-context.yml:216-223
  evaluation_mode: full
  shared_service_effective_scope: in_scope
  exclusion_reason: none
  rationale: Production code constructs Kafka consumers and an AdminClient; registry inventory_dependencies (confluent-kafka, spring-kafka) and repository_patterns (KafkaTemplate, KafkaListener,
    spring.kafka.bootstrap-servers, schema.registry.url) have no literal match, so activation rests on the normalization decision.
  production_code_evidence: pending topic D (preliminary walk hits listed)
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
  scenario_ref: kafka_operating_scenario_draft
  alternative_if_normalization_rejected:
    candidate_status: not_activated
    exclusion_reason: no_signal_matched
    consequence: approved in_scope Kafka service with confirmed production use would lack a loaded standard; route as dependency_standard_gap entry_invalid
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
  rationale: Approved context declares AKS as the execution platform and lists aks-istio in_scope; registry sets capability_activation_allowed true; no repository-owned mesh or Kubernetes
    manifest exists in an enabled domain.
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
  production_code_evidence: pending topic B (runtime options, launch script, Dockerfile presence-only)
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
```

### 5.2 Draft load lists

```yaml
dependency_standards_to_load_draft:
- id: mongodb
  grounding_file: grounding/dependencies/springboot-mongodb.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: EV-A-164 source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java:74-90
- id: confluent-kafka
  grounding_file: grounding/dependencies/springboot-confluent-kafka.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: EV-A-176 source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java:134-138
  operating_scenario: independent_regional_active_active
  scenario_source: approved_application_architecture_context
  scenario_rule_id: KAFKA-SCENARIO-006
  scenario_validation_status: consistent
  architecture_confirmation_required: false
- id: http-client
  grounding_file: grounding/dependencies/springboot-http-client.md
  activation_route: production_dependency
  activation_signal: production_code_evidence
  evaluation_mode: full
  evidence: EV-A-178 source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java:30-33
- id: jvm-runtime
  grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
  activation_route: production_dependency
  activation_signal: repository_pattern_evidence
  evaluation_mode: full
  evidence: EV-A-142 source/build.gradle:1-8
- id: aks-istio
  grounding_file: grounding/dependencies/springboot-aks-istio.md
  activation_route: approved_target_platform_capability
  activation_signal: architecture_declared_capability
  evaluation_mode: repository_verifiable_controls_only
  evidence: EV-A-005 application-context/application-architecture-context.yml:46-57
  integration_status: unconfirmed_in_repository
assessment_domain_standards_to_load_draft: []
```

## 6. Dependency Standard Gaps (Draft)

```yaml
dependency_standard_gaps_draft:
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
  production_use_basis: DB2 datasource and JdbcTemplate beans exist only when simsdb2.enabled=true (default false); DivisionExpansionService uses the optional template. Topic C decides
    production use.
  registry_token_count_db2: 0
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
- id: spring-session-mongodb
  candidate_id: GAP-A-003
  evidence:
  - EV-A-154
  - EV-A-188
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  preliminary_status: candidate_likely_covered_by_mongodb
  production_use_basis: spring-session-data-mongodb is declared and spring.session keys select mongodb; the session store runs on the in_scope mongodb service, so the mongodb standard
    may cover it as a MongoDB integration. Topic C confirms the session repository bean.
- id: freemarker
  candidate_id: GAP-A-004
  evidence:
  - EV-A-152
  registry_path: grounding/registry/dependency-standard-registry.yml
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  preliminary_status: candidate_in_process_library
  production_use_basis: spring-boot-starter-freemarker renders .ftl/.ftlh templates inside the service process; it is not a remote or shared dependency.
declared_only_dependency_candidates:
- dependency: shedlock-spring, shedlock-provider-mongo 5.12.0
  basis: No net.javacrumbs.shedlock import, SchedulerLock annotation, @Scheduled, or @EnableScheduling in src/main (topic F confirms).
  evidence_refs:
  - EV-A-148
- dependency: com.microsoft.graph:microsoft-graph 5.+, com.azure:azure-identity 1.+
  basis: No com.microsoft.graph or com.azure.identity import in src/main.
  evidence_refs:
  - EV-A-155
- dependency: springfox-swagger2, springfox-swagger-ui, springfox-swagger-common
  basis: No springfox import in src/main.
  evidence_refs:
  - EV-A-150
- dependency: jjwt api/impl/jackson 0.12.5, jakarta.persistence-api
  basis: No io.jsonwebtoken or jakarta.persistence import in src/main.
  evidence_refs:
  - EV-A-153
- dependency: org.mongodb:mongodb-driver-reactivestreams
  basis: Reactive Mongo auto-configuration excluded and no ReactiveMongoTemplate or reactive repository in src/main (mongodb itself is confirmed through the sync driver path).
  evidence_refs:
  - EV-A-151
  - EV-A-159
declared_only_owner: topic B (final declared-only list)
```

## 7. Kafka and Atlas Scenario Policy Inputs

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
atlas_kafka_scenario_draft:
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
  kafka_scenario: independent_regional_active_active
  kafka_rule_id: KAFKA-SCENARIO-006
  scope_bindings:
    mongodb: in_scope
    confluent-kafka: in_scope
  joint_controls_status: evaluate_when_repository_evidence_available
  resolution_status: consistent
  unresolved_inputs: []
  architecture_confirmation_required: false
  deployed_topology_verified: false
  approval_authenticity_verified: false
  production_integration_verified: false
  production_integration_owner: topics C and D
  context_provenance:
    path: application-context/application-architecture-context.yml
    version: 1.0.0
    lifecycle_status: approved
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
kafka_operating_scenario_draft:
  value: independent_regional_active_active
  selected_assessment_state: target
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
  repository_validation:
    status: consistent
    status_basis: preliminary topic A walk (Kafka consumer-only production code, MongoDB clients present, no Azure SQL); topics C and D confirm
    observed_dependencies:
    - mongodb
    - confluent-kafka
    conflicting_evidence: []
  processing_model: pending_topic_d
  regional_processing_model:
    value: multi_active
    evidence_status: approved_context
  external_side_effects: unknown
  kafka_backed_state: pending_topic_d
  architecture_confirmation_required: false
  conditional_assumptions: []
  unresolved_infrastructure_facts:
  - deployed_zones_and_shards
  - electable_nodes_and_quorum
  - deployed_replication
  - regional_health
  - topic_mirroring_state
  - offset_translation_state
  - recovery_objectives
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
  evidence_refs:
  - EV-A-014
  - EV-A-015
  - EV-A-065
  - EV-A-064
```

## 8. Cosmos MongoDB Variant Resolution

```yaml
cosmos_mongodb_variant_resolution:
  throughput_model: unknown
  resolution_source: unresolved
  default_applied: false
  resolution_status: not_applicable
  selected_assessment_state: target
  observed_throughput_model: unknown
  deployed_variant_verified: false
  policy_id: COSMOS-MONGODB-VARIANT
  policy_version: 1.0.0
  policy_path: grounding/governance/cosmos-mongodb-variant-policy.yml
  evidence: []
  exception_reference: not_available
  applicability_basis: Approved context declares MongoDB provider atlas (native_mongodb) for source and target and declares no dependency_variants.cosmosdb; policy validation case native_mongodb_not_eligible
    gives not_applicable.
  repository_walk:
    files_scanned: 136
    cosmos_hostname_or_port_or_sdk_hits: 0
    patterns:
    - .mongo.cosmos.azure.com
    - .mongocluster.cosmos.azure.com
    - documents.azure.com
    - :10255
    - com.azure.cosmos
    - azure-cosmos
  evidence_refs:
  - EV-A-076
  - EV-A-077
  - EV-A-011
```

## 9. External Configuration

```yaml
external_configuration_resolution:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: 1.1.0
  config_client_detected: false
  detection_evidence: []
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
  sources: []
  declared_sources_in_scope_context: none (external_configuration_sources key absent; schema default [])
  effective_configuration: []
  effective_configuration_owner: topic B (key provenance repo_owned or unresolved; every connection key is an environment placeholder)
  key_counts_by_provenance:
    repo_owned: 0
    config_server_local_equivalent: 0
    unresolved: 0
  key_counts_note: Counts left at zero in this topic; topic B owns the per-key map.
  conflicts: []
  inventory_exceptions: []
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
    readme_summary: Generic cart-service mirror preparation instructions (copy authentic server-side files, complete CFG-SRC-001 declaration, run the validator, refresh Step 1 after
      changes); no mirror files present; refers to another application.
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

## 10. Assessment Snapshot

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

## 11. Input Artifact Provenance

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

## 12. Workloads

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

## 13. Historical PCF References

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

## 14. Resiliency Qualification Inputs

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

## 15. Phase Handoff Schema Reference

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

## Disabled-Domain Presence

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

## Evidence

```yaml
evidence:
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

## Evidence Gaps

```yaml
evidence_gaps:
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

## Uncertainties

```yaml
uncertainties:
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

## Composer Notes

```yaml
composer_decisions_needed:
- id: CD-A-001
  decision: Accept normalization of Apache kafka-clients production use to registry key confluent-kafka (approved-context service identity) so confluent-kafka activates through production_code_evidence;
    otherwise record not_activated no_signal_matched plus a dependency_standard_gap entry_invalid for the Kafka registry vocabulary.
  topic_a_draft: normalization accepted in the draft
- id: CD-A-002
  decision: 'Accept mapping of approved context runtime_expectations execution_platform aks to registry capability runtime_platform: aks for aks-istio capability activation (repository_verifiable_controls_only).'
  topic_a_draft: mapping accepted in the draft
- id: CD-A-003
  decision: Final disposition of gap candidates GAP-A-001 (ibm-db2), GAP-A-002 (smtp-mail), GAP-A-003 (spring-session-mongodb), GAP-A-004 (freemarker) after topics C and E report production
    use.
  topic_a_draft: all four listed as candidates
- id: CD-A-004
  decision: Whether UNC-A-001 (keyvault required versus out_of_scope) stays an uncertainty or becomes an architecture_conflict record (affected_area dependency_relationship).
  topic_a_draft: uncertainty only; no conflict record drafted
- id: CD-A-005
  decision: Use shared_service_effective_scope not_applicable for http-client and jvm-runtime (no shared service declared by the standard; gate passes).
  topic_a_draft: not_applicable
- id: CD-A-006
  decision: Map draft Mongo binding identifiers (mongodb-goldenrecord-client, mongodb-meitem-source-client, mongodb-http-session-store) to topic C integration IDs.
  topic_a_draft: draft identifiers only
- id: CD-A-007
  decision: Kafka scenario repository_validation status and processing_model, regional processing, kafka_backed_state values after topic D.
  topic_a_draft: consistent (preliminary); processing_model pending
open_questions_for_other_topics:
- topic: B
  question: Effective JVM launch path (Dockerfile versus run.sh), JVM options, and Boot binding of spring.session.store-type; final declared-only dependency list.
- topic: C
  question: Production use and integration IDs for both Mongo clients and the session store; DB2 production use given simsdb2.enabled default false; Mongo write at KafkaMessageCountService
    line 761.
- topic: D
  question: Consumer group, commit, and seek behavior; single hardcoded topic versus golden-publish-cdc key; processing_model and kafka_backed_state values.
- topic: E
  question: Outbound HTTP endpoints, timeouts, and retry behavior for the three RestClient services; JavaMailSender production use.
- topic: F
  question: In-memory per-instance state and startup threads (KafkaMessageCountService, ApplicationRunner warmers) under multi_active.
- topic: G
  question: Health and probe exposure under /management and MongoDB readiness versus the Atlas design readiness row.
counts:
  evidence_items: 207
  evidence_gaps: 12
  uncertainties: 18
  standard_resolution_records: 24
  target_architecture_elements: 11
  credible_failure_scenarios: 12
```
