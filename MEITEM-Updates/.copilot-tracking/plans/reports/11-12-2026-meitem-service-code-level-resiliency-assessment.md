# Code-Level Resiliency Assessment

**MEITEM (Merchandising Item)**

**Assessment Date:** 2026-11-12

**Repo Scope:** meitem-service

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

meitem-service is the MEITEM item setup, maintenance, bulk upload, and approval workflow API for merchants and vendors. It serves REST and GraphQL requests, keeps authoritative item state in MongoDB Atlas, publishes Optiva events to Kafka after item creation, stores images and documents in Azure Blob Storage, calls workflow, vendor, enrichment-gateway, and partner services (DCAT through Azure API Management), and writes item identity data to IBM Db2.

This assessment evaluates whether the application code and configuration are ready for the approved active-active target: West US 2 and West US both serving traffic, MongoDB Atlas Global Cluster zones in which each region owns the records it creates, and an independent Kafka cluster in each region. Health checks and probes received particular attention: of 54 health, probe, shutdown, and traffic-eligibility controls, 20 are not met, 7 are met, 6 need deployment evidence, and 21 do not apply, mainly because readiness ignores MongoDB, termination abandons in-flight and queued work, and failures produce no signal. Kubernetes probe and termination settings, deployment-time configuration values, the role of IBM Db2 for corporate item identity, and the deployed Atlas, Kafka, and gateway topology were not available and were not verified.

- **Stack and runtime:** Java 17 and Spring Boot 3.3.4 servlet web with GraphQL, Spring Data MongoDB, Spring Kafka (producer only), `WebClient` and `RestTemplate` clients, the Azure Storage Blob SDK, and JDBC for IBM Db2, built with Gradle 7.6.1; containers on AKS.
- **Assessment basis:** Application code and application configuration assessed; container build, CI/CD pipelines, deployment configuration, front end, infrastructure as code, and deployed infrastructure not assessed.
- **Coverage:** 1 master and 7 dependency standards, 244 control results (34 compliant, 93 non-compliant, 50 not assessed, 67 not applicable), 24 verified and 0 conditional findings; confirmed dependencies are MongoDB Atlas (primary and secondary databases), Confluent Kafka (producer), Azure Blob Storage, Azure API Management, 19 outbound HTTP services, IBM Db2, and the JVM runtime.
- **Operating scenario:** Kafka independent regional active-active (approved): one Kafka cluster per region with no stretched cluster and both regions processing, where this service only publishes; MongoDB Atlas Global Cluster holds the authoritative item state, with one writable primary per shard in each regional zone and each record owned by the region that creates it. Describes application behavior only; deployed Kafka and Atlas topology was not validated.

## Shared Service Assessment Scope

| Shared service | Repository usage | Assessment scope | Scope owner | Rationale |
|---|---|---|---|---|
| MongoDB Atlas | Used in production code and configuration (primary and secondary databases and a startup migration connection) | In scope | Application architecture | Assessed in this review |
| Confluent Kafka | Used in production code as a producer only; the consumer is present but not started | In scope | Application architecture | Assessed in this review |
| Azure Blob Storage | Used in production code for images, documents, spreadsheets, and reports | In scope | Application architecture | Assessed in this review |
| Azure API Management | Subscription key and token sent on the DCAT image update calls only; API definitions are outside the assessed areas | In scope | Application architecture | Assessed in this review |
| AKS and Istio | Declared runtime platform; no platform or mesh configuration in the assessed areas | In scope | Application architecture | Assessed for controls the repository can demonstrate |
| Azure Application Gateway and global load balancer | Not used in the repository | In scope | Application architecture | No production use observed, so no controls applied |
| IBM Db2 | Used in production code for corporate item identity and legacy synchronization writes | Not declared | Not provided | Not assessed; its role as system of record or synchronization target is unresolved and no assessment standard covers it |
| Azure Key Vault | Not used; secrets come from environment variables | Out of scope | Application architecture | Not used by this service |
| Azure Functions | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Managed Redis | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure SQL | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Cosmos DB | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| DSE Cassandra | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Event Hubs | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Azure Database for PostgreSQL | Not used in the repository | Out of scope | Application architecture | Not used by this service |
| Databricks | Not used in the repository | Out of scope | Data platform team | Assessed separately by the data platform team |
| Elasticsearch | Not used in the repository | Out of scope | Search platform team | Kept for dependency context; controls not evaluated |

## Approved Azure Shared Services Reference Architectures

| Azure Shared Service | Architecture Title | Reference | Approval Status | Version |
|---|---|---|---|---|
| Azure API Management | APIM - Ecommerce Multi-Region Design v5 | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Integration%20Platform/APIM/Design/APIM%20-%20Albertsons%20Multi-Region%20Design%20v5.docx?d=w7f65ea542cc7491687202cfa68599d7b&csf=1&web=1&e=dhPvP3) | Approved (final) | v5 |
| Azure Kubernetes Service (AKS) | Ecommerce Architecture Design - AKS and Istio v1.0 | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Container%20Platform/Design/Albertsons%20Architecture%20Design_AKS%20and%20Istio_v1.0.docx?d=w97c0edfea59d466e80af843958d95c5c&csf=1&web=1&e=7UJSQS) | Approved (final) | v1.0 |
| Azure Storage | Ecommerce Architecture Design - Storage v1.0 | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Database%20Platform/Storage/Albertsons%20Architecture%20Design_Storage_v1.0.docx?d=w97ad6ce3e77348e09a1ee3e676bc3ac0&csf=1&web=1&e=C4SVMy) | Approved (final) | v1.0 |
| Azure Storage Blobs and Files | Architecture Options for Storage Blobs and Azure Files v04 | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Storage/Architecture%20Options%20for%20Storage%20Blobs%20and%20Azure%20Files_v04.docx?d=w5d8203dcf43c41438843a71219ec05d8&csf=1&web=1&e=kTl0dg) | Approved (final) | v04 |
| Kafka | Approved Ecommerce Region Resiliency - Kafka Multi-Region | [Reference](https://rxsafeway.sharepoint.com/:w:/r/sites/Cloud2.0/Shared%20Documents/I11%20Resiliency%20Program/Discovery/Integration%20Platform/Kafka/Approved_Albertsons_RegionResiliency_Kafka-MultiRegion.docx?d=w08142308135244de855f4dab4c49ca2d&csf=1&web=1&e=kueuJ9) | Approved (final) | Not provided |

This table lists the reference architectures applicable to this assessment. A service absent from the table was not evidenced within the enabled assessment domains; its absence does not show that the service is absent from the deployed environment.

## Summary Findings Table

| Priority | Section | Confirmed count | Description |
|---|---|---|---|
| P0 | Resiliency | 5 | Readiness that ignores MongoDB, scheduled jobs and the change stream without regional ownership, no record ownership for the Global Cluster, and non-atomic multi-collection and Blob-plus-metadata writes. |
| P1 | Resiliency | 11 | Unbounded outbound calls, per-request key-set and token loads, no bulkheads, blocking work on shared pools, work lost at termination, retries without operation identity, fire-and-forget and unkeyed Optiva events, failures reported as empty results, no failure signals, and payloads held in memory. |
| P2 | Resiliency | 2 | Telemetry without region identity, database metrics, or correlation, and no tests of timeout, readiness, shutdown, election, or replay behavior. |
| P2 | Non-Resiliency | 6 | Lost-update races, request state shared across requests, credentials and payloads in logs, committed storage credentials, configuration keys that never bind, and library versions outside the Spring Boot line. |
| **Total** |  | **24** |  |

## Illustrative-Code Notice

> **IMPORTANT:** Hard numbers used for retry counts, timeout settings, interval timings, thread-pool sizes, cache duration, health thresholds, and circuit-breaker settings are examples unless the authoritative plan identifies an approved value. These values must be externally configurable and coordinated with application, mesh, gateway, and load-balancer budgets. All code snippets are illustrative proposals, not applied or prescriptive patches.

[Back to Top](#table-of-contents)

# 2. Resiliency-Focused Recommendations

## P0 — Critical Resiliency Risks (5)

### Health Probes / GLB Readiness

#### P0-001: Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready

**Priority: P0 - Critical Resiliency Risks**

**Resiliency Related:** Yes

**Issue:** Readiness and liveness groups contain only framework availability state, so readiness stays UP while the pod cannot select a MongoDB server.

**What does this solve:** When a pod or region loses MongoDB server selection its readiness turns DOWN, so traffic shifts to pods that can serve, while liveness never restarts pods because of MongoDB.

**Resiliency Impact:** When a pod or region cannot reach any MongoDB server, for example after quorum loss or a regional partition, its pods stay ready and keep receiving item traffic they cannot serve instead of shifting it to the healthy region.

**Recommended Fix:** Add a `mongoReadiness` health contributor that pings the primary item database on its own small client with deployment-valued server-selection, connect, and read timeouts; declare readiness as `readinessState` plus `mongoReadiness` and liveness as `livenessState` only, and move probe activation to the documented key.

**File:** `src/main/resources/application.yml`:23-24

```yaml
    probes:
      enabled: true
```

**File:** `src/main/resources/application.yml`:12-16

```yaml
  endpoints:
    web:
      exposure:
        include: [ 'health', 'info', 'prometheus', 'metrics' ]
      base-path: /management
```

**File:** `src/main/java/com/albertsons/meitem/configuration/MongoConfig.java`:51-69

```java
    @Primary
    @Bean
    public MongoClient mongoClient() {
        String connectionString = urlPrefix + username + ":" + password + "@" + mongoDbHost;
        return MongoClients.create(new ConnectionString(connectionString));
    }

    //For primary mongo client  template
    @Primary
    @Bean (name = "mongoTemplate")
    public MongoTemplate mongoTemplate() {
        MongoTemplate mongoTemplate = new MongoTemplate(mongoClient(), mongoDbName);
        MappingMongoConverter converter = (MappingMongoConverter) mongoTemplate.getConverter();
        mongoTemplate.setSessionSynchronization(SessionSynchronization.ALWAYS);
        converter.setMapKeyDotReplacement(".");
        converter.setCustomConversions(customConversions());
        converter.afterPropertiesSet();
        return mongoTemplate;
    }
```

**File:** `src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java`:48-65

```java
    @Bean(name = "mongoClientSecondary")
    public MongoClient mongoClientSecondary() {
        StringBuilder connectionStringBuilder = new StringBuilder();
        connectionStringBuilder.append(urlPrefix).append(username).append(":").append(password).append("@").append(mongoDbHost);
        String connectionString = connectionStringBuilder.toString();
        return MongoClients.create(new ConnectionString(connectionString));
    }
    // For secondary mongo client  template
    @Bean(name = "mongoTemplateSecondary")
    public MongoTemplate mongoTemplateSecondary() {
        MongoTemplate mongoTemplateSec = new MongoTemplate(mongoClientSecondary(), mongoDbName);
        MappingMongoConverter converter = (MappingMongoConverter) mongoTemplateSec.getConverter();
        mongoTemplateSec.setSessionSynchronization(SessionSynchronization.ALWAYS);
        converter.setMapKeyDotReplacement(".");
        converter.setCustomConversions(customConversionsSecondary());
        converter.afterPropertiesSet();
        return mongoTemplateSec;
    }
```

**File:** `src/main/resources/application.yml`:19-20

```yaml
    db:
      enabled: false
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/observability/MongoReadinessHealthIndicator.java` (new file).*

```java
package com.albertsons.meitem.observability;

import com.mongodb.ConnectionString;
import com.mongodb.MongoClientSettings;
import com.mongodb.ReadPreference;
import com.mongodb.client.MongoClient;
import com.mongodb.client.MongoClients;
import lombok.extern.slf4j.Slf4j;
import org.bson.Document;
import org.springframework.beans.factory.DisposableBean;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.HealthIndicator;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.stereotype.Component;
import org.springframework.util.StringUtils;

import java.time.Duration;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.ReentrantLock;
import java.util.stream.Stream;

/**
 * Readiness contributor "mongoReadiness": can the driver select a MongoDB server for the primary item database?
 * It owns a separate client (not a Spring bean), so the check is bounded without changing the business client
 * timeouts and without making Spring Boot's MongoDB auto-configuration back off. Until all three
 * meitem.health.mongo timeouts are set it reports UNKNOWN, which leaves readiness exactly as it is today.
 */
@Slf4j
@Component
public class MongoReadinessHealthIndicator implements HealthIndicator, DisposableBean {

    private static final Document PING = new Document("ping", 1);

    private final MongoClient client;
    private final String databaseName;
    private final ReentrantLock inFlight = new ReentrantLock();
    private volatile Health lastResult = Health.down().withDetail("reason", "no completed check").build();

    @Autowired
    public MongoReadinessHealthIndicator(@Value("${mongodb.primary.urlPrefix:}") String urlPrefix,
                                         @Value("${mongodb.primary.username:}") String username,
                                         @Value("${mongodb.primary.password:}") String password,
                                         @Value("${mongodb.primary.host:}") String mongoDbHost,
                                         @Value("${mongodb.primary.name:}") String databaseName,
                                         @Value("${meitem.health.mongo.server-selection-timeout:}") String serverSelectionTimeout,
                                         @Value("${meitem.health.mongo.connect-timeout:}") String connectTimeout,
                                         @Value("${meitem.health.mongo.read-timeout:}") String readTimeout) {
        // Same connection string as the primary business client in MongoConfig.mongoClient().
        this(createClient(urlPrefix + username + ":" + password + "@" + mongoDbHost,
                serverSelectionTimeout, connectTimeout, readTimeout), databaseName);
    }

    MongoReadinessHealthIndicator(MongoClient client, String databaseName) {
        this.client = client;
        this.databaseName = databaseName;
    }

    static MongoClient createClient(String connectionString, String serverSelectionTimeout,
                                    String connectTimeout, String readTimeout) {
        long configured = Stream.of(serverSelectionTimeout, connectTimeout, readTimeout).filter(StringUtils::hasText).count();
        if (configured == 0) {
            log.info("MongoDB readiness check is not configured; readiness does not include MongoDB");
            return null;
        }
        if (configured != 3) {
            throw new IllegalStateException(
                    "meitem.health.mongo.server-selection-timeout, connect-timeout and read-timeout must be set together");
        }
        Duration selection = DurationStyle.detectAndParse(serverSelectionTimeout.trim());
        Duration connect = DurationStyle.detectAndParse(connectTimeout.trim());
        Duration read = DurationStyle.detectAndParse(readTimeout.trim());
        MongoClientSettings settings = MongoClientSettings.builder()
                .applyConnectionString(new ConnectionString(connectionString))
                .applyToClusterSettings(cluster -> cluster.serverSelectionTimeout(selection.toMillis(), TimeUnit.MILLISECONDS))
                .applyToSocketSettings(socket -> socket
                        .connectTimeout((int) connect.toMillis(), TimeUnit.MILLISECONDS)
                        .readTimeout((int) read.toMillis(), TimeUnit.MILLISECONDS))
                .build();
        return MongoClients.create(settings);
    }

    @Override
    public Health health() {
        if (client == null) {
            return Health.unknown().withDetail("reason", "not configured").build();
        }
        if (!inFlight.tryLock()) {
            // A check is already running and its driver timeouts bound it; answer with the last result.
            return lastResult;
        }
        try {
            // nearest: any reachable server answers, so one zone without a primary does not fail every pod.
            client.getDatabase(databaseName).runCommand(PING, ReadPreference.nearest());
            lastResult = Health.up().build();
        } catch (RuntimeException e) {
            lastResult = Health.down().withDetail("error", e.getClass().getSimpleName()).build();
        } finally {
            inFlight.unlock();
        }
        return lastResult;
    }

    @Override
    public void destroy() {
        if (client != null) {
            client.close();
        }
    }
}
```

Adds a readiness contributor named mongoReadiness that pings the primary item database on its own client with deployment-valued server-selection, connect and read timeouts. The ping uses the nearest read preference, so it succeeds when the driver can select any server through topology discovery; losing one zone primary alone does not make every pod unready. Each check is bounded by the driver timeouts and only one check runs at a time (concurrent probes get the last result), so no threads pile up and the next probe after MongoDB returns reports UP without a restart. The client is not a Spring bean, so Spring Boot's MongoDB auto-configuration and the business templates are unchanged, and it is closed on shutdown. Until all three timeouts are set the contributor reports UNKNOWN, which keeps readiness as it is today; setting only some of them fails startup with a clear message. The secondary configuration database is deliberately not checked: it uses the same MongoDB host, so server-selection loss is already visible through the primary check, and a credential problem that affects only the secondary would withdraw every pod in every region at once.

*Target `src/main/resources/application.yml`:23-24.*

```yaml
management:
  health:
    # show-details and status.http-mapping are not touched here; they stay until the configuration clean-up removes them.
    db:
      enabled: false
    diskspace:
      enabled: false
    # probes.enabled is removed from this mapping; it moves to management.endpoint.health.probes.enabled below.
  endpoint:
    health:
      # A show-details key that the configuration clean-up has already stated here stays next to the keys below.
      probes:
        enabled: true
      group:
        liveness:
          include: livenessState
        readiness:
          include: readinessState,mongoReadiness
meitem:
  health:
    mongo:
      server-selection-timeout: ${MEITEM_HEALTH_MONGO_SERVER_SELECTION_TIMEOUT:}
      connect-timeout: ${MEITEM_HEALTH_MONGO_CONNECT_TIMEOUT:}
      read-timeout: ${MEITEM_HEALTH_MONGO_READ_TIMEOUT:}
```

Defines the probe groups explicitly: liveness contains only livenessState, so no dependency can ever restart a pod, and readiness contains readinessState plus the MongoDB readiness check. The probes switch moves from the deprecated management.health.probes.enabled alias to management.endpoint.health.probes.enabled; Spring Boot reads both, so the effective behavior is the same, and the alias is expected to be removed in a later Spring Boot version. The readiness group names a contributor that always exists (it reports UNKNOWN while unconfigured), because Spring Boot fails startup when a group includes a missing contributor. The three meitem.health.mongo keys default to blank, which keeps the check off; the deployment sets them to turn readiness participation on. Merge guidance: the configuration clean-up fix edits the same management block, and this edit leaves its keys alone: show-details and status.http-mapping stay under management.health until that fix removes them, and a show-details key it has already stated under management.endpoint.health stays next to the probe keys. One management.endpoint.health mapping therefore holds both sets of keys in either order and with either fix alone. The meitem.health block goes under the existing meitem mapping.

**Notes:** If the deployed readiness probe timeout is shorter than the check's combined server-selection, connect, and read bounds, every probe fails, so derive the probe timeout from those values. A credential failure of the primary database user makes every pod in both regions unready at once. Undo by unsetting the three `MEITEM_HEALTH_MONGO_*` values; the check then reports UNKNOWN and readiness behaves as today.

**MSFT Reference:** [Health Endpoint Monitoring pattern](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring)

### Scheduled Jobs / Workload Ownership

#### P0-002: Stale-lock jobs, the attribute status job and the attribute change stream run in every pod of both regions without ownership, and lock cleanup overwrites whole documents

**Priority: P0 - Critical Resiliency Risks**

**Resiliency Related:** Yes

**Issue:** The stale-lock jobs, the attribute status job, and the change stream run in every pod of both regions, and lock cleanup saves whole stale documents.

**What does this solve:** Stale-lock cleanup can no longer erase a newly acquired lock or a user's draft edits, scheduled jobs gain one switch to run under a single owner, and change-stream failures become visible.

**Resiliency Impact:** With both regions active, every pod fires the lock jobs together; a job that saves a document loaded before the user re-acquired the lock or edited it erases that work, and missed change-stream events are lost.

**Recommended Fix:** Release stale locks with a conditional update that unsets only the lock while it is still older than the cut-off; route cron entry points through a `ScheduledJobGuard` (every instance by default, a MongoDB lease once agreed); give the change stream a start switch, error handler, and failure signal.

**File:** `src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java`:156-175

```java
    @Override
    @Scheduled(cron = "${item.lock.cron-expression}")
    public void removeStaleLock() {

        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);
        List<ItemTransientModel> staleLockItems = itemTransientRepository.findStaleItems(cutOffTime);
        staleLockItems.forEach(item -> {
            item.setLock(null);
            itemTransientRepository.save(item);
        });
    }
    @Override
    @Scheduled(cron = "${item.lock.cron-expression}")
    public void removeStaleLockForCicCreated() {

        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);
        List<ItemOverviewModel> staleLockItems = createItemOverviewRepository.findStaleItems(cutOffTime);
        staleLockItems.forEach(item -> {
            item.setLock(null);
            createItemOverviewRepository.save(item);
```

**File:** `src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java`:156-177

```java
    @Override
    @Scheduled(cron = "${item.lock.cron-expression}")
    public void removeStaleLock() {

        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);
        List<ItemTransientModel> staleLockItems = itemTransientRepository.findStaleItems(cutOffTime);
        staleLockItems.forEach(item -> {
            item.setLock(null);
            itemTransientRepository.save(item);
        });
    }
    @Override
    @Scheduled(cron = "${item.lock.cron-expression}")
    public void removeStaleLockForCicCreated() {

        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);
        List<ItemOverviewModel> staleLockItems = createItemOverviewRepository.findStaleItems(cutOffTime);
        staleLockItems.forEach(item -> {
            item.setLock(null);
            createItemOverviewRepository.save(item);
        });
    }
```

**File:** `src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java`:48-49

```java
    @Query(value = "{'lock.lockDate': {$lt: ?0}}")
    List<ItemTransientModel> findStaleItems(ZonedDateTime cutOffTime);
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java`:654-677

```java
    @Override
    public void updateAttributeStatus(String attributeId) {

        log.info("Updating Attributes Status on:" + new Date());
        List<Criteria> criteria = new ArrayList<>();
        Query query = new Query();
        if(!attributeId.isEmpty())
            criteria.add(Criteria.where("attributeId").is(attributeId));

        criteria.add(Criteria.where(ATTRIBUTE_EFFECTIVEDATE).exists(true));
        criteria.add(Criteria.where(ATTRIBUTE_EFFECTIVEDATE).lte(new Date()));
        criteria.add(Criteria.where(STATUS).is("SCHD"));
        query.addCriteria(new Criteria().andOperator(criteria.toArray(new Criteria[criteria.size()])));
        Update update = new Update();
        update.set(STATUS,"ACTV");
        UpdateResult updateResult = mongoTemplate.updateMulti(query,update,AttributeModel.class);
        log.info("Updated Attributes Count:" + updateResult);
    }
    /*
        Updating Attribute Status from SCHD to ACTV on a daily basis based on effectiveDate
     */
    @Scheduled(cron = "0 0/8 * * * *")
    public void updateAttributeStatus(){
        updateAttributeStatus("");
```

**File:** `src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java`:21-38

```java
    @Bean
    MessageListenerContainer messageListenerContainer(MongoTemplate template, DocumnetMessageListener documnetMessageListener) {
        Executor executor = Executors.newSingleThreadExecutor();
        MessageListenerContainer messageListenerContainer = new DefaultMessageListenerContainer(template, executor) {
            @Override
            public boolean isAutoStartup() {
                return true;
            }
        };

        ChangeStreamRequest<Document> request = ChangeStreamRequest.builder(documnetMessageListener)
                .collection("attribute")
                .filter(newAggregation(match(where("operationType").in("insert", "update", "replace"))))
                .fullDocumentLookup(FullDocument.UPDATE_LOOKUP)
                .build();
        messageListenerContainer.register(request, Document.class);

        return messageListenerContainer;
```

**File:** `src/main/java/com/albertsons/meitem/service/streams/DocumnetMessageListener.java`:28-51

```java
    public void onMessage(Message<ChangeStreamDocument<Document>, Document> message) {
        System.out.println("receive message: " + message);
        ChangeStreamDocument<Document> changeStreamDocument = message.getRaw();
        if (null != changeStreamDocument) {
            // Update Attribute Status for update action
            if (null != message.getRaw() && ObjectUtils.isNotEmpty(message.getRaw()) && Objects.requireNonNull(message.getRaw()).getOperationTypeString().equalsIgnoreCase("update") && Objects.requireNonNull(
                    Objects.requireNonNull(changeStreamDocument.getUpdateDescription()).getUpdatedFields())
                .containsKey("attribute.effectiveDate")) {
                String attributeId = changeStreamDocument.getFullDocument().getString("attributeId");
                attributeService.updateAttributeStatus(attributeId);

            }
            // Update Attribute Status for replace action
            if (ObjectUtils.isNotEmpty(message.getRaw()) && Objects.requireNonNull(message.getRaw()).getOperationTypeString().equalsIgnoreCase("replace")) {
                Document attributeDocument = changeStreamDocument.getFullDocument();
                String status = attributeDocument.getString("status");
                if (status.equalsIgnoreCase("SCHD")) {
                    String attributeId = changeStreamDocument.getFullDocument().getString("attributeId");
                    attributeService.updateAttributeStatus(attributeId);
                }
            }
        }
        log.info("Received Message in collection: {},message raw: {}, message body:{}",
                message.getProperties().getCollectionName(), message.getRaw(), message.getBody());
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/scheduling/ScheduledJobGuard.java` (new file).*

```java
package com.albertsons.meitem.scheduling;

@FunctionalInterface
public interface ScheduledJobGuard {

    /** Every instance runs every trigger, which is how scheduled jobs behave without an ownership mechanism. */
    ScheduledJobGuard EVERY_INSTANCE = (jobName, work) -> {
        work.run();
        return true;
    };

    /** Runs the work when this instance owns the job for the current trigger; returns false when the run was skipped. */
    boolean runIfOwner(String jobName, Runnable work);
}
```

A technology-neutral ownership contract for scheduled work. The built-in every-instance guard runs the work on every instance, exactly as the jobs run today, so callers can route their scheduled entry points through the guard without any behavior change; a lease-based guard can later be selected by configuration.

*Target `src/main/java/com/albertsons/meitem/scheduling/SchedulingOwnershipConfig.java` (new file).*

```java
package com.albertsons.meitem.scheduling;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class SchedulingOwnershipConfig {

    static final String EVERY_INSTANCE = "every-instance";

    @Bean
    public ScheduledJobGuard scheduledJobGuard(@Value("${meitem.scheduling.ownership.mode:every-instance}") String mode) {
        if (EVERY_INSTANCE.equals(mode)) {
            return ScheduledJobGuard.EVERY_INSTANCE;
        }
        throw new IllegalStateException("Unsupported meitem.scheduling.ownership.mode '" + mode + "'; supported value: every-instance");
    }
}
```

Provides the scheduled-job guard from meitem.scheduling.ownership.mode. The only accepted value is every-instance (today's behavior); any other value fails startup instead of silently running every job on every instance.

*Target `src/main/resources/application.yml`.*

```yaml
meitem:
  scheduling:
    ownership:
      mode: ${MEITEM_SCHEDULING_OWNERSHIP_MODE:every-instance}
    attribute-change-stream:
      enabled: ${MEITEM_ATTRIBUTE_CHANGE_STREAM_ENABLED:true}
```

Adds the scheduling block under the existing meitem mapping (after meitem.compliance). Both defaults reproduce today's behavior: every instance runs the scheduled jobs and the attribute change stream starts automatically. Setting the change stream to false on some deployments lets operators run it in fewer instances once ownership is decided.

*Target `src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java`:48-49.*

```java
import org.springframework.data.mongodb.repository.Update;

    @Query(value = "{'lock.lockDate': {$lt: ?0}}")
    List<ItemTransientModel> findStaleItems(ZonedDateTime cutOffTime);

    // The filter is re-evaluated per document at update time, so a lock taken again after the cut-off is never cleared.
    @Query(value = "{'lock.lockDate': {$lt: ?0}}")
    @Update("{'$unset': {'lock': ''}}")
    long releaseStaleLocks(ZonedDateTime cutOffTime);
```

Adds an update method with the same stale-lock filter as findStaleItems. The server removes only the lock field, and only from documents whose lock is still older than the cut-off when the update is applied, so a lock acquired again or a draft edited since the job started is never overwritten. The ZonedDateTime parameter goes through the same custom conversion as the existing query.

*Target `src/main/java/com/albertsons/meitem/repository/mongo/CreateItemOverviewRepository.java`.*

```java
import org.springframework.data.mongodb.repository.Update;

    @Query(value = "{'lock.lockDate': {$lt: ?0}}")
    List<ItemOverviewModel> findStaleItems(ZonedDateTime cutOffTime);

    // The filter is re-evaluated per document at update time, so a lock taken again after the cut-off is never cleared.
    @Query(value = "{'lock.lockDate': {$lt: ?0}}")
    @Update("{'$unset': {'lock': ''}}")
    long releaseStaleLocks(ZonedDateTime cutOffTime);
```

The same conditional stale-lock release for item overview documents, using the existing findStaleItems filter of this repository.

*Target `src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java`:156-175.*

```java
import com.albertsons.meitem.scheduling.ScheduledJobGuard;

    public static final String ITEM_LOCK_CLEANUP_JOB = "item-lock-cleanup";
    public static final String ITEM_OVERVIEW_LOCK_CLEANUP_JOB = "item-overview-lock-cleanup";

    @Autowired(required = false)
    private ScheduledJobGuard scheduledJobGuard = ScheduledJobGuard.EVERY_INSTANCE;

    @Scheduled(cron = "${item.lock.cron-expression}")
    public void removeStaleLockOnSchedule() {
        scheduledJobGuard.runIfOwner(ITEM_LOCK_CLEANUP_JOB, this::removeStaleLock);
    }

    @Scheduled(cron = "${item.lock.cron-expression}")
    public void removeStaleLockForCicCreatedOnSchedule() {
        scheduledJobGuard.runIfOwner(ITEM_OVERVIEW_LOCK_CLEANUP_JOB, this::removeStaleLockForCicCreated);
    }

    // Also called by the lock clean-up endpoint, which keeps running on the instance that receives the request.
    @Override
    public void removeStaleLock() {

        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);
        long released = itemTransientRepository.releaseStaleLocks(cutOffTime);
        log.info("Released {} stale transient item locks older than {}", released, cutOffTime);
    }

    @Override
    public void removeStaleLockForCicCreated() {

        ZonedDateTime cutOffTime = ZonedDateTime.now(ZoneOffset.UTC).minusMinutes(itemLockDuration);
        long released = createItemOverviewRepository.releaseStaleLocks(cutOffTime);
        log.info("Released {} stale item overview locks older than {}", released, cutOffTime);
    }
```

The stale-lock jobs stop loading whole documents and saving them back; they call the conditional release instead, so the same stale locks are cleared but nothing else in the draft is rewritten and a lock taken in the meantime survives. The cron triggers move to two small entry points that run through the scheduled-job guard (every instance by default, as today); the clean-up endpoint still calls removeStaleLock and removeStaleLockForCicCreated directly. The generic scheduled-job metrics count runs of the new entry points, so no extra run counter is added here.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java`:654-677.*

```java
import com.albertsons.meitem.scheduling.ScheduledJobGuard;

    public static final String ATTRIBUTE_STATUS_JOB = "attribute-status-activation";

    @Autowired(required = false)
    private ScheduledJobGuard scheduledJobGuard = ScheduledJobGuard.EVERY_INSTANCE;

    /*
        Updating Attribute Status from SCHD to ACTV on a daily basis based on effectiveDate
     */
    @Scheduled(cron = "0 0/8 * * * *")
    public void updateAttributeStatus(){
        scheduledJobGuard.runIfOwner(ATTRIBUTE_STATUS_JOB, () -> updateAttributeStatus(""));
    }
```

The eight-minute status activation runs through the scheduled-job guard. With the default every-instance guard it runs on every instance exactly as today; the update itself already only changes SCHD attributes whose effective date has passed, so concurrent runs cannot change a different result.

*Target `src/main/java/com/albertsons/meitem/service/streams/ChangeStreamResumePoint.java` (new file).*

```java
package com.albertsons.meitem.service.streams;

import org.bson.BsonDocument;

import java.util.Optional;

public interface ChangeStreamResumePoint {

    /** Keeps no position, so every start opens the stream at the current time. */
    ChangeStreamResumePoint NONE = new ChangeStreamResumePoint() {
        @Override
        public Optional<BsonDocument> load(String streamName) {
            return Optional.empty();
        }

        @Override
        public void save(String streamName, BsonDocument resumeToken) {
            // no position is kept
        }
    };

    Optional<BsonDocument> load(String streamName);

    void save(String streamName, BsonDocument resumeToken);
}
```

A contract for remembering how far the attribute change stream has read. The NONE implementation keeps nothing, so the stream still opens at the current time on every start until a durable store is chosen.

*Target `src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java`:21-38.*

```java
package com.albertsons.meitem.service.streams;

import com.albertsons.meitem.observability.FailureSignals;
import com.mongodb.client.model.changestream.FullDocument;
import lombok.extern.slf4j.Slf4j;
import org.bson.Document;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.messaging.ChangeStreamRequest;
import org.springframework.data.mongodb.core.messaging.DefaultMessageListenerContainer;
import org.springframework.data.mongodb.core.messaging.MessageListenerContainer;
import org.springframework.data.mongodb.core.messaging.Subscription;
import org.springframework.util.ErrorHandler;

import java.util.concurrent.Executor;
import java.util.concurrent.Executors;
import java.util.concurrent.atomic.AtomicReference;
import java.util.function.Supplier;

import static org.springframework.data.mongodb.core.aggregation.Aggregation.match;
import static org.springframework.data.mongodb.core.aggregation.Aggregation.newAggregation;
import static org.springframework.data.mongodb.core.query.Criteria.where;

@Configuration
@Slf4j
public class MongoConfigStream {

    static final String ATTRIBUTE_STREAM = "attribute";

    @Value("${meitem.scheduling.attribute-change-stream.enabled:true}")
    boolean attributeChangeStreamEnabled = true;

    @Autowired(required = false)
    ChangeStreamResumePoint resumePoint = ChangeStreamResumePoint.NONE;

    @Autowired(required = false)
    FailureSignals failureSignals = FailureSignals.NOOP;

    @Bean
    MessageListenerContainer messageListenerContainer(MongoTemplate template, DocumnetMessageListener documnetMessageListener) {
        Executor executor = Executors.newSingleThreadExecutor();
        boolean autoStartup = attributeChangeStreamEnabled;
        MessageListenerContainer messageListenerContainer = new DefaultMessageListenerContainer(template, executor) {
            @Override
            public boolean isAutoStartup() {
                return autoStartup;
            }
        };

        AtomicReference<Subscription> subscription = new AtomicReference<>();
        subscription.set(messageListenerContainer.register(attributeChangeStreamRequest(documnetMessageListener), Document.class,
                attributeChangeStreamErrorHandler(subscription::get)));

        return messageListenerContainer;
    }

    // Same as the container's default handler: any error ends this subscription; the scheduled status job keeps catching up.
    ErrorHandler attributeChangeStreamErrorHandler(Supplier<Subscription> subscription) {
        return error -> {
            onChangeStreamError(error);
            Subscription current = subscription.get();
            if (current != null) {
                current.cancel();
            }
        };
    }

    ChangeStreamRequest<Document> attributeChangeStreamRequest(DocumnetMessageListener documnetMessageListener) {
        ChangeStreamRequest.ChangeStreamRequestBuilder<Document> builder = ChangeStreamRequest.builder(documnetMessageListener)
                .collection(ATTRIBUTE_STREAM)
                .filter(newAggregation(match(where("operationType").in("insert", "update", "replace"))))
                .fullDocumentLookup(FullDocument.UPDATE_LOOKUP);
        resumePoint.load(ATTRIBUTE_STREAM).ifPresent(builder::resumeAfter);
        return builder.build();
    }

    void onChangeStreamError(Throwable error) {
        log.error("Attribute change stream failed; scheduled status activation still applies due changes", error);
        failureSignals.dependencyFailure("mongodb", "attribute-change-stream", error);
    }
}
```

Keeps the same listener, filter, full-document lookup and single-thread executor. Three additions: automatic start follows meitem.scheduling.attribute-change-stream.enabled (default true, as today); the stream resumes after a stored token when a resume store provides one (never with the default NONE store); and stream errors are logged and reported through the dependency failure counter before the subscription is cancelled, which is what the container's default error handler does today. The error handler is built by its own package-private method so its reporting and cancelling can be tested directly. The bean method signature is unchanged, so the existing configuration test keeps compiling.

*Target `src/main/java/com/albertsons/meitem/service/streams/DocumnetMessageListener.java`:28-51.*

```java
    @Autowired(required = false)
    ChangeStreamResumePoint resumePoint = ChangeStreamResumePoint.NONE;

    @Override
    public void onMessage(Message<ChangeStreamDocument<Document>, Document> message) {
        System.out.println("receive message: " + message);
        ChangeStreamDocument<Document> changeStreamDocument = message.getRaw();
        if (null != changeStreamDocument) {
            // Update Attribute Status for update action
            if (null != message.getRaw() && ObjectUtils.isNotEmpty(message.getRaw()) && Objects.requireNonNull(message.getRaw()).getOperationTypeString().equalsIgnoreCase("update") && Objects.requireNonNull(
                    Objects.requireNonNull(changeStreamDocument.getUpdateDescription()).getUpdatedFields())
                .containsKey("attribute.effectiveDate")) {
                String attributeId = changeStreamDocument.getFullDocument().getString("attributeId");
                attributeService.updateAttributeStatus(attributeId);

            }
            // Update Attribute Status for replace action
            if (ObjectUtils.isNotEmpty(message.getRaw()) && Objects.requireNonNull(message.getRaw()).getOperationTypeString().equalsIgnoreCase("replace")) {
                Document attributeDocument = changeStreamDocument.getFullDocument();
                String status = attributeDocument.getString("status");
                if (status.equalsIgnoreCase("SCHD")) {
                    String attributeId = changeStreamDocument.getFullDocument().getString("attributeId");
                    attributeService.updateAttributeStatus(attributeId);
                }
            }
        }
        log.info("Received Message in collection: {},message raw: {}, message body:{}",
                message.getProperties().getCollectionName(), message.getRaw(), message.getBody());
        // Recorded only after the event was handled, so a restart resumes after this event and never skips it.
        if (changeStreamDocument != null && changeStreamDocument.getResumeToken() != null) {
            resumePoint.save(MongoConfigStream.ATTRIBUTE_STREAM, changeStreamDocument.getResumeToken());
        }
    }
```

Every existing statement of onMessage stays as it is. After an event has been handled without an exception, the listener passes the event's resume token to the resume store; with the default NONE store nothing is kept. A failed event is not recorded, so a resumed stream would read it again.

*Target `src/main/java/com/albertsons/meitem/scheduling/MongoLeaseScheduledJobGuard.java` (new file).*

```java
package com.albertsons.meitem.scheduling;

import com.albertsons.meitem.observability.FailureSignals;
import com.albertsons.meitem.observability.ScheduledJobSignalsAspect;
import lombok.extern.slf4j.Slf4j;
import org.bson.Document;
import org.springframework.dao.DataAccessException;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.data.mongodb.core.FindAndModifyOptions;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;
import org.springframework.data.mongodb.core.query.Update;

import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.util.Date;

/** One instance across both regions runs each guarded job per lease period; the lease document is coordination data. */
@Slf4j
public class MongoLeaseScheduledJobGuard implements ScheduledJobGuard {

    static final String LEASE_COLLECTION = "scheduledJobLease";
    private static final String OWNER = "owner";
    private static final String LEASE_UNTIL = "leaseUntil";

    private final MongoTemplate mongoTemplate;
    private final String owner;
    private final Duration leaseDuration;
    private final Clock clock;
    private final FailureSignals failureSignals;

    public MongoLeaseScheduledJobGuard(MongoTemplate mongoTemplate, String owner, Duration leaseDuration, Clock clock,
                                       FailureSignals failureSignals) {
        if (leaseDuration.isZero() || leaseDuration.isNegative()) {
            throw new IllegalStateException("meitem.scheduling.ownership.lease-duration must be positive");
        }
        this.mongoTemplate = mongoTemplate;
        this.owner = owner;
        this.leaseDuration = leaseDuration;
        this.clock = clock;
        this.failureSignals = failureSignals;
    }

    @Override
    public boolean runIfOwner(String jobName, Runnable work) {
        boolean owned;
        try {
            owned = tryAcquire(jobName);
        } catch (DataAccessException e) {
            log.warn("Skipping scheduled job {} because its lease could not be read or written", jobName, e);
            failureSignals.dependencyFailure("mongodb", "scheduled-job-lease", e);
            ScheduledJobSignalsAspect.markCurrentRunSkipped();
            return false;
        }
        if (!owned) {
            log.debug("Skipping scheduled job {}; another instance holds its lease", jobName);
            failureSignals.operationOutcome(jobName, "not_owner");
            ScheduledJobSignalsAspect.markCurrentRunSkipped();
            return false;
        }
        work.run();
        return true;
    }

    // The lease is kept until it expires, so instances whose trigger fires a moment later in the same period do not run the job again.
    boolean tryAcquire(String jobName) {
        Instant now = clock.instant();
        Query query = new Query(Criteria.where("_id").is(jobName)
                .orOperator(Criteria.where(LEASE_UNTIL).lte(Date.from(now)), Criteria.where(OWNER).is(owner)));
        Update update = new Update()
                .set(OWNER, owner)
                .set(LEASE_UNTIL, Date.from(now.plus(leaseDuration)))
                .set("acquiredAt", Date.from(now));
        try {
            Document lease = mongoTemplate.findAndModify(query, update,
                    FindAndModifyOptions.options().upsert(true).returnNew(true), Document.class, LEASE_COLLECTION);
            return lease != null && owner.equals(lease.getString(OWNER));
        } catch (DuplicateKeyException heldByAnotherInstance) {
            return false;
        }
    }
}
```

A lease guard over one small coordination document per job. An instance runs the job only when it creates the lease, takes over an expired lease, or already holds it; a concurrent creator fails with a duplicate key and skips. The lease is kept until it expires, so instances whose trigger fires slightly later in the same period do not run the job again. When the lease cannot be read or written the run is skipped and reported as a dependency failure; a skipped run because another instance owns the job is counted as a not_owner outcome. Both skip paths mark the trigger as skipped, so the generic scheduled-job metrics do not count a skipped trigger as a successful run.

*Target `src/main/java/com/albertsons/meitem/scheduling/SchedulingOwnershipConfig.java` (new file).*

```java
package com.albertsons.meitem.scheduling;

import com.albertsons.meitem.observability.FailureSignals;
import com.albertsons.meitem.region.RegionIdentity;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.data.mongodb.core.MongoTemplate;

import java.time.Clock;
import java.util.UUID;

@Configuration
public class SchedulingOwnershipConfig {

    static final String EVERY_INSTANCE = "every-instance";
    static final String LEASE = "lease";

    @Bean
    public ScheduledJobGuard scheduledJobGuard(@Value("${meitem.scheduling.ownership.mode:every-instance}") String mode,
                                               @Value("${meitem.scheduling.ownership.lease-duration:}") String leaseDuration,
                                               ObjectProvider<MongoTemplate> mongoTemplate,
                                               ObjectProvider<RegionIdentity> regionIdentity,
                                               ObjectProvider<FailureSignals> failureSignals) {
        if (EVERY_INSTANCE.equals(mode)) {
            return ScheduledJobGuard.EVERY_INSTANCE;
        }
        if (LEASE.equals(mode)) {
            if (leaseDuration == null || leaseDuration.isBlank()) {
                throw new IllegalStateException("meitem.scheduling.ownership.lease-duration is required when meitem.scheduling.ownership.mode is lease");
            }
            // The region keeps owners distinct when both regions run pods with the same name.
            String owner = regionIdentity.getObject().requireRegionId() + "/" + System.getenv().getOrDefault("HOSTNAME", UUID.randomUUID().toString());
            return new MongoLeaseScheduledJobGuard(mongoTemplate.getObject(), owner, DurationStyle.detectAndParse(leaseDuration),
                    Clock.systemUTC(), failureSignals.getIfAvailable(() -> FailureSignals.NOOP));
        }
        throw new IllegalStateException("Unsupported meitem.scheduling.ownership.mode '" + mode + "'; supported values: every-instance, lease");
    }
}
```

Adds the lease mode to the guard bean. It needs a lease duration and a configured region (the owner identity is the region plus the pod host name, so pods with the same name in both regions stay distinct); missing values fail startup. The primary MongoTemplate holds the lease documents.

*Target `src/main/resources/application.yml`.*

```yaml
meitem:
  scheduling:
    ownership:
      mode: ${MEITEM_SCHEDULING_OWNERSHIP_MODE:every-instance}
      lease-duration: ${MEITEM_SCHEDULING_LEASE_DURATION:}
```

Adds the lease duration next to the ownership mode. The blank default is never read while the mode is every-instance; the lease mode refuses to start without a value.

*No code proposed; requires the store for change-stream resume tokens, the change-stream ownership model (every instance, one per region, or one overall), and the fallback when a stored token is older than the oplog window.*

**Notes:** Verify against a real MongoDB in a non-production environment that the conditional release matches exactly the documents the stale-lock query returns, because both depend on the same date conversion. In lease mode, guarded jobs run nowhere while the lease collection's primary is unreachable. Undo by restoring the `@Scheduled` methods or by setting `MEITEM_SCHEDULING_OWNERSHIP_MODE` back to every-instance.

**MSFT Reference:** [Leader Election pattern](https://learn.microsoft.com/azure/architecture/patterns/leader-election)

### Regional Ownership / Data Placement

#### P0-003: No region identity or owningRegion field exists, so record-scoped writes and queries cannot follow the approved Atlas Global Cluster zone-ownership contract

**Priority: P0 - Critical Resiliency Risks**

**Resiliency Related:** Yes

**Issue:** No region identity or `owningRegion` field exists, so record-scoped writes and queries cannot follow the Atlas Global Cluster zone-ownership rule.

**What does this solve:** Every region-aware behavior gets one region identity, and record ownership can be switched on without code changes once the shared models carry the field and existing records are backfilled.

**Resiliency Impact:** Records cannot be placed in the West US 2 or West US zone, so regional write ownership is not possible; record-scoped queries without the shard key fan out to every zone and return unknown results when a zone is unreachable.

**Recommended Fix:** Add a `RegionIdentity` read from `meitem.region.id` (blank keeps today's behavior, invalid values fail startup) and an insert listener that sets `owningRegion` once on configured record-scoped collections, off by default; the model property, the backfill, and owner predicates in queries follow once agreed.

**File:** `src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java`:1262-1282

```java
    private void fixItemTypeAfterEgProcessing(EnrichInfoRequest enrichInfoRequest, String egProductType) {
        if (egProductType == null || "each".equalsIgnoreCase(egProductType)) return;
        String itemGtin = enrichInfoRequest.getExternalApiRequests().stream()
                .findFirst().map(ExternalApiRequest::getGtin).orElse(null);
        if (StringUtils.isEmpty(itemGtin)) return;
        ItemTransientModel itemTransient = itemTransientRepository.findByGtin(itemGtin);
        if (itemTransient == null || StringUtils.isEmpty(itemTransient.getId())) {
            log.warn("EG pipeline: fixItemTypeAfterEgProcessing — could not find ItemTransientModel for gtin={}", itemGtin);
            return;
        }
        String itemId = itemTransient.getId();
        String normalizedType = egProductType.toLowerCase();
        mongoTemplate.updateFirst(
                new Query(Criteria.where("_id").is(itemId)),
                new Update().set("isForConsumerResale", Boolean.TRUE).set("itemType", normalizedType),
                ItemTransientModel.class);
        log.info("EG pipeline: fixItemTypeAfterEgProcessing — set transientitem itemId={} itemType={} isForConsumerResale=true", itemId, normalizedType);
        mongoTemplate.updateMulti(
                new Query(Criteria.where("itemId").is(itemId)),
                new Update().set("itemType", normalizedType),
                "transientsellingattributes");
```

**File:** `src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java`:37-68

```java
    public ItemLockModel insertLockDetails(String itemId, String user, String authRole, Boolean isCicCreated) throws ItemLockException {

        if(!isCicCreated) {
            var itemTransientModel = getItemTransientModel(itemId);

            if (Objects.nonNull(itemTransientModel.getLock())) {
                throw new ItemLockException("Lock already created, so can't be created again");
            }
            return saveLock(user, itemTransientModel, authRole);
        }
        else {
            var itemOverviewModel = getItemOverviewModel(itemId);

            if (Objects.nonNull(itemOverviewModel.getLock())) {
                throw new ItemLockException("Lock already created, so can't be created again");
            }
            return saveLockForCicCreated(user, itemOverviewModel, authRole);
        }
    }


    private com.albertsons.meitem.core.model.mongo.ItemLockModel saveLock(String user, ItemTransientModel itemTransientModel, String authRole) {
        itemTransientModel.setLock(com.albertsons.meitem.core.model.mongo.ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of("UTC"))).lockedBy(user).authRole(authRole).build());
        ItemTransientModel updatedItemTransientModel = itemTransientRepository.save(itemTransientModel);
        if(updatedItemTransientModel!=null){
            return updatedItemTransientModel.getLock();
        }
        return null;
    }
    private com.albertsons.meitem.core.model.mongo.ItemLockModel saveLockForCicCreated(String user, ItemOverviewModel itemOverviewModel, String authRole) {
        itemOverviewModel.setLock(com.albertsons.meitem.core.model.mongo.ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of("UTC"))).lockedBy(user).authRole(authRole).build());
        ItemOverviewModel updateItemTransientModel = createItemOverviewRepository.save(itemOverviewModel);
```

**File:** `src/main/resources/application.yml`:118-130

```yaml
mongodb:
  primary:
    urlPrefix: ${MONGODB_URL_PREFIX}
    name: ${MONGODB_NAME}
    host: ${MONGODB_HOST}
    username: ${MONGODB_USER_NAME}
    password: ${MONGODB_PWD}
  secondary:
    urlPrefix: ${MONGODB_URL_PREFIX}
    name: ${MONGODB_NAME_SECONDARY}
    host: ${MONGODB_HOST}
    username: ${MONGODB_USER_NAME_SECONDARY}
    password: ${MONGODB_PWD_SECONDARY}
```

**File:** `src/main/java/com/albertsons/meitem/utils/ItemImageMetaUtils.java`:134-134

```java
		//provide zone id
```

**File:** `src/main/java/com/albertsons/meitem/configuration/MongoConfig.java`:51-56

```java
    @Primary
    @Bean
    public MongoClient mongoClient() {
        String connectionString = urlPrefix + username + ":" + password + "@" + mongoDbHost;
        return MongoClients.create(new ConnectionString(connectionString));
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/region/RegionIdentity.java` (new file).*

```java
package com.albertsons.meitem.region;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

import java.util.Optional;
import java.util.regex.Pattern;

/** The region this instance runs in, taken only from the deployment value meitem.region.id. */
@Component
public class RegionIdentity {

    private static final Pattern REGION_ID = Pattern.compile("^[a-z0-9][a-z0-9-]{0,62}$");

    private final String regionId;

    public RegionIdentity(@Value("${meitem.region.id:}") String configured) {
        String value = configured == null ? "" : configured.trim();
        if (value.isEmpty()) {
            this.regionId = null;
        } else if (REGION_ID.matcher(value).matches()) {
            this.regionId = value;
        } else {
            // Also rejects an unresolved ${...} placeholder that was bound as a literal.
            throw new IllegalStateException("meitem.region.id must match " + REGION_ID.pattern());
        }
    }

    /** Empty when no region is configured, which keeps every region-dependent behavior switched off. */
    public Optional<String> regionId() {
        return Optional.ofNullable(regionId);
    }

    public String requireRegionId() {
        if (regionId == null) {
            throw new IllegalStateException("meitem.region.id is not set");
        }
        return regionId;
    }
}
```

The single source of this instance's region, read only from the deployment value meitem.region.id. A blank value means no region, which keeps today's behavior everywhere (nothing in the application reads a region today). A value that is not a lower-case region id, including an unresolved placeholder bound as a literal, fails startup instead of tagging data or telemetry with a wrong owner.

*Target `src/main/resources/application.yml`:118-130.*

```yaml
meitem:
  region:
    id: ${MEITEM_REGION_ID:}
    owning-region:
      assign-on-insert: ${MEITEM_OWNING_REGION_ASSIGN_ON_INSERT:false}
      collections: ${MEITEM_OWNING_REGION_COLLECTIONS:}
      shard-key-queries: ${MEITEM_OWNING_REGION_SHARD_KEY_QUERIES:false}
```

Adds the region block under the existing meitem mapping (after meitem.compliance). Every default reproduces today's behavior: no region, no owner assignment, no record-scoped collections and no owner predicate in queries. The deployment sets MEITEM_REGION_ID per region; owner assignment and the collection list are enabled only after the external model property and the backfill exist.

*Target `src/main/java/com/albertsons/meitem/region/OwningRegion.java` (new file).*

```java
package com.albertsons.meitem.region;

import org.bson.Document;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Update;
import org.springframework.stereotype.Component;

import java.util.Arrays;
import java.util.Set;
import java.util.stream.Collectors;

/** Applies the record ownership rule: the region that creates a record sets owningRegion once and it never changes. */
@Component
public class OwningRegion {

    public static final String FIELD = "owningRegion";

    private final RegionIdentity regionIdentity;
    private final boolean assignOnInsert;
    private final boolean shardKeyQueries;
    private final Set<String> recordScopedCollections;

    public OwningRegion(RegionIdentity regionIdentity,
                        @Value("${meitem.region.owning-region.assign-on-insert:false}") boolean assignOnInsert,
                        @Value("${meitem.region.owning-region.shard-key-queries:false}") boolean shardKeyQueries,
                        @Value("${meitem.region.owning-region.collections:}") String[] recordScopedCollections) {
        this.regionIdentity = regionIdentity;
        this.assignOnInsert = assignOnInsert;
        this.shardKeyQueries = shardKeyQueries;
        this.recordScopedCollections = Arrays.stream(recordScopedCollections)
                .map(String::trim)
                .filter(name -> !name.isEmpty())
                .collect(Collectors.toUnmodifiableSet());
        if (assignOnInsert && regionIdentity.regionId().isEmpty()) {
            throw new IllegalStateException("meitem.region.owning-region.assign-on-insert requires meitem.region.id");
        }
    }

    public boolean appliesTo(String collection) {
        return assignOnInsert && recordScopedCollections.contains(collection);
    }

    /** Sets the owner on a document that is about to be inserted; an owner that is already present is kept. */
    public boolean assignOnInsert(String collection, Document document) {
        if (!appliesTo(collection) || document.containsKey(FIELD)) {
            return false;
        }
        document.put(FIELD, regionIdentity.requireRegionId());
        return true;
    }

    /** For upserts that may create the record: $setOnInsert never changes the owner of an existing record. */
    public Update assignOnUpsert(String collection, Update update) {
        if (appliesTo(collection)) {
            update.setOnInsert(FIELD, regionIdentity.requireRegionId());
        }
        return update;
    }

    /** Adds the record's owner to a record filter so the query is routed to one zone; off until existing documents carry an owner. */
    public Criteria ownedBy(Criteria recordCriteria, String recordOwningRegion) {
        if (!shardKeyQueries || recordOwningRegion == null || recordOwningRegion.isBlank()) {
            return recordCriteria;
        }
        return recordCriteria.and(FIELD).is(recordOwningRegion);
    }
}
```

Holds the ownership rule in one place: an owner is set only on new documents of configured record-scoped collections, an existing owner is never changed (inserts skip documents that already carry one, and upserts use $setOnInsert), and the owner predicate for record queries stays off until existing documents carry an owner. Enabling assignment without a configured region fails startup.

*Target `src/main/java/com/albertsons/meitem/region/OwningRegionAssignmentListener.java` (new file).*

```java
package com.albertsons.meitem.region;

import org.bson.Document;
import org.springframework.data.mongodb.core.mapping.event.AbstractMongoEventListener;
import org.springframework.data.mongodb.core.mapping.event.BeforeSaveEvent;
import org.springframework.stereotype.Component;

@Component
public class OwningRegionAssignmentListener extends AbstractMongoEventListener<Object> {

    private final OwningRegion owningRegion;

    public OwningRegionAssignmentListener(OwningRegion owningRegion) {
        this.owningRegion = owningRegion;
    }

    @Override
    public void onBeforeSave(BeforeSaveEvent<Object> event) {
        Document document = event.getDocument();
        // Only a document without _id is a new record; a replace of an existing record must never get a new owner here.
        if (document != null && !document.containsKey("_id")) {
            owningRegion.assignOnInsert(event.getCollectionName(), document);
        }
    }
}
```

Sets owningRegion on every insert into a configured record-scoped collection made through the application's MongoTemplate beans and repositories, including repositories from the shared item library, without touching individual call sites. Replaces of existing documents are skipped. Some creation paths never reach this listener with a document that has no id: saves that assign the id before saving (replace upserts), update upserts such as MongoTemplate.upsert in CommonItemAttributeServiceImpl and the UpdateOneModel upserts that ImtServiceImpl sends through bulkWrite (update operations publish no save event), and any write made directly on the driver collection. Documents created that way are never stamped; those paths need assignOnUpsert at the call site or the backfill once identified. Off by default.

*No code proposed; requires a shared item-model library version that persists `owningRegion` on every record-scoped model, and the list of record-scoped models and collections.*

*No code proposed; requires the backfill rule and runbook, the record-scoped collection list, index and shard-key creation by the database team, and the creation paths that bypass the insert listener.*

*No code proposed; requires an `owningRegion` getter on the shared transient item model and a completed backfill of the transient item and selling-attribute collections.*

**Notes:** Enabling owner assignment before the shared models persist `owningRegion` lets later whole-document saves erase the owner, so keep it off until that model release and the backfill exist. Upserts and other creation paths that bypass the insert listener rely on the backfill for every document they create. Undo by unsetting `MEITEM_OWNING_REGION_ASSIGN_ON_INSERT`; owners already stamped are ignored by readers that do not use them.

### Data Integrity / Idempotency

#### P0-004: Multi-collection MongoDB updates and deletes run as independent writes without a transaction, ordering contract or compensation

**Priority: P0 - Critical Resiliency Risks**

**Resiliency Related:** Yes

**Issue:** Multi-collection MongoDB deletes and updates run as independent writes without a transaction, so a failure part-way leaves items partially deleted or patched.

**What does this solve:** Removes the partially deleted and partially patched item states that an election, pod termination, or write error can leave, without changing success results or failure responses.

**Resiliency Impact:** A zone primary election or pod termination during the 16-delete GTIN removal, the gateway item-type fix, or transient cleanup leaves, for example, a transient item without its selling attributes, and nothing records the incomplete operation.

**Recommended Fix:** Add a helper that runs one operation's writes in a single transaction bound to the primary template's own database factory, wrap the GTIN removal, the enrichment-gateway item-type fix, and the transient and corporate cleanups, keep existing transaction boundaries, and default the switch to off.

**File:** `src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java`:372-406

```java
                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_HIERARCHY)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_HIERARCHY_V2)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_COMPLIANCE)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_SELLING_ATTRIBUTES)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_DISTRIBUTION)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_ITEM)
                        .deleteMany(isDefaultGtin(gtin)
                                ? new Document("_id", new ObjectId(docItemId))
                                : new Document(GlobalConstants.GTIN_KEY, docGtin));
                mongoTemplate.getCollection(GlobalConstants.EG_ATTRIBUTE_SOURCE_INFO)
                        .deleteMany(new Document(GlobalConstants.GTIN_VALUE, docGtin));
                mongoTemplate.getCollection(GlobalConstants.ITEM_WORKFLOW)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.ITEM_ENRICH_INFO)
                        .deleteMany(new Document(GlobalConstants.GTIN_GLN, docGtingln));
                mongoTemplate.getCollection(GlobalConstants.ITEM_ENRICH_INFO)
                        .deleteMany(new Document(GlobalConstants.GTIN_GLN, docGtin));
                mongoTemplate.getCollection(GlobalConstants.ITEM_ATTRIBUTE)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.ITEM_IMAGE_META_DATA)
                        .deleteMany(new Document(GlobalConstants.UPC, docGtin));
                mongoTemplate.getCollection(GlobalConstants.ITEM_IMAGE_META_DATA)
                        .deleteMany(new Document(GlobalConstants.UPC, packUpc));
                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_EXTENDED_CIC_INFO)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.TRANSIENT_ITEM_JURISDICTION)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                mongoTemplate.getCollection(GlobalConstants.ITEM_IDENTIFIERS)
                        .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                log.info("UPC {} with itemId {} is deleted", docGtin, docItemId);
```

**File:** `src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java`:1262-1282

```java
    private void fixItemTypeAfterEgProcessing(EnrichInfoRequest enrichInfoRequest, String egProductType) {
        if (egProductType == null || "each".equalsIgnoreCase(egProductType)) return;
        String itemGtin = enrichInfoRequest.getExternalApiRequests().stream()
                .findFirst().map(ExternalApiRequest::getGtin).orElse(null);
        if (StringUtils.isEmpty(itemGtin)) return;
        ItemTransientModel itemTransient = itemTransientRepository.findByGtin(itemGtin);
        if (itemTransient == null || StringUtils.isEmpty(itemTransient.getId())) {
            log.warn("EG pipeline: fixItemTypeAfterEgProcessing — could not find ItemTransientModel for gtin={}", itemGtin);
            return;
        }
        String itemId = itemTransient.getId();
        String normalizedType = egProductType.toLowerCase();
        mongoTemplate.updateFirst(
                new Query(Criteria.where("_id").is(itemId)),
                new Update().set("isForConsumerResale", Boolean.TRUE).set("itemType", normalizedType),
                ItemTransientModel.class);
        log.info("EG pipeline: fixItemTypeAfterEgProcessing — set transientitem itemId={} itemType={} isForConsumerResale=true", itemId, normalizedType);
        mongoTemplate.updateMulti(
                new Query(Criteria.where("itemId").is(itemId)),
                new Update().set("itemType", normalizedType),
                "transientsellingattributes");
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemServiceImpl.java`:239-258

```java
    public void deleteTransientData(String itemId) {
        transientComplianceRepository.deleteByItemId(itemId);
        transientHierarchyRepository.deleteByItemId(itemId);
        deleteTransientHierarchyV2(itemId);
        transientSellingAttributesRepository.deleteByItemId(itemId);
        itemTransientRepository.deleteById(itemId);
    }

    private void deleteTransientHierarchyV2(String itemId){
        SaveHierarchyModel existingHierarchy = saveHierarchyRepository.findByItemId(itemId);
        if (ObjectUtils.isNotEmpty(existingHierarchy)) {
            saveHierarchyRepository.deleteByItemId(itemId);
        }
    }

    public void deleteCorporateData(String itemId) {
        itemComplianceRepository.deleteByItemId(itemId);
        itemHierarchyRepository.deleteByItemId(itemId);
        sellingAttributesRepository.deleteByItemId(itemId);
        createItemOverviewRepository.deleteByItemId(itemId);
```

**File:** `src/main/java/com/albertsons/meitem/configuration/MongoConfig.java`:58-69

```java
    //For primary mongo client  template
    @Primary
    @Bean (name = "mongoTemplate")
    public MongoTemplate mongoTemplate() {
        MongoTemplate mongoTemplate = new MongoTemplate(mongoClient(), mongoDbName);
        MappingMongoConverter converter = (MappingMongoConverter) mongoTemplate.getConverter();
        mongoTemplate.setSessionSynchronization(SessionSynchronization.ALWAYS);
        converter.setMapKeyDotReplacement(".");
        converter.setCustomConversions(customConversions());
        converter.afterPropertiesSet();
        return mongoTemplate;
    }
```

**File:** `src/main/java/com/albertsons/meitem/configuration/MongoConfig.java`:82-91

```java
    @Bean
    public MongoDatabaseFactory mongoDatabaseFactory() {
        return new SimpleMongoClientDatabaseFactory(mongoClient(), mongoDbName);
    }

    @Primary
    @Bean(name = "mongoTransactionManager")
    public MongoTransactionManager transactionManager(MongoDatabaseFactory dbFactory) {
        return new MongoTransactionManager(dbFactory);
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/mongo/MongoWriteTransactions.java` (new file).*

```java
package com.albertsons.meitem.mongo;

import com.mongodb.MongoException;
import lombok.extern.slf4j.Slf4j;
import org.springframework.transaction.TransactionSystemException;
import org.springframework.transaction.support.TransactionSynchronizationManager;
import org.springframework.transaction.support.TransactionTemplate;

import java.util.function.Supplier;

/**
 * Applies the MongoDB writes of one operation in a single multi-document transaction, so the group is stored completely or not at all.
 * Use it only for writes that are safe to apply again (deletes and updates that set fixed values), because a transient abort is retried.
 */
@Slf4j
public class MongoWriteTransactions {

    /** Runs the writes one after another without a transaction, which is the behavior when transactions are not enabled. */
    public static final MongoWriteTransactions DIRECT = new MongoWriteTransactions(null, 1);

    private final TransactionTemplate transactionTemplate;
    private final int maxAttempts;

    public MongoWriteTransactions(TransactionTemplate transactionTemplate, int maxAttempts) {
        if (maxAttempts < 1) {
            throw new IllegalArgumentException("maxAttempts must be at least 1, got " + maxAttempts);
        }
        this.transactionTemplate = transactionTemplate;
        this.maxAttempts = maxAttempts;
    }

    public void run(String operation, Runnable writes) {
        call(operation, () -> {
            writes.run();
            return null;
        });
    }

    public <T> T call(String operation, Supplier<T> writes) {
        // A caller that is already inside a transaction keeps its own boundary; template writes join it through session synchronization.
        if (transactionTemplate == null || TransactionSynchronizationManager.isSynchronizationActive()) {
            return writes.get();
        }
        for (int attempt = 1; ; attempt++) {
            try {
                return transactionTemplate.execute(status -> writes.get());
            } catch (RuntimeException ex) {
                MongoException mongoError = findMongoException(ex);
                if (attempt < maxAttempts && isRetryable(mongoError)) {
                    log.warn("Retrying MongoDB transaction for {} after attempt {} of {}: {}", operation, attempt, maxAttempts,
                            mongoError.getClass().getSimpleName());
                    continue;
                }
                throw unwrapCommitFailure(ex);
            }
        }
    }

    private static boolean isRetryable(MongoException error) {
        return error != null && (error.hasErrorLabel(MongoException.TRANSIENT_TRANSACTION_ERROR_LABEL)
                || error.hasErrorLabel(MongoException.UNKNOWN_TRANSACTION_COMMIT_RESULT_LABEL));
    }

    private static MongoException findMongoException(Throwable error) {
        for (Throwable current = error; current != null; current = current.getCause()) {
            if (current instanceof MongoException mongoException) {
                return mongoException;
            }
        }
        return null;
    }

    // A failed commit surfaces as the driver exception rather than the transaction wrapper; callers handle it like any other write failure.
    private static RuntimeException unwrapCommitFailure(RuntimeException ex) {
        if (ex instanceof TransactionSystemException systemException) {
            if (systemException.getApplicationException() instanceof RuntimeException applicationException) {
                return applicationException;
            }
            if (systemException.getCause() instanceof RuntimeException cause) {
                return cause;
            }
        }
        return ex;
    }
}
```

Runs the writes of one operation in one MongoDB transaction and returns or throws exactly what the writes do. With no transaction template (the default instance) or when the caller is already inside a transaction, it runs the writes directly, so existing @Transactional flows keep their current boundary. A transient abort or an unknown commit result is retried up to the configured attempts (one attempt means no retry); a failed commit is rethrown as the underlying driver MongoException instead of the transaction wrapper. Raw collection writes already throw that type; template and repository writes throw Spring's translated data-access exceptions for their own write failures, so only a failed commit reaches those callers as a MongoException. The callers of the grouped flows catch Exception or leave it to the generic exception handler, so the handling is the same.

*Target `src/main/java/com/albertsons/meitem/mongo/MongoWriteTransactionsConfig.java` (new file).*

```java
package com.albertsons.meitem.mongo;

import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;
import org.springframework.data.mongodb.MongoTransactionManager;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.transaction.support.TransactionTemplate;

@Configuration
@Profile("!test")
public class MongoWriteTransactionsConfig {

    @Bean
    public MongoWriteTransactions mongoWriteTransactions(
            @Qualifier("mongoTemplate") MongoTemplate mongoTemplate,
            @Value("${meitem.mongo.transactions.enabled:false}") String enabled,
            @Value("${meitem.mongo.transactions.max-attempts:1}") String maxAttempts) {
        if (!parseEnabled(enabled)) {
            return MongoWriteTransactions.DIRECT;
        }
        // Bound to the template's own database factory, so template, repository and raw collection calls join the session.
        // Not registered as a bean: the existing mongoTransactionManager and every @Transactional method stay unchanged.
        MongoTransactionManager manager = new MongoTransactionManager(mongoTemplate.getMongoDatabaseFactory());
        return new MongoWriteTransactions(new TransactionTemplate(manager), parseAttempts(maxAttempts));
    }

    static boolean parseEnabled(String value) {
        if (value == null || value.isBlank() || "false".equalsIgnoreCase(value.trim())) {
            return false;
        }
        if ("true".equalsIgnoreCase(value.trim())) {
            return true;
        }
        throw new IllegalStateException("meitem.mongo.transactions.enabled must be true or false, got: " + value);
    }

    static int parseAttempts(String value) {
        if (value == null || value.isBlank()) {
            return 1;
        }
        try {
            int attempts = Integer.parseInt(value.trim());
            if (attempts < 1) {
                throw new IllegalStateException("meitem.mongo.transactions.max-attempts must be at least 1, got: " + value);
            }
            return attempts;
        } catch (NumberFormatException ex) {
            throw new IllegalStateException("meitem.mongo.transactions.max-attempts must be a whole number, got: " + value, ex);
        }
    }
}
```

Creates the helper only for the non-test profile, like the existing MongoDB configuration. When the setting is false or blank it returns the direct instance (today's behavior). When true, it builds a private transaction manager on the primary template's own database factory: the template, every repository bound to it and every raw collection obtained from it inside the callback then use the transaction's session. The manager is not a bean, so the bean set is unchanged, Spring Boot's MongoDB auto-configuration is not affected and the existing mongoTransactionManager keeps serving every @Transactional method. Invalid values fail startup.

*Target `src/main/resources/application.yml`.*

```yaml
meitem:
  mongo:
    transactions:
      # true groups the multi-collection deletes and updates of one operation in one transaction; false keeps independent writes.
      enabled: ${MEITEM_MONGO_TRANSACTIONS_ENABLED:false}
      # Attempts per operation after a transient transaction abort; 1 means no retry.
      max-attempts: ${MEITEM_MONGO_TRANSACTIONS_MAX_ATTEMPTS:1}
```

Adds the opt-in switch and the attempt count under the existing meitem mapping. The defaults reproduce today's behavior: no transaction and no retry. Operators turn the switch on per environment once that environment supports multi-document transactions.

*Target `src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java`:372-406.*

```java
import com.albertsons.meitem.mongo.MongoWriteTransactions;

    @Autowired(required = false)
    private MongoWriteTransactions mongoWriteTransactions = MongoWriteTransactions.DIRECT;

    @Override
    public ItemGtinResponse removeGtin(ItemGtinRequest itemGtinRequest) {
        log.info("removeGtin method called");
        ItemGtinResponse itemGtinResponse = new ItemGtinResponse();
        AtomicBoolean dataFound = new AtomicBoolean(false);
        try {
            String itemId = itemGtinRequest.getItemId();
            String gtin = itemGtinRequest.getGtin();
            List<ItemImageMetaDataModel_V3> itemImageMetaDataModel_V3Ls = itemImageMetadataV3Repository.findByUpc(gtin);
            if(CollectionUtils.isEmpty(itemImageMetaDataModel_V3Ls))
                log.info("No image data found for the gtin: {}", gtin);
            else {
                try {
                    itemImageServiceImpl.deleteBlobURLsWithSnapshots(itemImageMetaDataModel_V3Ls);
                } catch (Exception blobDeleteException) {
                    log.error("Exception while deleting blob URLs with snapshots: {}", blobDeleteException.getMessage());
                }
            }

            List<Document> documents = mongoTemplate.getCollection(TRANSIENT_SELLING_ATTRIBUTES_COLLECTION)
                    .find(new Document(ITEM_ID, itemId))
                    .into(new ArrayList<>());

            String packUpc = documents == null ? "" :
                    documents.stream()
                            .filter(document -> {
                                String itemType = document.getString(ITEM_TYPE);
                                return itemType != null && itemType.equalsIgnoreCase(PACK_SELLING_ATTRIBUTE);
                            })
                            .map(document -> document.getString(UPC))
                            .filter(Objects::nonNull)
                            .findFirst()
                            .orElse("");


            MongoCollection<Document> transientItemCollection = mongoTemplate.getCollection(
                    GlobalConstants.TRANSIENT_ITEM);
            Document matchFilter = isDefaultGtin(gtin)
                    ? new Document(GlobalConstants.GTIN_KEY, gtin).append("_id", new ObjectId(itemId))
                    : new Document(GlobalConstants.GTIN_KEY, gtin);
            transientItemCollection.aggregate(
                    Arrays.asList(new Document(GlobalConstants.MATCH, matchFilter),
                            new Document(GlobalConstants.ADD_FIELDS,
                                    new Document(ITEM_ID, new Document(GlobalConstants.TO_STRING, GlobalConstants.ID_KEY)).append(
                                            GlobalConstants.GLN, GlobalConstants.VENDOR_INFO_GLN).append(GlobalConstants.GTIN_GLN,
                                            new Document(GlobalConstants.CONCAT,
                                                    Arrays.asList(GlobalConstants.GTIN_SEARCH, GlobalConstants.HYPHEN,
                                                            GlobalConstants.VENDOR_INFO_GLN)))), new Document(GlobalConstants.PROJECT,
                                    new Document(GlobalConstants.ID, 0).append(GlobalConstants.GTIN_KEY, 1).append(ITEM_ID, 1)
                                            .append(GLN, 1).append(GTIN_GLN, 1)))).forEach(doc -> {
                dataFound.set(true);
                String docItemId = doc.getString(GlobalConstants.ITEM_ID);
                String docGtin = doc.getString(GlobalConstants.GTIN_KEY);
                String docGtingln = doc.getString(GlobalConstants.GTIN_GLN);
                String docGtinValue = doc.getString(GlobalConstants.GTIN_VALUE);

                // Every collection of this item is cleaned up together or not at all. The collections are fetched inside the
                // transaction, so these raw driver calls run on the transaction's session.
                mongoWriteTransactions.run("remove-gtin", () -> {
                    mongoTemplate.getCollection(GlobalConstants.TRANSIENT_HIERARCHY)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.TRANSIENT_HIERARCHY_V2)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.TRANSIENT_COMPLIANCE)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.TRANSIENT_SELLING_ATTRIBUTES)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.TRANSIENT_DISTRIBUTION)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.TRANSIENT_ITEM)
                            .deleteMany(isDefaultGtin(gtin)
                                    ? new Document("_id", new ObjectId(docItemId))
                                    : new Document(GlobalConstants.GTIN_KEY, docGtin));
                    mongoTemplate.getCollection(GlobalConstants.EG_ATTRIBUTE_SOURCE_INFO)
                            .deleteMany(new Document(GlobalConstants.GTIN_VALUE, docGtin));
                    mongoTemplate.getCollection(GlobalConstants.ITEM_WORKFLOW)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.ITEM_ENRICH_INFO)
                            .deleteMany(new Document(GlobalConstants.GTIN_GLN, docGtingln));
                    mongoTemplate.getCollection(GlobalConstants.ITEM_ENRICH_INFO)
                            .deleteMany(new Document(GlobalConstants.GTIN_GLN, docGtin));
                    mongoTemplate.getCollection(GlobalConstants.ITEM_ATTRIBUTE)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.ITEM_IMAGE_META_DATA)
                            .deleteMany(new Document(GlobalConstants.UPC, docGtin));
                    mongoTemplate.getCollection(GlobalConstants.ITEM_IMAGE_META_DATA)
                            .deleteMany(new Document(GlobalConstants.UPC, packUpc));
                    mongoTemplate.getCollection(GlobalConstants.TRANSIENT_EXTENDED_CIC_INFO)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.TRANSIENT_ITEM_JURISDICTION)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                    mongoTemplate.getCollection(GlobalConstants.ITEM_IDENTIFIERS)
                            .deleteMany(new Document(GlobalConstants.ITEM_ID, docItemId));
                });
                log.info("UPC {} with itemId {} is deleted", docGtin, docItemId);

            });
            if (dataFound.get()) {
                log.info("Deleted all the records for the gtin: {}", gtin);
                successDeleteResponse(itemGtinResponse);
            }
            else {
                log.warn("No data found for the gtin: {}", gtin);
                FailedDeleteResponse(itemGtinResponse);
            }
        }
        catch (Exception deleteException) {
            log.error(GlobalConstants.ERROR_OCCURED_DELETING_GTIN, deleteException.getMessage());
            FailedDeleteResponse(itemGtinResponse);
        }
        return itemGtinResponse;
    }
```

The sixteen deletes for one matched item now run inside one transaction per item. The collections are fetched inside the callback, so the raw driver deleteMany calls are routed through the transaction's session. Everything else in the method is unchanged: the image blob cleanup, the lookups, the aggregation and the response handling. A failure in any delete still reaches the existing catch block and returns the same failed response, but the item is no longer left half deleted.

*Target `src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java`:1262-1282.*

```java
import com.albertsons.meitem.mongo.MongoWriteTransactions;

    @Autowired(required = false)
    private MongoWriteTransactions mongoWriteTransactions = MongoWriteTransactions.DIRECT;

    private void fixItemTypeAfterEgProcessing(EnrichInfoRequest enrichInfoRequest, String egProductType) {
        if (egProductType == null || "each".equalsIgnoreCase(egProductType)) return;
        String itemGtin = enrichInfoRequest.getExternalApiRequests().stream()
                .findFirst().map(ExternalApiRequest::getGtin).orElse(null);
        if (StringUtils.isEmpty(itemGtin)) return;
        ItemTransientModel itemTransient = itemTransientRepository.findByGtin(itemGtin);
        if (itemTransient == null || StringUtils.isEmpty(itemTransient.getId())) {
            log.warn("EG pipeline: fixItemTypeAfterEgProcessing — could not find ItemTransientModel for gtin={}", itemGtin);
            return;
        }
        String itemId = itemTransient.getId();
        String normalizedType = egProductType.toLowerCase();
        // The item and its selling attributes get the corrected type together or not at all.
        // Keep any record-ownership criteria that another change adds to these two queries; only the grouping changes here.
        mongoWriteTransactions.run("eg-item-type-fix", () -> {
            mongoTemplate.updateFirst(
                    new Query(Criteria.where("_id").is(itemId)),
                    new Update().set("isForConsumerResale", Boolean.TRUE).set("itemType", normalizedType),
                    ItemTransientModel.class);
            mongoTemplate.updateMulti(
                    new Query(Criteria.where("itemId").is(itemId)),
                    new Update().set("itemType", normalizedType),
                    "transientsellingattributes");
        });
        log.info("EG pipeline: fixItemTypeAfterEgProcessing — set transientitem itemId={} itemType={} isForConsumerResale=true", itemId, normalizedType);
        log.info("EG pipeline: fixItemTypeAfterEgProcessing — patched transientsellingattributes itemType={} for itemId={}", normalizedType, itemId);
    }
```

The transient item update and the selling-attribute update run in one transaction, so the item type can no longer differ between the two collections after an interruption. The lookup before the writes and both log lines are kept; the first log line now follows the commit instead of sitting between the two writes. The Query and Criteria lines are unchanged so that record-ownership criteria added by another change merge without conflict.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemServiceImpl.java`:239-258.*

```java
import com.albertsons.meitem.mongo.MongoWriteTransactions;

    @Autowired(required = false)
    private MongoWriteTransactions mongoWriteTransactions = MongoWriteTransactions.DIRECT;

    public void deleteTransientData(String itemId) {
        // The transient records of the item are removed together or not at all; inside a caller's transaction the deletes join it.
        mongoWriteTransactions.run("delete-transient-item", () -> {
            transientComplianceRepository.deleteByItemId(itemId);
            transientHierarchyRepository.deleteByItemId(itemId);
            deleteTransientHierarchyV2(itemId);
            transientSellingAttributesRepository.deleteByItemId(itemId);
            itemTransientRepository.deleteById(itemId);
        });
    }

    public void deleteCorporateData(String itemId) {
        mongoWriteTransactions.run("delete-corporate-item", () -> {
            itemComplianceRepository.deleteByItemId(itemId);
            itemHierarchyRepository.deleteByItemId(itemId);
            sellingAttributesRepository.deleteByItemId(itemId);
            createItemOverviewRepository.deleteByItemId(itemId);
        });
    }
```

Each cleanup groups its repository deletes. Both methods are called from item-creation flows: when the caller already runs inside a transaction the deletes join it exactly as today, and only a call made outside any transaction (the corporate cleanup after a failed code assignment) gets its own transaction. No other statement of the creation flows changes.

**Notes:** Concurrent writers to the same documents now abort a transaction where today they interleave, so set the bounded retry value before enabling the switch. Delete filters without the owner field span every shard of the Global Cluster inside a transaction, which must be confirmed acceptable before the switch is enabled there. Undo by setting `meitem.mongo.transactions.enabled` to false.

---

#### P0-005: Blob uploads and deletes and their MongoDB metadata are separate non-atomic steps with check-then-act, collision-prone names, unchecked partial deletes and no orphan reconciliation

**Priority: P0 - Critical Resiliency Risks**

**Resiliency Related:** Yes

**Issue:** Blob writes and their MongoDB metadata are separate steps with exists-then-upload checks, collision-prone names, unchecked partial deletes, and no orphan reconciliation.

**What does this solve:** Removes the exists-then-upload race and the window in which a blob has no headers, turns metadata pointing to deleted files into reported orphan files, and makes every remaining divergence visible.

**Resiliency Impact:** A pod termination or a storage or database error between the two writes leaves orphan blobs, metadata pointing to deleted blobs, or duplicate rows; concurrent uploads of one file name collide, and partial purges report success.

**Recommended Fix:** Create blobs with their content type in one create-only request, replace exists-then-upload with a conditional create, report every possible orphan through a warning log and counter, delete image metadata before files, and replace spreadsheet metadata in one write; unique names and metadata-first asset deletes follow once agreed.

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java`:748-757

```java
					String fileName = Generators.timeBasedGenerator().generate().toString();
					BlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName);
					blobClient.upload(dataStream, file.getSize());
					log.info("Image upload complete");

					if (blobClient.exists()) {
						BlobHttpHeaders header =  new BlobHttpHeaders().setContentType(file.getContentType());
						blobImageUri = blobClient.getBlobUrl().toString();
						blobClient.setHttpHeaders(header);
						log.info("Image url: {}", blobImageUri);
```

**File:** `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:52-62

```java
    public void uploadDigitalAssets(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest, MultipartFile file) throws IOException {
        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);
        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);
        boolean blobExistsCheck = blobClient.exists();
        if (blobExistsCheck) {
            log.info("The File was already located on Azure Storage Blob. {}", StringUtils.normalizeSpace(uniqueFileName));
        } else {
            blobClient.upload(file.getInputStream(), file.getSize());
            log.info("The File is uploaded successfully on Azure Storage Blob. {}", StringUtils.normalizeSpace(uniqueFileName));
        }
        digitalAssetsMongoService.saveDigitalAssetsMetaData(digitalAssetsMetaDataRequest);
```

**File:** `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:66-74

```java
    public void deleteDigitalAssets(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest) {
        log.info("Deleting File from Storage Blob.");
        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);
        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);
        blobClient.delete();
        log.info("Deleted File from Storage Blob. {}", StringUtils.normalizeSpace(uniqueFileName));

        //Updating Status as Deleted for the DigitalAssetMetaData
        digitalAssetsMongoService.updateDigitalAssetsMetaData(digitalAssetsMetaDataRequest);
```

**File:** `src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java`:172-192

```java
        if (uploadStatus) {
            // Delete existing metadata for the same file name in the same section and UPC to avoid duplicates
            metadataRepository.findByFileNameAndFileExtensionAndUpcAndSection(
                    getFileNameWithoutExtension(originalFilename),
                    getFileExtension(originalFilename),
                    upc,
                    section
            ).ifPresent(metadataRepository::delete);


            DistributionSpreadsheetFileMetadataModel metadata = new DistributionSpreadsheetFileMetadataModel();
            metadata.setFileName(getFileNameWithoutExtension(originalFilename));
            metadata.setFileExtension(getFileExtension(originalFilename));
            metadata.setFileContentType(file.getContentType());
            metadata.setFileSizeBytes(file.getSize());
            metadata.setItemId(itemId);
            metadata.setUpc(upc);
            metadata.setSection(section);
            metadata.setUrl(blobClient.getBlobUrl());
            metadata.setAuditInfo(auditInfo);
            metadataRepository.save(metadata);
```

**File:** `src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java`:218-228

```java
					String fileName = Generators.timeBasedGenerator().generate().toString();
					BlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName.concat(".").concat(str[1]));
					
					blobClient.upload(dataStream, file.getSize());
					log.info("Image upload complete");
					
					if (blobClient.exists()) {
						BlobHttpHeaders header =  new BlobHttpHeaders().setContentType(file.getContentType());
						blobImageUri = blobClient.getBlobUrl();
						blobClient.setHttpHeaders(header);
						log.info("Image url: {}", blobImageUri);
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/SellingAttributesTabClear.java`:97-114

```java
	private void deleteImagesFromBlockStorage(ItemImageModel itemImageModel) {
		if (!Objects.isNull(itemImageModel) && !CollectionUtils.isEmpty(itemImageModel.getImages())) {
			itemImageModel.getImages().forEach(itemImage -> {
				String fileName = null;
				try {
					String imageUrl = itemImage.getImageUrl();
					fileName = imageUrl.substring(imageUrl.lastIndexOf("/") + 1);
					BlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName);
					blobClient.delete();
					
					if (!blobClient.exists()) {
						log.info("Image deleted: {}", fileName);
					} else {
						log.error("Image not deleted: {}", fileName);
					}
				} catch (Exception ex) {
					log.error("Error while deleting image: {}", fileName);
					log.error("Error is: {}", ex);
```

**File:** `src/main/java/com/albertsons/meitem/validation/FileValidation.java`:160-169

```java
            BlobClient blobClient = blobUtil.getBlobContainerClient().getBlobClient(multipartFile.getOriginalFilename());
            if (ObjectUtils.isNotEmpty(blobClient)) {
                blobClient.upload(multipartFile.getInputStream());
                blobUrl = blobClient.getBlobUrl();
                log.info("Uploaded file to blob : Blob Url {}", blobUrl);
            } else {
                log.info("File not uploaded to blob");
            }
            log.info("Saving DSD bulk upload file metadata, blobUrl : {}", blobUrl);
            saveFileMetadata(blobUrl, multipartFile, dsdBulkUploadRequest, itemDistributionResponseList);
```

**File:** `src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java`:274-294

```java
        blobStorageContainerClient.listBlobsByHierarchy(prefix).forEach(blobItem -> {
            String folderName = blobItem.getName();
            if (!folderName.endsWith("/")) return; // Only process folders
            String sectionFolderPrefix = folderName + expectedSectionPath;
            for (BlobItem sectionBlob : blobStorageContainerClient.listBlobs(new com.azure.storage.blob.models.ListBlobsOptions().setPrefix(sectionFolderPrefix), null)) {
                if (sectionBlob == null) continue;
                String blobName = sectionBlob.getName();
                if (blobName == null) continue;
                log.info("Deleting blob: {}", blobName);
                BlobClient blobClient = blobStorageContainerClient.getBlobClient(blobName);
                if (blobClient.exists()) {
                    blobClient.delete();
                } else {
                    log.info("Blob not found, skipping deletion: {}", blobName);
                }
            }
        });

        List<DistributionSpreadsheetFileMetadataModel> metadataList = metadataRepository.findByUpcAndSection(upc, section)
                .orElseThrow(() -> new MongodbDataNotFoundException("No metadata found for section: " + section));
        metadataRepository.deleteAll(metadataList);
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/utils/BlobWrites.java` (new file).*

```java
package com.albertsons.meitem.utils;

import com.azure.core.util.Context;
import com.azure.storage.blob.BlobClient;
import com.azure.storage.blob.models.BlobErrorCode;
import com.azure.storage.blob.models.BlobHttpHeaders;
import com.azure.storage.blob.models.BlobRequestConditions;
import com.azure.storage.blob.models.BlobStorageException;

import java.io.InputStream;

/** Blob writes that keep each change to one storage request and never replace an existing blob. */
public final class BlobWrites {

    // Matches any existing blob, so the request only creates; this is the same condition upload(data, length) sends today.
    private static final String ANY_ETAG = "*";

    private BlobWrites() {
    }

    /** Creates the blob with its content type in one request instead of upload, existence check and header update. */
    public static void createWithContentType(BlobClient blobClient, InputStream data, long length, String contentType) {
        blobClient.uploadWithResponse(data, length, null, new BlobHttpHeaders().setContentType(contentType), null, null,
                new BlobRequestConditions().setIfNoneMatch(ANY_ETAG), null, Context.NONE);
    }

    /** Creates the blob only when the name is free; returns false when it already exists, without a separate existence check. */
    public static boolean createIfAbsent(BlobClient blobClient, InputStream data, long length) {
        try {
            blobClient.upload(data, length);
            return true;
        } catch (BlobStorageException ex) {
            if (BlobErrorCode.BLOB_ALREADY_EXISTS.equals(ex.getErrorCode())) {
                return false;
            }
            throw ex;
        }
    }
}
```

Two helpers that keep each blob change to one storage request. createWithContentType sends the content and the content type together with the same create-only condition upload(data, length) uses today, so a blob never exists without its content type and no existence re-check is needed. createIfAbsent performs today's create-only upload and turns the 'already exists' answer into false, which replaces the separate existence check that two concurrent requests could race.

*Target `src/main/java/com/albertsons/meitem/utils/BlobOrphanCandidates.java` (new file).*

```java
package com.albertsons.meitem.utils;

import com.albertsons.meitem.observability.FailureSignals;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

/**
 * Reports a stored file that may have lost its metadata reference, so it can be found and cleaned up later.
 * The warning log line and the outcome counter are the record until a durable register is chosen.
 */
@Slf4j
@Component
public class BlobOrphanCandidates {

    /** Used where no Spring bean is wired, for example in services built by hand in unit tests. */
    public static final BlobOrphanCandidates LOG_ONLY = new BlobOrphanCandidates();

    static final String OUTCOME = "blob_orphan_candidate";

    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    public void record(String operation, String blobName, Throwable cause) {
        if (blobName == null) {
            return;
        }
        log.warn("Blob {} may be unreferenced after {} failed: {}", blobName, operation,
                cause == null ? "unknown" : cause.getClass().getSimpleName());
        failureSignals.operationOutcome(operation, OUTCOME);
    }
}
```

Reports a file that may have lost its metadata reference after a failure between the two stores: one warning log line with the blob name and failing operation, plus an outcome counter through the shared failure-signal interface. It never deletes anything; a durable register and cleanup are a separate decision.

*Target `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:52-62.*

```java
import com.albertsons.meitem.utils.BlobOrphanCandidates;
import com.albertsons.meitem.utils.BlobWrites;

    @Autowired(required = false)
    private BlobOrphanCandidates blobOrphanCandidates = BlobOrphanCandidates.LOG_ONLY;

    @Override
    public void uploadDigitalAssets(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest, MultipartFile file) throws IOException {
        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);
        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);
        // One conditional create replaces exists-then-upload, so two concurrent uploads of the same name cannot race.
        boolean created = BlobWrites.createIfAbsent(blobClient, file.getInputStream(), file.getSize());
        if (created) {
            log.info("The File is uploaded successfully on Azure Storage Blob. {}", StringUtils.normalizeSpace(uniqueFileName));
        } else {
            log.info("The File was already located on Azure Storage Blob. {}", StringUtils.normalizeSpace(uniqueFileName));
        }
        try {
            digitalAssetsMongoService.saveDigitalAssetsMetaData(digitalAssetsMetaDataRequest);
        } catch (RuntimeException ex) {
            if (created) {
                blobOrphanCandidates.record("digital-asset-upload", uniqueFileName, ex);
            }
            throw ex;
        }
    }
```

The existence check and the upload become one conditional create, so two concurrent uploads of the same name no longer race; an existing file still leads to the 'already located' log and the metadata save, as today. If the metadata save fails after this request created the file, the file is reported for cleanup and the same exception is rethrown.

*Target `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:66-74.*

```java
    @Override
    public void deleteDigitalAssets(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest) {
        // Metadata is marked deleted first, so a failure can leave an unreferenced file to clean up but never active metadata without its file.
        digitalAssetsMongoService.updateDigitalAssetsMetaData(digitalAssetsMetaDataRequest);

        log.info("Deleting File from Storage Blob.");
        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);
        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);
        try {
            blobClient.delete();
        } catch (RuntimeException ex) {
            blobOrphanCandidates.record("digital-asset-delete", uniqueFileName, ex);
            throw ex;
        }
        log.info("Deleted File from Storage Blob. {}", StringUtils.normalizeSpace(uniqueFileName));
    }
```

Reverses the order: the metadata status is set to deleted first, then the file is deleted. A failure part-way can then only leave an unreferenced file, which is reported for cleanup, instead of active metadata pointing to a deleted file. Every failure still throws.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java`:748-757.*

```java
import com.albertsons.meitem.utils.BlobOrphanCandidates;
import com.albertsons.meitem.utils.BlobWrites;

	@Autowired(required = false)
	private BlobOrphanCandidates blobOrphanCandidates = BlobOrphanCandidates.LOG_ONLY;

	// updateItemImageFileAndMetadata: replaces upload, exists() and setHttpHeaders with one request.
					String fileName = Generators.timeBasedGenerator().generate().toString();
					BlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName);
					BlobWrites.createWithContentType(blobClient, dataStream, file.getSize(), file.getContentType());
					log.info("Image upload complete");
					blobImageUri = blobClient.getBlobUrl();
					log.info("Image url: {}", blobImageUri);

	// updateItemImageFileAndMetadata: the metadata save that follows the unchanged field updates.
					try {
						updatedRecord = itemImageMetadataV3Repository.save(odsImage);
					} catch (RuntimeException ex) {
						blobOrphanCandidates.record("item-image-update", fileName, ex);
						throw ex;
					}

	// updateItemImageFileAndMetadata_V4: the same two edits.
				 String fileName = Generators.timeBasedGenerator().generate().toString();
				 BlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName);
				 BlobWrites.createWithContentType(blobClient, dataStream, file.getSize(), file.getContentType());
				 log.info("Image upload complete");
				 blobImageUri = blobClient.getBlobUrl();
				 log.info("Image url: {}", blobImageUri);

				 try {
					 updatedRecord = itemImageMetadataV4Repository.save(odsImage);
				 } catch (RuntimeException ex) {
					 blobOrphanCandidates.record("item-image-update", fileName, ex);
					 throw ex;
				 }
```

In both image-update methods the upload, the existence check and the separate header update become one create request that carries the content type, so no blob can be left without it. The metadata field updates are unchanged; if the metadata save then fails, the new file is reported for cleanup and the exception is rethrown unchanged.

*Target `src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java`:218-228.*

```java
import com.albertsons.meitem.utils.BlobOrphanCandidates;
import com.albertsons.meitem.utils.BlobWrites;

	@Autowired(required = false)
	private BlobOrphanCandidates blobOrphanCandidates = BlobOrphanCandidates.LOG_ONLY;

	@Override
	public ItemImageWrapperResponse_V3 uploadItemImage_V3(List<MultipartFile> files, String upc, String vendorId, String imageSource) {

		//Call existing get from database
		List<ItemImageMetaDataModel_V3> existingCollection = itemImageMetadataV3Repository.findByUpcAndVendorIdAndImageSource(upc, vendorId, imageSource);
		int maxImageSequence = getMaxSequence(existingCollection);
		log.info("maxImageSequence: {}", maxImageSequence);
		
		List<ItemImageValidationResponse_V3> responseList_V3 = new ArrayList<ItemImageValidationResponse_V3>();
		List<ItemImageMetaDataModel_V3> itemMongoList_V3 = new ArrayList<ItemImageMetaDataModel_V3>();
		String itemId = itemTransientRepository.findByGtin(upc)
				.map(ItemTransientModel::getId)
				.orElseGet(() -> Optional.ofNullable(itemOverviewRepository.findByUpc(upc))
						.map(ItemOverviewModel::getItemId)
						.orElse(null));
		// Files written by this request; if the request fails before their metadata is saved, they are reported for cleanup.
		List<String> createdBlobNames = new ArrayList<>();
		List<ItemImageMetaDataModel_V3> savedCollection;
		try {
			files.stream().forEach(file -> {
				String blobImageUri = null;
				int imageSequence = maxImageSequence + itemMongoList_V3.size() + 1;
				try (InputStream dataStream = file.getInputStream()) {
					ItemImageValidationResponse_V3 reponse_V3 = new ItemImageValidationResponse_V3();
					reponse_V3.setFileName(file.getOriginalFilename());
					log.info("Checking image Data Quality");
					ImageMetadata validateResponse = itemImageServiceImpl.validateImageFile(file);
					if(validateResponse != null && validateResponse.isValid()) {
						log.info("Image Data Quality passed !!!");

						String[] str = file.getOriginalFilename().split("\\.");

						String fileName = Generators.timeBasedGenerator().generate().toString();
						String blobName = fileName.concat(".").concat(str[1]);
						BlobClient blobClient = blobStorageContainerClient.getBlobClient(blobName);

						// One request creates the blob with its content type; no blob is left without it.
						BlobWrites.createWithContentType(blobClient, dataStream, file.getSize(), file.getContentType());
						createdBlobNames.add(blobName);
						log.info("Image upload complete");
						blobImageUri = blobClient.getBlobUrl();
						log.info("Image url: {}", blobImageUri);

						// add each image metadata in the mongo collection list to insert into ODS
						log.info("Add image metdata into Mongo collection list");
						itemMongoList_V3.add(new ItemImageMetaDataModel_V3(null, upc, itemId, vendorId, imageSource,
								imageSequence,blobImageUri,null,null,
								(file.getSize()/1024)+"KB", file.getOriginalFilename(), createNewChangeInfo(),null));

					} else {
						log.info("Image Data Quality Failed !!!");
						reponse_V3.setImageUrl(GlobalConstants.EMPTY);
						reponse_V3.setErrorDescription(validateResponse != null ? validateResponse.getErrorDescription() : new ValidationResponse[]{});
						reponse_V3.setImageSequence(0);
						reponse_V3.setValid(validateResponse != null && validateResponse.isValid());
						responseList_V3.add(reponse_V3);
					}

				} catch (IOException e) {
					log.error(IMAGE_UPLOAD_EXCEPTION, e);
					throw new ItemImageUploadFailedException(ITEM_IMAGE_UPLOAD_EXCEPTION_MSG);
				}
			}); // for loop ends

			// Save Collection of Images metadata into ODS
			log.info("Saving Bulk image metadata collection into MongoDB ODS");
			for(ItemImageMetaDataModel_V3 oneMongoRecord : itemMongoList_V3) {
				log.info("One Mongo Record: {}", StringUtils.normalizeSpace(oneMongoRecord.toString()));
			}

			savedCollection = itemImageMetadataV3Repository.saveAll(itemMongoList_V3);
		} catch (RuntimeException ex) {
			createdBlobNames.forEach(blobName -> blobOrphanCandidates.record("item-image-upload", blobName, ex));
			throw ex;
		}

		// update lifecycle and workflow post CIC creation if all selling attributes are present
		sellingAttributesServiceImpl.updateLifecycleAndWorkflow(upc);
		
		Collections.sort(savedCollection,Comparator.comparing(ItemImageMetaDataModel_V3::getImageSequence));
		
		ItemImageWrapperResponse_V3 wrapperResponse = new ItemImageWrapperResponse_V3();
		for(ItemImageMetaDataModel_V3 eachMongoRecord : savedCollection) {
			ItemImageValidationResponse_V3 reponse_V3 = new ItemImageValidationResponse_V3();
			reponse_V3.setId(eachMongoRecord.getId());
			reponse_V3.setImageSequence(eachMongoRecord.getImageSequence());
			try {
				/*reponse_V3.setImageUrl(URLEncoder.encode(eachMongoRecord.getImageUrl()
						.concat("?").concat(sasToken), "UTF-8"));*/
				reponse_V3.setImageUrl(URLEncoder.encode(eachMongoRecord.getImageUrl()
						.concat("?").concat(readonlySasToken), "UTF-8"));
			} catch (UnsupportedEncodingException e) {
				log.error("Error when encoding image url: {}", e.getMessage());
			}
			reponse_V3.setFileName(eachMongoRecord.getFileName());
			reponse_V3.setFileSize(eachMongoRecord.getFileSize());
			reponse_V3.setImageType(eachMongoRecord.getImageType());
			reponse_V3.setAlttext(eachMongoRecord.getAlttext());
			reponse_V3.setChangeInfo(eachMongoRecord.getChangeInfo());
			reponse_V3.setValid(true);
			responseList_V3.add(reponse_V3);			
		}
		log.info("Images count {}", responseList_V3.size());
		wrapperResponse.setUpc(upc);
		wrapperResponse.setVendorId(vendorId);
		wrapperResponse.setImageSource(imageSource);
		wrapperResponse.setMessage(null);
		
		wrapperResponse.getResponseCollection().addAll(responseList_V3);
		return wrapperResponse;

	}
```

Each image is created with its content type in one request, and the names of the files this request created are kept. If any later file or the bulk metadata save fails, every file created by the request is reported for cleanup and the same exception is rethrown. Validation, sequencing, the response and the lifecycle update are unchanged.

*Target `src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java`:218-228.*

```java
	// uploadItemImage: a new name per upload, so two uploads of the same file name for one UPC never collide.
				String fileName = "".concat(upc).concat("_")
						.concat(Generators.timeBasedGenerator().generate().toString())
						.concat("_").concat(file.getOriginalFilename());
```

Legacy image uploads are stored under a name that adds a time-based unique part between the UPC and the original file name, so two uploads of the same file name for one UPC no longer collide and fail. The returned storage URL changes shape.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/SellingAttributesTabClear.java`:97-114.*

```java
import com.albertsons.meitem.utils.BlobOrphanCandidates;

	@Autowired(required = false)
	private BlobOrphanCandidates blobOrphanCandidates = BlobOrphanCandidates.LOG_ONLY;

	@Override
	public String clearAttributes(String itemId) {
		Integer deletedRecordCount = 0;
		String status = null;

		try {
			deletedRecordCount = createItemOverviewRepository.findByItemId(itemId).map(model -> {
				List<ItemImageModel> itemImageModelList = itemImageRepository.findListByUpc(model.getUpc());
				// Image metadata goes first: a failure before the files are deleted leaves unreferenced files, never metadata for deleted files.
				itemImageRepository.deleteByUpc(model.getUpc());
				itemImageModelList.forEach(itemImageModel -> deleteImagesFromBlockStorage(itemImageModel));
				return sellingAttributesRepository.deleteByItemId(model.getItemId());
			}).orElse(0);

			if (deletedRecordCount > 0) {
				status = GlobalConstants.DOCUMENT_DELETED;
			} else {
				status = GlobalConstants.NO_DATA_FOUND;
			}

		} catch (Exception e) {
			log.error("Error while deleting in mongo collection - {}", e);
			throw new TabClearException(
					GlobalConstants.DOCUMENT_DELETE_ERROR.concat(".Due to ").concat(e.getClass().getSimpleName()));
		}

		return status;
	}

	private void deleteImagesFromBlockStorage(ItemImageModel itemImageModel) {
		if (!Objects.isNull(itemImageModel) && !CollectionUtils.isEmpty(itemImageModel.getImages())) {
			itemImageModel.getImages().forEach(itemImage -> {
				String fileName = null;
				try {
					String imageUrl = itemImage.getImageUrl();
					fileName = imageUrl.substring(imageUrl.lastIndexOf("/") + 1);
					BlobClient blobClient = blobStorageContainerClient.getBlobClient(fileName);
					// One conditional delete per file replaces delete-then-exists; a file that is already gone counts as removed.
					if (blobClient.deleteIfExists()) {
						log.info("Image deleted: {}", fileName);
					} else {
						log.info("Image already absent: {}", fileName);
					}
				} catch (Exception ex) {
					log.error("Error while deleting image: {}", fileName);
					log.error("Error is: {}", ex);
					// The metadata is already gone, so the file is reported for cleanup instead of being lost track of.
					blobOrphanCandidates.record("tab-clear-image-delete", fileName, ex);
				}
			});
		}
	}
```

The image metadata is deleted before the image files, so a database failure leaves the files and their metadata intact instead of metadata pointing to deleted files. Each file is deleted with one conditional call; a file that cannot be deleted is still logged and skipped as today and is also reported for cleanup. The returned status and the exception on database failure are unchanged.

*Target `src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java`:172-192.*

```java
        if (uploadStatus) {
            // Replace the metadata row for the same file in one write (same id) instead of delete-then-insert,
            // so an interruption cannot leave the uploaded file without metadata.
            Optional<DistributionSpreadsheetFileMetadataModel> existing = metadataRepository.findByFileNameAndFileExtensionAndUpcAndSection(
                    getFileNameWithoutExtension(originalFilename),
                    getFileExtension(originalFilename),
                    upc,
                    section
            );

            DistributionSpreadsheetFileMetadataModel metadata = new DistributionSpreadsheetFileMetadataModel();
            existing.ifPresent(previous -> metadata.setId(previous.getId()));
            metadata.setFileName(getFileNameWithoutExtension(originalFilename));
            metadata.setFileExtension(getFileExtension(originalFilename));
            metadata.setFileContentType(file.getContentType());
            metadata.setFileSizeBytes(file.getSize());
            metadata.setItemId(itemId);
            metadata.setUpc(upc);
            metadata.setSection(section);
            metadata.setUrl(blobClient.getBlobUrl());
            metadata.setAuditInfo(auditInfo);
            metadataRepository.save(metadata);
        }
```

After a successful upload, an existing metadata row for the same file is replaced in one write that keeps its id, instead of a delete followed by an insert, so an interruption can no longer leave the uploaded file without metadata. The saved fields are the same as today. The shared response list handling before this block is untouched.

*Target `src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java`:274-294.*

```java
import com.albertsons.meitem.utils.BlobOrphanCandidates;

    @Autowired(required = false)
    private BlobOrphanCandidates blobOrphanCandidates = BlobOrphanCandidates.LOG_ONLY;

    public DistributionSpreadsheetFileDeleteResponse deleteAllDistributionSpreadsheetFilesForSection(String upc, String section) throws IOException{
        String itemId = String.valueOf(RequestContextManager.getValue(GlobalConstants.ITEM_ID));

        // Pad UPC with leading zeros to ensure it is 14 digits before being saved
        upc = normalizeUpc(upc);

        validateItemIdAndUpcAndSection(itemId, upc, section);

        // Metadata goes first, so a failure part-way leaves unreferenced files to clean up, never metadata for deleted files.
        List<DistributionSpreadsheetFileMetadataModel> metadataList = metadataRepository.findByUpcAndSection(upc, section)
                .orElseThrow(() -> new MongodbDataNotFoundException("No metadata found for section: " + section));
        metadataRepository.deleteAll(metadataList);
        log.info("Metadata deleted for section: {}, upc: {}, itemId: {}", section, upc, itemId);

        // Build the prefix to match all upc folders for this itemId
        String prefix = itemId + "-";
        String expectedSectionPath = "DistributionSpreadsheet/" + section + "/";
        List<String> failedBlobs = new ArrayList<>();
        blobStorageContainerClient.listBlobsByHierarchy(prefix).forEach(blobItem -> {
            String folderName = blobItem.getName();
            if (!folderName.endsWith("/")) return; // Only process folders
            String sectionFolderPrefix = folderName + expectedSectionPath;
            for (BlobItem sectionBlob : blobStorageContainerClient.listBlobs(new com.azure.storage.blob.models.ListBlobsOptions().setPrefix(sectionFolderPrefix), null)) {
                if (sectionBlob == null) continue;
                String blobName = sectionBlob.getName();
                if (blobName == null) continue;
                log.info("Deleting blob: {}", blobName);
                try {
                    if (!blobStorageContainerClient.getBlobClient(blobName).deleteIfExists()) {
                        log.info("Blob not found, skipping deletion: {}", blobName);
                    }
                } catch (RuntimeException ex) {
                    failedBlobs.add(blobName);
                    blobOrphanCandidates.record("distribution-section-purge", blobName, ex);
                }
            }
        });

        // Each file's outcome reaches the caller: a partial purge is no longer reported as complete.
        boolean complete = failedBlobs.isEmpty();
        return DistributionSpreadsheetFileDeleteResponse.builder()
                .deleteStatus(complete)
                .deleteStatusMessage(complete
                        ? "All files deleted successfully for section: " + section
                        : "Metadata deleted for section: " + section + "; files not deleted: " + String.join(", ", failedBlobs))
                .build();
    }
```

The section purge deletes the metadata first and then each file with its own outcome. A file that cannot be deleted is reported for cleanup and named in the response, which then reports deleteStatus false instead of success. A section with no metadata now fails before any file is deleted.

*Target `src/main/java/com/albertsons/meitem/validation/FileValidation.java`:160-169.*

```java
    // A new archive name per upload, so two uploads with the same file name never reject or replace each other.
    static String archiveBlobName(String itemId, String originalFilename) {
        return itemId + "/" + UUID.randomUUID() + "/" + originalFilename;
    }

    // dsdDistributionBulkUpload: the archive upload uses the per-upload name.
            BlobClient blobClient = blobUtil.getBlobContainerClient()
                    .getBlobClient(archiveBlobName(dsdBulkUploadRequest.getItemId(), multipartFile.getOriginalFilename()));
```

The DSD bulk-upload archive is stored under the item id and a random unique part followed by the original file name, so a second upload of the same file name no longer fails after the distributions were already saved. The stored archive URL changes shape.

*No code proposed; requires a durable store and owner for orphan candidates, a cleanup job or storage lifecycle policy, the grace age before removal, the region that runs cleanup, and the storage soft-delete settings.*

**Notes:** The orphan report is a log line and a counter rather than a durable record, so cleanup stays manual until a reconciliation store, grace age, and owning region are chosen. A new naming scheme cannot rename blobs already stored, so readers must accept both name shapes. Undo by restoring the previous call sequences; no data or index change is involved.

**MSFT Reference:** [AKS scheduler and pod lifecycle best practices](https://learn.microsoft.com/azure/aks/operator-best-practices-scheduler)

## P1 — High Priority Resiliency (11)

### Resilience Patterns / Connection Management

#### P1-001: Outbound HTTP, token, JWKS and Blob Storage calls have no connect, read or overall deadline

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Outbound HTTP, token, key-set, and Blob Storage calls have no connect, read, or overall deadline, and every blocking wait is unbounded.

**What does this solve:** Once deployment values exist, a blackholed or half-open dependency no longer holds request, async, or bulk threads indefinitely, and operators review every outbound budget in one place.

**Resiliency Impact:** A slow dependency or half-open connection holds Tomcat, async, and bulk-upload threads until the remote side closes; one degraded dependency exhausts a region's capacity for unrelated item APIs while readiness stays UP.

**Recommended Fix:** Bind a `meitem.http` settings block (connect and response timeouts per dependency, a Blob per-try bound, blank meaning unset) and apply it through an `OutboundClients` component: connect timeouts everywhere, response timeouts where failures already propagate, and the remaining response timeouts once the caller-facing outcome is agreed.

**File:** `src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java`:11-27

```java
@Configuration
public class RestTemplateConfig {

    @Bean("restTemplate")
    public RestTemplate restTemplate() {
        return new RestTemplate();
    }

    @Bean("workflowRestTemplate")
    public RestTemplate workflowRestTemplate(WorkflowConfig workflowConfig) {
        return new RestTemplateBuilder()
                .defaultHeader(HttpHeaders.ACCEPT, MediaType.ALL_VALUE)
                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .uriTemplateHandler(new DefaultUriBuilderFactory(workflowConfig.getBaseUrl()))
                .build();
    }
}
```

**File:** `src/main/java/com/albertsons/meitem/configuration/WebClientConfig.java`:14-43

```java
@Configuration
@Slf4j
public class WebClientConfig implements WebFluxConfigurer {

    @Value("${1ws.gdsn.baseUrl}")
    private String gdsnBaseUrl;

    @Value("${webclient.max-in-memory-size}")
    private int maxInMemorySize;

    @Value("${meitem.batch.serviceToServiceBaseUrl}")
    private String serviceToServiceBaseUrl;

    @Bean
    @Primary
    public WebClient getWebClient() {
        return WebClient.builder().exchangeStrategies(ExchangeStrategies.builder()
                .codecs(clientCodecConfigurer -> clientCodecConfigurer.defaultCodecs().maxInMemorySize(maxInMemorySize))
                .build()).baseUrl(gdsnBaseUrl).defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
            .build();
    }

    @Bean
    public WebClient emailSenderWebClient() {
        return WebClient.builder()
                .baseUrl(serviceToServiceBaseUrl)
                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .build();
    }
}
```

**File:** `src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java`:421-434

```java
    public NextItemResponse getNextItem() throws Exception {
        try {
            HttpEntity<ItemListRequest> reqHeader = new HttpEntity<>(headers);
            URIBuilder uriBuilder = new URIBuilder(workflowConfig.getBaseUrl());
            URI uri = uriBuilder.setPath(uriBuilder.getPath() + workflowConfig.getNextItemPath()).build();
            log.info("Workflow service next item  endpoint : load balancer url : {} ", uriBuilder.getPath());

            NextItemResponse nextItemResponse = WebClient.builder().build().get().uri(uri).headers(httpHeaders -> {
                httpHeaders.addAll(reqHeader.getHeaders());
                httpHeaders.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));
            }).retrieve().bodyToMono(NextItemResponse.class).onErrorResume(e -> Mono.empty()).block();

            log.info("Received next item response from Workflow service : {} ", objectMapper.writeValueAsString(nextItemResponse));
            return nextItemResponse;
```

**File:** `src/main/java/com/albertsons/meitem/service/batch/v4Upload/impl/ItemBatchServiceV4Impl.java`:35-60

```java
    public BulkItemResponse getBulkItemV4UploadResponse(MultipartFile multipartFile) throws Exception{
        String authRole = String.valueOf(RequestContextManager.getValue(GlobalConstants.AUTHROLE));
        AuthRole role = AuthRole.fromCode(authRole);
        String gln = httpServletRequest.getParameter(GlobalConstants.GLN) != null ? httpServletRequest.getParameter(GlobalConstants.GLN) : StringUtils.EMPTY;
        String vendorName = httpServletRequest.getParameter(GlobalConstants.VENDOR_NAME) != null ? httpServletRequest.getParameter(GlobalConstants.VENDOR_NAME) : StringUtils.EMPTY;
        String vendorNumber = "";
        if (role == AuthRole.VENDOR_USER) {
            vendorNumber =  ObjectUtils.isNotEmpty(RequestContextManager.getValue(GlobalConstants.VENDOR_ID)) ? String.valueOf(RequestContextManager.getValue(GlobalConstants.VENDOR_ID)) : ((List<String>) RequestContextManager.getValue(GlobalConstants.VENDOR_NUMBERS)).get(0);

        } else {
            vendorNumber = String.valueOf(RequestContextManager.getValue(GlobalConstants.VENDOR_ID));

        }
        WebClient webClient = WebClient.builder().baseUrl(baseUrl).exchangeStrategies(ExchangeStrategies.builder()
                .codecs(codecs -> codecs.defaultCodecs().maxInMemorySize(unlimitedBuffer)).build()).build();
        MultipartBodyBuilder builder = new MultipartBodyBuilder();
        builder.part(GlobalConstants.FILE, multipartFile.getResource());
        builder.part(GlobalConstants.VENDOR_NAME, vendorName);
        builder.part(GlobalConstants.GLN, gln);
        return webClient.post().uri(GlobalConstants.V4_UPLOAD_URI)
                .header(HttpHeaders.CONTENT_TYPE, MediaType.MULTIPART_FORM_DATA_VALUE)
                .header(GlobalConstants.AUTHROLE, String.valueOf(RequestContextManager.getValue(GlobalConstants.AUTHROLE)))
                .header(GlobalConstants.VENDOR_NUMBER,vendorNumber)
                .header(GlobalConstants.AUTHORIZATION,httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                .body(BodyInserters.fromMultipartData(builder.build())).retrieve().bodyToMono(BulkItemResponse.class)
                .block();
```

**File:** `src/main/java/com/albertsons/meitem/utils/APIMUtil.java`:30-58

```java
    public String getAPIMToken(){
        String token = "";
        Map<String, String> configValues = apimConfig.getApim();
        String uri = configValues.get("url");
      
        HttpHeaders headers = setHeaders(configValues);
        MultiValueMap<String,String> params = setParams(configValues);
        HttpEntity<?> entity = new HttpEntity<>(params,headers);

        try {
            ResponseEntity<APIMTokenResponse> response = restTemplate.postForEntity(uri,entity,APIMTokenResponse.class);
            if (response != null && response.getStatusCodeValue() == 200) {
                APIMTokenResponse responseBody = response.getBody();
                if (responseBody != null ) {
                    token = responseBody.getAccess_token();
                }
            }
        } catch (Exception e) {
            log.error("caught Exception during rest template call",e);
        }

        return token;
    }

    public MultiValueMap<String, String> setParams(Map<String, String> configValues) {
        MultiValueMap<String, String> params = new LinkedMultiValueMap<>();
        params.add("client_id",configValues.get("clientId"));
        params.add("client_secret",configValues.get("clientSecret"));
        params.add("grant_type",configValues.get("grantType"));
```

**File:** `src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java`:164-179

```java
    private static boolean validateImageTemplateUrlCommon(String imageUrl) {
        URL obj = null;
        HttpURLConnection connection = null;
        int responseCode = 0;
        boolean isValid = false;
        try {
            obj = new URL(imageUrl);
            connection = (HttpURLConnection) obj.openConnection();
            connection.setRequestMethod("HEAD");
            responseCode = connection.getResponseCode();
            connection.disconnect();
            isValid = (responseCode == HttpStatus.OK.value());
        } catch (IOException e) {
            throw new ImageTemplateURLException("Exception during Validating imageURL " + e);
        }
        return isValid;
```

**File:** `src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java`:13-27

```java
@Configuration
public class BlobConfiguration {

    @Value("${blobStorageUrl}")
    String blobStorageUrl;

    @Value("${blobContainer}")
    String blobContainer;

    
	@Bean
	public BlobContainerClient blobStorageContainerClient() throws URISyntaxException {
		BlobServiceClient blobServiceClient = new BlobServiceClientBuilder().endpoint(blobStorageUrl).buildClient();
		System.out.println("In BlobConfiguration, blob container client received");
		return blobServiceClient.getBlobContainerClient(blobContainer);
```

**File:** `src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java`:274-294

```java
        blobStorageContainerClient.listBlobsByHierarchy(prefix).forEach(blobItem -> {
            String folderName = blobItem.getName();
            if (!folderName.endsWith("/")) return; // Only process folders
            String sectionFolderPrefix = folderName + expectedSectionPath;
            for (BlobItem sectionBlob : blobStorageContainerClient.listBlobs(new com.azure.storage.blob.models.ListBlobsOptions().setPrefix(sectionFolderPrefix), null)) {
                if (sectionBlob == null) continue;
                String blobName = sectionBlob.getName();
                if (blobName == null) continue;
                log.info("Deleting blob: {}", blobName);
                BlobClient blobClient = blobStorageContainerClient.getBlobClient(blobName);
                if (blobClient.exists()) {
                    blobClient.delete();
                } else {
                    log.info("Blob not found, skipping deletion: {}", blobName);
                }
            }
        });

        List<DistributionSpreadsheetFileMetadataModel> metadataList = metadataRepository.findByUpcAndSection(upc, section)
                .orElseThrow(() -> new MongodbDataNotFoundException("No metadata found for section: " + section));
        metadataRepository.deleteAll(metadataList);
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/configuration/http/OutboundHttpProperties.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

import lombok.Getter;
import lombok.Setter;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.util.HashMap;
import java.util.Map;

@Component
@ConfigurationProperties(prefix = "meitem.http")
@Getter
@Setter
public class OutboundHttpProperties {

    // Keyed by the dependency names in OutboundClients; a missing or blank value means no timeout, as today.
    private Map<String, Client> clients = new HashMap<>();

    private Blob blob = new Blob();

    @Getter
    @Setter
    public static class Client {
        private Duration connectTimeout;
        private Duration responseTimeout;
    }

    @Getter
    @Setter
    public static class Blob {
        // Upper bound for one Blob Storage request try; the SDK keeps its own retry count and delays.
        private Duration tryTimeout;
    }
}
```

Deployment-valued timeout settings per outbound dependency under meitem.http: connect timeout and response timeout per named client, plus one per-try bound for Blob Storage. Every value is optional and a missing or blank value means no timeout, which is today's behavior; no number is chosen in code.

*Target `src/main/java/com/albertsons/meitem/configuration/http/OutboundClients.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

import com.azure.storage.blob.BlobServiceClientBuilder;
import com.azure.storage.common.policy.RequestRetryOptions;
import io.netty.channel.ChannelOption;
import org.springframework.beans.factory.DisposableBean;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.client.reactive.ReactorClientHttpConnector;
import org.springframework.stereotype.Component;
import org.springframework.web.reactive.function.client.WebClient;
import reactor.core.publisher.Mono;
import reactor.netty.http.client.HttpClient;

import java.time.Duration;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;

@Component
public class OutboundClients implements DisposableBean {

    public static final String WORKFLOW = "workflow";
    public static final String ENRICHMENT_GATEWAY = "enrichment-gateway";
    public static final String VENDOR = "vendor";
    public static final String IMT = "imt";
    public static final String PARTNER_EMAIL = "partner-email";
    public static final String MEITEM_API = "meitem-api";
    public static final String BATCH = "batch";
    public static final String SHARED_REST_TEMPLATE = "shared-rest-template";
    public static final String SHARED_WEB_CLIENT = "shared-web-client";
    public static final String BATCH_EMAIL = "batch-email";
    public static final String IMAGE_URL = "image-url";
    public static final String JWKS = "jwks";

    static final Set<String> DEPENDENCIES = Set.of(WORKFLOW, ENRICHMENT_GATEWAY, VENDOR, IMT, PARTNER_EMAIL, MEITEM_API, BATCH,
            SHARED_REST_TEMPLATE, SHARED_WEB_CLIENT, BATCH_EMAIL, IMAGE_URL, JWKS);

    // For objects built without Spring (unit tests, hand-made instances): nothing is configured, so every call behaves as before.
    public static final OutboundClients DEFAULTS = new OutboundClients(new OutboundHttpProperties(), false);

    private final OutboundHttpProperties properties;
    private final boolean managed;
    private final Map<String, ReactorClientHttpConnector> connectors = new ConcurrentHashMap<>();

    @Autowired
    public OutboundClients(OutboundHttpProperties properties) {
        this(properties, true);
    }

    private OutboundClients(OutboundHttpProperties properties, boolean managed) {
        this.properties = properties;
        this.managed = managed;
        validate(properties);
        if (managed) {
            UrlConnectionTimeouts.register(IMAGE_URL, urlConnectionTimeouts(IMAGE_URL));
            UrlConnectionTimeouts.register(JWKS, urlConnectionTimeouts(JWKS));
        }
    }

    // Connect and response timeouts of the dependency; a plain builder (today's client) when neither is set.
    public WebClient.Builder builder(String dependency) {
        return builderWith(dependency, true);
    }

    // Connect timeout only, for calls whose handling of a slow response is not decided yet.
    public WebClient.Builder connectBoundedBuilder(String dependency) {
        return builderWith(dependency, false);
    }

    public <T> Mono<T> deadline(Mono<T> call, String dependency) {
        Duration timeout = responseTimeout(dependency);
        return timeout == null ? call : call.timeout(timeout);
    }

    public Duration connectTimeout(String dependency) {
        return client(dependency).getConnectTimeout();
    }

    public Duration responseTimeout(String dependency) {
        return client(dependency).getResponseTimeout();
    }

    public UrlConnectionTimeouts urlConnectionTimeouts(String dependency) {
        return new UrlConnectionTimeouts(millis(connectTimeout(dependency)), millis(responseTimeout(dependency)));
    }

    public BlobServiceClientBuilder configureBlob(BlobServiceClientBuilder builder) {
        Duration tryTimeout = properties.getBlob().getTryTimeout();
        if (tryTimeout != null) {
            // Only the per-try bound changes: null keeps the SDK default policy, try count and delays.
            builder.retryOptions(new RequestRetryOptions(null, null, tryTimeout, null, null, null));
        }
        return builder;
    }

    @Override
    public void destroy() {
        if (managed) {
            UrlConnectionTimeouts.register(IMAGE_URL, UrlConnectionTimeouts.NONE);
            UrlConnectionTimeouts.register(JWKS, UrlConnectionTimeouts.NONE);
        }
    }

    private WebClient.Builder builderWith(String dependency, boolean withResponseTimeout) {
        Duration connect = connectTimeout(dependency);
        Duration response = withResponseTimeout ? responseTimeout(dependency) : null;
        if (connect == null && response == null) {
            return WebClient.builder();
        }
        String key = withResponseTimeout ? dependency : dependency + "#connect-only";
        return WebClient.builder().clientConnector(connectors.computeIfAbsent(key, k -> connector(connect, response)));
    }

    private static ReactorClientHttpConnector connector(Duration connect, Duration response) {
        // The default WebClient connector is HttpClient.create().compress(true); only the timeouts are added.
        HttpClient httpClient = HttpClient.create().compress(true);
        if (connect != null) {
            httpClient = httpClient.option(ChannelOption.CONNECT_TIMEOUT_MILLIS, Math.toIntExact(connect.toMillis()));
        }
        if (response != null) {
            httpClient = httpClient.responseTimeout(response);
        }
        return new ReactorClientHttpConnector(httpClient);
    }

    private OutboundHttpProperties.Client client(String dependency) {
        if (!DEPENDENCIES.contains(dependency)) {
            throw new IllegalArgumentException("Unknown outbound dependency: " + dependency);
        }
        OutboundHttpProperties.Client client = properties.getClients().get(dependency);
        return client != null ? client : new OutboundHttpProperties.Client();
    }

    private static void validate(OutboundHttpProperties properties) {
        properties.getClients().forEach((name, client) -> {
            if (!DEPENDENCIES.contains(name)) {
                throw new IllegalStateException("meitem.http.clients." + name + " is not a known outbound dependency " + DEPENDENCIES);
            }
            requirePositive("meitem.http.clients." + name + ".connect-timeout", client.getConnectTimeout());
            requirePositive("meitem.http.clients." + name + ".response-timeout", client.getResponseTimeout());
        });
        Duration tryTimeout = properties.getBlob().getTryTimeout();
        if (tryTimeout != null && tryTimeout.getSeconds() < 1) {
            throw new IllegalStateException("meitem.http.blob.try-timeout must be at least one second, was " + tryTimeout);
        }
    }

    private static void requirePositive(String key, Duration value) {
        if (value != null && (value.isNegative() || value.isZero() || value.toMillis() > Integer.MAX_VALUE)) {
            throw new IllegalStateException(key + " must be a positive duration of at most Integer.MAX_VALUE milliseconds, was " + value);
        }
    }

    private static int millis(Duration value) {
        return value == null ? 0 : Math.toIntExact(value.toMillis());
    }
}
```

One place that turns the settings into client behavior. builder() returns a WebClient builder whose Reactor Netty connector carries the configured connect and response timeouts; connectBoundedBuilder() applies only the connect timeout, for calls whose slow-response outcome is not decided yet; deadline() bounds a call on an injected client. When nothing is set for a dependency the plain WebClient.builder() is returned, so the client is exactly today's. The connector keeps compress(true), which is what the default WebClient connector applies (checked in spring-web 6.1 bytecode), so only the timeouts differ. configureBlob() sets only the Blob per-try bound and leaves the SDK retry policy, try count and delays at their defaults (checked by running azure-storage-common 12.26). Unknown dependency names, non-positive values and a Blob try bound under one second (the SDK minimum) fail startup. The DEFAULTS instance is used when an object is created without Spring, so existing unit tests and hand-built objects keep today's clients.

*Target `src/main/java/com/albertsons/meitem/configuration/http/UrlConnectionTimeouts.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

import java.net.URLConnection;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

// Timeouts for HttpURLConnection calls made from static utilities; 0 leaves the connection's own default untouched.
public record UrlConnectionTimeouts(int connectMillis, int readMillis) {

    public static final UrlConnectionTimeouts NONE = new UrlConnectionTimeouts(0, 0);

    private static final Map<String, UrlConnectionTimeouts> REGISTERED = new ConcurrentHashMap<>();

    public static UrlConnectionTimeouts forDependency(String dependency) {
        return REGISTERED.getOrDefault(dependency, NONE);
    }

    public static void register(String dependency, UrlConnectionTimeouts timeouts) {
        REGISTERED.put(dependency, timeouts);
    }

    public void applyTo(URLConnection connection) {
        if (connectMillis > 0) {
            connection.setConnectTimeout(connectMillis);
        }
        if (readMillis > 0) {
            connection.setReadTimeout(readMillis);
        }
    }
}
```

Connect and read timeouts for the two HttpURLConnection-based calls made from static code: the image URL HEAD check and the issuer key set download. The managed client settings publish the values at startup; a value of 0 leaves the connection's own default untouched, so JVM-level defaults that may be set outside the repository still apply when nothing is configured.

*Target `src/main/resources/application.yml`.*

```yaml
# Under the existing top-level meitem mapping (sibling of meitem.workflow); blank values keep today's behavior.
meitem:
  http:
    clients:
      workflow:
        connect-timeout: ${MEITEM_HTTP_WORKFLOW_CONNECT_TIMEOUT:}
      enrichment-gateway:
        connect-timeout: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_CONNECT_TIMEOUT:}
        response-timeout: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_RESPONSE_TIMEOUT:}
      vendor:
        connect-timeout: ${MEITEM_HTTP_VENDOR_CONNECT_TIMEOUT:}
      imt:
        connect-timeout: ${MEITEM_HTTP_IMT_CONNECT_TIMEOUT:}
      partner-email:
        connect-timeout: ${MEITEM_HTTP_PARTNER_EMAIL_CONNECT_TIMEOUT:}
      meitem-api:
        connect-timeout: ${MEITEM_HTTP_MEITEM_API_CONNECT_TIMEOUT:}
      batch:
        connect-timeout: ${MEITEM_HTTP_BATCH_CONNECT_TIMEOUT:}
      shared-rest-template:
        connect-timeout: ${MEITEM_HTTP_SHARED_REST_TEMPLATE_CONNECT_TIMEOUT:}
      shared-web-client:
        connect-timeout: ${MEITEM_HTTP_SHARED_WEB_CLIENT_CONNECT_TIMEOUT:}
      batch-email:
        connect-timeout: ${MEITEM_HTTP_BATCH_EMAIL_CONNECT_TIMEOUT:}
      image-url:
        connect-timeout: ${MEITEM_HTTP_IMAGE_URL_CONNECT_TIMEOUT:}
        response-timeout: ${MEITEM_HTTP_IMAGE_URL_RESPONSE_TIMEOUT:}
      jwks:
        connect-timeout: ${MEITEM_HTTP_JWKS_CONNECT_TIMEOUT:}
        response-timeout: ${MEITEM_HTTP_JWKS_RESPONSE_TIMEOUT:}
    blob:
      try-timeout: ${MEITEM_HTTP_BLOB_TRY_TIMEOUT:}
```

Adds meitem.http under the existing meitem mapping with blank deployment values: a connect timeout for every outbound dependency, a response timeout only for the enrichment-gateway lookup, the image URL check and the issuer key download (all three propagate their failure today), and the Blob per-try bound. Blank values bind as unset, so the deployed behavior does not change until a value is supplied.

*Target `src/main/resources/application.yml`.*

```yaml
# Added to the same meitem.http.clients entries once slow-response handling for these dependencies is approved.
meitem:
  http:
    clients:
      workflow:
        response-timeout: ${MEITEM_HTTP_WORKFLOW_RESPONSE_TIMEOUT:}
      vendor:
        response-timeout: ${MEITEM_HTTP_VENDOR_RESPONSE_TIMEOUT:}
      imt:
        response-timeout: ${MEITEM_HTTP_IMT_RESPONSE_TIMEOUT:}
      meitem-api:
        response-timeout: ${MEITEM_HTTP_MEITEM_API_RESPONSE_TIMEOUT:}
      shared-rest-template:
        response-timeout: ${MEITEM_HTTP_SHARED_REST_TEMPLATE_RESPONSE_TIMEOUT:}
```

Adds the response-timeout keys that the outcome-dependent code reads: the workflow service, the vendor service, IMT, meitem-api and the shared RestTemplate. The values stay blank deployment values. Response timeouts for the partner email, the batch-service posts and the batch email client are not added because no decision exists for their slow-response outcome.

*Target `src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java`:11-27.*

```java
package com.albertsons.meitem.configuration;

import com.albertsons.meitem.configuration.http.OutboundClients;
import org.springframework.boot.web.client.RestTemplateBuilder;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.client.SimpleClientHttpRequestFactory;
import org.springframework.web.client.RestTemplate;
import org.springframework.web.util.DefaultUriBuilderFactory;

import java.time.Duration;

@Configuration
public class RestTemplateConfig {

    @Bean("restTemplate")
    public RestTemplate restTemplate(OutboundClients outboundClients) {
        // Same request factory class that new RestTemplate() uses; only the connect timeout is added when configured.
        SimpleClientHttpRequestFactory requestFactory = new SimpleClientHttpRequestFactory();
        Duration connectTimeout = outboundClients.connectTimeout(OutboundClients.SHARED_REST_TEMPLATE);
        if (connectTimeout != null) {
            requestFactory.setConnectTimeout(connectTimeout);
        }
        return new RestTemplate(requestFactory);
    }

    @Bean("workflowRestTemplate")
    public RestTemplate workflowRestTemplate(WorkflowConfig workflowConfig, OutboundClients outboundClients) {
        RestTemplateBuilder builder = new RestTemplateBuilder()
                .defaultHeader(HttpHeaders.ACCEPT, MediaType.ALL_VALUE)
                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .uriTemplateHandler(new DefaultUriBuilderFactory(workflowConfig.getBaseUrl()));
        Duration connectTimeout = outboundClients.connectTimeout(OutboundClients.WORKFLOW);
        if (connectTimeout != null) {
            builder = builder.setConnectTimeout(connectTimeout);
        }
        return builder.build();
    }
}
```

Both RestTemplate beans get the configured connect timeout and nothing else. The shared bean keeps SimpleClientHttpRequestFactory, which is the factory new RestTemplate() creates (checked in spring-web 6.1 bytecode), and the workflow bean keeps the same RestTemplateBuilder with its headers and base URL. A connect timeout ends a connection attempt that never completes with the same ResourceAccessException the callers already receive when the host refuses connections, and the request has not reached the service, so no outcome becomes ambiguous.

*Target `src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java`:11-27.*

```java
    @Bean("restTemplate")
    public RestTemplate restTemplate(OutboundClients outboundClients) {
        SimpleClientHttpRequestFactory requestFactory = new SimpleClientHttpRequestFactory();
        Duration connectTimeout = outboundClients.connectTimeout(OutboundClients.SHARED_REST_TEMPLATE);
        if (connectTimeout != null) {
            requestFactory.setConnectTimeout(connectTimeout);
        }
        Duration readTimeout = outboundClients.responseTimeout(OutboundClients.SHARED_REST_TEMPLATE);
        if (readTimeout != null) {
            requestFactory.setReadTimeout(readTimeout);
        }
        return new RestTemplate(requestFactory);
    }

    @Bean("workflowRestTemplate")
    public RestTemplate workflowRestTemplate(WorkflowConfig workflowConfig, OutboundClients outboundClients) {
        RestTemplateBuilder builder = new RestTemplateBuilder()
                .defaultHeader(HttpHeaders.ACCEPT, MediaType.ALL_VALUE)
                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .uriTemplateHandler(new DefaultUriBuilderFactory(workflowConfig.getBaseUrl()));
        Duration connectTimeout = outboundClients.connectTimeout(OutboundClients.WORKFLOW);
        if (connectTimeout != null) {
            builder = builder.setConnectTimeout(connectTimeout);
        }
        Duration readTimeout = outboundClients.responseTimeout(OutboundClients.WORKFLOW);
        if (readTimeout != null) {
            builder = builder.setReadTimeout(readTimeout);
        }
        return builder.build();
    }
```

Adds the read timeout to both RestTemplate beans once approved. The workflow bean serves draft, start, progress, lifecycle and distribution updates whose failures are logged and skipped today, and the shared bean serves the APIM token request (which returns an empty token on failure), the DCAT update and BPN lookup and the bulk create-item self-call, where a cut wait leaves the item creation outcome unknown.

*Target `src/main/java/com/albertsons/meitem/configuration/WebClientConfig.java`:14-43.*

```java
// WebClientConfig: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// Both beans start from the connect-bounded builder; everything else is unchanged.
    @Bean
    @Primary
    public WebClient getWebClient(OutboundClients outboundClients) {
        return outboundClients.connectBoundedBuilder(OutboundClients.SHARED_WEB_CLIENT).exchangeStrategies(ExchangeStrategies.builder()
                .codecs(clientCodecConfigurer -> clientCodecConfigurer.defaultCodecs().maxInMemorySize(maxInMemorySize))
                .build()).baseUrl(gdsnBaseUrl).defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
            .build();
    }

    @Bean
    public WebClient emailSenderWebClient(OutboundClients outboundClients) {
        return outboundClients.connectBoundedBuilder(OutboundClients.BATCH_EMAIL)
                .baseUrl(serviceToServiceBaseUrl)
                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .build();
    }
```

The two WebClient beans start from the connect-bounded builder of their dependency. The shared primary bean is used for the vendor user lookups, GLN and GDSN calls and the IMT bean field, and the email bean for the batch email trigger; a slow-response bound for them is applied per call in the failure-surfacing work instead, because the bean is shared by callers with different failure handling.

*Target `src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java`:957-967.*

```java
// EGInfoServiceImpl: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field (the constructor stays as it is)
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// fetchExternalApiDataV3 and fetchExternalApiData: only the client line changes in each method
        webClient = outboundClients.builder(OutboundClients.ENRICHMENT_GATEWAY).build();
```

The two enrichment-gateway GET calls use the dependency's connect and response timeouts. Both methods already let every client error reach their caller (no catch, no fallback), so a cut wait surfaces as the same request failure a gateway outage produces today. The field assignment stays as it is.

*Target `src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java`:164-179.*

```java
// ImageTemplateUtil: new imports
import com.albertsons.meitem.configuration.http.OutboundClients;
import com.albertsons.meitem.configuration.http.UrlConnectionTimeouts;

    private static boolean validateImageTemplateUrlCommon(String imageUrl) {
        URL obj = null;
        HttpURLConnection connection = null;
        int responseCode = 0;
        boolean isValid = false;
        try {
            obj = new URL(imageUrl);
            connection = (HttpURLConnection) obj.openConnection();
            UrlConnectionTimeouts.forDependency(OutboundClients.IMAGE_URL).applyTo(connection);
            connection.setRequestMethod("HEAD");
            responseCode = connection.getResponseCode();
            connection.disconnect();
            isValid = (responseCode == HttpStatus.OK.value());
        } catch (IOException e) {
            throw new ImageTemplateURLException("Exception during Validating imageURL " + e);
        }
        return isValid;
    }
```

The image URL HEAD check applies the configured connect and read timeouts before the request. An IOException already becomes ImageTemplateURLException, which the template builder lets propagate, so a timeout follows the existing failure path. Only the timeout line is new; the signing methods of this class are changed elsewhere.

*Target `src/main/java/com/albertsons/meitem/interceptor/DynamicJwtTokenValidator.java`:24-50.*

```java
// DynamicJwtTokenValidator: new imports
import com.albertsons.meitem.configuration.http.OutboundClients;
import com.albertsons.meitem.configuration.http.UrlConnectionTimeouts;

// validateJwt: the key set load passes the configured timeouts. With nothing configured the values are 0, 0, 0, which is exactly what
// JWKSet.load(URL) passes today.
      URL jwksUrl = new URL(jwksAdUrl);
      UrlConnectionTimeouts jwksTimeouts = UrlConnectionTimeouts.forDependency(OutboundClients.JWKS);
      JWKSet jwkSet = JWKSet.load(jwksUrl, jwksTimeouts.connectMillis(), jwksTimeouts.readMillis(), 0);
```

The issuer key set download passes the configured connect and read timeouts to JWKSet.load. JWKSet.load(URL) passes 0, 0, 0 today (checked in nimbus-jose-jwt 9.41.2 bytecode), so with nothing configured the call is identical. Any load failure already ends in the existing 'Signature in token is Invalid!' rejection, so a slow issuer is rejected after the timeout instead of holding the request thread; which issuers are trusted is unchanged.

*Target `src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java`:421-434.*

```java
// WorkflowServiceClient: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to httpServletRequest (constructor unchanged)
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// getNextItem: only the client changes
            NextItemResponse nextItemResponse = outboundClients.connectBoundedBuilder(OutboundClients.WORKFLOW).build().get().uri(uri).headers(httpHeaders -> {
                httpHeaders.addAll(reqHeader.getHeaders());
                httpHeaders.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));
            }).retrieve().bodyToMono(NextItemResponse.class).onErrorResume(e -> Mono.empty()).block();

// resetWorkflowDistribution: only the client line changes
            WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.WORKFLOW).baseUrl(workflowConfig.getBaseUrl()).build();
```

The next-item lookup and the distribution reset build their client from the workflow connect-bounded builder. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java`:1244-1254.*

```java
// CommonDistributionServiceImpl: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to the existing webClient field
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// getVendorName: only the client changes
            VendorResponse vendorResponse = outboundClients.connectBoundedBuilder(OutboundClients.VENDOR).build().get()
                    .uri(uri)
                    .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                    .retrieve()
                    .bodyToMono(VendorResponse.class)
                    .onErrorResume(e -> Mono.empty())
                    .block();
```

The vendor name lookup builds its client from the vendor connect-bounded builder. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/utils/VendorUtil.java`.*

```java
// VendorUtil: new imports
import com.albertsons.meitem.configuration.http.OutboundClients;
import org.springframework.beans.factory.annotation.Autowired;

// New field (the constructor VendorUtil(HttpServletRequest) stays as it is)
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// getVendorName: only the client line changes
            WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.VENDOR).build();
```

The vendor name lookup used by the multi-vendor paths builds its client from the vendor connect-bounded builder. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java`:727-743.*

```java
// ImtServiceImpl: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to the injected webClient
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// postImtRequestData: the onboarding call goes to the batch service
        WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.BATCH).baseUrl(batchBaseUrl).build();

// fetchAndSaveSmicDetails: the desk-user lookup goes to IMT
                WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.IMT).baseUrl(imtBaseUrl).build();
```

The onboarding post to the batch service and the desk-user lookup to IMT build their clients from the connect-bounded builders of those dependencies. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/utils/NationalItemUtility.java`.*

```java
// NationalItemUtility: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// fetchDataFromImt: the per-call client keeps its codecs and header; only the starting builder changes
            webClient = outboundClients.connectBoundedBuilder(OutboundClients.IMT)
                    .baseUrl(imtBaseUrl)
                    .exchangeStrategies(exchangeStrategies)
                    .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                    .build();
```

The IMT desk-user lookup keeps its codecs and content-type header and starts from the IMT connect-bounded builder. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java`:211-225.*

```java
// NotifyItemActionsServiceImpl: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to partnerPodConfig
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// invokePartnerPodEmailService: WebClient.create(url) is WebClient.builder().baseUrl(url).build(), so only the timeout is new
        WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.PARTNER_EMAIL).baseUrl(partnerPodConfig.getBaseUrl()).build();
```

The partner email post replaces WebClient.create(baseUrl), which is WebClient.builder().baseUrl(baseUrl).build(), with the partner email connect-bounded builder and the same base URL. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java`:60-80.*

```java
// MeitemApiClientService: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to itemOverviewRepository (not part of the generated constructor)
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// updateDistributionSpreadsheetInfo: only the client line changes
        WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.MEITEM_API).baseUrl(meitemApiBaseUrl).build();
```

The spreadsheet-info update builds its client from the meitem-api connect-bounded builder. The call stays detached exactly as today. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/service/batch/v3Upload/impl/ItemBatchServiceV3Impl.java`.*

```java
// ItemBatchServiceV3Impl: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to httpServletRequest
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// getBulkItemV3UploadResponse: only the starting builder changes
        WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.BATCH).baseUrl(baseUrl).exchangeStrategies(ExchangeStrategies.builder()
                .codecs(codecs -> codecs.defaultCodecs().maxInMemorySize(unlimitedBuffer)).build()).build();
```

The bulk upload forward to the batch service keeps its codecs and starts from the batch connect-bounded builder. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/service/batch/v4Upload/impl/ItemBatchServiceV4Impl.java`:35-60.*

```java
// ItemBatchServiceV4Impl: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to httpServletRequest
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// getBulkItemV4UploadResponse: only the starting builder changes
        WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.BATCH).baseUrl(baseUrl).exchangeStrategies(ExchangeStrategies.builder()
                .codecs(codecs -> codecs.defaultCodecs().maxInMemorySize(unlimitedBuffer)).build()).build();
```

Same change for the version 4 bulk upload forward. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/service/eg/impl/LoadGtinInfoServiceImpl.java`.*

```java
// LoadGtinInfoServiceImpl: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to httpServletRequest
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// triggerOneTimeLoadAPI: only the client line changes
            WebClient webClient = outboundClients.connectBoundedBuilder(OutboundClients.BATCH).baseUrl(batchBaseUrl).build();
```

The one-time load trigger to the batch service starts from the batch connect-bounded builder. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java`:435-448.*

```java
// DeleteModifyGtinServiceImpl: new import
import com.albertsons.meitem.configuration.http.OutboundClients;

// New field next to egInfoServiceImpl
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

// fetchExternalApiData: only the client line changes
        webClient = outboundClients.connectBoundedBuilder(OutboundClients.ENRICHMENT_GATEWAY).build();
```

The GTIN presence check builds its client from the enrichment-gateway connect-bounded builder. Its response timeout is not applied here because the method turns every error into 'GTIN not present'. Only the connect timeout is applied here: the request never reaches the service when the connect attempt is cut, and the call ends with the same WebClientRequestException that an unreachable host produces today, which the existing code already handles. The response timeout for this call is added with the failure surfacing once its caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java`:13-27.*

```java
package com.albertsons.meitem.configuration;

import java.net.URISyntaxException;

import com.albertsons.meitem.configuration.http.OutboundClients;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import com.azure.storage.blob.BlobContainerClient;
import com.azure.storage.blob.BlobServiceClient;
import com.azure.storage.blob.BlobServiceClientBuilder;

@Configuration
public class BlobConfiguration {

    @Value("${blobStorageUrl}")
    String blobStorageUrl;

    @Value("${blobContainer}")
    String blobContainer;

	@Bean
	public BlobContainerClient blobStorageContainerClient(OutboundClients outboundClients) throws URISyntaxException {
		BlobServiceClient blobServiceClient = outboundClients.configureBlob(new BlobServiceClientBuilder().endpoint(blobStorageUrl)).buildClient();
		System.out.println("In BlobConfiguration, blob container client received");
		return blobServiceClient.getBlobContainerClient(blobContainer);
	}
}
```

The image container client bean is built through configureBlob, which adds the configured per-try bound. When a per-try bound is configured, a Blob request try that runs longer is abandoned and retried by the SDK's existing retry policy (same try count and delays), and after the last try the caller gets the same kind of SDK failure that a storage outage produces today. The SDK already applies its own network-level read and response timeouts by default (azure-core HttpClientOptions defaults), so this bound only closes the remaining case of a try that keeps receiving data too slowly. The value must exceed the longest legitimate single upload or download.

*Target `src/main/java/com/albertsons/meitem/utils/BlobUtil.java`:18-35.*

```java
// BlobUtil: new imports
import com.albertsons.meitem.configuration.http.OutboundClients;
import lombok.AccessLevel;
import org.springframework.beans.factory.annotation.Autowired;

// New field; excluded from the class-level Lombok accessors
    @Autowired(required = false)
    @Getter(AccessLevel.NONE)
    @Setter(AccessLevel.NONE)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

    public BlobContainerClient getBlobContainerClient() {
        BlobServiceClient blobServiceClient = outboundClients.configureBlob(new BlobServiceClientBuilder().connectionString(storageConnectionString)).buildClient();
        BlobContainerClient blobContainerClient = blobServiceClient.getBlobContainerClient(blobContainerName);
        return blobContainerClient;
    }
```

The connection-string client built by BlobUtil goes through configureBlob. The new field is excluded from the class-level Lombok getters and setters, so the generated accessor set of BlobUtil stays the same. When a per-try bound is configured, a Blob request try that runs longer is abandoned and retried by the SDK's existing retry policy (same try count and delays), and after the last try the caller gets the same kind of SDK failure that a storage outage produces today. The SDK already applies its own network-level read and response timeouts by default (azure-core HttpClientOptions defaults), so this bound only closes the remaining case of a try that keeps receiving data too slowly. The value must exceed the longest legitimate single upload or download.

*Target `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:36-48.*

```java
// DigitalAssetsServiceImpl: new imports
import com.albertsons.meitem.configuration.http.OutboundClients;
import lombok.AccessLevel;

// New field; excluded from the class-level Lombok setter
    @Autowired(required = false)
    @Setter(AccessLevel.NONE)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

    public BlobContainerClient getBlobContainerClient() {
        log.info("Getting Blob Container client.");
        BlobServiceClient blobServiceClient = outboundClients.configureBlob(new BlobServiceClientBuilder().connectionString(storageConnectionString)).buildClient();
        return blobServiceClient.getBlobContainerClient(blobContainerName);
    }
```

The digital-assets client goes through configureBlob; the method keeps its name and signature, so tests that stub it on a spy are unaffected. When a per-try bound is configured, a Blob request try that runs longer is abandoned and retried by the SDK's existing retry policy (same try count and delays), and after the last try the caller gets the same kind of SDK failure that a storage outage produces today. The SDK already applies its own network-level read and response timeouts by default (azure-core HttpClientOptions defaults), so this bound only closes the remaining case of a try that keeps receiving data too slowly. The value must exceed the longest legitimate single upload or download.

**Notes:** Values below observed latencies turn large bulk uploads, long Blob transfers, and slow gateway batches into failures, so derive them from measured latency and the API Management and gateway limits. Undo by blanking the `meitem.http` values; no code rollback is needed. The legacy item-identity creation client keeps no deadline until the role of IBM Db2 for corporate item identity is settled.

**MSFT Reference:** [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry)

---

#### P1-002: Inbound token validation loads the issuer JWKS on every request and the DCAT path requests an APIM token per call, with no cache, timeout or last-known-good fallback

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Every authenticated request downloads the token issuer's key set, and every DCAT push requests a new API Management token, with no cache, timeout, or fallback.

**What does this solve:** Issuer key-set load stops scaling with request rate, a short issuer disturbance no longer fails every authenticated request, DCAT pushes reuse a valid token, and token failures become visible.

**Resiliency Impact:** A slow or unavailable token issuer makes every authenticated item API fail or hang in both regions at once, and every DCAT push fails during any token-endpoint disturbance while adding one token request per push.

**Recommended Fix:** Record token-request failures as dependency failures and bound the key-set download with the outbound timeouts; once security owners agree, add an issuer key-set cache with a deployment-valued lifetime, rate-limited refresh, bounded stale window, and issuer cap, plus a token cache that honors `expires_in`.

**File:** `src/main/java/com/albertsons/meitem/interceptor/DynamicJwtTokenValidator.java`:24-50

```java
  public static Map<String, Object> validateJwt(String token) {
    Map<String, Object> defaultClaims = new HashMap<>();
    Instant start = Instant.now();
    try {
      JWT jwt = JWTParser.parse(token);
      JWTClaimsSet jwtClaimsSet = jwt.getJWTClaimsSet();
      Map<String, Object> claims = jwtClaimsSet.getClaims();

      String issuer = jwtClaimsSet.getIssuer();
      String jwksAdUrl = issuer.concat("/.well-known/keys");
      log.debug("DynamicJwtTokenValidator # validateJwt # JWKs Url - {}", jwksAdUrl);
      URL jwksUrl = new URL(jwksAdUrl);
      JWKSet jwkSet = JWKSet.load(jwksUrl);
      JWSObject jwsObject = (JWSObject) jwt;
      String kid = jwsObject.getHeader().getKeyID();
      JWK jwk = jwkSet.getKeyByKeyId(kid);
      JWSVerifier verifier = new RSASSAVerifier(jwk.toRSAKey());

      if (jwsObject.verify(verifier)) {
        log.debug("DynamicJwtTokenValidator # validateJwt # Signature verified - {}", kid);
        defaultClaims = claims;
      }
    } catch (Exception e) {
      log.error(
          "DynamicJwtTokenValidator # validateJwt # Error while processing the JWT details! {}",
          e.getMessage());
      throw new VendorDetailsNotFoundInRequestException("Signature in token is Invalid!");
```

**File:** `src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java`:74-88

```java
  @Override
  public void doFilter(
          ServletRequest servletRequest, ServletResponse servletResponse, FilterChain chain)
          throws IOException, ServletException {
    HttpServletRequest request = (HttpServletRequest) servletRequest;
    HttpServletResponse response = (HttpServletResponse) servletResponse;
    Instant start = Instant.now();
    if (checkForbidden(request, response)) {
      return;
    }
    if (!shouldSkipFilter(request)) {
      log.debug("JwtTokenFilter # doFilter # JwtTokenValidator proceeding with validation");
      if ("OPTIONS".equalsIgnoreCase(request.getMethod())) {
        response.setStatus(HttpServletResponse.SC_OK);
        chain.doFilter(request, response);
```

**File:** `src/main/java/com/albertsons/meitem/utils/APIMUtil.java`:30-58

```java
    public String getAPIMToken(){
        String token = "";
        Map<String, String> configValues = apimConfig.getApim();
        String uri = configValues.get("url");
      
        HttpHeaders headers = setHeaders(configValues);
        MultiValueMap<String,String> params = setParams(configValues);
        HttpEntity<?> entity = new HttpEntity<>(params,headers);

        try {
            ResponseEntity<APIMTokenResponse> response = restTemplate.postForEntity(uri,entity,APIMTokenResponse.class);
            if (response != null && response.getStatusCodeValue() == 200) {
                APIMTokenResponse responseBody = response.getBody();
                if (responseBody != null ) {
                    token = responseBody.getAccess_token();
                }
            }
        } catch (Exception e) {
            log.error("caught Exception during rest template call",e);
        }

        return token;
    }

    public MultiValueMap<String, String> setParams(Map<String, String> configValues) {
        MultiValueMap<String, String> params = new LinkedMultiValueMap<>();
        params.add("client_id",configValues.get("clientId"));
        params.add("client_secret",configValues.get("clientSecret"));
        params.add("grant_type",configValues.get("grantType"));
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java`:1059-1077

```java
	public DCATUpdateImageResponse imageUrlsToDCAT(String upc){

		boolean toggle =this.sendMSPImagesToDCAT();
		log.info("The toggle value is : " + toggle);
		if(toggle) {
			DCATUpdateImageRequest dcatUpdateImageRequest = this.getBlobUrlsByUpc(upc);
			String token = apimUtil.getAPIMToken();
			DCATUpdateImageResponse dcatUpdateImageResponse= dcatUtil.passInfoToDCAT(token, dcatUpdateImageRequest);
			String dcatDeliveryMessage = dcatUpdateImageResponse.getMessage();
			String dcatDeliveryStatus = "";
  		if(dcatUpdateImageResponse!=null && dcatUpdateImageResponse.getStatus().equalsIgnoreCase("OK")){
  			    dcatDeliveryStatus = GlobalConstants.SUCCESSFUL;
				this.updateEgressInfoToODS(upc,dcatDeliveryStatus,dcatDeliveryMessage);
			}else{
				dcatDeliveryStatus = GlobalConstants.FAILURE;
				this.updateEgressInfoToODS(upc,dcatDeliveryStatus,dcatDeliveryMessage);
			}

			return dcatUpdateImageResponse;
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/interceptor/JwksKeySetCache.java` (new file).*

```java
package com.albertsons.meitem.interceptor;

import com.albertsons.meitem.configuration.http.OutboundClients;
import com.albertsons.meitem.configuration.http.UrlConnectionTimeouts;
import com.nimbusds.jose.jwk.JWKSet;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.DisposableBean;
import org.springframework.beans.factory.InitializingBean;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.stereotype.Component;
import org.springframework.util.StringUtils;

import java.io.IOException;
import java.net.URL;
import java.text.ParseException;
import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.util.concurrent.ConcurrentHashMap;

@Slf4j
@Component
public class JwksKeySetCache implements InitializingBean, DisposableBean {

    private static volatile JwksKeySetCache active;

    private final Duration timeToLive;
    private final Duration maxStale;
    private final Duration minRefreshInterval;
    private final int maxIssuers;
    private final Clock clock;
    private final ConcurrentHashMap<String, Entry> entries = new ConcurrentHashMap<>();

    @Autowired
    public JwksKeySetCache(@Value("${meitem.token.jwks.cache-time-to-live:}") String timeToLive,
                           @Value("${meitem.token.jwks.max-stale:}") String maxStale,
                           @Value("${meitem.token.jwks.min-refresh-interval:}") String minRefreshInterval,
                           @Value("${meitem.token.jwks.max-issuers:}") String maxIssuers) {
        this(duration(timeToLive), duration(maxStale), duration(minRefreshInterval),
                StringUtils.hasText(maxIssuers) ? Integer.parseInt(maxIssuers.trim()) : 0, Clock.systemUTC());
    }

    JwksKeySetCache(Duration timeToLive, Duration maxStale, Duration minRefreshInterval, int maxIssuers, Clock clock) {
        if (timeToLive == null && (maxStale != null || minRefreshInterval != null)) {
            throw new IllegalStateException("meitem.token.jwks.max-stale and min-refresh-interval need meitem.token.jwks.cache-time-to-live");
        }
        if (timeToLive != null && (timeToLive.isNegative() || timeToLive.isZero() || maxIssuers < 1)) {
            throw new IllegalStateException("meitem.token.jwks.cache-time-to-live must be positive and meitem.token.jwks.max-issuers must be set");
        }
        if (minRefreshInterval != null && (minRefreshInterval.isNegative() || minRefreshInterval.compareTo(timeToLive) > 0)) {
            throw new IllegalStateException("meitem.token.jwks.min-refresh-interval must be between zero and the cache time to live");
        }
        if (maxStale != null && maxStale.isNegative()) {
            throw new IllegalStateException("meitem.token.jwks.max-stale must not be negative");
        }
        this.timeToLive = timeToLive;
        this.maxStale = maxStale;
        this.minRefreshInterval = minRefreshInterval;
        this.maxIssuers = maxIssuers;
        this.clock = clock;
    }

    // Called by the static validator; without an installed cache the key set is downloaded on every call, as before.
    static JWKSet keySetFor(URL jwksUrl, String kid) throws IOException, ParseException {
        JwksKeySetCache cache = active;
        return cache == null ? load(jwksUrl) : cache.keySet(jwksUrl, kid);
    }

    @Override
    public void afterPropertiesSet() {
        active = this;
    }

    @Override
    public void destroy() {
        if (active == this) {
            active = null;
        }
    }

    JWKSet keySet(URL jwksUrl, String kid) throws IOException, ParseException {
        if (timeToLive == null) {
            return load(jwksUrl);
        }
        String keysUrl = jwksUrl.toString();
        Instant now = clock.instant();
        Entry entry = entries.get(keysUrl);
        if (entry != null && usable(entry, now)) {
            boolean fresh = now.isBefore(entry.fetchedAt().plus(timeToLive));
            boolean knowsKid = kid != null && entry.keySet().getKeyByKeyId(kid) != null;
            if ((fresh && knowsKid) || !refreshDue(entry, now)) {
                return entry.keySet();
            }
        }
        try {
            JWKSet loaded = load(jwksUrl);
            if (entry != null || entries.size() < maxIssuers) {
                entries.put(keysUrl, new Entry(loaded, now, now));
            } else {
                log.warn("Issuer key set cache holds {} issuers; key set {} is not cached", maxIssuers, keysUrl);
            }
            return loaded;
        } catch (IOException | ParseException | RuntimeException e) {
            if (entry != null && usable(entry, now)) {
                entries.put(keysUrl, new Entry(entry.keySet(), entry.fetchedAt(), now));
                log.warn("Issuer key set refresh failed for {}; using the key set fetched at {}: {}", keysUrl, entry.fetchedAt(), e.toString());
                return entry.keySet();
            }
            throw e;
        }
    }

    private boolean usable(Entry entry, Instant now) {
        Duration window = maxStale == null ? timeToLive : timeToLive.plus(maxStale);
        return now.isBefore(entry.fetchedAt().plus(window));
    }

    private boolean refreshDue(Entry entry, Instant now) {
        return minRefreshInterval == null || !now.isBefore(entry.attemptedAt().plus(minRefreshInterval));
    }

    private static JWKSet load(URL jwksUrl) throws IOException, ParseException {
        UrlConnectionTimeouts timeouts = UrlConnectionTimeouts.forDependency(OutboundClients.JWKS);
        return JWKSet.load(jwksUrl, timeouts.connectMillis(), timeouts.readMillis(), 0);
    }

    private static Duration duration(String value) {
        return StringUtils.hasText(value) ? DurationStyle.detectAndParse(value.trim()) : null;
    }

    private record Entry(JWKSet keySet, Instant fetchedAt, Instant attemptedAt) {
    }
}
```

Keeps the downloaded key set per issuer key URL for a configured time to live. A key id that the cached set does not know triggers a refresh at most once per configured interval, so a rotation is picked up while a flood of unknown ids cannot turn into one download per request. When a refresh fails, the last good set is used only inside a configured stale window and a warning names the fetch time; outside the window the failure reaches the validator exactly as today. The number of cached issuers is capped because the issuer comes from the token; issuers beyond the cap are downloaded per request as today. With no time to live configured nothing is cached. The issuer trust rule and the signature check are not changed. Downloads use the configured key set timeouts.

*Target `src/main/java/com/albertsons/meitem/interceptor/DynamicJwtTokenValidator.java`:24-50.*

```java
// DynamicJwtTokenValidator.validateJwt: the key id is read before the key set is obtained, and the key set comes from the cache.
// The two imports added for the direct timeout-bounded load are no longer needed here (the cache applies the same timeouts).
      URL jwksUrl = new URL(jwksAdUrl);
      JWSObject jwsObject = (JWSObject) jwt;
      String kid = jwsObject.getHeader().getKeyID();
      JWKSet jwkSet = JwksKeySetCache.keySetFor(jwksUrl, kid);
      JWK jwk = jwkSet.getKeyByKeyId(kid);
      JWSVerifier verifier = new RSASSAVerifier(jwk.toRSAKey());
```

The validator reads the key id first and asks the cache for the key set. The cast to a signed token now happens before the key set is obtained; a token that is not signed still ends in the same rejection. All other lines, the signature verification and the exception mapping stay as they are.

*Target `src/main/resources/application.yml`.*

```yaml
# Under the existing meitem.token mapping (next to header and validation-exclude); blank keeps one download per validation.
meitem:
  token:
    jwks:
      cache-time-to-live: ${MEITEM_TOKEN_JWKS_CACHE_TIME_TO_LIVE:}
      max-stale: ${MEITEM_TOKEN_JWKS_MAX_STALE:}
      min-refresh-interval: ${MEITEM_TOKEN_JWKS_MIN_REFRESH_INTERVAL:}
      max-issuers: ${MEITEM_TOKEN_JWKS_MAX_ISSUERS:}
```

Deployment values for the key set cache under the existing meitem.token mapping. Blank values keep one download per validation.

*Target `src/main/java/com/albertsons/meitem/utils/ApimTokenCache.java` (new file).*

```java
package com.albertsons.meitem.utils;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.stereotype.Component;
import org.springframework.util.StringUtils;

import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.util.Optional;
import java.util.concurrent.atomic.AtomicReference;

@Component
public class ApimTokenCache {

    public static final ApimTokenCache DISABLED = new ApimTokenCache((Duration) null, Clock.systemUTC());

    private final Duration refreshMargin;
    private final Clock clock;
    private final AtomicReference<CachedToken> cached = new AtomicReference<>();

    @Autowired
    public ApimTokenCache(@Value("${meitem.token.apim.refresh-margin:}") String refreshMargin) {
        this(StringUtils.hasText(refreshMargin) ? DurationStyle.detectAndParse(refreshMargin.trim()) : null, Clock.systemUTC());
    }

    ApimTokenCache(Duration refreshMargin, Clock clock) {
        if (refreshMargin != null && refreshMargin.isNegative()) {
            throw new IllegalStateException("meitem.token.apim.refresh-margin must not be negative");
        }
        this.refreshMargin = refreshMargin;
        this.clock = clock;
    }

    public Optional<String> current() {
        CachedToken token = cached.get();
        if (token == null || !clock.instant().isBefore(token.reuseUntil())) {
            return Optional.empty();
        }
        return Optional.of(token.value());
    }

    // Only a non-blank token with a whole-second expires_in is kept; anything else is requested again on the next call.
    public void store(String token, String expiresInSeconds) {
        if (refreshMargin == null || !StringUtils.hasText(token) || !StringUtils.hasText(expiresInSeconds)) {
            return;
        }
        long seconds;
        try {
            seconds = Long.parseLong(expiresInSeconds.trim());
        } catch (NumberFormatException e) {
            return;
        }
        Instant now = clock.instant();
        Instant reuseUntil = now.plusSeconds(seconds).minus(refreshMargin);
        if (reuseUntil.isAfter(now)) {
            cached.set(new CachedToken(token, reuseUntil));
        }
    }

    private record CachedToken(String value, Instant reuseUntil) {
    }
}
```

Holds the last APIM access token until its expires_in minus a configured margin. The token response type already carries expires_in as a string; a value that is not a whole number, a blank token or a disabled margin is never cached, so the next push requests a new token as today.

*Target `src/main/java/com/albertsons/meitem/utils/APIMUtil.java`:30-58.*

```java
// APIMUtil: new import
import java.util.Optional;

// New field next to restTemplate
    @Autowired(required = false)
    private ApimTokenCache tokenCache = ApimTokenCache.DISABLED;

    public String getAPIMToken(){
        Optional<String> cachedToken = tokenCache.current();
        if (cachedToken.isPresent()) {
            return cachedToken.get();
        }
        String token = "";
        Map<String, String> configValues = apimConfig.getApim();
        String uri = configValues.get("url");

        HttpHeaders headers = setHeaders(configValues);
        MultiValueMap<String,String> params = setParams(configValues);
        HttpEntity<?> entity = new HttpEntity<>(params,headers);

        try {
            ResponseEntity<APIMTokenResponse> response = restTemplate.postForEntity(uri,entity,APIMTokenResponse.class);
            if (response != null && response.getStatusCodeValue() == 200) {
                APIMTokenResponse responseBody = response.getBody();
                if (responseBody != null ) {
                    token = responseBody.getAccess_token();
                    tokenCache.store(token, responseBody.getExpires_in());
                }
            }
        } catch (Exception e) {
            log.error("caught Exception during rest template call",e);
            failureSignals.dependencyFailure("apim-token", "token-request", e);
        }

        return token;
    }
```

getAPIMToken returns a cached token while it is valid and otherwise requests one exactly as today and stores it. A failed request still returns an empty token and caches nothing, so the existing DCAT failure path is unchanged.

*Target `src/main/resources/application.yml`.*

```yaml
# Under the existing meitem.token mapping; blank keeps one token request per DCAT push.
meitem:
  token:
    apim:
      refresh-margin: ${MEITEM_TOKEN_APIM_REFRESH_MARGIN:}
```

Deployment value for the token refresh margin under the existing meitem.token mapping; blank keeps one token request per push.

*Target `src/main/java/com/albertsons/meitem/utils/APIMUtil.java`:30-58.*

```java
// APIMUtil: new import
import com.albertsons.meitem.observability.FailureSignals;

// New field next to restTemplate
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

// getAPIMToken: the catch clause also records the failure; the method still returns an empty token, as before
        catch (Exception e) {
            log.error("caught Exception during rest template call",e);
            failureSignals.dependencyFailure("apim-token", "token-request", e);
        }
```

A failed token request now also records a dependency failure signal (bounded tags: apim-token, token-request, exception class) next to the existing error log. The method still returns an empty token, so the DCAT push and its recorded delivery status are unchanged.

**Notes:** A key revoked at the issuer stays accepted until the cache lifetime and stale window expire, so both lifetimes are security decisions. Cache entries are keyed by the issuer claim inside the token, so keep the issuer cap set. Undo by blanking the `meitem.token` values, which switches both caches off.

**MSFT Reference:** [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry)

---

#### P1-003: Outbound clients are built per call and share default connection resources with no bulkhead, concurrency limit or circuit breaker

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Twenty call sites build a web client per call, Blob clients are rebuilt per call, and no dependency has a concurrency limit or circuit breaker.

**What does this solve:** Removes repeated client construction from the request path and, once configured, keeps one slow dependency from taking the connections and threads other dependencies need.

**Resiliency Impact:** When one dependency degrades, calls to it pile up on shared threads and connections with no limit, so unrelated dependencies and item APIs lose capacity, and nothing stops callers and the bulk loop from continuing to load it.

**Recommended Fix:** Reuse one connector per dependency through `OutboundClients` and one container client per connection string and container; once agreed, add per-dependency connection pools, a semaphore-based concurrent-call limit that fails fast, and a Resilience4j circuit breaker, starting with the enrichment-gateway lookups.

**File:** `src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java`:957-967

```java
    public String fetchExternalApiData(EnrichInfoRequest enrichInfoRequest) throws IOException {
        List<String> requestForExternalApi = generateRequestForExternalApi(enrichInfoRequest.getExternalApiRequests());
        UriComponentsBuilder uriComponentsBuilder = buildUri(requestForExternalApi);
        webClient = WebClient.builder().build();

        return webClient.get()
                .uri(uriComponentsBuilder.toUriString())
                .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .retrieve()
                .bodyToMono(String.class)
                .block();
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java`:1244-1254

```java
    public String getVendorName(String vendorNumber, String email){
        try {
            URIBuilder uriBuilder = new URIBuilder(vendorBaseUrl);
            URI uri = uriBuilder.setPath(uriBuilder.getPath() + "user/vendor").addParameter("email",email).build();
            VendorResponse vendorResponse = WebClient.builder().build().get()
                    .uri(uri)
                    .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                    .retrieve()
                    .bodyToMono(VendorResponse.class)
                    .onErrorResume(e -> Mono.empty())
                    .block();
```

**File:** `src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java`:211-225

```java
    private void invokePartnerPodEmailService(SendEmailForItemActionsRequest sendEmailForItemActionsRequest, String templateBody, Optional<ItemActionEmailTemplates> emailTemplate) {
        WebClient webClient = WebClient.create(partnerPodConfig.getBaseUrl());
        Mono<String> emailBodyMono = Mono.just(templateBody);
        webClient.post().uri(uriBuilder -> uriBuilder.path(partnerPodConfig.getEmailServicePath())
                        .queryParam(GlobalConstants.SUBJECT, emailTemplate.get().getEmailSubject())
                        .queryParam(GlobalConstants.RECIPIENTS, sendEmailForItemActionsRequest.getRecipientEmail())
                        .build())
                .header(HttpHeaders.CONTENT_TYPE, MediaType.TEXT_HTML_VALUE)
                .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                .header(GlobalConstants.SUBSCRIPTION_KEY, partnerPodConfig.getSubscriptionKey())
                .body(emailBodyMono, new ParameterizedTypeReference<String>() {
                })
                .retrieve()
                .bodyToMono(String.class)
                .block();
```

**File:** `src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java`:11-27

```java
@Configuration
public class RestTemplateConfig {

    @Bean("restTemplate")
    public RestTemplate restTemplate() {
        return new RestTemplate();
    }

    @Bean("workflowRestTemplate")
    public RestTemplate workflowRestTemplate(WorkflowConfig workflowConfig) {
        return new RestTemplateBuilder()
                .defaultHeader(HttpHeaders.ACCEPT, MediaType.ALL_VALUE)
                .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .uriTemplateHandler(new DefaultUriBuilderFactory(workflowConfig.getBaseUrl()))
                .build();
    }
}
```

**File:** `src/main/java/com/albertsons/meitem/utils/BlobUtil.java`:18-35

```java
    @Value("${azure.storage.account-name}")
    private String storageAccountName;

    @Value("${azure.storage.account-key}")
    private String storageAccountKey;

    @Value("${azure.storage.blob-container-name}")
    private String blobContainerName;

    @Value("${azure.storage.connection-string}")
    private String storageConnectionString;

    private BlobServiceClientBuilder blobServiceClientBuilder;

    public BlobContainerClient getBlobContainerClient() {
        BlobServiceClient blobServiceClient = new BlobServiceClientBuilder().connectionString(storageConnectionString).buildClient();
        BlobContainerClient blobContainerClient = blobServiceClient.getBlobContainerClient(blobContainerName);
        return blobContainerClient;
```

**File:** `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:36-48

```java
    @Value("${azure.storage.blob-container-name}")
    String blobContainerName;

    @Value("${azure.storage.connection-string}")
    String storageConnectionString;

    BlobServiceClientBuilder blobServiceClientBuilder;


    public BlobContainerClient getBlobContainerClient() {
        log.info("Getting Blob Container client.");
        BlobServiceClient blobServiceClient = new BlobServiceClientBuilder().connectionString(storageConnectionString).buildClient();
        return blobServiceClient.getBlobContainerClient(blobContainerName);
```

**File:** `build.gradle`:47-66

```groovy
    implementation 'org.springframework.retry:spring-retry:1.3.1'
    implementation 'org.springframework.kafka:spring-kafka:3.2.4'
    implementation 'org.springframework.boot:spring-boot-starter-mail'
    implementation 'com.ibm.db2.jcc:db2jcc:db2jcc4'
    implementation 'org.projectlombok:lombok:1.18.32'
    implementation ('org.owasp.encoder:encoder:1.2.3'){exclude group: 'javax.servlet', module: 'servlet-api'}
    implementation 'org.springframework.boot:spring-boot-starter-security'
    implementation('org.owasp.esapi:esapi:2.5.3.0:jakarta') {
        exclude group: 'javax.servlet', module: 'javax.servlet-api'
        exclude group: 'org.slf4j', module: 'slf4j-api'
    }
    implementation 'org.modelmapper:modelmapper:3.1.0'
    implementation 'org.apache.commons:commons-lang3:3.13.0'
    implementation 'io.micrometer:micrometer-registry-prometheus:1.12.5'
    implementation 'org.apache.directory.studio:org.apache.commons.codec:1.8'
    implementation 'org.springframework.boot:spring-boot-starter-webflux'
    implementation 'io.netty:netty-handler:4.1.118.Final'
    implementation 'org.apache.tomcat.embed:tomcat-embed-core:10.1.42'
    implementation 'org.springframework:spring-webmvc:6.1.14'
    implementation 'org.springframework:spring-webflux:6.1.14'
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/configuration/http/OutboundClients.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

// OutboundClients: builder() and connectBoundedBuilder() keep their bodies with comments that describe the reuse; builderWith changes.
    // Connect and response timeouts of the dependency. The Spring-managed instance reuses one cached connector per dependency, also when
    // neither is set; the unmanaged DEFAULTS instance returns a plain builder when neither is set.
    public WebClient.Builder builder(String dependency) {
        return builderWith(dependency, true);
    }

    // Connect timeout only, for calls whose handling of a slow response is not decided yet; connectors are reused as in builder().
    public WebClient.Builder connectBoundedBuilder(String dependency) {
        return builderWith(dependency, false);
    }

    // A cached connector without timeouts is the same HttpClient.create().compress(true) that WebClient.builder() creates per call.
    private WebClient.Builder builderWith(String dependency, boolean withResponseTimeout) {
        Duration connect = connectTimeout(dependency);
        Duration response = withResponseTimeout ? responseTimeout(dependency) : null;
        if (!managed && connect == null && response == null) {
            return WebClient.builder();
        }
        String key = withResponseTimeout ? dependency : dependency + "#connect-only";
        return WebClient.builder().clientConnector(connectors.computeIfAbsent(key, k -> connector(connect, response)));
    }
```

The Spring-managed OutboundClients now hands out one cached connector per dependency even when nothing is configured, so the per-call WebClient builders stop creating a new connector for every request. The cached connector is the same HttpClient.create().compress(true) that WebClient.builder() creates on its own, still on the shared default connection pool, so behavior is unchanged; objects built without Spring keep the plain builder. The comments of builder() and connectBoundedBuilder() are restated to describe the reuse.

*Target `src/main/java/com/albertsons/meitem/utils/BlobUtil.java`:18-35.*

```java
// BlobUtil: new imports
import java.util.Objects;

// New field; excluded from the class-level Lombok accessors
    @Getter(AccessLevel.NONE)
    @Setter(AccessLevel.NONE)
    private volatile CachedContainer cachedContainer;

    // One client per connection string and container; a changed value (tests use the setters) builds a new one.
    public BlobContainerClient getBlobContainerClient() {
        CachedContainer cached = cachedContainer;
        if (cached != null && Objects.equals(cached.connectionString(), storageConnectionString)
                && Objects.equals(cached.containerName(), blobContainerName)) {
            return cached.client();
        }
        BlobServiceClient blobServiceClient = outboundClients.configureBlob(new BlobServiceClientBuilder().connectionString(storageConnectionString)).buildClient();
        BlobContainerClient blobContainerClient = blobServiceClient.getBlobContainerClient(blobContainerName);
        cachedContainer = new CachedContainer(storageConnectionString, blobContainerName, blobContainerClient);
        return blobContainerClient;
    }

    private record CachedContainer(String connectionString, String containerName, BlobContainerClient client) {
    }
```

BlobUtil keeps one container client per connection string and container name instead of building a new service client on every call. Azure SDK clients are thread-safe and meant to be reused; a changed connection string or container (the existing tests use the setters) builds a new client, and the cache field is excluded from the Lombok accessors.

*Target `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:36-48.*

```java
// DigitalAssetsServiceImpl: new import
import java.util.Objects;

// New field; excluded from the class-level Lombok setter
    @Setter(AccessLevel.NONE)
    private volatile CachedContainer cachedContainer;

    public BlobContainerClient getBlobContainerClient() {
        log.info("Getting Blob Container client.");
        CachedContainer cached = cachedContainer;
        if (cached != null && Objects.equals(cached.connectionString(), storageConnectionString)
                && Objects.equals(cached.containerName(), blobContainerName)) {
            return cached.client();
        }
        BlobServiceClient blobServiceClient = outboundClients.configureBlob(new BlobServiceClientBuilder().connectionString(storageConnectionString)).buildClient();
        BlobContainerClient blobContainerClient = blobServiceClient.getBlobContainerClient(blobContainerName);
        cachedContainer = new CachedContainer(storageConnectionString, blobContainerName, blobContainerClient);
        return blobContainerClient;
    }

    private record CachedContainer(String connectionString, String containerName, BlobContainerClient client) {
    }
```

Same reuse for the digital-assets container client. The method keeps its name and signature, so tests that stub it on a spy still bypass it, and the log line stays.

*Target `src/main/java/com/albertsons/meitem/configuration/http/OutboundHttpProperties.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

// OutboundHttpProperties.Client: new optional isolation settings (all unset by default = today's shared resources, no limit, no breaker)
    @Getter
    @Setter
    public static class Client {
        private Duration connectTimeout;
        private Duration responseTimeout;
        private Integer maxConnections;
        private Integer pendingAcquireMaxCount;
        private Integer maxConcurrentCalls;
        private Breaker circuitBreaker = new Breaker();
    }

    @Getter
    @Setter
    public static class Breaker {
        private Float failureRateThreshold;
        private Integer slidingWindowSize;
        private Integer minimumNumberOfCalls;
        private Duration waitDurationInOpenState;
        private Integer permittedCallsInHalfOpenState;

        public boolean isConfigured() {
            boolean any = failureRateThreshold != null || slidingWindowSize != null || minimumNumberOfCalls != null
                    || waitDurationInOpenState != null || permittedCallsInHalfOpenState != null;
            boolean all = failureRateThreshold != null && slidingWindowSize != null && minimumNumberOfCalls != null
                    && waitDurationInOpenState != null && permittedCallsInHalfOpenState != null;
            if (any && !all) {
                throw new IllegalStateException("circuit-breaker settings must be set together or not at all");
            }
            return all;
        }
    }
```

Optional per-dependency isolation settings: maximum connections and pending-acquire queue size for a dedicated pool, a concurrent-call limit, and circuit-breaker settings that must be set together or not at all. All unset means today's shared resources, no limit and no breaker; no value is chosen in code.

*Target `src/main/java/com/albertsons/meitem/configuration/http/OutboundClients.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

// OutboundClients: new import
import reactor.netty.resources.ConnectionProvider;

// New field: one dedicated pool per dependency, shared by its connectors with and without the response timeout
    private final Map<String, ConnectionProvider> providers = new ConcurrentHashMap<>();

// builderWith: the connector also receives the dependency's pool settings
        return WebClient.builder().clientConnector(connectors.computeIfAbsent(key, k -> connector(dependency, connect, response)));

    // A dedicated pool only when max-connections is set; otherwise the shared default pool, as today.
    private ReactorClientHttpConnector connector(String dependency, Duration connect, Duration response) {
        OutboundHttpProperties.Client settings = client(dependency);
        HttpClient httpClient;
        if (settings.getMaxConnections() != null) {
            httpClient = HttpClient.create(providers.computeIfAbsent(dependency, name -> pool(name, settings))).compress(true);
        } else {
            httpClient = HttpClient.create().compress(true);
        }
        if (connect != null) {
            httpClient = httpClient.option(ChannelOption.CONNECT_TIMEOUT_MILLIS, Math.toIntExact(connect.toMillis()));
        }
        if (response != null) {
            httpClient = httpClient.responseTimeout(response);
        }
        return new ReactorClientHttpConnector(httpClient);
    }

    @Override
    public void destroy() {
        if (managed) {
            UrlConnectionTimeouts.register(IMAGE_URL, UrlConnectionTimeouts.NONE);
            UrlConnectionTimeouts.register(JWKS, UrlConnectionTimeouts.NONE);
        }
        providers.values().forEach(ConnectionProvider::dispose);
    }

    private static ConnectionProvider pool(String dependency, OutboundHttpProperties.Client settings) {
        ConnectionProvider.Builder pool = ConnectionProvider.builder("meitem-" + dependency).maxConnections(settings.getMaxConnections());
        if (settings.getPendingAcquireMaxCount() != null) {
            pool = pool.pendingAcquireMaxCount(settings.getPendingAcquireMaxCount());
        }
        return pool.build();
    }
```

When max-connections is set for a dependency, its connector gets its own Reactor Netty connection pool, so a slow dependency can no longer take connections from the others. The dependency's connectors with and without the response timeout share that one pool, so max-connections is the dependency's total, and pools are disposed at shutdown. Pending-acquire limits fall back to the library defaults when not set. A request that cannot get a connection fails with the pool's acquire error, which is a new outcome.

*Target `src/main/java/com/albertsons/meitem/configuration/http/DependencyBulkhead.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

import org.springframework.stereotype.Component;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.Semaphore;
import java.util.function.Supplier;

@Component
public class DependencyBulkhead {

    public static final DependencyBulkhead UNLIMITED = new DependencyBulkhead(new OutboundHttpProperties());

    private final Map<String, Semaphore> permits = new ConcurrentHashMap<>();

    public DependencyBulkhead(OutboundHttpProperties properties) {
        properties.getClients().forEach((name, client) -> {
            Integer limit = client.getMaxConcurrentCalls();
            if (limit != null) {
                if (limit < 1) {
                    throw new IllegalStateException("meitem.http.clients." + name + ".max-concurrent-calls must be positive");
                }
                permits.put(name, new Semaphore(limit));
            }
        });
    }

    // Without a configured limit the call runs directly; with one, a call that finds no free permit fails at once instead of queueing.
    public <T> T call(String dependency, Supplier<T> call) {
        Semaphore semaphore = permits.get(dependency);
        if (semaphore == null) {
            return call.get();
        }
        if (!semaphore.tryAcquire()) {
            throw new DependencyBusyException(dependency);
        }
        try {
            return call.get();
        } finally {
            semaphore.release();
        }
    }

    public static class DependencyBusyException extends RuntimeException {
        public DependencyBusyException(String dependency) {
            super("Concurrent call limit reached for " + dependency);
        }
    }
}
```

A JDK Semaphore per dependency with a deployment-valued number of permits. Without a configured limit the call runs directly; with one, a call that finds no free permit fails at once with DependencyBusyException instead of queueing behind a slow dependency.

*Target `src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java`:957-967.*

```java
// EGInfoServiceImpl: new import
import com.albertsons.meitem.configuration.http.DependencyBulkhead;

// New field
    @Autowired(required = false)
    private DependencyBulkhead dependencyBulkhead = DependencyBulkhead.UNLIMITED;

// fetchExternalApiData (fetchExternalApiDataV3 gets the same wrapper around its call)
    public String fetchExternalApiData(EnrichInfoRequest enrichInfoRequest) throws IOException {
        List<String> requestForExternalApi = generateRequestForExternalApi(enrichInfoRequest.getExternalApiRequests());
        UriComponentsBuilder uriComponentsBuilder = buildUri(requestForExternalApi);
        webClient = outboundClients.builder(OutboundClients.ENRICHMENT_GATEWAY).build();
        WebClient egClient = webClient;

        return dependencyBulkhead.call(OutboundClients.ENRICHMENT_GATEWAY, () -> egClient.get()
                .uri(uriComponentsBuilder.toUriString())
                .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .retrieve()
                .bodyToMono(String.class)
                .block());
    }
```

Wraps the enrichment-gateway call in the concurrency limit. The client and request are unchanged, and with no limit configured the call runs exactly as before.

*Target `src/main/resources/application.yml`.*

```yaml
# Added under meitem.http.clients.enrichment-gateway (next to its timeouts); blank keeps the shared pool, no limit and no breaker.
meitem:
  http:
    clients:
      enrichment-gateway:
        max-connections: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_MAX_CONNECTIONS:}
        pending-acquire-max-count: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_PENDING_ACQUIRE_MAX_COUNT:}
        max-concurrent-calls: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_MAX_CONCURRENT_CALLS:}
        circuit-breaker:
          failure-rate-threshold: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_CB_FAILURE_RATE_THRESHOLD:}
          sliding-window-size: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_CB_SLIDING_WINDOW_SIZE:}
          minimum-number-of-calls: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_CB_MINIMUM_NUMBER_OF_CALLS:}
          wait-duration-in-open-state: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_CB_WAIT_DURATION_IN_OPEN_STATE:}
          permitted-calls-in-half-open-state: ${MEITEM_HTTP_ENRICHMENT_GATEWAY_CB_PERMITTED_CALLS_IN_HALF_OPEN_STATE:}
```

Deployment values for the enrichment-gateway pool, concurrency limit and breaker, added next to its timeout keys; blank values keep the shared pool, no limit and no breaker.

*Target `build.gradle`:47-66.*

```groovy
    // Resilience4j circuit breaker; the version comes from the resilience4jVersion Gradle property because no BOM in this build manages it.
    implementation "io.github.resilience4j:resilience4j-circuitbreaker:${resilience4jVersion}"
```

Adds the approved resilience4j circuit-breaker module. The version is read from a Gradle property because no BOM in this build manages resilience4j and no approved version source exists yet.

*Target `src/main/java/com/albertsons/meitem/configuration/http/DependencyCircuitBreakers.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

import io.github.resilience4j.circuitbreaker.CircuitBreaker;
import io.github.resilience4j.circuitbreaker.CircuitBreakerConfig;
import io.github.resilience4j.circuitbreaker.CircuitBreakerRegistry;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;
import org.springframework.web.reactive.function.client.WebClientRequestException;
import org.springframework.web.reactive.function.client.WebClientResponseException;

import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.TimeoutException;
import java.util.function.Supplier;

@Component
public class DependencyCircuitBreakers {

    public static final DependencyCircuitBreakers DISABLED = new DependencyCircuitBreakers(Map.of());

    private final Map<String, CircuitBreaker> breakers;

    @Autowired
    public DependencyCircuitBreakers(OutboundHttpProperties properties) {
        this(build(properties));
    }

    private DependencyCircuitBreakers(Map<String, CircuitBreaker> breakers) {
        this.breakers = breakers;
    }

    // No breaker unless all its settings are configured for the dependency; an open breaker fails fast with CallNotPermittedException.
    public <T> T call(String dependency, Supplier<T> call) {
        CircuitBreaker breaker = breakers.get(dependency);
        return breaker == null ? call.get() : breaker.executeSupplier(call);
    }

    // Transport errors, timeouts and 5xx answers count as failures; 4xx answers (including 404) are answers, not dependency failures.
    static boolean isDependencyFailure(Throwable error) {
        for (Throwable current = error; current != null; current = current.getCause()) {
            if (current instanceof WebClientResponseException response) {
                return response.getStatusCode().is5xxServerError();
            }
            if (current instanceof WebClientRequestException || current instanceof TimeoutException) {
                return true;
            }
        }
        return false;
    }

    private static Map<String, CircuitBreaker> build(OutboundHttpProperties properties) {
        CircuitBreakerRegistry registry = CircuitBreakerRegistry.ofDefaults();
        Map<String, CircuitBreaker> result = new HashMap<>();
        properties.getClients().forEach((name, client) -> {
            OutboundHttpProperties.Breaker settings = client.getCircuitBreaker();
            if (settings == null || !settings.isConfigured()) {
                return;
            }
            CircuitBreakerConfig config = CircuitBreakerConfig.custom()
                    .failureRateThreshold(settings.getFailureRateThreshold())
                    .slidingWindowSize(settings.getSlidingWindowSize())
                    .minimumNumberOfCalls(settings.getMinimumNumberOfCalls())
                    .waitDurationInOpenState(settings.getWaitDurationInOpenState())
                    .permittedNumberOfCallsInHalfOpenState(settings.getPermittedCallsInHalfOpenState())
                    .recordException(DependencyCircuitBreakers::isDependencyFailure)
                    .build();
            result.put(name, registry.circuitBreaker(name, config));
        });
        return Map.copyOf(result);
    }
}
```

One resilience4j circuit breaker per dependency that has all breaker settings configured; others run directly. Transport failures, timeouts and 5xx answers count as failures and 4xx answers do not, so a 'not found' answer never opens the breaker. An open breaker fails the call at once with CallNotPermittedException. No threshold, window or wait value is set in code.

*Target `src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java`:957-967.*

```java
// EGInfoServiceImpl: new import
import com.albertsons.meitem.configuration.http.DependencyCircuitBreakers;

// New field
    @Autowired(required = false)
    private DependencyCircuitBreakers dependencyCircuitBreakers = DependencyCircuitBreakers.DISABLED;

// fetchExternalApiData (fetchExternalApiDataV3 gets the same wrapper): the breaker sits outside the concurrency limit
        return dependencyCircuitBreakers.call(OutboundClients.ENRICHMENT_GATEWAY,
                () -> dependencyBulkhead.call(OutboundClients.ENRICHMENT_GATEWAY, () -> egClient.get()
                        .uri(uriComponentsBuilder.toUriString())
                        .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                        .retrieve()
                        .bodyToMono(String.class)
                        .block()));
```

Puts the breaker around the concurrency-limited enrichment-gateway call. With no breaker configured the call runs exactly as with the concurrency limit alone.

**Notes:** A reused connector still shares the default connection pool, so isolation exists only after the per-dependency pool settings are configured. Limits set too low reject legitimate peak traffic, so size them from capacity data; the Resilience4j version also still needs an approved source. Undo by reverting the reuse edits; the isolation features stay off while their values are blank.

**MSFT Reference:** [Bulkhead pattern](https://learn.microsoft.com/azure/architecture/patterns/bulkhead)

---

#### P1-004: Blocking MongoDB and HTTP work runs on the JVM common pool, an unbounded-queue executor, a never-shut-down static pool, and self-invoked @Async methods

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Blocking MongoDB and HTTP work runs on the JVM common pool, an unbounded-queue executor, a never-closed static pool, and self-invoked `@Async` methods.

**What does this solve:** Each fan-out gets its own deployment-sized pool, the never-closed static pool disappears, the report pool's limits take effect, and misleading `@Async` annotations are removed.

**Resiliency Impact:** During a MongoDB election or a slow dependency, blocking work saturates the shared common pool used by every parallel stream, request threads wait on unbounded joins, and unbounded queues hide overload until latency or memory fails.

**Recommended Fix:** Add `FanOutExecutors` with one named executor per call site, sized only from `meitem.executor` settings (blank keeps today's executor), run overflow on the caller, shut the item-list pool down with the context, give the report pool a bounded queue, and remove `@Async` from self-invoked methods.

**File:** `src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java`:78-105

```java
    private FanOutResult fanOut(List<String> terms, int perStoreLimit) {
        Set<Store> stores = properties.getStores();
        if (stores.isEmpty()) {
            log.warn("gtin search ran with no stores configured - check meitem.gtin-search.stores");
            return new FanOutResult(List.of(), false);
        }

        List<CompletableFuture<List<GtinMatch>>> futures = new ArrayList<>();
        if (stores.contains(Store.HIERARCHY_V2)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findHierarchyApproved(terms, perStoreLimit)));
        }
        if (stores.contains(Store.TRANSIENT_HIERARCHY_V2)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findHierarchyTransient(terms, perStoreLimit)));
        }
        if (stores.contains(Store.CONSUMER_UNITS)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findConsumerUnitApproved(terms, perStoreLimit)));
        }
        if (stores.contains(Store.TRANSIENT_CONSUMER_UNITS)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findConsumerUnitTransient(terms, perStoreLimit)));
        }
        if (stores.contains(Store.ITEM_UPC)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findItemUpcApproved(terms, perStoreLimit)));
        }
        if (stores.contains(Store.TRANSIENT_ITEM_UPC)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findItemUpcTransient(terms, perStoreLimit)));
        }

        CompletableFuture.allOf(futures.toArray(new CompletableFuture[0])).join();
```

**File:** `src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java`:1288-1303

```java
        CompletableFuture<List<TransientConsumerUnit>> transientConsumerUnitsFuture = CompletableFuture.supplyAsync(() ->
                mongoTemplate.find(
                        Query.query(Criteria.where("corporateItemCode").in(corporateItemCodes).and("itemId").is(itemId)),
                        TransientConsumerUnit.class
                )
        );
        CompletableFuture<List<ItemConsumerUnit>> itemConsumerUnitsFuture = CompletableFuture.supplyAsync(() ->
                mongoTemplate.find(
                        Query.query(Criteria.where("corporateItemCode").in(corporateItemCodes).and("itemId").is(itemId)),
                        ItemConsumerUnit.class
                )
        );

        // Wait for both queries to complete
        List<TransientConsumerUnit> transientConsumerUnits = transientConsumerUnitsFuture.join();
        List<ItemConsumerUnit> itemConsumerUnits = itemConsumerUnitsFuture.join();
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java`:99-110

```java
    @Async
    public CompletableFuture<List<Item>> getItems(List<String> itemIdList, AuthRole role,
                                           String userId, ToDoListRequest toDoListRequest,
                                           List<String> vendorNumbers) {


        log.info("Start : Retrieve Transient Items based on Items Ids from workflow service.");

        // Remove RevisionItems
        //TODO - need to discuss with business  excludeRevisionItems(role, transientModels);

        return CompletableFuture.supplyAsync(() ->
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java`:248-262

```java
        CompletableFuture<Set<String>> declinedFuture = CompletableFuture
                .supplyAsync(() -> getDeclinedItemIdsBatch(itemIds), manageItemListExecutor);

        CompletableFuture<Set<String>> multiUpcFuture = isMultiUpcActive
                ? CompletableFuture.supplyAsync(() -> getMultiUpcItemIdsBatch(items), manageItemListExecutor)
                : CompletableFuture.completedFuture(Set.of());

        // Non-DB work runs on main thread WHILE DB calls execute in parallel
        updateWorkflowDisplayText(role, items);
        if (isMaintenanceActive) updateMaintenanceRibbonText(role, items);
        if (!isFreshNavigationActive) updateItemNavigationType(viewItemListResponse);

        // Wait for both parallel DB results
        Set<String> declinedItemIds = declinedFuture.join();
        Set<String> multiUpcItemIds = multiUpcFuture.join();
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java`:200-200

```java
    private static final ExecutorService manageItemListExecutor = Executors.newFixedThreadPool(8);
```

**File:** `src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java`:11-22

```java
    @Bean("threadPoolExecutor")
    public TaskExecutor getThreadPoolExecutor() {
        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();
        executor.setCorePoolSize(10);
        executor.setMaxPoolSize(1000);
        executor.setAllowCoreThreadTimeOut(false);
        executor.setKeepAliveSeconds(120);
        executor.setThreadNamePrefix("Report-task-");
        executor.setAwaitTerminationSeconds(600);
        executor.setWaitForTasksToCompleteOnShutdown(true);
        executor.initialize();
        return executor;
```

**File:** `src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java`:162-166

```java
        Optional.ofNullable(itemCommunicationEventsModel.getEventName())
                .filter(communicationEventName ->  EmailRequiredTransitions.getNames().contains(communicationEventName.toLowerCase()))
                .ifPresent(communicationEventName -> {
                    log.info("SendEmailForSingleItem: Started for itemId: {} with event: {}", itemCommunicationEventsModel.getItemId(), eventName);
                    sendEmailForSingleItem(itemCommunicationEventsModel, headers);
```

**File:** `src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java`:183-183

```java
				CompletableFuture<List<ItemTransientModel>> transientItemList = getTransientItemList(
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/configuration/ExecutorPoolProperties.java` (new file).*

```java
package com.albertsons.meitem.configuration;

import lombok.Getter;
import lombok.Setter;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.convert.DurationUnit;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.time.temporal.ChronoUnit;
import java.util.LinkedHashMap;
import java.util.Map;

@Component
@ConfigurationProperties(prefix = "meitem.executor")
@Getter
@Setter
public class ExecutorPoolProperties {

    /** Fan-out pools by name. A blank value binds as null, which keeps the executor the call site used before. */
    private Map<String, Pool> pools = new LinkedHashMap<>();

    /** Settings of the report pool (bean "threadPoolExecutor"). */
    private Report report = new Report();

    @Getter
    @Setter
    public static class Pool {
        private Integer threads;
        private Integer queueCapacity;
    }

    @Getter
    @Setter
    public static class Report {
        private Integer maxPoolSize;
        private Integer queueCapacity;
        // Read by the report pool's shutdown wait; null keeps the current wait. A bare number counts as seconds.
        @DurationUnit(ChronoUnit.SECONDS)
        private Duration awaitTermination;
    }
}
```

Binds the per-pool thread count and queue capacity under meitem.executor. Every value is optional: a blank environment variable binds as null, and null keeps the executor each call site used before. The report block also carries the report pool's shutdown wait, which the shutdown change reads.

*Target `src/main/java/com/albertsons/meitem/configuration/FanOutExecutors.java` (new file).*

```java
package com.albertsons.meitem.configuration;

import com.albertsons.meitem.observability.FailureSignals;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.DisposableBean;
import org.springframework.beans.factory.InitializingBean;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.scheduling.concurrent.CustomizableThreadFactory;
import org.springframework.stereotype.Component;

import java.util.Map;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.Executor;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.RejectedExecutionHandler;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;
import java.util.function.Supplier;

/**
 * Named executors for request-scoped fan-out work: parallel MongoDB lookups that the calling thread joins.
 * A pool gets its own named threads only when its thread count is configured; otherwise the call site keeps the
 * executor it used before (CompletableFuture's default async executor, or the fixed item-list pool).
 * A task running on one of these pools must never submit to the same pool and wait for the result.
 */
@Slf4j
@Component
public class FanOutExecutors implements InitializingBean, DisposableBean {

    public static final String GTIN_SEARCH = "gtin-search";
    public static final String WAREHOUSE_CONSUMER_UNITS = "warehouse-consumer-units";
    public static final String TODO_LIST = "todo-list";
    public static final String ITEM_LIST = "item-list";

    // The executor supplyAsync uses when none is given: the common pool when its parallelism is above 1, else a thread per task.
    private static final Executor DEFAULT_ASYNC = new CompletableFuture<Void>().defaultExecutor();

    /** For classes built without Spring (plain unit tests): every name maps to CompletableFuture's default async executor. */
    public static final FanOutExecutors UNMANAGED = new FanOutExecutors(new ExecutorPoolProperties(), false);

    // Size of the item-list pool before it became configurable, kept so an unconfigured deployment behaves the same.
    static final int LEGACY_ITEM_LIST_THREADS = 8;

    private final ExecutorPoolProperties properties;
    private final boolean managed;
    private final Map<String, Executor> executors = new ConcurrentHashMap<>();
    private final Map<String, ThreadPoolExecutor> owned = new ConcurrentHashMap<>();

    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    @Autowired
    public FanOutExecutors(ExecutorPoolProperties properties) {
        this(properties, true);
    }

    private FanOutExecutors(ExecutorPoolProperties properties, boolean managed) {
        this.properties = properties;
        this.managed = managed;
    }

    @Override
    public void afterPropertiesSet() {
        properties.getPools().forEach((name, pool) -> {
            if (pool.getThreads() != null && pool.getThreads() < 1) {
                throw new IllegalStateException("meitem.executor.pools." + name + ".threads must be at least 1");
            }
            if (pool.getQueueCapacity() != null && pool.getQueueCapacity() < 1) {
                throw new IllegalStateException("meitem.executor.pools." + name + ".queue-capacity must be at least 1");
            }
        });
    }

    public Executor get(String name) {
        return executors.computeIfAbsent(name, this::create);
    }

    private Executor create(String name) {
        ExecutorPoolProperties.Pool pool = properties.getPools().get(name);
        Integer threads = pool == null ? null : pool.getThreads();
        if (!managed || (threads == null && !ITEM_LIST.equals(name))) {
            return DEFAULT_ASYNC;
        }
        int size = threads != null ? threads : LEGACY_ITEM_LIST_THREADS;
        Integer capacity = pool == null ? null : pool.getQueueCapacity();
        BlockingQueue<Runnable> queue = capacity == null ? new LinkedBlockingQueue<>() : new ArrayBlockingQueue<>(capacity);
        ThreadPoolExecutor executor = new ThreadPoolExecutor(size, size, 0L, TimeUnit.MILLISECONDS, queue,
                new CustomizableThreadFactory("meitem-" + name + "-"), new RunOnCaller(name, () -> failureSignals));
        owned.put(name, executor);
        log.info("Fan-out pool {} uses {} threads and {} queue", name, size,
                capacity == null ? "an unbounded" : "a bounded " + capacity + "-slot");
        return executor;
    }

    @Override
    public void destroy() {
        owned.forEach((name, executor) -> executor.shutdown());
    }

    /**
     * Runs a task on the submitting thread when the queue is full, and also after the pool was shut down,
     * so a joined future always completes instead of being dropped.
     */
    public static final class RunOnCaller implements RejectedExecutionHandler {

        private final String pool;
        private final Supplier<FailureSignals> signals;

        public RunOnCaller(String pool, Supplier<FailureSignals> signals) {
            this.pool = pool;
            this.signals = signals;
        }

        @Override
        public void rejectedExecution(Runnable task, ThreadPoolExecutor executor) {
            signals.get().operationOutcome("executor." + pool, "ran-on-caller");
            task.run();
        }
    }
}
```

One managed component hands out a named executor per fan-out call site. Unconfigured pools, and every name of the unmanaged instance, return CompletableFuture's default async executor (common pool when its parallelism > 1, otherwise a thread per task), which is the executor supplyAsync uses today for the search, warehouse and to-do lookups; the item-list pool keeps its fixed eight threads with an unbounded queue, now with named threads and a shutdown when the context closes. A configured pool gets its own fixed thread count and an optional bounded queue. When the queue is full the task runs on the calling thread (which also slows the caller down) instead of failing, and the same happens after shutdown, so no joined future is ever left incomplete and no request gets a new error. Each such overflow is counted through the failure-signal interface. Sizes come only from configuration.

*Target `src/main/resources/application.yml`:1-9.*

```yaml
meitem:
  executor:
    # Named pools for parallel MongoDB lookups that a request waits for. A pool without "threads" keeps the
    # executor it used before: CompletableFuture's default async executor (common pool when its parallelism > 1,
    # otherwise a thread per task); the item-list pool keeps its fixed eight threads.
    # When a bounded queue is full, the task runs on the calling thread instead of failing.
    # Parallel streams elsewhere still use the common pool: new blocking I/O must use a named pool from this block.
    pools:
      gtin-search:
        threads: ${MEITEM_EXECUTOR_GTIN_SEARCH_THREADS:}
        queue-capacity: ${MEITEM_EXECUTOR_GTIN_SEARCH_QUEUE_CAPACITY:}
      warehouse-consumer-units:
        threads: ${MEITEM_EXECUTOR_WAREHOUSE_CONSUMER_UNITS_THREADS:}
        queue-capacity: ${MEITEM_EXECUTOR_WAREHOUSE_CONSUMER_UNITS_QUEUE_CAPACITY:}
      todo-list:
        threads: ${MEITEM_EXECUTOR_TODO_LIST_THREADS:}
        queue-capacity: ${MEITEM_EXECUTOR_TODO_LIST_QUEUE_CAPACITY:}
      item-list:
        threads: ${MEITEM_EXECUTOR_ITEM_LIST_THREADS:}
        queue-capacity: ${MEITEM_EXECUTOR_ITEM_LIST_QUEUE_CAPACITY:}
    # Report pool (bean threadPoolExecutor). Blank keeps up to 1000 threads behind an unbounded queue.
    report:
      max-pool-size: ${MEITEM_EXECUTOR_REPORT_MAX_POOL_SIZE:}
      queue-capacity: ${MEITEM_EXECUTOR_REPORT_QUEUE_CAPACITY:}
```

Adds the meitem.executor block under the existing meitem mapping. Every value defaults to blank, which binds as unset and keeps today's executors, so the file can ship before the sizes are known. The comment states the rule for the remaining parallel streams: they stay on the common pool, and new blocking I/O must use a named pool from this block.

*Target `src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java`:78-105.*

```java
@Service
@Slf4j
@RequiredArgsConstructor
public class GtinSearchResolverImpl implements GtinSearchResolver {

    private final GtinFragmentValidator validator;
    private final GtinStoreRepository storeRepository;
    private final ResolvedItemFilter resolvedItemFilter;
    private final GtinSearchProperties properties;

    // Not a constructor argument, so code that calls the four-argument constructor keeps today's default executor.
    @Autowired(required = false)
    private FanOutExecutors fanOutExecutors = FanOutExecutors.UNMANAGED;

    // resolve(...), pageSize(...) and every other method stay exactly as they are; only fanOut changes.

    private FanOutResult fanOut(List<String> terms, int perStoreLimit) {
        Set<Store> stores = properties.getStores();
        if (stores.isEmpty()) {
            log.warn("gtin search ran with no stores configured - check meitem.gtin-search.stores");
            return new FanOutResult(List.of(), false);
        }

        Executor executor = fanOutExecutors.get(FanOutExecutors.GTIN_SEARCH);
        List<CompletableFuture<List<GtinMatch>>> futures = new ArrayList<>();
        if (stores.contains(Store.HIERARCHY_V2)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findHierarchyApproved(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.TRANSIENT_HIERARCHY_V2)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findHierarchyTransient(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.CONSUMER_UNITS)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findConsumerUnitApproved(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.TRANSIENT_CONSUMER_UNITS)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findConsumerUnitTransient(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.ITEM_UPC)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findItemUpcApproved(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.TRANSIENT_ITEM_UPC)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findItemUpcTransient(terms, perStoreLimit), executor));
        }

        CompletableFuture.allOf(futures.toArray(new CompletableFuture[0])).join();

        List<GtinMatch> all = new ArrayList<>();
        boolean scanLimitReached = false;
        for (CompletableFuture<List<GtinMatch>> future : futures) {
            scanLimitReached |= addBatch(all, future.join(), perStoreLimit);
        }
        return new FanOutResult(all, scanLimitReached);
    }
}
```

The six store lookups run on the gtin-search pool instead of CompletableFuture's default async executor. The class annotation changes from @AllArgsConstructor to @RequiredArgsConstructor: all four existing fields are final, so the generated constructor is identical, and the new non-final field is injected by Spring without becoming a constructor argument. Add the imports for Autowired, Executor, FanOutExecutors and RequiredArgsConstructor. Unconfigured, the executor is still CompletableFuture's default async executor (common pool when its parallelism > 1, otherwise a thread per task), so results and errors are unchanged.

*Target `src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java`:1288-1303.*

```java
    // New field (field injection, so the explicit constructor used by tests is unchanged).
    @Autowired(required = false)
    private FanOutExecutors fanOutExecutors = FanOutExecutors.UNMANAGED;

    // In setConsumerUnits(...): only the executor argument of the two lookups is new.
        Executor consumerUnitExecutor = fanOutExecutors.get(FanOutExecutors.WAREHOUSE_CONSUMER_UNITS);
        CompletableFuture<List<TransientConsumerUnit>> transientConsumerUnitsFuture = CompletableFuture.supplyAsync(() ->
                mongoTemplate.find(
                        Query.query(Criteria.where("corporateItemCode").in(corporateItemCodes).and("itemId").is(itemId)),
                        TransientConsumerUnit.class
                ), consumerUnitExecutor
        );
        CompletableFuture<List<ItemConsumerUnit>> itemConsumerUnitsFuture = CompletableFuture.supplyAsync(() ->
                mongoTemplate.find(
                        Query.query(Criteria.where("corporateItemCode").in(corporateItemCodes).and("itemId").is(itemId)),
                        ItemConsumerUnit.class
                ), consumerUnitExecutor
        );
```

The two consumer-unit queries of setConsumerUnits run on the warehouse-consumer-units pool. The field is field-injected and defaults to the unmanaged instance, which returns today's default async executor, so the explicit constructor and its test setup stay as they are. Add the imports for Executor and FanOutExecutors (Autowired is already imported).

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java`:99-110.*

```java
    @Autowired(required = false)
    private FanOutExecutors fanOutExecutors = FanOutExecutors.UNMANAGED;

    // In getItems(...): the statements before this return and their comments stay as they are. The lambda is
    // unchanged (all of its comments included); only the executor argument after it is new.
        return CompletableFuture.supplyAsync(() ->
        {
            List<Item> itemList = new ArrayList<>();
            try {
                List<ItemTransientModel> transientModels = fetchTransientItems(itemIdList, role,
                        userId, toDoListRequest, vendorNumbers);

                transientModels.forEach(transientModel ->
                        createToDoListResponseForTransientItems(transientModel, itemList));

                // Item is not found in transient, may be present in overview
                List<String> missingTransientItemIds = itemIdList.stream()
                        .filter(itemId -> transientModels.stream().map(ItemTransientModel::getId)
                                .noneMatch(id -> StringUtils.equals(id, itemId)))
                        .toList();

                log.info("@@@ Partial CIC created items can be available in Overview :{}",missingTransientItemIds);

                // II-14701 - table search change
                // STAB-1275 Dashboard search change -
                // If the itemIds are already appended in toDoListRequest, then no need to search in ItemOverview
                if (org.apache.commons.collections4.CollectionUtils.isNotEmpty(missingTransientItemIds)
                         && toDoListRequest.getFilterParams() != null &&
                                CollectionUtils.isEmpty(toDoListRequest.getFilterParams().getItemIds())) {
                    BasicDBObject itemOverviewQuery =  itemOverviewSearch(missingTransientItemIds,toDoListRequest);
                    log.info("@@@ - Search in IntemOverview. Query for Partially CIC item  : {} ",itemOverviewQuery.toJson());
                    List<ItemOverviewModel> itemOverviewModels = createItemOverviewRepository.findByQuery(itemOverviewQuery);

                    //List<ItemOverviewModel> itemOverviewModels = createItemOverviewRepository.findByItemIdIn(missingTransientItemIds);

                    if (!CollectionUtils.isEmpty(itemOverviewModels)) {
                        itemOverviewModels.forEach(itemOverviewModel -> createToDoListResponseForOverviewItems(itemOverviewModel, itemList));
                    }
                }
                // Adding the case to handle the results returned from dashboard search
                else if (toDoListRequest.getFilterParams() != null &&
                        !CollectionUtils.isEmpty(toDoListRequest.getFilterParams().getItemIds())){

                    List<ItemOverviewModel> itemOverviewModels = createItemOverviewRepository.
                            findAllByItemId(missingTransientItemIds);

                    if (!CollectionUtils.isEmpty(itemOverviewModels)) {
                        itemOverviewModels.forEach(itemOverviewModel -> createToDoListResponseForOverviewItems(itemOverviewModel, itemList));
                    }
                }
            } catch (Exception ex) {
                log.error("Error while retrieving the Todo item List from workflow :{}", ex);
                Thread.currentThread().interrupt();
                throw new ProductNotFoundException(ex.getMessage());
            }

            log.info("End : Retrieve Transient Items based on Items Ids from workflow service.");

            return itemList;
        }, fanOutExecutors.get(FanOutExecutors.TODO_LIST));

    // updateCreatedAndUpdatedTime(...): only the executor argument after the lambda is new.
    @Async
    public CompletableFuture<List<CommonItemAttributeModel>> updateCreatedAndUpdatedTime(List<String> itemIds) {
        return CompletableFuture.supplyAsync(() -> {
            log.info("Start : Retrieve Common Attributes based on Items Ids from workflow service.");
            String itemArrayAsString = itemIds.stream()
                    .collect(Collectors.joining(" ", "('", "')"));
            List<CommonItemAttributeModel> commonItemAttributeModelList = commonItemAttributeRepository
                    .findByIndexQuery(COMMON_ITEM_ATTR_INDEX, itemArrayAsString);


            log.info("List Common Attributes : {} ", commonItemAttributeModelList);
            log.info("End : List of Common Attributes based on Items Ids from workflow service.");
            return commonItemAttributeModelList;
        }, fanOutExecutors.get(FanOutExecutors.TODO_LIST));

        // return CompletableFuture.completedFuture(new ArrayList<>());
    }
```

Both @Async methods run on the default @Async pool and then wait for an inner lookup. The inner lookup moves from CompletableFuture's default async executor (common pool when its parallelism > 1, otherwise a thread per task) to the todo-list pool, which is a different pool from the one the outer method runs on, so the outer thread never waits on a task queued behind itself. Only the executor argument after each lambda and the field are new. The getItems snippet starts at its return statement: the statements and comments before it stay as they are, and every comment inside the lambda and after the second method's return is kept.

*Target `src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java`:200-200.*

```java
    // Replaces: private static final ExecutorService manageItemListExecutor = Executors.newFixedThreadPool(8);
    @Autowired(required = false)
    private FanOutExecutors fanOutExecutors = FanOutExecutors.UNMANAGED;

    // In getItemList(...) and getGtinSearchItemList(...): the two lookups use the managed item-list pool.
        Executor manageItemListExecutor = fanOutExecutors.get(FanOutExecutors.ITEM_LIST);
        CompletableFuture<Set<String>> declinedFuture = CompletableFuture
                .supplyAsync(() -> getDeclinedItemIdsBatch(itemIds), manageItemListExecutor);

        CompletableFuture<Set<String>> multiUpcFuture = isMultiUpcActive
                ? CompletableFuture.supplyAsync(() -> getMultiUpcItemIdsBatch(items), manageItemListExecutor)
                : CompletableFuture.completedFuture(Set.of());
```

Removes the static fixed pool that was never shut down and takes the item-list pool from the managed component instead. Unconfigured, that pool has the same eight threads and unbounded queue, but its threads are named and it is shut down with the context. A local variable keeps the old name so both supplyAsync lines are unchanged in getItemList and getGtinSearchItemList. Remove the Executors and ExecutorService imports and add Executor and FanOutExecutors. Tests that build the service with new run the lookups on CompletableFuture's default async executor.

*Target `src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java`:11-22.*

```java
package com.albertsons.meitem.configuration;

import com.albertsons.meitem.observability.FailureSignals;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.core.task.TaskExecutor;
import org.springframework.scheduling.concurrent.ThreadPoolTaskExecutor;

@Configuration
public class ExecutorConfig {

    @Bean("threadPoolExecutor")
    public TaskExecutor getThreadPoolExecutor(ExecutorPoolProperties executorPoolProperties,
                                              ObjectProvider<FailureSignals> failureSignals) {
        ExecutorPoolProperties.Report report = executorPoolProperties.getReport();
        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();
        executor.setCorePoolSize(10);
        // Blank settings keep today's pool: a 1000-thread maximum that never applies because the queue is unbounded.
        executor.setMaxPoolSize(report.getMaxPoolSize() != null ? report.getMaxPoolSize() : 1000);
        if (report.getQueueCapacity() != null) {
            executor.setQueueCapacity(report.getQueueCapacity());
            executor.setRejectedExecutionHandler(new FanOutExecutors.RunOnCaller("report",
                    () -> failureSignals.getIfAvailable(() -> FailureSignals.NOOP)));
        }
        executor.setAllowCoreThreadTimeOut(false);
        executor.setKeepAliveSeconds(120);
        executor.setThreadNamePrefix("Report-task-");
        executor.setAwaitTerminationSeconds(600);
        executor.setWaitForTasksToCompleteOnShutdown(true);
        executor.initialize();
        return executor;
    }
}
```

The report pool's maximum size and queue capacity become settings. Blank keeps today's pool exactly: ten threads, a 1000-thread maximum that never applies, and an unbounded queue with the default rejection policy. Setting a queue capacity bounds the queue, lets the pool grow to the maximum, and runs any further task on the calling thread, so a report request never gets a new rejection error. Set the maximum together with the capacity; a maximum below ten fails at startup.

*Target `src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java`:162-166.*

```java
    /**
     * For sending single email per event. Runs on the caller's thread: it is only called from
     * saveCommunicationEvents in this class, so the async proxy never applied.
     */
    public void sendEmailForSingleItem(ItemCommunicationEventsModel itemCommunicationEventsModel, HttpHeaders headers){
        try {
            String itemId = itemCommunicationEventsModel.getItemId();
            Mono<ItemCommunicationEventsModel> itemCommunicationMono = Mono.just(itemCommunicationEventsModel);
            HttpStatus responseStatus = webClient.post().uri(singlemailurl)
                    .header(GlobalConstants.AUTHORIZATION, headers.getFirst(GlobalConstants.AUTHORIZATION))
                    .header(GlobalConstants.AUTHORIZATION_MSP,headers.getFirst(GlobalConstants.AUTHORIZATION_MSP))
                    .header(GlobalConstants.AUTHROLE, itemCommunicationEventsModel.getPersona())
                    .body(itemCommunicationMono, new ParameterizedTypeReference<ItemCommunicationEventsModel>() {
                    })
                    .retrieve()
                    .bodyToMono(HttpStatus.class)
                    .block();
            if(HttpStatus.OK.equals(responseStatus)){
                log.info("SendEmailForSingleItem: Completed for itemId: {} with response {}", itemId, responseStatus);
            } else {
                log.error("SendEmailForSingleItem: Error received for itemId: {} after calling. statusCode: {}", itemId, responseStatus);
            }
        } catch (RestClientException exception) {
            log.error("SendEmailForSingleItem: Error occurred for itemId: {} when calling. Error: {}", itemCommunicationEventsModel.getItemId(), exception);
        }
    }
```

Removes the @Async annotation only. The method is called from saveCommunicationEvents in the same class, so the proxy never applied and the email call already runs on the request thread; removing the annotation keeps that behavior and stops it from looking asynchronous. Making the email really asynchronous would return the response before the email is sent and is a separate decision. Remove the Async import if nothing else uses it.

*Target `src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java`:183-183.*

```java
    // Runs on the caller's thread: only getItemListOnFilter in this class calls it, so the async proxy never applied.
    public CompletableFuture<List<ItemTransientModel>> getTransientItemList(ViewItemListRequest viewItemListRequest) {
        Pageable pageable = PageRequest.of(viewItemListRequest.getPage(), viewItemListRequest.getOffset());
        List<String> filteredlist = viewItemListRequest.getStatus().stream().filter(Objects::nonNull)
                .filter(Predicate.not(String::isEmpty)).collect(Collectors.toList());
        BasicDBObject query = new BasicDBObject();
        List<BasicDBObject> andQuery = new ArrayList<>();
        if (!CollectionUtils.isEmpty(filteredlist)) {
            andQuery.add(new BasicDBObject("statusCorp", ITEMSTATUS_N));
        }
        if (!Optional.ofNullable(viewItemListRequest.getCategory()).orElse(StringUtils.EMPTY).isEmpty()) {
            andQuery.add(new BasicDBObject("smic.categoryCode", Integer.valueOf(viewItemListRequest.getCategory())));
        }
        if (Optional.ofNullable(viewItemListRequest.getGroup()).isPresent() && viewItemListRequest.getGroup() > 0) {
            andQuery.add(new BasicDBObject("smic.groupCode", viewItemListRequest.getGroup()));
        }
        query.put("$and", andQuery);
        Page<ItemTransientModel> itemTransientModelList = CollectionUtils.isEmpty(andQuery)
                ? itemTransientRepository.findAll(pageable)
                : itemTransientRepository.find(query, pageable);
        return CompletableFuture.completedFuture(itemTransientModelList.toList());
    }
```

Removes the @Async annotation only from this MongoDB lookup. It is called from getItemListOnFilter in the same class, so it already runs on the caller's thread and returns a completed future; the return type stays so callers and tests are unchanged. Nothing else in the class changes; in particular getItemList keeps its annotation and behavior.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/ViewListServiceImpl.java`.*

```java
    // Runs on the caller's thread: only getItemListOnSearchV2 in this class calls it. Through the async proxy a
    // Map-returning method would return null, so it must not carry @Async.
    public Map<String, Object> getItemListAndCountMap(ViewItemSearchListRequest viewItemSearchListRequest) {
        MongoCollection<Document> collection = mongoTemplate.getCollection(GlobalConstants.TRANSIENT_COLLECTION);
        List<Document> aggDocument = new ArrayList<>();
        Document matchDocument = new Document();
        if (Optional.ofNullable(viewItemSearchListRequest.getSearchBy()).isPresent()
                && viewItemSearchListRequest.getSearchBy().contains(VENDOR) && !CollectionUtils.isEmpty(
                viewItemSearchListRequest.getSearchValue())) {
            matchDocument.append(VENDOR_INFO_VENDOR_NUMBER, new Document(IN, viewItemSearchListRequest.getSearchValue()));
        }
        aggDocument.add(new Document(AdvanceSearchConstants.MATCH_OPERATOR, matchDocument));
        aggDocument.add(createProjectStageForTransientItem());
        aggDocument.add(new Document(AdvanceSearchConstants.UNIONWITH, new Document(AdvanceSearchConstants.COLL,ITEM_OVERVIEW_COLLECTION).append(AdvanceSearchConstants.PIPELINE, PipelineHelper.createItemoverviewDistributionPipelineForViewList(matchDocument))));
        List<Document> countDocument = new ArrayList<>(aggDocument);
        aggDocument.add(new Document(SORT,new Document(WORKFLOWSTATUSTYPE,1).append(ID,-1)));
        aggDocument.add(new Document(AdvanceSearchConstants.SKIP_OPERATOR, viewItemSearchListRequest.getPage() * viewItemSearchListRequest.getOffset()));
        aggDocument.add(new Document(AdvanceSearchConstants.LIMIT_OPERATOR, viewItemSearchListRequest.getOffset()));
        long totalCount = 0;
        // count logic

        ListIterator<Document> listIterator = countDocument.listIterator();
        while (listIterator.hasNext()) {
            Document currentDocument = listIterator.next();
            if (currentDocument != null && currentDocument.containsKey(PROJECT)) {
                listIterator.set(new Document().append(PROJECT, new Document(CORPORATE_ITEM_CODE_KEY, 1L)));
                break;
            }
        }
        countDocument.add(new Document(AdvanceSearchConstants.COUNT_OPERATOR,AdvanceSearchConstants.COUNT));
        Iterable<Document> countResult = collection.aggregate(countDocument);
        totalCount = getTotalCount(countResult);
        return getViewListResultsMap(collection, aggDocument, totalCount);
    }
```

Removes the @Async annotation only. The method is called from getItemListOnSearchV2 in the same class and returns a Map, so it has always run synchronously; through the async proxy it would return null. Remove the Async import, which becomes unused.

*Target `src/main/java/com/albertsons/meitem/configuration/FanOutDeadlines.java` (new file).*

```java
package com.albertsons.meitem.configuration;

import lombok.Getter;
import lombok.Setter;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;

/**
 * Longest time a request waits for the results of a fan-out pool. A pool without an entry waits as long as it takes
 * (today's behavior). When the wait ends, the join throws a CompletionException caused by a TimeoutException; the
 * lookup that is still running is not cancelled and finishes on its pool thread.
 */
@Component
@ConfigurationProperties(prefix = "meitem.executor")
@Getter
@Setter
public class FanOutDeadlines {

    public static final FanOutDeadlines NONE = new FanOutDeadlines();

    private Map<String, Duration> joinTimeouts = new LinkedHashMap<>();

    public <T> T join(CompletableFuture<T> future, String pool) {
        Duration timeout = joinTimeouts.get(pool);
        if (timeout == null) {
            return future.join();
        }
        return future.orTimeout(timeout.toMillis(), TimeUnit.MILLISECONDS).join();
    }
}
```

An opt-in, per-pool limit on how long a request waits for its fan-out results. Without an entry the join waits as long as it takes, exactly as today. With an entry, a slow lookup ends the wait with a timeout, which turns a slow answer into a failure; that is a new outcome and needs the owners' agreement.

*Target `src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java`:78-105.*

```java
    @Autowired(required = false)
    private FanOutDeadlines fanOutDeadlines = FanOutDeadlines.NONE;

    private FanOutResult fanOut(List<String> terms, int perStoreLimit) {
        Set<Store> stores = properties.getStores();
        if (stores.isEmpty()) {
            log.warn("gtin search ran with no stores configured - check meitem.gtin-search.stores");
            return new FanOutResult(List.of(), false);
        }

        Executor executor = fanOutExecutors.get(FanOutExecutors.GTIN_SEARCH);
        List<CompletableFuture<List<GtinMatch>>> futures = new ArrayList<>();
        if (stores.contains(Store.HIERARCHY_V2)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findHierarchyApproved(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.TRANSIENT_HIERARCHY_V2)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findHierarchyTransient(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.CONSUMER_UNITS)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findConsumerUnitApproved(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.TRANSIENT_CONSUMER_UNITS)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findConsumerUnitTransient(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.ITEM_UPC)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findItemUpcApproved(terms, perStoreLimit), executor));
        }
        if (stores.contains(Store.TRANSIENT_ITEM_UPC)) {
            futures.add(CompletableFuture.supplyAsync(() -> storeRepository.findItemUpcTransient(terms, perStoreLimit), executor));
        }

        // Only this line and the field above are new: a configured wait ends in the existing SEARCH_UNAVAILABLE result.
        fanOutDeadlines.join(CompletableFuture.allOf(futures.toArray(new CompletableFuture[0])), FanOutExecutors.GTIN_SEARCH);

        List<GtinMatch> all = new ArrayList<>();
        boolean scanLimitReached = false;
        for (CompletableFuture<List<GtinMatch>> future : futures) {
            scanLimitReached |= addBatch(all, future.join(), perStoreLimit);
        }
        return new FanOutResult(all, scanLimitReached);
    }
```

Builds on the pool change of the same method: only the deadline field and the join line are new. The search already catches runtime failures and answers SEARCH_UNAVAILABLE, so a configured wait limit uses that existing result. Other fan-out joins keep waiting until this result is accepted for them too.

*Target `src/main/resources/application.yml`:1-9.*

```yaml
meitem:
  executor:
    # Longest wait of a request for a pool's lookups; blank waits as long as it takes (today).
    join-timeouts:
      gtin-search: ${MEITEM_EXECUTOR_GTIN_SEARCH_JOIN_TIMEOUT:}
```

Adds the opt-in wait limit for the search pool under meitem.executor (merge into the block added for the pools). Blank keeps today's unbounded wait.

**Notes:** A pool sized too small moves work onto request threads through caller-runs, which slows those requests rather than failing them, so size pools from regional workload data. A task on a fan-out pool must never submit to and wait on the same pool. Undo by leaving every `meitem.executor` value blank, which restores today's executors.

**MSFT Reference:** [Bulkhead pattern](https://learn.microsoft.com/azure/architecture/patterns/bulkhead)

### Graceful Shutdown / Work Draining

#### P1-005: Termination and pod loss abandon in-flight requests, queued async work and in-process bulk uploads without drain, checkpoint or recovery

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Termination drops in-flight requests, queued `@Async` work, and accepted bulk uploads because shutdown is immediate and no executor drains or records progress.

**What does this solve:** Once the deployment opts in, in-flight requests drain after readiness is withdrawn, work queued by the last requests gets a bounded chance to finish, and interrupted bulk uploads become visible.

**Resiliency Impact:** Every rolling update, scale-in, eviction, or pod loss cuts multipart forwards, drops queued audit, workflow, and Optiva work, and stops accepted bulk uploads part-way, after callers already received 201 or 202.

**Recommended Fix:** Write `server.shutdown` as `${SERVER_SHUTDOWN:immediate}`, fail startup when graceful mode lacks a shutdown phase timeout, add an `AsyncExecutorDrain` that waits for the `@Async` pool within a deployment-valued bound, and record bulk-upload progress so interrupted runs are visible.

**File:** `src/main/resources/application.yml`:1-9

```yaml
server:
  port: 8080
  max-http-request-header-size: 32KB
  servlet:
    context-path: /item
  compression:
    enabled: true
    mime-types: application/json
    min-response-size: 4096
```

**File:** `src/main/java/com/albertsons/meitem/configuration/AsyncConfig.java`:16-40

```java
public class AsyncConfig implements AsyncConfigurer {
    @Value("${async.executor.corePoolSize}")
    private int corePoolSize;

    @Value("${async.executor.maxPoolSize}")
    private int maxPoolSize;

    @Value("${async.executor.queueCapacity}")
    private int queueCapacity;

    @Override
    public Executor getAsyncExecutor() {
        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();
        executor.setCorePoolSize(corePoolSize);
        executor.setMaxPoolSize(maxPoolSize);
        executor.setQueueCapacity(queueCapacity);
        executor.setThreadNamePrefix("Async Executor -");
        executor.initialize();
        return executor;
    }

    @Override
    public AsyncUncaughtExceptionHandler getAsyncUncaughtExceptionHandler() {
        return (throwable, method, params) ->
                log.error("Uncaught exception in @Async method '{}'", method.getName(), throwable);
```

**File:** `src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java`:11-23

```java
    @Bean("threadPoolExecutor")
    public TaskExecutor getThreadPoolExecutor() {
        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();
        executor.setCorePoolSize(10);
        executor.setMaxPoolSize(1000);
        executor.setAllowCoreThreadTimeOut(false);
        executor.setKeepAliveSeconds(120);
        executor.setThreadNamePrefix("Report-task-");
        executor.setAwaitTerminationSeconds(600);
        executor.setWaitForTasksToCompleteOnShutdown(true);
        executor.initialize();
        return executor;
    }
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java`:200-200

```java
    private static final ExecutorService manageItemListExecutor = Executors.newFixedThreadPool(8);
```

**File:** `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java`:46-69

```java
    @Async
    public void processItemsAsync(String bulkUploadId, String authMspToken, String authToken) {
        String threadName = Thread.currentThread().getName();
        long jobStartTime = System.currentTimeMillis();
        log.info("[{}] Starting async processing for bulkUploadId: {}", threadName, bulkUploadId);

        try {
            Set<String> validItemIds = getValidItemIdsFromCollections(bulkUploadId);

            if (validItemIds.isEmpty()) {
                log.warn("[{}] No valid items found (with empty itemerrors) for bulkUploadId: {}", threadName, bulkUploadId);
                return;
            }

            int total = validItemIds.size();
            log.info("[{}] Found {} valid items to process for bulkUploadId: {}", threadName, total, bulkUploadId);

            int submitted = 0;
            int errors = 0;
            int current = 0;
            int consecutiveErrors = 0;

            for (String itemId : validItemIds) {
                if (Thread.currentThread().isInterrupted()) {
```

**File:** `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java`:133-137

```java
            bulkUploadCountService.updateErrorItemCount(bulkUploadId);
            log.info("[{}] Final count reconciliation done for bulkUploadId: {}", threadName, bulkUploadId);

        } catch (Throwable t) {
            log.error("[{}] FATAL: async thread died unexpectedly for bulkUploadId: {} — processing halted",
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/ItemAuditLogServiceImpl.java`:31-33

```java
    // Making the method asynchronous to avoid blocking the main thread
    @Async
    public void doItemAuditLog(Object request, Object response, String authRole, Map<String, Object> headers, String action, String createdBy, String apiName, String apiStatus, int httpErrorCode, String traceId, String itemId, String channel) throws JsonProcessingException {
```

**File:** `src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java`:60-80

```java
        webClient.put()
                .uri(uriBuilder -> uriBuilder
                        .path("/distributionspreadsheet/spreadsheetinfo")
                        .build())
                .bodyValue(requestBody)
                .retrieve()
                .onStatus(
                        HttpStatusCode::isError,
                        clientResponse -> clientResponse.bodyToMono(String.class)
                                .flatMap(errorResponse -> {
                                    log.error("Error while updating distribution spreadsheetInfo for distributionId: {}, error: {}",
                                            distributionId, errorResponse);
                                    return Mono.error(new RuntimeException(errorResponse));
                                })
                )
                .bodyToMono(Void.class)
                .doOnSuccess(unused ->
                        log.info("Distribution spreadsheetInfo updated for distributionId: {}", distributionId))
                .doOnError(exception ->
                        log.error("Failed to update distribution spreadsheetInfo for distributionId: {}", distributionId, exception))
                .subscribe();
```

**Fix:**

*Target `src/main/resources/application.yml`:1-9.*

```yaml
server:
  # Blank keeps today's immediate stop. For a graceful request drain set SERVER_SHUTDOWN=graceful together with
  # SPRING_LIFECYCLE_TIMEOUTPERSHUTDOWNPHASE, sized to the pod termination grace period. The application refuses
  # to start when only one of the two is set.
  shutdown: ${SERVER_SHUTDOWN:immediate}
meitem:
  shutdown:
    # Longest wait for running and queued @Async work after the request drain; blank = no wait (today).
    # Needs the phase timeout above and must not exceed it. Write a unit (s or m): like the phase timeout,
    # a bare number counts as milliseconds.
    async-drain-timeout: ${MEITEM_SHUTDOWN_ASYNC_DRAIN_TIMEOUT:}
  executor:
    report:
      # Longest wait for report tasks when the report pool closes; blank keeps the current 600 seconds.
      # A bare number counts as seconds.
      await-termination: ${MEITEM_EXECUTOR_REPORT_AWAIT_TERMINATION:}
```

Add server.shutdown under the existing server mapping and the meitem.shutdown block under the existing meitem mapping; put await-termination into the meitem.executor.report block added for the executor settings (do not create second top-level keys). The server.shutdown default immediate is the documented default of the Boot 3.3 line, so writing it keeps today's behavior and also keeps it if a later Boot upgrade changes the default. The shutdown phase timeout is deliberately not written: unset, the framework default applies as today, and setting it is part of the opt-in that the startup check enforces together with graceful.

*Target `src/main/java/com/albertsons/meitem/configuration/GracefulShutdownSettings.java` (new file).*

```java
package com.albertsons.meitem.configuration;

import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.InitializingBean;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.core.env.Environment;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.util.ArrayList;
import java.util.List;

/**
 * Startup check of the shutdown settings. Graceful request draining is enabled only when both the server mode and the
 * per-phase timeout are provided, so no drain budget is ever guessed. With neither set the application keeps the
 * immediate stop it has today.
 */
@Slf4j
@Component
public class GracefulShutdownSettings implements InitializingBean {

    static final String SERVER_SHUTDOWN = "server.shutdown";
    static final String PHASE_TIMEOUT = "spring.lifecycle.timeout-per-shutdown-phase";
    static final String ASYNC_DRAIN_TIMEOUT = "meitem.shutdown.async-drain-timeout";

    private final Environment environment;

    public GracefulShutdownSettings(Environment environment) {
        this.environment = environment;
    }

    @Override
    public void afterPropertiesSet() {
        String serverShutdown = environment.getProperty(SERVER_SHUTDOWN, "immediate");
        List<String> problems = check(serverShutdown, environment.getProperty(PHASE_TIMEOUT),
                environment.getProperty(ASYNC_DRAIN_TIMEOUT));
        if (!problems.isEmpty()) {
            throw new IllegalStateException("Invalid shutdown settings: " + String.join("; ", problems));
        }
        log.info("Shutdown settings: server.shutdown={}, phase timeout={}, @Async drain={}", serverShutdown,
                environment.getProperty(PHASE_TIMEOUT, "framework default"),
                environment.getProperty(ASYNC_DRAIN_TIMEOUT, "none"));
    }

    static List<String> check(String serverShutdown, String phaseTimeout, String asyncDrainTimeout) {
        List<String> problems = new ArrayList<>();
        boolean graceful = serverShutdown != null && "graceful".equalsIgnoreCase(serverShutdown.trim());
        boolean phaseProvided = phaseTimeout != null && !phaseTimeout.isBlank();
        Duration phase = parse(PHASE_TIMEOUT, phaseTimeout, problems);
        Duration drain = parse(ASYNC_DRAIN_TIMEOUT, asyncDrainTimeout, problems);
        if (graceful && !phaseProvided) {
            problems.add(SERVER_SHUTDOWN + "=graceful needs " + PHASE_TIMEOUT + " sized to the pod termination grace period");
        }
        if (!graceful && phaseProvided) {
            problems.add(PHASE_TIMEOUT + " is set but " + SERVER_SHUTDOWN + " is not graceful; set both or neither");
        }
        if (drain != null && !phaseProvided) {
            problems.add(ASYNC_DRAIN_TIMEOUT + " needs " + PHASE_TIMEOUT);
        }
        if (drain != null && phase != null && drain.compareTo(phase) > 0) {
            problems.add(ASYNC_DRAIN_TIMEOUT + " must not exceed " + PHASE_TIMEOUT);
        }
        return problems;
    }

    private static Duration parse(String key, String value, List<String> problems) {
        if (value == null || value.isBlank()) {
            return null;
        }
        try {
            Duration duration = DurationStyle.detectAndParse(value.trim());
            if (duration.isZero() || duration.isNegative()) {
                problems.add(key + " must be positive");
                return null;
            }
            return duration;
        } catch (IllegalArgumentException e) {
            problems.add(key + " is not a duration: " + value);
            return null;
        }
    }
}
```

Fails startup when the graceful mode and the shutdown phase timeout are not set together, or when the @Async drain is set without the shutdown phase timeout or longer than it. With neither set nothing changes. Reading through the Environment uses the same relaxed names as Boot's binding, so an environment variable such as SPRING_LIFECYCLE_TIMEOUTPERSHUTDOWNPHASE is seen. The only new failure is a startup failure on a half-configured opt-in, which protects against an invented drain budget.

*Target `src/main/java/com/albertsons/meitem/configuration/AsyncExecutorDrain.java` (new file).*

```java
package com.albertsons.meitem.configuration;

import lombok.extern.slf4j.Slf4j;
import org.springframework.boot.web.context.WebServerGracefulShutdownLifecycle;
import org.springframework.context.SmartLifecycle;
import org.springframework.scheduling.concurrent.ThreadPoolTaskExecutor;

import java.time.Duration;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.function.Supplier;

/**
 * Shutdown step that waits until the @Async pool has no running or queued task, for at most the configured time.
 * It runs right after the web server finished its graceful request drain and before the server stops and the
 * application's beans (such as the MongoDB clients) are closed. It never shuts the pool down and never rejects
 * work, so a task submitted during the wait still runs. Without a timeout it returns at once (today's behavior).
 */
@Slf4j
public class AsyncExecutorDrain implements SmartLifecycle {

    static final int PHASE = WebServerGracefulShutdownLifecycle.SMART_LIFECYCLE_PHASE - 1;
    // How often the pool is checked while waiting; not a time budget.
    private static final long CHECK_INTERVAL_MILLIS = 50L;

    private final Supplier<ThreadPoolTaskExecutor> executor;
    private final Duration timeout;
    private volatile boolean running;

    public AsyncExecutorDrain(Supplier<ThreadPoolTaskExecutor> executor, Duration timeout) {
        this.executor = executor;
        this.timeout = timeout;
    }

    @Override
    public void start() {
        running = true;
    }

    @Override
    public void stop() {
        awaitIdle();
        running = false;
    }

    @Override
    public void stop(Runnable callback) {
        if (timeout == null) {
            running = false;
            callback.run();
            return;
        }
        Thread waiter = new Thread(() -> {
            try {
                awaitIdle();
            } finally {
                running = false;
                callback.run();
            }
        }, "async-executor-drain");
        waiter.setDaemon(true);
        waiter.start();
    }

    @Override
    public boolean isRunning() {
        return running;
    }

    @Override
    public int getPhase() {
        return PHASE;
    }

    boolean awaitIdle() {
        ThreadPoolTaskExecutor pool = executor.get();
        if (timeout == null || pool == null) {
            return true;
        }
        ThreadPoolExecutor threads = pool.getThreadPoolExecutor();
        long deadline = System.nanoTime() + timeout.toNanos();
        int idleChecks = 0;
        // Idle must be seen twice in a row: a task a worker has just taken from the queue is counted once it starts.
        while (true) {
            long unfinished = unfinished(threads);
            idleChecks = unfinished == 0 ? idleChecks + 1 : 0;
            if (idleChecks == 2) {
                log.info("All @Async tasks finished before shutdown");
                return true;
            }
            if (System.nanoTime() - deadline >= 0) {
                if (unfinished == 0) {
                    return true;
                }
                log.warn("Shutdown continues with {} unfinished @Async tasks after waiting {}", unfinished, timeout);
                return false;
            }
            try {
                Thread.sleep(CHECK_INTERVAL_MILLIS);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return false;
            }
        }
    }

    // Both counts are taken under the pool's lock; completed is read first so the difference never runs low.
    private static long unfinished(ThreadPoolExecutor threads) {
        long completed = threads.getCompletedTaskCount();
        return threads.getTaskCount() - completed;
    }
}
```

A lifecycle step in the shutdown phase just below the web server's graceful drain, so it starts after in-flight requests finished and before the server stops and the beans are destroyed (MongoDB clients are still open). It waits on its own thread until the @Async pool is idle or the timeout passes, and the lifecycle processor additionally bounds it by the shutdown phase timeout. It does not shut the pool down, so audit-log writes, workflow updates, the Optiva publish and create-item proxies queued by the last requests still run, and nothing is rejected. This design keeps the @Async pool out of the framework's executor lifecycle, which would pause or shut it down before the request drain. The pool counts as idle when submitted minus completed tasks is zero on two consecutive checks, which also covers a task that a worker has just taken from the queue.

*Target `src/main/java/com/albertsons/meitem/configuration/AsyncConfig.java`:16-40.*

```java
package com.albertsons.meitem.configuration;

import lombok.extern.slf4j.Slf4j;
import org.springframework.aop.interceptor.AsyncUncaughtExceptionHandler;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.scheduling.annotation.AsyncConfigurer;
import org.springframework.scheduling.annotation.EnableAsync;
import org.springframework.scheduling.concurrent.ThreadPoolTaskExecutor;

import java.time.Duration;
import java.util.concurrent.Executor;

@EnableAsync
@Configuration
@Slf4j
public class AsyncConfig implements AsyncConfigurer {
    @Value("${async.executor.corePoolSize}")
    private int corePoolSize;

    @Value("${async.executor.maxPoolSize}")
    private int maxPoolSize;

    @Value("${async.executor.queueCapacity}")
    private int queueCapacity;

    // Built once and kept, so the shutdown drain observes the same pool that runs the @Async methods.
    private volatile ThreadPoolTaskExecutor asyncExecutor;

    @Override
    public Executor getAsyncExecutor() {
        return obtainAsyncExecutor();
    }

    synchronized ThreadPoolTaskExecutor obtainAsyncExecutor() {
        if (asyncExecutor == null) {
            ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();
            executor.setCorePoolSize(corePoolSize);
            executor.setMaxPoolSize(maxPoolSize);
            executor.setQueueCapacity(queueCapacity);
            executor.setThreadNamePrefix("Async Executor -");
            executor.initialize();
            asyncExecutor = executor;
        }
        return asyncExecutor;
    }

    /** Waits during shutdown for running and queued @Async work; a blank setting waits for nothing (today). */
    @Bean
    public AsyncExecutorDrain asyncExecutorDrain(@Value("${meitem.shutdown.async-drain-timeout:}") String drainTimeout) {
        Duration timeout = drainTimeout == null || drainTimeout.isBlank() ? null : DurationStyle.detectAndParse(drainTimeout.trim());
        return new AsyncExecutorDrain(() -> asyncExecutor, timeout);
    }

    @Override
    public AsyncUncaughtExceptionHandler getAsyncUncaughtExceptionHandler() {
        return (throwable, method, params) ->
                log.error("Uncaught exception in @Async method '{}'", method.getName(), throwable);
    }
}
```

The @Async pool is built once and kept in a field so the drain sees the same pool; its settings, thread names and rejection behavior are unchanged, and it stays out of the framework executor lifecycle as today. A new bean registers the drain with the configured timeout; blank means the drain returns at once.

*Target `src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java`:11-23.*

```java
    @Bean("threadPoolExecutor")
    public TaskExecutor getThreadPoolExecutor(ExecutorPoolProperties executorPoolProperties,
                                              ObjectProvider<FailureSignals> failureSignals) {
        ExecutorPoolProperties.Report report = executorPoolProperties.getReport();
        ThreadPoolTaskExecutor executor = new ThreadPoolTaskExecutor();
        executor.setCorePoolSize(10);
        // Blank settings keep today's pool: a 1000-thread maximum that never applies because the queue is unbounded.
        executor.setMaxPoolSize(report.getMaxPoolSize() != null ? report.getMaxPoolSize() : 1000);
        if (report.getQueueCapacity() != null) {
            executor.setQueueCapacity(report.getQueueCapacity());
            executor.setRejectedExecutionHandler(new FanOutExecutors.RunOnCaller("report",
                    () -> failureSignals.getIfAvailable(() -> FailureSignals.NOOP)));
        }
        executor.setAllowCoreThreadTimeOut(false);
        executor.setKeepAliveSeconds(120);
        executor.setThreadNamePrefix("Report-task-");
        // Only this statement is new: the wait when the pool closes is a deployment value; blank keeps 600 seconds.
        Duration awaitTermination = report.getAwaitTermination();
        executor.setAwaitTerminationMillis(awaitTermination != null ? awaitTermination.toMillis() : TimeUnit.SECONDS.toMillis(600));
        executor.setWaitForTasksToCompleteOnShutdown(true);
        executor.initialize();
        return executor;
    }
```

Builds on the report pool settings of the same method; only the await-termination statement is new (add the Duration and TimeUnit imports). The wait when the pool closes becomes a deployment value that must fit the pod termination grace period; blank keeps the current 600 seconds, so nothing changes until a value is chosen. This wait runs when the bean is destroyed and is not bounded by the shutdown phase timeout.

*Target `src/main/java/com/albertsons/meitem/service/bulkitemupload/BulkUploadProgress.java` (new file).*

```java
package com.albertsons.meitem.service.bulkitemupload;

/**
 * Run-level progress of a bulk item upload.
 * Item-level progress is already durable: a created item's transient records are deleted, and a failed item is marked
 * submitted with its error, so a new run for the same upload id selects only the items that are still pending. This
 * contract records that a run started, how far it got and how it ended, so a run that stopped with its pod can be found.
 * Implementations must never throw into the upload loop.
 */
public interface BulkUploadProgress {

    BulkUploadProgress NONE = new BulkUploadProgress() {
    };

    enum RunOutcome { COMPLETED, ABORTED, FAILED }

    default void runStarted(String bulkUploadId, int pendingItems) {
    }

    default void itemsProcessed(String bulkUploadId, int processed, int submitted, int errors) {
    }

    default void runFinished(String bulkUploadId, RunOutcome outcome, int processed, int submitted, int errors) {
    }
}
```

Technology-neutral contract for run-level bulk upload progress with no-op defaults. The NONE instance keeps today's behavior until a store-backed implementation is approved.

*Target `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java`:46-69.*

```java
    private static final String RUN_OPERATION = "bulk-upload";
    private static final String ITEM_OPERATION = "bulk-upload.item";

    // Not constructor arguments: existing constructors and @InjectMocks setups keep the no-op defaults.
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    @Autowired(required = false)
    private BulkUploadProgress bulkUploadProgress = BulkUploadProgress.NONE;

    @Override
    @Async
    public void processItemsAsync(String bulkUploadId, String authMspToken, String authToken) {
        String threadName = Thread.currentThread().getName();
        long jobStartTime = System.currentTimeMillis();
        log.info("[{}] Starting async processing for bulkUploadId: {}", threadName, bulkUploadId);

        int submitted = 0;
        int errors = 0;
        int current = 0;

        try {
            Set<String> validItemIds = getValidItemIdsFromCollections(bulkUploadId);

            if (validItemIds.isEmpty()) {
                log.warn("[{}] No valid items found (with empty itemerrors) for bulkUploadId: {}", threadName, bulkUploadId);
                bulkUploadProgress.runStarted(bulkUploadId, 0);
                bulkUploadProgress.runFinished(bulkUploadId, BulkUploadProgress.RunOutcome.COMPLETED, 0, 0, 0);
                failureSignals.operationOutcome(RUN_OPERATION, "no-pending-items");
                return;
            }

            int total = validItemIds.size();
            log.info("[{}] Found {} valid items to process for bulkUploadId: {}", threadName, total, bulkUploadId);
            bulkUploadProgress.runStarted(bulkUploadId, total);
            failureSignals.operationOutcome(RUN_OPERATION, "started");

            int consecutiveErrors = 0;
            boolean aborted = false;

            for (String itemId : validItemIds) {
                if (Thread.currentThread().isInterrupted()) {
                    log.warn("[{}] Thread interrupted at item {}/{} — stopping. submitted={}, errors={}",
                            threadName, current, total, submitted, errors);
                    aborted = true;
                    break;
                }

                // Circuit breaker: consecutive failures mean something systemic is wrong.
                // Most likely cause: JWT token expired mid-run. No point retrying all remaining items.
                if (consecutiveErrors >= CONSECUTIVE_FAILURE_ABORT_THRESHOLD) {
                    log.error("[{}] ABORT — {} consecutive failures for bulkUploadId: {}. " +
                                    "Likely cause: JWT token expired or downstream service unavailable. " +
                                    "Stopped at item {}/{}. submitted={}, errors={}",
                            threadName, consecutiveErrors, bulkUploadId, current, total, submitted, errors);
                    aborted = true;
                    break;
                }

                current++;

                if (current == 1 || current % PROGRESS_LOG_INTERVAL == 0) {
                    long elapsed = System.currentTimeMillis() - jobStartTime;
                    log.info("[{}] Progress [{}/{}] — submitted={}, errors={}, elapsed={}s — bulkUploadId: {}",
                            threadName, current, total, submitted, errors, elapsed / 1000, bulkUploadId);
                    bulkUploadProgress.itemsProcessed(bulkUploadId, current - 1, submitted, errors);
                }

                long itemStartTime = System.currentTimeMillis();

                try {
                    ProcessingOutcome outcome = processItemDirect(itemId, bulkUploadId, authMspToken, authToken);
                    long itemElapsed = System.currentTimeMillis() - itemStartTime;
                    failureSignals.operationOutcome(ITEM_OPERATION, outcome.name().toLowerCase(Locale.ROOT));

                    switch (outcome) {
                        case SUCCESS -> {
                            submitted++;
                            consecutiveErrors = 0;
                            log.debug("[{}] Item {} succeeded [{}/{}] in {}ms", threadName, itemId, current, total, itemElapsed);
                        }
                        case TOKEN_EXPIRED -> {
                            errors++;
                            consecutiveErrors = Integer.MAX_VALUE; // trigger abort on next iteration
                            log.error("[{}] JWT token expired processing item {} [{}/{}] — aborting remaining {} items for bulkUploadId: {}",
                                    threadName, itemId, current, total, total - current, bulkUploadId);
                        }
                        case FAILURE -> {
                            errors++;
                            consecutiveErrors++;
                            log.warn("[{}] Item {} failed [{}/{}] in {}ms (consecutiveErrors={}) for bulkUploadId: {}",
                                    threadName, itemId, current, total, itemElapsed, consecutiveErrors, bulkUploadId);
                        }
                    }
                } catch (Exception e) {
                    errors++;
                    consecutiveErrors++;
                    failureSignals.operationOutcome(ITEM_OPERATION, "exception");
                    log.error("[{}] Unexpected exception for item {} [{}/{}] — bulkUploadId: {}",
                            threadName, itemId, current, total, bulkUploadId, e);
                }
            }

            long totalElapsed = System.currentTimeMillis() - jobStartTime;
            log.info("[{}] Bulk processing COMPLETE for bulkUploadId: {}. total={}, processed={}, submitted={}, errors={}, totalTime={}s",
                    threadName, bulkUploadId, total, current, submitted, errors, totalElapsed / 1000);

            // Final reconciliation: recalculate error count against what's actually in the DB.
            // Per-item updates happen inside BulkItemProcessingServiceImpl on each success,
            // but a final sync ensures the count is accurate if any items were skipped or aborted.
            bulkUploadCountService.updateErrorItemCount(bulkUploadId);
            log.info("[{}] Final count reconciliation done for bulkUploadId: {}", threadName, bulkUploadId);
            bulkUploadProgress.runFinished(bulkUploadId,
                    aborted ? BulkUploadProgress.RunOutcome.ABORTED : BulkUploadProgress.RunOutcome.COMPLETED,
                    current, submitted, errors);
            failureSignals.jobRun(RUN_OPERATION, !aborted);

        } catch (Throwable t) {
            log.error("[{}] FATAL: async thread died unexpectedly for bulkUploadId: {} — processing halted",
                    threadName, bulkUploadId, t);
            bulkUploadProgress.runFinished(bulkUploadId, BulkUploadProgress.RunOutcome.FAILED, current, submitted, errors);
            failureSignals.jobRun(RUN_OPERATION, false);
        }
    }
```

Every existing statement stays; the counters move above the try so the failure path can report how far the run got. New are the run start, a heartbeat at the existing progress-log interval, the run end with its outcome (completed, aborted or failed) after the count reconciliation, and failure signals for each item outcome and for the run. Both collaborators default to no-op objects and are field-injected, so the constructor and the existing @InjectMocks test are unchanged. Add the imports for Autowired, FailureSignals and BulkUploadProgress (java.util.* already covers Locale).

*Target `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/MongoBulkUploadProgress.java` (new file).*

```java
package com.albertsons.meitem.service.bulkitemupload.impl;

import com.albertsons.meitem.constants.GlobalConstants;
import com.albertsons.meitem.service.bulkitemupload.BulkUploadProgress;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.bson.types.ObjectId;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;
import org.springframework.data.mongodb.core.query.Update;
import org.springframework.stereotype.Service;

import java.util.Date;

/**
 * Keeps run-level progress on the upload's existing bulkuploadProcess document, so a run that stopped with its pod
 * shows up as RUNNING with an old heartbeat. Writes never create a document and never fail the upload.
 */
@Slf4j
@Service
@RequiredArgsConstructor
public class MongoBulkUploadProgress implements BulkUploadProgress {

    static final String RUN = "processingRun.";

    private final MongoTemplate mongoTemplate;

    @Override
    public void runStarted(String bulkUploadId, int pendingItems) {
        Date now = new Date();
        write(bulkUploadId, new Update()
                .set(RUN + "status", "RUNNING")
                .set(RUN + "startedAt", now)
                .set(RUN + "heartbeatAt", now)
                .set(RUN + "pendingAtStart", pendingItems)
                .set(RUN + "processed", 0)
                .set(RUN + "submitted", 0)
                .set(RUN + "errors", 0)
                .unset(RUN + "finishedAt"));
    }

    @Override
    public void itemsProcessed(String bulkUploadId, int processed, int submitted, int errors) {
        write(bulkUploadId, new Update()
                .set(RUN + "heartbeatAt", new Date())
                .set(RUN + "processed", processed)
                .set(RUN + "submitted", submitted)
                .set(RUN + "errors", errors));
    }

    @Override
    public void runFinished(String bulkUploadId, RunOutcome outcome, int processed, int submitted, int errors) {
        Date now = new Date();
        write(bulkUploadId, new Update()
                .set(RUN + "status", outcome.name())
                .set(RUN + "heartbeatAt", now)
                .set(RUN + "finishedAt", now)
                .set(RUN + "processed", processed)
                .set(RUN + "submitted", submitted)
                .set(RUN + "errors", errors));
    }

    private void write(String bulkUploadId, Update update) {
        try {
            mongoTemplate.updateFirst(new Query(Criteria.where("_id").is(new ObjectId(bulkUploadId))), update,
                    GlobalConstants.BULK_UPLOAD_PROCESS_COLLECTION);
        } catch (RuntimeException e) {
            log.warn("Could not record bulk upload progress for bulkUploadId: {}", bulkUploadId, e);
        }
    }
}
```

Stores run progress in a processingRun sub-document of the upload's existing bulkuploadProcess document, updated by id without upsert, so no document is ever created and a missing document is a no-op. A failed write is logged and never stops the upload. A run that is still RUNNING with an old heartbeat is an interrupted run; its remaining items are the ones still pending in the transient collections.

*No code proposed; requires how a resumed bulk upload authenticates its create-item calls, which pod and region claims a stale run, and the heartbeat age that marks a run interrupted.*

**Notes:** The request drain plus the asynchronous drain must fit inside the pod termination grace period and preStop delay, or the kill signal cuts both. Bulk uploads usually outlast any drain budget, so the drain shortens the loss window rather than closing it. Undo by unsetting `SERVER_SHUTDOWN`, the shutdown phase timeout, and `MEITEM_SHUTDOWN_ASYNC_DRAIN_TIMEOUT`.

**MSFT Reference:** [AKS scheduler and pod lifecycle best practices](https://learn.microsoft.com/azure/aks/operator-best-practices-scheduler)

### Data Integrity / Idempotency

#### P1-006: Retried and repeatable mutating operations carry no stable operation identity

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** The bulk upload retries create-item calls up to three times without an operation identity, and no mutating outbound call carries an idempotency key.

**What does this solve:** Repeated create attempts for the same item become recognizable across attempts, pods, and regions, giving two tested ways to stop duplicate item creation after ambiguous failures.

**Resiliency Impact:** When a create attempt times out after taking effect, the retry creates the item again and repeats its workflow, legacy, and Optiva effects; clients repeating attribute or distribution requests create second records.

**Recommended Fix:** Derive a stable `BulkItemOperationId` from the upload and item ids and log it on every attempt; once agreed, either send it as a header with deduplication in the create path, or stop retrying ambiguous create failures while keeping duplicate-code and refused-connection retries.

**File:** `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java`:147-186

```java
    private ProcessingOutcome processItemDirect(String itemId, String bulkUploadId, String authMspToken, String authToken) {
        KafkaBulkItemMessage message = KafkaBulkItemMessage.builder()
                .itemId(itemId)
                .authorizationMspToken(authMspToken)
                .authToken(authToken)
                .bulkUploadId(bulkUploadId)
                .build();

        long backoffMs = INITIAL_BACKOFF_MS;

        for (int attempt = 1; attempt <= MAX_RETRY_ATTEMPTS; attempt++) {
            try {
                BulkItemProcessingService.ItemProcessingResult result =
                        bulkItemProcessingService.processItem(message);

                if (result.success()) {
                    if (attempt > 1) {
                        log.info("Item {} succeeded on retry attempt {}/{}", itemId, attempt, MAX_RETRY_ATTEMPTS);
                    }
                    return ProcessingOutcome.SUCCESS;
                }

                // 401 means the JWT token has expired — signal caller to abort the entire run
                if (isTokenExpired(result.message())) {
                    log.error("JWT token expired processing item {} (attempt {}/{}): {}",
                            itemId, attempt, MAX_RETRY_ATTEMPTS, result.message());
                    return ProcessingOutcome.TOKEN_EXPIRED;
                }

                if (!isRetryable(result.message())) {
                    log.error("Non-retryable failure for item {} (attempt {}/{}): {}",
                            itemId, attempt, MAX_RETRY_ATTEMPTS, result.message());
                    return ProcessingOutcome.FAILURE;
                }

                if (attempt < MAX_RETRY_ATTEMPTS) {
                    log.warn("Retryable failure for item {} (attempt {}/{}): {}. Retrying in {}ms",
                            itemId, attempt, MAX_RETRY_ATTEMPTS, result.message(), backoffMs);
                    Thread.sleep(backoffMs);
                    backoffMs *= 2;
```

**File:** `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java`:265-300

```java
    private ItemProcessingResult callCreateItemEndpoint(String endpoint,
                                                        CreateItemRequest createItemRequest,
                                                        HttpHeaders headers,
                                                        String itemId,
                                                        String bulkUploadId) {
        String url = serviceBaseUrl + endpoint;
        HttpEntity<CreateItemRequest> entity = new HttpEntity<>(createItemRequest, headers);

        log.debug("Calling {} endpoint at {} for item {}", endpoint, url, itemId);
        ResponseEntity<Object> response;

        try {
            response = restTemplate.exchange(
                    url,
                    HttpMethod.POST,
                    entity,
                    Object.class
            );

            log.info("Called {} endpoint for item {}. HTTP Status: {}, Response: {}",
                    endpoint, itemId, response.getStatusCode(), response.getBody());

            // Check the application-level status in the response body
            // The endpoint returns 201 even on failures, so we need to check the response status field
            String status = getStatusFromResponse(response.getBody());

            if ("FAILED".equalsIgnoreCase(status)) {
                log.error("Item creation FAILED for item {}. Response status={}, Full response: {}",
                        itemId, status, response.getBody());
                throw new BulkItemUploadException("Item creation failed with status: " + status + ". Response: " + response.getBody());
            }

            log.info("Item creation SUCCEEDED for item {}. Response status=SUCCESS", itemId);

            // Update CIC created count and error count ONLY on successful API call
            updateCountsOnSuccess(bulkUploadId, itemId);
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java`:112-112

```java
                attributeData.setAttributeId(UUID.randomUUID().toString());
```

**File:** `src/main/java/com/albertsons/meitem/service/distribution/impl/DirectStoreDistributionServiceImplV1.java`:453-453

```java
        distribution.setId(String.valueOf(new ObjectId()));
```

**File:** `src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java`:350-350

```java
    @Retryable(value = {MongoCommandException.class, UncategorizedMongoDbException.class}, maxAttemptsExpression = "${saveDraft.retry.maxAttempts}",
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/service/bulkitemupload/BulkItemOperationId.java` (new file).*

```java
package com.albertsons.meitem.service.bulkitemupload;

/**
 * Stable identity of one item inside one bulk upload. It is the same for every attempt and for every later run of
 * the same upload, so a receiver that keeps it can recognise a repeated create.
 */
public final class BulkItemOperationId {

    private static final String PREFIX = "bulk-item:";

    private BulkItemOperationId() {
    }

    /** Returns null when either part is missing, so no partial identity is ever sent. */
    public static String forItem(String bulkUploadId, String itemId) {
        if (bulkUploadId == null || bulkUploadId.isBlank() || itemId == null || itemId.isBlank()) {
            return null;
        }
        return PREFIX + bulkUploadId + ":" + itemId;
    }
}
```

Derives the operation identity from the upload id and the item id, so it is identical for every attempt and for a later resubmission of the same upload in either region; no new state is stored. It returns null when a part is missing, so nothing partial is ever sent or logged.

*Target `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java`:147-186.*

```java
    private ProcessingOutcome processItemDirect(String itemId, String bulkUploadId, String authMspToken, String authToken) {
        KafkaBulkItemMessage message = KafkaBulkItemMessage.builder()
                .itemId(itemId)
                .authorizationMspToken(authMspToken)
                .authToken(authToken)
                .bulkUploadId(bulkUploadId)
                .build();
        // Same value for every attempt and every later run of this upload, so the log lines of all attempts match.
        String operationId = BulkItemOperationId.forItem(bulkUploadId, itemId);

        long backoffMs = INITIAL_BACKOFF_MS;

        for (int attempt = 1; attempt <= MAX_RETRY_ATTEMPTS; attempt++) {
            try {
                BulkItemProcessingService.ItemProcessingResult result =
                        bulkItemProcessingService.processItem(message);

                if (result.success()) {
                    if (attempt > 1) {
                        log.info("Item {} (operation {}) succeeded on retry attempt {}/{}", itemId, operationId, attempt, MAX_RETRY_ATTEMPTS);
                    }
                    return ProcessingOutcome.SUCCESS;
                }

                // 401 means the JWT token has expired — signal caller to abort the entire run
                if (isTokenExpired(result.message())) {
                    log.error("JWT token expired processing item {} (operation {}, attempt {}/{}): {}",
                            itemId, operationId, attempt, MAX_RETRY_ATTEMPTS, result.message());
                    return ProcessingOutcome.TOKEN_EXPIRED;
                }

                if (!isRetryable(result.message())) {
                    log.error("Non-retryable failure for item {} (operation {}, attempt {}/{}): {}",
                            itemId, operationId, attempt, MAX_RETRY_ATTEMPTS, result.message());
                    return ProcessingOutcome.FAILURE;
                }

                if (attempt < MAX_RETRY_ATTEMPTS) {
                    log.warn("Retryable failure for item {} (operation {}, attempt {}/{}): {}. Retrying in {}ms",
                            itemId, operationId, attempt, MAX_RETRY_ATTEMPTS, result.message(), backoffMs);
                    Thread.sleep(backoffMs);
                    backoffMs *= 2;
                } else {
                    log.error("Item {} (operation {}) failed after {} attempts: {}", itemId, operationId, MAX_RETRY_ATTEMPTS, result.message());
                    return ProcessingOutcome.FAILURE;
                }

            } catch (InterruptedException ie) {
                Thread.currentThread().interrupt();
                log.warn("Thread interrupted during retry sleep for item {} (operation {}, attempt {}/{}). Aborting item.",
                        itemId, operationId, attempt, MAX_RETRY_ATTEMPTS);
                return ProcessingOutcome.FAILURE;
            } catch (Exception e) {
                if (attempt < MAX_RETRY_ATTEMPTS) {
                    log.warn("Unexpected error for item {} (operation {}, attempt {}/{}), retrying in {}ms",
                            itemId, operationId, attempt, MAX_RETRY_ATTEMPTS, backoffMs, e);
                    try {
                        Thread.sleep(backoffMs);
                    } catch (InterruptedException ie) {
                        Thread.currentThread().interrupt();
                        log.warn("Thread interrupted during backoff sleep for item {} (operation {}). Aborting item.", itemId, operationId);
                        return ProcessingOutcome.FAILURE;
                    }
                    backoffMs *= 2;
                } else {
                    log.error("Item {} (operation {}) failed after {} attempts due to exception", itemId, operationId, MAX_RETRY_ATTEMPTS, e);
                    return ProcessingOutcome.FAILURE;
                }
            }
        }
        return ProcessingOutcome.FAILURE;
    }
```

Computes the operation identity once per item and adds it to every retry log line, so all attempts of one item, including those of a resubmitted run, can be correlated. Attempts, backoff, classification and outcomes are unchanged; every existing statement stays. Add the BulkItemOperationId import.

*Target `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java`:265-300.*

```java
    // The create endpoints must keep this value to recognise a repeated create of the same item.
    static final String OPERATION_ID_HEADER = "Idempotency-Key";

    private ItemProcessingResult callCreateItemEndpoint(String endpoint,
                                                        CreateItemRequest createItemRequest,
                                                        HttpHeaders headers,
                                                        String itemId,
                                                        String bulkUploadId) {
        String url = serviceBaseUrl + endpoint;
        // Only the create call carries the identity; the shared headers (also used for the workflow call) stay as they are.
        HttpHeaders createHeaders = new HttpHeaders();
        createHeaders.addAll(headers);
        Optional.ofNullable(BulkItemOperationId.forItem(bulkUploadId, itemId))
                .ifPresent(operationId -> createHeaders.set(OPERATION_ID_HEADER, operationId));
        HttpEntity<CreateItemRequest> entity = new HttpEntity<>(createItemRequest, createHeaders);

        log.debug("Calling {} endpoint at {} for item {}", endpoint, url, itemId);
        ResponseEntity<Object> response;

        try {
            response = restTemplate.exchange(
                    url,
                    HttpMethod.POST,
                    entity,
                    Object.class
            );

            log.info("Called {} endpoint for item {}. HTTP Status: {}, Response: {}",
                    endpoint, itemId, response.getStatusCode(), response.getBody());

            // Check the application-level status in the response body
            // The endpoint returns 201 even on failures, so we need to check the response status field
            String status = getStatusFromResponse(response.getBody());

            if ("FAILED".equalsIgnoreCase(status)) {
                log.error("Item creation FAILED for item {}. Response status={}, Full response: {}",
                        itemId, status, response.getBody());
                throw new BulkItemUploadException("Item creation failed with status: " + status + ". Response: " + response.getBody());
            }

            log.info("Item creation SUCCEEDED for item {}. Response status=SUCCESS", itemId);

            // Update CIC created count and error count ONLY on successful API call
            updateCountsOnSuccess(bulkUploadId, itemId);

            return ItemProcessingResult.success(
                    itemId,
                    "Item processed successfully via " + endpoint,
                    response.getBody()
            );

        } catch (org.springframework.web.client.HttpStatusCodeException e) {
            // This catches 4xx and 5xx HTTP errors with response body
            log.error("HTTP error while calling {} endpoint for item {}. Status: {}, Response Body: {}, Error: {}",
                    endpoint, itemId, e.getStatusCode(), e.getResponseBodyAsString(), e.getMessage());
            throw new BulkItemUploadException("HTTP error calling endpoint: " + e.getStatusCode() + " - " + e.getResponseBodyAsString(), e);

        } catch (RestClientException e) {
            // This catches other REST client errors (connection issues, timeouts, etc.)
            log.error("RestClient error while calling {} endpoint for item {}. Error: {}",
                    endpoint, itemId, e.getMessage(), e);
            throw new BulkItemUploadException("RestClient error calling endpoint: " + e.getMessage(), e);
        }
    }
```

Sends the stable identity on the create-item call only (the workflow call keeps its headers), so the create endpoints can recognise a repeated create. Only the header constant and the three lines that build the create headers are new. Sending it is useful only together with a receiver that keeps it, so it ships with the deduplication in the create path. Add the BulkItemOperationId import.

*Target `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java`:147-186.*

```java
    /**
     * -803 duplicate CIC: unchanged, still retried.
     * A create call that reached the endpoint (read timeout, reset connection, 5xx) may already have created the item,
     * so it is no longer retried without an identity the endpoint deduplicates; the item keeps its recorded error for
     * reconciliation. A refused connection never reached the endpoint and is still retried.
     */
    private boolean isRetryable(String errorMessage) {
        if (errorMessage == null) return false;
        String msg = errorMessage.toLowerCase();
        if (msg.contains("-803") || msg.contains("duplicate") || msg.contains("sqlcode=-803")) {
            return true;
        }
        if (isAmbiguousCreateOutcome(msg)) {
            return false;
        }
        return msg.contains("timeout")
                || msg.contains("connection")
                || msg.contains("restclient")
                || msg.contains("http error") && (msg.contains("500") || msg.contains("503") || msg.contains("502"));
    }

    private boolean isAmbiguousCreateOutcome(String msg) {
        if (msg.contains("connection refused")) {
            return false;
        }
        return msg.contains("restclient error calling endpoint")
                || msg.contains("http error calling endpoint") && (msg.contains("500") || msg.contains("502") || msg.contains("503"));
    }
```

Stops retrying a create whose request reached the endpoint (read timeout, reset connection, 5xx) and may already have created the item; the item keeps the error that processItem records, for reconciliation. The duplicate-code retry and the retry of a refused connection are unchanged. This is the alternative to the endpoint deduplication: once the endpoint deduplicates by the operation identity, these retries become safe again. It changes which failures are retried, so it needs the owners' agreement.

*No code proposed; requires the receipt store and retention for create-item operation identities, their placement on the Global Cluster, and the response contract for a repeated create.*

*No code proposed; requires whether and how clients supply an idempotency key or attribute id when creating attributes, and how it interacts with the attribute-name duplicate check.*

*No code proposed; requires the request field or header that carries the operation identity for duplicate-card creation and the rule that detects a repeated request.*

**Notes:** Stopping retries of ambiguous failures leaves those items in error for manual resubmission. The retry classification relies on the failure message text built by the processing service, so changing those messages changes which failures retry. Undo by reverting the log lines and the helper; the retry rule reverts without data changes.

**MSFT Reference:** [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry)

### Kafka / Event Delivery

#### P1-007: Optiva Kafka publication is fire-and-forget after item creation; send failures are logged at INFO and never retried or surfaced

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** The Optiva publish after item creation is fire-and-forget; send failures are logged at INFO and are never retried or surfaced.

**What does this solve:** Send failures become detectable through an ERROR log and a failure counter, the producer durability settings become explicit, and, once agreed, unacknowledged events can be found and resent.

**Resiliency Impact:** When a regional Kafka cluster is unavailable or slow, or the pod stops before the asynchronous publish runs, the item exists in MongoDB but its Optiva event is lost with only an INFO line.

**Recommended Fix:** Set `acks=all` and `enable.idempotence=true` explicitly, return the send future from `sendMessage`, record a failure signal and an ERROR log with item and ingredient ids for each unacknowledged send, and, once agreed, add a durable failure record and a resend service.

**File:** `src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java`:22-32

```java
    public void sendMessage(String message) {

        CompletableFuture<SendResult<String, String>> completableFuture = kafkaTemplate.send(topic, message);
        completableFuture.whenComplete(
            (result, ex) -> {
                if (ex != null) {
                    log.info("Unable to send message=[" + message + "] due to : " + ex.getMessage());
                } else if (result != null) {
                    log.info("Sent message=[" + message + "] with offset=[" + result.getRecordMetadata().offset() + "]");
                }
            });
```

**File:** `src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java`:30-37

```java
    @Async
    public void publishKafkaMessageForOptivaIntegration(CreateItemV3Request createItemV3Request, CreateItemV4Response createItemV4Response) {
        log.debug("Inside publishKafkaMessageForOptivaIntegration");
        Optional.ofNullable(createItemV3Request)
                .map(CreateItemV3Request::getData)
                .filter(data -> isValidData(data, createItemV4Response))
                .filter(this::isIngredientMaterial)
                .ifPresent(data -> processAndSendMessage(data.getOverview().getItemId(), data.getIngredients().getIngredientInfo()));
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/CreateItemProxy.java`:169-183

```java
    public Object saveItemNew(AuthRole authRole , CreateItemRequest createItemRequest, boolean isDSD){
        if (ObjectUtils.isNotEmpty(createItemRequest) && !createItemRequest.getItemId().isEmpty() ) {
            CreateItemV3Request createItemV3Request =  createItemV3Service.createItemRequest(authRole, createItemRequest.getItemId() , createItemRequest.getDistributionIds());

            log.info("saveItemNew->> createItemV3Request {} " , createItemV3Request);
            Object result = isDSD ? saveItemWithHierarchyGroups(authRole,createItemV3Request) : createWarehouseItemProxy.saveWarehouseItemWithHierarchyGroups(authRole,createItemV3Request);
            CreateItemV4Response createItemV4Response = (CreateItemV4Response) result;
            log.info("Started publishing message to Optiva {}", optivaIntegrationService);
            if (featureManager.isActive(ItemFeatures.MSP_OPTIVA_INTEGRATION)) {
                optivaIntegrationService.publishKafkaMessageForOptivaIntegration(createItemV3Request, createItemV4Response);
            }
            if (featureManager.isActive(ItemFeatures.ENABLE_AUDIT_INFO_AND_SIMS_UPDATE)) {
                log.info("saveItemNew Legacy Client Service getting invoked for itemId: {}", createItemRequest.getItemId());
                auditInfoUtils.updateMaintainAuditInfo(createItemRequest.getItemId(), authToken);
                legacyClientService.updateCreateUserIdInSIMSBasedOnCics(cicsUtil.getCorporateItemCodesByItemId(createItemRequest.getItemId()), username);
```

**File:** `src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java`:59-77

```java
    public ProducerFactory<String, String> producerFactory() {
        Map<String, Object> config = new HashMap<>();
        config.put(ProducerConfig.BOOTSTRAP_SERVERS_CONFIG, bootstrapServer);
        config.put(ProducerConfig.KEY_SERIALIZER_CLASS_CONFIG, StringSerializer.class);
        config.put(ProducerConfig.VALUE_SERIALIZER_CLASS_CONFIG, StringSerializer.class);

        config.put(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG, saslVal);
        config.put(SaslConfigs.SASL_MECHANISM, saslMech);
        config.put(SaslConfigs.SASL_JAAS_CONFIG,
            securityLoginModule.concat(" required username=").concat(username).concat(" password=").concat(specialCharacterCheck(password))
                .concat(";"));
        config.put(SslConfigs.SSL_ENDPOINT_IDENTIFICATION_ALGORITHM_CONFIG, "");

/*        // ===== SSL truststore (NEW) =====
        config.put(SslConfigs.SSL_TRUSTSTORE_LOCATION_CONFIG, truststoreLocation);
        config.put(SslConfigs.SSL_TRUSTSTORE_PASSWORD_CONFIG, truststorePassword);
        config.put(SslConfigs.SSL_TRUSTSTORE_TYPE_CONFIG, truststoreType);*/

        return new DefaultKafkaProducerFactory<>(config);
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java`:59-77.*

```java
// KafkaPublishConfig.producerFactory(): add the two explicit settings after the serializer settings; keep every other line.
    @Bean
    public ProducerFactory<String, String> producerFactory() {
        Map<String, Object> config = new HashMap<>();
        config.put(ProducerConfig.BOOTSTRAP_SERVERS_CONFIG, bootstrapServer);
        config.put(ProducerConfig.KEY_SERIALIZER_CLASS_CONFIG, StringSerializer.class);
        config.put(ProducerConfig.VALUE_SERIALIZER_CLASS_CONFIG, StringSerializer.class);
        // Same values as the kafka-clients 3.9.1 defaults; explicit so a later conflicting setting fails at startup
        // instead of silently turning idempotence off.
        config.put(ProducerConfig.ACKS_CONFIG, "all");
        config.put(ProducerConfig.ENABLE_IDEMPOTENCE_CONFIG, true);

        config.put(CommonClientConfigs.SECURITY_PROTOCOL_CONFIG, saslVal);
        config.put(SaslConfigs.SASL_MECHANISM, saslMech);
        config.put(SaslConfigs.SASL_JAAS_CONFIG,
            securityLoginModule.concat(" required username=").concat(username).concat(" password=").concat(specialCharacterCheck(password))
                .concat(";"));
        config.put(SslConfigs.SSL_ENDPOINT_IDENTIFICATION_ALGORITHM_CONFIG, "");

/*        // ===== SSL truststore (NEW) =====
        config.put(SslConfigs.SSL_TRUSTSTORE_LOCATION_CONFIG, truststoreLocation);
        config.put(SslConfigs.SSL_TRUSTSTORE_PASSWORD_CONFIG, truststorePassword);
        config.put(SslConfigs.SSL_TRUSTSTORE_TYPE_CONFIG, truststoreType);*/

        return new DefaultKafkaProducerFactory<>(config);
    }
```

Sets acks=all and enable.idempotence=true explicitly on the only production producer factory. Both values equal the kafka-clients 3.9.1 defaults that apply today (checked with ProducerConfig.configDef().defaultValues() and by building a ProducerConfig from the jar), so the effective producer behavior does not change. The difference is protection: with the implicit default, a later acks or in-flight setting that conflicts with idempotence silently disables it; with the explicit value the producer refuses to start. The producer already retries a failed send internally until the 120 second delivery timeout, and idempotence keeps those internal retries from writing duplicates, so no application-level retry is added here.

*Target `src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java`:22-32.*

```java
package com.albertsons.meitem.service.kafka;

import com.albertsons.meitem.observability.FailureSignals;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.kafka.support.SendResult;
import org.springframework.stereotype.Component;

import java.util.concurrent.CompletableFuture;

@Component("item")
@Slf4j
public class KafkaPublishService {

    @Value("${meitem.kafka.producer.optiva.topic}")
    private String topic;

    @Autowired
    private KafkaTemplate<String, String> kafkaTemplate;

    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    public CompletableFuture<SendResult<String, String>> sendMessage(String message) {

        CompletableFuture<SendResult<String, String>> completableFuture = kafkaTemplate.send(topic, message);
        return observe(message, completableFuture);
    }

    // The two log statements are unchanged from the previous sendMessage body.
    private CompletableFuture<SendResult<String, String>> observe(String message, CompletableFuture<SendResult<String, String>> completableFuture) {
        completableFuture.whenComplete(
            (result, ex) -> {
                if (ex != null) {
                    log.info("Unable to send message=[" + message + "] due to : " + ex.getMessage());
                    failureSignals.dependencyFailure("kafka", "optiva-publish", ex);
                } else if (result != null) {
                    log.info("Sent message=[" + message + "] with offset=[" + result.getRecordMetadata().offset() + "]");
                }
            });
        return completableFuture;
    }
}
```

sendMessage now returns the send future instead of void, so callers can act on the broker acknowledgement, and every failed send records a dependency failure signal (bounded tags: dependency kafka, operation optiva-publish, exception class) next to the existing log line. The two existing log statements move unchanged into a private observe helper that every send path shares. The topic, the record and the payload are unchanged, and when no signal implementation is present the NOOP default keeps today's behavior.

*Target `src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java`:57-69.*

```java
    private void processAndSendMessage(String itemId, List<IngredientInfo> ingredientInfoStream) {
        ingredientInfoStream.forEach(ingredientInfo -> {
            Integer ingredientId = ingredientInfo.getIngredientId();
            ObjectNode kafkaMessageNode = new ObjectMapper().createObjectNode()
                    .put("itemId", itemId)
                    .put("ingredientId", ingredientId);
            try {
                log.info("Publishing Kafka message for new Ingredient item Optiva Integration: {}", kafkaMessageNode);
                String payload = kafkaMessageNode.toString();
                kafkaPublisherService.sendMessage(payload)
                        .whenComplete((result, ex) -> {
                            if (ex != null) {
                                log.error("Optiva event for itemId={}, ingredientId={} was not acknowledged by Kafka: {}",
                                        itemId, ingredientId, ex.toString());
                            }
                        });
            } catch (Exception e) {
                log.error("Error while publishing Kafka message for itemId={}, ingredientId={}: {}", itemId, ingredientId, e.getMessage(), e);
            }
        });
    }
```

Observes the outcome of each Optiva send on the existing asynchronous publish path and logs an unacknowledged send at ERROR with the item id and ingredient id (no payload). The callback only logs, so the producer network thread is never blocked, the remaining ingredients are still published, and the item creation response stays independent of the publish exactly as today. The existing info and error log statements are kept.

*Target `src/main/java/com/albertsons/meitem/service/kafka/OptivaPublishFailureRecorder.java` (new file).*

```java
package com.albertsons.meitem.service.kafka;

import java.time.Instant;
import java.util.List;

public interface OptivaPublishFailureRecorder {

    OptivaPublishFailureRecorder NONE = new OptivaPublishFailureRecorder() {
        @Override
        public void recordUnacknowledged(OptivaPublishFailure failure) {
        }

        @Override
        public List<OptivaPublishFailure> findUnresolved(int limit) {
            return List.of();
        }

        @Override
        public void markResent(String failureId) {
        }
    };

    void recordUnacknowledged(OptivaPublishFailure failure);

    List<OptivaPublishFailure> findUnresolved(int limit);

    void markResent(String failureId);

    // failureId is assigned by the store; eventId stays null until published records carry an event id.
    record OptivaPublishFailure(String failureId, String itemId, Integer ingredientId, String payload, String eventId,
                                Instant failedAt, String errorType) {
    }
}
```

Technology-neutral contract for a durable record of Optiva events that the broker did not acknowledge, plus the read and mark operations a resend needs. The nested record keeps the item id, ingredient id, the unchanged payload, the event id once records carry one, the failure time and the exception class name. The NONE implementation keeps today's behavior when no store is wired.

*Target `src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java`:57-69.*

```java
// OptivaIntegrationServiceImpl: new imports
import com.albertsons.meitem.service.kafka.OptivaPublishFailureRecorder;
import org.springframework.beans.factory.annotation.Autowired;
import java.time.Instant;
import java.util.concurrent.CancellationException;
import java.util.concurrent.CompletionException;

// New field (field injection keeps the generated constructor and the existing tests unchanged)
    @Autowired(required = false)
    private OptivaPublishFailureRecorder failureRecorder = OptivaPublishFailureRecorder.NONE;

// processAndSendMessage: the try block waits for the broker outcome on the async thread and records an unacknowledged event
            try {
                log.info("Publishing Kafka message for new Ingredient item Optiva Integration: {}", kafkaMessageNode);
                String payload = kafkaMessageNode.toString();
                try {
                    kafkaPublisherService.sendMessage(payload).join();
                } catch (CompletionException | CancellationException notAcknowledged) {
                    Throwable cause = notAcknowledged.getCause() != null ? notAcknowledged.getCause() : notAcknowledged;
                    log.error("Optiva event for itemId={}, ingredientId={} was not acknowledged by Kafka: {}",
                            itemId, ingredientId, cause.toString());
                    failureRecorder.recordUnacknowledged(new OptivaPublishFailureRecorder.OptivaPublishFailure(
                            null, itemId, ingredientId, payload, null, Instant.now(), cause.getClass().getSimpleName()));
                }
            } catch (Exception e) {
                log.error("Error while publishing Kafka message for itemId={}, ingredientId={}: {}", itemId, ingredientId, e.getMessage(), e);
            }
```

Once approved, the asynchronous publish task waits for the broker outcome of each ingredient event (bounded by the producer delivery timeout) and hands an unacknowledged event to the failure recorder, so it can be found and resent instead of being lost. This replaces the log-only callback in the same try block and keeps its error log line. Waiting holds an async executor thread for up to the delivery timeout per ingredient while Kafka is unavailable, which the executor bounds must allow.

*No code proposed; requires the store and collection for unacknowledged Optiva events, whether the record is region-owned on the Global Cluster, its retention and cleanup, and its uniqueness rule.*

*Target `src/main/java/com/albertsons/meitem/service/kafka/OptivaPublishReplayService.java` (new file).*

```java
package com.albertsons.meitem.service.kafka;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.concurrent.CancellationException;
import java.util.concurrent.CompletionException;

@Service
@RequiredArgsConstructor
@Slf4j
public class OptivaPublishReplayService {

    private final KafkaPublishService kafkaPublishService;

    @Autowired(required = false)
    private OptivaPublishFailureRecorder failureRecorder = OptivaPublishFailureRecorder.NONE;

    // One resend at a time; each wait is bounded by the producer delivery timeout.
    public int replayUnresolved(int limit) {
        int resent = 0;
        for (OptivaPublishFailureRecorder.OptivaPublishFailure failure : failureRecorder.findUnresolved(limit)) {
            try {
                kafkaPublishService.sendMessage(failure.payload()).join();
                failureRecorder.markResent(failure.failureId());
                resent++;
            } catch (CompletionException | CancellationException notAcknowledged) {
                log.error("Optiva event for itemId={}, ingredientId={} is still not acknowledged by Kafka: {}",
                        failure.itemId(), failure.ingredientId(), String.valueOf(notAcknowledged.getCause()));
            }
        }
        return resent;
    }
}
```

Resends recorded unacknowledged Optiva events one at a time with the unchanged payload and marks a record resent only after the broker acknowledges the resend. It does nothing while no store is wired (NONE recorder). Who calls it (an operator action or a scheduled job) and in which region it runs are part of the completion design and are not decided, so no trigger is proposed.

**Notes:** Mocks of the publisher return no future, so tests that stub only the old void method need the new return value. An explicit idempotence setting turns a later conflicting `acks` value into a startup error rather than a silent downgrade. Undo by reverting the publisher and Optiva edits; the explicit settings equal today's defaults.

**MSFT Reference:** [Publisher-Subscriber pattern](https://learn.microsoft.com/azure/architecture/patterns/publisher-subscriber)

---

#### P1-008: Optiva records have a null key and no eventId or originRegion header, contrary to the approved Kafka identity and ordering contract

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Optiva records have a null key and no `eventId` or `originRegion` header, so consumers cannot deduplicate them or keep one item's events in order.

**What does this solve:** Consumers in either region can recognize duplicate and mirrored copies by event id, attribute each record to its origin region, and receive one item's events in order within a partition.

**Resiliency Impact:** After a regional cluster loss and recovery or a mirroring interruption, consumers cannot recognize duplicate or mirrored copies, and events for the same item land on different partitions without ordering.

**Recommended Fix:** Add `sendEvent(key, eventId, message)` that sends a record keyed by the item id with an `eventId` header and an `originRegion` header from the region identity, create one event id per ingredient event, and reuse the id and key for recorded and resent failures.

**File:** `src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java`:57-69

```java
    private void processAndSendMessage(String itemId, List<IngredientInfo> ingredientInfoStream) {
        ingredientInfoStream.forEach(ingredientInfo -> {
            Integer ingredientId = ingredientInfo.getIngredientId();
            ObjectNode kafkaMessageNode = new ObjectMapper().createObjectNode()
                    .put("itemId", itemId)
                    .put("ingredientId", ingredientId);
            try {
                log.info("Publishing Kafka message for new Ingredient item Optiva Integration: {}", kafkaMessageNode);
                kafkaPublisherService.sendMessage(kafkaMessageNode.toString());
            } catch (Exception e) {
                log.error("Error while publishing Kafka message for itemId={}, ingredientId={}: {}", itemId, ingredientId, e.getMessage(), e);
            }
        });
```

**File:** `src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java`:22-32

```java
    public void sendMessage(String message) {

        CompletableFuture<SendResult<String, String>> completableFuture = kafkaTemplate.send(topic, message);
        completableFuture.whenComplete(
            (result, ex) -> {
                if (ex != null) {
                    log.info("Unable to send message=[" + message + "] due to : " + ex.getMessage());
                } else if (result != null) {
                    log.info("Sent message=[" + message + "] with offset=[" + result.getRecordMetadata().offset() + "]");
                }
            });
```

**File:** `src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java`:81-83

```java
    public KafkaTemplate<String, String> kafkaTemplate() {
        return new KafkaTemplate<>(producerFactory());
    }
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java`:22-32.*

```java
// KafkaPublishService: new imports
import com.albertsons.meitem.region.RegionIdentity;
import org.apache.kafka.clients.producer.ProducerRecord;
import java.nio.charset.StandardCharsets;
import java.util.Optional;

// New members (sendMessage and observe stay as they are)
    public static final String EVENT_ID_HEADER = "eventId";
    public static final String ORIGIN_REGION_HEADER = "originRegion";

    @Autowired(required = false)
    private RegionIdentity regionIdentity;

    public CompletableFuture<SendResult<String, String>> sendEvent(String key, String eventId, String message) {
        if (eventId == null || eventId.isBlank()) {
            throw new IllegalArgumentException("eventId is required for every published event");
        }
        ProducerRecord<String, String> producerRecord = new ProducerRecord<>(topic, key, message);
        producerRecord.headers().add(EVENT_ID_HEADER, eventId.getBytes(StandardCharsets.UTF_8));
        originRegion().ifPresent(region -> producerRecord.headers().add(ORIGIN_REGION_HEADER, region.getBytes(StandardCharsets.UTF_8)));
        return observe(message, kafkaTemplate.send(producerRecord));
    }

    // Unset region keeps today's behavior: no originRegion header.
    private Optional<String> originRegion() {
        return regionIdentity == null ? Optional.empty() : regionIdentity.regionId();
    }
```

Adds a keyed send that builds the record with the caller's key and an eventId header, and adds an originRegion header from the region identity when the deployment sets one. When the region is not set, no originRegion header is written, which is today's behavior. The send goes to the same env-bound topic and uses the shared observe helper, so failure signalling and the existing log lines apply unchanged. The existing unkeyed sendMessage stays for compatibility.

*Target `src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java`:57-69.*

```java
// OptivaIntegrationServiceImpl: new import
import java.util.UUID;

// processAndSendMessage: the try block publishes a keyed record with one event id per ingredient event
            try {
                log.info("Publishing Kafka message for new Ingredient item Optiva Integration: {}", kafkaMessageNode);
                String payload = kafkaMessageNode.toString();
                String eventId = UUID.randomUUID().toString();
                kafkaPublisherService.sendEvent(itemId, eventId, payload)
                        .whenComplete((result, ex) -> {
                            if (ex != null) {
                                log.error("Optiva event {} for itemId={}, ingredientId={} was not acknowledged by Kafka: {}",
                                        eventId, itemId, ingredientId, ex.toString());
                            }
                        });
            } catch (Exception e) {
                log.error("Error while publishing Kafka message for itemId={}, ingredientId={}: {}", itemId, ingredientId, e.getMessage(), e);
            }
```

Each ingredient event gets one event id, created once before the send; producer-internal retries reuse the same record and therefore the same header. The record key becomes the item id, so all events of an item land on one partition in order. The JSON payload {itemId, ingredientId} is unchanged, and the ERROR line for an unacknowledged send now also names the event id. This replaces only the send statement inside the existing try block.

*Target `src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java`:57-69.*

```java
// processAndSendMessage (failure-recording variant): the recorded failure carries the event id that the resend reuses
            try {
                log.info("Publishing Kafka message for new Ingredient item Optiva Integration: {}", kafkaMessageNode);
                String payload = kafkaMessageNode.toString();
                String eventId = UUID.randomUUID().toString();
                try {
                    kafkaPublisherService.sendEvent(itemId, eventId, payload).join();
                } catch (CompletionException | CancellationException notAcknowledged) {
                    Throwable cause = notAcknowledged.getCause() != null ? notAcknowledged.getCause() : notAcknowledged;
                    log.error("Optiva event {} for itemId={}, ingredientId={} was not acknowledged by Kafka: {}",
                            eventId, itemId, ingredientId, cause.toString());
                    failureRecorder.recordUnacknowledged(new OptivaPublishFailureRecorder.OptivaPublishFailure(
                            null, itemId, ingredientId, payload, eventId, Instant.now(), cause.getClass().getSimpleName()));
                }
            } catch (Exception e) {
                log.error("Error while publishing Kafka message for itemId={}, ingredientId={}: {}", itemId, ingredientId, e.getMessage(), e);
            }
```

When the durable failure recording is in place, the recorded failure carries the event id and the keyed send is used, so a later resend reuses the same event identity. This is the keyed form of the failure-recording block and replaces it; it keeps the recording, the error log and the outer catch.

*Target `src/main/java/com/albertsons/meitem/service/kafka/OptivaPublishReplayService.java` (new file).*

```java
package com.albertsons.meitem.service.kafka;

// OptivaPublishReplayService: new imports
import org.springframework.kafka.support.SendResult;
import java.util.concurrent.CompletableFuture;

// replayUnresolved: a resend reuses the recorded event id and the item id key
    public int replayUnresolved(int limit) {
        int resent = 0;
        for (OptivaPublishFailureRecorder.OptivaPublishFailure failure : failureRecorder.findUnresolved(limit)) {
            try {
                CompletableFuture<SendResult<String, String>> outcome = failure.eventId() == null
                        ? kafkaPublishService.sendMessage(failure.payload())
                        : kafkaPublishService.sendEvent(failure.itemId(), failure.eventId(), failure.payload());
                outcome.join();
                failureRecorder.markResent(failure.failureId());
                resent++;
            } catch (CompletionException | CancellationException notAcknowledged) {
                log.error("Optiva event for itemId={}, ingredientId={} is still not acknowledged by Kafka: {}",
                        failure.itemId(), failure.ingredientId(), String.valueOf(notAcknowledged.getCause()));
            }
        }
        return resent;
    }
```

A resend of a recorded event that has an event id uses the keyed send with the recorded item id and event id, so consumers can recognize the resend as the same event. Records written before event ids existed are resent unkeyed, as they were first published.

**Notes:** Keying by item id changes partition assignment, so check consumers that relied on the previous distribution. The `originRegion` header stays absent until each deployment sets `MEITEM_REGION_ID`. Consumers that start deduplicating by event id must tolerate records without it after a rollback.

**MSFT Reference:** [API design best practices](https://learn.microsoft.com/azure/architecture/best-practices/api-design)

### Failure Handling / Outcome Reporting

#### P1-009: Dependency failures become empty, false, null, logged-only or detached outcomes and processing continues

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Dependency failures become empty, false, null, logged-only, or detached outcomes, and processing continues as if the dependency had answered.

**What does this solve:** Operators can tell a dependency outage from a genuine empty answer per dependency and operation, and, once agreed, callers receive a classifiable failure instead of a wrong answer.

**Resiliency Impact:** During a dependency outage a GTIN is treated as absent, an item gets no next workflow step, vendor emails have no recipients, and workflow state is never updated, with no record for later repair.

**Recommended Fix:** Log each swallowed failure at ERROR as a log-safe description and record a dependency failure signal, excluding the gateway's 404 'not present' answer; once agreed, raise a `DependencyUnavailableException` from the GTIN, next-item, vendor, email, and IMT lookups instead of false, empty, or null.

**File:** `src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java`:435-448

```java
    private boolean fetchExternalApiData(EnrichInfoRequest enrichInfoRequest) {
        List<String> requestForExternalApi = egInfoServiceImpl.generateRequestForExternalApi(
                enrichInfoRequest.getExternalApiRequests());
        UriComponentsBuilder uriComponentsBuilder = egInfoServiceImpl.buildUri(requestForExternalApi);
        webClient = WebClient.builder().build();

        return Optional.ofNullable(webClient.get()
                .uri(uriComponentsBuilder.toUriString())
                .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .retrieve()
                .toBodilessEntity()
                .map(responseEntity -> responseEntity.getStatusCode() != HttpStatus.NOT_FOUND)
                .onErrorReturn(false)
                .block()).orElse(false);
```

**File:** `src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java`:421-434

```java
    public NextItemResponse getNextItem() throws Exception {
        try {
            HttpEntity<ItemListRequest> reqHeader = new HttpEntity<>(headers);
            URIBuilder uriBuilder = new URIBuilder(workflowConfig.getBaseUrl());
            URI uri = uriBuilder.setPath(uriBuilder.getPath() + workflowConfig.getNextItemPath()).build();
            log.info("Workflow service next item  endpoint : load balancer url : {} ", uriBuilder.getPath());

            NextItemResponse nextItemResponse = WebClient.builder().build().get().uri(uri).headers(httpHeaders -> {
                httpHeaders.addAll(reqHeader.getHeaders());
                httpHeaders.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));
            }).retrieve().bodyToMono(NextItemResponse.class).onErrorResume(e -> Mono.empty()).block();

            log.info("Received next item response from Workflow service : {} ", objectMapper.writeValueAsString(nextItemResponse));
            return nextItemResponse;
```

**File:** `src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java`:59-89

```java
    public VendorServiceClient(WebClient webClient) {
        this.webClient = webClient;
    }

    public Set<String> getVendorEmails(String vendorNumber) {
        try {
            String authToken = httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION);
            if (StringUtils.isBlank(authToken)) {
                //TOBE IMPLEMENTED:  Throw exception when the JWT token integration is done
                return Set.of();
            }
            UserAccessDetails userAccessDetails = webClient.get()
                    .uri(vendorBaseUrl + "/user/userAccessDetails?pillar=item&vendorNumber=" + vendorNumber)
                    // TOBE IMPLEMENTED: Replace this with SpringSecurityContext when Token validation is in progress
                    .header(GlobalConstants.AUTHORIZATION, authToken)
                    .retrieve()
                    .bodyToMono(UserAccessDetails.class)
                    .block();
            if (userAccessDetails != null && CollectionUtils.isNotEmpty(userAccessDetails.getUserAccessProfile())) {
                return userAccessDetails.getUserAccessProfile().stream()
                        .map(uap-> uap.getProfileInfo())
                        .map(p -> p.getEmailAddress())
                        // TOBE IMPLEMENTED: Vendor API is returning too many email ids causing a failure to send email.
                        // Limiting this to 10 for now.
                        .limit(MAX_NUMBER_OF_EMAILS)
                        .collect(Collectors.toSet());
            }
        } catch (Exception e) {
            log.error("Exception occurred while retrieving vendor email addresses: {}", e.getMessage());
        }
        return Set.of();
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java`:1244-1254

```java
    public String getVendorName(String vendorNumber, String email){
        try {
            URIBuilder uriBuilder = new URIBuilder(vendorBaseUrl);
            URI uri = uriBuilder.setPath(uriBuilder.getPath() + "user/vendor").addParameter("email",email).build();
            VendorResponse vendorResponse = WebClient.builder().build().get()
                    .uri(uri)
                    .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                    .retrieve()
                    .bodyToMono(VendorResponse.class)
                    .onErrorResume(e -> Mono.empty())
                    .block();
```

**File:** `src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java`:103-124

```java
    public void draft(AuthRole role, String itemId,  TransientDistributionModel transientDistribution) {
        DraftDistribution draftDistribution = DraftDistribution.builder()
                .distributionId(transientDistribution.getId())
                .vendorNumber(transientDistribution.getVendorNumber()).build();

        WorkflowDraftRequest workflowDraftRequest = WorkflowDraftRequest.builder().itemId(itemId)
                .authRole(role.getRole())
                .distributions(List.of(draftDistribution))
                .build();
        try {
            log.info("Workflow.draft: Item entry for itemId: {} with request {}", itemId, workflowDraftRequest);
            HttpEntity<WorkflowDraftRequest> httpEntity = new HttpEntity<>(workflowDraftRequest, headers);
            ResponseEntity<WorkflowStartResponse> workflowResponseEntity = restTemplate.postForEntity(workflowConfig.getDraftPath(), httpEntity, WorkflowStartResponse.class);
            HttpStatusCode statusCode = workflowResponseEntity.getStatusCode();
            if (statusCode == HttpStatus.CREATED) {
                WorkflowStartResponse workflowStartResponse = workflowResponseEntity.getBody();
                log.info("Workflow.draft: Item entry completed for itemId: {} with response {}", itemId, workflowStartResponse);
            } else {
                log.error("Workflow.draft: Error received for itemId({}) after calling  Item entry. statusCode={}", itemId, statusCode);
            }
        } catch (RestClientException exception) {
            log.error("Workflow.draft: Error occurred for itemId({}) when calling First time Item entry. Error={}", itemId, exception.getMessage());
```

**File:** `src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java`:144-145

```java
    @Async
    public void updateItemLifecycleStatus(String itemId, ItemLifecycleStatus lifeCycleStatus) {
```

**File:** `src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java`:60-80

```java
        webClient.put()
                .uri(uriBuilder -> uriBuilder
                        .path("/distributionspreadsheet/spreadsheetinfo")
                        .build())
                .bodyValue(requestBody)
                .retrieve()
                .onStatus(
                        HttpStatusCode::isError,
                        clientResponse -> clientResponse.bodyToMono(String.class)
                                .flatMap(errorResponse -> {
                                    log.error("Error while updating distribution spreadsheetInfo for distributionId: {}, error: {}",
                                            distributionId, errorResponse);
                                    return Mono.error(new RuntimeException(errorResponse));
                                })
                )
                .bodyToMono(Void.class)
                .doOnSuccess(unused ->
                        log.info("Distribution spreadsheetInfo updated for distributionId: {}", distributionId))
                .doOnError(exception ->
                        log.error("Failed to update distribution spreadsheetInfo for distributionId: {}", distributionId, exception))
                .subscribe();
```

**File:** `src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java`:727-743

```java
    public GenericResponse fetchAndSaveSmicDetails(String ldapId, String source){
        GenericResponse.GenericResponseBuilder genericResponseBuilder = GenericResponse.builder().code(GlobalConstants.PREFERENCES_CREATED);
        List<ImtMerchantDataResponse> imtMerchantDataResponses = null;
        if("BATCH".equalsIgnoreCase(source) && (featureManager.isActive(ItemFeatures.SMIC_AUTH_NM) || featureManager.isActive(ItemFeatures.SMIC_AUTH_DM)))
        {
            log.info("Batch job is running for fetching SMIC details");
                WebClient webClient = WebClient.builder().baseUrl(imtBaseUrl).build();
                try {
                    imtMerchantDataResponses= webClient.get().uri(API_ITEM_DESKUSERS)
                            .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                            .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                            .retrieve()
                            .bodyToMono(new ParameterizedTypeReference<List<ImtMerchantDataResponse>>() {
                            })
                            .block();
                } catch (Exception e) {
                    log.error("Error while fetching data from IMT", e);
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java`:103-124.*

```java
// WorkflowServiceClient: new imports
import com.albertsons.meitem.configuration.http.FailureDescriptions;
import com.albertsons.meitem.observability.FailureSignals;

// New field next to httpServletRequest (constructor unchanged)
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

// draft: catch clause; the flow continues exactly as before
        catch (RestClientException exception) {
            log.error("Workflow.draft: Error occurred for itemId({}) when calling First time Item entry. Error={}", itemId, exception.getMessage());
            failureSignals.dependencyFailure("workflow", "draft", exception);
        }

// addBulkLocations: catch clause
        catch (RestClientException exception) {
            log.error("Workflow.addBulkLocations: Error occurred for itemId({}) when calling add bulk locations API. Error={}", itemId, exception.getMessage());
            failureSignals.dependencyFailure("workflow", "add-bulk-locations", exception);
        }

// updateItemLifecycleStatus: catch clause
        catch(RestClientException restClientException) {
            logger.error(Logger.EVENT_FAILURE, String.format("Workflow.update: Exception occurred when calling workflow service to sync item(%s). Message=%s, Error=%s",
                itemId, restClientException.getMessage(), ExceptionUtils.getStackTrace(restClientException)));
            failureSignals.dependencyFailure("workflow", "lifecycle-update", restClientException);
        }

// progress: catch clause
        catch (RestClientException exception) {
            log.error("Workflow.start: Error occurred for itemId({}) when calling. Error={}", itemId, ExceptionUtils.getStackTrace(exception));
            failureSignals.dependencyFailure("workflow", "progress", exception);
           // throw new ItemCreationException("Error occurred while calling workflow service to progress item");
        }

// start: catch clause
            catch (Exception ex) {
                log.error("Workflow.start: Error occurred for itemId {} after calling start api. exception: {}", itemId, ex.getMessage());
                failureSignals.dependencyFailure("workflow", "start", ex);
            }

// getItem and getItemV2: same catch clause in both methods
        catch (RestClientException exception) {
            logger.error(Logger.EVENT_FAILURE, String.format("Workflow.getItem: Error occurred for itemId(%s) when calling. Error=%s", itemId, exception));
            failureSignals.dependencyFailure("workflow", "get-item", exception);
        }

// updateWorkflow: catch clause
        catch (RestClientException exception) {
            log.error("Workflow.update: Error occurred for itemId({}) when calling Item entry. Error={}",
                    itemId, exception.getMessage(), exception);
            failureSignals.dependencyFailure("workflow", "update-distribution", exception);
        }

// removeCsdDistribution: catch clause
        catch (RestClientException exception) {
            log.error("Workflow.removeCsdDistribution: Error occurred for itemId({}) when calling Item entry. Error={}",
                    itemId, exception.getMessage(), exception);
            failureSignals.dependencyFailure("workflow", "remove-csd-distribution", exception);
        }

// getNextItem: the swallowed error is logged and recorded before it becomes "no next item", as today
            NextItemResponse nextItemResponse = outboundClients.connectBoundedBuilder(OutboundClients.WORKFLOW).build().get().uri(uri).headers(httpHeaders -> {
                httpHeaders.addAll(reqHeader.getHeaders());
                httpHeaders.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));
            }).retrieve().bodyToMono(NextItemResponse.class)
                    .doOnError(e -> {
                        log.error("Workflow.getNextItem: next item lookup failed; returning no next item: {}", FailureDescriptions.describe(e));
                        failureSignals.dependencyFailure("workflow", "next-item", e);
                    })
                    .onErrorResume(e -> Mono.empty()).block();
```

Every workflow call whose failure is logged and skipped today now also records a dependency failure signal with a bounded operation name, next to its unchanged log line, and the next-item lookup logs its swallowed error at ERROR, as the exception type and HTTP status only, before it becomes 'no next item'. Return values, the async lifecycle update and the flow after each failure stay exactly as they are.

*Target `src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java`:435-448.*

```java
// DeleteModifyGtinServiceImpl: new imports
import com.albertsons.meitem.configuration.http.FailureDescriptions;
import com.albertsons.meitem.observability.FailureSignals;
import org.springframework.web.reactive.function.client.WebClientResponseException;

// New field next to egInfoServiceImpl
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    private boolean fetchExternalApiData(EnrichInfoRequest enrichInfoRequest) {
        List<String> requestForExternalApi = egInfoServiceImpl.generateRequestForExternalApi(
                enrichInfoRequest.getExternalApiRequests());
        UriComponentsBuilder uriComponentsBuilder = egInfoServiceImpl.buildUri(requestForExternalApi);
        webClient = outboundClients.connectBoundedBuilder(OutboundClients.ENRICHMENT_GATEWAY).build();

        return Optional.ofNullable(webClient.get()
                .uri(uriComponentsBuilder.toUriString())
                .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .retrieve()
                .toBodilessEntity()
                .map(responseEntity -> responseEntity.getStatusCode() != HttpStatus.NOT_FOUND)
                // A 404 is the gateway's "GTIN not present" answer; any other error is a gateway failure that still reads as false here.
                .doOnError(error -> !(error instanceof WebClientResponseException.NotFound), error -> {
                    log.error("Enrichment gateway GTIN presence check failed; treating the GTIN as not present: {}", FailureDescriptions.describe(error));
                    failureSignals.dependencyFailure("enrichment-gateway", "gtin-presence", error);
                })
                .onErrorReturn(false)
                .block()).orElse(false);
    }
```

A gateway error other than 404 is logged at ERROR (exception type and HTTP status only) and recorded before onErrorReturn(false) turns it into 'GTIN not present', as today. A 404 is the gateway's not-present answer and is not recorded, so the signal counts real failures only.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java`:1244-1254.*

```java
// CommonDistributionServiceImpl: new imports
import com.albertsons.meitem.configuration.http.FailureDescriptions;
import com.albertsons.meitem.observability.FailureSignals;

// New field next to the outbound client field
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

// getVendorName: the swallowed error is logged and recorded before it becomes an empty vendor name, as today
            VendorResponse vendorResponse = outboundClients.connectBoundedBuilder(OutboundClients.VENDOR).build().get()
                    .uri(uri)
                    .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                    .retrieve()
                    .bodyToMono(VendorResponse.class)
                    .doOnError(e -> {
                        log.error("Vendor name lookup failed; returning an empty vendor name: {}", FailureDescriptions.describe(e));
                        failureSignals.dependencyFailure("vendor", "vendor-name", e);
                    })
                    .onErrorResume(e -> Mono.empty())
                    .block();
```

The swallowed vendor-service error is logged at ERROR and recorded before it becomes an empty vendor name; the returned value is unchanged. The log line carries only the exception type and HTTP status, never the request URI (which contains the user's email address) or the exception message.

*Target `src/main/java/com/albertsons/meitem/utils/VendorUtil.java`.*

```java
// VendorUtil: new imports
import com.albertsons.meitem.configuration.http.FailureDescriptions;
import com.albertsons.meitem.observability.FailureSignals;

// New field next to the outbound client field
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

// getVendorName: the swallowed error is logged and recorded before it becomes an empty vendor name, as today
            vendorResponse = webClient.get()
                .uri(uri)
                .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                .retrieve()
                .bodyToMono(VendorResponse.class)
                .doOnError(e -> {
                    log.error("Vendor name lookup failed; returning an empty vendor name: {}", FailureDescriptions.describe(e));
                    failureSignals.dependencyFailure("vendor", "vendor-name", e);
                })
                .onErrorResume(e -> Mono.empty())
                .block();
```

Same signal and type-and-status-only ERROR log for the vendor name lookup used by the multi-vendor paths; the returned value is unchanged.

*Target `src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java`:59-89.*

```java
// VendorServiceClient: new import
import com.albertsons.meitem.observability.FailureSignals;

// New field next to httpServletRequest (constructor unchanged)
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

// getVendorEmails: catch clause; the method still returns an empty set
        catch (Exception e) {
            log.error("Exception occurred while retrieving vendor email addresses: {}", e.getMessage());
            failureSignals.dependencyFailure("vendor", "vendor-emails", e);
        }
```

The catch clause records the failure next to its existing log line; the method still returns an empty set.

*Target `src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java`:727-743.*

```java
// ImtServiceImpl: new import
import com.albertsons.meitem.observability.FailureSignals;

// New field
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

// fetchAndSaveSmicDetails: catch clause around the IMT desk-user lookup; the method still continues to its "no active merchant" check
                catch (Exception e) {
                    log.error("Error while fetching data from IMT", e);
                    failureSignals.dependencyFailure("imt", "desk-users", e);
                }
```

The catch clause around the IMT desk-user lookup records the failure; the method still continues to its existing 'no active merchant found' check.

*Target `src/main/java/com/albertsons/meitem/utils/NationalItemUtility.java`.*

```java
// NationalItemUtility: new imports
import com.albertsons.meitem.observability.FailureSignals;

// New field
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

// fetchDataFromImt: catch clause; the method still returns null
        catch (Exception e) {
            log.error("Error while fetching data from IMT", e);
            failureSignals.dependencyFailure("imt", "desk-users", e);
        }
```

The catch clause records the IMT failure; the method still returns null.

*Target `src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java`:60-80.*

```java
// MeitemApiClientService: new import
import com.albertsons.meitem.observability.FailureSignals;

// New field next to itemOverviewRepository (not part of the generated constructor)
    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

// updateDistributionSpreadsheetInfo: the detached call gets an error consumer; the existing doOnError log stays and the call stays detached
                .doOnError(exception ->
                        log.error("Failed to update distribution spreadsheetInfo for distributionId: {}", distributionId, exception))
                .subscribe(unused -> { }, exception -> failureSignals.dependencyFailure("meitem-api", "spreadsheet-info-update", exception));
```

The detached update gets an error consumer that records the failure, so the error is no longer handed to the reactive library's dropped-error handler. The existing log lines stay and the call is still not awaited, so the request result and timing do not change.

*Target `src/main/java/com/albertsons/meitem/exception/DependencyUnavailableException.java` (new file).*

```java
package com.albertsons.meitem.exception;

// A required dependency failed or did not answer in time; distinct from "no data", which callers still report as before.
public class DependencyUnavailableException extends RuntimeException {

    private final String dependency;
    private final String operation;

    public DependencyUnavailableException(String dependency, String operation, Throwable cause) {
        super(dependency + " " + operation + " failed", cause);
        this.dependency = dependency;
        this.operation = operation;
    }

    public String getDependency() {
        return dependency;
    }

    public String getOperation() {
        return operation;
    }
}
```

Exception that names the dependency and operation that failed, used by the call sites that stop turning failures into valid-looking results once the caller-facing outcome is agreed.

*Target `src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java`:435-448.*

```java
// DeleteModifyGtinServiceImpl: new imports
import com.albertsons.meitem.exception.DependencyUnavailableException;
import reactor.core.publisher.Mono;

    private boolean fetchExternalApiData(EnrichInfoRequest enrichInfoRequest) {
        List<String> requestForExternalApi = egInfoServiceImpl.generateRequestForExternalApi(
                enrichInfoRequest.getExternalApiRequests());
        UriComponentsBuilder uriComponentsBuilder = egInfoServiceImpl.buildUri(requestForExternalApi);
        webClient = outboundClients.builder(OutboundClients.ENRICHMENT_GATEWAY).build();

        return Optional.ofNullable(webClient.get()
                .uri(uriComponentsBuilder.toUriString())
                .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                .retrieve()
                .toBodilessEntity()
                .map(responseEntity -> responseEntity.getStatusCode() != HttpStatus.NOT_FOUND)
                .onErrorResume(WebClientResponseException.NotFound.class, notFound -> Mono.just(false))
                .doOnError(error -> {
                    log.error("Enrichment gateway GTIN presence check failed: {}", FailureDescriptions.describe(error));
                    failureSignals.dependencyFailure("enrichment-gateway", "gtin-presence", error);
                })
                .onErrorMap(error -> new DependencyUnavailableException("enrichment-gateway", "gtin-presence", error))
                .block()).orElse(false);
    }
```

Once approved, only a 404 means 'GTIN not present'; any other gateway failure or a cut wait ends the GTIN modification with DependencyUnavailableException instead of taking the update branch for an absent GTIN. The call also gets the enrichment-gateway response timeout.

*Target `src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java`:421-434.*

```java
// WorkflowServiceClient.getNextItem: a failed lookup now reaches the existing catch, which logs and rethrows it
            NextItemResponse nextItemResponse = outboundClients.builder(OutboundClients.WORKFLOW).build().get().uri(uri).headers(httpHeaders -> {
                httpHeaders.addAll(reqHeader.getHeaders());
                httpHeaders.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));
            }).retrieve().bodyToMono(NextItemResponse.class)
                    .doOnError(e -> failureSignals.dependencyFailure("workflow", "next-item", e))
                    .block();
```

Once approved, a failed or slow next-item lookup reaches the method's existing catch, which logs and rethrows it, instead of returning no next item. The call also gets the workflow response timeout.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java`:1244-1254.*

```java
// CommonDistributionServiceImpl: new imports
import com.albertsons.meitem.exception.DependencyUnavailableException;
import org.springframework.web.reactive.function.client.WebClientResponseException;

    public String getVendorName(String vendorNumber, String email){
        URI uri;
        try {
            URIBuilder uriBuilder = new URIBuilder(vendorBaseUrl);
            uri = uriBuilder.setPath(uriBuilder.getPath() + "user/vendor").addParameter("email",email).build();
        } catch (Exception e) {
            log.error("Error while fetching vendor name from vendor service", e);
            return StringUtils.EMPTY;
        }
        VendorResponse vendorResponse = outboundClients.builder(OutboundClients.VENDOR).build().get()
                .uri(uri)
                .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                .retrieve()
                .bodyToMono(VendorResponse.class)
                .onErrorResume(WebClientResponseException.NotFound.class, notFound -> Mono.empty())
                .doOnError(e -> {
                    log.error("Vendor name lookup failed: {}", FailureDescriptions.describe(e));
                    failureSignals.dependencyFailure("vendor", "vendor-name", e);
                })
                .onErrorMap(e -> new DependencyUnavailableException("vendor", "vendor-name", e))
                .block();
        return Optional.ofNullable(vendorResponse)
                .map(VendorResponse::getVendorInfo)
                .flatMap(vendorInfoList -> vendorInfoList.stream()
                        .filter(vendor -> vendorNumber.equalsIgnoreCase(vendor.getVendorNum()))
                        .findAny())
                .map(VendorInfo::getVendorName)
                .orElse("");
    }
```

Once approved, a 404 still yields an empty vendor name, while any other vendor-service failure or a cut wait raises DependencyUnavailableException; an invalid base URL keeps today's empty result. The failure is logged as the exception type and HTTP status only.

*Target `src/main/java/com/albertsons/meitem/utils/VendorUtil.java`.*

```java
// VendorUtil: new imports
import com.albertsons.meitem.exception.DependencyUnavailableException;
import org.springframework.web.reactive.function.client.WebClientResponseException;

    public String getVendorName(String vendorNumber, String email) {
        log.info("Fetching vendor name for vendor number: {} and email: {}", vendorNumber, email);
        URI uri;
        try {
            URIBuilder uriBuilder = new URIBuilder(vendorBaseUrl);
            uriBuilder.setPath(uriBuilder.getPath() + "user/vendor")
                .addParameter("email", email);
            uri = uriBuilder.build();
        } catch (URISyntaxException e) {
            log.error("Invalid URI syntax: {}", e.getMessage(), e);
            return "";
        } catch (RuntimeException e) {
            // A missing or malformed base URL is a configuration problem, not a vendor-service failure: today's empty result stays.
            log.error("Error while fetching vendor name from vendor service", e);
            return "";
        }

        log.info("Constructed URI for vendor service: {}", uri.toString());
        WebClient webClient = outboundClients.builder(OutboundClients.VENDOR).build();
        VendorResponse vendorResponse = webClient.get()
            .uri(uri)
            .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
            .retrieve()
            .bodyToMono(VendorResponse.class)
            .onErrorResume(WebClientResponseException.NotFound.class, notFound -> Mono.empty())
            .doOnError(e -> {
                log.error("Vendor name lookup failed: {}", FailureDescriptions.describe(e));
                failureSignals.dependencyFailure("vendor", "vendor-name", e);
            })
            .onErrorMap(e -> new DependencyUnavailableException("vendor", "vendor-name", e))
            .block();

        return Optional.ofNullable(vendorResponse)
            .map(VendorResponse::getVendorInfo)
            .flatMap(vendorInfoList -> vendorInfoList.stream()
                .filter(vendor -> vendorNumber.equalsIgnoreCase(vendor.getVendorNum()))
                .findAny()
            )
            .map(VendorInfo::getVendorName)
            .orElse("");
    }
```

Same surfacing for the multi-vendor vendor name lookup. A missing or malformed base URL keeps today's empty result, and the failure is logged as the exception type and HTTP status only.

*Target `src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java`:59-89.*

```java
// VendorServiceClient: new imports
import com.albertsons.meitem.configuration.http.OutboundClients;
import com.albertsons.meitem.exception.DependencyUnavailableException;

// New field next to failureSignals
    @Autowired(required = false)
    private OutboundClients outboundClients = OutboundClients.DEFAULTS;

    public Set<String> getVendorEmails(String vendorNumber) {
        String authToken = httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION);
        if (StringUtils.isBlank(authToken)) {
            //TOBE IMPLEMENTED:  Throw exception when the JWT token integration is done
            return Set.of();
        }
        UserAccessDetails userAccessDetails;
        try {
            userAccessDetails = outboundClients.deadline(webClient.get()
                    .uri(vendorBaseUrl + "/user/userAccessDetails?pillar=item&vendorNumber=" + vendorNumber)
                    .header(GlobalConstants.AUTHORIZATION, authToken)
                    .retrieve()
                    .bodyToMono(UserAccessDetails.class), OutboundClients.VENDOR)
                    .block();
        } catch (RuntimeException e) {
            log.error("Exception occurred while retrieving vendor email addresses: {}", e.getMessage());
            failureSignals.dependencyFailure("vendor", "vendor-emails", e);
            throw new DependencyUnavailableException("vendor", "vendor-emails", e);
        }
        if (userAccessDetails != null && CollectionUtils.isNotEmpty(userAccessDetails.getUserAccessProfile())) {
            return userAccessDetails.getUserAccessProfile().stream()
                    .map(uap-> uap.getProfileInfo())
                    .map(p -> p.getEmailAddress())
                    // Vendor API can return too many email ids; limited to MAX_NUMBER_OF_EMAILS as before.
                    .limit(MAX_NUMBER_OF_EMAILS)
                    .collect(Collectors.toSet());
        }
        return Set.of();
    }
```

Once approved, a failed or slow vendor email lookup raises DependencyUnavailableException instead of returning an empty recipient set; the call on the shared client gets the vendor deadline. A missing Authorization header still returns an empty set.

*Target `src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java`:727-743.*

```java
// ImtServiceImpl: new import
import com.albertsons.meitem.exception.DependencyUnavailableException;

// fetchAndSaveSmicDetails: the IMT lookup uses the IMT deadlines and a failure is reported as such instead of "no active merchant found"
                WebClient webClient = outboundClients.builder(OutboundClients.IMT).baseUrl(imtBaseUrl).build();
                try {
                    imtMerchantDataResponses= webClient.get().uri(API_ITEM_DESKUSERS)
                            .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                            .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                            .retrieve()
                            .bodyToMono(new ParameterizedTypeReference<List<ImtMerchantDataResponse>>() {
                            })
                            .block();
                } catch (Exception e) {
                    log.error("Error while fetching data from IMT", e);
                    failureSignals.dependencyFailure("imt", "desk-users", e);
                    throw new DependencyUnavailableException("imt", "desk-users", e);
                }
```

Once approved, an IMT failure in the batch preference job raises DependencyUnavailableException instead of being reported as 'no active merchant found'; the lookup gets the IMT response timeout.

*Target `src/main/java/com/albertsons/meitem/utils/NationalItemUtility.java`.*

```java
// NationalItemUtility: new import
import com.albertsons.meitem.exception.DependencyUnavailableException;

    public List<ImtMerchantDataResponse> fetchDataFromImt() {
        WebClient webClient = this.webClient;
        if (webClient == null) {
            ExchangeStrategies exchangeStrategies = ExchangeStrategies.builder()
                    .codecs(cfg -> cfg.defaultCodecs().maxInMemorySize(maxInMemorySize))
                    .build();
            webClient = outboundClients.builder(OutboundClients.IMT)
                    .baseUrl(imtBaseUrl)
                    .exchangeStrategies(exchangeStrategies)
                    .defaultHeader(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                    .build();
        }
        try {
            return webClient.get().uri(API_DESKUSER)
                    .header(HttpHeaders.CONTENT_TYPE, MediaType.APPLICATION_JSON_VALUE)
                    .header(GlobalConstants.AUTHORIZATION, httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION))
                    .retrieve()
                    .bodyToMono(new ParameterizedTypeReference<List<ImtMerchantDataResponse>>() {
                    })
                    .block();
        } catch (Exception e) {
            log.error("Error while fetching data from IMT", e);
            failureSignals.dependencyFailure("imt", "desk-users", e);
            throw new DependencyUnavailableException("imt", "desk-users", e);
        }
    }
```

Once approved, an IMT failure raises DependencyUnavailableException instead of returning null. reCalculateIsNational still catches it and leaves the national flag unset as today; the non-batch preference path reports the failure instead of 'no active merchant'.

*Target `src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java`:60-80.*

```java
// MeitemApiClientService.updateDistributionSpreadsheetInfo: the update completes inside the request, bounded by the meitem-api deadline;
// a failure is still only logged and recorded, so the caller's result does not change.
        WebClient webClient = outboundClients.builder(OutboundClients.MEITEM_API).baseUrl(meitemApiBaseUrl).build();
        webClient.put()
                .uri(uriBuilder -> uriBuilder
                        .path("/distributionspreadsheet/spreadsheetinfo")
                        .build())
                .bodyValue(requestBody)
                .retrieve()
                .onStatus(
                        HttpStatusCode::isError,
                        clientResponse -> clientResponse.bodyToMono(String.class)
                                .flatMap(errorResponse -> {
                                    log.error("Error while updating distribution spreadsheetInfo for distributionId: {}, error: {}",
                                            distributionId, errorResponse);
                                    return Mono.error(new RuntimeException(errorResponse));
                                })
                )
                .bodyToMono(Void.class)
                .transform(call -> outboundClients.deadline(call, OutboundClients.MEITEM_API))
                .doOnSuccess(unused ->
                        log.info("Distribution spreadsheetInfo updated for distributionId: {}", distributionId))
                .doOnError(exception -> {
                        log.error("Failed to update distribution spreadsheetInfo for distributionId: {}", distributionId, exception);
                        failureSignals.dependencyFailure("meitem-api", "spreadsheet-info-update", exception);
                })
                .onErrorResume(exception -> Mono.empty())
                .block();
```

Once approved, the spreadsheet-info update completes inside the duplicate-distribution request, bounded by the meitem-api deadline. A failure is still only logged and recorded, so the response content stays the same; the request now waits for the update, and the web server's graceful request drain covers the update at shutdown because it is no longer detached.

*No code proposed; requires which workflow mutation failures must fail the caller and with which status, a durable record and replay owner for failed mutations, the workflow service's idempotency, and the ordering rule for asynchronous lifecycle updates.*

*Target `src/main/java/com/albertsons/meitem/configuration/http/FailureDescriptions.java` (new file).*

```java
package com.albertsons.meitem.configuration.http;

import org.apache.commons.lang3.exception.ExceptionUtils;
import org.springframework.web.client.RestClientResponseException;
import org.springframework.web.reactive.function.client.WebClientResponseException;

import java.util.List;

// Log-safe failure text: exception types and HTTP status only; request URIs and messages can carry user data such as an email address.
public final class FailureDescriptions {

    private FailureDescriptions() {
    }

    public static String describe(Throwable error) {
        if (error == null) {
            return "unknown failure";
        }
        StringBuilder text = new StringBuilder(typeName(error));
        if (error instanceof WebClientResponseException response) {
            text.append(" status=").append(response.getStatusCode().value());
        } else if (error instanceof RestClientResponseException response) {
            text.append(" status=").append(response.getStatusCode().value());
        }
        List<Throwable> chain = ExceptionUtils.getThrowableList(error);
        Throwable root = chain.get(chain.size() - 1);
        if (root != error) {
            text.append(" cause=").append(typeName(root));
        }
        return text.toString();
    }

    private static String typeName(Throwable error) {
        String name = error.getClass().getSimpleName();
        return name.isEmpty() ? error.getClass().getName() : name;
    }
}
```

Builds the text that the new ERROR log lines print for a swallowed dependency failure: the exception type, the HTTP status of a response error and the type of the innermost cause. The request URI and the exception message are never included, because the vendor lookup URI carries the user's email address and client exception messages repeat the request URI.

**Notes:** The failure signal also counts client errors other than 404, such as a 401 from the vendor service, so alert thresholds must allow for them. Never log the request URI or exception message, because vendor lookups carry email addresses in query strings. Undo by reverting the signal lines; results are unchanged either way.

**MSFT Reference:** [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy)

### Observability

#### P1-010: Failures and stuck work produce no metric, health signal or alertable level

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** No custom metric, health signal, or alertable log level reports failures or stuck work; publish, bulk, job, and change-stream failures are invisible.

**What does this solve:** Operators can alert on dependency failures, stalled or failing jobs, Kafka producer errors, and ERROR log lines, and can confirm recovery after a regional failover.

**Resiliency Impact:** When Optiva publication fails, a bulk upload stalls after a restart, or the change stream stops, health stays UP and no metric changes, so failures go undetected and recovery cannot be verified.

**Recommended Fix:** Add a `FailureSignals` interface with a Micrometer implementation for dependency failures, operation outcomes, and job runs, count every scheduled run with a last-success gauge, bind producer client metrics to every producer factory, and add the level to the JSON console pattern.

**File:** `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java`:133-137

```java
            bulkUploadCountService.updateErrorItemCount(bulkUploadId);
            log.info("[{}] Final count reconciliation done for bulkUploadId: {}", threadName, bulkUploadId);

        } catch (Throwable t) {
            log.error("[{}] FATAL: async thread died unexpectedly for bulkUploadId: {} — processing halted",
```

**File:** `src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java`:22-32

```java
    public void sendMessage(String message) {

        CompletableFuture<SendResult<String, String>> completableFuture = kafkaTemplate.send(topic, message);
        completableFuture.whenComplete(
            (result, ex) -> {
                if (ex != null) {
                    log.info("Unable to send message=[" + message + "] due to : " + ex.getMessage());
                } else if (result != null) {
                    log.info("Sent message=[" + message + "] with offset=[" + result.getRecordMetadata().offset() + "]");
                }
            });
```

**File:** `src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java`:166-190

```java
    public void progress(String itemId, List<com.albertsons.meitem.core.request.distribution.Distribution> distributions,String status) {
        List<DivisionProgressRequest> divisionProgressRequest = new ArrayList<>();
        distributions.forEach(
                d -> divisionProgressRequest.addAll(getDistributionsForProgress(d, status))
        );

        WorkflowProgressRequest workflowProgressRequest = WorkflowProgressRequest.builder().itemId(itemId)
                .locations(divisionProgressRequest).build();
        try {
            log.info("Workflow.start: Starting for itemId: {} with request {}", itemId, workflowProgressRequest);
            HttpHeaders headersProgress = new HttpHeaders();
            headersProgress.addAll(headers);
            headersProgress.add(authorizationMspToken,httpServletRequest.getHeader(authorizationMspToken));
            HttpEntity<WorkflowProgressRequest> httpEntity = new HttpEntity<>(workflowProgressRequest, headersProgress);
            ResponseEntity<WorkflowProgressResponse> workflowResponseEntity = restTemplate.postForEntity(workflowConfig.getProgressPath(), httpEntity, WorkflowProgressResponse.class);
            HttpStatusCode statusCode = workflowResponseEntity.getStatusCode();
            if (statusCode == HttpStatus.OK) {
                WorkflowProgressResponse workflowProgressResponse = workflowResponseEntity.getBody();
                log.info("Workflow.start: Completed for itemId: {} with response {}", itemId, workflowProgressResponse);
            } else {
                log.error("Workflow.start: Error received for itemId({}) after calling. statusCode={}", itemId, statusCode);
            }
        } catch (RestClientException exception) {
            log.error("Workflow.start: Error occurred for itemId({}) when calling. Error={}", itemId, ExceptionUtils.getStackTrace(exception));
           // throw new ItemCreationException("Error occurred while calling workflow service to progress item");
```

**File:** `src/main/resources/application.yml`:31-54

```yaml
  info:
    env:
      enabled: true
  metrics:
    tags:
      application: ${spring.application.name}
      drcategory: dr2
      apm: micrometer
    export:
      prometheus:
        enabled: true
        step: 60
    enable:
      jvm: true
      process: true
      system: true
    distribution:
      percentiles-histogram:
        http:
          server:
            requests: true
        all: true
      percentiles:
        all: 0, 0.5, 0.75, 0.95, 0.99, 1.0
```

**File:** `src/main/java/com/albertsons/meitem/controller/item/egw/EnrichmentGatewayController.java`:46-46

```java
    @Observed(name = "Performance.Track.Handler.observer")
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/observability/FailureSignals.java` (new file).*

```java
package com.albertsons.meitem.observability;

/**
 * Failure and progress signals that operators can alert on. Callers pass constant, low-cardinality dependency,
 * operation and job names. Implementations never throw into the caller.
 */
public interface FailureSignals {

    FailureSignals NOOP = new FailureSignals() {
        @Override
        public void dependencyFailure(String dependency, String operation, Throwable error) {
        }

        @Override
        public void operationOutcome(String operation, String outcome) {
        }

        @Override
        public void jobRun(String job, boolean succeeded) {
        }
    };

    /** Counter meitem.dependency.failures{dependency, operation, exception}. */
    void dependencyFailure(String dependency, String operation, Throwable error);

    /** Counter meitem.operation.outcomes{operation, outcome}. */
    void operationOutcome(String operation, String outcome);

    /** Counter meitem.job.runs{job, outcome} and gauge meitem.job.last.success{job} (epoch seconds). */
    void jobRun(String job, boolean succeeded);
}
```

Shared, technology-neutral contract for failure and progress signals with a NOOP default. Other classes inject it as an optional, non-final field that defaults to NOOP, so existing constructors and Mockito-injected tests keep working and no caller can fail because metrics are missing.

*Target `src/main/java/com/albertsons/meitem/observability/MicrometerFailureSignals.java` (new file).*

```java
package com.albertsons.meitem.observability;

import io.micrometer.core.instrument.Gauge;
import io.micrometer.core.instrument.MeterRegistry;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Component;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicLong;

@Slf4j
@Component
public class MicrometerFailureSignals implements FailureSignals {

    static final String UNKNOWN = "unknown";

    private final MeterRegistry registry;
    private final Map<String, AtomicLong> lastSuccessEpochSeconds = new ConcurrentHashMap<>();

    public MicrometerFailureSignals(MeterRegistry registry) {
        this.registry = registry;
    }

    @Override
    public void dependencyFailure(String dependency, String operation, Throwable error) {
        increment("meitem.dependency.failures",
                "dependency", dependency, "operation", operation, "exception", exceptionName(error));
    }

    @Override
    public void operationOutcome(String operation, String outcome) {
        increment("meitem.operation.outcomes", "operation", operation, "outcome", outcome);
    }

    @Override
    public void jobRun(String job, boolean succeeded) {
        String jobName = orUnknown(job);
        increment("meitem.job.runs", "job", jobName, "outcome", succeeded ? "success" : "failure");
        if (succeeded) {
            try {
                lastSuccessEpochSeconds.computeIfAbsent(jobName, this::registerLastSuccessGauge)
                        .set(TimeUnit.MILLISECONDS.toSeconds(registry.config().clock().wallTime()));
            } catch (RuntimeException e) {
                log.debug("Could not record the last success of job {}", jobName, e);
            }
        }
    }

    // Registered on the first success only: an absent series means "never succeeded since start".
    private AtomicLong registerLastSuccessGauge(String job) {
        AtomicLong holder = new AtomicLong();
        Gauge.builder("meitem.job.last.success", holder, AtomicLong::get)
                .description("Time of the last successful run in epoch seconds")
                .baseUnit("seconds")
                .tag("job", job)
                .register(registry);
        return holder;
    }

    private void increment(String name, String... tagKeysAndValues) {
        try {
            String[] tags = tagKeysAndValues.clone();
            for (int i = 1; i < tags.length; i += 2) {
                tags[i] = orUnknown(tags[i]);
            }
            registry.counter(name, tags).increment();
        } catch (RuntimeException e) {
            // A metrics problem must never break the business path that reports the failure.
            log.debug("Could not record {}", name, e);
        }
    }

    private static String exceptionName(Throwable error) {
        if (error == null) {
            return "none";
        }
        String simpleName = error.getClass().getSimpleName();
        return simpleName.isEmpty() ? error.getClass().getName() : simpleName;
    }

    private static String orUnknown(String value) {
        return value == null || value.isBlank() ? UNKNOWN : value;
    }
}
```

Micrometer implementation exported through the existing Prometheus endpoint: counters for dependency failures, operation outcomes and job runs, plus a per-job last-success gauge in epoch seconds that is registered on the first success. Tag values are the constants passed by callers and the exception simple class name, so cardinality stays bounded; blank values become unknown. Recording problems are swallowed and logged at debug so a metrics issue never changes the business outcome.

*Target `src/main/java/com/albertsons/meitem/observability/ScheduledJobSignalsAspect.java` (new file).*

```java
package com.albertsons.meitem.observability;

import org.aspectj.lang.ProceedingJoinPoint;
import org.aspectj.lang.annotation.Around;
import org.aspectj.lang.annotation.Aspect;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;
import org.springframework.util.ClassUtils;

/**
 * Records every @Scheduled run as a job run (success or failure) and its last-success time, so a job that stops
 * running or keeps failing becomes visible without changing the job classes. The exception is rethrown unchanged.
 */
@Aspect
@Component
public class ScheduledJobSignalsAspect {

    @Autowired(required = false)
    private FailureSignals failureSignals = FailureSignals.NOOP;

    private static final ThreadLocal<Boolean> RUN_SKIPPED = new ThreadLocal<>();

    /** Called by a scheduled-job ownership guard when this trigger skipped its work; the guard reports the skip itself. */
    public static void markCurrentRunSkipped() {
        RUN_SKIPPED.set(Boolean.TRUE);
    }

    @Around("@annotation(org.springframework.scheduling.annotation.Scheduled)")
    public Object recordScheduledRun(ProceedingJoinPoint joinPoint) throws Throwable {
        String job = ClassUtils.getUserClass(joinPoint.getTarget()).getSimpleName() + "." + joinPoint.getSignature().getName();
        RUN_SKIPPED.remove();
        try {
            Object result = joinPoint.proceed();
            // A skipped trigger is not a successful run, so the last-success gauge follows the instance that did the work.
            if (!Boolean.TRUE.equals(RUN_SKIPPED.get())) {
                failureSignals.jobRun(job, true);
            }
            return result;
        } catch (Throwable t) {
            failureSignals.jobRun(job, false);
            throw t;
        } finally {
            RUN_SKIPPED.remove();
        }
    }
}
```

Generic instrumentation for every @Scheduled method (today the two stale-lock jobs and the attribute status job): each run is counted as success or failure under the name SimpleClassName.method and successful runs refresh the last-success gauge. The aspect rethrows the original exception, so scheduling behavior is unchanged, and it needs no edit of the job classes. Merge guidance: owners of scheduled methods must not call jobRun for the same job themselves (the aspect already does); they report skipped or partial work through operationOutcome. An ownership guard that skips the work of a trigger calls markCurrentRunSkipped, and that run is not counted as a successful run, so the last-success gauge shows the instance that actually did the work. The lock maintenance endpoint calls the two stale-lock methods directly through the same proxy, so until the scheduling ownership change moves the schedule to separate entry methods, each manual call through that endpoint is also counted as a run of both stale-lock jobs and refreshes their last-success time.

*Target `src/main/java/com/albertsons/meitem/observability/KafkaProducerMetricsConfiguration.java` (new file).*

```java
package com.albertsons.meitem.observability;

import io.micrometer.core.instrument.MeterRegistry;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.beans.factory.config.BeanPostProcessor;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.kafka.core.MicrometerProducerListener;
import org.springframework.kafka.core.ProducerFactory;

/**
 * Binds Kafka producer client metrics (record errors, retries, request latency, buffer use) to Micrometer for every
 * ProducerFactory bean, including factories built by hand instead of by Spring Boot.
 */
@Configuration(proxyBeanMethods = false)
public class KafkaProducerMetricsConfiguration {

    @Bean
    public static BeanPostProcessor kafkaProducerMetricsPostProcessor(ObjectProvider<MeterRegistry> meterRegistry) {
        return new BeanPostProcessor() {
            @Override
            public Object postProcessAfterInitialization(Object bean, String beanName) {
                if (bean instanceof ProducerFactory<?, ?> producerFactory
                        && producerFactory.getListeners().stream().noneMatch(MicrometerProducerListener.class::isInstance)) {
                    meterRegistry.ifAvailable(registry -> bindMetrics(producerFactory, registry));
                }
                return bean;
            }
        };
    }

    @SuppressWarnings({"rawtypes", "unchecked"})
    static void bindMetrics(ProducerFactory producerFactory, MeterRegistry registry) {
        producerFactory.addListener(new MicrometerProducerListener(registry));
    }
}
```

The producer factory is built by hand, so Spring Boot's Kafka metrics customizer never applies to it. This post-processor adds Spring Kafka's MicrometerProducerListener to every ProducerFactory bean once, which exports the Kafka client producer metrics (record error and retry rates, request latency, buffer exhaustion) without editing the Kafka configuration class. Without a MeterRegistry it leaves the factory untouched. Kafka health is not added to readiness: each region has its own cluster and a Kafka outage must not withdraw serving capacity.

*Target `src/main/resources/application.yml`:282-302.*

```yaml
logging:
  pattern:
    console: "{\"timestamp\":\"%d{ISO8601}\",\"level\":\"%level\",\"trace_id\":\"%X{trace_id}\",\"span_id\":\"%X{span_id}\",\"trace_flags\":\"%X{trace_flags}\",\"parentspanid\":\"%X{span_id}\",\"message\":\"%m\"}%n"
```

The JSON console pattern has no level field, so an ERROR line cannot be told apart from an INFO line and no log-based alert on level is possible. The pattern gains a level field and is otherwise unchanged. Merge guidance: the logging block is owned by the logging clean-up work; this edit changes only the console pattern, and the regional telemetry change later adds a region field to the same line, so keep both additions in one pattern.

**Notes:** A job guard that skips work without marking the run as skipped is counted as a successful run, so alert on the work-specific outcome for skipped triggers. Scheduled methods called through the lock-removal endpoint are counted as runs too. Undo by removing the observability classes; callers fall back to a no-op implementation.

**MSFT Reference:** [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy)

### Resource Management / Memory Bounds

#### P1-011: Large uploads and downloads are materialized in memory as byte arrays, in-memory workbooks and buffered request bodies

**Priority: P1 - High Priority Resiliency**

**Resiliency Related:** Yes

**Issue:** Large uploads and downloads are held in memory as byte arrays, in-memory workbooks, and buffered request bodies, under 100MB and 5000MB multipart defaults.

**What does this solve:** Lowers peak heap per request on the digital-asset path and on every scanned request, so a burst of large transfers is less likely to exhaust heap and remove a pod.

**Resiliency Impact:** When traffic shifts from a failed region, concurrent large transfers hold several copies of each payload in heap and can exhaust it, killing pods exactly when the surviving region must absorb load.

**Recommended Fix:** Encode the digital-asset data URI while reading into one pre-sized buffer and decode the cached request body once; once agreed, stream the invalid-GTIN download, add optional inline-asset and scanned-body limits, and state multipart limits as explicit deployment values.

**File:** `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:78-85

```java
    public ResponseEntity<Object> getDigitalAsset(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest) {
        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);
        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);
        boolean blobExistsCheck = blobClient.exists();
        if (ObjectUtils.isNotEmpty(blobClient) && blobExistsCheck) {
            try (InputStream inputStream = blobClient.openInputStream()) {
                byte[] imageBytes = StreamUtils.copyToByteArray(inputStream);
                String base64Image = Base64.getEncoder().encodeToString(imageBytes);
```

**File:** `src/main/java/com/albertsons/meitem/service/file/v3Upload/impl/FileServiceImplV3.java`:93-97

```java
    private byte[] downloadFileFromBlob(String fileName) {
        BlobClient blob = blobUtil.getBlobContainerClient().getBlobClient(fileName);
        ByteArrayOutputStream outputStream = new ByteArrayOutputStream();
        blob.download(outputStream);
        return outputStream.toByteArray();
```

**File:** `src/main/java/com/albertsons/meitem/validation/FileValidation.java`:336-337

```java
            case "xls" -> new HSSFWorkbook(multipartFile.getInputStream());
            case "xlsx" -> new XSSFWorkbook(multipartFile.getInputStream());
```

**File:** `src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java`:29-79

```java
@Component
@Order(Ordered.HIGHEST_PRECEDENCE)
@Slf4j
public class MaliciousContentFilter implements Filter {

    // Define patterns for identifying malicious content
    private static final Pattern SQL_INJECTION_PATTERN = Pattern.compile("(?i)(\\.([';]+|--|\\bOR\\b|\\bAND\\b)|=\\s*['\"].*['\"])");
    private static final Pattern XSS_PATTERN = Pattern.compile(
            "(?i)<script[^>]*>|</script>|\\b(?:on\\w+|src|href|style)=['\"][^'\"]*['\"]",
            Pattern.CASE_INSENSITIVE
    );
    @Override
    public void init(FilterConfig filterConfig) throws ServletException {
    }
    private final Logger logger = ESAPI.getLogger(MaliciousContentFilter.class);
    @Override
    public void doFilter(ServletRequest request, ServletResponse response,
                         FilterChain chain)
            throws IOException, ServletException {

        HttpServletRequest httpServletRequest = (HttpServletRequest) request;
        HttpServletResponse httpServletResponse = (HttpServletResponse) response;

        CacheableStreamHttpServletRequest wrappedRequest = new CacheableStreamHttpServletRequest(httpServletRequest);
        ContentCachingResponseWrapper responseWrapper = new ContentCachingResponseWrapper(httpServletResponse);
        String contentType = StringUtils.isNotEmpty(httpServletRequest.getContentType()) ? httpServletRequest.getContentType() : "";
        if (HttpMethod.GET.name().equalsIgnoreCase(httpServletRequest.getMethod()) ) {
            chain.doFilter(new RequestWrapper(httpServletRequest), response);
            return;
        }
        // Check if the request is for the Togglz console
        else if(httpServletRequest.getRequestURI().contains(GlobalConstants.TOGGLZ_EDIT_URL_PATTERN)){
            chain.doFilter(request, response);
            log.info("Inside of  {}" , GlobalConstants.TOGGLZ_EDIT_URL_PATTERN);
            return;
        }
        // Check if the request method is POST or PUT (or any method where a request body is expected)
        else if (HttpMethod.POST.name().equalsIgnoreCase(httpServletRequest.getMethod()) || "PUT".equalsIgnoreCase(
                httpServletRequest.getMethod())) {
            if (!contentType.contains(MediaType.MULTIPART_FORM_DATA_VALUE)) {
                String requestBody = IOUtils.toString(wrappedRequest.getInputStream(), wrappedRequest.getCharacterEncoding());
                logger.info(Logger.EVENT_SUCCESS, String.format("Request Body: %s", requestBody));
                if (containsXSS1(requestBody)) {
                    log.info("Malicious content detected: Cross-Site Scripting (XSS)");
                    // Reject the request with a 400 Bad Request response
                    ((HttpServletResponse) response).sendError(HttpServletResponse.SC_BAD_REQUEST,
                            "Malicious content detected: Cross-Site Scripting (XSS)");
                    return;
                }
                // Check for SQL injection
                if (containsSQLInjection(requestBody)) {
```

**File:** `src/main/resources/application.yml`:103-105

```yaml
    multipart:
      max-file-size: ${GLOBAL_MAX_FILE_SIZE:100MB}
      max-request-size: ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB}
```

**File:** `src/main/java/com/albertsons/meitem/controller/item/ItemController.java`:356-356

```java
            byte[] data = reportStream.readAllBytes();
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:78-85.*

```java
import com.azure.storage.blob.specialized.BlobInputStream;
import java.io.ByteArrayOutputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

    // Largest array the JVM can allocate; only used to size the buffer, not a tunable limit.
    private static final int MAX_ARRAY_SIZE = Integer.MAX_VALUE - 8;

    @Override
    public ResponseEntity<Object> getDigitalAsset(DigitalAssetsMetaDataRequest digitalAssetsMetaDataRequest) {
        String uniqueFileName = getUniqueFileName(digitalAssetsMetaDataRequest);
        BlobClient blobClient = getBlobContainerClient().getBlobClient(uniqueFileName);
        boolean blobExistsCheck = blobClient.exists();
        if (ObjectUtils.isNotEmpty(blobClient) && blobExistsCheck) {
            try (BlobInputStream inputStream = blobClient.openInputStream()) {
                String imageExtension = ObjectUtils.isNotEmpty(digitalAssetsMetaDataRequest.getFileName()) ? digitalAssetsMetaDataRequest.getFileName().substring(digitalAssetsMetaDataRequest.getFileName().lastIndexOf(".") + 1) : GlobalConstants.EMPTY;
                return ResponseEntity.ok().body(toDataUri(inputStream, inputStream.getProperties().getBlobSize(), imageExtension));
            } catch (IOException ioException) {
                log.error("Error while fetching from Storage Blob." + ioException);
                throw new DigitalAssetsMetaDataException(GlobalConstants.DIGITAL_ASSETS_GET_ERROR);
            }
        }
        return ResponseEntity.ok().body(GlobalConstants.NO_DATA_FOUND);
    }

    // Encodes while reading into one buffer sized for the final text, instead of holding the raw bytes, the Base64 text and builder copies at once.
    static String toDataUri(InputStream content, long contentLength, String imageExtension) throws IOException {
        byte[] prefix = ("data:image/" + imageExtension + ";base64,").getBytes(StandardCharsets.UTF_8);
        long encodedLength = prefix.length + 4 * ((contentLength + 2) / 3);
        ByteArrayOutputStream text = new ByteArrayOutputStream((int) Math.min(encodedLength, MAX_ARRAY_SIZE));
        text.write(prefix);
        try (OutputStream base64 = Base64.getEncoder().wrap(text)) {
            content.transferTo(base64);
        }
        return text.toString(StandardCharsets.UTF_8);
    }
```

The response body is the same data URI string, but it is built while reading: the stream is Base64-encoded straight into one buffer sized from the blob length, and that buffer becomes the string. Peak heap per request drops from the raw bytes plus the encoded text plus the builder copies (about six times the file size) to about three times. The response shape stays a Base64 string, as API clients expect.

*Target `src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java`:78-85.*

```java
import org.springframework.util.unit.DataSize;

    // Unset keeps today's behavior: assets of any size are returned inline.
    @Value("${meitem.blob.max-inline-asset-size:}")
    String maxInlineAssetSize;

    // getDigitalAsset, inside the try block before encoding:
                long blobSize = inputStream.getProperties().getBlobSize();
                if (StringUtils.isNotBlank(maxInlineAssetSize) && blobSize > DataSize.parse(maxInlineAssetSize.trim()).toBytes()) {
                    log.warn("Digital asset {} is {} bytes, above the inline limit", StringUtils.normalizeSpace(uniqueFileName), blobSize);
                    throw new DigitalAssetsMetaDataException(GlobalConstants.DIGITAL_ASSETS_GET_ERROR);
                }
                return ResponseEntity.ok().body(toDataUri(inputStream, blobSize, imageExtension));
```

Optional limit for assets returned inline: when meitem.blob.max-inline-asset-size is set (for example through MEITEM_BLOB_MAX_INLINE_ASSET_SIZE), a larger asset is rejected with the existing digital-asset error before it is read. Unset keeps today's behavior.

*Target `src/main/java/com/albertsons/meitem/service/file/v3Upload/impl/FileServiceImplV3.java`:93-97.*

```java
// Imports: add these two; remove java.io.ByteArrayOutputStream and org.springframework.core.io.ByteArrayResource, which nothing else uses.
import com.azure.storage.blob.specialized.BlobInputStream;
import org.springframework.core.io.InputStreamResource;

    @Override
    public ResponseEntity<Resource> downloadInvalidGtinDataAsExcel(String fileName) {
        BlobClient blob = blobUtil.getBlobContainerClient().getBlobClient(fileName);
        BlobInputStream content = blob.openInputStream();
        HttpHeaders headers = new HttpHeaders();
        headers.add(HttpHeaders.CONTENT_DISPOSITION, "attachment; filename=\"" + fileName + "\"");
        // A plain InputStreamResource is written once and gets no Range handling, so the length is set here instead of being read from the body.
        return ResponseEntity.ok().contentType(MediaType.APPLICATION_OCTET_STREAM)
                .headers(headers)
                .contentLength(content.getProperties().getBlobSize())
                .body(new InputStreamResource(content));
    }

    // The private downloadFileFromBlob(String) helper is deleted; this method was its only caller.
```

The invalid-GTIN file is streamed from Blob Storage to the response instead of being copied into a byte array first, and the private byte-array helper is deleted. The body is a plain InputStreamResource and the blob length is set as Content-Length, so status, content type, disposition and length headers match today and the stream is read exactly once. A missing file still fails before the response starts. Two outcomes change: a storage failure after the first bytes ends a 200 transfer early instead of reaching the error handler with an error status, and a Range request receives the whole file instead of partial content.

*No code proposed; requires either a rewrite of the workbook validators on the POI event API or an agreed streaming reader library, and whether xls uploads stay supported.*

*Target `src/main/java/com/albertsons/meitem/utils/CacheableStreamHttpServletRequest.java`.*

```java
import org.apache.commons.io.Charsets;

    /** Returns the cached body decoded with the request's character encoding, or the platform default when none is declared. */
    public String getCachedBodyAsString() throws IOException {
        getInputStream();
        return new String(rawData, Charsets.toCharset(getCharacterEncoding()));
    }
```

Adds a method that decodes the already cached body bytes once, with the same charset resolution as the reader-based decoding used today.

*Target `src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java`:29-79.*

```java
            if (!contentType.contains(MediaType.MULTIPART_FORM_DATA_VALUE)) {
                // Decode the cached body once instead of copying it again through a growing reader buffer.
                String requestBody = wrappedRequest.getCachedBodyAsString();
                logger.info(Logger.EVENT_SUCCESS, String.format("Request Body: %s", requestBody));
                if (containsXSS1(requestBody)) {
                    log.info("Malicious content detected: Cross-Site Scripting (XSS)");
                    // Reject the request with a 400 Bad Request response
                    ((HttpServletResponse) response).sendError(HttpServletResponse.SC_BAD_REQUEST,
                            "Malicious content detected: Cross-Site Scripting (XSS)");
                    return;
                }
                // Check for SQL injection
                if (containsSQLInjection(requestBody)) {
                    log.info("Malicious content detected: SQL injection");
                    // Reject the request with a 400 Bad Request response
                    ((HttpServletResponse) response).sendError(HttpServletResponse.SC_BAD_REQUEST,
                            "Malicious content detected: SQL injection");
                    return;
                }
            }
```

The filter scans the same text but gets it by decoding the cached bytes once, instead of copying them through a growing reader buffer; this removes several transient copies per scanned request. The body log statement and both checks are unchanged.

*Target `src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java`:29-79.*

```java
// MaliciousContentFilter.java
import org.springframework.beans.factory.annotation.Value;
import org.springframework.util.unit.DataSize;

    // Unset keeps today's behavior: bodies of any size are read and scanned.
    @Value("${meitem.blob.max-scanned-request-body:}")
    private String maxScannedRequestBody;

    // doFilter, first statements inside the non-multipart branch:
                Long maxBodyBytes = StringUtils.isBlank(maxScannedRequestBody) ? null : DataSize.parse(maxScannedRequestBody.trim()).toBytes();
                if (maxBodyBytes != null && (httpServletRequest.getContentLengthLong() > maxBodyBytes
                        || !wrappedRequest.cacheBodyWithin(maxBodyBytes))) {
                    log.info("Request body above the scanning limit");
                    ((HttpServletResponse) response).sendError(HttpServletResponse.SC_REQUEST_ENTITY_TOO_LARGE, "Request body too large");
                    return;
                }

// CacheableStreamHttpServletRequest.java
import org.apache.commons.io.input.BoundedInputStream;

    /** Reads at most maxBytes + 1 bytes of the body; returns false when the body is larger than maxBytes. */
    public boolean cacheBodyWithin(long maxBytes) throws IOException {
        if (rawData == null) {
            rawData = IOUtils.toByteArray(new BoundedInputStream(this.request.getInputStream(), maxBytes + 1));
            servletStream.stream = new ByteArrayInputStream(rawData);
        }
        return rawData.length <= maxBytes;
    }
```

Optional limit for scanned request bodies: when meitem.blob.max-scanned-request-body is set, a body whose declared length is larger is rejected with 413 before it is read, and a body without a declared length is read only up to the limit plus one byte. Unset keeps today's behavior.

*Target `src/main/resources/application.yml`:103-105.*

```yaml
spring:
  servlet:
    multipart:
      # Deployment supplies both limits; they are product decisions and have no built-in default.
      max-file-size: ${GLOBAL_MAX_FILE_SIZE}
      max-request-size: ${GLOBAL_MAX_FILE_REQUEST_SIZE}
```

The multipart limits become a deployment contract without built-in defaults, so every environment states the per-file and per-request limits explicitly instead of inheriting 100MB and 5000MB. Startup fails when a value is missing.

*No code proposed; requires what the audit log records for file-download responses and whether the report object may carry its bytes directly.*

**Notes:** Streaming the invalid-GTIN download turns a storage failure after the first byte into an aborted 200 transfer and serves the whole file for Range requests, so that edit needs agreement on both outcomes. Undo by reverting the encoding and decoding edits; no configuration is involved.

**MSFT Reference:** [AKS resource management best practices](https://learn.microsoft.com/azure/aks/developer-best-practices-resource-management)

## P2 — Improvement / Best Practice (2)

### Observability

#### P2-001: Telemetry has no region identity, MongoDB command metrics or propagated correlation

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** Metrics and logs carry no region identity, the MongoDB clients record no command or pool metrics, and no correlation header is propagated outbound.

**What does this solve:** Incidents and slow MongoDB operations can be attributed to a region, operation, and request, and post-failover checks can compare regions directly.

**Resiliency Impact:** With both regions active, an incident cannot be attributed to the serving region and slow database operations cannot be tied to a region or request, so failover decisions rely on guesswork.

**Recommended Fix:** Add a region common tag only when the deployment sets the region, put the region in the console log pattern, attach Spring Boot's MongoDB command and pool metrics listeners to both clients, and, once partners agree, copy the trace id into an outbound header.

**File:** `src/main/resources/application.yml`:35-38

```yaml
    tags:
      application: ${spring.application.name}
      drcategory: dr2
      apm: micrometer
```

**File:** `src/main/resources/application.yml`:282-302

```yaml
logging:
  pattern:
    console: "{\"timestamp\":\"%d{ISO8601}\",\"trace_id\":\"%X{trace_id}\",\"span_id\":\"%X{span_id}\",\"trace_flags\":\"%X{trace_flags}\",\"parentspanid\":\"%X{span_id}\",\"message\":\"%m\"}%n"
  level:
    org:
      springframework:
        web: DEBUG
        data:
          mongodb:
            core:
              MongoTemplate: DEBUG
    com:
      albertsons:
        meitem:
          interceptor: DEBUG
          aspect: DEBUG
          service:
            bulkitemupload: DEBUG
          controller:
            item:
              bulkupload: DEBUG
```

**File:** `src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java`:52-66

```java
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) throws Exception {
        // Capture start time of API call
        request.setAttribute("startTime", System.currentTimeMillis());

        // Set traceId
            Optional.ofNullable(Span.current().getSpanContext().getTraceId()).ifPresent(traceId -> {
                synchronized (requestContextThreadLocal) {
                    Map<String, Object> requestContextMap = requestContextThreadLocal.get();
                    requestContextMap.put("traceId", traceId);

                    log.info("traceId:{}", traceId);
                }
            });
        extractAndStoreAuthRoleAndVendorNumber(request);
        return true;
```

**File:** `src/main/java/com/albertsons/meitem/configuration/MongoConfig.java`:51-56

```java
    @Primary
    @Bean
    public MongoClient mongoClient() {
        String connectionString = urlPrefix + username + ":" + password + "@" + mongoDbHost;
        return MongoClients.create(new ConnectionString(connectionString));
    }
```

**File:** `src/main/java/com/albertsons/meitem/utils/DCATUtil.java`:97-106

```java
    private HttpHeaders setHeaders(String token){
        String contentType = "application/vnd.safeway.config.master.product.v1+json";
        HttpHeaders headers = new HttpHeaders();
        Map<String, String> dcatAPIMHeaders = apimConfig.getApimApiHeader();
        String bearerToken= "Bearer "+token;
        headers.set("Authorization", bearerToken);
        headers.set("Ocp-Apim-Subscription-Key", dcatAPIMHeaders.get("Ocp-Apim-Subscription-Key"));
        headers.set("Content-Type", contentType);
        headers.set("Client-ID", dcatAPIMHeaders.get("Client-ID"));
        return headers;
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/observability/RegionMetricsConfiguration.java` (new file).*

```java
package com.albertsons.meitem.observability;

import com.albertsons.meitem.region.RegionIdentity;
import io.micrometer.core.instrument.MeterRegistry;
import org.springframework.boot.actuate.autoconfigure.metrics.MeterRegistryCustomizer;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration(proxyBeanMethods = false)
public class RegionMetricsConfiguration {

    /** Adds a region tag to every meter only when the deployment sets a region; never a blank tag. */
    @Bean
    public MeterRegistryCustomizer<MeterRegistry> regionCommonTag(RegionIdentity regionIdentity) {
        return registry -> regionIdentity.regionId()
                .ifPresent(region -> registry.config().commonTags("region", region));
    }
}
```

Adds a region common tag to every meter through a meter registry customizer, using the shared region identity. When the deployment sets no region the customizer does nothing, so meters keep today's tags and never carry a blank region.

*Target `src/main/resources/application.yml`:282-302.*

```yaml
logging:
  pattern:
    console: "{\"timestamp\":\"%d{ISO8601}\",\"level\":\"%level\",\"region\":\"${meitem.region.id:}\",\"trace_id\":\"%X{trace_id}\",\"span_id\":\"%X{span_id}\",\"trace_flags\":\"%X{trace_flags}\",\"parentspanid\":\"%X{span_id}\",\"message\":\"%m\"}%n"
```

Adds a region field to the JSON console log line, resolved by Spring from meitem.region.id when logging starts. Because the value is part of the pattern rather than the request MDC, every log line carries it, including scheduled jobs, async workers and the change stream, and no new servlet filter or request interceptor edit is needed. The field is empty while the region is unset. Merge guidance: this is the same line that gained the level field in the failure-signals change; keep the level field and keep any edits of the logging clean-up work.

*Target `src/main/java/com/albertsons/meitem/observability/MongoClientMetrics.java` (new file).*

```java
package com.albertsons.meitem.observability;

import com.mongodb.MongoClientSettings;
import io.micrometer.core.instrument.binder.mongodb.MongoMetricsCommandListener;
import io.micrometer.core.instrument.binder.mongodb.MongoMetricsConnectionPoolListener;
import org.springframework.beans.factory.ObjectProvider;

/** Adds Spring Boot's MongoDB command and connection-pool metrics listeners to a hand-built client. */
public final class MongoClientMetrics {

    private MongoClientMetrics() {
    }

    public static MongoClientSettings.Builder apply(MongoClientSettings.Builder builder,
                                                    ObjectProvider<MongoMetricsCommandListener> commandListener,
                                                    ObjectProvider<MongoMetricsConnectionPoolListener> poolListener) {
        commandListener.ifAvailable(builder::addCommandListener);
        poolListener.ifAvailable(listener ->
                builder.applyToConnectionPoolSettings(pool -> pool.addConnectionPoolListener(listener)));
        return builder;
    }
}
```

Small helper that adds Spring Boot's MongoDB command and connection-pool metrics listeners to a hand-built client settings builder. Spring Boot creates these listener beans only when metrics are enabled, so the helper changes nothing when they are absent.

*Target `src/main/java/com/albertsons/meitem/configuration/MongoConfig.java`:51-56.*

```java
import com.albertsons.meitem.observability.MongoClientMetrics;
import com.mongodb.MongoClientSettings;
import io.micrometer.core.instrument.binder.mongodb.MongoMetricsCommandListener;
import io.micrometer.core.instrument.binder.mongodb.MongoMetricsConnectionPoolListener;
import org.springframework.beans.factory.ObjectProvider;

    // Spring Boot's MongoDB metrics listeners; absent when metrics are disabled, which keeps today's client.
    @Autowired
    ObjectProvider<MongoMetricsCommandListener> mongoCommandMetrics;

    @Autowired
    ObjectProvider<MongoMetricsConnectionPoolListener> mongoPoolMetrics;

    @Primary
    @Bean
    public MongoClient mongoClient() {
        return MongoClients.create(mongoClientSettings());
    }

    MongoClientSettings mongoClientSettings() {
        String connectionString = urlPrefix + username + ":" + password + "@" + mongoDbHost;
        MongoClientSettings.Builder builder = MongoClientSettings.builder()
                .applyConnectionString(new ConnectionString(connectionString));
        return MongoClientMetrics.apply(builder, mongoCommandMetrics, mongoPoolMetrics).build();
    }
```

The primary business client is built from the same connection string as today, through MongoClientSettings, which is what MongoClients.create(ConnectionString) does internally, so pool, timeout and read/write settings stay the same; the only addition is the command and pool metrics listeners (mongodb.driver.commands timer, mongodb.driver.pool.* gauges). Only mongoClient() and the two new fields change; no other edit touches this class, and mongoTemplate, the database factory and the transaction manager stay exactly as they are.

*Target `src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java`:48-65.*

```java
import com.albertsons.meitem.observability.MongoClientMetrics;
import com.mongodb.MongoClientSettings;
import io.micrometer.core.instrument.binder.mongodb.MongoMetricsCommandListener;
import io.micrometer.core.instrument.binder.mongodb.MongoMetricsConnectionPoolListener;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.beans.factory.annotation.Autowired;

    @Autowired
    ObjectProvider<MongoMetricsCommandListener> mongoCommandMetrics;

    @Autowired
    ObjectProvider<MongoMetricsConnectionPoolListener> mongoPoolMetrics;

    @Bean(name = "mongoClientSecondary")
    public MongoClient mongoClientSecondary() {
        return MongoClients.create(mongoClientSecondarySettings());
    }

    MongoClientSettings mongoClientSecondarySettings() {
        StringBuilder connectionStringBuilder = new StringBuilder();
        connectionStringBuilder.append(urlPrefix).append(username).append(":").append(password).append("@").append(mongoDbHost);
        String connectionString = connectionStringBuilder.toString();
        MongoClientSettings.Builder builder = MongoClientSettings.builder()
                .applyConnectionString(new ConnectionString(connectionString));
        return MongoClientMetrics.apply(builder, mongoCommandMetrics, mongoPoolMetrics).build();
    }
```

Same metrics listeners for the secondary configuration and audit client; the connection string is still built exactly as today. The pool metrics carry the driver cluster id tag, so the two clients stay distinguishable.

*Target `src/main/java/com/albertsons/meitem/observability/OutboundCorrelationConfiguration.java` (new file).*

```java
package com.albertsons.meitem.observability;

import org.slf4j.MDC;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.beans.factory.config.BeanPostProcessor;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.client.ClientHttpRequestInterceptor;
import org.springframework.util.StringUtils;
import org.springframework.web.client.RestTemplate;
import org.springframework.web.reactive.function.client.ClientRequest;
import org.springframework.web.reactive.function.client.ExchangeFilterFunction;
import org.springframework.web.reactive.function.client.WebClient;

/**
 * Copies the current trace id (MDC key trace_id, set by the tracing agent) into an outbound request header on every
 * RestTemplate and WebClient bean. Off while meitem.observability.correlation-header is blank.
 */
@Configuration(proxyBeanMethods = false)
public class OutboundCorrelationConfiguration {

    static final String TRACE_ID_MDC_KEY = "trace_id";

    @Bean
    public static BeanPostProcessor outboundCorrelationPostProcessor(
            @Value("${meitem.observability.correlation-header:}") String headerName) {
        return new BeanPostProcessor() {
            @Override
            public Object postProcessAfterInitialization(Object bean, String beanName) {
                if (!StringUtils.hasText(headerName)) {
                    return bean;
                }
                if (bean instanceof RestTemplate restTemplate) {
                    restTemplate.getInterceptors().add(restTemplateInterceptor(headerName));
                    return restTemplate;
                }
                if (bean instanceof WebClient webClient) {
                    return webClient.mutate().filter(webClientFilter(headerName)).build();
                }
                return bean;
            }
        };
    }

    static ClientHttpRequestInterceptor restTemplateInterceptor(String headerName) {
        return (request, body, execution) -> {
            String traceId = MDC.get(TRACE_ID_MDC_KEY);
            if (StringUtils.hasText(traceId) && !request.getHeaders().containsKey(headerName)) {
                request.getHeaders().set(headerName, traceId);
            }
            return execution.execute(request, body);
        };
    }

    static ExchangeFilterFunction webClientFilter(String headerName) {
        return (request, next) -> {
            String traceId = MDC.get(TRACE_ID_MDC_KEY);
            if (!StringUtils.hasText(traceId) || request.headers().containsKey(headerName)) {
                return next.exchange(request);
            }
            return next.exchange(ClientRequest.from(request).header(headerName, traceId).build());
        };
    }
}
```

Copies the current trace id from the logging MDC into a configurable outbound header on every RestTemplate and WebClient bean, so a partner call can be tied to the request that caused it. It does nothing while the header name is blank, does not overwrite a header the caller already set, and skips requests without a trace id. Clients created per call with new RestTemplate() are not covered. The header changes what partner services receive, so it ships only after the partner owners agree on its name and use.

*Target `src/main/resources/application.yml`.*

```yaml
meitem:
  observability:
    correlation-header: ${MEITEM_OBSERVABILITY_CORRELATION_HEADER:}
```

Deployment value for the outbound correlation header name; blank keeps outbound requests exactly as today. Add it under the existing meitem mapping.

**Notes:** A platform-added Prometheus label named region would collide with the application tag, so check label handling in the scrape configuration. Command metrics add one timer series per command, collection, server, and status, and inherit the global percentile histogram setting. Undo by unsetting `MEITEM_REGION_ID` and reverting the pattern and client methods.

**MSFT Reference:** [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy)

### Testing / Failure Verification

#### P2-002: Timeout, health-transition, shutdown, Atlas election and cross-cluster Kafka behavior is untested

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** Yes

**Issue:** No test exercises timeouts, readiness transitions, shutdown, Atlas elections, or cross-cluster Kafka behavior, and the publisher's failure path has no assertion.

**What does this solve:** The publisher, MongoDB client, and readiness code paths gain regression tests, and slow-dependency, probe-transition, and drain tests give the timeout and shutdown fixes a reusable harness.

**Resiliency Impact:** Timeouts, readiness on MongoDB loss, drain on termination, publication failure, and event identity under replay are unverified, so changes can regress them unnoticed and active-active recovery cannot be demonstrated.

**Recommended Fix:** Add a stalling local HTTP server harness, a narrow actuator application that drives liveness and readiness through outages and context close, a graceful-shutdown test, a publisher failure assertion, and container suites for MongoDB and Kafka, and return the publisher to coverage.

**File:** `src/test/java/com/albertsons/meitem/service/kafka/KafkaPublishServiceTest.java`:53-61

```java
    void testSendMessage_KafkaTemplateReturnsFailure() {
        // Setup
        // Configure KafkaTemplate.send(...).
        final CompletableFuture<SendResult<String, String>> sendResultCompletableFuture = CompletableFuture.failedFuture(
            new Exception("message"));
        when(mockKafkaTemplate.send("topic", "message")).thenReturn(sendResultCompletableFuture);

        // Run the test
        kafkaPublishServiceUnderTest.sendMessage("message");
```

**File:** `src/test/java/com/albertsons/meitem/service/ItemEventServiceImplTest.java`:715-716

```java
        MockResponse mockedResponse = new MockResponse().setResponseCode(HttpStatus.OK.value());
        mockServer.enqueue(mockedResponse);
```

**File:** `src/test/java/com/albertsons/meitem/controller/item/HealthCheckControllerTest.java`:32-39

```java
@ExtendWith(MockitoExtension.class)
class HealthCheckControllerTest {

    @InjectMocks
    private HealthCheckController healthCheckController;

    @Mock
    private DataSource dataSource;
```

**File:** `src/test/java/com/albertsons/meitem/service/ItemSpotlightDashboardServiceImplTest.java`:49-49

```java
@SpringBootTest
```

**File:** `src/test/java/com/albertsons/meitem/configuration/TestKafkaConfig.java`:12-27

```java
@TestConfiguration
public class TestKafkaConfig {

    @Autowired
    private EmbeddedKafkaBroker embeddedKafkaBroker;

    @Bean
    public ProducerFactory<String, String> producerFactory() {
        return new DefaultKafkaProducerFactory<>(KafkaTestUtils.producerProps(embeddedKafkaBroker));
    }

    @Bean
    public KafkaTemplate<String, String> kafkaTemplate() {
        KafkaTemplate<String, String> kafkaTemplate = new KafkaTemplate<>(producerFactory());
        kafkaTemplate.setDefaultTopic("test-topic");
        return kafkaTemplate;
```

**File:** `build.gradle`:140-140

```groovy
                              'com/albertsons/meitem/service/kafka/KafkaPublishService.class',
```

**File:** `src/test/java/com/albertsons/meitem/configuration/TestMongoConfig.java`:4-9

```java
import de.flapdoodle.embed.mongo.MongodExecutable;
import de.flapdoodle.embed.mongo.MongodStarter;
import de.flapdoodle.embed.mongo.config.ImmutableMongodConfig;
import de.flapdoodle.embed.mongo.config.MongodConfig;
import de.flapdoodle.embed.mongo.config.Net;
import de.flapdoodle.embed.mongo.distribution.Version;
```

**Fix:**

*Target `build.gradle`:140-140.*

```groovy
jacocoTestReport {
    reports {
        xml.enabled true
        csv.enabled false
        html.destination file("${buildDir}/reports/jacoco/html")
    }
    afterEvaluate {
        classDirectories.setFrom(classDirectories.files.collect {
            fileTree(dir: it,
                    exclude: ['com/albertsons/meitem/dto/**',
                              'com/albertsons/meitem/model/**',
                              'com/albertsons/meitem/request/**',
                              'com/albertsons/meitem/response/**',
                              'com/albertsons/meitem/enums/**',
                              'com/albertsons/meitem/clients/response/**',
                              'com/albertsons/meitem/clients/request/**',
                              'com/albertsons/meitem/repository/mongo/**',
                              'com/albertsons/meitem/aspect/**',
                              'com/albertsons/meitem/constants/**',
                              'com/albertsons/meitem/configuration/**',
                              'com/albertsons/meitem/clients/constants/**',
                              'com/albertsons/meitem/mapstruct/**',
                              'com/albertsons/meitem/exception/**',
                              'com/albertsons/meitem/document/**',
                              'com/albertsons/meitem/features/**',
                              'com/albertsons/meitem/MeitemApplication.class'
                    ])
        })
    }
    executionData.from('build/jacoco/test.exec')
}

sonarqube {
    properties {
        property "sonar.jacoco.reportPaths", "${project.buildDir}/jacoco/test.exec"
        property "sonar.coverage.jacoco.xmlReportPaths", "build/reports/jacoco/test/jacocoTestReport.xml"
        // Increased memory allocation to 8GB
        property "sonar.gradle.jvmArgs", "-Xmx8192m"
        property 'sonar.exclusions', [
                "**/test/**", "**/generated/**", "**/build/**",
                "**/com/albertsons/meitem/dto/**/*.java",
                "**/com/albertsons/meitem/model/**/*.java",
                "**/com/albertsons/meitem/request/**/*.java",
                "**/com/albertsons/meitem/response/**/*.java",
                "**/com/albertsons/meitem/enums/**/*.java",
                "**/com/albertsons/meitem/aspect/**/*.java",
                "**/com/albertsons/meitem/MeitemApplication.java",
                "**/com/albertsons/meitem/configuration/**/*.java",
                "**/com/albertsons/meitem/constants/**/*.java",
                "**/com/albertsons/meitem/mapstruct/**/*.java",
                "**/com/albertsons/meitem/exception/**/*.java",
                "**/com/albertsons/meitem/document/**",
                "**/com/albertsons/meitem/features/**/*.java",
                "**/com/albertsons/meitem/clients/response/**/*.java",
                "**/com/albertsons/meitem/clients/request/**/*.java",
                "**/com/albertsons/meitem/repository/mongo/**/*.java",
                "**/com/albertsons/meitem/repository/itemV2/ItemMongoRepositoryV2.java",
                "**/com/albertsons/meitem/repository/itemV2/SmicDataRepositoryV2.java",
                "**/com/albertsons/meitem/utils/AttributeMapperConstants.java",
                "**/com/albertsons/meitem/utils/LocalDateToDateUTCConverter.java",
                "**/com/albertsons/meitem/service/mongo/orgmas/ItemInternalMasterDataResponse.java",
                "**/com/albertsons/meitem/service/mongo/orgmas/AdditionalNutrientTypesResponse.java",

                "**/com/albertsons/meitem/clients/constants/UserAction.java"
        ].join(',')
    }
}
```

Removes KafkaPublishService from the JaCoCo class exclusions and from the Sonar exclusions, so the publisher's tests (including the failure path) count toward coverage and a coverage drop on the publisher is visible. Every other exclusion stays as it is. Runtime behavior does not change.

*Target `build.gradle`:140-140.*

```groovy
dependencies {
    // Versions come from the Spring Boot dependency management (it imports the Testcontainers BOM).
    testImplementation 'org.testcontainers:junit-jupiter'
    testImplementation 'org.testcontainers:mongodb'
    testImplementation 'org.testcontainers:kafka'
}

tasks.named('test') {
    useJUnitPlatform {
        excludeTags 'container'
    }
}

// Failover and recovery cases that start MongoDB and Kafka containers; they need Docker and the two image names.
tasks.register('containerTest', Test) {
    description = 'Runs the container-based failover and recovery tests.'
    group = 'verification'
    testClassesDirs = sourceSets.test.output.classesDirs
    classpath = sourceSets.test.runtimeClasspath
    useJUnitPlatform {
        includeTags 'container'
    }
    systemProperty 'meitem.test.mongo-image', findProperty('meitemTestMongoImage') ?: ''
    systemProperty 'meitem.test.kafka-image', findProperty('meitemTestKafkaImage') ?: ''
}
```

Adds the Testcontainers JUnit, MongoDB and Kafka modules without versions (Spring Boot dependency management supplies them), replaces the existing `tasks.named('test') { useJUnitPlatform() }` block so the default build skips tests tagged `container`, and registers a `containerTest` task that runs only those tests. The image names are passed as Gradle properties so the containers match the production MongoDB and Kafka versions; without them the container tests skip themselves. The embedded-MongoDB test configuration stays unchanged and is not used by the new tests.

**Notes:** Container suites skip silently when Docker or an image setting is missing, so a green default build does not prove the election and regional cases ran. The probe tests boot without the security filter chain, so they do not prove that probe paths bypass token validation. A zone-sharded failover test needs an Atlas test project with zones or a local sharded cluster.

**MSFT Reference:** [Failure mode analysis (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/failure-mode-analysis)

[Back to Top](#table-of-contents)

# 3. Non-Resiliency-Focused Recommendations

## P2 — Improvement / Best Practice (Non-Resiliency) (6)

### Data Integrity / Concurrency Control

#### P2-003: Concurrent updates have no optimistic concurrency: item lock acquisition, whole-document replaces and read-modify-write counters

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Lock acquisition, attribute and brand updates, and error-count updates use read-then-write without versions or conditional filters.

**What does this solve:** Prevents two editors from holding the same lock, silent overwrites of concurrent attribute and brand edits, and stale error counts.

**Impact:** Two editors requesting the lock together can both succeed and the later save erases the other's lock and edits; concurrent attribute or brand edits silently lose one update, and concurrent count updates are lost.

**Recommended Fix:** Acquire locks with a conditional update that sets the lock only while none exists, require the stored update timestamp the request read when replacing attributes and brands, and compute the error count in one atomic pipeline update.

**File:** `src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java`:37-68

```java
    public ItemLockModel insertLockDetails(String itemId, String user, String authRole, Boolean isCicCreated) throws ItemLockException {

        if(!isCicCreated) {
            var itemTransientModel = getItemTransientModel(itemId);

            if (Objects.nonNull(itemTransientModel.getLock())) {
                throw new ItemLockException("Lock already created, so can't be created again");
            }
            return saveLock(user, itemTransientModel, authRole);
        }
        else {
            var itemOverviewModel = getItemOverviewModel(itemId);

            if (Objects.nonNull(itemOverviewModel.getLock())) {
                throw new ItemLockException("Lock already created, so can't be created again");
            }
            return saveLockForCicCreated(user, itemOverviewModel, authRole);
        }
    }


    private com.albertsons.meitem.core.model.mongo.ItemLockModel saveLock(String user, ItemTransientModel itemTransientModel, String authRole) {
        itemTransientModel.setLock(com.albertsons.meitem.core.model.mongo.ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of("UTC"))).lockedBy(user).authRole(authRole).build());
        ItemTransientModel updatedItemTransientModel = itemTransientRepository.save(itemTransientModel);
        if(updatedItemTransientModel!=null){
            return updatedItemTransientModel.getLock();
        }
        return null;
    }
    private com.albertsons.meitem.core.model.mongo.ItemLockModel saveLockForCicCreated(String user, ItemOverviewModel itemOverviewModel, String authRole) {
        itemOverviewModel.setLock(com.albertsons.meitem.core.model.mongo.ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of("UTC"))).lockedBy(user).authRole(authRole).build());
        ItemOverviewModel updateItemTransientModel = createItemOverviewRepository.save(itemOverviewModel);
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java`:207-214

```java
                FindAndReplaceOptions findAndReplaceOptions = new FindAndReplaceOptions().returnNew();

                if(attributeData.getAttribute().getEffectiveDate()==null && attributeData.getStatus().equals(ACTVSTR)){
                    attributeData.getAttribute().setEffectiveDate(Date.from(Instant.now()));

                }

                AttributeModel attributeModelResult = mongoTemplate.findAndReplace(query, attributeModel, findAndReplaceOptions);
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/orgmas/impl/BrandMasterDataServiceImpl.java`:317-321

```java
                    Query query = new Query().addCriteria(Criteria.where("_id").is(new ObjectId(bld.getId())));;
                    //BrandDataModel bdm = BrandMapper.INSTANCE.brandListEntity(brandDataResult);
                    FindAndReplaceOptions findAndReplaceOptions = new FindAndReplaceOptions().returnNew();
                    //mongoTemplate.findAndReplace(query, bdm, findAndReplaceOptions);
                    mongoTemplate.findAndReplace(query, brandDataResult, findAndReplaceOptions);
```

**File:** `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkUploadCountServiceImpl.java`:51-77

```java
    public void updateErrorItemCount(String bulkUploadId) {
        try {
            log.info("Updating totalErrorItemCount for bulkUploadId: {}", bulkUploadId);

            Query query = buildQuery(bulkUploadId);
            Document doc = mongoTemplate.findOne(query, Document.class, GlobalConstants.BULK_UPLOAD_PROCESS_COLLECTION);

            if (doc == null) {
                log.warn("BulkUploadProcess document not found for bulkUploadId: {}", bulkUploadId);
                return;
            }

            Object totalItemCountObj = doc.get(GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_ITEM_COUNT);
            Object totalCICCreatedObj = doc.get(GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_CIC_CREATED_ITEM_COUNT);

            if (totalItemCountObj == null || totalCICCreatedObj == null) {
                log.warn("Cannot calculate totalErrorItemCount — totalItemCount={}, totalCICCreatedItemCount={} for bulkUploadId: {}",
                        totalItemCountObj, totalCICCreatedObj, bulkUploadId);
                return;
            }

            int totalItemCount = ((Number) totalItemCountObj).intValue();
            int totalCICCreated = ((Number) totalCICCreatedObj).intValue();
            int totalErrorCount = totalItemCount - totalCICCreated;

            Update update = new Update().set(GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_ERROR_ITEM_COUNT, totalErrorCount);
            mongoTemplate.updateFirst(query, update, GlobalConstants.BULK_UPLOAD_PROCESS_COLLECTION);
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java`.*

```java
import com.albertsons.meitem.core.model.mongo.ItemLockModel;
import org.springframework.data.mongodb.repository.Update;

    // 'lock': null matches a missing or null lock, so only the first of two concurrent requests sets it.
    @Query(value = "{'_id': ?0, 'lock': null}")
    @Update("{'$set': {'lock': ?1}}")
    long acquireLockIfAbsent(String id, ItemLockModel lock);
```

An update that sets the lock only while the transient item has no lock, and touches no other field of the draft. The returned count tells the caller whether it won.

*Target `src/main/java/com/albertsons/meitem/repository/mongo/CreateItemOverviewRepository.java`.*

```java
import com.albertsons.meitem.core.model.mongo.ItemLockModel;
import org.springframework.data.mongodb.repository.Update;

    // 'lock': null matches a missing or null lock, so only the first of two concurrent requests sets it.
    @Query(value = "{'itemId': ?0, 'lock': null}")
    @Update("{'$set': {'lock': ?1}}")
    long acquireLockIfAbsent(String itemId, ItemLockModel lock);
```

The same conditional lock acquisition for item overview documents, matched by itemId like findByItemId.

*Target `src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java`:37-68.*

```java
    @Override
    public ItemLockModel insertLockDetails(String itemId, String user, String authRole, Boolean isCicCreated) throws ItemLockException {

        if(!isCicCreated) {
            var itemTransientModel = getItemTransientModel(itemId);

            if (Objects.nonNull(itemTransientModel.getLock())) {
                throw new ItemLockException("Lock already created, so can't be created again");
            }
            return acquireLock(user, itemId, authRole);
        }
        else {
            var itemOverviewModel = getItemOverviewModel(itemId);

            if (Objects.nonNull(itemOverviewModel.getLock())) {
                throw new ItemLockException("Lock already created, so can't be created again");
            }
            return acquireLockForCicCreated(user, itemId, authRole);
        }
    }

    private ItemLockModel acquireLock(String user, String itemId, String authRole) throws ItemLockException {
        ItemLockModel lock = newLock(user, authRole);
        if (itemTransientRepository.acquireLockIfAbsent(itemId, lock) == 0) {
            throw new ItemLockException("Lock already created, so can't be created again");
        }
        return lock;
    }

    private ItemLockModel acquireLockForCicCreated(String user, String itemId, String authRole) throws ItemLockException {
        ItemLockModel lock = newLock(user, authRole);
        if (createItemOverviewRepository.acquireLockIfAbsent(itemId, lock) == 0) {
            throw new ItemLockException("Lock already created, so can't be created again");
        }
        return lock;
    }

    private ItemLockModel newLock(String user, String authRole) {
        return ItemLockModel.builder().lockDate(ZonedDateTime.now(ZoneId.of("UTC"))).lockedBy(user).authRole(authRole).build();
    }
```

Keeps the existing load (so a missing item still raises the not-found error) and the in-memory lock check with its message. The lock is then written by the conditional update instead of saving the whole document, so two simultaneous requests cannot both succeed and the draft is not rewritten; the request that loses receives the same 'Lock already created' error as when the lock already existed. updateLockDetails and deleteLockDetails are unchanged.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java`:207-214.*

```java
                FindAndReplaceOptions findAndReplaceOptions = new FindAndReplaceOptions().returnNew();

                if(attributeData.getAttribute().getEffectiveDate()==null && attributeData.getStatus().equals(ACTVSTR)){
                    attributeData.getAttribute().setEffectiveDate(Date.from(Instant.now()));

                }

                if (attributeDataById.isPresent()) {
                    // Replace only the version read above; if another request updated the attribute since, nothing matches.
                    query.addCriteria(Criteria.where("updatedDate").is(attributeDataById.get().getUpdatedDate()));
                }
                AttributeModel attributeModelResult = mongoTemplate.findAndReplace(query, attributeModel, findAndReplaceOptions);
                if(null != attributeModelResult) {
                   logger.info(Logger.EVENT_SUCCESS,String.format("Successfully updated CSA : {}",attributeData.getAttribute().getName()));
                    return AttributeUpsertResponse.builder()
                            .attributeId(!ObjectUtils.isEmpty(attributeModelResult) ? attributeModelResult.getAttributeId() : null)
                            .message(String.join(":", "Successfully updated the attribute ", attributeData.getAttribute().getName()))
                            .build();
                }
                if (attributeDataById.isPresent()) {
                    log.warn("Attribute {} was not replaced because it changed after it was read", attributeData.getAttributeId());
                }
                return null;
```

The replace now also requires the stored updatedDate to be the value this request read, so an update made by another request in between is not silently overwritten. When the versions differ nothing is replaced and the method takes its existing no-result path (returns null), now with a warning. Only the predicate and the warning are new; every other statement stays as it is.

*Target `src/main/java/com/albertsons/meitem/service/mongo/orgmas/impl/BrandMasterDataServiceImpl.java`:317-321.*

```java
                            Optional<BrandDataModel> brandDataResultTemp = brandDataRepository.findById(bld.getId());
                            BrandDataModel brandDataResult = new BrandDataModel();
                            if(brandDataResultTemp.isPresent()){
                                brandDataResult = brandDataResultTemp.get();
                            }
                            // Kept before the in-memory changes below, so the replace can require the version that was read.
                            Date readUpdatedTime = brandDataResult.getUpdatedTime();

                    Query query = new Query().addCriteria(Criteria.where("_id").is(new ObjectId(bld.getId())));;
                    query.addCriteria(Criteria.where("updatedTime").is(readUpdatedTime));
                    //BrandDataModel bdm = BrandMapper.INSTANCE.brandListEntity(brandDataResult);
                    FindAndReplaceOptions findAndReplaceOptions = new FindAndReplaceOptions().returnNew();
                    //mongoTemplate.findAndReplace(query, bdm, findAndReplaceOptions);
                    BrandDataModel replaced = mongoTemplate.findAndReplace(query, brandDataResult, findAndReplaceOptions);
                    if (replaced == null) {
                        throw new ConcurrentModificationException("Brand " + bld.getId() + " changed after it was read");
                    }
```

Captures the stored updatedTime right after the brand is loaded (before it is overwritten in memory) and requires it in the replace filter. If another request changed the brand meanwhile, nothing is replaced and the method stops reporting success: the exception is handled by the existing catch block, which logs it and returns null. Only the captured value, the extra criteria and the result check are new; the two snippet parts go at the load and at the replace inside the same else branch. Needs java.util.ConcurrentModificationException.

*Target `src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkUploadCountServiceImpl.java`:51-77.*

```java
import com.mongodb.client.model.FindOneAndUpdateOptions;
import com.mongodb.client.model.ReturnDocument;

    @Override
    public void updateErrorItemCount(String bulkUploadId) {
        try {
            log.info("Updating totalErrorItemCount for bulkUploadId: {}", bulkUploadId);

            String totalField = GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_ITEM_COUNT;
            String createdField = GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_CIC_CREATED_ITEM_COUNT;
            String errorField = GlobalConstants.BULK_UPLOAD_FIELD_TOTAL_ERROR_ITEM_COUNT;
            // Computed by the server from the stored counts in one atomic update, so a concurrent count change is never overwritten.
            Document updated = mongoTemplate.getCollection(GlobalConstants.BULK_UPLOAD_PROCESS_COLLECTION)
                    .findOneAndUpdate(
                            new Document("_id", new ObjectId(bulkUploadId))
                                    .append(totalField, new Document("$ne", null))
                                    .append(createdField, new Document("$ne", null)),
                            List.of(new Document("$set", new Document(errorField,
                                    new Document("$subtract", List.of(
                                            new Document("$toInt", "$" + totalField),
                                            new Document("$toInt", "$" + createdField)))))),
                            new FindOneAndUpdateOptions().returnDocument(ReturnDocument.AFTER));

            if (updated == null) {
                Document doc = mongoTemplate.findOne(buildQuery(bulkUploadId), Document.class, GlobalConstants.BULK_UPLOAD_PROCESS_COLLECTION);
                if (doc == null) {
                    log.warn("BulkUploadProcess document not found for bulkUploadId: {}", bulkUploadId);
                } else {
                    log.warn("Cannot calculate totalErrorItemCount — totalItemCount={}, totalCICCreatedItemCount={} for bulkUploadId: {}",
                            doc.get(totalField), doc.get(createdField), bulkUploadId);
                }
                return;
            }

            log.info("Updated totalErrorItemCount to {} for bulkUploadId: {}", updated.get(errorField), bulkUploadId);
        } catch (Exception e) {
            log.error("Error updating totalErrorItemCount for bulkUploadId: {}", bulkUploadId, e);
        }
    }
```

The error count is still total items minus created items, with each count converted to an integer before the subtraction as today, but it is now computed by the server in one atomic update from the values stored at that moment (the same pipeline-update style that incrementCICCreatedCount already uses), so a created-count increment that lands between a read and a write can no longer be lost. When the document or a count is missing, the method writes nothing and logs the same warnings as before. The stored count changes only under concurrent updates or for malformed stored counts, which is a business-data decision.

**Notes:** Each edit turns a lost race into the existing error or empty result, which callers must already handle. A stored count outside the integer range now fails the update instead of wrapping. Undo by reverting the individual method; documents keep the same shape.

**MSFT Reference:** [Throttling pattern](https://learn.microsoft.com/azure/architecture/patterns/throttling)

### Request State / Thread Safety

#### P2-004: Request context and per-request data leak across requests through a ThreadLocal that is not cleared on errors and through singleton fields

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Request context in a ThreadLocal survives failed requests, and singleton fields hold per-request email, role, and upload data shared across concurrent requests.

**What does this solve:** Requests no longer read another request's item id, role, upload results, or email values, and the attribute hierarchy map no longer loses entries under concurrency.

**Impact:** After a failed request, the next request on the same thread can read the previous caller's identity and item context; concurrent requests can send emails with another item's details or validate the wrong role.

**Recommended Fix:** Clear the request context at the start of `preHandle` and in a `finally` block of `afterCompletion`, keep the role check, upload result list, and group map per call, and move notification email values into a per-call content object.

**File:** `src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java`:70-75

```java
    public void postHandle(
        HttpServletRequest request, HttpServletResponse response, Object handler,
        ModelAndView modelAndView) {
        // Clear thread local
        requestContextThreadLocal.remove();
    }
```

**File:** `src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java`:43-74

```java
    private final ThreadLocal<Map<String, Object>> requestContextThreadLocal = ThreadLocal.withInitial(HashMap::new);

    @Autowired
    FeatureManager featureManager;

    @Autowired
    ESAPILoggerUtil esapiLoggerUtil;

    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) throws Exception {
        // Capture start time of API call
        request.setAttribute("startTime", System.currentTimeMillis());

        // Set traceId
            Optional.ofNullable(Span.current().getSpanContext().getTraceId()).ifPresent(traceId -> {
                synchronized (requestContextThreadLocal) {
                    Map<String, Object> requestContextMap = requestContextThreadLocal.get();
                    requestContextMap.put("traceId", traceId);

                    log.info("traceId:{}", traceId);
                }
            });
        extractAndStoreAuthRoleAndVendorNumber(request);
        return true;
    }

    @Override
    public void postHandle(
        HttpServletRequest request, HttpServletResponse response, Object handler,
        ModelAndView modelAndView) {
        // Clear thread local
        requestContextThreadLocal.remove();
```

**File:** `src/main/java/com/albertsons/meitem/utils/RequestContextManager.java`:7-16

```java
@Component
public class RequestContextManager {

    public static LoggingInterceptor loggingInterceptor;

    public RequestContextManager(LoggingInterceptor loggingInterceptor) {
        this.loggingInterceptor = loggingInterceptor;
    }
    public static Object getValue(String key) {
        return loggingInterceptor.getValueFromContext(key);
```

**File:** `src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java`:71-79

```java
    private Smic smic;
    private Email email;
    private String cic;
    private String groupDescription;
    private String categoryDescription;
    private String itemName;
    private String userName;
    private String vendorName;
    private String gtin;
```

**File:** `src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java`:96-97

```java
                gtin = sendEmailForItemActionsRequest.getGtin();
                email = new Email();
```

**File:** `src/main/java/com/albertsons/meitem/aspect/AuthRoleHeaderValidationAspect.java`:22-29

```java
    private String authRole;

    @Autowired
    private FeatureManager featureManager;

    @Before("within(@org.springframework.web.bind.annotation.RestController *)")
    public void validateAuthRoleHeader(){
        authRole = String.valueOf(RequestContextManager.getValue(GlobalConstants.AUTHROLE));
```

**File:** `src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java`:71-88

```java
    private final List<DistributionSpreadsheetFileUploadResponse> listFilesResponse = new ArrayList<>();

    private final DistributionSpreadsheetFilesMetadataRepository metadataRepository;

    public DistributionSpreadsheetService(DistributionSpreadsheetFilesMetadataRepository metadataRepository) {
        this.metadataRepository = metadataRepository;
    }

    @PostConstruct
    private void init() {
        ALLOWED_SECTIONS = Set.of(allowedSectionsConfig.split(","));
        ALLOWED_FILE_EXTENSIONS_ADDITIONAL_DOCUMENTS = Set.of(allowedFileExtensionsAdditionalDocumentsConfig.split(","));
        ALLOWED_FILE_EXTENSIONS = Set.of(allowedFileExtensionsConfig.split(","));
    }

    public List<DistributionSpreadsheetFileUploadResponse> uploadDistributionSpreadsheetFiles(List<MultipartFile> files, String itemId, String upc, String section) throws IOException, ParseException {
        log.info("Uploading distribution spreadsheet files for itemId: {}, upc: {}, section: {}", itemId, upc, section);
        listFilesResponse.clear();
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java`:262-266

```java
        HashMap<String,List<String>> catGroupRespMap=new HashMap<>();

        List<ListGroupCategories> groupDetailsResponse = new ArrayList<>();
        if(attributeModel.isPresent() &&  !ObjectUtils.isEmpty(attributeModel)) {
            attributeModel.get().getGroupCategories().parallelStream().forEach(obj -> catGroupRespMap.put(obj.getGroupCode(), obj.getCategoryCodes().stream().filter(ob -> !ob.equals("")).collect(Collectors.toList())));
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java`:70-75.*

```java
    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) throws Exception {
        // Start from an empty context even if an earlier request on this pooled thread ended without cleanup.
        requestContextThreadLocal.remove();
        // Capture start time of API call
        request.setAttribute("startTime", System.currentTimeMillis());

        // Set traceId
        Optional.ofNullable(Span.current().getSpanContext().getTraceId()).ifPresent(traceId -> {
            synchronized (requestContextThreadLocal) {
                Map<String, Object> requestContextMap = requestContextThreadLocal.get();
                requestContextMap.put("traceId", traceId);

                log.info("traceId:{}", traceId);
            }
        });
        extractAndStoreAuthRoleAndVendorNumber(request);
        return true;
    }

    @Override
    public void afterCompletion(HttpServletRequest request, HttpServletResponse response, Object handler, Exception exception) {
        try {
            // Capture end time of API call and calculate response time
            long startTime = (long) request.getAttribute("startTime");
            long endTime = System.currentTimeMillis();
            long timeTaken = Math.abs(endTime - startTime);
            Throwable thrownException=(Exception)request.getAttribute("exception");
            StringBuilder sb = logApiDetails(request, response);
            //sb.append(", payload=").append(getPayloadOrQueryString(request));
            sb.append(", headers=").append(getHeaderKeyValuePairs(request));
            sb.append(", requestLatencyMillis=").append(timeTaken);
            if (exception != null) {
                appendExceptionLog(exception,sb);
                log.error(StringUtils.normalizeSpace(sb.toString()));
            } else if (thrownException != null) {
                appendExceptionLog(thrownException,sb);
                log.error(StringUtils.normalizeSpace(sb.toString()));

            } else
                log.info(StringUtils.normalizeSpace(sb.toString()));
        } finally {
            // postHandle is skipped when the handler throws; this always runs.
            requestContextThreadLocal.remove();
        }
    }
```

Every request starts with an empty request context, and the context is cleared when the request completes, also when the controller threw (where the existing postHandle cleanup is skipped). The postHandle cleanup stays. Within a request nothing changes: every reader that runs during the request (aspects, services, exception handlers) sees the same values as today, and the completion log line is written exactly as before. A request that today happens to see an item id left behind by an earlier failed request on the same pooled thread now sees no item id, which is what it already sees after any successful request or on a fresh thread.

*Target `src/main/java/com/albertsons/meitem/aspect/AuthRoleHeaderValidationAspect.java`:22-29.*

```java
@Aspect
@Component
public class AuthRoleHeaderValidationAspect {
    @Autowired
    HttpServletRequest httpServletRequest;

    @Autowired
    private FeatureManager featureManager;

    @Before("within(@org.springframework.web.bind.annotation.RestController *)")
    public void validateAuthRoleHeader(){
        // A local per call: this aspect is one instance shared by every request thread.
        String authRole = String.valueOf(RequestContextManager.getValue(GlobalConstants.AUTHROLE));
        if (StringUtils.isNotEmpty(authRole) && !authRole.contains("null") && Arrays.stream(AuthRole.values()).noneMatch(value -> StringUtils.equalsIgnoreCase(value.getRole(), authRole))) {
            throw new AuthRoleHeaderException(String.format("%s:%s", GlobalConstants.INVALID_AUTH_ROLE, authRole));
        }
    }
}
```

The role being checked becomes a local variable instead of a field of the shared aspect instance, so one request can no longer validate (or report) another request's role. The rule itself is unchanged: an empty or missing role passes, a known role passes, any other value is rejected with the same exception and message. The field was private and read nowhere else.

*Target `src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java`:71-88.*

```java
    // The shared field "private final List<DistributionSpreadsheetFileUploadResponse> listFilesResponse" is deleted.
    // Each call collects the responses its two helpers return in its own list; the helpers keep their parameters.

    public List<DistributionSpreadsheetFileUploadResponse> uploadDistributionSpreadsheetFiles(List<MultipartFile> files, String itemId, String upc, String section) throws IOException, ParseException {
        log.info("Uploading distribution spreadsheet files for itemId: {}, upc: {}, section: {}", itemId, upc, section);
        List<DistributionSpreadsheetFileUploadResponse> listFilesResponse = new ArrayList<>();

        upc = normalizeUpc(upc);
        validateItemIdAndUpcAndSection(itemId, upc, section);

        if (files.size() > maxFileCountPerSection) {
            throw new IllegalArgumentException("Cannot upload more than " + maxFileCountPerSection + " files at once.");
        }

        long currentSectionFileCount = metadataRepository.countByUpcAndSection(upc, section);
        if (currentSectionFileCount + files.size() > maxFileCountPerSection) {
            throw new IllegalArgumentException("Cannot upload more than " + maxFileCountPerSection + " files total for section: " + section);
        }

        AuditInfo auditInfo = populateAuditInfo();

        for (MultipartFile file : files) {
            Pair<Boolean, String> validation;
            if ("Distribution Spreadsheet".equalsIgnoreCase(section)) {
                validation = validateFileAdditionalDocuments(file);
            } else {
                validation = validateFile(file);
            }
            if (validation.getLeft()) {
                listFilesResponse.add(processFileUpload(file, itemId, upc, section, auditInfo));
            } else {
                listFilesResponse.add(addFailedFileResponse(file, itemId, upc, section, validation.getRight()));
            }
        }
        return listFilesResponse;
    }

    // processFileUpload keeps its five parameters. Only the return type, the response statement and the final return change;
    // the blob upload before the response and the "if (uploadStatus)" metadata block after it stay as they are.
    private DistributionSpreadsheetFileUploadResponse processFileUpload(MultipartFile file, String itemId, String upc, String section, AuditInfo auditInfo) {
        // (blob upload and status message unchanged)

        String originalFilename = file.getOriginalFilename();
        DistributionSpreadsheetFileUploadResponse response = DistributionSpreadsheetFileUploadResponse.builder()
                .uploadStatus(uploadStatus)
                .uploadStatusMessage(uploadStatusMessage)
                .fileName(getFileNameWithoutExtension(originalFilename))
                .fileExtension(getFileExtension(originalFilename))
                .fileContentType(file.getContentType())
                .fileSizeBytes(file.getSize())
                .itemId(itemId)
                .upc(upc)
                .section(section)
                .url(uploadStatus ? blobClient.getBlobUrl() : null)
                .build();

        // (the "if (uploadStatus)" metadata block unchanged)

        return response;
    }

    private DistributionSpreadsheetFileUploadResponse addFailedFileResponse(MultipartFile file, String itemId, String upc, String section, String errorMessage) {
        String originalFilename = file.getOriginalFilename();
        return DistributionSpreadsheetFileUploadResponse.builder()
                .uploadStatus(false)
                .uploadStatusMessage(errorMessage)
                .fileName(getFileNameWithoutExtension(originalFilename))
                .fileExtension(getFileExtension(originalFilename))
                .fileContentType(file.getContentType())
                .fileSizeBytes(file.getSize())
                .itemId(itemId)
                .upc(upc)
                .section(section)
                .url(null)
                .build();
    }
```

Each upload call collects its results in its own list and returns it. The two private helpers keep their parameters and return the response they build instead of adding it to a shared field; the caller adds it to its list. One call's result never contains another call's files and is not cleared by a later call. Sequential calls return exactly what they return today (the shared list was cleared at the start of each call), in the same order and with the same contents. processFileUpload is shown only where it changes (return type, the response statement and the final return): the blob upload before it and the metadata block after it stay as they are, including any version of them another change has already applied.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java`:262-266.*

```java
    @Override
    public ListAttributeModel findByAttributeIdAndCategoryIdName(String attributeId) {
        Optional<AttributeModel> attributeModel = attributeRepository.findByAttributeId(attributeId);
        HashMap<String,List<String>> catGroupRespMap=new HashMap<>();

        List<ListGroupCategories> groupDetailsResponse = new ArrayList<>();
        if(attributeModel.isPresent() &&  !ObjectUtils.isEmpty(attributeModel)) {
            // Sequential: HashMap is not safe for the concurrent puts a parallel stream makes.
            attributeModel.get().getGroupCategories().stream().forEach(obj -> catGroupRespMap.put(obj.getGroupCode(), obj.getCategoryCodes().stream().filter(ob -> !ob.equals("")).collect(Collectors.toList())));
        }
        groupDetailsResponse=smicMasterDataService.getSmicGroupNameOfGroup(catGroupRespMap);
        ListAttributeModel listAttributeModel=null;

        if(attributeModel.isPresent()) {
            logger.debug(Logger.EVENT_SUCCESS,String.format("Found CSA for Id : {}",attributeId));
            listAttributeModel = ListAttributeModel.builder().attributeId(attributeModel.get().getAttributeId())
                    .status(attributeModel.get().getStatus()).attribute(attributeModel.get().getAttribute()).createdBy(attributeModel.get().getCreatedBy())
                    .updatedDate(attributeModel.get().getUpdatedDate()).createdDate(attributeModel.get().getCreatedDate()).updatedBy(attributeModel.get().getUpdatedBy()).groupCategories(groupDetailsResponse).build();
        }
        return listAttributeModel;
    }

    // listAttribute: the same one-word change inside the per-page loop (parallelStream becomes stream); nothing else in the method changes.
                attrimod.getGroupCategories().stream().filter(obj->obj.getGroupCode()!=null).forEach(obj->catGroupRespMap.put(obj.getGroupCode(),obj.getCategoryCodes().stream().filter(ob->!ob.equals("")).collect(Collectors.toList())));
```

The group-to-categories map is filled by a sequential stream instead of a parallel one, because concurrent puts into a HashMap can lose entries or corrupt the map. The lists are small, so the parallel stream gave no benefit; for distinct group codes the map content is identical, and a repeated group code now deterministically keeps its later entry. The same pattern in listAttribute gets the same one-word change.

*Target `src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java`:71-79.*

```java
    // The singleton fields smic, email, cic, groupDescription, categoryDescription, itemName, userName, vendorName and gtin are deleted.
    // One EmailContent per call holds the values of exactly one email. invokePartnerPodEmailService is unchanged.
    static final class EmailContent {
        private final String gtin;
        private Smic smic;
        private String cic;
        private String groupDescription;
        private String categoryDescription;
        private String itemName;
        private String userName;
        private String vendorName;

        EmailContent(String gtin) {
            this.gtin = gtin;
        }
    }

    /**
     * @param sendEmailForItemActionsRequest
     */
    @Override
    public void sendEmailForItemActions(SendEmailForItemActionsRequest sendEmailForItemActionsRequest) {
        if (featureManager.isActive(ItemFeatures.TRIGGER_EMAIL_NOTIFICATION)) {
            if (Objects.isNull(sendEmailForItemActionsRequest) ||
                    (!Objects.isNull(sendEmailForItemActionsRequest) &&
                            (Objects.isNull(sendEmailForItemActionsRequest.getGtin()) ||
                                    Objects.isNull(sendEmailForItemActionsRequest.getActionPerformed()) ||
                                    Objects.isNull(sendEmailForItemActionsRequest.getRecipientEmail())))) {
                throw new ServiceException("Invalid request to send email for item actions. " +
                        "Gtin, actionPerformed and recipientEmail are mandatory fields.");
            }
            try {
                EmailContent content = new EmailContent(sendEmailForItemActionsRequest.getGtin());
                Email email = new Email();
                email.setRecipient(sendEmailForItemActionsRequest.getRecipientEmail());
                ItemAction actionPerformed = sendEmailForItemActionsRequest.getActionPerformed();
                String actionPerformedString = actionPerformed.getAction();
                switch (actionPerformed) {
                    case IC: // New Item Cereated in MSP Application
                        collectDataForEmail(sendEmailForItemActionsRequest, actionPerformedString, false, content);
                        break;
                    case DD: // Distributions Declined in MSP Application
                        collectDataForEmail(sendEmailForItemActionsRequest, actionPerformedString, true, content);
                        break;
                    case IDC: // New Item Added for Merchandiser Review in MSP Application
                        collectDataForEmail(sendEmailForItemActionsRequest, actionPerformedString, true, content);
                        break;
                    case IRR: // Revision Request For Item in MSP Application
                        collectDataForEmail(sendEmailForItemActionsRequest, actionPerformedString, true, content);
                        break;
                    case IRS: // Revised Item Submitted in MSP Application
                        collectDataForEmail(sendEmailForItemActionsRequest, actionPerformedString, true, content);
                        break;
                    default:
                        log.info("Passed item action does not have email configured. action -> {}", sendEmailForItemActionsRequest.getActionPerformed());
                        break;
                }
            } catch (Exception e) {
                log.error("Exception occured while sending email for the action - {}. Exception - {}"
                        , sendEmailForItemActionsRequest.getActionPerformed(), e);
                throw new ServiceException("Error while sending email for the action " + sendEmailForItemActionsRequest.getActionPerformed());
            }
        }
    }

    private void collectDataForEmail(SendEmailForItemActionsRequest sendEmailForItemActionsRequest, String actionPerformedString, boolean smicNeeded,
                                     EmailContent content) {
        boolean itemFetched = fetchItemInfo(content);
        if(!itemFetched) {
            log.warn("Email Not sent for the item '{}' as item details are not found in itemoverview and/or itemdistribution"
            , content.gtin);
        } else if(smicNeeded && !Objects.isNull(content.smic)) {
            fetchSmicMasterInfo(content.smic, content);
        }
        sendEmailBasedOnTemplate(sendEmailForItemActionsRequest, actionPerformedString, content);
    }


    private boolean fetchItemInfo(EmailContent content) {
        try {
            Optional<ItemTransientModel> transientItem = itemTransientRepository.findByGtin(content.gtin);
            if (transientItem.isPresent()) {
                content.itemName = transientItem.get().getDescriptionInternet();
                content.smic = transientItem.get().getSmic();
                content.vendorName = (Objects.isNull(transientItem.get().getVendorInfo().getVendorName()) ? "" :
                        transientItem.get().getVendorInfo().getVendorName());
                return true;
            } else {
                List<CustomItemoverviewWithCic> cicItemNameAndSmic = createItemOverviewRepository
                        .findItemOverviewWithCic(content.gtin);
                if (CollectionUtils.isNotEmpty(cicItemNameAndSmic)) {
                    content.cic = Objects.isNull(cicItemNameAndSmic.get(0).getCic()) ? "" : String.join(", ", cicItemNameAndSmic.get(0).getCic());
                    content.vendorName = Objects.isNull(cicItemNameAndSmic.get(0).getVendorInfo().getVendorName()) ? "" : cicItemNameAndSmic.get(0).getVendorInfo().getVendorName();
                    content.itemName = Objects.isNull(cicItemNameAndSmic.get(0).getItemDescription()) ? "" : cicItemNameAndSmic.get(0).getItemDescription();
                    content.smic = Smic.builder()
                            .groupCode(Objects.isNull(cicItemNameAndSmic.get(0).getSmic().getGroupCode()) ? 0 : cicItemNameAndSmic.get(0).getSmic().getGroupCode())
                            .categoryCode(Objects.isNull(cicItemNameAndSmic.get(0).getSmic().getCategoryCode()) ? 0 : cicItemNameAndSmic.get(0).getSmic().getCategoryCode())
                            .build();
                    return true;
                }
            }
        } catch (Exception e) {
            log.error("Exception occured while fetching item details for the upc {} from itemoverview and/or itemdistribution. Exception - {}",
                    content.gtin, e);
            throw new ServiceException("Error while fetching item details for the upc "
                    + content.gtin + "in itemoverview and/or itemdistribution");
        }
        return false;
    }

    private void fetchSmicMasterInfo(Smic smic, EmailContent content) {
        if (!Objects.isNull(smic) && !Objects.isNull(smic.getGroupCode()) && !Objects.isNull(smic.getCategoryCode())) {
            List<SmicMasterDataModel> smicMasterData = smicMasterDataRepository
                    .findBy(smic.getGroupCode().toString(), smic.getCategoryCode().toString());
            if (CollectionUtils.isNotEmpty(smicMasterData)) {
                smicMasterData.stream().forEach(smicData -> {
                    content.groupDescription = smicData.getGroupName();
                    content.categoryDescription = smicData.getCategoryName();
                });
            } else {
                throw new ResourceNotFoundException("Item not found for group and category "
                        + smic.getGroupCode() + smic.getCategoryCode() + " in smicMasterData");
            }
        } else {
            throw new ServiceException("Group and Category code are mandatory to fetch the smicMasterData. " +
                    "Item Action Email is not sent for the item" + content.gtin);
        }
    }

    // Select template and make fill in values
    private void sendEmailBasedOnTemplate(SendEmailForItemActionsRequest sendEmailForItemActionsRequest, String templateSubject, EmailContent content) {
        Optional<ItemActionEmailTemplates> emailTemplate = itemActionEmailTemplatesRepository.findByEmailType(templateSubject);
        if (emailTemplate.isPresent()) {
            content.userName = decodeAuthorizationToken();
            // .replace will replace the placeholders in the email template with the actual values
            // even if the placeholders are not present in the email template, it will not throw any error
            String templateBody = emailTemplate.get().getEmailBody()
                    .replace(GlobalConstants.EMAIL_ITEM_NAME, (Objects.isNull(content.itemName) ? "" : content.itemName))
                    .replace(GlobalConstants.EMAIL_CIC, (Objects.isNull(content.cic) ? "" : content.cic))
                    .replace(GlobalConstants.EMAIL_GROUP, (Objects.isNull(content.groupDescription) ? "" : content.groupDescription))
                    .replace(GlobalConstants.EMAIL_CATEGORY, (Objects.isNull(content.categoryDescription) ? "" : content.categoryDescription))
                    .replace(GlobalConstants.EMAIL_INITIATOR, Objects.isNull(content.userName) ? "APP User" : content.userName)
                    .replace(GlobalConstants.EMAIL_VENDOR_NAME, Objects.isNull(content.vendorName) ? "" : content.vendorName);
            invokePartnerPodEmailService(sendEmailForItemActionsRequest, templateBody, emailTemplate);
        }
    }

    String decodeAuthorizationToken() {
        try {
            JSONObject jsonObject = DecoderUtil
                    .tokenDecoder(httpServletRequest.getHeader(GlobalConstants.AUTHORIZATION));
            return jsonObject.get(GlobalConstants.AUTHORIZATION_TOKEN_NAME).toString();
        } catch (ParseException e) {
            log.error("Exception occurred while decoding the authorization token. - {}", e);
            throw new RuntimeException(e);
        }

    }
```

The nine per-request fields of the shared service move into an EmailContent object created for each call and passed to the helper methods; decodeAuthorizationToken returns the user name instead of storing it. The template, the placeholders and the partner email call are unchanged, so an email contains exactly what the current code produces for that request when no earlier request has left values behind. Values from an earlier or concurrent request (another item's CIC, hierarchy or vendor) can no longer appear, which is a visible content change for those emails and therefore waits for the content owner's approval.

**Notes:** Code that read request context after completion now sees an empty context after failed requests too. The email edit removes values that leak into later emails today, which is a visible content change the content owner must accept. Undo by reverting the source edits; no data or configuration is involved.

**MSFT Reference:** [AKS resource management best practices](https://learn.microsoft.com/azure/aks/developer-best-practices-resource-management)

### Security / Configuration Hygiene

#### P2-005: Logs and diagnostic responses expose request headers, request bodies, method arguments, secret-bearing configuration objects and exception detail

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Logs and one diagnostic response expose request headers including Authorization, request bodies, method arguments, secret-bearing configuration objects, and database error text.

**What does this solve:** Bearer tokens, subscription keys, client secrets, payloads, and database error detail stop reaching log storage, audit headers, and the diagnostic response.

**Impact:** Anyone with log access can reuse bearer tokens and read payloads, printing the API Management settings object would expose its secrets, and any caller of the unauthenticated JDBC health endpoint receives database error detail.

**Recommended Fix:** Add a `LogRedaction` helper, keep header names but redact credential values, drop credential headers from audit records, describe bodies and arguments by type and size, exclude credential maps from `toString`, lower three DEBUG categories to INFO, and return a fixed JDBC health failure message.

**File:** `src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java`:206-220

```java
    private String getHeaderKeyValuePairs(HttpServletRequest request) {
        Enumeration<String> headerNames = request.getHeaderNames();
        StringBuilder headerKeyValuePairs = new StringBuilder();

        while (headerNames.hasMoreElements()) {
            String headerName = headerNames.nextElement();
            String headerValue = request.getHeader(headerName);
            headerKeyValuePairs.append(headerName).append(":").append(headerValue);

            if (headerNames.hasMoreElements()) {
                headerKeyValuePairs.append(", ");
            }
        }

        return headerKeyValuePairs.toString();
```

**File:** `src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java`:87-105

```java
    public void afterCompletion(HttpServletRequest request, HttpServletResponse response, Object handler, Exception exception) {
        // Capture end time of API call and calculate response time
        long startTime = (long) request.getAttribute("startTime");
        long endTime = System.currentTimeMillis();
        long timeTaken = Math.abs(endTime - startTime);
        Throwable thrownException=(Exception)request.getAttribute("exception");
        StringBuilder sb = logApiDetails(request, response);
        //sb.append(", payload=").append(getPayloadOrQueryString(request));
        sb.append(", headers=").append(getHeaderKeyValuePairs(request));
        sb.append(", requestLatencyMillis=").append(timeTaken);
        if (exception != null) {
            appendExceptionLog(exception,sb);
            log.error(StringUtils.normalizeSpace(sb.toString()));
        } else if (thrownException != null) {
            appendExceptionLog(thrownException,sb);
            log.error(StringUtils.normalizeSpace(sb.toString()));

        } else
            log.info(StringUtils.normalizeSpace(sb.toString()));
```

**File:** `src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java`:29-79

```java
@Component
@Order(Ordered.HIGHEST_PRECEDENCE)
@Slf4j
public class MaliciousContentFilter implements Filter {

    // Define patterns for identifying malicious content
    private static final Pattern SQL_INJECTION_PATTERN = Pattern.compile("(?i)(\\.([';]+|--|\\bOR\\b|\\bAND\\b)|=\\s*['\"].*['\"])");
    private static final Pattern XSS_PATTERN = Pattern.compile(
            "(?i)<script[^>]*>|</script>|\\b(?:on\\w+|src|href|style)=['\"][^'\"]*['\"]",
            Pattern.CASE_INSENSITIVE
    );
    @Override
    public void init(FilterConfig filterConfig) throws ServletException {
    }
    private final Logger logger = ESAPI.getLogger(MaliciousContentFilter.class);
    @Override
    public void doFilter(ServletRequest request, ServletResponse response,
                         FilterChain chain)
            throws IOException, ServletException {

        HttpServletRequest httpServletRequest = (HttpServletRequest) request;
        HttpServletResponse httpServletResponse = (HttpServletResponse) response;

        CacheableStreamHttpServletRequest wrappedRequest = new CacheableStreamHttpServletRequest(httpServletRequest);
        ContentCachingResponseWrapper responseWrapper = new ContentCachingResponseWrapper(httpServletResponse);
        String contentType = StringUtils.isNotEmpty(httpServletRequest.getContentType()) ? httpServletRequest.getContentType() : "";
        if (HttpMethod.GET.name().equalsIgnoreCase(httpServletRequest.getMethod()) ) {
            chain.doFilter(new RequestWrapper(httpServletRequest), response);
            return;
        }
        // Check if the request is for the Togglz console
        else if(httpServletRequest.getRequestURI().contains(GlobalConstants.TOGGLZ_EDIT_URL_PATTERN)){
            chain.doFilter(request, response);
            log.info("Inside of  {}" , GlobalConstants.TOGGLZ_EDIT_URL_PATTERN);
            return;
        }
        // Check if the request method is POST or PUT (or any method where a request body is expected)
        else if (HttpMethod.POST.name().equalsIgnoreCase(httpServletRequest.getMethod()) || "PUT".equalsIgnoreCase(
                httpServletRequest.getMethod())) {
            if (!contentType.contains(MediaType.MULTIPART_FORM_DATA_VALUE)) {
                String requestBody = IOUtils.toString(wrappedRequest.getInputStream(), wrappedRequest.getCharacterEncoding());
                logger.info(Logger.EVENT_SUCCESS, String.format("Request Body: %s", requestBody));
                if (containsXSS1(requestBody)) {
                    log.info("Malicious content detected: Cross-Site Scripting (XSS)");
                    // Reject the request with a 400 Bad Request response
                    ((HttpServletResponse) response).sendError(HttpServletResponse.SC_BAD_REQUEST,
                            "Malicious content detected: Cross-Site Scripting (XSS)");
                    return;
                }
                // Check for SQL injection
                if (containsSQLInjection(requestBody)) {
```

**File:** `src/main/java/com/albertsons/meitem/aspect/LatencyPerformanceMonitor.java`:74-97

```java
    private void logMethodLatency(ProceedingJoinPoint joinPoint, Throwable throwable, long methodLatencyMillis, Object returnVal, String returnValueLabel) {
        if (log.isDebugEnabled()){
            TargetInfo targetInfo = getTargetInfo(joinPoint);
            String returnValStr = null;
            if (returnVal != null) {
                returnValStr = toReturnValStr(returnVal);
            }

            StringBuilder sb = new StringBuilder().append("event_type=latency, targetClass=")
                    .append(joinPoint.getTarget().getClass().getName()).append(", targetMethod=")
                    .append(joinPoint.getSignature().getName()).append(", methodLatencyMillis=")
                    .append(methodLatencyMillis);
            if (throwable != null) {
                sb.append(", exception=").append(throwable.getClass().getName());
                Throwable rootCause = ExceptionUtils.getRootCause(throwable);
                if (rootCause != null) {
                    sb.append(", rootCauseException=").append(rootCause.getClass().getName())
                            .append(", rootCauseExceptionMsg='").append(rootCause.getMessage()).append("'");
                }

            }
            sb.append(createReturnValMsg(returnValStr, returnValueLabel));
            sb.append(createArgsMessage(joinPoint.getArgs()));
            log.debug(sb.toString());
```

**File:** `src/main/resources/application.yml`:282-302

```yaml
logging:
  pattern:
    console: "{\"timestamp\":\"%d{ISO8601}\",\"trace_id\":\"%X{trace_id}\",\"span_id\":\"%X{span_id}\",\"trace_flags\":\"%X{trace_flags}\",\"parentspanid\":\"%X{span_id}\",\"message\":\"%m\"}%n"
  level:
    org:
      springframework:
        web: DEBUG
        data:
          mongodb:
            core:
              MongoTemplate: DEBUG
    com:
      albertsons:
        meitem:
          interceptor: DEBUG
          aspect: DEBUG
          service:
            bulkitemupload: DEBUG
          controller:
            item:
              bulkupload: DEBUG
```

**File:** `src/main/java/com/albertsons/meitem/configuration/APIMConfig.java`:12-19

```java
@Data
@Configuration
//@PropertySources
        //({@PropertySource(value="classpath:application.yml", factory = YmlPropertySourceFactory.class)})
@ConfigurationProperties
public class APIMConfig {
    private Map<String,String> apim;
    private Map<String,String> apimApiHeader;
```

**File:** `src/main/java/com/albertsons/meitem/controller/item/HealthCheckController.java`:24-37

```java
    @GetMapping("/health/jdbc")
    public ResponseEntity<String> checkJdbcConnection() {
        log.info("Checking jdbc connection");
        try (Connection connection = dataSource.getConnection()) {
            if (connection.isValid(2)) {
                return new ResponseEntity<>("JDBC connection is healthy", HttpStatus.OK);
            } else {
                return new ResponseEntity<>("JDBC connection is not valid", HttpStatus.INTERNAL_SERVER_ERROR);
            }
        } catch (SQLException e) {
            log.error("Failed to get JDBC connection", e);
            return new ResponseEntity<>("Failed to get JDBC connection: " + e.getMessage(), HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }
```

**File:** `src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java`:231-248

```java
    @AfterThrowing(value = "transientItemControllerPointCut() || itemHierarchyControllerPointCut()||itemCreateItemControllerPointCut()||distributionControllerPointCut()||" +
            "complianceControllerPointCut()||itemControllerPointCut()||masterDataControllerPointCut() ||ImtDataControllerPointCut() || maintenanceControllerPointCut() || draftWarehouseControllerPointCut() || draftSellingAttributesPointCut()"
            + "|| itemDetailV3ControllerPointCut() || itemDetailV3GraphQLControllerPointCut() ||internalControllerPointCut() || advanceSearchControllerPointCut() || imageControllerPointCut() || ingredientsControllerPointCut() || itemErrorControllerPointCut() || ingredientAttributesFilesControllerPointCut() || egControllerPointCut() || gtinValidationCommonControllerPointCut() || warehouseLikeCicControllerPointCut()", throwing = "ex")

    public void itemAuditForException(JoinPoint joinPoint, Exception ex) throws Throwable {
        Object[] signatureArgs = joinPoint.getArgs();
        String token = Optional.ofNullable(httpServletRequest.getHeader(authToken)).orElse(null);
        String authRole = Optional.ofNullable(RequestContextManager.getValue(GlobalConstants.AUTHROLE)).map(String::valueOf).orElse(null);
        Map<String, Object> headers = Collections.list(httpServletRequest.getHeaderNames()).stream()
                .filter(header -> !StringUtils.equalsIgnoreCase(header, authToken))
                .collect(Collectors.toMap(header -> header, header -> httpServletRequest.getHeader(header)));

        Object requestBody = Arrays.stream(signatureArgs)
                .filter(obj -> !(obj instanceof String || obj instanceof List || Optional.ofNullable(obj).isEmpty()))
                .findFirst()
                .orElse(null);

        log.error("@@- After AfterThrowing - Exception : {}", ExceptionUtils.getStackTrace(ex));
```

**Fix:**

*Target `src/main/java/com/albertsons/meitem/utils/LogRedaction.java` (new file).*

```java
package com.albertsons.meitem.utils;

import java.lang.reflect.Array;
import java.util.Collection;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

/** Decides which request and method data may appear in logs and stored diagnostics. */
public final class LogRedaction {

    public static final String REDACTED = "[REDACTED]";

    private static final Set<String> SENSITIVE_HEADER_NAMES = Set.of(
            "authorization", "authorization-msp", "proxy-authorization", "cookie", "set-cookie",
            "ocp-apim-subscription-key", "subscriptionkey", "x-api-key");

    private static final String[] SENSITIVE_NAME_PARTS = {"token", "secret", "password", "apikey", "api-key", "subscription-key", "signature"};

    private LogRedaction() {
    }

    public static boolean isSensitiveHeader(String headerName) {
        if (headerName == null) {
            return false;
        }
        String name = headerName.toLowerCase(Locale.ROOT);
        if (SENSITIVE_HEADER_NAMES.contains(name)) {
            return true;
        }
        for (String part : SENSITIVE_NAME_PARTS) {
            if (name.contains(part)) {
                return true;
            }
        }
        return false;
    }

    public static String headerValueForLog(String headerName, String headerValue) {
        return isSensitiveHeader(headerName) ? REDACTED : headerValue;
    }

    /** Type and size only, never the value itself. */
    public static String describeForLog(Object value) {
        if (value == null) {
            return "null";
        }
        if (value instanceof CharSequence text) {
            return "String(length=" + text.length() + ")";
        }
        if (value instanceof Collection<?> collection) {
            return value.getClass().getSimpleName() + "[size=" + collection.size() + "]";
        }
        if (value instanceof Map<?, ?> map) {
            return value.getClass().getSimpleName() + "[size=" + map.size() + "]";
        }
        if (value.getClass().isArray()) {
            return value.getClass().getComponentType().getSimpleName() + "[length=" + Array.getLength(value) + "]";
        }
        return value.getClass().getSimpleName();
    }
}
```

A small helper that decides whether a header carries a credential (fixed names such as Authorization and the APIM subscription key, plus any name containing token, secret, password, api key, subscription key or signature) and describes a value by type and size only. On its own it changes nothing; the logging edits use it.

*Target `src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java`:206-220.*

```java
import com.albertsons.meitem.utils.LogRedaction;

    private String getHeaderKeyValuePairs(HttpServletRequest request) {
        Enumeration<String> headerNames = request.getHeaderNames();
        StringBuilder headerKeyValuePairs = new StringBuilder();

        while (headerNames.hasMoreElements()) {
            String headerName = headerNames.nextElement();
            // Header names stay visible; credential values are replaced.
            String headerValue = LogRedaction.headerValueForLog(headerName, request.getHeader(headerName));
            headerKeyValuePairs.append(headerName).append(":").append(headerValue);

            if (headerNames.hasMoreElements()) {
                headerKeyValuePairs.append(", ");
            }
        }

        return headerKeyValuePairs.toString();

    }
```

The per-request completion log line keeps every header name but replaces the values of credential headers with a fixed marker, so bearer tokens and subscription keys no longer reach log storage. The rest of the line (URI, method, status, latency, exception) is unchanged.

*Target `src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java`:231-248.*

```java
import com.albertsons.meitem.utils.LogRedaction;

    // itemAuditForException and itemAudit both replace their inline header stream with this call:
    //     Map<String, Object> headers = auditHeaders();
    private Map<String, Object> auditHeaders() {
        return Collections.list(httpServletRequest.getHeaderNames()).stream()
                .filter(header -> !StringUtils.equalsIgnoreCase(header, authToken))
                .filter(header -> !LogRedaction.isSensitiveHeader(header))
                .collect(Collectors.toMap(header -> header, header -> httpServletRequest.getHeader(header)));
    }
```

Both audit advices build their header map through one helper that, besides the authorization header it already drops, also drops credential headers. The audit record keeps every other header, the request body, status, user and trace values; the stack-trace log line on failure is unchanged.

*Target `src/main/java/com/albertsons/meitem/aspect/LatencyPerformanceMonitor.java`:74-97.*

```java
import com.albertsons.meitem.utils.LogRedaction;

    // objectToString is no longer called and is deleted; collections keep today's type-and-size form.
    private String toReturnValStr(Object returnVal) {
        if (returnVal instanceof Collection) {
            @SuppressWarnings("rawtypes")
            Collection returnValCol = (Collection) returnVal;
            String returnValFirstElementClassName = "";
            if (!returnValCol.isEmpty()) {
                Object returnValFirstElementObj = returnValCol.iterator().next();
                if (returnValFirstElementObj != null) {
                    returnValFirstElementClassName = returnValFirstElementObj.getClass().getSimpleName();
                }
            }
            return new StringBuilder().append(returnVal.getClass().getSimpleName()).append("<")
                    .append(returnValFirstElementClassName).append(">[").append(Integer.toString(returnValCol.size()))
                    .append("]").toString();
        } else if (returnVal != null && returnVal.getClass().isArray()) {
            return "";
        } else {
            return LogRedaction.describeForLog(returnVal);
        }
    }

    private String createArgsMessage(Object[] args) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < args.length; i++) {
            sb.append(", arg");
            sb.append(i);
            sb.append("='");
            sb.append(StringEscapeUtils.escapeHtml4(LogRedaction.describeForLog(args[i])));
            sb.append("'");
        }
        return sb.toString();
    }
```

The debug latency line describes method arguments and non-collection return values by type and size instead of printing them, so customer data, tokens and payloads never appear even when debug logging is switched on for diagnosis. Timing, class, method, exception class and collection summaries stay as they are.

*Target `src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java`:29-79.*

```java
                String requestBody = IOUtils.toString(wrappedRequest.getInputStream(), wrappedRequest.getCharacterEncoding());
                // The body is still inspected below; only its size is logged.
                logger.info(Logger.EVENT_SUCCESS, String.format("Request body received: %d characters", requestBody.length()));
```

The filter still reads and inspects the body exactly as before, but logs only its length instead of the full body of every non-multipart POST and PUT. Only the log statement changes; when the buffering change has already reshaped how the body is read, keep that version and replace only this statement.

*Target `src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java`:22-32.*

```java
import com.albertsons.meitem.utils.LogRedaction;

                // Inside the send-completion callback of sendMessage: the outcome lines name the message size, not its content.
                if (ex != null) {
                    log.info("Unable to send message {} due to : {}", LogRedaction.describeForLog(message), ex.getMessage());
                } else if (result != null) {
                    log.info("Sent message {} with offset=[{}]", LogRedaction.describeForLog(message), result.getRecordMetadata().offset());
                }
```

The success and failure lines written when a send completes name the message type and size instead of printing the whole message. The send, its outcome handling and every other statement belong to the producer outcome change; this edit replaces only the message text in those log statements, in whatever form that change leaves them.

*Target `src/main/java/com/albertsons/meitem/configuration/APIMConfig.java`:12-19.*

```java
import lombok.ToString;

@Data
@Configuration
//@PropertySources
        //({@PropertySource(value="classpath:application.yml", factory = YmlPropertySourceFactory.class)})
@ConfigurationProperties
public class APIMConfig {
    // Both maps carry credentials (client secret, subscription key).
    @ToString.Exclude
    private Map<String,String> apim;
    @ToString.Exclude
    private Map<String,String> apimApiHeader;
}
```

Both credential maps are excluded from the Lombok-generated toString, so printing or logging the configuration object never shows the client secret or the subscription key. Getters, setters, equals, hashCode and binding are unchanged. A class-level validation annotation added by the configuration-validation change merges with these field annotations.

*Target `src/main/resources/application.yml`:282-302.*

```yaml
logging:
  level:
    org:
      springframework:
        web: INFO
        data:
          mongodb:
            core:
              MongoTemplate: INFO
    com:
      albertsons:
        meitem:
          interceptor: DEBUG
          aspect: INFO
          service:
            bulkitemupload: DEBUG
          controller:
            item:
              bulkupload: DEBUG
```

Lowers three categories from DEBUG to INFO in the shared configuration: Spring web request handling, MongoTemplate (which logs every query with its values) and the aspect package (which enables the argument and return value latency line). The other levels and the log pattern stay as they are; merge these values into the existing logging mapping. Operators can still raise a level temporarily through the standard LOGGING_LEVEL environment variables.

*Target `src/main/java/com/albertsons/meitem/controller/item/HealthCheckController.java`:24-37.*

```java
    @GetMapping("/health/jdbc")
    public ResponseEntity<String> checkJdbcConnection() {
        log.info("Checking jdbc connection");
        try (Connection connection = dataSource.getConnection()) {
            if (connection.isValid(2)) {
                return new ResponseEntity<>("JDBC connection is healthy", HttpStatus.OK);
            } else {
                return new ResponseEntity<>("JDBC connection is not valid", HttpStatus.INTERNAL_SERVER_ERROR);
            }
        } catch (SQLException e) {
            // The cause stays in the log; callers get a fixed message without database detail.
            log.error("Failed to get JDBC connection", e);
            return new ResponseEntity<>("Failed to get JDBC connection", HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }
```

On a connection failure the diagnostic endpoint answers with a fixed message and the same 500 status; the database error message stays in the application log only. The connection check, its validity timeout and every other response are unchanged, and the endpoint is not added to any probe group.

**Notes:** Operators lose full headers, bodies, and arguments they may use for incident analysis, so confirm that searches, dashboards, and alerts do not depend on them. The credential header rule matches names only, so a token under an unlisted header name stays visible. Undo each edit independently; log levels can also be raised at runtime through `LOGGING_LEVEL` environment variables.

**MSFT Reference:** [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices)

---

#### P2-006: Storage credentials: test configuration commits an account key and a SAS signature, and one static read SAS is appended to URLs returned to callers and DCAT

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Test configuration commits a storage account key and a SAS signature, and one static read token is appended to every image URL returned to callers.

**What does this solve:** No credential remains in repository configuration, a test catches new ones, and returned image links can stop sharing one reusable token across every blob.

**Impact:** Anyone with repository access holds a storage key and signature for the test account, and the production read token grants every blob it covers to any holder until a restart rotates it.

**Recommended Fix:** Replace the test values with emulator placeholders and add a guard test that fails on a committed account key or signed query; route image URL signing through one signer that reproduces today's token by default and, once agreed, issues per-blob read-only signatures with a bounded lifetime.

**File:** `src/test/resources/application-test.yml`:135-135

```yaml
    connection-string: DefaultEndpointsProtocol=https;AccountName=meitemdevdev1st01;AccountKey=[REDACTED];EndpointSuffix=core.windows.net
```

**File:** `src/test/resources/application-test.yml`:54-54

```yaml
blobStorageUrl: https://meitemdevdev4st01.blob.core.windows.net/digitalasset?[REDACTED-SAS-QUERY]
```

**File:** `src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java`:249-257

```java
    public static List<ImageTemplateV2> encodeImageUrl(List<ImageTemplateV2> resultImageTemplateList, String readonlySasToken) {
        for (ImageTemplateV2 obj : resultImageTemplateList) {
            String imageUrl = obj.getImageUrl();
            if (imageUrl != null && !"".equalsIgnoreCase(imageUrl)) {
                if (GlobalConstants.IMAGE_SOURCE_VENDOR.equalsIgnoreCase(obj.getImageSource())
                        || GlobalConstants.IMAGE_SOURCE_GENAI.equalsIgnoreCase(obj.getImageSource())) {
                    imageUrl = imageUrl.concat("?").concat(readonlySasToken);
                }
                obj.setImageUrl(imageUrl);
```

**File:** `src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java`:1029-1044

```java
	private DCATUpdateImageRequest getBlobUrlsByUpc(String upc) {
		List<ItemImageMetaDataModel_V3> itemImageMetaDataModel_v3List = itemImageMetadataV3Repository.findByUpc(upc);
		List<DCATImage> blobUrlList = new ArrayList<>();
		Map<String, String> validImageTypes = imageDQConfig.getDcatValidImageTypes();
		itemImageMetaDataModel_v3List.forEach(imageMetadata -> {
		if(imageMetadata.getImageType()!=null && validImageTypes.containsKey(imageMetadata.getImageType()))
		{
				DCATImage dcatImage = new DCATImage();
				//dcatImage.setImagePath(imageMetadata.getImageUrl().concat("?").concat(sasToken));
				dcatImage.setImagePath(imageMetadata.getImageUrl().concat("?").concat(readonlySasToken));
				dcatImage.setImageType(validImageTypes.get(imageMetadata.getImageType()));
				blobUrlList.add(dcatImage);
			}
		});

		return new DCATUpdateImageRequest(blobUrlList,upc);
```

**File:** `src/main/resources/application.yml`:303-308

```yaml
azure:
  storage:
    connection-string: ${AZURE_STORAGE_CONNECTION_STRING}
    blob-container-name: ${AZURE_BLOB_CONTAINER_NAME}
    account-name: ${AZURE_ACCOUNT_NAME}
    account-key: ${AZURE_ACCOUNT_KEY}
```

**File:** `src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java`:70-74

```java
	@Value("${sasToken}")
    String sasToken;

	@Value("${readonlySasToken}")
	String readonlySasToken;
```

**Fix:**

*Target `src/test/resources/application-test.yml`:135-135.*

```yaml
# source/src/test/resources/application-test.yml: only these two values change; every other key stays.
blobStorageUrl: http://127.0.0.1:10000/devstoreaccount1/digitalasset
azure:
  storage:
    # Local storage-emulator form: no account key is committed for tests.
    connection-string: UseDevelopmentStorage=true
    blob-container-name: digital-asset-container
    account-name: test
    account-key: test
```

Replaces the committed storage connection string (which carries an account key) with the storage-emulator form and the committed blob URL (which carries a signed query) with a plain emulator URL. No test reads these values over the network: the full-context and web-slice tests that load this profile do not create the blob clients, and the unit tests that need a connection string set their own. The committed values stay in version history until the owners revoke them.

*Target `src/main/java/com/albertsons/meitem/utils/ImageUrlSigner.java` (new file).*

```java
package com.albertsons.meitem.utils;

/** Turns a stored blob URL into the URL handed to API callers and partners. */
@FunctionalInterface
public interface ImageUrlSigner {

    String sign(String blobUrl);

    /** Today's behavior: the one configured read token appended to every URL. */
    static ImageUrlSigner staticToken(String readonlySasToken) {
        return blobUrl -> blobUrl.concat("?").concat(readonlySasToken);
    }
}
```

A one-method contract that turns a stored blob URL into the URL handed out, with a factory for today's behavior (append the configured read token). On its own it changes nothing.

*Target `src/main/java/com/albertsons/meitem/utils/PerBlobReadSasSigner.java` (new file).*

```java
package com.albertsons.meitem.utils;

import com.azure.storage.blob.BlobServiceClient;
import com.azure.storage.blob.BlobServiceClientBuilder;
import com.azure.storage.blob.BlobUrlParts;
import com.azure.storage.blob.sas.BlobSasPermission;
import com.azure.storage.blob.sas.BlobServiceSasSignatureValues;
import com.azure.storage.common.StorageSharedKeyCredential;

import java.time.Clock;
import java.time.Duration;
import java.time.OffsetDateTime;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/** Signs each image URL with its own short-lived, read-only SAS scoped to that one blob. */
public final class PerBlobReadSasSigner implements ImageUrlSigner {

    private final StorageSharedKeyCredential credential;
    private final Duration ttl;
    private final Clock clock;
    private final Map<String, BlobServiceClient> clientsByEndpoint = new ConcurrentHashMap<>();

    public PerBlobReadSasSigner(StorageSharedKeyCredential credential, Duration ttl) {
        this(credential, ttl, Clock.systemUTC());
    }

    PerBlobReadSasSigner(StorageSharedKeyCredential credential, Duration ttl, Clock clock) {
        if (ttl == null || ttl.isZero() || ttl.isNegative()) {
            throw new IllegalArgumentException("Image URL SAS lifetime must be positive");
        }
        this.credential = credential;
        this.ttl = ttl;
        this.clock = clock;
    }

    @Override
    public String sign(String blobUrl) {
        BlobUrlParts parts = BlobUrlParts.parse(blobUrl);
        if (!credential.getAccountName().equalsIgnoreCase(parts.getAccountName())) {
            throw new IllegalArgumentException("Image URL is not in the signing storage account");
        }
        String endpoint = parts.getScheme() + "://" + parts.getHost();
        // Signing is local; the client is only used to address the blob, so one per endpoint is enough.
        BlobServiceClient service = clientsByEndpoint.computeIfAbsent(endpoint,
                e -> new BlobServiceClientBuilder().endpoint(e).credential(credential).buildClient());
        BlobServiceSasSignatureValues values = new BlobServiceSasSignatureValues(
                OffsetDateTime.now(clock).plus(ttl), new BlobSasPermission().setReadPermission(true));
        String sas = service.getBlobContainerClient(parts.getBlobContainerName())
                .getBlobClient(parts.getBlobName())
                .generateSas(values);
        return blobUrl.concat("?").concat(sas);
    }
}
```

Signs every URL separately with a read-only signature scoped to that single blob and valid only for the configured lifetime, using the storage SDK already on the classpath. A URL outside the signing account is refused rather than signed with the wrong account. Signing is a local computation; no network call is made.

*Target `src/main/java/com/albertsons/meitem/configuration/ImageUrlSigningConfiguration.java` (new file).*

```java
package com.albertsons.meitem.configuration;

import com.albertsons.meitem.utils.ImageUrlSigner;
import com.albertsons.meitem.utils.PerBlobReadSasSigner;
import com.azure.storage.common.StorageSharedKeyCredential;
import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.convert.DurationStyle;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class ImageUrlSigningConfiguration {

    static final String STATIC_TOKEN = "static-token";
    static final String PER_BLOB_READ = "per-blob-read";

    @Bean
    public ImageUrlSigner imageUrlSigner(@Value("${azure.storage.image-url-signing.mode:static-token}") String mode,
                                         @Value("${readonlySasToken}") String readonlySasToken,
                                         @Value("${azure.storage.image-url-signing.account-name:}") String accountName,
                                         @Value("${azure.storage.image-url-signing.account-key:}") String accountKey,
                                         @Value("${azure.storage.image-url-signing.ttl:}") String ttl) {
        if (STATIC_TOKEN.equals(mode)) {
            return ImageUrlSigner.staticToken(readonlySasToken);
        }
        if (PER_BLOB_READ.equals(mode)) {
            if (StringUtils.isAnyBlank(accountName, accountKey, ttl)) {
                throw new IllegalStateException("azure.storage.image-url-signing account-name, account-key and ttl are required in mode " + PER_BLOB_READ);
            }
            return new PerBlobReadSasSigner(new StorageSharedKeyCredential(accountName, accountKey), DurationStyle.detectAndParse(ttl));
        }
        throw new IllegalStateException("Unsupported azure.storage.image-url-signing.mode: " + mode);
    }
}
```

Creates the signer used by the image services. Unless the deployment selects the per-blob mode, it returns today's single-token behavior. In per-blob mode it requires the signing account, key and lifetime and fails startup when any is missing or the mode is unknown, so the application never runs with half-configured signing.

*Target `src/main/resources/application.yml`:303-308.*

```yaml
azure:
  storage:
    image-url-signing:
      # static-token keeps today's single read token; per-blob-read signs each returned URL on its own.
      mode: ${IMAGE_URL_SIGNING_MODE:static-token}
      account-name: ${IMAGE_URL_SIGNING_ACCOUNT_NAME:}
      account-key: ${IMAGE_URL_SIGNING_ACCOUNT_KEY:}
      ttl: ${IMAGE_URL_SIGNING_TTL:}
```

Adds the signing settings under the existing azure.storage mapping. The mode defaults to today's single token; the account, key and lifetime are deployment values that are read only in per-blob mode, so blank defaults change nothing. The key is a secret reference filled from the secret store and never committed.

*Target `src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java`:249-257.*

```java
    public static AllTypeImageURLResponse buildTemplateResponseV3(List<ItemImageMetaDataModel_V3> modelList, List<ImageTemplateV2> imageTemplates, String readonlySasToken) {
        return buildTemplateResponseV3(modelList, imageTemplates, ImageUrlSigner.staticToken(readonlySasToken));
    }

    public static AllTypeImageURLResponse buildTemplateResponseV3(List<ItemImageMetaDataModel_V3> modelList, List<ImageTemplateV2> imageTemplates, ImageUrlSigner imageUrlSigner) {
        AllTypeImageURLResponse response = new AllTypeImageURLResponse();
        response.setUpc(modelList.get(0).getUpc());
        response.setVendorId(modelList.get(0).getVendorId());
        List<ImageTemplateV2> filteredImages = filterValidImageSourceV2(modelList, imageTemplates, imageUrlSigner);
        response.setResponseCollection(filteredImages.toArray(ImageTemplateV2[]::new));
        return response;
    }

    public static List<ImageTemplateV2> filterValidImageSourceV2(List<ItemImageMetaDataModel_V3> imagesList,
                                                                 List<ImageTemplateV2> adamImageTemplates,
                                                                 String readonlySasToken) {
        return filterValidImageSourceV2(imagesList, adamImageTemplates, ImageUrlSigner.staticToken(readonlySasToken));
    }

    public static List<ImageTemplateV2> filterValidImageSourceV2(List<ItemImageMetaDataModel_V3> imagesList,
                                                                 List<ImageTemplateV2> adamImageTemplates,
                                                                 ImageUrlSigner imageUrlSigner) {

        List<ItemImageMetaDataModel_V3> ODSImagesList = imagesList == null ? Collections.emptyList() : imagesList;
        List<ImageTemplateV2> adamImagesList = adamImageTemplates == null ? Collections.emptyList() : adamImageTemplates;

        // 1) Collect image types present in ODS/imagesList (null-safe, case-insensitive)
        Set<String> odsImageTypes = ODSImagesList.stream()
                .filter(Objects::nonNull)
                .map(ItemImageMetaDataModel_V3::getImageType)
                .filter(Objects::nonNull)
                .map(type -> type.trim().toLowerCase(Locale.ROOT))
                .collect(Collectors.toSet());

        // 2) Keep only ADAM images whose type is NOT present in ODSImagesList
        List<ImageTemplateV2> filteredAdamImagesList = adamImagesList.stream()
                .filter(Objects::nonNull)
                .filter(adam -> adam.getImageType() != null && !adam.getImageType().isBlank())
                .filter(adam -> !odsImageTypes.contains(adam.getImageType().trim().toLowerCase(Locale.ROOT)))
                .toList();

        // 3) Map imagesList to ImageTemplateV2 and combine with filtered ADAM images
        List<ImageTemplateV2> adamAndOdsList = ODSImagesList.stream()
                .filter(Objects::nonNull)
                .map(i -> new ImageTemplateV2(
                        i.getId(),
                        i.getImageSequence(),
                        i.getImageUrl(),
                        i.getImageType(),
                        i.getImageSource(),
                        i.getAlttext(),
                        i.getFileSize(),
                        i.getFileName(),
                        i.getChangeInfo(),
                        true))
                .collect(Collectors.toCollection(ArrayList::new));

        adamAndOdsList.addAll(filteredAdamImagesList);
        log.info("Size of imageTemplates List : {}", adamAndOdsList.size());
        encodeImageUrl(adamAndOdsList, imageUrlSigner);

        return adamAndOdsList;
    }

    public static List<ImageTemplateV2> encodeImageUrl(List<ImageTemplateV2> resultImageTemplateList, String readonlySasToken) {
        return encodeImageUrl(resultImageTemplateList, ImageUrlSigner.staticToken(readonlySasToken));
    }

    public static List<ImageTemplateV2> encodeImageUrl(List<ImageTemplateV2> resultImageTemplateList, ImageUrlSigner imageUrlSigner) {
        for (ImageTemplateV2 obj : resultImageTemplateList) {
            String imageUrl = obj.getImageUrl();
            if (imageUrl != null && !"".equalsIgnoreCase(imageUrl)) {
                if (GlobalConstants.IMAGE_SOURCE_VENDOR.equalsIgnoreCase(obj.getImageSource())
                        || GlobalConstants.IMAGE_SOURCE_GENAI.equalsIgnoreCase(obj.getImageSource())) {
                    imageUrl = imageUrlSigner.sign(imageUrl);
                }
                obj.setImageUrl(imageUrl);
            } else {
                obj.setImageUrl(GlobalConstants.EMPTY);
            }
        }
        return resultImageTemplateList;
    }
```

Each of the three static methods gets an overload that takes a signer; the existing token-based methods delegate to it with today's single-token signer, so every current caller and test gets exactly the same URLs. The filtering, mapping and empty-URL handling are copied unchanged; the commented-out encoding block is dropped.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java`:1029-1044.*

```java
import com.albertsons.meitem.utils.ImageUrlSigner;

	@Value("${readonlySasToken}")
	String readonlySasToken;

	@Autowired(required = false)
	private ImageUrlSigner imageUrlSigner;

	// Without a signer bean (plain unit tests) the configured read token is appended as today.
	private String signedImageUrl(String blobUrl) {
		ImageUrlSigner signer = imageUrlSigner != null ? imageUrlSigner : ImageUrlSigner.staticToken(readonlySasToken);
		return signer.sign(blobUrl);
	}

	// getItemImagesData_V3
						itemImageResponse_V3.setImageUrl(URLEncoder.encode(signedImageUrl(imageUrlInDB), UTF8ENCODING));
	// convertToResponseModel
				reponse_V3.setImageUrl(URLEncoder.encode(signedImageUrl(obj.getImageUrl()), UTF8ENCODING));
	// convertToResponseModel_V4
				reponse_V4.setImageUrl(URLEncoder.encode(signedImageUrl(obj.getImageUrl()), UTF8ENCODING));
	// getBlobUrlsByUpc (request sent to DCAT)
				dcatImage.setImagePath(signedImageUrl(imageMetadata.getImageUrl()));
```

The four places that append the read token (two image responses, the validation responses and the request sent to DCAT) call one helper that uses the configured signer and falls back to today's token when no signer bean exists. Only those statements change; the surrounding methods keep their structure, encoding and error handling.

*Target `src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java`:70-74.*

```java
import com.albertsons.meitem.utils.ImageUrlSigner;

	@Value("${readonlySasToken}")
	String readonlySasToken;

	@Autowired(required = false)
	private ImageUrlSigner imageUrlSigner;

	// Without a signer bean (plain unit tests) the configured read token is appended as today.
	private String signedImageUrl(String blobUrl) {
		ImageUrlSigner signer = imageUrlSigner != null ? imageUrlSigner : ImageUrlSigner.staticToken(readonlySasToken);
		return signer.sign(blobUrl);
	}

	// uploadItemImage_V3, response loop
				reponse_V3.setImageUrl(URLEncoder.encode(signedImageUrl(eachMongoRecord.getImageUrl()), "UTF-8"));
```

The upload response builds each returned image URL through the same helper; only that statement and the new field and helper are added.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageMetaDataServiceImpl.java`.*

```java
import com.albertsons.meitem.utils.ImageUrlSigner;

  @Value("${readonlySasToken}")
  private String readonlySasToken;

  @Autowired(required = false)
  private ImageUrlSigner imageUrlSigner;

  // getImageTemplateURLs_V2, last statement
    return ImageTemplateUtil.buildTemplateResponseV3(itemImageModelList, new ArrayList<>(),
        imageUrlSigner != null ? imageUrlSigner : ImageUrlSigner.staticToken(readonlySasToken));
```

The image template response passes the configured signer (or today's token when no signer bean exists) to the template builder instead of the raw token.

**Notes:** Removing the committed values does not invalidate them: the owners must revoke the signature and rotate the account key, because both remain in version history. Per-blob signatures expire, so stored links and DCAT image fetches must complete within the lifetime. Undo signing by setting `IMAGE_URL_SIGNING_MODE` back to static-token.

**MSFT Reference:** [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices)

### Config Server / Startup Configuration

#### P2-007: Declared health, metrics and Kafka keys never bind or are never read, and bound configuration classes are not validated

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Declared health-detail, status-mapping, metrics-export, and Kafka keys never bind or are never read, and bound configuration classes are not validated.

**What does this solve:** The configuration describes what the application actually does, a required but unused environment variable disappears, and, once agreed, missing API Management settings fail at startup.

**Impact:** Operators reading the configuration expect full health details and a custom status mapping that never apply, and missing or empty values reach clients at runtime instead of failing at startup.

**Recommended Fix:** Remove the unbound health keys and state `show-details: never` under `management.endpoint.health`, move Prometheus export to `management.prometheus.metrics.export` with today's values, remove the unread keys and field, and, once agreed, apply the declared detail setting and validate API Management settings at startup.

**File:** `src/main/resources/application.yml`:18-18

```yaml
    show-details: always
```

**File:** `src/main/resources/application.yml`:25-30

```yaml
    status:
      http-mapping:
        UP: 200
        UNKNOWN: 400
        DOWN: 500
        OUT_OF_SERVICE: 503
```

**File:** `src/main/resources/application.yml`:39-42

```yaml
    export:
      prometheus:
        enabled: true
        step: 60
```

**File:** `src/main/resources/application.yml`:167-173

```yaml
  kafka:
    producer:
      topic: ${MEITEM_TOPIC_NAME}
      username: ${PUBLISHER_USER_NAME}
      password: ${PUBLISHER_PASSWORD}
      optiva:
        topic: ${MEITEM_OPTIVA_TOPIC_NAME}
```

**File:** `src/main/java/com/albertsons/meitem/configuration/APIMConfig.java`:12-19

```java
@Data
@Configuration
//@PropertySources
        //({@PropertySource(value="classpath:application.yml", factory = YmlPropertySourceFactory.class)})
@ConfigurationProperties
public class APIMConfig {
    private Map<String,String> apim;
    private Map<String,String> apimApiHeader;
```

**Fix:**

*Target `src/main/resources/application.yml`:18-18.*

```yaml
# show-details and status.http-mapping are deleted from management.health, where Spring Boot has no such properties.
management:
  health:
    db:
      enabled: false
    diskspace:
      enabled: false
    # Kept as it is while present; once the readiness fix has moved it to management.endpoint.health.probes.enabled it is not added back.
    probes:
      enabled: true
  endpoint:
    health:
      show-details: never
      # Probe settings and groups that the readiness fix adds here stay next to show-details.
```

Removes show-details and status.http-mapping from management.health, where Spring Boot has no such properties, and states the effective behavior under the real key: management.endpoint.health.show-details is never, which is the default in force today, and the status mapping stays the default (DOWN and OUT_OF_SERVICE answer 503, everything else 200). Health responses do not change; the configuration now says what the application does. Merge guidance: the readiness fix edits the same management block. This edit keeps the probes switch under management.health exactly as it is, so applying this fix alone never switches the probes off, keeps db and diskspace, and leaves any probe keys the readiness fix has added under management.endpoint.health in place, so one management.endpoint.health mapping holds both sets of keys.

*Target `src/main/resources/application.yml`:39-42.*

```yaml
management:
  prometheus:
    metrics:
      export:
        enabled: true
        step: 1m
```

Replaces the renamed management.metrics.export.prometheus keys, which no longer bind, with management.prometheus.metrics.export. The values are today's effective defaults (export enabled, step one minute). The step is written as 1m on purpose: the step property is a Duration without a unit annotation, so the old literal 60 would now bind as 60 milliseconds and change the step. Remove the old management.metrics.export block.

*Target `src/main/resources/application.yml`:18-18.*

```yaml
management:
  endpoint:
    health:
      show-details: always
```

Applies the declared intent of showing full health details. Because the management paths require no authentication, this exposes component details to any caller, so it needs security approval; if approved, when-authorized is the safer value once management paths require authentication. It ships together with its own test class, whose presence also lets the configuration-keys test expect always instead of never.

*Target `src/main/resources/application.yml`:25-30.*

```yaml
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

Applies the declared status mapping under the real key. Kubernetes treats both 500 and 503 as probe failures, but gateways and monitors may treat them differently, and UNKNOWN would answer 400 instead of 200, so platform owners must approve the new status meaning.

*Target `src/main/resources/application.yml`:167-173.*

```yaml
# The unread top-level getBPNFromAPIMURL key is deleted together with its unused field.
meitem:
  kafka:
    producer:
      username: ${PUBLISHER_USER_NAME}
      password: ${PUBLISHER_PASSWORD}
      optiva:
        topic: ${MEITEM_OPTIVA_TOPIC_NAME}
```

Removes two keys that no code reads: meitem.kafka.producer.topic (the publisher reads only the optiva topic) and the top-level getBPNFromAPIMURL (bound only to an unused field). Spring resolves placeholders only when a key is read, so the unread MEITEM_TOPIC_NAME never mattered; GETBPNFROMAPIMURL, however, is required today because of the unused field, so the key and the field are removed together. Merge guidance: the Kafka producer block belongs to the Kafka publishing work; this edit deletes only the topic line and must not reintroduce a topic key without a reader.

*Target `src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageMetaDataServiceImpl.java`.*

```java
  @Value("${getBPNFromDCATURL}")
  private String getBPNFromDCATURL;

  @Value("${sasToken}")
  private String sasToken;
```

Deletes the @Value field getBPNFromAPIMURL, which no method reads; the neighbouring fields stay unchanged. This removes a required environment variable that has no effect.

*Target `src/main/java/com/albertsons/meitem/configuration/APIMConfig.java`:12-19.*

```java
package com.albertsons.meitem.configuration;

import com.albertsons.meitem.factory.YmlPropertySourceFactory;
import jakarta.validation.constraints.NotEmpty;
import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.PropertySource;
import org.springframework.context.annotation.PropertySources;
import org.springframework.validation.annotation.Validated;

import java.util.Map;

@Data
@Validated
@Configuration
//@PropertySources
        //({@PropertySource(value="classpath:application.yml", factory = YmlPropertySourceFactory.class)})
@ConfigurationProperties
public class APIMConfig {
    @NotEmpty
    private Map<String,String> apim;
    @NotEmpty
    private Map<String,String> apimApiHeader;
}
```

Validates the APIM settings at startup so an empty apim or apimApiHeader map stops the application with a clear binding error instead of failing later on DCAT and APIM token calls. This is a new startup failure outcome, so it ships only after approval. Merge guidance: the field-level ToString exclusion added by the credential-handling work stays on the same fields; this edit adds only the class-level @Validated and the @NotEmpty constraints.

**Notes:** Copying the metrics step as 60 instead of 1m binds it as 60 milliseconds, so keep the duration unit. Validating the API Management settings fails startup in any environment whose maps are empty today. Deployment overrides of the old keys never bound either and should be cleaned up.

**MSFT Reference:** [External Configuration Store pattern](https://learn.microsoft.com/azure/architecture/patterns/external-configuration-store)

### Build / Packaging

#### P2-008: Pinned library versions diverge from the Spring Boot 3.3.4 BOM without context-level regression tests

**Priority: P2 - Improvement / Best Practice**

**Resiliency Related:** No

**Issue:** Test, retry, AOP, actuator, metrics, and security libraries are pinned to versions that diverge from the Spring Boot 3.3.4 line, without context-level regression tests.

**What does this solve:** Removes library combinations from different framework generations and adds a smoke test that detects a version move that breaks retry, metrics, or Boot module consistency.

**Impact:** Mixed framework, actuator, retry, and test-library versions can change health, retry, and client behavior on upgrade without any test noticing.

**Recommended Fix:** Take test dependency versions from Spring Boot dependency management, remove the duplicate AOP starter, manage spring-retry, declare the Prometheus meter registry once, keep kafka-clients 3.9.1, and add `DependencyAlignmentSmokeTest`; align the actuator and security pins once their release lines are chosen.

**File:** `build.gradle`:101-108

```groovy
    testImplementation 'org.springframework.boot:spring-boot-starter-test:2.5.4'
    testImplementation 'org.springframework.kafka:spring-kafka-test:3.2.4'
    testImplementation 'org.mockito:mockito-core:4.5.1'
    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:3.5.4'
    testImplementation 'io.projectreactor:reactor-test:3.6.0'
    testImplementation 'org.springframework.security:spring-security-test'
    testImplementation 'com.squareup.okhttp3:mockwebserver:4.9.3'
    testImplementation 'com.squareup.okhttp3:okhttp:4.9.3'
```

**File:** `build.gradle`:46-48

```groovy
    implementation 'org.springframework.boot:spring-boot-starter-aop:3.2.5'
    implementation 'org.springframework.retry:spring-retry:1.3.1'
    implementation 'org.springframework.kafka:spring-kafka:3.2.4'
```

**File:** `build.gradle`:87-99

```groovy
    implementation 'org.springframework.security:spring-security-oauth2-resource-server:6.3.4'
    implementation 'org.springframework.boot:spring-boot-starter-oauth2-client'
    implementation 'org.togglz:togglz-spring-boot-starter:4.4.0'
    implementation 'org.springframework.boot:spring-boot-starter-graphql'
    implementation 'com.graphql-java:graphql-java-extended-scalars:22.0'
    implementation 'org.springframework.boot:spring-boot-actuator-autoconfigure:3.3.11'
    implementation 'org.apache.kafka:kafka-clients:3.9.1'
    implementation 'commons-beanutils:commons-beanutils:1.11.0'
    implementation 'org.springframework.security:spring-security-crypto:6.3.8'
    implementation 'net.minidev:json-smart:2.5.2'
    implementation 'commons-fileupload:commons-fileupload:1.6.0'
    implementation 'com.albertsons:meitem-core:3.0.9.2-RELEASE-46.0'
    implementation 'com.albertsons:meitem-common-module:1.5.3.8-RELEASE-46.0'
```

**File:** `build.gradle`:58-61

```groovy
    implementation 'org.modelmapper:modelmapper:3.1.0'
    implementation 'org.apache.commons:commons-lang3:3.13.0'
    implementation 'io.micrometer:micrometer-registry-prometheus:1.12.5'
    implementation 'org.apache.directory.studio:org.apache.commons.codec:1.8'
```

**Fix:**

*Target `build.gradle`:101-108.*

```groovy
dependencies {
    // Versions of the test starter, Mockito, JUnit Jupiter and Reactor Test come from the Spring Boot dependency management.
    // The separate mockito-core 4.5.1, junit-jupiter-api 5.9.2 and junit-jupiter-engine 5.9.2 declarations are removed:
    // spring-boot-starter-test brings the managed Mockito and JUnit Jupiter (API, params and engine) of the same release line.
    testImplementation 'org.springframework.boot:spring-boot-starter-test'
    testImplementation 'org.springframework.kafka:spring-kafka-test:3.2.4'
    testImplementation 'de.flapdoodle.embed:de.flapdoodle.embed.mongo:3.5.4'
    testImplementation 'io.projectreactor:reactor-test'
    testImplementation 'org.springframework.security:spring-security-test'
    testImplementation 'com.squareup.okhttp3:mockwebserver:4.9.3'
    testImplementation 'com.squareup.okhttp3:okhttp:4.9.3'
}
```

Takes the test starter, Mockito, JUnit Jupiter and Reactor Test versions from the Spring Boot dependency management. Today the build mixes a Boot 2.5 test starter, Mockito 4.5.1 and JUnit 5.9.2 with Boot 3.3. Both cached 3.3 dependency POMs manage Mockito 5.11.0, and JUnit Jupiter 5.10.x, so every change is an upgrade. spring-kafka-test stays pinned to the spring-kafka release it must match. The embedded-MongoDB and OkHttp test libraries keep their versions because existing tests use them. The repository already selects the inline mock maker, which is Mockito 5's default.

*Target `build.gradle`:46-48.*

```groovy
dependencies {
    implementation 'org.springframework.boot:spring-boot-starter-actuator'
    implementation 'org.springframework.boot:spring-boot-starter-validation'
    // The duplicate spring-boot-starter-aop:3.2.5 line is removed; the unversioned starter declared at the top of this block stays.
    implementation 'org.springframework.retry:spring-retry'
    implementation 'org.springframework.kafka:spring-kafka:3.2.4'
    implementation 'org.springframework.boot:spring-boot-starter-mail'
}
```

Removes the second, versioned spring-boot-starter-aop declaration. The unversioned starter at the top of the block stays, and Spring AOP and AspectJ were already resolved through dependency management. spring-retry now comes from dependency management: the 2.0 line (2.0.6 to 2.0.11 in the cached 3.3 POMs) replaces 1.3.1, which predates Spring Framework 6. The existing @Retryable(value = ..., maxAttemptsExpression = ..., backoff = ...) annotations keep compiling; `value` is a deprecated alias of `retryFor` in 2.0. kafka-clients stays pinned at 3.9.1, because the 3.3 dependency management manages only Kafka 3.7.x and unpinning would downgrade the client the service runs today.

*Target `build.gradle`:58-61.*

```groovy
dependencies {
    // Replaces runtimeOnly 'io.micrometer:micrometer-registry-prometheus' and implementation 'io.micrometer:micrometer-registry-prometheus:1.12.5'.
    // The simpleclient registry keeps today's exposition format and endpoint, with the Micrometer version the Spring Boot dependency management selects.
    runtimeOnly 'io.micrometer:micrometer-registry-prometheus-simpleclient'
}
```

Today the build declares the Prometheus meter registry twice: once unversioned and once pinned to 1.12.5. The 1.12.5 module is the simpleclient-based one, while dependency management selects Micrometer core 1.13.x, so core and meter registry differ. The fix declares the BOM-managed simpleclient meter registry once. It has the same Java package, the same /management/prometheus endpoint and the same exposition format as today, on the same Micrometer version as the core. No main code references a Prometheus class, so runtime scope is enough. Moving to the Prometheus 1.x client meter registry would change the exposition format and stays a separate decision.

*No code proposed; requires the Spring Boot 3.3 patch release (3.3.11 or later) and its managed versions, one Spring Security release line chosen by the security owner, and whether the remaining patch-level pins are security pins.*

**Notes:** Mockito 5 matches varargs more strictly and may fail existing tests; if so, roll back only the test-dependency edit and plan the test updates separately. Unpinning kafka-clients would downgrade it, which is why it stays pinned. Undo by restoring the removed pins.

**MSFT Reference:** [Release engineering and continuous integration (Well-Architected)](https://learn.microsoft.com/azure/well-architected/operational-excellence/release-engineering-continuous-integration)

[Back to Top](#table-of-contents)

# 4. Repository and IaC Evidence Gap Analysis

## Available to review

| Repository-visible configuration | Current evidence | Application resiliency interpretation | Related findings |
|---|---|---|---|
| `application.yml` management block and probe settings | Probes enabled through the deprecated key; liveness group is `livenessState` only and readiness group `readinessState` only; MongoDB contributes only to the aggregate health endpoint; no Kafka, Blob, gateway, or HTTP contributor and no startup group; health detail and status-mapping keys sit under a prefix that never binds | Liveness correctly excludes dependencies, but readiness stays UP when MongoDB is unreachable, and the declared health detail and status mapping never apply | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready), [P2-007](#p2-007-declared-health-metrics-and-kafka-keys-never-bind-or-are-never-read-and-bound-configuration-classes-are-not-validated) |
| Shutdown behavior: absent shutdown keys, `AsyncConfig.java`, `ExecutorConfig.java`, and the static item-list pool | Immediate shutdown applies as the framework default because the key is absent; readiness withdrawal at context close is framework behavior; the default `@Async` executor is not a managed bean and is never drained; the report pool waits up to 600 seconds; bulk upload progress lives only in memory | In-flight requests, queued audit, workflow, and Optiva work, and accepted bulk uploads are lost on every termination | [P1-004](#p1-004-blocking-mongodb-and-http-work-runs-on-the-jvm-common-pool-an-unbounded-queue-executor-a-never-shut-down-static-pool-and-self-invoked-async-methods), [P1-005](#p1-005-termination-and-pod-loss-abandon-in-flight-requests-queued-async-work-and-in-process-bulk-uploads-without-drain-checkpoint-or-recovery) |
| Custom `/item/health/jdbc` endpoint and filters on probe paths | A business endpoint that borrows a Db2 connection and returns the SQL error message to unauthenticated callers; the JWT filter runs on probe paths unless an externally supplied exclusion list names them and then reads a feature flag from the secondary MongoDB database | The endpoint is not part of any probe group but exposes error detail, and probe responses may depend on token validation and a database lookup | [P1-004](#p1-004-blocking-mongodb-and-http-work-runs-on-the-jvm-common-pool-an-unbounded-queue-executor-a-never-shut-down-static-pool-and-self-invoked-async-methods), [P2-005](#p2-005-logs-and-diagnostic-responses-expose-request-headers-request-bodies-method-arguments-secret-bearing-configuration-objects-and-exception-detail) |
| Scheduled jobs and the attribute change stream | Stale-lock and attribute status jobs with no lock or lease; the change stream starts in every instance with no stored resume token; no region, role, or owner setting | Every pod in both regions runs the jobs, and change-stream events missed during a disconnect are lost | [P0-002](#p0-002-stale-lock-jobs-the-attribute-status-job-and-the-attribute-change-stream-run-in-every-pod-of-both-regions-without-ownership-and-lock-cleanup-overwrites-whole-documents) |
| Region and record ownership | No region setting, `owningRegion` field, or shard-key predicate; record-scoped documents are written and queried by id alone; all MongoDB connections share one host setting | Records cannot be assigned to a regional zone, and record-scoped queries span every zone | [P0-003](#p0-003-no-region-identity-or-owningregion-field-exists-so-record-scoped-writes-and-queries-cannot-follow-the-approved-atlas-global-cluster-zone-ownership-contract), [P2-001](#p2-001-telemetry-has-no-region-identity-mongodb-command-metrics-or-propagated-correlation) |
| MongoDB write paths and Blob-plus-metadata writes | Sequential multi-collection deletes and updates without transactions; exists-then-upload and delete-then-update sequences across Blob Storage and MongoDB; read-modify-write without versions | Partial failures leave inconsistent items and orphan files, and concurrent writers lose updates | [P0-004](#p0-004-multi-collection-mongodb-updates-and-deletes-run-as-independent-writes-without-a-transaction-ordering-contract-or-compensation), [P0-005](#p0-005-blob-uploads-and-deletes-and-their-mongodb-metadata-are-separate-non-atomic-steps-with-check-then-act-collision-prone-names-unchecked-partial-deletes-and-no-orphan-reconciliation), [P2-003](#p2-003-concurrent-updates-have-no-optimistic-concurrency-item-lock-acquisition-whole-document-replaces-and-read-modify-write-counters) |
| Kafka producer configuration and `KafkaPublishService.java` | Producer only; `acks` and idempotence at client defaults; send results only logged at INFO; no record key or headers; the consumer and bulk producer are conditional and not started | Optiva events can be lost silently and cannot be deduplicated or ordered per item | [P1-007](#p1-007-optiva-kafka-publication-is-fire-and-forget-after-item-creation-send-failures-are-logged-at-info-and-never-retried-or-surfaced), [P1-008](#p1-008-optiva-records-have-a-null-key-and-no-eventid-or-originregion-header-contrary-to-the-approved-kafka-identity-and-ordering-contract) |
| Outbound clients: `RestTemplateConfig.java`, `WebClientConfig.java`, per-call web clients, Blob clients, and the token and key-set loaders | No connect or read timeouts; `block()` without a duration; clients built per call; no concurrency limit or circuit breaker; key set loaded per request; API Management token requested per push | A slow dependency or token issuer stalls request, async, and bulk threads across unrelated item APIs | [P1-001](#p1-001-outbound-http-token-jwks-and-blob-storage-calls-have-no-connect-read-or-overall-deadline), [P1-002](#p1-002-inbound-token-validation-loads-the-issuer-jwks-on-every-request-and-the-dcat-path-requests-an-apim-token-per-call-with-no-cache-timeout-or-last-known-good-fallback), [P1-003](#p1-003-outbound-clients-are-built-per-call-and-share-default-connection-resources-with-no-bulkhead-concurrency-limit-or-circuit-breaker) |
| Failure handling, retries, and signals | Errors mapped to false, empty, or null; fire-and-forget workflow updates; bulk create retries without an operation identity; no custom meter; no region tag, MongoDB command metrics, or correlation header | Outages look like valid answers, retries can duplicate items, and failures are not detectable per region | [P1-006](#p1-006-retried-and-repeatable-mutating-operations-carry-no-stable-operation-identity), [P1-009](#p1-009-dependency-failures-become-empty-false-null-logged-only-or-detached-outcomes-and-processing-continues), [P1-010](#p1-010-failures-and-stuck-work-produce-no-metric-health-signal-or-alertable-level), [P2-001](#p2-001-telemetry-has-no-region-identity-mongodb-command-metrics-or-propagated-correlation) |
| Payload handling and multipart limits | Blobs, workbooks, and request bodies copied into memory; multipart limits at the 100MB per file and 5000MB per request defaults | A burst of large transfers can exhaust a pod's heap | [P1-011](#p1-011-large-uploads-and-downloads-are-materialized-in-memory-as-byte-arrays-in-memory-workbooks-and-buffered-request-bodies) |
| Logging, request state, and committed configuration values | Headers, bodies, and arguments logged; `ThreadLocal` context cleared only after successful requests; singleton per-request fields; a storage key and signature in `application-test.yml`; one static read token for image URLs | Credentials and request data reach logs and other requests | [P2-004](#p2-004-request-context-and-per-request-data-leak-across-requests-through-a-threadlocal-that-is-not-cleared-on-errors-and-through-singleton-fields), [P2-005](#p2-005-logs-and-diagnostic-responses-expose-request-headers-request-bodies-method-arguments-secret-bearing-configuration-objects-and-exception-detail), [P2-006](#p2-006-storage-credentials-test-configuration-commits-an-account-key-and-a-sas-signature-and-one-static-read-sas-is-appended-to-urls-returned-to-callers-and-dcat) |
| `build.gradle` and the test suite | Test, retry, AOP, actuator, Prometheus, and security pins outside the Spring Boot 3.3.4 line; Mockito unit tests and web slices only; one context-loading test; no test touches probes, shutdown, timeouts, or broker failure | Library moves and failure, readiness, and shutdown behavior cannot be checked before release | [P2-002](#p2-002-timeout-health-transition-shutdown-atlas-election-and-cross-cluster-kafka-behavior-is-untested), [P2-008](#p2-008-pinned-library-versions-diverge-from-the-spring-boot-334-bom-without-context-level-regression-tests) |
| `Dockerfile`, `Jenkinsfile`, `.github/workflows/`, `Actionsfile/`, `Scripts/`, and `apim/` | Present in the repository but outside the assessed areas | Container entrypoint and signal handling, JVM flags, pipelines, deployment parameters, and API gateway definitions were not reviewed | — |

## Not available or externally owned

| External evidence or configuration | Needed to validate | Related findings or assumptions |
|---|---|---|
| Kubernetes liveness, readiness, and startup probe paths, thresholds, and timeouts in each region | That probes target the liveness and readiness group paths, and that the readiness timeout covers the MongoDB check bound and an Atlas election | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready) |
| Pod termination grace period, preStop hook, and container entrypoint signal handling | That the request drain plus the asynchronous drain fits the termination budget and that the termination signal reaches the JVM | [P1-005](#p1-005-termination-and-pod-loss-abandon-in-flight-requests-queued-async-work-and-in-process-bulk-uploads-without-drain-checkpoint-or-recovery) |
| Deployment values of the token-validation exclusion list, the security switch, and the forbidden URL list | Whether probe paths bypass token validation and the feature-flag lookup, and who can reach the management endpoints | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready), [P2-005](#p2-005-logs-and-diagnostic-responses-expose-request-headers-request-bodies-method-arguments-secret-bearing-configuration-objects-and-exception-detail) |
| Effective MongoDB connection options in each deployment (write concern, read preference and concern, retryable writes, timeouts, and pool settings) | Durability, failover, and time bounds of both clients against the Global Cluster design | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready), [P0-004](#p0-004-multi-collection-mongodb-updates-and-deletes-run-as-independent-writes-without-a-transaction-ordering-contract-or-compensation) |
| Deployed Atlas zones, shards, electable nodes, quorum, and regional failover behavior | Zone ownership, one writable primary per shard, and the effect of elections on readiness and writes | [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready), [P0-003](#p0-003-no-region-identity-or-owningregion-field-exists-so-record-scoped-writes-and-queries-cannot-follow-the-approved-atlas-global-cluster-zone-ownership-contract), [P0-004](#p0-004-multi-collection-mongodb-updates-and-deletes-run-as-independent-writes-without-a-transaction-ordering-contract-or-compensation) |
| Regional Kafka bootstrap and topic values, topic mirroring, and consumer offset translation | Where Optiva events are published in each region and how mirrored copies reach consumers | [P1-007](#p1-007-optiva-kafka-publication-is-fire-and-forget-after-item-creation-send-failures-are-logged-at-info-and-never-retried-or-surfaced), [P1-008](#p1-008-optiva-records-have-a-null-key-and-no-eventid-or-originregion-header-contrary-to-the-approved-kafka-identity-and-ordering-contract) |
| Activation value of the conditional Kafka consumer in each environment | Assumption: the bulk consumer is not started in any environment | Assumption: consumer behavior not assessed |
| Role of IBM Db2 for corporate item identity, and its query timeouts and pool settings | Whether item-create, identity allocation, and legacy synchronization paths need deadlines, transactions, and readiness participation | Db2-specific paths not assessed |
| Completion and reconciliation design for Optiva events and mutating partner calls | How unacknowledged events and failed workflow mutations are recorded and replayed | [P1-006](#p1-006-retried-and-repeatable-mutating-operations-carry-no-stable-operation-identity), [P1-007](#p1-007-optiva-kafka-publication-is-fire-and-forget-after-item-creation-send-failures-are-logged-at-info-and-never-retried-or-surfaced), [P1-009](#p1-009-dependency-failures-become-empty-false-null-logged-only-or-detached-outcomes-and-processing-continues) |
| Latency, rate limits, and timeout budgets of the enrichment gateway, workflow, vendor, and partner services, API Management, and Blob Storage | Deadline, pool, and concurrent-call limit values | [P1-001](#p1-001-outbound-http-token-jwks-and-blob-storage-calls-have-no-connect-read-or-overall-deadline), [P1-003](#p1-003-outbound-clients-are-built-per-call-and-share-default-connection-resources-with-no-bulkhead-concurrency-limit-or-circuit-breaker) |
| Idempotency of the workflow, legacy, batch, and partner services | Whether repeated mutations after an ambiguous failure are safe | [P1-006](#p1-006-retried-and-repeatable-mutating-operations-carry-no-stable-operation-identity), [P1-009](#p1-009-dependency-failures-become-empty-false-null-logged-only-or-detached-outcomes-and-processing-continues) |
| Container CPU and memory limits, JVM flags, and agent attachment | Pool sizes, heap headroom for large transfers, and telemetry added by agents | [P1-004](#p1-004-blocking-mongodb-and-http-work-runs-on-the-jvm-common-pool-an-unbounded-queue-executor-a-never-shut-down-static-pool-and-self-invoked-async-methods), [P1-011](#p1-011-large-uploads-and-downloads-are-materialized-in-memory-as-byte-arrays-in-memory-workbooks-and-buffered-request-bodies), [P2-001](#p2-001-telemetry-has-no-region-identity-mongodb-command-metrics-or-propagated-correlation) |
| Telemetry agent configuration and platform scrape labels | Region attribution and trace propagation in deployed telemetry | [P1-010](#p1-010-failures-and-stuck-work-produce-no-metric-health-signal-or-alertable-level), [P2-001](#p2-001-telemetry-has-no-region-identity-mongodb-command-metrics-or-propagated-correlation) |
| Revocation of the committed storage signature and rotation of the account key | That the credentials removed from configuration can no longer be used | [P2-006](#p2-006-storage-credentials-test-configuration-commits-an-account-key-and-a-sas-signature-and-one-static-read-sas-is-appended-to-urls-returned-to-callers-and-dcat) |

Absence of this evidence is an open validation item, not infrastructure noncompliance.

[Back to Top](#table-of-contents)

# 5. Full Finding Matrix

| ID | Priority | Category | Finding | Remediated with |
|---|---|---|---|---|
| [P0-001](#p0-001-readiness-contains-only-framework-availability-state-so-loss-of-mongodb-server-selection-leaves-every-pod-ready) | P0 | Health Probes / GLB Readiness | Readiness contains only framework availability state, so loss of MongoDB server selection leaves every pod ready | — |
| [P0-002](#p0-002-stale-lock-jobs-the-attribute-status-job-and-the-attribute-change-stream-run-in-every-pod-of-both-regions-without-ownership-and-lock-cleanup-overwrites-whole-documents) | P0 | Scheduled Jobs / Workload Ownership | Stale-lock jobs, the attribute status job and the attribute change stream run in every pod of both regions without ownership, and lock cleanup overwrites whole documents | — |
| [P0-003](#p0-003-no-region-identity-or-owningregion-field-exists-so-record-scoped-writes-and-queries-cannot-follow-the-approved-atlas-global-cluster-zone-ownership-contract) | P0 | Regional Ownership / Data Placement | No region identity or owningRegion field exists, so record-scoped writes and queries cannot follow the approved Atlas Global Cluster zone-ownership contract | — |
| [P0-004](#p0-004-multi-collection-mongodb-updates-and-deletes-run-as-independent-writes-without-a-transaction-ordering-contract-or-compensation) | P0 | Data Integrity / Idempotency | Multi-collection MongoDB updates and deletes run as independent writes without a transaction, ordering contract or compensation | — |
| [P0-005](#p0-005-blob-uploads-and-deletes-and-their-mongodb-metadata-are-separate-non-atomic-steps-with-check-then-act-collision-prone-names-unchecked-partial-deletes-and-no-orphan-reconciliation) | P0 | Data Integrity / Idempotency | Blob uploads and deletes and their MongoDB metadata are separate non-atomic steps with check-then-act, collision-prone names, unchecked partial deletes and no orphan reconciliation | — |
| [P1-001](#p1-001-outbound-http-token-jwks-and-blob-storage-calls-have-no-connect-read-or-overall-deadline) | P1 | Resilience Patterns / Connection Management | Outbound HTTP, token, JWKS and Blob Storage calls have no connect, read or overall deadline | — |
| [P1-002](#p1-002-inbound-token-validation-loads-the-issuer-jwks-on-every-request-and-the-dcat-path-requests-an-apim-token-per-call-with-no-cache-timeout-or-last-known-good-fallback) | P1 | Resilience Patterns / Connection Management | Inbound token validation loads the issuer JWKS on every request and the DCAT path requests an APIM token per call, with no cache, timeout or last-known-good fallback | — |
| [P1-003](#p1-003-outbound-clients-are-built-per-call-and-share-default-connection-resources-with-no-bulkhead-concurrency-limit-or-circuit-breaker) | P1 | Resilience Patterns / Connection Management | Outbound clients are built per call and share default connection resources with no bulkhead, concurrency limit or circuit breaker | — |
| [P1-004](#p1-004-blocking-mongodb-and-http-work-runs-on-the-jvm-common-pool-an-unbounded-queue-executor-a-never-shut-down-static-pool-and-self-invoked-async-methods) | P1 | Resilience Patterns / Connection Management | Blocking MongoDB and HTTP work runs on the JVM common pool, an unbounded-queue executor, a never-shut-down static pool, and self-invoked @Async methods | — |
| [P1-005](#p1-005-termination-and-pod-loss-abandon-in-flight-requests-queued-async-work-and-in-process-bulk-uploads-without-drain-checkpoint-or-recovery) | P1 | Graceful Shutdown / Work Draining | Termination and pod loss abandon in-flight requests, queued async work and in-process bulk uploads without drain, checkpoint or recovery | — |
| [P1-006](#p1-006-retried-and-repeatable-mutating-operations-carry-no-stable-operation-identity) | P1 | Data Integrity / Idempotency | Retried and repeatable mutating operations carry no stable operation identity | — |
| [P1-007](#p1-007-optiva-kafka-publication-is-fire-and-forget-after-item-creation-send-failures-are-logged-at-info-and-never-retried-or-surfaced) | P1 | Kafka / Event Delivery | Optiva Kafka publication is fire-and-forget after item creation; send failures are logged at INFO and never retried or surfaced | — |
| [P1-008](#p1-008-optiva-records-have-a-null-key-and-no-eventid-or-originregion-header-contrary-to-the-approved-kafka-identity-and-ordering-contract) | P1 | Kafka / Event Delivery | Optiva records have a null key and no eventId or originRegion header, contrary to the approved Kafka identity and ordering contract | — |
| [P1-009](#p1-009-dependency-failures-become-empty-false-null-logged-only-or-detached-outcomes-and-processing-continues) | P1 | Failure Handling / Outcome Reporting | Dependency failures become empty, false, null, logged-only or detached outcomes and processing continues | — |
| [P1-010](#p1-010-failures-and-stuck-work-produce-no-metric-health-signal-or-alertable-level) | P1 | Observability | Failures and stuck work produce no metric, health signal or alertable level | — |
| [P1-011](#p1-011-large-uploads-and-downloads-are-materialized-in-memory-as-byte-arrays-in-memory-workbooks-and-buffered-request-bodies) | P1 | Resource Management / Memory Bounds | Large uploads and downloads are materialized in memory as byte arrays, in-memory workbooks and buffered request bodies | — |
| [P2-001](#p2-001-telemetry-has-no-region-identity-mongodb-command-metrics-or-propagated-correlation) | P2 | Observability | Telemetry has no region identity, MongoDB command metrics or propagated correlation | — |
| [P2-002](#p2-002-timeout-health-transition-shutdown-atlas-election-and-cross-cluster-kafka-behavior-is-untested) | P2 | Testing / Failure Verification | Timeout, health-transition, shutdown, Atlas election and cross-cluster Kafka behavior is untested | — |
| [P2-003](#p2-003-concurrent-updates-have-no-optimistic-concurrency-item-lock-acquisition-whole-document-replaces-and-read-modify-write-counters) | P2 | Data Integrity / Concurrency Control | Concurrent updates have no optimistic concurrency: item lock acquisition, whole-document replaces and read-modify-write counters | — |
| [P2-004](#p2-004-request-context-and-per-request-data-leak-across-requests-through-a-threadlocal-that-is-not-cleared-on-errors-and-through-singleton-fields) | P2 | Request State / Thread Safety | Request context and per-request data leak across requests through a ThreadLocal that is not cleared on errors and through singleton fields | — |
| [P2-005](#p2-005-logs-and-diagnostic-responses-expose-request-headers-request-bodies-method-arguments-secret-bearing-configuration-objects-and-exception-detail) | P2 | Security / Configuration Hygiene | Logs and diagnostic responses expose request headers, request bodies, method arguments, secret-bearing configuration objects and exception detail | — |
| [P2-006](#p2-006-storage-credentials-test-configuration-commits-an-account-key-and-a-sas-signature-and-one-static-read-sas-is-appended-to-urls-returned-to-callers-and-dcat) | P2 | Security / Configuration Hygiene | Storage credentials: test configuration commits an account key and a SAS signature, and one static read SAS is appended to URLs returned to callers and DCAT | — |
| [P2-007](#p2-007-declared-health-metrics-and-kafka-keys-never-bind-or-are-never-read-and-bound-configuration-classes-are-not-validated) | P2 | Config Server / Startup Configuration | Declared health, metrics and Kafka keys never bind or are never read, and bound configuration classes are not validated | — |
| [P2-008](#p2-008-pinned-library-versions-diverge-from-the-spring-boot-334-bom-without-context-level-regression-tests) | P2 | Build / Packaging | Pinned library versions diverge from the Spring Boot 3.3.4 BOM without context-level regression tests | — |

[Back to Top](#table-of-contents)

# 6. Standards Alignment

Each finding is mapped to the Microsoft guidance that best matches the behavior it addresses. Status reflects the current repository behavior.

| Pattern | Status | Findings |
|---|---|---|
| [AKS scheduler and pod lifecycle best practices](https://learn.microsoft.com/azure/aks/operator-best-practices-scheduler) | Misconfigured (shutdown is immediate, queued work is never drained, and Blob and metadata writes can be cut part-way) | P0-005, P1-005 |
| [API design best practices](https://learn.microsoft.com/azure/architecture/best-practices/api-design) | Not Implemented | P1-008 |
| [External Configuration Store pattern](https://learn.microsoft.com/azure/architecture/patterns/external-configuration-store) | Misconfigured (health and metrics keys are declared under names that never bind, and configuration classes are not validated) | P2-007 |
| [Failure mode analysis (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/failure-mode-analysis) | Not Implemented | P2-002 |
| [Health Endpoint Monitoring pattern](https://learn.microsoft.com/azure/architecture/patterns/health-endpoint-monitoring) | Partial (separate liveness and readiness groups exist, but readiness ignores MongoDB) | P0-001 |
| [Azure Key Vault best practices](https://learn.microsoft.com/azure/key-vault/general/best-practices) | Misconfigured (a storage key and signature are committed in test configuration, one static read token is shared, and credentials reach logs) | P2-005, P2-006 |
| [Leader Election pattern](https://learn.microsoft.com/azure/architecture/patterns/leader-election) | Not Implemented | P0-002 |
| [Monitoring and alerting strategy (Well-Architected)](https://learn.microsoft.com/azure/well-architected/reliability/monitoring-alerting-strategy) | Partial (Prometheus metrics and JSON logs exist, but dependency failures, job runs, region, and correlation are not reported) | P1-009, P1-010, P2-001 |
| [Release engineering and continuous integration (Well-Architected)](https://learn.microsoft.com/azure/well-architected/operational-excellence/release-engineering-continuous-integration) | Partial (versions are pinned, but several diverge from the Spring Boot line and no regression test guards them) | P2-008 |
| [AKS resource management best practices](https://learn.microsoft.com/azure/aks/developer-best-practices-resource-management) | Misconfigured (large payloads are copied into memory under default multipart limits, and request state is kept in shared fields) | P1-011, P2-004 |
| [Retry pattern](https://learn.microsoft.com/azure/architecture/patterns/retry) | Misconfigured (no outbound call has a deadline, the bulk create retry repeats non-idempotent calls, and Retry-After is never read) | P1-001, P1-002, P1-006 |
| [Throttling pattern](https://learn.microsoft.com/azure/architecture/patterns/throttling) | Not Implemented | P2-003 |
| [Bulkhead pattern](https://learn.microsoft.com/azure/architecture/patterns/bulkhead) | Misconfigured (clients are built per call on shared connection resources, and blocking work runs on the common pool and unbounded queues) | P1-003, P1-004 |
| [Publisher-Subscriber pattern](https://learn.microsoft.com/azure/architecture/patterns/publisher-subscriber) | Misconfigured (send results are only logged and the create response never waits for broker acknowledgment) | P1-007 |

[Back to Top](#table-of-contents)
