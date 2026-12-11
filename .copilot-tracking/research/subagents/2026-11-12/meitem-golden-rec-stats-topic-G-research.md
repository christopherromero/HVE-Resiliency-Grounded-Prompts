<!-- markdownlint-disable-file -->
# Topic G Research: Health Checks, Probes, Actuator, and Graceful Shutdown

## Research Scope

Step 1 inventory topic G for meitem-golden-rec-stats (MSP Golden Record Dashboard). Discovery only. Inputs: prompts/01-create-inventory-hve-task-researcher.prompt.md, .github/copilot-instructions.md, application-context/application-architecture-context.yml, grounding/master/springboot-aks-active-active-master.md, grounding/dependencies (jvm-runtime-resiliency, springboot-mongodb, springboot-confluent-kafka, springboot-http-client, springboot-aks-istio, plus health-related controls of other dependency files), grounding/registry/dependency-standard-registry.yml, source/ (os.walk, excluding build output), and cached Spring Boot jars read with Python zipfile. Every evidence range was resolved by script and checked for its symbol; first and last lines were dumped for review.

```yaml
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

## Research Questions

```yaml
questions:
- Which actuator version, exposure, base path, port, and derived health URLs apply?
- Which management keys are bound, unbound, or deprecated aliases in the cached Boot metadata, and what defaults apply?
- Which health contributors register for this classpath and bean set, and which groups contain them?
- Which custom health types or health-like endpoints exist, and which health-named classes are business code?
- Which used shared services have health coverage, in which group?
- How does security and the session filter treat management paths?
- What graceful shutdown and readiness withdrawal behavior applies, and which application hooks exist?
- Which startup work runs before or after readiness?
- Which health-related tests exist?
- Which grounding controls address health, probes, startup, shutdown, and traffic eligibility?
```

## Health and Probe Inventory

### Actuator Dependency

```yaml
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
```

### Management Configuration

Line numbers come from yaml.compose over application.yml. Binding status comes from the cached Boot metadata (LM-G records).

```yaml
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
```

### Derived Health Endpoints and Effective Settings

```yaml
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
```

### Library Metadata Facts

Read from META-INF metadata and class constant pools of the cached jars; never assumed.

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

### Health Contributors and Probe Groups

```yaml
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
```

### Custom Health Types and Health-Like Endpoints

```yaml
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
```

### Per-Dependency Health Coverage

```yaml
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
```

### Security and Filters on Management Paths

```yaml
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
```

### Graceful Shutdown and Readiness Withdrawal

```yaml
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
```

### Startup Work and Readiness Gating

```yaml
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
```

### Health-Related Tests

```yaml
health_related_tests:
  java_test_classes: 0
  basis: os.walk of source/src/test finds only resources/application-test.yml
  evidence_refs:
  - EV-G-010
  - EV-G-021
```

### Disabled-Domain Presence

```yaml
disabled_domain_presence:
  files:
  - source/Dockerfile
  - source/Actionsfile/* (15 environment files)
  - source/.github/workflows/* (5 files)
  - source/Scripts/deploy_status_check.sh
  probe_token_scan: no livenessProbe, readinessProbe, startupProbe, HEALTHCHECK, terminationGracePeriod, or preStop token in any of these files
  content_use: presence only (container_build, cicd_pipeline, deployment_configuration disabled)
```

### Evidence Gaps

```yaml
evidence_gaps:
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

### Uncertainties

```yaml
uncertainties:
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

## Health Probe Controls for Step 2

Catalog parsed by script from front matter control lists and body headings (CRLF normalized). The loadable catalog covers the master and the dependency standards named for this topic; the second list flags health-related controls of other standards with a load note so the composer can annotate load status from the governance topic resolution.

```yaml
health_probe_controls_for_step2:
  counts:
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
```

## Evidence Register

```yaml
evidence:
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

## Items for the Composer

```yaml
composer_items:
- Place health_and_probe_inventory under Health and Traffic Eligibility; shutdown and startup blocks under Lifecycle and Recovery.
- management.endpoints.health.* keys (show-details, diskspace, status http-mapping) are unbound; effective show-details is never and effective status mapping is the Boot default (LM-G-005, LM-G-006, LM-G-007).
- Probes are enabled only through the deprecated alias management.health.probes.enabled, which ProbesCondition still reads in 3.4.12 and 3.5.4 (LM-G-009).
- Readiness and liveness groups contain only readinessState and livenessState; Mongo (2-member composite), mail, and conditional db indicators are aggregate-only; Kafka and HTTP targets have no indicator.
- server.shutdown and spring.lifecycle.timeout-per-shutdown-phase are absent; effective graceful and 30s come from bracketing metadata (3.4.13 not cached).
- The mail indicator is always registered because spring.mail.host has a non-empty default.
- Health-claims classes and endpoints are business nutrition code, not health checks.
- EG-G-001 (external probe and termination settings) is the primary external gap for probe controls.
- The other_standard_health_controls list needs load-status annotation from the governance topic standard_resolution (appgateway-glb and apim out_of_scope; keyvault resolution; deployment and container domains disabled).
- No secrets are quoted; application-test.yml and application-local.yml.example contain credential values and are cited by line only.
```

## Clarifying Questions

```yaml
clarifying_questions:
- Which per-environment values apply for SIMS_DB2_ENABLED and MAIL_SMTP_HOST (they decide the db and mail indicators)?
- Where are the Helm values that define probe paths, terminationGracePeriodSeconds, and preStop for each region?
```
