<!-- markdownlint-disable-file -->
# Topic D Research: Kafka Consumers, AdminClient, Controller Endpoints, Kafka Scenario Inputs

Step 1 inventory topic document for `meitem-golden-rec-stats` (assessment workspace `meitem-golden-rec-stats-11122026`). Discovery only. Repository observations come from `source/`. Approved architecture intent and governance inputs are recorded with separate provenance and never presented as repository evidence. Deployed Kafka topology is not inferred. Line ranges were computed by script and re-verified against the files.

## Research Questions

1. Which Kafka library and versions are used, which clients are constructed, and which properties are explicit or library defaults.
2. How consumption runs (threads, lifecycle, offsets, errors, counting, state).
3. Which AdminClient operations run, with which bounds and lifecycle.
4. Which KafkaController endpoints exist and what they trigger.
5. Whether any producer exists in main code.
6. What happens when two or more instances or regions run.
7. Kafka parts of `kafka_scenario_inputs` and repository facts relevant to the Rule 006 joint contract.
8. Consumed events, and whether the hosting provider is established by the repository.

## Summary

Kafka is used by production code as a consumer and through an AdminClient; nothing is produced. The only Kafka library is raw `org.apache.kafka:kafka-clients` 3.7.0 (no spring-kafka). `KafkaMessageCountService` starts two daemon threads in `@PostConstruct` on every instance, each with its own `KafkaConsumer` on the literal topic `MEITEM-GOLDEN-RECORD`, using `assign()` on all partitions, a random group id per construction, no offset commits, and timestamp-based seeks (now minus 24h, now minus 7 days). Matching records (metaData.lastUpdatedCategory contains imagesAndRichContent) feed in-memory deques that back the image-change count and item endpoints. Errors restart the consumer after a fixed 15 s without clearing the deques. A singleton `@Lazy` AdminClient serves describeTopics and listOffsets for both the consumers and the HTTP offset-count endpoint. A debug endpoint builds a new consumer per request. There is no region awareness, role gate, header read, deduplication, Kafka health indicator, Kafka metric, or test. The approved context selects KAFKA-SCENARIO-006 (target independent_regional_active_active, source active_standby); the offline Atlas/Kafka validator returns consistent.

## Kafka Client Library and Versions

```yaml
kafka_client_library:
  library: org.apache.kafka:kafka-clients
  declared_version: 3.7.0
  declaration_evidence:
  - EV-D-002
  version_management:
    spring_boot_plugin_version: 3.4.13
    dependency_management_plugin_version: 1.1.4
    evidence:
    - EV-D-001
    boot_bom_reference:
      cached_bom_version: 3.4.12
      kafka_version_property: 3.8.1
      spring_kafka_version_property: 3.3.11
      basis: spring-boot-dependencies-3.4.12.pom in the local Maven cache; the 3.4.13 BOM is not cached
    resolved_version_status: not_verified_by_build
    resolved_version_note: kafka-clients carries an explicit 3.7.0 version while the Boot BOM line manages kafka.version 3.8.x; the io.spring.dependency-management plugin honors a version declared directly on a dependency by default, so 3.7.0 is the expected resolution, not confirmed by a dependency report (UNC-D-002)
  spring_kafka_present: false
  kafka_streams_present: false
  confluent_artifacts_present: false
  spring_boot_kafka_auto_configuration: not_active_spring_kafka_absent
  build_scan_counts:
    spring-kafka: 0
    kafka-streams: 0
    reactor-kafka: 0
    io.confluent: 0
    kafka-clients: 1
    testcontainers: 0
    spring-kafka-test: 0
  scan_basis: os.walk of source/ (build.gradle text); main resources scanned for spring.kafka and schema.registry keys (0 occurrences)
```

## Client Constructions and Configuration

```yaml
kafka_client_constructions:
- name: kafkaAdminClient
  client_type: org.apache.kafka.clients.admin.AdminClient
  construction: AdminClient.create(props) in a @Lazy @Bean
  cardinality: one singleton per application instance
  created_when: first use through the @Lazy injection proxy (first consumer-thread call or first HTTP request that needs it)
  shared_by:
  - kafka-listener-24h-MEITEM-GOLDEN-RECORD thread
  - kafka-listener-7d-MEITEM-GOLDEN-RECORD thread
  - HTTP request threads (message-count)
  close_behavior: no explicit close; Spring default destroy-method inference applies to AdminClient.close() for the created @Bean
  evidence:
  - EV-D-005
  - EV-D-006
  - EV-D-009
- name: continuous_consumer_24h
  client_type: org.apache.kafka.clients.consumer.KafkaConsumer<String,String>
  construction: new KafkaConsumer<>(buildConsumerProps()) in try-with-resources
  cardinality: one per WATCH_TOPICS entry per instance; reconstructed after every caught exception
  thread: kafka-listener-24h-MEITEM-GOLDEN-RECORD (daemon, started in @PostConstruct)
  partition_strategy: assign all partitions from describeTopics
  close_behavior: try-with-resources close when the inner loop exits or an exception propagates
  evidence:
  - EV-D-011
  - EV-D-013
  - EV-D-029
- name: continuous_consumer_7d
  client_type: org.apache.kafka.clients.consumer.KafkaConsumer<String,String>
  construction: new KafkaConsumer<>(buildConsumerProps()) in try-with-resources
  cardinality: one per WATCH_TOPICS entry per instance; reconstructed after every caught exception
  thread: kafka-listener-7d-MEITEM-GOLDEN-RECORD (daemon, started in @PostConstruct)
  partition_strategy: assign all partitions from describeTopics
  close_behavior: try-with-resources close when the inner loop exits or an exception propagates
  evidence:
  - EV-D-011
  - EV-D-018
  - EV-D-029
- name: debug_on_demand_consumer
  client_type: org.apache.kafka.clients.consumer.KafkaConsumer<String,String>
  construction: new KafkaConsumer<>(buildConsumerProps()) per HTTP request per watched topic
  cardinality: one per concurrent debug request (no limit)
  thread: HTTP request thread
  partition_strategy: assign all partitions; offsetsForTimes(now minus 7 days)
  close_behavior: try-with-resources close at the end of the request
  evidence:
  - EV-D-025
  - EV-D-026
  - EV-D-039
```

```yaml
kafka_client_configuration:
  connection_source:
    binding_prefix: kafka.connection
    binding_class: KafkaConnectionConfig
    environment_variables:
    - KAFKA_BOOTSTRAP_SERVERS
    - KAFKA_SASL_MECHANISM
    - KAFKA_SECURITY_PROTOCOL
    - KAFKA_USERNAME
    - KAFKA_PASSWORD
    - GOLDEN_PUBLISH_CDC_TOPIC
    defaults_in_yaml:
      KAFKA_SASL_MECHANISM: SCRAM-SHA-512
      KAFKA_SECURITY_PROTOCOL: SASL_SSL
    no_default_in_yaml:
    - KAFKA_BOOTSTRAP_SERVERS
    - KAFKA_USERNAME
    - KAFKA_PASSWORD
    - GOLDEN_PUBLISH_CDC_TOPIC
    region_keyed_or_secondary_bootstrap: false
    evidence:
    - EV-D-003
    - EV-D-004
  consumer_explicit_properties:
  - key: bootstrap.servers
    value: kafka.connection.bootstrap-servers from env KAFKA_BOOTSTRAP_SERVERS (no default)
  - key: group.id
    value: image-change-live- plus UUID.randomUUID() per consumer construction
  - key: enable.auto.commit
    value: 'false'
  - key: auto.offset.reset
    value: none
  - key: max.poll.records
    value: '5000'
  - key: fetch.max.bytes
    value: '52428800'
  - key: max.partition.fetch.bytes
    value: '10485760'
  - key: fetch.min.bytes
    value: '1'
  - key: fetch.max.wait.ms
    value: '500'
  - key: request.timeout.ms
    value: '30000'
  - key: default.api.timeout.ms
    value: '30000'
  - key: session.timeout.ms
    value: '30000'
  - key: heartbeat.interval.ms
    value: '10000'
  - key: max.poll.interval.ms
    value: '300000'
  - key: key.deserializer
    value: org.apache.kafka.common.serialization.StringDeserializer
  - key: value.deserializer
    value: org.apache.kafka.common.serialization.StringDeserializer
  - key: security.protocol
    value: kafka.connection.security-protocol from env KAFKA_SECURITY_PROTOCOL (default SASL_SSL)
  - key: sasl.mechanism
    value: kafka.connection.sasl-mechanism from env KAFKA_SASL_MECHANISM (default SCRAM-SHA-512)
  - key: sasl.jaas.config
    value: built at runtime with ScramLoginModule from kafka.connection.username and kafka.connection.password (env KAFKA_USERNAME and KAFKA_PASSWORD); value not recorded
  consumer_explicit_evidence:
  - EV-D-029
  consumer_unset_library_defaults:
  - key: client.id
    library_default: (empty string)
  - key: client.rack
    library_default: (empty string)
  - key: isolation.level
    library_default: read_uncommitted
  - key: retry.backoff.ms
    library_default: '100'
  - key: retry.backoff.max.ms
    library_default: '1000'
  - key: reconnect.backoff.ms
    library_default: '50'
  - key: reconnect.backoff.max.ms
    library_default: '1000'
  - key: metadata.max.age.ms
    library_default: '300000'
  - key: client.dns.lookup
    library_default: use_all_dns_ips
  - key: socket.connection.setup.timeout.ms
    library_default: '10000'
  - key: socket.connection.setup.timeout.max.ms
    library_default: '30000'
  - key: connections.max.idle.ms
    library_default: '540000'
  - key: allow.auto.create.topics
    library_default: 'true'
  - key: ssl.endpoint.identification.algorithm
    library_default: https
  - key: check.crcs
    library_default: 'true'
  - key: group.protocol
    library_default: classic
  admin_explicit_properties:
  - key: bootstrap.servers
    value: kafka.connection.bootstrap-servers from env KAFKA_BOOTSTRAP_SERVERS (no default)
  - key: security.protocol
    value: kafka.connection.security-protocol from env KAFKA_SECURITY_PROTOCOL (default SASL_SSL)
  - key: sasl.mechanism
    value: kafka.connection.sasl-mechanism from env KAFKA_SASL_MECHANISM (default SCRAM-SHA-512)
  - key: sasl.jaas.config
    value: built at runtime with ScramLoginModule from kafka.connection.username and kafka.connection.password; value not recorded
  - key: ssl.endpoint.identification.algorithm
    value: https
  - key: request.timeout.ms
    value: '30000'
  - key: default.api.timeout.ms
    value: '30000'
  admin_explicit_evidence:
  - EV-D-006
  admin_unset_library_defaults:
  - key: client.id
    library_default: (empty string)
  - key: retries
    library_default: '2147483647'
  - key: retry.backoff.ms
    library_default: '100'
  - key: retry.backoff.max.ms
    library_default: '1000'
  - key: reconnect.backoff.ms
    library_default: '50'
  - key: reconnect.backoff.max.ms
    library_default: '1000'
  - key: connections.max.idle.ms
    library_default: '300000'
  - key: metadata.max.age.ms
    library_default: '300000'
  - key: client.dns.lookup
    library_default: use_all_dns_ips
  - key: socket.connection.setup.timeout.ms
    library_default: '10000'
  - key: socket.connection.setup.timeout.max.ms
    library_default: '30000'
  defaults_basis: ConsumerConfig and AdminClientConfig configDef().defaultValues() read by reflection from kafka-clients-3.9.1.jar in the local Maven cache (JDK 21 source launcher, 2026-11-12, probe reported kafka version 3.9.1). The declared 3.7.0 jar is not cached, so equality of these defaults with 3.7.0 is not verified (UNC-D-002).
  group_id_strategy:
    value: random_per_consumer_construction
    pattern: image-change-live-<UUID.randomUUID()>
    stable_across_restarts: false
    shared_across_instances: false
    used_for_group_membership: false
    used_for_offset_commit: false
    basis: consumers call assign() (no subscribe), enable.auto.commit is false, and no commitSync or commitAsync call exists; in assign mode the group id does not create group membership, so session.timeout.ms, heartbeat.interval.ms, and max.poll.interval.ms do not drive a group rebalance (kafka-clients assign semantics)
    evidence:
    - EV-D-029
    - EV-D-013
    - EV-D-018
  auto_offset_reset_none_effect: positions are set explicitly by seek or seekToEnd; if a set position becomes invalid (for example, removed by retention), kafka-clients raises an exception from poll with reset policy none, which the catch-all loop handles as a 15 s restart with a fresh timestamp lookup (kafka-clients semantics, not exercised here)
  placeholder_resolution_note: kafka.connection.* is bound through @ConfigurationProperties while kafka.connection.topic.golden-publish-cdc is read through @Value without a default; behavior when the env variables are absent is framework semantics recorded in UNC-D-003
```

## Consumption Behavior

```yaml
kafka_consumption_model:
  execution_model: dedicated_daemon_threads_started_by_postconstruct
  listener_framework: none (raw KafkaConsumer poll loops; no @KafkaListener or listener container)
  threads:
  - name: kafka-listener-24h-MEITEM-GOLDEN-RECORD
    start_position: offset for now minus 24h per partition (seekToEnd when none)
    poll_timeout_ms: 500
    writes_to:
    - 24h timestamp deque
    - 7d timestamp deque
    - 7d item-summary deque
    evidence:
    - EV-D-013
    - EV-D-014
    - EV-D-015
    - EV-D-016
    - EV-D-017
  - name: kafka-listener-7d-MEITEM-GOLDEN-RECORD
    start_position: offset for now minus 7 days per partition (seekToEnd when none)
    poll_timeout_ms: 500
    writes_to:
    - 7d timestamp deque (records older than 24h only)
    - 7d item-summary deque (records older than 24h only)
    evidence:
    - EV-D-018
    - EV-D-019
    - EV-D-020
  on_demand_consumption:
    trigger: GET /api/v1/kafka/debug/image-change-item-messages
    evidence:
    - EV-D-025
    - EV-D-026
    - EV-D-039
  lifecycle:
    start: unconditional in @PostConstruct on every instance; no property, profile, region, role, or leader gate
    startup_blocking: false
    stop: '@PreDestroy sets running=false only'
    wakeup_on_stop: false
    thread_interrupt_on_stop: false
    thread_join_on_stop: false
    daemon_threads: true
    consumer_close: try-with-resources when the loop exits
    evidence:
    - EV-D-011
    - EV-D-012
  offset_management:
    commit_mode: none
    enable_auto_commit: false
    commit_calls_in_main_code: 0
    positioning: timestamp lookup through AdminClient.listOffsets (forTimestamp) on every (re)start, then seek; catch-up target from OffsetSpec.latest()
    assign_or_subscribe: assign
    rebalance_listener: none
    evidence:
    - EV-D-013
    - EV-D-014
    - EV-D-029
  error_handling:
    poll_loop: catch Exception around the whole consumer lifecycle; WARN log with message only; fixed 15 s sleep; full restart
    restart_limit: none
    backoff: fixed 15000 ms
    state_on_restart: deques retained and not cleared; caught-up flag reset to false; the window is re-read and matching records are appended again
    deserialization: StringDeserializer for key and value; JSON parsing happens in hasImageChange and extractItemSummary, and parse failures return false or null without logging
    poison_record_handling: unparseable records are skipped by the match function; no dead-letter topic, quarantine, or retry
    broker_unavailable_after_catch_up: poll returns empty batches; no exception path or status change is triggered by the loop
    broker_unavailable_before_catch_up: consumer.position may time out after default.api.timeout.ms 30000 and the catch-all restarts the consumer after 15 s
    evidence:
    - EV-D-015
    - EV-D-016
    - EV-D-017
    - EV-D-020
    - EV-D-031
  statistics_computed:
  - name: image-change count, last 24h
    match_rule: metaData.lastUpdatedCategory contains imagesAndRichContent
    source: in-memory 24h timestamp deque
    evidence:
    - EV-D-015
    - EV-D-022
  - name: image-change count, last 7 days
    match_rule: same match rule
    source: in-memory 7d timestamp deque (fed by both threads)
    evidence:
    - EV-D-019
    - EV-D-023
  - name: image-change item list, last 7 days
    match_rule: same match rule; items with a non-blank upc
    source: in-memory 7d item-summary deque, page enriched from Golden Record MongoDB
    evidence:
    - EV-D-024
    - EV-D-030
    - EV-D-032
  - name: published message count, 06:00 to 17:00 Pacific today
    match_rule: end offset minus start offset per partition (no payload read)
    source: AdminClient listOffsets on request
    evidence:
    - EV-D-028
    - EV-D-035
  state_location: jvm_memory_only
  state_persisted: false
  mongo_writes_from_kafka_path: 0
  memory_bound: time window only (24h and 7 days); no element-count cap; the 7d item deque retains one map per matching record
  counting_identity: per consumed record; no key, offset, or eventId deduplication
  freshness_signal: cacheFresh and refreshInProgress fields in HTTP responses reflect the caught-up flags of the serving instance; topicLastPollMs is written but never read
  evidence:
  - EV-D-010
  - EV-D-033
```

## AdminClient Usage

```yaml
kafka_admin_usage:
  client: kafkaAdminClient singleton (@Lazy bean)
  operations:
  - operation: describeTopics(...).allTopicNames()
    callers:
    - resolvePartitions (consumer start, debug scan)
    - getMessageCountForTimeRange (HTTP)
    bound: Future.get(30, SECONDS)
    evidence:
    - EV-D-021
    - EV-D-028
  - operation: listOffsets(OffsetSpec.forTimestamp)
    callers:
    - runConsumer
    - runConsumer7d
    - getMessageCountForTimeRange
    bound: Future.get(30, SECONDS)
    evidence:
    - EV-D-013
    - EV-D-018
    - EV-D-028
  - operation: listOffsets(OffsetSpec.latest)
    callers:
    - runConsumer
    - runConsumer7d
    - getMessageCountForTimeRange
    bound: Future.get(30, SECONDS)
    evidence:
    - EV-D-013
    - EV-D-018
    - EV-D-028
  operations_not_used:
  - listConsumerGroupOffsets
  - describeConsumerGroups
  - createTopics
  - deleteRecords
  - describeCluster
  client_timeouts:
    request.timeout.ms: 30000
    default.api.timeout.ms: 30000
    retries: library default 2147483647 bounded by default.api.timeout.ms
  per_request_creation: false
  http_path_blocking: message-count runs describeTopics and two listOffsets sequentially on the request thread, each up to 30 s
  topic_name_source_for_http_count: caller-supplied query parameter; MEITEM-goldenpublish-cdc is mapped to the GOLDEN_PUBLISH_CDC_TOPIC value; no allow-list
  close: Spring default destroy-method inference on the created bean
  uncalled_overload:
    method: getMessageCount(topic, hours)
    main_code_callers: 0
    evidence:
    - EV-D-027
  evidence:
  - EV-D-005
  - EV-D-009
  - EV-D-028
```

## KafkaController Endpoints

```yaml
kafka_controller_endpoints:
- method: GET
  path: /msp-golden-record/api/v1/kafka/message-count
  parameters:
  - topic (required)
  triggers: AdminClient describeTopics and listOffsets for the 06:00 to 17:00 Pacific window
  kafka_calls_on_request: true
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: IllegalArgumentException to 404; other exceptions to 500 with exception message
  evidence:
  - EV-D-035
  - EV-D-028
- method: GET
  path: /msp-golden-record/api/v1/kafka/image-change-count-24h
  parameters: []
  triggers: read of in-memory 24h deque
  kafka_calls_on_request: false
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: exception to 500
  evidence:
  - EV-D-036
  - EV-D-022
- method: GET
  path: /msp-golden-record/api/v1/kafka/image-change-count-7d
  parameters: []
  triggers: read of in-memory 7d deque
  kafka_calls_on_request: false
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: exception to 500
  evidence:
  - EV-D-037
  - EV-D-023
- method: GET
  path: /msp-golden-record/api/v1/kafka/image-change-items-7d
  parameters:
  - page (default 0)
  - size (default 10, lower bound only)
  triggers: read of in-memory 7d item deque plus Golden Record MongoDB find for the page
  kafka_calls_on_request: false
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: invalid page or size to 400; exception to 500
  evidence:
  - EV-D-038
  - EV-D-024
  - EV-D-030
- method: GET
  path: /msp-golden-record/api/v1/kafka/debug/image-change-item-messages
  parameters:
  - itemId (required)
  - limit (default 5, clamped 1 to 20)
  - imageChangeOnly (default true)
  triggers: new KafkaConsumer per request scanning up to 7 days of MEITEM-GOLDEN-RECORD
  kafka_calls_on_request: true
  starts_or_stops_consumers: false
  concurrency_guard: none
  error_mapping: blank itemId to 400; exception to 500 with exception message
  evidence:
  - EV-D-039
  - EV-D-025
  - EV-D-026
documented_but_absent_endpoint:
  path: /api/v1/kafka/status
  evidence:
  - EV-D-042
controller_evidence:
- EV-D-034
```

## Producer Check

```yaml
producer_check:
  produced_events: []
  scan_basis: os.walk over 60 main Java files under source/src/main/java with literal token counts
  token_counts:
    KafkaProducer: 0
    KafkaTemplate: 0
    ProducerRecord: 0
    ProducerConfig: 0
    StreamBridge: 0
    ReactiveKafka: 0
    send_calls: 2
    mailSender_send_calls: 2
  send_call_note: both .send( occurrences are JavaMailSender calls in EmailReportService
  indirect_publication: the publish proxy forwards kafkaTopicName values to the remote GoldenRecord service over HTTP; any Kafka production happens in that remote service (SE-D-001)
  evidence:
  - EV-D-002
  - EV-D-041
```

## Multi-Instance Behavior

```yaml
multi_instance_behavior:
  per_instance_consumers: 2
  group_coordination: none; each consumer uses assign() with a random group id, so instances never split partitions
  reads_per_instance: every instance reads all partitions of MEITEM-GOLDEN-RECORD twice (24h and 7d threads) from its own start position
  startup_replay_per_instance: each instance start or consumer restart re-reads up to 7 days (7d thread) and 24h (24h thread) of the topic from the configured cluster
  state_sharing: none; counts and item lists live in each JVM, so two instances can return different values and freshness flags for the same request
  region_awareness: none; main Java has 0 occurrences of region tokens and no role, leader, or lease gate around consumption
  cluster_selection: one bootstrap list per deployment from KAFKA_BOOTSTRAP_SERVERS; the code has no secondary cluster or fallback list
  cross_region_aggregation: none; an instance reports only what its configured cluster holds for the literal topic name
  scheduling_or_locking: no @Scheduled or @SchedulerLock in main Java; shedlock dependencies are declared in build.gradle but not used on the Kafka path
  on_demand_scans: each debug request creates its own consumer on the serving instance; parallel requests create parallel consumers
  token_counts:
    region_token_ci: 0
    standby_or_active_role_ci: 0
    Scheduled: 0
    SchedulerLock: 0
  standby_or_role_token_files: []
  evidence:
  - EV-D-003
  - EV-D-007
  - EV-D-011
  - EV-D-013
  - EV-D-018
  - EV-D-029
  - EV-D-022
```

## Consumed Events

```yaml
consumed_events:
- id: CE-D-001
  topic: MEITEM-GOLDEN-RECORD
  topic_source: compile-time literal WATCH_TOPICS (no property or environment variable)
  interaction: consumer
  consumer: kafka-listener-24h-MEITEM-GOLDEN-RECORD
  consumer_group: image-change-live-<random UUID> (no commits, no membership)
  deserializer: StringDeserializer
  payload_fields_read:
  - metaData.lastUpdatedCategory
  - core.upc
  - upc
  - itemId
  - metaData.goldenRecordUpdatedOn
  - event time fields
  headers_read: []
  effect: in-memory counters and item summaries only
  evidence:
  - EV-D-007
  - EV-D-013
  - EV-D-015
  - EV-D-029
  - EV-D-032
- id: CE-D-002
  topic: MEITEM-GOLDEN-RECORD
  topic_source: compile-time literal WATCH_TOPICS
  interaction: consumer
  consumer: kafka-listener-7d-MEITEM-GOLDEN-RECORD
  consumer_group: image-change-live-<random UUID> (no commits, no membership)
  deserializer: StringDeserializer
  payload_fields_read:
  - metaData.lastUpdatedCategory
  - core.upc
  - upc
  - itemId
  - metaData.goldenRecordUpdatedOn
  - event time fields
  headers_read: []
  effect: in-memory counters and item summaries only
  evidence:
  - EV-D-018
  - EV-D-019
- id: CE-D-003
  topic: MEITEM-GOLDEN-RECORD
  topic_source: compile-time literal WATCH_TOPICS
  interaction: consumer_on_demand
  consumer: debug_on_demand_consumer (HTTP request thread)
  consumer_group: image-change-live-<random UUID> (no commits, no membership)
  deserializer: StringDeserializer
  payload_fields_read:
  - raw payload substring match on itemId
  - metaData.lastUpdatedCategory
  headers_read: []
  effect: HTTP response with raw payloads; no state change
  evidence:
  - EV-D-025
  - EV-D-026
- id: CE-D-004
  topic: caller-supplied topic name; MEITEM-goldenpublish-cdc maps to kafka.connection.topic.golden-publish-cdc (env GOLDEN_PUBLISH_CDC_TOPIC)
  topic_source: HTTP query parameter and @Value property
  interaction: admin_offset_query
  consumer: none (AdminClient metadata and offsets only)
  consumer_group: not_applicable
  deserializer: not_applicable
  payload_fields_read: []
  headers_read: []
  effect: HTTP response with an offset difference
  evidence:
  - EV-D-008
  - EV-D-028
  - EV-D-035
```

## Side Effects

```yaml
kafka_side_effects:
  consumption_path_side_effects: []
  consumption_path_basis: the consumer loops write only JVM memory; KafkaMessageCountService issues no Mongo write, HTTP call, email, or Kafka send (EV-D-015, EV-D-019, EV-D-030)
  related_effects_outside_kafka_consumption:
  - id: SE-D-001
    type: remote_http_mutation_request
    trigger: POST from PublishGoldenRecordController to PublishGoldenRecordService.publish (HTTP initiated, not Kafka initiated)
    target: remote GoldenRecord service POST /v5/publishGoldenRecord
    kafka_relevance: request carries kafkaTopicName values; the remote service performs any Kafka publication
    operation_identity: none observed in the request URI
    owner_topic_for_http_detail: E
    evidence:
    - EV-D-041
```

## Kafka Scenario Inputs

```yaml
kafka_scenario_inputs:
  confluent_kafka:
    used_by_production_code: true
    interaction_types:
    - consumer
    - admin
    evidence:
    - EV-D-002
    - EV-D-005
    - EV-D-011
    - EV-D-013
    - EV-D-018
    - EV-D-028
  application_database:
    used_by_production_code: true
    kafka_topic_note: MongoDB use is inventoried by the data topic; on the Kafka path only a read-only Golden Record find occurs on HTTP requests
    evidence_basis:
    - EV-D-030
  processing_model:
    value: stateless_consumer
    rationale: the application only consumes and reads offsets; it produces nothing (producer scan), transforms nothing to another topic, bridges no topics, triggers no external effect from consumption, and keeps no durable or Kafka-backed state; its counters are non-durable JVM memory rebuilt by timestamp replay at each start
    policy_basis: kafka-operating-scenario-policy.yml lists the processing_model values without definition text (EV-D-055); the value is chosen by label against the observed behavior (UNC-D-001)
    evidence:
    - EV-D-010
    - EV-D-015
    - EV-D-019
    - EV-D-030
    - EV-D-055
  regional_processing_model:
    value: multi_active
    evidence_status: approved_context
    repository_observation: no region or role gate; consumers start on every instance in every deployment that runs the artifact
    source_state_value_from_context: single_active
    evidence:
    - EV-D-046
    - EV-D-011
  external_side_effects:
    value: none
    scope: Kafka consumption path
    evidence:
    - EV-D-015
    - EV-D-019
    - EV-D-030
    context_declaration: approved context declares external_side_effects present unknown (EV-D-050)
  kafka_backed_state:
    value: none
    basis: no compacted-topic reads for state, no Kafka Streams store; in-memory only
    evidence:
    - EV-D-010
  kafka_cluster_model:
    value: independent_regional_clusters
    evidence_status: approved_application_context
    stretched_cluster: false
    cluster_per_region: true
    evidence:
    - EV-D-046
    - EV-D-048
```

## Approved Kafka Context (Separate Provenance)

```yaml
approved_kafka_context:
  source_path: application-context/application-architecture-context.yml
  context_version: 1.0.0
  lifecycle_status: approved
  expected_scenario_rule_id: KAFKA-SCENARIO-006
  source:
    scenario: active_standby
    regional_processing_model: single_active
    cluster_model: independent_regional_clusters
  target:
    scenario: independent_regional_active_active
    regional_processing_model: multi_active
    cluster_model: independent_regional_clusters
  shared_service_operating_model:
    source: active_standby
    target: active_active
  connectivity_target:
    local_region_affinity_required: true
    topic_mirroring_required: true
    offset_translation_required: true
    internal_topics_mirroring_required: false
  assessment_scope: in_scope
  design_contracts:
  - path: application-context/designs/Kafka-design.md
    decision_id: ADR-KAFKA-001
    version: 2.1.0
    status: approved
    evidence:
    - EV-D-051
    - EV-D-052
  - path: application-context/designs/Processing-design.md
    decision_id: ADR-PROCESSING-001
    version: 2.1.0
    status: approved
    evidence:
    - EV-D-053
  offline_validator:
    tool: tools/validate_atlas_kafka_scenario.py
    resolution_status: consistent
    kafka_rule_id: KAFKA-SCENARIO-006
    kafka_scenario: independent_regional_active_active
    scope_bindings:
      mongodb: in_scope
      confluent-kafka: in_scope
    unresolved_inputs: []
    errors: []
    deployed_topology_verified: false
    approval_authenticity_verified: false
    production_integration_verified: false
    exit_code: 0
  rule_006_policy_reference:
  - EV-D-056
  provenance: approved_application_context (not repository evidence)
  evidence:
  - EV-D-045
  - EV-D-046
  - EV-D-047
  - EV-D-048
  - EV-D-049
```

## Rule 006 Repository Kafka Facts

```yaml
rule_006_repository_kafka_facts:
  event_identity:
    observation: 'no record header is read (headers() calls: 0; eventId, originRegion, causationId tokens: 0); the debug response identifies records by topic, partition, offset, and timestamp'
    evidence:
    - EV-D-026
    - EV-D-032
  deduplication:
    observation: none; counters append per record, and a consumer restart re-reads the window into retained deques
    evidence:
    - EV-D-015
    - EV-D-017
  origin_topic_binding:
    observation: one literal topic name MEITEM-GOLDEN-RECORD with no region suffix and no configuration key; the contract naming <logical topic>-<region> with both origin topics bound per region is not represented in code
    evidence:
    - EV-D-007
    - EV-D-051
    - EV-D-052
  local_region_bootstrap_selection:
    observation: one deployment-injected bootstrap list (KAFKA_BOOTSTRAP_SERVERS); no region key, alias, secondary list, or fallback; deployed per-region values are external (EG-D-001)
    evidence:
    - EV-D-003
  offset_recovery:
    observation: committed group offsets are not used; each start positions by timestamp lookup on the connected cluster, so no cross-cluster offset translation is consumed by this code
    evidence:
    - EV-D-013
    - EV-D-014
    - EV-D-018
  loop_prevention:
    observation: no Kafka production in the repository, so received events are never republished
    evidence:
    - EV-D-002
  completion_boundary:
    observation: the consumers do not change authoritative state (no Mongo write); the Processing design receipt and offset-completion rules address listeners that change authoritative state
    evidence:
    - EV-D-030
    - EV-D-053
  ordering_dependence:
    observation: counts do not depend on ordering; deque front pruning assumes ascending timestamps although two threads append to the 7d deques
    evidence:
    - EV-D-019
  remote_cluster_dependence:
    observation: no second cluster is referenced, so local processing does not depend on a remote cluster
    evidence:
    - EV-D-003
    - EV-D-029
```

## Kafka Hosting Provider

```yaml
kafka_hosting_provider:
  repository_established: false
  value: unknown
  repository_signals:
  - SASL_SSL default security protocol
  - SCRAM-SHA-512 default mechanism with ScramLoginModule
  - raw Apache kafka-clients library
  confluent_specific_signals_found:
    io_confluent: 0
    schema_registry: 0
    confluent_cloud: 0
    PlainLoginModule: 0
    OAuthBearer: 0
  note: SCRAM over SASL_SSL is offered by several Kafka distributions and services, so it does not identify a provider; the approved context states the provider is not established (EV-D-045)
  evidence:
  - EV-D-003
  - EV-D-006
  - EV-D-029
  - EV-D-045
```

## Kafka Health, Telemetry, and Tests

```yaml
kafka_health_telemetry_tests:
  kafka_health_indicator: false
  micrometer_kafka_metrics: false
  lag_metric: false
  token_counts:
    HealthIndicator: 0
    MeterRegistry: 0
    KafkaClientMetrics: 0
  readiness_participation: none; consumer failure or lag is not reflected in actuator health
  logging: INFO on start and catch-up completion; WARN with exception message on consumer restart
  http_freshness_fields: cacheFresh and refreshInProgress in image-change responses
  unused_signal: topicLastPollMs is written and never read
  tests:
    test_java_files: 0
    kafka_test_libraries_declared: false
    test_yaml_kafka_keys_bound_by_main_code: false
  evidence:
  - EV-D-033
  - EV-D-040
  - EV-D-022
```

## Registry Activation Facts

```yaml
registry_activation_facts:
  service_key: confluent-kafka
  registry_inventory_dependencies:
  - confluent-kafka
  - spring-kafka
  registry_repository_patterns:
  - KafkaTemplate
  - KafkaListener
  - spring.kafka.bootstrap-servers
  - schema.registry.url
  literal_pattern_matches:
    KafkaTemplate: 0
    KafkaListener: 0
    spring.kafka.bootstrap-servers: 0
    schema.registry.url: 0
  spring_kafka_dependency_present: false
  production_kafka_use_observed: true
  production_kafka_use_basis: raw kafka-clients KafkaConsumer constructions (3) and AdminClient.create (1) in main code
  approved_context_identity: dependency_expectations confluent-kafka required; shared_service_assessment_scope confluent-kafka in_scope
  activation_route_note: activation through the inventory dependency confluent-kafka by normalizing raw kafka-clients production use to the approved-context service identity is a composer decision (UNC-D-004)
  evidence:
  - EV-D-054
  - EV-D-049
  - EV-D-002
```

## Disabled-Domain Presence

```yaml
disabled_domain_presence:
- domain: frontend_application
  status: disabled
  file: source/src/main/resources/templates/golden-record-view.ftlh
  presence: dashboard calls message-count for three topic names and polls image-change counts every 8 s
  evidence:
  - EV-D-043
  - EV-D-044
- domain: deployment_configuration
  status: disabled
  presence: KAFKA_* and GOLDEN_PUBLISH_CDC_TOPIC values are injected outside application code (application.yml comment names the Helm chart); values not inspected
  evidence:
  - EV-D-003
```

## Evidence

```yaml
evidence_items:
- id: EV-D-001
  file: source/build.gradle
  symbol: org.springframework.boot
  start_line: 3
  end_line: 4
  provenance: repository
  observation: Spring Boot Gradle plugin 3.4.13 and io.spring.dependency-management 1.1.4 are applied, so the Boot BOM manages library versions that are not pinned directly.
  confidence: high
- id: EV-D-002
  file: source/build.gradle
  symbol: kafka-clients
  start_line: 48
  end_line: 48
  provenance: repository
  observation: The only Kafka library is org.apache.kafka:kafka-clients pinned to 3.7.0 on the implementation configuration. No spring-kafka, kafka-streams, reactor-kafka, or io.confluent artifact is declared (walk basis in the client inventory block).
  confidence: high
- id: EV-D-003
  file: source/src/main/resources/application.yml
  symbol: bootstrap-servers
  start_line: 72
  end_line: 81
  provenance: repository
  observation: kafka.connection.* binds bootstrap-servers to ${KAFKA_BOOTSTRAP_SERVERS} (no default), sasl-mechanism to ${KAFKA_SASL_MECHANISM:SCRAM-SHA-512}, security-protocol to ${KAFKA_SECURITY_PROTOCOL:SASL_SSL}, username and password to ${KAFKA_USERNAME} and ${KAFKA_PASSWORD} (no defaults), and kafka.connection.topic.golden-publish-cdc to ${GOLDEN_PUBLISH_CDC_TOPIC} (no default). One bootstrap value exists; there is no region-keyed or secondary cluster key. The comment states the broker list is injected per environment by the Helm chart.
  confidence: high
- id: EV-D-004
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaConnectionConfig.java
  symbol: KafkaConnectionConfig
  start_line: 18
  end_line: 26
  provenance: repository
  observation: '@ConfigurationProperties(prefix = "kafka.connection") class with fields bootstrapServers, saslMechanism (field default SCRAM-SHA-512), securityProtocol (field default SASL_SSL), username, password. The class has no topic field, so kafka.connection.topic.* is not bound here (it is read separately through @Value). No validation annotations.'
  confidence: high
- id: EV-D-005
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: kafkaAdminClient
  start_line: 34
  end_line: 41
  provenance: repository
  observation: One @Lazy singleton AdminClient @Bean is created with AdminClient.create(props) on first use. The bean method declares no destroyMethod, so Spring default destroy-method inference applies to the public close() of AdminClient when the bean was created.
  confidence: high
- id: EV-D-006
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: buildKafkaProperties
  start_line: 45
  end_line: 61
  provenance: repository
  observation: 'AdminClient properties: bootstrap.servers, security.protocol and sasl.mechanism from KafkaConnectionConfig; sasl.jaas.config built at runtime with ScramLoginModule from the username and password properties (values come from KAFKA_USERNAME and KAFKA_PASSWORD; no literal credential in source); ssl.endpoint.identification.algorithm https; request.timeout.ms 30000; default.api.timeout.ms 30000. client.id, retries, retry/reconnect backoff, and metadata settings are unset (library defaults).'
  confidence: high
- id: EV-D-007
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: WATCH_TOPICS
  start_line: 56
  end_line: 57
  provenance: repository
  observation: The continuously consumed topic set is a compile-time literal list with one entry, MEITEM-GOLDEN-RECORD. No configuration key, environment variable, or region suffix supplies this topic name.
  confidence: high
- id: EV-D-008
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: goldenPublishCdcTopic
  start_line: 61
  end_line: 62
  provenance: repository
  observation: '@Value injects kafka.connection.topic.golden-publish-cdc with no default expression. The YAML value is ${GOLDEN_PUBLISH_CDC_TOPIC} with no default (EV-D-003). This field is used only by the offset-count path (EV-D-028).'
  confidence: high
- id: EV-D-009
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: kafkaAdminClient
  start_line: 64
  end_line: 73
  provenance: repository
  observation: The service receives a @Lazy AdminClient (lazy resolution proxy), the KafkaConnectionConfig, and the meitemGoldenrecordMongoTemplate MongoTemplate by field injection.
  confidence: high
- id: EV-D-010
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: topicTimestamps
  start_line: 77
  end_line: 92
  provenance: repository
  observation: 'All consumption results are held in JVM memory: ConcurrentHashMap of ConcurrentLinkedDeque<Long> timestamps (24h and 7d), a deque of item-summary maps for 7 days, AtomicBoolean caught-up flags per window, AtomicLong last-poll times, and an AtomicBoolean running flag. No collection, cache, or topic persists these values.'
  confidence: high
- id: EV-D-011
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: startContinuousConsumers
  start_line: 94
  end_line: 124
  provenance: repository
  observation: '@PostConstruct clears the in-memory maps and, for each WATCH_TOPICS entry, starts two daemon threads with new Thread(...): kafka-listener-24h-<topic> running runConsumer and kafka-listener-7d-<topic> running runConsumer7d. Start is unconditional: no property, profile, region, role, or leader check gates it. Thread start does not wait for Kafka connectivity.'
  confidence: high
- id: EV-D-012
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: stopConsumers
  start_line: 126
  end_line: 130
  provenance: repository
  observation: '@PreDestroy only sets running=false and logs. It does not call consumer.wakeup(), interrupt the threads, or join them. Loops observe the flag after the current poll(500 ms) returns; a thread inside the 15 s restart sleep is not interrupted. Threads are daemon threads, so they do not block JVM exit.'
  confidence: high
- id: EV-D-013
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: runConsumer
  start_line: 134
  end_line: 154
  provenance: repository
  observation: Each outer-loop iteration constructs a new KafkaConsumer in try-with-resources, resolves partitions through the AdminClient, and calls consumer.assign(...) on all partitions (manual assignment, no subscribe and no group membership). Start offsets come from AdminClient.listOffsets with OffsetSpec.forTimestamp(now minus 24h) and catch-up targets from OffsetSpec.latest(), each bounded by get(30, SECONDS).
  confidence: high
- id: EV-D-014
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: seekToEnd
  start_line: 155
  end_line: 169
  provenance: repository
  observation: Per partition the consumer seeks to the timestamp-derived offset, or seekToEnd when no offset exists for that timestamp. The caught-up flag is reset to false on every (re)start. Committed group offsets are never read.
  confidence: high
- id: EV-D-015
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: hasImageChange
  start_line: 171
  end_line: 195
  provenance: repository
  observation: The 24h thread polls every 500 ms while running is true. For each record whose JSON has metaData.lastUpdatedCategory containing imagesAndRichContent, it appends record.timestamp() to the 24h deque and to the 7d deque and appends an item summary to the 7d item deque. Entries are appended per record; there is no key, offset, or event-identifier check, so a record read twice is counted twice. Old entries are pruned from the front of the deques.
  confidence: high
- id: EV-D-016
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: topicCaughtUp
  start_line: 197
  end_line: 208
  provenance: repository
  observation: Until caught up, each iteration compares consumer.position(tp) (no explicit timeout argument, so default.api.timeout.ms 30000 applies) with the end offsets captured at start; when every partition reaches its target the 24h caught-up flag becomes true. After that, broker unavailability is not detected by this loop because poll returns empty batches.
  confidence: high
- id: EV-D-017
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep
  start_line: 212
  end_line: 222
  provenance: repository
  observation: Any Exception from construction, AdminClient calls, seek, poll, or position is caught, logged at WARN with e.getMessage(), followed by a fixed 15 s sleep and a full restart (new consumer, re-resolved partitions, re-seek to now minus 24h). The deques are not cleared on restart, so records already counted inside the window are appended again. There is no retry cap, exponential backoff, or health signal.
  confidence: high
- id: EV-D-018
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: runConsumer7d
  start_line: 227
  end_line: 259
  provenance: repository
  observation: The 7-day thread repeats the 24h pattern with a separate KafkaConsumer (own random group id), manual assign of all partitions, and seek to the offset for now minus 7 days (seekToEnd when none), using AdminClient listOffsets with 30 s bounds.
  confidence: high
- id: EV-D-019
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: oneDayAgo
  start_line: 262
  end_line: 284
  provenance: repository
  observation: The 7-day thread stores only matching records older than 24h (relative to processing time) into the 7d deques; the 24h thread supplies the recent part. Both threads append to topicTimestamps7d and topicItems7d, so deque order is not strictly by timestamp, and pruning removes only from the front until the first in-window entry.
  confidence: high
- id: EV-D-020
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep
  start_line: 301
  end_line: 311
  provenance: repository
  observation: The 7-day thread has the same catch-all, 15 s fixed sleep, and full restart behavior as the 24h thread, without clearing its deques.
  confidence: high
- id: EV-D-021
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: resolvePartitions
  start_line: 314
  end_line: 324
  provenance: repository
  observation: Partitions come from AdminClient.describeTopics(...).allTopicNames().get(30, SECONDS). A missing topic raises IllegalArgumentException, which the consumer loops treat like any other error (15 s restart).
  confidence: high
- id: EV-D-022
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeCountByTopicLast24Hours
  start_line: 328
  end_line: 358
  provenance: repository
  observation: The 24h count API reads only the in-memory deque of the serving instance (size after front pruning) and reports cacheHit true, cacheFresh equal to the caught-up flag, and refreshInProgress as its negation. It performs no Kafka call.
  confidence: high
- id: EV-D-023
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeCountByTopicLast7Days
  start_line: 360
  end_line: 390
  provenance: repository
  observation: The 7-day count API reads only the in-memory 7d deque of the serving instance and the 7d caught-up flag. It performs no Kafka call.
  confidence: high
- id: EV-D-024
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeItemsLast7Days
  start_line: 392
  end_line: 431
  provenance: repository
  observation: The 7-day items API copies matching in-memory item summaries with a non-blank upc, sorts and pages them, then calls enrichItemsWithGoldenDb for the page (Mongo read, EV-D-030). It performs no Kafka call.
  confidence: high
- id: EV-D-025
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: findItemMessagesFromKafkaLast7Days
  start_line: 451
  end_line: 473
  provenance: repository
  observation: On demand (HTTP debug request), a new KafkaConsumer is constructed per request on the request thread, assigned all partitions of each WATCH_TOPICS topic, positioned with offsetsForTimes(now minus 7 days, 30 s) or seekToEnd, and endOffsets(30 s) is captured. The consumer is closed by try-with-resources.
  confidence: high
- id: EV-D-026
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: idlePolls
  start_line: 475
  end_line: 505
  provenance: repository
  observation: The debug scan polls in 500 ms steps, matches records by raw substring payload.contains(itemId), and returns topic, partition, offset, Kafka timestamp, and raw payload. It stops at the limit, when every partition reaches the captured end offsets, or after 20 consecutive empty polls. The scan reads up to 7 days of the topic per request; no concurrency guard limits parallel requests.
  confidence: high
- id: EV-D-027
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getMessageCount
  start_line: 521
  end_line: 524
  provenance: repository
  observation: getMessageCount(topic, hours) delegates to the offset-range count. No caller of this overload was found in main code (the controller calls getMessageCountForTimeRange).
  confidence: high
- id: EV-D-028
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getMessageCountForTimeRange
  start_line: 530
  end_line: 566
  provenance: repository
  observation: 'Offset-based count for any topic name: the literal MEITEM-goldenpublish-cdc is replaced by the configured GOLDEN_PUBLISH_CDC_TOPIC value; other names pass through unchanged. It runs describeTopics plus two listOffsets calls, each bounded by get(30, SECONDS), on the calling HTTP thread, and sums end minus start offsets per partition. No record payload is read.'
  confidence: high
- id: EV-D-029
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: buildConsumerProps
  start_line: 570
  end_line: 594
  provenance: repository
  observation: 'Consumer properties: group.id "image-change-live-" plus UUID.randomUUID() (new value per consumer construction), enable.auto.commit false, auto.offset.reset none, max.poll.records 5000, fetch.max.bytes 52428800, max.partition.fetch.bytes 10485760, fetch.min.bytes 1, fetch.max.wait.ms 500, request.timeout.ms 30000, default.api.timeout.ms 30000, session.timeout.ms 30000, heartbeat.interval.ms 10000, max.poll.interval.ms 300000, String key and value deserializers, security.protocol and sasl.mechanism from KafkaConnectionConfig, sasl.jaas.config built at runtime from username and password properties. client.id, ssl.endpoint.identification.algorithm, isolation.level, and backoff keys are unset.'
  confidence: high
- id: EV-D-030
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: goldenRecordMongoTemplate.find
  start_line: 755
  end_line: 763
  provenance: repository
  observation: Item enrichment issues a read-only MongoTemplate.find on gr_goldenitemrecord for the itemIds and upcs of one HTTP page. It runs on the HTTP request path, not inside the consumer loops. The enclosing method catches Exception and logs a WARN, leaving the items unenriched. No insert, update, upsert, or delete is issued from KafkaMessageCountService.
  confidence: high
- id: EV-D-031
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: hasImageChange
  start_line: 603
  end_line: 621
  provenance: repository
  observation: Payload match parses JSON with Jackson; for MEITEM-GOLDEN-RECORD it checks metaData.lastUpdatedCategory for imagesAndRichContent. Any parse exception returns false, so malformed or non-JSON records are skipped without logging, retry, or quarantine and do not stop the poll loop. The MEITEM-GOLDEN-RECORD-CHANGE-EVENT branch is unreachable from the consumers because WATCH_TOPICS holds only MEITEM-GOLDEN-RECORD.
  confidence: high
- id: EV-D-032
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: extractItemSummary
  start_line: 623
  end_line: 650
  provenance: repository
  observation: Item summaries keep upc, itemId, lastUpdatedCategory, derived status, derived event time, metaData.goldenRecordUpdatedOn, Kafka message timestamp, and topic. No eventId, originRegion, causationId, or other header value is read; ConsumerRecord.headers() is not called anywhere in main code.
  confidence: high
- id: EV-D-033
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: topicLastPollMs
  start_line: 174
  end_line: 174
  provenance: repository
  observation: The 24h loop records the last poll time per topic. A whole-file token count shows topicLastPollMs is only declared, cleared, initialized, and set; no method reads its value (no exposure through HTTP, health, or metrics).
  confidence: high
- id: EV-D-034
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController
  start_line: 27
  end_line: 37
  provenance: repository
  observation: KafkaController is a @RestController under /api/v1/kafka (servlet context path /msp-golden-record) that delegates to KafkaMessageCountService. It holds no lock, rate limit, or concurrency guard.
  confidence: high
- id: EV-D-035
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getMessageCount
  start_line: 39
  end_line: 80
  provenance: repository
  observation: GET /api/v1/kafka/message-count?topic=... computes the 06:00 to 17:00 America/Los_Angeles window for today and calls the offset-range count with the caller-supplied topic name (no allow-list). IllegalArgumentException maps to 404; any other exception maps to 500 with the exception message in the body.
  confidence: high
- id: EV-D-036
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getImageChangeCount24Hours
  start_line: 82
  end_line: 112
  provenance: repository
  observation: GET /api/v1/kafka/image-change-count-24h returns the in-memory 24h count for MEITEM-GOLDEN-RECORD with cacheFresh and refreshInProgress copied from the service. No Kafka call is made on this request.
  confidence: high
- id: EV-D-037
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getImageChangeCount7Days
  start_line: 114
  end_line: 144
  provenance: repository
  observation: GET /api/v1/kafka/image-change-count-7d returns the in-memory 7-day count for MEITEM-GOLDEN-RECORD. No Kafka call is made on this request.
  confidence: high
- id: EV-D-038
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getImageChangeItems7Days
  start_line: 146
  end_line: 186
  provenance: repository
  observation: GET /api/v1/kafka/image-change-items-7d?page&size returns paged in-memory item summaries enriched from Golden Record MongoDB. size has a lower bound check only (no upper bound).
  confidence: high
- id: EV-D-039
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: getDebugImageChangeItemMessages
  start_line: 188
  end_line: 222
  provenance: repository
  observation: GET /api/v1/kafka/debug/image-change-item-messages?itemId&limit&imageChangeOnly clamps limit to 1..20 and runs the per-request 7-day Kafka scan (EV-D-025, EV-D-026) on the request thread; raw payloads are returned in the response.
  confidence: high
- id: EV-D-040
  file: source/src/test/resources/application-test.yml
  symbol: kafka
  start_line: 81
  end_line: 100
  provenance: repository
  observation: Test configuration defines kafka.producer.bootstrap-servers, kafka.backoff.*, kafka.group.id, kafka.max.poll.*, kafka.session.timeout, kafka.heartbeat.interval, kafka.request.timeout, and kafka.factory.concurrancy. Main code binds only kafka.connection.* and kafka.connection.topic.golden-publish-cdc, so none of these test keys are read. The repository has no src/test/java files.
  confidence: high
- id: EV-D-041
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: buildUri
  start_line: 65
  end_line: 82
  provenance: repository
  observation: The publish proxy forwards caller-selected kafkaTopicName values as query parameters on POST /v5/publishGoldenRecord to the remote GoldenRecord service. The application itself does not produce to Kafka; any publication happens in the remote service. No request or operation identifier is added to the URI.
  confidence: high
- id: EV-D-042
  file: source/README.md
  symbol: /api/v1/kafka/status
  start_line: 243
  end_line: 248
  provenance: repository
  observation: README lists GET /api/v1/kafka/status (Kafka connection status). No such mapping exists in KafkaController or elsewhere in main code; the README entry is documentation only.
  confidence: high
- id: EV-D-043
  file: source/src/main/resources/templates/golden-record-view.ftlh
  symbol: fetchTopicStats
  start_line: 9670
  end_line: 9673
  provenance: repository
  observation: 'Presence only (frontend_application domain disabled): the server-rendered dashboard calls message-count for MEITEM-goldenpublish-cdc, MEITEM-GOLDEN-RECORD-CHANGE-EVENT, and MEITEM-GOLDEN-RECORD.'
  confidence: high
- id: EV-D-044
  file: source/src/main/resources/templates/golden-record-view.ftlh
  symbol: setTimeout
  start_line: 7342
  end_line: 7346
  provenance: repository
  observation: 'Presence only (frontend_application domain disabled): while refreshInProgress is true the dashboard re-requests the 24h count every 8 s.'
  confidence: high
- id: EV-D-045
  file: application-context/application-architecture-context.yml
  symbol: MEITEM-GOLDEN-RECORD
  start_line: 19
  end_line: 30
  provenance: approved_application_context
  observation: Approved context states that the application consumes MEITEM-GOLDEN-RECORD over SASL_SSL to report publish statistics, does not produce Kafka messages, and that repository evidence does not establish deployed topology or the Kafka hosting provider.
  confidence: high
- id: EV-D-046
  file: application-context/application-architecture-context.yml
  symbol: KAFKA-SCENARIO-006
  start_line: 137
  end_line: 150
  provenance: approved_application_context
  observation: 'Approved Kafka operating model: expected rule KAFKA-SCENARIO-006; source active_standby with single_active processing; target independent_regional_active_active with multi_active processing; both use independent regional clusters, stretched_cluster false, cluster_per_region true.'
  confidence: high
- id: EV-D-047
  file: application-context/application-architecture-context.yml
  symbol: confluent-kafka
  start_line: 161
  end_line: 166
  provenance: approved_application_context
  observation: 'Approved shared-service operating model for confluent-kafka: source active_standby (current), target active_active (approved_target), scenario paths bound to kafka_operating_model.'
  confidence: high
- id: EV-D-048
  file: application-context/application-architecture-context.yml
  symbol: offset_recovery_reference
  start_line: 180
  end_line: 201
  provenance: approved_application_context
  observation: 'Approved target connectivity: independent regional clusters, local_region_affinity_required true, topic mirroring required (cluster_linking or approved replication platform) for business and compacted topics, offset translation required, references to Kafka-design.md#contract for ownership, direction, loop prevention, and offset recovery.'
  confidence: high
- id: EV-D-049
  file: application-context/application-architecture-context.yml
  symbol: confluent-kafka
  start_line: 216
  end_line: 223
  provenance: approved_application_context
  observation: confluent-kafka assessment_scope in_scope; the rationale names KafkaMessageCountService continuous consumers on MEITEM-GOLDEN-RECORD and the KafkaAdminConfig AdminClient over SASL_SSL, no production, and an unestablished hosting provider.
  confidence: high
- id: EV-D-050
  file: application-context/application-architecture-context.yml
  symbol: external_side_effects
  start_line: 312
  end_line: 314
  provenance: approved_application_context
  observation: Approved context declares external_side_effects present unknown with an empty type list.
  confidence: high
- id: EV-D-051
  file: application-context/designs/Kafka-design.md
  symbol: Consumers
  start_line: 19
  end_line: 28
  provenance: approved_application_context
  observation: 'Approved Kafka design (ADR-KAFKA-001 v2.1.0) contract rows: applications connect only to their own region cluster; one writable origin topic per region named <logical topic>-<region>; read-only mirrors; consumers subscribe to both origin topics on the local cluster; eventId and originRegion headers set once by producers; no republish of received events; ordering only per key within one origin-topic partition; offsets not equivalent across clusters.'
  confidence: high
- id: EV-D-052
  file: application-context/designs/Kafka-design.md
  symbol: Consumer topic settings bind both origin topics
  start_line: 30
  end_line: 40
  provenance: approved_application_context
  observation: 'Applying rules: every consumed topic is a logical topic under the contract; each region points bootstrap at its local cluster; consumer topic settings bind both origin topics; external producer header conformance is external evidence; exceptions need an approved addendum.'
  confidence: high
- id: EV-D-053
  file: application-context/designs/Processing-design.md
  symbol: changes authoritative state
  start_line: 36
  end_line: 36
  provenance: approved_application_context
  observation: Processing design (ADR-PROCESSING-001 v2.1.0) applies its receipt, transaction, and offset-completion rules to Kafka listeners or receivers that change authoritative state.
  confidence: high
- id: EV-D-054
  file: grounding/registry/dependency-standard-registry.yml
  symbol: confluent-kafka
  start_line: 221
  end_line: 234
  provenance: governance_policy
  observation: 'Registry activation for confluent-kafka: inventory_dependencies confluent-kafka or spring-kafka; repository_patterns KafkaTemplate, KafkaListener, spring.kafka.bootstrap-servers, schema.registry.url. None of the four literal patterns occurs in source (walk basis in the registry activation block); production Kafka use is through raw kafka-clients KafkaConsumer and AdminClient.'
  confidence: high
- id: EV-D-055
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: stateless_consumer
  start_line: 268
  end_line: 276
  provenance: governance_policy
  observation: The policy lists processing_model values stateless_producer, stateless_consumer, stream_transformer, topic_bridge, external_side_effect_processor, stateful_stream_processor, mixed, unknown. The policy provides value labels only, with no definition text per value.
  confidence: high
- id: EV-D-056
  file: grounding/governance/kafka-operating-scenario-policy.yml
  symbol: KAFKA-SCENARIO-006
  start_line: 328
  end_line: 347
  provenance: governance_policy
  observation: 'Rule 006 predicates: authoritative_state mongodb, Atlas global_cluster target, mongodb and confluent-kafka target active_active, no authoritative Azure SQL, Atlas contract validation consistent; expected target independent_regional_active_active, multi_active, independent clusters, topic mirroring required; repository-only inference not allowed.'
  confidence: high
```

## Evidence Gaps

```yaml
evidence_gaps:
- id: EG-D-001
  subject: Per-region KAFKA_BOOTSTRAP_SERVERS values and whether each regional deployment points at its local cluster
  owner: Kafka platform and deployment owners
  reason: deployment configuration domain disabled; values are injected at deploy time
  related_evidence:
  - EV-D-003
  - EV-D-048
- id: EG-D-002
  subject: Kafka hosting provider and cluster identity
  owner: Kafka platform team
  reason: no provider-specific signal in repository; approved context states it is not established
  related_evidence:
  - EV-D-045
- id: EG-D-003
  subject: Deployed origin and mirror topics for the logical topic consumed as MEITEM-GOLDEN-RECORD in each region, cluster links, and replication lag
  owner: Kafka platform team
  reason: external evidence under the Kafka design
  related_evidence:
  - EV-D-007
  - EV-D-051
- id: EG-D-004
  subject: External producer conformance for eventId and originRegion headers on MEITEM-GOLDEN-RECORD
  owner: producing application owners
  reason: producer is outside this repository
  related_evidence:
  - EV-D-052
- id: EG-D-005
  subject: Topic retention for MEITEM-GOLDEN-RECORD relative to the 7-day replay window
  owner: Kafka platform team
  reason: topic configuration is not in the repository
  related_evidence:
  - EV-D-018
- id: EG-D-006
  subject: ACLs for the SCRAM principal (describe, offsets, and read on topics that the message-count parameter can name)
  owner: Kafka platform team
  reason: broker authorization is external
  related_evidence:
  - EV-D-028
  - EV-D-035
- id: EG-D-007
  subject: Deployed GOLDEN_PUBLISH_CDC_TOPIC value
  owner: deployment owners
  reason: environment variable without a default; deployment domain disabled
  related_evidence:
  - EV-D-003
  - EV-D-008
- id: EG-D-008
  subject: Replica count per region, which multiplies full-topic readers and replay load
  owner: deployment owners
  reason: deployment configuration domain disabled
  related_evidence:
  - EV-D-011
```

## Uncertainties

```yaml
uncertainties:
- id: UNC-D-001
  subject: processing_model value definition
  detail: the scenario policy lists processing_model values without definitions; stateless_consumer is chosen by label for a consumer that keeps only non-durable in-memory counters
  evidence:
  - EV-D-055
  - EV-D-010
  resolution_path: composer confirmation or governance clarification
- id: UNC-D-002
  subject: Resolved kafka-clients version and default equality
  detail: declared 3.7.0; cached Boot 3.4.12 BOM manages 3.8.1; the 3.4.13 BOM and 3.7.0 jar are not cached; defaults were read from 3.9.1
  evidence:
  - EV-D-001
  - EV-D-002
  resolution_path: gradle dependencies report on a build host
- id: UNC-D-003
  subject: Startup behavior when Kafka environment variables are absent
  detail: '@ConfigurationProperties binding of an unresolved ${KAFKA_BOOTSTRAP_SERVERS} and @Value resolution of ${GOLDEN_PUBLISH_CDC_TOPIC} without a default follow Spring placeholder semantics that were not executed here'
  evidence:
  - EV-D-003
  - EV-D-004
  - EV-D-008
  resolution_path: context startup test without the variables
- id: UNC-D-004
  subject: Registry activation route for raw kafka-clients use
  detail: none of the registry repository_patterns matches and spring-kafka is absent, while production code uses KafkaConsumer and AdminClient and the approved context declares confluent-kafka required and in_scope
  evidence:
  - EV-D-054
  - EV-D-049
  resolution_path: composer or topic A activation decision
- id: UNC-D-005
  subject: Count accuracy under restarts and dual writers
  detail: code reading shows re-append after restart and non-monotonic 7d deque order; magnitude depends on restart frequency and traffic, which are runtime facts
  evidence:
  - EV-D-017
  - EV-D-019
  resolution_path: runtime observation
```

## Composer Notes

* Kafka standard activation: production use is raw kafka-clients (no registry literal pattern match); decide the activation route (UNC-D-004).
* processing_model stateless_consumer is chosen by label (UNC-D-001); regional_processing_model multi_active comes from the approved target, with the repository showing no region or role gate.
* external_side_effects none applies to the Kafka consumption path; the HTTP publish proxy (SE-D-001) belongs to the HTTP topic.
* The KafkaMessageCountService Mongo access is a read-only find on gr_goldenitemrecord (EV-D-030); merge with the data topic catalog.
* Health topic: no Kafka health indicator or metric; consumer failure is visible only in logs and in cacheFresh flags (EV-D-033).
* README documents GET /api/v1/kafka/status, which does not exist in code (EV-D-042).
* Test configuration kafka.* keys are not read by main code and the repository has no Java tests (EV-D-040).
* source/src/main/resources/application-local.yml.example holds literal credential-like values for non-Kafka services; nothing from it is quoted here.
* Offline validator tools/validate_atlas_kafka_scenario.py returned consistent for KAFKA-SCENARIO-006 (exit 0).
