<!-- markdownlint-disable-file -->
# Topic F Research: Blob Storage, Async, Scheduling, Lifecycle, Regional Awareness, Local State (meitem-service)

Step 1 inventory topic F for `meitem-service` (assessed root `source/`, Spring Boot 3.3.4, Java 17). Discovery only. Every evidence range below was resolved from anchors and re-verified against raw file lines by script (symbol present in range, range at most 60 lines). Counts come from `os.walk` over `source/src/main/java` (comment-stripped for annotation and call counts) and `source/src/main/resources`, excluding `.git`, `build`, `.gradle`, `target`, `out`, `bin`. Secret values are not present in repository configuration (all `${VAR}` placeholders); only variable names are recorded.

## Scope and Basis

```yaml
topic_f_scope:
  topic: F
  subjects:
  - azure_blob_storage
  - async_and_executors
  - scheduling
  - lifecycle_startup_shutdown
  - regional_and_standby_awareness
  - local_in_memory_state
  assessed_root: source
  scan_basis:
    production_java_root: source/src/main/java
    production_java_files_walked: 1430
    resource_root: source/src/main/resources
    excluded_directories:
    - .git
    - build
    - .gradle
    - target
    - out
    - bin
    comment_handling: line and block comments stripped before annotation and call counting
    gitignore_note: workspace search honors source/.gitignore (hides *.properties, *.xml); counts and absence claims use os.walk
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
      - region: eastus
        role: disaster_recovery
        processing_state: standby
    target_deployment:
      operating_model: active_active
      traffic_model: multi_active
      regions:
      - westus2
      - westus
      artifact: same artifact across regions
    storage_blob_scope: in_scope
    storage_blob_rationale: Repository-owned Azure Blob Storage integration for item images and documents (azure-storage-blob)
    note: Approved intent is echoed for orientation only and is kept separate from repository observations below.
```

## Azure Blob Storage

The repository uses `com.azure:azure-storage-blob` 12.23.0 (EV-F-033). Two independent client construction paths exist: a singleton `BlobContainerClient` bean built from an endpoint URL with no credential object (EV-F-001, EV-F-002), and per-call `BlobServiceClient` construction from a connection string in `BlobUtil` and `DigitalAssetsServiceImpl` (EV-F-005, EV-F-006, EV-F-003). No `RequestRetryOptions`, `HttpClientOptions`, custom HTTP client, timeout, secondary endpoint, lease, or SAS generation call exists in production code; client-facing image URLs append a configured static read-only SAS token string (EV-F-021, EV-F-022, EV-F-025). Uploads use the SDK overloads without an overwrite flag; two services map `BLOB_ALREADY_EXISTS` to a failed status (EV-F-012, EV-F-017). Blob writes and Mongo metadata writes are separate steps without a shared transaction (EV-F-007, EV-F-013, EV-F-031).

```yaml
storage_blob_inventory:
  registry_service_key: storage-blob
  approved_scope: in_scope
  sdk:
    artifact: com.azure:azure-storage-blob
    version: 12.23.0
    evidence_refs:
    - EV-F-033
    other_azure_sdk_usage: azure-core Response and Context types only; no azure-identity credential types (count azure_identity_credentials=0)
    other_azure_sdk_evidence_refs:
    - EV-F-034
  client_constructions:
  - id: BLOB-CLI-F-001
    location: configuration/BlobConfiguration.blobStorageContainerClient
    lifecycle: singleton Spring bean (BlobContainerClient)
    builder_call: new BlobServiceClientBuilder().endpoint(blobStorageUrl).buildClient()
    credential: none passed to builder; any SAS must be embedded in the IMAGE_CONTAINER_URL value (unresolved, UNC-F-001)
    endpoint_config:
      key: blobStorageUrl
      env: IMAGE_CONTAINER_URL
    container_config:
      key: blobContainer
      env: IMAGE_CONTAINER_NAME
    retry_options: not configured in code (SDK defaults apply)
    http_client: not configured in code (SDK default HTTP client)
    timeouts: not configured in code
    consumers:
    - DistributionSpreadsheetService
    - IngredientAttributesFilesService
    - ItemImageFileServiceImpl
    - ItemImageServiceImpl
    - SellingAttributesTabClear
    - PrintingService
    - IngredientsServiceImpl
    evidence_refs:
    - EV-F-001
    - EV-F-002
  - id: BLOB-CLI-F-002
    location: utils/BlobUtil.getBlobContainerClient
    lifecycle: new BlobServiceClient per method call (component method)
    builder_call: new BlobServiceClientBuilder().connectionString(storageConnectionString).buildClient()
    credential: connection string (AZURE_STORAGE_CONNECTION_STRING); account-name/account-key also injected but unused by the method
    container_config:
      key: azure.storage.blob-container-name
      env: AZURE_BLOB_CONTAINER_NAME
    retry_options: not configured
    http_client: not configured
    timeouts: not configured
    consumers:
    - FileServiceImplV3.downloadFileFromBlob
    - FileServiceImplV4.downloadFileFromBlob
    - FileValidation (DSD bulk upload archive)
    - FileServiceImpl (field injection)
    evidence_refs:
    - EV-F-005
    - EV-F-003
    - EV-F-029
    - EV-F-030
    - EV-F-031
  - id: BLOB-CLI-F-003
    location: service/digitalassets/impl/DigitalAssetsServiceImpl.getBlobContainerClient
    lifecycle: new BlobServiceClient per method call (service method)
    builder_call: new BlobServiceClientBuilder().connectionString(storageConnectionString).buildClient()
    credential: connection string (AZURE_STORAGE_CONNECTION_STRING)
    container_config:
      key: azure.storage.blob-container-name
      env: AZURE_BLOB_CONTAINER_NAME
    retry_options: not configured
    http_client: not configured
    timeouts: not configured
    evidence_refs:
    - EV-F-006
  construction_count_new_BlobServiceClientBuilder: 3
  regional_endpoint:
    endpoint_keys:
    - blobStorageUrl (IMAGE_CONTAINER_URL)
    - azure.storage.connection-string (AZURE_STORAGE_CONNECTION_STRING)
    single_endpoint_per_path: true
    secondary_or_ra_grs_endpoint_in_code_or_config: false
    scan_count_secondary_endpoint_tokens: 0
    same_account_for_both_paths: unresolved (UNC-F-002)
    evidence_refs:
    - EV-F-002
    - EV-F-003
  configured_tokens:
  - key: sasToken
    env: IMAGE_VIEW_SAS_TOKEN
    use: injected into ItemImageFileServiceImpl, ItemImageServiceImpl, ItemImageMetaDataServiceImpl; referenced only in commented code
    evidence_refs:
    - EV-F-002
    - EV-F-020
    - EV-F-021
  - key: readonlySasToken
    env: IMAGE_READ_ONLY_SAS_TOKEN
    use: appended as '?<token>' to stored blob URLs returned to API clients and sent to DCAT
    evidence_refs:
    - EV-F-004
    - EV-F-021
    - EV-F-022
    - EV-F-025
  - key: adamUrl
    env: ADAM_IMAGE_URL
    use: external image URL base (not a blob client)
    evidence_refs:
    - EV-F-004
  sas_generation_in_code:
    present: false
    scan_count: 0
  retry_and_client_options_in_code:
    present: false
    scan_count: 0
  lease_usage:
    present: false
    scan_count: 0
  operation_call_counts_main_java:
    upload: 10
    delete_or_deleteIfExists: 9
    exists: 16
    listBlobs_or_listBlobsByHierarchy: 9
    download_or_openInputStream: 5
    setHttpHeaders: 3
    count_note: regex counts over comment-stripped production Java; the upload, delete, list, download and setHttpHeaders site lists in scan_counts_F were reviewed and every site is a blob client call; exists() may also match non-blob calls
  operations_by_business_area:
  - area: digital_assets
    class: DigitalAssetsServiceImpl
    client: BLOB-CLI-F-003
    operations:
    - exists+upload(InputStream,length) when absent
    - delete()
    - exists+openInputStream into byte array + Base64
    blob_naming: <fileLocation>/<itemId>/<fileName> (deterministic from request)
    overwrite_semantics: existing blob kept; upload skipped (check-then-act)
    metadata_store: Mongo via DigitalAssetsMongoService after blob step
    error_handling: IOException on read mapped to DigitalAssetsMetaDataException; delete not wrapped
    evidence_refs:
    - EV-F-007
    - EV-F-008
    - EV-F-009
    - EV-F-010
  - area: distribution_spreadsheet_documents
    class: DistributionSpreadsheetService
    client: BLOB-CLI-F-001
    operations:
    - listBlobsByHierarchy (UPC folder lookup)
    - upload(InputStream,length)
    - openInputStream (streamed to caller)
    - exists+delete
    - listBlobs(options,null) section purge
    blob_naming: <itemId>-<upc>/DistributionSpreadsheet/<section>/<originalFilename>
    overwrite_semantics: SDK upload without overwrite flag; BLOB_ALREADY_EXISTS reported as failed upload
    metadata_store: Mongo metadata delete-then-save after upload; purge deletes blobs before metadata
    evidence_refs:
    - EV-F-012
    - EV-F-013
    - EV-F-014
    - EV-F-015
  - area: ingredient_attribute_documents
    class: IngredientAttributesFilesService / IngredientsServiceImpl
    client: BLOB-CLI-F-001
    operations:
    - listBlobsByHierarchy
    - upload(InputStream,length)
    - openInputStream
    - exists+delete
    - listBlobs(prefix,null) item purge
    blob_naming: <itemId>-<upc>/ingredientattributes/<section>/<originalFilename>
    overwrite_semantics: SDK upload without overwrite flag; BLOB_ALREADY_EXISTS reported as failed upload
    metadata_store: Mongo metadata save after upload; item purge deletes Mongo transient ingredients, then blobs, then metadata
    evidence_refs:
    - EV-F-016
    - EV-F-017
    - EV-F-032
  - area: item_images
    class: ItemImageFileServiceImpl / ItemImageServiceImpl / SellingAttributesTabClear
    client: BLOB-CLI-F-001
    operations:
    - upload(InputStream,length)
    - exists
    - setHttpHeaders(contentType)
    - deleteIfExistsWithResponse(INCLUDE snapshots, null, null, Context.NONE)
    - delete()
    blob_naming: 'legacy: <upc>_<originalFilename>; V3/V4: time-based UUID (+extension)'
    overwrite_semantics: SDK upload without overwrite flag; UUID names make each request a new blob
    sas_url_generation: stored blob URL + '?' + readonlySasToken for VENDOR/GENAI images and DCAT image paths
    metadata_store: Mongo image metadata saved after uploads (saveAll after loop in V3 bulk path)
    error_handling: IOException mapped to ItemImageUploadFailedException; BlobStorageException not caught on the legacy path; delete exceptions logged and swallowed
    evidence_refs:
    - EV-F-018
    - EV-F-019
    - EV-F-020
    - EV-F-021
    - EV-F-022
    - EV-F-023
    - EV-F-024
    - EV-F-025
    - EV-F-026
  - area: reports_and_templates
    class: PrintingService / FileServiceImplV3 / FileServiceImplV4 / FileValidation
    client: BLOB-CLI-F-001 (reports) and BLOB-CLI-F-002 (invalid-GTIN downloads, DSD archive)
    operations:
    - upload(InputStream) report files
    - download(OutputStream) into byte array
    - upload(InputStream) DSD bulk file archive
    blob_naming: 'reports: ToDoListReport_/ManageItemListReport_<yyyy-MM-dd_HH:mm:ss>; DSD archive: original upload filename'
    overwrite_semantics: SDK upload without overwrite flag
    templates_note: bulk-upload Excel templates are classpath resources (meitem.template.*), not blobs
    evidence_refs:
    - EV-F-027
    - EV-F-028
    - EV-F-029
    - EV-F-030
    - EV-F-031
  memory_behavior:
    full_in_memory_reads:
    - DigitalAssetsServiceImpl.getDigitalAsset
    - FileServiceImplV3.downloadFileFromBlob
    - FileServiceImplV4.downloadFileFromBlob
    streamed_reads:
    - DistributionSpreadsheetService.downloadDistributionSpreadsheetFile
    - IngredientAttributesFilesService download
    multipart_limits_context: spring.servlet.multipart max-file-size ${GLOBAL_MAX_FILE_SIZE:100MB}, max-request-size ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB} (topic B owns configuration detail)
    evidence_refs:
    - EV-F-009
    - EV-F-029
    - EV-F-014
  sdk_default_behavior_note:
    statement: With no RequestRetryOptions or HttpClientOptions, the azure-storage-blob 12.x documented defaults apply (exponential retry, 4 tries, no per-try timeout bound by default, default Netty-based HTTP client from azure-core-http-netty).
    confidence: medium
    basis: SDK documentation knowledge; the 12.23.0 jar is not present in the local Maven cache for byte verification
    uncertainty_ref: UNC-F-003
  health_participation:
    blob_health_indicator_in_code: false
    health_indicator_impl_count_main_java: 0
    note: topic G owns health detail
  pod_local_storage:
    local_file_write_calls_main_java: 0
    statement: no production code writes uploaded content to pod-local files; content flows from MultipartFile streams to Blob Storage
```

### Direct Outbound Dependencies (Blob)

```yaml
direct_outbound_dependencies_F:
- id: DOD-F-001
  dependency: Azure Blob Storage (container via IMAGE_CONTAINER_URL / IMAGE_CONTAINER_NAME)
  registry_service_key: storage-blob
  classification: confirmed
  activation_signal: production_code_evidence
  client: BLOB-CLI-F-001 singleton BlobContainerClient bean
  protocol: HTTPS REST via azure-storage-blob SDK (synchronous client)
  call_style: blocking calls on request threads, @Async executor threads (reports) and bulk paths
  configured_retry_timeout: none in code (SDK defaults)
  regional_endpoint_selection: single endpoint value from environment; no region-specific selection in code
  evidence_refs:
  - EV-F-001
  - EV-F-002
  - EV-F-012
  - EV-F-018
  - EV-F-023
- id: DOD-F-002
  dependency: Azure Blob Storage (account via AZURE_STORAGE_CONNECTION_STRING, container AZURE_BLOB_CONTAINER_NAME)
  registry_service_key: storage-blob
  classification: confirmed
  activation_signal: production_code_evidence
  client: BLOB-CLI-F-002 and BLOB-CLI-F-003 per-call clients
  protocol: HTTPS REST via azure-storage-blob SDK
  call_style: blocking calls on request threads
  configured_retry_timeout: none in code (SDK defaults)
  regional_endpoint_selection: connection string from environment; no region-specific selection in code
  evidence_refs:
  - EV-F-003
  - EV-F-005
  - EV-F-006
  - EV-F-029
  - EV-F-031
- id: DOD-F-003
  dependency: Image consumers outside the service receiving blob URLs with the read-only SAS token (API clients, DCAT partner request)
  registry_service_key: storage-blob
  classification: confirmed
  activation_signal: production_code_evidence
  client: string concatenation of stored URL and configured token
  evidence_refs:
  - EV-F-021
  - EV-F-022
  - EV-F-025
```

## Async Execution and Executors

`@EnableAsync` is declared on the application class and on `AsyncConfig` (EV-F-040, EV-F-041). The default `@Async` executor comes from `AsyncConfigurer.getAsyncExecutor()` and is created inside that method rather than declared as a bean, with no rejection policy and no shutdown wait settings (EV-F-041, EV-F-042). A separate named `threadPoolExecutor` bean waits up to 600 s for tasks on shutdown and has an unbounded queue (EV-F-043); its only `@Async` users have no production caller (EV-F-028). A static fixed pool of 8 threads in `ManageItemListService` is never shut down (EV-F-044). Several request paths use `CompletableFuture.supplyAsync` without an executor (JVM common pool) and `join()` without a timeout (EV-F-046, EV-F-047, EV-F-048). Some `@Async` methods are called from inside their own class and therefore run synchronously (EV-F-055, EV-F-062, EV-F-064).

```yaml
async_executor_inventory:
  enable_async:
    count: 2
    evidence_refs:
    - EV-F-040
    - EV-F-041
  executors:
  - id: EXE-F-001
    name: AsyncConfig default @Async executor
    type: ThreadPoolTaskExecutor
    bean: false
    created_in: AsyncConfig.getAsyncExecutor()
    core_pool_size: ${ASYNC_CORE_POOL_SIZE:5}
    max_pool_size: ${ASYNC_MAX_POOL_SIZE:20}
    queue_capacity: ${ASYNC_QUEUE_CAPACITY:25}
    thread_name_prefix: Async Executor -
    rejection_policy: not set (ThreadPoolTaskExecutor default AbortPolicy)
    wait_for_tasks_on_shutdown: not set (default false)
    await_termination_seconds: not set
    lifecycle_management: not registered as a bean, so the application context does not destroy or drain it on shutdown (confidence medium)
    uncaught_exception_handler: logs void @Async exceptions
    evidence_refs:
    - EV-F-041
    - EV-F-042
  - id: EXE-F-002
    name: threadPoolExecutor
    type: ThreadPoolTaskExecutor
    bean: true
    core_pool_size: 10
    max_pool_size: 1000
    queue_capacity: not set (default Integer.MAX_VALUE, so pool stays at core size)
    keep_alive_seconds: 120
    thread_name_prefix: Report-task-
    wait_for_tasks_on_shutdown: true
    await_termination_seconds: 600
    users: PrintingService @Async methods (no production caller found)
    evidence_refs:
    - EV-F-043
    - EV-F-028
  - id: EXE-F-003
    name: ManageItemListService.manageItemListExecutor
    type: Executors.newFixedThreadPool(8)
    bean: false
    static: true
    shutdown: never shut down (executor_shutdown_calls in production code = 0)
    users: two parallel Mongo batch lookups per item-list request, joined without timeout
    evidence_refs:
    - EV-F-044
    - EV-F-045
  - id: EXE-F-004
    name: MongoConfigStream change-stream executor
    type: Executors.newSingleThreadExecutor()
    bean: false
    shutdown: not shut down in code; container lifecycle managed by Spring as a bean
    users: DefaultMessageListenerContainer for collection attribute
    evidence_refs:
    - EV-F-050
  - id: EXE-F-005
    name: JVM common ForkJoinPool
    type: implicit
    bean: false
    users: supplyAsync without executor (10 sites) and parallel streams (31 sites)
    evidence_refs:
    - EV-F-046
    - EV-F-047
    - EV-F-048
    - EV-F-060
  async_methods:
  - class: BulkItemUploadAsyncProcessorImpl
    method: processItemsAsync
    return: void
    executor: default (AsyncConfig)
    invocation: via proxy from BulkItemUploadServiceImpl
    work: long-running bulk item processing loop
    evidence_refs:
    - EV-F-051
    - EV-F-054
  - class: ItemAuditLogServiceImpl
    method: doItemAuditLog
    return: void
    executor: default (AsyncConfig)
    invocation: via proxy from controller aspects
    work: audit log Mongo write
    evidence_refs:
    - EV-F-057
  - class: WorkflowServiceClient
    method: updateItemLifecycleStatus
    return: void
    executor: default (AsyncConfig)
    invocation: via proxy from SyncTransientWorkflowService
    work: workflow service PUT
    evidence_refs:
    - EV-F-058
  - class: ItemEventServiceImpl
    method: sendEmailForSingleItem
    return: void
    executor: default (AsyncConfig) when proxied
    invocation: self-invocation inside the class (runs synchronously)
    work: batch email POST with block()
    evidence_refs:
    - EV-F-055
    - EV-F-056
  - class: CreateItemAsyncProxyService / CreateItemV3AsyncProxyService
    method: saveItem and 9 query builders each
    return: CompletableFuture
    executor: default (AsyncConfig)
    invocation: via proxy from create-item transaction services
    work: item creation and Db2 query preparation
    evidence_refs:
    - EV-F-061
  - class: AsyncTodoListPopulationServiceImpl
    method: getItems, updateCreatedAndUpdatedTime
    return: CompletableFuture
    executor: default (AsyncConfig), then nested supplyAsync on common pool
    invocation: via proxy from ToDoNewMongoServiceImpl / ItemSpotlightDashboardServiceImpl
    work: Mongo reads
    evidence_refs:
    - EV-F-048
    - EV-F-049
  - class: ItemDB2ServiceImpl
    method: getTransientItemList, getItemList
    return: CompletableFuture
    executor: none effective
    invocation: self-invocation (runs synchronously)
    work: Mongo/Db2 reads
    evidence_refs:
    - EV-F-062
    - EV-F-063
  - class: ViewListServiceImpl
    method: getItemListAndCountMap
    return: Map
    executor: none effective
    invocation: self-invocation (runs synchronously)
    work: Mongo aggregation
    evidence_refs:
    - EV-F-064
    - EV-F-065
  - class: PrintingService
    method: generateReportToDoInThread, generateReportManageItemList
    return: void
    executor: threadPoolExecutor bean
    invocation: no production caller found by call-site scan
    work: report build and blob upload
    evidence_refs:
    - EV-F-028
    - EV-F-027
  - class: VendorAsyncService / VendorV3AsyncService / OptivaIntegrationServiceImpl / ItemMongoServiceImpl
    method: saveCICCreateItem; publishKafkaMessageForOptivaIntegration; getTransientItemList/getItemList
    return: mixed
    executor: default (AsyncConfig)
    invocation: proxy calls from other beans; ItemMongoServiceImpl list methods are also self-invoked
    work: item creation, Kafka publish, Mongo reads
    evidence_refs:
    - EV-F-061
  completable_future_sites:
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:87
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:90
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:93
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:96
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:99
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java:102
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:249
    call: supplyAsync
    explicit_executor_argument: true
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:252
    call: supplyAsync
    explicit_executor_argument: true
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:305
    call: supplyAsync
    explicit_executor_argument: true
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:308
    call: supplyAsync
    explicit_executor_argument: true
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java:110
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java:369
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java:1288
    call: supplyAsync
    explicit_executor_argument: false
  - site: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java:1294
    call: supplyAsync
    explicit_executor_argument: false
  reactor:
    subscribe_fire_and_forget_count: 1
    block_call_count: 32
    schedulers_usage_count: 0
    evidence_refs:
    - EV-F-059
    - EV-F-056
  framework_defaults_note: A TaskExecutor bean (threadPoolExecutor) exists, so Spring Boot's applicationTaskExecutor auto-configuration backs off (confidence medium); no spring.task.* keys are configured (count 0).
  counts:
    async_annotation_active: 36
    async_annotation_with_named_executor: 2
    commented_async_annotations: 2
    supply_or_run_async_calls: 14
    supply_or_run_async_with_executor: 4
    supply_or_run_async_without_executor: 10
    then_async_calls: 0
    parallel_stream_calls: 31
    executors_factory_calls: 2
    new_thread: 0
    executor_shutdown_calls: 0
    thread_pool_task_executor_new: 2
    async_configurer_impl: 1
```

## Scheduling and Background Workloads

`@EnableScheduling` is active (EV-F-040). Three `@Scheduled` methods exist: two stale item-lock release jobs driven by `ITEM_LOCK_SCHDLR_CRON` (EV-F-070, EV-F-075) and an attribute status promotion job on a literal 8-minute cron (EV-F-076). A MongoDB change-stream listener on collection `attribute` starts automatically on every instance and calls the same attribute promotion logic per event (EV-F-050, EV-F-077). No ShedLock, leader election, distributed lock, region-role property, profile gate, or feature flag guards any of them (distributed_lock_libs count 0, active-role or standby configuration keys 0). No `TaskScheduler` bean or `spring.task.scheduling` key exists, so the Spring Boot auto-configured scheduler applies (confidence medium, UNC-F-007).

```yaml
scheduled_workloads:
- id: SCHED-F-001
  kind: scheduled_job
  class: ItemLockServiceImpl
  method: removeStaleLock
  trigger: cron ${item.lock.cron-expression} (env ITEM_LOCK_SCHDLR_CRON, no default)
  data_mutated: 'transient item documents via ItemTransientRepository: lock set to null for lock.lockDate < now - ITEM_LOCK_TIMEOUT minutes'
  write_pattern: query stale list, then repository save(item) per document (full-document save, not a conditional update)
  coordination: none (no distributed lock, no leader election, no role or region gate)
  executes_on: every running instance in every region where the artifact runs
  evidence_refs:
  - EV-F-070
  - EV-F-073
  - EV-F-075
- id: SCHED-F-002
  kind: scheduled_job
  class: ItemLockServiceImpl
  method: removeStaleLockForCicCreated
  trigger: cron ${item.lock.cron-expression}
  data_mutated: 'item overview documents via CreateItemOverviewRepository: lock set to null when stale'
  write_pattern: query stale list, then save(item) per document
  coordination: none
  executes_on: every running instance in every region where the artifact runs
  evidence_refs:
  - EV-F-070
  - EV-F-074
  - EV-F-075
- id: SCHED-F-003
  kind: scheduled_job
  class: AttributeServiceImpl
  method: updateAttributeStatus()
  trigger: cron literal '0 0/8 * * * *' (every 8 minutes)
  data_mutated: 'attribute documents: status SCHD -> ACTV where effectiveDate <= now'
  write_pattern: single conditional updateMulti (re-running converges to the same state)
  coordination: none
  executes_on: every running instance in every region where the artifact runs
  evidence_refs:
  - EV-F-076
- id: SCHED-F-004
  kind: mongo_change_stream_listener
  class: MongoConfigStream / DocumnetMessageListener
  method: onMessage
  trigger: change events on collection attribute (insert/update/replace), autoStartup true
  data_mutated: attribute documents via updateAttributeStatus(attributeId) on qualifying events
  write_pattern: conditional updateMulti per event
  coordination: none; each instance opens its own change stream and receives every event; no resume token persistence (events during downtime are not replayed by this code)
  executes_on: every running instance in every region where the artifact runs
  evidence_refs:
  - EV-F-050
  - EV-F-077
- id: SCHED-F-005
  kind: in_process_async_job
  class: BulkItemUploadAsyncProcessorImpl
  method: processItemsAsync
  trigger: HTTP bulk submit request (BulkItemUploadServiceImpl)
  data_mutated: per-item creation through BulkItemProcessingService; final error count via BulkUploadCountService
  write_pattern: sequential loop with in-thread retries; no persisted claim/checkpoint in this class
  coordination: runs only on the receiving pod; no cross-instance ownership record
  executes_on: the instance that received the request
  evidence_refs:
  - EV-F-051
  - EV-F-052
  - EV-F-053
  - EV-F-054
- id: SCHED-F-006
  kind: kafka_listener
  class: BulkItemUploadConsumerImpl
  method: consumeBulkItemMessages
  trigger: Kafka topic ${meitem.kafka.producer.bulkitemupload.topic}
  activation: bean and config exist only when meitem.kafka.consumer.auto.start=true; the key is commented out in application.yml, so not active under repository configuration (deployment value unresolved, UNC-F-006)
  coordination: Kafka consumer group when active (topic D owns detail)
  evidence_refs:
  - EV-F-089
  - EV-F-090
  - EV-F-091
scheduler_infrastructure:
  enable_scheduling_count: 1
  scheduled_annotation_count: 3
  task_scheduler_types_in_code: 0
  distributed_lock_library_tokens: 0
  spring_task_scheduling_keys: 0
  assumed_scheduler: Spring Boot auto-configured ThreadPoolTaskScheduler, single thread by default (confidence medium)
```

### Multi-Instance Execution Matrix

Rows describe where each background or startup activity runs according to repository code. Region applicability combines code (no gating) with approved intent: under the approved target (active_active, both regions processing) every row runs in both regions; under the current source model the eastus standby runs them only if pods are running there (deployment fact, UNC-F-009).

```yaml
multi_instance_execution_matrix:
- workload: SCHED-F-001 removeStaleLock
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: none found
  shared_state_touched: Mongo transient item lock field
  evidence_refs:
  - EV-F-070
- workload: SCHED-F-002 removeStaleLockForCicCreated
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: none found
  shared_state_touched: Mongo item overview lock field
  evidence_refs:
  - EV-F-070
- workload: SCHED-F-003 attribute status promotion cron
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: none found
  shared_state_touched: Mongo attribute status
  evidence_refs:
  - EV-F-076
- workload: SCHED-F-004 attribute change-stream listener
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: isAutoStartup() hard-coded true
  shared_state_touched: Mongo attribute status
  evidence_refs:
  - EV-F-050
  - EV-F-077
- workload: SCHED-F-005 bulk upload async processing
  every_instance: false
  every_region_where_deployed: the region whose pod received the request
  gating_evidence: request-routed; no ownership record
  shared_state_touched: Mongo item/bulk-upload documents and downstream calls
  evidence_refs:
  - EV-F-051
  - EV-F-054
- workload: SCHED-F-006 bulk upload Kafka listener
  every_instance: only when meitem.kafka.consumer.auto.start=true
  every_region_where_deployed: same condition
  gating_evidence: '@ConditionalOnProperty and autoStartup property (not region-aware)'
  shared_state_touched: Mongo item documents (topic D)
  evidence_refs:
  - EV-F-089
  - EV-F-090
  - EV-F-091
- workload: STARTUP DB2HealthCheck CommandLineRunner
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: none
  shared_state_touched: none (connection probe, failure logged)
  evidence_refs:
  - EV-F-080
- workload: STARTUP Liquibase Mongo connection beans
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: '@Profile("!test") only'
  shared_state_touched: none at startup (update/rollback disabled)
  evidence_refs:
  - EV-F-081
  - EV-F-082
- workload: Togglz feature state
  every_instance: true
  every_region_where_deployed: true
  gating_evidence: n/a
  shared_state_touched: Mongo feature-toggle collection (shared durable flags)
  evidence_refs:
  - EV-F-095
```

## Lifecycle: Startup and Shutdown

Startup work is limited to configuration parsing in `@PostConstruct` methods, one `CommandLineRunner` that probes Db2 and swallows failures (EV-F-080), and Liquibase beans that open a MongoDB connection during context creation outside the test profile (EV-F-081); Liquibase update/rollback is disabled (EV-F-082). There is no `@PreDestroy`, `DisposableBean`, `SmartLifecycle` implementation, `ApplicationListener`/`@EventListener`, or JVM shutdown hook in production code, and no `server.shutdown` key in resource configuration (EV-F-092). Long-running in-process work (bulk upload loop, @Async audit writes, change-stream thread, static fixed pool) has no drain or checkpoint tied to shutdown (EV-F-041, EV-F-044, EV-F-051, EV-F-052).

```yaml
lifecycle_inventory:
  startup_hooks:
  - id: LC-F-001
    type: CommandLineRunner
    class: DB2HealthCheck
    work: open and close one Db2 connection, log result
    failure_effect: exception caught and logged; startup continues
    evidence_refs:
    - EV-F-080
  - id: LC-F-002
    type: '@Bean creation'
    class: LiquibaseConfig.database/liquibase
    work: MongoConnection.open with liquibase credentials (profile !test)
    failure_effect: DatabaseException propagates; context startup fails
    evidence_refs:
    - EV-F-081
  - id: LC-F-003
    type: '@PostConstruct (commented)'
    class: LiquibaseService.liquibaseUpdate
    work: GitHub workflow lookup and Liquibase update/rollback
    failure_effect: not executed
    evidence_refs:
    - EV-F-082
  - id: LC-F-004
    type: '@PostConstruct'
    class: LatencyPerformanceMonitorConfig.init
    work: Class.forName over loggable class names
    failure_effect: RuntimeException on unknown class; startup fails
    evidence_refs:
    - EV-F-083
  - id: LC-F-005
    type: '@PostConstruct'
    class: WorkflowServiceClient.init
    work: build shared HttpHeaders
    failure_effect: none expected
    evidence_refs:
    - EV-F-084
  - id: LC-F-006
    type: '@PostConstruct'
    class: DistributionSpreadsheetService / IngredientAttributesFilesService / IngredientsServiceImpl
    work: split configured lists into sets
    failure_effect: NullPointerException if the property were absent (all have defaults in application.yml)
    evidence_refs:
    - EV-F-085
    - EV-F-094
    - EV-F-093
  - id: LC-F-007
    type: '@PostConstruct'
    class: FileServiceImpl.init
    work: classpath template path map
    failure_effect: none expected
    evidence_refs:
    - EV-F-086
  - id: LC-F-008
    type: '@PostConstruct'
    class: GtinValidationImpl.init
    work: setter back-reference into ItemServiceImpl
    failure_effect: none expected
    evidence_refs:
    - EV-F-087
  - id: LC-F-009
    type: auto-start container
    class: MongoConfigStream.messageListenerContainer
    work: opens Mongo change stream on collection attribute
    failure_effect: not determined from code (container start behavior)
    evidence_refs:
    - EV-F-050
  - id: LC-F-010
    type: '@Bean creation'
    class: BlobConfiguration.blobStorageContainerClient
    work: builds client object only (no network call at build time)
    failure_effect: none expected at startup
    evidence_refs:
    - EV-F-001
  startup_required_placeholders_from_topic_F_keys:
  - IMAGE_CONTAINER_URL
  - IMAGE_CONTAINER_NAME
  - IMAGE_VIEW_SAS_TOKEN
  - IMAGE_READ_ONLY_SAS_TOKEN
  - ADAM_IMAGE_URL
  - AZURE_STORAGE_CONNECTION_STRING
  - AZURE_BLOB_CONTAINER_NAME
  - AZURE_ACCOUNT_NAME
  - AZURE_ACCOUNT_KEY
  - ITEM_LOCK_TIMEOUT
  - ITEM_LOCK_SCHDLR_CRON
  startup_required_placeholders_note: placeholders without defaults that are bound by @Value in topic F classes; an unresolved placeholder fails context startup (Spring default)
  listeners_package:
    files: 1
    class: AttributeListener
    handles: Mongo BeforeConvertEvent<AttributeModel>, delegates to super only
    evidence_refs:
    - EV-F-088
  shutdown_hooks:
    pre_destroy: 0
    disposable_bean: 0
    smart_lifecycle_or_lifecycle_impl: 0
    application_listener_or_event_listener: 0
    lifecycle_event_types_referenced: 0
    jvm_shutdown_hooks: 0
    server_shutdown_config_hits: 0
    timeout_per_shutdown_phase_hits: 0
    framework_default_note: Spring Boot 3.3 default server.shutdown is immediate when unset (confidence medium; Boot 3.4 changed the default)
    evidence_refs:
    - EV-F-092
  in_flight_work_on_shutdown:
  - work: bulk upload loop (SCHED-F-005)
    executor: EXE-F-001
    observed_behavior: loop checks the interrupt flag between items; executor is not context-managed, so no drain; no checkpoint or resume record
    evidence_refs:
    - EV-F-051
    - EV-F-052
    - EV-F-041
  - work: '@Async audit logs, workflow lifecycle sync, create-item proxies'
    executor: EXE-F-001
    observed_behavior: queued tasks live only in executor memory (queue up to 25 by default)
    evidence_refs:
    - EV-F-057
    - EV-F-058
    - EV-F-042
  - work: report generation
    executor: EXE-F-002
    observed_behavior: bean waits up to 600 s for tasks on context close
    evidence_refs:
    - EV-F-043
  - work: item list parallel lookups
    executor: EXE-F-003
    observed_behavior: static pool never shut down
    evidence_refs:
    - EV-F-044
  - work: Reactor subscribe() spreadsheet info PUT
    executor: Reactor Netty
    observed_behavior: fire-and-forget; caller does not await completion
    evidence_refs:
    - EV-F-059
  counts:
    post_construct_active: 7
    commented_post_construct: 1
    command_line_runner: 2
    application_runner: 0
    application_listener_or_event_listener: 0
    lifecycle_events: 0
    smart_lifecycle_impl: 0
    disposable_bean_impl: 0
    pre_destroy: 0
    shutdown_hooks: 0
    mongo_change_stream: 2
  count_note: 'token occurrences: command_line_runner counts the import and implements lines of the single class DB2HealthCheck; mongo_change_stream counts the import and the ChangeStreamRequest builder use in MongoConfigStream'
```

## Regional and Standby Awareness

Production code reads no region, zone, active-role, or standby property and performs no region-specific endpoint selection or local-region affinity. The only DR-related configuration is the static `drcategory: dr2` literal in metrics tags and info (EV-F-100, EV-F-101); the only region/zone token in production Java is a time-zone comment (EV-F-102). Region names appear only in disabled-domain files (deployment workflows and APIM folders), recorded as presence only.

```yaml
regional_awareness_inventory:
  region_tokens_in_production_java: 1
  region_token_sites:
  - source/src/main/java/com/albertsons/meitem/utils/ItemImageMetaUtils.java:134
  region_or_zone_config_keys: 0
  drcategory_config_hits:
  - source/src/main/resources/application.yml:37
  - source/src/main/resources/application.yml:58
  active_role_or_standby_config_keys: 0
  region_specific_endpoint_selection: false
  local_region_affinity_in_code: false
  region_tag_in_metrics: false
  owning_region_field_usage: none found in production Java
  disabled_domain_presence_only:
  - source/.github/workflows (region-named cluster credential references; cicd_pipeline disabled)
  - source/apim/azure/east-us and source/apim/azure/west-us folders (deployment_configuration disabled)
  evidence_refs:
  - EV-F-100
  - EV-F-101
  - EV-F-102
```

## Local and In-Memory State

No Spring cache abstraction, Guava/Caffeine cache, or HTTP session usage exists in production code. In-memory state consists of a request-scoped ThreadLocal context (EV-F-110, EV-F-111), several singletons that keep per-request data in mutable instance fields shared across concurrent requests (EV-F-011, EV-F-016, EV-F-112, EV-F-113, EV-F-114, EV-F-115, EV-F-116, EV-F-086, EV-F-119), executor queues (EXE-F-001..005), and configuration-derived read-only maps (EV-F-117). Item edit locks are durable Mongo state, not in-memory (EV-F-071, EV-F-072). Bulk upload progress is held in local variables of the running loop (EV-F-051).

```yaml
local_state_inventory:
  caches:
    spring_cache_or_cache_libraries: 0
    note: guava is on the classpath but no CacheBuilder/LoadingCache usage in production code
  http_session:
    usage_count: 0
  thread_locals:
    count: 1
    items:
    - class: LoggingInterceptor
      field: requestContextThreadLocal
      content: traceId, authRole, vendorId, vendorNumbers, itemId, userName
      cleanup: remove() in postHandle only
      static_accessor: RequestContextManager.loggingInterceptor (public static)
      evidence_refs:
      - EV-F-110
      - EV-F-111
    mdc_calls: 0
  synchronization:
    synchronized_sites: 4
    jdk_lock_types: 0
    note: all synchronized blocks lock the ThreadLocal holder object in LoggingInterceptor
    evidence_refs:
    - EV-F-110
  singleton_mutable_instance_state:
  - class: DistributionSpreadsheetService
    field: listFilesResponse (ArrayList)
    usage: cleared, filled and returned per upload request
    evidence_refs:
    - EV-F-011
  - class: IngredientAttributesFilesService
    field: listFilesResponse (ArrayList)
    usage: cleared, filled and returned per upload request
    evidence_refs:
    - EV-F-016
  - class: NotifyItemActionsServiceImpl
    field: smic, email, cic, groupDescription, categoryDescription, itemName, userName, vendorName, gtin
    usage: assigned per email request
    evidence_refs:
    - EV-F-112
    - EV-F-113
  - class: InternalserviceImpl
    field: CICToROGsMappingForDistributions, rogToDivisionMapping (HashMap)
    usage: reassigned and filled per call
    evidence_refs:
    - EV-F-114
    - EV-F-115
  - class: AuthRoleHeaderValidationAspect
    field: authRole (String)
    usage: assigned per advised call
    evidence_refs:
    - EV-F-116
  - class: FileServiceImpl
    field: totalCount (Long)
    usage: exposed by getTotalCount (controller callers commented out)
    evidence_refs:
    - EV-F-086
    - EV-F-119
  static_mutable_state:
  - class: ManageItemListService
    field: manageItemListExecutor (static final ExecutorService)
    evidence_refs:
    - EV-F-044
  - class: RequestContextManager
    field: loggingInterceptor (public static, non-final)
    evidence_refs:
    - EV-F-111
  - class: GdsnUtil
    field: algorithm (public static, non-final String)
    evidence_refs:
    - EV-F-118
  configuration_derived_read_only_state:
  - class: ItemAuditLogControllerAspect
    field: spiApiConsumersHashMap
    evidence_refs:
    - EV-F-117
  - class: WorkflowServiceClient
    field: headers (HttpHeaders built in @PostConstruct)
    evidence_refs:
    - EV-F-084
  durable_coordination_state:
  - item: item edit lock (lock.lockedBy/lockDate on Mongo documents)
    acquire_pattern: read, in-memory check, save
    release_pattern: user delete or scheduled stale release
    evidence_refs:
    - EV-F-071
    - EV-F-072
    - EV-F-070
  - item: feature toggles (Togglz MongoStateRepository)
    evidence_refs:
    - EV-F-095
  in_memory_job_tracking:
    bulk_upload_progress: local variables inside processItemsAsync; no shared progress map
    evidence_refs:
    - EV-F-051
  pod_local_files:
    local_file_write_calls: 0
  parallel_stream_shared_collection_example:
    evidence_refs:
    - EV-F-060
```

## Scan Counts

```yaml
scan_counts_F:
  production_java:
    async_annotation_active: 36
    async_annotation_with_named_executor: 2
    enable_async: 2
    thread_pool_task_executor_new: 2
    async_configurer_impl: 1
    supply_or_run_async_calls: 14
    then_async_calls: 0
    parallel_stream_calls: 31
    executors_factory_calls: 2
    new_thread: 0
    executor_shutdown_calls: 0
    reactor_subscribe_calls: 1
    reactor_block_calls: 32
    reactor_schedulers: 0
    enable_scheduling: 1
    scheduled_annotations: 3
    task_scheduler_types: 0
    distributed_lock_libs: 0
    post_construct_active: 7
    pre_destroy: 0
    command_line_runner: 2
    application_runner: 0
    application_listener_or_event_listener: 0
    lifecycle_events: 0
    smart_lifecycle_impl: 0
    disposable_bean_impl: 0
    shutdown_hooks: 0
    mongo_change_stream: 2
    cache_annotations_or_managers: 0
    http_session_usage: 0
    thread_local_fields: 1
    mdc_calls: 0
    synchronized_blocks: 4
    jdk_locks: 0
    local_file_writes: 0
    region_tokens_java: 1
    blob_builder_constructions: 3
    blob_upload_calls: 10
    blob_delete_calls: 9
    blob_exists_calls: 16
    blob_list_calls: 9
    blob_download_calls: 5
    blob_set_http_headers_calls: 3
    blob_generate_sas_calls: 0
    blob_retry_or_client_options: 0
    azure_identity_credentials: 0
    blob_lease_calls: 0
    blob_secondary_endpoint: 0
    health_indicator_impl: 0
    commented_async_annotations: 2
    commented_post_construct: 1
    main_java_files: 1430
    supply_or_run_async_without_executor: 10
    supply_or_run_async_with_executor: 4
  resource_config:
    server_shutdown_key: 0
    lifecycle_timeout_per_shutdown_phase: 0
    spring_task_execution_or_scheduling_keys: 0
    region_or_zone_keys: 0
    drcategory_keys: 2
    active_role_or_standby_keys: 0
  resource_config_sites:
    server_shutdown_key: []
    lifecycle_timeout_per_shutdown_phase: []
    spring_task_execution_or_scheduling_keys: []
    region_or_zone_keys: []
    drcategory_keys:
    - source/src/main/resources/application.yml:37
    - source/src/main/resources/application.yml:58
    active_role_or_standby_keys: []
  production_java_sites:
    async_annotation_with_named_executor:
    - source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java:42
    - source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java:75
    executors_factory_calls:
    - source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java:200
    - source/src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java:23
    reactor_subscribe_calls:
    - source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java:80
    scheduled_annotations:
    - source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java:157
    - source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java:168
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java:675
    post_construct_active:
    - source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java:95
    - source/src/main/java/com/albertsons/meitem/configuration/LatencyPerformanceMonitorConfig.java:47
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:79
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:97
    - source/src/main/java/com/albertsons/meitem/service/file/impl/FileServiceImpl.java:117
    - source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinValidationImpl.java:133
    - source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java:96
    synchronized_blocks:
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:58
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:119
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:159
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:166
    thread_local_fields:
    - source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java:43
    region_tokens_java:
    - source/src/main/java/com/albertsons/meitem/utils/ItemImageMetaUtils.java:134
    blob_builder_constructions:
    - source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java:25
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:47
    - source/src/main/java/com/albertsons/meitem/utils/BlobUtil.java:33
    blob_upload_calls:
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:59
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:145
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:182
    - source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java:66
    - source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java:91
    - source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java:126
    - source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java:221
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:750
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:960
    - source/src/main/java/com/albertsons/meitem/validation/FileValidation.java:162
    blob_delete_calls:
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:70
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:245
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:285
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:302
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:354
    - source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java:730
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:1020
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:1177
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/SellingAttributesTabClear.java:105
    blob_list_calls:
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:274
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:278
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:415
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:434
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:160
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:343
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:347
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:640
    - source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java:723
    blob_download_calls:
    - source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java:83
    - source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java:221
    - source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java:268
    - source/src/main/java/com/albertsons/meitem/service/file/v3Upload/impl/FileServiceImplV3.java:96
    - source/src/main/java/com/albertsons/meitem/service/file/v4Upload/impl/FileServiceImplV4.java:68
    blob_set_http_headers_calls:
    - source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java:227
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:756
    - source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java:966
```

## Evidence

```yaml
evidence_F:
- id: EV-F-001
  file: source/src/main/java/com/albertsons/meitem/configuration/BlobConfiguration.java
  symbol: blobStorageContainerClient
  start_line: 13
  end_line: 27
  observation: Singleton BlobContainerClient bean built once with new BlobServiceClientBuilder().endpoint(blobStorageUrl).buildClient(); no credential, retryOptions, httpClient or clientOptions call on the builder; container name from blobContainer; prints to System.out on creation.
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 27
    status: exact
- id: EV-F-002
  file: source/src/main/resources/application.yml
  symbol: blobStorageUrl
  start_line: 114
  end_line: 116
  observation: Bean client endpoint and container come from env placeholders IMAGE_CONTAINER_URL and IMAGE_CONTAINER_NAME; sasToken bound to IMAGE_VIEW_SAS_TOKEN; no defaults, single endpoint key, no secondary endpoint key.
  confidence: high
  original_line_range:
    start_line: 114
    end_line: 116
    status: exact
- id: EV-F-003
  file: source/src/main/resources/application.yml
  symbol: connection-string
  start_line: 303
  end_line: 308
  observation: azure.storage.connection-string, blob-container-name, account-name and account-key bound to env placeholders AZURE_STORAGE_CONNECTION_STRING, AZURE_BLOB_CONTAINER_NAME, AZURE_ACCOUNT_NAME, AZURE_ACCOUNT_KEY (values not in repository).
  confidence: high
  original_line_range:
    start_line: 303
    end_line: 308
    status: exact
- id: EV-F-004
  file: source/src/main/resources/application.yml
  symbol: readonlySasToken
  start_line: 324
  end_line: 325
  observation: readonlySasToken bound to IMAGE_READ_ONLY_SAS_TOKEN and adamUrl to ADAM_IMAGE_URL, both env placeholders without defaults.
  confidence: high
  original_line_range:
    start_line: 324
    end_line: 325
    status: exact
- id: EV-F-005
  file: source/src/main/java/com/albertsons/meitem/utils/BlobUtil.java
  symbol: getBlobContainerClient
  start_line: 18
  end_line: 35
  observation: BlobUtil.getBlobContainerClient() constructs a new BlobServiceClient from the connection string on every call; account-name and account-key are injected but not used by this method; the declared blobServiceClientBuilder field is not used by this method.
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 35
    status: exact
- id: EV-F-006
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: getBlobContainerClient
  start_line: 36
  end_line: 48
  observation: DigitalAssetsServiceImpl.getBlobContainerClient() builds a new BlobServiceClient via connectionString(storageConnectionString) on each invocation (per-call client construction, connection-string credential).
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 48
    status: exact
- id: EV-F-007
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: uploadDigitalAssets
  start_line: 52
  end_line: 62
  observation: 'Digital asset upload: exists() check then upload(InputStream, size) only when absent (check-then-act, two calls); an existing blob is kept and logged; Mongo metadata save follows the blob step without a shared transaction.'
  confidence: high
  original_line_range:
    start_line: 52
    end_line: 62
    status: exact
- id: EV-F-008
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: deleteDigitalAssets
  start_line: 66
  end_line: 74
  observation: 'Digital asset delete: blobClient.delete() (throws when absent) runs before the Mongo metadata status update; no try/catch around the blob call in this method.'
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 74
    status: exact
- id: EV-F-009
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: copyToByteArray
  start_line: 78
  end_line: 85
  observation: 'Digital asset read: exists() then openInputStream(), whole blob copied into a byte array (StreamUtils.copyToByteArray) and Base64-encoded in memory before returning.'
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 85
    status: exact
- id: EV-F-010
  file: source/src/main/java/com/albertsons/meitem/service/digitalassets/impl/DigitalAssetsServiceImpl.java
  symbol: getUniqueFileName
  start_line: 99
  end_line: 102
  observation: Digital asset blob name = <fileLocation>/<itemId>/<fileName> taken from request fields (deterministic name; repeat uploads target the same blob name).
  confidence: high
  original_line_range:
    start_line: 99
    end_line: 102
    status: exact
- id: EV-F-011
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: listFilesResponse
  start_line: 71
  end_line: 88
  observation: Singleton @Service holds an instance-level ArrayList listFilesResponse that each upload request clear()s, fills and returns; the list is shared by all concurrent requests on the instance (no synchronization).
  confidence: high
  original_line_range:
    start_line: 71
    end_line: 88
    status: exact
- id: EV-F-012
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: processFileUpload
  start_line: 133
  end_line: 155
  observation: 'Distribution spreadsheet upload: listBlobsByHierarchy lookup for an existing UPC folder, name <itemId>-<upc>/DistributionSpreadsheet/<section>/<originalFilename>, upload(InputStream,size) without overwrite flag; BlobStorageException BLOB_ALREADY_EXISTS mapped to an upload-failed status message.'
  confidence: high
  original_line_range:
    start_line: 133
    end_line: 155
    status: exact
- id: EV-F-013
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: findByFileNameAndFileExtensionAndUpcAndSection
  start_line: 172
  end_line: 192
  observation: After a successful blob upload the existing Mongo metadata row (same name/extension/UPC/section) is deleted and a new row saved; blob write and metadata write are separate non-transactional steps.
  confidence: high
  original_line_range:
    start_line: 172
    end_line: 192
    status: exact
- id: EV-F-014
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: openInputStream
  start_line: 212
  end_line: 221
  observation: Spreadsheet download returns blobClient.openInputStream() to the caller (stream handed out, not buffered here) after an exists() check.
  confidence: high
  original_line_range:
    start_line: 212
    end_line: 221
    status: exact
- id: EV-F-015
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: listBlobsByHierarchy
  start_line: 274
  end_line: 294
  observation: 'Section delete: listBlobsByHierarchy then listBlobs(options, null) per folder (null timeout argument), exists() then delete() per blob, then Mongo metadata deleteAll; blobs are removed before metadata.'
  confidence: high
  original_line_range:
    start_line: 274
    end_line: 294
    status: exact
- id: EV-F-016
  file: source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java
  symbol: listFilesResponse
  start_line: 80
  end_line: 108
  observation: IngredientAttributesFilesService keeps the same instance-level shared ArrayList listFilesResponse pattern, cleared per upload request; @PostConstruct parses allowed sections/extensions.
  confidence: high
  original_line_range:
    start_line: 80
    end_line: 108
    status: exact
- id: EV-F-017
  file: source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java
  symbol: listBlobsByHierarchy
  start_line: 158
  end_line: 192
  observation: 'Ingredient attribute file upload: prefix listing to reuse an existing UPC folder, name <itemId>-<upc>/ingredientattributes/<section>/<originalFilename>, upload(InputStream,size) without overwrite flag, BLOB_ALREADY_EXISTS mapped to a failed status.'
  confidence: high
  original_line_range:
    start_line: 158
    end_line: 192
    status: exact
- id: EV-F-018
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
  symbol: uploadItemImage
  start_line: 77
  end_line: 105
  observation: Item image upload names the blob <upc>_<originalFilename>; upload(InputStream,size) without overwrite flag then exists(); only IOException is caught (BlobStorageException propagates).
  confidence: high
  original_line_range:
    start_line: 77
    end_line: 105
    status: exact
- id: EV-F-019
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
  symbol: timeBasedGenerator
  start_line: 218
  end_line: 228
  observation: V3 image upload names each blob with a time-based UUID plus extension (unique per attempt); upload, then exists(), then a separate setHttpHeaders(contentType) call; a repeated request writes a new blob name.
  confidence: high
  original_line_range:
    start_line: 218
    end_line: 228
    status: exact
- id: EV-F-020
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
  symbol: readonlySasToken
  start_line: 70
  end_line: 74
  observation: ItemImageFileServiceImpl injects both sasToken (IMAGE_VIEW_SAS_TOKEN) and readonlySasToken (IMAGE_READ_ONLY_SAS_TOKEN) as static configuration strings.
  confidence: high
  original_line_range:
    start_line: 70
    end_line: 74
    status: exact
- id: EV-F-021
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/ItemImageFileServiceImpl.java
  symbol: readonlySasToken
  start_line: 273
  end_line: 274
  observation: Client-facing image URLs are built by appending the configured read-only SAS token string to the stored blob URL; the sasToken variant appears only inside a commented block; no runtime SAS generation.
  confidence: high
  original_line_range:
    start_line: 273
    end_line: 274
    status: exact
- id: EV-F-022
  file: source/src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java
  symbol: encodeImageUrl
  start_line: 249
  end_line: 257
  observation: encodeImageUrl appends ?<readonlySasToken> to VENDOR and GENAI image URLs returned to callers (static pre-issued token, no expiry handling in code).
  confidence: high
  original_line_range:
    start_line: 249
    end_line: 257
    status: exact
- id: EV-F-023
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: setHttpHeaders
  start_line: 748
  end_line: 757
  observation: 'ItemImageServiceImpl image update path: time-based UUID blob name, upload(InputStream,size), exists(), setHttpHeaders; the metadata save follows outside any blob/Mongo transaction.'
  confidence: high
  original_line_range:
    start_line: 748
    end_line: 757
    status: exact
- id: EV-F-024
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: deleteIfExistsWithResponse
  start_line: 1010
  end_line: 1024
  observation: Blob delete with snapshots uses deleteIfExistsWithResponse(INCLUDE, null, null, Context.NONE) (null request conditions and null timeout); blob name derived by splitting the stored URL; every exception is caught and logged.
  confidence: high
  original_line_range:
    start_line: 1010
    end_line: 1024
    status: exact
- id: EV-F-025
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: readonlySasToken
  start_line: 1029
  end_line: 1044
  observation: Image URLs sent to the DCAT partner request carry the configured read-only SAS token appended to the stored blob URL.
  confidence: high
  original_line_range:
    start_line: 1029
    end_line: 1044
    status: exact
- id: EV-F-026
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/SellingAttributesTabClear.java
  symbol: delete
  start_line: 97
  end_line: 114
  observation: Selling-attribute tab clear deletes image blobs by last URL segment with delete() then exists(); exceptions are caught and logged per image (no retry, no reconciliation record).
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 114
    status: exact
- id: EV-F-027
  file: source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java
  symbol: uploadFile
  start_line: 64
  end_line: 72
  observation: Report upload uses upload(InputStream) without length or overwrite flag on the bean container client; report names are ToDoListReport_/ManageItemListReport_<yyyy-MM-dd_HH:mm:ss> (second resolution).
  confidence: high
  original_line_range:
    start_line: 64
    end_line: 72
    status: exact
- id: EV-F-028
  file: source/src/main/java/com/albertsons/meitem/service/file/PrintingService.java
  symbol: generateReportToDoInThread
  start_line: 42
  end_line: 56
  observation: Report generation methods are @Async on the named threadPoolExecutor bean; the repository-wide call-site scan found no production caller of generateReportToDoInThread or generateReportManageItemList.
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 56
    status: exact
- id: EV-F-029
  file: source/src/main/java/com/albertsons/meitem/service/file/v3Upload/impl/FileServiceImplV3.java
  symbol: download
  start_line: 93
  end_line: 97
  observation: V3 invalid-GTIN download builds a per-call client via BlobUtil and buffers the whole blob into a ByteArrayOutputStream (download(OutputStream)).
  confidence: high
  original_line_range:
    start_line: 93
    end_line: 97
    status: exact
- id: EV-F-030
  file: source/src/main/java/com/albertsons/meitem/service/file/v4Upload/impl/FileServiceImplV4.java
  symbol: download
  start_line: 65
  end_line: 69
  observation: V4 invalid-GTIN download repeats the per-call BlobUtil client and full in-memory buffering pattern.
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 69
    status: exact
- id: EV-F-031
  file: source/src/main/java/com/albertsons/meitem/validation/FileValidation.java
  symbol: upload
  start_line: 160
  end_line: 169
  observation: 'DSD bulk-upload file archive: per-call BlobUtil client, blob name = original upload filename (no item/time prefix), upload(InputStream) without overwrite flag, then Mongo file metadata save.'
  confidence: high
  original_line_range:
    start_line: 160
    end_line: 169
    status: exact
- id: EV-F-032
  file: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java
  symbol: listBlobs
  start_line: 723
  end_line: 732
  observation: Ingredients delete lists blobs by <itemId>- prefix with listBlobs(options, null) (null timeout) and deletes each after exists(); runs after the transient ingredients Mongo delete.
  confidence: high
  original_line_range:
    start_line: 723
    end_line: 732
    status: exact
- id: EV-F-033
  file: source/build.gradle
  symbol: azure-storage-blob
  start_line: 83
  end_line: 83
  observation: Production dependency com.azure:azure-storage-blob 12.23.0 (no explicit azure-core-http-* or azure-identity dependency declared).
  confidence: high
  original_line_range:
    start_line: 83
    end_line: 83
    status: exact
- id: EV-F-034
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: com.azure.core
  start_line: 36
  end_line: 39
  observation: Other Azure SDK usage in production code is limited to azure-core types (Response, Context) used with the blob client; no azure-identity credential types imported.
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 39
    status: exact
- id: EV-F-040
  file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java
  symbol: EnableAsync
  start_line: 12
  end_line: 18
  observation: Application class enables scheduling, async and retry and excludes LiquibaseAutoConfiguration.
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 18
    status: exact
- id: EV-F-041
  file: source/src/main/java/com/albertsons/meitem/configuration/AsyncConfig.java
  symbol: getAsyncExecutor
  start_line: 16
  end_line: 40
  observation: 'AsyncConfigurer default @Async executor: ThreadPoolTaskExecutor created and initialized inside getAsyncExecutor() (not declared as @Bean), core/max/queue from async.executor.*, prefix ''Async Executor -'', no rejection handler, no waitForTasksToCompleteOnShutdown or awaitTermination setting; uncaught void-method exceptions are logged.'
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 40
    status: exact
- id: EV-F-042
  file: source/src/main/resources/application.yml
  symbol: corePoolSize
  start_line: 363
  end_line: 367
  observation: async.executor corePoolSize/maxPoolSize/queueCapacity bound to ASYNC_CORE_POOL_SIZE (default 5), ASYNC_MAX_POOL_SIZE (default 20), ASYNC_QUEUE_CAPACITY (default 25).
  confidence: high
  original_line_range:
    start_line: 363
    end_line: 367
    status: exact
- id: EV-F-043
  file: source/src/main/java/com/albertsons/meitem/configuration/ExecutorConfig.java
  symbol: threadPoolExecutor
  start_line: 11
  end_line: 22
  observation: 'Named TaskExecutor bean threadPoolExecutor: core 10, max 1000, keepAlive 120 s, no queueCapacity call (ThreadPoolTaskExecutor default is an unbounded queue), awaitTerminationSeconds 600 and waitForTasksToCompleteOnShutdown true.'
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 22
    status: exact
- id: EV-F-044
  file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
  symbol: newFixedThreadPool
  start_line: 200
  end_line: 200
  observation: Static Executors.newFixedThreadPool(8) held in a static final field of a singleton service; no shutdown call exists anywhere in production code.
  confidence: high
  original_line_range:
    start_line: 200
    end_line: 200
    status: exact
- id: EV-F-045
  file: source/src/main/java/com/albertsons/meitem/service/mongo/ManageItemListService.java
  symbol: manageItemListExecutor
  start_line: 248
  end_line: 262
  observation: Item list request fans out two Mongo batch lookups with supplyAsync(..., manageItemListExecutor) and blocks the request thread with join() (no timeout).
  confidence: high
  original_line_range:
    start_line: 248
    end_line: 262
    status: exact
- id: EV-F-046
  file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinSearchResolverImpl.java
  symbol: supplyAsync
  start_line: 78
  end_line: 105
  observation: GTIN search fans out up to six Mongo store queries with CompletableFuture.supplyAsync(supplier) without an executor argument (JVM common ForkJoinPool) and joins without a timeout.
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 105
    status: exact
- id: EV-F-047
  file: source/src/main/java/com/albertsons/meitem/service/warehouse/impl/WarehouseDistributionServiceImpl.java
  symbol: supplyAsync
  start_line: 1288
  end_line: 1303
  observation: Warehouse distribution runs two mongoTemplate.find queries via supplyAsync without executor (common pool) and joins without timeout.
  confidence: high
  original_line_range:
    start_line: 1288
    end_line: 1303
    status: exact
- id: EV-F-048
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java
  symbol: getItems
  start_line: 99
  end_line: 110
  observation: '@Async getItems (default async executor) itself returns CompletableFuture.supplyAsync(...) without executor, so the work is handed again to the common ForkJoinPool.'
  confidence: high
  original_line_range:
    start_line: 99
    end_line: 110
    status: exact
- id: EV-F-049
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AsyncTodoListPopulationServiceImpl.java
  symbol: updateCreatedAndUpdatedTime
  start_line: 367
  end_line: 369
  observation: '@Async updateCreatedAndUpdatedTime repeats the nested supplyAsync-without-executor pattern.'
  confidence: high
  original_line_range:
    start_line: 367
    end_line: 369
    status: exact
- id: EV-F-050
  file: source/src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java
  symbol: newSingleThreadExecutor
  start_line: 21
  end_line: 38
  observation: Mongo change-stream DefaultMessageListenerContainer bean with isAutoStartup() true, its own Executors.newSingleThreadExecutor() (not a bean, never shut down), subscribed to collection 'attribute' for insert/update/replace with UPDATE_LOOKUP; no resumeAfter/startAfter token configured.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 38
    status: exact
- id: EV-F-051
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: processItemsAsync
  start_line: 46
  end_line: 69
  observation: Bulk item upload processing runs as a void @Async method on the default async executor in the pod that received the request; progress counters are local variables; the loop checks the interrupt flag between items.
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 69
    status: exact
- id: EV-F-052
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: updateErrorItemCount
  start_line: 133
  end_line: 137
  observation: Final error-count reconciliation is written only when the loop ends; any Throwable is caught and logged; there is no persisted job claim, checkpoint or resume marker in this class.
  confidence: high
  original_line_range:
    start_line: 133
    end_line: 137
    status: exact
- id: EV-F-053
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadAsyncProcessorImpl.java
  symbol: MAX_RETRY_ATTEMPTS
  start_line: 144
  end_line: 185
  observation: 'Per-item in-thread retry: up to 3 attempts with Thread.sleep backoff from 1000 ms doubling, on the async executor thread.'
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 185
    status: exact
- id: EV-F-054
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadServiceImpl.java
  symbol: processItemsAsync
  start_line: 30
  end_line: 37
  observation: Bulk submit captures request auth headers and hands them to the async processor; the HTTP request returns while processing continues in-process.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 37
    status: exact
- id: EV-F-055
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: sendEmailForSingleItem
  start_line: 162
  end_line: 166
  observation: sendEmailForSingleItem is invoked from inside the same class (self-invocation), which bypasses the Spring @Async proxy, so the email call runs synchronously on the caller thread.
  confidence: high
  original_line_range:
    start_line: 162
    end_line: 166
    status: exact
- id: EV-F-056
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: sendEmailForSingleItem
  start_line: 259
  end_line: 272
  observation: '@Async sendEmailForSingleItem performs a WebClient POST and block() with no explicit timeout in this method.'
  confidence: high
  original_line_range:
    start_line: 259
    end_line: 272
    status: exact
- id: EV-F-057
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemAuditLogServiceImpl.java
  symbol: doItemAuditLog
  start_line: 31
  end_line: 33
  observation: Audit logging (called from controller aspects) is @Async void on the default async executor; queued audit writes exist only in executor memory.
  confidence: high
  original_line_range:
    start_line: 31
    end_line: 33
    status: exact
- id: EV-F-058
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: updateItemLifecycleStatus
  start_line: 144
  end_line: 145
  observation: Workflow lifecycle sync call is @Async void (fire-and-forget from SyncTransientWorkflowService callers); failures are logged inside the method.
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 145
    status: exact
- id: EV-F-059
  file: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java
  symbol: subscribe
  start_line: 60
  end_line: 80
  observation: 'Reactor fire-and-forget: PUT /distributionspreadsheet/spreadsheetinfo is triggered with subscribe(); errors are only logged in doOnError; the caller does not await the result.'
  confidence: high
  original_line_range:
    start_line: 60
    end_line: 80
    status: exact
- id: EV-F-060
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java
  symbol: parallelStream
  start_line: 262
  end_line: 266
  observation: 'Example parallel-stream site: a local java.util.HashMap catGroupRespMap is filled from parallelStream().forEach (writes from common ForkJoinPool worker threads into a non-concurrent map).'
  confidence: high
  original_line_range:
    start_line: 262
    end_line: 266
    status: exact
- id: EV-F-061
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemAsyncProxyService.java
  symbol: saveItem
  start_line: 38
  end_line: 39
  observation: Item creation proxy methods (10 in this class, 10 in the V3 proxy) are @Async on the default async executor.
  confidence: high
  original_line_range:
    start_line: 38
    end_line: 39
    status: exact
- id: EV-F-062
  file: source/src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java
  symbol: getTransientItemList
  start_line: 183
  end_line: 183
  observation: '@Async getTransientItemList is called from inside the same class (self-invocation), so it runs synchronously on the caller thread.'
  confidence: high
  original_line_range:
    start_line: 183
    end_line: 183
    status: exact
- id: EV-F-063
  file: source/src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java
  symbol: getTransientItemList
  start_line: 248
  end_line: 249
  observation: '@Async annotation on getTransientItemList returning CompletableFuture.'
  confidence: high
  original_line_range:
    start_line: 248
    end_line: 249
    status: exact
- id: EV-F-064
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ViewListServiceImpl.java
  symbol: getItemListAndCountMap
  start_line: 71
  end_line: 71
  observation: '@Async getItemListAndCountMap is called from the same class (self-invocation, runs synchronously).'
  confidence: high
  original_line_range:
    start_line: 71
    end_line: 71
    status: exact
- id: EV-F-065
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ViewListServiceImpl.java
  symbol: getItemListAndCountMap
  start_line: 94
  end_line: 95
  observation: '@Async annotation on a method returning Map (not a Future type).'
  confidence: high
  original_line_range:
    start_line: 94
    end_line: 95
    status: exact
- id: EV-F-070
  file: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
  symbol: removeStaleLock
  start_line: 156
  end_line: 175
  observation: 'Two @Scheduled(cron=${item.lock.cron-expression}) jobs: removeStaleLock and removeStaleLockForCicCreated find documents with lock.lockDate older than now-ITEM_LOCK_TIMEOUT minutes and save each with lock=null (full-document save per item); no distributed lock, role check, profile or feature flag.'
  confidence: high
  original_line_range:
    start_line: 156
    end_line: 175
    status: exact
- id: EV-F-071
  file: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
  symbol: insertLockDetails
  start_line: 37
  end_line: 53
  observation: Item edit lock acquisition reads the document, checks getLock() in memory, then saves (read-check-write without a conditional update in this code).
  confidence: high
  original_line_range:
    start_line: 37
    end_line: 53
    status: exact
- id: EV-F-072
  file: source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java
  symbol: saveLock
  start_line: 58
  end_line: 64
  observation: saveLock sets lockDate=now(UTC), lockedBy and authRole on the model and persists with repository save(); the lock is durable state in Mongo, not in process memory.
  confidence: high
  original_line_range:
    start_line: 58
    end_line: 64
    status: exact
- id: EV-F-073
  file: source/src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java
  symbol: findStaleItems
  start_line: 48
  end_line: 49
  observation: 'Stale-lock selection query on transient items: lock.lockDate < cutoff (selection only; release is a separate save).'
  confidence: high
  original_line_range:
    start_line: 48
    end_line: 49
    status: exact
- id: EV-F-074
  file: source/src/main/java/com/albertsons/meitem/repository/mongo/CreateItemOverviewRepository.java
  symbol: findStaleItems
  start_line: 24
  end_line: 25
  observation: Same stale-lock selection query on item overview documents.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 25
    status: exact
- id: EV-F-075
  file: source/src/main/resources/application.yml
  symbol: cron-expression
  start_line: 255
  end_line: 257
  observation: item.lock.duration=${ITEM_LOCK_TIMEOUT} and item.lock.cron-expression=${ITEM_LOCK_SCHDLR_CRON}, env placeholders without defaults (values not in repository).
  confidence: high
  original_line_range:
    start_line: 255
    end_line: 257
    status: exact
- id: EV-F-076
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java
  symbol: updateMulti
  start_line: 654
  end_line: 677
  observation: updateAttributeStatus promotes attribute documents from SCHD to ACTV with one conditional updateMulti (status SCHD and effectiveDate <= now); a @Scheduled(cron='0 0/8 * * * *') literal runs it every 8 minutes for all attributes.
  confidence: high
  original_line_range:
    start_line: 654
    end_line: 677
    status: exact
- id: EV-F-077
  file: source/src/main/java/com/albertsons/meitem/service/streams/DocumnetMessageListener.java
  symbol: onMessage
  start_line: 28
  end_line: 51
  observation: Change-stream listener calls attributeService.updateAttributeStatus(attributeId) on update events touching attribute.effectiveDate and on replace events with status SCHD; prints every message to System.out and logs raw message bodies.
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 51
    status: exact
- id: EV-F-080
  file: source/src/main/java/com/albertsons/meitem/configuration/DB2HealthCheck.java
  symbol: CommandLineRunner
  start_line: 12
  end_line: 24
  observation: 'Only startup runner: CommandLineRunner opens one Db2 DataSource connection at startup and logs success or failure; exceptions are swallowed so startup continues.'
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 24
    status: exact
- id: EV-F-081
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java
  symbol: connection.open
  start_line: 21
  end_line: 55
  observation: Outside the test profile, Liquibase beans open a MongoDB connection during bean creation (MongoConnection.open with liquibase.username/password); a DatabaseException there aborts context startup.
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 55
    status: exact
- id: EV-F-082
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: liquibaseUpdate
  start_line: 46
  end_line: 48
  observation: The @PostConstruct on liquibaseUpdate is commented out, so no changelog update/rollback or GitHub API call runs at startup.
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 48
    status: exact
- id: EV-F-083
  file: source/src/main/java/com/albertsons/meitem/configuration/LatencyPerformanceMonitorConfig.java
  symbol: Class.forName
  start_line: 47
  end_line: 62
  observation: '@PostConstruct resolves loggable class names with Class.forName and throws RuntimeException on an unknown name (startup failure from configuration loggable.classes).'
  confidence: high
  original_line_range:
    start_line: 47
    end_line: 62
    status: exact
- id: EV-F-084
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: init
  start_line: 95
  end_line: 99
  observation: '@PostConstruct builds a shared HttpHeaders instance reused by all workflow calls (in-memory, set once).'
  confidence: high
  original_line_range:
    start_line: 95
    end_line: 99
    status: exact
- id: EV-F-085
  file: source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java
  symbol: init
  start_line: 79
  end_line: 83
  observation: '@PostConstruct parses configured section and extension lists into immutable sets (no I/O).'
  confidence: high
  original_line_range:
    start_line: 79
    end_line: 83
    status: exact
- id: EV-F-086
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/FileServiceImpl.java
  symbol: templateMap
  start_line: 107
  end_line: 122
  observation: FileServiceImpl singleton has a mutable Long totalCount field (exposed by getTotalCount) and a templateMap filled in @PostConstruct with classpath template paths (no I/O).
  confidence: high
  original_line_range:
    start_line: 107
    end_line: 122
    status: exact
- id: EV-F-087
  file: source/src/main/java/com/albertsons/meitem/service/gtin/impl/GtinValidationImpl.java
  symbol: setGtinValidationService
  start_line: 133
  end_line: 135
  observation: '@PostConstruct wires this bean into ItemServiceImpl via a setter (manual back-reference, no I/O).'
  confidence: high
  original_line_range:
    start_line: 133
    end_line: 135
    status: exact
- id: EV-F-088
  file: source/src/main/java/com/albertsons/meitem/listeners/AttributeListener.java
  symbol: onBeforeConvert
  start_line: 12
  end_line: 15
  observation: The single class in the listeners package is a Mongo AbstractMongoEventListener<AttributeModel> whose onBeforeConvert only delegates to super (no side effect).
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 15
    status: exact
- id: EV-F-089
  file: source/src/main/java/com/albertsons/meitem/configuration/KafkaConsumerConfig.java
  symbol: ConditionalOnProperty
  start_line: 36
  end_line: 41
  observation: Kafka consumer configuration is created only when meitem.kafka.consumer.auto.start=true (matchIfMissing false) and outside the test profile.
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 41
    status: exact
- id: EV-F-090
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadConsumerImpl.java
  symbol: autoStartup
  start_line: 50
  end_line: 55
  observation: Bulk item upload @KafkaListener bean is conditional on the same property and its autoStartup defaults to false; no region-role property participates.
  confidence: high
  original_line_range:
    start_line: 50
    end_line: 55
    status: exact
- id: EV-F-091
  file: source/src/main/resources/application.yml
  symbol: start
  start_line: 176
  end_line: 178
  observation: The meitem.kafka.consumer block (including auto.start) is commented out in application.yml, so repository configuration does not create the consumer beans.
  confidence: high
  original_line_range:
    start_line: 176
    end_line: 178
    status: exact
- id: EV-F-092
  file: source/src/main/resources/application.yml
  symbol: context-path
  start_line: 1
  end_line: 9
  observation: server block sets port, header size, context path and compression; no server.shutdown key (scan of all main resource yml/properties found none).
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 9
    status: exact
- id: EV-F-093
  file: source/src/main/java/com/albertsons/meitem/service/ingredients/impl/IngredientsServiceImpl.java
  symbol: init
  start_line: 96
  end_line: 99
  observation: '@PostConstruct parses allowed sections (no I/O).'
  confidence: high
  original_line_range:
    start_line: 96
    end_line: 99
    status: exact
- id: EV-F-094
  file: source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java
  symbol: init
  start_line: 97
  end_line: 102
  observation: '@PostConstruct parses allowed sections/extensions (no I/O).'
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 102
    status: exact
- id: EV-F-095
  file: source/src/main/java/com/albertsons/meitem/configuration/ToggleConfig.java
  symbol: MongoStateRepository
  start_line: 28
  end_line: 33
  observation: Togglz feature state is stored in Mongo (secondary client, collection from togglz.endpoint.collection) through MongoStateRepository; feature flags are shared durable state, not per-pod memory in this configuration.
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 33
    status: exact
- id: EV-F-100
  file: source/src/main/resources/application.yml
  symbol: drcategory
  start_line: 35
  end_line: 38
  observation: 'Metrics common tags: application, drcategory: dr2 (static literal), apm; no region or zone tag key.'
  confidence: high
  original_line_range:
    start_line: 35
    end_line: 38
    status: exact
- id: EV-F-101
  file: source/src/main/resources/application.yml
  symbol: drcategory
  start_line: 55
  end_line: 58
  observation: 'info.application.drcategory: dr2 static literal; the only DR/region-related configuration values in application.yml.'
  confidence: high
  original_line_range:
    start_line: 55
    end_line: 58
    status: exact
- id: EV-F-102
  file: source/src/main/java/com/albertsons/meitem/utils/ItemImageMetaUtils.java
  symbol: zone
  start_line: 134
  end_line: 134
  observation: The only region/zone token in production Java is this comment about a time-zone id; no region, zone, active-role or standby property is read anywhere in production code.
  confidence: high
  original_line_range:
    start_line: 134
    end_line: 134
    status: exact
- id: EV-F-110
  file: source/src/main/java/com/albertsons/meitem/interceptor/LoggingInterceptor.java
  symbol: requestContextThreadLocal
  start_line: 43
  end_line: 74
  observation: Per-request context (traceId, authRole, vendor numbers, itemId, userName) is held in an instance ThreadLocal map guarded by synchronized(requestContextThreadLocal); remove() runs only in postHandle.
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 74
    status: exact
- id: EV-F-111
  file: source/src/main/java/com/albertsons/meitem/utils/RequestContextManager.java
  symbol: loggingInterceptor
  start_line: 7
  end_line: 16
  observation: RequestContextManager exposes the interceptor through a public static field assigned in the constructor; static getValue() reads the calling thread's ThreadLocal (empty on @Async/common-pool threads).
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 16
    status: exact
- id: EV-F-112
  file: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
  symbol: cic
  start_line: 71
  end_line: 79
  observation: Singleton NotifyItemActionsServiceImpl declares per-request data (smic, email, cic, descriptions, itemName, userName, vendorName, gtin) as mutable instance fields.
  confidence: high
  original_line_range:
    start_line: 71
    end_line: 79
    status: exact
- id: EV-F-113
  file: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
  symbol: gtin
  start_line: 96
  end_line: 97
  observation: The request handler assigns those instance fields per call (state shared across concurrent requests on the instance).
  confidence: high
  original_line_range:
    start_line: 96
    end_line: 97
    status: exact
- id: EV-F-114
  file: source/src/main/java/com/albertsons/meitem/service/internal/impl/InternalServiceImpl.java
  symbol: rogToDivisionMapping
  start_line: 78
  end_line: 79
  observation: Singleton InternalserviceImpl holds two mutable HashMap instance fields used as per-request working state.
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 79
    status: exact
- id: EV-F-115
  file: source/src/main/java/com/albertsons/meitem/service/internal/impl/InternalServiceImpl.java
  symbol: rogToDivisionMapping
  start_line: 523
  end_line: 524
  observation: The maps are reassigned per invocation (shared instance fields reset per call).
  confidence: high
  original_line_range:
    start_line: 523
    end_line: 524
    status: exact
- id: EV-F-116
  file: source/src/main/java/com/albertsons/meitem/aspect/AuthRoleHeaderValidationAspect.java
  symbol: authRole
  start_line: 22
  end_line: 29
  observation: Singleton aspect stores the current request authRole in a mutable instance field before validating it.
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 29
    status: exact
- id: EV-F-117
  file: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java
  symbol: spiApiConsumersHashMap
  start_line: 221
  end_line: 227
  observation: ConcurrentHashMap built once from spiApiConsumers configuration in the constructor; read-only lookup afterwards (configuration-derived, identical per pod).
  confidence: high
  original_line_range:
    start_line: 221
    end_line: 227
    status: exact
- id: EV-F-118
  file: source/src/main/java/com/albertsons/meitem/utils/GdsnUtil.java
  symbol: algorithm
  start_line: 41
  end_line: 41
  observation: Non-final public static String algorithm (mutable static field, constant value in source).
  confidence: high
  original_line_range:
    start_line: 41
    end_line: 41
    status: exact
- id: EV-F-119
  file: source/src/main/java/com/albertsons/meitem/service/file/impl/FileServiceImpl.java
  symbol: totalCount
  start_line: 176
  end_line: 177
  observation: getTotalCount returns the instance field; the only callers in controllers are commented out.
  confidence: high
  original_line_range:
    start_line: 176
    end_line: 177
    status: exact
```

## Evidence Gaps

```yaml
evidence_gaps_F:
- id: EG-F-001
  subject: Storage account redundancy, secondary (RA-GRS) endpoint, versioning/soft delete and region of the account(s)
  reason: not represented in repository code or configuration; external platform facts
  related_refs:
  - DOD-F-001
  - DOD-F-002
- id: EG-F-002
  subject: Deployed values for IMAGE_CONTAINER_URL, AZURE_STORAGE_CONNECTION_STRING and container names (credential type, SAS scope and expiry)
  reason: environment placeholders only
  related_refs:
  - EV-F-002
  - EV-F-003
  - EV-F-004
- id: EG-F-003
  subject: Replica count per region and whether standby-region pods run today
  reason: deployment_configuration domain disabled; deployed state out of scope
  related_refs:
  - SCHED-F-001
  - SCHED-F-004
- id: EG-F-004
  subject: Pod termination grace period and preStop behavior relative to executor waits (600 s) and immediate server shutdown default
  reason: deployment_configuration domain disabled
  related_refs:
  - EV-F-043
  - EV-F-092
- id: EG-F-005
  subject: 'meitem-core model definitions (ItemTransientModel, ItemOverviewModel, ItemLockModel): collection names, @Version presence'
  reason: external dependency com.albertsons:meitem-core 3.0.9.2-RELEASE-46.0; sources not in repository
  related_refs:
  - EV-F-071
  - EV-F-072
- id: EG-F-006
  subject: Deployed values of ITEM_LOCK_SCHDLR_CRON and ITEM_LOCK_TIMEOUT
  reason: environment placeholders only
  related_refs:
  - EV-F-075
```

## Uncertainties

```yaml
uncertainties_F:
- id: UNC-F-001
  question: Does IMAGE_CONTAINER_URL embed a SAS query string, or does the bean client rely on anonymous container access?
  impact: credential type of BLOB-CLI-F-001
  confidence_of_current_reading: low
- id: UNC-F-002
  question: Do the endpoint-based path and the connection-string path target the same storage account and container?
  impact: number of blob dependencies and their regional placement
  confidence_of_current_reading: low
- id: UNC-F-003
  question: Exact azure-storage-blob 12.23.0 default retry/timeout and HTTP client values
  impact: effective timeout bounds for all blob calls
  confidence_of_current_reading: medium
- id: UNC-F-004
  question: Whether the external lock-bearing models carry @Version (optimistic locking) that changes save() semantics
  impact: lock acquire/release race behavior
  confidence_of_current_reading: low
- id: UNC-F-005
  question: Whether Spring's AsyncConfigurer executor created outside a bean is shut down by any other mechanism in this application
  impact: drain behavior of EXE-F-001 on shutdown
  confidence_of_current_reading: medium
- id: UNC-F-006
  question: Is meitem.kafka.consumer.auto.start set to true in any deployed environment?
  impact: whether the bulk upload Kafka listener exists at runtime
  confidence_of_current_reading: medium
- id: UNC-F-007
  question: Boot auto-configured scheduler pool size (default 1) applies, so the three cron jobs share one scheduler thread
  impact: job overlap and delay behavior
  confidence_of_current_reading: medium
- id: UNC-F-008
  question: Effective server.shutdown behavior with Boot 3.3.4 when the key is unset (immediate by default)
  impact: in-flight request handling on SIGTERM
  confidence_of_current_reading: medium
- id: UNC-F-009
  question: Do eastus standby pods run the artifact today under the source active_standby model?
  impact: whether scheduled jobs and the change stream already execute in two regions
  confidence_of_current_reading: low
```

## Composer Notes

* storage-blob activation: production_code_evidence (BlobServiceClientBuilder constructions in BlobConfiguration, BlobUtil, DigitalAssetsServiceImpl; build dependency EV-F-033); approved scope in_scope; dependency classification confirmed. Topic A owns the standard_resolution record.
* Place storage_blob_inventory and direct_outbound_dependencies_F under Confirmed Dependencies / Resilience Mechanisms; scheduled_workloads and multi_instance_execution_matrix under State and Consistency or repository_observed_interactions; lifecycle_inventory under Lifecycle and Recovery; local_state_inventory under State and Consistency.
* Topic C overlap: item lock documents (EV-F-071..074), attribute change stream (EV-F-050, EV-F-077) and Togglz Mongo state (EV-F-095) are Mongo writes; reuse these IDs rather than duplicating.
* Topic D overlap: bulk upload Kafka consumer activation facts (EV-F-089..091) only; topic D owns Kafka detail.
* Topic G overlap: no blob health indicator in code; Db2 CommandLineRunner probe is startup-only and does not feed health.
* Topic B overlap: async.executor keys, item.lock keys, absence of server.shutdown and spring.task.* keys.
* completable_future_sites lists every supplyAsync/runAsync site with an explicit_executor_argument flag computed by paren matching.
* Disabled-domain files are referenced by path only; no content from workflows or APIM files is quoted.
