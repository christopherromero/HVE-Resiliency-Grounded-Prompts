# Code-Level Resiliency Assessment

**OCRR Refund Qualification**

**Assessment Date:** 2026-11-19

**Repo Scope:** ocrr-refund-qualification

**Current Deployment:** Active-standby with single-active traffic; West US primary (active), East US disaster recovery (standby)

**Target Deployment:** Active-standby with single-active traffic; West US 2 primary (active), West US disaster recovery (standby)

## Table of Contents

- [1. Assessment Overview](#1-assessment-overview)
- [2. Resiliency-Focused Recommendations](#2-resiliency-focused-recommendations)
- [3. Non-Resiliency-Focused Recommendations](#3-non-resiliency-focused-recommendations)
- [4. Repository and IaC Evidence Gap Analysis](#4-repository-and-iac-evidence-gap-analysis)
- [5. Full Finding Matrix](#5-full-finding-matrix)
- [6. Standards Alignment](#6-standards-alignment)

# 1. Assessment Overview

This Spring Boot WebFlux service is the refund qualification decision API for OCRR refund requests. It reads customer cohort, policy, and channel configuration from Azure SQL through a pooled R2DBC connection, caches policy and channel configuration in process with Caffeine, and returns an eligibility decision; it makes no outbound HTTP calls and no database writes. Its runtime configuration, including the database connection, is loaded at startup from a Spring Cloud Config Server.

This assessment evaluates whether the code and configuration are ready for the approved active-standby target, in which one region serves traffic and reaches Azure SQL through a failover-group listener, reconnecting after a database failover without a restart or redeploy. Health checks and probes received particular attention: of 38 health, probe, shutdown, and traffic-eligibility controls, 9 are not met, 1 is met, 18 need deployment or delivered-configuration evidence, and 10 do not apply; a further 14 belong to standards that do not apply to this service. The repository sets no health, probe, or shutdown settings, so framework defaults apply: liveness and readiness hold availability state only and do not depend on Azure SQL, and web server shutdown is graceful with a 30-second shutdown phase unless the Config Server delivers other values. The custom database health check, however, blocks a shared thread without a time limit, so probes that call the aggregate health endpoint time out instead of receiving a prompt DOWN during a database stall. The recommended fixes bound that check, declare the liveness and readiness groups explicitly, and leave the decision on whether readiness should follow the database to the architecture owners. Kubernetes probe definitions, termination grace periods, and the production configuration delivered by the Config Server were not available and were not verified.

- **Stack and runtime:** Java 17 and Spring Boot 3.5.3 WebFlux with Spring Data R2DBC, the R2DBC SQL Server driver and connection pool, Caffeine caches, and Spring Cloud Config client bootstrap, built with Maven; containers on AKS.
- **Assessment basis:** Application code and application configuration assessed; container build, CI/CD pipelines, deployment configuration, front end, infrastructure as code, and deployed infrastructure not assessed; production values delivered by the Config Server were not available.
- **Coverage:** 1 master and 3 dependency standards, 146 control results (12 compliant, 35 non-compliant, 39 not assessed, 60 not applicable), 12 verified and 0 conditional findings; confirmed dependencies are Azure SQL, the Spring Cloud Config Server, Caffeine, Spring Boot Actuator, and the internal `ocrr-common-core` domain library.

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
| Azure Kubernetes Service (AKS) | Ecommerce Architecture Design - AKS and Istio v1.0 | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Container%20Platform/Design/Albertsons%20Architecture%20Design_AKS%20and%20Istio_v1.0.docx?d=w97c0edfea59d466e80af843958d95c5c&csf=1&web=1&e=7UJSQS) | Approved (final) | v1.0 |
| Azure SQL Database | Azure SQL Database architecture design library | [Reference](https://rxsafeway.sharepoint.com/:f:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Database%20Platform/SQL%20DB?csf=1&web=1&e=xMauSY) | Approved (document library) | Not provided |

This table lists the reference architectures applicable to this assessment. A service absent from the table was not evidenced within the enabled assessment domains; its absence does not show that the service is absent from the deployed environment.

## Summary Findings Table

| Priority | Section | Confirmed count | Description |
|---|---|---|---|
| P1 | Resiliency | 6 | A blocking database health check without a time limit, default cohorts that hide database failures, partial hard-coded deadlines, message-based retry classification, no pool validation after failover, and a Config Server bootstrap that falls back to a development host. |
| P2 | Resiliency | 1 | No automated tests of database failure, deadline, health, recovery, or startup behavior. |
| P2 | Non-Resiliency | 4 | Database failures reported as missing configuration or generic errors, never-expiring caches, uncoalesced cache misses, and committed local database credentials. |
| P3 | Non-Resiliency | 1 | No region or instance identity in logs and metrics. |
| **Total** |  | **12** |  |

## Illustrative-Code Notice

> **IMPORTANT:** Hard numbers used for retry counts, timeout settings, interval timings, thread-pool sizes, cache duration, health thresholds, and circuit-breaker settings are examples unless the authoritative plan identifies an approved value. These values must be externally configurable and coordinated with application, mesh, gateway, and load-balancer budgets. All code snippets are illustrative proposals, not applied or prescriptive patches.

[Back to Top](#table-of-contents)

# 2. Resiliency-Focused Recommendations

## P1 — High Priority Resiliency (6)

### Health Probes / GLB Readiness

#### P1-001: Custom Azure SQL health indicator blocks without a deadline on the shared scheduler

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** The custom `r2dbcHealthIndicator` runs `SELECT 1` and calls `block()` without a timeout on a shared scheduler thread, replacing Spring Boot's own R2DBC health check.

**What does this solve:** Health calls stop holding a shared thread during a database stall and, once a timeout is set, return DOWN inside the probe budget; the liveness probe can never restart pods because of a database outage.

**Resiliency Impact:** When Azure SQL stalls or fails over, each health call holds a scheduler thread and a pool connection without limit, so probes on the aggregate health endpoint time out instead of receiving a prompt DOWN.

**Recommended Fix:** Replace the blocking indicator with a reactive `DatabaseHealthIndicator` under the same bean name that reports DOWN when `ocrr.health.database.timeout` expires, and declare liveness (`livenessState`) and readiness (`readinessState`) groups explicitly; adding the database check to readiness waits for the architecture owners' agreement.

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

*Target `src/main/java/com/safeway/ocrr/properties/DatabaseHealthProperties.java` (new file).*

```java
package com.safeway.ocrr.properties;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;

import java.time.Duration;

/**
 * Settings of the Azure SQL health check. While {@code timeout} is not set the check waits as long as the
 * database takes, as it always has; set it below the timeout of every probe that calls the health endpoint.
 */
@Configuration
@ConfigurationProperties(prefix = "ocrr.health.database")
@Data
public class DatabaseHealthProperties {

    /** Upper bound for one health check: connection acquisition, SELECT 1 and reading the result. */
    private Duration timeout;
}
```

Binds ocrr.health.database.timeout, following the existing DbProperties pattern (@Configuration + @ConfigurationProperties + Lombok). No default value is invented: an unset timeout keeps today's unbounded wait.

*Target `src/main/java/com/safeway/ocrr/config/DatabaseHealthIndicator.java` (new file).*

```java
package com.safeway.ocrr.config;

import io.r2dbc.spi.Connection;
import io.r2dbc.spi.ConnectionFactory;
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.ReactiveHealthIndicator;
import reactor.core.publisher.Mono;

import java.time.Duration;

import static com.safeway.ocrr.constants.QualificationConstants.QUERY_FAILED;
import static com.safeway.ocrr.constants.QualificationConstants.QUERY_OK;
import static com.safeway.ocrr.constants.QualificationConstants.R2DBC;

/**
 * Non-blocking Azure SQL health check. It runs SELECT 1 on a pooled connection without holding a scheduler
 * thread, reports DOWN when the optional timeout expires, and always gives the connection back to the pool,
 * also when the timeout cancels a stalled query.
 */
public class DatabaseHealthIndicator implements ReactiveHealthIndicator {

    static final String VALIDATION_QUERY = "SELECT 1";

    private final ConnectionFactory connectionFactory;
    private final Duration timeout;

    public DatabaseHealthIndicator(ConnectionFactory connectionFactory, Duration timeout) {
        if (timeout != null && (timeout.isZero() || timeout.isNegative())) {
            throw new IllegalArgumentException("ocrr.health.database.timeout must be positive when it is set");
        }
        this.connectionFactory = connectionFactory;
        this.timeout = timeout;
    }

    @Override
    public Mono<Health> health() {
        Mono<Object> check = Mono.usingWhen(
                connectionFactory.create(),
                conn -> Mono.from(conn.createStatement(VALIDATION_QUERY).execute())
                        .flatMap(result -> Mono.from(result.map((row, meta) -> row.get(0)))),
                Connection::close);
        if (timeout != null) {
            check = check.timeout(timeout);
        }
        return check
                .then(Mono.fromSupplier(() -> Health.up().withDetail(R2DBC, QUERY_OK).build()))
                .onErrorResume(e -> Mono.just(Health.down(e).withDetail(R2DBC, QUERY_FAILED).build()));
    }
}
```

Same query, detail key and messages as today, expressed as a reactive check: no block(), so no boundedElastic thread is held, and Mono.usingWhen closes the connection on success, error and cancellation (the timeout cancels the query). A non-positive timeout fails at startup instead of reporting DOWN on every call.

*Target `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:83-99.*

```java
import com.safeway.ocrr.properties.DatabaseHealthProperties;
import org.springframework.boot.actuate.health.ReactiveHealthIndicator;

    // Enable R2DBC health check for /actuator/health
    @Bean
    public ReactiveHealthIndicator r2dbcHealthIndicator(ConnectionFactory connectionFactory,
                                                        DatabaseHealthProperties databaseHealthProperties) {
        return new DatabaseHealthIndicator(connectionFactory, databaseHealthProperties.getTimeout());
    }
```

Replaces the blocking lambda with the reactive indicator. The bean name stays r2dbcHealthIndicator, so the health component id stays r2dbc and Spring Boot's own R2DBC contributor keeps backing off as today. The now-unused imports of HealthIndicator, Health, Mono and Connection can be removed.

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
ocrr:
  health:
    database:
      # Blank keeps today's unbounded wait; set it below every probe timeout that calls the health endpoint.
      timeout: ${OCRR_HEALTH_DATABASE_TIMEOUT:}
```

Declares the liveness and readiness groups explicitly with today's framework members (verified: Spring Boot uses a user-defined liveness or readiness group instead of creating its own), so the reactive database check is never part of liveness. Precedence basis: Spring Cloud Config property sources override application.yml, so these repository values are effective only while the Config Server delivers no value for the same keys; server-side configuration is not edited.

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

Makes readiness follow the bounded database check: when Azure SQL stays unreachable the pod reports not ready and receives traffic again after the check recovers, without a restart. It changes traffic eligibility of the active region under the shared failover-group listener. Apply this part only after the architecture owners agree.

**Notes:** Set the timeout below every probe timeout that calls the health endpoint; left unset, the check still waits as long as the database stalls. Health settings delivered by the Config Server override the repository group settings, so compare them before release and point the platform probes at the liveness and readiness group paths rather than the aggregate endpoint. Undo by restoring the previous `r2dbcHealthIndicator` bean and removing the group settings.

**MSFT Reference:** [Health Endpoint Monitoring pattern](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring)

### Failure Handling / Fallback Visibility

#### P1-002: Cohort lookup turns any database failure into a successful default cohort used for eligibility decisions

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Any cohort lookup failure returns a default Low cohort as success; it feeds the eligibility decision and cannot be told apart from a real cohort.

**What does this solve:** Operators can alert on and trend default cohorts caused by database failures, separate them from customers without a stored cohort, and confirm that they stop once the database recovers; responses stay unchanged.

**Resiliency Impact:** During an Azure SQL outage or failover, the eligibility API keeps answering success from default data for as long as the outage lasts, and nobody can measure how many decisions were degraded or when it ended.

**Recommended Fix:** Keep returning the default cohort, as the application owner decided, and count every default with the `ocrr.cohort.default.responses` counter tagged `reason=lookup_error` or `reason=not_found`, plus a structured warning on lookup errors.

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

**File:** `src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java`:59-84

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

**Fix:**

*Target `src/main/java/com/safeway/ocrr/service/CustomerCohortService.java`:45-67.*

```java
import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.Metrics;

    static final String DEFAULT_COHORT_METRIC = "ocrr.cohort.default.responses";
    private static final String DEFAULT_COHORT_FALLBACK_MSG =
            "Cohort lookup failed, returning the default cohort. fallback=default_cohort reason=lookup_error requestId={} source={} errorType={}";

    // Spring injects the application registry; the initializer keeps unit tests that build the service without Spring working.
    @Autowired(required = false)
    private MeterRegistry meterRegistry = Metrics.globalRegistry;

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
                    // The default cohort is still returned on purpose; the counter and warning make the fallback visible.
                    String errorType = throwable.getClass().getSimpleName();
                    countDefaultCohort("lookup_error", errorType);
                    log.warn(DEFAULT_COHORT_FALLBACK_MSG, requestId, source, errorType);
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

Only the counter calls, the structured warning and the `MeterRegistry` field are new; every existing statement, log line and return value is unchanged, so the default cohort is still returned on both paths.

**Notes:** The responses during a database failure stay success-shaped, so record that decision as an accepted risk with an owner and a review date. The error-type tag uses exception class names, which keeps metric cardinality bounded by the types this path can raise. Undo by removing the counter calls and the warning; responses are identical either way.

**MSFT Reference:** [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy)

### Resilience Patterns / Connection Management

#### P1-003: Database operation deadlines are partial, hard-coded and inconsistent with the retry schedule

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Only the eligibility path has a deadline, a hard-coded 5 seconds shorter than its own retry backoff; other read endpoints and cache warm-ups have none.

**What does this solve:** Every read endpoint can be bounded per environment, retries always fit inside the configured deadline, and deadlines can be aligned with caller and gateway budgets without a code release.

**Resiliency Impact:** When Azure SQL is slow or a connection stalls, cohort, channel, and policy requests have no upper bound and hold connections from the 10-connection pool, and the declared retries cannot all run inside the eligibility deadline.

**Recommended Fix:** Bind `ocrr.database.*` deadline and retry settings in `DatabaseResilienceProperties` (unset keeps today's values), reject at startup a deadline not longer than the retry backoff, and apply the optional operation deadline to the channel and policy endpoints and warm-ups; the cohort endpoint deadline waits for the application owner.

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
import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;
import org.springframework.validation.annotation.Validated;
import reactor.core.publisher.Flux;
import reactor.core.publisher.Mono;
import reactor.util.retry.Retry;

import java.time.Duration;

import static com.safeway.ocrr.constants.QualificationConstants.MAX_RETRY_ATTEMPTS;
import static com.safeway.ocrr.constants.QualificationConstants.RETRY_BACKOFF_SECONDS;
import static com.safeway.ocrr.constants.QualificationConstants.TIMEOUT_SECONDS;

/**
 * Deadlines and retry schedule of the Azure SQL reads. Every value is optional; an unset value keeps the
 * behavior the service had before these settings existed (5 s eligibility deadline, 3 retries starting at 2 s,
 * no deadline on the other read paths). Values that are set must leave room for the whole retry schedule.
 */
@Configuration
@ConfigurationProperties(prefix = "ocrr.database")
@Validated
@Data
public class DatabaseResilienceProperties {

    /** Overall deadline of the eligibility decision (cohort, channel and policy reads together, retries included). */
    private Duration eligibilityTimeout;

    /** Deadline of the single-read endpoints and the startup cache warm-ups; unset means no deadline. */
    private Duration operationTimeout;

    private RetrySettings retry = new RetrySettings();

    @Data
    public static class RetrySettings {

        /** Retries after the first attempt for transient failures. */
        private Integer maxAttempts;

        /** First backoff; every later retry doubles it (before jitter). */
        private Duration backoff;
    }

    public Duration effectiveEligibilityTimeout() {
        return eligibilityTimeout != null ? eligibilityTimeout : Duration.ofSeconds(TIMEOUT_SECONDS);
    }

    public int effectiveRetryMaxAttempts() {
        return retry.getMaxAttempts() != null ? retry.getMaxAttempts() : MAX_RETRY_ATTEMPTS;
    }

    public Duration effectiveRetryBackoff() {
        return retry.getBackoff() != null ? retry.getBackoff() : Duration.ofSeconds(RETRY_BACKOFF_SECONDS);
    }

    public Retry retry() {
        return QualificationUtils.getRetry(effectiveRetryMaxAttempts(), effectiveRetryBackoff());
    }

    public <T> Mono<T> withOperationTimeout(Mono<T> operation) {
        return operationTimeout == null ? operation : operation.timeout(operationTimeout);
    }

    /** The deadline covers the whole read, not the gap between rows; configuration lists are small, so the read is buffered. */
    public <T> Flux<T> withOperationTimeout(Flux<T> operation) {
        return operationTimeout == null ? operation : operation.collectList().timeout(operationTimeout).flatMapMany(Flux::fromIterable);
    }

    /** Sum of the nominal backoff delays (before jitter) of the effective retry schedule. */
    public Duration nominalRetryBackoffTotal() {
        Duration total = Duration.ZERO;
        Duration next = effectiveRetryBackoff();
        for (int attempt = 0; attempt < effectiveRetryMaxAttempts(); attempt++) {
            total = total.plus(next);
            next = next.multipliedBy(2);
        }
        return total;
    }

    @AssertTrue(message = "ocrr.database.* values must be positive; a configured eligibility-timeout or operation-timeout, and the eligibility deadline whenever the retry schedule is configured, must be longer than the nominal backoff total of the retry schedule")
    public boolean isScheduleConsistent() {
        if (isNotPositive(eligibilityTimeout) || isNotPositive(operationTimeout) || isNotPositive(retry.getBackoff())
                || (retry.getMaxAttempts() != null && retry.getMaxAttempts() < 0)) {
            return false;
        }
        Duration backoffTotal = nominalRetryBackoffTotal();
        boolean retryConfigured = retry.getMaxAttempts() != null || retry.getBackoff() != null;
        // Only deadlines a deployment set (or the eligibility deadline a configured schedule must fit into) are checked,
        // so the built-in 5 s deadline and 14 s schedule of earlier releases still start as before.
        boolean eligibilityFits = (eligibilityTimeout == null && !retryConfigured) || effectiveEligibilityTimeout().compareTo(backoffTotal) > 0;
        boolean operationFits = operationTimeout == null || operationTimeout.compareTo(backoffTotal) > 0;
        return eligibilityFits && operationFits;
    }

    private static boolean isNotPositive(Duration value) {
        return value != null && (value.isZero() || value.isNegative());
    }
}
```

Today's constants stay the defaults, so nothing changes until a deployment sets a value. Configured values are validated at startup: a configured deadline (and the eligibility deadline whenever the retry schedule is configured) must be longer than the nominal backoff total (backoff x (2^attempts - 1)), so today's inconsistency (14 s of backoff inside a 5 s deadline) is rejected as soon as someone configures either side. The operation deadline buffers the read and bounds the whole read, not the gap between rows. No numeric value is introduced.

*Target `src/main/java/com/safeway/ocrr/utils/QualificationUtils.java`:42-74.*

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

Extracts the existing retry specification into getRetry(attempts, backoff); getDefaultRetry() returns exactly the same specification as before.

*Target `src/main/java/com/safeway/ocrr/service/ChannelConfigService.java`:30-47.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    // Spring injects the bound settings; the default instance keeps today's values where the class is built without Spring.
    @Autowired(required = false)
    private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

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
                .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
    }
```

Only the field and the retryWhen argument are new; with no configuration the retry is the same 3 x 2 s schedule as getDefaultRetry().

*Target `src/main/java/com/safeway/ocrr/service/PolicyConfigService.java`:32-49.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    // Spring injects the bound settings; the default instance keeps today's values where the class is built without Spring.
    @Autowired(required = false)
    private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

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
                .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));
    }
```

Only the field and the retryWhen argument are new; the error mapping is unchanged here.

*Target `src/main/java/com/safeway/ocrr/service/RefundQualificationService.java`:52-78.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    // Spring injects the bound settings; the default instance keeps the 5 s deadline where the class is built without Spring.
    @Autowired(required = false)
    private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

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
                .timeout(databaseResilience.effectiveEligibilityTimeout())
                .onErrorResume(throwable -> {
                    log.error(ERROR_PROCESSING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin, throwable);
                    return handleError(refundId, refundOrigin, customerUuid, throwable);
                });
    }
```

Only the field and the timeout argument are new; the static import of Duration.ofSeconds is no longer needed. The deadline still wraps the three reads including their retries, and handleError still re-emits the TimeoutException.

*Target `src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java`:12-23.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired(required = false)
    DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

    @GetMapping("/cohort/{uuid}")
    public Mono<CustomerCohortResponse> getCustomerCohort(@RequestHeader String requestId,
                                                          @RequestHeader String source,
                                                          @PathVariable("uuid") String uuid) {
        return databaseResilience.withOperationTimeout(customerCohortService.getCustomerCohort(requestId, source, uuid));
    }
```

The deadline wraps the whole cohort lookup at the endpoint, outside the service's fallback, so a configured deadline ends a stalled lookup with an error instead of waiting; the eligibility path is not affected because it calls the service directly under its own deadline. Unset keeps today's behavior. Whether a stalled cohort lookup may end in an error, or should return the counted default cohort instead, is the application owner's call. Apply this part only after the application owner agrees.

*Target `src/main/java/com/safeway/ocrr/controller/ChannelConfigController.java`:11-20.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired(required = false)
    DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

    @GetMapping("/channel-config/{channel}")
    public Flux<ChannelConfig> getChannelConfig(@PathVariable("channel") String channel) {
        return databaseResilience.withOperationTimeout(service.getChannelConfigurationByChannel(channel));
    }
```

Applies the optional operation deadline to GET /channel-config/{channel}, retries included. Unset keeps today's behavior.

*Target `src/main/java/com/safeway/ocrr/controller/PolicyConfigController.java`:10-19.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired(required = false)
    DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

    @GetMapping("/policy-config/all")
    public Flux<PolicyConfig> getPolicyGroupt() {
        return databaseResilience.withOperationTimeout(service.getAllPolicy());
    }
```

Applies the optional operation deadline to GET /policy-config/all, retries included. Unset keeps today's behavior.

*Target `src/main/java/com/safeway/ocrr/cache/ChannelCache.java`:24-39.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired(required = false)
    private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

    @PostConstruct
    public void loadChannelConfigs() {
        databaseResilience.withOperationTimeout(channelConfigService.getAllActiveChannelConfiguration())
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
```

The warm-up still runs fire-and-forget and does not gate startup or readiness; with the operation deadline set, a stalled warm-up query ends with the existing error log and the cache-aside path loads the entries on demand.

*Target `src/main/java/com/safeway/ocrr/cache/PolicyCache.java`:24-36.*

```java
import com.safeway.ocrr.properties.DatabaseResilienceProperties;

    @Autowired(required = false)
    private DatabaseResilienceProperties databaseResilience = new DatabaseResilienceProperties();

    @PostConstruct
    public void loadAllPolicies() {
        databaseResilience.withOperationTimeout(policyConfigService.getAllPolicy())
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
```

Same as the channel warm-up: still fire-and-forget, bounded only when the operation deadline is set.

*Target `src/main/resources/application.yml`:1-27.*

```yaml
# Added at the root of application.yml; a blank value keeps today's behavior for that setting.
ocrr:
  database:
    eligibility-timeout: ${OCRR_DATABASE_ELIGIBILITY_TIMEOUT:}
    operation-timeout: ${OCRR_DATABASE_OPERATION_TIMEOUT:}
    retry:
      max-attempts: ${OCRR_DATABASE_RETRY_MAX_ATTEMPTS:}
      backoff: ${OCRR_DATABASE_RETRY_BACKOFF:}
```

Exposes the four settings as deployment values. Spring Boot binds a blank value as unset, so the code defaults (today's constants) apply until a deployment provides a value.

**Notes:** Keep the eligibility deadline at or above the 5-second pool acquisition bound, otherwise cohort lookups that return the default cohort today turn into deadline errors. The startup check uses the nominal backoff before jitter of up to 50 percent, so leave headroom when choosing values against caller and gateway timeouts. Undo by unsetting the `ocrr.database.*` values, which restores today's constants.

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

*Target `src/main/java/com/safeway/ocrr/utils/QualificationUtils.java`:42-74.*

```java
import io.r2dbc.spi.R2dbcBadGrammarException;
import io.r2dbc.spi.R2dbcPermissionDeniedException;
import io.r2dbc.spi.R2dbcTransientException;
import org.springframework.dao.PermissionDeniedDataAccessException;
import org.springframework.dao.TransientDataAccessException;

import java.util.ArrayList;
import java.util.Collections;
import java.util.IdentityHashMap;
import java.util.List;
import java.util.Set;

    /**
     * Determines if an error is transient and worth retrying. The whole cause chain is inspected because Spring
     * wraps connection-acquisition failures (for example a pool acquire timeout during a failover) in a
     * non-transient DataAccessResourceFailureException.
     * Returns false when any exception in the chain is a grammar, permission or authentication failure.
     * Returns true for R2DBC and Spring transient types (including R2DBC timeouts) and network errors.
     */
    public static boolean isTransientError(Throwable throwable) {
        List<Throwable> chain = causeChain(throwable);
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

    private static List<Throwable> causeChain(Throwable throwable) {
        List<Throwable> chain = new ArrayList<>();
        Set<Throwable> seen = Collections.newSetFromMap(new IdentityHashMap<>());
        for (Throwable current = throwable; current != null && seen.add(current); current = current.getCause()) {
            chain.add(current);
        }
        return chain;
    }
```

Keeps every existing rule (grammar and authentication failures never retry; SocketException and the four network messages retry) and adds type-based classification over the cause chain. The identity set stops on cyclic cause chains. A plain java.util.concurrent.TimeoutException is deliberately not retryable because it is the request deadline itself.

**Notes:** A plain `TimeoutException` stays non-retryable because it is the request deadline itself; retrying it would continue after the caller has given up. The exception types the driver raises for each failover error have not been observed against a real failover, so confirm them with a broken-connection test before relying on the classification. Undo by restoring the previous `isTransientError` method.

**MSFT Reference:** [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry)

---

#### P1-005: R2DBC pool keeps stale connections eligible after failover because it performs no remote validation

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** The R2DBC pool sets no validation query, so after a failover idle connections to the old primary pass local validation and fail on first use.

**What does this solve:** After the listener moves to the new primary, requests receive validated connections instead of failing one by one on stale ones, and recovery needs neither a restart nor a series of failed requests.

**Resiliency Impact:** After a failover-group failover, stale pooled connections are handed out until each fails or ages out after up to 20 minutes idle or 30 minutes lifetime, so the active region keeps failing requests after the listener has moved.

**Recommended Fix:** Apply `ocrr.database.pool.validation-query` (default `SELECT 1`) with remote validation and an optional `ocrr.database.pool.max-validation-time`, moving the pool settings unchanged into a testable `poolConfiguration` method; a blank query keeps today's local validation.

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

Binds the two validation settings, following the existing DbProperties pattern.

*Target `src/main/java/com/safeway/ocrr/config/R2dbcConfig.java`:71-80.*

```java
import com.safeway.ocrr.properties.DatabasePoolProperties;
import io.r2dbc.spi.ValidationDepth;
import org.springframework.util.StringUtils;

    // Spring injects the bound settings; the default instance keeps local validation where the class is built without Spring.
    @Autowired(required = false)
    private DatabasePoolProperties poolProperties = new DatabasePoolProperties();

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

        return new ConnectionPool(poolConfiguration(connectionFactory));
    }

    ConnectionPoolConfiguration poolConfiguration(ConnectionFactory connectionFactory) {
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
            builder.validationQuery(poolProperties.getValidationQuery())
                    .validationDepth(ValidationDepth.REMOTE);
        }
        if (poolProperties.getMaxValidationTime() != null) {
            builder.maxValidationTime(poolProperties.getMaxValidationTime());
        }
        return builder.build();
    }
```

The pool settings are moved unchanged into a package-private poolConfiguration method so they can be tested without a database; only the two validation settings are new.

*Target `src/main/resources/application.yml`:1-27.*

```yaml
# Added under the ocrr.database block of application.yml.
ocrr:
  database:
    pool:
      # Same query as the health check; a blank value keeps today's local-only validation.
      validation-query: ${OCRR_DATABASE_POOL_VALIDATION_QUERY:SELECT 1}
      # Blank keeps the r2dbc-pool default (no limit); set it below the request deadline.
      max-validation-time: ${OCRR_DATABASE_POOL_MAX_VALIDATION_TIME:}
```

Turns remote validation on with the query the repository already uses for its health check; the validation time limit stays a deployment value because no approved number exists.

**Notes:** Each acquisition now adds one short `SELECT 1` round trip, and without a validation time limit a stalled validation is bounded only by the request deadline. Because one acquisition retries only twice, a single request can still fail right after a failover while later acquisitions finish the cleanup. The recovery only helps when the production connection string uses the failover-group listener, which could not be verified; undo by blanking the validation query.

**MSFT Reference:** [Handle transient faults (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/handle-transient-faults)

### Config Server / Startup Configuration

#### P1-006: Config Server bootstrap defaults to a dev westus host and has no fail-fast or retry configuration

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** The Config Server address defaults to a development West US host, and bootstrap has no fail-fast, retry, or explicit request timeouts.

**What does this solve:** A pod can no longer start against the development Config Server by accident, and an unreachable Config Server stops startup at once with an error naming the cause instead of a later database bean failure.

**Resiliency Impact:** When the Config Server is unreachable at pod start or during a regional event, pods crash-loop on a missing database URL without bounded retry, and a region missing the endpoint variable loads development configuration instead of failing.

**Recommended Fix:** Take the address only from `CONFIG_SERVER_ENDPOINT`, enable fail-fast by default, and expose the client's 10-second connect and 185-second read timeouts as deployment values; bounded startup retry waits for a decision to allow Spring Retry.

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
      # Milliseconds. The fallbacks are the Config client's own defaults, so nothing changes until a deployment sets a value.
      request-connect-timeout: ${CONFIG_SERVER_REQUEST_CONNECT_TIMEOUT:10000}
      request-read-timeout: ${CONFIG_SERVER_REQUEST_READ_TIMEOUT:185000}
  webflux:
    base-path: ${APP_CONTEXT_PATH:/}
server:
  port: ${SERVER_PORT:8080}
```

Whole file shown; only the uri default is removed and the fail-fast and request-timeout keys are new. The timeout fallbacks restate the client defaults because the client binds these keys to int, so an empty value would stop startup; a deployment either leaves the variables unset or sets milliseconds. These bootstrap keys are repository-owned (bootstrap.yml configures the client itself), so the change is effective without any Config Server change.

*No code proposed; requires a decision to allow Spring Retry and Spring AOP for the Config Server client's startup retry, because Resilience4j is the only approved retry library.*

*No code proposed; requires the Spring Retry decision and agreed retry attempts and intervals for the Config Server client's startup retry.*

**Notes:** Every region and environment, including both production regions and local runs, must set `CONFIG_SERVER_ENDPOINT` before rollout, or pods stop at startup. Keep fail-fast on outside local development, because without it a pod with no endpoint continues without remote configuration and then fails on the missing database URL. Undo by restoring the default address and removing the fail-fast setting.

**MSFT Reference:** [Transient fault handling best practices](https://learn.microsoft.com/azure/architecture/best-practices/transient-faults)

## P2 — Improvement / Best Practice (1)

### Testing / Failure Verification

#### P2-001: Database failure, deadline, health and shutdown behavior is not tested

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** All 89 tests are mocked unit tests; nothing exercises deadlines, retries, health bounds, pool recovery, startup without dependencies, or shutdown.

**What does this solve:** Startup and liveness with Azure SQL unreachable are tested in the standard build, and once agreed, pool and health recovery from real database failures are tested against a SQL Server container.

**Resiliency Impact:** The health, deadline, retry, pool-recovery, and bootstrap fixes cannot be shown to work under database failover, slowness, or Config Server loss, and Spring Boot or driver upgrades can change pool behavior unnoticed.

**Recommended Fix:** Add a full-application startup test against a closed database port that expects liveness UP and aggregate health DOWN, and, once the platform owner and legal team accept the SQL Server image license and Docker in the build, Testcontainers failover and stall tests.

**File:** `src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java`:13-37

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

**File:** `src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java`:80-89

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

**File:** `src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java`:59-84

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

**File:** `src/test/java/com/safeway/ocrr/controller/CustomerCohortControllerTest.java`:17-27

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

**Fix:**

*Target `pom.xml`:85-89.*

```xml
<!-- Added to <dependencies>; versions come from the spring-boot-starter-parent dependency management. -->
        <dependency>
            <groupId>org.testcontainers</groupId>
            <artifactId>mssqlserver</artifactId>
            <scope>test</scope>
        </dependency>
        <dependency>
            <groupId>org.testcontainers</groupId>
            <artifactId>junit-jupiter</artifactId>
            <scope>test</scope>
        </dependency>
        <dependency>
            <!-- The SQL Server container checks readiness over JDBC; the application itself keeps using R2DBC. -->
            <groupId>com.microsoft.sqlserver</groupId>
            <artifactId>mssql-jdbc</artifactId>
            <scope>test</scope>
        </dependency>
```

Adds the approved integration-testing library (Testcontainers) with versions managed by the Spring Boot parent, plus the JDBC driver the SQL Server container uses for its startup check. Test scope only. Apply this part only after the platform owner and the legal team agree.

**Notes:** The full-application test also loads the internal `ocrr-common-core` library, whose contents are unknown, so it may need extra test properties. The container schema is a test fixture derived from the entity class, not the production schema. Undo by removing the Testcontainers dependency and the new test classes.

**MSFT Reference:** [Failure mode analysis (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/failure-mode-analysis)

[Back to Top](#table-of-contents)

# 3. Non-Resiliency-Focused Recommendations

## P2 — Improvement / Best Practice (Non-Resiliency) (4)

### Failure Handling / Error Responses

#### P2-002: Database outages and timeouts are reported as missing configuration or unmapped server errors

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Database outages, deadline expiry, and invalid input all return 500, and the policy path discards the database cause behind a missing-configuration error.

**What does this solve:** Operators see the real database failure behind missing-configuration errors now, and once the API owner agrees, callers can retry dependency failures and stop retrying invalid requests.

**Impact:** Callers cannot tell a transient database failure from bad input or missing data, so they cannot apply retry or back-off rules, and operators chase 'not found in db' messages instead of the database error.

**Recommended Fix:** Keep the database failure as the cause on the policy path and log the root-cause type, SQL state, and error code in both configuration handlers; once the API owner agrees, answer 503 for deadline expiry and database unavailability and 400 for invalid input.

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
                // Only this mapping is new: the database failure stays attached as the cause, while the exception type,
                // its message and therefore the HTTP response are the same as before.
                .onErrorMap(throwable -> throwable instanceof NoPolicyConfigException
                        ? throwable
                        : new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND, throwable));
    }
```

Shown as the whole method including the configurable retry introduced for the database deadlines; only the onErrorMap statement is new here. NoPolicyConfigException already has a (policyGroup, message, cause) constructor, and the empty-table exception passes through unchanged, so callers see the same type and message.

*Target `src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java`:46-68.*

```java
import io.r2dbc.spi.R2dbcException;
import org.springframework.core.NestedExceptionUtils;

    @ExceptionHandler(NoChannelConfigException.class)
    public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {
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

Only the log statements and the describeCause helper are new; the status, body and handled types are unchanged. The helper logs the root-cause type, SQL state and error code but never the cause message.

*Target `src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java`:46-68.*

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

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<Map<String, Object>> handleInvalidRequest(IllegalArgumentException ex, ServerHttpRequest request) {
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
```

Combines the cause-logging handlers shown above with new handlers: deadline expiry and an unavailable or slow database (directly or as the cause of a configuration exception) answer 503 with a body that contains no exception text; grammar and permission failures are not treated as unavailability and keep 500, consistent with the retry classification; the handler for database exceptions thrown directly applies the same rule and hands anything that is not unavailability (for example a rejected login reported as a connection failure) back to the framework, which answers with today's default 500 response; invalid input answers 400; genuinely missing configuration keeps 500. The status codes are the API owner's decision (503 and 400 are the proposal). Apply this part only after the API owner agrees.

**Notes:** The status change alters the meaning of HTTP codes for every caller of the four endpoints, so announce it to callers before release. Only the cause type, SQL state, and error code are logged, never the exception message, so no new data reaches the logs. Undo by removing the new handlers, which restores today's 500 responses.

**MSFT Reference:** [API design best practices](https://learn.microsoft.com/azure/architecture/best-practices/api-design)

### Caching / State Consistency

#### P2-003: Configuration caches never expire and their size is hard-coded

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Policy and channel caches never expire and have a hard-coded size of 10; entries change only through size eviction or a per-pod clear endpoint.

**What does this solve:** Operators can bound how long a pod serves outdated rules and tune each cache size per environment without a code release.

**Impact:** Rule and channel changes made in Azure SQL are not picked up until each pod is cleared separately or restarted, so pods and regions can apply different rules for an unbounded time.

**Recommended Fix:** Bind maximum size and expire-after-write settings under `ocrr.cache.policy-config` and `ocrr.cache.channel-config` and build both caches from them; unset size keeps 10 and unset expiry keeps entries until evicted.

**File:** `src/main/java/com/safeway/ocrr/config/CacheConfig.java`:13-30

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

**File:** `src/main/java/com/safeway/ocrr/controller/CacheController.java`:43-63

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

**Fix:**

*Target `src/main/java/com/safeway/ocrr/properties/ConfigCacheProperties.java` (new file).*

```java
package com.safeway.ocrr.properties;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;

import java.time.Duration;

/** Size and staleness bound of the policy and channel configuration caches. */
@Configuration
@ConfigurationProperties(prefix = "ocrr.cache")
@Data
public class ConfigCacheProperties {

    private Spec policyConfig = new Spec();

    private Spec channelConfig = new Spec();

    @Data
    public static class Spec {

        /** Maximum number of cache keys; unset keeps 10. */
        private Long maximumSize;

        /** Time after which a loaded entry is dropped and read again from the database; unset keeps entries until evicted. */
        private Duration expireAfterWrite;
    }
}
```

Binds per-cache settings. The class name avoids Spring Boot's own CacheProperties.

*Target `src/main/java/com/safeway/ocrr/config/CacheConfig.java`:13-30.*

```java
import com.github.benmanes.caffeine.cache.Ticker;
import com.safeway.ocrr.properties.ConfigCacheProperties;
import org.springframework.beans.factory.annotation.Autowired;

    static final long DEFAULT_MAXIMUM_SIZE = 10;

    // Spring injects the bound settings; the default instance keeps today's caches where the class is built without Spring.
    @Autowired(required = false)
    private ConfigCacheProperties cacheProperties = new ConfigCacheProperties();

    @Bean
    public Cache<String, List<PolicyConfig>> policyConfigCache() {
        return buildCache(cacheProperties.getPolicyConfig(), Ticker.systemTicker());
    }

    @Bean
    public Cache<String, List<ChannelConfig>> channelConfigCache() {
        return buildCache(cacheProperties.getChannelConfig(), Ticker.systemTicker());
    }

    static <V> Cache<String, V> buildCache(ConfigCacheProperties.Spec spec, Ticker ticker) {
        Caffeine<Object, Object> builder = Caffeine.newBuilder()
                .maximumSize(spec.getMaximumSize() != null ? spec.getMaximumSize() : DEFAULT_MAXIMUM_SIZE)
                .ticker(ticker);
        if (spec.getExpireAfterWrite() != null) {
            builder.expireAfterWrite(spec.getExpireAfterWrite());
        }
        return builder.build();
    }
```

Both beans keep their names and types; today's literal size 10 becomes the default of the size setting, and expiry is applied only when configured. The ticker parameter lets tests move time without waiting.

*Target `src/main/resources/application.yml`:1-27.*

```yaml
# Added under the ocrr block of application.yml; blank keeps today's 10-key caches without expiry.
ocrr:
  cache:
    policy-config:
      maximum-size: ${OCRR_CACHE_POLICY_CONFIG_MAXIMUM_SIZE:}
      expire-after-write: ${OCRR_CACHE_POLICY_CONFIG_EXPIRE_AFTER_WRITE:}
    channel-config:
      maximum-size: ${OCRR_CACHE_CHANNEL_CONFIG_MAXIMUM_SIZE:}
      expire-after-write: ${OCRR_CACHE_CHANNEL_CONFIG_EXPIRE_AFTER_WRITE:}
```

Exposes the four cache settings as deployment values without choosing numbers.

**Notes:** An expired entry is read again from Azure SQL, so during a database outage requests that a never-expiring entry would have answered start to fail; choose the bound with the application owner. Undo by unsetting the expiry settings.

**MSFT Reference:** [Cache-Aside pattern](https://learn.microsoft.com/azure/architecture/patterns/cache-aside)

---

#### P2-004: Cache-aside loads do not coalesce concurrent misses

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** On a cache miss, every concurrent request for the same key runs its own database query with up to 3 retries.

**What does this solve:** A burst of requests after startup or a cache clear issues one read per key instead of one per request, with the same results, errors, and caching.

**Impact:** After startup, a failed warm-up, or a manual eviction, concurrent requests for the same key each query the database and compete for the 10 pool connections.

**Recommended Fix:** Add a Reactor-based `SingleFlight` helper that shares one reference-counted in-flight read per key, drops the entry when the read ends or any caller gives up, and cancels the read when its last caller leaves; wrap both cache-aside reads with it.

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

*Target `src/main/java/com/safeway/ocrr/utils/SingleFlight.java` (new file).*

```java
package com.safeway.ocrr.utils;

import reactor.core.publisher.Mono;

import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentMap;
import java.util.concurrent.atomic.AtomicReference;
import java.util.function.Supplier;

/**
 * Lets concurrent callers that ask for the same key share one in-flight load. A finished load is forgotten at
 * once (caching stays the caller's job). The load keeps running only while at least one caller still waits:
 * when the last caller gives up, for example on a deadline, the database read is cancelled as it would be
 * without sharing. As soon as any caller gives up, the load is no longer offered to new callers, which start a
 * fresh load, so a stuck read is held only by the callers that joined it before that point.
 */
public final class SingleFlight<K, V> {

    private final ConcurrentMap<K, Mono<V>> inFlight = new ConcurrentHashMap<>();

    public Mono<V> load(K key, Supplier<Mono<V>> loader) {
        return Mono.defer(() -> {
            Mono<V> shared = inFlight.computeIfAbsent(key, k -> newLoad(k, loader));
            // Once any caller gives up, later callers start a fresh load instead of joining one that may be stuck.
            return shared.doOnCancel(() -> inFlight.remove(key, shared));
        });
    }

    private Mono<V> newLoad(K key, Supplier<Mono<V>> loader) {
        AtomicReference<Mono<V>> self = new AtomicReference<>();
        // publish().refCount(1) shares one subscription and cancels it when the last subscriber cancels.
        Mono<V> load = Mono.defer(loader)
                .doFinally(signal -> inFlight.remove(key, self.get()))
                .flux()
                .publish()
                .refCount(1)
                .singleOrEmpty();
        self.set(load);
        return load;
    }
}
```

Technology-neutral coalescing helper built only on Reactor, which the services already use. It shares the in-flight read, not the result: caching remains in the existing Caffeine caches. Reference-counted sharing keeps cancellation as today: when every waiting caller has given up (request deadline, client disconnect), the database read is cancelled and its connection released. A caller that gives up also takes the read out of the sharing map, so requests arriving after that start their own read instead of waiting on one that may be stuck.

*Target `src/main/java/com/safeway/ocrr/service/ChannelConfigService.java`:30-47.*

```java
import com.safeway.ocrr.utils.SingleFlight;
import reactor.core.publisher.Mono;

    private final SingleFlight<String, List<ChannelConfig>> channelLoads = new SingleFlight<>();

    private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {
        List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);
        if (cached != null && !cached.isEmpty()) {
            log.info("Cache hit for the key: {}", cacheKey);
            return Flux.fromIterable(cached);
        }
        // Only the sharing is new: concurrent misses for the same key wait for one read; read, retry and error mapping are unchanged.
        return channelLoads.load(cacheKey, () -> {
                    log.warn("channel-config: fetching from db for the key: {}", cacheKey);
                    return dbSupplier.get()
                            .collectList()
                            .doOnNext(list -> {
                                if (list != null && !list.isEmpty()) {
                                    channelConfigCache.put(cacheKey, list);
                                }
                            })
                            .flatMap(list -> list.isEmpty()
                                    ? Mono.<List<ChannelConfig>>error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND))
                                    : Mono.just(list))
                            .retryWhen(databaseResilience.retry())
                            .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
                })
                .flatMapMany(Flux::fromIterable);
    }
```

Includes the configurable retry introduced for the database deadlines. The read now emits the whole list once (Mono) so it can be shared; the same exceptions, messages and retries apply.

*Target `src/main/java/com/safeway/ocrr/service/PolicyConfigService.java`:32-49.*

```java
import com.safeway.ocrr.utils.SingleFlight;
import reactor.core.publisher.Mono;

    private final SingleFlight<String, List<PolicyConfig>> policyLoads = new SingleFlight<>();

    private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {
        List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);
        if (cached != null && !cached.isEmpty()) {
            log.info("Cache hit for the key {}", cacheKey);
            return Flux.fromIterable(cached);
        }
        // Only the sharing is new: concurrent misses for the same key wait for one read; read, retry and error mapping are unchanged.
        return policyLoads.load(cacheKey, () -> {
                    log.warn("policy-config: fetching from db for the key: {}", cacheKey);
                    return dbSupplier.get()
                            .collectList()
                            .doOnNext(list -> {
                                if (!CollectionUtils.isEmpty(list)) {
                                    policyConfigCache.put(cacheKey, list);
                                }
                            })
                            .flatMap(list -> list.isEmpty()
                                    ? Mono.<List<PolicyConfig>>error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND))
                                    : Mono.just(list))
                            .retryWhen(databaseResilience.retry())
                            .onErrorMap(throwable -> throwable instanceof NoPolicyConfigException
                                    ? throwable
                                    : new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND, throwable));
                })
                .flatMapMany(Flux::fromIterable);
    }
```

Includes the configurable retry and the cause-preserving error mapping introduced for the database deadlines and the error contract; only the sharing is new.

**Notes:** A caller that gives up while others still wait does not cancel the shared read, so all callers on a stuck read fail together where today only one request fails. Keep the forget-on-cancel step together with the reference counting, otherwise new requests can join a read that never completes. Undo by removing the helper and restoring the direct reads.

**MSFT Reference:** [Cache-Aside pattern](https://learn.microsoft.com/azure/architecture/patterns/cache-aside)

### Security / Configuration Hygiene

#### P2-005: Database credentials are committed in the local-profile configuration file

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** The local-profile configuration commits literal database username and password values, and the file ships inside the application jar.

**What does this solve:** The repository and the jar no longer carry usable database credentials, and a build test stops literal credentials from being committed again.

**Impact:** Anyone with repository or artifact access can read working credentials for the development database server.

**Recommended Fix:** Read the local-profile credentials from `OCRR_LOCAL_DB_USERNAME` and `OCRR_LOCAL_DB_PASSWORD` with no default, add a build test that rejects literal usernames or passwords in packaged configuration, and rotate the exposed credentials.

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

Keeps the file's one-space indentation under db. No default is given, so a local run without the variables fails at startup instead of using a committed value.

**Notes:** Removing the values does not remove them from history or earlier builds, so the database owner must rotate them. Local runs fail at startup until developers set both variables. Never undo by restoring the literal values; restore at most a placeholder reference.

**MSFT Reference:** [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices)

## P3 — Code Consistency (Non-Resiliency) (1)

### Observability

#### P3-001: Logs and telemetry carry no region or instance identity

**Priority: P3 - Code Consistency**

**Resiliency Related:** No

**Issue:** Logs and meters carry no region or instance identity; no logging pattern, MDC field, or meter tag adds one.

**What does this solve:** Logs and metrics from the two regions, and logs from each pod, can be told apart by the application's own telemetry after a regional switchover.

**Impact:** After a switchover between West US 2 and West US, the application's own logs and metrics cannot show which region or pod served a request, which slows incident analysis.

**Recommended Fix:** Bind `ocrr.telemetry.region` from `OCRR_REGION` and `ocrr.telemetry.instance` from `HOSTNAME`, tag every meter with the region when set, and append region and instance to the log level pattern only when set.

**File:** `src/main/resources/application.yml`:1-27

```yaml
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

**Fix:**

*Target `src/main/java/com/safeway/ocrr/config/TelemetryConfig.java` (new file).*

```java
package com.safeway.ocrr.config;

import io.micrometer.core.instrument.Tags;
import io.micrometer.core.instrument.config.MeterFilter;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.util.StringUtils;

@Configuration
public class TelemetryConfig {

    /** Adds the deployment region to every meter; without a region the filter leaves meters unchanged. */
    @Bean
    public MeterFilter regionTagMeterFilter(@Value("${ocrr.telemetry.region:}") String region) {
        if (StringUtils.hasText(region)) {
            return MeterFilter.commonTags(Tags.of("region", region));
        }
        // A filter with only default methods neither renames nor accepts or denies meters.
        return new MeterFilter() {
        };
    }
}
```

Spring Boot applies MeterFilter beans to every meter registry. The no-region branch returns a neutral filter rather than MeterFilter.accept(), which would override deny filters configured elsewhere. Instance identity is left to the scrape target labels and the log pattern to keep metric cardinality bounded.

*Target `src/main/resources/application.yml`:1-27.*

```yaml
# Added at the root of application.yml.
ocrr:
  telemetry:
    region: ${OCRR_REGION:}
    instance: ${HOSTNAME:}
logging:
  pattern:
    # Each %replace removes its own "key=" when the value is blank, so with both unset the pattern renders as %5p.
    level: "%replace(%replace(%5p region=${ocrr.telemetry.region:}){' region=$', ''} instance=${ocrr.telemetry.instance:}){' instance=$', ''}"
```

Region and instance come only from the deployment (OCRR_REGION, and HOSTNAME which Kubernetes sets to the pod name); nothing is hard-coded. Precedence basis: Config Server values for logging.pattern.level or ocrr.telemetry.* would override these repository values.

**Notes:** Keep the region tag to one value per deployment and leave instance identity out of meter tags so metric cardinality stays bounded. A logging configuration supplied by the internal library or the Config Server could override the level pattern, while the meter tag still applies. With both values blank the log format is unchanged, so undo by blanking them.

**MSFT Reference:** [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy)

[Back to Top](#table-of-contents)

# 4. Repository and IaC Evidence Gap Analysis

## Available to review

| Repository-visible configuration | Current evidence | Application resiliency interpretation | Related findings |
|---|---|---|---|
| `application.yml` and `bootstrap.yml` health, probe, and shutdown settings | No `management.*`, `server.shutdown`, or `spring.lifecycle.*` key; Spring Boot 3.5 defaults apply: only the health endpoint is exposed, liveness and readiness groups exist only when Kubernetes is detected or a probes setting is present and hold availability state only, and web server shutdown is graceful with a 30-second shutdown phase | Liveness and readiness do not depend on Azure SQL or the Config Server; the probe groups are implicit, and the aggregate health endpoint includes the database check | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Health endpoint location: `server.port` and `spring.webflux.base-path` | `application.yml` sets port 7878 while `bootstrap.yml` sets `${SERVER_PORT:8080}`, and the health path sits under `${APP_CONTEXT_PATH:/}` | The probe port and path the platform must use cannot be fixed from the repository alone | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Database health check: `R2dbcConfig.r2dbcHealthIndicator` | Blocking indicator running `SELECT 1` with `block()` and no timeout; its bean name makes Spring Boot's own R2DBC health check back off; part of aggregate health, not of liveness or readiness | A database stall holds a shared thread and a pool connection per health call, and the aggregate health response does not complete | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler), [P2-001](#p2-001-database-failure-deadline-health-and-shutdown-behavior-is-not-tested) |
| Connection pool and database reads: `R2dbcConfig` and the cohort, channel, and policy services | Pool of 1 initial and 10 maximum connections, 20-minute idle and 30-minute lifetime, 5-second acquire and 10-second create bounds, no validation query; a hard-coded 5-second deadline on the eligibility path only; message-based retry classification | Stale connections survive a failover, most reads have no deadline, and many failover errors are not retried | [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule), [P1-004](#p1-004-transient-sql-failures-are-classified-by-message-text-and-ignore-r2dbc-transient-and-timeout-types), [P1-005](#p1-005-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Cohort fallback and error mapping: `CustomerCohortService` and `GlobalExceptionHandler` | Any cohort lookup error returns the default cohort as success; configuration lookup failures and unhandled errors answer 500 | Database failures are hidden from callers or reported as missing configuration | [P1-002](#p1-002-cohort-lookup-turns-any-database-failure-into-a-successful-default-cohort-used-for-eligibility-decisions), [P2-002](#p2-002-database-outages-and-timeouts-are-reported-as-missing-configuration-or-unmapped-server-errors) |
| Startup configuration: `bootstrap.yml` | Config Server address defaults to a development West US host; no fail-fast, retry, or explicit request timeouts | A missing endpoint variable loads development configuration, and an unreachable Config Server ends in a later database bean failure | [P1-006](#p1-006-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration) |
| Caches: `CacheConfig`, `ChannelConfigService`, and `PolicyConfigService` | Two Caffeine caches of size 10 with no expiry; cache-aside reads without a shared in-flight load | Outdated rules persist per pod, and concurrent misses each query the database | [P2-003](#p2-003-configuration-caches-never-expire-and-their-size-is-hard-coded), [P2-004](#p2-004-cache-aside-loads-do-not-coalesce-concurrent-misses) |
| Local profile: `application-local.yml` | Literal development database username and password, and a development server URL with certificate trust enabled, scoped to the local profile | Working credentials ship in the repository and the jar; the local server settings are not the production connection | [P2-005](#p2-005-database-credentials-are-committed-in-the-local-profile-configuration-file) |
| Telemetry: `application.yml` logging and meters | No logging pattern, MDC field, or meter tag; the Prometheus meter registry is on the classpath with no meter recorded by the application | Telemetry cannot show which region or pod served a request | [P3-001](#p3-001-logs-and-telemetry-carry-no-region-or-instance-identity) |
| Tests under `src/test` | Six unit test classes with 89 test methods and mocked collaborators, two of them JUnit 4 classes without a vintage engine; no Spring context, database, health, startup, or shutdown test | Failover, recovery, and probe behavior cannot be verified before release | [P2-001](#p2-001-database-failure-deadline-health-and-shutdown-behavior-is-not-tested) |
| `Dockerfile`, `.github/workflows/`, and the `Actionsfile/` per-environment files | Present in the repository but outside the assessed areas; none contains a probe definition, and the deployment parameter files reference externally owned deployment values | Container entrypoint and signal handling, pipelines, and per-environment deployment parameters were not reviewed | — |

## Resolved via local configuration equivalent

| Source ID | Application name, profiles, and label | Mirror path and provenance | Fingerprint | Keys resolved | Related findings |
|---|---|---|---|---|---|
| Production configuration source | `ocrr-refund-qualification`, profile `prod` (to be confirmed by the customer), label not provided | No local mirror supplied; the Config Server was not queried | Not computed (no file supplied) | None; every key this source delivers is unresolved | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler), [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule), [P1-005](#p1-005-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation), [P1-006](#p1-006-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration), [P3-001](#p3-001-logs-and-telemetry-carry-no-region-or-instance-identity) |

Because no mirror was supplied, the production database connection and credentials and any health, probe, shutdown, pool, or logging values that the Config Server delivers remain unverified. Delivered values override the repository values shown in this report.

## Not available or externally owned

| External evidence or configuration | Needed to validate | Related findings or assumptions |
|---|---|---|
| Kubernetes liveness, readiness, and startup probe definitions per region: paths, port, thresholds, and timeouts | That probes target the liveness and readiness group paths under the effective port and base path rather than the aggregate health endpoint, and that probe timeouts exceed the database health timeout | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) |
| Pod termination grace period and preStop hook per region | That the grace period covers the web server's 30-second graceful shutdown phase so in-flight eligibility requests complete | Framework default graceful shutdown applies |
| Production configuration delivered by the Config Server: `db.url`, `db.username`, `db.password`, `management.*`, `server.shutdown`, `spring.lifecycle.*`, pool, and logging keys | The effective database endpoint and driver options, health exposure and probe groups, shutdown mode, pool bounds, and log pattern, all of which override the repository | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler), [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule), [P1-005](#p1-005-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation), [P1-006](#p1-006-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration), [P3-001](#p3-001-logs-and-telemetry-carry-no-region-or-instance-identity) |
| Production database connection string: failover-group listener or server-specific host, and TLS options | Whether production connects through the failover-group read-write listener, which pool validation needs in order to follow a failover; the customer has stated that production uses server-specific hosts, which the repository cannot confirm | [P1-005](#p1-005-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Azure SQL failover group: listener DNS name, database membership, and failover policy | That a failover group exists for the target regions and that its listener is the endpoint the application reaches | [P1-004](#p1-004-transient-sql-failures-are-classified-by-message-text-and-ignore-r2dbc-transient-and-timeout-types), [P1-005](#p1-005-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Runtime `SERVER_PORT`, `APP_CONTEXT_PATH`, `CONFIG_SERVER_ENDPOINT`, active profile, and Kubernetes service variables | The effective health URL, which Config Server and profile are used, and whether Spring Boot creates the probe groups today | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler), [P1-006](#p1-006-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration) |
| Contents of the internal `ocrr-common-core` library | Health contributors, filters, logging configuration, or exception handlers it adds, and that full-application tests start with it | [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler), [P2-001](#p2-001-database-failure-deadline-health-and-shutdown-behavior-is-not-tested), [P3-001](#p3-001-logs-and-telemetry-carry-no-region-or-instance-identity) |
| Resolved Spring Boot and Spring Cloud versions in the build | That the declared Spring Boot 3.5.3 and Config client 4.1.1 behave like the versions on which health, binding, and bootstrap defaults were checked | [P1-006](#p1-006-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration), [P2-001](#p2-001-database-failure-deadline-health-and-shutdown-behavior-is-not-tested) |
| Inbound ingress path and caller timeout budgets: Azure API Management, Application Gateway, or global load balancer | Deadline and retry values that fit inside caller and gateway timeouts, and how traffic is withdrawn from the active region | [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule) |
| Connection pool close at shutdown and background eviction at runtime | That the pool closes its connections when the application stops and evicts idle connections as configured | [P1-005](#p1-005-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) |
| Container entrypoint, JVM options, and base image | That the termination signal reaches the JVM so graceful shutdown runs, and that memory settings are container-aware | No related finding |
| Istio service mesh use and sidecar ordering | Whether a sidecar affects database connections at startup and during termination | Mesh use is unconfirmed |

Absence of this evidence is an open validation item, not infrastructure noncompliance.

[Back to Top](#table-of-contents)

# 5. Full Finding Matrix

| ID | Priority | Category | Finding | Remediated with |
|---|---|---|---|---|
| [P1-001](#p1-001-custom-azure-sql-health-indicator-blocks-without-a-deadline-on-the-shared-scheduler) | P1 | Health Probes / GLB Readiness | Custom Azure SQL health indicator blocks without a deadline on the shared scheduler | — |
| [P1-002](#p1-002-cohort-lookup-turns-any-database-failure-into-a-successful-default-cohort-used-for-eligibility-decisions) | P1 | Failure Handling / Fallback Visibility | Cohort lookup turns any database failure into a successful default cohort used for eligibility decisions | — |
| [P1-003](#p1-003-database-operation-deadlines-are-partial-hard-coded-and-inconsistent-with-the-retry-schedule) | P1 | Resilience Patterns / Connection Management | Database operation deadlines are partial, hard-coded and inconsistent with the retry schedule | — |
| [P1-004](#p1-004-transient-sql-failures-are-classified-by-message-text-and-ignore-r2dbc-transient-and-timeout-types) | P1 | Resilience Patterns / Connection Management | Transient SQL failures are classified by message text and ignore R2DBC transient and timeout types | — |
| [P1-005](#p1-005-r2dbc-pool-keeps-stale-connections-eligible-after-failover-because-it-performs-no-remote-validation) | P1 | Resilience Patterns / Connection Management | R2DBC pool keeps stale connections eligible after failover because it performs no remote validation | — |
| [P1-006](#p1-006-config-server-bootstrap-defaults-to-a-dev-westus-host-and-has-no-fail-fast-or-retry-configuration) | P1 | Config Server / Startup Configuration | Config Server bootstrap defaults to a dev westus host and has no fail-fast or retry configuration | — |
| [P2-001](#p2-001-database-failure-deadline-health-and-shutdown-behavior-is-not-tested) | P2 | Testing / Failure Verification | Database failure, deadline, health and shutdown behavior is not tested | — |
| [P2-002](#p2-002-database-outages-and-timeouts-are-reported-as-missing-configuration-or-unmapped-server-errors) | P2 | Failure Handling / Error Responses | Database outages and timeouts are reported as missing configuration or unmapped server errors | — |
| [P2-003](#p2-003-configuration-caches-never-expire-and-their-size-is-hard-coded) | P2 | Caching / State Consistency | Configuration caches never expire and their size is hard-coded | — |
| [P2-004](#p2-004-cache-aside-loads-do-not-coalesce-concurrent-misses) | P2 | Caching / State Consistency | Cache-aside loads do not coalesce concurrent misses | — |
| [P2-005](#p2-005-database-credentials-are-committed-in-the-local-profile-configuration-file) | P2 | Security / Configuration Hygiene | Database credentials are committed in the local-profile configuration file | — |
| [P3-001](#p3-001-logs-and-telemetry-carry-no-region-or-instance-identity) | P3 | Observability | Logs and telemetry carry no region or instance identity | — |

[Back to Top](#table-of-contents)

# 6. Standards Alignment

Each finding is mapped to the Microsoft guidance that best matches the behavior it addresses. Status reflects the current repository behavior.

| Pattern | Status | Findings |
|---|---|---|
| [API design best practices](https://learn.microsoft.com/azure/architecture/best-practices/api-design) | Misconfigured (database outages, deadline expiry, and invalid input all answer 500) | P2-002 |
| [Cache-Aside pattern](https://learn.microsoft.com/azure/architecture/patterns/cache-aside) | Partial (cache-aside reads exist, but entries never expire and concurrent misses are not coalesced) | P2-003, P2-004 |
| [Failure mode analysis (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/failure-mode-analysis) | Not Implemented | P2-001 |
| [Handle transient faults (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/handle-transient-faults) | Partial (connection acquisition is retried, but stale connections are not validated after a failover) | P1-005 |
| [Health Endpoint Monitoring pattern](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring) | Misconfigured (the database health check blocks a shared thread without a time limit) | P1-001 |
| [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices) | Misconfigured (database credentials are committed in the local-profile configuration) | P2-005 |
| [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy) | Partial (default-cohort fallbacks and region and instance identity are not reported) | P1-002, P3-001 |
| [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry) | Misconfigured (retries are classified by message text and do not fit inside the hard-coded deadline) | P1-003, P1-004 |
| [Transient fault handling best practices](https://learn.microsoft.com/azure/architecture/best-practices/transient-faults) | Not Implemented | P1-006 |

[Back to Top](#table-of-contents)
