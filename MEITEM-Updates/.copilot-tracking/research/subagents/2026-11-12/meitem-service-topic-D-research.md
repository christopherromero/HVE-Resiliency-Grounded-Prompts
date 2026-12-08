<!-- markdownlint-disable-file -->
# Topic D Research: Kafka Messaging, Kafka Scenario Inputs, Atlas-Kafka Joint Facts, External Side Effects

Step 1 inventory topic document for `meitem-service` (assessment workspace `meitem-service-11122026`). Discovery only. Repository observations come from `source/` (snapshot without Git metadata). Approved architecture intent from `application-context/application-architecture-context.yml` and the approved design contracts is recorded separately and never presented as repository evidence. Deployed Kafka topology is not inferred.

## Research Questions

1. Which Kafka producers exist, how they are built, and which client settings are explicit or default.
2. Which call sites publish, with what key, headers, payload and send handling, and how publish is ordered relative to state writes.
3. Whether any production consumer exists, and what consumer code and configuration is present but not active.
4. Kafka admin, topic, shutdown, health and metrics facts.
5. `kafka_scenario_inputs` in the governed shape.
6. Atlas-Kafka joint facts per the approved Processing and Kafka design contracts.
7. External side effects catalog.
8. Produced and consumed events for `repository_observed_interactions`.

## Summary

Kafka is used by production code as a producer. One production publish path exists: after the v4 create item flows complete (`/item/v4/createitem` and `/item/v4/warehouse/createitem`), `CreateItemProxy.saveItemNew` calls an `@Async` Optiva integration that sends one JSON message per ingredient to the topic bound to `meitem.kafka.producer.optiva.topic`, gated by the Togglz feature `MSP_OPTIVA_INTEGRATION` (EV-D-019 to EV-D-024). Messages carry no key and no headers; send results are only logged (fire-and-forget). The producer factory sets only bootstrap, serializers and SASL settings; durability and timeout settings are kafka-clients 3.9.1 defaults (EV-D-015). Consumer code exists (one batch `@KafkaListener` plus a bulk producer), but every bean in that path is conditional on `meitem.kafka.consumer.auto.start=true`, which is not present in effective repository configuration (the consumer block is commented out), so no consumer is created with repository configuration (EV-D-008, EV-D-029, EV-D-033). The production bulk upload path bypasses Kafka and processes items in an `@Async` loop that POSTs to this service's own create item endpoint (EV-D-038, EV-D-042). The single class in the `listeners` package is a Spring Data Mongo event listener, not a Kafka listener (EV-D-046).

No event identity, origin region, causation, operation identity, idempotency key, processing receipt or outbox tokens occur in main Java code (os.walk token scan, 1430 files). No region awareness or single-active gating is observed for Kafka. The approved context selects the Atlas Global Cluster target with independent regional active-active Kafka; the offline validator `tools/validate_atlas_kafka_scenario.py` returns `consistent` for the context structure (approval authenticity and deployed topology are not verified).

## Kafka Dependency Facts

```yaml
kafka_dependency_facts:
  spring_kafka:
    declared_version: 3.2.4
    declaration: explicit implementation dependency
    evidence:
    - EV-D-001
  kafka_clients:
    declared_version: 3.9.1
    declaration: explicit implementation dependency
    evidence:
    - EV-D-002
    effective_version_note: io.spring.dependency-management 1.0.15.RELEASE lets an explicit dependency version override the Spring Boot 3.3.4 managed version by default; Gradle resolution was not executed in this inventory (UNC-D-001).
  spring_kafka_test:
    declared_version: 3.2.4
    scope: testImplementation
    evidence:
    - EV-D-003
  spring_boot_plugin:
    version: 3.3.4
    dependency_management_plugin: 1.0.15.RELEASE
    evidence:
    - EV-D-004
  kafka_streams_dependency_declared: false
  schema_registry_or_avro_declared: false
  observation: No schema registry, Avro, or Kafka Streams dependency is declared in build.gradle; messages are String-serialized JSON.
```

## Producer Inventory

One production `ProducerFactory` and one `KafkaTemplate` exist, both in `KafkaPublishConfig`, active in every profile except `test` and not gated by any property. No raw `KafkaProducer` is constructed. Client defaults below were read from the cached `kafka-clients-3.9.1.jar` by running `ProducerConfig.configDef().defaultValues()` (Java 21, offline); they are library defaults, not deployed values.

```yaml
kafka_producer_inventory:
  producers:
  - producer_id: PRD-D-01
    class: com.albertsons.meitem.configuration.KafkaPublishConfig
    beans:
    - producerFactory (DefaultKafkaProducerFactory<String,String>)
    - kafkaTemplate (KafkaTemplate<String,String>)
    activation: '@Configuration @EnableKafka @Profile("!test"); no property condition'
    used_by_production_code: true
    explicit_properties:
    - property: bootstrap.servers
      source: meitem.kafka.bootstrap.server -> ${BOOTSTRAP_SERVER}
      evidence:
      - EV-D-014
      - EV-D-015
      - EV-D-011
    - property: key.serializer
      value: StringSerializer
      evidence:
      - EV-D-015
    - property: value.serializer
      value: StringSerializer
      evidence:
      - EV-D-015
    - property: security.protocol
      source: meitem.kafka.security.protocol -> ${SECURITY_PROTOCOL}
      evidence:
      - EV-D-015
      - EV-D-009
    - property: sasl.mechanism
      source: meitem.kafka.security.mechanism -> ${SECURITY_MECHANISM}
      evidence:
      - EV-D-015
      - EV-D-009
    - property: sasl.jaas.config
      source: meitem.kafka.security.login.module + ' required username=' + meitem.kafka.producer.username + ' password=' + quoted-if-special(meitem.kafka.producer.password)
      value: redacted (credential composed at runtime from environment)
      evidence:
      - EV-D-015
      - EV-D-007
    - property: ssl.endpoint.identification.algorithm
      value: empty string
      evidence:
      - EV-D-015
    not_set_in_repository:
    - acks
    - enable.idempotence
    - retries
    - delivery.timeout.ms
    - request.timeout.ms
    - max.block.ms
    - linger.ms
    - batch.size
    - compression.type
    - max.in.flight.requests.per.connection
    - transactional.id
    - retry.backoff.ms
    - retry.backoff.max.ms
    - reconnect.backoff.ms
    - reconnect.backoff.max.ms
    - metadata.max.age.ms
    - buffer.memory
    - client.dns.lookup
    - partitioner.ignore.keys
    - metadata.recovery.strategy
    template_settings:
      default_topic: not_set
      producer_listener: not_set
      observation_enabled: not_set
      transaction_id_prefix: not_set
      evidence:
      - EV-D-016
    latent_commented_settings:
    - setting: ssl.truststore.location/password/type
      evidence:
      - EV-D-017
      - EV-D-010
    evidence:
    - EV-D-013
    - EV-D-014
    - EV-D-015
    - EV-D-016
  producer_client_defaults:
    library: kafka-clients 3.9.1
    verification: ProducerConfig.configDef().defaultValues() executed against ~/.m2 kafka-clients-3.9.1.jar
    values:
      acks: all
      enable.idempotence: 'true'
      retries: '2147483647'
      delivery.timeout.ms: '120000'
      request.timeout.ms: '30000'
      max.block.ms: '60000'
      linger.ms: '0'
      batch.size: '16384'
      compression.type: none
      max.in.flight.requests.per.connection: '5'
      transactional.id: 'null'
      retry.backoff.ms: '100'
      retry.backoff.max.ms: '1000'
      reconnect.backoff.ms: '50'
      reconnect.backoff.max.ms: '1000'
      metadata.max.age.ms: '300000'
      buffer.memory: '33554432'
      client.dns.lookup: use_all_dns_ips
      partitioner.ignore.keys: 'false'
      metadata.recovery.strategy: none
    notes:
    - enable.idempotence defaults to true and no conflicting acks, retries or max.in.flight value is set in the repository; the broker-side effect depends on broker version and IDEMPOTENT_WRITE permission (EG-D-004).
    - max.block.ms bounds how long KafkaTemplate.send can block the calling thread on metadata or buffer space; the Optiva send runs on an @Async executor thread (EV-D-020).
    - These are library defaults; deployed overrides through environment are not visible in repository configuration.
  test_producers:
  - class: src/test TestKafkaConfig
    status: defined_but_unreferenced
    evidence:
    - EV-D-077
  spring_boot_kafka_autoconfiguration_note: Repository beans named producerFactory and kafkaTemplate are present, so Boot KafkaAutoConfiguration's missing-bean producer factory and template are expected to back off; spring.kafka.bootstrap-servers (EV-D-006) remains bound for Boot-managed Kafka beans such as KafkaAdmin (UNC-D-002).
```

## Publish Call Sites and Ordering

os.walk caller scan over `source/src/main/java` and `source/src/test/java` (comment lines excluded): `kafkaTemplate.send(` occurs at 2 production sites (KafkaPublishService line 24 and BulkItemUploadKafkaProducerImpl line 46). `sendMessage(` has 1 production caller (OptivaIntegrationServiceImpl line 65) and 11 test references. `publishKafkaMessageForOptivaIntegration(` has 1 production caller (CreateItemProxy line 178). `sendBulkItemMessage(` has no production caller (interface declaration and implementation only; 44 test references).

```yaml
kafka_publish_call_sites:
- publish_id: PUB-D-01
  sender: KafkaPublishService.sendMessage(String)
  topic_binding:
    config_key: meitem.kafka.producer.optiva.topic
    env_placeholder: MEITEM_OPTIVA_TOPIC_NAME
    default: none
  message_key: none (KafkaTemplate.send(topic, value); null key)
  headers: none added
  payload: 'String JSON {"itemId": <itemId>, "ingredientId": <ingredientId>} built with ObjectMapper.createObjectNode, one message per ingredient'
  send_handling: 'fire_and_forget: returns void, whenComplete logs failure at INFO and success with offset; payload logged in both branches; no .get(), no timeout, no retry wrapper, no outbox'
  exception_handling: synchronous exceptions from sendMessage are caught and logged per ingredient in processAndSendMessage; asynchronous send failures are logged only
  status: active_in_production_code
  evidence:
  - EV-D-018
  - EV-D-019
  - EV-D-021
  callers:
  - business_operation: v4 create item (DSD) and v4 create warehouse item
    entry_points:
    - endpoint_handler: CreateItemController.createItem -> saveItemNew(isDSD=true)
      evidence:
      - EV-D-023
    - endpoint_handler: CreateItemController.createWarehouseItem -> saveItemNew(isDSD=false)
      evidence:
      - EV-D-024
    indirect_entry: bulk upload processing POSTs to the same create item endpoints over HTTP (EV-D-038), so bulk uploads reach this publish path through a new HTTP request
    publish_call_site: source/src/main/java/com/albertsons/meitem/service/mongo/CreateItemProxy.java:178
    publish_gate:
    - Togglz feature MSP_OPTIVA_INTEGRATION active (runtime state external, EG-D-005)
    - create response cic not null
    - item navigation type INGREDIENT_MATERIAL
    - ingredient info present
    state_writes_before_publish: Item creation writes (Mongo, plus legacy CIC creation over HTTP whose service logs DB2 inserts) complete inside saveItemWithHierarchyGroups / saveWarehouseItemWithHierarchyGroups before publish is invoked; write locations and transaction annotations are owned by topic C (EV-D-022, EV-D-025, EV-D-059)
    ordering: state writes and workflow calls -> return to saveItemNew -> @Async Optiva publish (separate thread) -> audit info update and legacy SIMS PATCH (when ENABLE_AUDIT_INFO_AND_SIMS_UPDATE is active) -> jurisdiction population
    in_transaction: saveItemNew has no @Transactional annotation; publish runs on an @Async executor thread outside any caller transaction (EV-D-020, EV-D-022)
    outbox_or_retry: none observed (no outbox token in main code; no @Retryable on the publish path)
    publish_failure_effect_on_response: none; HTTP 201 response is produced independently of publish outcome
- publish_id: PUB-D-02
  sender: BulkItemUploadKafkaProducerImpl.sendBulkItemMessage(KafkaBulkItemMessage)
  topic_binding:
    config_key: meitem.kafka.producer.bulkitemupload.topic
    env_placeholder: MEITEM_BULK_ITEM_UPLOAD_TOPIC (commented out in application.yml)
    default: none in effective configuration
  message_key: itemId
  headers: none added
  payload: JSON of KafkaBulkItemMessage {itemId, authorizationMspToken, authToken, bulkUploadId}
  send_handling: returns the CompletableFuture; whenComplete logs failure at ERROR; serialization errors return a failed future
  status: code_present_conditional_bean_no_production_caller
  evidence:
  - EV-D-026
  - EV-D-027
  - EV-D-028
```

```yaml
declared_unused_kafka_keys:
- key: meitem.kafka.producer.topic
  env_placeholder: MEITEM_TOPIC_NAME
  readers_in_java: 0
  evidence:
  - EV-D-007
  observation: Declared in effective application.yml; no Java @Value or binding reads it (grep with ignored files included).
```

## Consumer Inventory

No production consumer is created with repository configuration. The single `@KafkaListener` (os.walk count 1 in main) and its container factory are conditional on `meitem.kafka.consumer.auto.start=true` with `matchIfMissing=false`. That key is not present in effective `application.yml` (yaml.compose confirms `meitem.kafka.consumer` absent; the block is commented, EV-D-008). Whether a deployment environment supplies the key (for example through relaxed binding of an environment variable) is external evidence (EG-D-002). The facts below describe dormant code and are latent observations, not production behavior.

```yaml
kafka_consumer_inventory:
  production_consumer_active_with_repository_configuration: false
  activation_condition: meitem.kafka.consumer.auto.start == true (ConditionalOnProperty matchIfMissing=false on KafkaConsumerConfig, BulkItemUploadConsumerImpl, BulkItemUploadKafkaProducerImpl; listener autoStartup bound to the same key)
  activation_key_in_effective_repository_configuration: absent (commented at application.yml lines 176-178)
  listeners_package_note: listeners/AttributeListener is an AbstractMongoEventListener (BeforeConvertEvent), not Kafka (EV-D-046)
  latent_consumers:
  - consumer_id: LC-D-01
    listener_id: bulk-item-upload-listener
    class: BulkItemUploadConsumerImpl.consumeBulkItemMessages
    topics:
    - ${meitem.kafka.producer.bulkitemupload.topic} (single topic setting)
    group_id: ${meitem.kafka.consumer.group.id:meitem-bulk-item-upload-consumer-group}
    container:
      batch_listener: true
      ack_mode: MANUAL
      concurrency: ${meitem.kafka.consumer.concurrency}
      poll_timeout: ${meitem.kafka.consumer.poll.timeout}
    consumer_properties:
      enable.auto.commit: false
      auto.offset.reset: earliest
      max.poll.records: ${meitem.kafka.consumer.max.poll.records}
      session.timeout.ms: ${meitem.kafka.consumer.session.timeout}
      heartbeat.interval.ms: 10000
      bootstrap: meitem.kafka.bootstrap.server with spring.kafka.bootstrap-servers fallback
    error_handler: DefaultErrorHandler FixedBackOff(${meitem.kafka.backoff.interval}, ${meitem.kafka.backoff.max_failure}); recoverer logs only; no DeadLetterPublishingRecoverer
    acknowledgment_behavior: acknowledges a batch when all records fail to parse and in finally for every batch, independent of per-item outcomes and batch-level exceptions
    per_item_retry: in-listener loop, maxRetryAttempts default 3, Thread.sleep retryDelayMs default 1000
    processing: 'BulkItemProcessingService.processItem: Mongo reads, workflow progress POST, self HTTP POST to /item/v4/createitem or /item/v4/warehouse/createitem, Mongo update on error'
    identity_or_dedup_before_processing: none observed (no event id, no receipt lookup)
    unset_required_properties_if_activated:
    - meitem.kafka.consumer.username
    - meitem.kafka.consumer.password
    - meitem.kafka.consumer.group.id
    - meitem.kafka.consumer.batch.size
    - meitem.kafka.consumer.concurrency
    - meitem.kafka.consumer.max.poll.records
    - meitem.kafka.consumer.session.timeout
    - meitem.kafka.consumer.poll.timeout
    - meitem.kafka.backoff.interval
    - meitem.kafka.backoff.max_failure
    - meitem.kafka.producer.bulkitemupload.topic
    evidence:
    - EV-D-029
    - EV-D-030
    - EV-D-031
    - EV-D-032
    - EV-D-033
    - EV-D-034
    - EV-D-035
    - EV-D-036
    - EV-D-037
    - EV-D-008
  production_bulk_path_without_kafka:
    flow: POST bulk upload endpoint (HTTP 202) -> BulkItemUploadServiceImpl.submitBulkItemUpload -> @Async BulkItemUploadAsyncProcessorImpl.processItemsAsync -> processItemDirect (up to 3 attempts, exponential backoff) -> BulkItemProcessingService.processItem
    kafka_involved: false
    evidence:
    - EV-D-045
    - EV-D-044
    - EV-D-042
    - EV-D-043
    - EV-D-037
    - EV-D-038
    - EV-D-039
    - EV-D-040
    - EV-D-041
```

## Kafka Admin, Lifecycle, Health and Metrics

```yaml
kafka_admin_lifecycle_observability:
  repository_kafka_admin_or_new_topic_beans: 0
  topic_creation_by_application: none observed (no NewTopic, TopicBuilder or KafkaAdmin in main code)
  producer_shutdown_handling_in_repository: none (no @PreDestroy, flush or close calls in main code)
  framework_shutdown_behavior: DefaultKafkaProducerFactory implements DisposableBean and SmartLifecycle and KafkaTemplate implements DisposableBean (class-file interfaces read from cached spring-kafka-3.2.4.jar); producer close at context shutdown is framework behavior. Whether in-flight @Async publish tasks finish before close depends on the async executor shutdown settings (topic F/B, UNC-D-003).
  kafka_health_indicator: none (no HealthIndicator in main code; Spring Boot provides no built-in Kafka health indicator)
  kafka_client_metrics: none bound in repository (no MicrometerProducerListener, KafkaClientMetrics or observation setting); the custom factory is not a Boot-customized factory (UNC-D-002)
  send_outcome_telemetry: log lines only (INFO for failure and success in KafkaPublishService)
  evidence:
  - EV-D-015
  - EV-D-016
  - EV-D-019
```

## Kafka Scenario Inputs

Shape follows `prompts/01-create-inventory-hve-task-researcher.prompt.md` (Kafka scenario inputs). Facts owned by the data topic are marked `from_topic_C`; topic D adds only the Kafka-adjacent observations it verified. `processing_model` allowed values (policy `required_classification`): stateless_producer, stateless_consumer, stream_transformer, topic_bridge, external_side_effect_processor, stateful_stream_processor, mixed, unknown.

```yaml
kafka_scenario_inputs:
  confluent_kafka:
    used_by_production_code: true
    interaction_types:
    - produce
    latent_interaction_types:
    - consume (conditional bean, not created with repository configuration)
    - produce to bulk topic (no production caller)
    evidence:
    - EV-D-013
    - EV-D-015
    - EV-D-016
    - EV-D-018
    - EV-D-019
    - EV-D-020
    - EV-D-021
    - EV-D-022
  application_database:
    used_by_production_code: true
    evidence_basis:
    - from_topic_C (MongoDB authoritative state)
    - EV-D-041 (MongoTemplate.updateFirst on transientitem in a processing path)
    - EV-D-037 (Mongo repository reads in processItem)
  azure_sql:
    used_by_production_code: false
    role: not_applicable
    evidence:
    - from_topic_C
    topic_D_note: No Azure SQL client observed in Kafka-related or side-effect code; approved scope marks azure-sql out_of_scope and not_expected.
  cosmos_db:
    used_by_production_code: false
    api: unknown
    throughput_model: unknown
    throughput_model_resolution_ref: not_applicable
    role: not_applicable
    multi_region_write_evidence:
      status: not_applicable
      indicators: []
    evidence:
    - from_topic_C
  other_databases:
  - dependency: ibm-db2
    used_by_production_code: from_topic_C
    topic_D_observation: db2jcc is declared; db2TransactionManager is referenced in @Transactional annotations; legacy CIC creation goes through the legacy HTTP service whose log text states DB2 inserts (EV-D-059).
  mongodb_atlas:
    used_by_production_code: true
    provider_evidence:
    - 'approved_application_context: dependency_variants.mongodb source atlas replica_set, target atlas global_cluster'
    - 'repository provider evidence: from_topic_C'
    source_deployment_model: replica_set
    target_deployment_model: global_cluster
    contract_policy: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
    contract_validation: consistent
    contract_validation_basis: tools/validate_atlas_kafka_scenario.py exit 0, resolution_status consistent, unresolved_inputs [], approval_authenticity_verified false, deployed_topology_verified false, production_integration_verified false
    scope_binding_refs:
    - architecture_context.shared_service_assessment_scope.services.mongodb (in_scope)
    - architecture_context.shared_service_assessment_scope.services.confluent-kafka (in_scope)
  processing_model:
    value: stateless_producer
    explanation: The only active Kafka interaction is request-driven production after item creation; the application keeps no Kafka-backed state and has no active consumer. Authoritative state lives in MongoDB (not in Kafka). Dormant consumer code, if activated by deployment configuration, would add an external_side_effect_processor role (workflow POST and self create item POST per record), which would make the model mixed.
    evidence:
    - EV-D-019
    - EV-D-022
    - EV-D-033
    - EV-D-037
    - EV-D-038
  regional_processing_model:
    value: unresolved
    evidence_status: unresolved
    repository_observations: No region-aware configuration, region property, active-role flag or conditional gating on the producer path; the producer configuration is active in every non-test profile. os.walk region token scan of main code finds only GDSN DTO field names.
    approved_context_values:
      source: single_active
      target: multi_active
    evidence:
    - EV-D-013
    - EV-D-011
    - EV-D-006
  external_side_effects:
    value: unknown
    explanation: Mutating outbound HTTP calls (email delivery, workflow, legacy CIC and SIMS, DCAT, meitem-api, batch uploads) and the Optiva Kafka publish occur in request and async paths without an idempotency key or operation identifier; whether each remote service treats repeats idempotently is not determinable from this repository (EG-D-007). See external_side_effects_catalog.
    evidence:
    - EV-D-048
    - EV-D-049
    - EV-D-050
    - EV-D-054
    - EV-D-059
    - EV-D-019
  kafka_backed_state:
    value: none
    evidence:
    - EV-D-015
    - EV-D-016
    basis: No Kafka Streams, state store, compacted-topic read-back or table materialization; no kafka-streams dependency declared; no consumer active.
  kafka_cluster_model:
    value: independent_regional_clusters
    evidence_status: approved_application_context
    context_paths:
    - architecture_context.kafka_operating_model.source.cluster_model
    - architecture_context.kafka_operating_model.target.cluster_model
    repository_cluster_selection_evidence: one bootstrap value per deployment from BOOTSTRAP_SERVER (both meitem.kafka.bootstrap.server and spring.kafka.bootstrap-servers); no client-side cluster selection or multi-cluster routing code
    evidence:
    - EV-D-006
    - EV-D-011
    - EV-D-014
```

## Approved Kafka Context (Separate Provenance)

```yaml
approved_kafka_context_D:
  source_path: application-context/application-architecture-context.yml
  context_version: 1.0.0
  lifecycle_status: approved
  kafka_operating_model:
    source:
      scenario: active_standby
      regional_processing_model: single_active
      cluster_model: independent_regional_clusters, stretched_cluster false
    target:
      scenario: independent_regional_active_active
      regional_processing_model: multi_active
      cluster_model: independent_regional_clusters, stretched_cluster false
    expected_scenario_rule_id: KAFKA-SCENARIO-006
  mirroring_contract_reference: application-context/designs/Kafka-design.md#contract (ADR-KAFKA-001 v2.1.0 approved)
  processing_contract_reference: application-context/designs/Processing-design.md#contract (ADR-PROCESSING-001 v2.1.0 approved)
  context_external_side_effects:
    present: unknown
    types: []
  atlas_kafka_validator_result:
    policy_id: MONGODB-ATLAS-KAFKA-OPERATING-SCENARIO
    policy_version: 1.0.0
    context_version: 1.0.0
    source_provider: atlas
    source_deployment_model: replica_set
    target_provider: atlas
    target_deployment_model: global_cluster
    kafka_rule_id: KAFKA-SCENARIO-006
    kafka_scenario: independent_regional_active_active
    resolution_status: consistent
    architecture_confirmation_required: false
    joint_controls_status: evaluate_when_repository_evidence_available
    unresolved_inputs: []
    deployed_topology_verified: false
    approval_authenticity_verified: false
    production_integration_verified: false
  repository_dependency_consistency: Repository production code uses MongoDB (from_topic_C) and produces to Kafka; no Azure SQL authoritative state observed. No dependency-level conflict with the approved Atlas plus Kafka pairing is observed by topic D.
```

## Atlas-Kafka Joint Facts

Each item maps a Processing-design or Kafka-design contract subject to what the repository shows. Values are observations only; adequacy is not judged. Token counts come from the os.walk scan of main Java code.

```yaml
atlas_kafka_joint_facts_D:
- contract_item: operation_identity
  contract_source: Processing-design.md#contract
  repository_status: not_observed
  observation: No operation identifier is generated or propagated on the publish path or the dormant consumer path; the Optiva payload holds itemId and ingredientId only.
  evidence:
  - EV-D-021
  - EV-D-036
- contract_item: event_identity
  contract_source: Kafka-design.md#contract, Processing-design.md#contract
  repository_status: not_observed
  observation: No eventId or originRegion header (0 occurrences of eventId, originRegion, RecordHeader, KafkaHeaders, ProducerRecord in main code); send(topic, value) adds no headers.
  evidence:
  - EV-D-019
- contract_item: deduplication
  contract_source: Processing-design.md#contract
  repository_status: not_observed
  observation: No processing_receipt collection or receipt lookup (0 occurrences of processing_receipt, processingReceipt, owningRegion). The dormant consumer processes each record without a receipt check.
  evidence:
  - EV-D-036
  - EV-D-037
- contract_item: database_kafka_completion
  contract_source: Processing-design.md#contract
  repository_status: observed_for_producer; not_applicable_to_active_consumers
  observation: Publish happens after item-creation writes complete, outside any caller transaction, on an @Async thread, fire-and-forget, with no outbox and no retry; publish failure is logged only. No active consumer offsets exist. Dormant consumer acknowledges every batch in finally regardless of item outcome.
  evidence:
  - EV-D-019
  - EV-D-020
  - EV-D-022
  - EV-D-035
- contract_item: additional_effects_scope
  contract_source: Processing-design.md#contract (Additional effects row)
  repository_status: observed
  observation: The approved Processing design states that outbound events and calls that mutate other services are additional effects needing a separately approved completion design; the Optiva publish and the mutating HTTP calls in external_side_effects_catalog fall in this category. No such additional-effects design is referenced in the application context.
  evidence:
  - EV-D-019
  - EV-D-048
  - EV-D-059
- contract_item: topic_ownership
  contract_source: Kafka-design.md#contract
  repository_status: configuration_binding_only
  observation: Producer writes to one topic name per deployment from MEITEM_OPTIVA_TOPIC_NAME (no default, no region suffix logic in code). Deployed per-region values are external evidence.
  evidence:
  - EV-D-007
  - EV-D-018
- contract_item: replication_direction
  contract_source: Kafka-design.md#contract
  repository_status: not_applicable_to_repository
  observation: Cluster links and mirror topics are external; no repository code addresses replication.
  evidence: []
- contract_item: loop_prevention
  contract_source: Kafka-design.md#contract
  repository_status: not_applicable_to_active_code
  observation: 'No active consumer, so no received event is republished. Dormant path note: a consumed bulk record would reach the create item endpoint over HTTP, which can publish a new Optiva message without a causationId header (different topic).'
  evidence:
  - EV-D-038
  - EV-D-022
- contract_item: offset_recovery
  contract_source: Kafka-design.md#contract
  repository_status: not_applicable_to_active_code
  observation: No active consumer group. Dormant consumer uses auto.offset.reset earliest, manual acknowledgment and a property-bound group id.
  evidence:
  - EV-D-030
  - EV-D-031
- contract_item: ordering_and_key
  contract_source: Kafka-design.md#contract (Ordering row)
  repository_status: observed
  observation: Optiva records are sent with a null key; the dormant bulk producer keys by itemId.
  evidence:
  - EV-D-019
  - EV-D-027
- contract_item: producer_completion
  contract_source: Kafka-design.md#contract (Producer completion row)
  repository_status: observed
  observation: acks and enable.idempotence are not set explicitly (library defaults all and true); the send result is observed only by a logging callback and not returned to the caller.
  evidence:
  - EV-D-015
  - EV-D-019
- contract_item: consumer_topic_binding
  contract_source: Kafka-design.md#contract (Consumers row)
  repository_status: not_applicable_to_active_code
  observation: Dormant listener topic setting names a single topic.
  evidence:
  - EV-D-034
```

## External Side Effects Catalog

Topic E owns HTTP client construction and timeouts; this catalog records only side-effect classification facts. Caller locations come from an os.walk scan of `source/src/main/java` (comment lines excluded). `mutating` means the HTTP method or the endpoint name indicates a state change in the remote system; it is not a judgment of idempotency.

```yaml
external_side_effects_catalog:
- id: SE-D-01
  target: Kafka Optiva topic (meitem.kafka.producer.optiva.topic)
  type: event_publication
  operation: produce
  classification: mutating
  client_call_site: KafkaPublishService.sendMessage
  callers:
  - service/ingredients/impl/OptivaIntegrationServiceImpl.java:65 (from service/mongo/CreateItemProxy.java:178)
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none (producer library retries only)
  execution_mode: '@Async, fire-and-forget'
  response_handling: callback logs only
  evidence:
  - EV-D-019
  - EV-D-021
  - EV-D-022
- id: SE-D-02
  target: Partner Pod email service (meitem.partnerpod.baseUrl + /email)
  type: email_delivery
  operation: POST
  classification: mutating
  client_call_site: NotifyItemActionsServiceImpl.invokePartnerPodEmailService
  callers:
  - service/NotifyItemActionsServiceImpl.java:137 (sendEmailBasedOnTemplate) <- controller/item/EmailItemActionsController.java:26 (sendEmailForItemActions)
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: synchronous in request thread, blocking
  response_handling: body read as String; errors propagate
  evidence:
  - EV-D-048
  - EV-D-075
- id: SE-D-03
  target: Batch service single email trigger (meitem.batch.baseurl + /batch/triggersingleemail)
  type: email_delivery
  operation: POST
  classification: mutating
  client_call_site: ItemEventServiceImpl.sendEmailForSingleItem
  callers:
  - service/ItemEventServiceImpl.java:166
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: '@Async, blocking inside the async task'
  response_handling: status compared to OK and logged; only RestClientException caught
  evidence:
  - EV-D-049
  - EV-D-073
- id: SE-D-04
  target: SMTP through JavaMailSender
  type: email_delivery
  operation: send
  classification: latent_commented_out
  client_call_site: EmailNotificationService.sendNotification (send lines commented)
  callers:
  - configuration/WorkflowProcessor.java:75
  idempotency_key_or_operation_id: not_applicable
  retry_wrapping: not_applicable
  execution_mode: no send in effective code; history saved as success
  response_handling: not_applicable
  evidence:
  - EV-D-047
  - EV-D-005
- id: SE-D-05
  target: Workflow service (meitem.workflow.baseUrl)
  type: partner_service_mutation
  classification: mutating
  operations:
  - operation: POST draftPath
    client: WorkflowServiceClient.draft
    callers:
    - service/mongo/impl/DsdUploadServiceImpl.java:1684
    error_handling: logged only
    evidence:
    - EV-D-051
  - operation: POST startPath
    client: WorkflowServiceClient.start
    callers:
    - service/mongo/impl/DsdUploadServiceImpl.java:1696
    error_handling: logged only
    evidence:
    - EV-D-055
  - operation: POST progressPath
    client: WorkflowServiceClient.progress
    callers:
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1218
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1272
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1297
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1312
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1315
    - service/warehouse/impl/WarehouseLikeCicServiceImpl.java:418
    error_handling: logged only
    evidence:
    - EV-D-054
    - EV-D-025
  - operation: POST progressPath (bulk processing copy)
    client: BulkItemProcessingServiceImpl.callWorkflowProgress
    callers:
    - service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java (processItem)
    error_handling: logged only
    evidence:
    - EV-D-040
  - operation: PUT lifecyclePath
    client: WorkflowServiceClient.updateItemLifecycleStatus (@Async)
    callers:
    - service/workflow/SyncTransientWorkflowService.java:157
    - service/workflow/SyncTransientWorkflowService.java:174
    - service/workflow/SyncTransientWorkflowService.java:194
    - service/workflow/SyncTransientWorkflowService.java:211
    error_handling: logged only
    evidence:
    - EV-D-053
  - operation: PUT addUpdateBulkLocations
    client: WorkflowServiceClient.addBulkLocations
    callers:
    - service/mongo/impl/DsdUploadServiceImpl.java:397
    error_handling: logged only
    evidence:
    - EV-D-052
  - operation: PUT resetHierarchyPath
    client: WorkflowServiceClient.resetWorkflowDistribution
    callers:
    - service/mongo/impl/DistributionServiceImpl.java:3106
    error_handling: logged and rethrown
    evidence:
    - EV-D-056
  - operation: PUT /workflow/distribution
    client: WorkflowServiceClient.updateWorkflow
    callers:
    - service/mongo/impl/CreateItemV3ServiceImpl.java:1333
    - service/mongo/impl/MaintenanceHierarchyServiceImpl.java:433
    error_handling: logged only
    evidence:
    - EV-D-057
  - operation: DELETE /workflow/csd/distribution/{itemId}/{distributionId}/{spreadsheetId}
    client: WorkflowServiceClient.removeCsdDistribution
    callers:
    - validation/FileValidation.java:190
    error_handling: logged only
    evidence:
    - EV-D-058
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none at the client; caller-level retries exist in the bulk paths (EV-D-036, EV-D-043)
  evidence:
  - EV-D-074
- id: SE-D-06
  target: Legacy item service (meitem.legacy.legacyServiceToServiceBaseUrl), DB2-backed per log text
  type: partner_service_mutation
  classification: mutating
  operations:
  - operation: POST /itemlegacy/item/{itemId}/cic (CIC generation and save)
    client: LegacyClientService.generateAndSaveCic
    callers:
    - service/itemcreate/impl/ExpenseItemCreate.java:111
    - service/itemcreate/impl/IngredientsItemCreate.java:144
    - service/itemcreate/impl/ResaleOtherItemCreate.java:137
    error_handling: logged and rethrown
    evidence:
    - EV-D-059
    - EV-D-072
  - operation: PUT /itemlegacy/item/{itemId}/cic
    client: LegacyClientService.updateCIC
    callers:
    - service/itemcreate/impl/ExpenseItemCreate.java:198
    - service/itemcreate/impl/IngredientsItemCreate.java:314
    - service/itemcreate/impl/ResaleOtherItemCreate.java:274
    error_handling: logged and rethrown
    evidence:
    - EV-D-060
  - operation: PATCH /itemlegacy/audit-info/corp-item-codes (SIMS)
    client: LegacyClientService.updateCreateUserIdInSIMSBasedOnCics
    callers:
    - service/eg/impl/EGInfoServiceImpl.java:626
    - service/mongo/CreateItemProxy.java:183
    - service/mongo/impl/SellingAttributesServiceImpl.java:835
    error_handling: returns INTERNAL_SERVER_ERROR value, not thrown
    evidence:
    - EV-D-061
  - operation: PUT /itemlegacy/item/end-date
    client: LegacyClientService.updateEndDateForOtherItemTypes
    callers:
    - service/mongo/impl/CreateItemV3ServiceImpl.java:905
    - service/mongo/impl/CreateItemV3ServiceImpl.java:921
    error_handling: logged and rethrown
    evidence:
    - EV-D-062
  - operation: PUT /itemlegacy/nutrition/nutrition-info
    client: LegacyClientService.updateNutritionData
    callers:
    - service/nutritioninfo/impl/NutritionInfoServiceImpl.java:104
    error_handling: wrapped and rethrown
    evidence:
    - EV-D-063
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none at the client
  evidence:
  - EV-D-059
- id: SE-D-07
  target: DCAT image update via APIM (dcatUpdateImageURL)
  type: partner_api_mutation
  operation: PUT
  classification: mutating
  client_call_site: DCATUtil.passInfoToDCAT
  callers:
  - service/mongo/impl/ItemImageServiceImpl.java:1066
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: synchronous RestTemplate
  response_handling: status reason copied to response; HttpStatusCodeException body parsed; other RestClientException types propagate
  evidence:
  - EV-D-050
  - EV-D-076
- id: SE-D-08
  target: meitem-api distribution spreadsheet info (meitem.api.baseUrl)
  type: partner_service_mutation
  operation: PUT
  classification: mutating
  client_call_site: MeitemApiClientService.updateDistributionSpreadsheetInfo
  callers:
  - service/distribution/impl/DirectStoreDistributionServiceImplV1.java:506
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: subscribe without blocking (fire-and-forget)
  response_handling: doOnSuccess/doOnError logging only
  evidence:
  - EV-D-064
- id: SE-D-09
  target: Batch service uploads and IMT onboard (meitem.batch.baseurl)
  type: partner_service_mutation
  classification: mutating
  operations:
  - operation: POST multipart V3_UPLOAD_URI
    client: ItemBatchServiceV3Impl
    callers:
    - validation/v3Upload/BulkUploadFileValidationV3.java:32
    evidence:
    - EV-D-066
  - operation: POST multipart V4_UPLOAD_URI
    client: ItemBatchServiceV4Impl
    callers:
    - validation/v4Upload/BulkUploadFileValidationV4.java:32
    evidence:
    - EV-D-067
  - operation: POST ONBOARD_URI
    client: ImtServiceImpl.postImtRequestData
    callers:
    - service/imt/impl/ImtServiceImpl.java:190
    evidence:
    - EV-D-065
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: none observed
  execution_mode: synchronous, blocking
  evidence:
  - EV-D-066
- id: SE-D-10
  target: This service's own create item endpoints (meitem.service.baseUrl + /item/v4/createitem or /item/v4/warehouse/createitem)
  type: internal_loopback_mutation
  operation: POST
  classification: mutating
  client_call_site: BulkItemProcessingServiceImpl.callCreateItemEndpoint
  callers:
  - service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java:160 (processItemDirect)
  - service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java:238 (dormant consumer)
  idempotency_key_or_operation_id: not_observed
  retry_wrapping: 'caller loops: processItemDirect up to 3 attempts with exponential backoff; dormant consumer up to maxRetryAttempts'
  execution_mode: '@Async loop, synchronous RestTemplate per item'
  response_handling: status field in body checked; HTTP and client errors converted to BulkItemUploadException
  downstream_effects_per_call: item creation writes, legacy CIC POST, workflow POST/PUT, and the Optiva publish (SE-D-01) when its gate is open
  evidence:
  - EV-D-038
  - EV-D-039
  - EV-D-043
- id: SE-D-11
  target: GitHub Actions API (gitHubWorkflowUrl, gitHubJobsUrl)
  type: read_only_lookup
  operation: GET
  classification: read_only_and_latent
  client_call_site: LiquibaseService.getDeploymentList
  callers:
  - liquibaseUpdate (its @PostConstruct is commented out)
  observation: No workflow dispatch is performed; the lookup is not invoked at startup.
  evidence:
  - EV-D-068
  - EV-D-069
- id: SE-D-12
  target: Read-only lookups
  type: read_only_lookup
  classification: read_only
  operations:
  - operation: GET vendor permission
    client: VendorServiceClient
    evidence:
    - EV-D-070
  - operation: GET 1WorldSync GDSN product fetch
    client: OneWorldSyncServiceImpl
    evidence:
    - EV-D-071
  - operation: POST query-style lookups (vendor search, GLN, enrichment gateway GTIN, workflow item/todo/eligible actions, APIM token)
    client: multiple (topic E owns)
    evidence: []
```

```yaml
external_side_effects_summary_for_architecture_relationship:
  approved_context_declaration:
    present: unknown
    types: []
  repository_observed:
    present: true
    types:
    - email_delivery
    - event_publication
    - partner_service_mutation
    - partner_api_mutation
    - internal_loopback_mutation
    idempotency_key_observed_on_any_mutating_call: false
  note: Repository observation and approved declaration are kept separate; the context value unknown is not overwritten.
```

## Repository-Observed Kafka Interactions

```yaml
repository_observed_interactions_D:
  evidence_scope: repository_observed
  produced_events:
  - id: PE-D-01
    topic_config_key: meitem.kafka.producer.optiva.topic
    env_placeholder: MEITEM_OPTIVA_TOPIC_NAME
    producer: KafkaPublishService.sendMessage
    trigger: v4 create item and v4 create warehouse item (direct HTTP or bulk loopback) when MSP_OPTIVA_INTEGRATION is active, cic present and navigation type INGREDIENT_MATERIAL
    cardinality: one record per ingredient
    key: none
    headers: []
    payload_format: JSON string {itemId, ingredientId}
    serializer: StringSerializer
    delivery_observation: fire_and_forget_logged
    status: active_in_production_code
    downstream_consumers: not_declared_in_context (external evidence)
    evidence:
    - EV-D-019
    - EV-D-021
    - EV-D-022
  latent_produced_events:
  - id: PE-D-02
    topic_config_key: meitem.kafka.producer.bulkitemupload.topic
    producer: BulkItemUploadKafkaProducerImpl.sendBulkItemMessage
    key: itemId
    status: conditional_bean_without_production_caller
    evidence:
    - EV-D-026
    - EV-D-027
  consumed_events: []
  latent_consumed_events:
  - id: LC-D-01
    topic_config_key: meitem.kafka.producer.bulkitemupload.topic
    listener_id: bulk-item-upload-listener
    group_id_default: meitem-bulk-item-upload-consumer-group
    status: conditional_bean_not_created_with_repository_configuration
    evidence:
    - EV-D-033
    - EV-D-034
  declared_unused_topic_keys:
  - meitem.kafka.producer.topic (MEITEM_TOPIC_NAME)
```

## Kafka Test Inventory

os.walk scan of `source/src/test/java`: Kafka-importing test files are TestKafkaConfig, KafkaPublishServiceTest, BulkItemUploadKafkaProducerImplTest, BulkItemUploadConsumerImplTest and BulkItemUploadProducerConsumerIntegrationTest; OptivaIntegrationServiceImplTest mocks KafkaPublishService. No test uses @EmbeddedKafka, an embedded broker or a container. Topic E owns the full test inventory.

```yaml
kafka_tests_D:
  broker_backed_tests: 0
  embedded_kafka_or_container_usage: 0
  unit_tests_with_mocked_template:
  - KafkaPublishServiceTest
  - BulkItemUploadKafkaProducerImplTest
  - BulkItemUploadProducerConsumerIntegrationTest
  consumer_unit_tests:
  - BulkItemUploadConsumerImplTest (dormant consumer class)
  publish_caller_tests:
  - OptivaIntegrationServiceImplTest (mocked KafkaPublishService)
  unreferenced_test_config: TestKafkaConfig
  coverage_exclusion: KafkaPublishService excluded from JaCoCo class directories and Sonar coverage
  test_profile_bootstrap: spring.kafka.bootstrap-servers localhost:9092 in application-test.yml; KafkaPublishConfig and KafkaConsumerConfig are excluded from the test profile
  evidence:
  - EV-D-077
  - EV-D-078
  - EV-D-079
  - EV-D-080
  - EV-D-012
```

## Disabled-Domain Presence

Presence-only scan (key names, no values) of `source/Actionsfile`, `source/apim`, `source/Scripts`, `source/.github`, `source/Dockerfile` and `source/Jenkinsfile` for BOOTSTRAP_SERVER, MEITEM_TOPIC_NAME, MEITEM_OPTIVA_TOPIC_NAME, MEITEM_BULK_ITEM_UPLOAD_TOPIC, SECURITY_MECHANISM, SECURITY_PROTOCOL, SECURITY_LOGIN_MODULE, PUBLISHER_USER_NAME, meitem.kafka.consumer.auto.start and KAFKA: no file contains any of these names. Deployed Kafka environment values are therefore not visible anywhere in the repository (EG-D-001, EG-D-002). `source/libs/opentelemetry-javaagent.jar` contains Kafka instrumentation entries (agent attachment is a container-build fact, disabled domain).

## Evidence

All ranges were resolved from anchors and verified by script against raw file lines (symbol present in range, range at most 60 lines); YAML evidence was cross-checked with yaml.compose key marks. `original_line_range.status` is exact for every item.

```yaml
evidence_D:
- id: EV-D-001
  file: source/build.gradle
  symbol: spring-kafka:3.2.4
  start_line: 48
  end_line: 48
  observation: spring-kafka is declared as an implementation dependency with an explicit version 3.2.4.
  confidence: high
  original_line_range:
    start_line: 48
    end_line: 48
    status: exact
- id: EV-D-002
  file: source/build.gradle
  symbol: kafka-clients:3.9.1
  start_line: 93
  end_line: 93
  observation: kafka-clients is declared with an explicit version 3.9.1, separate from the Spring Boot managed version.
  confidence: high
  original_line_range:
    start_line: 93
    end_line: 93
    status: exact
- id: EV-D-003
  file: source/build.gradle
  symbol: spring-kafka-test:3.2.4
  start_line: 102
  end_line: 102
  observation: spring-kafka-test 3.2.4 is a test-only dependency.
  confidence: high
  original_line_range:
    start_line: 102
    end_line: 102
    status: exact
- id: EV-D-004
  file: source/build.gradle
  symbol: 3.3.4
  start_line: 5
  end_line: 6
  observation: Spring Boot Gradle plugin 3.3.4 with io.spring.dependency-management 1.0.15.RELEASE manages dependency versions.
  confidence: high
  original_line_range:
    start_line: 5
    end_line: 6
    status: exact
- id: EV-D-005
  file: source/build.gradle
  symbol: spring-boot-starter-mail
  start_line: 49
  end_line: 49
  observation: spring-boot-starter-mail is declared; repository code that would send through JavaMailSender is commented out (see EV-D-047).
  confidence: high
  original_line_range:
    start_line: 49
    end_line: 49
    status: exact
- id: EV-D-006
  file: source/src/main/resources/application.yml
  symbol: bootstrap-servers
  start_line: 89
  end_line: 90
  observation: spring.kafka.bootstrap-servers resolves from the BOOTSTRAP_SERVER environment variable (no default); the custom factories do not read spring.kafka.* except as the consumer fallback in EV-D-030.
  confidence: high
  original_line_range:
    start_line: 89
    end_line: 90
    status: exact
- id: EV-D-007
  file: source/src/main/resources/application.yml
  symbol: optiva
  start_line: 167
  end_line: 173
  observation: meitem.kafka.producer declares topic (MEITEM_TOPIC_NAME), username (PUBLISHER_USER_NAME), password (PUBLISHER_PASSWORD) and optiva.topic (MEITEM_OPTIVA_TOPIC_NAME), all environment placeholders without defaults. No Java code reads meitem.kafka.producer.topic.
  confidence: high
  original_line_range:
    start_line: 167
    end_line: 173
    status: exact
- id: EV-D-008
  file: source/src/main/resources/application.yml
  symbol: bulkitemupload
  start_line: 174
  end_line: 195
  observation: The bulkitemupload topic, the whole meitem.kafka.consumer block (auto.start false, group id, batch, concurrency, max poll records, session and poll timeouts) and meitem.kafka.backoff are commented out. Commented configuration is not effective configuration (latent observation).
  confidence: high
  original_line_range:
    start_line: 174
    end_line: 195
    status: exact
- id: EV-D-009
  file: source/src/main/resources/application.yml
  symbol: mechanism
  start_line: 196
  end_line: 200
  observation: meitem.kafka.security.mechanism, protocol and login.module resolve from SECURITY_MECHANISM, SECURITY_PROTOCOL and SECURITY_LOGIN_MODULE environment variables without defaults.
  confidence: high
  original_line_range:
    start_line: 196
    end_line: 200
    status: exact
- id: EV-D-010
  file: source/src/main/resources/application.yml
  symbol: truststore
  start_line: 201
  end_line: 205
  observation: The meitem.kafka.ssl.truststore block is commented out (latent observation).
  confidence: high
  original_line_range:
    start_line: 201
    end_line: 205
    status: exact
- id: EV-D-011
  file: source/src/main/resources/application.yml
  symbol: server
  start_line: 206
  end_line: 207
  observation: meitem.kafka.bootstrap.server resolves from the same BOOTSTRAP_SERVER environment variable as spring.kafka.bootstrap-servers; one bootstrap value per deployment, no region-specific key.
  confidence: high
  original_line_range:
    start_line: 206
    end_line: 207
    status: exact
- id: EV-D-012
  file: source/src/test/resources/application-test.yml
  symbol: bootstrap-servers
  start_line: 14
  end_line: 14
  observation: The test profile sets spring.kafka.bootstrap-servers to localhost:9092 (test-only configuration).
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 14
    status: exact
- id: EV-D-013
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: KafkaPublishConfig
  start_line: 24
  end_line: 28
  observation: KafkaPublishConfig is active in every profile except test and carries @EnableKafka; it is not gated by any property.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 28
    status: exact
- id: EV-D-014
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: bootstrapServer
  start_line: 30
  end_line: 46
  observation: Producer bootstrap servers, SASL username/password, mechanism, protocol and JAAS login module are injected from meitem.kafka.* properties.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 46
    status: exact
- id: EV-D-015
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: producerFactory
  start_line: 59
  end_line: 77
  observation: The only production ProducerFactory sets bootstrap servers, String key/value serializers, security.protocol, sasl.mechanism, sasl.jaas.config (login module + username + password) and ssl.endpoint.identification.algorithm set to empty. acks, enable.idempotence, retries, delivery.timeout.ms, request.timeout.ms, max.block.ms, linger.ms, batch.size, compression.type, max.in.flight.requests.per.connection and transactional.id are not set, so kafka-clients defaults apply (see producer_client_defaults).
  confidence: high
  original_line_range:
    start_line: 59
    end_line: 77
    status: exact
- id: EV-D-016
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: kafkaTemplate
  start_line: 81
  end_line: 83
  observation: A single KafkaTemplate<String, String> bean is built on the producer factory with no default topic, no producer listener, no observation setting and no transaction id prefix.
  confidence: high
  original_line_range:
    start_line: 81
    end_line: 83
    status: exact
- id: EV-D-017
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaPublishConfig.java
  symbol: SSL_TRUSTSTORE_LOCATION_CONFIG
  start_line: 72
  end_line: 75
  observation: Producer truststore settings are commented out (latent observation).
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 75
    status: exact
- id: EV-D-018
  file: source/src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java
  symbol: KafkaPublishService
  start_line: 12
  end_line: 20
  observation: KafkaPublishService (bean name item) publishes to meitem.kafka.producer.optiva.topic; it has no profile or property condition.
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 20
    status: exact
- id: EV-D-019
  file: source/src/main/java/com/albertsons/meitem/service/kafka/KafkaPublishService.java
  symbol: sendMessage
  start_line: 22
  end_line: 32
  observation: sendMessage calls kafkaTemplate.send(topic, message) with no key (null key) and no headers, returns void, and attaches whenComplete that logs failure at INFO level and success with offset; the payload is logged in both branches. The caller does not receive the send result (fire-and-forget).
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 32
    status: exact
- id: EV-D-020
  file: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java
  symbol: publishKafkaMessageForOptivaIntegration
  start_line: 30
  end_line: 37
  observation: publishKafkaMessageForOptivaIntegration is @Async and publishes only when the create response has a non-null cic and the item navigation type is INGREDIENT_MATERIAL.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 37
    status: exact
- id: EV-D-021
  file: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/OptivaIntegrationServiceImpl.java
  symbol: processAndSendMessage
  start_line: 57
  end_line: 69
  observation: One JSON message {itemId, ingredientId} is built per ingredient and sent through sendMessage; any synchronous exception is caught and logged. No event identifier, operation identifier, origin region or correlation header is added.
  confidence: high
  original_line_range:
    start_line: 57
    end_line: 69
    status: exact
- id: EV-D-022
  file: source/src/main/java/com/albertsons/meitem/service/mongo/CreateItemProxy.java
  symbol: saveItemNew
  start_line: 169
  end_line: 183
  observation: saveItemNew performs item creation first (saveItemWithHierarchyGroups or saveWarehouseItemWithHierarchyGroups) and then, when the MSP_OPTIVA_INTEGRATION toggle is active, calls the @Async Optiva publish; it then calls the audit-info update and the legacy SIMS PATCH when ENABLE_AUDIT_INFO_AND_SIMS_UPDATE is active. saveItemNew carries no @Transactional annotation.
  confidence: high
  original_line_range:
    start_line: 169
    end_line: 183
    status: exact
- id: EV-D-023
  file: source/src/main/java/com/albertsons/meitem/controller/item/create/CreateItemController.java
  symbol: createItem
  start_line: 67
  end_line: 71
  observation: The create item endpoint calls saveItemNew with isDSD true and returns HTTP 201.
  confidence: high
  original_line_range:
    start_line: 67
    end_line: 71
    status: exact
- id: EV-D-024
  file: source/src/main/java/com/albertsons/meitem/controller/item/create/CreateItemController.java
  symbol: createWarehouseItem
  start_line: 75
  end_line: 79
  observation: The warehouse create item endpoint calls saveItemNew with isDSD false; both endpoints reach the Optiva publish path.
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 79
    status: exact
- id: EV-D-025
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemV3ServiceImpl.java
  symbol: createItem
  start_line: 1198
  end_line: 1241
  observation: createItem (parallel CIC path) calls the workflow progress POST before saving distributions, then saves distributions (Mongo writes and legacy CIC creation, owned by topic C), then calls updateWorkflow (PUT). The Optiva publish in EV-D-022 runs after this method returns.
  confidence: high
  original_line_range:
    start_line: 1198
    end_line: 1241
    status: exact
- id: EV-D-026
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadKafkaProducerImpl.java
  symbol: BulkItemUploadKafkaProducerImpl
  start_line: 20
  end_line: 27
  observation: BulkItemUploadKafkaProducerImpl is created only when meitem.kafka.consumer.auto.start is true (matchIfMissing false); it reads meitem.kafka.producer.bulkitemupload.topic, which is commented out in application.yml.
  confidence: high
  original_line_range:
    start_line: 20
    end_line: 27
    status: exact
- id: EV-D-027
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadKafkaProducerImpl.java
  symbol: sendBulkItemMessage
  start_line: 39
  end_line: 64
  observation: sendBulkItemMessage keys records by itemId, logs failure at ERROR in whenComplete and returns the future. An os.walk caller scan finds no production caller of sendBulkItemMessage (only the interface declaration and tests).
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 64
    status: exact
- id: EV-D-028
  file: source/src/main/java/com/albertsons/meitem/request/createitem/KafkaBulkItemMessage.java
  symbol: KafkaBulkItemMessage
  start_line: 11
  end_line: 29
  observation: The bulk message payload carries itemId, authorizationMspToken, authToken and bulkUploadId; the class comment names topic MEITEM-Bulk-Item-Upload-{ENV}.
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 29
    status: exact
- id: EV-D-029
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: KafkaConsumerConfig
  start_line: 36
  end_line: 41
  observation: KafkaConsumerConfig is active only outside the test profile and only when meitem.kafka.consumer.auto.start is true (matchIfMissing false).
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 41
    status: exact
- id: EV-D-030
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: consumerFactory
  start_line: 98
  end_line: 137
  observation: 'Consumer factory: bootstrap from meitem.kafka.bootstrap.server with spring.kafka.bootstrap-servers fallback, String deserializers, group id from property, max.poll.records from property, enable.auto.commit false, session timeout from property, heartbeat 10000 ms, auto.offset.reset earliest, SASL settings as the producer.'
  confidence: high
  original_line_range:
    start_line: 98
    end_line: 137
    status: exact
- id: EV-D-031
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: kafkaListenerContainerFactory
  start_line: 141
  end_line: 162
  observation: Batch listener container factory with concurrency from property, AckMode.MANUAL, poll timeout from property and the DefaultErrorHandler bean.
  confidence: high
  original_line_range:
    start_line: 141
    end_line: 162
    status: exact
- id: EV-D-032
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: errorHandler
  start_line: 166
  end_line: 199
  observation: DefaultErrorHandler with FixedBackOff(interval, maxAttempts) and a recoverer that only logs (no dead-letter publishing); SocketTimeoutException is retryable and several exception types are not retryable.
  confidence: high
  original_line_range:
    start_line: 166
    end_line: 199
    status: exact
- id: EV-D-033
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: BulkItemUploadConsumerImpl
  start_line: 24
  end_line: 28
  observation: The only @KafkaListener class is created only when meitem.kafka.consumer.auto.start is true; the property is not set in effective application.yml (EV-D-008), so no listener bean is created with repository configuration.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 28
    status: exact
- id: EV-D-034
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: KafkaListener
  start_line: 50
  end_line: 59
  observation: Listener id bulk-item-upload-listener subscribes to the single topic ${meitem.kafka.producer.bulkitemupload.topic}, group id default meitem-bulk-item-upload-consumer-group, autoStartup bound to the same auto.start property, batch signature with manual Acknowledgment.
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 59
    status: exact
- id: EV-D-035
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: logBatchAcknowledgment
  start_line: 75
  end_line: 107
  observation: The batch is acknowledged when all records fail to parse, and the finally block acknowledges every batch regardless of per-item results or batch-level exceptions; batch-level exceptions are caught and logged.
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 107
    status: exact
- id: EV-D-036
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: processMessage
  start_line: 230
  end_line: 280
  observation: Each message is processed with an in-listener retry loop (maxRetryAttempts default 3, Thread.sleep retryDelayMs default 1000) before a failure result is returned; no event id or receipt check precedes processItem.
  confidence: high
  original_line_range:
    start_line: 230
    end_line: 280
    status: exact
- id: EV-D-037
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: processItem
  start_line: 106
  end_line: 156
  observation: processItem reads transient distributions from Mongo, builds the full distribution data, then calls the workflow progress POST (approve_distribution) before the create call; an empty lookup result is recorded as an item error.
  confidence: high
  original_line_range:
    start_line: 106
    end_line: 156
    status: exact
- id: EV-D-038
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callCreateItemEndpoint
  start_line: 172
  end_line: 178
  observation: processItem POSTs to this service's own /item/v4/createitem or /item/v4/warehouse/createitem over HTTP (meitem.service.baseUrl) and marks the transient item with an error when the result is not successful.
  confidence: high
  original_line_range:
    start_line: 172
    end_line: 178
    status: exact
- id: EV-D-039
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callCreateItemEndpoint
  start_line: 265
  end_line: 300
  observation: callCreateItemEndpoint uses restTemplate.exchange POST without an idempotency key header; HTTP and client errors are converted into BulkItemUploadException; success updates bulk upload counts.
  confidence: high
  original_line_range:
    start_line: 265
    end_line: 300
    status: exact
- id: EV-D-040
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callWorkflowProgress
  start_line: 379
  end_line: 410
  observation: callWorkflowProgress POSTs WorkflowProgressRequest to workflowConfig.progressPath through workflowRestTemplate; RestClientException is logged and processing continues.
  confidence: high
  original_line_range:
    start_line: 379
    end_line: 410
    status: exact
- id: EV-D-041
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: updateTransientItemOnError
  start_line: 204
  end_line: 215
  observation: On failure the transientitem document is updated with isSubmitted true and cicCreationError fields (Mongo write).
  confidence: high
  original_line_range:
    start_line: 204
    end_line: 215
    status: exact
- id: EV-D-042
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: processItemsAsync
  start_line: 21
  end_line: 47
  observation: The production bulk upload path processes items directly through BulkItemProcessingService in an @Async method; the class comment states that it bypasses Kafka.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 47
    status: exact
- id: EV-D-043
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: processItemDirect
  start_line: 147
  end_line: 186
  observation: processItemDirect builds a KafkaBulkItemMessage object in memory (not sent to Kafka) and retries processItem up to 3 times with exponential backoff for retryable failures.
  confidence: high
  original_line_range:
    start_line: 147
    end_line: 186
    status: exact
- id: EV-D-044
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadServiceImpl.java
  symbol: submitBulkItemUpload
  start_line: 30
  end_line: 37
  observation: submitBulkItemUpload copies the auth headers from the HTTP request and hands off to the async processor.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 37
    status: exact
- id: EV-D-045
  file: source/src/main/java/com/albertsons/meitem/controller/item/bulkupload/BulkItemUploadController.java
  symbol: bulkItemUpload
  start_line: 32
  end_line: 43
  observation: The bulk upload endpoint returns HTTP 202 after submitting asynchronous processing.
  confidence: high
  original_line_range:
    start_line: 32
    end_line: 43
    status: exact
- id: EV-D-046
  file: source/src/main/java/com/albertsons/meitem/listeners/AttributeListener.java
  symbol: AttributeListener
  start_line: 11
  end_line: 15
  observation: The only class in the listeners package is a Spring Data Mongo AbstractMongoEventListener (BeforeConvertEvent) that only delegates to super; it is not a Kafka listener.
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 15
    status: exact
- id: EV-D-047
  file: source/src/main/java/com/albertsons/meitem/service/email/EmailNotificationService.java
  symbol: javaMailSender
  start_line: 97
  end_line: 105
  observation: Workflow email rendering runs, but the MimeMessage construction and javaMailSender.send are commented out; notification history is still saved as success (latent observation, no SMTP send in effective code).
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 105
    status: exact
- id: EV-D-048
  file: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
  symbol: invokePartnerPodEmailService
  start_line: 211
  end_line: 225
  observation: Item-action email is sent by POST to the Partner Pod email service (baseUrl + /email) with subject and recipients as query parameters and an APIM subscription key header; a WebClient is created per call, the call blocks, and no idempotency key is sent.
  confidence: high
  original_line_range:
    start_line: 211
    end_line: 225
    status: exact
- id: EV-D-049
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: sendEmailForSingleItem
  start_line: 259
  end_line: 279
  observation: sendEmailForSingleItem is @Async and POSTs the communication event to the batch service /batch/triggersingleemail, blocking for the status; only RestClientException is caught (WebClient errors are WebClientException types).
  confidence: high
  original_line_range:
    start_line: 259
    end_line: 279
    status: exact
- id: EV-D-050
  file: source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java
  symbol: passInfoToDCAT
  start_line: 43
  end_line: 72
  observation: passInfoToDCAT sends PUT to dcatUpdateImageURL through APIM headers (Ocp-Apim-Subscription-Key, Client-ID); HttpStatusCodeException is parsed into the response; no idempotency key.
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 72
    status: exact
- id: EV-D-051
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: draft
  start_line: 103
  end_line: 124
  observation: Workflow draft POST; non-201 and RestClientException are logged only.
  confidence: high
  original_line_range:
    start_line: 103
    end_line: 124
    status: exact
- id: EV-D-052
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: addBulkLocations
  start_line: 128
  end_line: 139
  observation: Workflow bulk locations PUT; errors are logged only.
  confidence: high
  original_line_range:
    start_line: 128
    end_line: 139
    status: exact
- id: EV-D-053
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: updateItemLifecycleStatus
  start_line: 144
  end_line: 160
  observation: Workflow lifecycle status PUT runs @Async; errors are logged only.
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 160
    status: exact
- id: EV-D-054
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: progress
  start_line: 166
  end_line: 190
  observation: Workflow progress POST forwards the caller's MSP authorization header; errors are logged only and the rethrow is commented out.
  confidence: high
  original_line_range:
    start_line: 166
    end_line: 190
    status: exact
- id: EV-D-055
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: start
  start_line: 220
  end_line: 243
  observation: Workflow start POST with apiAction MDS_DRAFT; any Exception is logged only.
  confidence: high
  original_line_range:
    start_line: 220
    end_line: 243
    status: exact
- id: EV-D-056
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: resetWorkflowDistribution
  start_line: 442
  end_line: 456
  observation: Workflow distribution hierarchy reset PUT through a per-call WebClient; failures are logged and rethrown.
  confidence: high
  original_line_range:
    start_line: 442
    end_line: 456
    status: exact
- id: EV-D-057
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: updateWorkflow
  start_line: 494
  end_line: 518
  observation: Workflow distribution PUT to /workflow/distribution; errors are logged only.
  confidence: high
  original_line_range:
    start_line: 494
    end_line: 518
    status: exact
- id: EV-D-058
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: removeCsdDistribution
  start_line: 522
  end_line: 546
  observation: Workflow CSD distribution DELETE; errors are logged only.
  confidence: high
  original_line_range:
    start_line: 522
    end_line: 546
    status: exact
- id: EV-D-059
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: generateAndSaveCic
  start_line: 36
  end_line: 59
  observation: generateAndSaveCic POSTs /itemlegacy/item/{itemId}/cic to the legacy service (log text states the data is inserted into DB2); per-call WebClient, blocking, failures rethrown, no idempotency key.
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 59
    status: exact
- id: EV-D-060
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateCIC
  start_line: 65
  end_line: 87
  observation: updateCIC PUTs /itemlegacy/item/{itemId}/cic; failures rethrown.
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 87
    status: exact
- id: EV-D-061
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateCreateUserIdInSIMSBasedOnCics
  start_line: 92
  end_line: 126
  observation: SIMS audit-info PATCH /itemlegacy/audit-info/corp-item-codes; failures are converted to a returned 500 status value (not thrown).
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 126
    status: exact
- id: EV-D-062
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateEndDateForOtherItemTypes
  start_line: 131
  end_line: 152
  observation: Legacy end-date PUT /itemlegacy/item/end-date; failures rethrown.
  confidence: high
  original_line_range:
    start_line: 131
    end_line: 152
    status: exact
- id: EV-D-063
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateNutritionData
  start_line: 158
  end_line: 179
  observation: Legacy nutrition PUT /itemlegacy/nutrition/nutrition-info; failures wrapped and rethrown.
  confidence: high
  original_line_range:
    start_line: 158
    end_line: 179
    status: exact
- id: EV-D-064
  file: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java
  symbol: updateDistributionSpreadsheetInfo
  start_line: 40
  end_line: 80
  observation: meitem-api spreadsheet info PUT is subscribed without blocking (fire-and-forget); outcome only logged in doOnSuccess/doOnError.
  confidence: high
  original_line_range:
    start_line: 40
    end_line: 80
    status: exact
- id: EV-D-065
  file: source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java
  symbol: postImtRequestData
  start_line: 403
  end_line: 414
  observation: IMT onboard data is POSTed to the batch service (ONBOARD_URI) and the call blocks for the response.
  confidence: high
  original_line_range:
    start_line: 403
    end_line: 414
    status: exact
- id: EV-D-066
  file: source/src/main/java/com/albertsons/meitem/service/batch/v3Upload/impl/ItemBatchServiceV3Impl.java
  symbol: V3_UPLOAD_URI
  start_line: 61
  end_line: 71
  observation: Bulk file upload v3 is forwarded as multipart POST to the batch service; blocking, no idempotency key.
  confidence: high
  original_line_range:
    start_line: 61
    end_line: 71
    status: exact
- id: EV-D-067
  file: source/src/main/java/com/albertsons/meitem/service/batch/v4Upload/impl/ItemBatchServiceV4Impl.java
  symbol: V4_UPLOAD_URI
  start_line: 54
  end_line: 60
  observation: Bulk file upload v4 is forwarded as multipart POST to the batch service; blocking, no idempotency key.
  confidence: high
  original_line_range:
    start_line: 54
    end_line: 60
    status: exact
- id: EV-D-068
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: liquibaseUpdate
  start_line: 46
  end_line: 48
  observation: The @PostConstruct on liquibaseUpdate is commented out, so the GitHub workflow-run lookup is not invoked at startup (latent observation).
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 48
    status: exact
- id: EV-D-069
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: setRequestMethod
  start_line: 97
  end_line: 100
  observation: The GitHub integration uses GET requests with a bearer token (read-only lookup), not a workflow dispatch.
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 100
    status: exact
- id: EV-D-070
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: vendorPermissionUri
  start_line: 107
  end_line: 117
  observation: Vendor permission lookup is a GET (read-only).
  confidence: high
  original_line_range:
    start_line: 107
    end_line: 117
    status: exact
- id: EV-D-071
  file: source/src/main/java/com/albertsons/meitem/service/gdsn/impl/OneWorldSyncServiceImpl.java
  symbol: getUnEncodedWebClient
  start_line: 63
  end_line: 65
  observation: 1WorldSync GDSN product fetch is a GET (read-only).
  confidence: high
  original_line_range:
    start_line: 63
    end_line: 65
    status: exact
- id: EV-D-072
  file: source/src/main/java/com/albertsons/meitem/service/itemcreate/impl/IngredientsItemCreate.java
  symbol: generateAndSaveCic
  start_line: 144
  end_line: 144
  observation: 'Representative legacy CIC creation call site inside the ingredient item create flow (3 production call sites by os.walk scan: ExpenseItemCreate, IngredientsItemCreate, ResaleOtherItemCreate).'
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 144
    status: exact
- id: EV-D-073
  file: source/src/main/resources/application.yml
  symbol: singlemailurl
  start_line: 141
  end_line: 144
  observation: meitem.batch.baseurl (MEITEM_BATCH_BASEURL) and singlemailurl /batch/triggersingleemail configure the batch email trigger.
  confidence: high
  original_line_range:
    start_line: 141
    end_line: 144
    status: exact
- id: EV-D-074
  file: source/src/main/resources/application.yml
  symbol: progressPath
  start_line: 215
  end_line: 228
  observation: Workflow service base URL (WORKFLOW_SERVICE_URL) and mutation paths (draft, start, lifecycle, progress, hierarchy reset, bulk locations) are configured.
  confidence: high
  original_line_range:
    start_line: 215
    end_line: 228
    status: exact
- id: EV-D-075
  file: source/src/main/resources/application.yml
  symbol: emailServicePath
  start_line: 229
  end_line: 232
  observation: Partner Pod base URL (PARTNER_POD_URL), emailServicePath /email and subscription key placeholder.
  confidence: high
  original_line_range:
    start_line: 229
    end_line: 232
    status: exact
- id: EV-D-076
  file: source/src/main/resources/application.yml
  symbol: dcatUpdateImageURL
  start_line: 311
  end_line: 311
  observation: DCAT image update URL resolves from DCAT_UPDATE_IMAGE_URL.
  confidence: high
  original_line_range:
    start_line: 311
    end_line: 311
    status: exact
- id: EV-D-077
  file: source/src/test/java/com/albertsons/meitem/configuration/TestKafkaConfig.java
  symbol: TestKafkaConfig
  start_line: 12
  end_line: 27
  observation: TestKafkaConfig builds an embedded-broker producer, but an os.walk scan finds no test that imports it or declares @EmbeddedKafka.
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 27
    status: exact
- id: EV-D-078
  file: source/src/test/java/com/albertsons/meitem/service/kafka/KafkaPublishServiceTest.java
  symbol: testSendMessage_KafkaTemplateReturnsFailure
  start_line: 53
  end_line: 61
  observation: KafkaPublishService tests mock KafkaTemplate; the failure-path test has no assertion.
  confidence: high
  original_line_range:
    start_line: 53
    end_line: 61
    status: exact
- id: EV-D-079
  file: source/src/test/java/com/albertsons/meitem/service/bulkitemupload/BulkItemUploadProducerConsumerIntegrationTest.java
  symbol: BulkItemUploadProducerConsumerIntegrationTest
  start_line: 35
  end_line: 43
  observation: The bulk producer-consumer integration test uses a Mockito-mocked KafkaTemplate and captured messages; no broker is involved.
  confidence: high
  original_line_range:
    start_line: 35
    end_line: 43
    status: exact
- id: EV-D-080
  file: source/build.gradle
  symbol: KafkaPublishService.class
  start_line: 140
  end_line: 140
  observation: KafkaPublishService is excluded from JaCoCo coverage class directories (a matching Sonar exclusion for KafkaPublishService.java also exists in build.gradle).
  confidence: high
  original_line_range:
    start_line: 140
    end_line: 140
    status: exact
```

## Evidence Gaps

```yaml
evidence_gaps_D:
- id: EG-D-001
  subject: Deployed values of BOOTSTRAP_SERVER, MEITEM_OPTIVA_TOPIC_NAME and MEITEM_TOPIC_NAME per region
  owner: external (Helm configmap, not in repository)
  needed_for: local-cluster affinity and origin-topic ownership under the target contract
  related_evidence:
  - EV-D-006
  - EV-D-007
  - EV-D-011
- id: EG-D-002
  subject: Deployed value of meitem.kafka.consumer.auto.start (and the consumer properties it requires)
  owner: external
  needed_for: confirming that the bulk consumer stays inactive in every region
  related_evidence:
  - EV-D-008
  - EV-D-029
  - EV-D-033
- id: EG-D-003
  subject: Kafka clusters, cluster links, mirror topics, permissions and offset translation
  owner: Kafka platform team (Kafka-design.md External Validation)
  needed_for: KAFKA-AA and KAFKA-ATLAS external items
  related_evidence: []
- id: EG-D-004
  subject: Broker version and IDEMPOTENT_WRITE permission for the producer principal
  owner: Kafka platform team
  needed_for: confirming the effect of the default enable.idempotence true
  related_evidence:
  - EV-D-015
- id: EG-D-005
  subject: Runtime state of Togglz feature MSP_OPTIVA_INTEGRATION (state store via togglz-mongodb)
  owner: external runtime data
  needed_for: whether the Optiva publish path is active
  related_evidence:
  - EV-D-022
- id: EG-D-006
  subject: Consumers of the Optiva topic and their identity or duplicate expectations
  owner: other repositories
  needed_for: downstream impact of null-key, header-free messages
  related_evidence:
  - EV-D-019
- id: EG-D-007
  subject: Idempotency semantics of workflow, legacy CIC and SIMS, Partner Pod email, batch, DCAT and meitem-api mutation endpoints
  owner: owning service teams
  needed_for: external_side_effects classification beyond unknown
  related_evidence:
  - EV-D-048
  - EV-D-049
  - EV-D-050
  - EV-D-059
  - EV-D-064
- id: EG-D-008
  subject: Deployed SECURITY_PROTOCOL and SECURITY_MECHANISM values (effect of the empty ssl.endpoint.identification.algorithm depends on protocol)
  owner: external
  needed_for: connection security posture of the producer
  related_evidence:
  - EV-D-009
  - EV-D-015
```

## Uncertainties

```yaml
uncertainties_D:
- id: UNC-D-001
  subject: Effective kafka-clients version
  detail: Explicit 3.9.1 is expected to win over the Boot-managed version with the dependency-management plugin defaults, but Gradle resolution was not executed; client defaults are recorded from 3.9.1.
  confidence: medium
- id: UNC-D-002
  subject: Spring Boot Kafka auto-configuration interplay
  detail: Back-off of Boot's producer factory and template, creation of a Boot KafkaAdmin bound to spring.kafka.bootstrap-servers, and absence of Boot client metrics on the custom factory are inferred from framework conditions, not executed.
  confidence: medium
- id: UNC-D-003
  subject: Async executor for the Optiva publish
  detail: Which executor runs @Async OptivaIntegrationServiceImpl and whether queued or in-flight publish tasks complete before the producer factory closes at shutdown (topic F/B own executor facts).
  confidence: low
- id: UNC-D-004
  subject: Retry scopes around mutating calls
  detail: Several Mongo save methods carry @Retryable (saveDraft.retry.*); whether any retried method body includes an external mutating call was not traced by topic D.
  confidence: low
- id: UNC-D-005
  subject: Dormant consumer activation
  detail: If auto.start were set true externally, startup would also need the consumer, backoff and bulk topic properties that are commented out in application.yml; their absence would fail property resolution unless supplied externally.
  confidence: medium
- id: UNC-D-006
  subject: Error propagation in sendEmailForSingleItem
  detail: WebClient errors are not RestClientException subtypes, so they escape the catch inside the @Async task; the async uncaught-exception handling is owned by topic F.
  confidence: medium
- id: UNC-D-007
  subject: kafka-streams class in a test import
  detail: source/src/test/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImplTest.java line 69 statically imports org.apache.kafka.streams.kstream.EmitStrategy.log while no kafka-streams dependency is declared; the transitive source was not resolved. Test-only, no production Kafka Streams use.
  confidence: medium
```

## Composer Notes

1. Kafka production use is confirmed by the producer path only; record `consumed_events: []` and keep LC-D-01 as a latent record (dormant code is not production behavior).
2. `kafka_scenario_inputs` above is ready to place under `## State and Consistency`; fields marked `from_topic_C` need the data topic's evidence IDs. No Cosmos DB use, so no `cosmos_mongodb_variant_resolution` is needed from topic D.
3. Approved context selects Rule 006; the offline Atlas-Kafka validator returned consistent with no unresolved inputs. Topic D observes no dependency-level conflict (Mongo authoritative, Kafka producer, no Azure SQL). Repository behavior against the contract rows is listed in `atlas_kafka_joint_facts_D` without adequacy judgments.
4. Processing-design scope note: it governs event-triggered processing; the repository has no active event-triggered flow. Outbound events and mutating calls are additional effects under that design, and no separate additional-effects design is referenced by the context.
5. `architecture_relationship_context.external_side_effects` keeps the context value (`present: unknown`); the repository observation summary is separate.
6. `meitem.kafka.producer.topic` (MEITEM_TOPIC_NAME) is declared but unread; do not treat it as a produced topic.
7. `dependency_standards_to_load` for confluent-kafka: operating_scenario independent_regional_active_active, scenario_source approved_application_architecture_context, scenario_rule_id KAFKA-SCENARIO-006, scenario_validation_status consistent (subject to the composer's final policy resolution), architecture_confirmation_required false.
8. Disabled-domain files contain no Kafka environment names; nothing to scrub from topic D content.
