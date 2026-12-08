<!-- markdownlint-disable-file -->
# Topic A Research: Build, Configuration, External Configuration, Registry Signal Scan

* Run date: 2026-11-19
* Workspace: ocrr-refund-qualification (assessment root); source root: source/
* Scope: Step 1 inventory research only. No findings, compliance statuses, severities, priorities, recommendations, or remediation are stated in this document.
* Exclusions applied: target/, build/, .gradle/, .git/, .idea/, .vscode/ (none of these exist under source/).
* Status: Complete
* Evidence items: 55 (EV-A-001 .. EV-A-055, register at the end). All line numbers were computed by script from the actual files (1-based); each cited symbol was asserted to appear literally inside its cited range; protected values are redacted.

## Research Questions

1. Build: every dependency, versions, scopes, line ranges; parent Boot version; java.version; Spring Cloud BOM vs explicit 4.1.1 pins; r2dbc versions; spring-boot-maven-plugin version; ocrr-common-core; local Maven cache presence.
2. Configuration files and keys (application.yml, bootstrap.yml, application-local.yml), custom key readers, absence of management.*, server.shutdown, spring.lifecycle.*.
3. External configuration (Spring Cloud Config Client) detection signals, observed binding, client flags, spring-retry, server-delivered keys, validator invocation.
4. Registry signal scan of all 24 registry entries.
5. Disabled-domain artifacts (presence; prod regions; probe/manifest booleans).
6. Snapshot (git metadata, .gitignore, SHA256 per file).
7. Application profile facts.

## 1. Build (source/pom.xml)

* Parent: org.springframework.boot:spring-boot-starter-parent 3.5.3 (EV-A-001).
* Coordinates: com.safeway.ocrr:ocrr-refund-qualification:${revision} with revision 0.0.1-SNAPSHOT; no `<packaging>` element (default jar) (EV-A-002).
* Properties: java.version 17; spring-cloud.version 2025.0.1; snakeyaml.version 2.0 (EV-A-003).
* BOM imports in dependencyManagement: spring-cloud-dependencies ${spring-cloud.version} = 2025.0.1; spring-cloud-azure-dependencies 5.22.0; micrometer-tracing-bom 1.5.2 (EV-A-027).
* Explicit pins that bypass the Spring Cloud BOM: spring-cloud-starter-config 4.1.1 (EV-A-025) and spring-cloud-starter-bootstrap 4.1.1 (EV-A-026). Spring Cloud release train 2025.0.x corresponds to the 4.3.x line of spring-cloud-config/commons (general release-train fact; the 2025.0.1 BOM pom is not cached locally, so the exact managed version was not verified from a file).
* R2DBC: r2dbc-pool 1.0.0.RELEASE compile (EV-A-018); r2dbc-mssql 1.0.0.RELEASE runtime (EV-A-019); spring-data-r2dbc BOM-managed compile (EV-A-020).
* spring-boot-maven-plugin explicit version 3.3.0 (parent is 3.5.3) (EV-A-029); maven-jar-plugin 3.3.0 sets mainClass (EV-A-028); jacoco 0.8.8 check minimum 0.0 (EV-A-030).
* Internal dependency com.safeway.ocrr:ocrr-common-core rc-1.1-20261012-12, compile scope (EV-A-004).

### Dependency table (23 declared under `<dependencies>`)

| groupId:artifactId | version | scope | pom lines | evidence |
|---|---|---|---|---|
| com.safeway.ocrr:ocrr-common-core | rc-1.1-20261012-12 | compile (default) | 28-32 | EV-A-004 |
| org.springframework.boot:spring-boot-starter-validation | BOM-managed (no <version>) | compile (default) | 33-36 | EV-A-005 |
| org.springframework.boot:spring-boot-starter-actuator | BOM-managed (no <version>) | compile (default) | 37-40 | EV-A-006 |
| org.springframework:spring-core | BOM-managed (no <version>) | compile (default) | 41-44 | EV-A-007 |
| io.micrometer:micrometer-tracing | BOM-managed (no <version>) | compile (default) | 45-48 | EV-A-008 |
| io.micrometer:micrometer-registry-prometheus | BOM-managed (no <version>) | runtime | 49-53 | EV-A-009 |
| io.micrometer:micrometer-tracing-bridge-otel | BOM-managed (no <version>) | compile (default) | 54-57 | EV-A-010 |
| org.springframework.boot:spring-boot-starter-webflux | BOM-managed (no <version>) | compile (default) | 58-61 | EV-A-011 |
| org.springdoc:springdoc-openapi-starter-webflux-ui | 2.8.9 | compile (default) | 62-66 | EV-A-012 |
| org.projectlombok:lombok | BOM-managed (no <version>) | compile (default), optional | 67-71 | EV-A-013 |
| org.springframework.boot:spring-boot-starter-test | BOM-managed (no <version>) | test | 72-76 | EV-A-014 |
| org.springframework.boot:spring-boot-starter-cache | BOM-managed (no <version>) | compile (default) | 77-80 | EV-A-015 |
| com.github.ben-manes.caffeine:caffeine | BOM-managed (no <version>) | compile (default) | 81-84 | EV-A-016 |
| io.projectreactor:reactor-test | BOM-managed (no <version>) | test | 85-89 | EV-A-017 |
| io.r2dbc:r2dbc-pool | 1.0.0.RELEASE | compile (default) | 90-94 | EV-A-018 |
| io.r2dbc:r2dbc-mssql | 1.0.0.RELEASE | runtime | 95-100 | EV-A-019 |
| org.springframework.data:spring-data-r2dbc | BOM-managed (no <version>) | compile (default) | 101-104 | EV-A-020 |
| org.apache.commons:commons-lang3 | BOM-managed (no <version>) | compile (default) | 105-108 | EV-A-021 |
| junit:junit | BOM-managed (no <version>) | test | 109-113 | EV-A-022 |
| org.mockito:mockito-inline | 5.2.0 | test | 114-119 | EV-A-023 |
| javax.validation:validation-api | 2.0.1.Final | compile (default) | 120-124 | EV-A-024 |
| org.springframework.cloud:spring-cloud-starter-config | 4.1.1 | compile (default) | 125-129 | EV-A-025 |
| org.springframework.cloud:spring-cloud-starter-bootstrap | 4.1.1 | compile (default) | 130-134 | EV-A-026 |

### Local Maven cache checks (read-only; %USERPROFILE%\.m2\repository exists)

| Artifact / path | Cached? | Note |
|---|---|---|
| com/safeway/ocrr/ocrr-common-core (any version) | No (directory com/safeway/ocrr absent) | Contents of ocrr-common-core rc-1.1-20261012-12 cannot be inspected: EVIDENCE GAP (auto-configurations, health indicators, WebFilters, WebClient beans, the com.safeway.ocrr.domain.* and com.safeway.ocrr.entity.ChannelConfigEntity/PolicyConfigEntity types) |
| org/springframework/boot/spring-boot/3.5.3 | No | Cached spring-boot versions: 3.2.0, 3.3.8, 3.4.12, 3.4.3, 3.4.5, 3.4.6, 3.5.4, 3.5.6 |
| org/springframework/boot/spring-boot-actuator(-autoconfigure)/3.5.3 | No | |
| org/springframework/cloud/spring-cloud-config-client/4.1.1 | No | Cached config-client versions: 4.1.5, 4.2.1, 4.2.4, 4.3.0 |
| spring-cloud-starter-config/4.1.1, spring-cloud-starter-bootstrap/4.1.1, spring-cloud-context/4.1.1, spring-cloud-commons/4.1.1 | No | starter-config cached: 4.1.5, 4.2.1, 4.2.4, 4.3.0; starter-bootstrap cached: 4.1.5, 4.2.0, 4.2.4, 4.3.0; spring-cloud-context cached: 4.1.0, 4.1.5, 4.2.0, 4.2.1, 4.2.4, 4.3.0 |
| org/springframework/cloud/spring-cloud-dependencies/2025.0.1 | No | |
| io/r2dbc/r2dbc-mssql/1.0.0.RELEASE | Yes (jar 517054 bytes + pom) | Class-file constant parse of io.r2dbc.mssql.MssqlConnectionFactoryProvider: `MSSQL_DRIVER = "sqlserver"`, `ALTERNATE_MSSQL_DRIVER = "mssql"`; META-INF/services/io.r2dbc.spi.ConnectionFactoryProvider registers io.r2dbc.mssql.MssqlConnectionFactoryProvider. So the URL scheme r2dbc:sqlserver used in application-local.yml is this driver's primary identifier. |
| io/r2dbc/r2dbc-pool/1.0.0.RELEASE | Yes (jar 47186 bytes + pom) | |
| org/springframework/retry/spring-retry | Present (2.0.11, 2.0.12) | Presence in cache only; not declared in pom.xml |

## 2. Configuration files and keys

Repository config files (all under source/src/main/resources): application.yml, bootstrap.yml, application-local.yml. No src/test/resources directory exists. No application-{profile}.yml other than -local; no bootstrap-{profile}.yml; no .properties config files.

### application.yml (default profile, all profiles)

| Key | Line | Value | Evidence |
|---|---|---|---|
| spring.application.name | 3 | ocrr-refund-qualification | EV-A-031 |
| server.compression.enabled | 6 | true | EV-A-032 |
| server.compression.min-response-size | 7 | 1024 | EV-A-032 |
| server.port | 8 | 7878 | EV-A-032 |
| refund-qualification.sla-days | 12 | 2 | EV-A-033 |
| refund-qualification.cohort-mapping.{Standard,Moderate,Restricted} | 13-16 | Low / Medium / High | EV-A-033 |
| refund-qualification.log-sampling-enabled | 17 | false | EV-A-033 |
| refund-qualification.log-sample-rate | 18 | 0.1 | EV-A-033 |
| refund-qualification.polciy-approved-reason-codes.{1000016,1000040,1000045,1000041} | 19-23 | NO_SHOW / CUSTOMER_ CANCELLED / DELIVERED_WRONG_ADDRESS / UNDELIVERABLE | EV-A-033 |
| poolInitialSize | 25 | 1 | EV-A-034 |
| poolMaxSize | 26 | 10 | EV-A-034 |
| maxIdleTime | 27 | 20 | EV-A-034 |

### bootstrap.yml (bootstrap context; spring-cloud-starter-bootstrap on classpath)

| Key | Line | Value | Evidence |
|---|---|---|---|
| spring.application.name | 3 | ocrr-refund-qualification | EV-A-035 |
| spring.cloud.config.enabled | 6 | true | EV-A-035 |
| spring.cloud.config.uri | 7 | ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/} (default is a dev westus host) | EV-A-035 |
| spring.webflux.base-path | 9 | ${APP_CONTEXT_PATH:/} | EV-A-036 |
| server.port | 11 | ${SERVER_PORT:8080} | EV-A-037 |

### application-local.yml (applies only when profile `local` is active)

| Key | Line | Value | Evidence |
|---|---|---|---|
| spring.application.name | 3 | ocrr-refund-qualification | EV-A-038 |
| db.url | 6 | r2dbc:sqlserver://ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433/ocrr-omni-dev-westus-sqldb-01 ?encrypt=true&trustServerCertificate=true&hostNameInCertificate=*.database.windows.net | EV-A-039 |
| db.username | 7 | <redacted> (literal committed value) | EV-A-039 |
| db.password | 8 | <redacted> (literal committed value) | EV-A-039 |

Note: application-local.yml uses 1-space indentation under `db:`. A committed literal credential exists in a production resources file (src/main/resources is packaged into the jar). Recorded as fact only.

### Readers of custom keys (Java)

| Key(s) | Reader | Default in code | Repo value source | Evidence |
|---|---|---|---|---|
| poolInitialSize, poolMaxSize, maxIdleTime | R2dbcConfig @Value lines 32-39 | none (required) | application.yml 25-27 | EV-A-041 |
| maxAcquireTimeSeconds, maxCreateConnectionTimeSeconds, maxLifeTimeMinutes | R2dbcConfig @Value lines 41-48 | 5 / 10 / 30 | none in repo | EV-A-041 |
| db.url, db.username, db.password (+ unused host, dbname, driver) | DbProperties @ConfigurationProperties("db"); consumed in R2dbcConfig.connectionFactory lines 52-55 | none | application-local.yml only (profile local) | EV-A-045, EV-A-042 |
| refund-qualification.* | QualificationProperties (@RefreshScope) and PolicyApprovedReasonCodesCache (@RefreshScope) | logSamplingEnabled false, logSampleRate 0.1 | application.yml 11-23 | EV-A-046, EV-A-047 |

Complete @Value / @ConfigurationProperties / @RefreshScope / Environment.getProperty search over source/: 6 @Value (all R2dbcConfig), 2 @ConfigurationProperties (DbProperties, QualificationProperties), 2 @RefreshScope (QualificationProperties, PolicyApprovedReasonCodesCache), 0 getProperty( / Environment usages in Java.

Connection pool construction: EV-A-043. Custom R2DBC HealthIndicator (for the health topic): EV-A-044.

### Absence confirmations (case-insensitive line search across all 72 files under source/)

| Search term | Matching lines |
|---|---|
| management. | 0 |
| management: | 0 |
| server.shutdown | 0 |
| shutdown: | 0 |
| spring.lifecycle | 0 |
| lifecycle: | 0 |
| timeout-per-shutdown | 0 |
| probes | 0 |
| readiness | 0 |
| liveness | 0 |
| startup | 0 |
| spring.profiles / profiles: / SPRING_PROFILES_ACTIVE | 0 / 0 / 0 |
| spring.config.import | 0 |
| fail-fast / allow-override / override-none / label | 0 / 0 / 0 / 0 |
| spring-retry | 0 |

Result: there are NO management.*, server.shutdown, spring.lifecycle.* keys anywhere in repository configuration, and no actuator exposure/probe configuration. Actuator is on the classpath (EV-A-006), so Boot 3.5 actuator defaults apply unless the Config Server supplies management.* keys (unknown; see external configuration).

## 3. External configuration (Spring Cloud Config Client)

Policy: grounding/governance/external-configuration-resolution-policy.yml (EXTERNAL-CONFIG-RESOLUTION 1.1.0). Declaration: application-context/assessment-scope-context.yml external_configuration_sources: CFG-SRC-001, type spring_cloud_config_server, activation_mode detected_config_client, application_name ocrr-refund-qualification, profiles [prod] (inline comment: customer to confirm; set outside the repository), server_availability unavailable, local_equivalent.status none, no label key.

### Detection signals found

| Policy signal | Found | Location | Evidence |
|---|---|---|---|
| build: spring-cloud-starter-config | Yes | source/pom.xml (version 4.1.1) | EV-A-025 |
| build: spring-cloud-config-client | Not declared literally (transitive via the starter) | - | - |
| (related) spring-cloud-starter-bootstrap | Yes | source/pom.xml (version 4.1.1); enables legacy bootstrap.yml processing | EV-A-026 |
| files: bootstrap.yml | Yes | source/src/main/resources/bootstrap.yml | EV-A-035 |
| files: bootstrap.yaml / bootstrap.properties / bootstrap-{profile}.yml | No | - | - |
| key: spring.config.import: configserver: | No (0 hits) | - | - |
| key: spring.cloud.config.uri | Yes | bootstrap.yml line 7 | EV-A-035 |
| key: spring.cloud.config.enabled (extra) | Yes, true | bootstrap.yml line 6 | EV-A-035 |
| key: spring.cloud.config.name / profile / label / discovery.enabled | No (0 hits each) | - | - |

### Observed binding (resolution_inputs)

* application_name: spring.cloud.config.name absent, so the client falls back to spring.application.name = ocrr-refund-qualification (bootstrap.yml line 3; also application.yml line 3 and application-local.yml line 3). Matches the declaration.
* profiles: spring.cloud.config.profile absent; spring.profiles.active absent in every repository file (0 hits for spring.profiles, profiles:, SPRING_PROFILES_ACTIVE, including Dockerfile, workflows and Actionsfiles). The active profile is set outside the repository (Actionsfile/prod references an external Helm configmap.yaml; EV-A-054). Repository evidence neither confirms nor contradicts the declared [prod].
* label: spring.cloud.config.label absent (server default label applies); declaration has no label (not_provided).
* Client flags: spring.cloud.config.fail-fast, spring.cloud.config.retry.*, allow-override, override-none, override-system-properties: all absent (0 hits).
* spring-retry: not declared in pom.xml (0 hits); spring-boot-starter-aop not declared. Application code retry uses Reactor Retry (EV-A-050). Whether spring-retry arrives transitively via ocrr-common-core is unknown (gap).
* Refresh scope: @RefreshScope used on QualificationProperties and PolicyApprovedReasonCodesCache (EV-A-046, EV-A-047); no refresh endpoint exposure configured in the repository (no management.* keys).

### Keys required by the application that are not in repository config for non-local profiles (must be server-delivered or env-supplied)

| Key | Reader | Required? | Repo source | Provenance status |
|---|---|---|---|---|
| db.url | DbProperties -> R2dbcConfig ConnectionFactoryOptions.parse(dbProperties.getUrl()) | Yes (null URL fails parse at startup) | application-local.yml only (profile local) | unresolved for prod (CFG-SRC-001 local_equivalent none) |
| db.username | DbProperties -> R2dbcConfig USER option | Yes for SQL auth | application-local.yml only | unresolved |
| db.password | DbProperties -> R2dbcConfig PASSWORD option | Yes for SQL auth | application-local.yml only | unresolved |
| maxAcquireTimeSeconds / maxCreateConnectionTimeSeconds / maxLifeTimeMinutes | R2dbcConfig @Value | No (code defaults 5/10/30) | none | effective value unresolved if server overrides; code defaults otherwise |
| Any server override of application.yml keys (server.port, pool keys, refund-qualification.*, management.*) | Spring Cloud Config precedence (config server overrides repo-local by default) | n/a | application.yml/bootstrap.yml | unresolved (no mirror) |

### Validator tool (not run, per instructions)

tools/validate_external_configuration_sources.py (policy 1.1.0). Docstring: run with `uv run tools/validate_external_configuration_sources.py`. CLI (argparse, lines 273-279): `--workspace` (default: tool's parent's parent), `--context` (default application-context/assessment-scope-context.yml), optional `--observed-bindings <json>` keyed by source ID with config_client_detected, application_name, profiles, label, evidence_refs. Invocation for this declaration:

```text
uv run tools/validate_external_configuration_sources.py --workspace . --context application-context/assessment-scope-context.yml
uv run tools/validate_external_configuration_sources.py --workspace . --context application-context/assessment-scope-context.yml --observed-bindings <inventory-produced-bindings.json>
```

Expected behavior from code reading (not executed): for CFG-SRC-001 the local_equivalent.status check (`if local.get("status") != "present"`) raises code `none` on field `local_equivalent.status`, so the record gets local_equivalent_status `none`, authority `unresolved`, overall status `unresolved`, exit code 1 (EXIT_FAILURE). The tool never contacts a Config Server.

## 4. Registry signal scan

Registry: grounding/registry/dependency-standard-registry.yml (schema_version 2.4). Entries counted: 20 under `standards` + 4 under `assessment_domain_standards` = 24 (confirmed by script). Method: every inventory_dependencies token checked against pom.xml (exact artifactId and literal substring); every repository_patterns token searched as a case-sensitive literal substring (case-insensitive count also computed) across all 72 files under source/; file-name/glob patterns matched against repository paths. Matches classified production (src/main), test (src/test), build (pom.xml), documentation, or disabled-domain artifact.

| # | Registry entry | Section | inventory_dependencies matches | repository_patterns matches (total lines) | Matched locations / notes |
|---|---|---|---|---|---|
| 1 | keyvault | standards | 0 (keyvault, azure-keyvault) | 0 of 5 tokens | none |
| 2 | cosmosdb | standards | 0 | 0 of 4 | none |
| 3 | mongodb | standards | 0 (5 tokens) | 0 of 10 | none |
| 4 | eventhubs | standards | 0 | 0 of 5 | none |
| 5 | storage-blob | standards | 0 | 0 of 4 (BlobClient 0) | none |
| 6 | azure-sql | standards | r2dbc-mssql: exact artifactId, pom line 97 (block EV-A-019); azure-sql 0; mssql-jdbc 0 | jdbc:sqlserver 0; r2dbc:mssql 0; SQLServerDataSource 0; spring.datasource.url 0 | Literal registry pattern `r2dbc:mssql` does NOT match: the only R2DBC URL in the repo uses scheme `r2dbc:sqlserver` (application-local.yml line 6, production resources file, profile local only; EV-A-039). Cached driver jar shows `sqlserver` is the r2dbc-mssql primary driver id and `mssql` the alternate. Production code: R2dbcConfig ConnectionFactory/ConnectionPool (EV-A-042, EV-A-043). Prod URL value is server-delivered (unresolved). |
| 7 | postgresql | standards | 0 | 0 of 5 | none |
| 8 | apim | standards | 0 | Ocp-Apim-Subscription-Key 0; azure-api.net 0; WebClient.Builder 0; RestClient.Builder 0; FeignClient 0 | none |
| 9 | appgateway-glb | standards (capability) | n/a (inventory_capabilities: ingress application_gateway / global_load_balancer; context check is a composer task) | server.forward-headers-strategy 0; ForwardedHeaderFilter 0; X-Forwarded-For 0; actuator/health/readiness 0; actuator/health/liveness 0 | none |
| 10 | http-client | standards | spring-web 0; spring-webflux 0 literal (transitive via spring-boot-starter-webflux, EV-A-011); apache-httpclient 0; okhttp 0; openfeign 0 | WebClient 0; RestClient 0; RestTemplate 0; HttpClient 0; FeignClient 0 | No outbound HTTP client usage anywhere in source/ (main or test). spring-webflux is used as the inbound server framework. The Config Client's own HTTP call is library code. ocrr-common-core contents unknown (gap). |
| 11 | confluent-kafka | standards | 0 | 0 of 4 | none |
| 12 | dse-cassandra | standards | 0 | 0 of 4 | none |
| 13 | azure-managed-redis | standards | 0 | 0 of 8 | none |
| 14 | aks-istio | standards (capability) | n/a (inventory_capabilities runtime_platform aks / service_mesh istio) | VirtualService 0; DestinationRule 0; ServiceEntry 0; sidecar.istio.io 0; proxy.istio.io 0; istio-injection 0 | none. Disabled-domain workflows reference AKS kubeconfig secrets (not a registry pattern; EV-A-052, EV-A-053). |
| 15 | azure-functions | standards (capability) | n/a | 0 of 10 (host.json/function.json files 0) | none |
| 16 | jvm-runtime | standards (repository_pattern_evidence) | n/a (capabilities runtime jvm, language java, framework spring-boot) | pom.xml: file present (source/pom.xml, build file; EV-A-001); build.gradle 0; build.gradle.kts 0; JAVA_TOOL_OPTIONS 0; JAVA_OPTS 0; JDK_JAVA_OPTIONS 0; -Xmx 0; -XX:MaxRAMPercentage 0; spring.threads.virtual.enabled 0; spring.lifecycle.timeout-per-shutdown-phase 0 | Only pom.xml matches (repository-owned build file). No JVM option tokens anywhere, including Dockerfile and workflows (disabled domains). |
| 17 | frontend-web-client | standards (domain frontend_application disabled) | n/a | 0 of 7 (package.json, tsconfig.json, index.html files 0) | none |
| 18 | angular-rxjs | standards (frontend disabled) | 0 of 5 | 0 of 10 | none |
| 19 | react-ui | standards (frontend disabled) | react: substring only in pom lines 86-87 (`reactor-test`, EV-A-017), not an exact artifact; others 0 | 0 of 10 | False-positive substring only. |
| 20 | frontend-ssr-server | standards (frontend disabled) | 0 of 5 | 0 of 9 | none |
| 21 | cicd-pipeline-resiliency | assessment_domain_standards (cicd_pipeline disabled) | n/a | .github/workflows/*.yml: 10 files; *.yaml 0; azure-pipelines.* 0; pipelines/* 0 | Disabled-domain artifacts (presence only). |
| 22 | container-build-resiliency | assessment_domain_standards (container_build disabled) | n/a | Dockerfile: 1 (source/Dockerfile); Dockerfile.* 0; docker/*.Dockerfile 0; container/*.Dockerfile 0 | Disabled-domain artifact (presence only). |
| 23 | kubernetes-deployment-resiliency | assessment_domain_standards (deployment_configuration disabled) | n/a | 0 of 10 patterns | No Kubernetes manifests in repository. |
| 24 | helm-kustomize-resiliency | assessment_domain_standards (deployment_configuration disabled) | n/a | 0 of 8 patterns | No Helm/Kustomize files; Actionsfiles point to an external Helm repo path (EV-A-054, EV-A-055). |

Additional non-registry scan facts: `actuator` 2 lines (pom line 39 starter; R2dbcConfig line 83 comment); `health` 3 lines (all R2dbcConfig 14, 15, 83); `@Enable` 1 line (CacheConfig @EnableCaching); `com.safeway.ocrr.domain` 19 import lines (15 main, 4 test) for types not present in the repo (EV-A-049).

## 5. Disabled-domain artifacts (presence only; NOT assessed)

container_build, cicd_pipeline, deployment_configuration are disabled in assessment scope.

* source/Dockerfile (container_build disabled).
* source/.github/workflows/: build-image.yml, delete-pod.yml, deploy-nonprod-aks-east.yml, deploy-nonprod-aks.yml, deploy-prod-aks.yml, migrate-secrets.yml, nightly_veracode_scan.yml, restart-deployment.yml, scale-deployment.yml, stop-deployment.yml (10 files; cicd_pipeline disabled).
* source/Actionsfile/: dev, east-perf1, east-prod, perf1, prod, prodsre, qa1, qa2, stage, stagesre (10 JSON files; deployment parameters for the external central workflow).

(a) Regions/clusters named by the prod deploy workflow: deploy-prod-aks.yml job west-prod-deploy uses Actionsfile/prod with kubeconfig secret ESCO_AKSRES_PROD_WESTUS_CLUSTER_01 (EV-A-052); job east-prod-deploy uses Actionsfile/east-prod with ESCO_AKSRES_PROD_EASTUS_CLUSTER_01 (EV-A-053). Deployment is performed by external reusable workflow albertsons/esgh-central-workflow-aks/.github/workflows/oneclick-deploy-aks-helm.yml@v2 (8 call sites across deploy-*.yml files).

(b) Probe definitions / Kubernetes manifests: NONE in repository. Searches over all of source/ (including Dockerfile, workflows, Actionsfiles): readinessProbe 0, livenessProbe 0, startupProbe 0, probe (case-insensitive) 0, HEALTHCHECK 0, initialDelay 0, periodSeconds 0, terminationGrace 0, preStop 0, `kind: Deployment` 0, `apiVersion:` 0, kubectl 0. Probe configuration, if any, lives in the external Helm values/configmap paths named by Actionsfile/prod and Actionsfile/east-prod (ocrr/env/prod/ocrr-refund-qualification/values.yaml, configmap.yaml, values-east.yaml, configmap-east.yaml) which are outside the repository (EV-A-054, EV-A-055).

## 6. Snapshot

* .git metadata: absent at workspace root and at source/ (Test-Path .git = False for both). Snapshot type: workspace_snapshot (no commit SHA).
* source/.gitignore: present (60 bytes; entries .idea, target, .classpath, bin, .settings, .project, *.log).
* Files under source/ (after exclusions): 72. Aggregate fingerprint (SHA256 over the UTF-8 text of lines "<path>\t<sha256-lowercase>\n" sorted by path): 42fd5b672ecf2e7eff4608905ada68c3451facbed8bdfd0d09c01e8022b8c496

| Path | Bytes | SHA256 |
|---|---|---|
| source/.github/workflows/build-image.yml | 1849 | 1e4c17fd666b7b086f4e8268354aec81f1d26b582e98fbaad7cb9ef0a4bc38e3 |
| source/.github/workflows/delete-pod.yml | 2867 | dab93949eef2b74f4ab155600fde7d8a2b1a4e71df83b7f33e5aee2fc8b0f2b5 |
| source/.github/workflows/deploy-nonprod-aks-east.yml | 1923 | fab83eeee91258e0886b4926b347cb88da712113d4cfcfbd3bf7c8bb3675c79c |
| source/.github/workflows/deploy-nonprod-aks.yml | 7749 | 55c2de89a910d7f9aaa2d022a5d7adeed4e62edfe4b46714ac8b11c6b5661c64 |
| source/.github/workflows/deploy-prod-aks.yml | 3208 | c05f8e382426973f946986de3966bcee79390c3794abbb304ad4a74deaeee944 |
| source/.github/workflows/migrate-secrets.yml | 218 | dcfffe6ad7a631202fc87fdbdb13782d8a7212517b77a933f8dc840ebae2328f |
| source/.github/workflows/nightly_veracode_scan.yml | 528 | 444310495c5fe82bbe0bec7665dd1ba113c35eb44d6a59e18541bd604569ecd7 |
| source/.github/workflows/restart-deployment.yml | 2695 | a864ceb9ed54009303bb8c4c8007bbc0b0268170d9d3b473988257666717d15b |
| source/.github/workflows/scale-deployment.yml | 1188 | fc4777ffc8468f581ff40f7cabe34c837b36908bc113f4d059722f2645039753 |
| source/.github/workflows/stop-deployment.yml | 2674 | 6e3dc8e1eb8b075c5ccf488547e7fe6c460842d81d362fc3fe07d817de0a22e5 |
| source/.gitignore | 60 | bdd7b18c1bc8269cbf3a37dd0e864c6dfe10fd413266ae71304702702bacb49e |
| source/Actionsfile/dev | 383 | 7ec43d0cb95f84791891b60451acf648f80fc58d259e87df8b281b1932383f47 |
| source/Actionsfile/east-perf1 | 397 | 9a452ebeeb94e7955c6c26edf43d095016369e2ff3b6c0f74ed634b0f35e7a33 |
| source/Actionsfile/east-prod | 394 | 9803f76fcd6c9fafab317e9e7e3cf40b99d32e42a0023e3a2d2f7be00d4920ae |
| source/Actionsfile/perf1 | 387 | 2977e74deeadc3b8c86bb5b1a144fa22259b81aa6c1b70bc7155ab1e7d776ad5 |
| source/Actionsfile/prod | 384 | a6ecf878f43d644721a0245d9d1db3e96ee6d59062edeb9b3e77c2bf38743e87 |
| source/Actionsfile/prodsre | 386 | fa8c3de901dbcf40d2eef89433a0f8a0c7817e10055244973c1195a1161c364e |
| source/Actionsfile/qa1 | 381 | f36963226716cade97472bc48409e85d20fb46c289fcead7085a318e8ba44216 |
| source/Actionsfile/qa2 | 381 | 20e9d7ba68049c9346ab83986a63c351ac12799c52c1dd992907f2b16026d401 |
| source/Actionsfile/stage | 387 | e618acd355d5eb8553be360224d3e4cd58639106b996dafb2bd020e80d020f19 |
| source/Actionsfile/stagesre | 389 | 42ff68b5e1b165d1220efe532c4f745a1c6417fa92d266d59ab055b48b7a0da3 |
| source/Dockerfile | 738 | 33bbb4fd6d2ede6077120380be27656582b772ba035e699cb1afc1ae6523178c |
| source/README.md | 83 | 6f6011ac73989460ce17ab3987306bebc4e5ed381f9ae698a10f38d0ca2b050b |
| source/pom.xml | 10444 | d777a95f01e8b64207063b14dff5197249808b7ccb658b3321888e469346aece |
| source/src/main/java/com/safeway/ocrr/RefundQualificationApplication.java | 356 | e56bf2dcbb59397ca38a8b9cec1310f1a32f33286ee84c872339188de83991b3 |
| source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java | 1544 | e1dc280b6102e129f811df64395346f168bc3198e5fa9cfc0a0de1f1cea261d4 |
| source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java | 1283 | 249832afa026546e82f27c0834fcbaefba823b58b1328c0c0e6e404e61f6d90f |
| source/src/main/java/com/safeway/ocrr/config/AppConfig.java | 1455 | fd5754145b713df5733ab15bfcc49f106b585c492369c0af1a4a55142987c77a |
| source/src/main/java/com/safeway/ocrr/config/CacheConfig.java | 878 | b7f8ea407395d97e217f5de77aa965249844ce1f9a495926dba13506042d9a07 |
| source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java | 4080 | 4f0a91b82fc47615af0a82002e2b69b3dfa655d90be14b3e87abff61574a94d6 |
| source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java | 5106 | 3d47f85f62645ed73b256ef4a7d5d8184460e472271587aff47b416b1e5a5056 |
| source/src/main/java/com/safeway/ocrr/controller/CacheController.java | 2487 | 89cf7b1630ef90355ba638a9c5ffb4781e4009c4fb5bd3d84ff717694d3ee171 |
| source/src/main/java/com/safeway/ocrr/controller/ChannelConfigController.java | 760 | cbeb958f36a26c0bfe96ef31df3048c839c2e73935977e63346f3ead468ee015 |
| source/src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java | 1037 | 485ce434af3d35917cbb840ea6afd619e023d1029f3a75ce58a1bfe033ea074b |
| source/src/main/java/com/safeway/ocrr/controller/PolicyConfigController.java | 619 | 316312d17ee6a3d51774b18d860723d56d20f50dd1fb4feaf4899739e8c2efeb |
| source/src/main/java/com/safeway/ocrr/controller/RefundQualificationController.java | 980 | 7a4e9d2b2bfa4b0d97cbab3e7e2814240b082e7690fcf310271bddeb6ef65e67 |
| source/src/main/java/com/safeway/ocrr/entity/CohortEntity.java | 1167 | 313936ee05bb11d9feab8717c907c1d56c25b96f7c4a937ae58e99dcd4dab9d4 |
| source/src/main/java/com/safeway/ocrr/enums/Decision.java | 740 | 072dec3c524716173f55611c4dc8f20d8689a54d62c7e8af458a0d13869ba755 |
| source/src/main/java/com/safeway/ocrr/enums/RefundOriginType.java | 1314 | 7e54e105ad74f69d19a6716f681abf051fc449ca4686fc7600400dc3568f8aa7 |
| source/src/main/java/com/safeway/ocrr/exception/DBException.java | 299 | 10660a4cc4923e3491b652cdd14587fdf20eae020098948371afcaf894389d6a |
| source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java | 4976 | aa920b45ff3cde1405b1ab6a7b45be9c0e08ab6c86bfbe07e24af54cc4c018ab |
| source/src/main/java/com/safeway/ocrr/exception/InvalidRuleExpresionException.java | 265 | b622bd551e076f8d2b69fef1dd0a909ff2d74659f7f3d3ca434004c55d1623e5 |
| source/src/main/java/com/safeway/ocrr/exception/NoChannelConfigException.java | 507 | f0cb0ca919ea11f53b6f3676afcc6fe72155d60a14d0eb97c5fe6cdcbcc077ea |
| source/src/main/java/com/safeway/ocrr/exception/NoCohortFoundException.java | 395 | eed2485a3dbc6c1a3a1c339ff3397bd2d1cceeb2828b9e7d67deb23cb7ad5ee7 |
| source/src/main/java/com/safeway/ocrr/exception/NoPolicyConfigException.java | 504 | af9d66abed153a5434c4ae86e6f979c9b4b01a63222eb4a1ac4aabed8873d4fa |
| source/src/main/java/com/safeway/ocrr/modal/Customer.java | 638 | d85600db7e233b787516b7764d337523814f5f2e71e7666a21bd7dbd4c5b47a8 |
| source/src/main/java/com/safeway/ocrr/modal/CustomerCohortResponse.java | 474 | aeeb4ae2a19532910c5f64744135df125f6b0565279f4fd322f89809f250f481 |
| source/src/main/java/com/safeway/ocrr/modal/Item.java | 750 | 8345db05fb8721be99d9dfd1c206af13d0aa1e3f4ce98ddaab5c118e410d763b |
| source/src/main/java/com/safeway/ocrr/modal/Metric.java | 505 | 8d3153bd386e27138e489a29f99557bb08651459b30c3df7c218815b6114e6ea |
| source/src/main/java/com/safeway/ocrr/modal/RefundQualificationRequest.java | 1095 | fa2840d81bd7788160c3bcf89f8cc79593b680a03ae4f20043980cd239aa4d65 |
| source/src/main/java/com/safeway/ocrr/modal/RefundQualificationResponse.java | 1563 | 923056ada3cfa3614986479c01e09d307d138e18455ac2652d923d063f28696f |
| source/src/main/java/com/safeway/ocrr/properties/DbProperties.java | 460 | a2cf0bfcce104a5322f321e25a8165c3ac8130f286e25a64fbb19323af52c8b5 |
| source/src/main/java/com/safeway/ocrr/properties/QualificationProperties.java | 710 | 208aa54543d0391850a3ead9e69554926a8283b0702a46dc46ad5d944d46df33 |
| source/src/main/java/com/safeway/ocrr/repository/ChannelConfigRepository.java | 679 | a8aa0792fd04ca66d5317c63618ac79a681eeed81ca1a395618a4701fd988b25 |
| source/src/main/java/com/safeway/ocrr/repository/CohortRepository.java | 424 | 7f2acbfd7d7af10f23ee9a0e027ecd76dabc9d60fd1aa95f28a857bfc53012b6 |
| source/src/main/java/com/safeway/ocrr/repository/PolicyConfigRepository.java | 467 | 62e480ac27d32166a0c0d8a20a2dfe7eb9276a1f9ecb5dbb42bf9859e6225aca |
| source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java | 2625 | 2fb723521e90b442b58de266e7cdca7758775d96bea883d63d230b473ea30b92 |
| source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java | 5143 | 2e92bf33e090efa90e731c1a92d77e61a8ddeba6be05932dd5f3fe59cdeb3d22 |
| source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java | 3694 | a0d28b21a3ee1b0dbcfb5038844689f977a15c91493cc39a53df8a125176ee65 |
| source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java | 5073 | dfca0edbb49d7964cb2eff562f570a67d150631b8386e7c9159ffb8c66bf42f3 |
| source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java | 21038 | 89933d1b0a60feec296a302b1e7c05c05a1ba6b3209e026ae6149f5f9a048a9d |
| source/src/main/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCache.java | 1281 | e708ef85a7f849d8aceda0cae29cc60a745fdbb8e1cf1309f0b0d955a1d8adb3 |
| source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java | 8083 | 9707f34ea57437ab65e5401dd82984a8a9e2c42713c112089492de33a46b2063 |
| source/src/main/resources/application-local.yml | 318 | d3760f0121d44617d2ddcfa4dd9ad1cb7f8234b86439c374fa1c3053f7169c3f |
| source/src/main/resources/application.yml | 559 | ebc0ed1bdffd917663ebd96edc92b585cd382761bd59a31de2e24b4d6ab05a43 |
| source/src/main/resources/bootstrap.yml | 297 | 86d02c532aa0f41a67633cfd270d4a7d5c2227a31a671198ef9ada9de739354a |
| source/src/test/java/com/safeway/ocrr/controller/CustomerCohortControllerTest.java | 2432 | 2a4fb1629145703b4fcd81cf3c1d98308116b10afa8f7c649fbb1fdc3e22c1fe |
| source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java | 3507 | e2304a1f5b091fd6eff176531e378266ee8470e436c6a731e4543209dfe22b90 |
| source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java | 3839 | bd0c06c7aff5f58c07538ce3ad2b9071072bb80540685af9bc2658d9d13d6088 |
| source/src/test/java/com/safeway/ocrr/utils/DecisionHelperTest.java | 58332 | f5d9d8ef256e81c75c2d3f46f8fe584ad579eb659604d46023bbc636587dcf92 |
| source/src/test/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCacheTest.java | 2432 | 88a1545b84b1642c4a88cc1c329072e6b2451a5605282787ac1ed63b33d604c4 |
| source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java | 2881 | e38ef674c405c480908acf1e84f0135f09051ae61da885bd394e0908eb58370c |

## 7. Application profile facts

* Main class: com.safeway.ocrr.RefundQualificationApplication with @SpringBootApplication (line 6) and SpringApplication.run (line 9) (EV-A-048); jar manifest mainClass set by maven-jar-plugin (EV-A-028).
* Packaging: jar (default; no `<packaging>` element) (EV-A-002).
* Java version: 17 (EV-A-003).
* Framework: Spring Boot 3.5.3 reactive stack, spring-boot-starter-webflux (EV-A-011) with Spring Data R2DBC over r2dbc-mssql + r2dbc-pool; springdoc-openapi-starter-webflux-ui 2.8.9 (EV-A-012); Caffeine cache (EV-A-016); actuator, micrometer prometheus (runtime), micrometer tracing + OTel bridge.
* server.port: application.yml line 8 = 7878 (EV-A-032); bootstrap.yml line 11 = ${SERVER_PORT:8080} (EV-A-037). Two repository values exist for the same key; which wins depends on Spring Cloud bootstrap property-source ordering, SERVER_PORT env, and any server-delivered value. Recorded as fact; not resolved here.
* Base path: spring.webflux.base-path = ${APP_CONTEXT_PATH:/} (bootstrap.yml line 9; EV-A-036). GET / redirects to swagger-ui.html (EV-A-051).
* Compression: server.compression.enabled true, min-response-size 1024 (EV-A-032).
* Main R2DBC config class: EV-A-040.

## Key Discoveries

* Single deployable Spring Boot 3.5.3 / Java 17 WebFlux + R2DBC (SQL Server) service; Spring Cloud Config Client via legacy bootstrap (spring-cloud-starter-config/bootstrap pinned 4.1.1 while the imported Spring Cloud BOM is 2025.0.1).
* Production DB connection (db.url/username/password) has no repository value outside profile `local`; must come from the Config Server or environment, and CFG-SRC-001 has no local equivalent, so prod values are unresolved.
* application-local.yml commits literal dev SQL credentials (redacted here) and uses trustServerCertificate=true.
* No management.*, server.shutdown, spring.lifecycle.*, probe group, or profile keys anywhere in the repository; one custom blocking R2DBC HealthIndicator exists.
* No outbound HTTP client usage in source/ (http-client and apim pattern counts are all 0); the only external integration in repository code is Azure SQL via R2DBC (registry pattern r2dbc:mssql does not literally match; actual scheme r2dbc:sqlserver; inventory dependency r2dbc-mssql matches exactly).
* ocrr-common-core supplies domain/entity types used by production code; it is not cached locally, so its runtime contributions are unknown.
* No Kubernetes manifests, Helm charts, or probe definitions in the repository; prod deploys to westus and eastus AKS clusters through an external central Helm workflow (disabled domain).

## Evidence Gaps

* GAP-A-1: ocrr-common-core rc-1.1-20261012-12 contents (auto-configurations, health indicators, filters, WebClient beans, transitive dependencies such as spring-retry) not inspectable (not in repo, not in ~/.m2).
* GAP-A-2: Server-delivered configuration for CFG-SRC-001 (prod db.* keys, possible management.*, server.*, pool overrides) unavailable; local_equivalent none.
* GAP-A-3: Active Spring profile(s) in prod not set in the repository; set in external Helm configmap/values.
* GAP-A-4: Spring Boot 3.5.3 and spring-cloud-config-client 4.1.1 jars not cached; Boot/Cloud defaults cannot be verified from exact-version jars (nearest cached: Boot 3.5.4/3.5.6, config-client 4.1.5/4.3.0).
* GAP-A-5: Effective server.port (7878 vs ${SERVER_PORT:8080}) not resolved from files alone.
* GAP-A-6: External Helm values/configmap files (probe definitions, env vars) are outside the repository and in disabled domains.

## Follow-on Questions (in scope)

* Confirm the active prod profile name(s) and label used against the Config Server (declared [prod] is unconfirmed by repository evidence).
* Can the customer supply an authentic mirror of the server-side ocrr-refund-qualification(-prod).yml for CFG-SRC-001?
* Can the ocrr-common-core artifact (or its source) be provided for inspection?

## Evidence Register

```yaml
- id: EV-A-001
  file: "source/pom.xml"
  symbol: "spring-boot-starter-parent"
  start_line: 6
  end_line: 11
  line_status: exact
  observation: "Maven parent is org.springframework.boot:spring-boot-starter-parent version 3.5.3 (Spring Boot 3.5.3 dependency management)."
  excerpt: |
        <parent>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-parent</artifactId>
            <version>3.5.3</version>
            <relativePath/>
        </parent>
  confidence: high
- id: EV-A-002
  file: "source/pom.xml"
  symbol: "ocrr-refund-qualification"
  start_line: 12
  end_line: 16
  line_status: exact
  observation: "Project coordinates com.safeway.ocrr:ocrr-refund-qualification:${revision}; no <packaging> element exists anywhere in pom.xml (search count 0), so Maven default packaging jar applies."
  excerpt: |
        <groupId>com.safeway.ocrr</groupId>
        <artifactId>ocrr-refund-qualification</artifactId>
        <version>${revision}</version>
        <name>ocrr-refund-qualification</name>
        <description>Refund Qualification Service</description>
  confidence: high
- id: EV-A-003
  file: "source/pom.xml"
  symbol: "java.version"
  start_line: 18
  end_line: 25
  line_status: exact
  observation: "Properties: java.version 17, spring-cloud.version 2025.0.1 (used by the spring-cloud-dependencies BOM import), snakeyaml.version 2.0, revision 0.0.1-SNAPSHOT, Sonar test/coverage exclusions."
  excerpt: |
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
  file: "source/pom.xml"
  symbol: "ocrr-common-core"
  start_line: 28
  end_line: 32
  line_status: exact
  observation: "Dependency com.safeway.ocrr:ocrr-common-core; version rc-1.1-20261012-12; scope compile (default). Internal organization library; not present in the repository and not present in the local Maven cache (see cache checks), so its contents (auto-configurations, health indicators, filters, WebClient beans) are unverified."
  excerpt: |
            <dependency>
                <groupId>com.safeway.ocrr</groupId>
                <artifactId>ocrr-common-core</artifactId>
                <version>rc-1.1-20261012-12</version>
            </dependency>
  confidence: high
- id: EV-A-005
  file: "source/pom.xml"
  symbol: "spring-boot-starter-validation"
  start_line: 33
  end_line: 36
  line_status: exact
  observation: "Dependency org.springframework.boot:spring-boot-starter-validation; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-validation</artifactId>
            </dependency>
  confidence: high
- id: EV-A-006
  file: "source/pom.xml"
  symbol: "spring-boot-starter-actuator"
  start_line: 37
  end_line: 40
  line_status: exact
  observation: "Dependency org.springframework.boot:spring-boot-starter-actuator; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-actuator</artifactId>
            </dependency>
  confidence: high
- id: EV-A-007
  file: "source/pom.xml"
  symbol: "spring-core"
  start_line: 41
  end_line: 44
  line_status: exact
  observation: "Dependency org.springframework:spring-core; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>org.springframework</groupId>
                <artifactId>spring-core</artifactId>
            </dependency>
  confidence: high
- id: EV-A-008
  file: "source/pom.xml"
  symbol: "micrometer-tracing"
  start_line: 45
  end_line: 48
  line_status: exact
  observation: "Dependency io.micrometer:micrometer-tracing; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>io.micrometer</groupId>
                <artifactId>micrometer-tracing</artifactId>
            </dependency>
  confidence: high
- id: EV-A-009
  file: "source/pom.xml"
  symbol: "micrometer-registry-prometheus"
  start_line: 49
  end_line: 53
  line_status: exact
  observation: "Dependency io.micrometer:micrometer-registry-prometheus; version BOM-managed (no <version>); scope runtime."
  excerpt: |
            <dependency>
                <groupId>io.micrometer</groupId>
                <artifactId>micrometer-registry-prometheus</artifactId>
                <scope>runtime</scope>
            </dependency>
  confidence: high
- id: EV-A-010
  file: "source/pom.xml"
  symbol: "micrometer-tracing-bridge-otel"
  start_line: 54
  end_line: 57
  line_status: exact
  observation: "Dependency io.micrometer:micrometer-tracing-bridge-otel; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>io.micrometer</groupId>
                <artifactId>micrometer-tracing-bridge-otel</artifactId>
            </dependency>
  confidence: high
- id: EV-A-011
  file: "source/pom.xml"
  symbol: "spring-boot-starter-webflux"
  start_line: 58
  end_line: 61
  line_status: exact
  observation: "Dependency org.springframework.boot:spring-boot-starter-webflux; version BOM-managed (no <version>); scope compile (default). Brings spring-webflux transitively; literal artifactId spring-webflux does not appear in pom.xml."
  excerpt: |
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-webflux</artifactId>
            </dependency>
  confidence: high
- id: EV-A-012
  file: "source/pom.xml"
  symbol: "springdoc-openapi-starter-webflux-ui"
  start_line: 62
  end_line: 66
  line_status: exact
  observation: "Dependency org.springdoc:springdoc-openapi-starter-webflux-ui; version 2.8.9; scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>org.springdoc</groupId>
                <artifactId>springdoc-openapi-starter-webflux-ui</artifactId>
                <version>2.8.9</version>
            </dependency>
  confidence: high
- id: EV-A-013
  file: "source/pom.xml"
  symbol: "lombok"
  start_line: 67
  end_line: 71
  line_status: exact
  observation: "Dependency org.projectlombok:lombok; version BOM-managed (no <version>); scope compile (default). optional=true."
  excerpt: |
            <dependency>
                <groupId>org.projectlombok</groupId>
                <artifactId>lombok</artifactId>
                <optional>true</optional>
            </dependency>
  confidence: high
- id: EV-A-014
  file: "source/pom.xml"
  symbol: "spring-boot-starter-test"
  start_line: 72
  end_line: 76
  line_status: exact
  observation: "Dependency org.springframework.boot:spring-boot-starter-test; version BOM-managed (no <version>); scope test."
  excerpt: |
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-test</artifactId>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-A-015
  file: "source/pom.xml"
  symbol: "spring-boot-starter-cache"
  start_line: 77
  end_line: 80
  line_status: exact
  observation: "Dependency org.springframework.boot:spring-boot-starter-cache; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-cache</artifactId>
            </dependency>
  confidence: high
- id: EV-A-016
  file: "source/pom.xml"
  symbol: "caffeine"
  start_line: 81
  end_line: 84
  line_status: exact
  observation: "Dependency com.github.ben-manes.caffeine:caffeine; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>com.github.ben-manes.caffeine</groupId>
                <artifactId>caffeine</artifactId>
            </dependency>
  confidence: high
- id: EV-A-017
  file: "source/pom.xml"
  symbol: "reactor-test"
  start_line: 85
  end_line: 89
  line_status: exact
  observation: "Dependency io.projectreactor:reactor-test; version BOM-managed (no <version>); scope test. Literal substring 'react' (registry react-ui inventory_dependencies token) occurs on these lines only as part of 'reactor'; not a React dependency."
  excerpt: |
            <dependency>
                <groupId>io.projectreactor</groupId>
                <artifactId>reactor-test</artifactId>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-A-018
  file: "source/pom.xml"
  symbol: "r2dbc-pool"
  start_line: 90
  end_line: 94
  line_status: exact
  observation: "Dependency io.r2dbc:r2dbc-pool; version 1.0.0.RELEASE; scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>io.r2dbc</groupId>
                <artifactId>r2dbc-pool</artifactId>
                <version>1.0.0.RELEASE</version>
            </dependency>
  confidence: high
- id: EV-A-019
  file: "source/pom.xml"
  symbol: "r2dbc-mssql"
  start_line: 95
  end_line: 100
  line_status: exact
  observation: "Dependency io.r2dbc:r2dbc-mssql; version 1.0.0.RELEASE; scope runtime. Registry azure-sql inventory_dependencies token r2dbc-mssql matches this artifactId exactly."
  excerpt: |
            <dependency>
                <groupId>io.r2dbc</groupId>
                <artifactId>r2dbc-mssql</artifactId>
                <version>1.0.0.RELEASE</version>
                <scope>runtime</scope>
            </dependency>
  confidence: high
- id: EV-A-020
  file: "source/pom.xml"
  symbol: "spring-data-r2dbc"
  start_line: 101
  end_line: 104
  line_status: exact
  observation: "Dependency org.springframework.data:spring-data-r2dbc; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>org.springframework.data</groupId>
                <artifactId>spring-data-r2dbc</artifactId>
            </dependency>
  confidence: high
- id: EV-A-021
  file: "source/pom.xml"
  symbol: "commons-lang3"
  start_line: 105
  end_line: 108
  line_status: exact
  observation: "Dependency org.apache.commons:commons-lang3; version BOM-managed (no <version>); scope compile (default)."
  excerpt: |
            <dependency>
                <groupId>org.apache.commons</groupId>
                <artifactId>commons-lang3</artifactId>
            </dependency>
  confidence: high
- id: EV-A-022
  file: "source/pom.xml"
  symbol: "junit"
  start_line: 109
  end_line: 113
  line_status: exact
  observation: "Dependency junit:junit; version BOM-managed (no <version>); scope test. JUnit 4 artifact declared alongside spring-boot-starter-test."
  excerpt: |
            <dependency>
                <groupId>junit</groupId>
                <artifactId>junit</artifactId>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-A-023
  file: "source/pom.xml"
  symbol: "mockito-inline"
  start_line: 114
  end_line: 119
  line_status: exact
  observation: "Dependency org.mockito:mockito-inline; version 5.2.0; scope test."
  excerpt: |
            <dependency>
                <groupId>org.mockito</groupId>
                <artifactId>mockito-inline</artifactId>
                <version>5.2.0</version>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-A-024
  file: "source/pom.xml"
  symbol: "validation-api"
  start_line: 120
  end_line: 124
  line_status: exact
  observation: "Dependency javax.validation:validation-api; version 2.0.1.Final; scope compile (default). Legacy javax.validation API declared with explicit version alongside the Boot jakarta validation starter."
  excerpt: |
            <dependency>
                <groupId>javax.validation</groupId>
                <artifactId>validation-api</artifactId>
                <version>2.0.1.Final</version>
            </dependency>
  confidence: high
- id: EV-A-025
  file: "source/pom.xml"
  symbol: "spring-cloud-starter-config"
  start_line: 125
  end_line: 129
  line_status: exact
  observation: "Dependency org.springframework.cloud:spring-cloud-starter-config; version 4.1.1; scope compile (default). Explicit 4.1.1 version pin overrides the version managed by the imported spring-cloud-dependencies BOM ${spring-cloud.version}=2025.0.1 (BOM-managed version not verified locally; BOM 2025.0.1 pom not cached)."
  excerpt: |
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-starter-config</artifactId>
                <version>4.1.1</version>
            </dependency>
  confidence: high
- id: EV-A-026
  file: "source/pom.xml"
  symbol: "spring-cloud-starter-bootstrap"
  start_line: 130
  end_line: 134
  line_status: exact
  observation: "Dependency org.springframework.cloud:spring-cloud-starter-bootstrap; version 4.1.1; scope compile (default). Explicit 4.1.1 version pin overrides the version managed by the imported spring-cloud-dependencies BOM ${spring-cloud.version}=2025.0.1 (BOM-managed version not verified locally; BOM 2025.0.1 pom not cached)."
  excerpt: |
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-starter-bootstrap</artifactId>
                <version>4.1.1</version>
            </dependency>
  confidence: high
- id: EV-A-027
  file: "source/pom.xml"
  symbol: "spring-cloud-dependencies"
  start_line: 137
  end_line: 161
  line_status: exact
  observation: "dependencyManagement imports BOMs: org.springframework.cloud:spring-cloud-dependencies ${spring-cloud.version} (2025.0.1), com.azure.spring:spring-cloud-azure-dependencies 5.22.0, io.micrometer:micrometer-tracing-bom 1.5.2. No Azure SDK artifact is declared under <dependencies>."
  excerpt: |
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
  file: "source/pom.xml"
  symbol: "maven-jar-plugin"
  start_line: 223
  end_line: 233
  line_status: exact
  observation: "maven-jar-plugin 3.3.0 sets manifest mainClass com.safeway.ocrr.RefundQualificationApplication."
  excerpt: |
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
  file: "source/pom.xml"
  symbol: "spring-boot-maven-plugin"
  start_line: 234
  end_line: 238
  line_status: exact
  observation: "spring-boot-maven-plugin declared with explicit version 3.3.0 while the parent Boot version is 3.5.3; no executions/configuration element is declared."
  excerpt: |
                <plugin>
                    <groupId>org.springframework.boot</groupId>
                    <artifactId>spring-boot-maven-plugin</artifactId>
                    <version>3.3.0</version>
                </plugin>
  confidence: high
- id: EV-A-030
  file: "source/pom.xml"
  symbol: "jacoco-check"
  start_line: 194
  end_line: 217
  line_status: exact
  observation: "jacoco-maven-plugin 0.8.8 check execution declares LINE and BRANCH COVEREDRATIO minimum 0.0."
  excerpt: |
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
  file: "source/src/main/resources/application.yml"
  symbol: "spring:"
  start_line: 1
  end_line: 3
  line_status: exact
  observation: "application.yml spring.application.name = ocrr-refund-qualification (default profile; applies to all profiles)."
  excerpt: |
    spring:
      application:
        name: ocrr-refund-qualification
  confidence: high
- id: EV-A-032
  file: "source/src/main/resources/application.yml"
  symbol: "compression"
  start_line: 4
  end_line: 8
  line_status: exact
  observation: "application.yml server.compression.enabled=true, server.compression.min-response-size=1024, server.port=7878."
  excerpt: |
    server:
      compression:
        enabled: true
        min-response-size: 1024
      port: 7878
  confidence: high
- id: EV-A-033
  file: "source/src/main/resources/application.yml"
  symbol: "refund-qualification:"
  start_line: 11
  end_line: 23
  line_status: exact
  observation: "Custom refund-qualification.* keys bound by QualificationProperties (@ConfigurationProperties prefix refund-qualification): sla-days 2, cohort-mapping (Standard/Moderate/Restricted), log-sampling-enabled false, log-sample-rate 0.1, polciy-approved-reason-codes map (key spelled 'polciy' in both YAML and Java field)."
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
  file: "source/src/main/resources/application.yml"
  symbol: "poolInitialSize: 1"
  start_line: 25
  end_line: 27
  line_status: exact
  observation: "Top-level custom keys poolInitialSize=1, poolMaxSize=10, maxIdleTime=20 (read by R2dbcConfig @Value; maxIdleTime interpreted as minutes in code). Keys maxAcquireTimeSeconds, maxCreateConnectionTimeSeconds, maxLifeTimeMinutes are NOT present in any repository config file (code defaults apply unless server-delivered)."
  excerpt: |
    poolInitialSize: 1
    poolMaxSize: 10
    maxIdleTime: 20
  confidence: high
- id: EV-A-035
  file: "source/src/main/resources/bootstrap.yml"
  symbol: "name: ocrr-refund-qualification"
  start_line: 1
  end_line: 7
  line_status: exact
  observation: "bootstrap.yml: spring.application.name=ocrr-refund-qualification; spring.cloud.config.enabled=true; spring.cloud.config.uri=${CONFIG_SERVER_ENDPOINT:<default dev westus config-server URL>}. No spring.cloud.config.name/profile/label/fail-fast/retry/allow-override keys present."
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
  file: "source/src/main/resources/bootstrap.yml"
  symbol: "webflux:"
  start_line: 8
  end_line: 9
  line_status: exact
  observation: "bootstrap.yml spring.webflux.base-path=${APP_CONTEXT_PATH:/} (env-overridable; default '/')."
  excerpt: |
      webflux:
        base-path: ${APP_CONTEXT_PATH:/}
  confidence: high
- id: EV-A-037
  file: "source/src/main/resources/bootstrap.yml"
  symbol: "server:"
  start_line: 10
  end_line: 11
  line_status: exact
  observation: "bootstrap.yml server.port=${SERVER_PORT:8080}. application.yml also sets server.port=7878 (two repository values for the same key; effective value depends on Spring Cloud bootstrap/application property-source ordering and on whether SERVER_PORT or a Config Server value is supplied; not resolved here)."
  excerpt: |
    server:
      port: ${SERVER_PORT:8080}
  confidence: high
- id: EV-A-038
  file: "source/src/main/resources/application-local.yml"
  symbol: "name: ocrr-refund-qualification"
  start_line: 1
  end_line: 3
  line_status: exact
  observation: "application-local.yml (profile 'local' only) repeats spring.application.name=ocrr-refund-qualification."
  excerpt: |
    spring:
      application:
        name: ocrr-refund-qualification
  confidence: high
- id: EV-A-039
  file: "source/src/main/resources/application-local.yml"
  symbol: "db:"
  start_line: 5
  end_line: 8
  line_status: exact
  observation: "application-local.yml (applies only when profile 'local' is active) defines db.url with scheme r2dbc:sqlserver, dev host ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433, database ocrr-omni-dev-westus-sqldb-01, flags encrypt=true, trustServerCertificate=true, hostNameInCertificate=*.database.windows.net; db.username and db.password are literal values committed in the file (REDACTED here). No other repository config file defines any db.* key."
  excerpt: |
    db:
     url: 'r2dbc:sqlserver://ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433/ocrr-omni-dev-westus-sqldb-01?encrypt=true&trustServerCertificate=true&hostNameInCertificate=*.database.windows.net'
     username: <redacted>
     password: <redacted>
  confidence: high
- id: EV-A-040
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "R2dbcConfig"
  start_line: 25
  end_line: 30
  line_status: exact
  observation: "R2dbcConfig (@Configuration) extends AbstractR2dbcConfiguration and autowires DbProperties."
  excerpt: |
    @Configuration
    @Slf4j
    public class R2dbcConfig extends AbstractR2dbcConfiguration {

        @Autowired
        protected DbProperties dbProperties;
  confidence: high
- id: EV-A-041
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "poolInitialSize"
  start_line: 32
  end_line: 48
  line_status: exact
  observation: "@Value injections: ${poolInitialSize}, ${poolMaxSize}, ${maxIdleTime} have NO default (startup requires the keys; supplied by application.yml); ${maxAcquireTimeSeconds:5}, ${maxCreateConnectionTimeSeconds:10}, ${maxLifeTimeMinutes:30} have code defaults and no repository config value."
  excerpt: |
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
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "connectionFactory"
  start_line: 50
  end_line: 59
  line_status: exact
  observation: "connectionFactory bean parses db.url via ConnectionFactoryOptions.parse and adds USER/PASSWORD from db.username/db.password plus tcpKeepAlive=true and sendStringParametersAsUnicode=false; driver resolved via ConnectionFactories.get (SPI)."
  excerpt: |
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
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "ConnectionPoolConfiguration"
  start_line: 71
  end_line: 80
  line_status: exact
  observation: "r2dbc-pool ConnectionPool built from the custom keys: initialSize, maxSize, maxIdleTime (minutes), maxLifeTime (minutes), maxAcquireTime (seconds), maxCreateConnectionTime (seconds), acquireRetry(2)."
  excerpt: |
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
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "r2dbcHealthIndicator"
  start_line: 83
  end_line: 99
  line_status: exact
  observation: "Custom HealthIndicator bean r2dbcHealthIndicator executes SELECT 1 through connectionFactory.create() and calls .block() with no explicit timeout; returns UP/DOWN with detail key from constants. (Recorded for the health/probe inventory topic; no classification here.)"
  excerpt: |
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
  file: "source/src/main/java/com/safeway/ocrr/properties/DbProperties.java"
  symbol: "@ConfigurationProperties(\"db\")"
  start_line: 7
  end_line: 16
  line_status: exact
  observation: "DbProperties binds prefix db (fields username, password, host, dbname, driver, url) as a @Configuration bean; only getUrl/getUsername/getPassword are referenced in src/main (R2dbcConfig lines 52-55); host/dbname/driver have no reader."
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
  file: "source/src/main/java/com/safeway/ocrr/properties/QualificationProperties.java"
  symbol: "@RefreshScope"
  start_line: 11
  end_line: 20
  line_status: exact
  observation: "QualificationProperties is @Configuration + @RefreshScope + @ConfigurationProperties(prefix refund-qualification) with fields slaDays, cohortMapping, logSamplingEnabled (default false), logSampleRate (default 0.1), polciyApprovedReasonCodes."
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
  file: "source/src/main/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCache.java"
  symbol: "@RefreshScope"
  start_line: 15
  end_line: 29
  line_status: exact
  observation: "PolicyApprovedReasonCodesCache is a @Component @RefreshScope bean copying refund-qualification.polciy-approved-reason-codes at @PostConstruct (Spring Cloud refresh-scope usage)."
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
  file: "source/src/main/java/com/safeway/ocrr/RefundQualificationApplication.java"
  symbol: "@SpringBootApplication"
  start_line: 6
  end_line: 9
  line_status: exact
  observation: "Main class com.safeway.ocrr.RefundQualificationApplication annotated only with @SpringBootApplication (no @EnableScheduling/@EnableAsync etc. on the main class); default SpringApplication.run."
  excerpt: |
    @SpringBootApplication
    public class RefundQualificationApplication {
        public static void main(String[] args) {
            SpringApplication.run(RefundQualificationApplication.class, args);
  confidence: high
- id: EV-A-049
  file: "source/src/main/java/com/safeway/ocrr/config/CacheConfig.java"
  symbol: "com.safeway.ocrr.domain.ChannelConfig"
  start_line: 5
  end_line: 6
  line_status: exact
  observation: "Production code imports com.safeway.ocrr.domain.ChannelConfig/PolicyConfig; no com/safeway/ocrr/domain directory exists under source/src (19 import lines across main and test). Likewise com.safeway.ocrr.entity.ChannelConfigEntity and PolicyConfigEntity are imported but only CohortEntity.java exists in the repository. These types are presumed supplied by ocrr-common-core (unverified)."
  excerpt: |
    import com.safeway.ocrr.domain.ChannelConfig;
    import com.safeway.ocrr.domain.PolicyConfig;
  confidence: medium
- id: EV-A-050
  file: "source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java"
  symbol: "reactor.util.retry.Retry"
  start_line: 17
  end_line: 17
  line_status: exact
  observation: "Retry in application code uses Reactor's reactor.util.retry.Retry (not spring-retry). spring-retry is not declared in pom.xml (search count 0); Spring Cloud Config client retry requires spring-retry + spring-boot-starter-aop on the classpath, neither declared directly (transitive presence unverified)."
  excerpt: |
    import reactor.util.retry.Retry;
  confidence: high
- id: EV-A-051
  file: "source/src/main/java/com/safeway/ocrr/config/AppConfig.java"
  symbol: "routerFunction"
  start_line: 32
  end_line: 36
  line_status: exact
  observation: "AppConfig routerFunction maps GET / to a temporary redirect to swagger-ui.html (WebFlux functional route)."
  excerpt: |
        @Bean
        RouterFunction<ServerResponse> routerFunction() {
            return route(GET("/"), req ->
                    ServerResponse.temporaryRedirect(URI.create("swagger-ui.html")).build());
        }
  confidence: high
- id: EV-A-052
  file: "source/.github/workflows/deploy-prod-aks.yml"
  symbol: "west-prod-deploy"
  start_line: 22
  end_line: 31
  line_status: exact
  observation: "DISABLED-DOMAIN ARTIFACT (cicd_pipeline/deployment_configuration disabled; not assessed). Prod workflow job west-prod-deploy calls external reusable workflow albertsons/esgh-central-workflow-aks oneclick-deploy-aks-helm.yml@v2 with Actionsfile/prod and kubeconfig secret ESCO_AKSRES_PROD_WESTUS_CLUSTER_01 (secret reference name only)."
  excerpt: |
      west-prod-deploy:
        if: github.event.inputs.prod == 'true'
        uses: albertsons/esgh-central-workflow-aks/.github/workflows/oneclick-deploy-aks-helm.yml@v2
        with:
          ACTIONSFILE: "Actionsfile/prod"
          TAG: ${{ github.event.inputs.Tag }}
        secrets:
          REGISTRY_USER: ${{ secrets.ACR_USER }}
          REGISTRY_PWD: ${{ secrets.ACR_PWD }}
          KUBECONFIG: ${{ secrets.ESCO_AKSRES_PROD_WESTUS_CLUSTER_01 }}
  confidence: high
- id: EV-A-053
  file: "source/.github/workflows/deploy-prod-aks.yml"
  symbol: "east-prod-deploy"
  start_line: 52
  end_line: 61
  line_status: exact
  observation: "DISABLED-DOMAIN ARTIFACT (not assessed). Prod workflow job east-prod-deploy uses Actionsfile/east-prod and kubeconfig secret ESCO_AKSRES_PROD_EASTUS_CLUSTER_01. Both west and east jobs share the same condition inputs.prod == 'true'."
  excerpt: |
      east-prod-deploy:
        if: github.event.inputs.prod == 'true'
        uses: albertsons/esgh-central-workflow-aks/.github/workflows/oneclick-deploy-aks-helm.yml@v2
        with:
          ACTIONSFILE: "Actionsfile/east-prod"
          TAG: ${{ github.event.inputs.Tag }}
        secrets:
          REGISTRY_USER: ${{ secrets.ACR_USER }}
          REGISTRY_PWD: ${{ secrets.ACR_PWD }}
          KUBECONFIG: ${{ secrets.ESCO_AKSRES_PROD_EASTUS_CLUSTER_01 }}
  confidence: high
- id: EV-A-054
  file: "source/Actionsfile/prod"
  symbol: "VALUES_PATH"
  start_line: 1
  end_line: 11
  line_status: exact
  observation: "DISABLED-DOMAIN ARTIFACT (not assessed). Actionsfile/prod references Helm values and configmap paths ocrr/env/prod/ocrr-refund-qualification/values.yaml and configmap.yaml that are NOT in this repository (external Helm repo); namespace ocrr-prod. Any probe definitions would live in those external files."
  excerpt: |
    {
       "application_properties": {
          "APPCODE": "ocrr",
          "APP_NAME": "ocrr-refund-qualification",
          "REGISTRY_URL": "escoacrprod01.azurecr.io",
          "NAMESPACE": "ocrr-prod",
          "HELM_NAME": "ocrr",
          "VALUES_PATH": "ocrr/env/prod/ocrr-refund-qualification/values.yaml",
          "CONFIG_PATH": "ocrr/env/prod/ocrr-refund-qualification/configmap.yaml"
       }
    }
  confidence: high
- id: EV-A-055
  file: "source/Actionsfile/east-prod"
  symbol: "VALUES_PATH"
  start_line: 1
  end_line: 11
  line_status: exact
  observation: "DISABLED-DOMAIN ARTIFACT (not assessed). Actionsfile/east-prod references external values-east.yaml and configmap-east.yaml (not in this repository)."
  excerpt: |
    {
       "application_properties": {
          "APPCODE": "ocrr",
          "APP_NAME": "ocrr-refund-qualification",
          "REGISTRY_URL": "escoacrprod01.azurecr.io",
          "NAMESPACE": "ocrr-prod",
          "HELM_NAME": "ocrr",
          "VALUES_PATH": "ocrr/env/prod/ocrr-refund-qualification/values-east.yaml",
          "CONFIG_PATH": "ocrr/env/prod/ocrr-refund-qualification/configmap-east.yaml"
       }
    }
  confidence: high
```
