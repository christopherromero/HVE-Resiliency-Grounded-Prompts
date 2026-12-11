<!-- markdownlint-disable-file -->
# Topic B Research: Build, Runtime, Configuration, Security and Session, Observability, JVM

## Scope and Method

Topic B of the Step 1 inventory for meitem-golden-rec-stats (MSP Golden Record Dashboard, repository root source/). Discovery only. Sources: source/build.gradle, source/settings.gradle, source/gradle/wrapper/gradle-wrapper.properties, source/libs/*.jar (zip manifests and SHA-256), source/.gitignore, all 60 main Java files, the main resources (application.yml, application-local.yml.example, additional metadata JSON, templates, static), source/src/main/wro/*, and source/src/test/resources/application-test.yml (keys and line numbers only; 0 test Java files exist). Every evidence range and symbol was resolved by anchor and checked by script against raw file lines; YAML key lines come from yaml.compose node marks; library usage counts come from a script scan of main Java import and usage lines. Spring Boot property binding was checked against META-INF/spring-configuration-metadata.json in cached spring-boot, spring-boot-autoconfigure and spring-boot-actuator-autoconfigure jars (3.4.12 and 3.5.4) in ~/.m2; the declared Boot 3.4.13 artifacts are not cached and no Gradle cache exists. Gradle was not run and no network access was used. Disabled-domain files (Dockerfile, run.sh, Scripts/deploy_status_check.sh, Actionsfile/*, .github/workflows/*) were classified only and their content is not inventoried. Credential values are never reproduced.

## Research Questions

- Build plugins, Java level, every declared dependency, divergence from the Boot BOM, local jars in source/libs.
- Application profile scalars and main-class annotations.
- Configuration key inventory with provenance, environment variable names and Spring Boot binding status; framework defaults for absent keys.
- Security filter chain, permitAll paths, CSRF, session store and session timeout.
- Logging configuration, logger usage, correlation context, metrics and agent jars.
- JVM runtime facts in enabled domains (container awareness, heap, GC, threads, shutdown).
- Secret sources (environment variable names only) and Key Vault client presence.
- OpenAPI, FreeMarker and static resources.
- Historical PCF references in topic B files.

## Build and Runtime Declarations

Single Gradle 8.9 project (rootProject meitem-goldenrec-stats) using the Spring Boot plugin 3.4.13 with io.spring.dependency-management 1.1.4 and Java 17 source/target compatibility. Several dependencies carry explicit versions that differ from the Boot-managed line. The 3.4.13 BOM is not cached, so managed values are bracketed with every cached 3.4.x BOM (3.4.0 through 3.4.12) and the 3.5.0 BOM.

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

## Library Usage

Classification uses production main-code evidence only (import or usage lines found by script, plus Spring configuration binding). Mongo, Kafka, DB2, mail and HTTP classifications are preliminary; the owning topics confirm them. Registry activation decisions remain with topic A and the composer.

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

## Application Profile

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

## Configuration Key Inventory

application.yml is the only production configuration file. No profile-specific application-{profile}.yml, bootstrap file, .properties configuration, logback or log4j file exists under source/ (filesystem walk, not workspace search). Keys with a ${VAR:default} placeholder are repo_owned (the repository default applies when the variable is unset); keys with ${VAR} and no default are unresolved. Credential-shaped values are redacted.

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
configuration_entries_B:
- {id: CFG-B-001, key: server.servlet.context-path, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 3, end_line: 3, status: exact}, value: /msp-golden-record, source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-025}
- {id: CFG-B-002, key: server.port, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 4, end_line: 4, status: exact}, value: '8080', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default 8080) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-025}
- {id: CFG-B-003, key: spring.profiles.active, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 7, end_line: 7, status: exact}, value: '${SPRING_PROFILES_ACTIVE:}', source_form: env_placeholder_with_empty_default, env_var: SPRING_PROFILES_ACTIVE, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-026}
- {id: CFG-B-004, key: spring.application.name, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 9, end_line: 9, status: exact}, value: meitem-golden-rec-stats, source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-027}
- {id: CFG-B-005, key: spring.session.store-type, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 11, end_line: 11, status: exact}, value: mongodb, source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-028}
- {id: CFG-B-006, key: spring.session.timeout, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 12, end_line: 12, status: exact}, value: 30m, source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-028}
- {id: CFG-B-007, key: spring.session.mongodb.collection-name, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 14, end_line: 14, status: exact}, value: user_sessions, source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default "sessions") in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-028}
- {id: CFG-B-008, key: spring.security.user.name, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 17, end_line: 17, status: exact}, value: redacted; placeholder SPRING_SECURITY_USER_NAME with a literal default, source_form: env_placeholder_with_default, env_var: SPRING_SECURITY_USER_NAME, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default "user") in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-029}
- {id: CFG-B-009, key: spring.security.user.password, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 18, end_line: 18, status: exact}, value: redacted; placeholder SPRING_SECURITY_USER_PASSWORD with a literal default, source_form: env_placeholder_with_default, env_var: SPRING_SECURITY_USER_PASSWORD, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-029}
- {id: CFG-B-010, key: spring.mail.host, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 20, end_line: 20, status: exact}, value: '${MAIL_SMTP_HOST:mailrouter.safeway.com}', source_form: env_placeholder_with_default, env_var: MAIL_SMTP_HOST, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-030}
- {id: CFG-B-011, key: spring.mail.port, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 21, end_line: 21, status: exact}, value: '${MAIL_SMTP_PORT:25}', source_form: env_placeholder_with_default, env_var: MAIL_SMTP_PORT, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-030}
- {id: CFG-B-012, key: spring.mail.username, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 22, end_line: 22, status: exact}, value: redacted; placeholder MAIL_SMTP_USERNAME with a literal default, source_form: env_placeholder_with_default, env_var: MAIL_SMTP_USERNAME, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-030}
- {id: CFG-B-013, key: spring.mail.password, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 23, end_line: 23, status: exact}, value: redacted; placeholder MAIL_SMTP_PASSWORD with empty default, source_form: env_placeholder_with_empty_default, env_var: MAIL_SMTP_PASSWORD, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-autoconfigure, default null) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-030}
- {id: CFG-B-014, key: spring.mail.properties.mail.smtp.auth, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 25, end_line: 25, status: exact}, value: '${MAIL_SMTP_AUTH:false}', source_form: env_placeholder_with_default, env_var: MAIL_SMTP_AUTH, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: map entry under spring.mail.properties in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-030}
- {id: CFG-B-015, key: spring.mail.properties.mail.smtp.starttls.enable, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 26, end_line: 26, status: exact}, value: '${MAIL_SMTP_STARTTLS:false}', source_form: env_placeholder_with_default, env_var: MAIL_SMTP_STARTTLS, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: map entry under spring.mail.properties in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-030}
- {id: CFG-B-016, key: spring.mail.properties.mail.smtp.connectiontimeout, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 27, end_line: 27, status: exact}, value: '5000', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: map entry under spring.mail.properties in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-030}
- {id: CFG-B-017, key: spring.mail.properties.mail.smtp.timeout, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 28, end_line: 28, status: exact}, value: '5000', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: map entry under spring.mail.properties in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-030}
- {id: CFG-B-018, key: meitemgoldenrecord.mongodb.urlPrefix, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 32, end_line: 32, status: exact}, value: '${MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX}', source_form: env_placeholder_without_default, env_var: MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemGoldenRecordPropertiesConfig, reader_evidence_refs: [EV-B-103], overridden_values: [], evidence_ref: EV-B-031}
- {id: CFG-B-019, key: meitemgoldenrecord.mongodb.database, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 33, end_line: 33, status: exact}, value: '${MEITEM_GOLDENRECORD_MONGODB_DBNAME}', source_form: env_placeholder_without_default, env_var: MEITEM_GOLDENRECORD_MONGODB_DBNAME, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemGoldenRecordPropertiesConfig, reader_evidence_refs: [EV-B-103], overridden_values: [], evidence_ref: EV-B-031}
- {id: CFG-B-020, key: meitemgoldenrecord.mongodb.host, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 34, end_line: 34, status: exact}, value: '${MEITEM_GOLDENRECORD_MONGODB_HOST}', source_form: env_placeholder_without_default, env_var: MEITEM_GOLDENRECORD_MONGODB_HOST, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemGoldenRecordPropertiesConfig, reader_evidence_refs: [EV-B-103], overridden_values: [], evidence_ref: EV-B-031}
- {id: CFG-B-021, key: meitemgoldenrecord.mongodb.username, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 35, end_line: 35, status: exact}, value: redacted; placeholder MEITEM_GOLDENRECORD_MONGODB_USER_NAME, source_form: env_placeholder_without_default, env_var: MEITEM_GOLDENRECORD_MONGODB_USER_NAME, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemGoldenRecordPropertiesConfig, reader_evidence_refs: [EV-B-103], overridden_values: [], evidence_ref: EV-B-031}
- {id: CFG-B-022, key: meitemgoldenrecord.mongodb.password, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 36, end_line: 36, status: exact}, value: redacted; placeholder MEITEM_GOLDENRECORD_MONGODB_PWD, source_form: env_placeholder_without_default, env_var: MEITEM_GOLDENRECORD_MONGODB_PWD, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemGoldenRecordPropertiesConfig, reader_evidence_refs: [EV-B-103], overridden_values: [], evidence_ref: EV-B-031}
- {id: CFG-B-023, key: mongo-collection, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 37, end_line: 37, status: exact}, value: gr_goldenitemrecord, source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: no main-code reader found by script, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-032}
- {id: CFG-B-024, key: report.email.from, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 41, end_line: 41, status: exact}, value: '${REPORT_EMAIL_FROM:noreply@albertsons.com}', source_form: env_placeholder_with_default, env_var: REPORT_EMAIL_FROM, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: EmailReportService @Value, reader_evidence_refs: [EV-B-095], overridden_values: [], evidence_ref: EV-B-033}
- {id: CFG-B-025, key: report.email.enabled, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 42, end_line: 42, status: exact}, value: '${REPORT_EMAIL_ENABLED:true}', source_form: env_placeholder_with_default, env_var: REPORT_EMAIL_ENABLED, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: no main-code reader found by script, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-033}
- {id: CFG-B-026, key: simsdb2.enabled, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 45, end_line: 45, status: exact}, value: '${SIMS_DB2_ENABLED:false}', source_form: env_placeholder_with_default, env_var: SIMS_DB2_ENABLED, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: SimsDb2PropertiesConfig, reader_evidence_refs: [EV-B-105], overridden_values: [], evidence_ref: EV-B-034}
- {id: CFG-B-027, key: simsdb2.url, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 46, end_line: 46, status: exact}, value: '${SIMS_DB2_URL:}', source_form: env_placeholder_with_empty_default, env_var: SIMS_DB2_URL, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: SimsDb2PropertiesConfig, reader_evidence_refs: [EV-B-105], overridden_values: [], evidence_ref: EV-B-034}
- {id: CFG-B-028, key: simsdb2.username, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 47, end_line: 47, status: exact}, value: redacted; placeholder SIMS_DB2_USERNAME with empty default, source_form: env_placeholder_with_empty_default, env_var: SIMS_DB2_USERNAME, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: SimsDb2PropertiesConfig, reader_evidence_refs: [EV-B-105], overridden_values: [], evidence_ref: EV-B-034}
- {id: CFG-B-029, key: simsdb2.password, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 48, end_line: 48, status: exact}, value: redacted; placeholder SIMS_DB2_PASSWORD with empty default, source_form: env_placeholder_with_empty_default, env_var: SIMS_DB2_PASSWORD, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: SimsDb2PropertiesConfig, reader_evidence_refs: [EV-B-105], overridden_values: [], evidence_ref: EV-B-034}
- {id: CFG-B-030, key: meitemdev.mongodb.urlPrefix, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 52, end_line: 52, status: exact}, value: '${MEITEM_SOURCE_MONGODB_URL_PREFIX}', source_form: env_placeholder_without_default, env_var: MEITEM_SOURCE_MONGODB_URL_PREFIX, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemDevPropertiesConfig, reader_evidence_refs: [EV-B-104], overridden_values: [], evidence_ref: EV-B-035}
- {id: CFG-B-031, key: meitemdev.mongodb.database, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 53, end_line: 53, status: exact}, value: '${MEITEM_SOURCE_MONGODB_DBNAME}', source_form: env_placeholder_without_default, env_var: MEITEM_SOURCE_MONGODB_DBNAME, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemDevPropertiesConfig, reader_evidence_refs: [EV-B-104], overridden_values: [], evidence_ref: EV-B-035}
- {id: CFG-B-032, key: meitemdev.mongodb.host, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 54, end_line: 54, status: exact}, value: '${MEITEM_SOURCE_MONGODB_HOST}', source_form: env_placeholder_without_default, env_var: MEITEM_SOURCE_MONGODB_HOST, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemDevPropertiesConfig, reader_evidence_refs: [EV-B-104], overridden_values: [], evidence_ref: EV-B-035}
- {id: CFG-B-033, key: meitemdev.mongodb.username, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 55, end_line: 55, status: exact}, value: redacted; placeholder MEITEM_SOURCE_MONGODB_USER_NAME, source_form: env_placeholder_without_default, env_var: MEITEM_SOURCE_MONGODB_USER_NAME, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemDevPropertiesConfig, reader_evidence_refs: [EV-B-104], overridden_values: [], evidence_ref: EV-B-035}
- {id: CFG-B-034, key: meitemdev.mongodb.password, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 56, end_line: 56, status: exact}, value: redacted; placeholder MEITEM_SOURCE_MONGODB_PWD, source_form: env_placeholder_without_default, env_var: MEITEM_SOURCE_MONGODB_PWD, provenance: unresolved, source_id: not_applicable, binding: application property, reader: MeitemDevPropertiesConfig, reader_evidence_refs: [EV-B-104], overridden_values: [], evidence_ref: EV-B-035}
- {id: CFG-B-035, key: goldenrecord.publish.base-url, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 63, end_line: 63, status: exact}, value: '${GOLDENRECORD_PUBLISH_BASE_URL:https://meitem.dev.westus.aks.az.albertsons.com}', source_form: env_placeholder_with_default, env_var: GOLDENRECORD_PUBLISH_BASE_URL, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: GoldenRecordPublishConfig, reader_evidence_refs: [EV-B-101], overridden_values: [], evidence_ref: EV-B-036}
- {id: CFG-B-036, key: goldenrecord.publish.context-path, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 64, end_line: 64, status: exact}, value: '${GOLDENRECORD_PUBLISH_CONTEXT_PATH:/enterpriseomniitem/itemgoldenrecord}', source_form: env_placeholder_with_default, env_var: GOLDENRECORD_PUBLISH_CONTEXT_PATH, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: GoldenRecordPublishConfig, reader_evidence_refs: [EV-B-101], overridden_values: [], evidence_ref: EV-B-036}
- {id: CFG-B-037, key: eg.auth.egTokenGenerationUrl, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 68, end_line: 68, status: exact}, value: '${EG_TOKEN_GENERATION_URL:}', source_form: env_placeholder_with_empty_default, env_var: EG_TOKEN_GENERATION_URL, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: LegacyEgAuthConfig, reader_evidence_refs: [EV-B-102], overridden_values: [], evidence_ref: EV-B-037}
- {id: CFG-B-038, key: eg.auth.egTokenClientId, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 69, end_line: 69, status: exact}, value: redacted; placeholder EG_TOKEN_CLIENT_ID with empty default, source_form: env_placeholder_with_empty_default, env_var: EG_TOKEN_CLIENT_ID, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: LegacyEgAuthConfig, reader_evidence_refs: [EV-B-102], overridden_values: [], evidence_ref: EV-B-037}
- {id: CFG-B-039, key: eg.auth.egTokenClientSecret, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 70, end_line: 70, status: exact}, value: redacted; placeholder EG_TOKEN_CLIENT_SECRET with empty default, source_form: env_placeholder_with_empty_default, env_var: EG_TOKEN_CLIENT_SECRET, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: LegacyEgAuthConfig, reader_evidence_refs: [EV-B-102], overridden_values: [], evidence_ref: EV-B-037}
- {id: CFG-B-040, key: kafka.connection.bootstrap-servers, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 75, end_line: 75, status: exact}, value: '${KAFKA_BOOTSTRAP_SERVERS}', source_form: env_placeholder_without_default, env_var: KAFKA_BOOTSTRAP_SERVERS, provenance: unresolved, source_id: not_applicable, binding: application property, reader: KafkaConnectionConfig, reader_evidence_refs: [EV-B-100], overridden_values: [], evidence_ref: EV-B-038}
- {id: CFG-B-041, key: kafka.connection.sasl-mechanism, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 76, end_line: 76, status: exact}, value: '${KAFKA_SASL_MECHANISM:SCRAM-SHA-512}', source_form: env_placeholder_with_default, env_var: KAFKA_SASL_MECHANISM, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: KafkaConnectionConfig, reader_evidence_refs: [EV-B-100], overridden_values: [], evidence_ref: EV-B-038}
- {id: CFG-B-042, key: kafka.connection.security-protocol, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 77, end_line: 77, status: exact}, value: '${KAFKA_SECURITY_PROTOCOL:SASL_SSL}', source_form: env_placeholder_with_default, env_var: KAFKA_SECURITY_PROTOCOL, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: KafkaConnectionConfig, reader_evidence_refs: [EV-B-100], overridden_values: [], evidence_ref: EV-B-038}
- {id: CFG-B-043, key: kafka.connection.username, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 78, end_line: 78, status: exact}, value: redacted; placeholder KAFKA_USERNAME, source_form: env_placeholder_without_default, env_var: KAFKA_USERNAME, provenance: unresolved, source_id: not_applicable, binding: application property, reader: KafkaConnectionConfig, reader_evidence_refs: [EV-B-100], overridden_values: [], evidence_ref: EV-B-038}
- {id: CFG-B-044, key: kafka.connection.password, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 79, end_line: 79, status: exact}, value: redacted; placeholder KAFKA_PASSWORD, source_form: env_placeholder_without_default, env_var: KAFKA_PASSWORD, provenance: unresolved, source_id: not_applicable, binding: application property, reader: KafkaConnectionConfig, reader_evidence_refs: [EV-B-100], overridden_values: [], evidence_ref: EV-B-038}
- {id: CFG-B-045, key: kafka.connection.topic.golden-publish-cdc, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 81, end_line: 81, status: exact}, value: '${GOLDEN_PUBLISH_CDC_TOPIC}', source_form: env_placeholder_without_default, env_var: GOLDEN_PUBLISH_CDC_TOPIC, provenance: unresolved, source_id: not_applicable, binding: application property, reader: KafkaMessageCountService @Value, reader_evidence_refs: [EV-B-096], overridden_values: [], evidence_ref: EV-B-038}
- {id: CFG-B-046, key: legacy.attributes.path, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 86, end_line: 86, status: exact}, value: 'classpath:GRAttributesFromLegacyEG.xlsx', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: application property, reader: LegacyEGAttributesService @Value, reader_evidence_refs: [EV-B-097], overridden_values: [], evidence_ref: EV-B-039}
- {id: CFG-B-047, key: management.endpoints.web.exposure.include, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 92, end_line: 92, status: exact}, value: '[health, info, prometheus, metrics]', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-actuator-autoconfigure, default ["health"]) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-040}
- {id: CFG-B-048, key: management.endpoints.web.base-path, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 93, end_line: 93, status: exact}, value: /management, source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-actuator-autoconfigure, default "/actuator") in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-040}
- {id: CFG-B-049, key: management.endpoints.health.show-details, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 95, end_line: 95, status: exact}, value: always, source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-041}
- {id: CFG-B-050, key: management.endpoints.health.diskspace.enabled, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 97, end_line: 97, status: exact}, value: 'false', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-041}
- {id: CFG-B-051, key: management.endpoints.health.status.http-mapping.UP, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 100, end_line: 100, status: exact}, value: '200', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-041}
- {id: CFG-B-052, key: management.endpoints.health.status.http-mapping.UNKNOWN, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 101, end_line: 101, status: exact}, value: '400', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-041}
- {id: CFG-B-053, key: management.endpoints.health.status.http-mapping.DOWN, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 102, end_line: 102, status: exact}, value: '500', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-041}
- {id: CFG-B-054, key: management.endpoints.health.status.http-mapping.OUT_OF_SERVICE, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 103, end_line: 103, status: exact}, value: '503', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: unbound (no metadata entry) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-041}
- {id: CFG-B-055, key: management.info.env.enabled, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 106, end_line: 106, status: exact}, value: 'true', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-actuator-autoconfigure, default false) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-042}
- {id: CFG-B-056, key: management.health.diskspace.enabled, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 109, end_line: 109, status: exact}, value: 'false', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: bound (spring-boot-actuator-autoconfigure, default true) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-043}
- {id: CFG-B-057, key: management.health.probes.enabled, winning_file: source/src/main/resources/application.yml, winning_line_range: {start_line: 111, end_line: 111, status: exact}, value: 'true', source_form: literal, env_var: none, provenance: repo_owned, source_id: not_applicable, binding: 'spring boot property: deprecated alias bound (spring-boot-actuator-autoconfigure, default false, replacement management.endpoint.health.probes.enabled) in 3.4.12 and 3.5.4 metadata', reader: spring boot auto-configuration, reader_evidence_refs: [], overridden_values: [], evidence_ref: EV-B-043}
```

```yaml
key_counts_by_provenance_B:
  repo_owned: 43
  config_server_local_equivalent: 0
  unresolved: 14
  total_leaf_keys: 57
```

Notable binding facts (Spring Boot metadata, not execution):

- spring.session.store-type has no metadata entry in Boot 3.4.12 or 3.5.4 (the property was removed in Boot 3.0); the store is selected by classpath auto-configuration (UNC-B-002).
- spring.session.timeout (30m) and spring.session.mongodb.collection-name (user_sessions; framework default sessions) are bound.
- management.endpoints.health.show-details, management.endpoints.health.diskspace.enabled and management.endpoints.health.status.http-mapping.* have no metadata entry (the bound names live under management.endpoint.health and management.health); topic G owns the health interpretation.
- management.health.probes.enabled is a deprecated alias bound in metadata (replacement management.endpoint.health.probes.enabled).
- spring.mail.properties.* entries are free-form map entries passed to JavaMail; mail.smtp.connectiontimeout and mail.smtp.timeout are 5000 ms; no mail.smtp.writetimeout is set.
- report.email.enabled and mongo-collection have no main-code reader (script search for the key text and @Value/@ConfigurationProperties prefixes).
- kafka.connection.topic.golden-publish-cdc is read by an @Value without an inline default and its YAML value is ${GOLDEN_PUBLISH_CDC_TOPIC} without a default (UNC-B-007).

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

## Security and Session Configuration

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

## JVM Runtime Facts

Repository-owned application configuration and main code only. The runtime image, JDK, heap, GC, container flags and agent attachment are outside enabled domains (EG-B-003).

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

## Secret Sources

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

## OpenAPI, FreeMarker and Static Resources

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

## Historical PCF Hints

```yaml
pcf_hints_B:
  scan: VCAP_, cloudfoundry, cf push, PCF, manifest.yml over build.gradle, settings.gradle, application.yml, application-local.yml.example, application-test.yml, additional metadata JSON and all main Java files
  hits: []
  owner: topic A owns the repository-wide PCF scan
```

## Evidence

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

## Evidence Gaps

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

## Uncertainties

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

## Questions for Other Topics

```yaml
questions_B:
- to: topic C (Mongo)
  question: Confirm which MongoOperations the Spring Session repository uses and the user_sessions collection location and indexes; MongoClients.create uses ConnectionString only (no MongoClientSettings timeouts).
  refs:
  - EV-B-028
  - EV-B-106
- to: topic D (Kafka)
  question: Confirm consumer thread lifecycle (daemon threads, @PreDestroy flag only, no join) and the kafka-clients 3.7.0 pin; AdminClient timeouts 30000 ms.
  refs:
  - EV-B-084
  - EV-B-099
- to: topic E (HTTP)
  question: Confirm the request factory chosen by RestClient.builder() on this classpath and its default connect/read timeouts for the three RestClient instances.
  refs:
  - EV-B-091
  - EV-B-092
  - EV-B-093
- to: topic G (health)
  question: Interpret the unbound management.endpoints.health.* keys, the deprecated probes alias and the prometheus exposure without a registry; Boot mail and Mongo health contributors with excluded Mongo auto-configuration.
  refs:
  - EV-B-041
  - EV-B-043
  - EV-B-040
- to: topic A (governance)
  question: Reconcile keyvault expectation required with scope out_of_scope and no client in source; repository-wide PCF scan; jvm-runtime activation via build.gradle and framework spring-boot.
  refs:
  - EV-B-001
  - EV-B-029
- to: concurrency or lifecycle topic
  question: Common-pool CompletableFuture joins without a bound, the fixed hc-diff-worker pool without shutdown, the per-call ForkJoinPool and the warm-up daemon thread.
  refs:
  - EV-B-082
  - EV-B-077
  - EV-B-081
  - EV-B-085
```

## Composer Notes

- Evidence IDs EV-B-001..EV-B-110, CFG-B-001..CFG-B-057, EG-B-001..EG-B-007 and UNC-B-001..UNC-B-008 are topic-local; every reference resolves inside this document.
- configuration_entries_B covers all 57 application.yml leaf keys (43 repo_owned, 14 unresolved); absent keys with framework defaults are listed separately.
- No config client and no declared external configuration source: config_server_local_equivalent count is 0.
- Credential values in application-local.yml.example and application-test.yml are literal strings; they are cited by key and line only.
- Disabled-domain files were classified only; run.sh is a container launch script and Scripts/deploy_status_check.sh a deployment check script, both recorded as presence.
- library_usage_B classification values: production_code_evidence, conditional_production_code, configuration_binding, configuration_only, compile_time_annotation_processing, declared_only.
- Mongo, Kafka, DB2, mail and HTTP usage facts here are preliminary inputs for the owning topics.
