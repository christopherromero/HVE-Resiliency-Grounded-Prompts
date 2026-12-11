<!-- markdownlint-disable-file -->
# Step 1 Orchestration Plan: meitem-golden-rec-stats (2026-11-12)

* Invocation: /01-inventory runDate=2026-11-12 sourceRoot=source taskSlug=meitem-golden-rec-stats
* Inventory artifact: .copilot-tracking/research/2026-11-12/meitem-golden-rec-stats-research.md
* Handoff: .copilot-tracking/research/handoffs/01-inventory-summary.yml
* Model: Claude Opus 5.5 (copilot) for every subagent.
* Framework files (grounding, prompts, tools, .github) are byte-identical to meitem-service-11122026 (hash-compared 2026-11-12); that run used the same Atlas Global Cluster + Kafka Rule 006 scenario, so its TEMP kits (%TEMP%\s1ms_*) and topic document layouts are format references only. Facts are never copied.
* Solution context: application-context/solution-architecture-context.yml absent (optional).
* Orientation (to be proven by topics): Spring Boot 3.4 / Java 17 web app with FreeMarker UI; two Mongo clients (golden record + MEITEM source); Spring Session in Mongo; Kafka consumer-only (KafkaMessageCountService) + AdminClient; outbound HTTP (publish API, Legacy EG OAuth, ODS); optional IBM DB2 (SIMS) datasource; SMTP mail; no Java tests (only src/test/resources/application-test.yml).

## Topics (parallel)

| Topic | Scope | Doc |
|---|---|---|
| A | Governance: scope/context validation, registry candidates (24), shared-service scope, Atlas/Kafka validator, snapshot fingerprint, external config, PCF, workloads, target elements and failure scenarios | meitem-golden-rec-stats-topic-A-research.md |
| B | Build, runtime, configuration key inventory, security/session config, observability, JVM, disabled-domain presence | meitem-golden-rec-stats-topic-B-research.md |
| C | Data: MongoDB (bindings, clients, writes, tx, ids, session store) and IBM DB2 (SIMS) | meitem-golden-rec-stats-topic-C-research.md |
| D | Kafka consumers/AdminClient, scenario inputs, multi-instance consumer behavior | meitem-golden-rec-stats-topic-D-research.md |
| E | HTTP inbound/outbound, mail SMTP, auth, tests inventory | meitem-golden-rec-stats-topic-E-research.md |
| F | Async/scheduling, lifecycle/startup work, in-memory state, multi-instance execution matrix, regional awareness | meitem-golden-rec-stats-topic-F-research.md |
| G | Health and probes (user emphasis) + health control catalog | meitem-golden-rec-stats-topic-G-research.md |

Composer runs after all topics with an explicit decisions file (01-composer-decisions.md).
