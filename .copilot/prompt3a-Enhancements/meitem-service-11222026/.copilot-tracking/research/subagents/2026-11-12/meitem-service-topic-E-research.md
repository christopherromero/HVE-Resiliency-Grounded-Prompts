<!-- markdownlint-disable-file -->
# Topic E Research: HTTP Inbound and Outbound, APIM, and Test Inventory

## Research Scope and Method

Topic E inventories the inbound HTTP surface (controllers, filters, interceptors, exception mapping, request limits), every outbound HTTP client and logical dependency, APIM usage, and the test inventory for meitem-service (Spring Boot 3.3.4, Java 17) under `source/`. Discovery only: this document records repository observations and evidence gaps. Line ranges were resolved from anchors and verified against raw file bytes by script; counts come from `os.walk` scans (the workspace search tools hide `*.properties` and `*.xml` through `source/.gitignore`).

```yaml
topic_e_metadata:
  topic: E
  topic_title: HTTP inbound and outbound, APIM, test inventory
  assessment_date: '2026-11-12'
  repository_root: source
  assessment_snapshot_type: workspace_snapshot
  git_metadata_present: false
  discovery_method:
  - os.walk over source/ excluding .git, build, .gradle, target, out
  - comment-stripped regex scans for annotations and call sites
  - anchor-resolved evidence ranges verified against raw file lines by script
  counts:
    main_java_files: 1430
    controller_classes: 67
    rest_mapping_annotations: 261
    graphql_query_mappings: 1
    webclient_builder_or_create_sites: 22
    block_calls_without_duration: 32
    block_calls_with_duration: 0
    block_files: 21
    test_java_files: 412
    live_test_annotations: 7827
    evidence_items: 121
  disabled_domain_handling: 'apim/ API definitions, Dockerfile, Jenkinsfile, Actionsfile, Scripts: presence and counts only'
  ownership_boundaries:
    kafka_producer_consumer: topic D
    mongo_db2_state: topic C
    azure_blob_clients: topic F
    health_and_probes: topic G
    configuration_absence_inventory: topic B
    governance_registry_scope: topic A
```

## Inbound HTTP Surface

The service runs on embedded Tomcat at context path `/item` with a 32KB request-header limit, JSON response compression, and environment-overridable multipart limits (100MB file, 5000MB request by default). No Tomcat thread, connection, or async request-timeout keys exist in repository configuration. There are 67 controller classes (66 `@RestController`, 1 GraphQL `@Controller`) carrying 261 REST mapping annotations; 54 controllers declare their mappings on `document/*APIDocument` interfaces that they implement. No controller returns `CompletableFuture`, `DeferredResult`, `Mono`, `Flux`, or `Callable`; two return `StreamingResponseBody`. The only asynchronous inbound handoff is the v1 bulk item upload (202 Accepted, Kafka). Bulk upload v3/v4, DSD bulk upload, image upload, and the DCAT image push execute inline in the request thread.

```yaml
inbound_server_configuration:
  source: source/src/main/resources/application.yml
  servlet_container: embedded Tomcat (spring-boot-starter-web; no server.tomcat.* keys in repository configuration)
  port: 8080
  context_path: /item
  max_http_request_header_size: 32KB
  compression:
    enabled: true
    mime_types: application/json
    min_response_size: 4096
  multipart:
    max_file_size: ${GLOBAL_MAX_FILE_SIZE:100MB}
    max_request_size: ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB}
    image_upload_app_limits: sellingattributes.files 5MB / 50MB defaults
  tomcat_thread_and_connection_keys: absent
  spring_mvc_async_request_timeout: absent
  graphiql_enabled: true
  springdoc_api_docs: /v3/api-docs
  togglz_console:
    path: /togglz-console
    secured: false
    use_management_port: false
  management_base_path: /management (topic G)
  evidence_refs:
  - EV-E-001
  - EV-E-002
  - EV-E-003
  - EV-E-004
  - EV-E-006
  - EV-E-007
```

### Controller Catalog

All controller classes from the filesystem walk, with mapping counts (controller plus implemented API document interface).

```yaml
inbound_controller_catalog:
- controller: AdvanceSearchController
  file: source/src/main/java/com/albertsons/meitem/controller/item/AdvanceSearchController.java
  annotation: RestController
  annotation_line: 33
  class_line: 34
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 2
  total: 2
- controller: AttributeController
  file: source/src/main/java/com/albertsons/meitem/controller/item/AttributeController.java
  annotation: RestController
  annotation_line: 31
  class_line: 32
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 3
  total: 6
- controller: CommunicationCommentsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/CommunicationCommentsController.java
  annotation: RestController
  annotation_line: 15
  class_line: 17
  class_level_path: /comments
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: DeleteModifyGtinController
  file: source/src/main/java/com/albertsons/meitem/controller/item/DeleteModifyGtinController.java
  annotation: RestController
  annotation_line: 19
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    PUT: 1
    DELETE: 1
  total: 2
- controller: DistributionSpreadsheetController
  file: source/src/main/java/com/albertsons/meitem/controller/item/DistributionSpreadsheetController.java
  annotation: RestController
  annotation_line: 30
  class_line: 33
  class_level_path: /distributionspreadsheet
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 1
    DELETE: 2
  total: 6
  multipart_file_parameters: 2
  async_or_streaming_returns:
    StreamingResponseBody: 1
- controller: EmailItemActionsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/EmailItemActionsController.java
  annotation: RestController
  annotation_line: 12
  class_line: 14
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: FeatureToggleController
  file: source/src/main/java/com/albertsons/meitem/controller/item/FeatureToggleController.java
  annotation: RestController
  annotation_line: 19
  class_line: 21
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: GdsnController
  file: source/src/main/java/com/albertsons/meitem/controller/item/GdsnController.java
  annotation: RestController
  annotation_line: 24
  class_line: 31
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: HealthCheckController
  file: source/src/main/java/com/albertsons/meitem/controller/item/HealthCheckController.java
  annotation: RestController
  annotation_line: 16
  class_line: 18
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: ImtDataController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ImtDataController.java
  annotation: RestController
  annotation_line: 25
  class_line: 27
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 3
  total: 4
- controller: IngredientAttributesFilesController
  file: source/src/main/java/com/albertsons/meitem/controller/item/IngredientAttributesFilesController.java
  annotation: RestController
  annotation_line: 28
  class_line: 31
  class_level_path: /ingredientattributesfiles
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 1
    DELETE: 2
  total: 6
  multipart_file_parameters: 2
  async_or_streaming_returns:
    StreamingResponseBody: 1
- controller: ItemAttributeController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemAttributeController.java
  annotation: RestController
  annotation_line: 20
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: ItemCommentsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemCommentsController.java
  annotation: RestController
  annotation_line: 19
  class_line: 22
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    POST: 2
    PUT: 1
  total: 5
- controller: ItemController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemController.java
  annotation: RestController
  annotation_line: 91
  class_line: 99
  class_level_path: /
  mapping_source: controller_only
  operations:
    GET: 6
    POST: 17
    PUT: 2
    DELETE: 1
  total: 26
- controller: ItemEmailController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemEmailController.java
  annotation: RestController
  annotation_line: 16
  class_line: 18
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: ItemImageController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemImageController.java
  annotation: RestController
  annotation_line: 47
  class_line: 50
  class_level_path: /image
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 6
    POST: 6
    PUT: 3
    DELETE: 3
  total: 18
  multipart_file_parameters: 17
- controller: ItemLockController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemLockController.java
  annotation: RestController
  annotation_line: 22
  class_line: 27
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
    POST: 1
    PUT: 1
    DELETE: 2
  total: 5
- controller: ItemValidationController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemValidationController.java
  annotation: RestController
  annotation_line: 12
  class_line: 14
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: MenuItemController
  file: source/src/main/java/com/albertsons/meitem/controller/item/MenuItemController.java
  annotation: RestController
  annotation_line: 15
  class_line: 18
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: RevisionController
  file: source/src/main/java/com/albertsons/meitem/controller/item/RevisionController.java
  annotation: RestController
  annotation_line: 15
  class_line: 17
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: SellingAttributesController
  file: source/src/main/java/com/albertsons/meitem/controller/item/SellingAttributesController.java
  annotation: RestController
  annotation_line: 43
  class_line: 45
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    PUT: 2
    DELETE: 2
  total: 6
- controller: SyncTransientWorkflowController
  file: source/src/main/java/com/albertsons/meitem/controller/item/SyncTransientWorkflowController.java
  annotation: RestController
  annotation_line: 21
  class_line: 28
  class_level_path: /workflow/sync/{itemId}
  mapping_source: controller_only
  operations:
    PUT: 1
  total: 1
- controller: TabClearController
  file: source/src/main/java/com/albertsons/meitem/controller/item/TabClearController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    DELETE: 1
  total: 1
- controller: ToolTipController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ToolTipController.java
  annotation: RestController
  annotation_line: 24
  class_line: 27
  class_level_path: /tooltip
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
    DELETE: 1
  total: 3
- controller: UserPreferencesController
  file: source/src/main/java/com/albertsons/meitem/controller/item/UserPreferencesController.java
  annotation: RestController
  annotation_line: 20
  class_line: 23
  class_level_path: /user/preferences
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: VendorOnboardingController
  file: source/src/main/java/com/albertsons/meitem/controller/item/VendorOnboardingController.java
  annotation: RestController
  annotation_line: 23
  class_line: 25
  class_level_path: /vendorRolloutConfig
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 2
    PUT: 1
  total: 6
- controller: VendorPermissionsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/VendorPermissionsController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: BulkItemUploadController
  file: source/src/main/java/com/albertsons/meitem/controller/item/bulkupload/BulkItemUploadController.java
  annotation: RestController
  annotation_line: 23
  class_line: 27
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: GtinValidationCommonController
  file: source/src/main/java/com/albertsons/meitem/controller/item/common/GtinValidationCommonController.java
  annotation: RestController
  annotation_line: 24
  class_line: 32
  class_level_path: /
  mapping_source: controller_only
  operations:
    POST: 1
  total: 1
- controller: CreateItemController
  file: source/src/main/java/com/albertsons/meitem/controller/item/create/CreateItemController.java
  annotation: RestController
  annotation_line: 21
  class_line: 23
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 6
  total: 6
- controller: DigitalAssetsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/digitalassets/DigitalAssetsController.java
  annotation: RestController
  annotation_line: 18
  class_line: 19
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
    DELETE: 1
  total: 3
  multipart_file_parameters: 2
- controller: ComplianceController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/ComplianceController.java
  annotation: RestController
  annotation_line: 21
  class_line: 25
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 1
    PUT: 1
  total: 5
- controller: DistributionController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/DistributionController.java
  annotation: RestController
  annotation_line: 48
  class_line: 51
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    POST: 7
    PUT: 2
    DELETE: 2
  total: 13
  multipart_file_parameters: 4
- controller: ItemHierarchyController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/ItemHierarchyController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    POST: 1
    PUT: 1
    DELETE: 1
  total: 5
- controller: ItemOverviewController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/ItemOverviewController.java
  annotation: RestController
  annotation_line: 39
  class_line: 44
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
    POST: 2
    PUT: 1
  total: 4
- controller: SellingAttributesV2Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/SellingAttributesV2Controller.java
  annotation: RestController
  annotation_line: 19
  class_line: 20
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    PUT: 1
    DELETE: 2
  total: 4
- controller: TransientItemController
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/TransientItemController.java
  annotation: RestController
  annotation_line: 27
  class_line: 33
  class_level_path: none
  mapping_source: controller_only
  operations:
    PUT: 1
  total: 1
- controller: EgAttributeSourceInfoController
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/EgAttributeSourceInfoController.java
  annotation: RestController
  annotation_line: 14
  class_line: 16
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: EnrichmentGatewayController
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/EnrichmentGatewayController.java
  annotation: RestController
  annotation_line: 30
  class_line: 31
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 3
    PUT: 1
    DELETE: 1
  total: 5
- controller: HierarchyGroupController
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/HierarchyGroupController.java
  annotation: RestController
  annotation_line: 14
  class_line: 16
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 2
  total: 3
- controller: LoadGtinController
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/LoadGtinController.java
  annotation: RestController
  annotation_line: 19
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: IngredientsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/ingredients/IngredientsController.java
  annotation: RestController
  annotation_line: 21
  class_line: 23
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    PUT: 1
    DELETE: 2
  total: 5
- controller: CorporateDataController
  file: source/src/main/java/com/albertsons/meitem/controller/item/internal/CorporateDataController.java
  annotation: RestController
  annotation_line: 13
  class_line: 16
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 1
  total: 2
- controller: InternalController
  file: source/src/main/java/com/albertsons/meitem/controller/item/internal/InternalController.java
  annotation: RestController
  annotation_line: 29
  class_line: 31
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 2
    PUT: 1
  total: 4
- controller: MaintainanceHistoryController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintainanceHistoryController.java
  annotation: RestController
  annotation_line: 12
  class_line: 14
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: MaintainancePreviewController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintainancePreviewController.java
  annotation: RestController
  annotation_line: 17
  class_line: 19
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
  total: 2
- controller: MaintenanceComplianceController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceComplianceController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    PUT: 1
  total: 2
- controller: MaintenanceDeleteController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceDeleteController.java
  annotation: RestController
  annotation_line: 21
  class_line: 23
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    DELETE: 2
  total: 2
- controller: MaintenanceDistributionController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceDistributionController.java
  annotation: RestController
  annotation_line: 16
  class_line: 17
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    POST: 2
    PUT: 1
  total: 4
- controller: MaintenanceHierarchyController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceHierarchyController.java
  annotation: RestController
  annotation_line: 26
  class_line: 28
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 3
    POST: 4
    PUT: 1
  total: 8
- controller: MaintenanceItemOverviewOverviewController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceItemOverviewOverviewController.java
  annotation: RestController
  annotation_line: 20
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    PUT: 1
  total: 3
- controller: MaintenanceMetaDataController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceMetaDataController.java
  annotation: RestController
  annotation_line: 11
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: ManageItemListEligibleActionsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/ManageItemListEligibleActionsController.java
  annotation: RestController
  annotation_line: 11
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: MasterDataController
  file: source/src/main/java/com/albertsons/meitem/controller/item/masterdata/MasterDataController.java
  annotation: RestController
  annotation_line: 66
  class_line: 75
  class_level_path: /orgmas
  mapping_source: controller_only
  operations:
    GET: 35
    POST: 4
    DELETE: 1
  total: 40
- controller: VendorWimSubController
  file: source/src/main/java/com/albertsons/meitem/controller/item/masterdata/VendorWimSubController.java
  annotation: RestController
  annotation_line: 13
  class_line: 15
  class_level_path: /orgmas
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: ItemIngredientNutritionInfoController
  file: source/src/main/java/com/albertsons/meitem/controller/item/nutritioninfo/ItemIngredientNutritionInfoController.java
  annotation: RestController
  annotation_line: 13
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
    PUT: 1
  total: 3
- controller: ItemDetailV3Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Detail/ItemDetailV3Controller.java
  annotation: RestController
  annotation_line: 12
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
- controller: ItemDetailV3GraphQLController
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Detail/ItemDetailV3GraphQLController.java
  annotation: Controller
  annotation_line: 12
  class_line: 13
  class_level_path: none
  mapping_source: controller_only
  operations:
    GRAPHQL_QUERY: 1
  total: 1
- controller: BulkUploadV3Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Upload/BulkUploadV3Controller.java
  annotation: RestController
  annotation_line: 11
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
  multipart_file_parameters: 2
- controller: DownloadV3Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Upload/DownloadV3Controller.java
  annotation: RestController
  annotation_line: 17
  class_line: 19
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
  total: 2
- controller: BulkUploadV4Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v4Upload/BulkUploadV4Controller.java
  annotation: RestController
  annotation_line: 11
  class_line: 13
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 1
  total: 1
  multipart_file_parameters: 2
- controller: DownloadV4Controller
  file: source/src/main/java/com/albertsons/meitem/controller/item/v4Upload/DownloadV4Controller.java
  annotation: RestController
  annotation_line: 18
  class_line: 20
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 2
  total: 2
- controller: ItemErrorController
  file: source/src/main/java/com/albertsons/meitem/controller/item/validations/ItemErrorController.java
  annotation: RestController
  annotation_line: 14
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
  total: 1
- controller: SchemaValidationsController
  file: source/src/main/java/com/albertsons/meitem/controller/item/validations/SchemaValidationsController.java
  annotation: RestController
  annotation_line: 16
  class_line: 18
  class_level_path: none
  mapping_source: controller_only
  operations:
    GET: 1
  total: 1
- controller: WarehouseDistributionController
  file: source/src/main/java/com/albertsons/meitem/controller/item/warehouse/WarehouseDistributionController.java
  annotation: RestController
  annotation_line: 18
  class_line: 21
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    POST: 2
    PUT: 1
  total: 3
- controller: WarehouseLikeCicController
  file: source/src/main/java/com/albertsons/meitem/controller/item/warehouse/WarehouseLikeCicController.java
  annotation: RestController
  annotation_line: 20
  class_line: 23
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    GET: 1
    PUT: 1
  total: 2
- controller: MaintenanceWareHouseController
  file: source/src/main/java/com/albertsons/meitem/controller/item/warehouse/maintenance/MaintenanceWareHouseController.java
  annotation: RestController
  annotation_line: 13
  class_line: 15
  class_level_path: none
  mapping_source: controller_and_api_document_interface
  operations:
    PUT: 1
  total: 1
```

### Inbound Path Components

Two servlet filters run at highest precedence on every request. `JwtTokenFilter` validates the inbound token by downloading the JWKS from the issuer named in the token on each validation, so every request that carries the token header on a non-excluded path performs an outbound JWKS download with no cache or explicit timeout. `MaliciousContentFilter` buffers full non-multipart POST/PUT bodies. The Spring Security chain is disabled by default (`security.enabled` default false). `GlobalExceptionHandler` maps 49 exception types; its catch-all returns 500, and NullPointerException, IllegalArgumentException, and IndexOutOfBoundsException map to 400.

```yaml
inbound_path_components:
  servlet_filters:
  - id: INP-E-001
    component: JwtTokenFilter
    order: Ordered.HIGHEST_PRECEDENCE
    behavior: 403 for meitem.forbidden.urls; OPTIONS answered 200; token claims extracted for URIs outside meitem.token.validation-exclude; JWKS fetched per validation from the token issuer
    outbound_call: JWKSet.load(URL) per token validation (OD-E-017)
    evidence_refs:
    - EV-E-005
    - EV-E-008
    - EV-E-009
    - EV-E-010
  - id: INP-E-002
    component: MaliciousContentFilter
    order: Ordered.HIGHEST_PRECEDENCE
    behavior: buffers full non-multipart POST/PUT body into a String, logs it, rejects XSS/SQL-pattern matches with 400
    evidence_refs:
    - EV-E-011
  - id: INP-E-003
    component: JwtTogglzTokenFilter (Spring Security chain)
    activation: security.enabled=true and profile not test; default ${SECURITY_ENABLED:false}
    behavior: togglz console OAuth code exchange and cookie handling
    outbound_call: Azure AD token endpoint via primary WebClient (OD-E-016)
    evidence_refs:
    - EV-E-013
    - EV-E-014
    - EV-E-099
  mvc_interceptors:
  - id: INP-E-004
    component: LoggingInterceptor
    registration: InterceptorConfig.addInterceptors for all paths
    evidence_refs:
    - EV-E-012
  aspects:
  - AttributeAuditControllerAspect
  - AuditServiceAspect
  - AuthRoleHeaderValidationAspect
  - ItemAuditLogControllerAspect
  - LatencyPerformanceMonitor
  - ExecutionTimeAdvice
  aspect_notes: ItemAuditLogControllerAspect keeps its own exception-to-status map defaulting to 500 for audit records (EV-E-019).
  exception_handling:
    controller_advice: GlobalExceptionHandler (does not extend ResponseEntityExceptionHandler)
    handler_methods: 49
    catch_all: Exception.class -> 500 (OEG NoRecordFoundException by class name -> 404)
    notable_mappings:
      NullPointerException: 400
      IllegalArgumentException: 400
      IndexOutOfBoundsException: 400
      IncorrectResultSizeDataAccessException: 400
      NoLikeCicDataNotFoundException: 200
      FileValidationException: 417
      AuthRoleHeaderException: 417
      HttpMessageNotReadableException: 400
      MethodArgumentNotValidException: 400
    framework_exceptions_without_specific_handler:
    - HttpRequestMethodNotSupportedException
    - HttpMediaTypeNotSupportedException
    - MissingServletRequestParameterException
    - MaxUploadSizeExceededException
    framework_exception_resolution: resolved by the catch-all Exception handler (500) per Spring MVC ExceptionHandlerExceptionResolver ordering; not runtime-verified (UNC-E-003)
    graphql: GraphQLExceptionHandler extends DataFetcherExceptionResolverAdapter
    evidence_refs:
    - EV-E-015
    - EV-E-016
    - EV-E-017
    - EV-E-018
    - EV-E-020
  security_chain:
    enabled_by_default: false
    when_enabled: permitAll for /** ; authenticated for /togglz-console/** ; oauth2Login
    evidence_refs:
    - EV-E-013
  long_running_inbound_paths:
  - path: POST /v1/bulk-item-upload/{bulkUploadId}
    handling: 202 Accepted, async via Kafka (topic D)
    evidence_refs:
    - EV-E-025
    - EV-E-026
  - path: bulk upload v3/v4 (multipart)
    handling: synchronous multipart forward to batch service, blocking without deadline
    evidence_refs:
    - EV-E-027
    - EV-E-028
    - EV-E-061
    - EV-E-062
  - path: DSD distribution bulk upload (multipart)
    handling: inline Excel parse and Blob upload, 201
    evidence_refs:
    - EV-E-033
    - EV-E-034
  - path: image upload and DCAT push (/image)
    handling: inline; DCAT push obtains APIM token and PUTs to DCAT in the request
    evidence_refs:
    - EV-E-023
    - EV-E-035
    - EV-E-086
  async_mvc_return_types:
    CompletableFuture: 0
    DeferredResult: 0
    Mono: 0
    Flux: 0
    Callable: 0
    StreamingResponseBody: 2
```

## Outbound HTTP Clients

Outbound HTTP uses Spring WebClient (2 beans plus 20 per-call `WebClient.builder()`/`create()` sites), two RestTemplate beans, `java.net.HttpURLConnection`, and the Nimbus JWKS loader. No client sets a connect timeout, response/read timeout, Reactor Netty `ConnectionProvider`, or `Mono.timeout`; all 32 `.block()` calls and the single `.blockFirst()` have no `Duration`. No Reactor retry, resilience4j, circuit breaker, or bulkhead exists; the nine `@Retryable` annotations target Mongo exceptions only. Error handling varies by call site: several calls convert every error into an empty result or `false`, one call is fire-and-forget via `subscribe()`, and the APIM token helper returns an empty token string on any exception.

```yaml
outbound_http_client_construction:
- client_id: CL-E-001
  kind: WebClient bean
  name: getWebClient (@Primary)
  construction: WebClientConfig
  base_url_key: 1ws.gdsn.baseUrl
  codec_max_in_memory_size: webclient.max-in-memory-size
  connector: default (no ClientHttpConnector or ConnectionProvider)
  connect_timeout: not set
  response_timeout: not set
  users:
  - OneWorldSyncServiceImpl (mutated, EncodingMode.NONE)
  - VendorServiceClient (absolute vendor URLs)
  - AbstractDistributionService
  - CommonDistributionServiceImpl field
  - JwtTogglzTokenFilter (Azure AD token)
  evidence_refs:
  - EV-E-040
  - EV-E-059
  - EV-E-073
  - EV-E-074
  - EV-E-014
- client_id: CL-E-002
  kind: WebClient bean
  name: emailSenderWebClient
  construction: WebClientConfig
  base_url_key: meitem.batch.serviceToServiceBaseUrl
  connector: default
  connect_timeout: not set
  response_timeout: not set
  users:
  - ItemEventServiceImpl
  evidence_refs:
  - EV-E-040
  - EV-E-071
  - EV-E-072
- client_id: CL-E-003
  kind: per-call WebClient
  name: WebClient.builder()/WebClient.create() inside methods
  sites: 20
  files:
  - LegacyClientService (5)
  - WorkflowServiceClient (2)
  - EGInfoServiceImpl (2)
  - ImtServiceImpl (2)
  - MeitemApiClientService
  - NotifyItemActionsServiceImpl (create)
  - ItemBatchServiceV3Impl
  - ItemBatchServiceV4Impl
  - DeleteModifyGtinServiceImpl
  - LoadGtinInfoServiceImpl
  - CommonDistributionServiceImpl
  - NationalItemUtility (fallback)
  - VendorUtil
  connector: default for every site
  connect_timeout: not set
  response_timeout: not set
  evidence_refs:
  - EV-E-054
  - EV-E-055
  - EV-E-056
  - EV-E-058
  - EV-E-061
  - EV-E-062
  - EV-E-063
  - EV-E-064
  - EV-E-066
  - EV-E-067
  - EV-E-069
  - EV-E-070
  - EV-E-075
  - EV-E-076
- client_id: CL-E-004
  kind: RestTemplate bean
  name: restTemplate
  construction: 'RestTemplateConfig: new RestTemplate()'
  request_factory: default (SimpleClientHttpRequestFactory semantics; none configured)
  connect_timeout: not set
  read_timeout: not set
  users:
  - APIMUtil
  - DCATUtil
  - ItemImageMetaDataServiceImpl (imageRestTemplate)
  - BulkItemProcessingServiceImpl
  evidence_refs:
  - EV-E-041
  - EV-E-079
  - EV-E-083
  - EV-E-084
  - EV-E-087
- client_id: CL-E-005
  kind: RestTemplate bean
  name: workflowRestTemplate
  construction: 'RestTemplateConfig: new RestTemplateBuilder() (not the Boot-configured builder) with DefaultUriBuilderFactory(meitem.workflow.baseUrl)'
  connect_timeout: not set
  read_timeout: not set
  users:
  - WorkflowServiceClient
  - BulkItemProcessingServiceImpl
  evidence_refs:
  - EV-E-041
  - EV-E-050
  - EV-E-081
- client_id: CL-E-006
  kind: java.net.HttpURLConnection
  name: ImageTemplateUtil HEAD / LiquibaseService GET
  connect_timeout: not set
  read_timeout: not set
  evidence_refs:
  - EV-E-089
  - EV-E-091
- client_id: CL-E-007
  kind: Nimbus JOSE JWKSet.load(URL)
  name: DynamicJwtTokenValidator
  connect_timeout: not set in code
  read_timeout: not set in code
  cache: none
  evidence_refs:
  - EV-E-010
- client_id: CL-E-008
  kind: Azure Storage Blob SDK
  name: BlobServiceClientBuilder (BlobConfiguration, BlobUtil, DigitalAssetsServiceImpl)
  owner: topic F
  evidence_refs:
  - EV-E-034
- client_id: CL-E-009
  kind: vendor SDK jar
  name: libs/contentone-java-sdk-3.1.20.jar
  usage: only com.oneworldsync.contentone.model types in dto/gdsn (12 references); no SDK client class is imported; 1WS HTTP calls go through CL-E-001
  evidence_refs:
  - EV-E-073
```

```yaml
outbound_resilience_mechanism_summary:
  connect_timeout_settings: 0
  response_or_read_timeout_settings: 0
  reactor_mono_timeout_operators_main: 0
  reactor_netty_connection_provider: 0
  block_without_duration: 32
  block_with_duration: 0
  blockFirst_without_duration: 1
  fire_and_forget_subscribe: 1
  reactor_retry_or_retryWhen: 0
  spring_retry_retryable_annotations: 9
  retryable_targets: MongoCommandException, UncategorizedMongoDbException only (saveDraft.retry.maxAttempts default 4, delay 50)
  resilience4j: 0
  hystrix: 0
  circuit_breaker: 0
  bulkhead: 0
  feign: 0
  rest_client_builder: 0
  okhttp_or_apache_httpclient_main: 0
  retry_after_handling: 0
  idempotency_key_headers: 0
  correlation_header_propagation: 0
  onStatus_handlers: 7
  onErrorResume_or_onErrorReturn: 6
  token_cache_for_apim: false
  basis: os.walk regex scans over source/ (.java, .gradle, .yml, .properties, .xml) with comment stripping for Java counts
  evidence_refs:
  - EV-E-040
  - EV-E-041
  - EV-E-092
  - EV-E-093
  - EV-E-094
```

## Repository-Observed Interactions (Topic E Slice)

Inbound contracts are grouped by controller package; direct outbound dependencies are one record per logical dependency. Every base URL is environment-supplied, so each dependency references an unresolved endpoint alias. Event, schedule, state-store, and secret lists belong to other topics.

```yaml
repository_observed_interactions:
  evidence_scope: repository_observed
  topic: E
  inbound_contracts:
  - contract_id: IN-E-001
    kind: http_rest
    controller_group: controller/item
    controller_count: 27
    controllers:
    - AdvanceSearchController
    - AttributeController
    - CommunicationCommentsController
    - DeleteModifyGtinController
    - DistributionSpreadsheetController
    - EmailItemActionsController
    - FeatureToggleController
    - GdsnController
    - HealthCheckController
    - ImtDataController
    - IngredientAttributesFilesController
    - ItemAttributeController
    - ItemCommentsController
    - ItemController
    - ItemEmailController
    - ItemImageController
    - ItemLockController
    - ItemValidationController
    - MenuItemController
    - RevisionController
    - SellingAttributesController
    - SyncTransientWorkflowController
    - TabClearController
    - ToolTipController
    - UserPreferencesController
    - VendorOnboardingController
    - VendorPermissionsController
    class_level_paths:
    - /
    - /comments
    - /distributionspreadsheet
    - /image
    - /ingredientattributesfiles
    - /tooltip
    - /user/preferences
    - /vendorRolloutConfig
    - /workflow/sync/{itemId}
    - none
    operations:
      DELETE: 15
      GET: 40
      POST: 47
      PUT: 12
    total_operations: 114
    controllers_with_multipart_parameters: 3
    controllers_with_streaming_responses: 2
    servlet_context_path: /item
    evidence_refs:
    - EV-E-021
    - EV-E-023
    - EV-E-024
    - EV-E-030
    - EV-E-035
    notes: Largest group; includes ItemController (26 ops), ItemImageController (/image, multipart, DCAT trigger), HealthCheckController (topic G), FeatureToggleController, ItemLockController, two StreamingResponseBody
      download endpoints.
  - contract_id: IN-E-002
    kind: http_rest
    controller_group: controller/item/bulkupload
    controller_count: 1
    controllers:
    - BulkItemUploadController
    class_level_paths:
    - none
    operations:
      POST: 1
    total_operations: 1
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-025
    - EV-E-026
    notes: POST /v1/bulk-item-upload/{bulkUploadId} returns 202 and hands work to Kafka-backed async processing (topic D owns consumer/producer).
  - contract_id: IN-E-003
    kind: http_rest
    controller_group: controller/item/common
    controller_count: 1
    controllers:
    - GtinValidationCommonController
    class_level_paths:
    - /
    operations:
      POST: 1
    total_operations: 1
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-201
  - contract_id: IN-E-004
    kind: http_rest
    controller_group: controller/item/create
    controller_count: 1
    controllers:
    - CreateItemController
    class_level_paths:
    - none
    operations:
      POST: 6
    total_operations: 6
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-202
  - contract_id: IN-E-005
    kind: http_rest
    controller_group: controller/item/digitalassets
    controller_count: 1
    controllers:
    - DigitalAssetsController
    class_level_paths:
    - none
    operations:
      DELETE: 1
      GET: 1
      POST: 1
    total_operations: 3
    controllers_with_multipart_parameters: 1
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-029
  - contract_id: IN-E-006
    kind: http_rest
    controller_group: controller/item/draft
    controller_count: 6
    controllers:
    - ComplianceController
    - DistributionController
    - ItemHierarchyController
    - ItemOverviewController
    - SellingAttributesV2Controller
    - TransientItemController
    class_level_paths:
    - none
    operations:
      DELETE: 5
      GET: 9
      POST: 11
      PUT: 7
    total_operations: 32
    controllers_with_multipart_parameters: 1
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-033
    - EV-E-034
    notes: DSD distribution bulk upload parses Excel and writes to Blob inline in the request thread.
  - contract_id: IN-E-007
    kind: http_rest
    controller_group: controller/item/egw
    controller_count: 4
    controllers:
    - EgAttributeSourceInfoController
    - EnrichmentGatewayController
    - HierarchyGroupController
    - LoadGtinController
    class_level_paths:
    - none
    operations:
      DELETE: 1
      GET: 2
      POST: 6
      PUT: 1
    total_operations: 10
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-203
  - contract_id: IN-E-008
    kind: http_rest
    controller_group: controller/item/ingredients
    controller_count: 1
    controllers:
    - IngredientsController
    class_level_paths:
    - none
    operations:
      DELETE: 2
      GET: 2
      PUT: 1
    total_operations: 5
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-204
  - contract_id: IN-E-009
    kind: http_rest
    controller_group: controller/item/internal
    controller_count: 2
    controllers:
    - CorporateDataController
    - InternalController
    class_level_paths:
    - none
    operations:
      GET: 2
      POST: 3
      PUT: 1
    total_operations: 6
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-205
  - contract_id: IN-E-010
    kind: http_rest
    controller_group: controller/item/maintenance
    controller_count: 9
    controllers:
    - MaintainanceHistoryController
    - MaintainancePreviewController
    - MaintenanceComplianceController
    - MaintenanceDeleteController
    - MaintenanceDistributionController
    - MaintenanceHierarchyController
    - MaintenanceItemOverviewOverviewController
    - MaintenanceMetaDataController
    - ManageItemListEligibleActionsController
    class_level_paths:
    - none
    operations:
      DELETE: 2
      GET: 11
      POST: 7
      PUT: 4
    total_operations: 24
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-206
  - contract_id: IN-E-011
    kind: http_rest
    controller_group: controller/item/masterdata
    controller_count: 2
    controllers:
    - MasterDataController
    - VendorWimSubController
    class_level_paths:
    - /orgmas
    operations:
      DELETE: 1
      GET: 36
      POST: 4
    total_operations: 41
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-022
  - contract_id: IN-E-012
    kind: http_rest
    controller_group: controller/item/nutritioninfo
    controller_count: 1
    controllers:
    - ItemIngredientNutritionInfoController
    class_level_paths:
    - none
    operations:
      GET: 2
      PUT: 1
    total_operations: 3
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-207
  - contract_id: IN-E-013
    kind: http_rest_and_graphql
    controller_group: controller/item/v3Detail
    controller_count: 2
    controllers:
    - ItemDetailV3Controller
    - ItemDetailV3GraphQLController
    class_level_paths:
    - none
    operations:
      GRAPHQL_QUERY: 1
      POST: 1
    total_operations: 2
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-031
    - EV-E-032
    notes: Includes the only GraphQL handler (one @QueryMapping) and a REST v3 detail endpoint; graphiql is enabled in application.yml.
  - contract_id: IN-E-014
    kind: http_rest
    controller_group: controller/item/v3Upload
    controller_count: 2
    controllers:
    - BulkUploadV3Controller
    - DownloadV3Controller
    class_level_paths:
    - none
    operations:
      GET: 2
      POST: 1
    total_operations: 3
    controllers_with_multipart_parameters: 1
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-027
    - EV-E-061
    notes: Multipart bulk upload v3 is forwarded synchronously to the batch service (OD-E-004) inside the request.
  - contract_id: IN-E-015
    kind: http_rest
    controller_group: controller/item/v4Upload
    controller_count: 2
    controllers:
    - BulkUploadV4Controller
    - DownloadV4Controller
    class_level_paths:
    - none
    operations:
      GET: 2
      POST: 1
    total_operations: 3
    controllers_with_multipart_parameters: 1
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-028
    - EV-E-062
    notes: Multipart bulk upload v4 is forwarded synchronously to the batch service (OD-E-004) inside the request.
  - contract_id: IN-E-016
    kind: http_rest
    controller_group: controller/item/validations
    controller_count: 2
    controllers:
    - ItemErrorController
    - SchemaValidationsController
    class_level_paths:
    - none
    operations:
      GET: 2
    total_operations: 2
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-208
  - contract_id: IN-E-017
    kind: http_rest
    controller_group: controller/item/warehouse
    controller_count: 3
    controllers:
    - WarehouseDistributionController
    - WarehouseLikeCicController
    - MaintenanceWareHouseController
    class_level_paths:
    - none
    operations:
      GET: 1
      POST: 2
      PUT: 3
    total_operations: 6
    controllers_with_multipart_parameters: 0
    controllers_with_streaming_responses: 0
    servlet_context_path: /item
    evidence_refs:
    - EV-E-209
  direct_outbound_dependencies:
  - dependency_id: OD-E-001
    name: workflow-service
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.workflow.baseUrl
    endpoint_alias_ref:
    - UA-E-001
    clients:
    - CL-E-005
    - CL-E-003
    operations:
    - POST draft/start/item/progress/todoitems/eligibleForActions
    - PUT lifecycle/bulk locations/distribution hierarchy
    - GET nextItem/status
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    circuit_breaker: none
    error_handling: 'mixed: draft, start, lifecycle (@Async), progress, addBulkLocations log and continue; eligibleActions, todo, reset rethrow; getNextItem converts every error to empty'
    auth: caller AuthorizationMsp / Authorization headers passed through
    evidence_refs:
    - EV-E-041
    - EV-E-042
    - EV-E-050
    - EV-E-051
    - EV-E-052
    - EV-E-053
    - EV-E-054
    - EV-E-055
    - EV-E-081
  - dependency_id: OD-E-002
    name: meitem-legacy-service (itemlegacy, Db2 writes)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.legacy.legacyServiceToServiceBaseUrl
    endpoint_alias_ref:
    - UA-E-002
    clients:
    - CL-E-003
    operations:
    - POST /itemlegacy/item/{itemId}/cic
    - PUT /itemlegacy/item/{itemId}/cic
    - PATCH /itemlegacy/audit-info/corp-item-codes
    - PUT /itemlegacy/item/end-date
    - PUT /itemlegacy/nutrition/nutrition-info
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    circuit_breaker: none
    error_handling: onStatus(isError) -> RuntimeException; most methods rethrow; SIMS PATCH returns 500 status object on any exception
    idempotency_key: none observed
    evidence_refs:
    - EV-E-043
    - EV-E-056
    - EV-E-057
  - dependency_id: OD-E-003
    name: meitem-api (distribution spreadsheet info)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: fire_and_forget
    base_url_key: meitem.api.baseUrl
    endpoint_alias_ref:
    - UA-E-003
    clients:
    - CL-E-003
    operations:
    - PUT /distributionspreadsheet/spreadsheetinfo
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none; subscribe() not awaited
    retry: none
    error_handling: doOnError log only
    evidence_refs:
    - EV-E-043
    - EV-E-058
  - dependency_id: OD-E-004
    name: meitem-batch service (bulk upload, GTIN load, IMT onboarding)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.batch.baseurl
    endpoint_alias_ref:
    - UA-E-004
    clients:
    - CL-E-003
    operations:
    - POST multipart V3_UPLOAD_URI
    - POST multipart V4 upload URI
    - POST LOAD_GTIN_PATH
    - POST ONBOARD_URI
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    buffer: maxInMemorySize = meitem.batch.buffersize (${WEBCLIENT_BUFFERSIZE}; test profile -1)
    retry: none
    error_handling: 'load GTIN: non-200 -> RuntimeException; others propagate WebClient exceptions'
    evidence_refs:
    - EV-E-043
    - EV-E-061
    - EV-E-062
    - EV-E-063
    - EV-E-064
  - dependency_id: OD-E-005
    name: batch single-email trigger
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response_on_async_thread
    base_url_key: meitem.batch.serviceToServiceBaseUrl + meitem.batch.singlemailurl
    endpoint_alias_ref:
    - UA-E-005
    clients:
    - CL-E-002
    operations:
    - POST /batch/triggersingleemail
    mutating: true
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: '@Async method catches RestClientException only; WebClient exceptions are not RestClientException subtypes and reach the async uncaught handler'
    evidence_refs:
    - EV-E-040
    - EV-E-071
    - EV-E-072
  - dependency_id: OD-E-006
    name: IMT service
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.imt.baseurl
    endpoint_alias_ref:
    - UA-E-006
    clients:
    - CL-E-003
    operations:
    - GET desk users
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: exceptions logged; null result returned/continued
    evidence_refs:
    - EV-E-065
    - EV-E-066
  - dependency_id: OD-E-007
    name: Enrichment Gateway
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.enrichmentgateway.baseurl / latesturl
    endpoint_alias_ref:
    - UA-E-007
    - UA-E-020
    clients:
    - CL-E-003
    operations:
    - GET item attributes by GTIN/GLN
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: EGInfo propagates; DeleteModifyGtin existence check maps any error to false
    evidence_refs:
    - EV-E-067
    - EV-E-068
    - EV-E-069
  - dependency_id: OD-E-008
    name: vendor service (MEVEND user/vendor APIs)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: vendor.baseUrl, vendor.environment
    endpoint_alias_ref:
    - UA-E-008
    - UA-E-021
    clients:
    - CL-E-001
    - CL-E-003
    operations:
    - GET user/userAccessDetails
    - GET user/vendor
    - GET vendor list
    - POST vendor-api/vendor/search
    - POST vendor/search
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: 'mixed: email lookup returns empty set on any error; getVendorName returns empty on any error; vendor details 404 -> empty list; vendor search wraps in VendorAPIException'
    auth: caller Authorization header passed through
    evidence_refs:
    - EV-E-046
    - EV-E-059
    - EV-E-060
    - EV-E-075
    - EV-E-076
    - EV-E-077
    - EV-E-078
  - dependency_id: OD-E-009
    name: vendor API permissions
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: vendorApi.baseUrl + vendorApi.permissionUri
    endpoint_alias_ref:
    - UA-E-009
    clients:
    - CL-E-001
    operations:
    - GET user permissions
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    error_handling: logged and rethrown
    evidence_refs:
    - EV-E-048
    - EV-E-098
  - dependency_id: OD-E-010
    name: partner pod email service
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: meitem.partnerpod.baseUrl
    endpoint_alias_ref:
    - UA-E-010
    clients:
    - CL-E-003
    operations:
    - POST /email
    mutating: true
    external_side_effect: email delivery
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    retry: none
    auth: caller Authorization header plus "subscriptionKey" header from meitem.partnerpod.subscriptionKey
    apim_traversal:
      repository_evidence: not determinable (header name is not Ocp-Apim-Subscription-Key)
      context_declared: not declared
    evidence_refs:
    - EV-E-044
    - EV-E-070
  - dependency_id: OD-E-011
    name: 1WorldSync GDSN (ContentOne)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: 1ws.gdsn.baseUrl
    endpoint_alias_ref:
    - UA-E-011
    clients:
    - CL-E-001
    operations:
    - GET /V2/products search and fetch (HMAC hash_code)
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    buffer: webclient.max-in-memory-size
    retry: none
    error_handling: GdsnAPIException / GdsnFetchProductDetailsException -> 500
    evidence_refs:
    - EV-E-045
    - EV-E-040
    - EV-E-073
    - EV-E-074
  - dependency_id: OD-E-012
    name: APIM OAuth token endpoint
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: apim.url
    endpoint_alias_ref:
    - UA-E-012
    clients:
    - CL-E-004
    operations:
    - POST form client credentials (grant_type from apim.grantType)
    mutating: false
    timeouts:
      connect: not set
      read: not set
      overall_deadline: none
    retry: none
    token_cache: none; token requested on every DCAT push
    error_handling: any exception -> empty token string
    apim_traversal:
      repository_evidence: token endpoint key is named apim.url
      context_declared: apim in_scope
    evidence_refs:
    - EV-E-047
    - EV-E-082
    - EV-E-083
  - dependency_id: OD-E-013
    name: DCAT update image API (through APIM)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: dcatUpdateImageURL
    endpoint_alias_ref:
    - UA-E-013
    clients:
    - CL-E-004
    operations:
    - PUT image URLs (vendor media type)
    mutating: true
    timeouts:
      connect: not set
      read: not set
      overall_deadline: none
    retry: none
    auth: Bearer APIM token, Ocp-Apim-Subscription-Key, Client-ID
    error_handling: HttpStatusCodeException parsed into response message; other RestClientException types propagate; outcome stored as egress SUCCESSFUL/FAILURE
    apim_traversal:
      repository_evidence: confirmed (subscription-key header and APIM bearer token)
      context_declared: apim in_scope (DCAT via APIM)
    evidence_refs:
    - EV-E-035
    - EV-E-084
    - EV-E-085
    - EV-E-086
    - EV-E-096
  - dependency_id: OD-E-014
    name: DCAT BPN lookup
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: getBPNFromDCATURL
    endpoint_alias_ref:
    - UA-E-014
    clients:
    - CL-E-004
    operations:
    - POST UPC list -> BPN
    mutating: false
    timeouts:
      connect: not set
      read: not set
      overall_deadline: none
    retry: none
    auth: none set in code
    error_handling: HttpStatusCodeException/URISyntaxException -> null BPN -> ImageTemplateURLException; ResourceAccessException propagates
    apim_traversal:
      repository_evidence: no APIM headers; getBPNFromAPIMURL key is bound but unused
      context_declared: context names DCAT through APIM generally
    evidence_refs:
    - EV-E-087
    - EV-E-088
  - dependency_id: OD-E-015
    name: image URL HEAD validation (image host incl. ADAM)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: adamUrl and per-image URLs
    endpoint_alias_ref:
    - UA-E-015
    clients:
    - CL-E-006
    operations:
    - HEAD image URL
    mutating: false
    timeouts:
      connect: not set
      read: not set
    retry: none
    error_handling: IOException -> ImageTemplateURLException
    evidence_refs:
    - EV-E-089
    - EV-E-095
  - dependency_id: OD-E-016
    name: Azure AD token endpoint (togglz console login)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response
    base_url_key: azure.token.uri
    endpoint_alias_ref:
    - UA-E-016
    clients:
    - CL-E-001
    activation: security.enabled=true only
    operations:
    - POST authorization code exchange
    mutating: false
    timeouts:
      connect: not set
      response: not set
      overall_deadline: none (block() without Duration)
    error_handling: onErrorComplete -> null -> 403
    evidence_refs:
    - EV-E-014
    - EV-E-099
  - dependency_id: OD-E-017
    name: token issuer JWKS endpoint
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response_per_inbound_request
    base_url_key: derived at runtime from token issuer claim + /.well-known/keys
    endpoint_alias_ref:
    - UA-E-017
    clients:
    - CL-E-007
    operations:
    - GET JWKS
    mutating: false
    timeouts:
      connect: not set in code
      read: not set in code
    cache: none
    error_handling: any exception -> VendorDetailsNotFoundInRequestException
    evidence_refs:
    - EV-E-010
    - EV-E-009
  - dependency_id: OD-E-018
    name: meitem-service self-call (bulk create item)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: request_response_on_kafka_consumer_thread
    base_url_key: meitem.service.baseUrl
    endpoint_alias_ref:
    - UA-E-018
    clients:
    - CL-E-004
    operations:
    - POST /item/v4/createitem
    - POST /item/v4/warehouse/createitem
    mutating: true
    timeouts:
      connect: not set
      read: not set
    retry: none in this method (Kafka consumer retry is topic D)
    error_handling: HTTP and client errors wrapped in BulkItemUploadException; caller marks item submitted with error
    evidence_refs:
    - EV-E-043
    - EV-E-079
    - EV-E-080
  - dependency_id: OD-E-019
    name: GitHub Actions API (Liquibase deployment detection)
    protocol: http (scheme comes from the deployment-supplied URL)
    interaction: not_reachable_by_repository_evidence
    base_url_key: gitHubWorkflowUrl, gitHubJobsUrl
    endpoint_alias_ref:
    - UA-E-019
    clients:
    - CL-E-006
    operations:
    - GET workflow runs
    - GET jobs
    mutating: false
    timeouts:
      connect: not set
      read: not set
    notes: '@PostConstruct commented out; LiquibaseService is Profile !test'
    evidence_refs:
    - EV-E-049
    - EV-E-090
    - EV-E-091
  unresolved_endpoint_aliases:
  - alias_id: UA-E-001
    configuration_key: meitem.workflow.baseUrl
    environment_variable: WORKFLOW_SERVICE_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-001
  - alias_id: UA-E-002
    configuration_key: meitem.legacy.legacyServiceToServiceBaseUrl
    environment_variable: LEGACY_SERVICE_TO_SERVICE_BASE_URL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-002
  - alias_id: UA-E-003
    configuration_key: meitem.api.baseUrl
    environment_variable: MEITEM_API_BASE_URL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-003
  - alias_id: UA-E-004
    configuration_key: meitem.batch.baseurl
    environment_variable: MEITEM_BATCH_BASEURL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-004
  - alias_id: UA-E-005
    configuration_key: meitem.batch.serviceToServiceBaseUrl
    environment_variable: BATCH_SERVICE_TO_SERVICE_BASE_URL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-005
  - alias_id: UA-E-006
    configuration_key: meitem.imt.baseurl
    environment_variable: MEITEM_IMT_BASEURL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-006
  - alias_id: UA-E-007
    configuration_key: meitem.enrichmentgateway.baseurl
    environment_variable: MEITEM_ENRICHMENTGATEWAY_BASEURL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-007
  - alias_id: UA-E-008
    configuration_key: vendor.baseUrl
    environment_variable: MEVEND_API_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-008
  - alias_id: UA-E-009
    configuration_key: vendorApi.baseUrl
    environment_variable: MEVENDAPI_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-009
  - alias_id: UA-E-010
    configuration_key: meitem.partnerpod.baseUrl
    environment_variable: PARTNER_POD_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-010
  - alias_id: UA-E-011
    configuration_key: 1ws.gdsn.baseUrl
    environment_variable: GDSN_BASEURL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-011
  - alias_id: UA-E-012
    configuration_key: apim.url
    environment_variable: APIM_AUTH_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-012
  - alias_id: UA-E-013
    configuration_key: dcatUpdateImageURL
    environment_variable: DCAT_UPDATE_IMAGE_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-013
  - alias_id: UA-E-014
    configuration_key: getBPNFromDCATURL
    environment_variable: DCAT_BPN_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-014
  - alias_id: UA-E-015
    configuration_key: adamUrl
    environment_variable: ADAM_IMAGE_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-015
  - alias_id: UA-E-016
    configuration_key: azure.token.uri
    environment_variable: AZURE_TOKEN_URI
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-016
  - alias_id: UA-E-017
    configuration_key: runtime issuer claim
    environment_variable: not_applicable
    repository_default: derived from inbound token
    resolved_value: runtime-derived
    dependency_ref: OD-E-017
  - alias_id: UA-E-018
    configuration_key: meitem.service.baseUrl
    environment_variable: MEITEM_SERVICE_BASE_URL
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-018
  - alias_id: UA-E-019
    configuration_key: gitHubWorkflowUrl / gitHubJobsUrl
    environment_variable: GIT_HUB_WORKFLOW_URL / GIT_HUB_JOBS_URL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-019
  - alias_id: UA-E-020
    configuration_key: meitem.enrichmentgateway.latesturl
    environment_variable: MEITEM_ENRICHMENTGATEWAY_LATESTURL
    repository_default: empty
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-007
  - alias_id: UA-E-021
    configuration_key: vendor.environment
    environment_variable: VENDOR_API
    repository_default: none
    resolved_value: unresolved (deployment-supplied)
    dependency_ref: OD-E-008
  - alias_id: UA-E-022
    configuration_key: getBPNFromAPIMURL
    environment_variable: GETBPNFROMAPIMURL
    repository_default: none
    resolved_value: unresolved; bound but no production reader
    dependency_ref: none
  lists_owned_by_other_topics:
    produced_events: D
    consumed_events: D
    scheduled_workloads: F
    direct_state_stores: C
    direct_secret_sources: A/B
  inbound_totals:
    controllers: 67
    operations:
      DELETE: 27
      GET: 112
      GRAPHQL_QUERY: 1
      POST: 92
      PUT: 30
    total_rest_operations: 261
    graphql_query_fields: 1
```

## APIM

Approved context declares `apim` in scope and required. Repository evidence confirms one APIM-fronted call path: the DCAT image update (`DCATUtil.passInfoToDCAT`) sends `Ocp-Apim-Subscription-Key`, `Client-ID`, and a bearer token from `APIMUtil.getAPIMToken`, which requests a new token on every push. The DCAT BPN lookup sends no APIM headers, and the bound `getBPNFromAPIMURL` key has no reader. The repository also carries 48 APIM definition files (24 region/environment pairs, each with `vars.yml` and a `swagger.yml` of 227 paths / 248 operations); these are a disabled-domain deployment definition recorded by presence and count only.

```yaml
apim_inventory:
  context_declaration:
    source: application-context/application-architecture-context.yml
    service_key: apim
    assessment_scope: in_scope
    platform_capability_expectation: required
    rationale_summary: DCAT APIs through APIM using Ocp-Apim-Subscription-Key (APIMConfig, DCATUtil); APIM API definitions under apim/
    evidence_refs:
    - EV-E-096
    - EV-E-097
  repository_observed_apim_client_usage:
    subscription_key_header_call_sites: 1
    call_site: DCATUtil.setHeaders -> passInfoToDCAT (PUT dcatUpdateImageURL)
    token_endpoint: APIMUtil.getAPIMToken (POST apim.url, default restTemplate, no cache)
    config_binding: APIMConfig root maps apim and apimApiHeader
    dcat_bpn_lookup: no APIM headers; getBPNFromAPIMURL unused
    other_dependencies_traversing_apim: not determinable from repository (EG-E-002)
    evidence_refs:
    - EV-E-047
    - EV-E-082
    - EV-E-083
    - EV-E-084
    - EV-E-085
    - EV-E-086
    - EV-E-087
    - EV-E-088
  context_vs_repository: consistent for DCAT update; context names DCAT generally while the BPN lookup call site carries no APIM headers (recorded, not a conflict)
  apim_definitions_presence:
    assessment_domain: 'deployment_configuration (disabled): presence and counts only'
    root: source/apim/azure
    regions:
      east-us: 11
      west-us: 13
    environments_east_us:
    - dev
    - dev2
    - dev3
    - dev4
    - perf
    - prod
    - qa
    - qa2
    - qa3
    - qa4
    - stage
    environments_west_us:
    - dev
    - dev2
    - dev3
    - dev4
    - perf
    - perf2
    - prod
    - qa
    - qa2
    - qa3
    - qa4
    - qa5
    - stage
    files_total: 48
    vars_yml_files: 24
    swagger_yml_files: 24
    swagger_paths_each: 227
    swagger_operations_each: 248
    api_folder_name_pattern: meitem-service-internal-<env> (west-us/qa5 folder is meitem-service-internal-qa)
    comparison_with_code:
      rest_mapping_annotations: 261
      swagger_operations: 248
      note: counts differ by 13; per-operation reconciliation not performed (disabled domain)
    deployed_gateway_behavior: not derived
```

## Test Coverage

The test tree holds 412 Java files with 7827 live test annotations after comment stripping (7917 including commented-out tokens). JUnit 5 and Mockito dominate; there are 20 `@WebMvcTest` slices, one `@DataMongoTest`, and one `@SpringBootTest`. Embedded Kafka and flapdoodle Mongo appear only in support configuration classes with no tests. HTTP fault tests use mocked RestTemplate or WebClient exceptions; no test exercises an HTTP timeout, connection failure, or MockWebServer error response. One test file is fully commented out and one is empty.

```yaml
test_coverage:
  test_tree:
    test_java_files: 412
    test_resource_files: 60
    live_test_annotations_after_comment_stripping: 7827
    test_annotations_including_comments: 7917
    files_by_package_area:
      service: 196
      utils: 75
      controller: 67
      clients: 23
      exception: 15
      validation: 8
      repository: 7
      configuration: 6
      interceptor: 6
      aspect: 3
      customcodecs: 3
      filter: 1
      listeners: 1
      wrapper: 1
  whole_file_comment_wrappers:
  - file: source/src/test/java/com/albertsons/meitem/interceptor/TogglzHelperTest.java
    lines: 105
    form: every line prefixed with //
    test_tokens_in_comments: 10
    evidence_refs:
    - EV-E-104
  - file: source/src/test/java/com/albertsons/meitem/service/mongo/impl/BrandMasterDataServiceImplTest.java
    lines: 0
    form: zero-byte file (no class)
    evidence_refs: []
  support_files_without_tests:
  - TestKafkaConfig
  - TestMongoConfig
  - TodoDataGenerator
  - ItemRequestUtil
  frameworks:
    junit5_files: 407
    junit4_files: 0
    mockito_files: 346
    mockito_static_mocking_files: 41
    assertj_files: 62
    mockmvc_files: 24
    spring_security_test_files: 15
    reactor_test_stepverifier_files: 1
    okhttp_mockwebserver_files: 1
    embedded_kafka_live_test_files: 0
    flapdoodle_live_test_files: 0
    togglz_testing_files: 1
    testcontainers: 0
    wiremock: 0
  slice_and_context_annotations:
    ExtendWith: 293
    MockBean: 73
    WebMvcTest: 20
    AutoConfigureMockMvc: 18
    ActiveProfiles: 30
    TestPropertySource: 27
    DataMongoTest: 1
    SpringBootTest: 1
    GraphQlTest: 0
  test_configuration:
    file: source/src/test/resources/application-test.yml
    notes: H2 datasource, embedded mongo version key, token header and exclusions, workflow/vendor base URLs as example hosts; contains protected values (storage account key and SAS signature) that are
      not reproduced here
    evidence_refs:
    - EV-E-115
  build_test_dependency_pins:
    spring_boot_starter_test: 2.5.4
    spring_kafka_test: 3.2.4
    mockito_core: 4.5.1
    flapdoodle_embed_mongo: 3.5.4
    reactor_test: 3.6.0
    okhttp_mockwebserver: 4.9.3
    junit_jupiter: 5.9.2
    togglz_testing_and_junit: 3.1.2
    production_spring_boot: 3.3.4
    evidence_refs:
    - EV-E-100
    - EV-E-101
  fault_oriented_test_signals:
    method: files with live tests whose comment-stripped text matches the category regex; counts are signals, not proof of behavior coverage
    http_client_error_or_5xx:
      files: 19
      examples:
      - WorkflowServiceClientTest (mocked RestTemplate exceptions, 46 live tests)
      - BulkItemProcessingServiceImplTest (HttpServerErrorException stubs)
      - DeleteModifyGtinServiceImplTest
      - DCATUtilTest
      evidence_refs:
      - EV-E-109
      - EV-E-110
    http_timeout_or_connection_failure:
      files: 0
      note: no SocketTimeoutException, ReadTimeoutException, WebClientRequestException, ResourceAccessException, or ConnectException in live tests
    mockwebserver_error_responses:
      files: 0
      note: single MockWebServer user enqueues only HTTP 200
      evidence_refs:
      - EV-E-102
      - EV-E-103
    retry:
      files: 2
      note: Kafka bulk consumer tests only; no HTTP retry tests
      related_topic: D
    kafka_send_failure:
      files: 6
      evidence_refs:
      - EV-E-111
      related_topic: D
    mongo_exception:
      files: 9
      evidence_refs:
      - EV-E-113
      related_topic: C
    db2_jdbc_failure:
      files: 2
      evidence_refs:
      - EV-E-112
      related_topic: C
    concurrency_or_lock:
      files: 30
      note: broad regex (lock, executor, latch, parallel); ItemLockServiceImplTest has 26 live tests
      evidence_refs:
      - EV-E-114
    shutdown:
      files: 6
      note: broad regex; no ContextClosedEvent or graceful shutdown test observed; the ItemEventServiceImplTest match is MockWebServer.shutdown()
    exception_handler_mapping:
      files: 1
      evidence_refs:
      - EV-E-116
    health_actuator:
      files: 1
      note: HealthCheckControllerTest (3 live tests); owned by topic G
  integration_style_tests:
    spring_boot_test_classes: 1
    data_mongo_test_classes: 1
    embedded_kafka_tests: 0
    evidence_refs:
    - EV-E-105
    - EV-E-106
    - EV-E-107
    - EV-E-108
```

## Evidence

```yaml
evidence_E:
- id: EV-E-001
  file: source/src/main/resources/application.yml
  symbol: context-path
  start_line: 1
  end_line: 9
  observation: 'Server block: port 8080, max-http-request-header-size 32KB, servlet context-path /item, response compression enabled for application/json above 4096 bytes. No server.tomcat.* thread, connection,
    or accept-count keys are present in this file.'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 9
    status: exact
- id: EV-E-002
  file: source/src/main/resources/application.yml
  symbol: max-request-size
  start_line: 103
  end_line: 105
  observation: 'Global multipart limits: max-file-size ${GLOBAL_MAX_FILE_SIZE:100MB} and max-request-size ${GLOBAL_MAX_FILE_REQUEST_SIZE:5000MB} (5000MB default request size).'
  confidence: high
  original_line_range:
    start_line: 103
    end_line: 105
    status: exact
- id: EV-E-003
  file: source/src/main/resources/application.yml
  symbol: graphiql
  start_line: 110
  end_line: 112
  observation: spring.graphql.graphiql.enabled is true in the base application.yml (no profile-specific override file exists under src/main/resources).
  confidence: high
  original_line_range:
    start_line: 110
    end_line: 112
    status: exact
- id: EV-E-004
  file: source/src/main/resources/application.yml
  symbol: api-docs
  start_line: 132
  end_line: 136
  observation: springdoc api-docs enabled at /v3/api-docs.
  confidence: high
  original_line_range:
    start_line: 132
    end_line: 136
    status: exact
- id: EV-E-005
  file: source/src/main/resources/application.yml
  symbol: validation-exclude
  start_line: 210
  end_line: 214
  observation: Inbound token header name (meitem.token.header), validation-exclude URL list, and forbidden URL list are all supplied by environment variables; FORBIDDEN_URLS defaults to empty.
  confidence: high
  original_line_range:
    start_line: 210
    end_line: 214
    status: exact
- id: EV-E-006
  file: source/src/main/resources/application.yml
  symbol: console
  start_line: 268
  end_line: 281
  observation: 'Togglz console enabled at /togglz-console with secured: false, use-management-port: false, validate-c-s-r-f-token: false; togglz actuator endpoint enabled.'
  confidence: high
  original_line_range:
    start_line: 268
    end_line: 281
    status: exact
- id: EV-E-007
  file: source/src/main/resources/application.yml
  symbol: max-file-size
  start_line: 397
  end_line: 400
  observation: Application-level image upload limits sellingattributes.files.max-file-size 5MB default and max-request-size 50MB default.
  confidence: high
  original_line_range:
    start_line: 397
    end_line: 400
    status: exact
- id: EV-E-008
  file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java
  symbol: JwtTokenFilter
  start_line: 42
  end_line: 66
  observation: JwtTokenFilter is a servlet Filter at Ordered.HIGHEST_PRECEDENCE; constructor binds meitem.token.header, meitem.token.validation-exclude, meitem.forbidden.urls, and item.header.authToken.
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 66
    status: exact
- id: EV-E-009
  file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTokenFilter.java
  symbol: doFilter
  start_line: 74
  end_line: 88
  observation: doFilter returns 403 for URIs in the forbidden list, answers OPTIONS with 200, otherwise extracts auth role and vendor claims from the token (DynamicJwtTokenValidator) for non-excluded URIs,
    then continues the chain.
  confidence: high
  original_line_range:
    start_line: 74
    end_line: 88
    status: exact
- id: EV-E-010
  file: source/src/main/java/com/albertsons/meitem/interceptor/DynamicJwtTokenValidator.java
  symbol: JWKSet.load
  start_line: 24
  end_line: 50
  observation: validateJwt derives the JWKS URL from the token issuer claim and calls JWKSet.load(URL) on every validation; no cache, connect timeout, or read timeout is set in this code. Any exception
    is rethrown as VendorDetailsNotFoundInRequestException.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 50
    status: exact
- id: EV-E-011
  file: source/src/main/java/com/albertsons/meitem/filter/MaliciousContentFilter.java
  symbol: MaliciousContentFilter
  start_line: 29
  end_line: 79
  observation: MaliciousContentFilter (HIGHEST_PRECEDENCE servlet Filter) reads the full request body into a String for POST/PUT requests that are not multipart, logs it, and rejects XSS/SQL-pattern matches
    with 400; GET requests pass through a RequestWrapper.
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 79
    status: exact
- id: EV-E-012
  file: source/src/main/java/com/albertsons/meitem/configuration/InterceptorConfig.java
  symbol: addInterceptors
  start_line: 9
  end_line: 18
  observation: InterceptorConfig registers LoggingInterceptor for all MVC handler paths.
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 18
    status: exact
- id: EV-E-013
  file: source/src/main/java/com/albertsons/meitem/configuration/OAuth2SecurityConfig.java
  symbol: SecurityFilterChain
  start_line: 17
  end_line: 46
  observation: Spring Security filter chain is active only when security.enabled=true (application.yml default ${SECURITY_ENABLED:false}) and not in profile test; it permits /** and requires authentication
    only for /togglz-console/**, with oauth2Login and JwtTogglzTokenFilter.
  confidence: high
  original_line_range:
    start_line: 17
    end_line: 46
    status: exact
- id: EV-E-014
  file: source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java
  symbol: getIdToken
  start_line: 138
  end_line: 153
  observation: Togglz console login exchanges the authorization code at azure.token.uri through the injected primary WebClient bean; errors are completed silently (onErrorComplete) and blockFirst() has
    no Duration argument.
  confidence: high
  original_line_range:
    start_line: 138
    end_line: 153
    status: exact
- id: EV-E-015
  file: source/src/main/java/com/albertsons/meitem/exception/GlobalExceptionHandler.java
  symbol: GlobalExceptionHandler
  start_line: 27
  end_line: 43
  observation: '@ControllerAdvice GlobalExceptionHandler maps HttpMessageNotReadableException to 400 and InvalidIdException to 400.'
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 43
    status: exact
- id: EV-E-016
  file: source/src/main/java/com/albertsons/meitem/exception/GlobalExceptionHandler.java
  symbol: handleException
  start_line: 113
  end_line: 123
  observation: Catch-all @ExceptionHandler(Exception.class) returns 500 for every exception without a more specific handler (only the OEG NoRecordFoundException class name is mapped to 404). Framework exceptions
    such as HttpRequestMethodNotSupportedException, MissingServletRequestParameterException, and HttpMediaTypeNotSupportedException have no specific handler in this class, so they resolve to this method.
  confidence: high
  original_line_range:
    start_line: 113
    end_line: 123
    status: exact
- id: EV-E-017
  file: source/src/main/java/com/albertsons/meitem/exception/GlobalExceptionHandler.java
  symbol: handleNullPointerException
  start_line: 349
  end_line: 375
  observation: IndexOutOfBoundsException, NullPointerException, IncorrectResultSizeDataAccessException, and IllegalArgumentException are all mapped to 400 BAD_REQUEST.
  confidence: high
  original_line_range:
    start_line: 349
    end_line: 375
    status: exact
- id: EV-E-018
  file: source/src/main/java/com/albertsons/meitem/exception/GlobalExceptionHandler.java
  symbol: handleNoLikeCicDataNotFoundException
  start_line: 331
  end_line: 334
  observation: NoLikeCicDataNotFoundException is mapped to HTTP 200 OK with an ApplicationError body.
  confidence: high
  original_line_range:
    start_line: 331
    end_line: 334
    status: exact
- id: EV-E-019
  file: source/src/main/java/com/albertsons/meitem/aspect/ItemAuditLogControllerAspect.java
  symbol: EXCEPTION_STATUS_MAP
  start_line: 195
  end_line: 218
  observation: Audit-log aspect keeps its own exception-to-status map; unmapped exception classes default to INTERNAL_SERVER_ERROR for audit records.
  confidence: high
  original_line_range:
    start_line: 195
    end_line: 218
    status: exact
- id: EV-E-020
  file: source/src/main/java/com/albertsons/meitem/exception/GraphQLExceptionHandler.java
  symbol: DataFetcherExceptionResolverAdapter
  start_line: 7
  end_line: 11
  observation: GraphQL errors are resolved by a DataFetcherExceptionResolverAdapter subclass (GraphQLExceptionHandler).
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 11
    status: exact
- id: EV-E-021
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemController.java
  symbol: ItemController
  start_line: 91
  end_line: 99
  observation: ItemController (class-level path "/") carries 26 mapping annotations (6 GET, 17 POST, 2 PUT, 1 DELETE) declared directly on the class.
  confidence: high
  original_line_range:
    start_line: 91
    end_line: 99
    status: exact
- id: EV-E-022
  file: source/src/main/java/com/albertsons/meitem/controller/item/masterdata/MasterDataController.java
  symbol: MasterDataController
  start_line: 66
  end_line: 75
  observation: MasterDataController under class-level path /orgmas carries 40 mapping annotations (35 GET, 4 POST, 1 DELETE).
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 75
    status: exact
- id: EV-E-023
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemImageController.java
  symbol: uploadItemImage
  start_line: 82
  end_line: 107
  observation: ItemImageController (/image) accepts List<MultipartFile> uploads and single-file validation; request and file sizes are checked in controller helpers.
  confidence: high
  original_line_range:
    start_line: 82
    end_line: 107
    status: exact
- id: EV-E-024
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemImageController.java
  symbol: validateFileSizeAndRequestSize
  start_line: 216
  end_line: 231
  observation: Controller-level file size checks for image uploads (validateFileSize and validateFileSizeAndRequestSize).
  confidence: high
  original_line_range:
    start_line: 216
    end_line: 231
    status: exact
- id: EV-E-025
  file: source/src/main/java/com/albertsons/meitem/document/item/bulkupload/BulkItemUploadAPIDocument.java
  symbol: bulkItemUpload
  start_line: 24
  end_line: 30
  observation: POST /v1/bulk-item-upload/{bulkUploadId} is documented as 202 Accepted (items submitted for CIC creation via Kafka).
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 30
    status: exact
- id: EV-E-026
  file: source/src/main/java/com/albertsons/meitem/controller/item/bulkupload/BulkItemUploadController.java
  symbol: bulkItemUpload
  start_line: 32
  end_line: 43
  observation: Bulk item upload v1 is accepted inline and returns HTTP 202 after bulkItemUploadService.submitBulkItemUpload (Kafka-backed async processing owned by topic D).
  confidence: high
  original_line_range:
    start_line: 32
    end_line: 43
    status: exact
- id: EV-E-027
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Upload/BulkUploadV3Controller.java
  symbol: bulkUploadV3
  start_line: 11
  end_line: 23
  observation: Bulk upload v3 controller returns a BulkItemResponse synchronously from fileLevelValidationV3, which forwards the multipart file to the batch service in the same request thread (see EV-E-061).
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 23
    status: exact
- id: EV-E-028
  file: source/src/main/java/com/albertsons/meitem/controller/item/v4Upload/BulkUploadV4Controller.java
  symbol: bulkUploadV4
  start_line: 11
  end_line: 23
  observation: Bulk upload v4 controller returns a BulkItemResponse synchronously (multipart forward to batch service, EV-E-062).
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 23
    status: exact
- id: EV-E-029
  file: source/src/main/java/com/albertsons/meitem/document/DigitalAssetsAPIDocument.java
  symbol: uploadDigitalAssets
  start_line: 34
  end_line: 41
  observation: 'Digital assets upload: POST /digitalAssests/{itemId} consumes multipart/form-data with a required file part (blob write owned by topic F).'
  confidence: high
  original_line_range:
    start_line: 34
    end_line: 41
    status: exact
- id: EV-E-030
  file: source/src/main/java/com/albertsons/meitem/controller/item/DistributionSpreadsheetController.java
  symbol: StreamingResponseBody
  start_line: 45
  end_line: 45
  observation: DistributionSpreadsheetController returns a StreamingResponseBody for file download (one of two controllers with streaming responses; the other is IngredientAttributesFilesController).
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 45
    status: exact
- id: EV-E-031
  file: source/src/main/java/com/albertsons/meitem/controller/item/v3Detail/ItemDetailV3GraphQLController.java
  symbol: QueryMapping
  start_line: 12
  end_line: 22
  observation: 'Only GraphQL handler: ItemDetailV3GraphQLController with one @QueryMapping.'
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 22
    status: exact
- id: EV-E-032
  file: source/src/main/resources/graphql/schema.graphqls
  symbol: itemDetailV3GraphQL
  start_line: 311
  end_line: 313
  observation: GraphQL schema declares one Query field (itemDetailV3GraphQL) and no Mutation or Subscription types.
  confidence: high
  original_line_range:
    start_line: 311
    end_line: 313
    status: exact
- id: EV-E-033
  file: source/src/main/java/com/albertsons/meitem/controller/item/draft/DistributionController.java
  symbol: dsdDistributionBulkUpload
  start_line: 187
  end_line: 193
  observation: DSD distribution bulk upload accepts a multipart Excel file and returns 201 after fileValidation.dsdDistributionBulkUpload (workbook parse plus blob upload, EV-E-034) in the request thread.
  confidence: high
  original_line_range:
    start_line: 187
    end_line: 193
    status: exact
- id: EV-E-034
  file: source/src/main/java/com/albertsons/meitem/validation/FileValidation.java
  symbol: blobClient.upload
  start_line: 160
  end_line: 162
  observation: DSD bulk upload writes the uploaded file to Azure Blob storage inline (blobClient.upload of the request input stream); blob client ownership is topic F.
  confidence: high
  original_line_range:
    start_line: 160
    end_line: 162
    status: exact
- id: EV-E-035
  file: source/src/main/java/com/albertsons/meitem/controller/item/ItemImageController.java
  symbol: imageUrlsToDCAT
  start_line: 201
  end_line: 202
  observation: 'Inbound entry for the APIM-fronted DCAT call: ItemImageController.imageUrlsToDCAT returns 200 with the DCAT update result from itemImageService.imageUrlsToDCAT (synchronous in the request
    thread).'
  confidence: high
  original_line_range:
    start_line: 201
    end_line: 202
    status: exact
- id: EV-E-040
  file: source/src/main/java/com/albertsons/meitem/configuration/WebClientConfig.java
  symbol: getWebClient
  start_line: 14
  end_line: 43
  observation: 'Two WebClient beans: @Primary getWebClient (baseUrl 1ws.gdsn.baseUrl, maxInMemorySize webclient.max-in-memory-size) and emailSenderWebClient (baseUrl meitem.batch.serviceToServiceBaseUrl).
    Neither sets a ClientHttpConnector, ConnectionProvider, connect timeout, or response timeout.'
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 43
    status: exact
- id: EV-E-041
  file: source/src/main/java/com/albertsons/meitem/configuration/RestTemplateConfig.java
  symbol: workflowRestTemplate
  start_line: 11
  end_line: 27
  observation: 'RestTemplate beans: "restTemplate" = new RestTemplate() and "workflowRestTemplate" = new RestTemplateBuilder() with default headers and DefaultUriBuilderFactory(meitem.workflow.baseUrl).
    No request factory, connect timeout, or read timeout is configured.'
  confidence: high
  original_line_range:
    start_line: 11
    end_line: 27
    status: exact
- id: EV-E-042
  file: source/src/main/resources/application.yml
  symbol: WORKFLOW_SERVICE_URL
  start_line: 215
  end_line: 228
  observation: meitem.workflow.baseUrl = ${WORKFLOW_SERVICE_URL} plus 12 relative paths (todo, draft, start, item, nextItem, lifecycle, maintain progress, progress, eligibleForActions, distribution hierarchy,
    status, bulk locations).
  confidence: high
  original_line_range:
    start_line: 215
    end_line: 228
    status: exact
- id: EV-E-043
  file: source/src/main/resources/application.yml
  symbol: legacyServiceToServiceBaseUrl
  start_line: 139
  end_line: 162
  observation: 'Service-to-service base URLs: meitem.service.baseUrl (self), meitem.batch.baseurl, meitem.batch.serviceToServiceBaseUrl, meitem.legacy.legacyServiceToServiceBaseUrl, meitem.api.baseUrl,
    meitem.enrichmentgateway.baseurl/latesturl, meitem.imt.baseurl; buffer sizes come from ${WEBCLIENT_BUFFERSIZE}.'
  confidence: high
  original_line_range:
    start_line: 139
    end_line: 162
    status: exact
- id: EV-E-044
  file: source/src/main/resources/application.yml
  symbol: subscriptionKey
  start_line: 229
  end_line: 232
  observation: 'Partner pod email service: baseUrl ${PARTNER_POD_URL}, emailServicePath /email, subscriptionKey ${PARTNER_POD_SUBSCRIPTION_KEY} (value supplied by environment).'
  confidence: high
  original_line_range:
    start_line: 229
    end_line: 232
    status: exact
- id: EV-E-045
  file: source/src/main/resources/application.yml
  symbol: max-in-memory-size
  start_line: 239
  end_line: 248
  observation: webclient.max-in-memory-size from ${WEBCLIENT_MAX_IN_MEMORY_SIZE}; 1WS GDSN base URL ${GDSN_BASEURL} with appId/appSecret from environment.
  confidence: high
  original_line_range:
    start_line: 239
    end_line: 248
    status: exact
- id: EV-E-046
  file: source/src/main/resources/application.yml
  symbol: MEVEND_API_URL
  start_line: 261
  end_line: 266
  observation: vendor.environment ${VENDOR_API}, vendor.baseUrl ${MEVEND_API_URL}, vendor.x-api-version default 1, vendor.maxRecords from environment.
  confidence: high
  original_line_range:
    start_line: 261
    end_line: 266
    status: exact
- id: EV-E-047
  file: source/src/main/resources/application.yml
  symbol: Ocp-Apim-Subscription-Key
  start_line: 310
  end_line: 322
  observation: 'DCAT and APIM keys: getBPNFromDCATURL ${DCAT_BPN_URL}, dcatUpdateImageURL ${DCAT_UPDATE_IMAGE_URL}, getBPNFromAPIMURL ${GETBPNFROMAPIMURL}, apim.url/clientId/clientSecret/grantType, apimApiHeader
    Ocp-Apim-Subscription-Key ${OCP_APIM_SUBSCRIPTION_KEY} and Client-ID ${CLIENT_ID}. All values are environment placeholders.'
  confidence: high
  original_line_range:
    start_line: 310
    end_line: 322
    status: exact
- id: EV-E-048
  file: source/src/main/resources/application.yml
  symbol: permissionUri
  start_line: 327
  end_line: 330
  observation: vendorApi.baseUrl ${MEVENDAPI_URL}, permissionUri (default empty), permissionVersion.
  confidence: high
  original_line_range:
    start_line: 327
    end_line: 330
    status: exact
- id: EV-E-049
  file: source/src/main/resources/application.yml
  symbol: gitHubWorkflowUrl
  start_line: 357
  end_line: 359
  observation: GitHub workflow/jobs URLs and token keys (defaults empty) used only by LiquibaseService.
  confidence: high
  original_line_range:
    start_line: 357
    end_line: 359
    status: exact
- id: EV-E-050
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: workflowRestTemplate
  start_line: 84
  end_line: 92
  observation: WorkflowServiceClient uses the qualified workflowRestTemplate bean for its RestTemplate calls.
  confidence: high
  original_line_range:
    start_line: 84
    end_line: 92
    status: exact
- id: EV-E-051
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: draft
  start_line: 103
  end_line: 126
  observation: 'Workflow draft POST: non-201 status and RestClientException are logged and not propagated to the caller.'
  confidence: high
  original_line_range:
    start_line: 103
    end_line: 126
    status: exact
- id: EV-E-052
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: updateItemLifecycleStatus
  start_line: 144
  end_line: 164
  observation: updateItemLifecycleStatus is @Async; lifecycle PUT failures (RestClientException) are logged only.
  confidence: high
  original_line_range:
    start_line: 144
    end_line: 164
    status: exact
- id: EV-E-053
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: eligibleActions
  start_line: 196
  end_line: 216
  observation: eligibleActions performs a blocking RestTemplate POST to baseUrl + eligibleForActions path and wraps the result in Mono.just; RestClientException is rethrown.
  confidence: high
  original_line_range:
    start_line: 196
    end_line: 216
    status: exact
- id: EV-E-054
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: getNextItem
  start_line: 421
  end_line: 434
  observation: getNextItem builds a new WebClient per call (WebClient.builder().build()), swallows every error with onErrorResume(e -> Mono.empty()), and calls block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 421
    end_line: 434
    status: exact
- id: EV-E-055
  file: source/src/main/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClient.java
  symbol: resetWorkflowDistribution
  start_line: 442
  end_line: 459
  observation: resetWorkflowDistribution builds a per-call WebClient for the workflow base URL, PUTs, and calls block() without a Duration; exceptions are rethrown.
  confidence: high
  original_line_range:
    start_line: 442
    end_line: 459
    status: exact
- id: EV-E-056
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: generateAndSaveCic
  start_line: 35
  end_line: 62
  observation: 'generateAndSaveCic: per-call WebClient.builder() for meitem.legacy base URL, POST /itemlegacy/item/{itemId}/cic, onStatus(isError) maps body to RuntimeException, block() without Duration,
    exception rethrown.'
  confidence: high
  original_line_range:
    start_line: 35
    end_line: 62
    status: exact
- id: EV-E-057
  file: source/src/main/java/com/albertsons/meitem/clients/legacy/LegacyClientService.java
  symbol: updateCreateUserIdInSIMSBasedOnCics
  start_line: 92
  end_line: 126
  observation: 'updateCreateUserIdInSIMSBasedOnCics: PATCH /itemlegacy/audit-info/corp-item-codes; any exception is caught and returned as HttpStatus.INTERNAL_SERVER_ERROR.'
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 126
    status: exact
- id: EV-E-058
  file: source/src/main/java/com/albertsons/meitem/clients/meitemapi/MeitemApiClientService.java
  symbol: updateDistributionSpreadsheetInfo
  start_line: 39
  end_line: 80
  observation: updateDistributionSpreadsheetInfo issues a PUT to meitem.api base URL /distributionspreadsheet/spreadsheetinfo with subscribe() (fire-and-forget, result not awaited by the caller); errors
    are only logged in doOnError.
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 80
    status: exact
- id: EV-E-059
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: getVendorEmails
  start_line: 59
  end_line: 89
  observation: VendorServiceClient is constructed with the @Primary WebClient bean and calls absolute vendor URLs on it; getVendorEmails returns Set.of() on any exception.
  confidence: high
  original_line_range:
    start_line: 59
    end_line: 89
    status: exact
- id: EV-E-060
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: getVendorDetails
  start_line: 126
  end_line: 143
  observation: getVendorDetails maps 404 (WebClientResponseException.NotFound) to an empty list via onErrorResume and calls block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 126
    end_line: 143
    status: exact
- id: EV-E-061
  file: source/src/main/java/com/albertsons/meitem/service/batch/v3Upload/impl/ItemBatchServiceV3Impl.java
  symbol: getBulkItemV3UploadResponse
  start_line: 39
  end_line: 71
  observation: Bulk upload v3 forwards the multipart file to meitem.batch.baseurl (V3_UPLOAD_URI) with a per-call WebClient whose maxInMemorySize = meitem.batch.buffersize (${WEBCLIENT_BUFFERSIZE}); block()
    without a Duration.
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 71
    status: exact
- id: EV-E-062
  file: source/src/main/java/com/albertsons/meitem/service/batch/v4Upload/impl/ItemBatchServiceV4Impl.java
  symbol: getBulkItemV4UploadResponse
  start_line: 35
  end_line: 60
  observation: Bulk upload v4 forwards the multipart file to the batch service with a per-call WebClient (maxInMemorySize = meitem.batch.buffersize); block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 35
    end_line: 60
    status: exact
- id: EV-E-063
  file: source/src/main/java/com/albertsons/meitem/service/eg/impl/LoadGtinInfoServiceImpl.java
  symbol: triggerOneTimeLoadAPI
  start_line: 36
  end_line: 54
  observation: triggerOneTimeLoadAPI (admin only) POSTs to batch LOAD_GTIN_PATH; any non-200 status throws RuntimeException; block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 54
    status: exact
- id: EV-E-064
  file: source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java
  symbol: postImtRequestData
  start_line: 403
  end_line: 414
  observation: postImtRequestData POSTs IMT onboarding data to meitem.batch.baseurl (ONBOARD_URI) with a per-call WebClient; block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 403
    end_line: 414
    status: exact
- id: EV-E-065
  file: source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java
  symbol: fetchAndSaveSmicDetails
  start_line: 727
  end_line: 743
  observation: fetchAndSaveSmicDetails GETs IMT desk users from meitem.imt.baseurl; exceptions are logged and processing continues with a null list.
  confidence: high
  original_line_range:
    start_line: 727
    end_line: 743
    status: exact
- id: EV-E-066
  file: source/src/main/java/com/albertsons/meitem/utils/NationalItemUtility.java
  symbol: fetchDataFromImt
  start_line: 92
  end_line: 115
  observation: fetchDataFromImt builds a WebClient for meitem.imt.baseurl when none is injected; exceptions are logged and null is returned.
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 115
    status: exact
- id: EV-E-067
  file: source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java
  symbol: fetchExternalApiData
  start_line: 957
  end_line: 967
  observation: 'Enrichment Gateway GET: assigns a new WebClient.builder().build() to the webClient field on every call and calls block() without a Duration.'
  confidence: high
  original_line_range:
    start_line: 957
    end_line: 967
    status: exact
- id: EV-E-068
  file: source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java
  symbol: meitem.enrichmentgateway.baseurl
  start_line: 152
  end_line: 155
  observation: Enrichment Gateway base and latest URLs are injected from meitem.enrichmentgateway.*.
  confidence: high
  original_line_range:
    start_line: 152
    end_line: 155
    status: exact
- id: EV-E-069
  file: source/src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java
  symbol: onErrorReturn
  start_line: 435
  end_line: 448
  observation: DeleteModifyGtin EG existence check maps any error (including timeouts or 5xx) to false via onErrorReturn(false).
  confidence: high
  original_line_range:
    start_line: 435
    end_line: 448
    status: exact
- id: EV-E-070
  file: source/src/main/java/com/albertsons/meitem/service/NotifyItemActionsServiceImpl.java
  symbol: invokePartnerPodEmailService
  start_line: 211
  end_line: 225
  observation: 'Partner pod email: WebClient.create(partnerpod baseUrl) per call, POST with Authorization pass-through and a "subscriptionKey" header from meitem.partnerpod.subscriptionKey; block() without
    a Duration.'
  confidence: high
  original_line_range:
    start_line: 211
    end_line: 225
    status: exact
- id: EV-E-071
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: sendEmailForSingleItem
  start_line: 259
  end_line: 281
  observation: sendEmailForSingleItem (@Async) POSTs to the batch single-mail URL via emailSenderWebClient and blocks; the catch clause handles only RestClientException.
  confidence: high
  original_line_range:
    start_line: 259
    end_line: 281
    status: exact
- id: EV-E-072
  file: source/src/main/java/com/albertsons/meitem/service/ItemEventServiceImpl.java
  symbol: emailSenderWebClient
  start_line: 117
  end_line: 119
  observation: ItemEventServiceImpl injects the emailSenderWebClient bean.
  confidence: high
  original_line_range:
    start_line: 117
    end_line: 119
    status: exact
- id: EV-E-073
  file: source/src/main/java/com/albertsons/meitem/service/gdsn/impl/OneWorldSyncServiceImpl.java
  symbol: fetchProduct
  start_line: 59
  end_line: 71
  observation: 1WS GDSN fetch uses the @Primary WebClient (mutated with a non-encoding URI factory) and maps any exception to GdsnAPIException; block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 59
    end_line: 71
    status: exact
- id: EV-E-074
  file: source/src/main/java/com/albertsons/meitem/utils/GdsnUtil.java
  symbol: getUnEncodedWebClient
  start_line: 98
  end_line: 102
  observation: getUnEncodedWebClient mutates the injected WebClient with DefaultUriBuilderFactory EncodingMode.NONE (inherits the shared connector).
  confidence: high
  original_line_range:
    start_line: 98
    end_line: 102
    status: exact
- id: EV-E-075
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonDistributionServiceImpl.java
  symbol: getVendorName
  start_line: 1244
  end_line: 1254
  observation: getVendorName creates a new WebClient per call and converts every error to empty (onErrorResume(e -> Mono.empty())) before block().
  confidence: high
  original_line_range:
    start_line: 1244
    end_line: 1254
    status: exact
- id: EV-E-076
  file: source/src/main/java/com/albertsons/meitem/utils/VendorUtil.java
  symbol: getVendorName
  start_line: 65
  end_line: 82
  observation: VendorUtil.getVendorName repeats the per-call WebClient plus onErrorResume(e -> Mono.empty()) pattern.
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 82
    status: exact
- id: EV-E-077
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemMongoServiceImpl.java
  symbol: getVendorDetails
  start_line: 1683
  end_line: 1700
  observation: Vendor search POST maps 404 to empty Flux, other WebClientResponseException to error, and wraps any exception in VendorAPIException; collectList().block() without a Duration.
  confidence: high
  original_line_range:
    start_line: 1683
    end_line: 1700
    status: exact
- id: EV-E-078
  file: source/src/main/java/com/albertsons/meitem/service/distribution/AbstractDistributionService.java
  symbol: isGLNExistForVendor
  start_line: 452
  end_line: 463
  observation: GLN lookup POSTs vendor-api/vendor/search through the injected WebClient with block() and no Duration.
  confidence: high
  original_line_range:
    start_line: 452
    end_line: 463
    status: exact
- id: EV-E-079
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: workflowRestTemplate
  start_line: 61
  end_line: 65
  observation: BulkItemProcessingServiceImpl declares @Qualifier on final fields with Lombok @RequiredArgsConstructor; no lombok.config exists in the repository (os.walk), so constructor injection resolves
    the two RestTemplate beans by parameter name.
  confidence: medium
  original_line_range:
    start_line: 61
    end_line: 65
    status: exact
- id: EV-E-080
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callCreateItemEndpoint
  start_line: 265
  end_line: 318
  observation: Kafka-driven bulk processing calls this same service over HTTP (meitem.service.baseUrl + /item/v4/createitem or /item/v4/warehouse/createitem) with the default "restTemplate" bean; HttpStatusCodeException
    and RestClientException are wrapped in BulkItemUploadException.
  confidence: high
  original_line_range:
    start_line: 265
    end_line: 318
    status: exact
- id: EV-E-081
  file: source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java
  symbol: callWorkflowProgress
  start_line: 379
  end_line: 412
  observation: callWorkflowProgress POSTs the workflow progress path with workflowRestTemplate; RestClientException is logged and item processing continues.
  confidence: high
  original_line_range:
    start_line: 379
    end_line: 412
    status: exact
- id: EV-E-082
  file: source/src/main/java/com/albertsons/meitem/configuration/APIMConfig.java
  symbol: APIMConfig
  start_line: 12
  end_line: 19
  observation: 'APIMConfig binds two root-level maps from configuration: apim (token endpoint url, clientId, clientSecret, grantType) and apimApiHeader (Ocp-Apim-Subscription-Key, Client-ID).'
  confidence: high
  original_line_range:
    start_line: 12
    end_line: 19
    status: exact
- id: EV-E-083
  file: source/src/main/java/com/albertsons/meitem/utils/APIMUtil.java
  symbol: getAPIMToken
  start_line: 30
  end_line: 58
  observation: getAPIMToken POSTs a form (client_id, client_secret, grant_type from the apim map) to apim.url with the default "restTemplate" bean on every call; no token cache; any exception is logged
    and an empty token string is returned.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 58
    status: exact
- id: EV-E-084
  file: source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java
  symbol: passInfoToDCAT
  start_line: 43
  end_line: 72
  observation: passInfoToDCAT PUTs image URLs to dcatUpdateImageURL with the default "restTemplate" bean; only HttpStatusCodeException is caught (ResourceAccessException and other RestClientException types
    propagate).
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 72
    status: exact
- id: EV-E-085
  file: source/src/main/java/com/albertsons/meitem/utils/DCATUtil.java
  symbol: Ocp-Apim-Subscription-Key
  start_line: 97
  end_line: 106
  observation: 'DCAT update headers: Authorization Bearer <APIM token>, Ocp-Apim-Subscription-Key and Client-ID from apimApiHeader, vendor media type application/vnd.safeway.config.master.product.v1+json.
    This is the only repository call site that sets the APIM subscription-key header.'
  confidence: high
  original_line_range:
    start_line: 97
    end_line: 106
    status: exact
- id: EV-E-086
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageServiceImpl.java
  symbol: imageUrlsToDCAT
  start_line: 1059
  end_line: 1077
  observation: imageUrlsToDCAT (toggle-gated) obtains a new APIM token and calls passInfoToDCAT in the same request; the DCAT outcome is stored as egress info (SUCCESSFUL/FAILURE).
  confidence: high
  original_line_range:
    start_line: 1059
    end_line: 1077
    status: exact
- id: EV-E-087
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageMetaDataServiceImpl.java
  symbol: getBPNFromAPIMURL
  start_line: 60
  end_line: 68
  observation: 'ItemImageMetaDataServiceImpl injects the default restTemplate as imageRestTemplate; getBPNFromAPIMURL is bound from configuration but has no reader in production code (2 occurrences: annotation
    and field).'
  confidence: high
  original_line_range:
    start_line: 60
    end_line: 68
    status: exact
- id: EV-E-088
  file: source/src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java
  symbol: getBPNFromDCAT
  start_line: 44
  end_line: 68
  observation: getBPNFromDCAT POSTs to getBPNFromDCATURL (${DCAT_BPN_URL}) without APIM subscription-key or bearer headers; catches HttpStatusCodeException and URISyntaxException only and returns null bpn
    on those.
  confidence: high
  original_line_range:
    start_line: 44
    end_line: 68
    status: exact
- id: EV-E-089
  file: source/src/main/java/com/albertsons/meitem/utils/ImageTemplateUtil.java
  symbol: validateImageTemplateUrlCommon
  start_line: 164
  end_line: 179
  observation: Image URL validation uses java.net.HttpURLConnection HEAD with no setConnectTimeout/setReadTimeout calls.
  confidence: high
  original_line_range:
    start_line: 164
    end_line: 179
    status: exact
- id: EV-E-090
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: liquibaseUpdate
  start_line: 46
  end_line: 48
  observation: LiquibaseService (Profile !test) has its @PostConstruct commented out, so the GitHub HttpURLConnection calls in getDeploymentList are not reached at startup by repository evidence.
  confidence: high
  original_line_range:
    start_line: 46
    end_line: 48
    status: exact
- id: EV-E-091
  file: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java
  symbol: openConnection
  start_line: 89
  end_line: 101
  observation: getDeploymentList opens HttpURLConnection to gitHubWorkflowUrl with a bearer token and no timeouts.
  confidence: high
  original_line_range:
    start_line: 89
    end_line: 101
    status: exact
- id: EV-E-092
  file: source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java
  symbol: Retryable
  start_line: 350
  end_line: 350
  observation: The only declarative retries in production code are 9 @Retryable annotations on Mongo exception types (MongoCommandException, UncategorizedMongoDbException) using saveDraft.retry.*; none
    target HTTP client exceptions.
  confidence: high
  original_line_range:
    start_line: 350
    end_line: 350
    status: exact
- id: EV-E-093
  file: source/build.gradle
  symbol: spring-boot-starter-webflux
  start_line: 47
  end_line: 66
  observation: Build declares spring-retry 1.3.1, spring-boot-starter-webflux, and spring-webflux 6.1.14 explicitly; no resilience4j, Hystrix, Feign, OkHttp (main), or Apache HttpClient client dependency
    is declared (absence by os.walk scan).
  confidence: high
  original_line_range:
    start_line: 47
    end_line: 66
    status: exact
- id: EV-E-094
  file: source/src/main/java/com/albertsons/meitem/MeitemApplication.java
  symbol: EnableRetry
  start_line: 16
  end_line: 17
  observation: Application enables @Async and spring-retry (@EnableRetry).
  confidence: high
  original_line_range:
    start_line: 16
    end_line: 17
    status: exact
- id: EV-E-095
  file: source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemImageMetaDataServiceImpl.java
  symbol: validateImageTemplateUrl
  start_line: 191
  end_line: 191
  observation: Image template URL validation (HttpURLConnection HEAD, EV-E-089) is called per image URL from ItemImageMetaDataServiceImpl.
  confidence: high
  original_line_range:
    start_line: 191
    end_line: 191
    status: exact
- id: EV-E-096
  file: application-context/application-architecture-context.yml
  symbol: Ocp-Apim-Subscription-Key
  start_line: 205
  end_line: 209
  observation: 'Approved context (not repository implementation evidence) declares apim in_scope with rationale: calls DCAT APIs through APIM using Ocp-Apim-Subscription-Key (APIMConfig, DCATUtil); repository
    owns APIM API definitions under apim/.'
  confidence: high
  original_line_range:
    start_line: 205
    end_line: 209
    status: exact
- id: EV-E-097
  file: application-context/application-architecture-context.yml
  symbol: 'apim: required'
  start_line: 306
  end_line: 311
  observation: 'Approved context platform capability expectations: jvm-runtime required, aks-istio optional, apim required, appgateway-glb not_expected, azure-functions not_expected.'
  confidence: high
  original_line_range:
    start_line: 306
    end_line: 311
    status: exact
- id: EV-E-098
  file: source/src/main/java/com/albertsons/meitem/clients/VendorServiceClient.java
  symbol: callVendorPermissionApi
  start_line: 91
  end_line: 123
  observation: callVendorPermissionApi GETs vendorApi.baseUrl + permissionUri on the @Primary WebClient with the caller Authorization header and an API version header; block() without a Duration; exceptions
    are logged and rethrown.
  confidence: high
  original_line_range:
    start_line: 91
    end_line: 123
    status: exact
- id: EV-E-099
  file: source/src/main/resources/application-oauth2.properties
  symbol: azure.token.uri
  start_line: 7
  end_line: 12
  observation: 'OAuth2 client properties (loaded by OAuth2SecurityConfig @PropertySource only when that configuration is active): issuer-uri ${AZURE_ISSUER_URI}, redirect-uri, azure.aad.grant-type default
    authorization_code, azure.token.uri ${AZURE_TOKEN_URI}.'
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 12
    status: exact
- id: EV-E-100
  file: source/build.gradle
  symbol: spring-boot-starter-test
  start_line: 101
  end_line: 108
  observation: 'Test dependency pins: spring-boot-starter-test 2.5.4 (declared against Boot 3.3.4 production plugin), spring-kafka-test 3.2.4, mockito-core 4.5.1, flapdoodle embed mongo 3.5.4, reactor-test
    3.6.0, spring-security-test, okhttp3 mockwebserver/okhttp 4.9.3.'
  confidence: high
  original_line_range:
    start_line: 101
    end_line: 108
    status: exact
- id: EV-E-101
  file: source/build.gradle
  symbol: junit-jupiter-api
  start_line: 114
  end_line: 119
  observation: JUnit Jupiter 5.9.2 api/engine; springdoc webmvc-ui 2.4.0; togglz-testing and togglz-junit 3.1.2 (togglz runtime is 4.4.0).
  confidence: high
  original_line_range:
    start_line: 114
    end_line: 119
    status: exact
- id: EV-E-102
  file: source/src/test/java/com/albertsons/meitem/service/ItemEventServiceImplTest.java
  symbol: MockWebServer
  start_line: 128
  end_line: 137
  observation: MockWebServer is started once per class in ItemEventServiceImplTest (the only MockWebServer usage in the test tree).
  confidence: high
  original_line_range:
    start_line: 128
    end_line: 137
    status: exact
- id: EV-E-103
  file: source/src/test/java/com/albertsons/meitem/service/ItemEventServiceImplTest.java
  symbol: setResponseCode
  start_line: 715
  end_line: 716
  observation: The only enqueued MockWebServer response is HTTP 200; no 5xx, delay, or disconnect responses are enqueued.
  confidence: high
  original_line_range:
    start_line: 715
    end_line: 716
    status: exact
- id: EV-E-104
  file: source/src/test/java/com/albertsons/meitem/interceptor/TogglzHelperTest.java
  symbol: package com.albertsons.meitem.interceptor
  start_line: 1
  end_line: 3
  observation: TogglzHelperTest is commented out line-by-line from line 1 (no live class; 10 @Test tokens all inside comments).
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 3
    status: exact
- id: EV-E-105
  file: source/src/test/java/com/albertsons/meitem/configuration/TestKafkaConfig.java
  symbol: EmbeddedKafkaBroker
  start_line: 9
  end_line: 20
  observation: TestKafkaConfig references EmbeddedKafkaBroker for a producer factory; the file has no @Test methods and no test class in the tree uses @EmbeddedKafka.
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 20
    status: exact
- id: EV-E-106
  file: source/src/test/java/com/albertsons/meitem/configuration/TestMongoConfig.java
  symbol: MongodStarter
  start_line: 4
  end_line: 9
  observation: TestMongoConfig wires flapdoodle embedded Mongo; it contains no @Test methods.
  confidence: high
  original_line_range:
    start_line: 4
    end_line: 9
    status: exact
- id: EV-E-107
  file: source/src/test/java/com/albertsons/meitem/repository/mongo/GenericItemRepositoryTest.java
  symbol: DataMongoTest
  start_line: 27
  end_line: 27
  observation: GenericItemRepositoryTest is the single live @DataMongoTest class.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 27
    status: exact
- id: EV-E-108
  file: source/src/test/java/com/albertsons/meitem/service/ItemSpotlightDashboardServiceImplTest.java
  symbol: SpringBootTest
  start_line: 49
  end_line: 49
  observation: ItemSpotlightDashboardServiceImplTest is the single live @SpringBootTest class.
  confidence: high
  original_line_range:
    start_line: 49
    end_line: 49
    status: exact
- id: EV-E-109
  file: source/src/test/java/com/albertsons/meitem/clients/workflow/WorkflowServiceClientTest.java
  symbol: StepVerifier
  start_line: 361
  end_line: 361
  observation: WorkflowServiceClientTest (46 live tests) uses mocked RestTemplate responses and exceptions plus StepVerifier; it is the only StepVerifier user.
  confidence: high
  original_line_range:
    start_line: 361
    end_line: 361
    status: exact
- id: EV-E-110
  file: source/src/test/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImplTest.java
  symbol: HttpServerErrorException
  start_line: 337
  end_line: 337
  observation: BulkItemProcessingServiceImplTest stubs mocked RestTemplate calls with HttpServerErrorException (5xx) for the create-item self-call path.
  confidence: high
  original_line_range:
    start_line: 337
    end_line: 337
    status: exact
- id: EV-E-111
  file: source/src/test/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemUploadKafkaProducerImplTest.java
  symbol: failedFuture
  start_line: 214
  end_line: 214
  observation: Kafka producer tests complete the send future exceptionally (mocked KafkaTemplate).
  confidence: high
  original_line_range:
    start_line: 214
    end_line: 214
    status: exact
- id: EV-E-112
  file: source/src/test/java/com/albertsons/meitem/repository/db2/ItemDB2RepositoryTest.java
  symbol: DataAccessException
  start_line: 84
  end_line: 101
  observation: ItemDB2RepositoryTest (96 live tests) mocks NamedParameterJdbcTemplate; this example stubs successful JDBC returns and asserts ProductCreateException from saveItem. Most DataAccessException
    mentions in the class are throws clauses rather than injected JDBC failures.
  confidence: medium
  original_line_range:
    start_line: 84
    end_line: 101
    status: exact
- id: EV-E-113
  file: source/src/test/java/com/albertsons/meitem/service/mongo/impl/ItemMongoServiceImplTest.java
  symbol: DuplicateKeyException
  start_line: 966
  end_line: 966
  observation: ItemMongoServiceImplTest stubs a DuplicateKeyException from a mocked request getter to drive an error path (not a repository write failure).
  confidence: medium
  original_line_range:
    start_line: 966
    end_line: 966
    status: exact
- id: EV-E-114
  file: source/src/test/java/com/albertsons/meitem/service/ItemLockServiceImplTest.java
  symbol: ItemLock
  start_line: 37
  end_line: 37
  observation: ItemLockServiceImplTest (26 live tests) covers item lock service behavior with mocked repositories.
  confidence: medium
  original_line_range:
    start_line: 37
    end_line: 37
    status: exact
- id: EV-E-115
  file: source/src/test/resources/application-test.yml
  symbol: validation-exclude
  start_line: 82
  end_line: 86
  observation: Test profile sets the token header to authorization-msp and lists validation-exclude URLs; forbidden URLs default to /item/togglz-console/edit.
  confidence: high
  original_line_range:
    start_line: 82
    end_line: 86
    status: exact
- id: EV-E-116
  file: source/src/test/java/com/albertsons/meitem/exception/GlobalExceptionHandlerTest.java
  symbol: GlobalExceptionHandler
  start_line: 27
  end_line: 27
  observation: GlobalExceptionHandlerTest (22 live tests) exercises handler-to-status mappings directly.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 27
    status: exact
- id: EV-E-201
  file: source/src/main/java/com/albertsons/meitem/controller/item/common/GtinValidationCommonController.java
  symbol: GtinValidationCommonController
  start_line: 24
  end_line: 32
  observation: 'Representative controller for group common: GtinValidationCommonController (RestController; class-level path /; 1 operations: 1 POST).'
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 32
    status: exact
- id: EV-E-202
  file: source/src/main/java/com/albertsons/meitem/controller/item/create/CreateItemController.java
  symbol: CreateItemController
  start_line: 21
  end_line: 23
  observation: 'Representative controller for group create: CreateItemController (RestController; class-level path none; 6 operations: 6 POST).'
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 23
    status: exact
- id: EV-E-203
  file: source/src/main/java/com/albertsons/meitem/controller/item/egw/EnrichmentGatewayController.java
  symbol: EnrichmentGatewayController
  start_line: 30
  end_line: 31
  observation: 'Representative controller for group egw: EnrichmentGatewayController (RestController; class-level path none; 5 operations: 3 POST, 1 PUT, 1 DELETE).'
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 31
    status: exact
- id: EV-E-204
  file: source/src/main/java/com/albertsons/meitem/controller/item/ingredients/IngredientsController.java
  symbol: IngredientsController
  start_line: 21
  end_line: 23
  observation: 'Representative controller for group ingredients: IngredientsController (RestController; class-level path none; 5 operations: 2 GET, 1 PUT, 2 DELETE).'
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 23
    status: exact
- id: EV-E-205
  file: source/src/main/java/com/albertsons/meitem/controller/item/internal/InternalController.java
  symbol: InternalController
  start_line: 29
  end_line: 31
  observation: 'Representative controller for group internal: InternalController (RestController; class-level path none; 4 operations: 1 GET, 2 POST, 1 PUT).'
  confidence: high
  original_line_range:
    start_line: 29
    end_line: 31
    status: exact
- id: EV-E-206
  file: source/src/main/java/com/albertsons/meitem/controller/item/maintenance/MaintenanceHierarchyController.java
  symbol: MaintenanceHierarchyController
  start_line: 26
  end_line: 28
  observation: 'Representative controller for group maintenance: MaintenanceHierarchyController (RestController; class-level path none; 8 operations: 3 GET, 4 POST, 1 PUT).'
  confidence: high
  original_line_range:
    start_line: 26
    end_line: 28
    status: exact
- id: EV-E-207
  file: source/src/main/java/com/albertsons/meitem/controller/item/nutritioninfo/ItemIngredientNutritionInfoController.java
  symbol: ItemIngredientNutritionInfoController
  start_line: 13
  end_line: 15
  observation: 'Representative controller for group nutritioninfo: ItemIngredientNutritionInfoController (RestController; class-level path none; 3 operations: 2 GET, 1 PUT).'
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 15
    status: exact
- id: EV-E-208
  file: source/src/main/java/com/albertsons/meitem/controller/item/validations/ItemErrorController.java
  symbol: ItemErrorController
  start_line: 14
  end_line: 15
  observation: 'Representative controller for group validations: ItemErrorController (RestController; class-level path none; 1 operations: 1 GET).'
  confidence: high
  original_line_range:
    start_line: 14
    end_line: 15
    status: exact
- id: EV-E-209
  file: source/src/main/java/com/albertsons/meitem/controller/item/warehouse/WarehouseDistributionController.java
  symbol: WarehouseDistributionController
  start_line: 18
  end_line: 21
  observation: 'Representative controller for group warehouse: WarehouseDistributionController (RestController; class-level path none; 3 operations: 2 POST, 1 PUT).'
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 21
    status: exact
```

## Evidence Gaps

```yaml
evidence_gaps_E:
- id: EG-E-001
  topic: endpoint resolution
  gap: Actual base URLs for all environment-supplied endpoint aliases (UA-E-001..022) are not in the repository; regional endpoint selection per active region cannot be observed.
  needed_from: deployment configuration owner
  related:
  - UA-E-001
- id: EG-E-002
  topic: APIM traversal
  gap: Whether workflow, legacy, batch, IMT, Enrichment Gateway, vendor, partner pod, and DCAT BPN calls traverse APIM, an internal ingress, or direct service DNS cannot be determined from code; only the
    DCAT update call carries APIM headers.
  needed_from: application architecture / platform team
  related:
  - OD-E-001
  - OD-E-014
- id: EG-E-003
  topic: inbound topology
  gap: Inbound traffic path in front of /item (APIM, App Gateway, Istio ingress) is external; apim/ swagger and vars files are a disabled-domain deployment definition and were not used to derive gateway
    behavior.
  needed_from: platform team
- id: EG-E-004
  topic: client library defaults
  gap: Effective Reactor Netty pool size, pending-acquire timeout, idle eviction, and JDK HttpURLConnection timeouts depend on library versions and JVM system properties (reactor.netty.*, sun.net.client.*)
    that are not set in repository configuration; container JVM arguments are in a disabled domain.
  needed_from: runtime configuration owner
  related:
  - CL-E-001
  - CL-E-003
  - CL-E-006
- id: EG-E-005
  topic: servlet container capacity
  gap: Tomcat max threads, accept count, max connections, and connection timeout are not set in application.yml; effective values depend on framework defaults or deployment environment variables.
  needed_from: deployment configuration owner
  related:
  - EV-E-001
- id: EG-E-006
  topic: partner pod subscription key
  gap: Whether the partner pod email endpoint is an APIM product (header named subscriptionKey) is not determinable.
  needed_from: partner pod owner
  related:
  - OD-E-010
- id: EG-E-007
  topic: APIM token lifetime
  gap: APIM token lifetime and rate limits for the token endpoint are external; code requests a token per DCAT push.
  needed_from: APIM owner
  related:
  - OD-E-012
```

## Uncertainties

```yaml
uncertainties_E:
- id: UNC-E-001
  item: BulkItemProcessingServiceImpl RestTemplate injection
  detail: '@Qualifier on final fields with Lombok @RequiredArgsConstructor and no lombok.config; injection resolves by constructor parameter name (restTemplate, workflowRestTemplate) if compiled with -parameters.
    Not build-verified.'
  evidence_refs:
  - EV-E-079
  confidence: medium
- id: UNC-E-002
  item: JWKSet.load(URL) defaults
  detail: Nimbus JWKSet.load(URL) default connect/read timeouts and size limit were not verified from the jar on the classpath.
  evidence_refs:
  - EV-E-010
  confidence: medium
- id: UNC-E-003
  item: framework exception status mapping
  detail: Resolution of framework exceptions (405, 415, missing parameter, upload size, unknown path NoResourceFoundException in Spring Framework 6.1) by the catch-all Exception handler is inferred from
    Spring MVC resolver ordering, not runtime-verified.
  evidence_refs:
  - EV-E-016
  confidence: medium
- id: UNC-E-004
  item: test classpath resolution
  detail: spring-boot-starter-test 2.5.4 and mockito-core 4.5.1 are declared against a Boot 3.3.4 build; the resolved test classpath versions were not computed (no build executed).
  evidence_refs:
  - EV-E-100
  confidence: medium
- id: UNC-E-005
  item: APIM definitions vs code
  detail: Swagger operation count (248 per environment) differs from controller mapping annotations (261); multi-path mappings, excluded endpoints, or definition lag were not distinguished.
  evidence_refs: []
  confidence: low
- id: UNC-E-006
  item: OAuth2 client registration
  detail: application-oauth2.properties is loaded via @PropertySource on the conditional OAuth2SecurityConfig; whether issuer-uri discovery runs when security.enabled=false was not verified.
  evidence_refs:
  - EV-E-013
  - EV-E-099
  confidence: low
```

## Composer Notes

* ID formats: evidence `EV-E-NNN` (EV-E-201 and later are generated representative-controller items), inbound contracts `IN-E-NNN`, outbound dependencies `OD-E-NNN`, client constructions `CL-E-NNN`, endpoint aliases `UA-E-NNN`, inbound path components `INP-E-NNN`, gaps `EG-E-NNN`, uncertainties `UNC-E-NNN`.
* `repository_observed_interactions` here carries only `inbound_contracts`, `direct_outbound_dependencies`, and `unresolved_endpoint_aliases`; merge with topic C (state stores), D (events), and F (schedules, Blob).
* Approved context (EV-E-096, EV-E-097) is cited separately from repository evidence. APIM context and repository evidence are consistent for the DCAT update path; the BPN lookup bypassing APIM headers is a recorded observation, not an architecture conflict.
* Redaction notice: `source/src/test/resources/application-test.yml` contains a storage account key in a connection string and a SAS signature in `blobStorageUrl`. No excerpt from those lines appears in this document; do not quote them.
* `source/apim/**` is treated as `deployment_configuration` (disabled): presence, region/environment counts, and swagger path/operation counts only.
* Health and actuator tests (HealthCheckControllerTest) are counted here and owned by topic G. Tomcat/config absence beyond what EV-E-001 shows belongs to topic B.
* Test method names are not quoted in prose; evidence symbols use class names or exception tokens.
