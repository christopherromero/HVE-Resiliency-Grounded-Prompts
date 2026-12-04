<!-- markdownlint-disable-file -->
# Topic B Research: Build, Runtime, Configuration, Observability, Security, Feature Flags, JVM

## Scope and Method

Topic B of the Step 1 inventory for meitem-service (repository root source/). Discovery only. Sources: source/build.gradle, source/settings.gradle, source/gradle/wrapper/gradle-wrapper.properties, source/libs/*.jar (zip listing and manifests), all 11 main configuration files under source/src/main/resources, source/src/test/resources/application-test.yml, and 1430 main Java files under source/src/main/java. Every evidence range and symbol in this document was resolved and checked by script against raw file lines; YAML key lines come from yaml.compose node marks. Disabled-domain files (Dockerfile, Jenkinsfile, Actionsfile/*, .github/workflows/*, Scripts/*, apim/**) are recorded as present only. Local Maven cache artifacts were read for library metadata; Gradle was not run and no network access was used.

## Build and Runtime Declarations

The build is a single Gradle 7.6.1 project using Spring Boot plugin 3.3.4 with io.spring.dependency-management 1.0.15.RELEASE and Java 17. Many dependencies carry explicit versions that differ from the Boot 3.3.x managed line; the table compares them with cached 3.3.0/3.3.8 BOMs because the 3.3.4 BOM is not cached.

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

## Library Usage

Production use is classified by comment-stripped import-line scans of main Java (count of importing files plus one cited example), configuration bindings, or both. declared_only means no qualifying production signal was found by this topic.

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

## Application Bootstrap and Configuration Classes

The configuration package holds 39 classes. The index below lists annotations and @Bean methods with script-verified lines; semantics are owned by the topic named in owning_topic_for_semantics.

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

## Configuration Key Inventory

application.yml has 218 leaf keys: 96 literal, 47 with a ${VAR:default} placeholder, 75 with a ${VAR} placeholder without default. No Spring Cloud Config, spring.config.import or resilience4j keys exist. Several management.* keys use names that Boot 3 metadata does not bind (see boot_property_binding_notes).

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
effective_configuration_B:
  scope_note: Resiliency-relevant keys only. No Spring Cloud Config client detection is made by this topic (topic A owns detection); values not present in the repository are expected from externally supplied environment variables.
  entries:
  - key: server.port
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 2, end_line: 2, status: exact}
    value: '8080'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.max-http-request-header-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 3, end_line: 3, status: exact}
    value: 32KB
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.servlet.context-path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 5, end_line: 5, status: exact}
    value: /item
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.compression.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 7, end_line: 7, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.compression.mime-types
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 8, end_line: 8, status: exact}
    value: application/json
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: server.compression.min-response-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 9, end_line: 9, status: exact}
    value: '4096'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-061
  - key: management.endpoints.web.exposure.include
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 15, end_line: 15, status: exact}
    value: '[health, info, prometheus, metrics]'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-062
  - key: management.endpoints.web.base-path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 16, end_line: 16, status: exact}
    value: /management
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-062
  - key: management.health.show-details
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 18, end_line: 18, status: exact}
    value: always
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.db.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 20, end_line: 20, status: exact}
    value: 'false'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.diskspace.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 22, end_line: 22, status: exact}
    value: 'false'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.probes.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 24, end_line: 24, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.status.http-mapping.UP
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 27, end_line: 27, status: exact}
    value: '200'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.status.http-mapping.UNKNOWN
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 28, end_line: 28, status: exact}
    value: '400'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.status.http-mapping.DOWN
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 29, end_line: 29, status: exact}
    value: '500'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.health.status.http-mapping.OUT_OF_SERVICE
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 30, end_line: 30, status: exact}
    value: '503'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-063
  - key: management.info.env.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 33, end_line: 33, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.tags.application
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 36, end_line: 36, status: exact}
    value: ${spring.application.name}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.tags.drcategory
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 37, end_line: 37, status: exact}
    value: dr2
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.tags.apm
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 38, end_line: 38, status: exact}
    value: micrometer
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.export.prometheus.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 41, end_line: 41, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.export.prometheus.step
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 42, end_line: 42, status: exact}
    value: '60'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.enable.jvm
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 44, end_line: 44, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.enable.process
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 45, end_line: 45, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.enable.system
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 46, end_line: 46, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.distribution.percentiles-histogram.http.server.requests
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 51, end_line: 51, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.distribution.percentiles-histogram.all
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 52, end_line: 52, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: management.metrics.distribution.percentiles.all
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 54, end_line: 54, status: exact}
    value: 0, 0.5, 0.75, 0.95, 0.99, 1.0
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-064
  - key: info.application.name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 57, end_line: 57, status: exact}
    value: ${spring.application.name}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-065
  - key: info.application.drcategory
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 58, end_line: 58, status: exact}
    value: dr2
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-065
  - key: spring.kafka.bootstrap-servers
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 90, end_line: 90, status: exact}
    value: ${BOOTSTRAP_SERVER}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.hibernate.ddl-auto
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 93, end_line: 93, status: exact}
    value: none
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.hibernate.naming.implicit-strategy
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 95, end_line: 95, status: exact}
    value: org.hibernate.boot.model.naming.ImplicitNamingStrategyLegacyHbmImpl
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.hibernate.naming.physical-strategy
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 96, end_line: 96, status: exact}
    value: org.hibernate.boot.model.naming.PhysicalNamingStrategyStandardImpl
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.properties.hibernate.default_schema
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 99, end_line: 99, status: exact}
    value: ${DB2_SCHEMA}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.properties.hibernate.dialect
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 100, end_line: 100, status: exact}
    value: org.hibernate.dialect.DB2Dialect
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.jpa.show-sql
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 101, end_line: 101, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-067
  - key: spring.servlet.multipart.max-file-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 104, end_line: 104, status: exact}
    value: ${GLOBAL_MAX_FILE_SIZE:100MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-068
  - key: spring.servlet.multipart.max-request-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 105, end_line: 105, status: exact}
    value: ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-068
  - key: spring.profiles.active.value
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 108, end_line: 108, status: exact}
    value: ${ENV_PROFILE:dev}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-068
  - key: spring.profiles.active.env
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 109, end_line: 109, status: exact}
    value: ${ENV_AUDITLOG_PROFILE:dev}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-068
  - key: spring.graphql.graphiql.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 112, end_line: 112, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-068
  - key: blobStorageUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 114, end_line: 114, status: exact}
    value: ${IMAGE_CONTAINER_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-069
  - key: blobContainer
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 115, end_line: 115, status: exact}
    value: ${IMAGE_CONTAINER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-069
  - key: sasToken
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 116, end_line: 116, status: exact}
    value: redacted; placeholder IMAGE_VIEW_SAS_TOKEN
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-069
  - key: mongodb.primary.urlPrefix
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 120, end_line: 120, status: exact}
    value: ${MONGODB_URL_PREFIX}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.primary.name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 121, end_line: 121, status: exact}
    value: ${MONGODB_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.primary.host
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 122, end_line: 122, status: exact}
    value: ${MONGODB_HOST}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.primary.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 123, end_line: 123, status: exact}
    value: ${MONGODB_USER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.primary.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 124, end_line: 124, status: exact}
    value: redacted; placeholder MONGODB_PWD
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.urlPrefix
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 126, end_line: 126, status: exact}
    value: ${MONGODB_URL_PREFIX}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 127, end_line: 127, status: exact}
    value: ${MONGODB_NAME_SECONDARY}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.host
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 128, end_line: 128, status: exact}
    value: ${MONGODB_HOST}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 129, end_line: 129, status: exact}
    value: ${MONGODB_USER_NAME_SECONDARY}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: mongodb.secondary.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 130, end_line: 130, status: exact}
    value: redacted; placeholder MONGODB_PWD_SECONDARY
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-070
  - key: springdoc.api-docs.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 135, end_line: 135, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-071
  - key: springdoc.api-docs.path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 136, end_line: 136, status: exact}
    value: /v3/api-docs
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-071
  - key: meitem.service.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 140, end_line: 140, status: exact}
    value: ${MEITEM_SERVICE_BASE_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.batch.baseurl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 142, end_line: 142, status: exact}
    value: ${MEITEM_BATCH_BASEURL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.batch.buffersize
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 143, end_line: 143, status: exact}
    value: ${WEBCLIENT_BUFFERSIZE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.batch.singlemailurl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 144, end_line: 144, status: exact}
    value: /batch/triggersingleemail
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.batch.serviceToServiceBaseUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 145, end_line: 145, status: exact}
    value: ${BATCH_SERVICE_TO_SERVICE_BASE_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.legacy.legacyServiceToServiceBaseUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 147, end_line: 147, status: exact}
    value: ${LEGACY_SERVICE_TO_SERVICE_BASE_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.api.baseUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 149, end_line: 149, status: exact}
    value: ${MEITEM_API_BASE_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.enrichmentgateway.baseurl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 151, end_line: 151, status: exact}
    value: ${MEITEM_ENRICHMENTGATEWAY_BASEURL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.enrichmentgateway.latesturl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 152, end_line: 152, status: exact}
    value: ${MEITEM_ENRICHMENTGATEWAY_LATESTURL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.enrichmentgateway.buffersize
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 153, end_line: 153, status: exact}
    value: ${WEBCLIENT_BUFFERSIZE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.imt.baseurl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 161, end_line: 161, status: exact}
    value: ${MEITEM_IMT_BASEURL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.imt.buffersize
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 162, end_line: 162, status: exact}
    value: ${WEBCLIENT_BUFFERSIZE:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-072
  - key: meitem.kafka.producer.topic
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 169, end_line: 169, status: exact}
    value: ${MEITEM_TOPIC_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.producer.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 170, end_line: 170, status: exact}
    value: ${PUBLISHER_USER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.producer.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 171, end_line: 171, status: exact}
    value: redacted; placeholder PUBLISHER_PASSWORD
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.producer.optiva.topic
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 173, end_line: 173, status: exact}
    value: ${MEITEM_OPTIVA_TOPIC_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.security.mechanism
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 197, end_line: 197, status: exact}
    value: ${SECURITY_MECHANISM}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.security.protocol
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 198, end_line: 198, status: exact}
    value: ${SECURITY_PROTOCOL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.security.login.module
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 200, end_line: 200, status: exact}
    value: ${SECURITY_LOGIN_MODULE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.kafka.bootstrap.server
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 207, end_line: 207, status: exact}
    value: ${BOOTSTRAP_SERVER}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-073
  - key: meitem.app.url
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 209, end_line: 209, status: exact}
    value: ${MEITEM_UI_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-074
  - key: meitem.token.header
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 211, end_line: 211, status: exact}
    value: ${NEW_AUTH_TOKEN_HEADER}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-074
  - key: meitem.token.validation-exclude
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 212, end_line: 212, status: exact}
    value: ${VALIDATION_EXCLUSION_URLS}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-074
  - key: meitem.forbidden.urls
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 214, end_line: 214, status: exact}
    value: ${FORBIDDEN_URLS:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-074
  - key: meitem.workflow.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 216, end_line: 216, status: exact}
    value: ${WORKFLOW_SERVICE_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-075
  - key: meitem.partnerpod.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 230, end_line: 230, status: exact}
    value: ${PARTNER_POD_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-075
  - key: meitem.partnerpod.subscriptionKey
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 232, end_line: 232, status: exact}
    value: redacted; placeholder PARTNER_POD_SUBSCRIPTION_KEY
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-075
  - key: webclient.max-in-memory-size
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 240, end_line: 240, status: exact}
    value: ${WEBCLIENT_MAX_IN_MEMORY_SIZE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-076
  - key: 1ws.gdsn.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 243, end_line: 243, status: exact}
    value: ${GDSN_BASEURL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-077
  - key: 1ws.gdsn.appSecret
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 248, end_line: 248, status: exact}
    value: redacted; placeholder APP_SECRET
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-077
  - key: item.lock.duration
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 256, end_line: 256, status: exact}
    value: ${ITEM_LOCK_TIMEOUT}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-078
  - key: item.lock.cron-expression
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 257, end_line: 257, status: exact}
    value: ${ITEM_LOCK_SCHDLR_CRON}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-078
  - key: item.bulk-row-limit
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 258, end_line: 258, status: exact}
    value: ${BULKUPLOAD_ROW_LIMIT:101}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-078
  - key: simsdatasource
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 259, end_line: 259, status: exact}
    value: ${ITEM_DATA_SOURCE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-078
  - key: vendor.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 265, end_line: 265, status: exact}
    value: ${MEVEND_API_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-079
  - key: vendor.maxRecords
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 266, end_line: 266, status: exact}
    value: ${VENDOR_MAX_RECORDS}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-079
  - key: togglz.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 269, end_line: 269, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.feature-enums
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 270, end_line: 270, status: exact}
    value: com.albertsons.meitem.core.features.ItemFeatures
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 272, end_line: 272, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.path
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 273, end_line: 273, status: exact}
    value: /togglz-console
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.secured
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 274, end_line: 274, status: exact}
    value: 'false'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.use-management-port
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 275, end_line: 275, status: exact}
    value: 'false'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.console.validate-c-s-r-f-token
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 276, end_line: 276, status: exact}
    value: redacted
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.endpoint.id
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 278, end_line: 278, status: exact}
    value: togglz
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.endpoint.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 279, end_line: 279, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.endpoint.sensitive
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 280, end_line: 280, status: exact}
    value: 'true'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-080
  - key: togglz.endpoint.collection
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 281, end_line: 281, status: exact}
    value: ${TOGGLE_COLLECTION:feature-toggle}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-080
  - key: logging.pattern.console
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 284, end_line: 284, status: exact}
    value: '{"timestamp":"%d{ISO8601}","trace_id":"%X{trace_id}","span_id":"%X{span_id}","trace_flags":"%X{trace_flags}","parentspanid":"%X{span_id}","message":"%m"}%n'
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.org.springframework.web
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 288, end_line: 288, status: exact}
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.org.springframework.data.mongodb.core.MongoTemplate
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 292, end_line: 292, status: exact}
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.com.albertsons.meitem.interceptor
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 296, end_line: 296, status: exact}
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.com.albertsons.meitem.aspect
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 297, end_line: 297, status: exact}
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.com.albertsons.meitem.service.bulkitemupload
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 299, end_line: 299, status: exact}
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: logging.level.com.albertsons.meitem.controller.item.bulkupload
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 302, end_line: 302, status: exact}
    value: DEBUG
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-081
  - key: azure.storage.connection-string
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 305, end_line: 305, status: exact}
    value: redacted; placeholder AZURE_STORAGE_CONNECTION_STRING
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-082
  - key: azure.storage.blob-container-name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 306, end_line: 306, status: exact}
    value: ${AZURE_BLOB_CONTAINER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-082
  - key: azure.storage.account-name
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 307, end_line: 307, status: exact}
    value: ${AZURE_ACCOUNT_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-082
  - key: azure.storage.account-key
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 308, end_line: 308, status: exact}
    value: redacted; placeholder AZURE_ACCOUNT_KEY
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-082
  - key: getBPNFromDCATURL
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 310, end_line: 310, status: exact}
    value: ${DCAT_BPN_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: dcatUpdateImageURL
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 311, end_line: 311, status: exact}
    value: ${DCAT_UPDATE_IMAGE_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: getBPNFromAPIMURL
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 312, end_line: 312, status: exact}
    value: ${GETBPNFROMAPIMURL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apim.url
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 316, end_line: 316, status: exact}
    value: ${APIM_AUTH_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apim.clientId
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 317, end_line: 317, status: exact}
    value: ${DCAT_CLIENTID}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apim.clientSecret
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 318, end_line: 318, status: exact}
    value: redacted; placeholder DCAT_CLIENTSECRET
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apim.grantType
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 319, end_line: 319, status: exact}
    value: ${GRANTTYPE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apimApiHeader.Ocp-Apim-Subscription-Key
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 321, end_line: 321, status: exact}
    value: redacted; placeholder OCP_APIM_SUBSCRIPTION_KEY
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: apimApiHeader.Client-ID
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 322, end_line: 322, status: exact}
    value: ${CLIENT_ID}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-083
  - key: readonlySasToken
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 324, end_line: 324, status: exact}
    value: redacted; placeholder IMAGE_READ_ONLY_SAS_TOKEN
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: adamUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 325, end_line: 325, status: exact}
    value: ${ADAM_IMAGE_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: vendorApi.baseUrl
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 328, end_line: 328, status: exact}
    value: ${MEVENDAPI_URL}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: liquibase.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 333, end_line: 333, status: exact}
    value: ${LIQUIBASE_MONGODB_USER_NAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: liquibase.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 334, end_line: 334, status: exact}
    value: redacted; placeholder LIQUIBASE_MONGODB_PWD
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-084
  - key: gitHubWorkflowUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 357, end_line: 357, status: exact}
    value: ${GIT_HUB_WORKFLOW_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-085
  - key: gitHubJobsUrl
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 358, end_line: 358, status: exact}
    value: ${GIT_HUB_JOBS_URL:}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-085
  - key: gitHubToken
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 359, end_line: 359, status: exact}
    value: redacted; placeholder GIT_HUB_TOKEN
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-085
  - key: security.enabled
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 362, end_line: 362, status: exact}
    value: ${SECURITY_ENABLED:false}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: async.executor.corePoolSize
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 365, end_line: 365, status: exact}
    value: ${ASYNC_CORE_POOL_SIZE:5}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: async.executor.maxPoolSize
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 366, end_line: 366, status: exact}
    value: ${ASYNC_MAX_POOL_SIZE:20}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: async.executor.queueCapacity
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 367, end_line: 367, status: exact}
    value: ${ASYNC_QUEUE_CAPACITY:25}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: saveDraft.retry.maxAttempts
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 377, end_line: 377, status: exact}
    value: ${SAVEDRAFT_RETRY_MAX_ATTEMPTS:4}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: saveDraft.retry.delay
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 378, end_line: 378, status: exact}
    value: ${SAVEDRAFT_RETRY_DELAY:50}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-086
  - key: jdbc.datasource.driver-class-name
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 382, end_line: 382, status: exact}
    value: com.ibm.db2.jcc.DB2Driver
    resolution: literal
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.datasource.password
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 383, end_line: 383, status: exact}
    value: redacted; placeholder DB2_PWD
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.datasource.url
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 384, end_line: 384, status: exact}
    value: ${DB2_HOST}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.datasource.username
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 386, end_line: 386, status: exact}
    value: ${DB2_USERNAME}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.datasource.schema
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 387, end_line: 387, status: exact}
    value: ${DB2_SCHEMA}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.hikari.minimum-idle
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 389, end_line: 389, status: exact}
    value: ${CON_POOL_MIN_IDLE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.hikari.maximum-pool-size
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 390, end_line: 390, status: exact}
    value: ${CON_POOL_MAX_SIZE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.hikari.connection-timeout
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 391, end_line: 391, status: exact}
    value: ${CON_POOL_TIME_OUT}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: jdbc.hikari.keepalive-time
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 392, end_line: 392, status: exact}
    value: ${CON_POOL_KEEP_ALIVE}
    resolution: external_value_required
    overridden_values: []
    evidence_ref: EV-B-087
  - key: sellingattributes.files.max-file-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 399, end_line: 399, status: exact}
    value: ${IMAGE_MAX_FILE_SIZE:5MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-088
  - key: sellingattributes.files.max-request-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 400, end_line: 400, status: exact}
    value: ${IMAGE_MAX_FILE_REQUEST_SIZE:50MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-088
  - key: ingredientattributes.files.max-file-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 407, end_line: 407, status: exact}
    value: ${INGREDIENT_ATTRIBUTES_FILES_MAX_FILE_SIZE:25MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-088
  - key: distributionspreadsheet.files.max-file-size
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application.yml
    winning_line_range: {start_line: 415, end_line: 415, status: exact}
    value: ${DISTRIBUTION_SPREADSHEET_FILES_MAX_FILE_SIZE:25MB}
    resolution: repository_default_applies_when_variable_unset
    overridden_values: []
    evidence_ref: EV-B-088
  - key: spring.security.oauth2.client.registration.aad.client-id
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 1, end_line: 1, status: exact}
    value: ${AZURE_CLIENT_ID}
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.client-secret
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 2, end_line: 2, status: exact}
    value: redacted; placeholder AZURE_CLIENT_SECRET
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.client-name
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 3, end_line: 3, status: exact}
    value: Meitem-service
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.authorization-grant-type
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 4, end_line: 4, status: exact}
    value: authorization_code
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.client-authentication-method
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 5, end_line: 5, status: exact}
    value: client_secret_basic
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.scope
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 6, end_line: 6, status: exact}
    value: openid
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.provider.aad.issuer-uri
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 7, end_line: 7, status: exact}
    value: ${AZURE_ISSUER_URI}
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.provider.aad.user-name-attribute
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 8, end_line: 8, status: exact}
    value: name
    resolution: literal
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: spring.security.oauth2.client.registration.aad.redirect-uri
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 9, end_line: 9, status: exact}
    value: ${REDIRECT_URI}
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: azure.aad.grant-type
    provenance: repo_owned
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 11, end_line: 11, status: exact}
    value: ${GRANT_TYPE:authorization_code}
    resolution: repository_default_applies_when_variable_unset
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  - key: azure.token.uri
    provenance: unresolved
    source_id: not_applicable
    winning_file: source/src/main/resources/application-oauth2.properties
    winning_line_range: {start_line: 12, end_line: 12, status: exact}
    value: ${AZURE_TOKEN_URI}
    resolution: external_value_required
    load_condition: loaded via @PropertySource on OAuth2SecurityConfig, active only when security.enabled=true and profile is not test
    overridden_values: []
    evidence_ref: EV-B-089
  key_counts_by_provenance: {repo_owned: 88, config_server_local_equivalent: 0, unresolved: 74}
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

## Observability

Logging is a JSON console pattern that relies on MDC trace keys set outside application code. Metrics go through actuator Prometheus exposure with JVM/process/system binders and histograms for all meters; there are no custom meters and no region or zone tags.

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

## Security Configuration

Two mutually exclusive SecurityFilterChain beans switch on security.enabled (repository default false). With the default, Spring Security applies no authorization rules; inbound token checks are performed by the custom JwtTokenFilter (topic E owns inbound behavior).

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

## Feature Flags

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

## JVM-Relevant Code Facts

Facts collected against the jvm-runtime-resiliency control list (JVM-001..JVM-022). Container, heap, GC and agent flags are outside enabled domains.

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

## Historical PCF Hints

```yaml
pcf_hints_B:
  scan: VCAP_|cloudfoundry|cf push|PCF|manifest.yml over build.gradle, settings.gradle, README.md and the main/test config files; plus VCAP/cloudfoundry scan of main Java
  config_and_build_hits: []
  readme_hits: 0
  main_java_hits: 0
  owner: topic A owns the repository-wide PCF scan
```

## Evidence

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

## Evidence Gaps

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

## Uncertainties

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

## Composer Notes

- Evidence IDs EV-B-001..EV-B-168 are topic-local; every evidence_ref in this document resolves to evidence_B.
- effective_configuration_B lists 162 resiliency-relevant keys (88 repo_owned, 74 unresolved); keys with ${VAR:default} are repo_owned with resolution repository_default_applies_when_variable_unset. Absent keys are kept separately in absent_configuration_keys rather than as effective entries.
- Credential-shaped keys carry value "redacted; placeholder NAME". application-test.yml contains literal credential-shaped values (H2 password, storage AccountKey, SAS signature); they are cited by line only and never reproduced.
- management.health.show-details and management.health.status.http-mapping are not Boot properties per cached metadata; topic G owns the health consequences.
- Kafka consumer config, BulkItemUploadConsumerImpl and BulkItemUploadKafkaProducerImpl are gated by meitem.kafka.consumer.auto.start=true, which is commented out; topic D owns Kafka semantics.
- Disabled-domain files were not opened. Agent attachment (opentelemetry/pyroscope), heap flags and the runtime image remain external (EG-B-005).
- library_usage status values: confirmed (production code or configuration binding), conditional (only under a non-default property), declared_only, platform_transitive. Registry activation decisions remain with topic A and the composer.
