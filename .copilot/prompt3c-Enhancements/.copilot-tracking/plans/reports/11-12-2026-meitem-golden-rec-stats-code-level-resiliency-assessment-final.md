# Code-Level Resiliency Assessment

**MSP Golden Record Dashboard**

**Assessment Date:** 2026-11-12

**Repo Scope:** meitem-golden-rec-stats

**Current Deployment:** Active-standby; West US primary (active), East US disaster recovery (standby); same application artifact in both regions.

**Target Deployment:** Active-active; West US 2 and West US both active with multi-active traffic; same application artifact in both regions.

## Table of Contents

- [1. Assessment Overview](#1-assessment-overview)
- [2. Resiliency-Focused Recommendations](#2-resiliency-focused-recommendations)
- [3. Non-Resiliency-Focused Recommendations](#3-non-resiliency-focused-recommendations)
- [4. Repository and IaC Evidence Gap Analysis](#4-repository-and-iac-evidence-gap-analysis)
- [5. Full Finding Matrix](#5-full-finding-matrix)
- [6. Standards Alignment](#6-standards-alignment)

# 1. Assessment Overview

This Spring Boot web application provides a FreeMarker UI and REST APIs for monitoring, searching, and managing golden record data across MSP, SIMS, and ODS. It reads and edits golden item records, user profiles, and HTTP sessions in two MongoDB Atlas databases, consumes the MEITEM-GOLDEN-RECORD Kafka topic to report publish statistics without producing messages, proxies publish and enrichment requests to remote services, optionally queries IBM Db2 (SIMS), and sends email reports over SMTP.

This assessment evaluates whether the application code and configuration are ready for the approved active-active target: West US 2 and West US both serving traffic, MongoDB Atlas Global Cluster zones in which each region owns the records it creates, and an independent Kafka cluster in each region. Health checks and probes received particular attention: of 65 health, probe, shutdown, and traffic-eligibility controls, 18 are not met, 11 are met, 4 need deployment evidence, and 32 do not apply, 22 of them because they belong to services or deployment areas outside this assessment. Liveness correctly depends on no external service, but readiness ignores MongoDB, long request work outlives the shutdown drain, stalled Kafka consumers raise no signal, and the attribute mapping never recovers from a failed startup load. Deployed Kubernetes probe and termination settings, deployment-time configuration values, and the deployed Atlas and Kafka topology were not available and were not verified.

- **Stack and runtime:** Java 17 and Spring Boot 3.4.13 servlet web with FreeMarker views, Spring Data MongoDB with Spring Session, plain Kafka consumer and admin clients, three `RestClient` clients, Spring Mail, and optional JDBC for IBM Db2, built with Gradle; containers on AKS.
- **Assessment basis:** Application code and application configuration assessed; container build, CI/CD pipelines, deployment configuration, front end, infrastructure as code, and deployed infrastructure not assessed.
- **Coverage:** 1 master and 5 dependency standards, 206 control results (35 compliant, 72 non-compliant, 20 not assessed, 79 not applicable), 18 verified and 0 conditional findings; confirmed dependencies are MongoDB Atlas (golden record and MEITEM source databases), Confluent Kafka (consumer and admin client), three outbound HTTP services, SMTP mail, IBM Db2 (off by default), and the JVM runtime.
- **Operating scenario:** Kafka independent regional active-active (approved): one Kafka cluster per region with no stretched cluster and both regions processing, where this service only consumes topics to report statistics and keeps no Kafka-backed state; MongoDB Atlas Global Cluster holds the authoritative state, with one writable primary per shard in each regional zone and each record owned by the region that creates it. Describes application behavior only; deployed Kafka and Atlas topology was not validated.

## Shared Service Assessment Scope

| Shared service | Repository usage | Assessment scope | Scope owner | Rationale |
|---|---|---|---|---|
| MongoDB Atlas | Used in production code and configuration (golden record and MEITEM source databases, and the HTTP session store) | In scope | Application architecture | Assessed in this review |
| Confluent Kafka | Used in production code as a consumer and admin client only; no producer | In scope | Application architecture | Assessed in this review |
| AKS and Istio | Declared runtime platform; no platform or mesh configuration in the assessed areas | In scope | Application architecture | Assessed for controls the repository can demonstrate |
| IBM Db2 (SIMS) | Used in production code for one read-only query when a setting that is off by default enables it | Not declared | Not provided | Dependency-specific controls not assessed because no assessment standard covers this service |
| SMTP mail relay | Used in production code to send report emails | Not declared | Not provided | Dependency-specific controls not assessed because no assessment standard covers this service |
| Azure Blob Storage | Settings appear only in test configuration and are not read by production code | Out of scope | Application architecture | Not used by production code |
| Azure Key Vault | Not used; secrets come from environment variables | Out of scope | Application architecture | Not used by this service |
| Azure API Management | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Application Gateway and global load balancer | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Functions | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Managed Redis | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure SQL | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Cosmos DB | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| DSE Cassandra | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Event Hubs | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Database for PostgreSQL | Not used in the repository | Out of scope | Application architecture | Not used by this service |

## Approved Azure Shared Services Reference Architectures

| Azure Shared Service | Architecture Title | Reference | Approval Status | Version |
|---|---|---|---|---|
| Azure Kubernetes Service (AKS) | Ecommerce Architecture Design - AKS and Istio v1.0 | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Container%20Platform/Design/Albertsons%20Architecture%20Design_AKS%20and%20Istio_v1.0.docx?d=w97c0edfea59d466e80af843958d95c5c&csf=1&web=1&e=7UJSQS) | Approved (final) | v1.0 |
| Kafka | Approved Ecommerce Region Resiliency - Kafka Multi-Region | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Integration%20Platform/Kafka/Approved_Albertsons_RegionResiliency_Kafka-MultiRegion.docx?d=w08142308135244de855f4dab4c49ca2d&csf=1&web=1&e=kueuJ9) | Approved (final) | Not provided |

This table lists the reference architectures applicable to this assessment. A service absent from the table was not evidenced within the enabled assessment domains; its absence does not show that the service is absent from the deployed environment.

## Summary Findings Table

| Priority | Section | Confirmed count | Description |
|---|---|---|---|
| P0 | Resiliency | 1 | Readiness that ignores the availability of MongoDB and the optional Db2 database. |
| P1 | Resiliency | 5 | Dependency work on shared request threads without bulkheads, long request work cut at termination, default write and read concerns, a startup attribute mapping that never recovers, and unbounded in-memory results. |
| P2 | Resiliency | 6 | Outbound calls without deadlines or token recovery, MongoDB operations without time limits, repeats without operation identity, Kafka consumer failure without an alertable signal, telemetry without region, correlation, or database metrics, and no automated tests of readiness, shutdown, timeout, replay, or election behavior. |
| P2 | Non-Resiliency | 6 | Lost updates and duplicate accounts under concurrency, committed database credentials, unauthenticated state-changing APIs, password data in sessions, configuration keys that never bind, and library versions outside the Spring Boot line. |
| **Total** |  | **18** |  |

## Illustrative-Code Notice

> **IMPORTANT:** Hard numbers used for retry counts, timeout settings, interval timings, thread-pool sizes, cache duration, health thresholds, and circuit-breaker settings are examples unless the authoritative plan identifies an approved value. These values must be externally configurable and coordinated with application, mesh, gateway, and load-balancer budgets. All code snippets are illustrative proposals, not applied or prescriptive patches.

[Back to Top](#table-of-contents)

# 2. Resiliency-Focused Recommendations

## P0 — Critical Resiliency Risks (1)

### Health Probes / GLB Readiness

#### P0-001: Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready

**Priority: P0 - Critical Resiliency Risks**

**Resiliency Related:** Yes

**Issue:** Readiness and liveness groups contain only framework availability state, so readiness stays UP while a pod cannot select a MongoDB server.

**What does this solve:** Pods that cannot reach either MongoDB database, or the SIMS Db2 database where it is enabled, stop receiving traffic and receive it again when the database returns, while liveness never restarts pods because of a database outage. Only Spring Boot's own health contributors and health groups are used.

**Resiliency Impact:** During an Atlas zone primary election or regional partition, every pod keeps reporting ready, so Kubernetes and regional routing keep sending item, statistics, login, and session requests to pods that can only fail or hang.

**Recommended Fix:** Use only Spring Boot's built-in health support: enable the liveness and readiness groups through `management.endpoint.health.probes.enabled`, keep the built-in MongoDB and DataSource contributors on with `management.health.mongo.enabled` and `management.health.db.enabled`, declare liveness as `livenessState` and readiness as `readinessState`, `mongo` and `db`, and turn off group-membership validation so `db` can be named while Db2 is disabled.

**File:** `src/main/resources/application.yml`:107-111

```yaml
  health:
    diskspace:
      enabled: false
    probes:
      enabled: true
```

**File:** `src/main/resources/application.yml`:90-93

```yaml
    web:
      exposure:
        include: [ 'health', 'info', 'prometheus','metrics' ]
      base-path: /management
```

**File:** `src/main/resources/application.yml`:94-103

```yaml
    health:
      show-details: always
      diskspace:
        enabled: false
      status:
        http-mapping:
          UP: 200
          UNKNOWN: 400
          DOWN: 500
          OUT_OF_SERVICE: 503
```

**Fix:**

*Target `src/main/resources/application.yml`:107-111.*

```yaml
# Merge into the existing management: mapping; do not add a second top-level key.
# Replaces the management.health block at lines 107-111. The configuration cleanup (P2-011) sets
# management.endpoint.health.probes.enabled to the same value; keep one copy of the key.
management:
  endpoint:
    health:
      probes:
        enabled: true
      # The db contributor exists only when simsdb2.enabled is true. Without this, a readiness group that
      # names db fails startup in every environment where Db2 is off.
      validate-group-membership: false
      group:
        liveness:
          include: livenessState
        readiness:
          include: readinessState,mongo,db
  health:
    diskspace:
      enabled: false
    mongo:
      enabled: true
    db:
      enabled: true
```

Enables the liveness and readiness health groups through the bound `management.endpoint.health.probes.enabled` key in place of the deprecated `management.health.probes.enabled` alias. Readiness is built only from health contributors that Spring Boot already registers:

- `mongo`: Spring Boot registers its MongoDB health contributor because the application defines `MongoTemplate` beans. Excluding `MongoAutoConfiguration` and `MongoDataAutoConfiguration` does not prevent this, because the contributor depends on the template beans, not on those auto-configurations. With two templates the contributor is a composite of `meitemGoldenrecordMongoTemplate` and `meitemDevMongoTemplate`, and each runs the `hello` command through its own template. Readiness therefore covers the golden record database, which also holds the HTTP sessions and user profiles, and the MEITEM source database.
- `db`: Spring Boot registers its DataSource health contributor only when the `simsDb2DataSource` bean exists, that is, when `simsdb2.enabled` is true. The contributor validates a Db2 connection on each check. Where Db2 is off, the readiness group has no `db` member and behaves as `readinessState` plus `mongo`.
- Liveness keeps only `livenessState`, so no database outage restarts a pod. Mail, Kafka and outbound HTTP stay out of both groups. The aggregate `/management/health` endpoint keeps reporting every contributor, as it does today.

`management.health.mongo.enabled` and `management.health.db.enabled` are already true by default. Stating them makes the readiness dependency explicit and gives each environment one property to remove a database from readiness without a code change. No Java code, custom health indicator or additional MongoDB client is added.

**Notes:** The MongoDB check runs through the business templates, so it inherits their client bounds: up to the 30-second server selection wait, and no socket read limit until [P2-002](#p2-002-mongodb-operations-have-no-socket-read-operation-or-query-time-limit-and-configuration-cannot-add-one) adds one. A slow check holds the health request for that long. Readiness drops when either MongoDB database, or an enabled Db2, is unreachable, including during an Atlas election that outlasts server selection. Db2 serves only the division expansion views, so set `management.health.db.enabled: false` in any environment where a Db2 outage should not remove pods from traffic. The `db` check runs on `DriverManagerDataSource`, which has no pool, so every check opens a new Db2 connection. Turning off group-membership validation also stops startup from catching a misspelled group member, so keep the include lists exactly as shown. A database outage across a whole region makes every pod there unready, so regional routing must then shift traffic to the other region. Undo by restoring `include: readinessState` for the readiness group.

**MSFT Reference:** [Health Endpoint Monitoring pattern](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring)

## P1 — High Priority Resiliency (5)

### Resilience Patterns / Connection Management

#### P1-001: Dependency work runs on Tomcat request threads with no bulkhead, concurrency limit or circuit breaker

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Outbound HTTP, SMTP, per-request Kafka debug consumers, and admin calls run on Tomcat request threads with no concurrency limit, bulkhead, or circuit breaker.

**What does this solve:** Bounds how many request threads each heavy dependency path can hold, so one degraded dependency or a burst of debug or export requests cannot exhaust a pod's request capacity, and, once agreed, a breaker stops calls on a Kafka or email path that keeps failing.

**Resiliency Impact:** When a dependency degrades or debug and report requests burst, calls pile up on the shared request pool, starving unrelated item, statistics, and login requests, while per-request Kafka consumers multiply broker load during a cluster disturbance.

**Recommended Fix:** Add a `DependencyGate` contract with a non-waiting semaphore implementation and per-kind limits from `goldenrecord.limits` (blank admits everything); once agreed, refuse excess Kafka debug and email requests with HTTP 503 and add Resilience4j breakers and bulkheads that refuse those paths the same way.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java`:188-222

```java
    @GetMapping("/debug/image-change-item-messages")
    @Operation(summary = "Debug raw Kafka messages for itemId",
            description = "Returns raw Kafka messages in the last 7 days for the given itemId that match image-change criteria per topic")
    public ResponseEntity<?> getDebugImageChangeItemMessages(
            @RequestParam String itemId,
            @RequestParam(defaultValue = "5") int limit,
            @RequestParam(defaultValue = "true") boolean imageChangeOnly) {
        if (itemId == null || itemId.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("error", "itemId parameter is required"));
        }

        int safeLimit = Math.max(1, Math.min(limit, 20));
        try {
            List<Map<String, Object>> matches = kafkaMessageCountService
                    .findItemMessagesFromKafkaLast7Days(itemId, safeLimit, imageChangeOnly);

            ZonedDateTime now = ZonedDateTime.now(PACIFIC);
            ZonedDateTime start = now.minusDays(7);
            DateTimeFormatter rangeFmt = DateTimeFormatter.ofPattern("MMM d, h:mm a z");

            Map<String, Object> response = new LinkedHashMap<>();
            response.put("itemId", itemId);
            response.put("windowDays", 7);
            response.put("windowStart", start.format(rangeFmt));
            response.put("windowEnd", now.format(rangeFmt));
            response.put("imageChangeOnly", imageChangeOnly);
            response.put("count", matches.size());
            response.put("messages", matches);
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            logger.error("Failed to fetch debug messages for itemId '{}': {}", itemId, e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Failed to fetch debug messages: " + e.getMessage()));
        }
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:451-473

```java
    public List<Map<String, Object>> findItemMessagesFromKafkaLast7Days(String itemId, int limit, boolean imageChangeOnly) throws Exception {
        long startMs = System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7);
        List<Map<String, Object>> out = new ArrayList<>();
        if (itemId == null || itemId.isBlank() || limit <= 0) return out;

        for (String topicName : WATCH_TOPICS) {
            if (out.size() >= limit) break;
            try (KafkaConsumer<String, String> consumer = new KafkaConsumer<>(buildConsumerProps())) {
                List<TopicPartition> partitions = resolvePartitions(topicName);
                consumer.assign(partitions);

                Map<TopicPartition, Long> query = new HashMap<>();
                for (TopicPartition tp : partitions) query.put(tp, startMs);
                Map<TopicPartition, org.apache.kafka.clients.consumer.OffsetAndTimestamp> starts =
                        consumer.offsetsForTimes(query, Duration.ofSeconds(30));

                for (TopicPartition tp : partitions) {
                    var oat = starts.get(tp);
                    if (oat == null) consumer.seekToEnd(List.of(tp));
                    else consumer.seek(tp, oat.offset());
                }

                Map<TopicPartition, Long> endOffsets = consumer.endOffsets(partitions, Duration.ofSeconds(30));
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java`:100-141

```java
        while (true) {
            Map<String, Object> chunkResp = goldenItemRecordService.getHealthClaimsChunkAfter(upcFilter, groupCode, hasLiData, source, cursor, chunkSizeUpcs);
            @SuppressWarnings("unchecked")
            List<Map<String, Object>> chunk = (List<Map<String, Object>>) chunkResp.getOrDefault("items", Collections.emptyList());
            if (chunk.isEmpty()) break;
            partNum++;

            String csv = buildHealthClaimsCsv(chunk);
            byte[] csvBytes = csv.getBytes(StandardCharsets.UTF_8);

            int startIdx = upcsSent + 1;
            int endIdx   = upcsSent + chunk.size();
            String filename = "health-claims-" + stamp + "-part-"
                    + String.format("%03d", partNum)
                    + (totalChunks > 0 ? "-of-" + String.format("%03d", totalChunks) : "")
                    + ".csv";

            String subject = "MSP Golden Record — Health Claims Export — Part "
                    + partNum + (totalChunks > 0 ? " of " + totalChunks : "")
                    + " (UPCs " + startIdx + "–" + endIdx + ")";
            String html = buildHealthClaimsChunkEmailBody(partNum, totalChunks, startIdx, endIdx,
                    chunk.size(), upcFilter, asOf, filename);

            MimeMessage message = mailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(message, true, "UTF-8");
            helper.setFrom(fromAddress);
            helper.setTo(emails.toArray(new String[0]));
            helper.setSubject(subject);
            helper.setText(html, true);
            helper.addAttachment(filename, new ByteArrayResource(csvBytes), "text/csv");

            mailSender.send(message);
            sentChunks++;
            upcsSent += chunk.size();
            log.info("Health Claims chunk {} sent ({} UPCs, {} bytes) to {}",
                    partNum, chunk.size(), csvBytes.length, emails);

            Boolean hasMore = (Boolean) chunkResp.get("hasMore");
            cursor = (String) chunkResp.get("lastId");
            if (hasMore == null || !hasMore || cursor == null) break;
            if (partNum >= 1000) break; // safety
        }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java`:39-80

```java
    @GetMapping("/message-count")
    @Operation(summary = "Get message count for a Kafka topic",
               description = "Returns the number of messages published to the topic from 6AM to 5PM Pacific time today")
    @ApiResponses({
            @ApiResponse(responseCode = "200", description = "Message count retrieved successfully"),
            @ApiResponse(responseCode = "400", description = "Invalid topic name"),
            @ApiResponse(responseCode = "500", description = "Failed to connect to Kafka or retrieve offsets")
    })
    public ResponseEntity<?> getMessageCount(
            @Parameter(description = "Kafka topic name", example = "MEITEM-goldenpublish-cdc")
            @RequestParam String topic) {

        if (topic == null || topic.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("error", "topic parameter is required"));
        }

        try {
            LocalDate today = LocalDate.now(PACIFIC);
            ZonedDateTime windowStart = today.atTime(6, 0).atZone(PACIFIC);
            ZonedDateTime windowEnd   = today.atTime(17, 0).atZone(PACIFIC);

            long startMs = windowStart.toInstant().toEpochMilli();
            long endMs   = Math.min(windowEnd.toInstant().toEpochMilli(), System.currentTimeMillis());

            long count = kafkaMessageCountService.getMessageCountForTimeRange(topic, startMs, endMs);

            Map<String, Object> response = new LinkedHashMap<>();
            response.put("topic", topic);
            response.put("windowStart", windowStart.format(TIME_FMT));
            response.put("windowEnd", windowEnd.format(TIME_FMT));
            response.put("messageCount", count);
            return ResponseEntity.ok(response);
        } catch (IllegalArgumentException e) {
            logger.warn("Topic not found: {}", topic);
            return ResponseEntity.status(HttpStatus.NOT_FOUND)
                    .body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            logger.error("Failed to retrieve message count for topic '{}': {}", topic, e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Failed to retrieve message count: " + e.getMessage()));
        }
    }
```

**File:** `build.gradle`:45-53

```groovy
    implementation 'org.springframework.boot:spring-boot-starter-mail'
    implementation 'org.springframework.boot:spring-boot-starter-jdbc'
    implementation 'com.ibm.db2:jcc:11.5.9.0'
    implementation 'org.apache.kafka:kafka-clients:3.7.0'
    implementation 'org.apache.poi:poi-ooxml:5.4.1'
    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-spring', version: '5.12.0'
    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-provider-mongo', version: '5.12.0'
    implementation 'org.apache.commons:commons-lang3:3.14.0'
    implementation 'org.springframework.boot:spring-boot-starter-web'
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/concurrency/DependencyGate.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.concurrency;

/** Admission control for one kind of dependency work on the request path. */
public interface DependencyGate {

    /** Constant, low-cardinality name used in logs and responses. */
    String name();

    /** Returns true when the caller may proceed; a caller that got true must call {@link #release()} exactly once. */
    boolean tryAcquire();

    void release();

    /** A gate that admits every caller, which is today's behavior. */
    static DependencyGate unlimited(String name) {
        return new DependencyGate() {
            @Override
            public String name() {
                return name;
            }

            @Override
            public boolean tryAcquire() {
                return true;
            }

            @Override
            public void release() {
            }
        };
    }
}
```

Technology-neutral admission contract for one kind of dependency work: try to enter without waiting, release when done. The unlimited gate admits everyone, which is today's behavior; a library-backed bulkhead or breaker can implement the same contract later.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/concurrency/SemaphoreDependencyGate.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.concurrency;

import java.util.concurrent.Semaphore;

/** Admits at most {@code maxConcurrent} callers at a time and refuses the rest immediately (no waiting). */
public class SemaphoreDependencyGate implements DependencyGate {

    private final String name;
    private final Semaphore permits;

    public SemaphoreDependencyGate(String name, int maxConcurrent) {
        if (maxConcurrent < 1) {
            throw new IllegalArgumentException("Concurrency limit for " + name + " must be at least 1, was " + maxConcurrent);
        }
        this.name = name;
        this.permits = new Semaphore(maxConcurrent);
    }

    @Override
    public String name() {
        return name;
    }

    @Override
    public boolean tryAcquire() {
        return permits.tryAcquire();
    }

    @Override
    public void release() {
        permits.release();
    }
}
```

JDK semaphore implementation of the gate: at most the configured number of callers at a time, extra callers are refused immediately so they never pile up on request threads.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/concurrency/DependencyGates.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.concurrency;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

/** One gate per kind of heavy dependency work started by a request; an unset limit admits every request, as today. */
@Component
public class DependencyGates {

    public static final String KAFKA_DEBUG_SCAN = "kafka-debug-scan";
    public static final String KAFKA_OFFSET_QUERY = "kafka-offset-query";
    public static final String SMTP_BATCH = "smtp-batch";

    private final DependencyGate kafkaDebugScan;
    private final DependencyGate kafkaOffsetQuery;
    private final DependencyGate smtpBatch;

    public DependencyGates(
            @Value("${goldenrecord.limits.kafka-debug-scan.max-concurrent:}") Integer kafkaDebugScanLimit,
            @Value("${goldenrecord.limits.kafka-offset-query.max-concurrent:}") Integer kafkaOffsetQueryLimit,
            @Value("${goldenrecord.limits.smtp-batch.max-concurrent:}") Integer smtpBatchLimit) {
        this.kafkaDebugScan = gate(KAFKA_DEBUG_SCAN, kafkaDebugScanLimit);
        this.kafkaOffsetQuery = gate(KAFKA_OFFSET_QUERY, kafkaOffsetQueryLimit);
        this.smtpBatch = gate(SMTP_BATCH, smtpBatchLimit);
    }

    /** All gates unlimited, for classes constructed outside a Spring context. */
    public static DependencyGates unlimited() {
        return new DependencyGates(null, null, null);
    }

    public DependencyGate kafkaDebugScan() {
        return kafkaDebugScan;
    }

    public DependencyGate kafkaOffsetQuery() {
        return kafkaOffsetQuery;
    }

    public DependencyGate smtpBatch() {
        return smtpBatch;
    }

    private static DependencyGate gate(String name, Integer limit) {
        return limit == null ? DependencyGate.unlimited(name) : new SemaphoreDependencyGate(name, limit);
    }
}
```

Holds one gate for the Kafka debug scan, one for the AdminClient offset queries behind the message-count endpoint and one for health-claims CSV exports. Each limit is a deployment value; unset admits every request as today, and a limit below 1 fails startup.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java`:188-222.*

```java
import com.albertsons.meitem.goldenrecord.concurrency.DependencyGate;
import com.albertsons.meitem.goldenrecord.concurrency.DependencyGates;

    @Autowired(required = false)
    private DependencyGates dependencyGates = DependencyGates.unlimited();

    // getMessageCount: after the topic check, wrap today's try/catch; only the gate lines are new.
        DependencyGate gate = dependencyGates.kafkaOffsetQuery();
        if (!gate.tryAcquire()) {
            return busy(gate);
        }
        try {
            // today's try/catch block, unchanged
        } finally {
            gate.release();
        }

    // getDebugImageChangeItemMessages: after safeLimit is computed, the same wrapping with the debug-scan gate.
        DependencyGate gate = dependencyGates.kafkaDebugScan();
        if (!gate.tryAcquire()) {
            return busy(gate);
        }
        try {
            // today's try/catch block, unchanged
        } finally {
            gate.release();
        }

    private ResponseEntity<?> busy(DependencyGate gate) {
        logger.warn("Rejected {} request: concurrency limit reached", gate.name());
        return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE)
                .body(Map.of("error", "Too many concurrent " + gate.name() + " requests; retry later"));
    }
```

Admits a debug scan or offset query only while its limit has room; otherwise the request is refused with HTTP 503 before any consumer or AdminClient call is made. The permit is released in a finally block, so failures never leak permits. Today's try/catch blocks are unchanged inside the wrapper.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java`.*

```java
import com.albertsons.meitem.goldenrecord.concurrency.DependencyGate;
import com.albertsons.meitem.goldenrecord.concurrency.DependencyGates;
import org.springframework.beans.factory.annotation.Autowired;

    // Field injection keeps the existing single-argument constructor unchanged.
    @Autowired(required = false)
    private DependencyGates dependencyGates = DependencyGates.unlimited();

    // sendHealthClaimsCsv: after the email list is validated, wrap today's try/catch; only the gate lines are new.
        DependencyGate gate = dependencyGates.smtpBatch();
        if (!gate.tryAcquire()) {
            log.warn("Rejected health claims CSV export: {} concurrency limit reached", gate.name());
            return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE)
                    .body(Map.of("error", "Too many concurrent health claims exports; retry later"));
        }
        try {
            // today's try/catch block, unchanged
        } finally {
            gate.release();
        }
```

Admits a health-claims CSV export only while the export limit has room; otherwise it answers HTTP 503 before any email is built or sent. Field injection with an unlimited default keeps the existing constructor.

*Target `src/main/resources/application.yml`:1-4.*

```yaml
goldenrecord:
  limits:
    # Blank admits every request (today's behavior); a value of 1 or more rejects extra concurrent requests with 503.
    kafka-debug-scan:
      max-concurrent: ${GOLDENRECORD_LIMITS_KAFKA_DEBUG_SCAN_MAX_CONCURRENT:}
    kafka-offset-query:
      max-concurrent: ${GOLDENRECORD_LIMITS_KAFKA_OFFSET_QUERY_MAX_CONCURRENT:}
    smtp-batch:
      max-concurrent: ${GOLDENRECORD_LIMITS_SMTP_BATCH_MAX_CONCURRENT:}
```

Declares the three concurrency limits as deployment values; blank keeps every request admitted.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/concurrency/Resilience4jDependencyGate.java` (new file).*

```java
// Resilience4jDependencyGate.java
package com.albertsons.meitem.goldenrecord.concurrency;

import io.github.resilience4j.bulkhead.Bulkhead;
import io.github.resilience4j.circuitbreaker.CircuitBreaker;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.util.Objects;
import java.util.concurrent.TimeUnit;

/**
 * Gate backed by a resilience4j circuit breaker and, when a concurrency limit is set, a non-waiting resilience4j bulkhead.
 * A caller acquires, records a failure if its work failed, and releases on the same thread; release reports the outcome
 * and the elapsed time of that call to the breaker.
 */
public class Resilience4jDependencyGate implements DependencyGate {

    private static final Logger log = LoggerFactory.getLogger(Resilience4jDependencyGate.class);

    private final String name;
    private final Bulkhead bulkhead;
    private final CircuitBreaker circuitBreaker;
    private final ThreadLocal<Call> current = new ThreadLocal<>();

    /** {@code bulkhead} is null when no concurrency limit is set for this kind of work. */
    public Resilience4jDependencyGate(String name, Bulkhead bulkhead, CircuitBreaker circuitBreaker) {
        this.name = Objects.requireNonNull(name, "name");
        this.bulkhead = bulkhead;
        this.circuitBreaker = Objects.requireNonNull(circuitBreaker, "circuitBreaker");
    }

    @Override
    public String name() {
        return name;
    }

    @Override
    public boolean tryAcquire() {
        if (bulkhead != null && !bulkhead.tryAcquirePermission()) {
            return false;
        }
        if (!circuitBreaker.tryAcquirePermission()) {
            if (bulkhead != null) {
                bulkhead.releasePermission();
            }
            log.warn("Refused {} call: circuit breaker is {}", name, circuitBreaker.getState());
            return false;
        }
        current.set(new Call(System.nanoTime()));
        return true;
    }

    @Override
    public void recordFailure(Throwable error) {
        Call call = current.get();
        if (call != null) {
            call.failure = error;
        }
    }

    @Override
    public void release() {
        Call call = current.get();
        if (call == null) {
            return;
        }
        current.remove();
        long elapsed = System.nanoTime() - call.startNanos;
        try {
            if (call.failure == null) {
                circuitBreaker.onSuccess(elapsed, TimeUnit.NANOSECONDS);
            } else {
                circuitBreaker.onError(elapsed, TimeUnit.NANOSECONDS, call.failure);
            }
        } finally {
            if (bulkhead != null) {
                bulkhead.onComplete();
            }
        }
    }

    private static final class Call {
        private final long startNanos;
        private Throwable failure;

        private Call(long startNanos) {
            this.startNanos = startNanos;
        }
    }
}

// Resilience4jDependencyGates.java
package com.albertsons.meitem.goldenrecord.concurrency;

import io.github.resilience4j.bulkhead.Bulkhead;
import io.github.resilience4j.bulkhead.BulkheadConfig;
import io.github.resilience4j.circuitbreaker.CircuitBreaker;
import io.github.resilience4j.circuitbreaker.CircuitBreakerConfig;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.context.annotation.Primary;
import org.springframework.core.env.Environment;
import org.springframework.core.env.PropertyResolver;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Consumer;
import java.util.function.Function;

/**
 * Gives a kind of work a circuit-breaker gate when its goldenrecord.breakers.&lt;kind&gt;.* settings are set; a kind without
 * breaker settings keeps exactly the gate {@link DependencyGates} builds (semaphore or unlimited).
 */
@Primary
@Component
public class Resilience4jDependencyGates extends DependencyGates {

    static final String PREFIX = "goldenrecord.breakers.";
    static final List<String> REQUIRED = List.of("failure-rate-threshold", "sliding-window-size", "wait-duration-in-open-state",
            "permitted-calls-in-half-open-state");
    static final List<String> SLOW_CALL = List.of("slow-call-duration-threshold", "slow-call-rate-threshold");

    private final DependencyGate kafkaDebugScan;
    private final DependencyGate kafkaOffsetQuery;
    private final DependencyGate smtpBatch;

    public Resilience4jDependencyGates(
            @Value("${goldenrecord.limits.kafka-debug-scan.max-concurrent:}") Integer kafkaDebugScanLimit,
            @Value("${goldenrecord.limits.kafka-offset-query.max-concurrent:}") Integer kafkaOffsetQueryLimit,
            @Value("${goldenrecord.limits.smtp-batch.max-concurrent:}") Integer smtpBatchLimit,
            Environment environment) {
        super(kafkaDebugScanLimit, kafkaOffsetQueryLimit, smtpBatchLimit);
        this.kafkaDebugScan = gate(KAFKA_DEBUG_SCAN, kafkaDebugScanLimit, super.kafkaDebugScan(), environment);
        this.kafkaOffsetQuery = gate(KAFKA_OFFSET_QUERY, kafkaOffsetQueryLimit, super.kafkaOffsetQuery(), environment);
        this.smtpBatch = gate(SMTP_BATCH, smtpBatchLimit, super.smtpBatch(), environment);
    }

    @Override
    public DependencyGate kafkaDebugScan() {
        return kafkaDebugScan;
    }

    @Override
    public DependencyGate kafkaOffsetQuery() {
        return kafkaOffsetQuery;
    }

    @Override
    public DependencyGate smtpBatch() {
        return smtpBatch;
    }

    static DependencyGate gate(String kind, Integer limit, DependencyGate plain, PropertyResolver settings) {
        CircuitBreakerConfig config = breakerConfig(kind, settings);
        if (config == null) {
            return plain;
        }
        Bulkhead bulkhead = limit == null ? null
                : Bulkhead.of(kind, BulkheadConfig.custom().maxConcurrentCalls(limit).maxWaitDuration(Duration.ZERO).build());
        return new Resilience4jDependencyGate(kind, bulkhead, CircuitBreaker.of(kind, config));
    }

    /** Null when no breaker setting of the kind is set; a partial or invalid set fails startup with the setting names. */
    static CircuitBreakerConfig breakerConfig(String kind, PropertyResolver settings) {
        Map<String, String> required = read(kind, REQUIRED, settings);
        Map<String, String> slowCall = read(kind, SLOW_CALL, settings);
        if (required.isEmpty() && slowCall.isEmpty()) {
            return null;
        }
        requireAll(kind, REQUIRED, required);
        if (!slowCall.isEmpty()) {
            requireAll(kind, SLOW_CALL, slowCall);
        }
        CircuitBreakerConfig.Builder builder = CircuitBreakerConfig.custom()
                .slidingWindowType(CircuitBreakerConfig.SlidingWindowType.COUNT_BASED);
        set(kind, "failure-rate-threshold", required, Float::valueOf, builder::failureRateThreshold);
        // The breaker evaluates once the window is full: minimum number of calls = window size.
        set(kind, "sliding-window-size", required, Integer::valueOf, size -> builder.slidingWindowSize(size).minimumNumberOfCalls(size));
        set(kind, "wait-duration-in-open-state", required, DurationStyle::detectAndParse, builder::waitDurationInOpenState);
        set(kind, "permitted-calls-in-half-open-state", required, Integer::valueOf, builder::permittedNumberOfCallsInHalfOpenState);
        if (slowCall.isEmpty()) {
            // Without the slow-call settings no call counts as slow.
            builder.slowCallDurationThreshold(Duration.ofNanos(Long.MAX_VALUE));
        } else {
            set(kind, "slow-call-duration-threshold", slowCall, DurationStyle::detectAndParse, builder::slowCallDurationThreshold);
            set(kind, "slow-call-rate-threshold", slowCall, Float::valueOf, builder::slowCallRateThreshold);
        }
        try {
            return builder.build();
        } catch (IllegalArgumentException e) {
            throw new IllegalStateException("Invalid " + PREFIX + kind + ".* settings: " + e.getMessage(), e);
        }
    }

    private static Map<String, String> read(String kind, List<String> keys, PropertyResolver settings) {
        Map<String, String> values = new LinkedHashMap<>();
        for (String key : keys) {
            String value = settings.getProperty(PREFIX + kind + "." + key);
            if (value != null && !value.isBlank()) {
                values.put(key, value.trim());
            }
        }
        return values;
    }

    private static void requireAll(String kind, List<String> keys, Map<String, String> present) {
        List<String> missing = new ArrayList<>();
        for (String key : keys) {
            if (!present.containsKey(key)) {
                missing.add(PREFIX + kind + "." + key);
            }
        }
        if (!missing.isEmpty()) {
            throw new IllegalStateException("Circuit breaker settings for " + kind + " are incomplete; set all of " + keys
                    + " or none. Missing: " + missing);
        }
    }

    private static <T> void set(String kind, String key, Map<String, String> values, Function<String, T> parser, Consumer<T> setter) {
        try {
            setter.accept(parser.apply(values.get(key)));
        } catch (RuntimeException e) {
            throw new IllegalStateException("Invalid value for " + PREFIX + kind + "." + key + ": " + e.getMessage(), e);
        }
    }
}
```

Implements the dependency gate contract with a resilience4j circuit breaker and, when the concurrency limit of that kind of work is set, a non-waiting resilience4j bulkhead of the same size. A companion component, preferred by Spring over the plain holder, gives a kind of work this gate only when its goldenrecord.breakers settings are set; every other kind keeps exactly the semaphore or unlimited gate. While a breaker is open the gate refuses at once, so the call site answers through its existing busy refusal (HTTP 503) without touching Kafka or SMTP; after the open wait a limited number of trial calls decide whether it closes again. The failure-rate threshold, window size, open wait and number of trial calls are set together or not at all, the slow-call duration and rate are an optional pair, and a partial or invalid set stops startup with the setting name. The breaker evaluates once its window is full (the minimum number of calls equals the window size), and without the slow-call pair no call counts as slow. Breaker and bulkhead names are the existing gate names. The breaker does not bound a call; the existing client timeouts still do.

*Target `build.gradle`:45-53.*

```groovy
// build.gradle: only these two lines are new in the existing dependencies block. Their versions come from the resilience4j
// BOM platform and the resilience4jVersion check that the outbound-client change adds to this file.
dependencies {
    implementation 'io.github.resilience4j:resilience4j-circuitbreaker'
    implementation 'io.github.resilience4j:resilience4j-bulkhead'
}
```

Adds the resilience4j circuit-breaker and bulkhead modules to the implementation dependencies. Their versions come from the resilience4j BOM platform and the resilience4jVersion build-property check that the BOM platform target of the outbound-client change adds to the same file, so no version number is written here and the build stops while the property is missing.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java`:188-222.*

```java
// DependencyGate.java
// One new default method; the rest of the interface stays as it is.
public interface DependencyGate {

    /** Marks the caller's current admitted work as failed before release(); gates that track no outcomes ignore it. */
    default void recordFailure(Throwable error) {
    }
}

// KafkaController.java
// getMessageCount, inside the gate wrapper: only the first line of the last catch block is new. A missing topic is an
// answer from Kafka, not a dependency failure, so its catch block stays as it is.
        try {
            // today's try body, unchanged
        } catch (IllegalArgumentException e) {
            logger.warn("Topic not found: {}", topic);
            return ResponseEntity.status(HttpStatus.NOT_FOUND)
                    .body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            gate.recordFailure(e);
            logger.error("Failed to retrieve message count for topic '{}': {}", topic, e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Failed to retrieve message count: " + e.getMessage()));
        }

// getDebugImageChangeItemMessages, inside the gate wrapper: only the first line of the catch block is new.
        try {
            // today's try body, unchanged
        } catch (Exception e) {
            gate.recordFailure(e);
            logger.error("Failed to fetch debug messages for itemId '{}': {}", itemId, e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Failed to fetch debug messages: " + e.getMessage()));
        }

// EmailReportController.java
// sendHealthClaimsCsv, inside the gate wrapper: only the first line of the last catch block is new. The earlier catch
// clauses (no matching UPCs, export stopped by shutdown) are not dependency failures and stay as they are.
        try {
            // today's try body, unchanged
        }
        // today's earlier catch clauses, unchanged
        catch (Exception e) {
            gate.recordFailure(e);
            log.error("Failed to send health claims CSV email: {}", e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Failed to send report: " + e.getMessage()));
        }
```

Reports the outcome of each admitted call to its gate. The gate contract gains a default recordFailure method that the existing gates ignore, so every implementation and caller compiles unchanged. In the gated admission wrappers of the message-count query, the debug scan and the health-claims export, the final catch block reports its exception before today's logging and response. A missing topic, an empty export and an export stopped by shutdown are not dependency failures and are not reported. Responses are unchanged.

**Notes:** Limits are per pod, so total load on Kafka and the mail relay still grows with the replica count, and limits set too low refuse legitimate debug or export requests. Breakers cover only the Kafka debug, offset, and email paths; the outbound HTTP clients keep only their timeouts until owners decide what those callers return while a breaker is open. Undo by leaving the limit values blank, which admits every request as today.

**MSFT Reference:** [Circuit Breaker pattern](https://learn.microsoft.com/azure/architecture/patterns/circuit-breaker)

### Graceful Shutdown / Work Draining

#### P1-002: Long-running synchronous request work exceeds the 30 s graceful shutdown phase and has no termination behavior

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Request work of up to 30 minutes, 1000-message email loops, and seven-day topic scans exceed the 30-second shutdown phase and never observe shutdown.

**What does this solve:** Requests and scans stop sending email or waiting once the server has stopped answering, cut scans are never shown as complete, and the shutdown phase becomes explicit and tunable.

**Resiliency Impact:** On every rolling update, rescheduling, or scale-in, requests still running when the drain ends are cut; a CSV email export stops after an unknown number of parts, so a repeat resends parts already delivered.

**Recommended Fix:** State `server.shutdown: graceful` and the 30-second shutdown phase explicitly, and add a `ShutdownSignal` that ends health-claims waits, scans, the email part loop, and the debug scan at the drain deadline with their existing error results; once agreed, stop exports as shutdown starts.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java`:77-86

```java
        CompletableFuture<Map<String, Object>> existing = inflight.get(cacheKey);
        if (existing != null) {
            try { return existing.get(30, TimeUnit.MINUTES); }
            catch (Exception e) { logger.warn("Coalesced wait failed: {}", e.getMessage()); }
        }
        CompletableFuture<Map<String, Object>> myFuture = CompletableFuture.supplyAsync(() ->
                computeUncached(upc, groupCode, hasLiData, source, cacheKey), executor);
        inflight.put(cacheKey, myFuture);
        try {
            return myFuture.get(30, TimeUnit.MINUTES);
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java`:96-141

```java
        int sentChunks = 0;
        int upcsSent = 0;
        int partNum = 0;
        String cursor = null;
        while (true) {
            Map<String, Object> chunkResp = goldenItemRecordService.getHealthClaimsChunkAfter(upcFilter, groupCode, hasLiData, source, cursor, chunkSizeUpcs);
            @SuppressWarnings("unchecked")
            List<Map<String, Object>> chunk = (List<Map<String, Object>>) chunkResp.getOrDefault("items", Collections.emptyList());
            if (chunk.isEmpty()) break;
            partNum++;

            String csv = buildHealthClaimsCsv(chunk);
            byte[] csvBytes = csv.getBytes(StandardCharsets.UTF_8);

            int startIdx = upcsSent + 1;
            int endIdx   = upcsSent + chunk.size();
            String filename = "health-claims-" + stamp + "-part-"
                    + String.format("%03d", partNum)
                    + (totalChunks > 0 ? "-of-" + String.format("%03d", totalChunks) : "")
                    + ".csv";

            String subject = "MSP Golden Record — Health Claims Export — Part "
                    + partNum + (totalChunks > 0 ? " of " + totalChunks : "")
                    + " (UPCs " + startIdx + "–" + endIdx + ")";
            String html = buildHealthClaimsChunkEmailBody(partNum, totalChunks, startIdx, endIdx,
                    chunk.size(), upcFilter, asOf, filename);

            MimeMessage message = mailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(message, true, "UTF-8");
            helper.setFrom(fromAddress);
            helper.setTo(emails.toArray(new String[0]));
            helper.setSubject(subject);
            helper.setText(html, true);
            helper.addAttachment(filename, new ByteArrayResource(csvBytes), "text/csv");

            mailSender.send(message);
            sentChunks++;
            upcsSent += chunk.size();
            log.info("Health Claims chunk {} sent ({} UPCs, {} bytes) to {}",
                    partNum, chunk.size(), csvBytes.length, emails);

            Boolean hasMore = (Boolean) chunkResp.get("hasMore");
            cursor = (String) chunkResp.get("lastId");
            if (hasMore == null || !hasMore || cursor == null) break;
            if (partNum >= 1000) break; // safety
        }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:451-473

```java
    public List<Map<String, Object>> findItemMessagesFromKafkaLast7Days(String itemId, int limit, boolean imageChangeOnly) throws Exception {
        long startMs = System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7);
        List<Map<String, Object>> out = new ArrayList<>();
        if (itemId == null || itemId.isBlank() || limit <= 0) return out;

        for (String topicName : WATCH_TOPICS) {
            if (out.size() >= limit) break;
            try (KafkaConsumer<String, String> consumer = new KafkaConsumer<>(buildConsumerProps())) {
                List<TopicPartition> partitions = resolvePartitions(topicName);
                consumer.assign(partitions);

                Map<TopicPartition, Long> query = new HashMap<>();
                for (TopicPartition tp : partitions) query.put(tp, startMs);
                Map<TopicPartition, org.apache.kafka.clients.consumer.OffsetAndTimestamp> starts =
                        consumer.offsetsForTimes(query, Duration.ofSeconds(30));

                for (TopicPartition tp : partitions) {
                    var oat = starts.get(tp);
                    if (oat == null) consumer.seekToEnd(List.of(tp));
                    else consumer.seek(tp, oat.offset());
                }

                Map<TopicPartition, Long> endOffsets = consumer.endOffsets(partitions, Duration.ofSeconds(30));
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:126-130

```java
    @PreDestroy
    public void stopConsumers() {
        running.set(false);
        logger.info("Stopping Kafka listener threads...");
    }
```

**File:** `src/main/resources/application.yml`:1-4

```yaml
server:
  servlet:
    context-path: /msp-golden-record
  port: 8080
```

**Fix:**

*Target `src/main/resources/application.yml`:1-4.*

```yaml
server:
  # Add under the existing server: block. Spring Boot's default, made explicit.
  shutdown: graceful
spring:
  # Add under the existing spring: block. Same 30s as the framework default; keep it below the pod termination grace period.
  lifecycle:
    timeout-per-shutdown-phase: ${GOLDENRECORD_SHUTDOWN_PHASE_TIMEOUT:30s}
```

Makes the graceful shutdown that Spring Boot 3.4 already applies explicit, with the same 30 second drain period as the framework default, configurable per deployment. Readiness keeps moving to REFUSING_TRAFFIC at context close before the drain starts, as today. The pod termination grace period must be longer than this drain period.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/lifecycle/ShutdownSignal.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.lifecycle;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.autoconfigure.context.LifecycleProperties;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.context.ApplicationContext;
import org.springframework.context.ApplicationContextAware;
import org.springframework.context.ApplicationListener;
import org.springframework.context.event.ContextClosedEvent;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

/**
 * Tells long-running request work that the application is shutting down. When the context closes, Spring Boot first
 * moves readiness to REFUSING_TRAFFIC and then drains requests for spring.lifecycle.timeout-per-shutdown-phase; after
 * that phase the web server stops answering. Loops and waits use this signal to stop at a safe point at the end of the
 * drain phase instead of continuing (and sending more email) after their response can no longer be delivered.
 */
@Component
public class ShutdownSignal implements ApplicationListener<ContextClosedEvent>, ApplicationContextAware {

    private static final Logger logger = LoggerFactory.getLogger(ShutdownSignal.class);

    private final Duration drainPhase;
    private final CompletableFuture<Void> drainDeadline = new CompletableFuture<>();
    private volatile boolean shuttingDown;
    private ApplicationContext applicationContext;

    @Autowired
    public ShutdownSignal(@Value("${spring.lifecycle.timeout-per-shutdown-phase:}") String drainPhase) {
        // Unset or empty keeps Spring Boot's own default phase, which the web server's graceful shutdown then uses too.
        this(drainPhase == null || drainPhase.isBlank()
                ? new LifecycleProperties().getTimeoutPerShutdownPhase()
                : DurationStyle.detectAndParse(drainPhase));
    }

    public ShutdownSignal(Duration drainPhase) {
        this.drainPhase = drainPhase;
    }

    /** A signal that is never raised, for classes constructed outside a Spring context. */
    public static ShutdownSignal never() {
        return new ShutdownSignal(Duration.ZERO);
    }

    @Override
    public void setApplicationContext(ApplicationContext applicationContext) {
        this.applicationContext = applicationContext;
    }

    @Override
    public void onApplicationEvent(ContextClosedEvent event) {
        // Close events of child contexts are not a shutdown of this application.
        if (applicationContext == null || event.getApplicationContext() == applicationContext) {
            trigger();
        }
    }

    public synchronized void trigger() {
        if (shuttingDown) {
            return;
        }
        shuttingDown = true;
        logger.info("Shutdown started; long-running request work stops once the {} drain phase has elapsed", drainPhase);
        CompletableFuture.delayedExecutor(drainPhase.toMillis(), TimeUnit.MILLISECONDS, Runnable::run)
                .execute(() -> drainDeadline.complete(null));
    }

    public boolean isShuttingDown() {
        return shuttingDown;
    }

    /** True once the application has been shutting down for the whole graceful drain phase. */
    public boolean drainDeadlinePassed() {
        return drainDeadline.isDone();
    }

    public void throwIfDrainDeadlinePassed(String work) {
        if (drainDeadline.isDone()) {
            throw new ShutdownInProgressException(work + " stopped because the application is shutting down");
        }
    }

    /**
     * Waits like {@code work.get(timeout, unit)} and fails the same way, but also stops waiting when the drain phase
     * ends, because the web server no longer answers after that point.
     */
    public <T> T awaitWithinDrain(CompletableFuture<T> work, long timeout, TimeUnit unit)
            throws InterruptedException, ExecutionException, TimeoutException {
        try {
            CompletableFuture.anyOf(work, drainDeadline).get(timeout, unit);
        } catch (ExecutionException ignored) {
            // work.get() below rethrows the same failure the caller saw before.
        }
        if (work.isDone()) {
            return work.get();
        }
        throw new ShutdownInProgressException("Wait stopped because the application is shutting down");
    }

    /** Deliberately not an IllegalStateException: callers map that type to HTTP 400. */
    public static class ShutdownInProgressException extends RuntimeException {
        public ShutdownInProgressException(String message) {
            super(message);
        }
    }
}
```

A context-closed listener that records when shutdown starts and completes a drain deadline after the configured shutdown phase. Long request work asks it whether to start another step or keep waiting; before shutdown, and during the drain period, nothing changes, so requests that finish within the drain still succeed. After the drain period the web server no longer answers, so further waiting or sending only produces effects nobody can be told about. The exception it throws is not an IllegalStateException, so existing controllers map it to their generic 500 path rather than to 400. An unset or empty shutdown phase value keeps Spring Boot's default shutdown phase timeout, as the web server does.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java`:77-86.*

```java
import com.albertsons.meitem.goldenrecord.lifecycle.ShutdownSignal;

    @Autowired(required = false)
    private ShutdownSignal shutdownSignal = ShutdownSignal.never();

    // countDifferences: both waits also end once the graceful drain phase is over.
        CompletableFuture<Map<String, Object>> existing = inflight.get(cacheKey);
        if (existing != null) {
            try { return shutdownSignal.awaitWithinDrain(existing, 30, TimeUnit.MINUTES); }
            catch (Exception e) { logger.warn("Coalesced wait failed: {}", e.getMessage()); }
        }
        CompletableFuture<Map<String, Object>> myFuture = CompletableFuture.supplyAsync(() ->
                computeUncached(upc, groupCode, hasLiData, source, cacheKey), executor);
        inflight.put(cacheKey, myFuture);
        try {
            return shutdownSignal.awaitWithinDrain(myFuture, 30, TimeUnit.MINUTES);
        } catch (Exception e) {
            logger.error("Diff count failed for key={}: {}", cacheKey, e.getMessage(), e);
            Map<String, Object> err = new LinkedHashMap<>();
            err.put("error", e.getMessage());
            return err;
        } finally {
            inflight.remove(cacheKey, myFuture);
        }

    // computeUncached: new first statement, directly before "long t0 = System.nanoTime();". A scan submitted after the
    // drain phase (a request whose coalesced wait ended there falls through to the existing start path) stops before it
    // reads or publishes anything.
        shutdownSignal.throwIfDrainDeadlinePassed("Health-claims scan");

    // computeUncached: first statement of the chunk loop. A scan never publishes a final result after the drain
    // phase, so the cached entry stays "in progress" instead of presenting a cut scan as complete.
        outer:
        while (total < MAX_UPCS) {
            shutdownSignal.throwIfDrainDeadlinePassed("Health-claims scan");
            Map<String, Object> chunk = goldenItemRecordService.getHealthClaimsChunkAfter(
                    upc, groupCode, hasLiData, source, cursor, CHUNK_SIZE);
            // The rest of the loop body is unchanged.
        }

    // triggerScanIfNeeded: no new scan starts while the application shuts down.
        if (cacheDone) return;
        if (shutdownSignal.isShuttingDown()) return;
```

Both 30-minute waits keep their timeout and their error result but also end at the end of the drain period, so the request thread is released when the server stops answering. A scan stops between chunks after the drain period and never publishes the cut scan as a complete result, and the page endpoints start no new scan during shutdown. A request whose coalesced wait ends at the drain deadline still falls through to the existing start path; the scan it submits stops at its first statement without reading or publishing anything, and the request gets the existing error result. Only the marked statements change; the waits, error map and pools are otherwise as before.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java`:96-141.*

```java
import com.albertsons.meitem.goldenrecord.lifecycle.ShutdownSignal;
import org.springframework.beans.factory.annotation.Autowired;

    @Autowired(required = false)
    private ShutdownSignal shutdownSignal = ShutdownSignal.never();

    // sendHealthClaimsCsvReport: first statement of the part loop.
        while (true) {
            // A part started after the drain phase could still go out after the server stopped answering, so none is started.
            if (shutdownSignal.drainDeadlinePassed()) {
                log.warn("Health Claims CSV export stopped by shutdown after {} parts ({} UPCs) sent to {}", sentChunks, upcsSent, emails);
                throw new ShutdownSignal.ShutdownInProgressException("Health claims CSV export stopped because the application is shutting down");
            }
            Map<String, Object> chunkResp = goldenItemRecordService.getHealthClaimsChunkAfter(upcFilter, groupCode, hasLiData, source, cursor, chunkSizeUpcs);
            // The rest of the loop body is unchanged.
        }
```

The part loop does not start another email once the drain period is over: after that point the caller can no longer receive a response, and today the loop could keep sending parts until the process exits. Parts that start during the drain still go out, so an export that finishes within the drain still succeeds. The stop is logged with the parts already sent and ends in the controller's existing 500 path.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:451-473.*

```java
import com.albertsons.meitem.goldenrecord.lifecycle.ShutdownSignal;

    @Autowired(required = false)
    private ShutdownSignal shutdownSignal = ShutdownSignal.never();

    // findItemMessagesFromKafkaLast7Days: one check before a consumer is opened for a topic and one per poll.
        for (String topicName : WATCH_TOPICS) {
            if (out.size() >= limit) break;
            shutdownSignal.throwIfDrainDeadlinePassed("Kafka debug scan");
            try (KafkaConsumer<String, String> consumer = new KafkaConsumer<>(buildConsumerProps())) {
                // Unchanged up to the poll loop.
                while (out.size() < limit) {
                    shutdownSignal.throwIfDrainDeadlinePassed("Kafka debug scan");
                    ConsumerRecords<String, String> records = consumer.poll(Duration.ofMillis(500));
                    // The rest of the poll loop is unchanged.
                }
            }
        }
```

The seven-day debug scan checks the drain deadline before opening a consumer for a topic and before every poll, so a scan cannot keep a consumer open and poll the cluster after the server has stopped answering. The topic loop header and everything else in the method are unchanged; the stop ends in the debug endpoint's existing 500 path.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java`:96-141.*

```java
    /**
     * Thrown when shutdown stops a multi-part export; carries what was already sent so the caller does not resend blindly.
     * A subtype of the drain-deadline stop, so code that handles that exception keeps working.
     */
    public static class PartialExportException extends ShutdownSignal.ShutdownInProgressException {
        public final int chunksSent;
        public final int upcsSent;

        public PartialExportException(int chunksSent, int upcsSent) {
            super("Health claims CSV export stopped by shutdown after " + chunksSent + " parts");
            this.chunksSent = chunksSent;
            this.upcsSent = upcsSent;
        }
    }

    // sendHealthClaimsCsvReport: replaces the drain-deadline check at the top of the part loop.
        while (true) {
            // Stop between parts as soon as shutdown starts and report which parts already went out.
            if (shutdownSignal.isShuttingDown()) {
                log.warn("Health Claims CSV export stopped by shutdown after {} parts ({} UPCs) sent to {}", sentChunks, upcsSent, emails);
                throw new PartialExportException(sentChunks, upcsSent);
            }
            Map<String, Object> chunkResp = goldenItemRecordService.getHealthClaimsChunkAfter(upcFilter, groupCode, hasLiData, source, cursor, chunkSizeUpcs);
            // The rest of the loop body is unchanged.
        }
```

Stops a multi-part export between parts as soon as shutdown starts (instead of at the end of the drain period) and reports how many parts and UPCs were already sent, so the caller can see what went out instead of repeating the whole export. The new exception is a subtype of the shutdown exception the drain-deadline stop throws, so code and tests that handle that type keep working.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java`.*

```java
    // sendHealthClaimsCsv: one new catch clause; the other clauses are unchanged.
        try {
            EmailReportService.HealthClaimsEmailResult result = emailReportService
                    .sendHealthClaimsCsvReport(emails, upcFilter, groupCode, hasLiData, source, chunkSize);
            return ResponseEntity.ok(Map.of(
                    "message", "Health claims CSV sent (" + result.chunksSent + " emails, "
                            + result.totalUpcs + " UPCs) to " + emails.size() + " recipient(s)",
                    "chunksSent", result.chunksSent,
                    "upcCount", result.totalUpcs,
                    "recipients", emails
            ));
        } catch (EmailReportService.PartialExportException e) {
            return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).body(Map.of(
                    "error", e.getMessage(),
                    "chunksSent", e.chunksSent,
                    "upcCount", e.upcsSent,
                    "recipients", emails
            ));
        } catch (IllegalStateException e) {
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            log.error("Failed to send health claims CSV email: {}", e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Failed to send report: " + e.getMessage()));
        }
```

Maps an export stopped by shutdown to HTTP 503 with the number of parts and UPCs already sent; all other outcomes keep their status and body.

**Notes:** If the pod termination grace period is not longer than the shutdown phase, the pod is killed before the drain ends and before these stops apply. Long exports and scans still cannot finish within the drain; they only stop cleanly. Undo by reverting the service edits and removing `ShutdownSignal`; the two configuration keys equal the framework defaults.

**MSFT Reference:** [AKS scheduler and pod lifecycle best practices](https://learn.microsoft.com/azure/aks/operator-best-practices-scheduler)

### Data Integrity / Idempotency

#### P1-003: MongoDB write concern, read concern and read-your-writes sessions are left to defaults, contrary to the approved Atlas consistency contract

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** MongoDB write concern, read concern, and read-your-writes sessions are left to defaults, contrary to the approved Atlas majority durability and consistency design.

**What does this solve:** Golden record writes no longer depend on an unstated cluster default for durability, decision reads return majority-committed data, and a record refreshed after an update reflects that update across a primary election.

**Resiliency Impact:** During a zone primary election, a write acknowledged under a non-majority default can be rolled back, and a local read can return data later rolled back, so saved edits and audit rows can silently disappear.

**Recommended Fix:** Add `MongoConsistency` supplying majority write concern, with a write timeout only when set, and majority read concern to the golden record template and client, and run each attribute update and its refresh read in one causally consistent session through `ReadYourWrites`.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:72-91

```java
    @Primary
    @Bean
    public MongoDatabaseFactory meitemGoldenrecordFactory(final MeitemGoldenRecordPropertiesConfig mongo) throws Exception {
        LOGGER.info("Creating Golden Record MongoDatabaseFactory...");
        
        // Validate configuration
        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {
            throw new IllegalArgumentException("meitemgoldenrecord MongoDB host is not configured");
        }
        
        String connectionString = buildMongoConnectionString(
                mongo.getUrlPrefix(),
                mongo.getHost(),
                mongo.getUsername(),
                mongo.getPassword());

        return new SimpleMongoClientDatabaseFactory(
                MongoClients.create(new ConnectionString(connectionString)),
                mongo.getDatabase());
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:40-70

```java
    @Primary
    @Bean(name = "meitemGoldenrecordMongoTemplate")
    public MongoTemplate meitemGoldenrecordMongoTemplate(GoldenItemRecordReadConverter readConverter) throws Exception {
        LOGGER.info("Creating Golden Record MongoTemplate...");
        try {

            MongoDatabaseFactory factory = meitemGoldenrecordFactory(meitemGoldenRecordConfig);
            
            // Create custom conversions
            MongoCustomConversions customConversions = new MongoCustomConversions(
                    Arrays.asList(readConverter));
            
            // Create mapping context
            MongoMappingContext mappingContext = new MongoMappingContext();
            
            // Create converter with custom conversions
            MappingMongoConverter converter = new MappingMongoConverter(
                    new DefaultDbRefResolver(factory), mappingContext);
            converter.setCustomConversions(customConversions);
            converter.setTypeMapper(new DefaultMongoTypeMapper(null)); 
            converter.afterPropertiesSet();
            
            LOGGER.info("Successfully created Golden Record MongoTemplate");
            return new MongoTemplate(factory, converter);
        } catch (Exception e) {
            LOGGER.error("Failed to create Golden Record MongoTemplate");
            LOGGER.error("  Error Message: {}", e.getMessage());
            LOGGER.error("  Error Type: {}", e.getClass().getName());
            throw e;
        }
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:204-225

```java
        private String buildMongoConnectionString(String urlPrefix, String host, String username, String password) {
                if (urlPrefix == null || urlPrefix.isEmpty()) {
                        throw new IllegalArgumentException("MongoDB URL prefix is required");
                }
                if (host == null || host.isEmpty()) {
                        throw new IllegalArgumentException("MongoDB host is required");
                }

                String normalizedPrefix = normalizeMongoScheme(urlPrefix);
                String normalizedHost = normalizeHost(host);
                String encodedUsername = encodeMongoCredential(stripWrappingQuotes(username));
                String encodedPassword = encodeMongoCredential(stripWrappingQuotes(password));

                String credentials = "";
                if (!encodedUsername.isEmpty() || !encodedPassword.isEmpty()) {
                        credentials = encodedUsername + ":" + encodedPassword + "@";
                }

                String connectionString = normalizedPrefix + "://" + credentials
                                + normalizedHost + "/?authSource=admin&ssl=true";
                return connectionString;
        }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:122-146

```java
    public Optional<GoldenItemRecord> updateRecordAttribute(String id, String attributeName, Object attributeValue) {
        logger.info("Updating attribute '{}' in record ID: {}", attributeName, id);

        Optional<GoldenItemRecord> existingRecord = repository.findById(id);
        if (existingRecord.isEmpty()) {
            logger.warn("Record not found with ID: {}", id);
            return Optional.empty();
        }

        if (!pathExists(existingRecord.get().getData(), attributeName)) {
            logger.warn("Attribute path '{}' does not exist for record ID: {}", attributeName, id);
            return Optional.empty();
        }

        Query query = buildIdQuery(id);
        Update update = new Update().set(attributeName, attributeValue);
        UpdateResult result = mongoTemplate.updateFirst(query, update, GoldenItemRecord.class);

        if (result.getMatchedCount() > 0) {
            Optional<GoldenItemRecord> refreshed = repository.findById(id);
            return refreshed.isPresent() ? refreshed : existingRecord;
        }
        logger.warn("Failed to update attribute '{}' for record ID: {}", attributeName, id);
        return Optional.empty();
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:190-221

```java
    public Optional<GoldenItemRecord> updateRecordAttributeByUpc(String upc, String attributeName, Object attributeValue) {
        logger.info("Updating/Adding attribute '{}' in record with UPC: {}", attributeName, upc);

        Optional<GoldenItemRecord> existingRecord = findByUpc(upc);
        if (existingRecord.isEmpty()) {
            logger.warn("Record not found with UPC: {}", upc);
            return Optional.empty();
        }

        boolean attributeExists = pathExists(existingRecord.get().getData(), attributeName);
        if (attributeExists) {
            logger.info("Attribute path '{}' exists, will update", attributeName);
        } else {
            logger.info("Attribute path '{}' does not exist, will create new attribute", attributeName);
        }

        // Convert array notation [0] to MongoDB dot notation
        String mongoPath = convertToMongoPath(attributeName);
        logger.info("Converting path '{}' to MongoDB format: '{}'", attributeName, mongoPath);

        // Target the exact latest record by its _id to avoid updating a stale duplicate
        Query query = buildIdQuery(existingRecord.get().getId());
        Update update = new Update().set(mongoPath, attributeValue);
        UpdateResult result = mongoTemplate.updateFirst(query, update, GoldenItemRecord.class);

        if (result.getMatchedCount() > 0) {
            Optional<GoldenItemRecord> refreshed = findByUpc(upc);
            return refreshed.isPresent() ? refreshed : existingRecord;
        }
        logger.warn("Failed to update/add attribute '{}' for UPC: {}", attributeName, upc);
        return Optional.empty();
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoConsistency.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.config;

import com.mongodb.MongoClientSettings;
import com.mongodb.ReadConcern;
import com.mongodb.WriteConcern;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.util.concurrent.TimeUnit;

/**
 * Write and read concern for the MongoDB clients and templates that apply it: writes are acknowledged by a majority
 * of the replica set and reads return majority-committed data. The optional write timeout bounds how long a write waits for
 * the majority acknowledgement; a write that hits the timeout may still have been applied.
 */
@Component
public class MongoConsistency {

    private final WriteConcern writeConcern;
    private final ReadConcern readConcern = ReadConcern.MAJORITY;

    public MongoConsistency(@Value("${goldenrecord.mongo.consistency.write-timeout:}") String writeTimeout) {
        this.writeConcern = writeConcernFor(writeTimeout);
    }

    static WriteConcern writeConcernFor(String writeTimeout) {
        if (writeTimeout == null || writeTimeout.isBlank()) {
            return WriteConcern.MAJORITY;
        }
        Duration timeout;
        try {
            timeout = DurationStyle.detectAndParse(writeTimeout.trim());
        } catch (IllegalArgumentException e) {
            throw new IllegalStateException("goldenrecord.mongo.consistency.write-timeout is not a duration: " + writeTimeout, e);
        }
        if (timeout.isZero() || timeout.isNegative()) {
            throw new IllegalStateException("goldenrecord.mongo.consistency.write-timeout must be positive: " + writeTimeout);
        }
        return WriteConcern.MAJORITY.withWTimeout(timeout.toMillis(), TimeUnit.MILLISECONDS);
    }

    public WriteConcern writeConcern() {
        return writeConcern;
    }

    public ReadConcern readConcern() {
        return readConcern;
    }

    public MongoClientSettings.Builder applyTo(MongoClientSettings.Builder settings) {
        return settings.writeConcern(writeConcern).readConcern(readConcern);
    }

    public MongoTemplate applyTo(MongoTemplate template) {
        template.setWriteConcern(writeConcern);
        return template;
    }
}
```

Holds the write and read concern used by the MongoDB clients and templates: majority-acknowledged writes and majority-committed reads. The write timeout comes from a deployment value; when it is blank a write waits for the majority without a limit. An unresolved placeholder, zero or a negative value fails startup. A write that reaches the timeout may still have been applied, so callers keep reporting it through their existing error path.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:40-70.*

```java
// MongoDbConfiguration.java: one new field and the return statement of the golden record template bean method.
// meitemDevMongoTemplate() keeps "return new MongoTemplate(factory, converter);" until the source database decision is made.
import org.springframework.beans.factory.annotation.Autowired;

    // Replaced by the MongoConsistency bean at startup; the default keeps directly constructed instances usable.
    @Autowired(required = false)
    private MongoConsistency mongoConsistency = new MongoConsistency("");

    // meitemGoldenrecordMongoTemplate(...): replaces "return new MongoTemplate(factory, converter);"
            LOGGER.info("Successfully created Golden Record MongoTemplate");
            return mongoConsistency.applyTo(new MongoTemplate(factory, converter));
```

The golden record template now writes with the majority write concern and the optional write timeout. Repository saves, template updates and the session store writes of the golden record database go through it. The source template is not changed here, and the converter setup and the error logging are unchanged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:72-91.*

```java
// MongoDbConfiguration.meitemGoldenrecordFactory(...): the client settings change builds the client from clientSettings(...).
// Start a builder from that result and add mongoConsistency.applyTo(settings); keep every other builder call as the other
// changes write it. meitemDevFactory(...) keeps
// MongoClients.create(clientSettings(connectionString, mongoClientProperties.getSource())) until the source database decision is made.
        MongoClientSettings.Builder settings = MongoClientSettings.builder(clientSettings(connectionString, mongoClientProperties.getGoldenRecord()));
        mongoConsistency.applyTo(settings);
        return new SimpleMongoClientDatabaseFactory(MongoClients.create(settings.build()), mongo.getDatabase());
```

Sets the same write concern and the majority read concern as defaults of the golden record client. This covers writes made through raw collections (the audit inserts) and every read, including reads inside causally consistent sessions, which need majority reads for their guarantee. The source client keeps the driver defaults; it is built exactly as the client timeout settings fix builds it.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/ReadYourWrites.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.service;

import com.mongodb.ClientSessionOptions;
import com.mongodb.client.ClientSession;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.SessionCallback;
import org.springframework.transaction.support.TransactionSynchronizationManager;

/**
 * Runs a write and the reads of the same record that follow it in one causally consistent session, so the reads
 * observe the write even when a primary election happens in between. Inside an active MongoDB transaction the work
 * runs on the transaction's own session instead of opening a second one.
 */
public final class ReadYourWrites {

    static final ClientSessionOptions CAUSAL = ClientSessionOptions.builder().causallyConsistent(true).build();

    private ReadYourWrites() {
    }

    public static <T> T run(MongoTemplate template, SessionCallback<T> work) {
        if (TransactionSynchronizationManager.hasResource(template.getMongoDatabaseFactory())) {
            return work.doInSession(template);
        }
        return template.withSession(CAUSAL).execute(work, ClientSession::close);
    }
}
```

Opens one causally consistent session for a write and the reads that follow it, and always closes the session. When a MongoDB transaction is already active for the same database it runs the work on the plain template, which joins that transaction.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:122-146.*

```java
// GoldenItemRecordService.java: findByUpc/findByItemId delegate to session-aware helpers, and only the write-then-read
// tail of the four attribute update methods changes. The existence and path checks before each tail stay as they are.
import org.springframework.data.mongodb.core.MongoOperations;

    public Optional<GoldenItemRecord> findByUpc(String upc) {
        logger.info("Finding latest record by UPC: {}", upc);
        return findLatestByUpc(mongoTemplate, upc);
    }

    public Optional<GoldenItemRecord> findByItemId(String itemId) {
        logger.info("Finding latest record by Item ID: {}", itemId);
        return findLatestByItemId(mongoTemplate, itemId);
    }

    private Optional<GoldenItemRecord> findLatestByUpc(MongoOperations ops, String upc) {
        Query query = new Query(Criteria.where("upc").is(upc))
                .with(Sort.by(Sort.Direction.DESC, "metaData.goldenRecordUpdatedOn"))
                .limit(1);
        return Optional.ofNullable(ops.findOne(query, GoldenItemRecord.class));
    }

    private Optional<GoldenItemRecord> findLatestByItemId(MongoOperations ops, String itemId) {
        Query query = new Query(Criteria.where("itemId").is(itemId))
                .with(Sort.by(Sort.Direction.DESC, "metaData.goldenRecordUpdatedOn"))
                .limit(1);
        return Optional.ofNullable(ops.findOne(query, GoldenItemRecord.class));
    }

    // updateRecordAttribute(...): tail after the attribute path check
        Query query = buildIdQuery(id);
        Update update = new Update().set(attributeName, attributeValue);
        return ReadYourWrites.run(mongoTemplate, ops -> {
            UpdateResult result = ops.updateFirst(query, update, GoldenItemRecord.class);
            if (result.getMatchedCount() > 0) {
                Optional<GoldenItemRecord> refreshed = Optional.ofNullable(ops.findOne(buildIdQuery(id), GoldenItemRecord.class));
                return refreshed.isPresent() ? refreshed : existingRecord;
            }
            logger.warn("Failed to update attribute '{}' for record ID: {}", attributeName, id);
            return Optional.empty();
        });

    // updateRecordAttributes(...): tail after the attribute path checks
        Query query = buildIdQuery(id);
        Update update = new Update();
        for (Map.Entry<String, Object> entry : attributes.entrySet()) {
            update.set(entry.getKey(), entry.getValue());
        }
        return ReadYourWrites.run(mongoTemplate, ops -> {
            UpdateResult result = ops.updateFirst(query, update, GoldenItemRecord.class);
            if (result.getMatchedCount() > 0) {
                return Optional.ofNullable(ops.findOne(buildIdQuery(id), GoldenItemRecord.class));
            }
            logger.warn("Failed to update attributes for record ID: {}", id);
            return Optional.empty();
        });

    // updateRecordAttributeByUpc(...): tail after the MongoDB path conversion
        // Target the exact latest record by its _id to avoid updating a stale duplicate
        Query query = buildIdQuery(existingRecord.get().getId());
        Update update = new Update().set(mongoPath, attributeValue);
        return ReadYourWrites.run(mongoTemplate, ops -> {
            UpdateResult result = ops.updateFirst(query, update, GoldenItemRecord.class);
            if (result.getMatchedCount() > 0) {
                Optional<GoldenItemRecord> refreshed = findLatestByUpc(ops, upc);
                return refreshed.isPresent() ? refreshed : existingRecord;
            }
            logger.warn("Failed to update/add attribute '{}' for UPC: {}", attributeName, upc);
            return Optional.empty();
        });

    // updateRecordAttributeByItemId(...): tail after the MongoDB path conversion
        // Target the exact latest record by its _id
        Query query = buildIdQuery(existingRecord.get().getId());
        Update update = new Update().set(mongoPath, attributeValue);
        return ReadYourWrites.run(mongoTemplate, ops -> {
            UpdateResult result = ops.updateFirst(query, update, GoldenItemRecord.class);
            if (result.getMatchedCount() > 0) {
                Optional<GoldenItemRecord> refreshed = findLatestByItemId(ops, itemId);
                return refreshed.isPresent() ? refreshed : existingRecord;
            }
            logger.warn("Failed to update attribute '{}' for Item ID: {}", attributeName, itemId);
            return Optional.empty();
        });
```

The update and the read that returns the refreshed record now run in the same causally consistent session, so the response shows the change even if the primary changes between the two calls. The existence and path checks, the returned values and the empty results are unchanged; the refresh reads by id use a template query equivalent to the repository lookup, and the refresh no longer repeats the 'Finding latest record' info line.

*Target `src/main/resources/application.yml`.*

```yaml
# Merge these keys into the existing goldenrecord: mapping (it already holds publish); do not add a second goldenrecord: key.
goldenrecord:
  mongo:
    consistency:
      # Upper bound for the majority acknowledgement of a write, as a duration. Blank: wait without a limit.
      # A write that reaches this limit may still have been applied.
      write-timeout: ${GOLDENRECORD_MONGO_WRITE_TIMEOUT:}
```

Adds the write timeout setting under the existing goldenrecord mapping. Blank keeps writes waiting for the majority acknowledgement without a limit; operators set a bounded value per environment.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:72-91.*

```java
// MongoDbConfiguration.java: the MEITEM source template and client get the same concerns as the golden record ones.
// Only the two mongoConsistency.applyTo lines are new; the field and the golden record lines come from the golden record change.

    // meitemDevMongoTemplate(): replaces "return new MongoTemplate(factory, converter);"
            LOGGER.info("Successfully created Dev MongoTemplate");
            return mongoConsistency.applyTo(new MongoTemplate(factory, converter));

    // meitemDevFactory(...), after the connection string is built. Shown as it reads once the MongoDB metrics listeners are
    // wired: keep the "if (mongoClientMetrics != null)" block when it is there and leave it out while it is not.
        MongoClientSettings.Builder settings = MongoClientSettings.builder(
                clientSettings(connectionString, mongoClientProperties.getSource()));
        mongoConsistency.applyTo(settings);
        if (mongoClientMetrics != null) {
            mongoClientMetrics.apply(settings);
        }
        return new SimpleMongoClientDatabaseFactory(MongoClients.create(settings.build()), mongo.getDatabase());
```

Gives the MEITEM source template the majority write concern and the source client the majority write and read concern, in the same way as the golden record template and client. It waits for the decision whether the source database follows the same durability and consistency contract; until then the source client keeps the driver defaults. The source factory is shown as it reads once the MongoDB metrics listeners are wired; their block stays when it is there.

**Notes:** Every write, including session saves, waits for majority acknowledgement, so measure request latency after rollout. With the write timeout blank, a write during a loss of majority waits until majority returns or a socket timeout ends it. Whether the source database belongs to the Global Cluster is not decided, so its client keeps the driver defaults until that is settled.

### Caching / State Consistency

#### P1-004: The attribute mapping is loaded once at startup and stays empty for the life of the pod after a MongoDB failure

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** The attribute mapping loads once in a constructor that swallows any failure, so a pod started during a MongoDB outage keeps empty mappings until restart.

**What does this solve:** A pod that started while MongoDB was unavailable serves the correct mappings after MongoDB returns, without a restart, and operators can see when a pod lacks its mapping.

**Resiliency Impact:** A MongoDB election or partition during pod start leaves that pod without mappings while it reports ready; mapping endpoints return empty results and pods started at different times serve different mapping sets.

**Recommended Fix:** Keep the constructor load, reload single-flight on the next access while the last load failed, optionally spaced by a retry interval, publish mappings as one immutable set, clear dependent response caches after a successful reload, and expose a non-gating `attributeMappings` health component.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java`:67-99

```java
    private void loadMappingsFromMongo() {
        try {
            List<org.bson.Document> docs = goldenRecordMongoTemplate.findAll(org.bson.Document.class, MAPPING_COLLECTION);
            if (docs == null || docs.isEmpty()) {
                log.warn("Mongo mapping collection {} returned no documents — service will have no mappings", MAPPING_COLLECTION);
                return;
            }

            int loadedCount = 0;
            for (org.bson.Document doc : docs) {
                String grPath = cleanValue(getStringField(doc, "GRPath"));
                if (grPath == null) {
                    continue;
                }

                String sourceCollection = cleanValue(getStringField(doc, "SourceCollection"));
                String sourceAttributePath = cleanValue(getStringField(doc, "SourceAttributePath"));
                String sourceAttributeName = cleanValue(getStringField(doc, "SourceAttributeName"));

                String odsFullPath = buildOdsPath(sourceCollection, sourceAttributePath, sourceAttributeName);
                if (odsFullPath == null) {
                    continue;
                }

                registerMapping(grPath, sourceCollection, odsFullPath, sourceAttributePath, sourceAttributeName);
                loadedCount++;
            }

            log.info("Loaded {} mappings from Mongo collection {}", loadedCount, MAPPING_COLLECTION);
        } catch (Throwable ex) {
            log.error("Failed to load mappings from Mongo collection {} — service will have no mappings", MAPPING_COLLECTION, ex);
        }
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java`:62-65

```java
    public AttributeMappingService(@Qualifier("meitemGoldenrecordMongoTemplate") MongoTemplate goldenRecordMongoTemplate) {
        this.goldenRecordMongoTemplate = goldenRecordMongoTemplate;
        loadMappingsFromMongo();
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java`:67-99.*

```java
package com.albertsons.meitem.goldenrecord.service;

import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.cache.Cache;
import org.springframework.cache.CacheManager;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.stereotype.Service;

import java.time.Duration;
import java.util.*;
import java.util.concurrent.locks.ReentrantLock;
import java.util.function.LongSupplier;

/**
 * Service for mapping Golden Record attributes to ODS attributes.
 * Mappings are loaded from MongoDB collection {@code gr_attributeMapping}
 * in the meitemgoldenrecord database. A failed load is retried on a later access (one reload at a time), so a pod that
 * started while MongoDB was unavailable gets its mappings without a restart; an empty collection is retried only when a
 * retry interval is configured. A successful load is kept. When a reload succeeds, the response caches that were filled
 * from the missing mapping are cleared.
 */
@Service
@Slf4j
public class AttributeMappingService {

    public enum LoadState { NOT_LOADED, LOADED, EMPTY, FAILED }

    public static class MappingEntry {
        private final String grPath;
        private final String odsCollection;
        private final String odsPath;
        private final String odsAttributePath;
        private final String odsAttributeName;

        public MappingEntry(String grPath, String odsCollection, String odsPath, String odsAttributePath, String odsAttributeName) {
            this.grPath = grPath;
            this.odsCollection = odsCollection;
            this.odsPath = odsPath;
            this.odsAttributePath = odsAttributePath;
            this.odsAttributeName = odsAttributeName;
        }

        public String getGrPath() {
            return grPath;
        }

        public String getOdsCollection() {
            return odsCollection;
        }

        public String getOdsPath() {
            return odsPath;
        }

        public String getOdsAttributePath() {
            return odsAttributePath;
        }

        public String getOdsAttributeName() {
            return odsAttributeName;
        }
    }

    /** One complete, immutable-after-publication set of mappings; a reload swaps the whole set at once. */
    private static final class MappingSnapshot {
        private static final MappingSnapshot EMPTY = new MappingSnapshot();

        private final Map<String, String> grToOdsPathMapping = new LinkedHashMap<>();
        private final Map<String, String> grToOdsCollectionMapping = new LinkedHashMap<>();
        private final Map<String, MappingEntry> mappingEntries = new LinkedHashMap<>();
    }

    private static final String MAPPING_COLLECTION = "gr_attributeMapping";

    /** Response caches whose entries are built from the mapping (the mapping paths and the combined and ODS lookups by UPC). */
    static final List<String> MAPPING_RESPONSE_CACHES = List.of("grOdsMappingPaths", "combinedByUpc", "odsDataByUpc");

    private final MongoTemplate goldenRecordMongoTemplate;
    private final LongSupplier nanoTime;
    private final ReentrantLock reloadLock = new ReentrantLock();
    private volatile MappingSnapshot snapshot = MappingSnapshot.EMPTY;
    private volatile LoadState loadState = LoadState.NOT_LOADED;
    private volatile long lastAttemptNanos;
    private volatile Duration retryInterval;
    private volatile ObjectProvider<CacheManager> cacheManagers;

    @Autowired
    public AttributeMappingService(@Qualifier("meitemGoldenrecordMongoTemplate") MongoTemplate goldenRecordMongoTemplate) {
        this(goldenRecordMongoTemplate, System::nanoTime);
    }

    AttributeMappingService(MongoTemplate goldenRecordMongoTemplate, LongSupplier nanoTime) {
        this.goldenRecordMongoTemplate = goldenRecordMongoTemplate;
        this.nanoTime = nanoTime;
        loadMappingsFromMongo();
    }

    /** Minimum spacing between reload attempts after a failed or empty load. Blank: no spacing, still one attempt at a time. */
    @Autowired
    void setRetryInterval(@Value("${goldenrecord.health.attribute-mapping.retry-interval:}") Duration retryInterval) {
        this.retryInterval = retryInterval;
    }

    /** Set after construction, so the constructor load never touches a cache. */
    @Autowired
    void setCacheManagers(ObjectProvider<CacheManager> cacheManagers) {
        this.cacheManagers = cacheManagers;
    }

    public LoadState getLoadState() {
        return loadState;
    }

    public int getMappingCount() {
        return snapshot.mappingEntries.size();
    }

    /** Current mappings; reloads first when the last load failed or found nothing and a retry is due. Never blocks on another reload. */
    private MappingSnapshot current() {
        if (loadState != LoadState.LOADED && retryDue() && reloadLock.tryLock()) {
            try {
                if (loadState != LoadState.LOADED && retryDue()) {
                    loadMappingsFromMongo();
                    if (loadState == LoadState.LOADED) {
                        clearMappingResponses();
                    }
                }
            } finally {
                reloadLock.unlock();
            }
        }
        return snapshot;
    }

    private boolean retryDue() {
        Duration interval = retryInterval;
        if (interval == null) {
            // Without an interval only a failed load is retried; an empty collection would otherwise be read on every lookup.
            return loadState != LoadState.EMPTY;
        }
        return nanoTime.getAsLong() - lastAttemptNanos >= interval.toNanos();
    }

    /** Responses cached while the mapping was missing would otherwise be served until restart (no time-to-live by default). */
    private void clearMappingResponses() {
        ObjectProvider<CacheManager> provider = cacheManagers;
        CacheManager cacheManager = provider == null ? null : provider.getIfAvailable();
        if (cacheManager == null) {
            return;
        }
        for (String name : MAPPING_RESPONSE_CACHES) {
            Cache cache = cacheManager.getCache(name);
            if (cache != null) {
                cache.clear();
            }
        }
        log.info("Attribute mappings reloaded; cleared cached responses of {}", MAPPING_RESPONSE_CACHES);
    }

    private void loadMappingsFromMongo() {
        lastAttemptNanos = nanoTime.getAsLong();
        try {
            List<org.bson.Document> docs = goldenRecordMongoTemplate.findAll(org.bson.Document.class, MAPPING_COLLECTION);
            if (docs == null || docs.isEmpty()) {
                log.warn("Mongo mapping collection {} returned no documents — service will have no mappings", MAPPING_COLLECTION);
                loadState = LoadState.EMPTY;
                return;
            }

            MappingSnapshot loaded = new MappingSnapshot();
            int loadedCount = 0;
            for (org.bson.Document doc : docs) {
                String grPath = cleanValue(getStringField(doc, "GRPath"));
                if (grPath == null) {
                    continue;
                }

                String sourceCollection = cleanValue(getStringField(doc, "SourceCollection"));
                String sourceAttributePath = cleanValue(getStringField(doc, "SourceAttributePath"));
                String sourceAttributeName = cleanValue(getStringField(doc, "SourceAttributeName"));

                String odsFullPath = buildOdsPath(sourceCollection, sourceAttributePath, sourceAttributeName);
                if (odsFullPath == null) {
                    continue;
                }

                registerMapping(loaded, grPath, sourceCollection, odsFullPath, sourceAttributePath, sourceAttributeName);
                loadedCount++;
            }

            snapshot = loaded;
            loadState = LoadState.LOADED;
            log.info("Loaded {} mappings from Mongo collection {}", loadedCount, MAPPING_COLLECTION);
        } catch (Throwable ex) {
            loadState = LoadState.FAILED;
            log.error("Failed to load mappings from Mongo collection {} — service will have no mappings", MAPPING_COLLECTION, ex);
        }
    }

    private String getStringField(org.bson.Document doc, String key) {
        Object value = doc.get(key);
        return value == null ? null : value.toString();
    }

    private String buildOdsPath(String odsCollection, String odsPath, String odsAttributeName) {
        if (odsPath != null && odsAttributeName != null) {
            if (odsPath.endsWith(".")) {
                return normalizeOdsPath(odsCollection, odsPath + odsAttributeName);
            }
            return normalizeOdsPath(odsCollection, odsPath.contains(odsAttributeName) ? odsPath : odsPath + "." + odsAttributeName);
        }
        if (odsPath != null) {
            return normalizeOdsPath(odsCollection, odsPath);
        }
        return normalizeOdsPath(odsCollection, odsAttributeName);
    }

    private String normalizeOdsPath(String odsCollection, String odsFullPath) {
        if (odsFullPath == null || odsFullPath.isBlank()) {
            return null;
        }

        String normalizedCollection = normalizeCollectionName(odsCollection);
        String normalizedPath = odsFullPath.trim().replaceAll("\\.+", ".").replaceAll("^\\.|\\.$", "");

        if (normalizedCollection != null) {
            String lowerPath = normalizedPath.toLowerCase(Locale.ROOT);
            if (lowerPath.startsWith(normalizedCollection + ".")) {
                return normalizedPath;
            }
            return normalizedCollection + "." + normalizedPath;
        }
        return normalizedPath.isBlank() ? null : normalizedPath;
    }

    private String normalizeCollectionName(String collection) {
        if (collection == null || collection.isBlank()) {
            return null;
        }
        return collection.trim().toLowerCase(Locale.ROOT);
    }

    private void registerMapping(MappingSnapshot target, String grPath, String odsCollection, String odsFullPath,
                                 String odsAttributePath, String odsAttributeName) {
        if (grPath == null || grPath.isBlank()) {
            return;
        }

        String normalizedCollection = normalizeCollectionName(odsCollection);
        target.grToOdsPathMapping.put(grPath, odsFullPath);
        target.grToOdsCollectionMapping.put(grPath, normalizedCollection);
        target.mappingEntries.put(grPath, new MappingEntry(grPath, normalizedCollection, odsFullPath, odsAttributePath, odsAttributeName));
    }

    private String cleanValue(String value) {
        if (value == null) {
            return null;
        }
        String cleaned = value.replace("\n", "").replace("\r", "").replaceAll("\\s+", "");
        cleaned = cleaned.trim();
        return cleaned.isEmpty() ? null : cleaned;
    }

    /**
     * Get the ODS attribute path for a given Golden Record path
     */
    public String getOdsPath(String grPath) {
        return current().grToOdsPathMapping.get(grPath);
    }

    public String getOdsCollection(String grPath) {
        return current().grToOdsCollectionMapping.get(grPath);
    }

    public String getOdsAttributePath(String grPath) {
        MappingEntry entry = current().mappingEntries.get(grPath);
        return entry == null ? null : entry.getOdsAttributePath();
    }

    public String getOdsAttributeName(String grPath) {
        MappingEntry entry = current().mappingEntries.get(grPath);
        return entry == null ? null : entry.getOdsAttributeName();
    }

    public MappingEntry getMappingEntry(String grPath) {
        return current().mappingEntries.get(grPath);
    }

    /**
     * Check if a Golden Record path has a corresponding ODS mapping
     */
    public boolean hasOdsMapping(String grPath) {
        return current().grToOdsPathMapping.containsKey(grPath);
    }

    /**
     * Get all mapped GR paths
     */
    public Set<String> getMappedGrPaths() {
        return current().grToOdsPathMapping.keySet();
    }

    public Set<String> getMappedOdsCollections() {
        Set<String> collections = new LinkedHashSet<>();
        for (String collection : current().grToOdsCollectionMapping.values()) {
            if (collection != null && !collection.isBlank()) {
                collections.add(collection);
            }
        }
        return collections;
    }

    public List<MappingEntry> getMappingEntries() {
        return new ArrayList<>(current().mappingEntries.values());
    }

    /**
     * Extract value from nested ODS data using path
     */
    public Object extractOdsValue(Object odsData, String odsPath) {
        if (odsData == null || odsPath == null) {
            return null;
        }

        if (!(odsData instanceof Map)) {
            return null;
        }

        @SuppressWarnings("unchecked")
        Map<String, Object> data = (Map<String, Object>) odsData;

        String[] pathParts = odsPath.split("\\.");
        Object current = data;

        for (String part : pathParts) {
            if (current instanceof Map) {
                @SuppressWarnings("unchecked")
                Map<String, Object> currentMap = (Map<String, Object>) current;
                current = currentMap.get(part);
                if (current == null) {
                    return null;
                }
            } else {
                return null;
            }
        }

        return current;
    }
}
```

Keeps the load in the constructor but records whether it succeeded. While the last load failed, the next access reloads first (one reload at a time; callers that find a reload running get the current mappings without waiting), optionally spaced by the retry interval. An empty collection is retried only when the retry interval is set, so a legitimately empty collection is not read again on every lookup. A successful load is kept for the life of the pod, as today. When a reload succeeds, the service clears the three response caches whose entries are built from the mapping (mapping paths, combined lookup and ODS lookup by UPC) through the application's cache manager, so responses cached while the mapping was missing are not served until a restart; the constructor load and accesses in the loaded state never clear anything. The mappings are now swapped as one complete set, so a reload never exposes a half-filled map to concurrent readers. Mapping content, normalization, log messages and every public method are unchanged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/health/AttributeMappingHealthIndicator.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.health;

import com.albertsons.meitem.goldenrecord.service.AttributeMappingService;
import io.micrometer.core.instrument.Gauge;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.binder.MeterBinder;
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.HealthIndicator;
import org.springframework.stereotype.Component;

/**
 * Status of the GR-to-ODS attribute mapping ("attributeMappings"). UP with the mapping count once loaded, UNKNOWN while
 * the mapping is missing and being retried, never DOWN: most traffic does not use the mapping endpoints, so a missing
 * mapping must not change readiness, liveness or the aggregate HTTP status. It belongs to no probe group and only reads
 * state; it never triggers a database load.
 */
@Component("attributeMappingsHealthIndicator")
public class AttributeMappingHealthIndicator implements HealthIndicator, MeterBinder {

    private final AttributeMappingService mappings;

    public AttributeMappingHealthIndicator(AttributeMappingService mappings) {
        this.mappings = mappings;
    }

    @Override
    public Health health() {
        AttributeMappingService.LoadState state = mappings.getLoadState();
        Health.Builder builder = state == AttributeMappingService.LoadState.LOADED ? Health.up() : Health.unknown();
        return builder.withDetail("state", state.name()).withDetail("mappings", mappings.getMappingCount()).build();
    }

    @Override
    public void bindTo(MeterRegistry registry) {
        Gauge.builder("goldenrecord.attribute.mappings", mappings, AttributeMappingService::getMappingCount)
                .description("Attribute mappings currently loaded")
                .register(registry);
        Gauge.builder("goldenrecord.attribute.mappings.available", mappings,
                        service -> service.getLoadState() == AttributeMappingService.LoadState.LOADED ? 1 : 0)
                .description("1 when the attribute mapping is loaded, 0 while it is missing and being retried")
                .register(registry);
    }
}
```

Adds a status signal for the mapping that operators can read without affecting traffic: a health component that is UP once loaded and UNKNOWN otherwise (never DOWN, in no probe group), plus two gauges on the existing metrics endpoint for the loaded count and availability.

*Target `src/main/resources/application.yml`:58-64.*

```yaml
# Merge into the existing goldenrecord: mapping; do not add a second top-level key.
# goldenrecord.health is a new block; attribute-mapping is its only entry.
goldenrecord:
  health:
    attribute-mapping:
      # Minimum spacing between reloads after a failed or empty load. Blank: retry a failed load on the next access,
      # one at a time, and do not retry an empty collection.
      retry-interval: ${GOLDENRECORD_HEALTH_ATTRIBUTE_MAPPING_RETRY_INTERVAL:}
```

Declares the optional retry spacing as a deployment value under the existing goldenrecord block. Blank keeps the simplest safe behavior: a failed load is retried on the next access, never more than one reload at a time, and an empty collection is not retried.

**Notes:** With the retry interval blank, each mapping access after a failed load can start one reload whose caller waits up to the database client timeouts, so set the interval if that load matters. Mapping responses cached while the mapping was missing are cleared only after a reload succeeds, and a reload starts only on the next uncached mapping use. Undo by reverting the mapping service and removing the health component.

**MSFT Reference:** [Handle transient faults (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/handle-transient-faults)

### Resource Management / Memory Bounds

#### P1-005: Unbounded MongoDB result sets and in-memory collections can exhaust the heap

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Unauthenticated endpoints load whole collections into memory, and scan results, the seven-day item list, and caches grow without bounds.

**What does this solve:** Scan results for many distinct filters no longer accumulate for the pod's lifetime, the unique-attributes endpoint stops holding a whole collection, and operators can cap the remaining large responses and lists once agreed.

**Resiliency Impact:** One request for the full golden record collection, a burst of distinct scan filters, or a high-volume day on the topic can exhaust the heap, restarting the pod and dropping its in-flight work and statistics.

**Recommended Fix:** Stream the unique-attributes query through a cursor and drop completed scan results older than the reuse window; once agreed, refuse a full-collection read above a configured maximum with HTTP 400 and cap retained scan results and the seven-day item list.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:77-87

```java
    @GetMapping
    @Operation(summary = "Get all records", description = "Retrieve all golden item records from the database")
    @ApiResponses(value = {
        @ApiResponse(responseCode = "200", description = "Successfully retrieved all records",
                content = @Content(mediaType = "application/json", schema = @Schema(implementation = GoldenItemRecord.class)))
    })
    public ResponseEntity<List<GoldenItemRecord>> getAllRecords() {
        logger.info("GET /api/v1/golden-records - Fetching all records");
        List<GoldenItemRecord> records = service.getAllRecords();
        return ResponseEntity.ok(records);
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:314-369

```java
    @GetMapping("/mapping/unique-msp-goldenrecord-attributes")
    @Operation(summary = "Get unique MSP GoldenRecord attributes by group/category", description = "Extract unique GoldenRecord attributes from mspGoldenRecord database, filtered by SMIC group code and optional GR category")
    @ApiResponses(value = {
        @ApiResponse(responseCode = "200", description = "Unique MSP GoldenRecord attributes retrieved")
    })
    public ResponseEntity<?> getUniqueMspGoldenRecordAttributesByGroupCategory(
            @Parameter(description = "Golden record collection name")
            @RequestParam(defaultValue = "gr_goldenitemrecord") String collection,
            @Parameter(description = "SMIC Group Code")
            @RequestParam(required = false) String smicGroupCode,
            @Parameter(description = "GoldenRecord category (top-level GR path segment, e.g., categorySpecific)")
            @RequestParam(required = false) String category) {

        logger.info("GET /api/v1/golden-records/mapping/unique-msp-goldenrecord-attributes - collection: {}, smicGroupCode: {}, category: {}",
                collection, smicGroupCode, category);

        if (collection == null || collection.trim().isEmpty()) {
            return ResponseEntity.badRequest().body(Map.of("error", "Collection parameter is required"));
        }

        String normalizedCategory = category == null ? "" : category.trim();
        String normalizedGroupCode = smicGroupCode == null ? "" : smicGroupCode.trim();

        // Build query to fetch documents with the SMIC group code
        Query query = new Query();
        if (!normalizedGroupCode.isEmpty()) {
            List<Object> smicGroupCodeCandidates = new ArrayList<>();
            smicGroupCodeCandidates.add(normalizedGroupCode);
            try {
                smicGroupCodeCandidates.add(Integer.parseInt(normalizedGroupCode));
            } catch (NumberFormatException ignored) {
                // Non-numeric value, keep string match only
            }

            Pattern smicGroupCodeRegex = Pattern.compile("^\\s*" + Pattern.quote(normalizedGroupCode) + "\\s*$", Pattern.CASE_INSENSITIVE);
            Criteria smicValueCriteria = new Criteria().orOperator(
                Criteria.where("smicGroupCode").in(smicGroupCodeCandidates),
                Criteria.where("smicGroupCode").regex(smicGroupCodeRegex)
            );

            query.addCriteria(new Criteria().orOperator(
                Criteria.where("tradeItemClassification").elemMatch(smicValueCriteria),
                Criteria.where("rawDocument.tradeItemClassification").elemMatch(smicValueCriteria),
                new Criteria().orOperator(
                    Criteria.where("tradeItemClassification.smicGroupCode").in(smicGroupCodeCandidates),
                    Criteria.where("tradeItemClassification.smicGroupCode").regex(smicGroupCodeRegex)
                ),
                new Criteria().orOperator(
                    Criteria.where("rawDocument.tradeItemClassification.smicGroupCode").in(smicGroupCodeCandidates),
                    Criteria.where("rawDocument.tradeItemClassification.smicGroupCode").regex(smicGroupCodeRegex)
                )
            ));
        }

        // Fetch documents from the database
        List<Document> documents = goldenRecordMongoTemplate.find(query, Document.class, collection);
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:77-92

```java
    // Per-topic rolling deque of message timestamps (epoch ms) for matched records — 24h window
    private final Map<String, ConcurrentLinkedDeque<Long>> topicTimestamps = new ConcurrentHashMap<>();
    // True once the initial 24h catch-up for a topic is complete
    private final Map<String, AtomicBoolean> topicCaughtUp = new ConcurrentHashMap<>();
    // Epoch ms of the last poll activity per topic (24h consumer)
    private final Map<String, AtomicLong> topicLastPollMs = new ConcurrentHashMap<>();

    // Per-topic rolling deque of message timestamps (epoch ms) for matched records — 7-day window
    private final Map<String, ConcurrentLinkedDeque<Long>> topicTimestamps7d = new ConcurrentHashMap<>();
    // Per-topic rolling deque of matched item details for 7-day window
    private final Map<String, ConcurrentLinkedDeque<Map<String, Object>>> topicItems7d = new ConcurrentHashMap<>();
    // True once the initial 7-day catch-up for a topic is complete
    private final Map<String, AtomicBoolean> topicCaughtUp7d = new ConcurrentHashMap<>();

    // Flag to stop consumer threads on shutdown
    private final AtomicBoolean running = new AtomicBoolean(true);
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java`:172-178

```java
        // Cache layout: [timestampMs, resultMap, diffItems, scanInProgress, noRankItems, notInGrItems].
        cache.put(cacheKey, new Object[]{System.currentTimeMillis(),
                Collections.unmodifiableMap(new LinkedHashMap<>(result)),
                Collections.unmodifiableList(new ArrayList<>(diffItems)),
                Boolean.FALSE,
                Collections.unmodifiableList(new ArrayList<>(noRankItems)),
                Collections.unmodifiableList(new ArrayList<>(notInGrItems))});
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java`:31-32

```java
    // Caches the working collection name variant to avoid redundant retry queries
    private final ConcurrentHashMap<String, String> collectionNameCache = new ConcurrentHashMap<>();
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:314-369.*

```java
import java.util.Iterator;
import java.util.stream.Stream;

    // getUniqueMspGoldenRecordAttributesByGroupCategory: replaces the find(...) call, the "Found {} documents" log line and
    // the extraction loop. Documents are read one at a time from the cursor; only the attribute paths are kept.
        Set<String> seenAttributePaths = new LinkedHashSet<>();
        List<String> uniqueAttributePaths = new ArrayList<>();
        long documentCount = 0;
        try (Stream<Document> documents = goldenRecordMongoTemplate.stream(query, Document.class, collection)) {
            Iterator<Document> cursor = documents.iterator();
            while (cursor.hasNext()) {
                extractAttributePaths(cursor.next(), "", seenAttributePaths, uniqueAttributePaths, normalizedCategory);
                documentCount++;
            }
        }

        logger.info("Found {} documents for SMIC group code: {}", documentCount, normalizedGroupCode);
```

The unique-attributes endpoint reads the matching documents through a cursor and keeps only the attribute paths, instead of loading every matching document of the requested collection into a list first. The query, the document order, the extracted paths, the response and the error behavior are unchanged (a read failure still propagates before any response is written); the log line now reports the number of documents read after the loop.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:77-87.*

```java
import org.springframework.beans.factory.annotation.Value;

    // Largest number of records GET /api/v1/golden-records returns; null (blank setting) returns the whole collection as today.
    private Integer allRecordsMax;

    @Value("${goldenrecord.bounds.all-records.max:}")
    void setAllRecordsMax(Integer allRecordsMax) {
        if (allRecordsMax != null && (allRecordsMax < 1 || allRecordsMax == Integer.MAX_VALUE)) {
            throw new IllegalStateException("goldenrecord.bounds.all-records.max must be a positive number");
        }
        this.allRecordsMax = allRecordsMax;
    }

    public ResponseEntity<?> getAllRecords() {
        logger.info("GET /api/v1/golden-records - Fetching all records");
        if (allRecordsMax == null) {
            List<GoldenItemRecord> records = service.getAllRecords();
            return ResponseEntity.ok(records);
        }
        // Reads one record more than the maximum to know whether the collection is larger, never the whole collection.
        List<GoldenItemRecord> records = service.getRecordsUpTo(allRecordsMax + 1);
        if (records.size() > allRecordsMax) {
            logger.warn("GET /api/v1/golden-records refused: the collection holds more than {} records", allRecordsMax);
            return ResponseEntity.badRequest().body(Map.of("error",
                    "The collection holds more than " + allRecordsMax + " records; query by UPC, item or id instead"));
        }
        return ResponseEntity.ok(records);
    }
```

With goldenrecord.bounds.all-records.max set, the endpoint reads at most one record more than the maximum and refuses a larger collection with HTTP 400 and a message, so one request can no longer load the whole collection into the heap. Blank keeps today's behavior. The value is a deployment decision (no number is proposed).

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`.*

```java
import org.springframework.data.domain.PageRequest;

    /** At most maxRecords records, read through the repository like getAllRecords. */
    public List<GoldenItemRecord> getRecordsUpTo(int maxRecords) {
        logger.info("Fetching at most {} records", maxRecords);
        return repository.findAll(PageRequest.of(0, maxRecords)).getContent();
    }
```

A new read that returns at most the requested number of records through the same repository as getAllRecords; getAllRecords is unchanged.

*Target `src/main/resources/application.yml`.*

```yaml
# Add under the existing goldenrecord: mapping.
goldenrecord:
  bounds:
    all-records:
      # Largest number of records GET /api/v1/golden-records returns; blank returns the whole collection as today.
      max: ${GOLDENRECORD_BOUNDS_ALL_RECORDS_MAX:}
```

Deployment value for the optional maximum; the blank default keeps returning the whole collection.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java`:172-178.*

```java
    // computeUncached: one new call directly after the existing completion cache.put(...) (the put itself is unchanged).
        purgeExpiredResults();

    /**
     * Drops results older than the reuse window. No reader serves such an entry (countDifferences, getScanPage and
     * triggerScanIfNeeded treat it exactly like a missing one), so only memory changes; a scan still running re-publishes its entry.
     */
    private void purgeExpiredResults() {
        long now = System.currentTimeMillis();
        cache.entrySet().removeIf(entry -> now - (long) entry.getValue()[0] >= CACHE_TTL_MS);
    }
```

When a scan completes, results older than the reuse window are removed from the result map. Today they are never removed, so every distinct filter combination keeps its full diff, no-rank and not-in-GR item lists for the life of the pod. No reader serves an expired entry (all three readers treat it exactly like a missing one), so responses are unchanged. Merge note: keep this call directly after the completion cache.put when the shutdown and partial-result changes edit computeUncached.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java`:172-178.*

```java
import org.springframework.beans.factory.annotation.Value;
import java.util.Comparator;

    // Most completed comparison results kept; null (blank setting) keeps every result for its reuse window as today.
    private Integer resultsMaxEntries;

    @Value("${goldenrecord.bounds.health-claims-results.max-entries:}")
    void setResultsMaxEntries(Integer resultsMaxEntries) {
        if (resultsMaxEntries != null && resultsMaxEntries < 1) {
            throw new IllegalStateException("goldenrecord.bounds.health-claims-results.max-entries must be a positive number");
        }
        this.resultsMaxEntries = resultsMaxEntries;
    }

    // computeUncached: directly after purgeExpiredResults().
        evictOldestResults();

    /** Drops the oldest completed results beyond the configured maximum; results of running scans are never dropped. */
    private void evictOldestResults() {
        if (resultsMaxEntries == null) {
            return;
        }
        int excess = cache.size() - resultsMaxEntries;
        if (excess <= 0) {
            return;
        }
        cache.entrySet().stream()
                .filter(entry -> !(entry.getValue().length >= 4 && Boolean.TRUE.equals(entry.getValue()[3])))
                .sorted(Comparator.comparingLong((Map.Entry<String, Object[]> entry) -> (long) entry.getValue()[0]))
                .limit(excess)
                .forEach(entry -> cache.remove(entry.getKey(), entry.getValue()));
    }
```

With goldenrecord.bounds.health-claims-results.max-entries set, the oldest completed results beyond the maximum are dropped after each completed scan; results of running scans are never dropped. Blank keeps every result for its reuse window.

*Target `src/main/resources/application.yml`.*

```yaml
# Add under goldenrecord.bounds (next to all-records).
goldenrecord:
  bounds:
    health-claims-results:
      # Most completed health-claims comparison results kept in memory; blank keeps every result for its reuse window.
      max-entries: ${GOLDENRECORD_BOUNDS_HEALTH_CLAIMS_RESULTS_MAX_ENTRIES:}
```

Deployment value for the optional result maximum; blank keeps today's behavior.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:77-92.*

```java
    // Most seven-day image-change items kept per topic; null (blank setting) keeps every item of the window as today.
    private Integer items7dMaxEntries;

    @Value("${goldenrecord.kafka.items-7d.max-entries:}")
    void setItems7dMaxEntries(Integer items7dMaxEntries) {
        if (items7dMaxEntries != null && items7dMaxEntries < 1) {
            throw new IllegalStateException("goldenrecord.kafka.items-7d.max-entries must be a positive number");
        }
        this.items7dMaxEntries = items7dMaxEntries;
    }

    // runConsumer and runConsumer7d: one new call directly after the pruneItems7d(...) call of each poll.
                    trimItems7d(topicName);

    /** Keeps at most the configured number of newest seven-day items; the counts are not affected. */
    private void trimItems7d(String topicName) {
        ConcurrentLinkedDeque<Map<String, Object>> items = topicItems7d.get(topicName);
        if (items7dMaxEntries != null && items != null) {
            while (items.size() > items7dMaxEntries) {
                items.pollFirst();
            }
        }
    }
```

With goldenrecord.kafka.items-7d.max-entries set, each listener keeps at most that many of the newest seven-day items per topic after each poll, so a high-volume week cannot grow the item list without limit. The 24h and 7-day counts are kept in separate deques and are not affected. Blank keeps every item.

*Target `src/main/resources/application.yml`.*

```yaml
# Merge into the existing goldenrecord: mapping; do not add a second top-level key.
goldenrecord:
  kafka:
    items-7d:
      # Most seven-day image-change items kept per topic; blank keeps every item of the window as today.
      max-entries: ${GOLDENRECORD_KAFKA_ITEMS_7D_MAX_ENTRIES:}
```

Deployment value for the optional item maximum; blank keeps every item of the window.

**Notes:** The maxima must be chosen against heap size and container memory limits, which are set outside the repository. Until the full-collection maximum is agreed and set, that endpoint can still load the whole collection. Undo the streaming and pruning edits independently; the capping settings are inert while blank.

**MSFT Reference:** [Cache-Aside pattern](https://learn.microsoft.com/azure/architecture/patterns/cache-aside)

## P2 — Improvement / Best Practice (6)

### Resilience Patterns / Connection Management

#### P2-001: Outbound RestClient calls have no explicit deadline, no transient-failure retry and no token invalidation on 401

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** Three outbound RestClients have no explicit timeouts, the token request runs once inside a lock every caller enters, and a rejected token stays cached.

**What does this solve:** Request threads are bounded when the publish service or token endpoint is slow, one hung token call no longer stalls the pod, and, once agreed, a rotated credential recovers before token expiry.

**Resiliency Impact:** A slow or hung publish or enrichment endpoint holds Tomcat threads for at least 10 seconds or without limit, a hung token call blocks every caller in the pod, and a revoked credential fails calls until expiry.

**Recommended Fix:** Build each client from `goldenrecord.http.<client>` connect and read timeouts (both or neither), refresh the token through one in-flight request without a lock, and record failures; once agreed, drop a token rejected with 401, retry the token request boundedly, and resend once.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java`:30-34

```java
    public PublishGoldenRecordService(GoldenRecordPublishConfig publishConfig) {
        this.publishConfig = publishConfig;
        this.restClient = RestClient.builder()
                .build();
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java`:25-36

```java
    private static final Duration TOKEN_EXPIRY_BUFFER = Duration.ofMinutes(2);

    private final LegacyEgAuthConfig legacyEgAuthConfig;
    private final RestClient restClient;

    private volatile String cachedAccessToken;
    private volatile Instant cachedExpiresAt = Instant.EPOCH;

    public LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig) {
        this.legacyEgAuthConfig = legacyEgAuthConfig;
        this.restClient = RestClient.builder().build();
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java`:42-76

```java
    private synchronized String resolveDynamicBearerToken() {
        Instant now = Instant.now();
        if (hasValue(cachedAccessToken) && cachedExpiresAt.isAfter(now.plus(TOKEN_EXPIRY_BUFFER))) {
            logger.info("Reusing cached Legacy EG bearer token; expiresAt={}", cachedExpiresAt);
            return cachedAccessToken;
        }

        validateDynamicTokenConfig();

        MultiValueMap<String, String> form = new LinkedMultiValueMap<>();
        form.add("client_id", legacyEgAuthConfig.getEgTokenClientId().trim());
        form.add("client_secret", legacyEgAuthConfig.getEgTokenClientSecret().trim());
        form.add("grant_type", "client_credentials");

        RestClient.RequestBodySpec request = restClient.post()
                .uri(legacyEgAuthConfig.getEgTokenGenerationUrl().trim())
                .contentType(MediaType.APPLICATION_FORM_URLENCODED);

        logger.info(
            "Generating Legacy EG bearer token; tokenUrl={}, clientId={}, grantType=client_credentials",
            legacyEgAuthConfig.getEgTokenGenerationUrl().trim(),
            legacyEgAuthConfig.getEgTokenClientId().trim());
        OAuthAccessTokenResponse response = request.body(form)
                .retrieve()
                .body(OAuthAccessTokenResponse.class);

        if (response == null || !hasValue(response.getAccessToken())) {
            throw new IllegalStateException("OAuth token endpoint returned no access_token");
        }

        cachedAccessToken = response.getAccessToken().trim();
        cachedExpiresAt = resolveExpiry(response, now);
        logger.info("Generated Legacy EG bearer token successfully; expiresAt={}", cachedExpiresAt);
        return cachedAccessToken;
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java`:87-105

```java
    private Instant resolveExpiry(OAuthAccessTokenResponse response, Instant now) {
        if (hasValue(response.getExpiresOn())) {
            try {
                return Instant.ofEpochSecond(Long.parseLong(response.getExpiresOn().trim()));
            } catch (NumberFormatException ignored) {
                // Fall through to expires_in parsing.
            }
        }

        if (hasValue(response.getExpiresIn())) {
            try {
                return now.plusSeconds(Long.parseLong(response.getExpiresIn().trim()));
            } catch (NumberFormatException ignored) {
                // Fall through to default expiry.
            }
        }

        return now.plus(Duration.ofMinutes(55));
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43

```java
    public LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,
                                             LegacyEgOAuthTokenService tokenService) {
        this.publishConfig = publishConfig;
        this.tokenService = tokenService;
        this.restClient = RestClient.builder().build();
    }

    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        logger.info("Calling Legacy EG enriched attributes endpoint: {}", endpoint);

        return restClient.post()
                .uri(endpoint)
                .contentType(MediaType.APPLICATION_JSON)
                .headers(headers -> headers.setBearerAuth(bearerToken))
                .body(request)
                .retrieve()
                .toEntity(String.class);
    }
```

**File:** `build.gradle`:45-53

```groovy
    implementation 'org.springframework.boot:spring-boot-starter-mail'
    implementation 'org.springframework.boot:spring-boot-starter-jdbc'
    implementation 'com.ibm.db2:jcc:11.5.9.0'
    implementation 'org.apache.kafka:kafka-clients:3.7.0'
    implementation 'org.apache.poi:poi-ooxml:5.4.1'
    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-spring', version: '5.12.0'
    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-provider-mongo', version: '5.12.0'
    implementation 'org.apache.commons:commons-lang3:3.14.0'
    implementation 'org.springframework.boot:spring-boot-starter-web'
```

**Fix:**

*Target `src/main/resources/application.yml`:58-64.*

```yaml
# Merge into the existing goldenrecord: mapping (it holds publish); do not add a second top-level goldenrecord: key.
goldenrecord:
  http:
    # Per-client connect and read timeouts. Set both values of a client or leave both blank: with both blank the client
    # keeps the HTTP client the application uses today with its built-in defaults, and setting only one fails at startup.
    # Values must fit the caller and ingress request budgets.
    publish:
      connect-timeout: ${GOLDENRECORD_HTTP_PUBLISH_CONNECT_TIMEOUT:}
      read-timeout: ${GOLDENRECORD_HTTP_PUBLISH_READ_TIMEOUT:}
    legacy-eg:
      connect-timeout: ${GOLDENRECORD_HTTP_LEGACY_EG_CONNECT_TIMEOUT:}
      read-timeout: ${GOLDENRECORD_HTTP_LEGACY_EG_READ_TIMEOUT:}
    token:
      connect-timeout: ${GOLDENRECORD_HTTP_TOKEN_CONNECT_TIMEOUT:}
      read-timeout: ${GOLDENRECORD_HTTP_TOKEN_READ_TIMEOUT:}
```

Adds a per-client timeout block under the existing goldenrecord mapping, next to publish. Every value defaults to blank, which binds as unset, so a deployment that sets nothing keeps exactly the HTTP client and defaults it uses today. Owners set connect and read timeouts per client once they have chosen values that fit the caller and ingress budgets.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/OutboundHttpProperties.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.config;

import lombok.Data;
import org.springframework.beans.factory.InitializingBean;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;

import java.time.Duration;

/**
 * Connect and read timeouts for the outbound HTTP clients. A blank value binds as null. Each client sets both values or
 * neither: with both blank the client keeps the HTTP client library that RestClient detects, with that library's
 * defaults; with both set the configured values replace those defaults. Setting only one fails at startup, because a
 * request factory built with only a connect timeout would leave reads without the response timeout that the detected
 * Reactor Netty client applies by default.
 */
@Data
@Configuration
@ConfigurationProperties(prefix = "goldenrecord.http")
public class OutboundHttpProperties implements InitializingBean {

    private Client publish = new Client();

    private Client legacyEg = new Client();

    private Client token = new Client();

    @Override
    public void afterPropertiesSet() {
        publish.requireBothOrNeither("goldenrecord.http.publish");
        legacyEg.requireBothOrNeither("goldenrecord.http.legacy-eg");
        token.requireBothOrNeither("goldenrecord.http.token");
    }

    @Data
    public static class Client {

        private Duration connectTimeout;

        private Duration readTimeout;

        void requireBothOrNeither(String prefix) {
            if ((connectTimeout == null) != (readTimeout == null)) {
                throw new IllegalStateException(prefix + ".connect-timeout and " + prefix
                        + ".read-timeout must both be set or both be blank");
            }
        }
    }
}
```

Binds the per-client timeouts in the same style as GoldenRecordPublishConfig. Unset values stay null so the client factory can tell 'not configured' apart from a chosen value. After binding it checks that each client sets both timeouts or neither and fails startup naming both settings otherwise, because a request factory built with only a connect timeout would leave reads without the response timeout that the detected Reactor Netty client applies by default.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/OutboundRestClients.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.config;

import org.springframework.boot.http.client.ClientHttpRequestFactoryBuilder;
import org.springframework.boot.http.client.ClientHttpRequestFactorySettings;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

import java.time.Duration;

/**
 * Creates RestClient builders for outbound calls. The builder keeps RestClient's default message converters; only the
 * request factory changes, and only when both timeouts of the client are configured.
 */
@Component
public class OutboundRestClients {

    public RestClient.Builder builder(OutboundHttpProperties.Client timeouts) {
        RestClient.Builder builder = RestClient.builder();
        if (timeouts == null || (timeouts.getConnectTimeout() == null && timeouts.getReadTimeout() == null)) {
            // Nothing configured: RestClient keeps detecting the request factory from the classpath, as before.
            return builder;
        }
        if (timeouts.getConnectTimeout() == null || timeouts.getReadTimeout() == null) {
            // A factory built with one value only would drop the response timeout some detected clients apply by default.
            throw new IllegalStateException("goldenrecord.http connect-timeout and read-timeout must both be set or both be blank");
        }
        requirePositive("connect-timeout", timeouts.getConnectTimeout());
        requirePositive("read-timeout", timeouts.getReadTimeout());
        // Same detection order as RestClient.builder(); redirects stay off, which is what the detected clients do today for POST.
        ClientHttpRequestFactorySettings settings = ClientHttpRequestFactorySettings.defaults()
                .withRedirects(ClientHttpRequestFactorySettings.Redirects.DONT_FOLLOW)
                .withConnectTimeout(timeouts.getConnectTimeout())
                .withReadTimeout(timeouts.getReadTimeout());
        return builder.requestFactory(ClientHttpRequestFactoryBuilder.detect().build(settings));
    }

    private static void requirePositive(String name, Duration value) {
        if (value.isZero() || value.isNegative()) {
            throw new IllegalStateException("goldenrecord.http " + name + " must be a positive duration but was " + value);
        }
    }
}
```

Creates the RestClient builder for each outbound client. With no timeout configured it returns RestClient.builder() unchanged, so the classpath-detected request factory and its defaults stay exactly as today. With both timeouts configured it builds the request factory through Spring Boot's detection (the same order RestClient uses) with explicit connect and read timeouts and redirects off, which is what the detected clients do today for these POST calls. The default message converters are kept because only the request factory is set. The bound then no longer depends on which HTTP client library happens to be on the classpath. A zero or negative value, or only one of the two values, fails at startup.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java`:30-34.*

```java
// PublishGoldenRecordService: new imports, the failure-signal field, the constructors and publish(...).
// buildUri(...) and the helpers stay as they are.
import com.albertsons.meitem.goldenrecord.config.OutboundHttpProperties;
import com.albertsons.meitem.goldenrecord.config.OutboundRestClients;
import com.albertsons.meitem.goldenrecord.observability.FailureSignals;
import org.springframework.beans.factory.annotation.Autowired;

    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    public PublishGoldenRecordService(GoldenRecordPublishConfig publishConfig) {
        this(publishConfig, RestClient.builder());
    }

    @Autowired
    public PublishGoldenRecordService(GoldenRecordPublishConfig publishConfig,
                                      OutboundRestClients outboundRestClients,
                                      OutboundHttpProperties outboundHttpProperties) {
        this(publishConfig, outboundRestClients.builder(outboundHttpProperties.getPublish()));
    }

    PublishGoldenRecordService(GoldenRecordPublishConfig publishConfig, RestClient.Builder restClientBuilder) {
        this.publishConfig = publishConfig;
        this.restClient = restClientBuilder.build();
    }

    public PublishGoldenRecordResponse publish(PublishGoldenRecordRequest request) {
        URI uri = buildUri(request);
        logger.info("Calling publishGoldenRecord: {}", uri);

        try {
            PublishGoldenRecordResponse response = restClient.post()
                    .uri(uri)
                    .retrieve()
                    .body(PublishGoldenRecordResponse.class);

            logger.info("publishGoldenRecord response: message='{}', executionTime={}ms",
                    response != null ? response.getMessage() : null,
                    response != null ? response.getExecutionTime() : null);

            return response;
        } catch (Exception e) {
            failureSignals.dependencyFailure("goldenrecord-publish", "publish", e);
            logger.error("Failed to call publishGoldenRecord at {}: {}", uri, e.getMessage(), e);
            throw e;
        }
    }
```

The publish client is built from the outbound client factory with the publish timeouts. The old single-argument constructor stays and keeps today's client, so existing callers still compile; Spring uses the constructor marked @Autowired. A failed call is also counted as a dependency failure; the exception, log line and HTTP outcome are unchanged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43.*

```java
// LegacyEgEnrichedAttributesService: new imports, the failure-signal field, the constructors and loadFromLegacyEg(...).
import com.albertsons.meitem.goldenrecord.config.OutboundHttpProperties;
import com.albertsons.meitem.goldenrecord.config.OutboundRestClients;
import com.albertsons.meitem.goldenrecord.observability.FailureSignals;
import org.springframework.beans.factory.annotation.Autowired;

    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    public LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,
                                             LegacyEgOAuthTokenService tokenService) {
        this(publishConfig, tokenService, RestClient.builder());
    }

    @Autowired
    public LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,
                                             LegacyEgOAuthTokenService tokenService,
                                             OutboundRestClients outboundRestClients,
                                             OutboundHttpProperties outboundHttpProperties) {
        this(publishConfig, tokenService, outboundRestClients.builder(outboundHttpProperties.getLegacyEg()));
    }

    LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,
                                      LegacyEgOAuthTokenService tokenService,
                                      RestClient.Builder restClientBuilder) {
        this.publishConfig = publishConfig;
        this.tokenService = tokenService;
        this.restClient = restClientBuilder.build();
    }

    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        logger.info("Calling Legacy EG enriched attributes endpoint: {}", endpoint);

        try {
            return restClient.post()
                    .uri(endpoint)
                    .contentType(MediaType.APPLICATION_JSON)
                    .headers(headers -> headers.setBearerAuth(bearerToken))
                    .body(request)
                    .retrieve()
                    .toEntity(String.class);
        } catch (RuntimeException e) {
            failureSignals.dependencyFailure("legacy-eg", "enriched-attributes", e);
            throw e;
        }
    }
```

The enriched-attributes client gets its own timeouts and every failure is counted as a dependency failure, then rethrown, so each request fails exactly as before. A 401 is handled like any other failure: no request is sent twice and the token is not dropped (dropping a rejected token is a separate step that needs the owners' agreement).

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java`:42-76.*

```java
package com.albertsons.meitem.goldenrecord.service;

import com.albertsons.meitem.goldenrecord.config.LegacyEgAuthConfig;
import com.albertsons.meitem.goldenrecord.config.OutboundHttpProperties;
import com.albertsons.meitem.goldenrecord.config.OutboundRestClients;
import com.albertsons.meitem.goldenrecord.dto.OAuthAccessTokenResponse;
import com.albertsons.meitem.goldenrecord.observability.FailureSignals;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;
import org.springframework.web.client.RestClient;

import java.time.Duration;
import java.time.Instant;
import java.util.concurrent.CancellationException;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;
import java.util.concurrent.atomic.AtomicReference;

/**
 * Resolves a bearer token for the Legacy EG downstream call.
 * Only one token request runs at a time; other callers wait for its result instead of holding a lock around the HTTP call.
 */
@Service
public class LegacyEgOAuthTokenService {

    private static final Logger logger = LoggerFactory.getLogger(LegacyEgOAuthTokenService.class);
    private static final Duration TOKEN_EXPIRY_BUFFER = Duration.ofMinutes(2);

    private final LegacyEgAuthConfig legacyEgAuthConfig;
    private final RestClient restClient;

    private final AtomicReference<CachedToken> cachedToken = new AtomicReference<>();
    private final AtomicReference<CompletableFuture<CachedToken>> refreshInFlight = new AtomicReference<>();

    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    public LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig) {
        this(legacyEgAuthConfig, RestClient.builder());
    }

    @Autowired
    public LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig,
                                     OutboundRestClients outboundRestClients,
                                     OutboundHttpProperties outboundHttpProperties) {
        this(legacyEgAuthConfig, outboundRestClients.builder(outboundHttpProperties.getToken()));
    }

    LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig, RestClient.Builder restClientBuilder) {
        this.legacyEgAuthConfig = legacyEgAuthConfig;
        this.restClient = restClientBuilder.build();
    }

    public String resolveBearerToken() {
        while (true) {
            CachedToken current = usableToken();
            if (current != null) {
                logger.info("Reusing cached Legacy EG bearer token; expiresAt={}", current.expiresAt());
                return current.value();
            }
            CompletableFuture<CachedToken> mine = new CompletableFuture<>();
            CompletableFuture<CachedToken> running = refreshInFlight.compareAndExchange(null, mine);
            if (running == null) {
                return refreshAsLeader(mine).value();
            }
            try {
                CachedToken joined = running.join();
                // A caller queued behind the refresh before reused its token only while it was outside the reuse buffer.
                if (joined.isUsableAt(Instant.now())) {
                    logger.info("Reusing cached Legacy EG bearer token; expiresAt={}", joined.expiresAt());
                    return joined.value();
                }
            } catch (CompletionException | CancellationException e) {
                // The refresh this caller waited for failed. Like a caller queued behind a failed refresh before, it loops:
                // it reuses a token another caller fetched meanwhile, or makes one attempt of its own.
                logger.debug("Waited-for Legacy EG token refresh failed; trying again");
            }
        }
    }

    private CachedToken usableToken() {
        CachedToken current = cachedToken.get();
        return current != null && current.isUsableAt(Instant.now()) ? current : null;
    }

    private CachedToken refreshAsLeader(CompletableFuture<CachedToken> mine) {
        CachedToken result = null;
        Throwable failure = null;
        try {
            // A refresh that finished after this caller read the cache has already stored a usable token.
            result = usableToken();
            if (result == null) {
                result = fetchToken();
                cachedToken.set(result);
            } else {
                logger.info("Reusing cached Legacy EG bearer token; expiresAt={}", result.expiresAt());
            }
            return result;
        } catch (Throwable e) {
            failure = e;
            if (e instanceof RuntimeException) {
                failureSignals.dependencyFailure("legacy-eg-token", "token", e);
            }
            throw e;
        } finally {
            // Release the claim before waking the waiters, so a waiter that loops after a failure can claim the next attempt.
            refreshInFlight.compareAndSet(mine, null);
            if (failure == null) {
                mine.complete(result);
            } else {
                mine.completeExceptionally(failure);
            }
        }
    }

    private CachedToken fetchToken() {
        Instant now = Instant.now();

        validateDynamicTokenConfig();

        MultiValueMap<String, String> form = new LinkedMultiValueMap<>();
        form.add("client_id", legacyEgAuthConfig.getEgTokenClientId().trim());
        form.add("client_secret", legacyEgAuthConfig.getEgTokenClientSecret().trim());
        form.add("grant_type", "client_credentials");

        logger.info(
            "Generating Legacy EG bearer token; tokenUrl={}, clientId={}, grantType=client_credentials",
            legacyEgAuthConfig.getEgTokenGenerationUrl().trim(),
            legacyEgAuthConfig.getEgTokenClientId().trim());
        OAuthAccessTokenResponse response = requestToken(form);

        if (response == null || !hasValue(response.getAccessToken())) {
            throw new IllegalStateException("OAuth token endpoint returned no access_token");
        }

        CachedToken fresh = new CachedToken(response.getAccessToken().trim(), resolveExpiry(response, now));
        logger.info("Generated Legacy EG bearer token successfully; expiresAt={}", fresh.expiresAt());
        return fresh;
    }

    private OAuthAccessTokenResponse requestToken(MultiValueMap<String, String> form) {
        return restClient.post()
                .uri(legacyEgAuthConfig.getEgTokenGenerationUrl().trim())
                .contentType(MediaType.APPLICATION_FORM_URLENCODED)
                .body(form)
                .retrieve()
                .body(OAuthAccessTokenResponse.class);
    }

    private void validateDynamicTokenConfig() {
        if (!hasValue(legacyEgAuthConfig.getEgTokenGenerationUrl())
                || !hasValue(legacyEgAuthConfig.getEgTokenClientId())
                || !hasValue(legacyEgAuthConfig.getEgTokenClientSecret())) {
            throw new IllegalStateException(
                "Downstream bearer token generation is not configured. Configure eg.auth.egTokenGenerationUrl, egTokenClientId, and egTokenClientSecret");
        }
    }

    private Instant resolveExpiry(OAuthAccessTokenResponse response, Instant now) {
        if (hasValue(response.getExpiresOn())) {
            try {
                return Instant.ofEpochSecond(Long.parseLong(response.getExpiresOn().trim()));
            } catch (NumberFormatException ignored) {
                // Fall through to expires_in parsing.
            }
        }

        if (hasValue(response.getExpiresIn())) {
            try {
                return now.plusSeconds(Long.parseLong(response.getExpiresIn().trim()));
            } catch (NumberFormatException ignored) {
                // Fall through to default expiry.
            }
        }

        return now.plus(Duration.ofMinutes(55));
    }

    private boolean hasValue(String value) {
        return value != null && !value.isBlank();
    }

    /** Token value and expiry are replaced together so a reader never sees one without the other. */
    private record CachedToken(String value, Instant expiresAt) {

        boolean isUsableAt(Instant now) {
            return expiresAt.isAfter(now.plus(TOKEN_EXPIRY_BUFFER));
        }

        @Override
        public String toString() {
            return "CachedToken[expiresAt=" + expiresAt + "]";
        }
    }
}
```

Replaces the synchronized token method with a single-flight refresh: the first caller that needs a token claims the refresh and sends the request, and the others wait for its result, so no lock is held around the HTTP call and a valid cached token is read without locking. The claiming caller reads the cache again first, so a caller that arrives just after another refresh finished reuses that token instead of requesting a new one, as the re-check inside the synchronized method did. The claim is released before the waiters are woken, and the waiters are released in every case, including an Error. A waiting caller reuses the token that the refresh produced only if it is still outside the 2-minute reuse buffer when the caller wakes, and then logs the same reuse line a queued caller logged; otherwise it loops and requests its own, as a queued caller did when it found a token about to expire. When a refresh fails, each waiting caller loops and either reuses a token fetched meanwhile or makes one attempt of its own, which is what the queued callers did before, so the number of token requests and the outcome of each caller do not change; each time a refresh it waited for fails, a waiting caller writes one debug line before it loops. The token client gets its own timeouts, which bounds how long callers wait. Token value and expiry are replaced together, and the token value is never logged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java`:42-76.*

```java
// LegacyEgOAuthTokenService: optional bounded retry of the token request. Only the members shown here change; the
// package-private constructor gains the Retry parameter, requestToken(...) replaces the single call, and both settings must
// be present to turn retrying on.
import io.github.resilience4j.retry.Retry;
import io.github.resilience4j.retry.RetryConfig;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.client.HttpServerErrorException;
import org.springframework.web.client.ResourceAccessException;

    /** Null when retrying is not configured: the token request is attempted once, as before. */
    private final Retry tokenRetry;

    public LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig) {
        this(legacyEgAuthConfig, RestClient.builder(), null);
    }

    // Kept for direct construction (tests): retrying stays off.
    public LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig,
                                     OutboundRestClients outboundRestClients,
                                     OutboundHttpProperties outboundHttpProperties) {
        this(legacyEgAuthConfig, outboundRestClients.builder(outboundHttpProperties.getToken()), null);
    }

    @Autowired
    public LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig,
                                     OutboundRestClients outboundRestClients,
                                     OutboundHttpProperties outboundHttpProperties,
                                     @Value("${goldenrecord.http.token-retry.max-attempts:}") Integer retryMaxAttempts,
                                     @Value("${goldenrecord.http.token-retry.wait-duration:}") Duration retryWaitDuration) {
        this(legacyEgAuthConfig, outboundRestClients.builder(outboundHttpProperties.getToken()),
                tokenRetry(retryMaxAttempts, retryWaitDuration));
    }

    LegacyEgOAuthTokenService(LegacyEgAuthConfig legacyEgAuthConfig, RestClient.Builder restClientBuilder, Retry tokenRetry) {
        this.legacyEgAuthConfig = legacyEgAuthConfig;
        this.restClient = restClientBuilder.build();
        this.tokenRetry = tokenRetry;
    }

    private OAuthAccessTokenResponse requestToken(MultiValueMap<String, String> form) {
        if (tokenRetry == null) {
            return sendTokenRequest(form);
        }
        return tokenRetry.executeSupplier(() -> sendTokenRequest(form));
    }

    private OAuthAccessTokenResponse sendTokenRequest(MultiValueMap<String, String> form) {
        return restClient.post()
                .uri(legacyEgAuthConfig.getEgTokenGenerationUrl().trim())
                .contentType(MediaType.APPLICATION_FORM_URLENCODED)
                .body(form)
                .retrieve()
                .body(OAuthAccessTokenResponse.class);
    }

    static Retry tokenRetry(Integer maxAttempts, Duration waitDuration) {
        if (maxAttempts == null || waitDuration == null) {
            if (maxAttempts != null || waitDuration != null) {
                logger.warn("Token retry needs both goldenrecord.http.token-retry.max-attempts and wait-duration; retrying stays off");
            }
            return null;
        }
        if (maxAttempts < 1 || waitDuration.isNegative()) {
            throw new IllegalStateException("goldenrecord.http.token-retry values must be positive");
        }
        RetryConfig config = RetryConfig.custom()
                .maxAttempts(maxAttempts)
                .waitDuration(waitDuration)
                .retryOnException(LegacyEgOAuthTokenService::isTransient)
                .build();
        return Retry.of("legacy-eg-token", config);
    }

    /** Only calls that got no answer or a server error are retried; a 4xx answer (for example a rejected credential) is not. */
    static boolean isTransient(Throwable error) {
        return error instanceof ResourceAccessException || error instanceof HttpServerErrorException;
    }
```

Optional bounded retry of the token request using the approved retry library. Only calls that got no answer or a server error are retried; a 4xx answer such as a rejected credential is not. Retrying is on only when both the attempt count and the wait are set; with either one missing the request is attempted once, as before. The token request is idempotent (it only issues a token), but retrying changes the number of requests the token endpoint receives.

*Target `src/main/resources/application.yml`:58-64.*

```yaml
# Merge into the goldenrecord.http mapping; do not add a second top-level goldenrecord: key.
goldenrecord:
  http:
    # Bounded retry of the Legacy EG token request. Both values are required to turn retrying on; with either one
    # blank the request is attempted once.
    token-retry:
      max-attempts: ${GOLDENRECORD_HTTP_TOKEN_RETRY_MAX_ATTEMPTS:}
      wait-duration: ${GOLDENRECORD_HTTP_TOKEN_RETRY_WAIT_DURATION:}
```

Deployment values for the token retry. Both default to blank, which leaves retrying off.

*Target `build.gradle`:45-53.*

```groovy
// build.gradle: resilience4j through its official BOM. The release is an owner input supplied as the build property
// resilience4jVersion (gradle.properties or -Presilience4jVersion=<release>); there is no default, so the build stops with
// a clear message instead of resolving a release nobody approved. Place the check after the ext block.
def resilience4jVersion = findProperty('resilience4jVersion')?.toString()?.trim()
if (!resilience4jVersion) {
    throw new GradleException('Build property resilience4jVersion is not set: supply the approved resilience4j release in gradle.properties or with -Presilience4jVersion=<release>')
}

dependencies {
    // Only this line is new in the existing dependencies block; each resilience4j module is added by the change that imports it.
    implementation platform("io.github.resilience4j:resilience4j-bom:${resilience4jVersion}")
}
```

Imports the official resilience4j BOM as a Gradle platform whose release is the build property resilience4jVersion (gradle.properties or -Presilience4jVersion). No version number is written in the build file, and the build stops with a message naming the property while it is missing, so a release nobody approved is never resolved silently. The platform adds no module by itself: the token retry adds the retry module and the dependency-isolation change adds the circuit-breaker and bulkhead modules, each in its own target, so only the modules of the released code reach the classpath.

*Target `build.gradle`:45-53.*

```groovy
// build.gradle: only this line is new in the existing dependencies block. Its version comes from the resilience4j BOM
// platform and the resilience4jVersion check added to the same file.
dependencies {
    implementation 'io.github.resilience4j:resilience4j-retry'
}
```

Adds the resilience4j retry module so the token retry can use the approved retry library instead of a hand-written loop. Its version comes from the resilience4j BOM platform; only the retry module is added because the token retry imports only the retry API, and it ships together with the token retry.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43.*

```java
// LegacyEgEnrichedAttributesService: after a 401, request a new token and send the same request once more.
// loadFromLegacyEg(...) and the new send(...) helper replace the versions above; constructors and fields stay.
    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        logger.info("Calling Legacy EG enriched attributes endpoint: {}", endpoint);

        try {
            return send(endpoint, request, bearerToken);
        } catch (HttpClientErrorException.Unauthorized e) {
            tokenService.invalidate(bearerToken);
            failureSignals.dependencyFailure("legacy-eg", "enriched-attributes", e);
            String refreshedToken = tokenService.resolveBearerToken();
            if (refreshedToken.equals(bearerToken)) {
                throw e;
            }
            logger.info("Legacy EG rejected the bearer token; sending the request once more with a new token");
            try {
                return send(endpoint, request, refreshedToken);
            } catch (RuntimeException secondError) {
                failureSignals.dependencyFailure("legacy-eg", "enriched-attributes", secondError);
                throw secondError;
            }
        } catch (RuntimeException e) {
            failureSignals.dependencyFailure("legacy-eg", "enriched-attributes", e);
            throw e;
        }
    }

    private ResponseEntity<String> send(String endpoint, LegacyEgEnrichedAttributesRequest request, String bearerToken) {
        return restClient.post()
                .uri(endpoint)
                .contentType(MediaType.APPLICATION_JSON)
                .headers(headers -> headers.setBearerAuth(bearerToken))
                .body(request)
                .retrieve()
                .toEntity(String.class);
    }
```

After a 401 the service drops the rejected token, fetches a new one and sends the same request once more. If the new token is the same as the rejected one (the token was already a replacement), the original 401 is rethrown. This changes how many load requests the remote service receives, so it needs the owners' agreement. It needs the agreed invalidation of a rejected token and replaces the invalidation-only version of this method (it keeps that version's branch and adds the second send). Where the operation-logging version of this method is applied or ships in the same release, the composed version that carries the operation logging, the invalidation branch and both sends is applied instead of this method body; the send(...) helper shown here stays.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java`:42-76.*

```java
// LegacyEgOAuthTokenService: drop a token that the downstream rejected with 401 so the next call requests a new one.
// New: the REJECTED marker and invalidate(...). Changed: fetchToken() records whether the token was requested
// after a rejection, and CachedToken carries that flag. Every other member stays as it is.
    /** Stands in the cache for a rejected token: never usable, and the next token request knows it follows a rejection. */
    private static final CachedToken REJECTED = new CachedToken("", Instant.EPOCH, false);

    /**
     * Drops the cached token after the downstream answered 401 for it, so the next call requests a new one. A token that
     * was itself requested after such a rejection is kept until it expires, so a downstream that keeps answering 401 for
     * another reason causes at most one extra token request per token lifetime.
     */
    public void invalidate(String rejectedToken) {
        CachedToken current = cachedToken.get();
        if (current == null || current == REJECTED || rejectedToken == null || current.forced()
                || !current.value().equals(rejectedToken)) {
            return;
        }
        // One atomic swap, so every token request that starts afterwards sees the rejection.
        if (cachedToken.compareAndSet(current, REJECTED)) {
            logger.warn("Legacy EG rejected the cached bearer token; a new token will be requested on the next call");
        }
    }

    private CachedToken fetchToken() {
        // Read before the request: only a request that starts after a rejection counts as a refresh after a rejection.
        boolean forced = cachedToken.get() == REJECTED;
        Instant now = Instant.now();

        validateDynamicTokenConfig();

        MultiValueMap<String, String> form = new LinkedMultiValueMap<>();
        form.add("client_id", legacyEgAuthConfig.getEgTokenClientId().trim());
        form.add("client_secret", legacyEgAuthConfig.getEgTokenClientSecret().trim());
        form.add("grant_type", "client_credentials");

        logger.info(
            "Generating Legacy EG bearer token; tokenUrl={}, clientId={}, grantType=client_credentials",
            legacyEgAuthConfig.getEgTokenGenerationUrl().trim(),
            legacyEgAuthConfig.getEgTokenClientId().trim());
        OAuthAccessTokenResponse response = requestToken(form);

        if (response == null || !hasValue(response.getAccessToken())) {
            throw new IllegalStateException("OAuth token endpoint returned no access_token");
        }

        CachedToken fresh = new CachedToken(response.getAccessToken().trim(), resolveExpiry(response, now), forced);
        logger.info("Generated Legacy EG bearer token successfully; expiresAt={}", fresh.expiresAt());
        return fresh;
    }

    /** Token value and expiry are replaced together so a reader never sees one without the other. */
    private record CachedToken(String value, Instant expiresAt, boolean forced) {

        boolean isUsableAt(Instant now) {
            return expiresAt.isAfter(now.plus(TOKEN_EXPIRY_BUFFER));
        }

        @Override
        public String toString() {
            return "CachedToken[expiresAt=" + expiresAt + ", forced=" + forced + "]";
        }
    }
```

Lets the enriched-attributes service drop a token that the downstream rejected with 401, so the next call requests a new one. Only that exact token is dropped, and a token that was itself requested after a rejection is kept until it expires, which limits the extra token requests to one per token lifetime. The rejected token is replaced in one step by a marker that is never used as a token, so every token request that starts after the rejection counts as one, also when callers race with the rejection. This sends an additional request to the token endpoint after a rejection and changes the outcome of later calls, so it ships only after the token endpoint owner approves it.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43.*

```java
// LegacyEgEnrichedAttributesService.loadFromLegacyEg(...): after a 401, tell the token service that this token was rejected,
// then fail this request as before. Only the import and the catch block for HttpClientErrorException.Unauthorized are new.
import org.springframework.web.client.HttpClientErrorException;

    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        logger.info("Calling Legacy EG enriched attributes endpoint: {}", endpoint);

        try {
            return restClient.post()
                    .uri(endpoint)
                    .contentType(MediaType.APPLICATION_JSON)
                    .headers(headers -> headers.setBearerAuth(bearerToken))
                    .body(request)
                    .retrieve()
                    .toEntity(String.class);
        } catch (HttpClientErrorException.Unauthorized e) {
            tokenService.invalidate(bearerToken);
            failureSignals.dependencyFailure("legacy-eg", "enriched-attributes", e);
            throw e;
        } catch (RuntimeException e) {
            failureSignals.dependencyFailure("legacy-eg", "enriched-attributes", e);
            throw e;
        }
    }
```

After a 401 the service tells the token service that this token was rejected, records the failure and rethrows, so this request still fails exactly as before and no request is sent twice; the next request uses a newly fetched token. Ships together with the token service edit under the same agreement. Where the operation-logging version of this method is already applied or ships in the same release, the composed version that keeps both is applied instead of this method body (the import shown here stays).

**Notes:** A read timeout shorter than the remote publish processing time turns slow but successful publishes into errors with an unknown remote outcome, so choose values with the service owner. The retry library's release is an owner input supplied as a build property, and the build stops while it is missing. Undo by unsetting the `goldenrecord.http` values, which restores today's clients without a code change.

**MSFT Reference:** [Transient fault handling best practices](https://learn.microsoft.com/azure/architecture/best-practices/transient-faults)

---

#### P2-002: MongoDB operations have no socket-read, operation or query time limit, and configuration cannot add one

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** Both MongoDB clients use driver defaults with no socket-read or operation limit, and the connection-string builder discards any option configuration could add.

**What does this solve:** Removes unbounded waits on MongoDB socket reads for both clients and makes connect, read, and server-selection bounds deployment values instead of code.

**Resiliency Impact:** During an Atlas election, partition, or half-open connection, an in-flight read or write can wait indefinitely, blocking request threads, scan workers, startup runners, and the health check, so the region stalls instead of failing recoverably.

**Recommended Fix:** Move today's connection-string logic unchanged into `MongoConnectionStrings.build`, and build both clients from settings that apply only the `goldenrecord.mongo.client` timeouts that are set; unset values reproduce today's client and invalid values fail startup.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:204-225

```java
        private String buildMongoConnectionString(String urlPrefix, String host, String username, String password) {
                if (urlPrefix == null || urlPrefix.isEmpty()) {
                        throw new IllegalArgumentException("MongoDB URL prefix is required");
                }
                if (host == null || host.isEmpty()) {
                        throw new IllegalArgumentException("MongoDB host is required");
                }

                String normalizedPrefix = normalizeMongoScheme(urlPrefix);
                String normalizedHost = normalizeHost(host);
                String encodedUsername = encodeMongoCredential(stripWrappingQuotes(username));
                String encodedPassword = encodeMongoCredential(stripWrappingQuotes(password));

                String credentials = "";
                if (!encodedUsername.isEmpty() || !encodedPassword.isEmpty()) {
                        credentials = encodedUsername + ":" + encodedPassword + "@";
                }

                String connectionString = normalizedPrefix + "://" + credentials
                                + normalizedHost + "/?authSource=admin&ssl=true";
                return connectionString;
        }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:227-253

```java
        private String normalizeHost(String host) {
                if (host == null) {
                        throw new IllegalArgumentException("MongoDB host is missing");
                }

                String value = stripWrappingQuotes(host);
                if (value.isEmpty()) {
                        throw new IllegalArgumentException("MongoDB host is empty");
                }

                int schemeIndex = value.indexOf("://");
                if (schemeIndex >= 0) {
                        value = value.substring(schemeIndex + 3);
                }

                int atIndex = value.lastIndexOf('@');
                if (atIndex >= 0) {
                        value = value.substring(atIndex + 1);
                }

                int slashIndex = value.indexOf('/');
                if (slashIndex >= 0) {
                        value = value.substring(0, slashIndex);
                }

                return value;
        }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:72-91

```java
    @Primary
    @Bean
    public MongoDatabaseFactory meitemGoldenrecordFactory(final MeitemGoldenRecordPropertiesConfig mongo) throws Exception {
        LOGGER.info("Creating Golden Record MongoDatabaseFactory...");
        
        // Validate configuration
        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {
            throw new IllegalArgumentException("meitemgoldenrecord MongoDB host is not configured");
        }
        
        String connectionString = buildMongoConnectionString(
                mongo.getUrlPrefix(),
                mongo.getHost(),
                mongo.getUsername(),
                mongo.getPassword());

        return new SimpleMongoClientDatabaseFactory(
                MongoClients.create(new ConnectionString(connectionString)),
                mongo.getDatabase());
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:119-138

```java
    @Bean
    public MongoDatabaseFactory meitemDevFactory(final MeitemDevPropertiesConfig mongo) throws Exception {
        LOGGER.info("Creating Dev MongoDatabaseFactory...");
        
        // Validate configuration
        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {
            throw new IllegalArgumentException("meitemdev MongoDB host is not configured");
        }
        
        String connectionString = buildMongoConnectionString(
                mongo.getUrlPrefix(),
                mongo.getHost(),
                mongo.getUsername(),
                mongo.getPassword());

        
        return new SimpleMongoClientDatabaseFactory(
                MongoClients.create(new ConnectionString(connectionString)),
                mongo.getDatabase());
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoConnectionStrings.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.config;

import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;

/**
 * Builds the MongoDB connection string from the configured URL prefix, host and credentials.
 * Same result as the former MongoDbConfiguration.buildMongoConnectionString for the same inputs.
 */
public final class MongoConnectionStrings {

    private MongoConnectionStrings() {
    }

    public static String build(String urlPrefix, String host, String username, String password) {
        if (urlPrefix == null || urlPrefix.isEmpty()) {
            throw new IllegalArgumentException("MongoDB URL prefix is required");
        }
        if (host == null || host.isEmpty()) {
            throw new IllegalArgumentException("MongoDB host is required");
        }

        String normalizedPrefix = normalizeMongoScheme(urlPrefix);
        String normalizedHost = normalizeHost(host);
        String encodedUsername = encodeMongoCredential(stripWrappingQuotes(username));
        String encodedPassword = encodeMongoCredential(stripWrappingQuotes(password));

        String credentials = "";
        if (!encodedUsername.isEmpty() || !encodedPassword.isEmpty()) {
            credentials = encodedUsername + ":" + encodedPassword + "@";
        }

        String connectionString = normalizedPrefix + "://" + credentials
                + normalizedHost + "/?authSource=admin&ssl=true";
        return connectionString;
    }

    private static String normalizeHost(String host) {
        if (host == null) {
            throw new IllegalArgumentException("MongoDB host is missing");
        }

        String value = stripWrappingQuotes(host);
        if (value.isEmpty()) {
            throw new IllegalArgumentException("MongoDB host is empty");
        }

        int schemeIndex = value.indexOf("://");
        if (schemeIndex >= 0) {
            value = value.substring(schemeIndex + 3);
        }

        int atIndex = value.lastIndexOf('@');
        if (atIndex >= 0) {
            value = value.substring(atIndex + 1);
        }

        int slashIndex = value.indexOf('/');
        if (slashIndex >= 0) {
            value = value.substring(0, slashIndex);
        }

        return value;
    }

    private static String normalizeMongoScheme(String urlPrefix) {
        String value = stripWrappingQuotes(urlPrefix);
        if (value == null || value.isEmpty()) {
            throw new IllegalArgumentException("MongoDB URL prefix is required");
        }

        String normalized = value.trim().toLowerCase();
        if (normalized.startsWith("mongodb+srv://")) {
            return "mongodb+srv";
        }
        if (normalized.startsWith("mongodb://")) {
            return "mongodb";
        }
        if (normalized.startsWith("mongodb+srv")) {
            return "mongodb+srv";
        }
        if (normalized.startsWith("mongodb")) {
            return "mongodb";
        }

        throw new IllegalArgumentException("Invalid MongoDB URL prefix: " + urlPrefix);
    }

    private static String stripWrappingQuotes(String value) {
        if (value == null) {
            return null;
        }
        String trimmed = value.trim();
        if (trimmed.length() >= 2) {
            char first = trimmed.charAt(0);
            char last = trimmed.charAt(trimmed.length() - 1);
            if ((first == '"' && last == '"') || (first == '\'' && last == '\'')) {
                return trimmed.substring(1, trimmed.length() - 1).trim();
            }
        }
        return trimmed;
    }

    private static String encodeMongoCredential(String value) {
        if (value == null) {
            return "";
        }
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }
}
```

New final utility class that holds the connection-string logic that MongoDbConfiguration builds today. The body of build and the four private helpers are moved without changing any statement or message, so the same inputs give the same string (scheme normalization, quote stripping, host trimming after the scheme, last '@' and first '/', URL-encoded credentials, and the fixed authSource=admin&ssl=true options). Moving it into a public class lets the dedicated readiness client build its connection string from the same endpoint and credentials without copying the logic. Options in the configured host are still dropped on purpose: a host value that could switch TLS or the authentication database would be a security-relevant change, so timeouts come from explicit settings instead.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/GoldenRecordMongoClientProperties.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.config;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;

import java.time.Duration;

/**
 * Client timeouts for the two MongoDB clients. Every unset value keeps the MongoDB driver default.
 */
@Data
@ConfigurationProperties(prefix = "goldenrecord.mongo.client")
public class GoldenRecordMongoClientProperties {

    /** Golden record database client (also holds the Spring Session store). */
    private Timeouts goldenRecord = new Timeouts();

    /** MEITEM source database client. */
    private Timeouts source = new Timeouts();

    @Data
    public static class Timeouts {
        private Duration connectTimeout;
        private Duration readTimeout;
        private Duration serverSelectionTimeout;
    }
}
```

New configuration-properties class under goldenrecord.mongo.client with one Timeouts block per client: golden-record (golden record database and Spring Session store) and source (MEITEM source database). Each block has connect, socket-read and server-selection timeouts as Duration values. Every value is optional: an unset value keeps the driver default for that client. An unresolved ${...} placeholder fails startup because it cannot be converted to a Duration. Per-client values let the source database keep a longer read budget for its long scans while the golden record client gets a shorter one.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:204-225.*

```java
        private String buildMongoConnectionString(String urlPrefix, String host, String username, String password) {
                return MongoConnectionStrings.build(urlPrefix, host, username, password);
        }

        // normalizeHost, normalizeMongoScheme, stripWrappingQuotes and encodeMongoCredential now live in
        // MongoConnectionStrings: delete them here together with the URLEncoder and StandardCharsets imports.
```

buildMongoConnectionString keeps its name and signature and delegates to MongoConnectionStrings.build, so both factory methods call it exactly as today. The four private helpers and the URLEncoder and StandardCharsets imports are removed from MongoDbConfiguration because they now live in MongoConnectionStrings.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:72-91.*

```java
// New imports
import com.mongodb.MongoClientSettings;
import org.springframework.boot.context.properties.EnableConfigurationProperties;
import java.time.Duration;
import java.util.concurrent.TimeUnit;

@Configuration
@EnableConfigurationProperties(GoldenRecordMongoClientProperties.class)
public class MongoDbConfiguration {
        private static final Logger LOGGER = LoggerFactory.getLogger(MongoDbConfiguration.class);

    private final MeitemGoldenRecordPropertiesConfig meitemGoldenRecordConfig;
    private final MeitemDevPropertiesConfig meitemDevConfig;
    private final GoldenRecordMongoClientProperties mongoClientProperties;

    public MongoDbConfiguration(MeitemGoldenRecordPropertiesConfig meitemGoldenRecordConfig,
                                MeitemDevPropertiesConfig meitemDevConfig,
                                GoldenRecordMongoClientProperties mongoClientProperties) {
        this.meitemGoldenRecordConfig = meitemGoldenRecordConfig;
        this.meitemDevConfig = meitemDevConfig;
        this.mongoClientProperties = mongoClientProperties;
    }

    // The two template bean methods stay as they are.

    @Primary
    @Bean
    public MongoDatabaseFactory meitemGoldenrecordFactory(final MeitemGoldenRecordPropertiesConfig mongo) throws Exception {
        LOGGER.info("Creating Golden Record MongoDatabaseFactory...");

        // Validate configuration
        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {
            throw new IllegalArgumentException("meitemgoldenrecord MongoDB host is not configured");
        }

        String connectionString = buildMongoConnectionString(
                mongo.getUrlPrefix(),
                mongo.getHost(),
                mongo.getUsername(),
                mongo.getPassword());

        return new SimpleMongoClientDatabaseFactory(
                MongoClients.create(clientSettings(connectionString, mongoClientProperties.getGoldenRecord())),
                mongo.getDatabase());
    }

    @Bean
    public MongoDatabaseFactory meitemDevFactory(final MeitemDevPropertiesConfig mongo) throws Exception {
        LOGGER.info("Creating Dev MongoDatabaseFactory...");

        // Validate configuration
        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {
            throw new IllegalArgumentException("meitemdev MongoDB host is not configured");
        }

        String connectionString = buildMongoConnectionString(
                mongo.getUrlPrefix(),
                mongo.getHost(),
                mongo.getUsername(),
                mongo.getPassword());

        return new SimpleMongoClientDatabaseFactory(
                MongoClients.create(clientSettings(connectionString, mongoClientProperties.getSource())),
                mongo.getDatabase());
    }

    /**
     * Timeout settings of both MongoDB clients; client-specific settings are added in the factory methods.
     * Unset values keep the driver defaults,
     * so the result equals what MongoClients.create(new ConnectionString(...)) used before.
     */
    MongoClientSettings clientSettings(String connectionString, GoldenRecordMongoClientProperties.Timeouts timeouts) {
        MongoClientSettings.Builder builder = MongoClientSettings.builder()
                .applyConnectionString(new ConnectionString(connectionString));

        Duration connect = positiveOrNull(timeouts.getConnectTimeout(), "connect-timeout");
        Duration read = positiveOrNull(timeouts.getReadTimeout(), "read-timeout");
        if (connect != null || read != null) {
            builder.applyToSocketSettings(socket -> {
                if (connect != null) {
                    socket.connectTimeout(connect.toMillis(), TimeUnit.MILLISECONDS);
                }
                if (read != null) {
                    socket.readTimeout(read.toMillis(), TimeUnit.MILLISECONDS);
                }
            });
        }

        Duration serverSelection = positiveOrNull(timeouts.getServerSelectionTimeout(), "server-selection-timeout");
        if (serverSelection != null) {
            builder.applyToClusterSettings(cluster ->
                    cluster.serverSelectionTimeout(serverSelection.toMillis(), TimeUnit.MILLISECONDS));
        }

        // The driver's client-side operation timeout is not used: driver 5.2 marks it as an alpha API, and it must not be
        // combined with the write-concern timeout of the majority writes.
        return builder.build();
    }

    private static Duration positiveOrNull(Duration value, String name) {
        if (value != null && (value.isZero() || value.isNegative())) {
            throw new IllegalStateException("goldenrecord.mongo.client " + name + " must be positive when set");
        }
        return value;
    }

    // The ApplicationRunner beans and the remaining members stay as they are.
}
```

Adds one client-settings method that both factory methods call. It starts from applyConnectionString on the same connection string, which is what MongoClients.create(new ConnectionString(...)) does internally today, and then applies only the values that are set: connect and socket-read timeouts (socket settings) and the server-selection timeout (cluster settings). The driver's client-side operation timeout is deliberately not used: driver 5.2 marks it as an alpha API and it must not be combined with the write-concern timeout of the majority writes. Unset values leave the driver defaults in place (connect 10 s, server selection 30 s, socket read without limit), so nothing changes until operations set a value. Zero or negative values fail startup. The properties arrive through a new constructor parameter; nothing else constructs MongoDbConfiguration. The template bean methods are not touched. The method is package-private so a unit test can build settings without connecting. It stays timeouts-only because it builds both clients: later changes that add client-level read and write settings or MongoDB command and pool metrics listeners start a builder from its result, MongoClientSettings.builder(clientSettings(...)), in the factory method of the client they apply to and keep the (connectionString, timeouts) signature. The clients still live for the lifetime of the process as today; this edit does not add client beans or a close hook. A socket-read timeout bounds each server round trip, not a whole cursor, so it must be longer than the slowest single round trip on that client, including aggregations that return their first batch late.

*Target `src/main/resources/application.yml`:58-64.*

```yaml
# Merge into the existing goldenrecord: mapping (publish stays as it is); do not add a second top-level key.
# Blank values keep the MongoDB driver defaults, which is today's behavior.
goldenrecord:
  mongo:
    client:
      golden-record:
        connect-timeout: ${GOLDENRECORD_MONGO_GR_CONNECT_TIMEOUT:}
        read-timeout: ${GOLDENRECORD_MONGO_GR_READ_TIMEOUT:}
        server-selection-timeout: ${GOLDENRECORD_MONGO_GR_SERVER_SELECTION_TIMEOUT:}
      source:
        connect-timeout: ${GOLDENRECORD_MONGO_SOURCE_CONNECT_TIMEOUT:}
        read-timeout: ${GOLDENRECORD_MONGO_SOURCE_READ_TIMEOUT:}
        server-selection-timeout: ${GOLDENRECORD_MONGO_SOURCE_SERVER_SELECTION_TIMEOUT:}
```

Declares the six client timeout settings as deployment values with blank defaults. A blank value binds as unset, which keeps the driver default, so the file can ship before any value is chosen. Operations choose the values per environment; they must fit the request deadlines and the database recovery window and be longer than the longest legitimate operation on that client.

**Notes:** A socket-read timeout bounds each server round trip, so a value shorter than the slowest legitimate round trip, such as a large aggregation's first batch, turns slow queries into errors. Callers that turn MongoDB exceptions into empty results will then return wrong answers instead of hanging, so set values only once those callers report failures. Undo by unsetting the `goldenrecord.mongo.client` values, which restores the driver defaults.

### Data Integrity / Idempotency

#### P2-003: Mutating operations and external side effects carry no operation identity or send record

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** Creates, publish and enrichment calls, and report emails carry no operation identity or send record, so repeated requests duplicate their effects.

**What does this solve:** Every ambiguous remote call becomes identifiable now, and, once agreed, repeated requests after timeouts, pod loss, or failover no longer duplicate creates, audit rows, remote loads, or emails.

**Resiliency Impact:** When a remote call or mail send times out or a pod is lost mid-operation, callers can only repeat the request, which can publish again, resubmit an enrichment load, resend emails, or create another golden record document.

**Recommended Fix:** Log one operation id at the start and outcome of publish and enrichment calls and count outcomes as succeeded, error response, unreadable response, or no response; once agreed, accept an `Idempotency-Key` header, forward it, derive document ids from it, and skip email parts a MongoDB send record shows as sent.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:763-773

```java
    @PostMapping
    @Operation(summary = "Create a new record", description = "Create a new golden item record with UPC, Item ID, and flexible data")
    @ApiResponses(value = {
        @ApiResponse(responseCode = "201", description = "Record created successfully"),
        @ApiResponse(responseCode = "400", description = "Invalid request body")
    })
    public ResponseEntity<GoldenItemRecord> createRecord(@io.swagger.v3.oas.annotations.parameters.RequestBody(description = "Golden Item Record to create") @RequestBody GoldenItemRecord record) {
        logger.info("POST /api/v1/golden-records - Creating new record: {}", record);
        GoldenItemRecord savedRecord = service.saveRecord(record);
        return ResponseEntity.status(HttpStatus.CREATED).body(savedRecord);
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:114-117

```java
    public GoldenItemRecord saveRecord(GoldenItemRecord record) {
        logger.info("Saving record: {}", record);
        return repository.save(record);
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java`:42-61

```java
    public PublishGoldenRecordResponse publish(PublishGoldenRecordRequest request) {
        URI uri = buildUri(request);
        logger.info("Calling publishGoldenRecord: {}", uri);

        try {
            PublishGoldenRecordResponse response = restClient.post()
                    .uri(uri)
                    .retrieve()
                    .body(PublishGoldenRecordResponse.class);

            logger.info("publishGoldenRecord response: message='{}', executionTime={}ms",
                    response != null ? response.getMessage() : null,
                    response != null ? response.getExecutionTime() : null);

            return response;
        } catch (Exception e) {
            logger.error("Failed to call publishGoldenRecord at {}: {}", uri, e.getMessage(), e);
            throw e;
        }
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43

```java
    public LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,
                                             LegacyEgOAuthTokenService tokenService) {
        this.publishConfig = publishConfig;
        this.tokenService = tokenService;
        this.restClient = RestClient.builder().build();
    }

    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        logger.info("Calling Legacy EG enriched attributes endpoint: {}", endpoint);

        return restClient.post()
                .uri(endpoint)
                .contentType(MediaType.APPLICATION_JSON)
                .headers(headers -> headers.setBearerAuth(bearerToken))
                .body(request)
                .retrieve()
                .toEntity(String.class);
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java`:100-141

```java
        while (true) {
            Map<String, Object> chunkResp = goldenItemRecordService.getHealthClaimsChunkAfter(upcFilter, groupCode, hasLiData, source, cursor, chunkSizeUpcs);
            @SuppressWarnings("unchecked")
            List<Map<String, Object>> chunk = (List<Map<String, Object>>) chunkResp.getOrDefault("items", Collections.emptyList());
            if (chunk.isEmpty()) break;
            partNum++;

            String csv = buildHealthClaimsCsv(chunk);
            byte[] csvBytes = csv.getBytes(StandardCharsets.UTF_8);

            int startIdx = upcsSent + 1;
            int endIdx   = upcsSent + chunk.size();
            String filename = "health-claims-" + stamp + "-part-"
                    + String.format("%03d", partNum)
                    + (totalChunks > 0 ? "-of-" + String.format("%03d", totalChunks) : "")
                    + ".csv";

            String subject = "MSP Golden Record — Health Claims Export — Part "
                    + partNum + (totalChunks > 0 ? " of " + totalChunks : "")
                    + " (UPCs " + startIdx + "–" + endIdx + ")";
            String html = buildHealthClaimsChunkEmailBody(partNum, totalChunks, startIdx, endIdx,
                    chunk.size(), upcFilter, asOf, filename);

            MimeMessage message = mailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(message, true, "UTF-8");
            helper.setFrom(fromAddress);
            helper.setTo(emails.toArray(new String[0]));
            helper.setSubject(subject);
            helper.setText(html, true);
            helper.addAttachment(filename, new ByteArrayResource(csvBytes), "text/csv");

            mailSender.send(message);
            sentChunks++;
            upcsSent += chunk.size();
            log.info("Health Claims chunk {} sent ({} UPCs, {} bytes) to {}",
                    partNum, chunk.size(), csvBytes.length, emails);

            Boolean hasMore = (Boolean) chunkResp.get("hasMore");
            cursor = (String) chunkResp.get("lastId");
            if (hasMore == null || !hasMore || cursor == null) break;
            if (partNum >= 1000) break; // safety
        }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java`:325-334

```java
        MimeMessage message = mailSender.createMimeMessage();
        MimeMessageHelper helper = new MimeMessageHelper(message, true, "UTF-8");
        helper.setFrom(fromAddress);
        helper.setTo(emails.toArray(new String[0]));
        helper.setSubject("MSP New Item Summary Report — " + startDate + " to " + endDate);
        helper.setText(html, true);

        mailSender.send(message);
        log.info("New Item Summary report sent to {}", emails);
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:223-251

```java
    public void recordAuditEntry(GoldenItemRecord record,
                                 String attributePath,
                                 Object previousValue,
                                 Object updatedValue,
                                 String updatedBy,
                                 String updatedRole,
                                 String source) {
        if (record == null) {
            return;
        }

        try {
            Document auditDoc = new Document();
            auditDoc.put("upc", record.getUpc());
            auditDoc.put("itemId", record.getItemId());
            auditDoc.put("attributePath", attributePath);
            auditDoc.put("previousValue", previousValue);
            auditDoc.put("updatedValue", updatedValue);
            auditDoc.put("updatedBy", updatedBy);
            auditDoc.put("updatedRole", updatedRole);
            auditDoc.put("updatedAt", Date.from(Instant.now()));
            auditDoc.put("source", source);

            mongoTemplate.getCollection("gr_stats_audit").insertOne(auditDoc);
            logger.info("Audit entry written for UPC: {} path: {} by: {}", record.getUpc(), attributePath, updatedBy);
        } catch (Exception e) {
            logger.warn("Failed to write audit entry for UPC: {} and path: {}", record.getUpc(), attributePath, e);
        }
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/OutboundCallOutcome.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.service;

import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClientException;
import org.springframework.web.client.RestClientResponseException;

/** Low-cardinality outcome of a call to a remote service, used for logs and outcome counters. */
final class OutboundCallOutcome {

    static final String SUCCEEDED = "succeeded";
    // The remote service answered with an error status.
    static final String ERROR_RESPONSE = "error_response";
    // The remote service answered with a success status, but its body could not be read or converted (including a timeout or
    // connection reset while the body was read).
    static final String UNREADABLE_RESPONSE = "unreadable_response";
    // No status line was received (a timeout or connection reset before the answer): the remote may or may not have applied
    // the request.
    static final String NO_RESPONSE = "no_response";

    private OutboundCallOutcome() {
    }

    static String of(Throwable error) {
        if (error instanceof RestClientResponseException) {
            return ERROR_RESPONSE;
        }
        if (error instanceof RestClientException && !(error instanceof ResourceAccessException)) {
            // For these calls RestClient reports a body that cannot be read or converted after the status line this way.
            return UNREADABLE_RESPONSE;
        }
        return NO_RESPONSE;
    }
}
```

Classifies the result of a remote call into four bounded values: 'succeeded', 'error_response' for an error status, 'unreadable_response' for any other RestClient error, which for these two calls means a success status whose body could not be read or converted, including a timeout or connection reset while that body was read (the remote answered, so the request reached it), and 'no_response' for the ambiguous case where no status line arrived (a timeout or connection reset before the answer) and the remote may or may not have applied the request, which is what an operator needs to reconcile before anyone repeats it.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java`:42-61.*

```java
// PublishGoldenRecordService.publish(...): every publish call logs one operation id at start and outcome and counts the outcome.
// Only the operationId lines, the two operationOutcome calls and the outcome variable are new.
import com.albertsons.meitem.goldenrecord.telemetry.RequestCorrelation;

    public PublishGoldenRecordResponse publish(PublishGoldenRecordRequest request) {
        URI uri = buildUri(request);
        String operationId = RequestCorrelation.currentOrNew();
        logger.info("Calling publishGoldenRecord: {} operationId={}", uri, operationId);

        try {
            PublishGoldenRecordResponse response = restClient.post()
                    .uri(uri)
                    .retrieve()
                    .body(PublishGoldenRecordResponse.class);

            logger.info("publishGoldenRecord response: operationId={}, message='{}', executionTime={}ms",
                    operationId,
                    response != null ? response.getMessage() : null,
                    response != null ? response.getExecutionTime() : null);
            failureSignals.operationOutcome("publish", OutboundCallOutcome.SUCCEEDED);

            return response;
        } catch (Exception e) {
            String outcome = OutboundCallOutcome.of(e);
            failureSignals.dependencyFailure("goldenrecord-publish", "publish", e);
            failureSignals.operationOutcome("publish", outcome);
            logger.error("Failed to call publishGoldenRecord at {}: operationId={}, outcome={}: {}", uri, operationId, outcome, e.getMessage(), e);
            throw e;
        }
    }
```

Each publish call logs one operation id (the request's correlation id, or a new id outside a request) at the start, on success and on failure, and counts the outcome. Nothing new is sent to the remote service and the exception and HTTP outcome are unchanged, so this only makes an ambiguous publish visible and traceable.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43.*

```java
// LegacyEgEnrichedAttributesService.loadFromLegacyEg(...): one operation id per call in the start, success and failure logs,
// and an outcome counter; recordFailure(...) is new. Where the agreed token invalidation after a 401 is already in
// place or ships in the same release, apply the composed version of this method that keeps that branch instead; where the
// agreed re-send after a 401 is also in place, apply the composed re-send version instead.
import com.albertsons.meitem.goldenrecord.telemetry.RequestCorrelation;

    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        String operationId = RequestCorrelation.currentOrNew();
        logger.info("Calling Legacy EG enriched attributes endpoint: {} operationId={}", endpoint, operationId);

        try {
            ResponseEntity<String> response = restClient.post()
                    .uri(endpoint)
                    .contentType(MediaType.APPLICATION_JSON)
                    .headers(headers -> headers.setBearerAuth(bearerToken))
                    .body(request)
                    .retrieve()
                    .toEntity(String.class);
            failureSignals.operationOutcome("enriched-attributes", OutboundCallOutcome.SUCCEEDED);
            logger.info("Legacy EG enriched attributes response: operationId={}, status={}", operationId, response.getStatusCode().value());
            return response;
        } catch (RuntimeException e) {
            recordFailure(endpoint, operationId, e);
            throw e;
        }
    }

    private void recordFailure(String endpoint, String operationId, RuntimeException error) {
        String outcome = OutboundCallOutcome.of(error);
        failureSignals.dependencyFailure("legacy-eg", "enriched-attributes", error);
        failureSignals.operationOutcome("enriched-attributes", outcome);
        logger.error("Legacy EG enriched attributes call to {} failed: operationId={}, outcome={}: {}", endpoint, operationId, outcome, error.getMessage());
    }
```

Same as for publish: one operation id in the start, success and failure logs and an outcome counter. No header or request is added and the token is not dropped after a 401. Where the agreed token invalidation after a 401 is already applied or ships in the same release, the composed version of this method is applied instead, so that branch is kept; where the approved re-send after a 401 is also applied, the composed re-send version is applied instead, which logs and counts both sends under the same operation id.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/operation/OperationKeys.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.operation;

import org.slf4j.MDC;

import java.nio.charset.StandardCharsets;
import java.util.Optional;
import java.util.UUID;
import java.util.regex.Pattern;

/**
 * Caller-supplied operation key of the current request. The same key always maps to the same derived identifiers, so a
 * repeated request can be recognized.
 */
public final class OperationKeys {

    public static final String MDC_KEY = "operationKey";

    private static final Pattern WELL_FORMED = Pattern.compile("[A-Za-z0-9._:-]{1,128}");

    private OperationKeys() {
    }

    public static Optional<String> current() {
        String value = MDC.get(MDC_KEY);
        return value == null || value.isBlank() ? Optional.empty() : Optional.of(value);
    }

    public static boolean isWellFormed(String key) {
        return key != null && WELL_FORMED.matcher(key).matches();
    }

    /** Deterministic identifier for something created under an operation key; scope keeps different kinds of records apart. */
    public static String derivedId(String scope, String key) {
        return scope + "-" + UUID.nameUUIDFromBytes((scope + ":" + key).getBytes(StandardCharsets.UTF_8));
    }
}
```

Reads the caller's operation key for the current request and derives stable identifiers from it, so the same key always yields the same document or audit id. Keys are limited to a short, log-safe character set.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/operation/IdempotencyKeyFilter.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.operation;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.slf4j.MDC;
import org.springframework.core.Ordered;
import org.springframework.core.annotation.Order;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;
import java.util.Set;

/** Makes the caller's Idempotency-Key of a state-changing request available to the code that performs its side effects. */
@Component
@Order(Ordered.HIGHEST_PRECEDENCE + 2)
public class IdempotencyKeyFilter extends OncePerRequestFilter {

    static final String HEADER = "Idempotency-Key";
    private static final Set<String> STATE_CHANGING = Set.of("POST", "PUT", "PATCH", "DELETE");

    @Override
    protected boolean shouldNotFilter(HttpServletRequest request) {
        return !STATE_CHANGING.contains(request.getMethod());
    }

    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain filterChain)
            throws ServletException, IOException {
        String key = request.getHeader(HEADER);
        if (key == null || key.isBlank()) {
            filterChain.doFilter(request, response);
            return;
        }
        if (!OperationKeys.isWellFormed(key)) {
            response.sendError(HttpServletResponse.SC_BAD_REQUEST, HEADER + " must be 1-128 characters of letters, digits, '.', '_', ':' or '-'");
            return;
        }
        MDC.put(OperationKeys.MDC_KEY, key);
        try {
            filterChain.doFilter(request, response);
        } finally {
            MDC.remove(OperationKeys.MDC_KEY);
        }
    }
}
```

For POST, PUT, PATCH and DELETE requests, a well-formed Idempotency-Key header is made available to the code that performs side effects for the duration of the request; a malformed key is answered with 400; requests without the header behave as today. This is a new API contract for callers, so it needs the owners' agreement.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java`:42-61.*

```java
// PublishGoldenRecordService: the caller's operation key is forwarded to the GoldenRecord service under the agreed header.
// New imports, field and helper; in publish(...) only the .headers(...) line of the call chain is new.
import com.albertsons.meitem.goldenrecord.operation.OperationKeys;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;

    @Value("${goldenrecord.publish.idempotency-key-header:}")
    private String idempotencyKeyHeader = "";

    private void addIdempotencyKey(HttpHeaders headers) {
        if (idempotencyKeyHeader != null && !idempotencyKeyHeader.isBlank()) {
            OperationKeys.current().ifPresent(key -> headers.set(idempotencyKeyHeader.trim(), key));
        }
    }

            PublishGoldenRecordResponse response = restClient.post()
                    .uri(uri)
                    .headers(this::addIdempotencyKey)
                    .retrieve()
                    .body(PublishGoldenRecordResponse.class);
```

Sends the caller's operation key to the GoldenRecord service under a configured header name, so the remote service can recognize a repeated publish. Nothing is sent when the header name is blank or the request carries no key.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43.*

```java
// LegacyEgEnrichedAttributesService: the caller's operation key is forwarded with the enriched-attributes load.
// New imports, field and helper; only the headers lambda of the request chain changes. Without the re-send version the chain
// is in loadFromLegacyEg(...); with the re-send version it is in send(...), so both sends carry the key.
import com.albertsons.meitem.goldenrecord.operation.OperationKeys;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;

    @Value("${goldenrecord.publish.idempotency-key-header:}")
    private String idempotencyKeyHeader = "";

    private void addIdempotencyKey(HttpHeaders headers) {
        if (idempotencyKeyHeader != null && !idempotencyKeyHeader.isBlank()) {
            OperationKeys.current().ifPresent(key -> headers.set(idempotencyKeyHeader.trim(), key));
        }
    }

            ResponseEntity<String> response = restClient.post()
                    .uri(endpoint)
                    .contentType(MediaType.APPLICATION_JSON)
                    .headers(headers -> {
                        headers.setBearerAuth(bearerToken);
                        addIdempotencyKey(headers);
                    })
                    .body(request)
                    .retrieve()
                    .toEntity(String.class);

    // send(...) of the re-send version, the request chain of both sends:
    private ResponseEntity<String> send(String endpoint, LegacyEgEnrichedAttributesRequest request, String bearerToken) {
        return restClient.post()
                .uri(endpoint)
                .contentType(MediaType.APPLICATION_JSON)
                .headers(headers -> {
                    headers.setBearerAuth(bearerToken);
                    addIdempotencyKey(headers);
                })
                .body(request)
                .retrieve()
                .toEntity(String.class);
    }
```

Sends the caller's operation key with the enriched-attributes load under the same configured header name; nothing is sent when it is blank or the request has no key. Where the approved re-send after a 401 is applied, the header is set inside its send(...) helper, so the second send carries the same key.

*Target `src/main/resources/application.yml`:58-64.*

```yaml
# Merge into the existing goldenrecord.publish mapping; do not add a second top-level goldenrecord: key.
goldenrecord:
  publish:
    # Header name under which the caller's operation key is sent to the GoldenRecord service; blank = not sent.
    idempotency-key-header: ${GOLDENRECORD_PUBLISH_IDEMPOTENCY_KEY_HEADER:}
```

Deployment value for the header name the GoldenRecord service expects; blank means the key is not sent.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:763-773.*

```java
// GoldenItemRecordController.createRecord(...): a create that carries an operation key gets an id derived from the key, and a
// repeat of an accepted create returns the stored record instead of inserting another document. The lines between
// "OperationKeys.current()" and the closing brace of the outer if are new; the rest of the method stays.
import com.albertsons.meitem.goldenrecord.operation.OperationKeys;

    public ResponseEntity<GoldenItemRecord> createRecord(@io.swagger.v3.oas.annotations.parameters.RequestBody(description = "Golden Item Record to create") @RequestBody GoldenItemRecord record) {
        logger.info("POST /api/v1/golden-records - Creating new record: {}", record);
        Optional<String> operationKey = OperationKeys.current();
        if (operationKey.isPresent() && record.getId() == null) {
            record.setId(OperationKeys.derivedId("golden-record", operationKey.get()));
            Optional<GoldenItemRecord> accepted = service.findById(record.getId());
            if (accepted.isPresent()) {
                logger.info("POST /api/v1/golden-records - repeat of an accepted create; id={}", record.getId());
                return ResponseEntity.ok(accepted.get());
            }
        }
        GoldenItemRecord savedRecord = service.saveRecord(record);
        return ResponseEntity.status(HttpStatus.CREATED).body(savedRecord);
    }
```

A create request that carries an operation key and no id gets an id derived from the key; if a record with that id already exists the stored record is returned with 200 instead of inserting another document. Concurrent repeats write the same id, so they cannot create two documents. Requests without a key behave as today. The save path behind this method is changed elsewhere for region ownership: keep that change and insert only these lines before the save.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:223-251.*

```java
// GoldenItemRecordService.recordAuditEntry(...): an audit row written under an operation key gets an id derived from the key,
// the record and the attribute path, so a repeated request does not add a second row. Two additions to the method as the
// edit-and-audit changes leave it; every other statement, including the failure report and the transaction check, stays.
import com.albertsons.meitem.goldenrecord.operation.OperationKeys;
import com.mongodb.ErrorCategory;
import com.mongodb.MongoWriteException;

    // New statement right after "Document auditDoc = new Document();":
            OperationKeys.current().ifPresent(key ->
                    auditDoc.put("_id", OperationKeys.derivedId("audit", key + ":" + record.getUpc() + ":" + attributePath)));

    // New first statement of the catch block, after the transaction check where that check exists:
            if (e instanceof MongoWriteException writeError && writeError.getError().getCategory() == ErrorCategory.DUPLICATE_KEY) {
                logger.info("Audit entry already recorded for this operation; UPC: {} path: {}", record.getUpc(), attributePath);
                return;
            }
```

An audit row written while the request carries an operation key gets an id derived from the key, the UPC and the attribute path, and a duplicate-key error on insert is treated as 'already recorded'. Without a key the row gets a fresh id, as today. This is a focused edit of a method whose transaction handling is changed elsewhere; keep that structure and add only the derived id and the duplicate-key branch.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailSendLedger.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.service;

/**
 * Durable record of the email parts already handed to the mail server for one caller operation. A repeat of the same
 * operation skips the parts recorded here. An implementation must survive pod restarts and be visible to every
 * instance, in both regions, that can receive the repeated request.
 */
public interface EmailSendLedger {

    boolean wasSent(String operationKey, String partId);

    void recordSent(String operationKey, String partId);
}
```

Technology-neutral contract for a durable send record: has this part already been handed to the mail server for this operation, and record that it has. It states the durability and cross-region visibility an implementation must provide without choosing a store.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/MongoEmailSendLedger.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.service;

import org.bson.Document;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.dao.DataAccessException;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.data.domain.Sort;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.index.Index;
import org.springframework.data.mongodb.core.index.IndexOperations;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.util.Date;

/**
 * Email send record in the golden record database: one document per part handed to the mail server for an operation.
 * Coordination data under the approved Atlas design (not record-scoped), so the collection stays unsharded on the primary
 * shard and both regions see the same records. Writes go through the golden record template and its majority write concern.
 */
@Component
@ConditionalOnProperty(name = "goldenrecord.email.send-ledger.enabled", havingValue = "true")
public class MongoEmailSendLedger implements EmailSendLedger, ApplicationRunner {

    static final String COLLECTION = "email_send_ledger";
    static final String UNIQUE_INDEX = "email_send_ledger_operation_part_unique";
    static final String RETENTION_INDEX = "email_send_ledger_recorded_at_ttl";

    private static final Logger LOGGER = LoggerFactory.getLogger(MongoEmailSendLedger.class);

    private final MongoTemplate mongoTemplate;
    private final Duration retention;

    public MongoEmailSendLedger(@Qualifier("meitemGoldenrecordMongoTemplate") MongoTemplate mongoTemplate,
                                @Value("${goldenrecord.email.send-ledger.retention:}") String retention) {
        this.mongoTemplate = mongoTemplate;
        this.retention = retentionFor(retention);
    }

    static Duration retentionFor(String value) {
        if (value == null || value.isBlank()) {
            return null;
        }
        Duration retention;
        try {
            retention = DurationStyle.detectAndParse(value.trim());
        } catch (IllegalArgumentException e) {
            throw new IllegalStateException("goldenrecord.email.send-ledger.retention is not a duration: " + value, e);
        }
        // Time-to-live indexes count whole seconds.
        if (retention.getSeconds() < 1) {
            throw new IllegalStateException("goldenrecord.email.send-ledger.retention must be at least one second: " + value);
        }
        return retention;
    }

    @Override
    public boolean wasSent(String operationKey, String partId) {
        return mongoTemplate.exists(byPart(operationKey, partId), COLLECTION);
    }

    @Override
    public void recordSent(String operationKey, String partId) {
        Document part = new Document("operationKey", operationKey).append("partId", partId).append("recordedAt", new Date());
        try {
            mongoTemplate.insert(part, COLLECTION);
        } catch (DuplicateKeyException e) {
            LOGGER.debug("Email part {} was already recorded for this operation", partId);
        } catch (DataAccessException e) {
            // The part was already delivered, so the export goes on; a repeat of the operation may send this part again.
            LOGGER.warn("Could not record email part {} as sent", partId, e);
        }
    }

    @Override
    public void run(ApplicationArguments args) {
        IndexOperations indexes = mongoTemplate.indexOps(COLLECTION);
        ensure(indexes, new Index().on("operationKey", Sort.Direction.ASC).on("partId", Sort.Direction.ASC)
                .unique().named(UNIQUE_INDEX));
        if (retention != null) {
            ensure(indexes, new Index().on("recordedAt", Sort.Direction.ASC).expire(retention).named(RETENTION_INDEX));
        }
    }

    private static void ensure(IndexOperations indexes, Index index) {
        try {
            indexes.ensureIndex(index);
        } catch (RuntimeException e) {
            LOGGER.error("Could not create index {} on {}", index.getIndexOptions().get("name"), COLLECTION, e);
        }
    }

    private static Query byPart(String operationKey, String partId) {
        return Query.query(Criteria.where("operationKey").is(operationKey).and("partId").is(partId));
    }
}
```

MongoDB implementation of the send record in the golden record database. Recording a part inserts one document with the operation key, the part id and the time it was recorded; a unique index on the operation key and part id makes a second record of the same part a duplicate-key answer, which means it is already recorded and is not an error. Asking whether a part was sent is an exists query on that pair. The collection is coordination data under the approved Atlas design (ownership and shard-key rules): it is not record-scoped, so it stays unsharded on the primary shard, both regions read and write the same records, and its writes depend on that shard's primary. Writes go through the golden record template, which carries the majority write concern and the optional write timeout of the Mongo durability change; reads use the golden record client's majority read concern. The unique index is ensured at startup; a time-to-live index on the recorded time is added only when goldenrecord.email.send-ledger.retention is set (blank keeps records without expiry; a value that is not a duration or is under one second fails startup naming the setting). The bean exists only when goldenrecord.email.send-ledger.enabled is true; otherwise there is no ledger bean and every part is sent as today. A failed index creation is logged and startup continues, like the existing startup collection checks. A failed record after the mail server accepted a part is logged and the export goes on, so a repeat may send that one part again (at-least-once); a failed lookup fails the export, which reads the same database. Changing the retention later needs the database owners to change the existing time-to-live index.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java`:100-141.*

```java
// EmailReportService: parts already sent for the caller's operation key are skipped on a repeat. New imports, field and
// helpers; inside the two send paths only the alreadySent/recordSent lines are new. Without a ledger bean or an operation
// key every part is sent, as before.
import com.albertsons.meitem.goldenrecord.operation.OperationKeys;
import org.springframework.beans.factory.annotation.Autowired;

    @Autowired(required = false)
    private EmailSendLedger emailSendLedger;

    private boolean alreadySent(String partId) {
        Optional<String> operationKey = OperationKeys.current();
        return emailSendLedger != null && operationKey.isPresent() && emailSendLedger.wasSent(operationKey.get(), partId);
    }

    private void recordSent(String partId) {
        Optional<String> operationKey = OperationKeys.current();
        if (emailSendLedger != null && operationKey.isPresent()) {
            emailSendLedger.recordSent(operationKey.get(), partId);
        }
    }

    // sendHealthClaimsCsvReport(...), inside the chunk loop, replacing the single mailSender.send(message) statement:
            String partId = "health-claims-" + chunkSizeUpcs + "-part-" + partNum;
            if (alreadySent(partId)) {
                log.info("Health Claims chunk {} was already sent for this operation; not sending it again", partNum);
            } else {
                mailSender.send(message);
                recordSent(partId);
            }

    // sendNewItemSummaryReport(...), replacing the final mailSender.send(message) statement:
        if (alreadySent("new-item-summary")) {
            log.info("New Item Summary report was already sent for this operation; not sending it again");
            return;
        }
        mailSender.send(message);
        recordSent("new-item-summary");
```

When a send record and an operation key are both present, parts already sent for that key are skipped and each sent part is recorded right after the mail server accepts it. The part id includes the chunk size so a repeat with different chunking is not mistaken for the same parts. A crash between send and record still resends that one part. Without a ledger or key every part is sent, as today. This is a focused edit: in the health-claims export only the mailSender.send(message) statement inside the part loop is wrapped, and the shutdown check that another change adds at the top of that loop stays as it is; in the new-item summary only the final send statement is wrapped.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43.*

```java
// LegacyEgEnrichedAttributesService.loadFromLegacyEg(...) with operation logging and the agreed token invalidation
// after a 401: the operation-logging version plus the catch block for HttpClientErrorException.Unauthorized, which is the only
// new part. recordFailure(...) stays as the operation-logging version defines it. Where the agreed re-send after a
// 401 is also in place, apply the composed re-send version instead.
import org.springframework.web.client.HttpClientErrorException;

    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        String operationId = RequestCorrelation.currentOrNew();
        logger.info("Calling Legacy EG enriched attributes endpoint: {} operationId={}", endpoint, operationId);

        try {
            ResponseEntity<String> response = restClient.post()
                    .uri(endpoint)
                    .contentType(MediaType.APPLICATION_JSON)
                    .headers(headers -> headers.setBearerAuth(bearerToken))
                    .body(request)
                    .retrieve()
                    .toEntity(String.class);
            failureSignals.operationOutcome("enriched-attributes", OutboundCallOutcome.SUCCEEDED);
            logger.info("Legacy EG enriched attributes response: operationId={}, status={}", operationId, response.getStatusCode().value());
            return response;
        } catch (HttpClientErrorException.Unauthorized e) {
            tokenService.invalidate(bearerToken);
            recordFailure(endpoint, operationId, e);
            throw e;
        } catch (RuntimeException e) {
            recordFailure(endpoint, operationId, e);
            throw e;
        }
    }
```

The operation-logging version of the enriched-attributes call composed with the agreed token invalidation: after a 401 the rejected token is dropped, the failure is logged and counted under the operation id, and the request still fails after one send. It adds no behavior beyond the two versions it combines and needs the same agreement as the token invalidation edits, which covers this version too. Once that decision is made, this version replaces both method bodies, whichever of the two ships second, so neither the shipped operation logging nor the approved invalidation branch is dropped.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43.*

```java
// LegacyEgEnrichedAttributesService.loadFromLegacyEg(...) with operation logging, the token invalidation after a 401 and the
// agreed re-send: send(...) stays as the re-send version defines it (with the operation-key header where that is
// applied) and recordFailure(...) as the operation-logging version defines it; only this method body changes.
    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        String operationId = RequestCorrelation.currentOrNew();
        logger.info("Calling Legacy EG enriched attributes endpoint: {} operationId={}", endpoint, operationId);

        try {
            ResponseEntity<String> response = send(endpoint, request, bearerToken);
            failureSignals.operationOutcome("enriched-attributes", OutboundCallOutcome.SUCCEEDED);
            logger.info("Legacy EG enriched attributes response: operationId={}, status={}", operationId, response.getStatusCode().value());
            return response;
        } catch (HttpClientErrorException.Unauthorized e) {
            tokenService.invalidate(bearerToken);
            recordFailure(endpoint, operationId, e);
            String refreshedToken = tokenService.resolveBearerToken();
            if (refreshedToken.equals(bearerToken)) {
                throw e;
            }
            logger.info("Legacy EG rejected the bearer token; sending the request once more with a new token: operationId={}", operationId);
            try {
                ResponseEntity<String> response = send(endpoint, request, refreshedToken);
                failureSignals.operationOutcome("enriched-attributes", OutboundCallOutcome.SUCCEEDED);
                logger.info("Legacy EG enriched attributes response: operationId={}, status={}", operationId, response.getStatusCode().value());
                return response;
            } catch (RuntimeException secondError) {
                recordFailure(endpoint, operationId, secondError);
                throw secondError;
            }
        } catch (RuntimeException e) {
            recordFailure(endpoint, operationId, e);
            throw e;
        }
    }
```

The operation-logging version of the enriched-attributes call composed with the agreed token invalidation and the agreed re-send after a 401: the rejected token is dropped, the 401 is logged and counted under the operation id, and the request is sent once more with the new token through the re-send version's send(...) helper; the second send is logged and counted under the same operation id. Each send is counted, so a re-sent call counts the 401 and the outcome of the second send. Where the operation key is forwarded, the header is set inside send(...), so both sends carry it. It adds no behavior beyond the versions it combines, so it follows the re-send and token invalidation decisions: it is released by those two decisions and replaces the re-send, invalidation and operation-logging method bodies, whichever ships last.

**Notes:** Key-derived ids are strings while existing ids are ObjectIds, so tools that assume ObjectId ids must accept both. Forwarding a key prevents duplicate remote effects only if the remote service deduplicates, which is not confirmed. The send record is one collection shared by both regions on the primary shard, so its writes depend on that shard's primary and its retention is an owner decision.

**MSFT Reference:** [AKS scheduler and pod lifecycle best practices](https://learn.microsoft.com/azure/aks/operator-best-practices-scheduler)

### Observability

#### P2-004: Kafka consumer failure, lag and staleness produce no health, metric or alertable signal

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** Kafka consumer failures, lag, and post-catch-up staleness produce no health, metric, or alertable signal, and responses keep reporting counts as fresh.

**What does this solve:** Operators can alert on a region whose statistics consumers stopped receiving or keep failing, see lag and throughput per topic, and verify recovery; once agreed, stale counts stop being reported as fresh.

**Resiliency Impact:** When the regional Kafka cluster becomes unavailable or a consumer keeps failing, the service keeps reporting fresh statistics and healthy pods, so operators cannot detect, locate, or confirm recovery of a stopped dashboard.

**Recommended Fix:** Add a per-topic consumer status with receiving, caught-up, lag, and poll and fetch age gauges plus record, error, and restart counters through a `FailureSignals` Micrometer implementation; keep Kafka out of every health group; once agreed, report `cacheFresh` false while a consumer is not receiving.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:328-358

```java
    public Map<String, Object> getImageChangeCountByTopicLast24Hours(List<String> topics) {
        long cutoff = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);
        Map<String, Long> counts = new LinkedHashMap<>();
        boolean allCaughtUp = true;

        for (String topic : topics) {
            ConcurrentLinkedDeque<Long> deque = topicTimestamps.get(topic);
            AtomicBoolean caughtUp = topicCaughtUp.get(topic);
            if (deque == null || caughtUp == null) {
                counts.put(topic, 0L);
                allCaughtUp = false;
            } else {
                pruneTimestamps(deque, cutoff);
                counts.put(topic, (long) deque.size());
                if (!caughtUp.get()) allCaughtUp = false;
            }
        }

        long total = counts.values().stream().mapToLong(Long::longValue).sum();
        String asOf = ZonedDateTime.now(ZoneId.of("America/Los_Angeles")).format(DISPLAY_FMT);

        Map<String, Object> response = new LinkedHashMap<>();
        response.put("topics", counts);
        response.put("totalImageChanges", total);
        response.put("cacheHit", true);
        response.put("cacheFresh", allCaughtUp);
        response.put("refreshInProgress", !allCaughtUp);
        response.put("computedAtEpochMs", System.currentTimeMillis());
        response.put("asOf", asOf);
        return response;
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:212-222

```java
            } catch (Exception e) {
                if (running.get()) {
                    logger.warn("[{}] Consumer error, restarting in 15s: {}", topicName, e.getMessage());
                    try { Thread.sleep(15_000); } catch (InterruptedException ie) {
                        Thread.currentThread().interrupt();
                        break;
                    }
                }
            }
        }
        logger.info("[{}] 24h consumer thread stopped.", topicName);
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:174-174

```java
                    topicLastPollMs.get(topicName).set(System.currentTimeMillis());
```

**File:** `build.gradle`:44-84

```groovy
dependencies {
    implementation 'org.springframework.boot:spring-boot-starter-mail'
    implementation 'org.springframework.boot:spring-boot-starter-jdbc'
    implementation 'com.ibm.db2:jcc:11.5.9.0'
    implementation 'org.apache.kafka:kafka-clients:3.7.0'
    implementation 'org.apache.poi:poi-ooxml:5.4.1'
    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-spring', version: '5.12.0'
    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-provider-mongo', version: '5.12.0'
    implementation 'org.apache.commons:commons-lang3:3.14.0'
    implementation 'org.springframework.boot:spring-boot-starter-web'
    implementation 'org.springframework.boot:spring-boot-starter-actuator'
    implementation 'io.springfox:springfox-swagger2:2.9.2'
    implementation 'io.springfox:springfox-swagger-ui:3.0.0'
    implementation 'io.springfox:springfox-swagger-common:2.9.2'
    implementation 'org.projectlombok:lombok:1.18.24'
    annotationProcessor 'org.projectlombok:lombok:1.18.24'
    implementation 'org.apache.commons:commons-lang3:3.12.0'
    implementation 'org.mongodb:mongodb-driver-reactivestreams'
    implementation 'commons-io:commons-io:2.18.0'
    implementation 'org.springframework.security:spring-security-crypto:6.4.4'
    implementation 'org.springframework.boot:spring-boot-starter-security'
    implementation 'org.springframework.boot:spring-boot-starter-freemarker'
    implementation 'io.jsonwebtoken:jjwt-api:0.12.5'
    runtimeOnly 'io.jsonwebtoken:jjwt-impl:0.12.5'
    runtimeOnly 'io.jsonwebtoken:jjwt-jackson:0.12.5'
    implementation 'jakarta.persistence:jakarta.persistence-api'
    implementation 'org.springframework.boot:spring-boot-starter-data-mongodb'
    implementation 'org.springframework.session:spring-session-data-mongodb'
    implementation 'org.springframework.boot:spring-boot-starter-validation'
    implementation 'com.microsoft.graph:microsoft-graph:5.+'
    implementation 'com.azure:azure-identity:1.+'
    implementation 'org.springdoc:springdoc-openapi-starter-webmvc-ui:2.8.14'
    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:4.21.0'
    testImplementation 'org.springframework.boot:spring-boot-starter-test'
    testImplementation 'org.junit.jupiter:junit-jupiter-api'
    testImplementation 'org.junit.jupiter:junit-jupiter-engine'
    testImplementation 'org.springframework.security:spring-security-test'
    testImplementation 'org.mockito:mockito-inline:2.13.0'
    testImplementation 'org.mockito:mockito-inline:3.12.4'
    testImplementation 'junit:junit:4.12'
}
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:301-311

```java
            } catch (Exception e) {
                if (running.get()) {
                    logger.warn("[{}] 7d consumer error, restarting in 15s: {}", topicName, e.getMessage());
                    try { Thread.sleep(15_000); } catch (InterruptedException ie) {
                        Thread.currentThread().interrupt();
                        break;
                    }
                }
            }
        }
        logger.info("[{}] 7-day consumer thread stopped.", topicName);
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/observability/FailureSignals.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.observability;

/**
 * Records dependency failures and operation outcomes as low-cardinality signals. Callers pass constant dependency,
 * operation and outcome names; the exception is reduced to its simple class name.
 */
public interface FailureSignals {

    /** Records nothing; the default for fields when no implementation is available (for example in plain unit tests). */
    FailureSignals NOOP = new FailureSignals() {
        @Override
        public void dependencyFailure(String dependency, String operation, Throwable error) {
        }

        @Override
        public void operationOutcome(String operation, String outcome) {
        }
    };

    /** Counts goldenrecord.dependency.failures{dependency, operation, exception}. */
    void dependencyFailure(String dependency, String operation, Throwable error);

    /** Counts goldenrecord.operation.outcomes{operation, outcome}. */
    void operationOutcome(String operation, String outcome);
}
```

A small interface other services use to record dependency failures and operation outcomes with constant, low-cardinality names. The NOOP constant lets every caller keep a non-final field with a safe default, so existing constructors and plain unit tests keep working when no implementation is present.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/observability/MicrometerFailureSignals.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.observability;

import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import org.springframework.stereotype.Component;

/** Micrometer implementation of {@link FailureSignals}; the counters are readable through the metrics endpoint. */
@Component
public class MicrometerFailureSignals implements FailureSignals {

    static final String DEPENDENCY_FAILURES = "goldenrecord.dependency.failures";
    static final String OPERATION_OUTCOMES = "goldenrecord.operation.outcomes";

    private final MeterRegistry registry;

    public MicrometerFailureSignals(MeterRegistry registry) {
        this.registry = registry;
    }

    @Override
    public void dependencyFailure(String dependency, String operation, Throwable error) {
        Counter.builder(DEPENDENCY_FAILURES)
                .description("Failed calls to a dependency, by dependency, operation and exception type")
                .tag("dependency", nameOrUnknown(dependency))
                .tag("operation", nameOrUnknown(operation))
                .tag("exception", exceptionName(error))
                .register(registry)
                .increment();
    }

    @Override
    public void operationOutcome(String operation, String outcome) {
        Counter.builder(OPERATION_OUTCOMES)
                .description("Outcomes of application operations, by operation and outcome")
                .tag("operation", nameOrUnknown(operation))
                .tag("outcome", nameOrUnknown(outcome))
                .register(registry)
                .increment();
    }

    static String exceptionName(Throwable error) {
        if (error == null) {
            return "none";
        }
        String name = error.getClass().getSimpleName();
        return name.isEmpty() ? error.getClass().getName() : name;
    }

    private static String nameOrUnknown(String name) {
        return name == null || name.isBlank() ? "unknown" : name;
    }
}
```

Micrometer implementation registered as a Spring component: two counters, dependency failures by dependency, operation and exception simple class name, and operation outcomes by operation and outcome. Null or blank names become 'unknown' so a caller mistake cannot fail a request. The counters are readable through the existing metrics endpoint.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/observability/KafkaConsumerStatus.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.observability;

import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.Gauge;
import io.micrometer.core.instrument.MeterRegistry;
import org.apache.kafka.clients.consumer.Consumer;
import org.apache.kafka.common.Metric;
import org.apache.kafka.common.MetricName;
import org.apache.kafka.common.TopicPartition;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import java.util.Collection;
import java.util.Map;
import java.util.OptionalLong;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;
import java.util.concurrent.atomic.AtomicReference;
import java.util.function.LongSupplier;

/**
 * Status of the statistics consumer threads, one track per topic and window, published as metrics and as log lines
 * when the state changes. It is deliberately not a health indicator: Kafka never changes readiness, liveness or the
 * aggregate health status.
 */
@Component
public class KafkaConsumerStatus {

    /** Lifecycle of one consumer thread. */
    public enum State { STARTING, CATCHING_UP, CAUGHT_UP, NOT_RECEIVING, RESTARTING, STOPPED }

    private static final Logger logger = LoggerFactory.getLogger(KafkaConsumerStatus.class);
    // Cumulative count of completed fetch responses published by the Kafka consumer client.
    private static final String FETCH_METRICS_GROUP = "consumer-fetch-manager-metrics";
    private static final String FETCH_RESPONSES = "fetch-total";

    private final MeterRegistry registry;
    private final LongSupplier clock;
    private final Map<String, Track> tracks = new ConcurrentHashMap<>();

    @Autowired
    public KafkaConsumerStatus(ObjectProvider<MeterRegistry> registry) {
        this(registry.getIfAvailable(), System::currentTimeMillis);
    }

    public KafkaConsumerStatus(MeterRegistry registry, LongSupplier clock) {
        this.registry = registry;
        this.clock = clock;
    }

    /** Tracks state without publishing meters; the default when the service is built without Spring. */
    public static KafkaConsumerStatus detached() {
        return new KafkaConsumerStatus((MeterRegistry) null, System::currentTimeMillis);
    }

    public Track track(String topic, String window) {
        return tracks.computeIfAbsent(topic + "|" + window, key -> new Track(topic, window));
    }

    /** False only while the consumer of this topic and window is failing, restarting, stopped or receiving no fetch responses. */
    public boolean isReceiving(String topic, String window) {
        Track track = tracks.get(topic + "|" + window);
        return track == null || track.isReceiving();
    }

    /** The consumer's count of completed fetch responses, or null when the client does not publish it. */
    public static Metric fetchResponseMetric(Consumer<?, ?> consumer) {
        for (Map.Entry<MetricName, ? extends Metric> entry : consumer.metrics().entrySet()) {
            MetricName name = entry.getKey();
            if (FETCH_RESPONSES.equals(name.name()) && FETCH_METRICS_GROUP.equals(name.group())) {
                return entry.getValue();
            }
        }
        return null;
    }

    public static double valueOf(Metric metric) {
        Object value = metric == null ? null : metric.metricValue();
        return value instanceof Number number ? number.doubleValue() : Double.NaN;
    }

    /**
     * Records still to read on the assigned partitions, from the consumer's cached positions and end offsets; -1 when unknown.
     * Never blocks, but while a partition's end offset is unknown the client may send one non-blocking end-offset request for it.
     */
    public static long totalLag(Consumer<?, ?> consumer, Collection<TopicPartition> partitions) {
        long total = 0;
        for (TopicPartition partition : partitions) {
            OptionalLong lag = consumer.currentLag(partition);
            if (lag.isEmpty()) {
                return -1;
            }
            total += lag.getAsLong();
        }
        return total;
    }

    /** State of one consumer thread: written only by that thread, read by meters and request threads. */
    public final class Track {

        private final String topic;
        private final String window;
        private final AtomicReference<State> state = new AtomicReference<>(State.STARTING);
        private final AtomicLong lastPollMs;
        private final AtomicLong lastFetchProgressMs;
        private final AtomicLong lag = new AtomicLong(-1);
        private final Counter records;
        private final Counter matched;
        private final Counter restarts;
        private volatile long stallAfterMs;
        private volatile double lastFetchResponses = Double.NaN;

        private Track(String topic, String window) {
            this.topic = topic;
            this.window = window;
            long now = clock.getAsLong();
            this.lastPollMs = new AtomicLong(now);
            this.lastFetchProgressMs = new AtomicLong(now);
            this.records = counter("goldenrecord.kafka.consumer.records", "Records returned by poll");
            this.matched = counter("goldenrecord.kafka.consumer.matched", "Records that matched the image-change filter and were stored");
            this.restarts = counter("goldenrecord.kafka.consumer.restarts", "Times the listener recreated its consumer after a failure");
            if (registry != null) {
                Gauge.builder("goldenrecord.kafka.consumer.receiving", this,
                                t -> t.state() == State.CATCHING_UP || t.state() == State.CAUGHT_UP ? 1 : 0)
                        .description("1 while the consumer is subscribed and receiving fetch responses")
                        .tags("topic", topic, "window", window).register(registry);
                Gauge.builder("goldenrecord.kafka.consumer.caught.up", this, t -> t.state() == State.CAUGHT_UP ? 1 : 0)
                        .description("1 once the consumer has read up to the end offsets seen at subscription and is receiving")
                        .tags("topic", topic, "window", window).register(registry);
                Gauge.builder("goldenrecord.kafka.consumer.lag", this, t -> t.lag.get() < 0 ? Double.NaN : t.lag.get())
                        .description("Records between the consumer position and the end of the assigned partitions")
                        .baseUnit("records").tags("topic", topic, "window", window).register(registry);
                Gauge.builder("goldenrecord.kafka.consumer.last.poll.age", this, t -> (clock.getAsLong() - t.lastPollMs.get()) / 1000.0)
                        .description("Time since the listener last returned from poll")
                        .baseUnit("seconds").tags("topic", topic, "window", window).register(registry);
                Gauge.builder("goldenrecord.kafka.consumer.last.fetch.age", this, t -> (clock.getAsLong() - t.lastFetchProgressMs.get()) / 1000.0)
                        .description("Time since the consumer last received a fetch response or records")
                        .baseUnit("seconds").tags("topic", topic, "window", window).register(registry);
            }
        }

        public State state() {
            return state.get();
        }

        boolean isReceiving() {
            State current = state.get();
            return current == State.STARTING || current == State.CATCHING_UP || current == State.CAUGHT_UP;
        }

        /** The consumer was (re)created and positioned; no fetch response for longer than stallAfterMs means it is not receiving. */
        public void subscribed(int partitions, long stallAfterMs) {
            this.stallAfterMs = stallAfterMs;
            long now = clock.getAsLong();
            lastPollMs.set(now);
            lastFetchProgressMs.set(now);
            lastFetchResponses = Double.NaN;
            moveTo(State.CATCHING_UP, partitions + " partitions assigned");
        }

        public void afterPoll(int recordCount, int matchedCount, double fetchResponses, long currentLag, boolean caughtUp) {
            long now = clock.getAsLong();
            lastPollMs.set(now);
            increment(records, recordCount);
            increment(matched, matchedCount);
            // Without the client's fetch metric every poll counts as progress, so no stall is ever reported.
            boolean progressed = recordCount > 0 || Double.isNaN(fetchResponses) || Double.isNaN(lastFetchResponses)
                    || fetchResponses > lastFetchResponses;
            lastFetchResponses = fetchResponses;
            if (progressed) {
                lastFetchProgressMs.set(now);
            }
            lag.set(currentLag);
            boolean stalled = now - lastFetchProgressMs.get() > stallAfterMs;
            moveTo(stalled ? State.NOT_RECEIVING : caughtUp ? State.CAUGHT_UP : State.CATCHING_UP, null);
        }

        public void failed(Throwable error) {
            if (registry != null) {
                Counter.builder("goldenrecord.kafka.consumer.errors")
                        .description("Consumer failures that made the listener recreate its consumer")
                        .tags("topic", topic, "window", window, "exception", MicrometerFailureSignals.exceptionName(error))
                        .register(registry)
                        .increment();
            }
            increment(restarts, 1);
            moveTo(State.RESTARTING, MicrometerFailureSignals.exceptionName(error));
        }

        public void stopped() {
            moveTo(State.STOPPED, null);
        }

        private void moveTo(State next, String detail) {
            State previous = state.getAndSet(next);
            if (previous == next) {
                return;
            }
            if (next == State.NOT_RECEIVING) {
                logger.warn("[{}/{}] Kafka consumer received no fetch response for more than {} ms; statistics are not being updated",
                        topic, window, stallAfterMs);
            } else if ((previous == State.NOT_RECEIVING || previous == State.RESTARTING)
                    && (next == State.CATCHING_UP || next == State.CAUGHT_UP)) {
                logger.info("[{}/{}] Kafka consumer is receiving again ({})", topic, window, next);
            } else {
                logger.debug("[{}/{}] Kafka consumer state {} -> {}{}", topic, window, previous, next,
                        detail == null ? "" : " (" + detail + ")");
            }
        }

        private Counter counter(String name, String description) {
            return registry == null ? null
                    : Counter.builder(name).description(description).tags("topic", topic, "window", window).register(registry);
        }

        private void increment(Counter counter, double amount) {
            if (counter != null && amount > 0) {
                counter.increment(amount);
            }
        }
    }
}
```

Holds the state of each statistics consumer thread (starting, catching up, caught up, not receiving, restarting, stopped) and publishes it as gauges (receiving, caught up, lag, time since the last poll and since the last fetch response) and counters (records, matched records, errors by exception type, restarts), tagged with topic and window. A consumer that gets no fetch response for longer than its own request timeout is reported as not receiving: after catch-up a broker outage makes poll return empty batches without an exception, and the client's completed-fetch count is the only thing that stops moving. State changes are logged once (warning when receiving stops, info when it resumes). It is not a health indicator, so readiness, liveness and the aggregate health status never depend on Kafka.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:212-222.*

```java
import com.albertsons.meitem.goldenrecord.observability.KafkaConsumerStatus;
import org.apache.kafka.clients.consumer.Consumer;
import org.apache.kafka.common.Metric;

    // New members; the existing fields are unchanged.
    private static final String WINDOW_24H = "24h";
    private static final String WINDOW_7D = "7d";
    // The consumers' request timeout: a consumer with no fetch response for longer than this is not receiving.
    private static final long CONSUMER_REQUEST_TIMEOUT_MS = 30_000L;

    @Autowired(required = false)
    private KafkaConsumerStatus consumerStatus = KafkaConsumerStatus.detached();

    // Pause before a failed listener recreates its consumer (15 s as before; a field so tests can shorten it).
    private long restartBackoffMs = 15_000L;

    /** Creates the consumer of one listener thread; tests override it. */
    Consumer<String, String> newConsumer() {
        return new KafkaConsumer<>(buildConsumerProps());
    }

    // buildConsumerProps: only the request timeout line changes (same 30000 value, now from the constant).
        props.put(ConsumerConfig.REQUEST_TIMEOUT_MS_CONFIG, String.valueOf(CONSUMER_REQUEST_TIMEOUT_MS));

    private void runConsumer(String topicName) {
        KafkaConsumerStatus.Track status = consumerStatus.track(topicName, WINDOW_24H);
        while (running.get()) {
            try (Consumer<String, String> consumer = newConsumer()) {
                Metric fetchResponses = KafkaConsumerStatus.fetchResponseMetric(consumer);
                // 1. Resolve partitions
                List<TopicPartition> partitions = resolvePartitions(topicName);
                consumer.assign(partitions);

                // 2. Seek to 24h ago (historical backfill)
                long startMs = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);
                Map<TopicPartition, OffsetSpec> startSpecs = new HashMap<>();
                partitions.forEach(tp -> startSpecs.put(tp, OffsetSpec.forTimestamp(startMs)));
                Map<TopicPartition, ListOffsetsResult.ListOffsetsResultInfo> startInfos =
                        kafkaAdminClient.listOffsets(startSpecs).all().get(30, TimeUnit.SECONDS);

                // 3. Get current end offsets to know when we've caught up
                Map<TopicPartition, OffsetSpec> endSpecs = new HashMap<>();
                partitions.forEach(tp -> endSpecs.put(tp, OffsetSpec.latest()));
                Map<TopicPartition, ListOffsetsResult.ListOffsetsResultInfo> endInfos =
                        kafkaAdminClient.listOffsets(endSpecs).all().get(30, TimeUnit.SECONDS);

                Map<TopicPartition, Long> catchupEndOffsets = new HashMap<>();
                for (TopicPartition tp : partitions) {
                    long startOff = startInfos.get(tp) != null && startInfos.get(tp).offset() >= 0
                            ? startInfos.get(tp).offset() : -1L;
                    long endOff = endInfos.get(tp) != null ? endInfos.get(tp).offset() : 0L;
                    if (startOff < 0) {
                        consumer.seekToEnd(List.of(tp));
                        catchupEndOffsets.put(tp, endOff);
                    } else {
                        consumer.seek(tp, startOff);
                        catchupEndOffsets.put(tp, endOff);
                    }
                }

                logger.info("[{}] Starting 24h catch-up. Partitions: {}", topicName, partitions.size());
                topicCaughtUp.get(topicName).set(false);
                status.subscribed(partitions.size(), CONSUMER_REQUEST_TIMEOUT_MS);

                // 4. Continuous poll loop - first catches up, then tails
                while (running.get()) {
                    ConsumerRecords<String, String> records = consumer.poll(Duration.ofMillis(500));
                    topicLastPollMs.get(topicName).set(System.currentTimeMillis());
                    long cutoff = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);
                    int matched = 0;

                    for (ConsumerRecord<String, String> record : records) {
                        if (hasImageChange(topicName, record.value())) {
                            matched++;
                            // Write to 24h deque
                            topicTimestamps.get(topicName).addLast(record.timestamp());
                            // Also write to 7d deque so 7d count is never less than 24h count
                            topicTimestamps7d.get(topicName).addLast(record.timestamp());
                            Map<String, Object> item = extractItemSummary(record.value(), record.timestamp(), topicName);
                            if (item != null) {
                                topicItems7d.get(topicName).addLast(item);
                            }
                        }
                    }

                    // Prune entries older than 24h from the front of the deque
                    ConcurrentLinkedDeque<Long> deque = topicTimestamps.get(topicName);
                    while (!deque.isEmpty() && deque.peekFirst() < cutoff) {
                        deque.pollFirst();
                    }
                    pruneItems7d(topicName, System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7));

                    // Check catch-up status
                    if (!topicCaughtUp.get(topicName).get()) {
                        boolean caughtUp = true;
                        for (TopicPartition tp : partitions) {
                            long pos = consumer.position(tp);
                            long target = catchupEndOffsets.getOrDefault(tp, 0L);
                            if (pos < target) { caughtUp = false; break; }
                        }
                        if (caughtUp) {
                            long matchCount = deque.stream().filter(ts -> ts >= cutoff).count();
                            logger.info("[{}] 24h catch-up complete. Matches in last 24h: {}", topicName, matchCount);
                            topicCaughtUp.get(topicName).set(true);
                        }
                    }
                    status.afterPoll(records.count(), matched, KafkaConsumerStatus.valueOf(fetchResponses),
                            KafkaConsumerStatus.totalLag(consumer, partitions), topicCaughtUp.get(topicName).get());
                }
            } catch (Exception e) {
                if (running.get()) {
                    status.failed(e);
                    logger.warn("[{}] Consumer error, restarting in 15s: {}", topicName, e.getMessage());
                    try { Thread.sleep(restartBackoffMs); } catch (InterruptedException ie) {
                        Thread.currentThread().interrupt();
                        break;
                    }
                }
            }
        }
        status.stopped();
        logger.info("[{}] 24h consumer thread stopped.", topicName);
    }

    private void runConsumer7d(String topicName) {
        KafkaConsumerStatus.Track status = consumerStatus.track(topicName, WINDOW_7D);
        while (running.get()) {
            try (Consumer<String, String> consumer = newConsumer()) {
                Metric fetchResponses = KafkaConsumerStatus.fetchResponseMetric(consumer);
                List<TopicPartition> partitions = resolvePartitions(topicName);
                consumer.assign(partitions);

                // Seek to 7 days ago
                long startMs = System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7);
                Map<TopicPartition, OffsetSpec> startSpecs = new HashMap<>();
                partitions.forEach(tp -> startSpecs.put(tp, OffsetSpec.forTimestamp(startMs)));
                Map<TopicPartition, ListOffsetsResult.ListOffsetsResultInfo> startInfos =
                        kafkaAdminClient.listOffsets(startSpecs).all().get(30, TimeUnit.SECONDS);

                Map<TopicPartition, OffsetSpec> endSpecs = new HashMap<>();
                partitions.forEach(tp -> endSpecs.put(tp, OffsetSpec.latest()));
                Map<TopicPartition, ListOffsetsResult.ListOffsetsResultInfo> endInfos =
                        kafkaAdminClient.listOffsets(endSpecs).all().get(30, TimeUnit.SECONDS);

                Map<TopicPartition, Long> catchupEndOffsets = new HashMap<>();
                for (TopicPartition tp : partitions) {
                    long startOff = startInfos.get(tp) != null && startInfos.get(tp).offset() >= 0
                            ? startInfos.get(tp).offset() : -1L;
                    long endOff = endInfos.get(tp) != null ? endInfos.get(tp).offset() : 0L;
                    if (startOff < 0) {
                        consumer.seekToEnd(List.of(tp));
                    } else {
                        consumer.seek(tp, startOff);
                    }
                    catchupEndOffsets.put(tp, endOff);
                }

                logger.info("[{}] Starting 7-day catch-up. Partitions: {}", topicName, partitions.size());
                topicCaughtUp7d.get(topicName).set(false);
                status.subscribed(partitions.size(), CONSUMER_REQUEST_TIMEOUT_MS);

                while (running.get()) {
                    ConsumerRecords<String, String> records = consumer.poll(Duration.ofMillis(500));
                    long cutoff7d = System.currentTimeMillis() - TimeUnit.DAYS.toMillis(7);
                    int matched = 0;

                    for (ConsumerRecord<String, String> record : records) {
                        // Only store messages older than 24h - the 24h consumer already covers
                        // the recent window and feeds topicTimestamps7d directly, avoiding doubles
                        long oneDayAgo = System.currentTimeMillis() - TimeUnit.HOURS.toMillis(24);
                        if (record.timestamp() < oneDayAgo
                                && hasImageChange(topicName, record.value())) {
                            matched++;
                            topicTimestamps7d.get(topicName).addLast(record.timestamp());
                            Map<String, Object> item = extractItemSummary(record.value(), record.timestamp(), topicName);
                            if (item != null) {
                                topicItems7d.get(topicName).addLast(item);
                            }
                        }
                    }

                    // Prune entries older than 7 days
                    ConcurrentLinkedDeque<Long> deque7d = topicTimestamps7d.get(topicName);
                    while (!deque7d.isEmpty() && deque7d.peekFirst() < cutoff7d) {
                        deque7d.pollFirst();
                    }
                    pruneItems7d(topicName, cutoff7d);

                    // Check 7d catch-up status
                    if (!topicCaughtUp7d.get(topicName).get()) {
                        boolean caughtUp = true;
                        for (TopicPartition tp : partitions) {
                            long pos = consumer.position(tp);
                            long target = catchupEndOffsets.getOrDefault(tp, 0L);
                            if (pos < target) { caughtUp = false; break; }
                        }
                        if (caughtUp) {
                            long matchCount = deque7d.stream().filter(ts -> ts >= cutoff7d).count();
                            logger.info("[{}] 7-day catch-up complete. Matches in last 7d: {}", topicName, matchCount);
                            topicCaughtUp7d.get(topicName).set(true);
                        }
                    }
                    status.afterPoll(records.count(), matched, KafkaConsumerStatus.valueOf(fetchResponses),
                            KafkaConsumerStatus.totalLag(consumer, partitions), topicCaughtUp7d.get(topicName).get());
                }
            } catch (Exception e) {
                if (running.get()) {
                    status.failed(e);
                    logger.warn("[{}] 7d consumer error, restarting in 15s: {}", topicName, e.getMessage());
                    try { Thread.sleep(restartBackoffMs); } catch (InterruptedException ie) {
                        Thread.currentThread().interrupt();
                        break;
                    }
                }
            }
        }
        status.stopped();
        logger.info("[{}] 7-day consumer thread stopped.", topicName);
    }
```

Both listener loops report to the consumer status: subscription after positioning, each poll with its record and match counts, the client's completed-fetch count and the lag from its cached end offsets, every failure with its exception type, and the end of the thread. The existing failure log lines keep today's text exactly. Consumer creation moves into a small overridable method and the 15 second restart pause into a field with the same value, so the loops can be tested with in-memory consumers. Counting, pruning, catch-up detection and the API responses are unchanged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java`:328-358.*

```java
    // getImageChangeCountByTopicLast24Hours: the marked lines are new or changed; the rest of the method is unchanged.
        boolean allCaughtUp = true;
        boolean allReceiving = true;                                                   // new
        for (String topic : topics) {
            if (!consumerStatus.isReceiving(topic, WINDOW_24H)) allReceiving = false;  // new, first statement of the loop
            // the existing loop body follows unchanged
        }
        response.put("cacheFresh", allCaughtUp && allReceiving);                       // was: allCaughtUp
        response.put("refreshInProgress", !allCaughtUp);                               // unchanged

    // getImageChangeCountByTopicLast7Days and getImageChangeItemsLast7Days: the same three lines with WINDOW_7D.
        boolean allReceiving = true;
        for (String topic : topics) {
            if (!consumerStatus.isReceiving(topic, WINDOW_7D)) allReceiving = false;
            // the existing loop body follows unchanged
        }
        response.put("cacheFresh", allCaughtUp && allReceiving);
```

The count and item responses report cacheFresh only while every consumer of the requested topics is receiving. Today the flag stays true through a broker outage after catch-up and through the restart pause after an error. refreshInProgress keeps its meaning (catch-up not finished), counts and every other field are unchanged. Merge note: these lines sit in the same methods as the window-read lines of the replay-window fix; keep both.

**Notes:** The stall rule reads the client's fetch-total metric; with a client version that lacks it, no stall is ever reported. The application has no Prometheus meter registry, so the new meters reach only the metrics endpoint until one is added. Undo by reverting the consumer-loop edits; the status component then publishes nothing.

**MSFT Reference:** [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy)

---

#### P2-005: Telemetry has no region identity, MongoDB command metrics or propagated correlation

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** Logs and metrics carry no region or correlation identity, no correlation header reaches partners, and neither MongoDB client records command or pool metrics.

**What does this solve:** Operators can tell which region and request produced a log line, compare metrics per region, and attribute MongoDB latency and errors to commands, collections, and servers during failover.

**Resiliency Impact:** During a regional failure or failover, operators cannot tell which region or pod served a failing request, follow an operation across services, or attribute MongoDB latency to a region, so recovery cannot be verified.

**Recommended Fix:** Add a `CorrelationIdFilter` that puts a generated or well-formed inbound id into the MDC, print the id and region only when present, tag meters by region when configured, register Spring Boot's MongoDB command and pool metrics listeners, and forward the id once partners agree.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java`:42-61

```java
    public PublishGoldenRecordResponse publish(PublishGoldenRecordRequest request) {
        URI uri = buildUri(request);
        logger.info("Calling publishGoldenRecord: {}", uri);

        try {
            PublishGoldenRecordResponse response = restClient.post()
                    .uri(uri)
                    .retrieve()
                    .body(PublishGoldenRecordResponse.class);

            logger.info("publishGoldenRecord response: message='{}', executionTime={}ms",
                    response != null ? response.getMessage() : null,
                    response != null ? response.getExecutionTime() : null);

            return response;
        } catch (Exception e) {
            logger.error("Failed to call publishGoldenRecord at {}: {}", uri, e.getMessage(), e);
            throw e;
        }
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java`:24-43

```java
    public LegacyEgEnrichedAttributesService(GoldenRecordPublishConfig publishConfig,
                                             LegacyEgOAuthTokenService tokenService) {
        this.publishConfig = publishConfig;
        this.tokenService = tokenService;
        this.restClient = RestClient.builder().build();
    }

    public ResponseEntity<String> loadFromLegacyEg(LegacyEgEnrichedAttributesRequest request) {
        String endpoint = publishConfig.getLegacyEgEndpoint();
        String bearerToken = tokenService.resolveBearerToken();
        logger.info("Calling Legacy EG enriched attributes endpoint: {}", endpoint);

        return restClient.post()
                .uri(endpoint)
                .contentType(MediaType.APPLICATION_JSON)
                .headers(headers -> headers.setBearerAuth(bearerToken))
                .body(request)
                .retrieve()
                .toEntity(String.class);
    }
```

**File:** `src/main/resources/application.yml`:8-9

```yaml
  application:
    name: meitem-golden-rec-stats
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:72-91

```java
    @Primary
    @Bean
    public MongoDatabaseFactory meitemGoldenrecordFactory(final MeitemGoldenRecordPropertiesConfig mongo) throws Exception {
        LOGGER.info("Creating Golden Record MongoDatabaseFactory...");
        
        // Validate configuration
        if (mongo == null || mongo.getHost() == null || mongo.getHost().isEmpty()) {
            throw new IllegalArgumentException("meitemgoldenrecord MongoDB host is not configured");
        }
        
        String connectionString = buildMongoConnectionString(
                mongo.getUrlPrefix(),
                mongo.getHost(),
                mongo.getUsername(),
                mongo.getPassword());

        return new SimpleMongoClientDatabaseFactory(
                MongoClients.create(new ConnectionString(connectionString)),
                mongo.getDatabase());
    }
```

**File:** `build.gradle`:44-84

```groovy
dependencies {
    implementation 'org.springframework.boot:spring-boot-starter-mail'
    implementation 'org.springframework.boot:spring-boot-starter-jdbc'
    implementation 'com.ibm.db2:jcc:11.5.9.0'
    implementation 'org.apache.kafka:kafka-clients:3.7.0'
    implementation 'org.apache.poi:poi-ooxml:5.4.1'
    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-spring', version: '5.12.0'
    implementation group: 'net.javacrumbs.shedlock', name: 'shedlock-provider-mongo', version: '5.12.0'
    implementation 'org.apache.commons:commons-lang3:3.14.0'
    implementation 'org.springframework.boot:spring-boot-starter-web'
    implementation 'org.springframework.boot:spring-boot-starter-actuator'
    implementation 'io.springfox:springfox-swagger2:2.9.2'
    implementation 'io.springfox:springfox-swagger-ui:3.0.0'
    implementation 'io.springfox:springfox-swagger-common:2.9.2'
    implementation 'org.projectlombok:lombok:1.18.24'
    annotationProcessor 'org.projectlombok:lombok:1.18.24'
    implementation 'org.apache.commons:commons-lang3:3.12.0'
    implementation 'org.mongodb:mongodb-driver-reactivestreams'
    implementation 'commons-io:commons-io:2.18.0'
    implementation 'org.springframework.security:spring-security-crypto:6.4.4'
    implementation 'org.springframework.boot:spring-boot-starter-security'
    implementation 'org.springframework.boot:spring-boot-starter-freemarker'
    implementation 'io.jsonwebtoken:jjwt-api:0.12.5'
    runtimeOnly 'io.jsonwebtoken:jjwt-impl:0.12.5'
    runtimeOnly 'io.jsonwebtoken:jjwt-jackson:0.12.5'
    implementation 'jakarta.persistence:jakarta.persistence-api'
    implementation 'org.springframework.boot:spring-boot-starter-data-mongodb'
    implementation 'org.springframework.session:spring-session-data-mongodb'
    implementation 'org.springframework.boot:spring-boot-starter-validation'
    implementation 'com.microsoft.graph:microsoft-graph:5.+'
    implementation 'com.azure:azure-identity:1.+'
    implementation 'org.springdoc:springdoc-openapi-starter-webmvc-ui:2.8.14'
    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:4.21.0'
    testImplementation 'org.springframework.boot:spring-boot-starter-test'
    testImplementation 'org.junit.jupiter:junit-jupiter-api'
    testImplementation 'org.junit.jupiter:junit-jupiter-engine'
    testImplementation 'org.springframework.security:spring-security-test'
    testImplementation 'org.mockito:mockito-inline:2.13.0'
    testImplementation 'org.mockito:mockito-inline:3.12.4'
    testImplementation 'junit:junit:4.12'
}
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/telemetry/RequestCorrelation.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.telemetry;

import org.slf4j.MDC;

import java.util.Optional;
import java.util.UUID;
import java.util.regex.Pattern;

/** Correlation id of the request being processed on the current thread, kept in the logging MDC. */
public final class RequestCorrelation {

    public static final String MDC_KEY = "correlationId";

    // Restricting caller-supplied values keeps them safe to write into log lines.
    private static final Pattern WELL_FORMED = Pattern.compile("[A-Za-z0-9._:-]{1,128}");

    private RequestCorrelation() {
    }

    public static Optional<String> current() {
        String value = MDC.get(MDC_KEY);
        return value == null || value.isBlank() ? Optional.empty() : Optional.of(value);
    }

    public static String currentOrNew() {
        return current().orElseGet(RequestCorrelation::newId);
    }

    public static String newId() {
        return UUID.randomUUID().toString();
    }

    public static boolean isWellFormed(String value) {
        return value != null && WELL_FORMED.matcher(value).matches();
    }
}
```

Holds the correlation id of the current request in the logging MDC and generates one when none exists. Caller-supplied values are accepted only if they match a short, log-safe character set.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/telemetry/CorrelationIdFilter.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.telemetry;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.slf4j.MDC;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.Ordered;
import org.springframework.core.annotation.Order;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;

/**
 * Puts a correlation id into the logging MDC for the duration of each request and removes it afterwards.
 * A caller-supplied id is reused only when an inbound header name is configured and the value is well formed.
 */
@Component
@Order(Ordered.HIGHEST_PRECEDENCE + 1)
public class CorrelationIdFilter extends OncePerRequestFilter {

    private final String inboundHeader;

    public CorrelationIdFilter(@Value("${goldenrecord.observability.correlation.inbound-header:}") String inboundHeader) {
        this.inboundHeader = inboundHeader == null ? "" : inboundHeader.trim();
    }

    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain filterChain)
            throws ServletException, IOException {
        String previous = MDC.get(RequestCorrelation.MDC_KEY);
        MDC.put(RequestCorrelation.MDC_KEY, resolve(request));
        try {
            filterChain.doFilter(request, response);
        } finally {
            if (previous == null) {
                MDC.remove(RequestCorrelation.MDC_KEY);
            } else {
                MDC.put(RequestCorrelation.MDC_KEY, previous);
            }
        }
    }

    private String resolve(HttpServletRequest request) {
        if (!inboundHeader.isEmpty()) {
            String supplied = request.getHeader(inboundHeader);
            if (RequestCorrelation.isWellFormed(supplied)) {
                return supplied;
            }
        }
        return RequestCorrelation.newId();
    }
}
```

Runs before the security filter chain and gives every request a correlation id in the MDC, restoring the previous value afterwards so pooled threads never carry an id into the next request. A caller id is reused only when a header name is configured and the value is well formed. No response header is added and nothing is sent downstream, so callers and partners see no change. Work handed to other threads does not inherit the id.

*Target `src/main/resources/application.yml`:8-9.*

```yaml
# Merge goldenrecord.region and goldenrecord.observability into the existing goldenrecord: mapping, and logging.pattern into an existing logging:
# mapping if one exists; do not add second top-level keys.
logging:
  pattern:
    # Adds " region=<id>" after the level when goldenrecord.region.id is set; the line is unchanged when it is blank.
    level: "%replace(%5p region=${goldenrecord.region.id:}){' region=$', ''}"
    # Adds "correlation=<id> " on request threads; prints nothing on threads without a correlation id.
    correlation: "%replace(correlation=%X{correlationId} ){'^correlation= $', ''}"

goldenrecord:
  region:
    # Region this deployment serves, shown in log lines and as the metric region tag; blank = no region shown.
    id: ${GOLDENRECORD_REGION_ID:}
  observability:
    correlation:
      # Optional inbound header whose well-formed value is reused as the correlation id; blank = always generate one.
      inbound-header: ${GOLDENRECORD_CORRELATION_INBOUND_HEADER:}
```

Adds region and correlation to the default console log line without replacing Spring Boot's pattern. The level column gains ` region=<id>` only when goldenrecord.region.id is set, and the correlation slot prints `correlation=<id>` only on threads that carry an id, so background threads and deployments without a region print exactly what they print today. The region and the inbound correlation header name are deployment values and are blank by default.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/telemetry/RegionMetricsConfiguration.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.telemetry;

import io.micrometer.core.instrument.MeterRegistry;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.actuate.autoconfigure.metrics.MeterRegistryCustomizer;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

/** Tags every meter with the deployment's region when one is configured; adds nothing when the region is unset. */
@Configuration
public class RegionMetricsConfiguration {

    static final String REGION_TAG = "region";

    @Bean
    public MeterRegistryCustomizer<MeterRegistry> regionCommonTag(@Value("${goldenrecord.region.id:}") String regionId) {
        String region = regionId == null ? "" : regionId.trim();
        return registry -> {
            if (!region.isEmpty()) {
                registry.config().commonTags(REGION_TAG, region);
            }
        };
    }
}
```

Adds a 'region' common tag to every meter when the deployment's region is configured. When the region is unset no tag is added, so metric names and tags stay exactly as today; a blank tag value is never registered.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoClientMetrics.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.config;

import com.mongodb.MongoClientSettings;
import io.micrometer.core.instrument.binder.mongodb.MongoMetricsCommandListener;
import io.micrometer.core.instrument.binder.mongodb.MongoMetricsConnectionPoolListener;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.stereotype.Component;

/**
 * Adds Spring Boot's MongoDB command and connection-pool metrics listeners to client settings built by this application.
 * Boot only applies them to clients it creates itself, and both MongoDB clients here are created by MongoDbConfiguration.
 */
@Component
public class MongoClientMetrics {

    private final ObjectProvider<MongoMetricsCommandListener> commandListener;
    private final ObjectProvider<MongoMetricsConnectionPoolListener> connectionPoolListener;

    public MongoClientMetrics(ObjectProvider<MongoMetricsCommandListener> commandListener,
                              ObjectProvider<MongoMetricsConnectionPoolListener> connectionPoolListener) {
        this.commandListener = commandListener;
        this.connectionPoolListener = connectionPoolListener;
    }

    public MongoClientSettings.Builder apply(MongoClientSettings.Builder settings) {
        commandListener.ifAvailable(settings::addCommandListener);
        connectionPoolListener.ifAvailable(listener ->
                settings.applyToConnectionPoolSettings(pool -> pool.addConnectionPoolListener(listener)));
        return settings;
    }
}
```

Spring Boot already creates the MongoDB command and connection-pool metrics listeners, but only adds them to MongoDB clients it builds itself. This component adds the same listener beans to client settings built by the application, and adds nothing when command or pool metrics are switched off.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java`:72-91.*

```java
// MongoDbConfiguration: new field, and the composed end of meitemGoldenrecordFactory(...) and meitemDevFactory(...).
// Only the mongoClientMetrics field and the two "if (mongoClientMetrics != null)" blocks are new; the host validation and
// connection-string statements above the shown lines stay as they are.
import org.springframework.beans.factory.annotation.Autowired;

    @Autowired(required = false)
    private MongoClientMetrics mongoClientMetrics;

    // meitemGoldenrecordFactory(...), after the connection string is built:
        MongoClientSettings.Builder settings = MongoClientSettings.builder(
                clientSettings(connectionString, mongoClientProperties.getGoldenRecord()));
        mongoConsistency.applyTo(settings);
        // New: Spring Boot's MongoDB command and connection-pool metrics listeners.
        if (mongoClientMetrics != null) {
            mongoClientMetrics.apply(settings);
        }
        return new SimpleMongoClientDatabaseFactory(MongoClients.create(settings.build()), mongo.getDatabase());

    // meitemDevFactory(...), after the connection string is built:
        MongoClientSettings.Builder settings = MongoClientSettings.builder(
                clientSettings(connectionString, mongoClientProperties.getSource()));
        // The source client's consistency line is added only by its separately approved change; keep it here once applied.
        // New: Spring Boot's MongoDB command and connection-pool metrics listeners.
        if (mongoClientMetrics != null) {
            mongoClientMetrics.apply(settings);
        }
        return new SimpleMongoClientDatabaseFactory(MongoClients.create(settings.build()), mongo.getDatabase());
```

Both hand-built MongoDB clients get the command and pool metrics listeners. The snippet shows the composed end of both factory methods as they read after the client-settings and consistency changes: the golden record client keeps its consistency line and gains the metrics block; the source client gains only the metrics block (its consistency line comes from a separately approved change and is kept once applied). Only the field and the two metrics blocks are new. The field is optional, so building MongoDbConfiguration directly in a test keeps working without metrics.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/telemetry/CorrelationHeaderInterceptor.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.telemetry;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpRequest;
import org.springframework.http.client.ClientHttpRequestExecution;
import org.springframework.http.client.ClientHttpRequestInterceptor;
import org.springframework.http.client.ClientHttpResponse;
import org.springframework.stereotype.Component;

import java.io.IOException;

/** Sends the current request's correlation id to downstream services under a configured header name; sends nothing when unset. */
@Component
public class CorrelationHeaderInterceptor implements ClientHttpRequestInterceptor {

    private final String headerName;

    public CorrelationHeaderInterceptor(@Value("${goldenrecord.observability.outbound-correlation-header:}") String headerName) {
        this.headerName = headerName == null ? "" : headerName.trim();
    }

    @Override
    public ClientHttpResponse intercept(HttpRequest request, byte[] body, ClientHttpRequestExecution execution) throws IOException {
        if (!headerName.isEmpty()) {
            RequestCorrelation.current().ifPresent(id -> request.getHeaders().set(headerName, id));
        }
        return execution.execute(request, body);
    }
}
```

Sends the current request's correlation id to downstream services under a configured header name, and nothing when the name is blank. Because it adds a header to partner calls, it ships only after the partner owners agree on the header.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/OutboundRestClients.java` (new file).*

```java
// OutboundRestClients: the correlation header interceptor is added to every outbound builder. Only these lines are new;
// the rest of the class stays as it is.
package com.albertsons.meitem.goldenrecord.config;

import com.albertsons.meitem.goldenrecord.telemetry.CorrelationHeaderInterceptor;
import org.springframework.beans.factory.annotation.Autowired;

    @Autowired(required = false)
    private CorrelationHeaderInterceptor correlationHeaderInterceptor;

    // First lines of builder(...):
        RestClient.Builder builder = RestClient.builder();
        if (correlationHeaderInterceptor != null) {
            builder.requestInterceptor(correlationHeaderInterceptor);
        }
```

Adds the correlation header interceptor to every outbound RestClient builder. Adding an interceptor makes RestClient buffer the request body, which is small for these calls. The rest of builder(...) stays as it is.

*Target `src/main/resources/application.yml`:8-9.*

```yaml
# Merge into the goldenrecord.observability mapping; do not add a second top-level goldenrecord: key.
goldenrecord:
  observability:
    correlation:
      inbound-header: ${GOLDENRECORD_CORRELATION_INBOUND_HEADER:}
    # Header name under which the correlation id is sent to the GoldenRecord service and the token endpoint; blank = not sent.
    outbound-correlation-header: ${GOLDENRECORD_OUTBOUND_CORRELATION_HEADER:}
```

Deployment value for the outbound correlation header name; blank means no header is sent.

**Notes:** Log parsers that split on fixed columns may need the optional region and correlation tokens. Command metrics add one timer per command, collection, and server, so the meter count grows with the collections used. Undo by removing the logging pattern keys and disabling the MongoDB command and pool metrics settings.

**MSFT Reference:** [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy)

### Testing / Failure Verification

#### P2-006: No automated test exists, so timeout, health transition, shutdown, replay, Atlas election and regional behavior is unverified

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** The repository has no Java test class, coverage excludes the application package, and code analysis excludes all Java.

**What does this solve:** Readiness transitions, termination, consumer recovery and replay, MongoDB elections, and independent regional clusters become executable checks that prove the other fixes and catch regressions.

**Resiliency Impact:** Readiness, shutdown, timeouts, consumer restart and replay, Atlas elections, and regional cluster behavior cannot be verified before or after a change, so recovery regressions reach production undetected.

**Recommended Fix:** Keep only the starter's test libraries plus explicit JUnit Jupiter and Spring Security test declarations, restore coverage of the application, and add a required-settings harness, a context-level probe and shutdown suite, container suites for MongoDB elections and regional Kafka clusters, and an operator-run zone failover suite.

**File:** `build.gradle`:76-83

```groovy
    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:4.21.0'
    testImplementation 'org.springframework.boot:spring-boot-starter-test'
    testImplementation 'org.junit.jupiter:junit-jupiter-api'
    testImplementation 'org.junit.jupiter:junit-jupiter-engine'
    testImplementation 'org.springframework.security:spring-security-test'
    testImplementation 'org.mockito:mockito-inline:2.13.0'
    testImplementation 'org.mockito:mockito-inline:3.12.4'
    testImplementation 'junit:junit:4.12'
```

**File:** `build.gradle`:86-102

```groovy
jacocoTestReport {
    dependsOn test
    reports {
        xml.required.set(true)
        csv.required.set(false)
        html.required.set(true)
        html.outputLocation.set(layout.buildDirectory.dir("reports/jacoco/html"))
    }
    afterEvaluate {
        classDirectories.setFrom(classDirectories.files.collect {
            fileTree(dir: it,
                    exclude: ['com/albertsons/meitem/goldenrecord/**',
                              'com/albertsons/meitem/goldenrecord/**'])
        })
    }
    executionData.setFrom(files(layout.buildDirectory.file('jacoco/test.exec')))
}
```

**File:** `build.gradle`:108-120

```groovy
sonarqube {
    properties {
        // Exclude all Java files from SonarQube analysis
        property "sonar.exclusions", "**/*.java"
        property "sonar.test.exclusions", "**/*.java"

        // Jacoco related properties
        property "sonar.jacoco.reportPaths", "${project.buildDir}/jacoco/test.exec"
        property "sonar.coverage.jacoco.xmlReportPaths", "${buildDir}/reports/jacoco/test/jacocoTestReport.xml"
        property "sonar.coverage.exclusions", "**com/albertsons/meitem/**," +
                "**/com/albertsons/meitem/goldenrecord/**"
    }
}
```

**File:** `build.gradle`:122-124

```groovy
tasks.named('test') {
    useJUnitPlatform()
}
```

**Fix:**

*Target `build.gradle`:86-102.*

```groovy
jacocoTestReport {
    dependsOn test
    reports {
        xml.required.set(true)
        csv.required.set(false)
        html.required.set(true)
        html.outputLocation.set(layout.buildDirectory.dir("reports/jacoco/html"))
    }
    executionData.setFrom(files(layout.buildDirectory.file('jacoco/test.exec')))
}
```

Removes the afterEvaluate block whose exclude pattern removes every class under the goldenrecord package from the coverage report, so the report covers the application again. The report formats, the HTML location and the execution data path stay as they are. Runtime behavior does not change.

*Target `build.gradle`:108-120.*

```groovy
sonarqube {
    properties {
        // Jacoco related properties
        property "sonar.jacoco.reportPaths", "${project.buildDir}/jacoco/test.exec"
        property "sonar.coverage.jacoco.xmlReportPaths", "${buildDir}/reports/jacoco/test/jacocoTestReport.xml"
    }
}
```

Removes the three exclusion properties that take every Java file out of code analysis, test analysis and coverage, so the analysis server sees the application and its tests. The two JaCoCo report paths stay as they are. The analysis and its quality gate run in the delivery pipeline, so the first analysis of all Java code can change whether that gate passes; the pipeline and code-quality owners decide when this ships.

*Target `build.gradle`:76-83.*

```groovy
dependencies {
    // Test dependencies after the cleanup. The production dependency lines above them stay as they are.
    testImplementation 'org.springframework.boot:spring-boot-starter-test'
    testImplementation 'org.junit.jupiter:junit-jupiter-api'
    testImplementation 'org.junit.jupiter:junit-jupiter-engine'
    testImplementation 'org.springframework.security:spring-security-test'
}

configurations.all {
    resolutionStrategy {
        force 'org.apache.commons:commons-compress:1.27.1'
        force 'commons-io:commons-io:2.18.0'
    }
}
```

Removes four test declarations nothing uses and that conflict with the test stack the starter brings. JUnit 4 tests never run on the JUnit Platform without the vintage engine, and there are no JUnit 4 tests. The two mockito-inline versions sit beside the Mockito 5 core that spring-boot-starter-test brings, and Mockito 5 already uses the inline mock maker by default. The embedded MongoDB library is unused and is not an approved test library, so its declaration and its force line go too. The commons-compress and commons-io force lines and every production dependency stay as they are.

*Target `build.gradle`:122-124.*

```groovy
// Full-application suites get their own source set (src/containerTest/java). Its classpath has the main output but not
// the src/test output: the application's component scan covers all of com.albertsons.meitem without a test exclusion
// filter, so test configurations and stub controllers under src/test would otherwise load into the application.
sourceSets {
    containerTest {
        compileClasspath += sourceSets.main.output
        runtimeClasspath += sourceSets.main.output
    }
}

configurations {
    containerTestImplementation.extendsFrom implementation
    containerTestRuntimeOnly.extendsFrom runtimeOnly
}

dependencies {
    // Versions come from the Spring Boot dependency management, which imports the Testcontainers BOM.
    containerTestImplementation 'org.springframework.boot:spring-boot-starter-test'
    containerTestImplementation 'org.testcontainers:junit-jupiter'
    containerTestImplementation 'org.testcontainers:kafka'
}

tasks.register('containerTest', Test) {
    description = 'Runs the full-application MongoDB election, regional Kafka cluster and replay suites against containers.'
    group = 'verification'
    testClassesDirs = sourceSets.containerTest.output.classesDirs
    classpath = sourceSets.containerTest.runtimeClasspath
    useJUnitPlatform()
    shouldRunAfter tasks.named('test')
    outputs.upToDateWhen { false }
    systemProperty 'goldenrecord.test.mongo-image', findProperty('goldenrecordTestMongoImage') ?: ''
    systemProperty 'goldenrecord.test.kafka-image', findProperty('goldenrecordTestKafkaImage') ?: ''

    // Without Docker or an image name the suites are skipped. A release run passes -PrequireContainerTests=true,
    // and then a skipped or empty run fails instead of passing silently.
    def requireContainerTests = (findProperty('requireContainerTests') ?: 'false').toString().toBoolean()
    def executed = 0L
    def skipped = 0L
    afterSuite { descriptor, result ->
        if (descriptor.parent == null) {
            executed += result.testCount - result.skippedTestCount
            skipped += result.skippedTestCount
        }
    }
    doLast {
        if (requireContainerTests && (executed == 0 || skipped > 0)) {
            throw new GradleException("containerTest executed ${executed} tests and skipped ${skipped}; every container suite must run (Docker and both image properties are required)")
        }
    }
}

// The harness self-test in this source set needs no Docker, so every build runs it; container suites skip without Docker or images.
tasks.named('check') {
    dependsOn tasks.named('containerTest')
}
```

Adds a containerTest source set (src/containerTest/java) after the existing test task block, which stays as it is. Its classpath has the application's main output and dependencies but not the src/test output: the application's component scan covers every class under com.albertsons.meitem without a test exclusion filter, so test configurations and stub controllers written for other tests would otherwise load into a full-application test. The source set gets spring-boot-starter-test and the Testcontainers JUnit and Kafka modules without versions, because the Spring Boot dependency management supplies them; the MongoDB fixture uses the core generic container. The containerTest task passes the two image names from Gradle properties and check depends on it, so every build runs the harness self-test, which needs no Docker. Without Docker or an image name the container suites are reported as skipped. With -PrequireContainerTests=true the task fails when any test was skipped or nothing ran, so a release run cannot pass without executing the suites.

**Notes:** Container suites skip without Docker, so a green default build says nothing about election, regional, and replay cases unless the container run is required. The zone failover suite runs only against an approved zone-sharded test cluster, which does not exist yet, and is skipped without one. Re-enabling code analysis of all Java can change whether the pipeline quality gate passes.

**MSFT Reference:** [Failure mode analysis (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/failure-mode-analysis)

[Back to Top](#table-of-contents)

# 3. Non-Resiliency-Focused Recommendations

## P2 — Improvement / Best Practice (Non-Resiliency) (6)

### Data Integrity / Concurrency Control

#### P2-007: Concurrent updates have no optimistic concurrency: whole-document replaces, read-then-write upgrades and read-checked uniqueness

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Whole-document replaces, read-then-write upgrades and updates, and read-checked username and email uniqueness run without optimistic concurrency.

**What does this solve:** Concurrent writers can no longer silently overwrite a golden record or a profile's other fields, and a sign-up race can no longer create two accounts with the same username or email.

**Impact:** Two concurrent writers in one pod, across pods, or across regions can silently overwrite each other's changes or create duplicate user accounts, and the lost update is never detected.

**Recommended Fix:** Replace the full-record PUT with a find-and-replace conditioned on the stored document being unchanged (409 otherwise), make the password upgrade a conditional single-field update, select and update the newest UPC record in one call, and back sign-up checks with unique indexes.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:778-795

```java
    @PutMapping("/{id}")
    @Operation(summary = "Update complete record", description = "Replace the entire record (excluding ID)")
    @ApiResponses(value = {
        @ApiResponse(responseCode = "200", description = "Record updated successfully"),
        @ApiResponse(responseCode = "404", description = "Record not found")
    })
    public ResponseEntity<?> updateRecord(@Parameter(description = "MongoDB ObjectId") @PathVariable String id, 
                                         @io.swagger.v3.oas.annotations.parameters.RequestBody(description = "Updated record data") @RequestBody GoldenItemRecord record) {
        logger.info("PUT /api/v1/golden-records/{} - Updating record", id);
        Optional<GoldenItemRecord> existingRecord = service.findById(id);
        if (existingRecord.isPresent()) {
            record.setId(id);
            GoldenItemRecord updatedRecord = service.saveRecord(record);
            return ResponseEntity.ok(updatedRecord);
        }
        return ResponseEntity.status(HttpStatus.NOT_FOUND)
                .body(java.util.Collections.singletonMap("error", "Record not found with ID: " + id));
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java`:27-62

```java
    public Optional<UserProfile> authenticate(String username, String password) {
        if (username == null || username.trim().isEmpty() || password == null || password.trim().isEmpty()) {
            return Optional.empty();
        }
        
        try {
            // Query userprofiles collection for the user
            Query query = new Query(Criteria.where("username").is(username.trim()));
            UserProfile user = mongoTemplate.findOne(query, UserProfile.class, "userprofiles");
            
            // Validate: user exists, password matches, and user is active
            if (user != null && 
                user.getPassword() != null && passwordMatches(password, user.getPassword()) && 
                user.isActive()) {
                // Upgrade legacy plain-text password to BCrypt hash after successful login
                if (password.equals(user.getPassword())) {
                    user.setPassword(passwordEncoder.encode(password));
                    mongoTemplate.save(user, "userprofiles");
                }
                log.info("User authenticated: {}", username);
                return Optional.of(user);
            }
            
            if (user == null) {
                log.warn("User not found: {}", username);
            } else if (user.getPassword() == null || !passwordMatches(password, user.getPassword())) {
                log.warn("Invalid password for user: {}", username);
            } else if (!user.isActive()) {
                log.warn("User account inactive: {}", username);
            }
        } catch (Exception e) {
            log.error("Authentication error", e);
        }
        
        return Optional.empty();
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:190-221

```java
    public Optional<GoldenItemRecord> updateRecordAttributeByUpc(String upc, String attributeName, Object attributeValue) {
        logger.info("Updating/Adding attribute '{}' in record with UPC: {}", attributeName, upc);

        Optional<GoldenItemRecord> existingRecord = findByUpc(upc);
        if (existingRecord.isEmpty()) {
            logger.warn("Record not found with UPC: {}", upc);
            return Optional.empty();
        }

        boolean attributeExists = pathExists(existingRecord.get().getData(), attributeName);
        if (attributeExists) {
            logger.info("Attribute path '{}' exists, will update", attributeName);
        } else {
            logger.info("Attribute path '{}' does not exist, will create new attribute", attributeName);
        }

        // Convert array notation [0] to MongoDB dot notation
        String mongoPath = convertToMongoPath(attributeName);
        logger.info("Converting path '{}' to MongoDB format: '{}'", attributeName, mongoPath);

        // Target the exact latest record by its _id to avoid updating a stale duplicate
        Query query = buildIdQuery(existingRecord.get().getId());
        Update update = new Update().set(mongoPath, attributeValue);
        UpdateResult result = mongoTemplate.updateFirst(query, update, GoldenItemRecord.class);

        if (result.getMatchedCount() > 0) {
            Optional<GoldenItemRecord> refreshed = findByUpc(upc);
            return refreshed.isPresent() ? refreshed : existingRecord;
        }
        logger.warn("Failed to update/add attribute '{}' for UPC: {}", attributeName, upc);
        return Optional.empty();
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java`:75-122

```java
    public SignupResult registerUser(String username, String email, String password, String role) {
        if (isBlank(username) || isBlank(email) || isBlank(password) || isBlank(role)) {
            return SignupResult.error("Username, email, password and role are required");
        }

        String normalizedUsername = username.trim();
        String normalizedEmail = email.trim().toLowerCase();
        String normalizedRole = role.trim().toLowerCase();

        if (!"admin".equals(normalizedRole) && !"user".equals(normalizedRole) && !"maintainer".equals(normalizedRole)) {
            return SignupResult.error("Role must be either 'admin', 'maintainer', or 'user'");
        }

        if (!isValidEmail(normalizedEmail)) {
            return SignupResult.error("Please enter a valid email address");
        }

        try {
            Query usernameQuery = new Query(Criteria.where("username").is(normalizedUsername));
            if (mongoTemplate.exists(usernameQuery, "userprofiles")) {
                return SignupResult.error("Username already exists");
            }

            Query emailQuery = new Query(Criteria.where("email").is(normalizedEmail));
            if (mongoTemplate.exists(emailQuery, "userprofiles")) {
                return SignupResult.error("Email already exists");
            }

            UserProfile userProfile = new UserProfile();
            userProfile.setUsername(normalizedUsername);
            userProfile.setEmail(normalizedEmail);
            String trimmedPassword = password.trim();
            String encodedPassword = isAlreadyBCryptHashed(trimmedPassword)
                    ? trimmedPassword
                    : passwordEncoder.encode(trimmedPassword);
            userProfile.setPassword(encodedPassword);
            userProfile.setRole(normalizedRole);
            userProfile.setFullName(normalizedUsername);
            userProfile.setActive(true);

            mongoTemplate.save(userProfile, "userprofiles");
            log.info("User registered: {} with role: {}", normalizedUsername, normalizedRole);
            return SignupResult.success();
        } catch (Exception e) {
            log.error("User registration error for username: {}", normalizedUsername, e);
            return SignupResult.error("Unable to create account. Please try again.");
        }
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:190-221.*

```java
// GoldenItemRecordService.java: new method used by the full-record replace endpoint.
import com.mongodb.client.model.Filters;
import org.bson.conversions.Bson;

    // Replaces the stored record only if it is still exactly the document that was read; empty when another writer changed it.
    public Optional<GoldenItemRecord> replaceIfUnchanged(GoldenItemRecord replacement, GoldenItemRecord expected) {
        Document expectedDocument = expected.getRawDocument();
        if (expectedDocument == null) {
            return Optional.empty();
        }
        Document replacementDocument = new Document();
        mongoTemplate.getConverter().write(replacement, replacementDocument);
        List<Bson> conditions = new ArrayList<>();
        conditions.add(Filters.eq("_id", expectedDocument.get("_id")));
        conditions.add(Filters.expr(new Document("$eq", Arrays.asList("$$ROOT", new Document("$literal", expectedDocument)))));
        Document previous = mongoTemplate.getCollection("gr_goldenitemrecord").findOneAndReplace(Filters.and(conditions), replacementDocument);
        logger.info("Replace of record ID {} {}", replacement.getId(), previous == null ? "skipped: changed since it was read" : "applied");
        return previous == null ? Optional.empty() : Optional.of(replacement);
    }
```

Replaces a golden record only while the stored document is still exactly the one the endpoint read, using one server-side find-and-replace whose filter compares the whole stored document. When another writer changed the record in between, nothing is written and the result is empty.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:778-795.*

```java
// GoldenItemRecordController.updateRecord(...): method body only; the annotations stay as they are.
        logger.info("PUT /api/v1/golden-records/{} - Updating record", id);
        Optional<GoldenItemRecord> existingRecord = service.findById(id);
        if (existingRecord.isPresent()) {
            record.setId(id);
            Optional<GoldenItemRecord> updatedRecord = service.replaceIfUnchanged(record, existingRecord.get());
            if (updatedRecord.isPresent()) {
                return ResponseEntity.ok(updatedRecord.get());
            }
            return ResponseEntity.status(HttpStatus.CONFLICT)
                    .body(java.util.Collections.singletonMap("error", "Record was changed by another writer, reload it and retry: " + id));
        }
        return ResponseEntity.status(HttpStatus.NOT_FOUND)
                .body(java.util.Collections.singletonMap("error", "Record not found with ID: " + id));
```

The full-record replace answers 409 Conflict instead of silently overwriting when the record changed after it was read; the success body is still the request record and the 404 path is unchanged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java`:27-62.*

```java
// UserAuthenticationService.authenticate(...): the legacy password upgrade only. It changes just the password field and
// only while the stored password is not a BCrypt hash yet; the plain-text value never appears in the query.
import com.mongodb.client.result.UpdateResult;
import org.springframework.data.mongodb.core.query.Update;

                // Upgrade legacy plain-text password to BCrypt hash after successful login
                if (password.equals(user.getPassword())) {
                    String upgraded = passwordEncoder.encode(password);
                    Query stillLegacy = new Query(Criteria.where("_id").is(user.getId()).and("password").not().regex("^\\$2[aby]\\$"));
                    UpdateResult upgrade = mongoTemplate.updateFirst(stillLegacy, Update.update("password", upgraded), UserProfile.class, "userprofiles");
                    if (upgrade.getModifiedCount() > 0) {
                        user.setPassword(upgraded);
                    }
                }
```

The legacy password upgrade rewrites only the password field and only while the stored password is not a BCrypt hash yet, so a concurrent change to the other profile fields or to a hashed password is no longer overwritten by the whole profile read earlier; a concurrent reset to another plain-text value still matches the condition and is replaced by the hash of the password that was just checked. The query matches the profile id and the hash prefix only, so the plain-text password never appears in a query or in database logs. The login result is unchanged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java`:190-221.*

```java
// GoldenItemRecordService.updateRecordAttributeByUpc(...): tail after the MongoDB path conversion. The newest record
// for the UPC is selected and updated in one server-side step, so a newer duplicate created after the read above is
// the one that gets the change. The checks above this tail stay as they are.
import org.springframework.data.mongodb.core.FindAndModifyOptions;

        Query newest = new Query(Criteria.where("upc").is(upc))
                .with(Sort.by(Sort.Direction.DESC, "metaData.goldenRecordUpdatedOn"));
        Update update = new Update().set(mongoPath, attributeValue);
        return ReadYourWrites.run(mongoTemplate, ops -> {
            GoldenItemRecord updated = ops.findAndModify(newest, update, FindAndModifyOptions.options().returnNew(true), GoldenItemRecord.class);
            if (updated != null) {
                Optional<GoldenItemRecord> refreshed = findLatestByUpc(ops, upc);
                return refreshed.isPresent() ? refreshed : existingRecord;
            }
            logger.warn("Failed to update/add attribute '{}' for UPC: {}", attributeName, upc);
            return Optional.empty();
        });
```

The UPC attribute update now selects the newest record for the UPC and updates it in one server-side step inside the same causal session, so a newer duplicate created after the earlier read cannot be skipped. The refreshed record returned is the same as before.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java`:75-122.*

```java
// UserAuthenticationService.registerUser(...): the save call only; the read checks before it stay as they are.
import org.springframework.dao.DuplicateKeyException;

            try {
                mongoTemplate.save(userProfile, "userprofiles");
            } catch (DuplicateKeyException duplicate) {
                // A concurrent sign-up won the race for the same username or email; report it like the checks above.
                log.warn("Sign-up for username {} rejected by a unique index", normalizedUsername);
                return mongoTemplate.exists(usernameQuery, "userprofiles")
                        ? SignupResult.error("Username already exists")
                        : SignupResult.error("Email already exists");
            }
```

When a unique index rejects a sign-up that passed the read checks because a concurrent sign-up won, the user gets the same 'already exists' message the read checks give, instead of the generic error.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/UserProfileIndexes.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.config;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.boot.ApplicationRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.data.domain.Sort;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.index.Index;
import org.springframework.data.mongodb.core.index.IndexOperations;

/**
 * Unique indexes on user-profile username and email, so the database rejects a duplicate that slips past the
 * sign-up read checks. Existing duplicates prevent an index; that is logged and sign-up keeps its read checks.
 */
@Configuration
public class UserProfileIndexes {

    private static final Logger LOGGER = LoggerFactory.getLogger(UserProfileIndexes.class);

    @Bean
    public ApplicationRunner ensureUserProfileUniqueIndexes(@Qualifier("meitemGoldenrecordMongoTemplate") MongoTemplate mongoTemplate) {
        return args -> {
            IndexOperations indexes = mongoTemplate.indexOps("userprofiles");
            ensureUnique(indexes, "username");
            ensureUnique(indexes, "email");
        };
    }

    static void ensureUnique(IndexOperations indexes, String field) {
        try {
            indexes.ensureIndex(new Index().on(field, Sort.Direction.ASC).unique().named("userprofiles_" + field + "_unique"));
            LOGGER.info("Unique {} index on userprofiles is in place", field);
        } catch (RuntimeException e) {
            LOGGER.error("Could not create the unique {} index on userprofiles; duplicate values may exist", field, e);
        }
    }
}
```

Creates unique indexes on user-profile username and email at startup, like the existing audit collection runners. A failure (for example existing duplicates) is logged and startup continues, so sign-up keeps its read checks.

**Notes:** The whole-document condition is strict, so any concurrent change by another writer, including metadata, makes the replace answer 409 and callers must reload and retry. Existing duplicate usernames or emails prevent index creation until the data owners clean them up. Undo by reverting the write paths and dropping the two user-profile indexes by name.

**MSFT Reference:** [Throttling pattern](https://learn.microsoft.com/azure/architecture/patterns/throttling)

### Security / Configuration Hygiene

#### P2-008: Credentials are committed in repository files, including MongoDB passwords in the packaged example configuration

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** The packaged example configuration, a test-user script, and test configuration commit MongoDB credentials, and the security user password defaults to a literal.

**What does this solve:** Removes working database credentials from the cited files and the packaged artifact and adds a guard test that fails when a credential is committed again.

**Impact:** Anyone with repository or artifact access obtains working credentials for the golden record and MEITEM source databases, and rotating them requires repository edits.

**Recommended Fix:** Replace example values with environment placeholders and exclude the example from packaged resources, make the test-user script read settings from environment variables and fail fast, remove the foreign database block from test configuration, and, once agreed, blank the password default.

**File:** `src/main/resources/application-local.yml.example`:16-31

```yaml
meitemgoldenrecord:
  mongodb:
    urlPrefix: mongodb+srv
    database: meitem-goldenpublish-dev
    host: [REDACTED]
    username: [REDACTED]
    password: [REDACTED]
mongo-collection: "gr_goldenitemrecord"

meitemdev:
  mongodb:
    urlPrefix: mongodb+srv
    database: meitem-dev
    host: [REDACTED]
    username: [REDACTED]
    password: [REDACTED]
```

**File:** `create_test_user.py`:10-16

```python
MONGODB_USERNAME = "[REDACTED]"
MONGODB_PASSWORD = "[REDACTED]"
MONGODB_HOST = "[REDACTED]"
DATABASE = "meitem-goldenpublish-dev"
COLLECTION = "userprofiles"

MONGODB_URI = f"mongodb+srv://{MONGODB_USERNAME}:{MONGODB_PASSWORD}@{MONGODB_HOST}/?retryWrites=true&w=majority&appName=meitemgolden"
```

**File:** `src/main/resources/application.yml`:15-18

```yaml
  security:
    user:
      name: ${SPRING_SECURITY_USER_NAME:admin}
      password: ${SPRING_SECURITY_USER_PASSWORD:[REDACTED]}
```

**File:** `src/test/resources/application-test.yml`:5-11

```yaml
  urlPrefix: "mongodb+srv://"
  name: "mevend-qa-westus-mongodb-01-pl"
  host: [REDACTED]
  username: [REDACTED]
  password: [REDACTED]

mongo-collection: "memsp-toggles"
```

**Fix:**

*Target `src/main/resources/application-local.yml.example`:16-31.*

```yaml
server:
  servlet:
    context-path: /msp-golden-record
  port: 8080

spring:
  application:
    name: meitem-golden-rec-stats
  session:
    store-type: none

meitemgoldenrecord:
  mongodb:
    urlPrefix: mongodb+srv
    database: meitem-goldenpublish-dev
    host: ${MEITEM_GOLDENRECORD_MONGODB_HOST}
    username: ${MEITEM_GOLDENRECORD_MONGODB_USER_NAME}
    password: ${MEITEM_GOLDENRECORD_MONGODB_PWD}
mongo-collection: "gr_goldenitemrecord"

meitemdev:
  mongodb:
    urlPrefix: mongodb+srv
    database: meitem-dev
    host: ${MEITEM_SOURCE_MONGODB_HOST}
    username: ${MEITEM_SOURCE_MONGODB_USER_NAME}
    password: ${MEITEM_SOURCE_MONGODB_PWD}

eg:
  auth:
    egTokenGenerationUrl: ${EG_TOKEN_GENERATION_URL}
    egTokenClientId: ${EG_TOKEN_CLIENT_ID}
    egTokenClientSecret: ${EG_TOKEN_CLIENT_SECRET}
```

The example file is a template that developers copy to the git-ignored application-local.yml; the application never loads the example itself. Every host, user name, password and client secret becomes a placeholder that uses the same environment variable names as application.yml, so the template still documents every key without carrying a working value. The spring.security.user block is dropped from the template because no login mechanism of the application uses that user. Lines that are not shown (management and logging settings) stay as they are.

*Target `create_test_user.py`:10-16.*

```python
#!/usr/bin/env python3
"""
Creates test users in MongoDB for login testing.

Connection settings and test-user passwords come from environment variables; this file holds no secret.
"""

import os
import sys

from pymongo import MongoClient

DATABASE = os.environ.get("MEITEM_GOLDENRECORD_MONGODB_DBNAME", "meitem-goldenpublish-dev")
COLLECTION = "userprofiles"

CONNECTION_ENV = (
    "MEITEM_GOLDENRECORD_MONGODB_HOST",
    "MEITEM_GOLDENRECORD_MONGODB_USER_NAME",
    "MEITEM_GOLDENRECORD_MONGODB_PWD",
)

# A test user is created only when its password variable is set.
TEST_USERS = [
    {"username": "testuser", "email": "testuser@example.com", "fullName": "Test User", "role": "user",
     "password_env": "GOLDENRECORD_TEST_USER_PASSWORD_TESTUSER"},
    {"username": "admin", "email": "admin@example.com", "fullName": "Admin User", "role": "admin",
     "password_env": "GOLDENRECORD_TEST_USER_PASSWORD_ADMIN"},
    {"username": "analyst", "email": "analyst@example.com", "fullName": "Data Analyst", "role": "analyst",
     "password_env": "GOLDENRECORD_TEST_USER_PASSWORD_ANALYST"},
    {"username": "viewer", "email": "viewer@example.com", "fullName": "Viewer User", "role": "viewer",
     "password_env": "GOLDENRECORD_TEST_USER_PASSWORD_VIEWER"},
]


def require_env(names):
    missing = [name for name in names if not os.environ.get(name)]
    if missing:
        sys.exit("Missing environment variables: " + ", ".join(missing))
    return [os.environ[name] for name in names]


def create_test_user():
    host, username, password = require_env(CONNECTION_ENV)
    client = MongoClient(
        f"mongodb+srv://{host}/",
        username=username,
        password=password,
        retryWrites=True,
        w="majority",
        appName="meitemgolden",
    )
    try:
        collection = client[DATABASE][COLLECTION]
        created_count = 0
        for spec in TEST_USERS:
            user_password = os.environ.get(spec["password_env"])
            if not user_password:
                print(f"- Skipped {spec['username']}: {spec['password_env']} is not set")
                continue
            if collection.find_one({"username": spec["username"]}):
                print(f"✓ User already exists: {spec['username']}")
                continue
            document = {key: value for key, value in spec.items() if key != "password_env"}
            document["password"] = user_password
            document["active"] = True
            collection.insert_one(document)
            print(f"✓ User created: {spec['username']}")
            created_count += 1
        print(f"\n✓ Total new users created: {created_count}")
    finally:
        client.close()


if __name__ == "__main__":
    create_test_user()
```

The script reads the MongoDB host, user name and password from the same environment variables the application uses and stops with the list of missing variables when one is unset. Test-user passwords come from one environment variable per user; a user whose variable is unset is skipped, and passwords are never printed. The connection passes the user name and password as client arguments, so no credential appears in a connection string. Errors now end the script with a stack trace instead of printing a sample document that contained a literal password.

*Target `src/test/resources/application-test.yml`:5-11.*

```yaml
# Focused edit: delete only the top-level mongodb block (urlPrefix, name, host, username, password) between the logging
# block and mongo-collection. Nothing in this application reads a top-level mongodb key, and this file is only loaded when a
# "test" profile is active. Every other key of the file stays exactly as it is; the lines around the deleted block become:
logging:
  level:
    root: ERROR

mongo-collection: "memsp-toggles"
```

The top-level mongodb block holds connection settings of a different application. No class in this application binds a top-level mongodb key, no test exists, and the file is read only when a test activates a "test" profile, so removing the block changes no behavior. The snippet shows only the lines around the deleted block; every other key of the file is left in place, including other credential-like keys of that other application, and deleting the whole file is a separate owner decision.

*Target `src/main/resources/application.yml`:15-18.*

```yaml
spring:
  security:
    user:
      name: ${SPRING_SECURITY_USER_NAME:admin}
      # Blank when the variable is unset: Spring Boot then keeps its generated random password instead of a committed one.
      password: ${SPRING_SECURITY_USER_PASSWORD:}
```

The password default becomes blank. A deployment that sets SPRING_SECURITY_USER_PASSWORD keeps today's behavior. Without the variable, Spring Boot keeps its generated random password because the binder ignores a blank value, so startup does not fail and no committed value remains. Spring Boot then logs a startup warning that contains the generated password; the security filter chain configures neither form login nor HTTP basic, so that in-memory user cannot be used over HTTP today or after this edit. Only the password line changes; every other key under spring stays as it is.

*Target `build.gradle`.*

```groovy
tasks.named('processResources') {
    // The local example configuration is a developer template; keep it out of the packaged application.
    exclude 'application-local.yml.example'
    from(project.rootDir) {
        include 'GRAttributesFromLegacyEG.xlsx'
        into ''
    }
}
```

The processResources task stops copying the local example configuration into the build output, so the packaged application no longer contains the developer template. The existing copy of the attribute spreadsheet from the project root is unchanged because the exclusion only names the example file.

**Notes:** Removing the values does not invalidate them: the owners must rotate the credentials, which remain in version history, built artifacts, and several markdown documents in the repository. Developers who relied on the example values must set environment variables or use their git-ignored local file. Reverting the password default reintroduces a committed credential, so prefer setting `SPRING_SECURITY_USER_PASSWORD` in the deployment.

**MSFT Reference:** [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices)

---

#### P2-009: State-changing and administrative APIs require no authentication

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** The security filter chain permits all API, login, and management paths without authentication, so state-changing and email endpoints need no session.

**What does this solve:** Callers without a logged-in session can no longer change or delete golden records, trigger publishes or enrichment loads, send email reports, or read actuator data beyond health and info.

**Impact:** Any caller that can reach the service can change or delete golden records, trigger remote publishes and loads, and send email reports.

**Recommended Fix:** Require an authenticated session, through the existing session authentication filter and token, for POST, PUT, PATCH, and DELETE under `/api` and for actuator endpoints other than health and info; keep probe paths, read-only API calls, login, and UI redirects unchanged.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java`:15-41

```java
    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            // Add custom filter to detect session-based authentication
            .addFilterBefore(new SessionAuthenticationFilter(), UsernamePasswordAuthenticationFilter.class)
            .authorizeHttpRequests(authz -> authz
                // Protect UI pages - all msp-item-view endpoints must be authenticated
                .requestMatchers("/item-view", "/item-view/**").authenticated()
                // Allow auth endpoints (login/logout) without authentication
                .requestMatchers("/auth/**").permitAll()
                // Allow REST API endpoints without Spring Security authentication
                .requestMatchers("/api/**").permitAll()
                .requestMatchers("/management/**").permitAll()
                .requestMatchers("/test").permitAll()
                // All other requests permitted
                .anyRequest().permitAll()
            )
            .exceptionHandling(exception -> exception
                // Redirect to login page for unauthenticated access to protected resources
                .authenticationEntryPoint((request, response, authException) -> {
                    response.sendRedirect("/msp-golden-record/auth/login");
                })
            )
            .csrf(csrf -> csrf.disable());

        return http.build();
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java`:933-947

```java
    @DeleteMapping("/{id}")
    @Operation(summary = "Delete record", description = "Delete a record by its MongoDB ID")
    @ApiResponses(value = {
        @ApiResponse(responseCode = "200", description = "Record deleted successfully"),
        @ApiResponse(responseCode = "404", description = "Record not found")
    })
    public ResponseEntity<?> deleteRecord(@Parameter(description = "MongoDB ObjectId") @PathVariable String id) {
        logger.info("DELETE /api/v1/golden-records/{} - Deleting record", id);
        boolean deleted = service.deleteRecord(id);
        if (deleted) {
            return ResponseEntity.ok(java.util.Collections.singletonMap("message", "Record deleted successfully"));
        }
        return ResponseEntity.status(HttpStatus.NOT_FOUND)
                .body(java.util.Collections.singletonMap("error", "Record not found with ID: " + id));
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/PublishGoldenRecordController.java`:45-75

```java
    @PostMapping
    @Operation(
        summary     = "Publish GoldenRecord items",
        description = "Proxies to POST /v5/publishGoldenRecord on the configured downstream service. "
                    + "groupCodes and kafkaTopicName are required; startDate, endDate, category, upcs are optional."
    )
    @ApiResponses({
        @ApiResponse(responseCode = "200", description = "Publish triggered successfully"),
        @ApiResponse(responseCode = "400", description = "Missing required parameters"),
        @ApiResponse(responseCode = "500", description = "Downstream call failed")
    })
    public ResponseEntity<?> publish(@RequestBody PublishGoldenRecordRequest request) {
        // Basic validation
        if (request.getKafkaTopicName() == null || request.getKafkaTopicName().isEmpty()) {
            return ResponseEntity.badRequest()
                    .body(Map.of("error", "kafkaTopicName is required"));
        }

        logger.info("Publishing GoldenRecord – groupCodes={}, topics={}, startDate={}, endDate={}",
                request.getGroupCodes(), request.getKafkaTopicName(),
                request.getStartDate(), request.getEndDate());

        try {
            PublishGoldenRecordResponse response = publishService.publish(request);
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            logger.error("Publish failed: {}", e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Publish failed: " + e.getMessage()));
        }
    }
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java`:25-57

```java
    @PostMapping("/new-item-summary/send")
    public ResponseEntity<?> sendNewItemSummaryReport(@RequestBody Map<String, Object> body) {
        String startDate = (String) body.get("startDate");
        String endDate   = (String) body.get("endDate");
        String emailsRaw = (String) body.get("emails");

        if (startDate == null || endDate == null || emailsRaw == null || emailsRaw.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("error", "startDate, endDate, and emails are required"));
        }

        List<String> emails = Arrays.stream(emailsRaw.split(","))
                .map(String::trim)
                .filter(e -> !e.isEmpty())
                .collect(Collectors.toList());

        if (emails.isEmpty()) {
            return ResponseEntity.badRequest().body(Map.of("error", "No valid email addresses provided"));
        }

        try {
            emailReportService.sendNewItemSummaryReport(startDate, endDate, emails);
            return ResponseEntity.ok(Map.of(
                    "message", "Report sent successfully to " + emails.size() + " recipient(s)",
                    "recipients", emails
            ));
        } catch (IllegalStateException e) {
            return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).body(Map.of("error", e.getMessage()));
        } catch (Exception e) {
            log.error("Failed to send email report: {}", e.getMessage(), e);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(Map.of("error", "Failed to send report: " + e.getMessage()));
        }
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java`:15-41.*

```java
package com.albertsons.meitem.goldenrecord.config;

import com.albertsons.meitem.goldenrecord.security.SessionAuthenticationFilter;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpMethod;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.EnableWebSecurity;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.authentication.UsernamePasswordAuthenticationFilter;

@Configuration
@EnableWebSecurity
public class SecurityConfig {

    // Kubernetes probes and the info endpoint call these paths without a session.
    static final String[] PROBE_AND_INFO_PATHS = {"/management/health", "/management/health/**", "/management/info"};

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            // Add custom filter to detect session-based authentication
            .addFilterBefore(new SessionAuthenticationFilter(), UsernamePasswordAuthenticationFilter.class)
            .authorizeHttpRequests(authz -> authz
                .requestMatchers(PROBE_AND_INFO_PATHS).permitAll()
                // Every other actuator endpoint needs a logged-in session
                .requestMatchers("/management/**").authenticated()
                // Protect UI pages - all msp-item-view endpoints must be authenticated
                .requestMatchers("/item-view", "/item-view/**").authenticated()
                // Allow auth endpoints (login/logout) without authentication
                .requestMatchers("/auth/**").permitAll()
                // State-changing API calls need a logged-in session; read-only API calls stay open
                .requestMatchers(HttpMethod.POST, "/api/**").authenticated()
                .requestMatchers(HttpMethod.PUT, "/api/**").authenticated()
                .requestMatchers(HttpMethod.PATCH, "/api/**").authenticated()
                .requestMatchers(HttpMethod.DELETE, "/api/**").authenticated()
                .requestMatchers("/api/**").permitAll()
                .requestMatchers("/test").permitAll()
                // All other requests permitted
                .anyRequest().permitAll()
            )
            .exceptionHandling(exception -> exception
                .authenticationEntryPoint((request, response, authException) -> {
                    String path = request.getRequestURI().substring(request.getContextPath().length());
                    if (path.startsWith("/api/") || path.startsWith("/management/")) {
                        // API and actuator callers get a status code instead of the HTML login page
                        response.setStatus(HttpServletResponse.SC_UNAUTHORIZED);
                        return;
                    }
                    // Redirect to login page for unauthenticated access to protected UI pages
                    response.sendRedirect("/msp-golden-record/auth/login");
                })
            )
            .csrf(csrf -> csrf.disable());

        return http.build();
    }
}
```

The filter chain keeps the existing session mechanism (SessionAuthenticationFilter turns the session user into an authenticated token) and requires that authentication for every POST, PUT, PATCH and DELETE under /api: record create, replace, attribute edits and delete, the publish proxy, the Legacy EG load and both e-mail sends. Read-only GET calls under /api, the login pages and /test stay open as today. Health (including the liveness and readiness groups) and info stay reachable without a session so Kubernetes probes keep working; every other actuator endpoint needs a session. API and actuator callers without a session get 401 instead of a redirect to the HTML login page, while UI pages still redirect. CSRF stays disabled as today; enabling it is a separate decision.

**Notes:** Scripts, pipelines, or services that call state-changing endpoints or the metrics endpoint without a browser session start receiving 401, and those callers are unknown. Cross-site request forgery protection stays disabled, so it then depends on session cookie attributes until that is decided. Undo by reverting the security configuration, which is a single file.

**MSFT Reference:** [Segmentation and exposure control (Well-Architected)](https://learn.microsoft.com/azure/well-architected/security/segmentation)

---

#### P2-010: The whole UserProfile, including the password field, is stored in the MongoDB session store

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Login stores the whole `UserProfile`, including the password hash or a legacy plain-text value, as a session attribute persisted in MongoDB.

**What does this solve:** Password values and email addresses no longer reach the session collection for new logins, and existing sessions are cleaned on their next request.

**Impact:** Password hashes, and for legacy accounts possibly plain-text passwords, are copied into every session document, widening credential exposure to anyone who can read session data.

**Recommended Fix:** Store a reduced `UserProfile` copy without password and email at login, and let the session filter replace a full profile found in an existing session with the reduced copy on the next request; username, name, and role attributes and their readers stay unchanged.

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java`:8-20

```java
@Document(collection = "userprofiles")
public class UserProfile implements Serializable {

    private static final long serialVersionUID = 1L;

    @Id
    private String id;
    private String username;
    private String password;
    private String email;
    private String fullName;
    private String role;
    private boolean active;
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java`:36-65

```java
    @PostMapping("/login")
    public String handleLogin(@RequestParam String username, @RequestParam String password, 
                             Model model, HttpSession session) {
        
        // Validate input
        if (username == null || username.trim().isEmpty() || password == null || password.trim().isEmpty()) {
            model.addAttribute("error", "Username and password are required");
            return "login";
        }
        
        // Authenticate against MongoDB userprofiles collection
        Optional<UserProfile> user = userAuthenticationService.authenticate(username, password);

        if (user.isPresent()) {
            UserProfile userProfile = user.get();
            // Store authenticated user in session
            session.setAttribute("user", userProfile);
            session.setAttribute("username", userProfile.getUsername());
            session.setAttribute("fullName", userProfile.getFullName());
            session.setAttribute("role", userProfile.getRole());
            
            System.out.println("✓ Login successful for: " + username + ", redirecting to /item-view");
            return "redirect:/item-view";
        } else {
            // Invalid credentials - don't reveal which field was wrong (security best practice)
            model.addAttribute("error", "Invalid username or password");
            System.out.println("✗ Login failed for: " + username);
            return "login";
        }
    }
```

**File:** `src/main/resources/application.yml`:10-14

```yaml
  session:
    store-type: mongodb
    timeout: 30m
    mongodb:
      collection-name: user_sessions
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/goldenrecord/security/SessionUserProfiles.java` (new file).*

```java
package com.albertsons.meitem.goldenrecord.security;

import com.albertsons.meitem.goldenrecord.document.UserProfile;

/**
 * Builds the user profile copy that is stored in the HTTP session (persisted by Spring Session in user_sessions).
 */
public final class SessionUserProfiles {

    private SessionUserProfiles() {
    }

    // Copies identity and role only: the password hash and the e-mail address never reach the session store.
    public static UserProfile forSession(UserProfile source) {
        if (source == null) {
            return null;
        }
        UserProfile copy = new UserProfile();
        copy.setId(source.getId());
        copy.setUsername(source.getUsername());
        copy.setFullName(source.getFullName());
        copy.setRole(source.getRole());
        copy.setActive(source.isActive());
        return copy;
    }

    public static boolean containsSecrets(UserProfile profile) {
        return profile != null && (profile.getPassword() != null || profile.getEmail() != null);
    }
}
```

A small helper builds the session copy of a user profile with identity and role only. The copy keeps the UserProfile type, so every existing reader of the session user attribute (role checks, audit user name, display name) keeps working unchanged, and pods running the old and the new version can read each other's sessions during a rolling deployment because the serialized class is the same.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java`:36-65.*

```java
import com.albertsons.meitem.goldenrecord.security.SessionUserProfiles;

    @PostMapping("/login")
    public String handleLogin(@RequestParam String username, @RequestParam String password, 
                             Model model, HttpSession session) {
        
        // Validate input
        if (username == null || username.trim().isEmpty() || password == null || password.trim().isEmpty()) {
            model.addAttribute("error", "Username and password are required");
            return "login";
        }
        
        // Authenticate against MongoDB userprofiles collection
        Optional<UserProfile> user = userAuthenticationService.authenticate(username, password);

        if (user.isPresent()) {
            UserProfile userProfile = user.get();
            // Store authenticated user in session: identity and role only, never the password hash (only this line is new)
            session.setAttribute("user", SessionUserProfiles.forSession(userProfile));
            session.setAttribute("username", userProfile.getUsername());
            session.setAttribute("fullName", userProfile.getFullName());
            session.setAttribute("role", userProfile.getRole());
            
            System.out.println("✓ Login successful for: " + username + ", redirecting to /item-view");
            return "redirect:/item-view";
        } else {
            // Invalid credentials - don't reveal which field was wrong (security best practice)
            model.addAttribute("error", "Invalid username or password");
            System.out.println("✗ Login failed for: " + username);
            return "login";
        }
    }
```

Login stores the reduced copy instead of the profile loaded from the userprofiles collection. The username, fullName and role attributes are set exactly as before, so the pages and role checks that read them are unaffected. Only the user attribute line and the import are new.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationFilter.java`.*

```java
        // Check for custom session-based authentication
        HttpSession session = request.getSession(false);
        if (session != null) {
            Object attribute = session.getAttribute("user");
            if (attribute instanceof UserProfile storedProfile) {
                UserProfile userProfile = storedProfile;
                // Sessions created before the login change still carry the password hash: replace them with the reduced copy.
                if (SessionUserProfiles.containsSecrets(storedProfile)) {
                    userProfile = SessionUserProfiles.forSession(storedProfile);
                    session.setAttribute("user", userProfile);
                }
                // Create authentication token from the user profile
                SessionAuthenticationToken token = new SessionAuthenticationToken(
                    userProfile, 
                    session.getId(),
                    new java.util.ArrayList<>() // Could add role-based authorities here if needed
                );
                SecurityContextHolder.getContext().setAuthentication(token);
            }
        }
        
        filterChain.doFilter(request, response);
```

Sessions created before this fix still hold the full profile. On the next request the filter replaces such a profile with the reduced copy, and Spring Session persists the changed attribute at the end of the request, so existing session documents lose the password hash without forcing users to log in again. The cast becomes an instanceof check; a session user attribute of another type is now ignored instead of failing the request with a ClassCastException. SessionUserProfiles is in the same package, so no import is needed; the early return for non-session authentication above this block stays unchanged.

**Notes:** Sessions that are never used again keep the password hash until they expire. The serialized session form was not checked against a stored session document, so inspect one in a non-production environment. Undo by reverting the three source edits; sessions written by the new code stay valid for the old code.

**MSFT Reference:** [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices)

### Config Server / Startup Configuration

#### P2-011: Declared health, session and email-switch keys never bind or are never read, and bound configuration is not validated

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Health detail, disk-space, status-mapping, session-store, and email-switch keys never bind or are never read, and bound configuration classes are not validated.

**What does this solve:** Every remaining health key binds, effective probe and status behavior is explicit, broken required settings fail with the property name, and behavior-changing decisions are isolated for their owners.

**Impact:** Operators believe health details, a status mapping, and an email kill switch are in effect when they are not, and invalid endpoint or credential values reach clients without failing startup.

**Recommended Fix:** Remove the unbound health block and session store key, enable probes through `management.endpoint.health.probes.enabled`, state `show-details: never`, drop the ineffective Prometheus exposure, and validate the MongoDB settings classes; once agreed, add placeholder checks, the email switch guard, and the status mapping.

**File:** `src/main/resources/application.yml`:94-103

```yaml
    health:
      show-details: always
      diskspace:
        enabled: false
      status:
        http-mapping:
          UP: 200
          UNKNOWN: 400
          DOWN: 500
          OUT_OF_SERVICE: 503
```

**File:** `src/main/resources/application.yml`:107-111

```yaml
  health:
    diskspace:
      enabled: false
    probes:
      enabled: true
```

**File:** `src/main/resources/application.yml`:42-42

```yaml
    enabled: ${REPORT_EMAIL_ENABLED:true}
```

**File:** `src/main/resources/application.yml`:10-14

```yaml
  session:
    store-type: mongodb
    timeout: 30m
    mongodb:
      collection-name: user_sessions
```

**File:** `src/main/resources/application.yml`:90-93

```yaml
    web:
      exposure:
        include: [ 'health', 'info', 'prometheus','metrics' ]
      base-path: /management
```

**File:** `src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaConnectionConfig.java`:18-26

```java
@Configuration
@ConfigurationProperties(prefix = "kafka.connection")
public class KafkaConnectionConfig {

    private String bootstrapServers;
    private String saslMechanism = "SCRAM-SHA-512";
    private String securityProtocol = "SASL_SSL";
    private String username;
    private String password;
```

**Fix:**

*Target `src/main/resources/application.yml`:94-103.*

```yaml
# Effective behavior is unchanged: details were never shown, DOWN and OUT_OF_SERVICE already map to 503, disk space was
# already disabled, and the prometheus endpoint never existed because no Prometheus registry is on the classpath.
management:
  endpoints:
    web:
      exposure:
        include: [ 'health', 'info', 'metrics' ]
      base-path: /management
  endpoint:
    health:
      probes:
        enabled: true
      show-details: never
  info:
    env:
      enabled: true
  health:
    diskspace:
      enabled: false
```

Removes the management.endpoints.health block that Spring Boot never binds, replaces the deprecated probes alias with management.endpoint.health.probes.enabled, states the effective show-details value (never) under the bound key, and drops prometheus from the exposure list because no Prometheus meter registry exists, so the endpoint was never created. Every effective value stays the same.

*Target `src/main/resources/application.yml`:10-14.*

```yaml
# Only store-type is removed; timeout and collection-name stay. Spring Boot 3 does not read spring.session.store-type:
# the MongoDB session store is chosen because spring-session-data-mongodb is present and a MongoOperations bean exists.
spring:
  session:
    timeout: 30m
    mongodb:
      collection-name: user_sessions
```

Removes the unbound session store-type key; the session store, timeout and collection name are unchanged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemGoldenRecordPropertiesConfig.java`.*

```java
package com.albertsons.meitem.goldenrecord.config;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;
import org.springframework.validation.annotation.Validated;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

/**
 * Golden record database settings. The constraints reject exactly the values that already stop startup today
 * (MongoDbConfiguration and the Spring Data database factory reject them), so a bad value now fails with the property
 * name instead of a factory error.
 */
@Data
@NoArgsConstructor
@AllArgsConstructor
@Validated
@ConfigurationProperties(prefix = "meitemgoldenrecord.mongodb")
public class MeitemGoldenRecordPropertiesConfig {
    @NotBlank
    @Pattern(regexp = "(?is)\\s*['\"]?\\s*mongodb.*", message = "must start with mongodb or mongodb+srv")
    private String urlPrefix;
    @NotBlank
    @Pattern(regexp = "[^/\\\\.$\"\\s]+", message = "must not contain slashes, dots, spaces, quotes or dollar signs")
    private String database;
    @NotBlank
    private String host;
    private String username;
    private String password;
}
```

Adds validation for the golden record database settings. The constraints mirror the checks that already stop startup today (blank prefix or host, a prefix that is not mongodb, a database name with a dollar sign, dot, slash, quote or space), so only the error message and the point of failure change.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemDevPropertiesConfig.java`.*

```java
package com.albertsons.meitem.goldenrecord.config;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;
import org.springframework.validation.annotation.Validated;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

/**
 * MEITEM source database settings. Same rule as the golden record settings: only values that already stop startup
 * today are rejected.
 */
@Data
@NoArgsConstructor
@AllArgsConstructor
@Validated
@ConfigurationProperties(prefix = "meitemdev.mongodb")
public class MeitemDevPropertiesConfig {
    @NotBlank
    @Pattern(regexp = "(?is)\\s*['\"]?\\s*mongodb.*", message = "must start with mongodb or mongodb+srv")
    private String urlPrefix;
    @NotBlank
    @Pattern(regexp = "[^/\\\\.$\"\\s]+", message = "must not contain slashes, dots, spaces, quotes or dollar signs")
    private String database;
    @NotBlank
    private String host;
    private String username;
    private String password;
}
```

Same validation for the MEITEM source database settings; only values that already stop startup are rejected.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/LegacyEgAuthConfig.java`.*

```java
package com.albertsons.meitem.goldenrecord.config;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;
import org.springframework.validation.annotation.Validated;

// Blank values stay valid: token generation then reports "not configured" when it is called, as today.
@Data
@Configuration
@Validated
@ConfigurationProperties(prefix = "eg.auth")
public class LegacyEgAuthConfig {

    /** OAuth token endpoint URL used to generate the EG bearer token. */
    private String egTokenGenerationUrl;

    /** Client ID used to obtain an EG access token. */
    private String egTokenClientId;

    /** Client secret used to obtain an EG access token. */
    private String egTokenClientSecret;
}
```

Enables validation of the EG token settings without constraints that blank values could fail; they default to blank and the token service already reports a missing configuration when it is called.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2PropertiesConfig.java`.*

```java
package com.albertsons.meitem.goldenrecord.config;

import lombok.Data;
import lombok.NoArgsConstructor;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.validation.annotation.Validated;

// Validation is enabled without field constraints: blank values must stay valid while the integration is disabled.
@Data
@NoArgsConstructor
@Validated
@ConfigurationProperties(prefix = "simsdb2")
public class SimsDb2PropertiesConfig {
    private boolean enabled = false;
    private String url;
    private String username;
    private String password;
}
```

Enables validation on the class only; no field constraint is added, so a disabled integration with blank values starts as today and no connection behavior changes.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaConnectionConfig.java`:18-26.*

```java
// Only the annotations and the UNRESOLVED constant are new; the remaining fields, getters, setters and any topic
// properties of this class stay as they are.
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import org.springframework.validation.annotation.Validated;

@Configuration
@Validated
@ConfigurationProperties(prefix = "kafka.connection")
public class KafkaConnectionConfig {

    /** Matches anything except a whole value that is still an unresolved placeholder such as a missing environment variable. */
    private static final String UNRESOLVED = "(?s)^(?!\\$\\{[A-Za-z0-9_.-]+\\}$).*$";

    @NotBlank(message = "kafka.connection.bootstrap-servers is required (KAFKA_BOOTSTRAP_SERVERS)")
    @Pattern(regexp = UNRESOLVED, message = "kafka.connection.bootstrap-servers is an unresolved placeholder; set KAFKA_BOOTSTRAP_SERVERS")
    private String bootstrapServers;

    @Pattern(regexp = UNRESOLVED, message = "kafka.connection.username is an unresolved placeholder; set KAFKA_USERNAME")
    private String username;

    @Pattern(regexp = UNRESOLVED, message = "kafka.connection.password is an unresolved placeholder; set KAFKA_PASSWORD")
    private String password;
}
```

Fails startup when the broker list is blank or any connection setting is still an unresolved placeholder. Today such a pod starts and its consumer threads retry forever. Other fields, getters, setters and topic properties are unchanged.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemGoldenRecordPropertiesConfig.java`.*

```java
// Only the UNRESOLVED constant and the three placeholder patterns are new; the class otherwise stays as the
// validation cleanup leaves it.
public class MeitemGoldenRecordPropertiesConfig {

    private static final String UNRESOLVED = "(?s)^(?!\\$\\{[A-Za-z0-9_.-]+\\}$).*$";

    @NotBlank
    @Pattern(regexp = UNRESOLVED, message = "is an unresolved placeholder; set MEITEM_GOLDENRECORD_MONGODB_HOST")
    private String host;
    @Pattern(regexp = UNRESOLVED, message = "is an unresolved placeholder; set MEITEM_GOLDENRECORD_MONGODB_USER_NAME")
    private String username;
    @Pattern(regexp = UNRESOLVED, message = "is an unresolved placeholder; set MEITEM_GOLDENRECORD_MONGODB_PWD")
    private String password;
}
```

Fails startup when the golden record host or credentials are unresolved placeholders. Today the connection string accepts them and every database call fails after startup.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemDevPropertiesConfig.java`.*

```java
// Only the UNRESOLVED constant and the three placeholder patterns are new; the class otherwise stays as the
// validation cleanup leaves it.
public class MeitemDevPropertiesConfig {

    private static final String UNRESOLVED = "(?s)^(?!\\$\\{[A-Za-z0-9_.-]+\\}$).*$";

    @NotBlank
    @Pattern(regexp = UNRESOLVED, message = "is an unresolved placeholder; set MEITEM_SOURCE_MONGODB_HOST")
    private String host;
    @Pattern(regexp = UNRESOLVED, message = "is an unresolved placeholder; set MEITEM_SOURCE_MONGODB_USER_NAME")
    private String username;
    @Pattern(regexp = UNRESOLVED, message = "is an unresolved placeholder; set MEITEM_SOURCE_MONGODB_PWD")
    private String password;
}
```

Same unresolved-placeholder rule for the MEITEM source database host and credentials.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/config/LegacyEgAuthConfig.java`.*

```java
// Only the UNRESOLVED constant and the pattern on the token URL are new. Blank stays valid.
import jakarta.validation.constraints.Pattern;

public class LegacyEgAuthConfig {

    private static final String UNRESOLVED = "(?s)^(?!\\$\\{[A-Za-z0-9_.-]+\\}$).*$";

    /** OAuth token endpoint URL used to generate the EG bearer token. */
    @Pattern(regexp = UNRESOLVED, message = "is an unresolved placeholder; set EG_TOKEN_GENERATION_URL or leave it blank")
    private String egTokenGenerationUrl;
}
```

Rejects an unresolved placeholder as the token URL while a blank value stays valid.

*Target `src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java`:325-334.*

```java
    // Only the field, the two marked first statements and requireEmailEnabled are new; the rest of both methods stays as it is.
    @Value("${report.email.enabled:true}")
    private boolean emailEnabled = true;

    public HealthClaimsEmailResult sendHealthClaimsCsvReport(List<String> emails, String upcFilter, String groupCode, boolean hasLiData, String source, int chunkSizeUpcs) throws Exception {
        requireEmailEnabled(); // new
        if (chunkSizeUpcs <= 0) chunkSizeUpcs = 10_000;
        // the remaining statements of this method, including its return, are unchanged
    }

    public void sendNewItemSummaryReport(String startDate, String endDate, List<String> emails) throws Exception {
        requireEmailEnabled(); // new
        log.info("Generating New Item Summary report [{} – {}] for {} recipients", startDate, endDate, emails.size());
        // the remaining statements of this method are unchanged
    }

    private void requireEmailEnabled() {
        if (!emailEnabled) {
            // EmailReportController maps IllegalStateException to 503 for the summary and 400 for the CSV endpoint.
            throw new IllegalStateException("Email reports are disabled (report.email.enabled=false)");
        }
    }
```

Makes report.email.enabled effective with one guard at the start of the two sending entry points, before any data is read or any message is built. With the default (true) nothing changes. The rest of both methods, including the send loops, is untouched.

*Target `src/main/resources/application.yml`:94-103.*

```yaml
# show-components lists each contributor's status (no details) on the health endpoints, which are permitAll today.
# Full details ("always") are intentionally not proposed.
management:
  endpoint:
    health:
      show-details: never
      show-components: always
```

Shows each health component's status (not its details) on the health endpoints, so operators can see which contributor is DOWN or UNKNOWN. The configuration originally asked for full details, which is not proposed because the endpoints are unauthenticated.

*Target `src/main/resources/application.yml`:94-103.*

```yaml
# The mapping the configuration declared under the unbound prefix, moved to the bound key. Probes treat 400-599 as
# failure either way; monitors and the regional routing health checks may distinguish 500 from 503.
management:
  endpoint:
    health:
      status:
        http-mapping:
          UP: 200
          UNKNOWN: 400
          DOWN: 500
          OUT_OF_SERVICE: 503
```

Applies the status mapping the configuration declared under the unbound prefix. Kubernetes probes treat both 500 and 503 as failure, but monitors and routing health checks may not, and UNKNOWN changes from 200 to 400.

**Notes:** Confirm every environment's MongoDB values satisfy the new constraints before rollout. Placeholder checks, once agreed, stop pods that start today with a missing required variable, and an environment that already sets `REPORT_EMAIL_ENABLED` to false stops its report emails. Undo by restoring the previous keys and removing the validation annotations.

**MSFT Reference:** [External Configuration Store pattern](https://learn.microsoft.com/azure/architecture/patterns/external-configuration-store)

### Build / Packaging

#### P2-012: Dynamic and off-BOM dependency versions can change runtime behavior without any regression test

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Unused dynamic Azure and Graph dependencies decide the HTTP client stack, and Kafka, Spring Security, and Swagger libraries sit outside the Spring Boot line.

**What does this solve:** Builds stop resolving different versions over time, the HTTP client stack no longer depends on an unused dynamic dependency, and Kafka and Spring Security client versions are managed and tested.

**Impact:** An unrelated build can silently change outbound client timeouts, Kafka client behavior, or startup behavior, and no test detects it.

**Recommended Fix:** Remove the unused springfox declarations and the duplicate `commons-lang3`, follow the managed Spring Security version, and add `DependencyAlignmentTest` and `KafkaClientDefaultsTest`; once agreed, move kafka-clients to the managed version and remove the Azure and Graph dependencies after outbound timeouts are set.

**File:** `build.gradle`:73-75

```groovy
    implementation 'com.microsoft.graph:microsoft-graph:5.+'
    implementation 'com.azure:azure-identity:1.+'
    implementation 'org.springdoc:springdoc-openapi-starter-webmvc-ui:2.8.14'
```

**File:** `build.gradle`:45-49

```groovy
    implementation 'org.springframework.boot:spring-boot-starter-mail'
    implementation 'org.springframework.boot:spring-boot-starter-jdbc'
    implementation 'com.ibm.db2:jcc:11.5.9.0'
    implementation 'org.apache.kafka:kafka-clients:3.7.0'
    implementation 'org.apache.poi:poi-ooxml:5.4.1'
```

**File:** `build.gradle`:55-57

```groovy
    implementation 'io.springfox:springfox-swagger2:2.9.2'
    implementation 'io.springfox:springfox-swagger-ui:3.0.0'
    implementation 'io.springfox:springfox-swagger-common:2.9.2'
```

**File:** `build.gradle`:60-62

```groovy
    implementation 'org.apache.commons:commons-lang3:3.12.0'
    implementation 'org.mongodb:mongodb-driver-reactivestreams'
    implementation 'commons-io:commons-io:2.18.0'
```

**File:** `build.gradle`:63-65

```groovy
    implementation 'org.springframework.security:spring-security-crypto:6.4.4'
    implementation 'org.springframework.boot:spring-boot-starter-security'
    implementation 'org.springframework.boot:spring-boot-starter-freemarker'
```

**Fix:**

*Target `build.gradle`:73-75.*

```groovy
dependencies {
    // com.microsoft.graph:microsoft-graph:5.+ and com.azure:azure-identity:1.+ are removed: no class uses them, and their
    // dynamic versions decided which HTTP client library the RestClients picked up at runtime.
    implementation 'org.springdoc:springdoc-openapi-starter-webmvc-ui:2.8.14'
}
```

Removes the two dynamic, unused declarations. No source file imports or references Microsoft Graph or Azure Identity types. azure-identity is today the only path that puts reactor-netty on the classpath, and RestClient (and the configurable request factory, which uses the same detection order) picks its HTTP client from the classpath. Removing it moves the three outbound clients from the Reactor Netty client to the JDK HTTP client: without configured timeouts they lose the Reactor client's built-in response timeout, and protocol negotiation can differ. So the removal ships after the configurable timeouts exist and only once the deployment sets connect and read timeouts for all three clients, with owner sign-off. Compare the runtime classpath before and after: only the Azure, Microsoft Graph and reactor-netty trees should disappear.

*Target `build.gradle`:55-57.*

```groovy
dependencies {
    implementation 'org.springframework.boot:spring-boot-starter-actuator'
    // The three io.springfox declarations are removed; springdoc-openapi serves the API documentation.
    implementation 'org.projectlombok:lombok:1.18.24'
    annotationProcessor 'org.projectlombok:lombok:1.18.24'
}
```

Removes the springfox 2.9.2/3.0.0 declarations, which target Spring Boot 2 and sit beside springdoc. No class imports springfox or its swagger annotations and nothing enables a springfox Docket, so the only visible effect is that the unused springfox UI web jar is no longer served; the springdoc UI and the OpenAPI document are unchanged.

*Target `build.gradle`:60-62.*

```groovy
dependencies {
    // Focused edit: the earlier 'org.apache.commons:commons-lang3:3.14.0' declaration stays where it is and becomes the only one.
    annotationProcessor 'org.projectlombok:lombok:1.18.24'
    // The second commons-lang3 declaration (3.12.0), which stood on this line, is deleted.
    implementation 'org.mongodb:mongodb-driver-reactivestreams'
    implementation 'commons-io:commons-io:2.18.0'
}
```

Removes the duplicate commons-lang3 declaration so only 3.14.0 is declared. The only use is StringUtils in DataCompareService, whose API is unchanged between these versions.

*Target `build.gradle`:63-65.*

```groovy
dependencies {
    // Version comes from the Spring Boot dependency management, like the other Spring Security modules.
    implementation 'org.springframework.security:spring-security-crypto'
    implementation 'org.springframework.boot:spring-boot-starter-security'
}
```

Drops the explicit 6.4.4 version so spring-security-crypto follows the Spring Boot dependency management like the spring-security-core, web and config modules that the security starter brings in. This keeps all Spring Security modules on one patch version of the same minor line; the BCrypt hash format used for stored passwords is unchanged, which the alignment test checks.

*Target `build.gradle`:45-49.*

```groovy
dependencies {
    implementation 'com.ibm.db2:jcc:11.5.9.0'
    // Version comes from the Spring Boot dependency management (kafka.version).
    implementation 'org.apache.kafka:kafka-clients'
    implementation 'org.apache.poi:poi-ooxml:5.4.1'
}
```

Drops the explicit 3.7.0 version so kafka-clients follows the Spring Boot dependency management. Run the client defaults test on the current version first (baseline), then after the change; it pins every consumer and admin default the code relies on without setting it. Settings the code sets explicitly (offset reset, auto commit, fetch sizes, timeouts, security protocol) are unaffected by defaults.

**Notes:** Removing `azure-identity` switches the three RestClients from Reactor Netty to the JDK HTTP client, which loses its built-in response timeout unless configured timeouts are set. A kafka-clients version change can alter protocol handling and metrics, so run a non-production smoke test against a regional cluster first. Undo by restoring the removed or pinned declarations.

**MSFT Reference:** [Release engineering and continuous integration (Well-Architected)](https://learn.microsoft.com/azure/well-architected/operational-excellence/release-engineering-continuous-integration)

[Back to Top](#table-of-contents)

# 4. Repository and IaC Evidence Gap Analysis

## Available to review

| Repository-visible configuration | Current evidence | Application resiliency interpretation | Related findings |
|---|---|---|---|
| `application.yml` management block and probe settings | Probes enabled only through the deprecated `management.health.probes.enabled` key; liveness group is `livenessState` only and readiness group `readinessState` only; no startup group; health detail, disk-space, and status-mapping keys sit under a prefix that never binds, so details stay hidden and DOWN and OUT_OF_SERVICE map to 503 | Liveness correctly excludes dependencies, but readiness stays UP when MongoDB is unreachable, and the declared health detail and status mapping never apply | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready), [P2-011](#p2-011-declared-health-session-and-email-switch-keys-never-bind-or-are-never-read-and-bound-configuration-is-not-validated) |
| Aggregate health contributors and health check bounds | MongoDB (both databases), mail, and Db2 (only when enabled) contribute only to the aggregate health endpoint; no custom health indicator; Kafka consumers, the admin client, and the three outbound services have no contributor; checks run on request threads, and the MongoDB check is bounded only by the 30-second server selection with no read limit | Keeping Kafka and outbound HTTP out of readiness suits this application, but no dependency signal reaches traffic eligibility and a hung MongoDB check can hold a request thread | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready), [P2-002](#p2-002-mongodb-operations-have-no-socket-read-operation-or-query-time-limit-and-configuration-cannot-add-one) |
| Startup gating: `AttributeMappingService` and the audit-collection startup runners | The two startup runners finish before the application accepts traffic; the warm-up thread and Kafka catch-up do not gate readiness; the attribute mapping loads once at bean creation and swallows failures | Startup tolerates a MongoDB outage, but a pod that starts during one serves empty mappings while ready until it is restarted | [P1-004](#p1-004-the-attribute-mapping-is-loaded-once-at-startup-and-stays-empty-for-the-life-of-the-pod-after-a-mongodb-failure) |
| Shutdown behavior: absent shutdown keys, `KafkaMessageCountService.stopConsumers`, and long request work | Graceful shutdown with a 30-second shutdown phase applies as the framework default and readiness is withdrawn at context close; 30-minute waits, 1000-message email loops, and seven-day topic scans never check for shutdown | Requests still running when the drain ends are cut, and partial email exports leave no record | [P1-002](#p1-002-long-running-synchronous-request-work-exceeds-the-30-s-graceful-shutdown-phase-and-has-no-termination-behavior), [P2-003](#p2-003-mutating-operations-and-external-side-effects-carry-no-operation-identity-or-send-record) |
| Management endpoints and health-like business endpoints | health, info, metrics, and prometheus exposed under `/management` on the application port and open to all callers, with health details hidden; `GET /api/v1/golden-records/health` returns a static UP map and `GET /test` a constant string | No sensitive endpoint is exposed, but the business health endpoints check no dependency and would report UP during a MongoDB outage if anything probed them | [P2-009](#p2-009-state-changing-and-administrative-apis-require-no-authentication) |
| Kafka processing signals and telemetry | Consumer failures logged at WARN and restarted without limit; outages after catch-up produce no log; no Kafka health contributor, lag metric, or custom meter; no Prometheus meter registry; no region tag, correlation id, or MongoDB command metrics | A stopped statistics consumer or an incident in one region cannot be detected or attributed | [P2-004](#p2-004-kafka-consumer-failure-lag-and-staleness-produce-no-health-metric-or-alertable-signal), [P2-005](#p2-005-telemetry-has-no-region-identity-mongodb-command-metrics-or-propagated-correlation) |
| MongoDB client settings and write paths | Both clients created from a connection string with driver defaults and no socket-read limit; default write and read concerns; whole-document replaces and read-checked uniqueness | Writes can be rolled back after an election, and concurrent writers overwrite each other | [P1-003](#p1-003-mongodb-write-concern-read-concern-and-read-your-writes-sessions-are-left-to-defaults-contrary-to-the-approved-atlas-consistency-contract), [P2-002](#p2-002-mongodb-operations-have-no-socket-read-operation-or-query-time-limit-and-configuration-cannot-add-one), [P2-007](#p2-007-concurrent-updates-have-no-optimistic-concurrency-whole-document-replaces-read-then-write-upgrades-and-read-checked-uniqueness) |
| Outbound clients and dependency isolation | Three RestClients without explicit timeouts; token request inside a synchronized method; no bulkhead or breaker | A slow dependency stalls request threads across unrelated APIs | [P1-001](#p1-001-dependency-work-runs-on-tomcat-request-threads-with-no-bulkhead-concurrency-limit-or-circuit-breaker), [P2-001](#p2-001-outbound-restclient-calls-have-no-explicit-deadline-no-transient-failure-retry-and-no-token-invalidation-on-401) |
| In-memory result sets and collections | Unbounded full-collection reads; scan results, the seven-day item list, and four response caches grow without bounds | Large requests and long-lived in-memory collections can exhaust the heap | [P1-005](#p1-005-unbounded-mongodb-result-sets-and-in-memory-collections-can-exhaust-the-heap) |
| Operation identity, credentials, access control, and session data | No operation identity or send record on creates, remote calls, and emails; credentials in the example configuration, a script, and test configuration; API and management paths open without authentication; whole user profile stored in the session | Repeats duplicate effects, credentials are exposed to repository readers, and anyone reaching the service can change data | [P2-003](#p2-003-mutating-operations-and-external-side-effects-carry-no-operation-identity-or-send-record), [P2-008](#p2-008-credentials-are-committed-in-repository-files-including-mongodb-passwords-in-the-packaged-example-configuration), [P2-009](#p2-009-state-changing-and-administrative-apis-require-no-authentication), [P2-010](#p2-010-the-whole-userprofile-including-the-password-field-is-stored-in-the-mongodb-session-store) |
| Configuration contract, `build.gradle`, and the test suite | Unbound session-store and email-switch keys; unvalidated configuration classes; dynamic Azure and Graph versions; Kafka, Spring Security, and Swagger pins outside the Spring Boot line; no Java test class; coverage and analysis exclusions | Declared behavior differs from effective behavior, library moves can change client behavior, and no failure, readiness, or shutdown behavior is tested | [P2-006](#p2-006-no-automated-test-exists-so-timeout-health-transition-shutdown-replay-atlas-election-and-regional-behavior-is-unverified), [P2-011](#p2-011-declared-health-session-and-email-switch-keys-never-bind-or-are-never-read-and-bound-configuration-is-not-validated), [P2-012](#p2-012-dynamic-and-off-bom-dependency-versions-can-change-runtime-behavior-without-any-regression-test) |
| `Dockerfile`, `run.sh`, `.github/workflows/`, `Actionsfile/`, and `Scripts/deploy_status_check.sh` | Present in the repository but outside the assessed areas; none contains a liveness, readiness, or startup probe, a termination grace period, or a preStop setting | Container entrypoint and signal handling, JVM flags, telemetry agents, pipelines, and per-environment deployment parameters were not reviewed | — |

## Not available or externally owned

| External evidence or configuration | Needed to validate | Related findings or assumptions |
|---|---|---|
| Kubernetes liveness, readiness, and startup probe paths, thresholds, and timeouts per region, and whether any probe or gateway uses the aggregate or business health endpoints | That probes target the liveness and readiness group paths and that the readiness timeout covers the database check bound | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready), [P2-011](#p2-011-declared-health-session-and-email-switch-keys-never-bind-or-are-never-read-and-bound-configuration-is-not-validated) |
| Pod termination grace period and preStop hook per region | That the shutdown drain fits the termination budget | [P1-002](#p1-002-long-running-synchronous-request-work-exceeds-the-30-s-graceful-shutdown-phase-and-has-no-termination-behavior) |
| Container entrypoint and termination signal delivery to the JVM | That graceful shutdown runs at all when a pod is terminated | [P1-002](#p1-002-long-running-synchronous-request-work-exceeds-the-30-s-graceful-shutdown-phase-and-has-no-termination-behavior) |
| Ingress, gateway, and mesh reachability of management and API paths per region | Who can reach the open management and state-changing endpoints | [P2-009](#p2-009-state-changing-and-administrative-apis-require-no-authentication) |
| Per-environment value of `SIMS_DB2_ENABLED` | Whether the Db2 health contributor exists and joins the readiness group | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready) |
| Deployed Atlas zones, shards, electable nodes, quorum, and regional failover behavior | One writable primary per shard and the effect of elections on readiness and writes | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready), [P1-003](#p1-003-mongodb-write-concern-read-concern-and-read-your-writes-sessions-are-left-to-defaults-contrary-to-the-approved-atlas-consistency-contract) |
| Atlas cluster-wide default write and read concerns, deployed indexes, and other writers of shared collections | Durability today, unique index creation, and how often whole-document replaces conflict | [P1-003](#p1-003-mongodb-write-concern-read-concern-and-read-your-writes-sessions-are-left-to-defaults-contrary-to-the-approved-atlas-consistency-contract), [P2-007](#p2-007-concurrent-updates-have-no-optimistic-concurrency-whole-document-replaces-read-then-write-upgrades-and-read-checked-uniqueness) |
| Whether the MEITEM source database belongs to the Global Cluster | Consistency settings for the source database | [P1-003](#p1-003-mongodb-write-concern-read-concern-and-read-your-writes-sessions-are-left-to-defaults-contrary-to-the-approved-atlas-consistency-contract) |
| Whether the remote publish and enrichment operations deduplicate repeated requests | Whether forwarding an operation key prevents duplicate remote effects | [P2-003](#p2-003-mutating-operations-and-external-side-effects-carry-no-operation-identity-or-send-record) |
| Resolved runtime classpath, including the dynamic Azure and Graph versions, and the HTTP client it selects | Which default timeouts apply to the outbound clients today | [P2-001](#p2-001-outbound-restclient-calls-have-no-explicit-deadline-no-transient-failure-retry-and-no-token-invalidation-on-401), [P2-012](#p2-012-dynamic-and-off-bom-dependency-versions-can-change-runtime-behavior-without-any-regression-test) |
| Token lifetime, rate limits, and response fields of the enrichment token endpoint, and mail relay limits | Token refresh behavior and email batch sizing | [P1-001](#p1-001-dependency-work-runs-on-tomcat-request-threads-with-no-bulkhead-concurrency-limit-or-circuit-breaker), [P2-001](#p2-001-outbound-restclient-calls-have-no-explicit-deadline-no-transient-failure-retry-and-no-token-invalidation-on-401) |
| Container CPU and memory limits, JVM version and flags, telemetry agent attachment, and replica count per region | Pool sizes, heap headroom for large reads, total load on Kafka and the mail relay, and agent-added telemetry | [P1-001](#p1-001-dependency-work-runs-on-tomcat-request-threads-with-no-bulkhead-concurrency-limit-or-circuit-breaker), [P1-005](#p1-005-unbounded-mongodb-result-sets-and-in-memory-collections-can-exhaust-the-heap), [P2-005](#p2-005-telemetry-has-no-region-identity-mongodb-command-metrics-or-propagated-correlation) |
| Rotation of the committed database credentials | That the removed credentials can no longer be used | [P2-008](#p2-008-credentials-are-committed-in-repository-files-including-mongodb-passwords-in-the-packaged-example-configuration) |

Absence of this evidence is an open validation item, not infrastructure noncompliance.

[Back to Top](#table-of-contents)

# 5. Full Finding Matrix

| ID | Priority | Category | Finding | Remediated with |
|---|---|---|---|---|
| [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready) | P0 | Health Probes / GLB Readiness | Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready | — |
| [P1-001](#p1-001-dependency-work-runs-on-tomcat-request-threads-with-no-bulkhead-concurrency-limit-or-circuit-breaker) | P1 | Resilience Patterns / Connection Management | Dependency work runs on Tomcat request threads with no bulkhead, concurrency limit or circuit breaker | — |
| [P1-002](#p1-002-long-running-synchronous-request-work-exceeds-the-30-s-graceful-shutdown-phase-and-has-no-termination-behavior) | P1 | Graceful Shutdown / Work Draining | Long-running synchronous request work exceeds the 30 s graceful shutdown phase and has no termination behavior | — |
| [P1-003](#p1-003-mongodb-write-concern-read-concern-and-read-your-writes-sessions-are-left-to-defaults-contrary-to-the-approved-atlas-consistency-contract) | P1 | Data Integrity / Idempotency | MongoDB write concern, read concern and read-your-writes sessions are left to defaults, contrary to the approved Atlas consistency contract | — |
| [P1-004](#p1-004-the-attribute-mapping-is-loaded-once-at-startup-and-stays-empty-for-the-life-of-the-pod-after-a-mongodb-failure) | P1 | Caching / State Consistency | The attribute mapping is loaded once at startup and stays empty for the life of the pod after a MongoDB failure | — |
| [P1-005](#p1-005-unbounded-mongodb-result-sets-and-in-memory-collections-can-exhaust-the-heap) | P1 | Resource Management / Memory Bounds | Unbounded MongoDB result sets and in-memory collections can exhaust the heap | — |
| [P2-001](#p2-001-outbound-restclient-calls-have-no-explicit-deadline-no-transient-failure-retry-and-no-token-invalidation-on-401) | P2 | Resilience Patterns / Connection Management | Outbound RestClient calls have no explicit deadline, no transient-failure retry and no token invalidation on 401 | — |
| [P2-002](#p2-002-mongodb-operations-have-no-socket-read-operation-or-query-time-limit-and-configuration-cannot-add-one) | P2 | Resilience Patterns / Connection Management | MongoDB operations have no socket-read, operation or query time limit, and configuration cannot add one | — |
| [P2-003](#p2-003-mutating-operations-and-external-side-effects-carry-no-operation-identity-or-send-record) | P2 | Data Integrity / Idempotency | Mutating operations and external side effects carry no operation identity or send record | — |
| [P2-004](#p2-004-kafka-consumer-failure-lag-and-staleness-produce-no-health-metric-or-alertable-signal) | P2 | Observability | Kafka consumer failure, lag and staleness produce no health, metric or alertable signal | — |
| [P2-005](#p2-005-telemetry-has-no-region-identity-mongodb-command-metrics-or-propagated-correlation) | P2 | Observability | Telemetry has no region identity, MongoDB command metrics or propagated correlation | — |
| [P2-006](#p2-006-no-automated-test-exists-so-timeout-health-transition-shutdown-replay-atlas-election-and-regional-behavior-is-unverified) | P2 | Testing / Failure Verification | No automated test exists, so timeout, health transition, shutdown, replay, Atlas election and regional behavior is unverified | — |
| [P2-007](#p2-007-concurrent-updates-have-no-optimistic-concurrency-whole-document-replaces-read-then-write-upgrades-and-read-checked-uniqueness) | P2 | Data Integrity / Concurrency Control | Concurrent updates have no optimistic concurrency: whole-document replaces, read-then-write upgrades and read-checked uniqueness | — |
| [P2-008](#p2-008-credentials-are-committed-in-repository-files-including-mongodb-passwords-in-the-packaged-example-configuration) | P2 | Security / Configuration Hygiene | Credentials are committed in repository files, including MongoDB passwords in the packaged example configuration | — |
| [P2-009](#p2-009-state-changing-and-administrative-apis-require-no-authentication) | P2 | Security / Configuration Hygiene | State-changing and administrative APIs require no authentication | — |
| [P2-010](#p2-010-the-whole-userprofile-including-the-password-field-is-stored-in-the-mongodb-session-store) | P2 | Security / Configuration Hygiene | The whole UserProfile, including the password field, is stored in the MongoDB session store | — |
| [P2-011](#p2-011-declared-health-session-and-email-switch-keys-never-bind-or-are-never-read-and-bound-configuration-is-not-validated) | P2 | Config Server / Startup Configuration | Declared health, session and email-switch keys never bind or are never read, and bound configuration is not validated | — |
| [P2-012](#p2-012-dynamic-and-off-bom-dependency-versions-can-change-runtime-behavior-without-any-regression-test) | P2 | Build / Packaging | Dynamic and off-BOM dependency versions can change runtime behavior without any regression test | — |

[Back to Top](#table-of-contents)

# 6. Standards Alignment

Each finding is mapped to the Microsoft guidance that best matches the behavior it addresses. Status reflects the current repository behavior.

| Pattern | Status | Findings |
|---|---|---|
| [Segmentation and exposure control (Well-Architected)](https://learn.microsoft.com/azure/well-architected/security/segmentation) | Misconfigured (state-changing API and management paths are open without authentication) | P2-009 |
| [AKS scheduler and pod lifecycle best practices](https://learn.microsoft.com/azure/aks/operator-best-practices-scheduler) | Misconfigured (long request work outlives the 30-second shutdown phase without observing shutdown, and partial email exports leave no record) | P1-002, P2-003 |
| [Cache-Aside pattern](https://learn.microsoft.com/azure/architecture/patterns/cache-aside) | Misconfigured (scan results, the seven-day item list, and response caches held in memory grow without bounds) | P1-005 |
| [Circuit Breaker pattern](https://learn.microsoft.com/azure/architecture/patterns/circuit-breaker) | Not Implemented | P1-001 |
| [External Configuration Store pattern](https://learn.microsoft.com/azure/architecture/patterns/external-configuration-store) | Misconfigured (declared health and email keys never bind, and configuration classes are not validated) | P2-011 |
| [Failure mode analysis (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/failure-mode-analysis) | Not Implemented | P2-006 |
| [Handle transient faults (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/handle-transient-faults) | Not Implemented | P1-004 |
| [Health Endpoint Monitoring pattern](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring) | Partial (separate liveness and readiness groups exist and liveness depends on no external service, but readiness ignores MongoDB) | P0-001 |
| [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices) | Misconfigured (database credentials are committed in repository files and password data is stored in sessions) | P2-008, P2-010 |
| [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy) | Partial (JVM baseline metrics are exposed, but consumer stalls, region, and correlation are not reported) | P2-004, P2-005 |
| [Release engineering and continuous integration (Well-Architected)](https://learn.microsoft.com/azure/well-architected/operational-excellence/release-engineering-continuous-integration) | Partial (versions are declared, but some are dynamic or outside the Spring Boot line and no test guards them) | P2-012 |
| [Throttling pattern](https://learn.microsoft.com/azure/architecture/patterns/throttling) | Not Implemented | P2-007 |
| [Transient fault handling best practices](https://learn.microsoft.com/azure/architecture/best-practices/transient-faults) | Not Implemented | P2-001 |

[Back to Top](#table-of-contents)
