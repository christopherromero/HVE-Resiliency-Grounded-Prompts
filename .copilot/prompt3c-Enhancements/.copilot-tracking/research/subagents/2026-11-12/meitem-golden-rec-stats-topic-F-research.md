<!-- markdownlint-disable-file -->
# Topic F Research: Async Work, Scheduling, Executors, Lifecycle, Local State, Multi-Instance Matrix, Regional Awareness (meitem-golden-rec-stats)

Step 1 inventory topic F for `meitem-golden-rec-stats` (MSP Golden Record Dashboard; assessed root `source/`, Spring Boot plugin 3.4.13, Java 17). Discovery only. Every evidence range below was resolved from anchors by script (brace-depth method ends, `yaml.compose` key lines) and re-verified against raw file lines: the symbol literal is present in the range, the range is at most 60 lines, and start and end lines are non-blank. Counts come from `os.walk` over `source/src/main/java` with line and block comments stripped, excluding `.git`, `build`, `.gradle`, `target`, `out`, `bin`. Credentials and email addresses are not quoted; configuration values are named by key and environment variable only. Topic D owns Kafka client facts, topic C owns data-store facts, topic E owns HTTP client and endpoint facts, and topic G owns health, probe and shutdown-default interpretation; this topic records thread, lifecycle and state facts for those components.

## Scope and Basis

```yaml
topic_f_scope:
  topic: F
  subjects:
  - async_and_executors
  - scheduling_and_background_workloads
  - lifecycle_startup_shutdown
  - local_in_memory_state
  - multi_instance_execution_matrix
  - regional_and_standby_awareness
  assessed_root: source
  scan_basis:
    production_java_root: source/src/main/java
    production_java_files_walked: 60
    resource_root: source/src/main/resources
    resource_files:
    - source/src/main/resources/META-INF/additional-spring-configuration-metadata.json
    - source/src/main/resources/application-local.yml.example
    - source/src/main/resources/application.yml
    - source/src/main/resources/static/chatbot.png
    - source/src/main/resources/templates/golden-record-view.ftl
    - source/src/main/resources/templates/golden-record-view.ftlh
    - source/src/main/resources/templates/login.ftlh
    - source/src/main/resources/templates/login.html
    test_java_files_walked: 0
    excluded_directories:
    - .git
    - .gradle
    - bin
    - build
    - out
    - target
    comment_handling: line and block comments stripped before annotation and call counting
    gitignore_note: workspace search honors source/.gitignore; counts and absence claims use os.walk
  boot_metadata_basis:
    declared_boot_version: 3.4.13
    cached_metadata_versions_read:
    - 3.4.12
    - 3.4.6
    - 3.2.0
    note: Boot 3.4.13 jars are not in the local Maven cache; 3.4.12 and 3.4.6 metadata agree on every key cited here and bracket the declared version.
    evidence_refs:
    - EV-F-057
  disabled_domains_presence_only:
  - container_build
  - cicd_pipeline
  - deployment_configuration
  - frontend_application
  - infrastructure_as_code
  - deployed_infrastructure
  approved_context_echo:
    source_deployment:
      operating_model: active_standby
      traffic_model: single_active
      regions:
      - region: westus
        role: primary
        processing_state: active
      - region: eastus
        role: disaster_recovery
        processing_state: standby
    target_deployment:
      operating_model: active_active
      traffic_model: multi_active
      regions:
      - region: westus2
        processing_state: active
      - region: westus
        processing_state: active
      same_application_artifact_across_regions: true
    kafka_target: independent_regional_active_active (KAFKA-SCENARIO-006 expected), cluster per region, not stretched
    mongodb_target: Atlas Global Cluster (single primary per shard)
    note: Approved intent is echoed for orientation only and is kept separate from repository observations below.
```

## Scan Counts

```yaml
scan_counts:
  file_path_prefix_omitted: source/src/main/java/com/albertsons/meitem/
  counts:
    at_scheduled_annotations:
      count: 0
      files: []
    at_enable_scheduling:
      count: 0
      files: []
    at_enable_async:
      count: 0
      files: []
    at_async_annotations:
      count: 0
      files: []
    task_scheduler_refs:
      count: 0
      files: []
    thread_pool_task_executor_refs:
      count: 0
      files: []
    thread_pool_task_scheduler_refs:
      count: 0
      files: []
    scheduled_executor_service_refs:
      count: 0
      files: []
    executors_factory_calls:
      count: 1
      files:
      - goldenrecord/service/HealthClaimsComparisonService.java
    executor_service_refs:
      count: 2
      files:
      - goldenrecord/service/HealthClaimsComparisonService.java
    new_thread_constructions:
      count: 4
      files:
      - goldenrecord/config/MongoDbConfiguration.java
      - goldenrecord/service/HealthClaimsComparisonService.java
      - goldenrecord/service/KafkaMessageCountService.java
    completable_future_async_calls:
      count: 6
      files:
      - goldenrecord/controller/GoldenItemRecordController.java
      - goldenrecord/service/GoldenItemRecordService.java
      - goldenrecord/service/HealthClaimsComparisonService.java
    parallel_stream_calls:
      count: 1
      files:
      - goldenrecord/service/ODSRecordService.java
    at_post_construct:
      count: 1
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    at_pre_destroy:
      count: 1
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    application_runner_refs:
      count: 4
      files:
      - goldenrecord/config/MongoDbConfiguration.java
    command_line_runner_refs:
      count: 0
      files: []
    lifecycle_or_smart_lifecycle_refs:
      count: 0
      files: []
    at_event_listener:
      count: 0
      files: []
    application_ready_event_refs:
      count: 0
      files: []
    context_closed_event_refs:
      count: 0
      files: []
    disposable_bean_refs:
      count: 0
      files: []
    initializing_bean_refs:
      count: 0
      files: []
    jvm_shutdown_hooks:
      count: 0
      files: []
    java_util_timer:
      count: 0
      files: []
    spring_cache_annotations:
      count: 5
      files:
      - MeitemGoldenRecStatsApplication.java
      - goldenrecord/controller/GoldenItemRecordController.java
    caffeine_refs:
      count: 0
      files: []
    concurrent_hash_map_refs:
      count: 23
      files:
      - goldenrecord/service/GoldenItemRecordService.java
      - goldenrecord/service/HealthClaimsComparisonService.java
      - goldenrecord/service/KafkaMessageCountService.java
      - goldenrecord/service/ODSRecordService.java
    atomic_type_refs:
      count: 13
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    volatile_fields:
      count: 6
      files:
      - goldenrecord/service/GoldenItemRecordService.java
      - goldenrecord/service/LegacyEgOAuthTokenService.java
    synchronized_keywords:
      count: 1
      files:
      - goldenrecord/service/LegacyEgOAuthTokenService.java
    shedlock_or_lock_provider_refs:
      count: 0
      files: []
    reentrant_lock_semaphore_latch_refs:
      count: 0
      files: []
    leader_election_refs:
      count: 0
      files: []
    thread_sleep_calls:
      count: 2
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    interrupt_refs:
      count: 2
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    executor_shutdown_or_await_calls:
      count: 1
      files:
      - goldenrecord/service/ODSRecordService.java
    report_email_enabled_readers:
      count: 0
      files: []
    user_report_cron_readers:
      count: 0
      files: []
    index_creation_calls:
      count: 0
      files: []
    health_indicator_types:
      count: 0
      files: []
    cache_evict_annotations:
      count: 0
      files: []
    executor_bean_methods:
      count: 0
      files: []
    region_zone_tokens:
      count: 0
      files: []
    topic_last_poll_reads:
      count: 0
      files: []
    topic_last_poll_refs:
      count: 4
      files:
      - goldenrecord/service/KafkaMessageCountService.java
    shedlock_usage:
      count: 0
      files: []
    wakeup_calls:
      count: 0
      files: []
    join_or_await_termination:
      count: 2
      files:
      - goldenrecord/controller/GoldenItemRecordController.java
    virtual_threads:
      count: 0
      files: []
    role_or_leader_gate_tokens:
      count: 0
      files: []
    timezone_la:
      count: 23
      files:
      - goldenrecord/controller/DivisionExpansionController.java
      - goldenrecord/controller/ItemOverviewController.java
      - goldenrecord/controller/KafkaController.java
      - goldenrecord/service/EmailReportService.java
      - goldenrecord/service/KafkaMessageCountService.java
    offset_commit_calls:
      count: 0
      files: []
  application_yml_absent_key_prefixes:
    server.shutdown: absent
    spring.lifecycle: absent
    spring.task: absent
    spring.cache: absent
    spring.threads: absent
    spring.main: absent
    spring.data.mongodb: absent
    management.endpoint.health.group: absent
    region: absent
  application_yml_flattened_key_count: 57
  application_yml_lines_with_region_tokens:
  - 63
  notes:
  - region_zone_tokens counts only main Java; America/Los_Angeles is a display time zone for report timestamps, not region selection.
  - 'completable_future_async_calls counts supplyAsync call lines (6): 2 in GoldenItemRecordController, 1 in GoldenItemRecordService, 3 in HealthClaimsComparisonService.'
  - 'new_thread_constructions (4): two Kafka loop threads, one warm-up thread, one ThreadFactory lambda inside HealthClaimsComparisonService.'
  - shedlock_usage in main Java is 0 while the build declares two ShedLock artifacts (EV-F-056).
  - 'Reference counts (application_runner_refs, concurrent_hash_map_refs, atomic_type_refs, executor_service_refs) include import lines: application_runner_refs 4 is 1 import plus 3 runner bean methods; spring_cache_annotations 5 is 1 @EnableCaching plus 4 @Cacheable.'
  - enclosing_method spans under scheduled_workloads describe whole methods and may exceed 60 lines; cited evidence items stay within 60 lines.
```

## Scheduling and Background Workloads

No `@Scheduled` method, `@EnableScheduling`, `TaskScheduler`, `ScheduledExecutorService`, `java.util.Timer`, Quartz or ShedLock usage exists in main Java (Scan Counts). The workloads below are the non-HTTP background work the code starts by itself: two continuous Kafka read loops started at bean initialization and five startup tasks. Email reports are HTTP-triggered only (no scheduled email).

```yaml
scheduled_workloads:
- id: SCHED-F-001
  name: kafka-image-change-24h-loop
  trigger_type: startup_continuous_loop
  trigger: '@PostConstruct startContinuousConsumers; no cron, rate or delay; runs until running=false'
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: runConsumer
    start_line: 134
    end_line: 223
  thread: one raw platform daemon thread per watched topic (kafka-listener-24h-MEITEM-GOLDEN-RECORD); not a Spring scheduler or executor
  work: replays the last 24h of MEITEM-GOLDEN-RECORD from every partition (assign plus seek by timestamp), then tails it; counts records whose metaData.lastUpdatedCategory contains imagesAndRichContent into in-memory deques
  reads:
  - Kafka topic MEITEM-GOLDEN-RECORD (all partitions)
  - Kafka AdminClient listOffsets and describeTopics
  writes:
  - in-memory deques only (LS-F-001, LS-F-002, LS-F-003)
  external_side_effects: none
  offset_commits: none (enable.auto.commit=false, offset_commit_calls 0 in main Java, random group.id)
  single_owner_gating:
    status: absent
    scan_basis: 'no ShedLock, lock provider, leader election, role, region or standby gate token in main Java (Scan Counts: shedlock_usage 0, role_or_leader_gate_tokens 0, region_zone_tokens 0)'
  evidence_refs:
  - EV-F-003
  - EV-F-005
  - EV-F-006
  - EV-F-007
  - EV-F-014
  - EV-F-064
- id: SCHED-F-002
  name: kafka-image-change-7d-loop
  trigger_type: startup_continuous_loop
  trigger: '@PostConstruct startContinuousConsumers; runs until running=false'
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
    symbol: runConsumer7d
    start_line: 227
    end_line: 312
  thread: one raw platform daemon thread per watched topic (kafka-listener-7d-MEITEM-GOLDEN-RECORD)
  work: replays the last 7 days of the topic from every partition and tails it; stores matched records older than 24h into the 7-day timestamp and item deques
  reads:
  - Kafka topic MEITEM-GOLDEN-RECORD (all partitions)
  - Kafka AdminClient listOffsets and describeTopics
  writes:
  - in-memory deques only (LS-F-002, LS-F-003)
  external_side_effects: none
  offset_commits: none
  single_owner_gating:
    status: absent
    scan_basis: same scan basis as SCHED-F-001
  evidence_refs:
  - EV-F-003
  - EV-F-008
  - EV-F-009
  - EV-F-010
- id: SCHED-F-003
  name: ensure-gr-stats-audit-collection
  trigger_type: startup_one_shot
  trigger: ApplicationRunner bean ensureGrStatsAuditCollection, once per process start
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: ensureGrStatsAuditCollection
    start_line: 141
    end_line: 154
  thread: main startup thread (SpringApplication callRunners)
  work: collectionExists then createCollection gr_stats_audit
  reads:
  - golden-record MongoDB collection list
  writes:
  - 'golden-record MongoDB: creates collection gr_stats_audit when absent'
  external_side_effects: none
  single_owner_gating:
    status: absent
    scan_basis: check-then-create without lock; exceptions caught and logged
  evidence_refs:
  - EV-F-017
- id: SCHED-F-004
  name: ensure-ods-stats-audit-collection
  trigger_type: startup_one_shot
  trigger: ApplicationRunner bean ensureOdsStatsAuditCollection, once per process start
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: ensureOdsStatsAuditCollection
    start_line: 157
    end_line: 170
  thread: main startup thread (SpringApplication callRunners)
  work: collectionExists then createCollection ods_stats_audit
  reads:
  - golden-record MongoDB collection list
  writes:
  - 'golden-record MongoDB: creates collection ods_stats_audit when absent'
  external_side_effects: none
  single_owner_gating:
    status: absent
    scan_basis: check-then-create without lock; exceptions caught and logged
  evidence_refs:
  - EV-F-018
- id: SCHED-F-005
  name: warm-health-claims-caches
  trigger_type: startup_one_shot
  trigger: ApplicationRunner bean warmHealthClaimsCaches starts a daemon thread once per process start
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
    symbol: warmHealthClaimsCaches
    start_line: 173
    end_line: 202
  thread: raw platform daemon thread warm-health-claims
  work: runs the group-code aggregation, the source aggregation and a $sample (20000) estimate aggregation on gr_goldenitemrecord to fill per-instance caches
  reads:
  - golden-record MongoDB gr_goldenitemrecord (3 aggregations)
  writes:
  - in-memory caches only (LS-F-006, LS-F-007)
  external_side_effects: none
  single_owner_gating:
    status: not_applicable
    scan_basis: per-instance cache fill; no shared write
  evidence_refs:
  - EV-F-019
  - EV-F-029
  - EV-F-030
  - EV-F-031
- id: SCHED-F-006
  name: attribute-mapping-load
  trigger_type: startup_one_shot
  trigger: AttributeMappingService constructor during context refresh
  cron_or_property_key: not_applicable
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java
    symbol: loadMappingsFromMongo
    start_line: 57
    end_line: 99
  thread: main startup thread (bean construction)
  work: findAll on gr_attributeMapping into in-memory maps; Throwable caught, service continues with zero mappings; no reload
  reads:
  - golden-record MongoDB gr_attributeMapping
  writes:
  - in-memory maps only (LS-F-011)
  external_side_effects: none
  single_owner_gating:
    status: not_applicable
    scan_basis: read-only per-instance load
  evidence_refs:
  - EV-F-039
- id: SCHED-F-007
  name: legacy-attribute-workbook-load
  trigger_type: startup_one_shot
  trigger: LegacyEGAttributesService constructor during context refresh
  cron_or_property_key: legacy.attributes.path (application.yml value classpath:GRAttributesFromLegacyEG.xlsx)
  enclosing_method:
    file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEGAttributesService.java
    symbol: initializeAttributes
    start_line: 57
    end_line: 81
  thread: main startup thread (bean construction)
  work: reads the packaged workbook into an in-memory list; 4-entry fallback on failure
  reads:
  - classpath resource (packaged in the artifact)
  writes:
  - in-memory list only (LS-F-012)
  external_side_effects: none
  single_owner_gating:
    status: not_applicable
    scan_basis: local resource read
  evidence_refs:
  - EV-F-040
cron_fixed_rate_fixed_delay_workloads:
  count: 0
  scan_basis: at_scheduled_annotations 0, at_enable_scheduling 0, task_scheduler_refs 0, scheduled_executor_service_refs 0, java_util_timer 0 over all main Java files
scheduling_infrastructure:
  spring_scheduler_bean: not_created_by_repository_code; Boot TaskSchedulingAutoConfiguration creates its scheduler only when @EnableScheduling registers the scheduled-annotation processor, which is absent
  spring_task_scheduling_pool_size:
    key_in_application_yml: absent
    boot_metadata_default: 1
    metadata_versions:
    - 3.4.12
    - 3.4.6
    relevance: not exercised because no scheduler is created
  shedlock:
    build_declaration: shedlock-spring 5.12.0 and shedlock-provider-mongo 5.12.0
    main_java_usage: 0
    classification: declared_only
    evidence_refs:
    - EV-F-056
  test_only_cron_key:
    key: user.report.cron
    location: source/src/test/resources/application-test.yml
    main_java_readers: 0
    evidence_refs:
    - EV-F-059
  report_email_enabled_key:
    key: report.email.enabled
    env_var: REPORT_EMAIL_ENABLED
    main_java_readers: 0
    evidence_refs:
    - EV-F-048
http_triggered_email_reports:
- endpoint: POST /api/v1/reports/new-item-summary/send
  execution: synchronous on the servlet request thread; one SMTP send per call
  scheduled_trigger: none
  dedupe_or_send_ledger: absent
  evidence_refs:
  - EV-F-044
  - EV-F-047
- endpoint: POST /api/v1/reports/health-claims-csv/send
  execution: synchronous on the servlet request thread; one SMTP send per chunk, cursor paging, cap 1000 parts
  scheduled_trigger: none
  dedupe_or_send_ledger: absent
  evidence_refs:
  - EV-F-045
  - EV-F-046
```

## Async Execution and Executors

```yaml
async_sites:
- id: ASY-F-001
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: startContinuousConsumers
  mechanism: new Thread (raw platform thread, daemon) running runConsumer
  executor: none
  thread_count: one per watched topic (1 topic, so 1 thread)
  lifecycle_owner: running AtomicBoolean only; no thread handle retained
  evidence_refs:
  - EV-F-003
  - EV-F-064
- id: ASY-F-002
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: startContinuousConsumers
  mechanism: new Thread (raw platform thread, daemon) running runConsumer7d
  executor: none
  thread_count: one per watched topic (1 thread)
  lifecycle_owner: running AtomicBoolean only
  evidence_refs:
  - EV-F-003
- id: ASY-F-003
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: warmHealthClaimsCaches
  mechanism: new Thread (raw platform thread, daemon) warm-health-claims
  executor: none
  thread_count: 1
  lifecycle_owner: none; thread ends after three calls
  evidence_refs:
  - EV-F-019
- id: ASY-F-004
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: countDifferences
  mechanism: CompletableFuture.supplyAsync(computeUncached, executor); caller blocks with get(30, MINUTES)
  executor: EXE-F-001
  coalescing: per-instance in-flight ConcurrentHashMap
  evidence_refs:
  - EV-F-022
  - EV-F-062
- id: ASY-F-005
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: triggerScanIfNeeded
  mechanism: CompletableFuture.supplyAsync(computeUncached, executor) inside computeIfAbsent; caller returns immediately
  executor: EXE-F-001
  coalescing: per-instance in-flight ConcurrentHashMap
  evidence_refs:
  - EV-F-024
  - EV-F-063
- id: ASY-F-006
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: computeUncached
  mechanism: one CompletableFuture.supplyAsync(classifyUpc, executor) per UPC (chunks of 100), each awaited with get(60, SECONDS) from a task already running on the same pool
  executor: EXE-F-001
  nesting: outer scan task and inner per-UPC tasks share the same 8-thread pool and its queue
  evidence_refs:
  - EV-F-023
- id: ASY-F-007
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: getCombinedDataByUpc
  mechanism: two CompletableFuture.supplyAsync calls without an executor argument; join() without timeout
  executor: EXE-F-003
  evidence_refs:
  - EV-F-033
- id: ASY-F-008
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: triggerHealthClaimsCountRefresh
  mechanism: CompletableFuture.supplyAsync without an executor argument; fire and forget
  executor: EXE-F-003
  coalescing: per-instance in-flight ConcurrentHashMap
  evidence_refs:
  - EV-F-027
  - EV-F-028
- id: ASY-F-009
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: findMappedOdsDataByUpcAndItemId
  mechanism: new ForkJoinPool per call running a parallelStream over the collection set; submit().get() without timeout
  executor: EXE-F-002
  evidence_refs:
  - EV-F-037
executors:
- id: EXE-F-001
  name: HealthClaimsComparisonService.executor
  kind: Executors.newFixedThreadPool (ThreadPoolExecutor)
  spring_bean: false
  core_threads: 8
  max_threads: 8
  queue: LinkedBlockingQueue without capacity (Executors.newFixedThreadPool default, unbounded)
  rejection_policy: AbortPolicy (JDK default; reached only after shutdown because the queue is unbounded)
  thread_names: all threads named hc-diff-worker
  daemon: true
  shutdown_call: none
  await_termination: none
  wait_for_tasks_on_shutdown: not_applicable (not Spring-managed)
  evidence_refs:
  - EV-F-021
- id: EXE-F-002
  name: ODSRecordService per-call ForkJoinPool
  kind: new ForkJoinPool(min(collection count, 8)) per method call
  spring_bean: false
  parallelism: between 1 and 8 per call
  queue: ForkJoinPool work queues (unbounded)
  rejection_policy: not_applicable
  daemon: true
  shutdown_call: pool.shutdown() in finally
  await_termination: none
  evidence_refs:
  - EV-F-037
- id: EXE-F-003
  name: JDK CompletableFuture default async pool
  kind: ForkJoinPool.commonPool when common-pool parallelism is greater than 1; otherwise a new thread per task (JDK CompletableFuture rule)
  spring_bean: false
  parallelism: available processors minus 1 by default; container CPU allotment is not in repository scope (EG-F-002)
  queue: unbounded
  shutdown_call: not_applicable (JVM-wide pool)
  await_termination: none
  users_in_repository:
  - ASY-F-007
  - ASY-F-008
  evidence_refs:
  - EV-F-027
  - EV-F-033
boot_application_task_executor:
  repository_usage: none; no @Async, no @EnableAsync, no reference to applicationTaskExecutor or TaskExecutor, no Executor bean defined in repository code
  auto_configuration: Boot TaskExecutionAutoConfiguration supplies a ThreadPoolTaskExecutor named applicationTaskExecutor when the context has no Executor bean (repository defines none); whether it is instantiated depends on framework consumers such as MVC async support
  keys_in_application_yml: absent (no spring.task.* key)
  metadata_defaults:
    spring.task.execution.pool.core-size: 8
    spring.task.execution.pool.max-size: no declared default in metadata (field initializer, Integer.MAX_VALUE per Boot property docs)
    spring.task.execution.pool.queue-capacity: no declared default in metadata (Integer.MAX_VALUE per Boot property docs)
    spring.task.execution.pool.keep-alive: 60s
    spring.task.execution.pool.allow-core-thread-timeout: true
    spring.task.execution.shutdown.await-termination: false
    spring.task.execution.shutdown.await-termination-period: no default
    spring.task.execution.thread-name-prefix: task-
    spring.task.execution.pool.shutdown.accept-tasks-after-context-close: false
    spring.threads.virtual.enabled: false
  metadata_versions:
  - 3.4.12
  - 3.4.6
  confidence: medium
blocking_waits_without_timeout:
- site: GoldenItemRecordController.getCombinedDataByUpc join()
  evidence_refs:
  - EV-F-033
- site: ODSRecordService.findMappedOdsDataByUpcAndItemId submit().get()
  evidence_refs:
  - EV-F-037
bounded_waits:
- site: HealthClaimsComparisonService.countDifferences get(30, MINUTES) on the calling request thread
  evidence_refs:
  - EV-F-022
- site: HealthClaimsComparisonService.computeUncached get(60, SECONDS) per UPC on a pool thread
  evidence_refs:
  - EV-F-023
- site: KafkaMessageCountService AdminClient listOffsets/describeTopics get(30, SECONDS)
  evidence_refs:
  - EV-F-005
  - EV-F-008
synchronized_sections:
- site: LegacyEgOAuthTokenService.resolveDynamicBearerToken (per-instance monitor around token refresh)
  evidence_refs:
  - EV-F-038
```

## Lifecycle: Startup and Shutdown

```yaml
startup_sequence:
- order: 1
  phase: context_refresh_bean_construction
  work: MongoDbConfiguration builds two MongoClients inline (MongoClients.create) for the golden-record and MEITEM source databases
  blocks_context_refresh: true
  evidence_refs:
  - EV-F-015
  - EV-F-016
  note: Driver connection behavior (lazy server selection) belongs to topic C.
- order: 2
  phase: context_refresh_bean_construction
  work: AttributeMappingService constructor reads gr_attributeMapping (SCHED-F-006); a failure leaves zero mappings for the life of the process
  blocks_context_refresh: true
  evidence_refs:
  - EV-F-039
- order: 3
  phase: context_refresh_bean_construction
  work: LegacyEGAttributesService constructor reads the packaged workbook (SCHED-F-007)
  blocks_context_refresh: true
  evidence_refs:
  - EV-F-040
- order: 4
  phase: context_refresh_post_construct
  work: KafkaMessageCountService @PostConstruct starts the 24h and 7-day daemon loop threads (SCHED-F-001, SCHED-F-002); the @Lazy AdminClient bean is created on first use from those threads
  blocks_context_refresh: false
  evidence_refs:
  - EV-F-003
  - EV-F-041
- order: 5
  phase: after_refresh_application_runners
  work: ensureGrStatsAuditCollection and ensureOdsStatsAuditCollection run synchronously (SCHED-F-003, SCHED-F-004)
  blocks_application_ready_event: true
  evidence_refs:
  - EV-F-017
  - EV-F-018
  note: Boot calls ApplicationRunner beans after ApplicationStartedEvent and before ApplicationReadyEvent; Boot publishes ReadinessState.ACCEPTING_TRAFFIC with the ready event, so readiness stays REFUSING_TRAFFIC until these runners return (framework behavior; topic G owns probe interpretation).
- order: 6
  phase: after_refresh_application_runners
  work: warmHealthClaimsCaches starts the warm-health-claims daemon thread and returns (SCHED-F-005)
  blocks_application_ready_event: false
  evidence_refs:
  - EV-F-019
startup_facts:
  kafka_catch_up_gating: The 24h and 7-day caught-up flags are exposed only as cacheFresh and refreshInProgress fields in API responses; no HealthIndicator, readiness state change or startup wait reads them (health_indicator_types 0).
  kafka_catch_up_replay_volume: Every process start replays 24 hours (24h loop) and 7 days (7-day loop) of MEITEM-GOLDEN-RECORD from all partitions; every consumer error restart repeats the replay for that loop.
  index_creation_at_startup: none in repository code (index_creation_calls 0); no spring.data.mongodb.* key in application.yml
  db2_at_startup: SIMS DB2 beans exist only when simsdb2.enabled=true (default false); DriverManagerDataSource opens no connection at startup and no startup query exists
  cache_warm_up: SCHED-F-005 fills per-instance health-claims caches in the background; Spring @Cacheable caches start empty on every start
  lazy_initialization: spring.main.lazy-initialization not declared (metadata default false)
  evidence_refs:
  - EV-F-011
  - EV-F-042
  - EV-F-043
  - EV-F-055
shutdown_behavior:
  server_shutdown_key:
    declared_in_application_yml: false
    boot_metadata_default_3_4_12: graceful
    boot_metadata_default_3_4_6: graceful
    interpretation_owner: topic G
    evidence_refs:
    - EV-F-050
  lifecycle_timeout_per_shutdown_phase:
    declared_in_application_yml: false
    boot_metadata_default: 30s
  repository_shutdown_hooks:
  - hook: KafkaMessageCountService.stopConsumers (@PreDestroy)
    action: sets running=false and logs
    consumer_wakeup: absent
    thread_interrupt: absent
    thread_join: absent
    derived_exit_path: a loop thread inside poll returns within the 500 ms poll timeout, sees running=false, exits the loops and closes the consumer through try-with-resources; a loop thread inside the 15 s error back-off sleep is not interrupted and exits after the sleep ends
    thread_type: daemon (JVM exit does not wait for these threads)
    evidence_refs:
    - EV-F-004
    - EV-F-006
    - EV-F-007
    - EV-F-010
  resources_without_repository_close:
  - resource: EXE-F-001 fixed pool (8 daemon threads)
    close_path: none; in-flight scans are abandoned at JVM exit
    evidence_refs:
    - EV-F-021
  - resource: golden-record and MEITEM source MongoClients
    close_path: none in repository code; SimpleMongoClientDatabaseFactory(MongoClient, String) passes mongoInstanceCreated=false, and MongoDatabaseFactorySupport.destroy() closes the client only when that flag is true (javap of cached spring-data-mongodb 4.4.12)
    evidence_refs:
    - EV-F-015
    - EV-F-016
    confidence: high
  - resource: JDK default async pool tasks (EXE-F-003)
    close_path: not managed by the application
    evidence_refs:
    - EV-F-027
    - EV-F-033
  resources_closed_by_framework:
  - resource: Kafka AdminClient @Bean (when created)
    close_path: Spring @Bean inferred destroy method (public close()) at context close; no explicit destroyMethod
    confidence: medium
    evidence_refs:
    - EV-F-041
  - resource: EXE-F-002 per-call ForkJoinPool
    close_path: shutdown() in finally after each call, no awaitTermination
    evidence_refs:
    - EV-F-037
  absent_lifecycle_mechanisms:
    smart_lifecycle: 0
    context_closed_event_listeners: 0
    disposable_bean: 0
    jvm_shutdown_hooks: 0
    wakeup_calls: 0
    scan_basis: Scan Counts over all main Java files
  in_flight_http_work_at_shutdown: email sends, health-claims scans and on-demand Kafka searches run on request or pool threads; no repository code tracks or drains them beyond the servlet container shutdown mode (topic G)
```

## Local and In-Memory State

```yaml
local_state:
- id: LS-F-001
  holder: KafkaMessageCountService.topicTimestamps
  content: timestamps of matched records in the last 24h
  bound: time window 24h; no entry count cap
  rebuilt_on_restart: yes, by 24h Kafka replay (cleared in @PostConstruct)
  lost_on_failover: yes; the new instance rebuilds from the Kafka cluster it is configured for
  cross_instance_divergence: each replica holds its own copy; values differ while one replica is catching up or after a restart; API reads only the serving replica
  evidence_refs:
  - EV-F-002
  - EV-F-006
  - EV-F-011
- id: LS-F-002
  holder: KafkaMessageCountService.topicTimestamps7d and topicItems7d
  content: timestamps and item summary maps (upc, itemId, category, status, timestamps) of matched records in the last 7 days
  bound: time window 7 days; no entry count cap
  rebuilt_on_restart: yes, by 7-day Kafka replay
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica; paging over the 7-day item list depends on which replica serves each page request
  evidence_refs:
  - EV-F-002
  - EV-F-009
  - EV-F-012
- id: LS-F-003
  holder: KafkaMessageCountService.topicCaughtUp, topicCaughtUp7d, topicLastPollMs, running
  content: catch-up flags, last poll time, run flag
  bound: one entry per topic
  rebuilt_on_restart: yes (reset to false at start)
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica
  note: topicLastPollMs is written but never read (topic_last_poll_refs 4, topic_last_poll_reads 0)
  evidence_refs:
  - EV-F-002
  - EV-F-006
- id: LS-F-004
  holder: HealthClaimsComparisonService.cache and inflight
  content: scan progress and results with diff, no-rank and not-in-GR item lists per filter key
  bound: 10 min TTL checked on read; no size cap; up to 100000 UPCs per scan
  rebuilt_on_restart: no; rebuilt on next request
  lost_on_failover: yes, including scans in progress
  cross_instance_divergence: per replica; a poll that lands on another replica sees no entry and starts a separate scan there
  evidence_refs:
  - EV-F-021
  - EV-F-024
  - EV-F-025
- id: LS-F-005
  holder: GoldenItemRecordService.healthClaimsCountCache and healthClaimsCountInflight
  content: UPC counts per filter key
  bound: 5 min TTL; no size cap
  rebuilt_on_restart: no; on demand
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica
  evidence_refs:
  - EV-F-026
  - EV-F-027
- id: LS-F-006
  holder: GoldenItemRecordService group-code and source caches (volatile fields)
  content: aggregation results
  bound: 5 min TTL; single value each
  rebuilt_on_restart: yes, by SCHED-F-005 warm-up
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica
  evidence_refs:
  - EV-F-029
  - EV-F-030
- id: LS-F-007
  holder: GoldenItemRecordService.healthClaimsEstimateCache
  content: sampled count estimates per filter key and sample size
  bound: 5 min TTL; no size cap
  rebuilt_on_restart: partly, by SCHED-F-005 (default filter only)
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica ($sample results differ per run)
  evidence_refs:
  - EV-F-031
- id: LS-F-008
  holder: Spring cache abstraction caches grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths
  content: ResponseEntity objects (including 404 responses) per UPC, and the mapping-path response
  bound: no TTL, no eviction annotation, no size cap in repository configuration; provider not configured (no spring.cache.* key, no cache library declared), so Boot falls back to an in-memory ConcurrentMapCacheManager when no other provider is on the runtime classpath (UNC-F-002)
  rebuilt_on_restart: no; empty at start
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica; a replica returns the first cached response for a UPC until restart, while other replicas may hold a different or no entry
  evidence_refs:
  - EV-F-020
  - EV-F-032
  - EV-F-033
  - EV-F-034
  - EV-F-035
  confidence: medium
- id: LS-F-009
  holder: ODSRecordService.collectionNameCache
  content: resolved collection-name variant per requested collection
  bound: no TTL; bounded by collection names
  rebuilt_on_restart: no; on demand
  lost_on_failover: 'yes'
  cross_instance_divergence: per replica
  evidence_refs:
  - EV-F-036
- id: LS-F-010
  holder: LegacyEgOAuthTokenService.cachedAccessToken and cachedExpiresAt
  content: OAuth bearer token for the legacy EG API
  bound: single token; refreshed 2 min before expiry
  rebuilt_on_restart: no; fetched on first use
  lost_on_failover: 'yes'
  cross_instance_divergence: each replica holds its own token
  evidence_refs:
  - EV-F-038
- id: LS-F-011
  holder: AttributeMappingService maps
  content: GR-to-ODS path and collection mappings
  bound: loaded once
  rebuilt_on_restart: yes (constructor load)
  lost_on_failover: not_applicable (reloaded from MongoDB)
  cross_instance_divergence: replicas started at different times hold the mapping set present at their start; a replica whose load failed holds none until restart
  evidence_refs:
  - EV-F-039
- id: LS-F-012
  holder: LegacyEGAttributesService.attributes
  content: legacy attribute catalog from the packaged workbook
  bound: loaded once
  rebuilt_on_restart: 'yes'
  lost_on_failover: not_applicable (artifact resource)
  cross_instance_divergence: none expected with the same artifact
  evidence_refs:
  - EV-F-040
- id: LS-F-013
  holder: HTTP session attributes (user, username, fullName, role, message)
  content: authenticated user identity and role
  bound: session timeout 30m
  storage: configured for Spring Session MongoDB (collection user_sessions); not a pod-local map in repository code
  rebuilt_on_restart: not_applicable (external store when the Mongo session repository is active)
  lost_on_failover: depends on the session store activation (UNC-F-003) and on the Atlas target topology (topic C)
  cross_instance_divergence: none from repository code when the MongoDB session store is active
  evidence_refs:
  - EV-F-049
  - EV-F-058
  - EV-F-060
  confidence: medium
static_mutable_state:
  count: 0
  scan_basis: static non-final assignments 0; the two static final collections are immutable (List.of, Set.of)
  evidence_refs:
  - EV-F-001
```

## Multi-Instance and Multi-Region Execution Matrix

Rows state consequences derivable from code only. "Target" is the approved active-active state (N replicas in each of westus2 and westus, same artifact, independent regional Kafka clusters, one Atlas Global Cluster). "Source" is the current active-standby state (westus active, eastus standby). Replica counts and whether standby pods run are deployment facts outside repository scope (EG-F-001).

```yaml
multi_instance_execution_matrix:
- id: MIX-F-001
  workload: SCHED-F-001 24h Kafka read loop
  per_replica_behavior: every replica starts one loop at bean init with a random group.id and assigns all partitions
  n_replicas_one_region: N independent full-topic readers of the same regional cluster; no partition sharing, no offset commits; each replica builds its own counts
  two_active_regions_target: 2N readers; each region reads the cluster named by its KAFKA_BOOTSTRAP_SERVERS value, so region counts reflect that cluster content (local plus mirrored topics per the approved mirroring contract)
  source_active_standby: code has no role, region or standby gate; any running eastus replica starts the loop the same way
  duplicate_side_effects: none (read-only, in-memory aggregation)
  duplicate_reads: yes, every replica reads the full 24h window
  evidence_refs:
  - EV-F-003
  - EV-F-005
  - EV-F-014
  - EV-F-053
- id: MIX-F-002
  workload: SCHED-F-002 7-day Kafka read loop
  per_replica_behavior: same as MIX-F-001 with a 7-day window
  n_replicas_one_region: N full 7-day replays at each rollout or restart
  two_active_regions_target: 2N replays, each against its regional cluster
  source_active_standby: no gate in code
  duplicate_side_effects: none
  duplicate_reads: 'yes'
  evidence_refs:
  - EV-F-008
  - EV-F-009
- id: MIX-F-003
  workload: SCHED-F-003 and SCHED-F-004 collection creation runners
  per_replica_behavior: every process start runs collectionExists then createCollection
  n_replicas_one_region: concurrent starts can both see the collection as absent; the later createCollection raises an error that the runner catches and logs at warn
  two_active_regions_target: both regions write to the same Atlas Global Cluster database, so the same race applies across regions
  source_active_standby: same per start
  duplicate_side_effects: no duplicate collection (database rejects it); a warn log on the losing replica
  evidence_refs:
  - EV-F-017
  - EV-F-018
- id: MIX-F-004
  workload: SCHED-F-005 warm-up thread
  per_replica_behavior: three aggregations on gr_goldenitemrecord per start
  n_replicas_one_region: N times three aggregations during a rollout
  two_active_regions_target: 2N times three aggregations against the shared cluster when both regions roll out together
  source_active_standby: same per start
  duplicate_side_effects: none (read-only)
  evidence_refs:
  - EV-F-019
- id: MIX-F-005
  workload: SCHED-F-006 mapping load
  per_replica_behavior: one findAll per start; no refresh
  n_replicas_one_region: replicas may hold different mapping sets if gr_attributeMapping changes between their starts
  two_active_regions_target: same, across regions
  source_active_standby: same
  duplicate_side_effects: none
  evidence_refs:
  - EV-F-039
- id: MIX-F-006
  workload: HTTP-triggered email reports
  per_replica_behavior: a POST is executed by the one replica that receives it
  n_replicas_one_region: replica count does not multiply sends (no scheduled trigger); a repeated POST from a client, proxy or gateway retry sends the emails again because no send ledger or idempotency key exists
  two_active_regions_target: same; region routing only selects which replica sends
  source_active_standby: same
  duplicate_side_effects: possible only through repeated requests (external SMTP side effect)
  evidence_refs:
  - EV-F-044
  - EV-F-045
  - EV-F-046
  - EV-F-047
- id: MIX-F-007
  workload: HTTP-triggered health-claims diff scan (ASY-F-004 to ASY-F-006)
  per_replica_behavior: coalescing is per instance only
  n_replicas_one_region: the same filter requested on different replicas runs one scan per replica (up to 100000 UPCs each, each UPC calling ODS); polling pages served by different replicas show different progress
  two_active_regions_target: one scan per replica per region for the same filter
  source_active_standby: same within the active region
  duplicate_side_effects: none (read-only); duplicate database load
  evidence_refs:
  - EV-F-022
  - EV-F-023
  - EV-F-024
  - EV-F-062
  - EV-F-063
- id: MIX-F-008
  workload: Background count refresh (ASY-F-008)
  per_replica_behavior: per-instance coalescing
  n_replicas_one_region: one count query per replica per filter per 5 min window
  two_active_regions_target: same in both regions
  source_active_standby: same
  duplicate_side_effects: none
  evidence_refs:
  - EV-F-027
  - EV-F-028
- id: MIX-F-009
  workload: Spring @Cacheable responses (LS-F-008)
  per_replica_behavior: first response per UPC cached until restart
  n_replicas_one_region: the same UPC request can return different cached bodies (or a cached 404) depending on the serving replica
  two_active_regions_target: same across regions
  source_active_standby: same
  duplicate_side_effects: none
  evidence_refs:
  - EV-F-032
  - EV-F-033
  - EV-F-034
- id: MIX-F-010
  workload: Legacy EG OAuth token (LS-F-010)
  per_replica_behavior: each replica requests its own token
  n_replicas_one_region: N token requests per expiry cycle
  two_active_regions_target: 2N
  source_active_standby: same
  duplicate_side_effects: token issuance per replica
  evidence_refs:
  - EV-F-038
- id: MIX-F-011
  workload: On-demand Kafka item search
  per_replica_behavior: one temporary consumer per request on the request thread
  n_replicas_one_region: no shared state; load scales with requests
  two_active_regions_target: each region reads its configured cluster
  source_active_standby: same
  duplicate_side_effects: none
  evidence_refs:
  - EV-F-013
  - EV-F-061
```

## Regional and Standby Awareness

```yaml
regional_awareness:
  region_properties_in_code:
    status: absent
    scan_basis: region_zone_tokens 0 in main Java; no REGION, AZURE_REGION or zone property, no region-specific bean or profile
  region_properties_in_application_yml:
    status: absent
    scan_basis: no region key in application.yml; lines with region tokens are listed under Scan Counts
    evidence_refs:
    - EV-F-052
  profile_per_region:
    status: absent
    detail: spring.profiles.active from env SPRING_PROFILES_ACTIVE; main resources hold application.yml and application-local.yml.example only
    evidence_refs:
    - EV-F-051
  regional_endpoint_selection:
    mechanism: environment variables only
    kafka: KAFKA_BOOTSTRAP_SERVERS (no default)
    mongodb: MEITEM_GOLDENRECORD_MONGODB_HOST and MEITEM_SOURCE_MONGODB_HOST (no default)
    publish_api: GOLDENRECORD_PUBLISH_BASE_URL, with an in-file default host name that contains the token westus
    values_resolved_in_repository: false
    evidence_refs:
    - EV-F-052
    - EV-F-053
    - EV-F-054
  region_tagging_of_state_or_telemetry:
    status: absent in application code and application.yml
    note: no region field is added to in-memory state, Mongo writes or logs by repository code; telemetry resource attributes are supplied outside the enabled scope (EG-F-004)
  active_role_or_standby_gate:
    status: absent
    scan_basis: role_or_leader_gate_tokens 0, shedlock_usage 0; no autoStartup flag (consumers are raw KafkaConsumer threads started in @PostConstruct)
    evidence_refs:
    - EV-F-003
  time_zone_usage:
    value: America/Los_Angeles
    use: display formatting of report timestamps only
    count: 23
  disabled_domain_presence_only:
    note: contents not inventoried; boolean token presence only
    deployment_workflows_with_region_tokens: 3
    actionsfile_environment_files: 15
    actionsfile_files_with_dr_suffix: 1
    actionsfile_region_or_replica_tokens: absent
    dockerfile_mentions_run_sh: false
```

## Repository-Observed Interactions: Scheduled Workloads

```yaml
repository_observed_interactions:
  evidence_scope: repository_observed
  scheduled_workloads:
  - workload_ref: SCHED-F-001
    trigger_type: startup_continuous_loop
    interaction: consumes MEITEM-GOLDEN-RECORD (read-only, no commits) into in-memory 24h state
    evidence_refs:
    - EV-F-003
    - EV-F-005
    - EV-F-006
  - workload_ref: SCHED-F-002
    trigger_type: startup_continuous_loop
    interaction: consumes MEITEM-GOLDEN-RECORD (read-only, no commits) into in-memory 7-day state
    evidence_refs:
    - EV-F-008
    - EV-F-009
  - workload_ref: SCHED-F-003
    trigger_type: startup_one_shot
    interaction: creates golden-record collection gr_stats_audit when absent
    evidence_refs:
    - EV-F-017
  - workload_ref: SCHED-F-004
    trigger_type: startup_one_shot
    interaction: creates golden-record collection ods_stats_audit when absent
    evidence_refs:
    - EV-F-018
  - workload_ref: SCHED-F-005
    trigger_type: startup_one_shot
    interaction: reads gr_goldenitemrecord aggregations into in-memory caches
    evidence_refs:
    - EV-F-019
  - workload_ref: SCHED-F-006
    trigger_type: startup_one_shot
    interaction: reads gr_attributeMapping into in-memory maps
    evidence_refs:
    - EV-F-039
  - workload_ref: SCHED-F-007
    trigger_type: startup_one_shot
    interaction: reads the packaged workbook into memory
    evidence_refs:
    - EV-F-040
  cron_scheduled_workloads: []
  note: No cron, fixed-rate or fixed-delay workload exists; email sending is HTTP-triggered and is listed under inbound contracts by topic E.
```

## Evidence

```yaml
evidence:
- id: EV-F-001
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: WATCH_TOPICS
  start_line: 52
  end_line: 57
  observation: KafkaMessageCountService is a singleton @Service bean; the watched topic list is a static constant holding one topic name (MEITEM-GOLDEN-RECORD), not a configuration key.
  confidence: high
- id: EV-F-002
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: topicTimestamps
  start_line: 77
  end_line: 92
  observation: 'Per-instance in-memory state: ConcurrentHashMap fields hold a 24h timestamp deque, a 7-day timestamp deque, a 7-day item-summary deque, caught-up flags, a last-poll timestamp per topic, and an AtomicBoolean running flag.'
  confidence: high
- id: EV-F-003
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: startContinuousConsumers
  start_line: 94
  end_line: 124
  observation: '@PostConstruct clears all in-memory maps, then for each watched topic starts two platform threads (kafka-listener-24h-<topic>, kafka-listener-7d-<topic>) with setDaemon(true); the method returns without waiting for catch-up.'
  confidence: high
- id: EV-F-004
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: stopConsumers
  start_line: 126
  end_line: 130
  observation: '@PreDestroy only sets running=false and logs; it does not call consumer.wakeup(), interrupt the threads, or join them.'
  confidence: high
- id: EV-F-005
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: runConsumer
  start_line: 134
  end_line: 169
  observation: '24h loop: creates a KafkaConsumer per attempt (try-with-resources), resolves all partitions through the AdminClient, uses consumer.assign (no group subscription), and seeks every partition to the offset for now minus 24 hours (seekToEnd when no offset exists).'
  confidence: high
- id: EV-F-006
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: consumer.poll
  start_line: 171
  end_line: 211
  observation: Inner loop polls with a 500 ms timeout while running is true, records topicLastPollMs, appends matched record timestamps to the 24h and 7-day deques and item summaries to the 7-day item deque, prunes entries older than 24h and 7 days, and sets the caught-up flag once every partition position reaches the end offsets captured at start.
  confidence: high
- id: EV-F-007
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep(15_000)
  start_line: 212
  end_line: 223
  observation: Any exception closes the consumer, logs a warning, sleeps 15 s and restarts the outer loop (new consumer, new 24h seek); an interrupt during the sleep ends the thread. No attempt limit exists.
  confidence: high
- id: EV-F-008
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: runConsumer7d
  start_line: 227
  end_line: 259
  observation: '7-day loop: same pattern as the 24h loop (new KafkaConsumer per attempt, assign all partitions, seek by timestamp) with the start offset at now minus 7 days.'
  confidence: high
- id: EV-F-009
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: oneDayAgo
  start_line: 261
  end_line: 300
  observation: 7-day inner loop polls every 500 ms, stores only matched records older than 24h (the 24h loop feeds the recent part), prunes entries older than 7 days and sets the 7-day caught-up flag when positions reach the captured end offsets.
  confidence: high
- id: EV-F-010
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: Thread.sleep(15_000)
  start_line: 301
  end_line: 312
  observation: '7-day loop error path: warn, sleep 15 s, restart with a new consumer and a new 7-day seek; no attempt limit.'
  confidence: high
- id: EV-F-011
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeCountByTopicLast24Hours
  start_line: 328
  end_line: 358
  observation: The 24h count API reads the local deque size of the serving instance and reports cacheFresh/refreshInProgress from the local caught-up flag; no shared store is read.
  confidence: high
- id: EV-F-012
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: getImageChangeItemsLast7Days
  start_line: 392
  end_line: 449
  observation: The 7-day item API pages over the local 7-day item deque of the serving instance, then enriches the returned page with golden-record database reads (enrichItemsWithGoldenDb).
  confidence: high
- id: EV-F-013
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: findItemMessagesFromKafkaLast7Days
  start_line: 451
  end_line: 473
  observation: On-demand item search creates a new KafkaConsumer on the calling (HTTP request) thread, assigns all partitions and seeks to now minus 7 days; it is request-scoped and keeps no state after return.
  confidence: high
- id: EV-F-014
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: GROUP_ID_CONFIG
  start_line: 570
  end_line: 594
  observation: 'Consumer properties: group.id is image-change-live- plus a random UUID per consumer instance, enable.auto.commit=false, auto.offset.reset=none, max.poll.records=5000; there is no shared consumer group across replicas.'
  confidence: high
- id: EV-F-015
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: MongoClients.create
  start_line: 74
  end_line: 91
  observation: Golden-record MongoClient is created inline with MongoClients.create and passed to SimpleMongoClientDatabaseFactory(MongoClient, String); the client itself is not a Spring bean.
  confidence: high
- id: EV-F-016
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: MongoClients.create
  start_line: 120
  end_line: 138
  observation: MEITEM source (dev) MongoClient is created inline the same way; no close hook for either client exists in repository code.
  confidence: high
- id: EV-F-017
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: ensureGrStatsAuditCollection
  start_line: 141
  end_line: 154
  observation: 'ApplicationRunner: collectionExists then createCollection for gr_stats_audit on the golden-record database, synchronously on the startup thread; exceptions are caught and logged at warn.'
  confidence: high
- id: EV-F-018
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: ensureOdsStatsAuditCollection
  start_line: 157
  end_line: 170
  observation: 'ApplicationRunner: same check-then-create pattern for ods_stats_audit; exceptions are caught and logged at warn.'
  confidence: high
- id: EV-F-019
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java
  symbol: warmHealthClaimsCaches
  start_line: 173
  end_line: 202
  observation: ApplicationRunner starts one daemon thread warm-health-claims that calls getHealthClaimsGroupCodes, getHealthClaimsSources and getHealthClaimsEstimatedCount(null, null, false) in sequence, each in its own try/catch; the runner returns immediately.
  confidence: high
- id: EV-F-020
  file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  symbol: '@EnableCaching'
  start_line: 22
  end_line: 34
  observation: 'Application class: @EnableCaching present; @EnableScheduling and @EnableAsync are absent; Mongo, reactive Mongo and DataSource auto-configurations are excluded.'
  confidence: high
- id: EV-F-021
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: Executors.newFixedThreadPool
  start_line: 39
  end_line: 53
  observation: 'Constants: cache TTL 10 min, WORKER_THREADS 8, CHUNK_SIZE 100, MAX_UPCS 100000, per-UPC timeout 60 s. Fields: result cache and in-flight map (ConcurrentHashMap), and a field-owned Executors.newFixedThreadPool(8) whose threads are all named hc-diff-worker and are daemon threads. The executor is not a Spring bean.'
  confidence: high
- id: EV-F-022
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: countDifferences
  start_line: 60
  end_line: 95
  observation: countDifferences coalesces through the per-instance in-flight map (waits up to 30 min on an existing future), otherwise submits computeUncached to the fixed pool and blocks the calling request thread up to 30 min.
  confidence: high
- id: EV-F-023
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: computeUncached
  start_line: 107
  end_line: 155
  observation: computeUncached (itself running on the fixed pool) pages through up to 100000 UPCs in chunks of 100 and submits one classifyUpc task per UPC to the same 8-thread pool, waiting up to 60 s per task; progress is published into the local cache after each chunk.
  confidence: high
- id: EV-F-024
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: triggerScanIfNeeded
  start_line: 283
  end_line: 297
  observation: Paged scan endpoints start a background scan with computeIfAbsent on the per-instance in-flight map and return immediately; one scan per cache key per instance.
  confidence: high
- id: EV-F-025
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java
  symbol: cache.put
  start_line: 172
  end_line: 178
  observation: Final scan result is stored in the per-instance cache with the full diff, no-rank and not-in-GR item lists (no entry count bound; TTL checked on read only).
  confidence: high
- id: EV-F-026
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: healthClaimsCountCache
  start_line: 580
  end_line: 586
  observation: Per-instance count cache and in-flight map (ConcurrentHashMap) with a 5 min TTL constant.
  confidence: high
- id: EV-F-027
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: supplyAsync
  start_line: 888
  end_line: 898
  observation: Background count refresh uses CompletableFuture.supplyAsync without an executor argument (JDK default async pool), coalesced per key through computeIfAbsent on the per-instance in-flight map.
  confidence: high
- id: EV-F-028
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: triggerHealthClaimsCountRefresh
  start_line: 618
  end_line: 622
  observation: findHealthClaimsStats fires the background count refresh when the local count cache is stale and returns without the count.
  confidence: high
- id: EV-F-029
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: healthClaimsGroupCodesCachedValue
  start_line: 775
  end_line: 819
  observation: Volatile per-instance cache of group-code aggregation results with a 5 min TTL; a miss runs a Mongo aggregation on the calling thread (no coalescing).
  confidence: high
- id: EV-F-030
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: healthClaimsSourcesCachedValue
  start_line: 821
  end_line: 863
  observation: Volatile per-instance cache of source aggregation results with a 5 min TTL; a miss runs a Mongo aggregation on the calling thread.
  confidence: high
- id: EV-F-031
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: healthClaimsEstimateCache
  start_line: 1067
  end_line: 1082
  observation: Per-instance estimate cache (ConcurrentHashMap, 5 min TTL, no size bound) for the $sample-based estimate.
  confidence: high
- id: EV-F-032
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: grByUpc
  start_line: 112
  end_line: 127
  observation: '@Cacheable(grByUpc, key upc) on a controller method returning ResponseEntity; no unless/condition, so 404 responses are also cached. No @CacheEvict exists in the repository.'
  confidence: high
- id: EV-F-033
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: combinedByUpc
  start_line: 192
  end_line: 209
  observation: '@Cacheable(combinedByUpc). Two CompletableFuture.supplyAsync calls without an executor argument (JDK default async pool) query the golden-record and ODS databases; join() waits without a timeout.'
  confidence: high
- id: EV-F-034
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: odsDataByUpc
  start_line: 267
  end_line: 288
  observation: '@Cacheable(odsDataByUpc, key upc) on a ResponseEntity-returning method (404 responses cached as well).'
  confidence: high
- id: EV-F-035
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: grOdsMappingPaths
  start_line: 298
  end_line: 309
  observation: '@Cacheable(grOdsMappingPaths) without a key caches the mapping-path response once per instance.'
  confidence: high
- id: EV-F-036
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: collectionNameCache
  start_line: 31
  end_line: 32
  observation: Per-instance ConcurrentHashMap caching resolved collection-name variants (no TTL, no eviction).
  confidence: high
- id: EV-F-037
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: new ForkJoinPool
  start_line: 79
  end_line: 95
  observation: 'Per call: a new ForkJoinPool(min(collections, 8)) runs a parallelStream over the collections; get() waits without a timeout; pool.shutdown() runs in finally without awaitTermination.'
  confidence: high
- id: EV-F-038
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: synchronized
  start_line: 30
  end_line: 76
  observation: Per-instance OAuth token cache (volatile token and expiry) refreshed inside a synchronized method 2 min before expiry; each instance obtains its own token.
  confidence: high
- id: EV-F-039
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java
  symbol: loadMappingsFromMongo
  start_line: 57
  end_line: 99
  observation: 'Constructor-time load: the bean constructor reads all gr_attributeMapping documents once into LinkedHashMap fields; Throwable is caught and the service continues with no mappings. No reload method exists.'
  confidence: high
- id: EV-F-040
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEGAttributesService.java
  symbol: initializeAttributes
  start_line: 57
  end_line: 81
  observation: Constructor-time load of the legacy attribute workbook from the classpath into an ArrayList field, with a 4-entry fallback on failure; no external dependency.
  confidence: high
- id: EV-F-041
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/KafkaAdminConfig.java
  symbol: '@Lazy'
  start_line: 34
  end_line: 41
  observation: '@Bean @Lazy AdminClient; created on first use (the consumer threads call it first). No explicit destroyMethod is declared.'
  confidence: high
- id: EV-F-042
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java
  symbol: DriverManagerDataSource
  start_line: 21
  end_line: 35
  observation: SIMS DB2 DataSource bean exists only when simsdb2.enabled=true; DriverManagerDataSource opens a new connection per getConnection call (no pool, nothing opened at startup in repository code).
  confidence: high
- id: EV-F-043
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java
  symbol: simsJdbcTemplate
  start_line: 55
  end_line: 61
  observation: DB2 JdbcTemplate is optional (required=false); availability is a null check, no startup connection test.
  confidence: high
- id: EV-F-044
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  symbol: sendNewItemSummaryReport
  start_line: 25
  end_line: 45
  observation: New-item summary email is sent only from an HTTP POST handler, synchronously on the request thread.
  confidence: high
- id: EV-F-045
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  symbol: sendHealthClaimsCsv
  start_line: 59
  end_line: 83
  observation: Health-claims CSV email is sent only from an HTTP POST handler, synchronously on the request thread.
  confidence: high
- id: EV-F-046
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: mailSender.send
  start_line: 96
  end_line: 141
  observation: CSV export loop sends one SMTP message per chunk (cursor paging, cap 1000 parts) on the calling thread; there is no send ledger, idempotency key or resume cursor persisted.
  confidence: high
- id: EV-F-047
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: mailSender.send
  start_line: 325
  end_line: 334
  observation: 'Summary report: one SMTP send per call on the calling thread; no dedupe record.'
  confidence: high
- id: EV-F-048
  file: source/src/main/resources/application.yml
  symbol: enabled
  start_line: 42
  end_line: 42
  observation: 'report.email.enabled is declared (env REPORT_EMAIL_ENABLED, default true); no main Java reader of this key was found (scan basis: report.email.enabled and REPORT_EMAIL_ENABLED tokens).'
  confidence: high
- id: EV-F-049
  file: source/src/main/resources/application.yml
  symbol: store-type
  start_line: 10
  end_line: 14
  observation: 'spring.session: store-type mongodb, timeout 30m, mongodb.collection-name user_sessions (HTTP session state configured for MongoDB).'
  confidence: high
- id: EV-F-050
  file: source/src/main/resources/application.yml
  symbol: server
  start_line: 1
  end_line: 4
  observation: server block declares servlet.context-path and port only; server.shutdown is not declared.
  confidence: high
- id: EV-F-051
  file: source/src/main/resources/application.yml
  symbol: SPRING_PROFILES_ACTIVE
  start_line: 6
  end_line: 7
  observation: Active profiles come from env SPRING_PROFILES_ACTIVE (empty default); no profile-specific application-*.yml exists under main resources except a .example file.
  confidence: high
- id: EV-F-052
  file: source/src/main/resources/application.yml
  symbol: base-url
  start_line: 63
  end_line: 63
  observation: Publish API base URL comes from env GOLDENRECORD_PUBLISH_BASE_URL; the in-file default host name contains a region token (westus) and a dev environment token.
  confidence: high
- id: EV-F-053
  file: source/src/main/resources/application.yml
  symbol: KAFKA_BOOTSTRAP_SERVERS
  start_line: 75
  end_line: 75
  observation: Kafka bootstrap servers come only from env KAFKA_BOOTSTRAP_SERVERS (no default); the regional cluster each deployment reaches is set outside the repository.
  confidence: high
- id: EV-F-054
  file: source/src/main/resources/application.yml
  symbol: MEITEM_GOLDENRECORD_MONGODB_HOST
  start_line: 34
  end_line: 34
  observation: Golden-record Mongo host comes only from env MEITEM_GOLDENRECORD_MONGODB_HOST (no default).
  confidence: high
- id: EV-F-055
  file: source/src/main/resources/application.yml
  symbol: SIMS_DB2_ENABLED
  start_line: 45
  end_line: 45
  observation: simsdb2.enabled defaults to false through env SIMS_DB2_ENABLED.
  confidence: high
- id: EV-F-056
  file: source/build.gradle
  symbol: shedlock
  start_line: 50
  end_line: 51
  observation: ShedLock (shedlock-spring and shedlock-provider-mongo 5.12.0) is declared in the build; no ShedLock annotation, LockProvider bean or @EnableSchedulerLock exists in main Java (declared only).
  confidence: high
- id: EV-F-057
  file: source/build.gradle
  symbol: org.springframework.boot
  start_line: 3
  end_line: 3
  observation: Spring Boot Gradle plugin 3.4.13 (Java 17 source/target in the same file).
  confidence: high
- id: EV-F-058
  file: source/build.gradle
  symbol: spring-session-data-mongodb
  start_line: 71
  end_line: 71
  observation: spring-session-data-mongodb is declared, supporting the MongoDB session store configured in application.yml.
  confidence: high
- id: EV-F-059
  file: source/src/test/resources/application-test.yml
  symbol: cron
  start_line: 76
  end_line: 79
  observation: Test-only configuration declares user.report.cron and minutesToBackTrace; no main Java reader and no @Scheduled method exists, so this key drives nothing in production code.
  confidence: high
- id: EV-F-060
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: session.setAttribute
  start_line: 52
  end_line: 55
  observation: Login stores the user profile, username, full name and role as HttpSession attributes (session store configured as MongoDB, EV-F-049).
  confidence: high
- id: EV-F-061
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: findItemMessagesFromKafkaLast7Days
  start_line: 202
  end_line: 202
  observation: HTTP handler call site of the request-scoped Kafka item search.
  confidence: high
- id: EV-F-062
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: countDifferences
  start_line: 435
  end_line: 435
  observation: HTTP handler call site that blocks on the health-claims diff scan.
  confidence: high
- id: EV-F-063
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: getDiffPage
  start_line: 454
  end_line: 454
  observation: HTTP handler call site that triggers a background scan and returns the current local page.
  confidence: high
- id: EV-F-064
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: kafka-listener-24h-
  start_line: 110
  end_line: 112
  observation: 'Thread creation site for the 24h loop: raw platform thread, daemon, no executor and no handle retained in a field.'
  confidence: high
```

## Evidence Gaps

```yaml
evidence_gaps:
- id: EG-F-001
  subject: replica count per region and whether source eastus (standby) pods run with the application started
  reason: deployment_configuration disabled; deployed state out of scope
  affects:
  - MIX-F-001
  - MIX-F-002
  - MIX-F-003
  evidence_needed: approved deployment descriptors or platform evidence
- id: EG-F-002
  subject: container CPU allotment
  reason: deployment_configuration and container_build disabled
  affects:
  - EXE-F-003
  evidence_needed: pod resource limits; they set the JDK common-pool parallelism and whether CompletableFuture uses the common pool or a thread per task
- id: EG-F-003
  subject: pod termination grace period and preStop behavior
  reason: deployment_configuration disabled
  affects:
  - shutdown_behavior
  evidence_needed: deployment descriptors (topic G interprets)
- id: EG-F-004
  subject: regional values of KAFKA_BOOTSTRAP_SERVERS, Mongo host variables, GOLDENRECORD_PUBLISH_BASE_URL and telemetry resource attributes
  reason: values supplied by environment outside repository scope
  affects:
  - regional_awareness
  - MIX-F-001
  evidence_needed: per-region environment configuration
```

## Uncertainties

```yaml
uncertainties:
- id: UNC-F-001
  subject: Boot 3.4.13 property defaults
  detail: jars for 3.4.13 are not cached; 3.4.12 and 3.4.6 metadata agree (server.shutdown graceful, timeout-per-shutdown-phase 30s, scheduling pool size 1, execution core size 8, await-termination false)
  confidence: medium
- id: UNC-F-002
  subject: effective Spring cache provider
  detail: no spring.cache.* key and no cache library is declared in build.gradle; without a resolved runtime classpath, the simple ConcurrentMapCacheManager fallback is inferred, not verified
  owner: topic B (classpath)
  confidence: medium
- id: UNC-F-003
  subject: Spring Session MongoDB activation
  detail: spring.session.store-type is not a bound key in Boot 3.4 metadata; the Mongo session repository is selected by classpath and a MongoOperations bean while MongoAutoConfiguration and MongoDataAutoConfiguration are excluded
  owner: topic C
  confidence: medium
- id: UNC-F-004
  subject: source/run.sh launcher
  detail: repository script that exec-launches java with an OpenTelemetry agent and a jar name different from the application name; the Dockerfile does not mention run.sh (boolean scan); container_build is disabled, so use at runtime is not inventoried
  confidence: low
- id: UNC-F-005
  subject: exact spring-data-mongodb patch under Boot 3.4.13
  detail: destroy-without-close behavior verified in cached 4.4.12 bytecode; Boot 3.4.13 manages a 4.4.x patch that is not cached
  confidence: medium
- id: UNC-F-006
  subject: consumer close ordering at JVM exit
  detail: loop threads are daemon threads; whether KafkaConsumer.close completes before JVM exit depends on timing after @PreDestroy (runtime behavior, not observable from code)
  confidence: low
```

## Items for Topic G

```yaml
topic_g_items:
- item: Readiness stays REFUSING_TRAFFIC until the two synchronous collection runners finish (framework order); the HTTP port is open from context refresh.
  evidence_refs:
  - EV-F-017
  - EV-F-018
- item: Kafka catch-up state is not connected to health or readiness; no HealthIndicator class exists in main Java.
  evidence_refs:
  - EV-F-011
- item: server.shutdown and spring.lifecycle.timeout-per-shutdown-phase are not declared; cached 3.4.x metadata defaults are graceful and 30s.
  evidence_refs:
  - EV-F-050
- item: stopConsumers only flips a flag; no wakeup, interrupt or join; loop threads are daemon threads.
  evidence_refs:
  - EV-F-004
- item: EXE-F-001 has no shutdown path and no Spring lifecycle; MongoClients are not closed by their factories.
  evidence_refs:
  - EV-F-015
  - EV-F-021
- item: Startup Mongo reads in constructors (mapping load) and runners run before readiness; a mapping-load failure leaves the process serving with zero mappings.
  evidence_refs:
  - EV-F-039
```

## Composer Notes

```yaml
composer_notes:
- No cron, fixed-rate or fixed-delay workload exists; repository_observed_interactions.scheduled_workloads holds the two continuous Kafka read loops and five startup one-shot tasks (SCHED-F-001 to SCHED-F-007).
- ShedLock is declared only (build dependency without usage); record it under Declared-Only Dependencies, not as a lock mechanism.
- 'The Kafka consumers are raw KafkaConsumer threads, not @KafkaListener containers: no autoStartup property, no group coordination (random group.id), no offset commits; topic D owns client properties.'
- Email reports are HTTP-triggered; report.email.enabled has no reader.
- Four in-memory cache families exist (Kafka deques, health-claims caches, Spring @Cacheable simple caches, token and mapping caches); all are per replica and none is region tagged.
- HTTP session state is configured for MongoDB (topic C confirms activation).
- Evidence ranges in EV-F-046 and EV-F-047 sit near email address literals in source; excerpting is not needed for these items and the addresses are not to be quoted.
```
