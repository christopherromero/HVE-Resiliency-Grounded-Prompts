<!-- markdownlint-disable-file -->
# Topic G: Health Checks, Probes, Traffic Eligibility, and Graceful Shutdown (meitem-service)

Step 1 inventory topic document. Discovery only: this document records repository facts, library metadata facts, derived paths (labeled derived), evidence gaps, and uncertainties. It contains no evaluation of controls. The user emphasized health checks and probes; this document feeds `### Health and Probe Inventory` under `## Health and Traffic Eligibility` and the `health_probe_controls_for_step2` catalog.

## Scope and Scan Basis

Repository root `source/` (Spring Boot service meitem-service, Java 17). Production code root `source/src/main/java/com/albertsons/meitem`. Scans used `os.walk` with exclusions `.git`, `build`, `.gradle`, `target`, `out`, `bin`, because workspace search tools honor `source/.gitignore` and hide `*.properties` and `*.xml`. Java scans stripped comments first. Disabled-domain files (Dockerfile, Jenkinsfile, Actionsfile/*, .github/workflows/*, Scripts/deploy_status_check.sh, apim/**) were treated as presence-only; no probe path, port, or JVM flag was derived from them.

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

## Actuator Presence and Version

The actuator starter is declared without a version and is managed by the Spring Boot 3.3.4 plugin BOM (EV-G-001, EV-G-002, EV-G-003). `spring-boot-actuator-autoconfigure` is also declared directly at 3.3.11 (EV-G-004). The cached 3.3.11 POM declares dependencies on `spring-boot`, `spring-boot-actuator`, and `spring-boot-autoconfigure` 3.3.11. Gradle conflict resolution normally selects the highest requested version, and the dependency-management plugin honors a direct version declaration, but no lockfile, build output, or Gradle module cache for these modules exists, so the resolved module set (all 3.3.4, all 3.3.11, or mixed) is unproven (UNC-G-001, EG-G-003). The cached Maven repository holds only POM files for 3.3.8 and 3.3.11, so 3.3.x configuration metadata could not be read; bracketing jars 3.2.0 and 3.4.12 were read instead (UNC-G-002).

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

## Library Metadata Basis

Library metadata facts are library evidence, not repository evidence. They come from `META-INF/spring-configuration-metadata.json` and class constant strings in cached jars of Spring Boot 3.2.0 and 3.4.12, which bracket the 3.3.x line. For every key used by this repository, both bracketing versions agree except `server.shutdown` (3.2.0 `immediate`, 3.4.12 `graceful`) and the SSL health key (absent in 3.2.0). Boot 3.4 documented the change of the `server.shutdown` default to graceful, so the 3.3.x default is recorded as `immediate` with medium confidence (UNC-G-003).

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

## Health and Probe Inventory (draft for composer)

Management endpoints share port 8080 and the `/item` servlet context with business traffic (EV-G-014, EV-G-015). Probe groups are enabled through the deprecated alias `management.health.probes.enabled` (EV-G-019), which the probes condition in both bracketing versions still reads (LM-G-001, LM-G-020). No custom health group exists, so liveness contains only `livenessState` and readiness contains only `readinessState` (LM-G-021). MongoDB participates only in the aggregate `/health` result through a composite contributor over the two `MongoTemplate` beans (EV-G-040, EV-G-041, LM-G-024). The `show-details` and `status.http-mapping` keys are declared under `management.health.*`, a prefix that is not bound in either bracketing version (EV-G-016, EV-G-020, LM-G-004, LM-G-006). A custom `/health/jdbc` controller checks Db2 outside the actuator (EV-G-035). `server.shutdown` and `spring.lifecycle.timeout-per-shutdown-phase` are absent from all repository configuration (EV-G-014).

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

## Health Control Catalog for Step 2

Controls whose subject includes health endpoints, liveness, readiness, startup, traffic eligibility, readiness withdrawal, graceful shutdown or drain, dependency health participation, health bounds, or probe and health exposure. Titles are verbatim from the standards. Each control ID and line was verified by script against the standard file (front matter `- id:` line, or the body heading line for body-defined controls). Standard activation is not decided here; Step 2 applies only the controls of activated standards. No evaluation or status is recorded.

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
```

## Evidence

All ranges and symbols were verified by script against raw file lines (CRLF normalized). Paths are workspace-relative.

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

## Evidence Gaps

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

## Uncertainties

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

## Composer Notes

```yaml
composer_notes_G:
- 'Place health_and_probe_inventory under ## Health and Traffic Eligibility as ### Health and Probe Inventory; keep health_probe_controls_for_step2 and health_probe_controls_summary in the Evaluation Handoff Contract or a linked block.'
- Derived paths (/item/management/health, /liveness, /readiness, /item/health/jdbc) are derived from configuration, not observed at runtime.
- library_metadata_facts are library evidence with jar paths outside the workspace; keep them separate from repository evidence.
- management.metrics.export.prometheus.* keys are error-level deprecated in both bracketing versions (LM-G-010, LM-G-011); the observability topic may reuse these facts.
- MongoTemplate bean names (mongoTemplate, mongoTemplateSecondary) and the Togglz MongoStateRepository on the secondary client overlap with the data topic; reuse topic C binding IDs where they exist.
- ExecutorConfig and AsyncConfig drain facts overlap with the lifecycle topic; this document cites them only for shutdown drain.
- 'GLB and AKS-ISTIO controls are listed for completeness; their activation follows topic A standard resolution (approved context: aks-istio optional, appgateway-glb not_expected).'
- KAFKA-AA-004 and KAFKA-DI-011 apply only to their named Kafka scenarios; the scenario is resolved by topic D.
- EG-G-001 is the required external probe gap for the health emphasis; no deployed probe state is inferred.
```
