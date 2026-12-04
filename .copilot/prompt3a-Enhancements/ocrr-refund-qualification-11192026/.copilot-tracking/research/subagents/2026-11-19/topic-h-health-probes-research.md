<!-- markdownlint-disable-file -->
# Topic H: Health checks and probes inventory (Step 1 research)

* Status: Complete
* Run date: 2026-11-19
* Assessment boundary: source/ (single microservice ocrr-refund-qualification)
* Mode: research only. This document records facts and evidence. It contains no findings, compliance statuses, severities, priorities, or remediation.
* Repository evidence records: 29 (EV-H-001 onward). Framework-default facts: 27 (FD-H-001 onward). Grounding health controls: 38 primary + 14 adjacent.
* Snapshot: the source folder is not a Git checkout (workspace_snapshot). Line numbers were computed from the files on disk by the generator script and re-verified after writing.

## Research questions

1. Repository-owned actuator configuration (management.*, exposure, health groups, probes, show-details, management port/base path, health indicator toggles, config-client health).
2. Custom HealthIndicator / ReactiveHealthIndicator / HealthContributor / availability API usage in src/main and src/test.
3. Spring Boot 3.5.x default behavior relevant to this application (exposure, probes, R2DBC health, diskSpace/ping/cache, Config client health, reactive health timeouts, shutdown lifecycle).
4. ConnectionFactory bean, cache warm-up at startup, and startup blocking.
5. Observability endpoints (prometheus).
6. Disabled-domain presence of probe definitions.
7. ocrr-common-core contents.
8. Grounding health controls for Step 2.

## Method and version basis

* Repository facts come from the files under source/. Every EV-H record carries an exact verbatim excerpt; the generator asserted that each excerpt equals the file lines and that the YAML round-trips unchanged.
* Framework defaults (FD-H records) were read from cached jars under %USERPROFILE%\.m2\repository with zipfile (configuration metadata JSON, AutoConfiguration.imports) and `javap` (annotations, constants, bytecode order) using the Red Hat JRE 21 bundled with VS Code.
* Spring Boot 3.5.3 (declared parent) is not cached. All Boot facts use the nearest cached patch, 3.5.4 (spring-boot, spring-boot-autoconfigure, spring-boot-actuator, spring-boot-actuator-autoconfigure).
* spring-cloud-config-client 4.1.1 (declared starter version) is not cached. Config-client facts use 4.3.0 (and 4.2.1 for metadata cross-check). The pom imports the spring-cloud-dependencies BOM 2025.0.1 (not cached); the cached 2025.0.0 BOM manages spring-cloud-config 4.3.0. The resolved transitive client version was not verified (no dependency tree), so Config-client FD records are confidence medium.
* No network endpoint was called. No repository file was modified.

## Key discoveries

1. No repository configuration touches actuator, health, probes, or shutdown. All three repository YAML files (application.yml, bootstrap.yml, application-local.yml) have zero management.*, probe, show-details, server.shutdown, spring.lifecycle.*, and config fail-fast keys (search register; EV-H-010, EV-H-011, EV-H-012). Actuator behavior is therefore entirely framework default (FD-H-001 to FD-H-025).
2. One custom health indicator exists: bean `r2dbcHealthIndicator` in R2dbcConfig (EV-H-016). It is an imperative `HealthIndicator` that acquires a connection from the `ConnectionPool` bean (EV-H-013, EV-H-014), runs `SELECT 1`, and calls `.block()` with no timeout argument. Because of its bean name, Boot's own R2DBC health contributor backs off (FD-H-009). The component id is `r2dbc` (FD-H-011). In this WebFlux application the framework wraps it as `Mono.fromCallable(...).subscribeOn(boundedElastic())` with no timeout (FD-H-012). Boot 3.5 has no general health-contributor timeout property; only a slow-indicator warning threshold of 10s exists (FD-H-013). The bound on connection acquisition that applies inside the indicator is the pool's maxAcquireTime (in-code default 5 s, maxCreateConnectionTime 10 s; EV-H-015). No statement or query timeout is set in the indicator or pool configuration.
3. No health groups, no explicit probe enablement, and no `AvailabilityChangeEvent` / `ApplicationAvailability` / `LivenessState` / `ReadinessState` usage exist in src/main or src/test (search register). Probe groups appear only when Boot detects Kubernetes (KUBERNETES_SERVICE_HOST + KUBERNETES_SERVICE_PORT) or probes are enabled explicitly (FD-H-005, FD-H-006). When they appear, liveness contains only `livenessState` and readiness only `readinessState`. The custom `r2dbc` indicator is then part of the aggregate `/actuator/health` only, not of `/actuator/health/liveness` or `/actuator/health/readiness` (FD-H-007, FD-H-008).
4. Health path derivation: base path `/actuator` relative to `spring.webflux.base-path` = `${APP_CONTEXT_PATH:/}` (EV-H-011, FD-H-002). Same port as the application (no management.server.port; FD-H-003). The application port value is ambiguous in the repository: application.yml sets 7878 (EV-H-010), bootstrap.yml sets `${SERVER_PORT:8080}` (EV-H-011), and the disabled-domain Dockerfile exposes 8080 (EV-H-027). Which value applies at runtime is not resolved here.
5. Exposure and detail defaults: only `health` is web-exposed (FD-H-001). `show-details` is `never` (FD-H-004), so the `r2dbc` detail and the exception carried by `Health.down(e)` are not rendered by default. There is no spring-security dependency and no WebFilter in the repository (search register). `/actuator/prometheus` is not exposed by default although the Prometheus registry is on the runtime classpath (EV-H-003, FD-H-024).
6. Other contributors expected in the aggregate by default on this classpath: `diskSpace`, `ping` (FD-H-014), `clientConfigServer` from Spring Cloud Config (FD-H-017, FD-H-018), and `refreshScope` from Spring Cloud Context (FD-H-026). Discovery contributors (`discoveryComposite`, `reactiveDiscoveryClients`) may also appear (FD-H-027; runtime creation not verified). Boot has no cache health indicator, so the Caffeine caches contribute nothing to health (FD-H-015).
7. Config-client health (4.3.0 bytecode): the indicator reads only local property-source names and never calls the Config Server. It reports UP when remote sources were loaded and UNKNOWN ("no property sources located") when none were loaded. UNKNOWN ranks below UP in aggregation (FD-H-016, FD-H-018). `spring.cloud.config.fail-fast` is not set (default false; FD-H-019), so startup continues without remote configuration when the Config Server is unreachable. The property `health.config.enabled` has no metadata entry in 4.2.1/4.3.0; enablement is `management.health.config.enabled` (FD-H-017).
8. Startup: cache warm-up runs in `@PostConstruct` of ChannelCache and PolicyCache. Both issue DB queries and start them with `.subscribe()`; bean initialization and the readiness transition do not wait for the result (EV-H-018 to EV-H-023, FD-H-023). The policy path retries transient errors (3 attempts, 2 s backoff; EV-H-022, EV-H-023); the channel path has no retry (EV-H-020). PolicyApprovedReasonCodesCache makes no DB call (EV-H-024). The only `.block()` in src/main is inside the health indicator.
9. Shutdown (framework defaults only; no repository setting): `server.shutdown` is graceful in 3.5.x (FD-H-020) and the per-phase timeout is 30s (FD-H-021). On context close, readiness REFUSING_TRAFFIC is published before lifecycle beans (including the graceful web server shutdown) stop (FD-H-022). The repository has no `@PreDestroy`, `SmartLifecycle`, or `ContextClosedEvent` usage.
10. Disabled domains (presence only, not assessed): no livenessProbe / readinessProbe / startupProbe / `/actuator` / `HEALTHCHECK` text appears in source/.github/workflows, source/Actionsfile, or source/Dockerfile. Deployments delegate to an external central Helm workflow (EV-H-029), so probe definitions live outside the repository. The Dockerfile has `EXPOSE 8080` and an exec-form `CMD` (EV-H-027, EV-H-028).
11. ocrr-common-core rc-1.1-20261012-12 (EV-H-009) is not cached under ~/.m2 (com/safeway/ocrr/ocrr-common-core is absent). Its auto-configuration imports, health contributors, and WebFilters cannot be inspected; this is recorded as an evidence gap. Domain classes `com.safeway.ocrr.domain.ChannelConfig` / `PolicyConfig` are referenced but not defined in the repository; they are presumably supplied by this jar (unverified).

## Derived health surface (composed from EV + FD; not itself repository evidence)

| Item | Value | Basis |
|---|---|---|
| Health endpoint path | {APP_CONTEXT_PATH or /}/actuator/health | EV-H-011, FD-H-002 |
| Management port | application server port (no override) | FD-H-003 |
| Web-exposed endpoints | health only | FD-H-001, search register |
| Liveness / readiness groups | present only when Kubernetes is detected or probes are enabled; members livenessState / readinessState only | FD-H-005 to FD-H-008 |
| Additional /livez, /readyz paths | off (add-additional-paths default false) | FD-H-007 |
| Aggregate components (expected) | r2dbc (custom), diskSpace, ping, clientConfigServer, refreshScope; possibly discoveryComposite / reactiveDiscoveryClients | EV-H-016, FD-H-011, FD-H-014, FD-H-017, FD-H-026, FD-H-027 |
| Boot auto R2DBC contributor | suppressed by bean name r2dbcHealthIndicator | FD-H-009 |
| Custom r2dbc indicator execution | blocking call on boundedElastic via adapter; no timeout operator; pool acquire bound 5 s default | EV-H-015, EV-H-016, FD-H-012, FD-H-013 |
| Details shown | none (show-details never) | FD-H-004 |
| Cache health | none | FD-H-015 |
| Shutdown | graceful default, 30s per phase, readiness REFUSING_TRAFFIC published on close | FD-H-020 to FD-H-022 |
| Startup warm-up | detached subscribe() in @PostConstruct; not tied to readiness | EV-H-018, EV-H-019, FD-H-023 |
| Probe definitions (Kubernetes) | not in repository (external Helm workflow) | EV-H-029, search register |

## Repository evidence records

```yaml
- id: EV-H-001
  file: "source/pom.xml"
  symbol: "spring-boot-starter-parent"
  start_line: 6
  end_line: 11
  line_status: exact
  observation: "Parent POM is spring-boot-starter-parent version 3.5.3; Spring Boot managed versions (actuator, webflux, r2dbc support) derive from this parent."
  excerpt: |2
        <parent>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-parent</artifactId>
            <version>3.5.3</version>
            <relativePath/>
        </parent>
  confidence: high

- id: EV-H-002
  file: "source/pom.xml"
  symbol: "spring-boot-starter-actuator"
  start_line: 37
  end_line: 40
  line_status: exact
  observation: "Actuator starter is declared with no explicit version (parent-managed). This puts the health endpoint, health contributor auto-configuration, and availability probe auto-configuration on the classpath."
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-actuator</artifactId>
            </dependency>
  confidence: high

- id: EV-H-003
  file: "source/pom.xml"
  symbol: "micrometer-registry-prometheus"
  start_line: 49
  end_line: 53
  line_status: exact
  observation: "Prometheus meter registry is declared with runtime scope. No repository configuration adds the prometheus endpoint to web exposure (see search register)."
  excerpt: |2
            <dependency>
                <groupId>io.micrometer</groupId>
                <artifactId>micrometer-registry-prometheus</artifactId>
                <scope>runtime</scope>
            </dependency>
  confidence: high

- id: EV-H-004
  file: "source/pom.xml"
  symbol: "spring-boot-starter-webflux"
  start_line: 58
  end_line: 61
  line_status: exact
  observation: "Reactive web stack (WebFlux) is the web runtime; the actuator health endpoint is served by the reactive health web extension."
  excerpt: |2
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-webflux</artifactId>
            </dependency>
  confidence: high

- id: EV-H-005
  file: "source/pom.xml"
  symbol: "spring-boot-starter-cache + caffeine"
  start_line: 77
  end_line: 84
  line_status: exact
  observation: "Cache starter and Caffeine are declared (parent-managed versions)."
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
  file: "source/pom.xml"
  symbol: "r2dbc-pool / r2dbc-mssql / spring-data-r2dbc"
  start_line: 90
  end_line: 104
  line_status: exact
  observation: "r2dbc-pool 1.0.0.RELEASE and r2dbc-mssql 1.0.0.RELEASE (runtime) are pinned; spring-data-r2dbc is parent-managed. io.r2dbc.spi.ConnectionFactory is therefore on the classpath."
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
  file: "source/pom.xml"
  symbol: "spring-cloud-starter-config / spring-cloud-starter-bootstrap"
  start_line: 125
  end_line: 134
  line_status: exact
  observation: "Spring Cloud Config client starter and bootstrap starter are both declared with explicit version 4.1.1."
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
  file: "source/pom.xml"
  symbol: "spring-cloud.version"
  start_line: 21
  end_line: 21
  line_status: exact
  observation: "Spring Cloud BOM property is 2025.0.1; the BOM is imported in dependencyManagement and can govern transitive Spring Cloud artifact versions (resolved spring-cloud-config-client version not verified; no dependency tree available)."
  excerpt: |2
            <spring-cloud.version>2025.0.1</spring-cloud.version>
  confidence: high

- id: EV-H-009
  file: "source/pom.xml"
  symbol: "ocrr-common-core"
  start_line: 28
  end_line: 32
  line_status: exact
  observation: "Internal dependency com.safeway.ocrr:ocrr-common-core:rc-1.1-20261012-12 is declared. Its contents (auto-configuration, health contributors, web filters) are not in the repository and the jar is not cached locally."
  excerpt: |2
            <dependency>
                <groupId>com.safeway.ocrr</groupId>
                <artifactId>ocrr-common-core</artifactId>
                <version>rc-1.1-20261012-12</version>
            </dependency>
  confidence: high

- id: EV-H-010
  file: "source/src/main/resources/application.yml"
  symbol: "application.yml (whole file)"
  start_line: 1
  end_line: 27
  line_status: exact
  observation: "Whole repository application.yml. It sets server.port 7878 and server compression, plus application-specific keys. It contains no management.*, spring.lifecycle.*, server.shutdown, health, or probe keys."
  excerpt: |2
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
  file: "source/src/main/resources/bootstrap.yml"
  symbol: "bootstrap.yml (whole file)"
  start_line: 1
  end_line: 11
  line_status: exact
  observation: "Whole repository bootstrap.yml. It sets spring.cloud.config.enabled true, a config server uri with a default value, spring.webflux.base-path ${APP_CONTEXT_PATH:/} and server.port ${SERVER_PORT:8080}. It contains no spring.cloud.config.fail-fast, retry, timeout, or management.* keys. Which server.port value wins at runtime versus application.yml (7878) is not resolved here."
  excerpt: |2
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
  file: "source/src/main/resources/application-local.yml"
  symbol: "application-local.yml spring.application.name"
  start_line: 1
  end_line: 3
  line_status: exact
  observation: "application-local.yml (local profile) has 8 lines: spring.application.name and db.url/db.username/db.password keys (values not reproduced; the file holds credential values). It contains no management.* or health keys."
  excerpt: |2
    spring:
      application:
        name: ocrr-refund-qualification
  confidence: high

- id: EV-H-013
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "R2dbcConfig#connectionFactory"
  start_line: 50
  end_line: 51
  line_status: exact
  observation: "A bean named connectionFactory of declared type io.r2dbc.spi.ConnectionFactory is defined in a @Configuration class that extends AbstractR2dbcConfiguration."
  excerpt: |2
        @Bean
        public ConnectionFactory connectionFactory() {
  confidence: high

- id: EV-H-014
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "R2dbcConfig#connectionFactory ConnectionPool"
  start_line: 71
  end_line: 80
  line_status: exact
  observation: "The connectionFactory bean returns an io.r2dbc.pool.ConnectionPool wrapping the MSSQL ConnectionFactory, with initialSize/maxSize/maxIdleTime/maxLifeTime/maxAcquireTime/maxCreateConnectionTime and acquireRetry(2). No validationQuery or validationDepth option is set on the pool builder."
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
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "R2dbcConfig maxAcquireTimeSeconds / maxCreateConnectionTimeSeconds / maxLifeTimeMinutes"
  start_line: 41
  end_line: 48
  line_status: exact
  observation: "Pool acquire, create-connection and lifetime settings are @Value properties with in-code defaults 5 s, 10 s and 30 min. These keys are not set in repository YAML."
  excerpt: |2
        @Value("${maxAcquireTimeSeconds:5}")
        private int maxAcquireTimeSeconds;

        @Value("${maxCreateConnectionTimeSeconds:10}")
        private int maxCreateConnectionTimeSeconds;

        @Value("${maxLifeTimeMinutes:30}")
        private int maxLifeTimeMinutes;
  confidence: high

- id: EV-H-016
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "R2dbcConfig#r2dbcHealthIndicator"
  start_line: 83
  end_line: 99
  line_status: exact
  observation: "Custom imperative HealthIndicator bean named r2dbcHealthIndicator. Each invocation creates a connection from the injected ConnectionFactory (the ConnectionPool bean), executes SELECT 1, closes the connection, and calls .block() with no timeout argument. It returns UP with detail r2dbc=QUERY_OK, or DOWN(e) with detail r2dbc=QUERY_FAILED for any Exception."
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
  file: "source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java"
  symbol: "QualificationConstants R2DBC / QUERY_OK / QUERY_FAILED"
  start_line: 8
  end_line: 10
  line_status: exact
  observation: "Detail key and messages used by the custom health indicator: key \"r2dbc\", values \"Validation query is successful.\" / \"Validation query failed.\"."
  excerpt: |2
        public static final String R2DBC = "r2dbc";
        public static final String QUERY_OK = "Validation query is successful.";
        public static final String QUERY_FAILED = "Validation query failed.";
  confidence: high

- id: EV-H-018
  file: "source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java"
  symbol: "ChannelCache#loadChannelConfigs"
  start_line: 24
  end_line: 39
  line_status: exact
  observation: "Startup cache warm-up: @PostConstruct calls channelConfigService.getAllActiveChannelConfiguration() (DB query) and starts it with .subscribe() (no block). Bean initialization does not wait for the DB result; errors are logged via doOnError. No readiness or availability state is tied to completion."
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
  file: "source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java"
  symbol: "PolicyCache#loadAllPolicies"
  start_line: 24
  end_line: 36
  line_status: exact
  observation: "Startup cache warm-up: @PostConstruct calls policyConfigService.getAllPolicy() (DB query through the cache helper with retryWhen) and starts it with .subscribe(). Bean initialization does not wait for completion; no readiness or availability state is tied to completion."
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
  file: "source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java"
  symbol: "ChannelConfigService#getAllActiveChannelConfiguration"
  start_line: 49
  end_line: 51
  line_status: exact
  observation: "The channel warm-up query is a direct repository call (findByIsActiveTrueOrderByRuleOrderAsc) with no retry or timeout operator in this method."
  excerpt: |2
        public Flux<ChannelConfig> getAllActiveChannelConfiguration() {
            return channelConfigRepository.findByIsActiveTrueOrderByRuleOrderAsc().map(QualificationUtils::toChannelConfig);
        }
  confidence: high

- id: EV-H-021
  file: "source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java"
  symbol: "PolicyConfigService#getPoliciesWithCache / #getAllPolicy"
  start_line: 32
  end_line: 53
  line_status: exact
  observation: "getAllPolicy() goes through getPoliciesWithCache: cache lookup first, otherwise DB query with retryWhen(getDefaultRetry()) and onErrorResume mapping to NoPolicyConfigException. At startup the cache is empty, so the warm-up path queries the DB."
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
  file: "source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java"
  symbol: "QualificationUtils#getDefaultRetry"
  start_line: 68
  end_line: 74
  line_status: exact
  observation: "Retry.backoff(MAX_RETRY_ATTEMPTS, RETRY_BACKOFF_SECONDS) filtered by isTransientError (used by the policy warm-up path)."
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
  file: "source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java"
  symbol: "QualificationConstants MAX_RETRY_ATTEMPTS / RETRY_BACKOFF_SECONDS"
  start_line: 5
  end_line: 6
  line_status: exact
  observation: "Retry constants: 3 attempts, 2 s initial backoff."
  excerpt: |2
        public static final int MAX_RETRY_ATTEMPTS = 3;
        public static final int RETRY_BACKOFF_SECONDS = 2;
  confidence: high

- id: EV-H-024
  file: "source/src/main/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCache.java"
  symbol: "PolicyApprovedReasonCodesCache#init"
  start_line: 15
  end_line: 29
  line_status: exact
  observation: "@RefreshScope component whose @PostConstruct copies a property map; no DB or network call at startup."
  excerpt: |2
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
  file: "source/src/main/java/com/safeway/ocrr/config/AppConfig.java"
  symbol: "AppConfig#routerFunction"
  start_line: 32
  end_line: 36
  line_status: exact
  observation: "Functional route: GET \"/\" returns a temporary redirect to swagger-ui.html. No custom health or probe route is defined in application code."
  excerpt: |2
        @Bean
        RouterFunction<ServerResponse> routerFunction() {
            return route(GET("/"), req ->
                    ServerResponse.temporaryRedirect(URI.create("swagger-ui.html")).build());
        }
  confidence: high

- id: EV-H-026
  file: "source/src/main/java/com/safeway/ocrr/RefundQualificationApplication.java"
  symbol: "RefundQualificationApplication"
  start_line: 1
  end_line: 11
  line_status: exact
  observation: "Main class runs SpringApplication.run with no listeners, availability customization, or shutdown hook configuration."
  excerpt: |2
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

- id: EV-H-027
  file: "source/Dockerfile"
  symbol: "Dockerfile EXPOSE"
  start_line: 22
  end_line: 23
  line_status: exact
  observation: "DISABLED DOMAIN (container_build) - presence only, not assessed: Dockerfile exposes port 8080. No HEALTHCHECK instruction is present in the file."
  excerpt: |2
    #Expose the container port
    EXPOSE 8080
  confidence: high

- id: EV-H-028
  file: "source/Dockerfile"
  symbol: "Dockerfile CMD"
  start_line: 28
  end_line: 29
  line_status: exact
  observation: "DISABLED DOMAIN (container_build) - presence only, not assessed: exec-form CMD starts java -jar directly."
  excerpt: |2
    #Starting the application
    CMD ["java", "-jar", "/app/ocrr-refund-qualification.jar"]
  confidence: high

- id: EV-H-029
  file: "source/.github/workflows/deploy-nonprod-aks.yml"
  symbol: "deploy job uses central helm workflow"
  start_line: 43
  end_line: 43
  line_status: exact
  observation: "DISABLED DOMAIN (cicd_pipeline/deployment_configuration) - presence only, not assessed: deployment delegates to an external central Helm workflow. No probe definition (livenessProbe/readinessProbe/startupProbe/health path) appears in any repository workflow or Actionsfile."
  excerpt: |2
        uses: albertsons/esgh-central-workflow-aks/.github/workflows/oneclick-deploy-aks-helm.yml@v2
  confidence: high
```

## Framework-default facts (not repository evidence)

```yaml
- id: FD-H-001
  fact: "Default web exposure of actuator endpoints is management.endpoints.web.exposure.include = [health]; no other endpoint (including prometheus) is exposed over HTTP unless exposure is configured."
  source: "~/.m2 spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/additional-spring-configuration-metadata.json (management.endpoints.web.exposure.include defaultValue [\"health\"])"
  version_basis: "Spring Boot 3.5.4 artifact (3.5.3 declared in pom is not cached; nearest cached 3.5.x patch)"
  confidence: high
- id: FD-H-002
  fact: "management.endpoints.web.base-path defaults to /actuator and is relative to the WebFlux base path (spring.webflux.base-path) when the management server shares the main server; with bootstrap.yml base-path ${APP_CONTEXT_PATH:/} the health endpoint path is {APP_CONTEXT_PATH}/actuator/health (or /actuator/health when the variable is unset)."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json (management.endpoints.web.base-path defaultValue /actuator; description: relative to server.servlet.context-path or spring.webflux.base-path when the management server port is not set)"
  version_basis: "Spring Boot 3.5.4 artifact"
  confidence: high
- id: FD-H-003
  fact: "management.server.port has no default; actuator endpoints are served on the application server port. No repository value sets a separate management port."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json (management.server.port, no defaultValue; description: uses the same port as the application by default)"
  version_basis: "Spring Boot 3.5.4 artifact"
  confidence: high
- id: FD-H-004
  fact: "management.endpoint.health.show-details defaults to never; show-components has no default and falls back to show-details. With defaults the health response carries only the aggregate status (no component names or details such as the r2dbc detail or exception text)."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json (show-details defaultValue never; show-components description)"
  version_basis: "Spring Boot 3.5.4 artifact"
  confidence: high
- id: FD-H-005
  fact: "management.endpoint.health.probes.enabled defaults to false. AvailabilityProbesAutoConfiguration is guarded by ProbesCondition, which matches when management.endpoint.health.probes.enabled (or deprecated management.health.probes.enabled) is set and not 'false', or otherwise when CloudPlatform.getActive(environment) is KUBERNETES or CLOUD_FOUNDRY ('running on Kubernetes' / 'running on Cloud Foundry'); else no match."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar AvailabilityProbesAutoConfiguration$ProbesCondition.class (javap: ENABLED_PROPERTY, DEPRECATED_ENABLED_PROPERTY, CloudPlatform.getActive, condition messages) + additional metadata (probes.enabled defaultValue false)"
  version_basis: "Spring Boot 3.5.4 bytecode"
  confidence: high
- id: FD-H-006
  fact: "CloudPlatform.KUBERNETES is detected from the system environment when both KUBERNETES_SERVICE_HOST and KUBERNETES_SERVICE_PORT are present (or a *_SERVICE_HOST/*_SERVICE_PORT pair matches); spring.main.cloud-platform can override detection. In an AKS pod these variables are normally injected by Kubernetes, so probe groups auto-enable without repository configuration."
  source: "spring-boot-3.5.4.jar org/springframework/boot/cloud/CloudPlatform$6.class (javap constants KUBERNETES_SERVICE_HOST, KUBERNETES_SERVICE_PORT, _SERVICE_HOST, _SERVICE_PORT); spring-boot-3.5.4.jar additional metadata spring.main.cloud-platform. Kubernetes env injection = Kubernetes documentation (not repository evidence)."
  version_basis: "Spring Boot 3.5.4 bytecode"
  confidence: high
- id: FD-H-007
  fact: "When probes are enabled, AvailabilityProbesHealthEndpointGroups adds groups 'liveness' (member livenessState) and 'readiness' (member readinessState) only, served at {base}/actuator/health/liveness and /readiness; additional main-port paths /livez and /readyz are added only when management.endpoint.health.probes.add-additional-paths is true (default false)."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar AvailabilityProbesHealthEndpointGroups.class (javap strings liveness, /livez, livenessState, readiness, /readyz, readinessState); AvailabilityProbesHealthEndpointGroupsPostProcessor.class (reads management.endpoint.health.probes.add-additional-paths); additional metadata add-additional-paths defaultValue false"
  version_basis: "Spring Boot 3.5.4 bytecode + metadata"
  confidence: high
- id: FD-H-008
  fact: "livenessStateHealthIndicator and readinessStateHealthIndicator beans are registered by AvailabilityProbesAutoConfiguration when ProbesCondition matches (@ConditionalOnMissingBean by name), independent of management.health.livenessstate.enabled / readinessstate.enabled (both default false, which govern AvailabilityHealthContributorAutoConfiguration via @ConditionalOnBooleanProperty). These indicators report ApplicationAvailability state only; they do not call any dependency."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar AvailabilityProbesAutoConfiguration.class and AvailabilityHealthContributorAutoConfiguration.class (javap annotations); additional metadata livenessstate/readinessstate enabled defaultValue false"
  version_basis: "Spring Boot 3.5.4 bytecode + metadata"
  confidence: high
- id: FD-H-009
  fact: "Boot's R2DBC health auto-configuration (ConnectionFactoryHealthContributorAutoConfiguration) requires @ConditionalOnClass(ConnectionFactory), @ConditionalOnBean(ConnectionFactory) and @ConditionalOnEnabledHealthIndicator(\"r2dbc\"), and its r2dbcHealthContributor bean is @ConditionalOnMissingBean(name = {\"r2dbcHealthIndicator\", \"r2dbcHealthContributor\"}). The repository bean named r2dbcHealthIndicator (EV-H-016) therefore takes the place of Boot's ConnectionFactoryHealthIndicator. management.health.r2dbc.enabled has no metadata entry in 3.5.4; enablement follows management.health.defaults.enabled (default true) unless the key is set."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar org/springframework/boot/actuate/autoconfigure/r2dbc/ConnectionFactoryHealthContributorAutoConfiguration.class (javap RuntimeVisibleAnnotations); metadata (management.health.r2dbc.enabled absent; management.health.defaults.enabled defaultValue true); ConditionalOnEnabledHealthIndicator fallback = Spring Boot reference documentation"
  version_basis: "Spring Boot 3.5.4 bytecode + metadata"
  confidence: high
- id: FD-H-010
  fact: "Reference only (not active because of FD-H-009): Boot's ConnectionFactoryHealthIndicator adds detail 'database' and validates with the configured validation query when present, otherwise Connection.validate(ValidationDepth.REMOTE)."
  source: "spring-boot-actuator-3.5.4.jar org/springframework/boot/actuate/r2dbc/ConnectionFactoryHealthIndicator.class (javap: validate, validateWithQuery, validateWithConnectionValidation, ValidationDepth.REMOTE)"
  version_basis: "Spring Boot 3.5.4 bytecode"
  confidence: high
- id: FD-H-011
  fact: "Health contributor IDs are bean names with a trailing 'healthindicator' / 'healthcontributor' suffix removed (case-insensitive). Bean r2dbcHealthIndicator becomes component 'r2dbc'; Spring Cloud Config bean clientConfigServerHealthIndicator becomes 'clientConfigServer'."
  source: "spring-boot-actuator-3.5.4.jar org/springframework/boot/actuate/health/HealthContributorNameFactory.class (javap: toLowerCase, endsWith, substring, strings healthindicator / healthcontributor)"
  version_basis: "Spring Boot 3.5.4 bytecode"
  confidence: high
- id: FD-H-012
  fact: "In a reactive application an imperative HealthIndicator is adapted by HealthIndicatorReactiveAdapter as Mono.fromCallable(delegate::health).subscribeOn(Schedulers.boundedElastic()); the adapter adds no timeout operator."
  source: "spring-boot-actuator-3.5.4.jar org/springframework/boot/actuate/health/HealthIndicatorReactiveAdapter.class (javap health(): fromCallable, boundedElastic, subscribeOn, areturn)"
  version_basis: "Spring Boot 3.5.4 bytecode"
  confidence: high
- id: FD-H-013
  fact: "Boot 3.5 exposes no general timeout property for health contributors. management.endpoint.health.logging.slow-indicator-threshold (default 10s) only logs a warning for slow indicators (HealthEndpointSupport compares elapsed time and calls Log.warn). Indicator-specific timeouts exist only for couchbase and elasticsearch."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar metadata (management.endpoint.health.logging.slow-indicator-threshold defaultValue 10s; timeout keys only management.health.couchbase.timeout, management.health.elasticsearch.response-timeout); spring-boot-actuator-3.5.4.jar HealthEndpointSupport.class (slowIndicatorLoggingThreshold, Duration.compareTo, Log.warn)"
  version_basis: "Spring Boot 3.5.4 bytecode + metadata"
  confidence: high
- id: FD-H-014
  fact: "Default health contributors relevant to this classpath: diskSpace (management.health.diskspace.enabled default true, threshold 10MB) and ping (management.health.ping.enabled default true). management.health.db.enabled (default true) concerns JDBC DataSource indicators; no DataSource bean is defined in repository code."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar additional metadata; DiskSpaceHealthContributorAutoConfiguration.class (@ConditionalOnEnabledHealthIndicator diskspace); HealthContributorAutoConfiguration.class (pingHealthContributor @ConditionalOnEnabledHealthIndicator ping)"
  version_basis: "Spring Boot 3.5.4 bytecode + metadata"
  confidence: high
- id: FD-H-015
  fact: "Boot provides no cache health indicator: there is no management.health.*cache* key, and the only cache-related auto-configurations are CachesEndpointAutoConfiguration (caches endpoint, not in default web exposure) and CacheMetricsAutoConfiguration. The Caffeine Cache beans in this repository therefore contribute nothing to health."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar metadata (no cache health keys) + META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports (lines 7 and 56)"
  version_basis: "Spring Boot 3.5.4 artifact"
  confidence: high
- id: FD-H-016
  fact: "Default status aggregation order is DOWN, OUT_OF_SERVICE, UP, UNKNOWN: any DOWN component makes the aggregate DOWN, and UNKNOWN ranks below UP so it does not lower an otherwise UP aggregate. Default HTTP status mapping returns 503 for DOWN and OUT_OF_SERVICE and 200 otherwise."
  source: "spring-boot-actuator-3.5.4.jar SimpleStatusAggregator.class (javap static order DOWN, OUT_OF_SERVICE, UP, UNKNOWN); HTTP mapping = Spring Boot reference documentation"
  version_basis: "Spring Boot 3.5.4 bytecode (order); documentation (HTTP mapping)"
  confidence: high
- id: FD-H-017
  fact: "Spring Cloud Config client registers ConfigServerHealthIndicator (bean clientConfigServerHealthIndicator) in ConfigServerHealthIndicatorConfiguration, guarded by @ConditionalOnClass(HealthIndicator) and @ConditionalOnEnabledHealthIndicator(\"config\") (property management.health.config.enabled, default from management.health.defaults.enabled=true). The key health.config.enabled has no metadata entry in 4.2.1 or 4.3.0. ConfigClientHealthProperties uses prefix health.config with timeToLive default Duration.ofMinutes(5)."
  source: "~/.m2 spring-cloud-config-client-4.3.0.jar ConfigClientAutoConfiguration$ConfigServerHealthIndicatorConfiguration.class, ConfigClientHealthProperties.class (javap); spring-configuration-metadata.json of 4.3.0 and 4.2.1 (health.config.time-to-live 5m; health.config.enabled absent)"
  version_basis: "spring-cloud-config-client 4.3.0 / 4.2.1 artifacts; declared starter 4.1.1 is not cached; the resolved transitive version under BOM 2025.0.1 was not verified (cached 2025.0.0 BOM manages spring-cloud-config 4.3.0)"
  confidence: medium
- id: FD-H-018
  fact: "ConfigServerHealthIndicator.doHealthCheck makes no call to the Config Server. It reads local Environment property sources whose names start with 'configClient', 'bootstrapProperties-' or 'configserver:' (cached for health.config.time-to-live). It reports UP with detail propertySources when any are found, and UNKNOWN with detail error='no property sources located' when none are found. Combined with FD-H-016, a Config Server that was unreachable at startup yields UNKNOWN for this component, which does not lower an UP aggregate; later Config Server outages do not change it."
  source: "spring-cloud-config-client-4.3.0.jar ConfigServerHealthIndicator.class (javap doHealthCheck, getPropertySource, isCacheStale, lambda name prefixes)"
  version_basis: "spring-cloud-config-client 4.3.0 bytecode; 4.1.1 not cached"
  confidence: medium
- id: FD-H-019
  fact: "spring.cloud.config.fail-fast defaults to false (startup continues without remote configuration when the Config Server is unreachable). Metadata lists request-connect-timeout and request-read-timeout with defaultValue 0; the effective field initializers were not verified from bytecode."
  source: "spring-cloud-config-client-4.3.0.jar META-INF/spring-configuration-metadata.json"
  version_basis: "spring-cloud-config-client 4.3.0 metadata; 4.1.1 not cached"
  confidence: medium
- id: FD-H-020
  fact: "server.shutdown defaults to graceful in Spring Boot 3.5.x."
  source: "spring-boot-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json (server.shutdown defaultValue graceful)"
  version_basis: "Spring Boot 3.5.4 metadata"
  confidence: high
- id: FD-H-021
  fact: "spring.lifecycle.timeout-per-shutdown-phase defaults to 30s; the graceful web server shutdown runs in WebServerGracefulShutdownLifecycle at SMART_LIFECYCLE_PHASE = 2147482623 (Integer.MAX_VALUE - 1024)."
  source: "spring-boot-autoconfigure-3.5.4.jar metadata (spring.lifecycle.timeout-per-shutdown-phase defaultValue 30s); spring-boot-3.5.4.jar org/springframework/boot/web/context/WebServerGracefulShutdownLifecycle.class (javap ConstantValue int 2147482623, stop -> WebServer.shutDownGracefully)"
  version_basis: "Spring Boot 3.5.4 bytecode + metadata"
  confidence: high
- id: FD-H-022
  fact: "ReactiveWebServerApplicationContext.doClose() publishes AvailabilityChangeEvent(ReadinessState.REFUSING_TRAFFIC) when the context is active, and only then calls super.doClose() (which stops lifecycle beans, including graceful web server shutdown), and finally destroys the web server."
  source: "spring-boot-3.5.4.jar org/springframework/boot/web/reactive/context/ReactiveWebServerApplicationContext.class (javap doClose bytecode order: isActive, REFUSING_TRAFFIC, AvailabilityChangeEvent.publish, GenericReactiveWebApplicationContext.doClose, WebServer.destroy)"
  version_basis: "Spring Boot 3.5.4 bytecode"
  confidence: high
- id: FD-H-023
  fact: "ApplicationAvailabilityAutoConfiguration always registers ApplicationAvailabilityBean (@ConditionalOnMissingBean ApplicationAvailability). Spring Boot sets LivenessState.CORRECT after context refresh and ReadinessState.ACCEPTING_TRAFFIC after application/command-line runners complete; @PostConstruct work that only calls subscribe() does not delay these transitions."
  source: "spring-boot-autoconfigure-3.5.4.jar ApplicationAvailabilityAutoConfiguration.class (javap); state transition timing = Spring Boot reference documentation (Application Availability)"
  version_basis: "Spring Boot 3.5.4 bytecode (bean); documentation (timing)"
  confidence: high
- id: FD-H-024
  fact: "management.prometheus.metrics.export.enabled defaults to true (meter registry active when micrometer-registry-prometheus is present), but the prometheus web endpoint is outside the default exposure list (FD-H-001)."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar META-INF/spring-configuration-metadata.json"
  version_basis: "Spring Boot 3.5.4 metadata"
  confidence: high
- id: FD-H-025
  fact: "management.endpoint.health.validate-group-membership defaults to true (startup fails if a configured health group names a contributor that does not exist); no health groups are configured in the repository."
  source: "spring-boot-actuator-autoconfigure-3.5.4.jar additional metadata"
  version_basis: "Spring Boot 3.5.4 metadata"
  confidence: high
- id: FD-H-026
  fact: "Spring Cloud Context registers RefreshScopeHealthIndicator (bean refreshScopeHealthIndicator, component 'refreshScope') in RefreshEndpointAutoConfiguration, guarded by @ConditionalOnEnabledHealthIndicator(\"refresh\") and @ConditionalOnClass(EndpointAutoConfiguration, Health). The RefreshScope bean comes from RefreshAutoConfiguration (spring.cloud.refresh.enabled). The repository uses @RefreshScope (EV-H-024)."
  source: "~/.m2 spring-cloud-context-4.3.0.jar RefreshEndpointAutoConfiguration.class, RefreshAutoConfiguration.class, org/springframework/cloud/health/RefreshScopeHealthIndicator.class (javap annotations); AutoConfiguration.imports lines 3-4"
  version_basis: "spring-cloud-context 4.3.0 bytecode; the resolved version under the 4.1.1 starters + 2025.0.1 BOM was not verified"
  confidence: medium
- id: FD-H-027
  fact: "Spring Cloud Commons registers discovery health contributors when a DiscoveryClient / ReactiveDiscoveryClient bean exists (SimpleDiscoveryClientAutoConfiguration and SimpleReactiveDiscoveryClientAutoConfiguration are in its auto-configuration imports): DiscoveryClientHealthIndicator + DiscoveryCompositeHealthContributor (component 'discoveryComposite') and ReactiveDiscoveryCompositeHealthContributor (component 'reactiveDiscoveryClients'), guarded by spring.cloud.discovery.client.health-indicator.enabled / composite-indicator.enabled. The blocking indicator reports 'Discovery Client not initialized' (UNKNOWN) until a discovery-initialized event; no service registry is used in the repository. Whether these beans are created in this application was not verified at runtime."
  source: "~/.m2 spring-cloud-commons-4.3.0.jar CommonsClientAutoConfiguration$DiscoveryLoadBalancerConfiguration.class, ReactiveCommonsClientAutoConfiguration$ReactiveDiscoveryLoadBalancerConfiguration.class, DiscoveryClientHealthIndicator.class, ConditionalOnDiscoveryHealthIndicatorEnabled.class (javap), AutoConfiguration.imports lines 1-6"
  version_basis: "spring-cloud-commons 4.3.0 bytecode; resolved version not verified"
  confidence: medium
```

## Search register (absence and presence evidence)

The scopes are repo-config = source/src/main/resources (application.yml, bootstrap.yml, application-local.yml); main-java = source/src/main/java/com/safeway/ocrr; test-java = source/src/test; disabled-domain = source/.github/workflows, source/Actionsfile, source/Dockerfile (labelled disabled domain, not assessed). Each count is the number of matching lines. Regexes are case-insensitive except for the Java type names, HEALTHCHECK and EXPOSE. The `group` and `security` hits in pom/test/domain code are unrelated words (groupId, policyGroup); they are listed only to show the scan ran.

| Term | Regex | repo-config (3 files) | main-java (39) | test-java (6) | disabled-domain (21) | Hit locations |
|---|---|---|---|---|---|---|
| management.* key or prefix | `^\s*management\s*:¦management\.` | 0 | 0 | 0 | 0 | none |
| endpoints / exposure | `exposure¦^\s*endpoints?\s*:¦endpoints\.web` | 0 | 0 | 0 | 0 | none |
| health group (group:) | `^\s*group\s*:¦health\.group` | 0 | 0 | 0 | 0 | none |
| probes | `probes?` | 0 | 0 | 0 | 0 | none |
| livenessstate / liveness | `liveness` | 0 | 0 | 0 | 0 | none |
| readinessstate / readiness | `readiness` | 0 | 0 | 0 | 0 | none |
| show-details / show-components | `show-details¦show-components¦showDetails` | 0 | 0 | 0 | 0 | none |
| health (any case) | `health` | 0 | 6 | 0 | 0 | source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:14; source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:15; source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:83; source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:85; source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:94; source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:96 |
| health.config / config health | `health\s*[.:]\s*config¦health\.config` | 0 | 0 | 0 | 0 | none |
| prometheus | `prometheus` | 0 | 0 | 0 | 0 | none |
| server.shutdown / shutdown | `shutdown` | 0 | 0 | 0 | 0 | none |
| spring.lifecycle / timeout-per-shutdown-phase | `lifecycle¦timeout-per-shutdown-phase` | 0 | 0 | 0 | 0 | none |
| fail-fast (config client) | `fail-fast¦failFast` | 0 | 0 | 0 | 0 | none |
| HealthIndicator | `HealthIndicator` | 0 | 2 | 0 | 0 | source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:15; source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:85 |
| ReactiveHealthIndicator | `ReactiveHealthIndicator` | 0 | 0 | 0 | 0 | none |
| HealthContributor | `HealthContributor` | 0 | 0 | 0 | 0 | none |
| AvailabilityChangeEvent | `AvailabilityChangeEvent` | 0 | 0 | 0 | 0 | none |
| ApplicationAvailability | `ApplicationAvailability` | 0 | 0 | 0 | 0 | none |
| LivenessState | `LivenessState` | 0 | 0 | 0 | 0 | none |
| ReadinessState | `ReadinessState` | 0 | 0 | 0 | 0 | none |
| SmartLifecycle / @PreDestroy / ContextClosedEvent | `SmartLifecycle¦@PreDestroy¦ContextClosedEvent` | 0 | 0 | 0 | 0 | none |
| ApplicationReadyEvent / ApplicationRunner / CommandLineRunner | `ApplicationReadyEvent¦ApplicationRunner¦CommandLineRunner` | 0 | 0 | 0 | 0 | none |
| @PostConstruct | `@PostConstruct` | 0 | 3 | 1 | 0 | source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java:24; source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java:24; source/src/main/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCache.java:26; source/src/test/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCacheTest.java:42 |
| WebFilter | `WebFilter` | 0 | 0 | 0 | 0 | none |
| spring-security / SecurityWebFilterChain | `spring-security¦security¦SecurityWebFilterChain` | 0 | 0 | 0 | 0 | none |
| .block( | `\.block\(` | 0 | 1 | 0 | 0 | source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:93 |
| livenessProbe | `livenessProbe` | 0 | 0 | 0 | 0 | none |
| readinessProbe | `readinessProbe` | 0 | 0 | 0 | 0 | none |
| startupProbe | `startupProbe` | 0 | 0 | 0 | 0 | none |
| /actuator | `/actuator` | 0 | 1 | 0 | 0 | source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java:83 |
| HEALTHCHECK | `HEALTHCHECK` | 0 | 0 | 0 | 0 | none |
| EXPOSE | `^\s*EXPOSE\b` | 0 | 0 | 0 | 1 | source/Dockerfile:23 |

## Grounding health controls for Step 2

These control headings were extracted as written. Line numbers are the body control heading lines, recomputed from the files. "primary" means the control's subject is health checks, probes, health indicators or groups, traffic eligibility or withdrawal, dependency health, graceful shutdown or readiness withdrawal, startup readiness, or health endpoint exposure and security. "adjacent" means the control is health-related in part (for example, tests of health transitions, blocking on health threads, warm-up, or config bootstrap at startup). No control is evaluated here. Activation and applicability belong to registry resolution and Step 2.

| Grounding file | Controls (front matter) | Control headings in body | Health primary extracted | Health adjacent extracted |
|---|---|---|---|---|
| grounding/master/springboot-aks-active-active-master.md | 86 | 86 | 13 | 5 |
| grounding/dependencies/springboot-azure-sql.md | 16 | 20 | 2 | 1 |
| grounding/dependencies/jvm-runtime-resiliency.md | 22 | 22 | 5 | 3 |
| grounding/dependencies/springboot-aks-istio.md | 18 | 18 | 6 | 3 |
| grounding/dependencies/springboot-appgateway-glb.md | 18 | 18 | 10 | 1 |
| grounding/dependencies/springboot-http-client.md | 12 | 12 | 1 | 1 |
| grounding/dependencies/springboot-apim.md | 18 | 18 | 1 | 0 |
| TOTAL | | | 38 | 14 |

Note on springboot-azure-sql.md: the front matter lists 16 controls (SQL-001 to SQL-016). The body also has SQL-017 to SQL-020 headings after the SQL-016 section; SQL-017's heading line is written as `# ### SQL-017: ...`. None of SQL-017 to SQL-020 is health-scoped, so none is extracted.

| Control ID | Title (as written) | Source file | Heading line | Set | One-line subject |
|---|---|---|---|---|---|
| APP-AA-007 | Critical regional dependency failure affects readiness | grounding/master/springboot-aks-active-active-master.md | 1417 | primary | readiness reflects a failed critical region-local dependency |
| APP-AA-008 | Liveness excludes external dependencies | grounding/master/springboot-aks-active-active-master.md | 1450 | primary | liveness group/state must not fail on external dependency failure |
| APP-AA-009 | Health checks are bounded and representative | grounding/master/springboot-aks-active-active-master.md | 1483 | primary | health checks cannot hang, overload a dependency, or bypass the serving path |
| APP-AA-013 | Startup tolerates temporary dependency unavailability | grounding/master/springboot-aks-active-active-master.md | 1618 | primary | startup behavior during temporary dependency outage (startup readiness) |
| APP-AA-017 | Graceful shutdown and traffic draining are implemented | grounding/master/springboot-aks-active-active-master.md | 1753 | primary | termination stops new work and preserves in-flight work |
| APP-DISC-002 | Critical discovery state participates in readiness | grounding/master/springboot-aks-active-active-master.md | 1852 | primary | discovery registration/lookup failure reflected in readiness |
| APP-HTTP-005 | Shared global dependency failure does not drain all regions | grounding/master/springboot-aks-active-active-master.md | 2598 | primary | globally shared dependency placed in regional readiness |
| APP-ACT-001 | Actuator exposure is minimized | grounding/master/springboot-aks-active-active-master.md | 2117 | primary | actuator web exposure scope |
| APP-ACT-002 | Sensitive Actuator endpoints are protected | grounding/master/springboot-aks-active-active-master.md | 2152 | primary | authentication/isolation of sensitive actuator endpoints |
| APP-ACT-003 | Health details avoid sensitive disclosure | grounding/master/springboot-aks-active-active-master.md | 2185 | primary | health detail visibility to untrusted callers |
| APP-HEALTH-001 | Health contributor identifiers are verified | grounding/master/springboot-aks-active-active-master.md | 3170 | primary | custom health group contributor IDs resolve |
| APP-HEALTH-002 | Health state updates after recovery | grounding/master/springboot-aks-active-active-master.md | 3203 | primary | cached health state restores after recovery |
| APP-PROC-001 | Required companion processes participate in health and lifecycle | grounding/master/springboot-aks-active-active-master.md | 4097 | primary | companion processes in readiness and shutdown |
| APP-AA-018 | Failure behavior is tested | grounding/master/springboot-aks-active-active-master.md | 1786 | adjacent | tests incl. health transition and shutdown behavior |
| APP-HTTP-001 | Blocking dependency and SDK calls are isolated | grounding/master/springboot-aks-active-active-master.md | 2460 | adjacent | blocking calls on event-loop, health, or shared threads |
| APP-CACHE-005 | Refresh and warm-up are protected during degradation | grounding/master/springboot-aks-active-active-master.md | 3104 | adjacent | cache warm-up/refresh against failing dependency |
| APP-CONF-011 | Spring Cloud Config bootstrap has bounded fail-fast behavior | grounding/master/springboot-aks-active-active-master.md | 2357 | adjacent | config bootstrap fail-fast/retry/timeouts at startup |
| APP-OBS-002 | Business throughput and stuck work are observable | grounding/master/springboot-aks-active-active-master.md | 3994 | adjacent | process health UP while business processing stops |
| SQL-006 | Database unavailability affects readiness but not liveness | grounding/dependencies/springboot-azure-sql.md | 469 | primary | database loss and readiness/liveness |
| SQL-015 | Database readiness checks are bounded and topology-aware | grounding/dependencies/springboot-azure-sql.md | 749 | primary | database health contributor bounded, not in liveness, readiness gating justified |
| SQL-010 | R2DBC pool remotely validates connections and recovers after failover | grounding/dependencies/springboot-azure-sql.md | 578 | adjacent | pool connection validation and recovery without restart |
| JVM-014 | Safepoints, JIT, and startup | grounding/dependencies/jvm-runtime-resiliency.md | 534 | primary | startup duration vs probes and readiness gating |
| JVM-015 | Graceful shutdown signal handling | grounding/dependencies/jvm-runtime-resiliency.md | 547 | primary | SIGTERM reaches JVM so framework shutdown runs |
| JVM-016 | Readiness withdrawal and request draining | grounding/dependencies/jvm-runtime-resiliency.md | 558 | primary | readiness withdrawn before shutdown; bounded draining |
| JVM-017 | Background work and messaging shutdown | grounding/dependencies/jvm-runtime-resiliency.md | 571 | primary | background work stops/acknowledges correctly at shutdown |
| JVM-018 | Shutdown hooks and lifecycle ownership | grounding/dependencies/jvm-runtime-resiliency.md | 582 | primary | framework vs JVM shutdown hook ownership |
| JVM-019 | Forced termination and recovery | grounding/dependencies/jvm-runtime-resiliency.md | 593 | adjacent | correctness when graceful period does not complete |
| JVM-021 | Resource limits and coordinated budgets | grounding/dependencies/jvm-runtime-resiliency.md | 619 | adjacent | shutdown phase budget vs termination grace |
| JVM-022 | Validation requirements for runtime changes | grounding/dependencies/jvm-runtime-resiliency.md | 634 | adjacent | startup/shutdown validation evidence for runtime changes |
| AKS-ISTIO-001 | Readiness and liveness responsibilities are separated | grounding/dependencies/springboot-aks-istio.md | 382 | primary | liveness vs readiness semantics |
| AKS-ISTIO-002 | Startup behavior is explicitly modeled | grounding/dependencies/springboot-aks-istio.md | 415 | primary | startup semantics vs fixed probe delays |
| AKS-ISTIO-003 | Health checks represent the actual serving path | grounding/dependencies/springboot-aks-istio.md | 448 | primary | health reflects serving path |
| AKS-ISTIO-004 | Required companion processes participate in health and lifecycle | grounding/dependencies/springboot-aks-istio.md | 481 | primary | companion process/proxy in readiness and termination |
| AKS-ISTIO-011 | Sidecar startup and shutdown dependencies are validated | grounding/dependencies/springboot-aks-istio.md | 709 | primary | proxy availability at startup/shutdown |
| AKS-ISTIO-012 | Graceful shutdown drains traffic and completes bounded in-flight work | grounding/dependencies/springboot-aks-istio.md | 741 | primary | termination drain and in-flight work |
| AKS-ISTIO-013 | Regional identity and routing outcomes are observable | grounding/dependencies/springboot-aks-istio.md | 773 | adjacent | health events carry region identity |
| AKS-ISTIO-014 | Business throughput and stuck-work conditions are observable | grounding/dependencies/springboot-aks-istio.md | 806 | adjacent | pod health UP while processing stopped |
| AKS-ISTIO-018 | Fault tests cover proxy, dependency, pod, and ownership transitions | grounding/dependencies/springboot-aks-istio.md | 934 | adjacent | tests incl. readiness transition and graceful termination |
| GLB-001 | Application exposes Spring Boot readiness and liveness endpoints | grounding/dependencies/springboot-appgateway-glb.md | 513 | primary | probe endpoints present |
| GLB-002 | Critical dependency failure propagates to readiness after bounded retries | grounding/dependencies/springboot-appgateway-glb.md | 553 | primary | dependency failure reflected in readiness |
| GLB-003 | Liveness excludes external dependency health | grounding/dependencies/springboot-appgateway-glb.md | 594 | primary | liveness excludes dependencies |
| GLB-004 | Health endpoint is fast, local, bounded, and representative | grounding/dependencies/springboot-appgateway-glb.md | 632 | primary | health endpoint bounded/representative |
| GLB-007 | Graceful shutdown removes readiness before terminating work | grounding/dependencies/springboot-appgateway-glb.md | 752 | primary | readiness withdrawal at shutdown |
| GLB-008 | Tests verify probe transitions, recovery, and regional traffic eligibility | grounding/dependencies/springboot-appgateway-glb.md | 792 | primary | probe transition tests |
| GLB-009 | Startup behavior is explicit and bounded | grounding/dependencies/springboot-appgateway-glb.md | 826 | primary | startup handling vs fixed probe delays |
| GLB-012 | Management endpoints are exposed safely behind regional ingress | grounding/dependencies/springboot-appgateway-glb.md | 961 | primary | probe/management endpoint exposure |
| GLB-017 | Probe endpoints are stable, predictable, and orchestration-compatible | grounding/dependencies/springboot-appgateway-glb.md | 1189 | primary | probe path stability and auth |
| GLB-018 | Readiness transitions and traffic eligibility are observable | grounding/dependencies/springboot-appgateway-glb.md | 1233 | primary | readiness transition observability |
| GLB-011 | Long-lived connections define drain and failover behavior | grounding/dependencies/springboot-appgateway-glb.md | 916 | adjacent | long-lived connection drain at termination |
| HTTP-009 | Shared dependencies are not blindly added to readiness | grounding/dependencies/springboot-http-client.md | 320 | primary | outbound HTTP dependency in readiness/liveness/health group |
| HTTP-002 | Blocking work is isolated | grounding/dependencies/springboot-http-client.md | 243 | adjacent | blocking work on event loop or health/probe thread |
| APIM-007 | Critical upstream loss affects readiness only when no degraded mode exists | grounding/dependencies/springboot-apim.md | 753 | primary | upstream API loss and readiness |

## Evidence gaps

* GAP-H-001: ocrr-common-core rc-1.1-20261012-12 is not available locally. Any auto-configuration, HealthIndicator, WebFilter, or lifecycle bean it contributes is unknown.
* GAP-H-002: Spring Boot 3.5.3 and spring-cloud-config-client 4.1.1 jars are not cached. Defaults were verified on 3.5.4 and 4.3.0/4.2.1. The resolved Spring Cloud versions under BOM 2025.0.1 were not verified.
* GAP-H-003: Kubernetes probe definitions (paths, ports, thresholds, startup probe, termination grace period) live in an external central Helm workflow/chart and are not in the repository. Whether KUBERNETES_SERVICE_HOST/PORT are present at runtime (auto-enabling probe groups) is a deployment fact.
* GAP-H-004: Runtime value of APP_CONTEXT_PATH and the effective server port (7878 vs SERVER_PORT/8080) are external configuration facts. The Config Server can also deliver management.* or server.* keys, and no local mirror of server-delivered configuration exists.
* GAP-H-005: Runtime creation of the Spring Cloud discovery health contributors (FD-H-027) and the exact property-source names produced by the legacy bootstrap context in 4.1.x (which drive FD-H-018) were not verified at runtime.

## Clarifying questions

1. Do the deployment Helm values define liveness/readiness/startup probes against /actuator/health/liveness and /actuator/health/readiness, or against the aggregate /actuator/health (which includes the r2dbc and Config components)?
2. Does the Config Server deliver any management.*, server.shutdown, spring.lifecycle.*, or spring.cloud.config.fail-fast keys for this application?
3. Can a copy of ocrr-common-core rc-1.1-20261012-12 (or its source) be supplied for inspection?

## Next research (not completed in this session)

* [ ] Inspect ocrr-common-core once it is available (AutoConfiguration.imports, HealthIndicator/WebFilter classes).
* [ ] Resolve the effective Spring Cloud versions with a dependency tree when a build environment is available.
* [ ] Obtain the external Helm chart probe settings for traceability (disabled domain; reference only).

## References

* Generator and probes: %TEMP%\s1h (scan.py, meta.py, jp.py, jp2.py, jp3.py, jp4.py, gctl.py, gen_h.py, fd_h.yml, body_h.md).
* Jars: %USERPROFILE%\.m2\repository\org\springframework\boot\{spring-boot, spring-boot-autoconfigure, spring-boot-actuator, spring-boot-actuator-autoconfigure}\3.5.4; org\springframework\cloud\spring-cloud-config-client\4.3.0 and 4.2.1; spring-cloud-commons\4.3.0; spring-cloud-context\4.3.0; spring-cloud-dependencies\2025.0.0.
