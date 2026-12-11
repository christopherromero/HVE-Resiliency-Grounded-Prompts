<!-- markdownlint-disable-file -->
# Step 1 Orchestration Plan: meitem-service (2026-11-12)

* Invocation: /01-inventory runDate=2026-11-12 sourceRoot=source taskSlug=meitem-service
* Inventory artifact: .copilot-tracking/research/2026-11-12/meitem-service-research.md
* Handoff: .copilot-tracking/research/handoffs/01-inventory-summary.yml
* Model: Claude Opus 5.5 (copilot) for every subagent.
* Snapshot: no .git at workspace root or source/ (workspace_snapshot expected).
* Solution context: application-context/solution-architecture-context.yml absent (optional).
* Orientation facts (to be proven by topics): Spring Boot 3.3.4 / Java 17; Mongo primary+secondary; Db2 via jdbc.datasource + JPA; spring-kafka producer; azure-storage-blob; WebFlux WebClient clients; GraphQL; togglz-mongodb; liquibase-mongodb; actuator with probes.

## Topics (parallel)

| Topic | Scope | Doc |
|---|---|---|
| A | Governance: scope/context validation, registry candidates, shared-service scope, Atlas/Kafka policy validators, snapshot fingerprint, external config, PCF, workloads | meitem-service-topic-A-research.md |
| B | Build, runtime, configuration key inventory, observability, security, togglz, JVM | meitem-service-topic-B-research.md |
| C | Data: MongoDB (bindings, clients, writes, tx, ids, locks) and Db2/JPA | meitem-service-topic-C-research.md |
| D | Kafka producer/consumer, scenario inputs, external side effects | meitem-service-topic-D-research.md |
| E | HTTP inbound/outbound, APIM, tests inventory | meitem-service-topic-E-research.md |
| F | Blob storage, async/scheduling, lifecycle, regional/standby, local state | meitem-service-topic-F-research.md |
| G | Health and probes (user emphasis) + health control catalog | meitem-service-topic-G-research.md |

Composer runs after all topics with an explicit decisions file (01-composer-decisions.md).
