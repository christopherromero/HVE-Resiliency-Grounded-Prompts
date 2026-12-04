<!-- markdownlint-disable-file -->
# Spring Boot Active-Active Application Inventory

Authoritative Step 1 inventory for the `ocrr-refund-qualification` microservice. This artifact records repository facts, approved architecture context, and unresolved evidence only. It contains no findings, compliance statuses, severity ratings, priorities, readiness scores, recommendations, or implementation plans.

Approved target operating model (from approved context, not repository evidence): active-standby, single-active traffic, westus2 primary and westus disaster recovery, Azure SQL authoritative state accessed through R2DBC, no Kafka.

## Inventory Metadata

```yaml
schema_version: "1.1"
assessment_run_id: "ocrr-refund-qualification-2026-11-19-001"
phase: inventory
inventory_status: complete
inventory_agent: task-researcher
repository_root: "source"
re_inventory_required: false
run_date: "2026-11-19"
task_slug: ocrr-refund-qualification
inventory_artifact: .copilot-tracking/research/2026-11-19/ocrr-refund-qualification-research.md
handoff_artifact: .copilot-tracking/research/handoffs/01-inventory-summary.yml
governing_prompt: prompts/01-create-inventory-hve-task-researcher.prompt.md
wrapper_prompt: .github/prompts/01-inventory.prompt.md
repository_governance: .github/copilot-instructions.md
model_policy: "Claude Opus 5.5 (copilot) for this step and all internal research subagents"
user_emphasis: "Health checks and probes: dedicated health and probe inventory with evidence IDs and the health-related grounding controls Step 2 must evaluate (no findings)."
research_subagent_outputs:
  - .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md
  - .copilot-tracking/research/subagents/2026-11-19/topic-b-application-code-research.md
  - .copilot-tracking/research/subagents/2026-11-19/topic-h-health-probes-research.md
evidence_id_convention: "EV-A-NNN build/configuration/external configuration; EV-B-NNN application code and tests; EV-H-NNN health and probes. FD-H-NNN and FD-B-NNN are framework or library default facts and are never repository evidence."
line_number_policy: "All evidence line numbers were calculated from the files on disk (1-based) and re-verified against verbatim excerpts by the composer; status exact unless stated."
```

### Input Artifacts

```yaml
input_artifacts:
  - {path: application-context/application-architecture-context.yml, role: approved_application_architecture_context, status: provided, sha256: "c9e606692f3bf4357a47504a6b30b28ae760c004313e2d50044dd6771dd718d6"}
  - {path: application-context/assessment-scope-context.yml, role: assessment_scope_context, status: provided, sha256: "db4c9eaa6f4165aa22435d8967ee0b8ed96d873d18a9281277d2f68865df2252"}
  - {path: application-context/solution-architecture-context.yml, role: optional_solution_architecture_context, status: not_provided}
  - {path: grounding/governance/assessment-scope-schema.yml, role: assessment_scope_schema, status: valid, schema_version: "1.1.0"}
  - {path: grounding/governance/shared-service-assessment-scope-schema.yml, role: shared_service_scope_schema, status: valid, schema_version: "1.1.0"}
  - {path: grounding/registry/dependency-standard-registry.yml, role: dependency_standard_registry, status: valid, schema_version: "2.4"}
  - {path: grounding/governance/phase-handoff-schema.yml, role: phase_handoff_schema, status: valid, schema_version: "1.4.0"}
  - {path: grounding/governance/kafka-operating-scenario-policy.yml, role: kafka_scenario_policy, status: read, policy_version: "3.4.0"}
  - {path: grounding/governance/external-configuration-resolution-policy.yml, role: external_configuration_policy, status: read, policy_version: "1.1.0"}
  - {path: grounding/governance/resiliency-finding-qualification-policy.yml, role: finding_qualification_policy, status: read, policy_version: "1.1.0"}
  - {path: source/, role: source_root, status: provided}
```

### Assessment Snapshot

```yaml
assessment_snapshot:
  type: workspace_snapshot
  identifier: "sha256:42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496"
  provenance: workspace_generated
  git_commit_sha: not_applicable
  dirty_worktree: not_applicable
  captured_at: "2026-11-19T13:02:19-08:00"
  file_count: 72
  identifier_method: "SHA256 over UTF-8 lines '<repository-relative path>\\t<lowercase sha256>\\n' for every file under source/, sorted by path (no exclusions applied because target/, build/, .gradle/, .git/ and IDE folders are absent)."
  limitations:
    - "No .git metadata exists at the workspace root or under source/; no commit SHA is available and none was created."
    - "Per-file SHA256 values are listed in .copilot-tracking/research/subagents/2026-11-19/topic-a-build-config-registry-research.md section 6 and were recomputed by the composer."
```

### Assessment Scope Resolution

```yaml
assessment_scope_resolution:
  context_path: application-context/assessment-scope-context.yml
  schema_path: grounding/governance/assessment-scope-schema.yml
  context_status: valid
  schema_status: valid
  defaults_used: false
  context_identity: {document_type: assessment_scope_context, context_id: default-assessment-scope, context_version: "1.1.0", schema_version: "1.1.0", lifecycle_status: active}
  schema_identity: {document_type: assessment_scope_schema, schema_id: ASSESSMENT-SCOPE-CONTEXT, schema_version: "1.1.0"}
  enabled_domains: [application_code, application_configuration]
  disabled_domains: [container_build, cicd_pipeline, deployment_configuration, frontend_application, infrastructure_as_code, deployed_infrastructure]
  inventory_only_domains: []
  scope_rules: {repository_owned_only: true, externally_owned_assets: evidence_gap_only, unknown_ownership_behavior: not_assessed, deployed_infrastructure_findings_allowed: false, pcf_findings_allowed: false}
  report_preferences:
    finding_selection_mode: all_priorities
    included_priorities: [P0, P1, P2, P3]
    include_conditional_findings: true
    include_verified_controls: false
    include_evidence_gaps: true
    excluded_priority_behavior: omit_from_filtered_report
    testing_output_mode: hidden
    testing_output_flags: {show_test_findings: true, show_test_code: false, show_validation_commands: false, show_acceptance_criteria: false, show_validation_evidence: false, include_consolidated_validation_strategy: false}
    finding_classification_output: {include_resiliency_findings: true, include_non_resiliency_findings: true, report_section_order: [resiliency, non_resiliency], priority_order_within_each_class: [P0, P1, P2, P3], non_resiliency_allowed_priorities: [P2, P3]}
  external_configuration_sources_declared: [CFG-SRC-001]
  validation_errors: []
  validation_notes:
    - "Every domain value is an allowed value of the schema allowed_domains block."
    - "testing_output.mode hidden is an allowed testing output mode; all testing_output flags are booleans."
    - "finding_selection.mode all_priorities with unique allowed priorities P0-P3."
    - "external_configuration_sources item CFG-SRC-001 matches the schema item contract (source_id pattern, type spring_cloud_config_server, activation_mode detected_config_client with detected_via, application_name, profiles list, server_availability unavailable, local_equivalent.status none)."
    - "No example, base, or sample schema was used; examples/assessment-scope-schema-base.yml was not read."
```

### Disabled-Domain Artifact Presence (not inventoried, not assessed)

```yaml
disabled_domain_artifacts:
  container_build:
    files: [source/Dockerfile]
    handling: presence_only
  cicd_pipeline:
    files:
      - source/.github/workflows/build-image.yml
      - source/.github/workflows/delete-pod.yml
      - source/.github/workflows/deploy-nonprod-aks-east.yml
      - source/.github/workflows/deploy-nonprod-aks.yml
      - source/.github/workflows/deploy-prod-aks.yml
      - source/.github/workflows/migrate-secrets.yml
      - source/.github/workflows/nightly_veracode_scan.yml
      - source/.github/workflows/restart-deployment.yml
      - source/.github/workflows/scale-deployment.yml
      - source/.github/workflows/stop-deployment.yml
    handling: presence_only
  deployment_configuration:
    files: [source/Actionsfile/dev, source/Actionsfile/east-perf1, source/Actionsfile/east-prod, source/Actionsfile/perf1, source/Actionsfile/prod, source/Actionsfile/prodsre, source/Actionsfile/qa1, source/Actionsfile/qa2, source/Actionsfile/stage, source/Actionsfile/stagesre]
    kubernetes_manifests_helm_or_kustomize_in_repository: false
    handling: presence_only
  infrastructure_as_code: {files: [], handling: not_inventoried}
  probe_definition_presence_check:
    description: "Boolean presence scan requested by the user emphasis; content of these files is not inventoried."
    readinessProbe: 0
    livenessProbe: 0
    startupProbe: 0
    HEALTHCHECK: 0
    actuator_path_literal: 0
    result: "No probe definition exists in any repository file; probe settings are owned outside the repository (external Helm values referenced by deployment parameter files)."
```

## Application Profile

```yaml
application_profile:
  application_name: ocrr-refund-qualification
  display_name: OCRR Refund Qualification
  business_role: "Refund qualification (eligibility) decision API for OCRR refund requests (approved context)"
  language: java
  java_version: "17"
  framework: spring-boot
  framework_version: "3.5.3"
  web_stack: spring-webflux (reactive, Netty server via spring-boot-starter-webflux)
  data_access: spring-data-r2dbc + r2dbc-pool 1.0.0.RELEASE + r2dbc-mssql 1.0.0.RELEASE
  caching: caffeine (in-process)
  configuration_client: spring-cloud-starter-config 4.1.1 + spring-cloud-starter-bootstrap 4.1.1 (legacy bootstrap)
  packaging: jar
  runtime_platform: aks
  runtime_platform_provenance: "approved application architecture context (runtime_expectations.runtimes.jvm-runtime.source/target.execution_platform: aks, lines 299 and 305); not repository evidence"
  repository_root: source
  modules: 1
  main_class: com.safeway.ocrr.RefundQualificationApplication
  evidence: [EV-A-001, EV-A-002, EV-A-003, EV-A-011, EV-A-018, EV-A-019, EV-A-020, EV-A-025, EV-A-026, EV-A-048, EV-B-001]
  workloads:
    - id: backend
      kind: service
      language: java
      framework: spring-boot
      framework_version: "3.5.3"
      root: source
      evidence: [EV-A-001, EV-A-048, EV-B-001]
  multiple_deployable_workloads: false
  frontend:
    detection_status: skipped_by_scope
    framework: none
    framework_version: unknown
    version_basis: unknown
    data_layers: []
    ssr_detected: unknown
    ssr_mode: none
    basis: "frontend_application is disabled in assessment scope; no package.json, tsconfig.json or index.html exists under source/ (registry scan count 0)."
```

### Application Endpoints and Configuration Facts

| Fact | Value | Evidence |
|---|---|---|
| Inbound endpoints | POST /refund/eligibility; GET /cohort/{uuid}; GET /channel-config/{channel}; GET /policy-config/all; DELETE /cache/clear/channel-config/{cacheName}; DELETE /cache/clear/policy-config/{cacheName}; GET /cache/show/channel-config; GET /cache/show/policy-config; GET / (redirect to swagger-ui.html) | EV-B-018, EV-B-016, EV-B-015, EV-B-017, EV-B-013, EV-B-014, EV-B-012 |
| Base path | spring.webflux.base-path `${APP_CONTEXT_PATH:/}` | EV-A-036 |
| server.port | two repository values: 7878 (application.yml line 8) and `${SERVER_PORT:8080}` (bootstrap.yml line 11); effective value unresolved | EV-A-032, EV-A-037 |
| Compression | enabled, min-response-size 1024 | EV-A-032 |
| Build plugin versions | maven-jar-plugin 3.3.0 sets mainClass; spring-boot-maven-plugin pinned 3.3.0 while the parent is 3.5.3 | EV-A-028, EV-A-029 |
| Internal library | com.safeway.ocrr:ocrr-common-core rc-1.1-20261012-12 supplies domain and entity types used by production code; artifact not available for inspection | EV-A-004, EV-A-049, EV-B-002 |

### Target Architecture Elements and Credible Failure Scenarios (for Step 2 qualification; not classified here)

```yaml
target_architecture_elements:
  - id: TAE-001
    element: "Application deployment: active_standby, single_active traffic; westus2 primary (active), westus disaster recovery (standby)"
    provenance: approved_application_architecture_context
    context_lines: "57-65"
  - id: TAE-002
    element: "Azure SQL authoritative business state (authoritative_state.dependency azure-sql; shared service operating model active_standby source and target)"
    provenance: approved_application_architecture_context
    context_lines: "78-94, 139-148"
  - id: TAE-003
    element: "Azure SQL target connectivity: failover group read-write listener required for r2dbc; direct regional server endpoint prohibited; reconnect without redeploy, connection-string change, or process restart"
    provenance: approved_application_architecture_context
    context_lines: "255-282"
  - id: TAE-004
    element: "JVM runtime on AKS, containerized, Java 17 minimum; required capabilities container_awareness, bounded_heap_strategy, graceful_shutdown, readiness_withdrawal, runtime_observability"
    provenance: approved_application_architecture_context
    context_lines: "290-324"
  - id: TAE-005
    element: "Spring Cloud Config Server delivering runtime configuration including the SQL connection (CFG-SRC-001)"
    provenance: approved_application_architecture_context_and_repository
    evidence: [EV-A-025, EV-A-026, EV-A-035]
  - id: TAE-006
    element: "Kubernetes liveness, readiness and startup probing of the pod (probe definitions external to the repository)"
    provenance: framework_default_and_external
    evidence: [EV-H-010, EV-H-011]
    framework_defaults: [FD-H-005, FD-H-006, FD-H-007]
credible_failure_scenarios:
  - id: CFS-001
    scenario: "Azure SQL regional outage or failover-group failover while pods keep running (connections to the old primary break; DNS of the listener moves)"
    resiliency_domains: [regional_failover, recovery, availability]
    related_elements: [TAE-002, TAE-003]
    related_evidence: [EV-B-004, EV-B-005, EV-B-023, EV-B-025, EV-B-028, EV-B-030]
  - id: CFS-002
    scenario: "Azure SQL slow or unresponsive (connections hang, queries stall) during request handling or health checking"
    resiliency_domains: [fault_tolerance, availability, traffic_eligibility]
    related_elements: [TAE-002, TAE-006]
    related_evidence: [EV-B-004, EV-B-005, EV-H-015, EV-H-016]
  - id: CFS-003
    scenario: "Config Server unreachable at pod startup or during a regional event"
    resiliency_domains: [availability, recovery]
    related_elements: [TAE-005]
    related_evidence: [EV-A-035]
    framework_defaults: [FD-H-018, FD-H-019]
  - id: CFS-004
    scenario: "Pod termination (rolling deploy, scale-in, node drain, regional switchover) with in-flight requests"
    resiliency_domains: [graceful_termination, traffic_eligibility]
    related_elements: [TAE-004, TAE-006]
    framework_defaults: [FD-H-020, FD-H-021, FD-H-022]
  - id: CFS-005
    scenario: "Pod start while Azure SQL is temporarily unavailable (cache warm-up fails; readiness not tied to warm-up)"
    resiliency_domains: [availability, recovery, traffic_eligibility]
    related_elements: [TAE-002, TAE-006]
    related_evidence: [EV-H-018, EV-H-019, EV-H-020, EV-H-021]
  - id: CFS-006
    scenario: "Standby-region activation (westus) serving traffic with in-process cache state built in that region only"
    resiliency_domains: [regional_failover, state_recovery]
    related_elements: [TAE-001]
    related_evidence: [EV-B-009, EV-B-010, EV-B-011, EV-B-013]
```

## Confirmed Dependencies

```yaml
confirmed_dependencies:
  - id: azure-sql
    registry_key: azure-sql
    dependency_kind: shared_service
    classification: confirmed
    activation_signal: production_code_evidence
    client: "R2DBC ConnectionFactory from ConnectionFactoryOptions.parse(db.url) wrapped in r2dbc-pool ConnectionPool (bean connectionFactory)"
    artifacts: ["io.r2dbc:r2dbc-mssql:1.0.0.RELEASE (runtime)", "io.r2dbc:r2dbc-pool:1.0.0.RELEASE", "org.springframework.data:spring-data-r2dbc (BOM-managed)"]
    interaction: "read-only derived queries through three ReactiveCrudRepository interfaces; SELECT 1 in the custom health indicator; no writes"
    provider_identity_basis:
      repository: "r2dbc-mssql (SQL Server protocol driver; primary driver id sqlserver). The only Azure-specific host in the repository is the dev host *.database.windows.net in application-local.yml (profile local only)."
      approved_context: "authoritative_state.dependency azure-sql (context line 88)"
      production_endpoint: "unresolved; db.url is delivered by the Config Server (CFG-SRC-001, no local equivalent)"
    shared_service_scope: in_scope
    evidence: [EV-A-019, EV-A-018, EV-A-020, EV-A-039, EV-A-042, EV-A-043, EV-B-003, EV-B-004, EV-B-005, EV-B-019, EV-B-020, EV-B-021, EV-B-022, EV-B-023, EV-B-025, EV-B-028]
  - id: spring-cloud-config-server
    registry_key: none
    dependency_kind: network_configuration_source
    classification: confirmed
    activation_signal: production_code_evidence
    client: "Spring Cloud Config Client through legacy bootstrap (bootstrap.yml spring.cloud.config.enabled true, spring.cloud.config.uri with env override CONFIG_SERVER_ENDPOINT)"
    interaction: "startup configuration fetch by framework code; supplies db.url, db.username, db.password for non-local profiles"
    registry_status: "no registry entry; recorded under dependency_standard_gaps"
    evidence: [EV-A-025, EV-A-026, EV-A-035, EV-A-045, EV-B-059]
  - id: caffeine
    registry_key: none
    dependency_kind: in_process_library
    classification: confirmed
    activation_signal: production_code_evidence
    interaction: "two programmatic Caffeine Cache beans (policyConfigCache, channelConfigCache), maximumSize 10, no expiry"
    registry_status: "in-process library; no registry entry required"
    evidence: [EV-A-015, EV-A-016, EV-B-009, EV-B-023, EV-B-028]
  - id: spring-boot-actuator
    registry_key: none
    dependency_kind: in_process_library
    classification: confirmed
    activation_signal: production_code_evidence
    interaction: "custom HealthIndicator bean r2dbcHealthIndicator; endpoint exposure and probe behavior are framework defaults"
    registry_status: "in-process library; covered by master standard health controls"
    evidence: [EV-A-006, EV-H-002, EV-H-016]
  - id: ocrr-common-core
    registry_key: none
    dependency_kind: internal_library
    classification: confirmed
    activation_signal: production_code_evidence
    interaction: "supplies com.safeway.ocrr.domain.ChannelConfig/PolicyConfig and com.safeway.ocrr.entity.ChannelConfigEntity/PolicyConfigEntity used by production code"
    registry_status: "contents not inspectable (not in repository, not in local Maven cache); see UNC-001"
    evidence: [EV-A-004, EV-A-049, EV-B-002]
```

## Declared-Only Dependencies

```yaml
declared_only_dependencies:
  - id: http-client
    artifact: "org.springframework:spring-webflux (transitive through spring-boot-starter-webflux)"
    reason: "WebClient/RestClient/RestTemplate/HttpClient/Feign usage count 0 in src/main and src/test; spring-webflux serves inbound requests only."
    evidence: [EV-A-011]
  - id: micrometer-registry-prometheus
    artifact: "io.micrometer:micrometer-registry-prometheus (runtime)"
    reason: "Meter registry is on the classpath; no repository configuration exposes /actuator/prometheus; no Micrometer API use in src/main."
    evidence: [EV-A-009, EV-H-003]
    framework_defaults: [FD-H-001, FD-H-024]
  - id: micrometer-tracing-bridge-otel
    artifact: "io.micrometer:micrometer-tracing + micrometer-tracing-bridge-otel"
    reason: "No tracing API use and no exporter dependency or exporter configuration in the repository."
    evidence: [EV-A-008, EV-A-010]
  - id: spring-cloud-azure-dependencies
    artifact: "com.azure.spring:spring-cloud-azure-dependencies 5.22.0 (BOM import only)"
    reason: "BOM import with no Azure SDK starter or client declared."
    evidence: [EV-A-027]
  - id: javax-validation-api
    artifact: "javax.validation:validation-api 2.0.1.Final"
    reason: "Legacy javax validation API declared; the request model carries no constraint annotations."
    evidence: [EV-A-024, EV-B-050]
dependency_expectation_reconciliation:
  - {service: azure-sql, context_expectation: required, repository_status: confirmed}
  - {service: confluent-kafka, context_expectation: not_expected, repository_status: not_observed}
  - {service: azure-managed-redis, context_expectation: not_expected, repository_status: not_observed}
  - {service: cosmosdb, context_expectation: not_expected, repository_status: not_observed}
  - {service: dse-cassandra, context_expectation: not_expected, repository_status: not_observed}
  - {service: eventhubs, context_expectation: not_expected, repository_status: not_observed}
  - {service: keyvault, context_expectation: not_expected, repository_status: not_observed}
  - {service: mongodb, context_expectation: not_expected, repository_status: not_observed}
  - {service: postgresql, context_expectation: not_expected, repository_status: not_observed}
  - {service: storage-blob, context_expectation: not_expected, repository_status: not_observed}
```

## Architecture-Activated Standards

```yaml
architecture_activated_standards:
  - id: aks-istio
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    matched_capability: "runtime_platform: aks"
    context_declarations:
      - "platform_capability_expectations.aks-istio: required (context line 116; comment: Istio mesh use is not confirmed in the repository)"
      - "runtime_expectations.runtimes.jvm-runtime.target.execution_platform: aks (context line 305)"
    registry_capability_activation_allowed: true
    evaluation_mode: repository_verifiable_controls_only
    integration_status: unconfirmed_in_repository
    istio_patterns_in_repository: 0
    shared_service_effective_scope: in_scope
capability_declarations_not_activating:
  - {id: appgateway-glb, context_value: "platform_capability_expectations.appgateway-glb: unknown (context line 118)", result: "not a capability declaration; no ingress capability is declared", exclusion_reason: no_signal_matched}
  - {id: apim, context_value: "platform_capability_expectations.apim: unknown (context line 117)", result: "registry entry has no capability route", exclusion_reason: no_signal_matched}
  - {id: azure-functions, context_value: "platform_capability_expectations.azure-functions: not_expected (context line 119)", result: "capability not declared", exclusion_reason: no_signal_matched}
  - {id: jvm-runtime, context_value: "runtime_expectations jvm-runtime required", result: "registry entry does not set capability_activation_allowed; activated through repository_pattern_evidence instead", exclusion_reason: none}
```

### Shared-Service Assessment Scope Resolution

```yaml
shared_service_scope_resolution:
  schema_path: grounding/governance/shared-service-assessment-scope-schema.yml
  context_root: architecture_context.shared_service_assessment_scope
  context_status: valid
  default_scope: in_scope
  contract_version: "1.0.0"
  canonical_key_source: dependency_standard_registry
  validation: {context_root_valid: passed, scope_values_valid: passed, service_keys_canonical: passed, required_fields_present: passed}
  records:
    - service_key: aks-istio
      production_use_status: architecture_declared_capability_integration_unconfirmed
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: context lines 116, 299, 305
      conflicts: []
    - service_key: apim
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: appgateway-glb
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: azure-functions
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: azure-managed-redis
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: azure-sql
      production_use_status: confirmed_production_use
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Repository-owned R2DBC Azure SQL integration is the authoritative state for refund qualification decisions and is assessed against the active-standby target.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: EV-B-004, EV-B-020, EV-B-021, EV-B-022
      conflicts: []
    - service_key: confluent-kafka
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: cosmosdb
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: dse-cassandra
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: eventhubs
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: keyvault
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: mongodb
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: postgresql
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
    - service_key: storage-blob
      production_use_status: not_observed_in_repository
      effective_scope: in_scope
      scope_source: approved_application_context_service_entry
      rationale: Included in the application code-level resiliency assessment when production use is confirmed.
      scope_owner: application_architecture
      architecture_reasoning_allowed: true
      observations_allowed: true
      findings_allowed: true
      remediation_allowed: true
      evidence_basis: registry signal scan count 0
      conflicts: []
  conflicts: []
shared_service_assessment_scope_summary:
  in_scope_used: [azure-sql]
  in_scope_architecture_declared_capability: [aks-istio]
  in_scope_not_observed: [apim, appgateway-glb, azure-functions, azure-managed-redis, confluent-kafka, cosmosdb, dse-cassandra, eventhubs, keyvault, mongodb, postgresql, storage-blob]
  out_of_scope: []
  informational_only: []
  architecture_only: []
  mongodb_scope_bindings: []
  mongodb_scope_binding_note: "No MongoDB driver, Cosmos Mongo, or Atlas integration exists in the repository (registry scan count 0)."
```

## Resilience Mechanisms

### Azure SQL Client, Pool, and Timeouts

| Mechanism | Repository fact | Evidence |
|---|---|---|
| Client construction | `ConnectionFactoryOptions.parse(dbProperties.getUrl())` mutated with USER, PASSWORD, `tcpKeepAlive=true`, `sendStringParametersAsUnicode=false`; `ConnectionFactories.get(options)` wrapped in `new ConnectionPool(configuration)` returned as bean `connectionFactory` | EV-B-004, EV-A-042, EV-A-043, EV-H-013, EV-H-014 |
| Pool sizing | initialSize `${poolInitialSize}` = 1, maxSize `${poolMaxSize}` = 10, maxIdleTime `${maxIdleTime}` = 20 minutes (no in-code default; application.yml supplies values) | EV-A-034, EV-A-041, EV-B-003, EV-B-058 |
| Pool timing | maxLifeTime `${maxLifeTimeMinutes:30}` minutes, maxAcquireTime `${maxAcquireTimeSeconds:5}` seconds, maxCreateConnectionTime `${maxCreateConnectionTimeSeconds:10}` seconds (in-code defaults; no repository value), acquireRetry 2 | EV-A-041, EV-B-004, EV-H-015 |
| Not set in code | connectTimeout, lockWaitTimeout, statement/query timeout, validationQuery, validationDepth, maxValidationTime, backgroundEvictionInterval, applicationIntent, failover options (only possible through the external db.url) | EV-B-004 |
| Library defaults (not repository evidence) | driver connect timeout 30 s; pool validationDepth LOCAL with no validation query; maxValidationTime NO_TIMEOUT; background eviction interval not set in code (effective library behavior unverified) | FD-B-001, FD-B-002, FD-B-003 |
| Transactions | no @Transactional, TransactionalOperator, R2dbcTransactionManager, or DatabaseClient in src/main | EV-B-004 (search counts in topic B section 3) |
| Endpoint identity | prod db.url unresolved (CFG-SRC-001); dev host with `trustServerCertificate=true` only in application-local.yml (profile local) | EV-A-039 |

### Request-Path Timeouts, Retries, and Fallbacks

| Path | Timeout | Retry | Error handling | Evidence |
|---|---|---|---|---|
| POST /refund/eligibility orchestration (`Mono.zip` of cohort, channel, policy) | `timeout(5s)` (TIMEOUT_SECONDS constant) | inherited from channel and policy lookups | `onErrorResume` logs and re-emits through `handleError`; TimeoutException has no dedicated handler | EV-B-030, EV-B-006, EV-B-039, EV-B-045 |
| Channel config lookup (cache miss) | none at this level | `retryWhen(Retry.backoff(3, 2s).filter(isTransientError))` | terminal error mapped to NoChannelConfigException (cause kept) then HTTP 500 | EV-B-023, EV-B-038, EV-B-044, EV-B-047 |
| Channel config warm-up query | none | none | error logged only | EV-B-024, EV-B-010, EV-H-020 |
| Policy config lookup (cache miss) | none at this level | same Reactor retry | terminal error replaced by NoPolicyConfigException without cause then HTTP 500 | EV-B-028, EV-B-029, EV-B-045, EV-B-048 |
| Cohort lookup | none | none | any DB error and empty result become a default cohort response (cohort Low, zero metrics) with success status | EV-B-025, EV-B-027 |
| Transient classification | `isTransientError` excludes BadSqlGrammarException and login/authentication/password/invalid messages | | | EV-B-038 |
| Health check | none in code | none | `.block()` with no timeout inside the custom indicator | EV-B-005, EV-H-016 |

Additional mechanism facts:

* No circuit breaker, bulkhead, or rate limiter library is among the 23 declared dependencies (topic A dependency table; no resilience4j or Hystrix artifact), and src/main uses only Reactor `timeout` and `retryWhen` operators for resilience (EV-B-023, EV-B-028, EV-B-030).
* Resilience constants are hard-coded (TIMEOUT_SECONDS 5, MAX_RETRY_ATTEMPTS 3, RETRY_BACKOFF_SECONDS 2) and not externalized (EV-B-006, EV-H-023).
* Spring Retry is not declared; application retry uses Reactor `reactor.util.retry.Retry` (EV-A-050).
* Error mapping in GlobalExceptionHandler: NoCohortFoundException 404 (never thrown), DBException 500, IncorrectResultSizeDataAccessException 500, NoChannelConfigException 500, NoPolicyConfigException 500, InvalidRuleExpresionException 500; no handler for TimeoutException or IllegalArgumentException (EV-B-043, EV-B-044, EV-B-045, EV-B-046).

## Health and Traffic Eligibility

### Health and Probe Inventory

This section is the dedicated health and probe inventory requested by the user emphasis. Repository evidence (EV) and framework defaults (FD) are listed separately. Framework defaults describe Spring Boot 3.5.4 and Spring Cloud 4.3.0 artifacts (the declared Boot 3.5.3 and config-client 4.1.1 artifacts are not cached; see UNC-006).

#### Repository-owned actuator, health, and probe configuration

```yaml
actuator_configuration:
  actuator_on_classpath: true
  evidence: [EV-A-006, EV-H-002]
  repository_management_keys: none
  repository_configuration_files_scanned: [source/src/main/resources/application.yml, source/src/main/resources/bootstrap.yml, source/src/main/resources/application-local.yml]
  scan_evidence: [EV-H-010, EV-H-011, EV-H-012]
  absent_in_repository:
    - management.endpoints.web.exposure.*
    - management.endpoint.health.group.*
    - management.endpoint.health.probes.enabled
    - management.health.livenessstate.enabled / readinessstate.enabled
    - management.endpoint.health.show-details / show-components
    - management.server.port / management.endpoints.web.base-path
    - management.health.*.enabled (r2dbc, db, diskspace, ping, config)
    - server.shutdown
    - spring.lifecycle.timeout-per-shutdown-phase
    - spring.cloud.config.fail-fast / retry
  search_counts_basis: "topic H search register and topic A absence confirmations: 0 matching lines across all repository configuration, src/main, src/test, and disabled-domain files"
  server_delivered_override: "unresolved; the Config Server may deliver management.*, server.shutdown, or spring.lifecycle.* keys (CFG-SRC-001 has no local equivalent; UNC-002)"
  custom_health_code:
    HealthIndicator_beans: 1
    ReactiveHealthIndicator: 0
    HealthContributor: 0
    AvailabilityChangeEvent_or_ApplicationAvailability_use: 0
    LivenessState_or_ReadinessState_use: 0
    custom_health_or_probe_routes: 0
    evidence: [EV-H-016, EV-H-025]
```

#### Health endpoint, exposure, and paths

| Item | Value | Basis |
|---|---|---|
| Health endpoint path | `{APP_CONTEXT_PATH or /}/actuator/health` on the application port | EV-A-036, EV-H-011, FD-H-002, FD-H-003 |
| Application port | 7878 (application.yml) or `${SERVER_PORT:8080}` (bootstrap.yml); effective value unresolved | EV-A-032, EV-A-037, UNC-004 |
| Web-exposed endpoints | `health` only (framework default) | FD-H-001 |
| Health details | `show-details` never (framework default): aggregate status only, no component names or exception text | FD-H-004 |
| Prometheus endpoint | not exposed by default although the Prometheus registry is on the runtime classpath | EV-H-003, FD-H-024 |
| Endpoint protection | no Spring Security dependency and no WebFilter in the repository | topic H search register |
| Status mapping | DOWN or OUT_OF_SERVICE returns 503; UNKNOWN ranks below UP and does not lower an UP aggregate | FD-H-016 |

#### Health contributors (aggregate `/actuator/health`)

| Component | Source | Behavior | In liveness group | In readiness group | Basis |
|---|---|---|---|---|---|
| `r2dbc` (Azure SQL) | repository bean `r2dbcHealthIndicator` in R2dbcConfig | imperative HealthIndicator: acquires a connection from the ConnectionPool, runs `SELECT 1`, calls `.block()` with no timeout; returns UP with detail `r2dbc: Validation query is successful.` or DOWN with the exception and `Validation query failed.`; adapted on boundedElastic with no timeout operator; bounded only by pool maxAcquireTime 5 s and maxCreateConnectionTime 10 s defaults; driver connect timeout library default 30 s | no | no | EV-H-016, EV-H-017, EV-H-013, EV-H-014, EV-H-015, EV-B-005, FD-H-011, FD-H-012, FD-H-013, FD-B-001 |
| Boot `ConnectionFactoryHealthIndicator` | Spring Boot auto-configuration | backs off because a bean named `r2dbcHealthIndicator` exists | not present | not present | FD-H-009, FD-H-010 |
| `diskSpace`, `ping` | Spring Boot defaults | local checks | no | no | FD-H-014 |
| `clientConfigServer` | Spring Cloud Config client | reads local property-source names only; UP when remote sources were loaded, UNKNOWN when none were loaded; makes no call to the Config Server | no | no | FD-H-017, FD-H-018 |
| `refreshScope` | Spring Cloud Context (`@RefreshScope` beans present) | refresh scope state | no | no | FD-H-026, EV-A-046, EV-A-047 |
| `discoveryComposite`, `reactiveDiscoveryClients` | Spring Cloud Commons | creation not verified; no service registry is used | no | no | FD-H-027, UNC-014 |
| Caffeine caches | none | Boot has no cache health indicator | no | no | FD-H-015, EV-B-009 |
| ocrr-common-core contributions | unknown | artifact not inspectable | unknown | unknown | EV-H-009, UNC-001 |

#### Probe groups (liveness, readiness, startup)

```yaml
probe_inventory:
  repository_probe_configuration: none
  probe_groups_enablement: "framework default: probe groups are created only when management.endpoint.health.probes.enabled is set or Spring Boot detects Kubernetes (KUBERNETES_SERVICE_HOST and KUBERNETES_SERVICE_PORT present)"
  framework_defaults: [FD-H-005, FD-H-006, FD-H-007, FD-H-008]
  liveness_group: {path: "{base}/actuator/health/liveness", members: [livenessState], dependency_checks: none}
  readiness_group: {path: "{base}/actuator/health/readiness", members: [readinessState], dependency_checks: none}
  additional_main_port_paths: "/livez and /readyz off (add-additional-paths default false)"
  azure_sql_in_readiness: false
  azure_sql_in_liveness: false
  azure_sql_in_aggregate_health: true
  config_server_in_readiness: false
  startup_probe_support: "no startup-specific group exists; Kubernetes startupProbe definition (if any) is external"
  kubernetes_probe_definitions: "not in repository; external Helm values referenced by deployment parameter files (disabled domain, presence only)"
  readiness_state_transitions:
    accepting_traffic_after: "application and command-line runners complete (none defined); @PostConstruct warm-up does not delay readiness"
    refusing_traffic_on_close: "ReactiveWebServerApplicationContext publishes ReadinessState.REFUSING_TRAFFIC before lifecycle beans stop"
    framework_defaults: [FD-H-022, FD-H-023]
    repository_availability_events: 0
  group_membership_validation: "management.endpoint.health.validate-group-membership default true; no custom groups configured"
  group_membership_validation_basis: [FD-H-025]
```

#### Startup and warm-up

| Item | Fact | Evidence |
|---|---|---|
| Channel cache warm-up | `@PostConstruct` ChannelCache.loadChannelConfigs calls `getAllActiveChannelConfiguration()` (direct repository call, no retry, no timeout) and `.subscribe()`; failure is logged only | EV-H-018, EV-H-020, EV-B-010, EV-B-024 |
| Policy cache warm-up | `@PostConstruct` PolicyCache.loadAllPolicies subscribes to `getAllPolicy()` (Reactor retry 3 attempts, 2 s backoff); failure is logged only | EV-H-019, EV-H-021, EV-H-022, EV-H-023, EV-B-011 |
| Reason-code map | `@PostConstruct` copies a property map; no DB or network call | EV-H-024, EV-B-036 |
| Startup blocking | no blocking DB call during startup; the only `.block()` in src/main is inside the health indicator | EV-B-005 |
| Config bootstrap | Config Server contacted at bootstrap; `fail-fast` not set (framework default false: startup continues without remote configuration) | EV-A-035, FD-H-019 |
| Required startup keys | `db.url` must be supplied for non-local profiles (ConnectionFactoryOptions.parse of a null URL fails bean creation); pool keys come from application.yml | EV-A-041, EV-A-042, EV-A-045 |

#### Config Server and Caffeine effects on health

* Config Server unavailability at startup does not stop startup (fail-fast default false) and yields `clientConfigServer` UNKNOWN, which does not lower an UP aggregate; later Config Server outages do not change this component (FD-H-018, FD-H-019, FD-H-016). Without a remote `db.url`, connection factory creation fails at startup (EV-A-042, EV-A-045).
* Caffeine caches add no health component (FD-H-015). Cached entries never expire (maximumSize 10, no expiry), so request handling for cached keys continues without database access while the `r2dbc` component reports DOWN (EV-B-009, EV-B-023, EV-B-028, EV-H-016).

#### Health-Related Grounding Controls Step 2 Must Evaluate

Control identifiers and heading lines come from the grounding files (topic H extraction). `primary` means the control subject is health, probes, traffic eligibility, startup readiness, graceful shutdown, or health exposure; `adjacent` means partly health-related. Controls in standards that are not loaded are listed for traceability and are not evaluated by Step 2 under this inventory.

```yaml
health_probe_controls_for_step2:
  - control_id: APP-AA-007
    title: Critical regional dependency failure affects readiness
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 1417
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: readiness reflects a failed critical region-local dependency
  - control_id: APP-AA-008
    title: Liveness excludes external dependencies
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 1450
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: liveness group/state must not fail on external dependency failure
  - control_id: APP-AA-009
    title: Health checks are bounded and representative
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 1483
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: health checks cannot hang, overload a dependency, or bypass the serving path
  - control_id: APP-AA-013
    title: Startup tolerates temporary dependency unavailability
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 1618
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: startup behavior during temporary dependency outage (startup readiness)
  - control_id: APP-AA-017
    title: Graceful shutdown and traffic draining are implemented
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 1753
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: termination stops new work and preserves in-flight work
  - control_id: APP-DISC-002
    title: Critical discovery state participates in readiness
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 1852
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: discovery registration/lookup failure reflected in readiness
  - control_id: APP-HTTP-005
    title: Shared global dependency failure does not drain all regions
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 2598
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: globally shared dependency placed in regional readiness
  - control_id: APP-ACT-001
    title: Actuator exposure is minimized
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 2117
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: actuator web exposure scope
  - control_id: APP-ACT-002
    title: Sensitive Actuator endpoints are protected
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 2152
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: authentication/isolation of sensitive actuator endpoints
  - control_id: APP-ACT-003
    title: Health details avoid sensitive disclosure
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 2185
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: health detail visibility to untrusted callers
  - control_id: APP-HEALTH-001
    title: Health contributor identifiers are verified
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 3170
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: custom health group contributor IDs resolve
  - control_id: APP-HEALTH-002
    title: Health state updates after recovery
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 3203
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: cached health state restores after recovery
  - control_id: APP-PROC-001
    title: Required companion processes participate in health and lifecycle
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 4097
    health_relation: primary
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: companion processes in readiness and shutdown
  - control_id: APP-AA-018
    title: Failure behavior is tested
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 1786
    health_relation: adjacent
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: tests incl. health transition and shutdown behavior
  - control_id: APP-HTTP-001
    title: Blocking dependency and SDK calls are isolated
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 2460
    health_relation: adjacent
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: blocking calls on event-loop, health, or shared threads
  - control_id: APP-CACHE-005
    title: Refresh and warm-up are protected during degradation
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 3104
    health_relation: adjacent
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: cache warm-up/refresh against failing dependency
  - control_id: APP-CONF-011
    title: Spring Cloud Config bootstrap has bounded fail-fast behavior
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 2357
    health_relation: adjacent
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: config bootstrap fail-fast/retry/timeouts at startup
  - control_id: APP-OBS-002
    title: Business throughput and stuck work are observable
    grounding_file: grounding/master/springboot-aks-active-active-master.md
    heading_line: 3994
    health_relation: adjacent
    standard_status: always_loaded_master
    step2_handling: evaluate
    subject: process health UP while business processing stops
  - control_id: SQL-006
    title: Database unavailability affects readiness but not liveness
    grounding_file: grounding/dependencies/springboot-azure-sql.md
    heading_line: 469
    health_relation: primary
    standard_status: azure-sql (full)
    step2_handling: evaluate
    subject: database loss and readiness/liveness
  - control_id: SQL-015
    title: Database readiness checks are bounded and topology-aware
    grounding_file: grounding/dependencies/springboot-azure-sql.md
    heading_line: 749
    health_relation: primary
    standard_status: azure-sql (full)
    step2_handling: evaluate
    subject: database health contributor bounded, not in liveness, readiness gating justified
  - control_id: SQL-010
    title: R2DBC pool remotely validates connections and recovers after failover
    grounding_file: grounding/dependencies/springboot-azure-sql.md
    heading_line: 578
    health_relation: adjacent
    standard_status: azure-sql (full)
    step2_handling: evaluate
    subject: pool connection validation and recovery without restart
  - control_id: JVM-014
    title: Safepoints, JIT, and startup
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    heading_line: 534
    health_relation: primary
    standard_status: jvm-runtime (full)
    step2_handling: evaluate
    subject: startup duration vs probes and readiness gating
  - control_id: JVM-015
    title: Graceful shutdown signal handling
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    heading_line: 547
    health_relation: primary
    standard_status: jvm-runtime (full)
    step2_handling: evaluate
    subject: SIGTERM reaches JVM so framework shutdown runs
  - control_id: JVM-016
    title: Readiness withdrawal and request draining
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    heading_line: 558
    health_relation: primary
    standard_status: jvm-runtime (full)
    step2_handling: evaluate
    subject: readiness withdrawn before shutdown; bounded draining
  - control_id: JVM-017
    title: Background work and messaging shutdown
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    heading_line: 571
    health_relation: primary
    standard_status: jvm-runtime (full)
    step2_handling: evaluate
    subject: background work stops/acknowledges correctly at shutdown
  - control_id: JVM-018
    title: Shutdown hooks and lifecycle ownership
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    heading_line: 582
    health_relation: primary
    standard_status: jvm-runtime (full)
    step2_handling: evaluate
    subject: framework vs JVM shutdown hook ownership
  - control_id: JVM-019
    title: Forced termination and recovery
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    heading_line: 593
    health_relation: adjacent
    standard_status: jvm-runtime (full)
    step2_handling: evaluate
    subject: correctness when graceful period does not complete
  - control_id: JVM-021
    title: Resource limits and coordinated budgets
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    heading_line: 619
    health_relation: adjacent
    standard_status: jvm-runtime (full)
    step2_handling: evaluate
    subject: shutdown phase budget vs termination grace
  - control_id: JVM-022
    title: Validation requirements for runtime changes
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    heading_line: 634
    health_relation: adjacent
    standard_status: jvm-runtime (full)
    step2_handling: evaluate
    subject: startup/shutdown validation evidence for runtime changes
  - control_id: AKS-ISTIO-001
    title: Readiness and liveness responsibilities are separated
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 382
    health_relation: primary
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: liveness vs readiness semantics
  - control_id: AKS-ISTIO-002
    title: Startup behavior is explicitly modeled
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 415
    health_relation: primary
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: startup semantics vs fixed probe delays
  - control_id: AKS-ISTIO-003
    title: Health checks represent the actual serving path
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 448
    health_relation: primary
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: health reflects serving path
  - control_id: AKS-ISTIO-004
    title: Required companion processes participate in health and lifecycle
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 481
    health_relation: primary
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: companion process/proxy in readiness and termination
  - control_id: AKS-ISTIO-011
    title: Sidecar startup and shutdown dependencies are validated
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 709
    health_relation: primary
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: proxy availability at startup/shutdown
  - control_id: AKS-ISTIO-012
    title: Graceful shutdown drains traffic and completes bounded in-flight work
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 741
    health_relation: primary
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: termination drain and in-flight work
  - control_id: AKS-ISTIO-013
    title: Regional identity and routing outcomes are observable
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 773
    health_relation: adjacent
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: health events carry region identity
  - control_id: AKS-ISTIO-014
    title: Business throughput and stuck-work conditions are observable
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 806
    health_relation: adjacent
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: pod health UP while processing stopped
  - control_id: AKS-ISTIO-018
    title: Fault tests cover proxy, dependency, pod, and ownership transitions
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    heading_line: 934
    health_relation: adjacent
    standard_status: aks-istio (repository_verifiable_controls_only)
    step2_handling: evaluate_application_side_controls_integration_dependent_not_assessed
    subject: tests incl. readiness transition and graceful termination
  - control_id: GLB-001
    title: Application exposes Spring Boot readiness and liveness endpoints
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 513
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: probe endpoints present
  - control_id: GLB-002
    title: Critical dependency failure propagates to readiness after bounded retries
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 553
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: dependency failure reflected in readiness
  - control_id: GLB-003
    title: Liveness excludes external dependency health
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 594
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: liveness excludes dependencies
  - control_id: GLB-004
    title: Health endpoint is fast, local, bounded, and representative
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 632
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: health endpoint bounded/representative
  - control_id: GLB-007
    title: Graceful shutdown removes readiness before terminating work
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 752
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: readiness withdrawal at shutdown
  - control_id: GLB-008
    title: Tests verify probe transitions, recovery, and regional traffic eligibility
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 792
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: probe transition tests
  - control_id: GLB-009
    title: Startup behavior is explicit and bounded
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 826
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: startup handling vs fixed probe delays
  - control_id: GLB-012
    title: Management endpoints are exposed safely behind regional ingress
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 961
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: probe/management endpoint exposure
  - control_id: GLB-017
    title: Probe endpoints are stable, predictable, and orchestration-compatible
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 1189
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: probe path stability and auth
  - control_id: GLB-018
    title: Readiness transitions and traffic eligibility are observable
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 1233
    health_relation: primary
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: readiness transition observability
  - control_id: GLB-011
    title: Long-lived connections define drain and failover behavior
    grounding_file: grounding/dependencies/springboot-appgateway-glb.md
    heading_line: 916
    health_relation: adjacent
    standard_status: appgateway-glb not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: long-lived connection drain at termination
  - control_id: HTTP-009
    title: Shared dependencies are not blindly added to readiness
    grounding_file: grounding/dependencies/springboot-http-client.md
    heading_line: 320
    health_relation: primary
    standard_status: http-client not activated (declared_only_dependency)
    step2_handling: not_loaded_traceability_only
    subject: outbound HTTP dependency in readiness/liveness/health group
  - control_id: HTTP-002
    title: Blocking work is isolated
    grounding_file: grounding/dependencies/springboot-http-client.md
    heading_line: 243
    health_relation: adjacent
    standard_status: http-client not activated (declared_only_dependency)
    step2_handling: not_loaded_traceability_only
    subject: blocking work on event loop or health/probe thread
  - control_id: APIM-007
    title: Critical upstream loss affects readiness only when no degraded mode exists
    grounding_file: grounding/dependencies/springboot-apim.md
    heading_line: 753
    health_relation: primary
    standard_status: apim not activated (no_signal_matched)
    step2_handling: not_loaded_traceability_only
    subject: upstream API loss and readiness
health_probe_control_counts:
  total_listed: 52
  primary: 38
  adjacent: 14
  in_loaded_standards: 38
  in_not_loaded_standards: 14
```

### Traffic Eligibility Facts

* Inbound ingress path (APIM, Application Gateway, Global Load Balancer) is not declared in approved context (`unknown`) and has no repository evidence (`server.forward-headers-strategy`, `ForwardedHeaderFilter`, `X-Forwarded-For` counts 0) (UNC-007).
* Cache eviction endpoints act on the receiving instance only; they do not change health or readiness (EV-B-013, EV-B-014).

## State and Consistency

```yaml
state_and_consistency:
  authoritative_state:
    dependency: azure-sql
    role: authoritative_business_state
    provenance: approved_application_architecture_context
    context_lines: "78-94"
    repository_access_mode: read_only
    repository_write_paths: 0
    writer_of_authoritative_state: "not declared in approved context and not present in the repository (UNC-009)"
    evidence: [EV-B-019, EV-B-020, EV-B-021, EV-B-022]
  data_access:
    repositories:
      - {name: CohortRepository, table: dbo.household_profile_summary, query: findByCustomerUuid, evidence: [EV-B-020, EV-B-019, EV-B-007]}
      - {name: ChannelConfigRepository, table: channel_config, query: "findByIsActiveTrueOrderByRuleOrderAsc, findByChannelAndIsActiveTrueOrderByRuleOrderAsc", evidence: [EV-B-021, EV-B-007]}
      - {name: PolicyConfigRepository, table: policy_config, query: findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc, evidence: [EV-B-022, EV-B-007]}
    transactions: none
    read_intent_routing: none_in_code
    entity_mapping_note: "CohortEntity @Id household_id is Long while CohortRepository declares ID type String; channel and policy entities come from ocrr-common-core (unverified)"
  in_process_state:
    caches:
      - {bean: policyConfigCache, key: ALL_POLICY, value: "List<PolicyConfig>", size_limit: 10, expiry: none, refresh: none, populated_by: [startup warm-up, cache miss], evidence: [EV-B-009, EV-B-028, EV-B-011, EV-B-008]}
      - {bean: channelConfigCache, key: "channel value (raw at warm-up, normalized on demand)", value: "List<ChannelConfig>", size_limit: 10, expiry: none, refresh: none, populated_by: [startup warm-up, cache miss], evidence: [EV-B-009, EV-B-023, EV-B-010, EV-B-024]}
    cache_invalidation: "DELETE /cache/clear/* per instance; no cross-instance or cross-region invalidation"
    cache_invalidation_evidence: [EV-B-013, EV-B-014]
    refresh_scope_beans: [QualificationProperties, PolicyApprovedReasonCodesCache]
    refresh_scope_evidence: [EV-A-046, EV-A-047, EV-B-036, EV-B-056]
    session_state: none
    mutable_static_state: none
    thread_local_state: none
    concurrency_evidence: [EV-B-037, EV-B-041]
  idempotency_and_identity:
    endpoints_mutating_durable_state: 0
    external_side_effects_observed: none
    request_identifiers: "headers requestId and source on GET /cohort/{uuid} only; refundId passed as requestId for the eligibility flow; no correlation or traceparent header handling in code"
    evidence: [EV-B-016, EV-B-030]
  regional_configuration:
    region_aware_code: none
    region_literals: "only the default Config Server URI in bootstrap.yml contains westus"
    evidence: [EV-B-059]
```

### Customer-Stated Context (not repository evidence)

```yaml
customer_stated_facts:
  - id: CSF-001
    statement: "Production db.url targets server-specific hosts ocrr-omni-prod-westus-sqlsrv-01 and ocrr-omni-prod-eastus-sqlsrv-01, not a failover-group listener, with trustServerCertificate=true."
    provenance: customer_stated_in_approved_context
    source_path: application-context/application-architecture-context.yml
    source_lines: "259-261"
    stated_on: "2026-11-19"
    evidence_class: customer_stated_context
    repository_evidence: false
    related_evidence_gap: UNC-002
    related_source_id: CFG-SRC-001
    use_restriction: "Context only. It does not establish the production db.url value, does not by itself establish a repository defect, and is not cited as repository evidence."
  - id: CSF-002
    statement: "Current source regions westus (primary, active) and eastus (disaster recovery, standby); regional roles are customer-stated."
    provenance: customer_stated_in_approved_context
    source_path: application-context/application-architecture-context.yml
    source_lines: "46-56"
    evidence_class: customer_stated_context
    repository_evidence: false
repository_evidence_related_to_csf_001:
  - id: EV-A-039
    scope: "profile local only (application-local.yml)"
    fact: "db.url uses scheme r2dbc:sqlserver with dev host ocrr-omni-dev-westus-sqlsrv-01.database.windows.net and encrypt=true&trustServerCertificate=true; credentials redacted"
```

### Azure SQL Operating and Connectivity Context

```yaml
azure_sql_operating_context:
  shared_service_operating_model: {source: active_standby, target: active_standby, contract_version: "1.1.0", context_lines: "139-148"}
  connectivity_contract:
    source: {connectivity_model: regional_server_endpoint, lifecycle_status: current}
    target:
      connectivity_model: failover_group_listener
      read_write_listener_required: true
      direct_regional_server_endpoint_prohibited: true
      application_must_use_listener_for: [r2dbc]
      read_only_listener: {allowed: true, requires_explicit_read_only_workload: true}
      expected_application_behavior: {reconnect_without_redeploy: true, reconnect_without_connection_string_change: true, recover_without_process_restart: true}
      external_evidence_required: [approved failover group listener DNS name, database membership in the failover group, failover policy and operational ownership]
    context_lines: "255-282"
  repository_observation: "Endpoint selection is a single externally supplied db.url (no region-aware code); the production value is unresolved (CFG-SRC-001)."
  deployed_failover_group_verified: false
```

### Kafka and Other Scenario Records

```yaml
kafka_scenario_resolution:
  kafka_confirmed_in_production_code: false
  kafka_dependency_or_pattern_matches: 0
  context_expectation: "confluent-kafka: not_expected (context line 102); kafka_operating_model not declared (context lines 284-287)"
  scenario_evaluation: not_applicable
  policy_id: KAFKA-OPERATING-SCENARIO
  policy_version: "3.4.0"
  rule_reference_if_kafka_is_added: KAFKA-SCENARIO-001
  rule_reference_basis: "authoritative_state.dependency azure-sql; approved context comment states Rule 001 applies if Kafka is added"
  kafka_scenario_inputs: not_applicable
cosmos_mongodb_variant_resolution: not_applicable
atlas_kafka_scenario: not_applicable
dse_kafka_scenario: not_applicable
scenario_note: "No Cosmos DB, MongoDB, Atlas, DSE Cassandra, or Kafka use exists in the repository (registry scan count 0); the corresponding policies are not applied."
```

### Repository-Observed Interaction Map

```yaml
repository_observed_interactions:
  evidence_scope: repository_observed
  inbound_contracts:
    - {method: POST, path: /refund/eligibility, handler: RefundQualificationController#checkRefundEligibility, mutates_state: false, evidence: [EV-B-018, EV-B-030]}
    - {method: GET, path: "/cohort/{uuid}", handler: CustomerCohortController#getCustomerCohort, mutates_state: false, evidence: [EV-B-016, EV-B-025]}
    - {method: GET, path: "/channel-config/{channel}", handler: ChannelConfigController#getChannelConfig, mutates_state: false, evidence: [EV-B-015, EV-B-023]}
    - {method: GET, path: /policy-config/all, handler: PolicyConfigController#getPolicyGroupt, mutates_state: false, evidence: [EV-B-017, EV-B-028]}
    - {method: DELETE, path: "/cache/clear/channel-config/{cacheName}", handler: CacheController#evictChannelCache, mutates_state: in_process_cache_only, evidence: [EV-B-013]}
    - {method: DELETE, path: "/cache/clear/policy-config/{cacheName}", handler: CacheController#evictCache, mutates_state: in_process_cache_only, evidence: [EV-B-014]}
    - {method: GET, path: /cache/show/channel-config, handler: CacheController, mutates_state: false, evidence: [EV-B-014]}
    - {method: GET, path: /cache/show/policy-config, handler: CacheController, mutates_state: false, evidence: [EV-B-014]}
    - {method: GET, path: /, handler: AppConfig#routerFunction, mutates_state: false, evidence: [EV-B-012]}
  direct_outbound_dependencies:
    - {id: azure-sql, protocol: "TDS via R2DBC (r2dbc-mssql)", mode: read_only, endpoint: "db.url (server-delivered; unresolved)", evidence: [EV-B-004, EV-A-042]}
    - {id: spring-cloud-config-server, protocol: HTTPS, mode: startup_configuration_fetch, endpoint: "${CONFIG_SERVER_ENDPOINT} with dev westus default", evidence: [EV-A-035]}
  produced_events: []
  consumed_events: []
  scheduled_workloads: []
  direct_state_stores:
    - {id: azure-sql, role: "authoritative business state (approved context); read-only access in repository", evidence: [EV-B-020, EV-B-021, EV-B-022]}
    - {id: caffeine-in-process, role: "process-local cache of policy and channel configuration", evidence: [EV-B-009]}
  direct_secret_sources:
    - {id: config-server-db-credentials, keys: [db.username, db.password], provenance: unresolved, evidence: [EV-A-045, EV-B-055]}
    - {id: application-local-yml-committed-credentials, keys: [db.username, db.password], scope: "profile local; values redacted", evidence: [EV-A-039]}
  unresolved_endpoint_aliases:
    - {alias: db.url, reason: "delivered by Config Server for non-local profiles; no local equivalent (CFG-SRC-001)"}
    - {alias: CONFIG_SERVER_ENDPOINT, reason: "environment-supplied; repository default is a dev westus host"}
```

### Architecture Relationship Context

```yaml
supplied_architecture_context:
  context_status: provided
  source_path: application-context/application-architecture-context.yml
  context_id: not_applicable
  context_identity: "application_name OCRR Refund Qualification; repository_name ocrr-refund-qualification"
  context_version: "1.0.0"
  schema_version: "3.1.0"
  lifecycle_status: approved
  owner: OCRR team
  approved_by: Microsoft and OCRR team
  approved_at: "2026-11-19"
  approval_reference: "Approved by Microsoft and OCRR team in the assessment context session on 2026-11-19; no ADR reference provided"
  kafka_declared_scenario: not_provided
architecture_relationship_context:
  source_path: application-context/application-architecture-context.yml
  context_status: approved
  business_role: "Refund qualification (eligibility) decision API for OCRR refund requests"
  upstream_dependencies: []
  upstream_dependencies_note: "not declared in approved context"
  downstream_dependencies: []
  downstream_dependencies_note: "not declared in approved context"
  external_side_effects:
    present: false
    types: []
  deployment_evolution:
    source: {operating_model: active_standby, traffic_model: single_active, regions: [{region: westus, role: primary, processing_state: active}, {region: eastus, role: disaster_recovery, processing_state: standby}]}
    target: {operating_model: active_standby, traffic_model: single_active, regions: [{region: westus2, role: primary, processing_state: active}, {region: westus, role: disaster_recovery, processing_state: standby}]}
    assessment_focus: target_state_code_readiness
    source_and_target_regions_merged: false
  solution_architecture_context: not_provided
architecture_conflict:
  detected: false
  affected_area: other
  context_source: application_context
  context_declaration: "none conflicting"
  repository_evidence: []
  policy_evidence: []
  resolution_status: not_applicable
  assessment_action:
    common_controls: evaluate_when_evidence_available
    scenario_specific_controls: not_applicable
    code_finding_created_for_conflict: false
    route_to: none
  consistency_checks:
    - "Context description (read-only, no Kafka, no outbound HTTP, Config Server-delivered SQL connection) matches repository evidence."
    - "Context external_side_effects present false matches repository observation (no writes, publishes, or partner calls)."
    - "Context authoritative_state azure-sql is consistent with read-only repository access; the writer is outside the repository."
    - "Context runtime_expectations grounding.version 1.0.0 differs from the registry jvm-runtime standard version 1.1.0; the registry is the single standard authority (observation only, UNC-015)."
```

## Lifecycle and Recovery

| Item | Fact | Basis |
|---|---|---|
| Startup hooks | three `@PostConstruct` methods (two non-blocking DB warm-ups, one property copy); no ApplicationRunner, CommandLineRunner, ApplicationReadyEvent, or listeners | EV-B-010, EV-B-011, EV-B-036, EV-H-026 |
| Shutdown hooks | no `@PreDestroy`, DisposableBean, SmartLifecycle, ContextClosedEvent, or explicit destroyMethod | EV-B-004, EV-B-001 |
| Pool close at shutdown | depends on Spring's inferred `close` destroy method for the ConnectionPool bean (not verified) | EV-B-004, UNC-010 |
| Graceful shutdown | framework default `server.shutdown` graceful, 30 s per phase; no repository setting | FD-H-020, FD-H-021 |
| Readiness on close | framework publishes REFUSING_TRAFFIC before lifecycle beans stop | FD-H-022 |
| Background work | no @Async, @Scheduled, executors, or messaging consumers | EV-B-001 (topic B section 8 counts) |
| Recovery after DB outage | pool creates new connections on demand (acquireRetry 2, maxAcquireTime 5 s); no validation query; no restart or reconnect logic in code | EV-B-004, FD-B-002 |
| Recovery of caches | cached entries remain until per-instance eviction; misses reload from the database | EV-B-009, EV-B-013, EV-B-023, EV-B-028 |
| Configuration refresh | `@RefreshScope` beans exist; no refresh endpoint exposure in repository configuration | EV-A-046, EV-A-047, FD-H-001 |

## Observability

| Item | Fact | Evidence |
|---|---|---|
| Logging | Lombok `@Slf4j` on 13 classes; identifiers (requestId, uuid, source, orderId, refundId) in message text; cohort lookup logs elapsed ms | EV-B-025, EV-B-030, EV-B-039 |
| Log sampling | `refund-qualification.log-sampling-enabled` false, `log-sample-rate` 0.1; applied only to matched-rule INFO lines | EV-B-035, EV-B-056, EV-B-057 |
| Pool settings log | connectionFactory logs pool settings at startup | EV-B-004 |
| Metrics | micrometer-registry-prometheus on runtime classpath; no Micrometer API use; `/actuator/prometheus` not exposed by default | EV-A-009, EV-H-003, FD-H-024 |
| Tracing | micrometer-tracing + OTel bridge declared; no tracing API use; no exporter declared | EV-A-008, EV-A-010 |
| MDC and regional identity | MDC count 0; no region or instance identity in logs or metrics | EV-B-059 |
| Health detail visibility | show-details never by default | FD-H-004 |

## Test Coverage

| Test class | Framework | Tests | Subject | Evidence |
|---|---|---|---|---|
| CustomerCohortControllerTest | JUnit 4 runner + @WebFluxTest + WebTestClient | 2 | cohort GET 200; expects 404 on empty Mono | EV-B-061, EV-B-062 |
| CustomerCohortServiceTest | JUnit 4 + Mockito + StepVerifier | 4 | found, empty, TimeoutException, RuntimeException all produce the default cohort | EV-B-063 |
| RefundQualificationServiceTest | JUnit 5 + MockitoExtension + StepVerifier | 3 | null request, zip success, zip error propagation | EV-B-064, EV-B-065 |
| DecisionHelperTest | JUnit 5 | 65 | rule evaluation logic | EV-B-066 |
| PolicyApprovedReasonCodesCacheTest | JUnit 5 | 5 | init, simulated refresh, lookup fallback | EV-B-067 |
| QualificationUtilsTest | JUnit 5 | 10 | transient classification, retry object non-null, SLA date, SpEL parse | EV-B-068 |

```yaml
test_inventory:
  total_test_methods: 89
  junit4_classes: 2
  junit5_classes: 4
  junit_vintage_engine_declared: false
  junit_dependency_evidence: [EV-A-022, EV-B-060]
  spring_boot_test_or_data_r2dbc_test: 0
  testcontainers: 0
  fault_path_tests:
    cohort_db_error_to_default: 2
    zip_error_propagation: 1
    transient_classification: 3
  absent_test_subjects:
    - 5 s orchestration timeout
    - retry execution
    - channel and policy cache-aside and database failure
    - cache eviction endpoints
    - R2DBC pool construction
    - custom health indicator
    - actuator health and probe groups
    - startup with database unavailable
    - graceful shutdown
    - GlobalExceptionHandler mappings
  testing_output_mode_for_reports: hidden
  note: "Whether the JUnit 4 classes execute under the JUnit Platform is unverified (no build was run; UNC-011)."
```

## External Configuration Sources

```yaml
external_configuration_resolution:
  policy_id: EXTERNAL-CONFIG-RESOLUTION
  policy_version: "1.1.0"
  config_client_detected: true
  detection_evidence:
    - {signal: "build: spring-cloud-starter-config", file: source/pom.xml, key: "org.springframework.cloud:spring-cloud-starter-config 4.1.1", start_line: 125, end_line: 129, evidence: EV-A-025}
    - {signal: "build: spring-cloud-starter-bootstrap (enables bootstrap.yml)", file: source/pom.xml, key: "org.springframework.cloud:spring-cloud-starter-bootstrap 4.1.1", start_line: 130, end_line: 134, evidence: EV-A-026}
    - {signal: "files: bootstrap.yml", file: source/src/main/resources/bootstrap.yml, key: "spring.cloud.config.enabled: true; spring.cloud.config.uri", start_line: 1, end_line: 7, evidence: EV-A-035}
  sources:
    - source_id: CFG-SRC-001
      activation_mode: detected_config_client
      authority_basis: unresolved
      declaration_owner: not_applicable
      declaration_reference: not_applicable
      config_client_detected: true
      client_match_status: client_unconfirmed
      client_match_detail: "Client detected (EV-A-025, EV-A-026, EV-A-035). Observed application name ocrr-refund-qualification (spring.application.name; spring.cloud.config.name absent) matches the declaration. The profile binding is not observable in the repository (no spring.cloud.config.profile or spring.profiles.active anywhere), so the declared [prod] is neither confirmed nor contradicted. Label absent in repository and declaration. No ECR-CONFLICT-002 or ECR-CONFLICT-003 condition exists."
      application_name: ocrr-refund-qualification
      profiles: [prod]
      profiles_note: "declared by the customer in assessment scope; customer to confirm; set outside the repository"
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
      binding_observation_refs: [EV-A-025, EV-A-026, EV-A-035]
      observations:
        - "Validator run: uv-equivalent `py tools/validate_external_configuration_sources.py --workspace . --context application-context/assessment-scope-context.yml` returned status unresolved, authority unresolved, authority_basis unresolved, local_equivalent_status none, validation error {code: none, field: local_equivalent.status}, exit code 1. A second run with observed bindings (client detected, application name, evidence refs) returned the same result because the tool stops at the local_equivalent status check."
        - "User decision recorded by the orchestrator: no Config Server mirror will be supplied; server-delivered keys (prod db.url, db.username, db.password) remain not_assessed evidence gaps under CFG-SRC-001."
        - "spring.cloud.config.fail-fast, retry, allow-override, override-none, and override-system-properties are not set in the repository."
        - "The live Config Server was not queried."
      validation_errors:
        - {code: none, field: local_equivalent.status}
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
  server_delivered_keys_not_assessed: [db.url, db.username, db.password]
```

## Historical PCF References

```yaml
historical_pcf_references:
  search_terms: [pcf, cloudfoundry, cloud foundry, cf push, manifest.yml, VCAP, bluemix]
  files_searched: "all files under source/"
  matches: 0
  handling: informational_only
  pcf_findings_allowed: false
  exclusion_reference: grounding/exclusions/pcf-code-assessment-exclusion.md
```

## Uncertainties

```yaml
unresolved_items:
  - ref: UNC-001
    description: ocrr-common-core rc-1.1-20261012-12 contents (auto-configuration, health contributors, WebFilters, entity mappings, transitive dependencies) cannot be inspected; not in repository or local Maven cache.
    evidence:
    - EV-A-004
    - EV-A-049
    - EV-B-002
    - EV-H-009
    resolution_path: customer to supply the artifact or its source
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-002
    description: Server-delivered configuration for CFG-SRC-001 is unavailable (no local equivalent; user accepted). db.url, db.username, db.password for production are not_assessed evidence gaps; any server-delivered management.*, server.*, spring.lifecycle.*, or pool keys are unknown. The customer-stated production db.url facts (CSF-001) are context only.
    evidence:
    - EV-A-035
    - EV-A-045
    resolution_path: accepted evidence gap (no mirror will be supplied)
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-003
    description: Active production profile and Config Server label are not set in the repository; the declared profile [prod] is unconfirmed.
    evidence:
    - EV-A-035
    resolution_path: customer confirmation
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-004
    description: Effective server.port (7878 vs ${SERVER_PORT:8080}) and APP_CONTEXT_PATH are unresolved; they determine the health and probe URL.
    evidence:
    - EV-A-032
    - EV-A-036
    - EV-A-037
    resolution_path: deployment configuration (external)
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-005
    description: Kubernetes liveness, readiness, and startup probe definitions, termination grace period, and environment variables are external to the repository (central Helm workflow values); whether probes target /actuator/health/liveness and /readiness or the aggregate /actuator/health is unknown.
    evidence:
    - EV-H-010
    - EV-H-011
    resolution_path: external deployment evidence (disabled domain)
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-006
    description: Spring Boot 3.5.3 and spring-cloud-config-client 4.1.1 jars are not cached; framework defaults were verified on 3.5.4 and 4.3.0/4.2.1. The resolved transitive Spring Cloud versions (explicit 4.1.1 starters with BOM 2025.0.1) were not verified with a dependency tree.
    evidence:
    - EV-A-001
    - EV-A-025
    - EV-A-026
    - EV-A-027
    resolution_path: build environment dependency tree
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-007
    description: Inbound ingress path (APIM, Application Gateway, Global Load Balancer) is unknown in approved context and absent from the repository; appgateway-glb and apim are not activated. A context declaration of the ingress capability would require a new Step 1 resolution.
    evidence: []
    resolution_path: architecture confirmation
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-008
    description: Istio service mesh use is not confirmed (context comment line 116; Istio patterns count 0); aks-istio is activated by the AKS capability only.
    evidence: []
    resolution_path: architecture confirmation
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-009
    description: The writer of the authoritative Azure SQL state and the upstream callers of this API are not declared in approved context (no upstream_dependencies or downstream_dependencies).
    evidence:
    - EV-B-020
    - EV-B-021
    - EV-B-022
    resolution_path: architecture confirmation
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-010
    description: ConnectionPool close at context shutdown relies on Spring's inferred destroy method for the connectionFactory bean (declared type ConnectionFactory, no explicit destroyMethod); not verified at runtime.
    evidence:
    - EV-B-004
    resolution_path: runtime verification
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-011
    description: Whether the two JUnit 4 test classes run under the JUnit Platform is unverified (junit:junit declared, no vintage engine; no build was run).
    evidence:
    - EV-A-022
    - EV-B-060
    - EV-B-061
    - EV-B-063
    resolution_path: build execution
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-012
    description: Azure SQL failover group deployment, listener DNS name, database membership, and failover policy require external evidence (approved context external_evidence_required).
    evidence: []
    resolution_path: external evidence
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-013
    description: Production db.url options (connectTimeout, lockWaitTimeout, applicationIntent, failover-related options) are unknown.
    evidence:
    - EV-B-004
    resolution_path: server-delivered configuration (CFG-SRC-001)
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-014
    description: Runtime creation of Spring Cloud discovery health contributors and the exact bootstrap property-source names in config-client 4.1.x (which drive clientConfigServer UP/UNKNOWN) were not verified.
    evidence: []
    resolution_path: runtime verification
    downstream_status: not_assessed_where_evaluation_requires_it
  - ref: UNC-015
    description: Approved context runtime_expectations grounding.version for jvm-runtime is 1.0.0 while the registry entry is 1.1.0; the registry is the single standard authority.
    evidence: []
    resolution_path: context maintenance (observation only)
    downstream_status: not_assessed_where_evaluation_requires_it
dependency_standard_gaps:
  - id: spring-cloud-config-server
    evidence: [EV-A-025, EV-A-026, EV-A-035]
    registry_path: grounding/registry/dependency-standard-registry.yml
    gap_reason: entry_missing
    downstream_action: not_assessed_until_governance_resolved
    note: "Applies only to a dependency-specific Config Server standard. Master-standard configuration controls (for example APP-CONF-011) remain evaluable because Step 2 always loads the master standard."
inventory_exceptions: []
composer_adjustments:
  - ref: ADJ-001
    adjustment: 'Excluded research records for disabled-domain artifacts from the evidence register: EV-A-052, EV-A-053, EV-A-054, EV-A-055, EV-H-027, EV-H-028, EV-H-029. Presence-only facts are kept under disabled_domain_artifacts.'
  - ref: ADJ-002
    adjustment: EV-H-011 symbol changed from a whole-file label to the literal 'spring:' present in its cited range.
  - ref: ADJ-003
    adjustment: Topic A evidence excerpts were re-emitted with explicit YAML block indentation so that leading source indentation is preserved; excerpt text is unchanged and byte-verified against source lines.
  - ref: ADJ-004
    adjustment: FD-B-001 to FD-B-003 were authored from topic B library-default statements (javap of cached r2dbc-mssql and r2dbc-pool 1.0.0.RELEASE jars).
  - ref: ADJ-005
    adjustment: Overlapping records from different topics are retained under distinct stable IDs (for example EV-A-044, EV-B-005, and EV-H-016 cite the same health indicator lines).
```

## Dependency Standards to Load

```yaml
standard_resolution:
  - id: keyvault
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context dependency_expectations.keyvault: not_expected.'
  - id: cosmosdb
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context dependency_expectations.cosmosdb: not_expected.'
  - id: mongodb
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context dependency_expectations.mongodb: not_expected.'
  - id: eventhubs
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context dependency_expectations.eventhubs: not_expected.'
  - id: storage-blob
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context dependency_expectations.storage-blob: not_expected.'
  - id: azure-sql
    registry_section: standards
    candidate_status: activated
    activation_route: production_dependency
    matched_signals:
    - signal: production_code_evidence
      matched: inventory_dependencies r2dbc-mssql
      evidence: source/pom.xml:95-100 (EV-A-019)
    - signal: production_code_evidence
      matched: ConnectionFactory/ConnectionPool bean and ReactiveCrudRepository read paths
      evidence: R2dbcConfig.java:50-81 (EV-B-004); EV-B-020, EV-B-021, EV-B-022
    - signal: repository_pattern_evidence
      matched: 'none: literal r2dbc:mssql, jdbc:sqlserver, SQLServerDataSource, spring.datasource.url all count 0; repository URL scheme is r2dbc:sqlserver (application-local.yml:6, profile local)'
      evidence: EV-A-039
    evaluation_mode: full
    shared_service_effective_scope: in_scope
    exclusion_reason: none
    rationale: r2dbc-mssql with production R2DBC client construction and read queries; approved context declares azure-sql authoritative state; scope in_scope.
  - id: postgresql
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). spring.datasource.url count 0.
  - id: apim
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context platform_capability_expectations.apim: unknown; the registry entry has no capability route.'
  - id: appgateway-glb
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'Repository patterns (server.forward-headers-strategy, ForwardedHeaderFilter, X-Forwarded-For, actuator/health/readiness, actuator/health/liveness) count 0. Approved context does not declare an ingress capability: platform_capability_expectations.appgateway-glb is unknown (line 118), which is not a declaration of ingress application_gateway or global_load_balancer (UNC-007).'
  - id: http-client
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals:
    - signal: production_code_evidence
      matched: spring-webflux present transitively through spring-boot-starter-webflux
      result: 'not qualifying: inbound server use only; WebClient/RestClient/RestTemplate/HttpClient/Feign count 0'
      evidence: EV-A-011
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: declared_only_dependency
    rationale: No outbound HTTP client construction or invocation exists in src/main.
  - id: confluent-kafka
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context dependency_expectations.confluent-kafka: not_expected.'
  - id: dse-cassandra
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context dependency_expectations.dse-cassandra: not_expected.'
  - id: azure-managed-redis
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context dependency_expectations.azure-managed-redis: not_expected.'
  - id: aks-istio
    registry_section: standards
    candidate_status: activated
    activation_route: approved_target_platform_capability
    matched_signals:
    - signal: architecture_declared_capability
      matched: 'runtime_platform: aks'
      evidence: 'application-architecture-context.yml runtime_expectations execution_platform: aks (lines 299, 305); platform_capability_expectations.aks-istio: required (line 116)'
    evaluation_mode: repository_verifiable_controls_only
    shared_service_effective_scope: in_scope
    exclusion_reason: none
    rationale: Approved context declares AKS; registry entry sets capability_activation_allowed true; Istio patterns count 0 and mesh use is unconfirmed; integration-dependent controls are not_assessed.
  - id: azure-functions
    registry_section: standards
    candidate_status: not_activated
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: in_scope
    exclusion_reason: no_signal_matched
    rationale: 'No inventory_dependencies or repository_patterns token matched in source/ (topic A registry scan count 0). Context platform_capability_expectations.azure-functions: not_expected; runtime platform is aks.'
  - id: jvm-runtime
    registry_section: standards
    candidate_status: activated
    activation_route: production_dependency
    matched_signals:
    - signal: repository_pattern_evidence
      matched: pom.xml (repository-owned Maven build file)
      evidence: source/pom.xml (EV-A-001, EV-A-003)
    - signal: repository_pattern_evidence
      matched: 'inventory_capabilities language: java, framework: spring-boot against the repository-derived application profile'
      evidence: EV-A-003, EV-A-048
    - signal: architecture_declared_capability
      matched: runtime_expectations jvm-runtime required
      result: capability_activation_not_accepted_by_registry (no capability_activation_allowed); informational only
    evaluation_mode: full
    shared_service_effective_scope: not_applicable
    exclusion_reason: none
    rationale: Repository-owned production build file and Java/Spring Boot application profile; JVM option tokens count 0 in repository files. The standard declares no shared service.
  - id: frontend-web-client
    registry_section: standards
    candidate_status: not_applicable
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: assessment_domain_disabled
    rationale: frontend_application is disabled in assessment scope.
  - id: angular-rxjs
    registry_section: standards
    candidate_status: not_applicable
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: assessment_domain_disabled
    rationale: frontend_application is disabled in assessment scope.
  - id: react-ui
    registry_section: standards
    candidate_status: not_applicable
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: assessment_domain_disabled
    rationale: frontend_application is disabled in assessment scope. Literal substring 'react' occurs only inside io.projectreactor:reactor-test (EV-A-017), not an exact artifact.
  - id: frontend-ssr-server
    registry_section: standards
    candidate_status: not_applicable
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: assessment_domain_disabled
    rationale: frontend_application is disabled in assessment scope.
  - id: cicd-pipeline-resiliency
    registry_section: assessment_domain_standards
    candidate_status: not_applicable
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: assessment_domain_disabled
    rationale: cicd_pipeline is disabled in assessment scope.
  - id: container-build-resiliency
    registry_section: assessment_domain_standards
    candidate_status: not_applicable
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: assessment_domain_disabled
    rationale: container_build is disabled in assessment scope.
  - id: kubernetes-deployment-resiliency
    registry_section: assessment_domain_standards
    candidate_status: not_applicable
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: assessment_domain_disabled
    rationale: deployment_configuration is disabled in assessment scope.
  - id: helm-kustomize-resiliency
    registry_section: assessment_domain_standards
    candidate_status: not_applicable
    activation_route: none
    matched_signals: []
    evaluation_mode: none
    shared_service_effective_scope: not_applicable
    exclusion_reason: assessment_domain_disabled
    rationale: deployment_configuration is disabled in assessment scope.
```

```yaml
Dependency Standards to Load:
  - id: azure-sql
    grounding_file: grounding/dependencies/springboot-azure-sql.md
    standard_version: "2.3.0"
    activation_route: production_dependency
    activation_signal: production_code_evidence
    evaluation_mode: full
    shared_service_effective_scope: in_scope
    evidence: "source/pom.xml:95-100 io.r2dbc:r2dbc-mssql (EV-A-019); source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:50-81 ConnectionFactory/ConnectionPool bean (EV-B-004); ReactiveCrudRepository read paths (EV-B-020, EV-B-021, EV-B-022)"
    connectivity_contract: "target failover_group_listener (approved context lines 255-282)"
  - id: jvm-runtime
    grounding_file: grounding/dependencies/jvm-runtime-resiliency.md
    standard_version: "1.1.0"
    activation_route: production_dependency
    activation_signal: repository_pattern_evidence
    evaluation_mode: full
    shared_service_effective_scope: not_applicable
    evidence: "source/pom.xml (repository-owned Maven build file, java.version 17, EV-A-001, EV-A-003); application profile language java, framework spring-boot"
  - id: aks-istio
    grounding_file: grounding/dependencies/springboot-aks-istio.md
    standard_version: "2.2.0"
    activation_route: approved_target_platform_capability
    activation_signal: architecture_declared_capability
    evaluation_mode: repository_verifiable_controls_only
    shared_service_effective_scope: in_scope
    evidence: "application-architecture-context.yml runtime_expectations execution_platform: aks (lines 299, 305); platform_capability_expectations.aks-istio: required (line 116)"
    integration_status: unconfirmed_in_repository
```

```yaml
assessment_domain_standards_to_load: []
assessment_domain_standards_note: "container_build, cicd_pipeline, and deployment_configuration are disabled; no assessment-domain standard loads."
always_loaded_by_step2:
  - grounding/master/springboot-aks-active-active-master.md
  - grounding/exclusions/pcf-code-assessment-exclusion.md
```

## Inventory Summary

```yaml
inventory_summary:
  workloads: 1
  enabled_scope_domains: [application_code, application_configuration]
  confirmed_dependencies: [azure-sql, spring-cloud-config-server, caffeine, spring-boot-actuator, ocrr-common-core]
  declared_only_dependencies: [http-client, micrometer-registry-prometheus, micrometer-tracing-bridge-otel, spring-cloud-azure-dependencies, javax-validation-api]
  dependency_standards_to_load: [azure-sql, jvm-runtime, aks-istio]
  assessment_domain_standards_to_load: []
  standard_resolution_records: 24
  standard_resolution_by_status:
    not_activated: 13
    activated: 3
    not_applicable: 8
  registry_gaps: [spring-cloud-config-server]
  architecture_conflicts: 0
  kafka_scenario: not_applicable
  external_configuration_sources: {CFG-SRC-001: {authority: unresolved, local_equivalent_status: none}}
  repository_evidence_records: 145
  repository_evidence_by_topic:
    A: 51
    B: 68
    H: 26
  framework_default_records: 30
  health_probe_controls_listed: 52
  inbound_contracts: 9
  direct_outbound_dependencies: 2
  produced_events: 0
  consumed_events: 0
  scheduled_workloads: 0
  unresolved_items: 15
  source_files_examined: 72
```

### Evidence Register

Repository evidence records. Excerpts are verbatim source lines; protected values are shown as `<redacted>`. Disabled-domain records produced during research were excluded from this register (see composer_adjustments).

```yaml
- id: EV-A-001
  file: source/pom.xml
  symbol: spring-boot-starter-parent
  start_line: 6
  end_line: 11
  line_status: exact
  observation: Maven parent is org.springframework.boot:spring-boot-starter-parent version 3.5.3 (Spring Boot 3.5.3 dependency management).
  excerpt: |2
        <parent>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-parent</artifactId>
            <version>3.5.3</version>
            <relativePath/>
        </parent>
  confidence: high
- id: EV-A-002
  file: source/pom.xml
  symbol: ocrr-refund-qualification
  start_line: 12
  end_line: 16
  line_status: exact
  observation: Project coordinates com.safeway.ocrr:ocrr-refund-qualification:${revision}; no <packaging> element exists anywhere in pom.xml (search count 0), so Maven default packaging jar applies.
  excerpt: |2
        <groupId>com.safeway.ocrr</groupId>
        <artifactId>ocrr-refund-qualification</artifactId>
        <version>${revision}</version>
        <name>ocrr-refund-qualification</name>
        <description>Refund Qualification Service</description>
  confidence: high
- id: EV-A-003
  file: source/pom.xml
  symbol: java.version
  start_line: 18
  end_line: 25
  line_status: exact
  observation: 'Properties: java.version 17, spring-cloud.version 2025.0.1 (used by the spring-cloud-dependencies BOM import), snakeyaml.version 2.0, revision 0.0.1-SNAPSHOT, Sonar test/coverage exclusions.'
  excerpt: |2
        <properties>
            <revision>0.0.1-SNAPSHOT</revision>
            <java.version>17</java.version>
            <spring-cloud.version>2025.0.1</spring-cloud.version>
            <snakeyaml.version>2.0</snakeyaml.version>
            <sonar.test.exclusions>src/test/**/*.java</sonar.test.exclusions>
            <sonar.coverage.exclusions>**/com/safeway/ocrr/modal/**/*.java,**/com/safeway/ocrr/config/*.java,**/com/safeway/ocrr/constants/*.java,**/com/safeway/ocrr/utils/*.java,**/com/safeway/ocrr/properties/*.java</sonar.coverage.exclusions>
        </properties>
  confidence: high
- id: EV-A-004
  file: source/pom.xml
  symbol: ocrr-common-core
  start_line: 28
  end_line: 32
  line_status: exact
  observation: Dependency com.safeway.ocrr:ocrr-common-core; version rc-1.1-20261012-12; scope compile (default). Internal organization library; not present in the repository and not present in the local Maven cache (see cache checks), so its contents (auto-configurations, health indicators, filters, WebClient beans) are unverified.
  excerpt: |2
            <dependency>
                <groupId>com.safeway.ocrr</groupId>
                <artifactId>ocrr-common-core</artifactId>
                <version>rc-1.1-20261012-12</version>
            </dependency>
  confidence: high
- id: EV-A-005
  file: source/pom.xml
  symbol: spring-boot-starter-validation
  start_line: 33
  end_line: 36
  line_status: exact
  observation: Dependency org.springframework.boot:spring-boot-starter-validation; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-validation</artifactId>
            </dependency>
  confidence: high
- id: EV-A-006
  file: source/pom.xml
  symbol: spring-boot-starter-actuator
  start_line: 37
  end_line: 40
  line_status: exact
  observation: Dependency org.springframework.boot:spring-boot-starter-actuator; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-actuator</artifactId>
            </dependency>
  confidence: high
- id: EV-A-007
  file: source/pom.xml
  symbol: spring-core
  start_line: 41
  end_line: 44
  line_status: exact
  observation: Dependency org.springframework:spring-core; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>org.springframework</groupId>
                <artifactId>spring-core</artifactId>
            </dependency>
  confidence: high
- id: EV-A-008
  file: source/pom.xml
  symbol: micrometer-tracing
  start_line: 45
  end_line: 48
  line_status: exact
  observation: Dependency io.micrometer:micrometer-tracing; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>io.micrometer</groupId>
                <artifactId>micrometer-tracing</artifactId>
            </dependency>
  confidence: high
- id: EV-A-009
  file: source/pom.xml
  symbol: micrometer-registry-prometheus
  start_line: 49
  end_line: 53
  line_status: exact
  observation: Dependency io.micrometer:micrometer-registry-prometheus; version BOM-managed (no <version>); scope runtime.
  excerpt: |2
            <dependency>
                <groupId>io.micrometer</groupId>
                <artifactId>micrometer-registry-prometheus</artifactId>
                <scope>runtime</scope>
            </dependency>
  confidence: high
- id: EV-A-010
  file: source/pom.xml
  symbol: micrometer-tracing-bridge-otel
  start_line: 54
  end_line: 57
  line_status: exact
  observation: Dependency io.micrometer:micrometer-tracing-bridge-otel; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>io.micrometer</groupId>
                <artifactId>micrometer-tracing-bridge-otel</artifactId>
            </dependency>
  confidence: high
- id: EV-A-011
  file: source/pom.xml
  symbol: spring-boot-starter-webflux
  start_line: 58
  end_line: 61
  line_status: exact
  observation: Dependency org.springframework.boot:spring-boot-starter-webflux; version BOM-managed (no <version>); scope compile (default). Brings spring-webflux transitively; literal artifactId spring-webflux does not appear in pom.xml.
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-webflux</artifactId>
            </dependency>
  confidence: high
- id: EV-A-012
  file: source/pom.xml
  symbol: springdoc-openapi-starter-webflux-ui
  start_line: 62
  end_line: 66
  line_status: exact
  observation: Dependency org.springdoc:springdoc-openapi-starter-webflux-ui; version 2.8.9; scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>org.springdoc</groupId>
                <artifactId>springdoc-openapi-starter-webflux-ui</artifactId>
                <version>2.8.9</version>
            </dependency>
  confidence: high
- id: EV-A-013
  file: source/pom.xml
  symbol: lombok
  start_line: 67
  end_line: 71
  line_status: exact
  observation: Dependency org.projectlombok:lombok; version BOM-managed (no <version>); scope compile (default). optional=true.
  excerpt: |2
            <dependency>
                <groupId>org.projectlombok</groupId>
                <artifactId>lombok</artifactId>
                <optional>true</optional>
            </dependency>
  confidence: high
- id: EV-A-014
  file: source/pom.xml
  symbol: spring-boot-starter-test
  start_line: 72
  end_line: 76
  line_status: exact
  observation: Dependency org.springframework.boot:spring-boot-starter-test; version BOM-managed (no <version>); scope test.
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-test</artifactId>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-A-015
  file: source/pom.xml
  symbol: spring-boot-starter-cache
  start_line: 77
  end_line: 80
  line_status: exact
  observation: Dependency org.springframework.boot:spring-boot-starter-cache; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-cache</artifactId>
            </dependency>
  confidence: high
- id: EV-A-016
  file: source/pom.xml
  symbol: caffeine
  start_line: 81
  end_line: 84
  line_status: exact
  observation: Dependency com.github.ben-manes.caffeine:caffeine; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>com.github.ben-manes.caffeine</groupId>
                <artifactId>caffeine</artifactId>
            </dependency>
  confidence: high
- id: EV-A-017
  file: source/pom.xml
  symbol: reactor-test
  start_line: 85
  end_line: 89
  line_status: exact
  observation: Dependency io.projectreactor:reactor-test; version BOM-managed (no <version>); scope test. Literal substring 'react' (registry react-ui inventory_dependencies token) occurs on these lines only as part of 'reactor'; not a React dependency.
  excerpt: |2
            <dependency>
                <groupId>io.projectreactor</groupId>
                <artifactId>reactor-test</artifactId>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-A-018
  file: source/pom.xml
  symbol: r2dbc-pool
  start_line: 90
  end_line: 94
  line_status: exact
  observation: Dependency io.r2dbc:r2dbc-pool; version 1.0.0.RELEASE; scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>io.r2dbc</groupId>
                <artifactId>r2dbc-pool</artifactId>
                <version>1.0.0.RELEASE</version>
            </dependency>
  confidence: high
- id: EV-A-019
  file: source/pom.xml
  symbol: r2dbc-mssql
  start_line: 95
  end_line: 100
  line_status: exact
  observation: Dependency io.r2dbc:r2dbc-mssql; version 1.0.0.RELEASE; scope runtime. Registry azure-sql inventory_dependencies token r2dbc-mssql matches this artifactId exactly.
  excerpt: |2
            <dependency>
                <groupId>io.r2dbc</groupId>
                <artifactId>r2dbc-mssql</artifactId>
                <version>1.0.0.RELEASE</version>
                <scope>runtime</scope>
            </dependency>
  confidence: high
- id: EV-A-020
  file: source/pom.xml
  symbol: spring-data-r2dbc
  start_line: 101
  end_line: 104
  line_status: exact
  observation: Dependency org.springframework.data:spring-data-r2dbc; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>org.springframework.data</groupId>
                <artifactId>spring-data-r2dbc</artifactId>
            </dependency>
  confidence: high
- id: EV-A-021
  file: source/pom.xml
  symbol: commons-lang3
  start_line: 105
  end_line: 108
  line_status: exact
  observation: Dependency org.apache.commons:commons-lang3; version BOM-managed (no <version>); scope compile (default).
  excerpt: |2
            <dependency>
                <groupId>org.apache.commons</groupId>
                <artifactId>commons-lang3</artifactId>
            </dependency>
  confidence: high
- id: EV-A-022
  file: source/pom.xml
  symbol: junit
  start_line: 109
  end_line: 113
  line_status: exact
  observation: Dependency junit:junit; version BOM-managed (no <version>); scope test. JUnit 4 artifact declared alongside spring-boot-starter-test.
  excerpt: |2
            <dependency>
                <groupId>junit</groupId>
                <artifactId>junit</artifactId>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-A-023
  file: source/pom.xml
  symbol: mockito-inline
  start_line: 114
  end_line: 119
  line_status: exact
  observation: Dependency org.mockito:mockito-inline; version 5.2.0; scope test.
  excerpt: |2
            <dependency>
                <groupId>org.mockito</groupId>
                <artifactId>mockito-inline</artifactId>
                <version>5.2.0</version>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-A-024
  file: source/pom.xml
  symbol: validation-api
  start_line: 120
  end_line: 124
  line_status: exact
  observation: Dependency javax.validation:validation-api; version 2.0.1.Final; scope compile (default). Legacy javax.validation API declared with explicit version alongside the Boot jakarta validation starter.
  excerpt: |2
            <dependency>
                <groupId>javax.validation</groupId>
                <artifactId>validation-api</artifactId>
                <version>2.0.1.Final</version>
            </dependency>
  confidence: high
- id: EV-A-025
  file: source/pom.xml
  symbol: spring-cloud-starter-config
  start_line: 125
  end_line: 129
  line_status: exact
  observation: Dependency org.springframework.cloud:spring-cloud-starter-config; version 4.1.1; scope compile (default). Explicit 4.1.1 version pin overrides the version managed by the imported spring-cloud-dependencies BOM ${spring-cloud.version}=2025.0.1 (BOM-managed version not verified locally; BOM 2025.0.1 pom not cached).
  excerpt: |2
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-starter-config</artifactId>
                <version>4.1.1</version>
            </dependency>
  confidence: high
- id: EV-A-026
  file: source/pom.xml
  symbol: spring-cloud-starter-bootstrap
  start_line: 130
  end_line: 134
  line_status: exact
  observation: Dependency org.springframework.cloud:spring-cloud-starter-bootstrap; version 4.1.1; scope compile (default). Explicit 4.1.1 version pin overrides the version managed by the imported spring-cloud-dependencies BOM ${spring-cloud.version}=2025.0.1 (BOM-managed version not verified locally; BOM 2025.0.1 pom not cached).
  excerpt: |2
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-starter-bootstrap</artifactId>
                <version>4.1.1</version>
            </dependency>
  confidence: high
- id: EV-A-027
  file: source/pom.xml
  symbol: spring-cloud-dependencies
  start_line: 137
  end_line: 161
  line_status: exact
  observation: 'dependencyManagement imports BOMs: org.springframework.cloud:spring-cloud-dependencies ${spring-cloud.version} (2025.0.1), com.azure.spring:spring-cloud-azure-dependencies 5.22.0, io.micrometer:micrometer-tracing-bom 1.5.2. No Azure SDK artifact is declared under <dependencies>.'
  excerpt: |2
        <dependencyManagement>
            <dependencies>
                <dependency>
                    <groupId>org.springframework.cloud</groupId>
                    <artifactId>spring-cloud-dependencies</artifactId>
                    <version>${spring-cloud.version}</version>
                    <type>pom</type>
                    <scope>import</scope>
                </dependency>
                <dependency>
                    <groupId>com.azure.spring</groupId>
                    <artifactId>spring-cloud-azure-dependencies</artifactId>
                    <version>5.22.0</version>
                    <type>pom</type>
                    <scope>import</scope>
                </dependency>
                <dependency>
                    <groupId>io.micrometer</groupId>
                    <artifactId>micrometer-tracing-bom</artifactId>
                    <version>1.5.2</version>
                    <type>pom</type>
                    <scope>import</scope>
                </dependency>
            </dependencies>
        </dependencyManagement>
  confidence: high
- id: EV-A-028
  file: source/pom.xml
  symbol: maven-jar-plugin
  start_line: 223
  end_line: 233
  line_status: exact
  observation: maven-jar-plugin 3.3.0 sets manifest mainClass com.safeway.ocrr.RefundQualificationApplication.
  excerpt: |2
                    <groupId>org.apache.maven.plugins</groupId>
                    <artifactId>maven-jar-plugin</artifactId>
                    <version>3.3.0</version>
                    <configuration>
                        <archive>
                            <manifest>
                                <mainClass>com.safeway.ocrr.RefundQualificationApplication</mainClass>
                            </manifest>
                        </archive>
                    </configuration>
                </plugin>
  confidence: high
- id: EV-A-029
  file: source/pom.xml
  symbol: spring-boot-maven-plugin
  start_line: 234
  end_line: 238
  line_status: exact
  observation: spring-boot-maven-plugin declared with explicit version 3.3.0 while the parent Boot version is 3.5.3; no executions/configuration element is declared.
  excerpt: |2
                <plugin>
                    <groupId>org.springframework.boot</groupId>
                    <artifactId>spring-boot-maven-plugin</artifactId>
                    <version>3.3.0</version>
                </plugin>
  confidence: high
- id: EV-A-030
  file: source/pom.xml
  symbol: jacoco-check
  start_line: 194
  end_line: 217
  line_status: exact
  observation: jacoco-maven-plugin 0.8.8 check execution declares LINE and BRANCH COVEREDRATIO minimum 0.0.
  excerpt: |2
                            <id>jacoco-check</id>
                            <goals>
                                <goal>check</goal>
                            </goals>
                            <configuration>
                                <rules>
                                    <rule>
                                        <element>PACKAGE</element>
                                        <limits>
                                            <limit>
                                                <counter>LINE</counter>
                                                <value>COVEREDRATIO</value>
                                                <minimum>0.0</minimum>
                                            </limit>
                                            <limit>
                                                <counter>BRANCH</counter>
                                                <value>COVEREDRATIO</value>
                                                <minimum>0.0</minimum>
                                            </limit>
                                        </limits>
                                    </rule>
                                </rules>
                            </configuration>
                        </execution>
  confidence: high
- id: EV-A-031
  file: source/src/main/resources/application.yml
  symbol: 'spring:'
  start_line: 1
  end_line: 3
  line_status: exact
  observation: application.yml spring.application.name = ocrr-refund-qualification (default profile; applies to all profiles).
  excerpt: |
    spring:
      application:
        name: ocrr-refund-qualification
  confidence: high
- id: EV-A-032
  file: source/src/main/resources/application.yml
  symbol: compression
  start_line: 4
  end_line: 8
  line_status: exact
  observation: application.yml server.compression.enabled=true, server.compression.min-response-size=1024, server.port=7878.
  excerpt: |
    server:
      compression:
        enabled: true
        min-response-size: 1024
      port: 7878
  confidence: high
- id: EV-A-033
  file: source/src/main/resources/application.yml
  symbol: 'refund-qualification:'
  start_line: 11
  end_line: 23
  line_status: exact
  observation: 'Custom refund-qualification.* keys bound by QualificationProperties (@ConfigurationProperties prefix refund-qualification): sla-days 2, cohort-mapping (Standard/Moderate/Restricted), log-sampling-enabled false, log-sample-rate 0.1, polciy-approved-reason-codes map (key spelled ''polciy'' in both YAML and Java field).'
  excerpt: |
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
  confidence: high
- id: EV-A-034
  file: source/src/main/resources/application.yml
  symbol: 'poolInitialSize: 1'
  start_line: 25
  end_line: 27
  line_status: exact
  observation: Top-level custom keys poolInitialSize=1, poolMaxSize=10, maxIdleTime=20 (read by R2dbcConfig @Value; maxIdleTime interpreted as minutes in code). Keys maxAcquireTimeSeconds, maxCreateConnectionTimeSeconds, maxLifeTimeMinutes are NOT present in any repository config file (code defaults apply unless server-delivered).
  excerpt: |
    poolInitialSize: 1
    poolMaxSize: 10
    maxIdleTime: 20
  confidence: high
- id: EV-A-035
  file: source/src/main/resources/bootstrap.yml
  symbol: 'name: ocrr-refund-qualification'
  start_line: 1
  end_line: 7
  line_status: exact
  observation: 'bootstrap.yml: spring.application.name=ocrr-refund-qualification; spring.cloud.config.enabled=true; spring.cloud.config.uri=${CONFIG_SERVER_ENDPOINT:<default dev westus config-server URL>}. No spring.cloud.config.name/profile/label/fail-fast/retry/allow-override keys present.'
  excerpt: |
    spring:
      application:
        name: ocrr-refund-qualification
      cloud:
        config:
          enabled: true
          uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}
  confidence: high
- id: EV-A-036
  file: source/src/main/resources/bootstrap.yml
  symbol: 'webflux:'
  start_line: 8
  end_line: 9
  line_status: exact
  observation: bootstrap.yml spring.webflux.base-path=${APP_CONTEXT_PATH:/} (env-overridable; default '/').
  excerpt: |2
      webflux:
        base-path: ${APP_CONTEXT_PATH:/}
  confidence: high
- id: EV-A-037
  file: source/src/main/resources/bootstrap.yml
  symbol: 'server:'
  start_line: 10
  end_line: 11
  line_status: exact
  observation: bootstrap.yml server.port=${SERVER_PORT:8080}. application.yml also sets server.port=7878 (two repository values for the same key; effective value depends on Spring Cloud bootstrap/application property-source ordering and on whether SERVER_PORT or a Config Server value is supplied; not resolved here).
  excerpt: |
    server:
      port: ${SERVER_PORT:8080}
  confidence: high
- id: EV-A-038
  file: source/src/main/resources/application-local.yml
  symbol: 'name: ocrr-refund-qualification'
  start_line: 1
  end_line: 3
  line_status: exact
  observation: application-local.yml (profile 'local' only) repeats spring.application.name=ocrr-refund-qualification.
  excerpt: |
    spring:
      application:
        name: ocrr-refund-qualification
  confidence: high
- id: EV-A-039
  file: source/src/main/resources/application-local.yml
  symbol: 'db:'
  start_line: 5
  end_line: 8
  line_status: exact
  observation: application-local.yml (applies only when profile 'local' is active) defines db.url with scheme r2dbc:sqlserver, dev host ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433, database ocrr-omni-dev-westus-sqldb-01, flags encrypt=true, trustServerCertificate=true, hostNameInCertificate=*.database.windows.net; db.username and db.password are literal values committed in the file (REDACTED here). No other repository config file defines any db.* key.
  excerpt: |
    db:
     url: 'r2dbc:sqlserver://ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433/ocrr-omni-dev-westus-sqldb-01?encrypt=true&trustServerCertificate=true&hostNameInCertificate=*.database.windows.net'
     username: <redacted>
     password: <redacted>
  confidence: high
- id: EV-A-040
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: R2dbcConfig
  start_line: 25
  end_line: 30
  line_status: exact
  observation: R2dbcConfig (@Configuration) extends AbstractR2dbcConfiguration and autowires DbProperties.
  excerpt: |
    @Configuration
    @Slf4j
    public class R2dbcConfig extends AbstractR2dbcConfiguration {

        @Autowired
        protected DbProperties dbProperties;
  confidence: high
- id: EV-A-041
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: poolInitialSize
  start_line: 32
  end_line: 48
  line_status: exact
  observation: '@Value injections: ${poolInitialSize}, ${poolMaxSize}, ${maxIdleTime} have NO default (startup requires the keys; supplied by application.yml); ${maxAcquireTimeSeconds:5}, ${maxCreateConnectionTimeSeconds:10}, ${maxLifeTimeMinutes:30} have code defaults and no repository config value.'
  excerpt: |2
        @Value("${poolInitialSize}")
        private int poolInitialSize;

        @Value("${poolMaxSize}")
        private int poolMaxSize;

        @Value("${maxIdleTime}")
        private int maxIdleTime;

        @Value("${maxAcquireTimeSeconds:5}")
        private int maxAcquireTimeSeconds;

        @Value("${maxCreateConnectionTimeSeconds:10}")
        private int maxCreateConnectionTimeSeconds;

        @Value("${maxLifeTimeMinutes:30}")
        private int maxLifeTimeMinutes;
  confidence: high
- id: EV-A-042
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: connectionFactory
  start_line: 50
  end_line: 59
  line_status: exact
  observation: connectionFactory bean parses db.url via ConnectionFactoryOptions.parse and adds USER/PASSWORD from db.username/db.password plus tcpKeepAlive=true and sendStringParametersAsUnicode=false; driver resolved via ConnectionFactories.get (SPI).
  excerpt: |2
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
  confidence: high
- id: EV-A-043
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: ConnectionPoolConfiguration
  start_line: 71
  end_line: 80
  line_status: exact
  observation: 'r2dbc-pool ConnectionPool built from the custom keys: initialSize, maxSize, maxIdleTime (minutes), maxLifeTime (minutes), maxAcquireTime (seconds), maxCreateConnectionTime (seconds), acquireRetry(2).'
  excerpt: |2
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
  confidence: high
- id: EV-A-044
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: r2dbcHealthIndicator
  start_line: 83
  end_line: 99
  line_status: exact
  observation: Custom HealthIndicator bean r2dbcHealthIndicator executes SELECT 1 through connectionFactory.create() and calls .block() with no explicit timeout; returns UP/DOWN with detail key from constants. (Recorded for the health/probe inventory topic; no classification here.)
  excerpt: |2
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
  confidence: high
- id: EV-A-045
  file: source/src/main/java/com/safeway/ocrr/properties/DbProperties.java
  symbol: '@ConfigurationProperties("db")'
  start_line: 7
  end_line: 16
  line_status: exact
  observation: DbProperties binds prefix db (fields username, password, host, dbname, driver, url) as a @Configuration bean; only getUrl/getUsername/getPassword are referenced in src/main (R2dbcConfig lines 52-55); host/dbname/driver have no reader.
  excerpt: |
    @ConfigurationProperties("db")
    @Data
    @Configuration
    public class DbProperties {
        private String username;
        private String password;
        private String host;
        private String dbname;
        private String driver;
        private String url;
  confidence: high
- id: EV-A-046
  file: source/src/main/java/com/safeway/ocrr/properties/QualificationProperties.java
  symbol: '@RefreshScope'
  start_line: 11
  end_line: 20
  line_status: exact
  observation: QualificationProperties is @Configuration + @RefreshScope + @ConfigurationProperties(prefix refund-qualification) with fields slaDays, cohortMapping, logSamplingEnabled (default false), logSampleRate (default 0.1), polciyApprovedReasonCodes.
  excerpt: |
    @Configuration
    @RefreshScope
    @ConfigurationProperties(prefix = "refund-qualification")
    @Data
    public class QualificationProperties {
        private int slaDays;
        private Map<String, String> cohortMapping = new HashMap<>();
        private boolean logSamplingEnabled = false;
        private double logSampleRate = 0.1;
        private Map<String, String> polciyApprovedReasonCodes;
  confidence: high
- id: EV-A-047
  file: source/src/main/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCache.java
  symbol: '@RefreshScope'
  start_line: 15
  end_line: 29
  line_status: exact
  observation: PolicyApprovedReasonCodesCache is a @Component @RefreshScope bean copying refund-qualification.polciy-approved-reason-codes at @PostConstruct (Spring Cloud refresh-scope usage).
  excerpt: |
    @Slf4j
    @Component
    @RefreshScope
    public class PolicyApprovedReasonCodesCache {

        @Autowired
        private QualificationProperties properties;

        @Getter
        private Map<String, String> policyApprovedReasonCodes;

        @PostConstruct
        public void init() {
            this.policyApprovedReasonCodes = properties.getPolciyApprovedReasonCodes();
        }
  confidence: high
- id: EV-A-048
  file: source/src/main/java/com/safeway/ocrr/RefundQualificationApplication.java
  symbol: '@SpringBootApplication'
  start_line: 6
  end_line: 9
  line_status: exact
  observation: Main class com.safeway.ocrr.RefundQualificationApplication annotated only with @SpringBootApplication (no @EnableScheduling/@EnableAsync etc. on the main class); default SpringApplication.run.
  excerpt: |
    @SpringBootApplication
    public class RefundQualificationApplication {
        public static void main(String[] args) {
            SpringApplication.run(RefundQualificationApplication.class, args);
  confidence: high
- id: EV-A-049
  file: source/src/main/java/com/safeway/ocrr/config/CacheConfig.java
  symbol: com.safeway.ocrr.domain.ChannelConfig
  start_line: 5
  end_line: 6
  line_status: exact
  observation: Production code imports com.safeway.ocrr.domain.ChannelConfig/PolicyConfig; no com/safeway/ocrr/domain directory exists under source/src (19 import lines across main and test). Likewise com.safeway.ocrr.entity.ChannelConfigEntity and PolicyConfigEntity are imported but only CohortEntity.java exists in the repository. These types are presumed supplied by ocrr-common-core (unverified).
  excerpt: |
    import com.safeway.ocrr.domain.ChannelConfig;
    import com.safeway.ocrr.domain.PolicyConfig;
  confidence: medium
- id: EV-A-050
  file: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  symbol: reactor.util.retry.Retry
  start_line: 17
  end_line: 17
  line_status: exact
  observation: Retry in application code uses Reactor's reactor.util.retry.Retry (not spring-retry). spring-retry is not declared in pom.xml (search count 0); Spring Cloud Config client retry requires spring-retry + spring-boot-starter-aop on the classpath, neither declared directly (transitive presence unverified).
  excerpt: |
    import reactor.util.retry.Retry;
  confidence: high
- id: EV-A-051
  file: source/src/main/java/com/safeway/ocrr/config/AppConfig.java
  symbol: routerFunction
  start_line: 32
  end_line: 36
  line_status: exact
  observation: AppConfig routerFunction maps GET / to a temporary redirect to swagger-ui.html (WebFlux functional route).
  excerpt: |2
        @Bean
        RouterFunction<ServerResponse> routerFunction() {
            return route(GET("/"), req ->
                    ServerResponse.temporaryRedirect(URI.create("swagger-ui.html")).build());
        }
  confidence: high
- id: EV-B-001
  file: source/src/main/java/com/safeway/ocrr/RefundQualificationApplication.java
  symbol: '@SpringBootApplication'
  start_line: 6
  end_line: 11
  line_status: exact
  observation: Single Spring Boot entry point (SpringApplication.run). No custom startup runners, listeners, or shutdown hooks in the main class.
  excerpt: |
    @SpringBootApplication
    public class RefundQualificationApplication {
        public static void main(String[] args) {
            SpringApplication.run(RefundQualificationApplication.class, args);
        }
    }
  confidence: high
- id: EV-B-002
  file: source/pom.xml
  symbol: ocrr-common-core
  start_line: 28
  end_line: 32
  line_status: exact
  observation: Types imported by src/main (com.safeway.ocrr.domain.ChannelConfig, com.safeway.ocrr.domain.PolicyConfig, com.safeway.ocrr.entity.ChannelConfigEntity, com.safeway.ocrr.entity.PolicyConfigEntity) have no source file in the repository. The only non-framework com.safeway.ocrr dependency is ocrr-common-core rc-1.1-20261012-12. The artifact is not in the local Maven cache, so its contents (entity table mapping, builders) are unverified.
  excerpt: |2
            <dependency>
                <groupId>com.safeway.ocrr</groupId>
                <artifactId>ocrr-common-core</artifactId>
                <version>rc-1.1-20261012-12</version>
            </dependency>
  confidence: medium
- id: EV-B-003
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: AbstractR2dbcConfiguration
  start_line: 25
  end_line: 48
  line_status: exact
  observation: 'R2dbcConfig extends AbstractR2dbcConfiguration. Pool settings come from @Value: poolInitialSize, poolMaxSize, maxIdleTime (no default; startup fails if absent), maxAcquireTimeSeconds (default 5), maxCreateConnectionTimeSeconds (default 10), maxLifeTimeMinutes (default 30).'
  excerpt: |
    @Configuration
    @Slf4j
    public class R2dbcConfig extends AbstractR2dbcConfiguration {

        @Autowired
        protected DbProperties dbProperties;

        @Value("${poolInitialSize}")
        private int poolInitialSize;

        @Value("${poolMaxSize}")
        private int poolMaxSize;

        @Value("${maxIdleTime}")
        private int maxIdleTime;

        @Value("${maxAcquireTimeSeconds:5}")
        private int maxAcquireTimeSeconds;

        @Value("${maxCreateConnectionTimeSeconds:10}")
        private int maxCreateConnectionTimeSeconds;

        @Value("${maxLifeTimeMinutes:30}")
        private int maxLifeTimeMinutes;
  confidence: high
- id: EV-B-004
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: ConnectionPoolConfiguration
  start_line: 50
  end_line: 81
  line_status: exact
  observation: 'connectionFactory bean: ConnectionFactoryOptions.parse(db.url) mutated with USER and PASSWORD from DbProperties, tcpKeepAlive=true, sendStringParametersAsUnicode=false; ConnectionFactories.get(options) is wrapped in an r2dbc-pool ConnectionPool with initialSize, maxSize, maxIdleTime (minutes), maxLifeTime (minutes), maxAcquireTime (seconds), maxCreateConnectionTime (seconds) and acquireRetry(2). The code sets no connectTimeout, lockWaitTimeout, statement or query timeout, validationQuery, maxValidationTime, backgroundEvictionInterval, preferCursoredExecution or applicationIntent option. Any such option could only come from the externally supplied db.url. The bean''s declared return type is ConnectionFactory and the code sets no explicit destroyMethod.'
  excerpt: |2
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
  confidence: high
- id: EV-B-005
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: r2dbcHealthIndicator
  start_line: 83
  end_line: 99
  line_status: exact
  observation: Custom imperative HealthIndicator bean named r2dbcHealthIndicator. It acquires a connection from the ConnectionFactory bean (the pool), runs SELECT 1, closes the connection, and calls block() with no timeout argument. Any exception returns Health.down(e) with detail r2dbc=Validation query failed. No ReactiveHealthIndicator exists in the code.
  excerpt: |2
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
  confidence: high
- id: EV-B-006
  file: source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java
  symbol: TIMEOUT_SECONDS
  start_line: 3
  end_line: 6
  line_status: exact
  observation: 'Resilience constants: TIMEOUT_SECONDS=5, MAX_RETRY_ATTEMPTS=3, RETRY_BACKOFF_SECONDS=2 (hard-coded, not externalized).'
  excerpt: |
    public class QualificationConstants {
        public static final int TIMEOUT_SECONDS = 5;
        public static final int MAX_RETRY_ATTEMPTS = 3;
        public static final int RETRY_BACKOFF_SECONDS = 2;
  confidence: high
- id: EV-B-007
  file: source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java
  symbol: COHORT_TABLE
  start_line: 19
  end_line: 22
  line_status: exact
  observation: 'Data mapping constants: schema dbo; tables household_profile_summary (cohort), channel_config and policy_config.'
  excerpt: |2
        public static final String DB_SCHEMA = "dbo";
        public static final String COHORT_TABLE = "household_profile_summary";
        public static final String CHANNEL_CONFIG_TABLE = "channel_config";
        public static final String POLICY_CONFIG_TABLE = "policy_config";
  confidence: high
- id: EV-B-008
  file: source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java
  symbol: ALL_POLICY
  start_line: 27
  end_line: 28
  line_status: exact
  observation: 'Cache key constants: ALL_POLICY (policy cache key) and ALL_CHANNEL (keyword that evicts every channel cache key).'
  excerpt: |2
        public static final String ALL_POLICY = "ALL_POLICY";
        public static final String ALL_CHANNEL = "ALL_CHANNEL";
  confidence: high
- id: EV-B-009
  file: source/src/main/java/com/safeway/ocrr/config/CacheConfig.java
  symbol: maximumSize
  start_line: 13
  end_line: 30
  line_status: exact
  observation: '@EnableCaching plus two programmatic Caffeine Cache beans (policyConfigCache, channelConfigCache), each built with maximumSize(10) only. No expireAfterWrite, expireAfterAccess, refreshAfterWrite or recordStats appear anywhere in src/main (count 0). No CacheManager and no @Cacheable/@CacheEvict/@CachePut (count 0).'
  excerpt: |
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
  confidence: high
- id: EV-B-010
  file: source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java
  symbol: loadChannelConfigs
  start_line: 15
  end_line: 39
  line_status: exact
  observation: '@PostConstruct startup warm-up calls getAllActiveChannelConfiguration(), groups by ChannelConfig::getChannel (the raw channel value), and puts each group into channelConfigCache. The pipeline ends in subscribe() (fire-and-forget), so bean initialization does not wait for the DB. On error, doOnError only logs and the cache stays empty. This path has no retry or timeout.'
  excerpt: |
    @Component
    @Slf4j
    public class ChannelCache {
        @Autowired
        Cache<String, List<ChannelConfig>> channelConfigCache;

        @Autowired
        private ChannelConfigService channelConfigService;

        @PostConstruct
        public void loadChannelConfigs() {
            channelConfigService.getAllActiveChannelConfiguration()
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
  confidence: high
- id: EV-B-011
  file: source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java
  symbol: loadAllPolicies
  start_line: 15
  end_line: 36
  line_status: exact
  observation: '@PostConstruct startup warm-up subscribes (fire-and-forget) to policyConfigService.getAllPolicy(), which already includes cache-aside, retryWhen and error mapping, then puts the list under ALL_POLICY. Errors are only logged and startup does not block.'
  excerpt: |
    @Component
    @Slf4j
    public class PolicyCache {
        @Autowired
        Cache<String, List<PolicyConfig>> policyConfigCache;

        @Autowired
        private PolicyConfigService policyConfigService;

        @PostConstruct
        public void loadAllPolicies() {
            policyConfigService.getAllPolicy()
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
  confidence: high
- id: EV-B-012
  file: source/src/main/java/com/safeway/ocrr/config/AppConfig.java
  symbol: routerFunction
  start_line: 32
  end_line: 36
  line_status: exact
  observation: Functional route GET / returns a temporary redirect to swagger-ui.html.
  excerpt: |2
        @Bean
        RouterFunction<ServerResponse> routerFunction() {
            return route(GET("/"), req ->
                    ServerResponse.temporaryRedirect(URI.create("swagger-ui.html")).build());
        }
  confidence: high
- id: EV-B-013
  file: source/src/main/java/com/safeway/ocrr/controller/CacheController.java
  symbol: evictChannelCache
  start_line: 19
  end_line: 41
  line_status: exact
  observation: 'DELETE /cache/clear/channel-config/{cacheName}: when cacheName equals ALL_CHANNEL (case-insensitive) it invalidates every channel cache key; otherwise it invalidates the single key. Returns 200 with text. Mutates in-process cache state only (no DB write). No security annotation appears on the controller.'
  excerpt: |
    @RestController
    @Slf4j
    public class CacheController {

        @Autowired
        private Cache<String, List<ChannelConfig>> channelConfigCache;

        @Autowired
        private Cache<String, List<PolicyConfig>> policyConfigCache;

        @DeleteMapping("/cache/clear/channel-config/{cacheName}")
        public ResponseEntity<String> evictChannelCache(@PathVariable String cacheName) {
            if (equalsIgnoreCase(cacheName, ALL_CHANNEL)) {
                channelConfigCache.asMap().keySet().forEach(key -> {
                    channelConfigCache.invalidate(key);
                    log.info("Channel config cache evicted for key: {}", key);
                });
                String response = "All channel config cache entries evicted";
                log.info(response);
                return ResponseEntity.ok(response);
            }
            return evictCache(channelConfigCache, cacheName);
        }
  confidence: high
- id: EV-B-014
  file: source/src/main/java/com/safeway/ocrr/controller/CacheController.java
  symbol: evictCache
  start_line: 43
  end_line: 63
  line_status: exact
  observation: DELETE /cache/clear/policy-config/{cacheName} invalidates one policy cache key. GET /cache/show/channel-config and GET /cache/show/policy-config return the full cache maps. evictCache always returns 200 '<name> cache eviction requested', even when the key is absent. No refresh or reload endpoint exists; after eviction the next request reloads lazily from the DB. Eviction affects only the instance that receives the request.
  excerpt: |2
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
  confidence: high
- id: EV-B-015
  file: source/src/main/java/com/safeway/ocrr/controller/ChannelConfigController.java
  symbol: getChannelConfig
  start_line: 11
  end_line: 20
  line_status: exact
  observation: GET /channel-config/{channel} returns Flux<ChannelConfig> via ChannelConfigService.getChannelConfigurationByChannel. Read-only.
  excerpt: |
    @RestController
    public class ChannelConfigController {

        @Autowired
        ChannelConfigService service;

        @GetMapping("/channel-config/{channel}")
        public Flux<ChannelConfig> getChannelConfig(@PathVariable("channel") String channel) {
            return service.getChannelConfigurationByChannel(channel);
        }
  confidence: high
- id: EV-B-016
  file: source/src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java
  symbol: '@RequestHeader'
  start_line: 12
  end_line: 23
  line_status: exact
  observation: GET /cohort/{uuid} requires headers requestId and source (@RequestHeader is required by default) and returns Mono<CustomerCohortResponse>. Read-only.
  excerpt: |
    @RestController
    public class CustomerCohortController {

        @Autowired
        CustomerCohortService customerCohortService;

        @GetMapping("/cohort/{uuid}")
        public Mono<CustomerCohortResponse> getCustomerCohort(@RequestHeader String requestId,
                                                              @RequestHeader String source,
                                                              @PathVariable("uuid") String uuid) {
            return customerCohortService.getCustomerCohort(requestId, source, uuid);
        }
  confidence: high
- id: EV-B-017
  file: source/src/main/java/com/safeway/ocrr/controller/PolicyConfigController.java
  symbol: getPolicyGroupt
  start_line: 10
  end_line: 19
  line_status: exact
  observation: GET /policy-config/all returns Flux<PolicyConfig> via PolicyConfigService.getAllPolicy (cache-aside). Read-only.
  excerpt: |
    @RestController
    public class PolicyConfigController {

        @Autowired
        PolicyConfigService service;

        @GetMapping("/policy-config/all")
        public Flux<PolicyConfig> getPolicyGroupt() {
            return service.getAllPolicy();
        }
  confidence: high
- id: EV-B-018
  file: source/src/main/java/com/safeway/ocrr/controller/RefundQualificationController.java
  symbol: checkRefundEligibility
  start_line: 13
  end_line: 22
  line_status: exact
  observation: POST /refund/eligibility takes @RequestBody @Valid RefundQualificationRequest and returns Mono<RefundQualificationResponse>. It computes a decision only; src/main contains no write calls (save/insert/update/delete counts 0).
  excerpt: |
    @RestController
    public class RefundQualificationController {

        @Autowired
        RefundQualificationService refundQualificationService;

        @PostMapping("/refund/eligibility")
        public Mono<RefundQualificationResponse> checkRefundEligibility(@RequestBody @Valid RefundQualificationRequest refundQualificationRequest) {
            return refundQualificationService.getRefundQualification(refundQualificationRequest);
        }
  confidence: high
- id: EV-B-019
  file: source/src/main/java/com/safeway/ocrr/entity/CohortEntity.java
  symbol: '@Table'
  start_line: 14
  end_line: 44
  line_status: exact
  observation: 'Spring Data R2DBC entity mapped to dbo.household_profile_summary; @Id is household_id (Long). Read columns: customer_uuid, policy_group, loyalty_tier, risk_tier, total_spend_2yr, refund_rate_2yr, request_rate_2yr, dw_last_update_ts.'
  excerpt: |
    @Data
    @Table(name = COHORT_TABLE, schema = DB_SCHEMA)
    public class CohortEntity {
        @Id
        @Column("household_id")
        private Long householdId;

        @Column("customer_uuid")
        private String customerUuid;

        @Column("policy_group")
        private String policyGroup;

        @Column("loyalty_tier")
        private String loyaltyTier;

        @Column("risk_tier")
        private String riskTier;

        @Column("total_spend_2yr")
        private BigDecimal totalSpend2yr;

        @Column("refund_rate_2yr")
        private BigDecimal refundRate2yr;

        @Column("request_rate_2yr")
        private BigDecimal requestRate2yr;

        @Column("dw_last_update_ts")
        private LocalDateTime dwLastUpdateTs;
    }
  confidence: high
- id: EV-B-020
  file: source/src/main/java/com/safeway/ocrr/repository/CohortRepository.java
  symbol: findByCustomerUuid
  start_line: 8
  end_line: 11
  line_status: exact
  observation: ReactiveCrudRepository<CohortEntity, String> with derived query findByCustomerUuid returning Mono. The declared ID type is String while CohortEntity @Id is Long.
  excerpt: |
    @Repository
    public interface CohortRepository extends ReactiveCrudRepository<CohortEntity, String> {
        Mono<CohortEntity> findByCustomerUuid(String customerUuid);
    }
  confidence: high
- id: EV-B-021
  file: source/src/main/java/com/safeway/ocrr/repository/ChannelConfigRepository.java
  symbol: findByChannelAndIsActiveTrueOrderByRuleOrderAsc
  start_line: 8
  end_line: 15
  line_status: exact
  observation: ReactiveCrudRepository<ChannelConfigEntity, String> with derived read queries only (all active ordered by ruleOrder; by channel and active). No @Query or @Modifying anywhere in src/main (count 0).
  excerpt: |
    @Repository
    public interface ChannelConfigRepository extends ReactiveCrudRepository<ChannelConfigEntity, String> {

        // Find all active, sorted by ruleOrder ascending
        Flux<ChannelConfigEntity> findByIsActiveTrueOrderByRuleOrderAsc();

        // Find by channel, only active, sorted by ruleOrder ascending
        Flux<ChannelConfigEntity> findByChannelAndIsActiveTrueOrderByRuleOrderAsc(String channel);
  confidence: high
- id: EV-B-022
  file: source/src/main/java/com/safeway/ocrr/repository/PolicyConfigRepository.java
  symbol: findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc
  start_line: 8
  end_line: 12
  line_status: exact
  observation: ReactiveCrudRepository<PolicyConfigEntity, String> with one derived read query (active, ordered by policyGroup and ruleOrder).
  excerpt: |
    @Repository
    public interface PolicyConfigRepository extends ReactiveCrudRepository<PolicyConfigEntity, String> {

        Flux<PolicyConfigEntity> findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc();
    }
  confidence: high
- id: EV-B-023
  file: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
  symbol: retryWhen
  start_line: 30
  end_line: 47
  line_status: exact
  observation: Channel config cache-aside. A cached non-empty list is returned with no DB call. Otherwise the DB supplier runs, collectList puts the result in the cache only when non-empty, an empty result raises NoChannelConfigException, retryWhen(getDefaultRetry()) retries, and onErrorMap wraps any terminal error in NoChannelConfigException (cause kept). No timeout() on this path. Entries never expire, so a cached key keeps being served without DB access. A cache miss during a DB failure surfaces as an error.
  excerpt: |2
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
  confidence: high
- id: EV-B-024
  file: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
  symbol: normalizeChannel
  start_line: 49
  end_line: 57
  line_status: exact
  observation: getAllActiveChannelConfiguration (used only by the startup warm-up) is a bare repository call plus mapping, with no retry, timeout or error handling. getChannelConfigurationByChannel normalizes the channel (VPOS -> DTILL) and uses the cache-aside path keyed by the normalized channel.
  excerpt: |2
        public Flux<ChannelConfig> getAllActiveChannelConfiguration() {
            return channelConfigRepository.findByIsActiveTrueOrderByRuleOrderAsc().map(QualificationUtils::toChannelConfig);
        }

        public Flux<ChannelConfig> getChannelConfigurationByChannel(String channel) {
            String normalizedChannel = normalizeChannel(channel);
            return getChannelConfig(normalizedChannel, () ->
                    channelConfigRepository.findByChannelAndIsActiveTrueOrderByRuleOrderAsc(normalizedChannel).map(QualificationUtils::toChannelConfig));
        }
  confidence: high
- id: EV-B-025
  file: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
  symbol: onErrorResume
  start_line: 45
  end_line: 67
  line_status: exact
  observation: getCustomerCohort first checks that requestId, source and uuid are non-blank; otherwise it returns Mono.error(IllegalArgumentException) before the reactive chain. Then findByCustomerUuid -> map -> switchIfEmpty(default cohort) -> onErrorResume (ANY error -> default cohort response) -> doFinally logs the duration. No timeout() or retry on this call. A DB failure produces a successful default response (cohort Low, zero metrics).
  excerpt: |2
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
  confidence: high
- id: EV-B-026
  file: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
  symbol: getDwLastUpdateTs
  start_line: 69
  end_line: 76
  line_status: exact
  observation: toCohortResponse calls entity.getDwLastUpdateTs().toString() with no null check. A null column would throw inside map, and onErrorResume would turn it into the default response.
  excerpt: |2
        private CustomerCohortResponse toCohortResponse(String requestId, CohortEntity entity) {
            return CustomerCohortResponse.builder()
                    .requestId(requestId)
                    .updatedDate(entity.getDwLastUpdateTs().toString())
                    .customer(toCustomer(entity))
                    .metrics(toMetrics(entity))
                    .build();
        }
  confidence: high
- id: EV-B-027
  file: source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java
  symbol: defaultCohortResponse
  start_line: 102
  end_line: 117
  line_status: exact
  observation: 'Default cohort response: requestId echoed, updatedDate = now (UTC), cohort Low, metrics all BigDecimal.ZERO.'
  excerpt: |2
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
  confidence: high
- id: EV-B-028
  file: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
  symbol: getPoliciesWithCache
  start_line: 32
  end_line: 49
  line_status: exact
  observation: 'Policy cache-aside with the same shape as channel. Differences: onErrorResume replaces any terminal error with a new NoPolicyConfigException WITHOUT the original cause, and no timeout() is applied.'
  excerpt: |2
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
  confidence: high
- id: EV-B-029
  file: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
  symbol: toParsedSpelExpression
  start_line: 51
  end_line: 77
  line_status: exact
  observation: getAllPolicy uses cache key ALL_POLICY. toPolicyConfig parses rule_expression with toParsedSpelExpression at load time. A parse failure throws InvalidRuleExpresionException inside map, and getPoliciesWithCache converts it to NoPolicyConfigException.
  excerpt: |2
        public Flux<PolicyConfig> getAllPolicy() {
            return getPoliciesWithCache(ALL_POLICY, () -> repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc().map(this::toPolicyConfig), "ALL");
        }

        private PolicyConfig toPolicyConfig(PolicyConfigEntity entity) {
            return PolicyConfig.builder()
                    .id(entity.getId())
                    .policyGroup(entity.getPolicyGroup())
                    .ruleType(entity.getRuleType())
                    .refundPct(entity.getRefundPct())
                    .refundAmt(entity.getRefundAmt())
                    .refundItems(entity.getRefundItems())
                    .lastUpdatedTs(entity.getLastUpdatedTs())
                    .lastUpdatedUser(entity.getLastUpdatedUser())
                    .ruleExpression(entity.getRuleExpression())
                    .largeOrderThreshold(entity.getLargeOrderThreshold())
                    .largeOrderAmountThreshold(entity.getLargeOrderAmountThreshold())
                    .isActive(entity.getIsActive())
                    .ruleOrder(entity.getRuleOrder())
                    .reason(entity.getReason())
                    .ruleName(entity.getRuleName())
                    .parsedRuleExpression(
                            toParsedSpelExpression(entity.getRuleExpression(),
                                    "policy config id: " + entity.getId() + ", policy-group: " + entity.getPolicyGroup() + ", rule-type: " + entity.getRuleType()
                            )
                    )
                    .build();
  confidence: high
- id: EV-B-030
  file: source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
  symbol: timeout
  start_line: 52
  end_line: 78
  line_status: exact
  observation: 'getRefundQualification: null request, or refund category with empty items -> Mono.error(IllegalArgumentException). Otherwise Mono.zip subscribes to three sources concurrently: cohort (refundId passed as requestId, refundOrigin as source), channel configs (collectList) and all policies (collectList). Then map(buildQualificationResponse), timeout(5s) over the whole zip, and onErrorResume, which logs and delegates to handleError (the error is re-emitted). No retry at this level. Retries inside the channel and policy services (3 attempts, 2s minimum backoff) run within this 5s timeout.'
  excerpt: |2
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
  confidence: high
- id: EV-B-031
  file: source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java
  symbol: toPolicyGroup
  start_line: 84
  end_line: 112
  line_status: exact
  observation: In-memory policy filtering by the cohort policyGroup (defaults to Standard), then DecisionHelper.decide. No I/O.
  excerpt: |2
        private RefundQualificationResponse buildQualificationResponse(
                RefundQualificationRequest request, Tuple3<CustomerCohortResponse, List<ChannelConfig>, List<PolicyConfig>> tuple) {
            CustomerCohortResponse cohort = tuple.getT1();
            List<ChannelConfig> channelConfigs = tuple.getT2();
            List<PolicyConfig> allPolicies = tuple.getT3();

            String policyGroup = toPolicyGroup(cohort);
            List<PolicyConfig> filteredPolicies = toFilteredPolicies(allPolicies, policyGroup);

            return helper.decide(request, cohort, filteredPolicies, channelConfigs);
        }

        /**
         * Filters policies by policy group with case-insensitive matching.     *
         */
        private List<PolicyConfig> toFilteredPolicies(List<PolicyConfig> allPolicies, String policyGroup) {
            return allPolicies.stream()
                    .filter(pc -> policyGroup.equalsIgnoreCase(pc.getPolicyGroup()))
                    .toList();
        }

        /**
         * Extracts policy group from cohort with safe null-handling.
         */
        private String toPolicyGroup(CustomerCohortResponse cohort) {
            return cohort != null && cohort.getCustomer() != null && cohort.getCustomer().getPolicyGroup() != null
                    ? cohort.getCustomer().getPolicyGroup()
                    : STANDARD_POLICY_GROUP;
        }
  confidence: high
- id: EV-B-032
  file: source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java
  symbol: StandardEvaluationContext
  start_line: 41
  end_line: 74
  line_status: exact
  observation: 'decide is in-memory rule evaluation: appeasement bypass, policy-approved reason-code bypass, then SpEL evaluation with a new StandardEvaluationContext per call (no shared mutable state).'
  excerpt: |2
        public RefundQualificationResponse decide(RefundQualificationRequest request, CustomerCohortResponse cohort,
                                                  List<PolicyConfig> policyConfigs, List<ChannelConfig> channelConfigs) {
            RefundQualificationResponse response = toDefaultRefundQualificationResponse(request, cohort);
            if (canSkipEvaluation(request)) {
                String policyRuleName = BYPASS + APPEASEMENT_CATEGORY;
                String channelRuleName = normalizeChannel(request.getRefundOrigin()) + PASSTHROUGH;
                response.setRefundQualificationDecision(Decision.APPROVED.value());
                response.setRefundStatusDecision(Decision.APPROVED.value());
                response.setMatchedCohortPolicyRule(policyRuleName);
                response.setMatchedChannelRule(channelRuleName);
                log.info(SKIP_EVALUATION_MSG, request.getOrderId(), request.getRefundId(), request.getCustomeruuid(), request.getRefundOrigin(), policyRuleName, channelRuleName);
                return response;
            }

            if (canSkipPolicyEvaluation(request)) {
                String policyRuleName = BYPASS + toPolicyApprovedReason(request);
                response.setRefundQualificationDecision(Decision.APPROVED.value());
                response.setMatchedCohortPolicyRule(policyRuleName);
                log.info(SKIP_POLICY_EVALUATION_MSG, request.getOrderId(), request.getRefundId(), request.getCustomeruuid(), request.getRefundOrigin(), policyRuleName);
                return addChannelBasedDecision(request, response, channelConfigs);
            }

            final int fulfilledItemQuantity = request.getFulfilledItemQuantity() != null ? request.getFulfilledItemQuantity() : ZERO;
            final BigDecimal refundPct = coalesce(request.getTotalRefundPercent());
            final BigDecimal refundAmt = coalesce(request.getTotalRefundAmount());
            final BigDecimal totalAmount = coalesce(request.getTotalAmount());
            final int refundItems = request.getTotalItemsForRefund() != null ? request.getTotalItemsForRefund() : ZERO;
            final boolean isLargeOrder = isLargeOrder(fulfilledItemQuantity, totalAmount, policyConfigs);

            final StandardEvaluationContext context = new StandardEvaluationContext();
            context.setVariable("isLargeOrder", isLargeOrder);
            context.setVariable("refundPct", refundPct);
            context.setVariable("refundAmt", refundAmt);
            context.setVariable("refundItems", refundItems);
  confidence: high
- id: EV-B-033
  file: source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java
  symbol: toDefaultRefundQualificationResponse
  start_line: 212
  end_line: 234
  line_status: exact
  observation: Builds the base response. Dereferences cohort.getCustomer() and cohort.getMetrics() with no null checks and computes slaDueDate from properties.getSlaDays().
  excerpt: |2
        public RefundQualificationResponse toDefaultRefundQualificationResponse(RefundQualificationRequest request, CustomerCohortResponse cohort) {
            String createdAt = OffsetDateTime.now(ZoneOffset.UTC).format(DateTimeFormatter.ISO_OFFSET_DATE_TIME);
            RefundQualificationResponse response = new RefundQualificationResponse();
            response.setRefundId(request.getRefundId());
            response.setTotalRefundAmount(request.getTotalRefundAmount());
            response.setOrderId(request.getOrderId());
            response.setTotalItemsForRefund(request.getTotalItemsForRefund());
            response.setFulfilledItemQuantity(request.getFulfilledItemQuantity());
            response.setRefundOrigin(request.getRefundOrigin());
            response.setCustomeruuid(request.getCustomeruuid());
            response.setFullOrderRefund(request.isFullOrderRefund());
            response.setItems(request.getItems());
            response.setSlaDueDate(calculateSlaDueDate(createdAt, properties.getSlaDays()));
            response.setHouseholdId(toHouseHoldId(cohort));
            response.setCustomerCohort(cohort.getCustomer().getCustomerCohort());
            response.setTotalSales(cohort.getMetrics().getTotalSales());
            response.setTotalOrdersRefundedPercent(cohort.getMetrics().getTotalOrdersRefundedPercent());
            response.setTotalAmountRefundedPercent(cohort.getMetrics().getTotalAmountRefundedPercent());
            response.setTotalAmount(request.getTotalAmount());
            response.setTotalRefundPercent(request.getTotalRefundPercent());
            response.setRefundCategory(request.getRefundCategory());
            return response;
        }
  confidence: high
- id: EV-B-034
  file: source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java
  symbol: NO_MATCHING_CHANNEL_RULE
  start_line: 280
  end_line: 293
  line_status: exact
  observation: When no channel rule matches, or the channel config list is empty, the status decision defaults to PENDING, escalated to 'SD Review'.
  excerpt: |2
            if (matchedConfig != null) {
                response.setRefundStatusDecision(resolveChannelDecision(matchedConfig.getDecision(), response));
                response.setRefundEscalatedTo(resolveChannelEscalatedTo(matchedConfig.getEscalationSystem(), response));
                response.setRefundStatusDecisionReason(resolveChannelReason(matchedConfig.getReason(), response));
                response.setMatchedChannelRule(matchedConfig.getRuleName());
            } else {
                log.info(NO_MATCHING_CHANNEL_MSG,
                        request.getOrderId(), request.getRefundId(), request.getCustomeruuid(), request.getRefundOrigin());
                response.setRefundStatusDecision(Decision.PENDING.value());
                response.setRefundEscalatedTo(DEFAULT_ESCALATED_TO);
                response.setRefundStatusDecisionReason("Defaulted to PENDING as no channel rule matched");
                response.setMatchedChannelRule(NO_MATCHING_CHANNEL_RULE);
            }
            return response;
  confidence: high
- id: EV-B-035
  file: source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java
  symbol: isLogSampled
  start_line: 400
  end_line: 403
  line_status: exact
  observation: 'Log sampling: when logSamplingEnabled is false, matched-rule details are always logged; otherwise logged when ThreadLocalRandom < logSampleRate. Applies only to the matched-rule INFO logs (DecisionHelper lines 76, 87 and 268).'
  excerpt: |2
        private boolean isLogSampled() {
            if (!properties.isLogSamplingEnabled()) return true;
            return ThreadLocalRandom.current().nextDouble() < properties.getLogSampleRate();
        }
  confidence: high
- id: EV-B-036
  file: source/src/main/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCache.java
  symbol: '@RefreshScope'
  start_line: 15
  end_line: 39
  line_status: exact
  observation: '@RefreshScope component that copies properties.getPolciyApprovedReasonCodes() into an instance field at @PostConstruct. containsKey and getValue fall back to DEFAULT_REASON. In-memory and configuration-sourced, with no DB access.'
  excerpt: |
    @Slf4j
    @Component
    @RefreshScope
    public class PolicyApprovedReasonCodesCache {

        @Autowired
        private QualificationProperties properties;

        @Getter
        private Map<String, String> policyApprovedReasonCodes;

        @PostConstruct
        public void init() {
            this.policyApprovedReasonCodes = properties.getPolciyApprovedReasonCodes();
        }

        public boolean containsKey(String reasonCode) {
            return policyApprovedReasonCodes != null && policyApprovedReasonCodes.containsKey(reasonCode);
        }

        public String getValue(String reasonCode) {
            if (policyApprovedReasonCodes == null) return DEFAULT_REASON;
            String value = policyApprovedReasonCodes.get(reasonCode);
            return value != null ? value : DEFAULT_REASON;
        }
  confidence: high
- id: EV-B-037
  file: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  symbol: objectMapper
  start_line: 35
  end_line: 40
  line_status: exact
  observation: Static final ObjectMapper and DateTimeFormatter. src/main has no non-final static fields (count 0) and no ThreadLocal (count 0).
  excerpt: |
    @Slf4j
    public class QualificationUtils {

        private static final ObjectMapper objectMapper = new ObjectMapper();
        private static final DateTimeFormatter UTC_FORMATTER = DateTimeFormatter.ofPattern("yyyy-MM-dd'T'HH:mm:ss'Z'")
                .withZone(ZoneId.of("UTC"));
  confidence: high
- id: EV-B-038
  file: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  symbol: getDefaultRetry
  start_line: 42
  end_line: 74
  line_status: exact
  observation: isTransientError returns false for BadSqlGrammarException and for messages containing 'login failed', 'authentication failed', 'password' or 'invalid credentials'. It returns true only for java.net.SocketException or messages containing 'connection reset', 'connection unexpectedly closed', 'connection has been closed by peer' or 'connection closed'. getDefaultRetry = Retry.backoff(3, 2s) filtered by isTransientError, with a WARN log before each retry. Timeout types (pool acquire or connect timeouts) are not listed by type; they are retried only if their message contains one of the listed substrings.
  excerpt: |2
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
  confidence: high
- id: EV-B-039
  file: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  symbol: handleError
  start_line: 83
  end_line: 109
  line_status: exact
  observation: 'handleError: BadSqlGrammarException -> DBException (500 via handler); TimeoutException, IncorrectResultSizeDataAccessException and every other error are logged and re-emitted unchanged.'
  excerpt: |2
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
  confidence: high
- id: EV-B-040
  file: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  symbol: evaluateRule
  start_line: 124
  end_line: 163
  line_status: exact
  observation: toParsedSpelExpression wraps parse failures in InvalidRuleExpresionException. toChannelConfig parses the channel rule at mapping time. evaluateRule catches evaluation exceptions, logs them and returns false (no match).
  excerpt: |2
        public static Expression toParsedSpelExpression(String ruleExpression, String contextInfo) {
            try {
                return new SpelExpressionParser().parseExpression(ruleExpression);
            } catch (Exception e) {
                throw new InvalidRuleExpresionException("Failed to parse rule expression: " + ruleExpression + " context: " + contextInfo, e);
            }
        }

        public static ChannelConfig toChannelConfig(ChannelConfigEntity entity) {
            return ChannelConfig.builder()
                    .id(entity.getId())
                    .channel(entity.getChannel())
                    .ruleExpression(entity.getRuleExpression())
                    .decision(entity.getDecision())
                    .escalationSystem(entity.getEscalationSystem())
                    .reason(entity.getReason())
                    .ruleOrder(entity.getRuleOrder())
                    .isActive(entity.getIsActive())
                    .c1Threshold(entity.getC1Threshold())
                    .c2Threshold(entity.getC2Threshold())
                    .c3Threshold(entity.getC3Threshold())
                    .c4Threshold(entity.getC4Threshold())
                    .parsedRuleExpression(
                            toParsedSpelExpression(entity.getRuleExpression(),
                                    "channel config id: " + entity.getId() + ", channel: " + entity.getChannel()
                            )
                    )
                    .ruleName(entity.getRuleName())
                    .build();
        }

        public static <T> boolean evaluateRule(T config, StandardEvaluationContext context, Function<T, Expression> parsedExpression) {
            Expression expr = parsedExpression.apply(config);
            try {
                return Boolean.TRUE.equals(expr.getValue(context, Boolean.class));
            } catch (Exception e) {
                log.error("SpEL evaluation failed for config: {} with error: {}", config, e.getMessage());
                return false;
            }
        }
  confidence: high
- id: EV-B-041
  file: source/src/main/java/com/safeway/ocrr/enums/RefundOriginType.java
  symbol: ORIGIN_LOOKUP
  start_line: 25
  end_line: 33
  line_status: exact
  observation: Static unmodifiable lookup map built once in a static initializer (immutable).
  excerpt: |2
        private static final Map<String, RefundOriginType> ORIGIN_LOOKUP;

        static {
            Map<String, RefundOriginType> map = new HashMap<>();
            for (RefundOriginType t : RefundOriginType.values()) {
                map.put(t.value, t);
            }
            ORIGIN_LOOKUP = Collections.unmodifiableMap(map);
        }
  confidence: high
- id: EV-B-042
  file: source/src/main/java/com/safeway/ocrr/exception/DBException.java
  symbol: DBException
  start_line: 5
  end_line: 12
  line_status: exact
  observation: 'RuntimeException carrying requestId. Created only in QualificationUtils.handleError for BadSqlGrammarException (search: 1 construction site).'
  excerpt: |
    @Getter
    public class DBException extends RuntimeException {
        private final String requestId;

        public DBException(String requestId, String message) {
            super(message);
            this.requestId = requestId;
        }
  confidence: high
- id: EV-B-043
  file: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
  symbol: handleDBException
  start_line: 18
  end_line: 44
  line_status: exact
  observation: '@RestControllerAdvice. NoCohortFoundException -> 404 body (timestamp, path, status, error, requestId, uuid). DBException -> 500 with error text BAD_SQL_GRAMMAR and requestId.'
  excerpt: |
    @RestControllerAdvice
    @Slf4j
    public class GlobalExceptionHandler {

        @ExceptionHandler(NoCohortFoundException.class)
        public ResponseEntity<Map<String, Object>> handleNoCohortFound(NoCohortFoundException ex, ServerHttpRequest request) {
            Map<String, Object> body = new LinkedHashMap<>();
            body.put("timestamp", Instant.now().toString());
            body.put("path", request.getPath().value());
            body.put("status", HttpStatus.NOT_FOUND.value());
            body.put("error", ex.getMessage());
            body.put("requestId", ex.getRequestId());
            body.put("uuid", ex.getUuid());
            return new ResponseEntity<>(body, HttpStatus.NOT_FOUND);
        }

        @ExceptionHandler(DBException.class)
        public ResponseEntity<Map<String, Object>> handleDBException(DBException ex, ServerHttpRequest request) {
            log.error("GlobalExceptionHandler: Handling DBException for requestId: {}, message: {}", ex.getRequestId(), ex.getMessage());
            Map<String, Object> body = new LinkedHashMap<>();
            body.put("timestamp", java.time.OffsetDateTime.now().toString());
            body.put("path", request.getPath().value());
            body.put("status", 500);
            body.put("error", BAD_SQL_GRAMMAR);
            body.put("requestId", ex.getRequestId());
            return ResponseEntity.status(500).body(body);
        }
  confidence: high
- id: EV-B-044
  file: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
  symbol: handleNoChannelConfig
  start_line: 46
  end_line: 68
  line_status: exact
  observation: IncorrectResultSizeDataAccessException -> 500 'Non-unique result returned from database query' with details. NoChannelConfigException -> 500 'No channel config found in db' with details = exception message.
  excerpt: |2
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
  confidence: high
- id: EV-B-045
  file: source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java
  symbol: handleInvalidRuleExpression
  start_line: 70
  end_line: 92
  line_status: exact
  observation: NoPolicyConfigException -> 500; InvalidRuleExpresionException -> 500. The class has no handler for java.util.concurrent.TimeoutException, IllegalArgumentException, R2DBC or connection exceptions, retry-exhausted errors, or generic Exception/Throwable. Those fall through to the framework default WebFlux error handling.
  excerpt: |2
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
  confidence: high
- id: EV-B-046
  file: source/src/main/java/com/safeway/ocrr/exception/NoCohortFoundException.java
  symbol: NoCohortFoundException
  start_line: 6
  end_line: 15
  line_status: exact
  observation: Defined and mapped to 404 by the handler, but never instantiated in src/main ('new NoCohortFoundException' count 0).
  excerpt: |
    @Getter
    public class NoCohortFoundException extends RuntimeException {
        private final String requestId;
        private final String uuid;

        public NoCohortFoundException(String requestId, String uuid, String message) {
            super(message);
            this.requestId = requestId;
            this.uuid = uuid;
        }
  confidence: high
- id: EV-B-047
  file: source/src/main/java/com/safeway/ocrr/exception/NoChannelConfigException.java
  symbol: NoChannelConfigException
  start_line: 5
  end_line: 17
  line_status: exact
  observation: RuntimeException carrying policyGroup (callers pass the channel cache key); one constructor keeps the cause.
  excerpt: |
    @Getter
    public class NoChannelConfigException extends RuntimeException {
        private final String policyGroup;

        public NoChannelConfigException(String policyGroup, String message) {
            super(message);
            this.policyGroup = policyGroup;
        }

        public NoChannelConfigException(String policyGroup, String message, Throwable cause) {
            super(message, cause);
            this.policyGroup = policyGroup;
        }
  confidence: high
- id: EV-B-048
  file: source/src/main/java/com/safeway/ocrr/exception/NoPolicyConfigException.java
  symbol: NoPolicyConfigException
  start_line: 5
  end_line: 17
  line_status: exact
  observation: RuntimeException carrying policyGroup; one constructor keeps the cause, but PolicyConfigService uses the cause-less constructor.
  excerpt: |
    @Getter
    public class NoPolicyConfigException extends RuntimeException {
        private final String policyGroup;

        public NoPolicyConfigException(String policyGroup, String message) {
            super(message);
            this.policyGroup = policyGroup;
        }

        public NoPolicyConfigException(String policyGroup, String message, Throwable cause) {
            super(message, cause);
            this.policyGroup = policyGroup;
        }
  confidence: high
- id: EV-B-049
  file: source/src/main/java/com/safeway/ocrr/exception/InvalidRuleExpresionException.java
  symbol: InvalidRuleExpresionException
  start_line: 5
  end_line: 9
  line_status: exact
  observation: RuntimeException for SpEL parse failures.
  excerpt: |
    @Getter
    public class InvalidRuleExpresionException extends RuntimeException {
        public InvalidRuleExpresionException(String message, Throwable cause) {
            super(message, cause);
        }
  confidence: high
- id: EV-B-050
  file: source/src/main/java/com/safeway/ocrr/modal/RefundQualificationRequest.java
  symbol: RefundQualificationRequest
  start_line: 11
  end_line: 28
  line_status: exact
  observation: 'Request model (Lombok @Data). No jakarta.validation constraint annotations on any field, so @Valid on the controller enforces no field constraints. Business identifiers: orderId, refundId, customeruuid. No idempotency key or request ID field.'
  excerpt: |
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    public class RefundQualificationRequest {
        private String orderId;
        private String refundId;
        private Integer fulfilledItemQuantity;   // total items in the order that are fulfilled
        private Integer totalItemsForRefund;     // (current + history) number of items for refund
        private BigDecimal totalRefundAmount;    // (current + history) refund amount
        private BigDecimal totalRefundPercent;   //(total_refund_amount (current+history) / orderTotal *100
        private String customeruuid;
        private String refundOrigin;             // for channel based rule
        @JsonProperty("isFullOrderRefund")
        private boolean isFullOrderRefund;
        private List<Item> items;
        private BigDecimal totalAmount;
        private String refundCategory;           //  "refund"/"appeasement"
    }
  confidence: high
- id: EV-B-051
  file: source/src/main/java/com/safeway/ocrr/modal/Item.java
  symbol: Item
  start_line: 11
  end_line: 27
  line_status: exact
  observation: Line item model used in the request and response (reasonCode, imageAIStatus, isRestrictedItem, amount).
  excerpt: |
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public class Item {
        private String itemCode;
        private String entryId;
        private int quantity;
        private BigDecimal amount;
        private String imageUrl;
        private double relevancyScore;
        private boolean refundEligible;
        @JsonProperty("isRestrictedItem")
        private boolean isRestrictedItem;
        private String imageAIStatus;
        private String reasonCode;
    }
  confidence: high
- id: EV-B-052
  file: source/src/main/java/com/safeway/ocrr/modal/RefundQualificationResponse.java
  symbol: RefundQualificationResponse
  start_line: 12
  end_line: 48
  line_status: exact
  observation: Response model echoing request data plus cohort data and decision fields (refundQualificationDecision, refundStatusDecision, refundEscalatedTo, slaDueDate, matched rules).
  excerpt: |
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public class RefundQualificationResponse {
        private String orderId;
        private String refundId;
        private Integer fulfilledItemQuantity;

        private BigDecimal refundAmount;
        private Integer totalItemsForRefund;
        private BigDecimal totalRefundAmount;
        private BigDecimal totalRefundPercent;
        private String customeruuid;
        private String refundOrigin;
        @JsonProperty("isFullOrderRefund")
        private boolean isFullOrderRefund;
        private List<Item> items;

        //cohort data
        private Long householdId;
        private String customerCohort;
        private BigDecimal totalSales;
        private BigDecimal totalOrdersRefundedPercent;
        private BigDecimal totalAmountRefundedPercent;

        //qualification data
        private String refundQualificationDecision;
        private String refundQualificationDecisionReason;
        private String refundStatusDecision;
        private String refundStatusDecisionReason;
        private String refundEscalatedTo;
        private String slaDueDate;
        private BigDecimal totalAmount;
        private String refundCategory;
        private String matchedChannelRule;
        private String matchedCohortPolicyRule;
  confidence: high
- id: EV-B-053
  file: source/src/main/java/com/safeway/ocrr/modal/CustomerCohortResponse.java
  symbol: CustomerCohortResponse
  start_line: 9
  end_line: 19
  line_status: exact
  observation: 'Cohort response model: requestId, updatedDate, customer, metrics.'
  excerpt: |
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    @Builder
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public class CustomerCohortResponse {
        private String requestId;
        private String updatedDate;
        private Customer customer;
        private Metric metrics;
    }
  confidence: high
- id: EV-B-054
  file: source/src/main/java/com/safeway/ocrr/modal/Customer.java
  symbol: '@JsonIgnore'
  start_line: 10
  end_line: 25
  line_status: exact
  observation: Customer model; policyGroup, loyaltyTier and riskTier are @JsonIgnore (internal only).
  excerpt: |
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    @Builder
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public class Customer {
        private String customeruuid;
        private Long householdId;
        private String customerCohort;
        @JsonIgnore
        private String policyGroup;
        @JsonIgnore
        private String loyaltyTier;
        @JsonIgnore
        private String riskTier;
    }
  confidence: high
- id: EV-B-055
  file: source/src/main/java/com/safeway/ocrr/properties/DbProperties.java
  symbol: '@ConfigurationProperties("db")'
  start_line: 7
  end_line: 17
  line_status: exact
  observation: Binds db.* (username, password, host, dbname, driver, url). R2dbcConfig reads only url, username and password. The values are external (not in application.yml).
  excerpt: |
    @ConfigurationProperties("db")
    @Data
    @Configuration
    public class DbProperties {
        private String username;
        private String password;
        private String host;
        private String dbname;
        private String driver;
        private String url;
    }
  confidence: high
- id: EV-B-056
  file: source/src/main/java/com/safeway/ocrr/properties/QualificationProperties.java
  symbol: '@RefreshScope'
  start_line: 11
  end_line: 21
  line_status: exact
  observation: 'Binds refund-qualification.* under @RefreshScope: slaDays, cohortMapping, logSamplingEnabled (default false), logSampleRate (default 0.1), polciyApprovedReasonCodes.'
  excerpt: |
    @Configuration
    @RefreshScope
    @ConfigurationProperties(prefix = "refund-qualification")
    @Data
    public class QualificationProperties {
        private int slaDays;
        private Map<String, String> cohortMapping = new HashMap<>();
        private boolean logSamplingEnabled = false;
        private double logSampleRate = 0.1;
        private Map<String, String> polciyApprovedReasonCodes;
    }
  confidence: high
- id: EV-B-057
  file: source/src/main/resources/application.yml
  symbol: log-sample-rate
  start_line: 11
  end_line: 18
  line_status: exact
  observation: 'Repository-local refund-qualification values: sla-days 2, cohort-mapping Standard/Moderate/Restricted -> Low/Medium/High, log-sampling-enabled false, log-sample-rate 0.1.'
  excerpt: |
    refund-qualification:
      sla-days: 2
      cohort-mapping:
        Standard: Low
        Moderate: Medium
        Restricted: High
      log-sampling-enabled: false
      log-sample-rate: 0.1
  confidence: high
- id: EV-B-058
  file: source/src/main/resources/application.yml
  symbol: poolMaxSize
  start_line: 25
  end_line: 27
  line_status: exact
  observation: 'Repository-local pool values: poolInitialSize 1, poolMaxSize 10, maxIdleTime 20 (minutes per R2dbcConfig). maxAcquireTimeSeconds, maxCreateConnectionTimeSeconds and maxLifeTimeMinutes are not set in the repository, so the @Value defaults 5/10/30 apply unless the config server supplies them.'
  excerpt: |
    poolInitialSize: 1
    poolMaxSize: 10
    maxIdleTime: 20
  confidence: high
- id: EV-B-059
  file: source/src/main/resources/bootstrap.yml
  symbol: westus
  start_line: 4
  end_line: 9
  line_status: exact
  observation: The only region-like literal in src/main is the default Spring Cloud Config URI host, which contains 'westus' (overridable by CONFIG_SERVER_ENDPOINT). spring.webflux.base-path = ${APP_CONTEXT_PATH:/}. No region-aware Java code (count 0).
  excerpt: |2
      cloud:
        config:
          enabled: true
          uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}
      webflux:
        base-path: ${APP_CONTEXT_PATH:/}
  confidence: high
- id: EV-B-060
  file: source/pom.xml
  symbol: junit
  start_line: 109
  end_line: 113
  line_status: exact
  observation: junit:junit (JUnit 4) is a test dependency alongside spring-boot-starter-test (JUnit 5). The pom declares no junit-vintage-engine ('vintage' count 0).
  excerpt: |2
            <dependency>
                <groupId>junit</groupId>
                <artifactId>junit</artifactId>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-B-061
  file: source/src/test/java/com/safeway/ocrr/controller/CustomerCohortControllerTest.java
  symbol: '@WebFluxTest'
  start_line: 17
  end_line: 27
  line_status: exact
  observation: JUnit 4 @RunWith(MockitoJUnitRunner.class) combined with @WebFluxTest(CustomerCohortController.class). WebTestClient is @Autowired while the service is a Mockito @Mock/@InjectMocks, not @MockBean.
  excerpt: |
    @WebFluxTest(CustomerCohortController.class)
    @RunWith(MockitoJUnitRunner.class)
    public class CustomerCohortControllerTest {
        @Autowired
        private WebTestClient webTestClient;

        @Mock
        private CustomerCohortService customerCohortService;

        @InjectMocks
        private CustomerCohortController customerCohortController;
  confidence: high
- id: EV-B-062
  file: source/src/test/java/com/safeway/ocrr/controller/CustomerCohortControllerTest.java
  symbol: isNotFound
  start_line: 55
  end_line: 69
  line_status: exact
  observation: Expects 404 when the service returns Mono.empty(). src/main has no empty-to-404 mapping for this endpoint.
  excerpt: |2
        @Test
        public void testGetCustomerCohort_NotFound() {
            String requestId = "req123";
            String source = "testSource";
            String uuid = "uuidNotFound";
            Mockito.when(customerCohortService.getCustomerCohort(requestId, source, uuid))
                    .thenReturn(Mono.empty());

            webTestClient.get()
                    .uri("/cohort/{uuid}", uuid)
                    .header("requestId", requestId)
                    .header("source", source)
                    .exchange()
                    .expectStatus().isNotFound(); // or .is4xxClientError() if you expect any 4xx
        }
  confidence: high
- id: EV-B-063
  file: source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java
  symbol: TimeoutException
  start_line: 59
  end_line: 84
  line_status: exact
  observation: JUnit 4 + Mockito + StepVerifier. A repository Mono.error(TimeoutException) and a RuntimeException('DB error') are both expected to produce the default 'Low' cohort. Mock-level fault-path tests, with no real DB or virtual-time timing.
  excerpt: |2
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
  confidence: high
- id: EV-B-064
  file: source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java
  symbol: MockitoExtension
  start_line: 23
  end_line: 34
  line_status: exact
  observation: JUnit 5 + MockitoExtension unit test of RefundQualificationService with all collaborators mocked.
  excerpt: |
    @ExtendWith(MockitoExtension.class)
    class RefundQualificationServiceTest {
        @Mock
        DecisionHelper helper;
        @Mock
        CustomerCohortService cohortService;
        @Mock
        PolicyConfigService policyConfigService;
        @Mock
        ChannelConfigService channelConfigService;
        @InjectMocks
        RefundQualificationService service;
  confidence: high
- id: EV-B-065
  file: source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java
  symbol: testMonoZipError
  start_line: 80
  end_line: 89
  line_status: exact
  observation: 'Error propagation test: a cohort error is propagated as an error. No test exercises timeout(5s) (no virtual time, no delayed publisher).'
  excerpt: |2
        @Test
        void testMonoZipError() {
            when(cohortService.getCustomerCohort(anyString(), anyString(), anyString())).thenReturn(Mono.error(new RuntimeException("fail")));
            when(channelConfigService.getChannelConfigurationByChannel(anyString())).thenReturn(reactor.core.publisher.Flux.fromIterable(channels));
            when(policyConfigService.getAllPolicy()).thenReturn(reactor.core.publisher.Flux.fromIterable(policies));

            StepVerifier.create(service.getRefundQualification(request))
                    .expectErrorMatches(e -> e instanceof RuntimeException && e.getMessage().contains("fail"))
                    .verify();
        }
  confidence: high
- id: EV-B-066
  file: source/src/test/java/com/safeway/ocrr/utils/DecisionHelperTest.java
  symbol: openMocks
  start_line: 22
  end_line: 39
  line_status: exact
  observation: JUnit 5 with manual MockitoAnnotations.openMocks. Business-rule tests of DecisionHelper (pure logic).
  excerpt: |
    class DecisionHelperTest {
        @Mock
        private QualificationProperties properties;

        @Mock
        private PolicyApprovedReasonCodesCache policyApprovedReasonCodesCache;

        @InjectMocks
        private DecisionHelper helper;

        private RefundQualificationRequest request;
        private CustomerCohortResponse cohort;
        private PolicyConfig policyConfig;
        private ChannelConfig channelConfig;

        @BeforeEach
        void setUp() {
            MockitoAnnotations.openMocks(this);
  confidence: high
- id: EV-B-067
  file: source/src/test/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCacheTest.java
  symbol: testOnRefreshReloadsReasonCodes
  start_line: 35
  end_line: 45
  line_status: exact
  observation: JUnit 5. Simulates a refresh by calling init() twice; no Spring RefreshScope context.
  excerpt: |2
        @Test
        void testOnRefreshReloadsReasonCodes() {
            Map<String, String> map1 = Map.of("RC1", "desc1");
            Map<String, String> map2 = Map.of("RC2", "desc2");
            when(properties.getPolciyApprovedReasonCodes()).thenReturn(map1).thenReturn(map2);
            cache.init();
            assertEquals(map1, cache.getPolicyApprovedReasonCodes());
            // Simulate refresh by calling init() again (since @PostConstruct is called on refresh)
            cache.init();
            assertEquals(map2, cache.getPolicyApprovedReasonCodes());
        }
  confidence: high
- id: EV-B-068
  file: source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java
  symbol: testGetDefaultRetry
  start_line: 13
  end_line: 37
  line_status: exact
  observation: JUnit 5. Tests isTransientError classification (socket, login failed, other) and only asserts that getDefaultRetry() is non-null. No test executes a retry sequence.
  excerpt: |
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
  confidence: high
- id: EV-H-001
  file: source/pom.xml
  symbol: spring-boot-starter-parent
  start_line: 6
  end_line: 11
  line_status: exact
  observation: Parent POM is spring-boot-starter-parent version 3.5.3; Spring Boot managed versions (actuator, webflux, r2dbc support) derive from this parent.
  excerpt: |2
        <parent>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-parent</artifactId>
            <version>3.5.3</version>
            <relativePath/>
        </parent>
  confidence: high
- id: EV-H-002
  file: source/pom.xml
  symbol: spring-boot-starter-actuator
  start_line: 37
  end_line: 40
  line_status: exact
  observation: Actuator starter is declared with no explicit version (parent-managed). This puts the health endpoint, health contributor auto-configuration, and availability probe auto-configuration on the classpath.
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-actuator</artifactId>
            </dependency>
  confidence: high
- id: EV-H-003
  file: source/pom.xml
  symbol: micrometer-registry-prometheus
  start_line: 49
  end_line: 53
  line_status: exact
  observation: Prometheus meter registry is declared with runtime scope. No repository configuration adds the prometheus endpoint to web exposure (see search register).
  excerpt: |2
            <dependency>
                <groupId>io.micrometer</groupId>
                <artifactId>micrometer-registry-prometheus</artifactId>
                <scope>runtime</scope>
            </dependency>
  confidence: high
- id: EV-H-004
  file: source/pom.xml
  symbol: spring-boot-starter-webflux
  start_line: 58
  end_line: 61
  line_status: exact
  observation: Reactive web stack (WebFlux) is the web runtime; the actuator health endpoint is served by the reactive health web extension.
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-webflux</artifactId>
            </dependency>
  confidence: high
- id: EV-H-005
  file: source/pom.xml
  symbol: spring-boot-starter-cache + caffeine
  start_line: 77
  end_line: 84
  line_status: exact
  observation: Cache starter and Caffeine are declared (parent-managed versions).
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-cache</artifactId>
            </dependency>
            <dependency>
                <groupId>com.github.ben-manes.caffeine</groupId>
                <artifactId>caffeine</artifactId>
            </dependency>
  confidence: high
- id: EV-H-006
  file: source/pom.xml
  symbol: r2dbc-pool / r2dbc-mssql / spring-data-r2dbc
  start_line: 90
  end_line: 104
  line_status: exact
  observation: r2dbc-pool 1.0.0.RELEASE and r2dbc-mssql 1.0.0.RELEASE (runtime) are pinned; spring-data-r2dbc is parent-managed. io.r2dbc.spi.ConnectionFactory is therefore on the classpath.
  excerpt: |2
            <dependency>
                <groupId>io.r2dbc</groupId>
                <artifactId>r2dbc-pool</artifactId>
                <version>1.0.0.RELEASE</version>
            </dependency>
            <dependency>
                <groupId>io.r2dbc</groupId>
                <artifactId>r2dbc-mssql</artifactId>
                <version>1.0.0.RELEASE</version>
                <scope>runtime</scope>
            </dependency>
            <dependency>
                <groupId>org.springframework.data</groupId>
                <artifactId>spring-data-r2dbc</artifactId>
            </dependency>
  confidence: high
- id: EV-H-007
  file: source/pom.xml
  symbol: spring-cloud-starter-config / spring-cloud-starter-bootstrap
  start_line: 125
  end_line: 134
  line_status: exact
  observation: Spring Cloud Config client starter and bootstrap starter are both declared with explicit version 4.1.1.
  excerpt: |2
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-starter-config</artifactId>
                <version>4.1.1</version>
            </dependency>
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-starter-bootstrap</artifactId>
                <version>4.1.1</version>
            </dependency>
  confidence: high
- id: EV-H-008
  file: source/pom.xml
  symbol: spring-cloud.version
  start_line: 21
  end_line: 21
  line_status: exact
  observation: Spring Cloud BOM property is 2025.0.1; the BOM is imported in dependencyManagement and can govern transitive Spring Cloud artifact versions (resolved spring-cloud-config-client version not verified; no dependency tree available).
  excerpt: |2
            <spring-cloud.version>2025.0.1</spring-cloud.version>
  confidence: high
- id: EV-H-009
  file: source/pom.xml
  symbol: ocrr-common-core
  start_line: 28
  end_line: 32
  line_status: exact
  observation: Internal dependency com.safeway.ocrr:ocrr-common-core:rc-1.1-20261012-12 is declared. Its contents (auto-configuration, health contributors, web filters) are not in the repository and the jar is not cached locally.
  excerpt: |2
            <dependency>
                <groupId>com.safeway.ocrr</groupId>
                <artifactId>ocrr-common-core</artifactId>
                <version>rc-1.1-20261012-12</version>
            </dependency>
  confidence: high
- id: EV-H-010
  file: source/src/main/resources/application.yml
  symbol: application.yml (whole file)
  start_line: 1
  end_line: 27
  line_status: exact
  observation: Whole repository application.yml. It sets server.port 7878 and server compression, plus application-specific keys. It contains no management.*, spring.lifecycle.*, server.shutdown, health, or probe keys.
  excerpt: |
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
  confidence: high
- id: EV-H-011
  file: source/src/main/resources/bootstrap.yml
  symbol: 'spring:'
  start_line: 1
  end_line: 11
  line_status: exact
  observation: Whole repository bootstrap.yml. It sets spring.cloud.config.enabled true, a config server uri with a default value, spring.webflux.base-path ${APP_CONTEXT_PATH:/} and server.port ${SERVER_PORT:8080}. It contains no spring.cloud.config.fail-fast, retry, timeout, or management.* keys. Which server.port value wins at runtime versus application.yml (7878) is not resolved here.
  excerpt: |
    spring:
      application:
        name: ocrr-refund-qualification
      cloud:
        config:
          enabled: true
          uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}
      webflux:
        base-path: ${APP_CONTEXT_PATH:/}
    server:
      port: ${SERVER_PORT:8080}
  confidence: high
- id: EV-H-012
  file: source/src/main/resources/application-local.yml
  symbol: application-local.yml spring.application.name
  start_line: 1
  end_line: 3
  line_status: exact
  observation: 'application-local.yml (local profile) has 8 lines: spring.application.name and db.url/db.username/db.password keys (values not reproduced; the file holds credential values). It contains no management.* or health keys.'
  excerpt: |
    spring:
      application:
        name: ocrr-refund-qualification
  confidence: high
- id: EV-H-013
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: R2dbcConfig#connectionFactory
  start_line: 50
  end_line: 51
  line_status: exact
  observation: A bean named connectionFactory of declared type io.r2dbc.spi.ConnectionFactory is defined in a @Configuration class that extends AbstractR2dbcConfiguration.
  excerpt: |2
        @Bean
        public ConnectionFactory connectionFactory() {
  confidence: high
- id: EV-H-014
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: R2dbcConfig#connectionFactory ConnectionPool
  start_line: 71
  end_line: 80
  line_status: exact
  observation: The connectionFactory bean returns an io.r2dbc.pool.ConnectionPool wrapping the MSSQL ConnectionFactory, with initialSize/maxSize/maxIdleTime/maxLifeTime/maxAcquireTime/maxCreateConnectionTime and acquireRetry(2). No validationQuery or validationDepth option is set on the pool builder.
  excerpt: |2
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
  confidence: high
- id: EV-H-015
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: R2dbcConfig maxAcquireTimeSeconds / maxCreateConnectionTimeSeconds / maxLifeTimeMinutes
  start_line: 41
  end_line: 48
  line_status: exact
  observation: Pool acquire, create-connection and lifetime settings are @Value properties with in-code defaults 5 s, 10 s and 30 min. These keys are not set in repository YAML.
  excerpt: |2
        @Value("${maxAcquireTimeSeconds:5}")
        private int maxAcquireTimeSeconds;

        @Value("${maxCreateConnectionTimeSeconds:10}")
        private int maxCreateConnectionTimeSeconds;

        @Value("${maxLifeTimeMinutes:30}")
        private int maxLifeTimeMinutes;
  confidence: high
- id: EV-H-016
  file: source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java
  symbol: R2dbcConfig#r2dbcHealthIndicator
  start_line: 83
  end_line: 99
  line_status: exact
  observation: Custom imperative HealthIndicator bean named r2dbcHealthIndicator. Each invocation creates a connection from the injected ConnectionFactory (the ConnectionPool bean), executes SELECT 1, closes the connection, and calls .block() with no timeout argument. It returns UP with detail r2dbc=QUERY_OK, or DOWN(e) with detail r2dbc=QUERY_FAILED for any Exception.
  excerpt: |2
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
  confidence: high
- id: EV-H-017
  file: source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java
  symbol: QualificationConstants R2DBC / QUERY_OK / QUERY_FAILED
  start_line: 8
  end_line: 10
  line_status: exact
  observation: 'Detail key and messages used by the custom health indicator: key "r2dbc", values "Validation query is successful." / "Validation query failed.".'
  excerpt: |2
        public static final String R2DBC = "r2dbc";
        public static final String QUERY_OK = "Validation query is successful.";
        public static final String QUERY_FAILED = "Validation query failed.";
  confidence: high
- id: EV-H-018
  file: source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java
  symbol: ChannelCache#loadChannelConfigs
  start_line: 24
  end_line: 39
  line_status: exact
  observation: 'Startup cache warm-up: @PostConstruct calls channelConfigService.getAllActiveChannelConfiguration() (DB query) and starts it with .subscribe() (no block). Bean initialization does not wait for the DB result; errors are logged via doOnError. No readiness or availability state is tied to completion.'
  excerpt: |2
        @PostConstruct
        public void loadChannelConfigs() {
            channelConfigService.getAllActiveChannelConfiguration()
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
  confidence: high
- id: EV-H-019
  file: source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java
  symbol: PolicyCache#loadAllPolicies
  start_line: 24
  end_line: 36
  line_status: exact
  observation: 'Startup cache warm-up: @PostConstruct calls policyConfigService.getAllPolicy() (DB query through the cache helper with retryWhen) and starts it with .subscribe(). Bean initialization does not wait for completion; no readiness or availability state is tied to completion.'
  excerpt: |2
        @PostConstruct
        public void loadAllPolicies() {
            policyConfigService.getAllPolicy()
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
  confidence: high
- id: EV-H-020
  file: source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java
  symbol: ChannelConfigService#getAllActiveChannelConfiguration
  start_line: 49
  end_line: 51
  line_status: exact
  observation: The channel warm-up query is a direct repository call (findByIsActiveTrueOrderByRuleOrderAsc) with no retry or timeout operator in this method.
  excerpt: |2
        public Flux<ChannelConfig> getAllActiveChannelConfiguration() {
            return channelConfigRepository.findByIsActiveTrueOrderByRuleOrderAsc().map(QualificationUtils::toChannelConfig);
        }
  confidence: high
- id: EV-H-021
  file: source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java
  symbol: 'PolicyConfigService#getPoliciesWithCache / #getAllPolicy'
  start_line: 32
  end_line: 53
  line_status: exact
  observation: 'getAllPolicy() goes through getPoliciesWithCache: cache lookup first, otherwise DB query with retryWhen(getDefaultRetry()) and onErrorResume mapping to NoPolicyConfigException. At startup the cache is empty, so the warm-up path queries the DB.'
  excerpt: |2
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

        public Flux<PolicyConfig> getAllPolicy() {
            return getPoliciesWithCache(ALL_POLICY, () -> repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc().map(this::toPolicyConfig), "ALL");
        }
  confidence: high
- id: EV-H-022
  file: source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java
  symbol: QualificationUtils#getDefaultRetry
  start_line: 68
  end_line: 74
  line_status: exact
  observation: Retry.backoff(MAX_RETRY_ATTEMPTS, RETRY_BACKOFF_SECONDS) filtered by isTransientError (used by the policy warm-up path).
  excerpt: |2
        public static Retry getDefaultRetry() {
            return Retry.backoff(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS))
                    .doBeforeRetry(retrySignal ->
                            log.warn("Retrying DB operation, attempt {} due to error: {}", retrySignal.totalRetries() + 1, retrySignal.failure().toString())
                    )
                    .filter(QualificationUtils::isTransientError);
        }
  confidence: high
- id: EV-H-023
  file: source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java
  symbol: QualificationConstants MAX_RETRY_ATTEMPTS / RETRY_BACKOFF_SECONDS
  start_line: 5
  end_line: 6
  line_status: exact
  observation: 'Retry constants: 3 attempts, 2 s initial backoff.'
  excerpt: |2
        public static final int MAX_RETRY_ATTEMPTS = 3;
        public static final int RETRY_BACKOFF_SECONDS = 2;
  confidence: high
- id: EV-H-024
  file: source/src/main/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCache.java
  symbol: PolicyApprovedReasonCodesCache#init
  start_line: 15
  end_line: 29
  line_status: exact
  observation: '@RefreshScope component whose @PostConstruct copies a property map; no DB or network call at startup.'
  excerpt: |
    @Slf4j
    @Component
    @RefreshScope
    public class PolicyApprovedReasonCodesCache {

        @Autowired
        private QualificationProperties properties;

        @Getter
        private Map<String, String> policyApprovedReasonCodes;

        @PostConstruct
        public void init() {
            this.policyApprovedReasonCodes = properties.getPolciyApprovedReasonCodes();
        }
  confidence: high
- id: EV-H-025
  file: source/src/main/java/com/safeway/ocrr/config/AppConfig.java
  symbol: AppConfig#routerFunction
  start_line: 32
  end_line: 36
  line_status: exact
  observation: 'Functional route: GET "/" returns a temporary redirect to swagger-ui.html. No custom health or probe route is defined in application code.'
  excerpt: |2
        @Bean
        RouterFunction<ServerResponse> routerFunction() {
            return route(GET("/"), req ->
                    ServerResponse.temporaryRedirect(URI.create("swagger-ui.html")).build());
        }
  confidence: high
- id: EV-H-026
  file: source/src/main/java/com/safeway/ocrr/RefundQualificationApplication.java
  symbol: RefundQualificationApplication
  start_line: 1
  end_line: 11
  line_status: exact
  observation: Main class runs SpringApplication.run with no listeners, availability customization, or shutdown hook configuration.
  excerpt: |
    package com.safeway.ocrr;

    import org.springframework.boot.SpringApplication;
    import org.springframework.boot.autoconfigure.SpringBootApplication;

    @SpringBootApplication
    public class RefundQualificationApplication {
        public static void main(String[] args) {
            SpringApplication.run(RefundQualificationApplication.class, args);
        }
    }
  confidence: high
```

### Framework and Library Default Facts (not repository evidence)

```yaml
- id: FD-H-001
  fact: Default web exposure of actuator endpoints is management.endpoints.web.exposure.include = [health]; no other endpoint (including prometheus) is exposed over HTTP unless exposure is configured.
  source: ~/.m2 spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/additional-spring-configuration-metadata.json (management.endpoints.web.exposure.include defaultValue ["health"])
  version_basis: Spring Boot 3.5.4 artifact (3.5.3 declared in pom is not cached; nearest cached 3.5.x patch)
  confidence: high
- id: FD-H-002
  fact: management.endpoints.web.base-path defaults to /actuator and is relative to the WebFlux base path (spring.webflux.base-path) when the management server shares the main server; with bootstrap.yml base-path ${APP_CONTEXT_PATH:/} the health endpoint path is {APP_CONTEXT_PATH}/actuator/health (or /actuator/health when the variable is unset).
  source: 'spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json (management.endpoints.web.base-path defaultValue /actuator; description: relative to server.servlet.context-path or spring.webflux.base-path when the management server port is not set)'
  version_basis: Spring Boot 3.5.4 artifact
  confidence: high
- id: FD-H-003
  fact: management.server.port has no default; actuator endpoints are served on the application server port. No repository value sets a separate management port.
  source: 'spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json (management.server.port, no defaultValue; description: uses the same port as the application by default)'
  version_basis: Spring Boot 3.5.4 artifact
  confidence: high
- id: FD-H-004
  fact: management.endpoint.health.show-details defaults to never; show-components has no default and falls back to show-details. With defaults the health response carries only the aggregate status (no component names or details such as the r2dbc detail or exception text).
  source: spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json (show-details defaultValue never; show-components description)
  version_basis: Spring Boot 3.5.4 artifact
  confidence: high
- id: FD-H-005
  fact: management.endpoint.health.probes.enabled defaults to false. AvailabilityProbesAutoConfiguration is guarded by ProbesCondition, which matches when management.endpoint.health.probes.enabled (or deprecated management.health.probes.enabled) is set and not 'false', or otherwise when CloudPlatform.getActive(environment) is KUBERNETES or CLOUD_FOUNDRY ('running on Kubernetes' / 'running on Cloud Foundry'); else no match.
  source: 'spring-boot-actuator-autoconfigure-3.5.4.jar AvailabilityProbesAutoConfiguration$ProbesCondition.class (javap: ENABLED_PROPERTY, DEPRECATED_ENABLED_PROPERTY, CloudPlatform.getActive, condition messages) + additional metadata (probes.enabled defaultValue false)'
  version_basis: Spring Boot 3.5.4 bytecode
  confidence: high
- id: FD-H-006
  fact: CloudPlatform.KUBERNETES is detected from the system environment when both KUBERNETES_SERVICE_HOST and KUBERNETES_SERVICE_PORT are present (or a *_SERVICE_HOST/*_SERVICE_PORT pair matches); spring.main.cloud-platform can override detection. In an AKS pod these variables are normally injected by Kubernetes, so probe groups auto-enable without repository configuration.
  source: spring-boot-3.5.4.jar org/springframework/boot/cloud/CloudPlatform$6.class (javap constants KUBERNETES_SERVICE_HOST, KUBERNETES_SERVICE_PORT, _SERVICE_HOST, _SERVICE_PORT); spring-boot-3.5.4.jar additional metadata spring.main.cloud-platform. Kubernetes env injection = Kubernetes documentation (not repository evidence).
  version_basis: Spring Boot 3.5.4 bytecode
  confidence: high
- id: FD-H-007
  fact: When probes are enabled, AvailabilityProbesHealthEndpointGroups adds groups 'liveness' (member livenessState) and 'readiness' (member readinessState) only, served at {base}/actuator/health/liveness and /readiness; additional main-port paths /livez and /readyz are added only when management.endpoint.health.probes.add-additional-paths is true (default false).
  source: spring-boot-actuator-autoconfigure-3.5.4.jar AvailabilityProbesHealthEndpointGroups.class (javap strings liveness, /livez, livenessState, readiness, /readyz, readinessState); AvailabilityProbesHealthEndpointGroupsPostProcessor.class (reads management.endpoint.health.probes.add-additional-paths); additional metadata add-additional-paths defaultValue false
  version_basis: Spring Boot 3.5.4 bytecode + metadata
  confidence: high
- id: FD-H-008
  fact: livenessStateHealthIndicator and readinessStateHealthIndicator beans are registered by AvailabilityProbesAutoConfiguration when ProbesCondition matches (@ConditionalOnMissingBean by name), independent of management.health.livenessstate.enabled / readinessstate.enabled (both default false, which govern AvailabilityHealthContributorAutoConfiguration via @ConditionalOnBooleanProperty). These indicators report ApplicationAvailability state only; they do not call any dependency.
  source: spring-boot-actuator-autoconfigure-3.5.4.jar AvailabilityProbesAutoConfiguration.class and AvailabilityHealthContributorAutoConfiguration.class (javap annotations); additional metadata livenessstate/readinessstate enabled defaultValue false
  version_basis: Spring Boot 3.5.4 bytecode + metadata
  confidence: high
- id: FD-H-009
  fact: Boot's R2DBC health auto-configuration (ConnectionFactoryHealthContributorAutoConfiguration) requires @ConditionalOnClass(ConnectionFactory), @ConditionalOnBean(ConnectionFactory) and @ConditionalOnEnabledHealthIndicator("r2dbc"), and its r2dbcHealthContributor bean is @ConditionalOnMissingBean(name = {"r2dbcHealthIndicator", "r2dbcHealthContributor"}). The repository bean named r2dbcHealthIndicator (EV-H-016) therefore takes the place of Boot's ConnectionFactoryHealthIndicator. management.health.r2dbc.enabled has no metadata entry in 3.5.4; enablement follows management.health.defaults.enabled (default true) unless the key is set.
  source: spring-boot-actuator-autoconfigure-3.5.4.jar org/springframework/boot/actuate/autoconfigure/r2dbc/ConnectionFactoryHealthContributorAutoConfiguration.class (javap RuntimeVisibleAnnotations); metadata (management.health.r2dbc.enabled absent; management.health.defaults.enabled defaultValue true); ConditionalOnEnabledHealthIndicator fallback = Spring Boot reference documentation
  version_basis: Spring Boot 3.5.4 bytecode + metadata
  confidence: high
- id: FD-H-010
  fact: 'Reference only (not active because of FD-H-009): Boot''s ConnectionFactoryHealthIndicator adds detail ''database'' and validates with the configured validation query when present, otherwise Connection.validate(ValidationDepth.REMOTE).'
  source: 'spring-boot-actuator-3.5.4.jar org/springframework/boot/actuate/r2dbc/ConnectionFactoryHealthIndicator.class (javap: validate, validateWithQuery, validateWithConnectionValidation, ValidationDepth.REMOTE)'
  version_basis: Spring Boot 3.5.4 bytecode
  confidence: high
- id: FD-H-011
  fact: Health contributor IDs are bean names with a trailing 'healthindicator' / 'healthcontributor' suffix removed (case-insensitive). Bean r2dbcHealthIndicator becomes component 'r2dbc'; Spring Cloud Config bean clientConfigServerHealthIndicator becomes 'clientConfigServer'.
  source: 'spring-boot-actuator-3.5.4.jar org/springframework/boot/actuate/health/HealthContributorNameFactory.class (javap: toLowerCase, endsWith, substring, strings healthindicator / healthcontributor)'
  version_basis: Spring Boot 3.5.4 bytecode
  confidence: high
- id: FD-H-012
  fact: In a reactive application an imperative HealthIndicator is adapted by HealthIndicatorReactiveAdapter as Mono.fromCallable(delegate::health).subscribeOn(Schedulers.boundedElastic()); the adapter adds no timeout operator.
  source: 'spring-boot-actuator-3.5.4.jar org/springframework/boot/actuate/health/HealthIndicatorReactiveAdapter.class (javap health(): fromCallable, boundedElastic, subscribeOn, areturn)'
  version_basis: Spring Boot 3.5.4 bytecode
  confidence: high
- id: FD-H-013
  fact: Boot 3.5 exposes no general timeout property for health contributors. management.endpoint.health.logging.slow-indicator-threshold (default 10s) only logs a warning for slow indicators (HealthEndpointSupport compares elapsed time and calls Log.warn). Indicator-specific timeouts exist only for couchbase and elasticsearch.
  source: spring-boot-actuator-autoconfigure-3.5.4.jar metadata (management.endpoint.health.logging.slow-indicator-threshold defaultValue 10s; timeout keys only management.health.couchbase.timeout, management.health.elasticsearch.response-timeout); spring-boot-actuator-3.5.4.jar HealthEndpointSupport.class (slowIndicatorLoggingThreshold, Duration.compareTo, Log.warn)
  version_basis: Spring Boot 3.5.4 bytecode + metadata
  confidence: high
- id: FD-H-014
  fact: 'Default health contributors relevant to this classpath: diskSpace (management.health.diskspace.enabled default true, threshold 10MB) and ping (management.health.ping.enabled default true). management.health.db.enabled (default true) concerns JDBC DataSource indicators; no DataSource bean is defined in repository code.'
  source: spring-boot-actuator-autoconfigure-3.5.4.jar additional metadata; DiskSpaceHealthContributorAutoConfiguration.class (@ConditionalOnEnabledHealthIndicator diskspace); HealthContributorAutoConfiguration.class (pingHealthContributor @ConditionalOnEnabledHealthIndicator ping)
  version_basis: Spring Boot 3.5.4 bytecode + metadata
  confidence: high
- id: FD-H-015
  fact: 'Boot provides no cache health indicator: there is no management.health.*cache* key, and the only cache-related auto-configurations are CachesEndpointAutoConfiguration (caches endpoint, not in default web exposure) and CacheMetricsAutoConfiguration. The Caffeine Cache beans in this repository therefore contribute nothing to health.'
  source: spring-boot-actuator-autoconfigure-3.5.4.jar metadata (no cache health keys) + META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports (lines 7 and 56)
  version_basis: Spring Boot 3.5.4 artifact
  confidence: high
- id: FD-H-016
  fact: 'Default status aggregation order is DOWN, OUT_OF_SERVICE, UP, UNKNOWN: any DOWN component makes the aggregate DOWN, and UNKNOWN ranks below UP so it does not lower an otherwise UP aggregate. Default HTTP status mapping returns 503 for DOWN and OUT_OF_SERVICE and 200 otherwise.'
  source: spring-boot-actuator-3.5.4.jar SimpleStatusAggregator.class (javap static order DOWN, OUT_OF_SERVICE, UP, UNKNOWN); HTTP mapping = Spring Boot reference documentation
  version_basis: Spring Boot 3.5.4 bytecode (order); documentation (HTTP mapping)
  confidence: high
- id: FD-H-017
  fact: Spring Cloud Config client registers ConfigServerHealthIndicator (bean clientConfigServerHealthIndicator) in ConfigServerHealthIndicatorConfiguration, guarded by @ConditionalOnClass(HealthIndicator) and @ConditionalOnEnabledHealthIndicator("config") (property management.health.config.enabled, default from management.health.defaults.enabled=true). The key health.config.enabled has no metadata entry in 4.2.1 or 4.3.0. ConfigClientHealthProperties uses prefix health.config with timeToLive default Duration.ofMinutes(5).
  source: ~/.m2 spring-cloud-config-client-4.3.0.jar ConfigClientAutoConfiguration$ConfigServerHealthIndicatorConfiguration.class, ConfigClientHealthProperties.class (javap); spring-configuration-metadata.json of 4.3.0 and 4.2.1 (health.config.time-to-live 5m; health.config.enabled absent)
  version_basis: spring-cloud-config-client 4.3.0 / 4.2.1 artifacts; declared starter 4.1.1 is not cached; the resolved transitive version under BOM 2025.0.1 was not verified (cached 2025.0.0 BOM manages spring-cloud-config 4.3.0)
  confidence: medium
- id: FD-H-018
  fact: ConfigServerHealthIndicator.doHealthCheck makes no call to the Config Server. It reads local Environment property sources whose names start with 'configClient', 'bootstrapProperties-' or 'configserver:' (cached for health.config.time-to-live). It reports UP with detail propertySources when any are found, and UNKNOWN with detail error='no property sources located' when none are found. Combined with FD-H-016, a Config Server that was unreachable at startup yields UNKNOWN for this component, which does not lower an UP aggregate; later Config Server outages do not change it.
  source: spring-cloud-config-client-4.3.0.jar ConfigServerHealthIndicator.class (javap doHealthCheck, getPropertySource, isCacheStale, lambda name prefixes)
  version_basis: spring-cloud-config-client 4.3.0 bytecode; 4.1.1 not cached
  confidence: medium
- id: FD-H-019
  fact: spring.cloud.config.fail-fast defaults to false (startup continues without remote configuration when the Config Server is unreachable). Metadata lists request-connect-timeout and request-read-timeout with defaultValue 0; the effective field initializers were not verified from bytecode.
  source: spring-cloud-config-client-4.3.0.jar META-INF/spring-configuration-metadata.json
  version_basis: spring-cloud-config-client 4.3.0 metadata; 4.1.1 not cached
  confidence: medium
- id: FD-H-020
  fact: server.shutdown defaults to graceful in Spring Boot 3.5.x.
  source: spring-boot-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json (server.shutdown defaultValue graceful)
  version_basis: Spring Boot 3.5.4 metadata
  confidence: high
- id: FD-H-021
  fact: spring.lifecycle.timeout-per-shutdown-phase defaults to 30s; the graceful web server shutdown runs in WebServerGracefulShutdownLifecycle at SMART_LIFECYCLE_PHASE = 2147482623 (Integer.MAX_VALUE - 1024).
  source: spring-boot-autoconfigure-3.5.4.jar metadata (spring.lifecycle.timeout-per-shutdown-phase defaultValue 30s); spring-boot-3.5.4.jar org/springframework/boot/web/context/WebServerGracefulShutdownLifecycle.class (javap ConstantValue int 2147482623, stop -> WebServer.shutDownGracefully)
  version_basis: Spring Boot 3.5.4 bytecode + metadata
  confidence: high
- id: FD-H-022
  fact: ReactiveWebServerApplicationContext.doClose() publishes AvailabilityChangeEvent(ReadinessState.REFUSING_TRAFFIC) when the context is active, and only then calls super.doClose() (which stops lifecycle beans, including graceful web server shutdown), and finally destroys the web server.
  source: 'spring-boot-3.5.4.jar org/springframework/boot/web/reactive/context/ReactiveWebServerApplicationContext.class (javap doClose bytecode order: isActive, REFUSING_TRAFFIC, AvailabilityChangeEvent.publish, GenericReactiveWebApplicationContext.doClose, WebServer.destroy)'
  version_basis: Spring Boot 3.5.4 bytecode
  confidence: high
- id: FD-H-023
  fact: ApplicationAvailabilityAutoConfiguration always registers ApplicationAvailabilityBean (@ConditionalOnMissingBean ApplicationAvailability). Spring Boot sets LivenessState.CORRECT after context refresh and ReadinessState.ACCEPTING_TRAFFIC after application/command-line runners complete; @PostConstruct work that only calls subscribe() does not delay these transitions.
  source: spring-boot-autoconfigure-3.5.4.jar ApplicationAvailabilityAutoConfiguration.class (javap); state transition timing = Spring Boot reference documentation (Application Availability)
  version_basis: Spring Boot 3.5.4 bytecode (bean); documentation (timing)
  confidence: high
- id: FD-H-024
  fact: management.prometheus.metrics.export.enabled defaults to true (meter registry active when micrometer-registry-prometheus is present), but the prometheus web endpoint is outside the default exposure list (FD-H-001).
  source: spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json
  version_basis: Spring Boot 3.5.4 metadata
  confidence: high
- id: FD-H-025
  fact: management.endpoint.health.validate-group-membership defaults to true (startup fails if a configured health group names a contributor that does not exist); no health groups are configured in the repository.
  source: spring-boot-actuator-autoconfigure-3.5.4.jar additional metadata
  version_basis: Spring Boot 3.5.4 metadata
  confidence: high
- id: FD-H-026
  fact: Spring Cloud Context registers RefreshScopeHealthIndicator (bean refreshScopeHealthIndicator, component 'refreshScope') in RefreshEndpointAutoConfiguration, guarded by @ConditionalOnEnabledHealthIndicator("refresh") and @ConditionalOnClass(EndpointAutoConfiguration, Health). The RefreshScope bean comes from RefreshAutoConfiguration (spring.cloud.refresh.enabled). The repository uses @RefreshScope (EV-H-024).
  source: ~/.m2 spring-cloud-context-4.3.0.jar RefreshEndpointAutoConfiguration.class, RefreshAutoConfiguration.class, org/springframework/cloud/health/RefreshScopeHealthIndicator.class (javap annotations); AutoConfiguration.imports lines 3-4
  version_basis: spring-cloud-context 4.3.0 bytecode; the resolved version under the 4.1.1 starters + 2025.0.1 BOM was not verified
  confidence: medium
- id: FD-H-027
  fact: 'Spring Cloud Commons registers discovery health contributors when a DiscoveryClient / ReactiveDiscoveryClient bean exists (SimpleDiscoveryClientAutoConfiguration and SimpleReactiveDiscoveryClientAutoConfiguration are in its auto-configuration imports): DiscoveryClientHealthIndicator + DiscoveryCompositeHealthContributor (component ''discoveryComposite'') and ReactiveDiscoveryCompositeHealthContributor (component ''reactiveDiscoveryClients''), guarded by spring.cloud.discovery.client.health-indicator.enabled / composite-indicator.enabled. The blocking indicator reports ''Discovery Client not initialized'' (UNKNOWN) until a discovery-initialized event; no service registry is used in the repository. Whether these beans are created in this application was not verified at runtime.'
  source: ~/.m2 spring-cloud-commons-4.3.0.jar CommonsClientAutoConfiguration$DiscoveryLoadBalancerConfiguration.class, ReactiveCommonsClientAutoConfiguration$ReactiveDiscoveryLoadBalancerConfiguration.class, DiscoveryClientHealthIndicator.class, ConditionalOnDiscoveryHealthIndicatorEnabled.class (javap), AutoConfiguration.imports lines 1-6
  version_basis: spring-cloud-commons 4.3.0 bytecode; resolved version not verified
  confidence: medium
- id: FD-B-001
  fact: r2dbc-mssql 1.0.0.RELEASE MssqlConnectionConfiguration.DEFAULT_CONNECT_TIMEOUT is Duration.ofSeconds(30); it applies unless the connection URL or options carry connectTimeout.
  source: ~/.m2 io/r2dbc/r2dbc-mssql/1.0.0.RELEASE jar (javap, topic B research section 3)
  version_basis: r2dbc-mssql 1.0.0.RELEASE (declared version)
  confidence: high
- id: FD-B-002
  fact: 'r2dbc-pool 1.0.0.RELEASE ConnectionPoolConfiguration builder defaults: validationDepth LOCAL, no validationQuery, maxValidationTime NO_TIMEOUT.'
  source: ~/.m2 io/r2dbc/r2dbc-pool/1.0.0.RELEASE jar (javap, topic B research section 3)
  version_basis: r2dbc-pool 1.0.0.RELEASE (declared version)
  confidence: high
- id: FD-B-003
  fact: r2dbc-pool 1.0.0.RELEASE backgroundEvictionInterval builder field default is NO_TIMEOUT and the builder applies library defaults at build time; the effective background eviction behavior for this configuration was not verified.
  source: ~/.m2 io/r2dbc/r2dbc-pool/1.0.0.RELEASE jar (javap, topic B research section 3)
  version_basis: r2dbc-pool 1.0.0.RELEASE (declared version)
  confidence: medium
```

## Evaluation Handoff Contract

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
  inventory_artifact: .copilot-tracking/research/2026-11-19/ocrr-refund-qualification-research.md
  handoff_summary_path: .copilot-tracking/research/handoffs/01-inventory-summary.yml
  dependency_standards_to_load: [azure-sql, jvm-runtime, aks-istio]
  assessment_domain_standards_to_load: []
  health_emphasis_section: "## Health and Traffic Eligibility / ### Health and Probe Inventory (health_probe_controls_for_step2)"
  server_delivered_keys_not_assessed: [db.url, db.username, db.password]
  customer_stated_facts_are_repository_evidence: false
  next_command: "/02-findings runDate=2026-11-19 taskSlug=ocrr-refund-qualification"
```
