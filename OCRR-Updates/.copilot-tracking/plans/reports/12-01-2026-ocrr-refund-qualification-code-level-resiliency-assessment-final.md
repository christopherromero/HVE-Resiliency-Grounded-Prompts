# Code-Level Resiliency Assessment

**OCRR Refund Qualification**

**Assessment Date:** 2026-11-19

**Repo Scope:** ocrr-refund-qualification

**Current Deployment:** Active-standby with single-active traffic; West US primary (active), East US disaster recovery (standby)

**Target Deployment:** Active-standby with single-active traffic; West US 2 primary (active), West US (standby)

## Table of Contents

- [1. Assessment Overview](#1-assessment-overview)
- [2. Resiliency-Focused Recommendations](#2-resiliency-focused-recommendations)
- [3. Non-Resiliency-Focused Recommendations](#3-non-resiliency-focused-recommendations)
- [4. Repository and IaC Evidence Gap Analysis](#4-repository-and-iac-evidence-gap-analysis)
- [5. Full Finding Matrix](#5-full-finding-matrix)
- [6. Standards Alignment](#6-standards-alignment)

# 1. Assessment Overview

This Spring Boot WebFlux service is the refund qualification decision API for OCRR refund requests. It reads customer cohort, policy, and channel configuration from Azure SQL through a pooled R2DBC connection, caches policy and channel configuration in process with Caffeine, and returns an eligibility decision; it makes no outbound HTTP calls and no database writes. Its runtime configuration, including the database connection, is loaded at startup from a Spring Cloud Config Server.

This assessment evaluates whether the code and configuration are ready for the approved active-standby target, in which one region serves traffic and reaches Azure SQL through a failover-group listener, reconnecting after a database failover without a restart or redeploy. Health checks and probes received particular attention: of 38 health, probe, shutdown, and traffic-eligibility controls, 9 are not met, 1 is met, 18 need deployment or delivered-configuration evidence, and 10 do not apply; a further 14 belong to standards that do not apply to this service. The repository sets no health, probe, or shutdown settings, so framework defaults apply: liveness and readiness hold availability state only and do not depend on Azure SQL, and web server shutdown is graceful with a 30-second shutdown phase unless the Config Server delivers other values. The custom database health check, however, blocks a shared thread without a time limit, so probes that call the aggregate health endpoint time out instead of receiving a prompt DOWN during a database stall. The recommended fixes replace that check with Spring Boot's non-blocking R2DBC health indicator, declare the liveness and readiness groups explicitly, and leave the decision on whether readiness should follow the database to the architecture owners. Kubernetes probe definitions, termination grace periods, and the production configuration delivered by the Config Server were not available and were not verified. Where deployment configuration is not in the repository, such as the Config Server endpoint each region sets, finding priorities assume the worst case, and each such finding names the confirmation step in its Notes.

- **Stack and runtime:** Java 17 and Spring Boot 3.5.3 WebFlux with Spring Data R2DBC, the R2DBC SQL Server driver and connection pool, Caffeine caches, and Spring Cloud Config client bootstrap, built with Maven; containers on AKS.
- **Assessment basis:** Application code and application configuration assessed; container build, CI/CD pipelines, deployment configuration, front end, infrastructure as code, and deployed infrastructure not assessed; production values delivered by the Config Server were not available.
- **Coverage:** 1 master and 3 dependency standards, 146 control results (12 compliant, 35 non-compliant, 39 not assessed, 60 not applicable), 8 verified and 0 conditional findings; confirmed dependencies are Azure SQL, the Spring Cloud Config Server, Caffeine, Spring Boot Actuator, and the internal `ocrr-common-core` domain library.

## Shared Service Assessment Scope

| Shared service | Repository usage | Assessment scope | Scope owner | Rationale |
|---|---|---|---|---|
| Azure SQL | Used in production code and configuration for cohort, policy, and channel data | In scope | Application architecture | Authoritative state for refund qualification decisions; assessed against the active-standby target |
| AKS and Istio | Declared runtime platform; no platform or mesh configuration in the assessed areas | In scope | Application architecture | Assessed for controls the repository can demonstrate |
| Spring Cloud Config Server | Used at startup to load runtime configuration, including the database connection | Not declared | Not provided | No dedicated assessment standard; startup configuration behavior assessed under the application controls |
| Azure API Management | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Azure Application Gateway and global load balancer | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Azure Blob Storage | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Azure Cosmos DB | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Azure Database for PostgreSQL | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Azure Event Hubs | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Azure Functions | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Azure Key Vault | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Azure Managed Redis | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| Confluent Kafka | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| DSE Cassandra | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |
| MongoDB | Not used in the repository | In scope | Application architecture | Not evidenced in the repository; no service controls applied |

## Approved Azure Shared Services Reference Architectures

| Azure Shared Service | Architecture Title | Reference | Approval Status | Version |
|---|---|---|---|---|
| Azure Kubernetes Service (AKS) | Albertsons Architecture Design - AKS and Istio v1.0 | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Container%20Platform/Design/Albertsons%20Architecture%20Design_AKS%20and%20Istio_v1.0.docx?d=w97c0edfea59d466e80af843958d95c5c&csf=1&web=1&e=7UJSQS) | Approved (final) | v1.0 |
| Azure SQL Database | Azure SQL Database architecture design library | [Reference](https://rxsafeway.sharepoint.com/:f:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Database%20Platform/SQL%20DB?csf=1&web=1&e=xMauSY) | Approved (document library) | Not provided |

This table lists the reference architectures applicable to this assessment. A service absent from the table was not evidenced within the enabled assessment domains; its absence does not show that the service is absent from the deployed environment.

## Summary Findings Table

| Priority | Section | Confirmed count | Description |
|---|---|---|---|
| P0 | Resiliency | 1 | A Config Server bootstrap that falls back to a development host with no fail-fast or retry. |
| P1 | Resiliency | 4 | A blocking database health check without a time limit, default cohorts that hide database failures, partial hard-coded deadlines, and message-based retry classification. |
| P2 | Resiliency | 1 | No pool validation of half-open connections after a failover. |
| P2 | Non-Resiliency | 2 | Database failures reported as missing configuration or generic errors, and committed local database credentials. |
| **Total** |  | **8** |  |

## Illustrative-Code Notice

> **IMPORTANT:** Hard numbers used for retry counts, timeout settings, interval timings, thread-pool sizes, cache duration, health thresholds, and circuit-breaker settings are examples unless the authoritative plan identifies an approved value. These values must be externally configurable and coordinated with application, mesh, gateway, and load-balancer budgets. All code snippets are illustrative proposals, not applied or prescriptive patches.

[Back to Top](#table-of-contents)

# 2. Resiliency-Focused Recommendations

## P0 — Critical Resiliency Risks (1)

### Config Server / Startup Configuration

#### P0-001: Config Server bootstrap defaults to a dev westus host and has no fail-fast or retry configuration

**Priority: P0 - Critical Resiliency Risk**

**Resiliency Related:** Yes

**Issue:** The Config Server address defaults to a development West US host, and bootstrap has no fail-fast or retry.

**What does this solve:** A pod can no longer start against the development Config Server when the endpoint variable is missing. A short Config Server outage no longer ends a pod's start attempt because the client retries; a longer one stops startup with an error that names the cause instead of a later failure on the missing database URL. The application still cannot start without a reachable Config Server.

**Resiliency Impact:** The application cannot start without the Config Server, because the repository configures no database URL; today startup fails on the missing URL. Any pod that starts while the Config Server is unreachable, including standby pods scaled up for a failover, stays in a crash loop until it returns, and a region missing the endpoint variable silently loads the development West US configuration instead.

**Recommended Fix:** Take the address only from `CONFIG_SERVER_ENDPOINT`, enable fail-fast by default, and add Spring Retry and Spring AOP so the client retries a few times before startup fails.

**File:** `src/main/resources/bootstrap.yml`:1-7

```yaml
spring:
  application:
    name: ocrr-refund-qualification
  cloud:
    config:
      enabled: true
      uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}
```

**File:** `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:50-59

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

**File:** `pom.xml`:125-129

```xml
        <dependency>
            <groupId>org.springframework.cloud</groupId>
            <artifactId>spring-cloud-starter-config</artifactId>
            <version>4.1.1</version>
        </dependency>
```

**Fix:**

*Target `src/main/resources/bootstrap.yml`:1-7.*

```yaml
spring:
  application:
    name: ocrr-refund-qualification
  cloud:
    config:
      enabled: true
      # No built-in address: a deployment without CONFIG_SERVER_ENDPOINT fails at startup instead of
      # loading another environment's configuration.
      uri: ${CONFIG_SERVER_ENDPOINT}
      # Stop at startup with a clear error when the Config Server cannot be reached.
      fail-fast: ${CONFIG_SERVER_FAIL_FAST:true}
      # Bounded startup retry (needs spring-retry and spring-boot-starter-aop); the defaults are illustrative.
      retry:
        max-attempts: ${CONFIG_SERVER_RETRY_MAX_ATTEMPTS:6}
        initial-interval: ${CONFIG_SERVER_RETRY_INITIAL_INTERVAL:1000}
        multiplier: ${CONFIG_SERVER_RETRY_MULTIPLIER:1.1}
        max-interval: ${CONFIG_SERVER_RETRY_MAX_INTERVAL:2000}
  webflux:
    base-path: ${APP_CONTEXT_PATH:/}
server:
  port: ${SERVER_PORT:8080}
```

This takes effect without any Config Server change, because the application reads these settings before it contacts the Config Server. The retry defaults are examples (about 6 seconds of waiting across 6 attempts); each environment can override them.

*Target `pom.xml`:125-134.*

```xml
<!-- Added to <dependencies>; versions come from the spring-boot-starter-parent dependency management. -->
        <dependency>
            <groupId>org.springframework.retry</groupId>
            <artifactId>spring-retry</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-aop</artifactId>
        </dependency>
```

With these two dependencies and fail-fast on, the Config Server client retries with the settings above before startup fails, so a short Config Server outage no longer ends a pod's start attempt.

**Notes:** Every region and environment, including both production regions and local runs, must set `CONFIG_SERVER_ENDPOINT` before rollout, or pods stop at startup. Keep fail-fast on outside local development; without it a pod with no reachable Config Server still fails, but later and on the missing database URL. Keep the total retry time, plus the client's 10-second connect timeout for each attempt, inside the startup probe budget; six attempts against an unreachable host can take about a minute. Fail-fast does not let a pod start without the Config Server: startup in both regions, including standby pods scaled up for a failover, depends on the Config Server that `CONFIG_SERVER_ENDPOINT` names. The priority assumes the worst case for that endpoint value, which is set outside the repository; confirm that every region's deployment sets it to a Config Server reachable from that region and that this Config Server stays available during a regional failover. Undo by restoring the default address and removing the fail-fast and retry settings and the two dependencies.

**MSFT Reference:** [Transient fault handling best practices](https://learn.microsoft.com/azure/architecture/best-practices/transient-faults)

## P1 — High Priority Resiliency (4)

### Health Probes / GLB Readiness

#### P1-001: Custom Azure SQL health indicator blocks without a deadline on the shared scheduler

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** The custom `r2dbcHealthIndicator` runs `SELECT 1` and calls `block()` without a timeout on a shared scheduler thread, replacing Spring Boot's own R2DBC health check.

**What does this solve:** Health calls stop holding a shared thread during a database stall; once the platform probes target the liveness group, a database outage can no longer restart pods.

**Resiliency Impact:** When Azure SQL stalls, each health call holds a scheduler thread and a pool connection without limit, so probes on the aggregate health endpoint time out instead of receiving a prompt DOWN; when Azure SQL is unreachable, the check reports DOWN within the pool's acquire and create limits, which also fails a liveness probe that calls the aggregate endpoint.

**Recommended Fix:** Remove the custom blocking `r2dbcHealthIndicator` bean so Spring Boot's own non-blocking R2DBC health indicator takes over under the same `r2dbc` id, declare liveness (`livenessState`) and readiness (`readinessState`) groups explicitly, and point the Kubernetes probes at `/actuator/health/liveness` and `/actuator/health/readiness`; adding the database check to readiness waits for the architecture owners' agreement.

**File:** `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:83-99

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

**File:** `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:41-48

```java
    @Value("${maxAcquireTimeSeconds:5}")
    private int maxAcquireTimeSeconds;

    @Value("${maxCreateConnectionTimeSeconds:10}")
    private int maxCreateConnectionTimeSeconds;

    @Value("${maxLifeTimeMinutes:30}")
    private int maxLifeTimeMinutes;
```

**Fix:**

*Target `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:83-99.*

```java
    // Removed: the custom r2dbcHealthIndicator bean (lines 83-99). Spring Boot's auto-configured,
    // non-blocking R2DBC health indicator now reports the "r2dbc" health component.
```

Spring Boot then provides its own non-blocking R2DBC health check under the same `r2dbc` name, so anything that reads it keeps working. Remove the imports and the `R2DBC`, `QUERY_OK` and `QUERY_FAILED` constants that become unused. The built-in check has no time limit of its own: an unreachable database reports DOWN within the pool's acquire and create limits, and a stalled query waits until the caller times out.

*Target `src/main/resources/application.yml`:1-27.*

```yaml
# Added at the root of application.yml; existing keys stay unchanged.
management:
  endpoint:
    health:
      probes:
        # Creates the livenessState and readinessState indicators on every platform, not only on Kubernetes.
        enabled: true
      group:
        # Liveness never depends on the database: a database outage must not restart pods.
        liveness:
          include: livenessState
        # Same members as the framework probe group; adding the database check needs an architecture decision.
        readiness:
          include: readinessState
```

Liveness then reports only whether the application is running, so a database outage can no longer restart pods. If the Config Server delivers its own values for these keys, they override this file; check them before release.

*Target `src/main/resources/application.yml`:1-27.*

```yaml
# Replaces the readiness group members declared above.
management:
  endpoint:
    health:
      group:
        readiness:
          include: readinessState,r2dbc
```

Optional: readiness then follows the database, so a pod stops receiving traffic while Azure SQL is unreachable and gets it back on recovery, without a restart. Apply this part only after the architecture owners agree, and only when three conditions hold: database failures are confined to the region whose pods would be withdrawn (the failover-group listener is shared, so a database-wide outage would withdraw the only active region), an outage policy for the whole database is agreed, and the readiness probe timeout is short enough to withdraw a pod promptly when the check stalls.

**Notes:** If the delivered configuration turns off the default health indicators (`management.health.defaults.enabled: false`), also set `management.health.r2dbc.enabled: true`, or the database check disappears from health. Health settings delivered by the Config Server override the repository group settings, so compare them before release. In every region's deployment values, the Kubernetes liveness probe must call `/actuator/health/liveness` and the readiness probe `/actuator/health/readiness` (under the effective port and `APP_CONTEXT_PATH` base path), never the aggregate `/actuator/health`: the aggregate endpoint includes the database check, so a database stall or outage would fail liveness and restart every pod of the active region. The probe definitions are outside the repository; confirm these paths per region before release. Undo by restoring the previous `r2dbcHealthIndicator` bean and removing the group settings.

**MSFT Reference:** [Health Endpoint Monitoring pattern](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring)

### Failure Handling / Fallback Visibility

#### P1-002: Cohort lookup turns any database failure into a successful default cohort used for eligibility decisions

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Any cohort lookup failure returns the default Low cohort as success; it feeds the eligibility decision and is built by the same method as the response for a customer without a stored cohort, so a database failure cannot be told apart from a missing customer profile.

**What does this solve:** Operators can alert on and trend default cohorts caused by database failures, separate them from customers without a stored cohort, and confirm that they stop once the database recovers; responses stay unchanged.

**Resiliency Impact:** During an Azure SQL outage or failover, the eligibility API keeps answering success from default data for as long as the outage lasts, and nobody can measure how many decisions were degraded or when it ended.

**Recommended Fix:** Keep today's behavior of returning the default cohort, and count every default with the `ocrr.cohort.default.responses` counter tagged `reason=lookup_error` or `reason=not_found`; the existing error log already records each lookup failure.

**File:** `src/main/java/com/safeway/ocrr/service/CustomerCohortService.java`:45-67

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

**File:** `src/main/java/com/safeway/ocrr/service/CustomerCohortService.java`:102-117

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

**File:** `src/main/java/com/safeway/ocrr/service/RefundQualificationService.java`:52-78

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

**Fix:**

*Target `src/main/java/com/safeway/ocrr/service/CustomerCohortService.java`:45-67.*

```java
import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;

    static final String DEFAULT_COHORT_METRIC = "ocrr.cohort.default.responses";

    @Autowired
    private MeterRegistry meterRegistry;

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
                        .doOnNext(resp -> {
                            log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source);
                            countDefaultCohort("not_found", "none");
                        }))
                .onErrorResume(throwable -> {
                    log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());
                    // The default cohort is still returned on purpose; the counter makes the fallback visible.
                    countDefaultCohort("lookup_error", throwable.getClass().getSimpleName());
                    return Mono.just(defaultCohortResponse(requestId, uuid, source));
                })
                .doFinally(signalType -> {
                    long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();
                    log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);
                });
    }

    private void countDefaultCohort(String reason, String errorType) {
        Counter.builder(DEFAULT_COHORT_METRIC)
                .description("Cohort responses built from the default cohort instead of a stored customer profile")
                .tag("reason", reason)
                .tag("error", errorType)
                .register(meterRegistry)
                .increment();
    }
```

Responses do not change; the default cohort is still returned on both paths.

**Notes:** The responses during a database failure stay success-shaped, so record that behavior as an accepted risk with an owner and a review date. The error-type tag uses exception class names, which keeps metric cardinality bounded by the types this path can raise. Undo by removing the counter calls; responses are identical either way.

**MSFT Reference:** [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy)

### Resilience Patterns / Connection Management

#### P1-003: Database operation deadlines are partial, hard-coded and inconsistent with the retry schedule

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Only the eligibility path has a deadline, a hard-coded 5 seconds shorter than its own retry backoff; other read endpoints and cache warm-ups have none.

**What does this solve:** Every read endpoint can be bounded per environment, retries always fit inside the configured deadline, and deadlines can be aligned with caller and gateway budgets without a code release.

**Resiliency Impact:** When Azure SQL is slow or a connection stalls, cohort, channel, and policy requests have no upper bound and hold connections from the bounded connection pool, and the declared retries cannot all run inside the eligibility deadline.

**Recommended Fix:** Bind `ocrr.database.*` deadline and retry settings in a validated `DatabaseResilienceProperties` (illustrative defaults in application.yml), reject at startup a deadline not longer than the retry backoff, and apply the operation deadline inside the channel and policy reads and the channel warm-up, which covers their endpoints and both warm-ups; the cohort endpoint deadline waits for the application owner.

**File:** `src/main/java/com/safeway/ocrr/service/RefundQualificationService.java`:52-78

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

**File:** `src/main/java/com/safeway/ocrr/constants/QualificationConstants.java`:3-6

```java
public class QualificationConstants {
    public static final int TIMEOUT_SECONDS = 5;
    public static final int MAX_RETRY_ATTEMPTS = 3;
    public static final int RETRY_BACKOFF_SECONDS = 2;
```

**File:** `src/main/java/com/safeway/ocrr/service/CustomerCohortService.java`:45-67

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

**File:** `src/main/java/com/safeway/ocrr/service/ChannelConfigService.java`:30-47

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

**File:** `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:50-81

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

**Fix:**

*Target `src/main/java/com/safeway/ocrr/properties/DatabaseResilienceProperties.java` (new file).*

```java
package com.safeway.ocrr.properties;

import com.safeway.ocrr.utils.QualificationUtils;
import jakarta.validation.constraints.AssertTrue;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.PositiveOrZero;
import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;
import org.springframework.validation.annotation.Validated;
import reactor.util.retry.Retry;

import java.time.Duration;

/** Deadlines and retry schedule of the Azure SQL reads; the values come from application.yml. */
@Configuration
@ConfigurationProperties(prefix = "ocrr.database")
@Validated
@Data
public class DatabaseResilienceProperties {

    /** Overall deadline of the eligibility decision (cohort, channel and policy reads together, retries included). */
    @NotNull
    private Duration eligibilityTimeout;

    /** Deadline of one channel or policy read, retries included, and of the channel cache warm-up. */
    @NotNull
    private Duration operationTimeout;

    /** Retries after the first attempt for transient failures. */
    @NotNull
    @PositiveOrZero
    private Integer retryMaxAttempts;

    /** First backoff; every later retry doubles it (before jitter). */
    @NotNull
    private Duration retryBackoff;

    public Retry retry() {
        return QualificationUtils.getRetry(retryMaxAttempts, retryBackoff);
    }

    /** Both deadlines must be longer than the nominal backoff total, backoff x (2^attempts - 1), before jitter. */
    @AssertTrue(message = "ocrr.database deadlines must be longer than the nominal retry backoff")
    public boolean isRetryInsideDeadlines() {
        if (eligibilityTimeout == null || operationTimeout == null || retryMaxAttempts == null || retryBackoff == null) {
            return true; // reported by @NotNull
        }
        Duration backoffTotal = retryBackoff.multipliedBy((1L << retryMaxAttempts) - 1);
        return eligibilityTimeout.compareTo(backoffTotal) > 0 && operationTimeout.compareTo(backoffTotal) > 0;
    }
}
```

Startup fails if a value is missing or a deadline is too short for the retry schedule, so a deadline shorter than its retries (today 5 s against 14 s of backoff) can no longer be configured.

*Target `src/main/java/com/safeway/ocrr/utils/QualificationUtils.java`:68-74.*

```java
    public static Retry getDefaultRetry() {
        return getRetry(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS));
    }

    public static Retry getRetry(int maxAttempts, Duration backoff) {
        return Retry.backoff(maxAttempts, backoff)
                .doBeforeRetry(retrySignal ->
                        log.warn("Retrying DB operation, attempt {} due to error: {}", retrySignal.totalRetries() + 1, retrySignal.failure().toString())
                )
                .filter(QualificationUtils::isTransientError);
    }
```

Existing callers of `getDefaultRetry()` keep today's schedule.

*Target `src/main/java/com/safeway/ocrr/service/ChannelConfigService.java`:30-51.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired
    private DatabaseResilienceProperties databaseResilience;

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
                .retryWhen(databaseResilience.retry())
                .timeout(databaseResilience.getOperationTimeout())
                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
    }

    public Flux<ChannelConfig> getAllActiveChannelConfiguration() {
        return channelConfigRepository.findByIsActiveTrueOrderByRuleOrderAsc().map(QualificationUtils::toChannelConfig)
                .collectList()
                .timeout(databaseResilience.getOperationTimeout())
                .flatMapMany(Flux::fromIterable);
    }
```

The deadline covers the whole read, retries included. The channel endpoint, the eligibility decision and the channel cache warm-up all use these methods, so they need no change of their own.

*Target `src/main/java/com/safeway/ocrr/service/PolicyConfigService.java`:32-49.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired
    private DatabaseResilienceProperties databaseResilience;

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
                .retryWhen(databaseResilience.retry())
                .timeout(databaseResilience.getOperationTimeout())
                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));
    }
```

The policy endpoint, the eligibility decision and the policy cache warm-up all use this method, so they need no change of their own.

*Target `src/main/java/com/safeway/ocrr/service/RefundQualificationService.java`:52-78.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired
    private DatabaseResilienceProperties databaseResilience;

                .map(tuple -> buildQualificationResponse(request, tuple))
                .timeout(databaseResilience.getEligibilityTimeout())
```

The eligibility deadline now comes from configuration; error handling is unchanged.

*Target `src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java`:12-23.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired
    DatabaseResilienceProperties databaseResilience;

    @GetMapping("/cohort/{uuid}")
    public Mono<CustomerCohortResponse> getCustomerCohort(@RequestHeader String requestId,
                                                          @RequestHeader String source,
                                                          @PathVariable("uuid") String uuid) {
        return customerCohortService.getCustomerCohort(requestId, source, uuid)
                .timeout(databaseResilience.getOperationTimeout());
    }
```

Optional: a stalled lookup on `GET /cohort/{uuid}` then ends with an error instead of waiting; the eligibility decision is not affected. Whether it should end in an error or return the counted default cohort is the application owner's decision; apply it only after they agree.

*Target `src/main/resources/application.yml`:1-27.*

```yaml
# Added at the root of application.yml; the defaults are illustrative and each environment can override them.
ocrr:
  database:
    eligibility-timeout: ${OCRR_DATABASE_ELIGIBILITY_TIMEOUT:5s}
    operation-timeout: ${OCRR_DATABASE_OPERATION_TIMEOUT:5s}
    retry-max-attempts: ${OCRR_DATABASE_RETRY_MAX_ATTEMPTS:2}
    retry-backoff: ${OCRR_DATABASE_RETRY_BACKOFF:500ms}
```

The defaults are examples that fit together: 2 retries starting at 500 ms add 1.5 s of backoff, inside the 5-second deadlines. Each environment can override them.

**Notes:** Keep the eligibility deadline at or above the 5-second pool acquisition bound, otherwise cohort lookups that return the default cohort today turn into deadline errors. The startup check uses the nominal backoff before jitter of up to 50 percent, so leave headroom when choosing values against caller and gateway timeouts. Undo by restoring the constants in the three services and removing the properties class and the `ocrr.database.*` block.

**MSFT Reference:** [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry)

---

#### P1-004: Transient SQL failures are classified by message text and ignore R2DBC transient and timeout types

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Retry classification checks only `SocketException` and four message substrings, so pool acquisition timeouts and R2DBC transient errors fail on the first attempt.

**What does this solve:** Reads that fail during the failover window, including pool acquisition timeouts, are retried within the existing bounded schedule, while grammar, permission, and authentication failures still fail at once.

**Resiliency Impact:** During a failover-group failover, only failures whose text happens to match are retried; the rest fail the request immediately, so the bounded retry does not cover the failover window and the active region's outage lasts longer.

**Recommended Fix:** Make `isTransientError` walk the cause chain: any grammar, permission, or authentication failure stays non-retryable; otherwise R2DBC transient types, Spring `TransientDataAccessException`, `SocketException`, or the existing network messages anywhere in the chain are retried.

**File:** `src/main/java/com/safeway/ocrr/utils/QualificationUtils.java`:42-74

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

**File:** `src/main/java/com/safeway/ocrr/service/ChannelConfigService.java`:30-47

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

**File:** `src/main/java/com/safeway/ocrr/service/PolicyConfigService.java`:32-49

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

**Fix:**

*Target `src/main/java/com/safeway/ocrr/utils/QualificationUtils.java`:42-66.*

```java
import io.r2dbc.spi.R2dbcBadGrammarException;
import io.r2dbc.spi.R2dbcPermissionDeniedException;
import io.r2dbc.spi.R2dbcTransientException;
import org.springframework.dao.PermissionDeniedDataAccessException;
import org.springframework.dao.TransientDataAccessException;
import org.apache.commons.lang3.exception.ExceptionUtils;

import java.util.List;

    /**
     * Determines if an error is transient and worth retrying. The whole cause chain is inspected because Spring
     * wraps connection-acquisition failures (for example a pool acquire timeout during a failover) in a
     * non-transient DataAccessResourceFailureException.
     * Returns false when any exception in the chain is a grammar, permission or authentication failure.
     * Returns true for R2DBC and Spring transient types (including R2DBC timeouts) and network errors.
     */
    public static boolean isTransientError(Throwable throwable) {
        List<Throwable> chain = ExceptionUtils.getThrowableList(throwable);
        for (Throwable current : chain) {
            if (isNonRetryable(current)) {
                return false;
            }
        }
        for (Throwable current : chain) {
            if (current instanceof R2dbcTransientException
                    || current instanceof TransientDataAccessException
                    || current instanceof java.net.SocketException
                    || hasNetworkMessage(current)) {
                return true;
            }
        }
        return false;
    }

    private static boolean isNonRetryable(Throwable throwable) {
        if (throwable instanceof BadSqlGrammarException
                || throwable instanceof R2dbcBadGrammarException
                || throwable instanceof R2dbcPermissionDeniedException
                || throwable instanceof PermissionDeniedDataAccessException) {
            return true;
        }
        String message = lowerCaseMessage(throwable);
        return message.contains("login failed")
                || message.contains("authentication failed")
                || message.contains("password")
                || message.contains("invalid credentials");
    }

    private static boolean hasNetworkMessage(Throwable throwable) {
        String message = lowerCaseMessage(throwable);
        return message.contains("connection reset")
                || message.contains("connection unexpectedly closed")
                || message.contains("connection has been closed by peer")
                || message.contains("connection closed");
    }

    private static String lowerCaseMessage(Throwable throwable) {
        return Optional.ofNullable(throwable.getMessage()).orElse(EMPTY).toLowerCase();
    }

```

Errors that are retried today are still retried, and grammar and authentication errors still fail at once; pool timeouts and R2DBC transient errors are now retried too. A request deadline (`TimeoutException`) is deliberately not retried.

**Notes:** A plain `TimeoutException` stays non-retryable because it is the request deadline itself; retrying it would continue after the caller has given up. The exception types the driver raises for each failover error have not been observed against a real failover, so confirm them against the errors logged during a real failover before relying on the classification. Undo by restoring the previous `isTransientError` method.

**MSFT Reference:** [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry)

## P2 — Improvement / Best Practice (1)

### Resilience Patterns / Connection Management

#### P2-001: R2DBC pool keeps stale connections eligible after failover because it performs no remote validation

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** The R2DBC pool sets no validation query, so after a failover a pooled connection whose socket the pod has not yet seen close (half-open) passes local validation and fails on first use; connections the database closes actively are already discarded by local validation.

**What does this solve:** After the listener moves to the new primary, requests receive validated connections instead of failing one by one on stale ones, and recovery needs neither a restart nor a series of failed requests.

**Resiliency Impact:** After a failover-group failover, each half-open pooled connection can be handed out once and fail a request before the pool discards it, so each pod can fail up to about one request per pooled connection right after the listener has moved.

**Recommended Fix:** Apply `ocrr.database.pool.validation-query` (default `SELECT 1`) with remote validation and `ocrr.database.pool.max-validation-time` (illustrative default 2 seconds); the existing pool settings stay unchanged; a blank query keeps today's local validation.

**File:** `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:71-80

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

**File:** `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:41-48

```java
    @Value("${maxAcquireTimeSeconds:5}")
    private int maxAcquireTimeSeconds;

    @Value("${maxCreateConnectionTimeSeconds:10}")
    private int maxCreateConnectionTimeSeconds;

    @Value("${maxLifeTimeMinutes:30}")
    private int maxLifeTimeMinutes;
```

**Fix:**

*Target `src/main/java/com/safeway/ocrr/properties/DatabasePoolProperties.java` (new file).*

```java
package com.safeway.ocrr.properties;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;

import java.time.Duration;

/** Validation of pooled Azure SQL connections before they are handed out. */
@Configuration
@ConfigurationProperties(prefix = "ocrr.database.pool")
@Data
public class DatabasePoolProperties {

    /** Query run on a pooled connection before use; blank keeps local-only validation. */
    private String validationQuery;

    /** Upper bound for that validation; unset keeps the r2dbc-pool default. */
    private Duration maxValidationTime;
}
```

*Target `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:71-80.*

```java
import com.safeway.ocrr.properties.DatabasePoolProperties;
import org.springframework.util.StringUtils;

    @Autowired
    private DatabasePoolProperties poolProperties;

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

        ConnectionPoolConfiguration.Builder builder = ConnectionPoolConfiguration.builder(connectionFactory)
                .initialSize(poolInitialSize)
                .maxSize(poolMaxSize)
                .maxIdleTime(Duration.ofMinutes(maxIdleTime))
                .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.
                .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))
                .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))
                .acquireRetry(2);
        // A connection that fails the query is discarded and the pool tries another one, so connections broken
        // by a database failover are replaced before a request uses them.
        if (StringUtils.hasText(poolProperties.getValidationQuery())) {
            builder.validationQuery(poolProperties.getValidationQuery());
        }
        if (poolProperties.getMaxValidationTime() != null) {
            builder.maxValidationTime(poolProperties.getMaxValidationTime());
        }
        return new ConnectionPool(builder.build());
    }
```

Connections are now checked before use, and broken ones are replaced; the other pool settings are unchanged.

*Target `src/main/resources/application.yml`:1-27.*

```yaml
# Added under the ocrr.database block of application.yml.
ocrr:
  database:
    pool:
      # Same query as the health check; a blank value keeps today's local-only validation.
      validation-query: ${OCRR_DATABASE_POOL_VALIDATION_QUERY:SELECT 1}
      # Illustrative default; keep it below the request deadline. Blank keeps the r2dbc-pool default (no limit).
      max-validation-time: ${OCRR_DATABASE_POOL_MAX_VALIDATION_TIME:2s}
```

The validation query is the one the health check already uses. The 2-second limit is an example; each environment can override it.

**Notes:** Each acquisition now adds one short `SELECT 1` round trip, bounded by the validation time limit. Because one acquisition retries only twice, a single request can still fail right after a failover while later acquisitions finish the cleanup. The recovery only helps when the production connection string uses the failover-group read-write listener; confirm the delivered host against the failover group's listener name. Undo by blanking the validation query.

**MSFT Reference:** [Handle transient faults (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/handle-transient-faults)

[Back to Top](#table-of-contents)

# 3. Non-Resiliency-Focused Recommendations

## P2 — Improvement / Best Practice (Non-Resiliency) (2)

### Failure Handling / Error Responses

#### P2-002: Database outages and timeouts are reported as missing configuration or unmapped server errors

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Deadline expiry and the service's own input checks return 500, channel and policy read failures return 500 as missing configuration, and the policy path discards the database cause; malformed requests and missing headers already get 400 from WebFlux, and cohort read failures return the default cohort instead.

**What does this solve:** Operators see the real database failure behind missing-configuration errors now, and once the API owner agrees, callers can retry dependency failures and stop retrying invalid requests.

**Impact:** Callers cannot tell a transient database failure from bad input or missing data, so they cannot apply retry or back-off rules, and operators chase 'not found in db' messages instead of the database error.

**Recommended Fix:** Keep the database failure as the cause on the policy path and log the root-cause type, SQL state, and error code in both configuration handlers; once the API owner agrees, answer 503 for deadline expiry and database unavailability and 400 for the service's own request checks through a dedicated `InvalidRequestException`.

**File:** `src/main/java/com/safeway/ocrr/service/PolicyConfigService.java`:32-49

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

**File:** `src/main/java/com/safeway/ocrr/service/ChannelConfigService.java`:30-47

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

**File:** `src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java`:46-68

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

**File:** `src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java`:70-92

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

**File:** `src/main/java/com/safeway/ocrr/utils/QualificationUtils.java`:83-109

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

**Fix:**

*Target `src/main/java/com/safeway/ocrr/service/PolicyConfigService.java`:32-49.*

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
                .retryWhen(databaseResilience.retry())
                .timeout(databaseResilience.getOperationTimeout())
                // Only this mapping is new: the database failure stays attached as the cause, while the exception type,
                // its message and therefore the HTTP response are the same as before.
                .onErrorMap(throwable -> throwable instanceof NoPolicyConfigException
                        ? throwable
                        : new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND, throwable));
    }
```

Callers see the same error type and message as today; the logs now show the underlying database error.

*Target `src/main/java/com/safeway/ocrr/exception/InvalidRequestException.java` (new file).*

```java
package com.safeway.ocrr.exception;

/** A request the service rejects before reading any data. */
public class InvalidRequestException extends IllegalArgumentException {

    public InvalidRequestException(String message) {
        super(message);
    }
}
```

Code that already catches `IllegalArgumentException` keeps working.

*Target `src/main/java/com/safeway/ocrr/service/CustomerCohortService.java`:48 and `src/main/java/com/safeway/ocrr/service/RefundQualificationService.java`:55, 59.*

```java
            return Mono.error(new InvalidRequestException("Invalid cohort request parameters"));

            return Mono.error(new InvalidRequestException("RefundQualificationRequest cannot be null"));

            return Mono.error(new InvalidRequestException("Invalid payload - items cannot be empty for refund category"));
```

Messages stay the same; only these three checks move to 400, and every other `IllegalArgumentException` keeps today's 500.

*Target `src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java`:46-92.*

```java
import io.r2dbc.spi.R2dbcBadGrammarException;
import io.r2dbc.spi.R2dbcException;
import io.r2dbc.spi.R2dbcNonTransientResourceException;
import io.r2dbc.spi.R2dbcPermissionDeniedException;
import io.r2dbc.spi.R2dbcTransientException;
import org.springframework.core.NestedExceptionUtils;
import org.springframework.dao.DataAccessResourceFailureException;
import org.springframework.dao.PermissionDeniedDataAccessException;
import org.springframework.dao.TransientDataAccessException;
import org.springframework.r2dbc.BadSqlGrammarException;
import reactor.core.publisher.Mono;

import java.util.concurrent.TimeoutException;

    static final String DEPENDENCY_FAILURE = "Database unavailable or did not respond in time";

    @ExceptionHandler(TimeoutException.class)
    public ResponseEntity<Map<String, Object>> handleTimeout(TimeoutException ex, ServerHttpRequest request) {
        return dependencyFailure(ex, request);
    }

    @ExceptionHandler({TransientDataAccessException.class, DataAccessResourceFailureException.class, R2dbcTransientException.class,
            R2dbcNonTransientResourceException.class})
    public Mono<ResponseEntity<Map<String, Object>>> handleDatabaseFailure(Exception ex, ServerHttpRequest request) {
        if (isDependencyFailure(ex)) {
            return Mono.just(dependencyFailure(ex, request));
        }
        // A rejected login or another defect behind these types keeps today's default 500 response.
        return Mono.error(ex);
    }

    @ExceptionHandler(InvalidRequestException.class)
    public ResponseEntity<Map<String, Object>> handleInvalidRequest(InvalidRequestException ex, ServerHttpRequest request) {
        log.warn("GlobalExceptionHandler: invalid request for path: {}, message: {}", request.getPath().value(), ex.getMessage());
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", OffsetDateTime.now().toString());
        body.put("path", request.getPath().value());
        body.put("status", HttpStatus.BAD_REQUEST.value());
        body.put("error", ex.getMessage());
        return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(body);
    }

    @ExceptionHandler(NoChannelConfigException.class)
    public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {
        if (isDependencyFailure(ex.getCause())) {
            return dependencyFailure(ex, request);
        }
        log.error("GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}, cause: {}",
                request.getPath().value(), ex.getMessage(), describeCause(ex));
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", OffsetDateTime.now().toString());
        body.put("path", request.getPath().value());
        body.put("status", 500);
        body.put("error", "No channel config found in db");
        body.put("details", ex.getMessage());
        return ResponseEntity.status(500).body(body);
    }

    @ExceptionHandler(NoPolicyConfigException.class)
    public ResponseEntity<Map<String, Object>> handleNoPolicyConfig(NoPolicyConfigException ex, ServerHttpRequest request) {
        if (isDependencyFailure(ex.getCause())) {
            return dependencyFailure(ex, request);
        }
        log.error("GlobalExceptionHandler: Handling NoPolicyConfigException for path: {}, message: {}, cause: {}",
                request.getPath().value(), ex.getMessage(), describeCause(ex));
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", OffsetDateTime.now().toString());
        body.put("path", request.getPath().value());
        body.put("status", 500);
        body.put("error", "No policy config found in db");
        body.put("details", ex.getMessage());
        return ResponseEntity.status(500).body(body);
    }

    private ResponseEntity<Map<String, Object>> dependencyFailure(Throwable ex, ServerHttpRequest request) {
        log.error("GlobalExceptionHandler: database dependency failure for path: {}, cause: {}", request.getPath().value(), describeCause(ex));
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", OffsetDateTime.now().toString());
        body.put("path", request.getPath().value());
        body.put("status", HttpStatus.SERVICE_UNAVAILABLE.value());
        body.put("error", DEPENDENCY_FAILURE);
        return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).body(body);
    }

    /** Unavailable or slow database (not a defect in the query or the permissions), anywhere in the cause chain. */
    static boolean isDependencyFailure(Throwable cause) {
        boolean dependency = false;
        for (Throwable current = cause; current != null; current = current.getCause() == current ? null : current.getCause()) {
            if (current instanceof BadSqlGrammarException || current instanceof R2dbcBadGrammarException
                    || current instanceof R2dbcPermissionDeniedException || current instanceof PermissionDeniedDataAccessException) {
                return false;
            }
            if (current instanceof TimeoutException || current instanceof TransientDataAccessException || current instanceof R2dbcTransientException
                    || current instanceof DataAccessResourceFailureException || current instanceof R2dbcNonTransientResourceException) {
                dependency = true;
            }
        }
        return dependency;
    }

    /** Names the root cause without its message, so no query text or data value reaches the log. */
    static String describeCause(Throwable ex) {
        Throwable root = NestedExceptionUtils.getMostSpecificCause(ex);
        if (root == ex) {
            return "none";
        }
        if (root instanceof R2dbcException r2dbc) {
            return root.getClass().getSimpleName() + " sqlState=" + r2dbc.getSqlState() + " errorCode=" + r2dbc.getErrorCode();
        }
        return root.getClass().getSimpleName();
    }
```

Callers then get 503 when the database is unavailable or too slow, so they know a retry may succeed, and 400 for the service's own request checks. Query, permission and login errors, and genuinely missing configuration, keep today's 500. A 503 body contains no exception text, and the logs record the cause type, SQL state and error code but never the message. The status codes change what callers see, so apply them only after the API owner agrees.

**Notes:** The status change alters the meaning of HTTP codes for every caller of the four endpoints, so announce it to callers before release. Only the cause type, SQL state, and error code are logged, never the exception message, so no new data reaches the logs. Undo by removing the new handlers, which restores today's 500 responses.

**MSFT Reference:** [API design best practices](https://learn.microsoft.com/azure/architecture/best-practices/api-design)

### Security / Configuration Hygiene

#### P2-003: Database credentials are committed in the local-profile configuration file

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** The local-profile configuration commits literal database username and password values, and the file ships inside the application jar.

**What does this solve:** The repository and the jar no longer carry usable database credentials.

**Impact:** Anyone with repository or artifact access can read working credentials for the development database server.

**Recommended Fix:** Read the local-profile credentials from `OCRR_LOCAL_DB_USERNAME` and `OCRR_LOCAL_DB_PASSWORD` with no default, and rotate the exposed credentials.

**File:** `src/main/resources/application-local.yml`:5-8

```yaml
db:
 url: 'r2dbc:sqlserver://ocrr-omni-dev-westus-sqlsrv-01.database.windows.net:1433/ocrr-omni-dev-westus-sqldb-01?encrypt=true&trustServerCertificate=true&hostNameInCertificate=*.database.windows.net'
 username: <redacted>
 password: <redacted>
```

**Fix:**

*Target `src/main/resources/application-local.yml`:5-8.*

```yaml
# Only the two credential lines change; the db.url line stays as it is.
db:
 username: ${OCRR_LOCAL_DB_USERNAME}
 password: ${OCRR_LOCAL_DB_PASSWORD}
```

Keep the one-space indentation under `db`. Local runs need both variables set; without them the application stops at startup instead of using committed credentials.

**Notes:** Removing the values does not remove them from history or earlier builds, so the database owner must rotate them. Local runs fail at startup until developers set both variables. Never undo by restoring the literal values; restore at most a placeholder reference.

**MSFT Reference:** [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices)

[Back to Top](#table-of-contents)

# 4. Repository and IaC Evidence Gap Analysis

## Available to review

| Repository-visible configuration | Current evidence | Application resiliency interpretation | Related findings |
|---|---|---|---|
| `application.yml` and `bootstrap.yml` health, probe, and shutdown settings | No `management.*`, `server.shutdown`, or `spring.lifecycle.*` key; Spring Boot 3.5 defaults apply: only the health endpoint is exposed, liveness and readiness groups exist only when Kubernetes is detected or a probes setting is present and hold availability state only, and web server shutdown is graceful with a 30-second shutdown phase | Liveness and readiness do not depend on Azure SQL or the Config Server; the probe groups are implicit, and the aggregate health endpoint includes the database check | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Health endpoint location: `server.port` and `spring.webflux.base-path` | `application.yml` sets port 7878 while `bootstrap.yml` sets `${SERVER_PORT:8080}`, and the health path sits under `${APP_CONTEXT_PATH:/}` | The probe port and path the platform must use cannot be fixed from the repository alone | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Database health check: `R2dbcConfig.r2dbcHealthIndicator` | Blocking indicator running `SELECT 1` with `block()` and no timeout; its bean name makes Spring Boot's own R2DBC health check back off; part of aggregate health, not of liveness or readiness | A database stall holds a shared thread and a pool connection per health call, and the aggregate health response does not complete | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Connection pool and database reads: `R2dbcConfig` and the cohort, channel, and policy services | Pool of 1 initial and 10 maximum connections, 20-minute idle and 30-minute lifetime, 5-second acquire and 10-second create bounds, no validation query; a hard-coded 5-second deadline on the eligibility path only; message-based retry classification | Stale connections survive a failover, most reads have no deadline, and many failover errors are not retried | [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule), [P1-004](#p1-004-transient-sql-failures-are-classified-by-message-text-and-ignore-r2dbc-transient-and-timeout-types), [P2-001](#p2-001-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Cohort fallback and error mapping: `CustomerCohortService` and `GlobalExceptionHandler` | Any cohort lookup error returns the default cohort as success; configuration lookup failures and unhandled errors answer 500 | Database failures are hidden from callers or reported as missing configuration | [P1-002](#p1-002-cohort-lookup-turns-any-database-failure-into-a-successful-default-cohort-used-for-eligibility-decisions), [P2-002](#p2-002-database-outages-and-timeouts-are-reported-as-missing-configuration-or-unmapped-server-errors) |
| Startup configuration: `bootstrap.yml` | Config Server address defaults to a development West US host; no fail-fast or retry | A missing endpoint variable loads development configuration, and an unreachable Config Server ends in a later database bean failure | [P0-001](#p0-001-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration) |
| Local profile: `application-local.yml` | Literal development database username and password, and a development server URL with certificate trust enabled, scoped to the local profile | Working credentials ship in the repository and the jar; the local server settings are not the production connection | [P2-003](#p2-003-database-credentials-are-committed-in-the-local-profile-configuration-file) |
| `Dockerfile`, `.github/workflows/`, and the `Actionsfile/` per-environment files | Present in the repository but outside the assessed areas; none contains a probe definition, and the deployment parameter files reference externally owned deployment values | Container entrypoint and signal handling, pipelines, and per-environment deployment parameters were not reviewed | — |

## Resolved via local configuration equivalent

| Source ID | Application name, profiles, and label | Mirror path and provenance | Fingerprint | Keys resolved | Related findings |
|---|---|---|---|---|---|
| Production configuration source | `ocrr-refund-qualification`, profile `prod` (to be confirmed), label not provided | No local mirror supplied; the Config Server was not queried | Not computed (no file supplied) | None; every key this source delivers is unresolved | [P0-001](#p0-001-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration), [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler), [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule), [P2-001](#p2-001-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |

Because no mirror was supplied, the production database connection and credentials and any health, probe, shutdown, pool, or logging values that the Config Server delivers remain unverified. Delivered values override the repository values shown in this report.

## Not available or externally owned

| External evidence or configuration | Needed to validate | Related findings or assumptions |
|---|---|---|
| Kubernetes liveness, readiness, and startup probe definitions per region: paths, port, thresholds, and timeouts | That probes target the liveness and readiness group paths under the effective port and base path rather than the aggregate health endpoint, and that probe timeouts suit the health groups they call | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Pod termination grace period and preStop hook per region | That the grace period covers the web server's 30-second graceful shutdown phase so in-flight eligibility requests complete | Framework default graceful shutdown applies |
| Production configuration delivered by the Config Server: `db.url`, `db.username`, `db.password`, `management.*`, `server.shutdown`, `spring.lifecycle.*`, pool, and logging keys | The effective database endpoint and driver options, health exposure and probe groups, shutdown mode, pool bounds, and log pattern, all of which override the repository | [P0-001](#p0-001-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration), [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler), [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule), [P2-001](#p2-001-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Production database connection string: failover-group listener or server-specific host, and TLS options | Whether production connects through the failover-group read-write listener, which pool validation needs in order to follow a failover; the repository does not show which one production uses, so compare the delivered host with the failover group's listener name | [P2-001](#p2-001-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Azure SQL failover group: listener DNS name, database membership, and failover policy | That a failover group exists for the target regions and that its listener is the endpoint the application reaches | [P1-004](#p1-004-transient-sql-failures-are-classified-by-message-text-and-ignore-r2dbc-transient-and-timeout-types), [P2-001](#p2-001-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Runtime `SERVER_PORT`, `APP_CONTEXT_PATH`, `CONFIG_SERVER_ENDPOINT`, active profile, and Kubernetes service variables | The effective health URL, which Config Server and profile are used, and whether Spring Boot creates the probe groups today | [P0-001](#p0-001-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration), [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Contents of the internal `ocrr-common-core` library | Health contributors, filters, logging configuration, or exception handlers it adds | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Resolved Spring Boot and Spring Cloud versions in the build | That the declared Spring Boot 3.5.3 and Config client 4.1.1 behave like the versions on which health, binding, and bootstrap defaults were checked | [P0-001](#p0-001-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration) |
| Inbound ingress path and caller timeout budgets: Azure API Management, Application Gateway, or global load balancer | Deadline and retry values that fit inside caller and gateway timeouts, and how traffic is withdrawn from the active region | [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule) |
| Connection pool close at shutdown and background eviction at runtime | That the pool closes its connections when the application stops and evicts idle connections as configured | [P2-001](#p2-001-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Container entrypoint, JVM options, and base image | That the termination signal reaches the JVM so graceful shutdown runs, and that memory settings are container-aware | No related finding |
| Istio service mesh use and sidecar ordering | Whether a sidecar affects database connections at startup and during termination | Mesh use is unconfirmed |

Absence of this evidence is an open validation item, not infrastructure noncompliance.

[Back to Top](#table-of-contents)

# 5. Full Finding Matrix

| ID | Priority | Category | Finding | Remediated with |
|---|---|---|---|---|
| [P0-001](#p0-001-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration) | P0 | Config Server / Startup Configuration | Config Server bootstrap defaults to a dev westus host and has no fail-fast or retry configuration | — |
| [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) | P1 | Health Probes / GLB Readiness | Custom Azure SQL health indicator blocks without a deadline on the shared scheduler | — |
| [P1-002](#p1-002-cohort-lookup-turns-any-database-failure-into-a-successful-default-cohort-used-for-eligibility-decisions) | P1 | Failure Handling / Fallback Visibility | Cohort lookup turns any database failure into a successful default cohort used for eligibility decisions | — |
| [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule) | P1 | Resilience Patterns / Connection Management | Database operation deadlines are partial, hard-coded and inconsistent with the retry schedule | — |
| [P1-004](#p1-004-transient-sql-failures-are-classified-by-message-text-and-ignore-r2dbc-transient-and-timeout-types) | P1 | Resilience Patterns / Connection Management | Transient SQL failures are classified by message text and ignore R2DBC transient and timeout types | — |
| [P2-001](#p2-001-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) | P2 | Resilience Patterns / Connection Management | R2DBC pool keeps stale connections eligible after failover because it performs no remote validation | — |
| [P2-002](#p2-002-database-outages-and-timeouts-are-reported-as-missing-configuration-or-unmapped-server-errors) | P2 | Failure Handling / Error Responses | Database outages and timeouts are reported as missing configuration or unmapped server errors | — |
| [P2-003](#p2-003-database-credentials-are-committed-in-the-local-profile-configuration-file) | P2 | Security / Configuration Hygiene | Database credentials are committed in the local-profile configuration file | — |

[Back to Top](#table-of-contents)

# 6. Standards Alignment

Each finding is mapped to the Microsoft guidance that best matches the behavior it addresses. Status reflects the current repository behavior.

| Pattern | Status | Findings |
|---|---|---|
| [API design best practices](https://learn.microsoft.com/azure/architecture/best-practices/api-design) | Misconfigured (deadline expiry, channel and policy read failures, and the service's own request checks all answer 500) | P2-002 |
| [Handle transient faults (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/handle-transient-faults) | Partial (connection acquisition is retried, but stale connections are not validated after a failover) | P2-001 |
| [Health Endpoint Monitoring pattern](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring) | Misconfigured (the database health check blocks a shared thread without a time limit) | P1-001 |
| [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices) | Misconfigured (database credentials are committed in the local-profile configuration) | P2-003 |
| [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy) | Partial (default-cohort fallbacks are not reported) | P1-002 |
| [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry) | Misconfigured (retries are classified by message text and do not fit inside the hard-coded deadline) | P1-003, P1-004 |
| [Transient fault handling best practices](https://learn.microsoft.com/azure/architecture/best-practices/transient-faults) | Not Implemented | P0-001 |

[Back to Top](#table-of-contents)
