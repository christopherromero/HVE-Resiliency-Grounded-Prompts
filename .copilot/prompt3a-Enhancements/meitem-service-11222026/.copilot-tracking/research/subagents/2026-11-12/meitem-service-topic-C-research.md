<!-- markdownlint-disable-file -->
# Topic C Research: Data Stores (MongoDB and IBM Db2), State, Consistency, Concurrency, Identity

Step 1 inventory topic subagent C for meitem-service (assessment workspace meitem-service-11122026). Discovery only. Repository root is `source/` (Spring Boot 3.3.4, Java 17). All line numbers were resolved by script against raw file lines; counts and absence statements come from `os.walk` scans of `source/src/main/java` (1430 Java files) and `source/src/main/resources` plus `source/build.gradle` (1582 scanned files in total), excluding `.git`, `build`, `.gradle`, `target` and `out`.

## Research Questions

1. How are MongoDB clients, templates, factories, transaction managers and repositories constructed, and which settings are applied or left to the URI and driver defaults?
2. What `mongodb_scope_bindings` apply per production integration, and what is the secondary database?
3. Where does production code write to MongoDB and Db2, grouped by business area?
4. What transaction, concurrency, identity, uniqueness, retry and read-after-write mechanisms exist?
5. Which Atlas Global Cluster contract fields (owningRegion, shard keys, regional URIs) appear in the repository?
6. How is Liquibase wired, and what is the Db2 datasource construction and role?
7. Which facts feed `kafka_scenario_inputs`, `direct_state_stores` and the State and Consistency section?

## Topic Metadata

```yaml
topic_c_metadata:
  topic: C
  title: 'Data stores: MongoDB (primary/secondary) and IBM Db2 (JDBC); state, consistency, concurrency, identity'
  assessment_workspace: meitem-service-11122026
  repository_root: source
  phase: inventory
  evidence_id_prefix: EV-C-
  governing_inputs_read:
  - .github/copilot-instructions.md
  - prompts/01-create-inventory-hve-task-researcher.prompt.md
  - grounding/dependencies/springboot-mongodb.md
  - grounding/governance/shared-service-assessment-scope-schema.yml
  - grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  - application-context/application-architecture-context.yml
  - application-context/designs/Atlas-design.md
  - application-context/designs/Processing-design.md
  scan_method: os.walk filesystem scans (gitignore not honored) plus script-verified anchor ranges
  scanned_file_count: 1582
  main_java_file_count: 1430
  disabled_domain_files_used: none (container, CI/CD, deployment and APIM files were not inspected for this topic)
```

## MongoDB Client Construction

Three production MongoDB client paths exist in repository code: the `@Primary` client and template in `MongoConfig` (EV-C-001..EV-C-006), the secondary client and template in `MongoConfigSecondary` (EV-C-007..EV-C-010), and a Liquibase connection opened by `LiquibaseConfig` (EV-C-014). Togglz state uses the secondary client (EV-C-012). Every client is created with `MongoClients.create(new ConnectionString(urlPrefix + username + ':' + password + '@' + host))` and no `MongoClientSettings` builder; a scan for `MongoClientSettings.builder`, `applyToConnectionPoolSettings`, `applyToSocketSettings`, `applyToClusterSettings` and `MongoClientSettingsBuilderCustomizer` returned 0 hits. All option values therefore come from the env-supplied `MONGODB_URL_PREFIX`/`MONGODB_HOST` text (unresolved, EV-C-011) or driver defaults. No `spring.data.mongodb.*` or `spring.mongodb.*` key exists in production configuration (key scan: none).

```yaml
mongodb_client_inventory:
  clients:
  - client_id: MDB-CLIENT-001
    bean: mongoClient (@Primary)
    class: source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java
    construction: MongoClients.create(new ConnectionString(urlPrefix + username + ':' + password + '@' + host))
    config_keys:
    - mongodb.primary.urlPrefix
    - mongodb.primary.username
    - mongodb.primary.password
    - mongodb.primary.host
    - mongodb.primary.name
    env_placeholders:
    - MONGODB_URL_PREFIX
    - MONGODB_USER_NAME
    - MONGODB_PWD
    - MONGODB_HOST
    - MONGODB_NAME
    templates:
    - mongoTemplate (@Primary, SessionSynchronization.ALWAYS, own internal database factory)
    database_factory_bean: mongoDatabaseFactory (SimpleMongoClientDatabaseFactory, used only by mongoTransactionManager)
    transaction_manager: mongoTransactionManager (@Primary MongoTransactionManager)
    repositories_bound: com.albertsons.meitem.repository.* (except mongoSecondary) and external com.albertsons.meitem.commonlib.repository.* (except validation)
    profile: '!test'
    evidence_refs:
    - EV-C-001
    - EV-C-002
    - EV-C-003
    - EV-C-004
    - EV-C-005
    - EV-C-006
    - EV-C-011
  - client_id: MDB-CLIENT-002
    bean: mongoClientSecondary
    class: source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java
    construction: StringBuilder concatenation of the same pattern, MongoClients.create(new ConnectionString(...))
    config_keys:
    - mongodb.secondary.urlPrefix
    - mongodb.secondary.username
    - mongodb.secondary.password
    - mongodb.secondary.host
    - mongodb.secondary.name
    env_placeholders:
    - MONGODB_URL_PREFIX
    - MONGODB_USER_NAME_SECONDARY
    - MONGODB_PWD_SECONDARY
    - MONGODB_HOST
    - MONGODB_NAME_SECONDARY
    templates:
    - mongoTemplateSecondary (SessionSynchronization.ALWAYS)
    transaction_manager: none declared for the secondary database
    other_consumers:
    - togglz MongoStateRepository (ToggleConfig, collection ${TOGGLE_COLLECTION:feature-toggle}, togglz-mongodb 4.4.0 EV-C-028)
    repositories_bound: com.albertsons.meitem.repository.mongoSecondary.* and external com.albertsons.meitem.commonlib.repository.validation.*
    profile: '!test'
    evidence_refs:
    - EV-C-007
    - EV-C-008
    - EV-C-009
    - EV-C-010
    - EV-C-011
    - EV-C-012
    - EV-C-013
  - client_id: MDB-CLIENT-003
    bean: database (MongoLiquibaseDatabase) and liquibase
    class: source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java
    construction: liquibase-mongodb MongoConnection.open(urlPrefix + liquibase.username:password + '@' + mongodb.host + '/' + mongodb.name, MongoClientDriver)
    config_keys:
    - mongodb.primary.urlPrefix
    - liquibase.username
    - liquibase.password
    - mongodb.host
    - mongodb.name
    notes: mongodb.host and mongodb.name have no key in production YAML or properties; changelog has no active changeSets and the update trigger is commented out
    profile: '!test'
    evidence_refs:
    - EV-C-014
    - EV-C-015
    - EV-C-016
    - EV-C-017
  settings_applied_in_code:
    connect_timeout: not set
    socket_timeout: not set
    server_selection_timeout: not set
    max_pool_size: not set
    min_pool_size: not set
    max_wait_time: not set
    max_connection_idle_time: not set
    retry_writes: not set
    retry_reads: not set
    read_preference: not set
    read_concern: not set
    write_concern: not set (template WriteConcern and WriteConcernResolver also absent)
    app_name: not set
    compressors: not set
    tls: not set
    operation_time_limit: maxTime(meitem.gtin-search.max-execution-millis, default 3000 ms) on GTIN search aggregations only (EV-C-078, EV-C-079)
    source_of_values: only the env-supplied MONGODB_URL_PREFIX/MONGODB_HOST string (unresolved) or MongoDB Java driver defaults
  scan_counts:
    MongoClientSettings_builder_or_customizer: 0
    ReadPreference_ReadConcern_WriteConcern_tokens: 0
    ReactiveMongoTemplate_or_reactivestreams: 0
    Mongock: 0
    spring_data_mongodb_keys: 0
  custom_codecs: customcodecs/ DoubleBigDecimalCodec, IntegerDoubleCodec, StringDecimalCodec applied per collection via withCodecRegistry in item-detail reads (EV-C-096); MongoCustomConversions registers converters on both templates (EV-C-005)
  unused_injection: ItemDetailServiceImpl autowires MongoClient (resolves to @Primary client) but does not call it (EV-C-088)
  spring_boot_autoconfiguration:
    MongoAutoConfiguration: expected to back off (user MongoClient beans present; @ConditionalOnMissingBean) - framework behavior, not verified against the Boot 3.3.4 jar (not cached locally)
    MongoDataAutoConfiguration: expected to back off for MongoDatabaseFactory and MongoTemplate (user beans present)
    LiquibaseAutoConfiguration: excluded explicitly (EV-C-018)
    test_profile: MongoConfig, MongoConfigSecondary and LiquibaseConfig are @Profile(!test); tests use TestMongoConfig with an embedded mongodb:// URI (EV-C-092, test-only)
  observability_note: logging.level MongoTemplate DEBUG in production application.yml (EV-C-095)
```

## MongoDB Scope Bindings

Provider resolution follows `provider_aware_scope_binding`. The approved context declares `dependency_variants.mongodb` source `{provider: atlas, deployment_model: replica_set}` and target `{provider: atlas, deployment_model: global_cluster}`, which maps to `native_mongodb` and service key `mongodb` (in_scope in approved context). The repository proves no URI scheme or host (all placeholders), so the observed variant stays `unknown`. One repository-side indicator is Atlas-specific: `$search` aggregation stages with named search indexes and `autocomplete` operators appear in 9 production lines across GTIN, vendor, corporate and dashboard searches (EV-C-077). Atlas Search is an Atlas capability, so this indicator is consistent with the approved provider; it is recorded as an indicator, not as proof of deployed topology. The secondary database is a second database name with separate credentials on the same `MONGODB_HOST` and `MONGODB_URL_PREFIX`; it holds JSON schema validation documents, togglz feature state and togglz audit logs.

```yaml
mongodb_scope_bindings:
- integration_id: MDB-INT-001
  standard_id: SPRINGBOOT-MONGODB
  client_bean: mongoClient / mongoTemplate (@Primary)
  database_name_key: mongodb.primary.name (${MONGODB_NAME})
  api_variant: native_mongodb
  api_variant_source: approved_context dependency_variants.mongodb.target.provider=atlas
  observed_variant: unknown
  observed_provider_evidence: no URI scheme or host in repository; Atlas Search $search stages used (EV-C-077)
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: authoritative item draft (transient*), live item (itemoverview, corporate, itemdistribution, sellingattributes, compliance, hierarchy), workflow, audit, reference/master data and coordination state
  evidence_refs:
  - EV-C-001
  - EV-C-003
  - EV-C-004
  - EV-C-011
  - EV-C-077
- integration_id: MDB-INT-002
  standard_id: SPRINGBOOT-MONGODB
  client_bean: mongoClientSecondary / mongoTemplateSecondary; togglz MongoStateRepository
  database_name_key: mongodb.secondary.name (${MONGODB_NAME_SECONDARY})
  api_variant: native_mongodb
  api_variant_source: approved_context (same MONGODB_HOST as MDB-INT-001)
  observed_variant: unknown
  observed_provider_evidence: same host and URL prefix placeholders as MDB-INT-001
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: 'configuration and audit state: schema validation documents (read per request), togglz feature state, togglz audit log'
  evidence_refs:
  - EV-C-007
  - EV-C-009
  - EV-C-010
  - EV-C-012
  - EV-C-081
  - EV-C-082
  - EV-C-083
- integration_id: MDB-INT-003
  standard_id: SPRINGBOOT-MONGODB
  client_bean: LiquibaseConfig.database (MongoLiquibaseDatabase)
  database_name_key: mongodb.name (no YAML key; environment lookup)
  api_variant: native_mongodb
  api_variant_source: approved_context (urlPrefix shared with MDB-INT-001)
  observed_variant: unknown
  observed_provider_evidence: connection string built from mongodb.primary.urlPrefix and mongodb.host
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: schema-migration connection opened at startup; changelog has no active changeSets and the update trigger is commented out
  evidence_refs:
  - EV-C-014
  - EV-C-015
  - EV-C-016
  - EV-C-017
```

## Repositories and Collections

```yaml
mongodb_repositories:
  repository_interfaces_in_repo: 104
  mongo_repository_interfaces: 104
  jpa_or_crud_non_mongo_interfaces: 0
  bound_to_primary_template: 102
  bound_to_secondary_template: 2
  secondary_repositories:
  - SchemaValidationSecondaryRepository
  - ItemTogglzAuditlogSecondaryRepository
  custom_impl_or_template_repositories:
  - repository/mongo/impl/CustomItemOverviewRepositoryImpl.java
  - repository/mongo/GtinStoreRepository.java (MongoTemplate aggregate with $search and maxTime)
  - repository/ingredients/IngredientsMongoServiceImpl.java
  external_repository_types_used_for_writes:
  - TransientDistributionRepository
  - ItemCommunicationEventsRepository
  - EgAttributeSourceInfoRepository
  - EgAttributeSourceInfoRepositoryV3
  - ItemWorkflowRepository
  - CommonItemConsumerUnitRepository
  - ItemRepository (Db2, commonlib)
  document_annotations_in_repo_models: 45
  collections_declared_in_repo_models:
  - additionalnutrienttypes
  - attribute
  - attributeauditlog
  - attributeform
  - attributevaluetype
  - brand
  - common-item-attribute
  - communication_comments
  - cscupccrossref
  - distribution_spreadsheet_file_metadata
  - dsdcaterms
  - imtItemInfo
  - ingredient_attributes_file_metadata
  - item_initiator_audit
  - itemattribute
  - itememailtemplates
  - itemerrors
  - itemimagemetadata
  - itemproductionsmic
  - itemtogglzauditlog
  - itemtype
  - maintain_audit
  - maintain_metadata
  - maintain_nonwatchful
  - maintain_pre_live
  - maintain_watchful
  - meitemserviceconfig
  - notification_history
  - requestrevision
  - reviewcomments
  - revisionreasonsquestions
  - sellingattributes
  - tooltipinfo
  - transientsellingattributes
  - user_preferences
  - vendorrolloutconfig
  - vendorwhitelist
  - workflow_history
  external_model_imports:
    com.albertsons.meitem.core.*_import_lines: 2109
    com.albertsons.meitem.commonlib.*_import_lines: 115
  external_model_note: Core write targets (ItemTransientModel, ItemOverviewModel, CreateItemDistributionModel, TransientDistributionModel, ItemLockModel, SchemaValidations and others) come from the meitem-core jar; their @Document, @Indexed, @Version and @Sharded annotations are not visible (EV-C-030, EV-C-061, EV-C-062).
  jakarta_persistence_id_on_mongo_models: 25 Mongo model or DTO classes import jakarta.persistence.Id; no @Entity annotation exists in production code
  files_injecting_mongotemplate: 66
  raw_getcollection_lines: 87
  aggregate_call_lines: 62
  aggregation_query_resources: 'resources/aggregation.queries/*.txt files are not referenced by production code (scan for aggregation.queries and file names: 0 hits)'
```

## Write-Site Catalog

Write sites were counted by receiver type: repository variables whose declared type ends with `Repository`, `MongoTemplate` variables, and raw `MongoCollection` driver calls. The count is a lower bound because writes inside the external jars and writes through differently typed receivers are not counted. All repository receivers are MongoDB repositories (no JPA repository exists). The `findOneAndUpdate` sites are the mock-CIC `counter` increments.

```yaml
mongodb_write_site_catalog:
  total_write_call_sites: 420
  distinct_files: 83
  by_receiver_kind:
    repository: 375
    mongoTemplate: 22
    driver_collection: 23
  by_operation:
    save: 259
    updateFirst: 6
    updateMulti: 5
    saveAll: 40
    delete: 3
    deleteAll: 3
    deleteBy*: 71
    findAndReplace: 8
    upsert: 1
    findAndRemove: 1
    updateOne: 1
    deleteMany: 16
    bulkWrite: 1
    findOneAndUpdate: 5
  by_business_area:
    item_create_cic:
      count: 129
      files: 14
    draft_transient_save:
      count: 89
      files: 17
    distribution:
      count: 75
      files: 13
    maintenance:
      count: 27
      files: 9
    gtin_delete_modify:
      count: 21
      files: 1
    reference_master_and_config:
      count: 21
      files: 8
    bulk_upload_and_file_metadata:
      count: 17
      files: 6
    enrichment_gateway:
      count: 13
      files: 2
    audit_comments_notifications_toggles:
      count: 11
      files: 9
    digital_assets_and_images:
      count: 11
      files: 3
    item_lock:
      count: 6
      files: 1
  top_write_targets:
  - target: DistributionRepository
    sites: 99
  - target: ItemTransientRepository
    sites: 34
  - target: CreateItemOverviewRepository
    sites: 34
  - target: MongoCollection
    sites: 23
  - target: MongoTemplate
    sites: 22
  - target: CreateItemDistributionRepository
    sites: 21
  - target: SellingAttributesRepository
    sites: 18
  - target: SaveHierarchyRepository
    sites: 11
  - target: TransientSellingAttributesRepository
    sites: 11
  - target: ComplianceRepository
    sites: 10
  - target: IngredientsRepository
    sites: 7
  - target: HierarchyV2Repository
    sites: 7
  - target: CreateItemComplianceRepository
    sites: 7
  - target: TransientDistributionRepository
    sites: 6
  - target: ItemHierarchyRepository
    sites: 6
  conditional_or_atomic_write_patterns:
    upsert_by_business_key:
    - CommonItemAttributeServiceImpl.createCommonItemAttribute upsert + $setOnInsert by itemId (EV-C-064)
    - ImtServiceImpl UpdateOneModel upsert(true) bulkWrite (EV-C-068, EV-C-069)
    conditional_multi_update:
    - AttributeServiceImpl.updateAttributeStatus updateMulti where status SCHD and effectiveDate <= now (EV-C-074)
    atomic_counter:
    - 'counter collection findOneAndUpdate $inc seq on {name: CIC} (mock CIC, 5 call sites) (EV-C-039, EV-C-080)'
    - bulk upload pipeline updateOne $add/$ifNull (EV-C-065)
    whole_document_replace_without_version_predicate:
    - repository.save on loaded documents (259 save sites)
    - findAndReplace by _id or query (8 sites) (EV-C-063, EV-C-067)
    read_modify_write_without_condition:
    - item lock acquire/release (EV-C-056)
    - stale lock cleanup (EV-C-057)
    - bulk upload error count (EV-C-066)
    - brand update (EV-C-067)
    multi_collection_sequences_without_transaction:
    - 'GTIN delete: 16 deleteMany calls across 14 collections (EV-C-070)'
    - EG pipeline two-collection patch (EV-C-071)
    - transient/corporate cleanup deletes (EV-C-073)
  key_write_evidence:
  - EV-C-033
  - EV-C-034
  - EV-C-038
  - EV-C-039
  - EV-C-040
  - EV-C-042
  - EV-C-043
  - EV-C-045
  - EV-C-046
  - EV-C-047
  - EV-C-056
  - EV-C-057
  - EV-C-063
  - EV-C-064
  - EV-C-065
  - EV-C-066
  - EV-C-067
  - EV-C-068
  - EV-C-069
  - EV-C-070
  - EV-C-071
  - EV-C-072
  - EV-C-073
  - EV-C-074
  - EV-C-083
```

## Transactions and Multi-Store Writes

Two transaction managers exist: `mongoTransactionManager` (`@Primary`, `MongoTransactionManager` over the `mongoDatabaseFactory` bean) and `db2TransactionManager` (`DataSourceTransactionManager` over `db2DataSource`). An unqualified `@Transactional` resolves to the `@Primary` Mongo manager. No `ClientSession`, `withTransaction`, `startSession` or `TransactionTemplate` usage exists (0 hits). Item creation writes Db2 and MongoDB in sequence: CIC generation and SIMS inserts in Db2 come first, Mongo live collections follow, and failures are compensated by deleting CICs from Db2 (EV-C-042). The V3 path wraps the Db2 save in a `db2TransactionManager` REQUIRES_NEW transaction and calls a Mongo `NESTED` method inside it (EV-C-040, EV-C-041); the V1/V2 path runs Db2 inserts inside a Mongo REQUIRES_NEW scope with no Db2 transaction (EV-C-043, EV-C-044). Kafka publication to Optiva and the legacy SIMS HTTP update happen after create returns, outside both transactions (EV-C-091; topic D owns Kafka detail).

```yaml
transactions:
  transaction_managers:
  - bean: mongoTransactionManager
    type: MongoTransactionManager
    primary: true
    factory: mongoDatabaseFactory bean
    evidence_refs:
    - EV-C-006
  - bean: db2TransactionManager
    type: DataSourceTransactionManager
    primary: false
    datasource: db2DataSource
    evidence_refs:
    - EV-C-020
  template_session_synchronization: ALWAYS on both mongoTemplate and mongoTemplateSecondary (EV-C-004, EV-C-010)
  transactional_annotation_count: 33
  transactional_by_manager:
    default_primary(mongoTransactionManager): 27
    mongoTransactionManager: 2
    db2TransactionManager: 4
  programmatic_transactions:
    ClientSession_withTransaction_TransactionTemplate_hits: 0
  notable_boundaries:
  - method: ItemMongoServiceImpl.saveDraft
    manager: default (@Primary Mongo)
    propagation: REQUIRED
    evidence_refs:
    - EV-C-051
  - method: DistributionServiceImpl.saveDistribution
    manager: default (@Primary Mongo)
    propagation: REQUIRED
    retry: '@Retryable Mongo exceptions'
    evidence_refs:
    - EV-C-053
  - method: CreateItemTransactionService.createDistributions / createItem / saveItemDataV3 / generateCICAndUpdateCollection
    manager: default (@Primary Mongo)
    propagation: REQUIRES_NEW
    evidence_refs:
    - EV-C-044
  - method: CreateItemTransactionV3Service.generateCICAndUpdateCollection, saveItemDataV3
    manager: db2TransactionManager
    propagation: REQUIRES_NEW
    evidence_refs:
    - EV-C-038
    - EV-C-040
  - method: CommonItemServiceV3Impl.updateLiveCollections
    manager: mongoTransactionManager
    propagation: NESTED
    evidence_refs:
    - EV-C-041
  - method: DiscontinuedDivisionService.processDiscontinuedDivisionsForSims
    manager: db2TransactionManager
    propagation: REQUIRES_NEW
    evidence_refs:
    - EV-C-045
  - method: MaintenanceSimsService.updateSimsForMaintenance
    manager: db2TransactionManager
    propagation: NESTED
    evidence_refs:
    - EV-C-046
  - method: MaintenanceHierarchyServiceImpl.getTransientDistributionWithIndependentTransaction
    manager: mongoTransactionManager
    propagation: REQUIRES_NEW
    evidence_refs:
    - EV-C-055
  multi_store_write_methods:
  - flow: V2 item create (CreateItemServiceImpl -> CreateItemTransactionService)
    order:
    - 'Db2: generateAndSaveCIC (external ItemDB2ServiceV2)'
    - 'Db2: createCSC / saveData / saveItemV1'
    - 'Mongo: overview, compliance, hierarchy, CSC-UPC, corporate, itemdistribution, transient cleanup'
    - 'Db2 compensation on failure: deleteInvalidCics'
    - 'Mongo compensation on CicGenerationException: deleteCorporateData'
    atomic_across_stores: false
    evidence_refs:
    - EV-C-042
    - EV-C-043
    - EV-C-044
  - flow: V3 item create (CreateItemTransactionV3Service)
    order:
    - 'Db2 tx REQUIRES_NEW: generateAndSaveCIC'
    - 'Db2 tx REQUIRES_NEW: saveData'
    - 'Mongo NESTED inside Db2 tx: updateLiveCollections'
    - 'Mongo: itemWorkflow and itemdistribution filter writes (toggle SIMS_RESALE_STATUS_SYNC)'
    atomic_across_stores: false
    evidence_refs:
    - EV-C-038
    - EV-C-040
    - EV-C-041
  - flow: Vendor submit national indicator (DistributionServiceImpl.updateNationalIndicator)
    order:
    - 'Mongo read: SMIC master data'
    - Db2 UPDATE MEASMOPT national indicator (exception swallowed)
    atomic_across_stores: false
    evidence_refs:
    - EV-C-047
    - EV-C-034
  - flow: Discontinued divisions (DiscontinuedDivisionService)
    order:
    - Db2 deletes DSD/warehouse rows
    - Db2 STATUS_CORP update in SSITMCDS
    atomic_across_stores: single Db2 transaction
    evidence_refs:
    - EV-C-045
  - flow: Item create proxy (CreateItemProxy.saveItemNew)
    order:
    - Db2 + Mongo create (above)
    - 'Kafka: Optiva publish (toggle MSP_OPTIVA_INTEGRATION)'
    - 'HTTP: legacy SIMS user-id update (toggle ENABLE_AUDIT_INFO_AND_SIMS_UPDATE)'
    atomic_across_stores: false
    evidence_refs:
    - EV-C-091
  kafka_handoff_note: Topic D owns producer/consumer semantics; this topic records only the call order around data writes.
```

## Concurrency, Consistency and Identity

No `@Version` field, `DuplicateKeyException` handling, read/write concern or read preference setting, `@Indexed`/`@CompoundIndex` annotation or programmatic index creation exists in production Java code (scan counts below). Item locking is a document field (`lock`) on the transient or overview document written by a read-check-save sequence with no conditional predicate (EV-C-056); a scheduled job clears stale locks the same way (EV-C-057, scheduler semantics owned by topic F). Corporate item codes (CIC) are generated from Db2 by reading the current value in a group/category range and adding one (EV-C-035); a mock path uses a single Mongo `counter` document (EV-C-039). A change stream on the `attribute` collection runs in every instance without a stored resume token (EV-C-075, EV-C-076).

```yaml
concurrency_and_consistency:
  optimistic_locking:
    version_fields_in_repo_models: 0
    external_models: not visible (EG-C-001)
    conditional_update_predicates_on_version: 0
  item_lock:
    data_model: embedded sub-document lock {lockedBy, lockDate (UTC ZonedDateTime), authRole} on transientitem (ItemTransientModel) and the item overview collection (ItemOverviewModel); models from meitem-core
    acquire: findById -> in-memory check lock == null -> set lock -> repository.save (full document)
    update_release: findById -> in-memory lockedBy check -> save with new lock or lock = null
    stale_cleanup: '@Scheduled(cron = ${item.lock.cron-expression}) x2; query lock.lockDate < now - item.lock.duration minutes; per-document save with lock = null'
    config:
      item.lock.duration: ${ITEM_LOCK_TIMEOUT}
      item.lock.cron-expression: ${ITEM_LOCK_SCHDLR_CRON}
    dedicated_lock_collection: none
    evidence_refs:
    - EV-C-056
    - EV-C-057
    - EV-C-058
    - EV-C-059
    - EV-C-060
    - EV-C-061
  unique_constraints:
    index_annotations_or_index_calls_in_java: 0
    auto_index_creation_key: absent
    manual_index_script: 'resources/db/indexes.txt: 106 createIndex statements, 0 unique, 2 TTL (expireAfterSeconds), 0 owningRegion; not executed by code'
    liquibase_unique_index: sample cubicValueTest unique index in change2.xml, not included by master.xml
    evidence_refs:
    - EV-C-086
    - EV-C-087
  identity_generation:
    corporate_item_code: 'Db2-derived: max/min CIC in group+category range + 1 (CicGenerationService via external ItemRepository) or external ItemDB2ServiceV2/V4.generateAndSaveCIC; compensation deletes CICs on failure'
    mock_cic: 'Mongo counter collection {name: CIC} findOneAndUpdate $inc seq (toggle ENABLE_MOCK_CIC), 5 call sites'
    document_ids: Mongo-assigned ObjectId by default; client-side new ObjectId() for distribution cards; UUID.randomUUID for attributeId, container ids and some ids; time-based UUID (java-uuid-generator) for blob file names
    brand_codes: brand_sequence / subbrand_sequence constants on BrandDataModel; brand codes computed from last inserted brand in BrandMasterDataServiceImpl
    global_uniqueness_relevance: CIC uniqueness depends on Db2 read-then-insert; counter document is a single global document; no owningRegion-prefixed identity exists
    evidence_refs:
    - EV-C-035
    - EV-C-036
    - EV-C-038
    - EV-C-039
    - EV-C-080
    - EV-C-089
    - EV-C-090
  duplicate_key_handling:
    DuplicateKeyException_or_E11000_hits: 0
  retries:
    mechanism: spring-retry @Retryable(value = {MongoCommandException, UncategorizedMongoDbException}, maxAttempts ${saveDraft.retry.maxAttempts:4}, delay ${saveDraft.retry.delay:50} ms)
    sites:
    - service/ItemServiceImpl.java:350
    - service/distribution/impl/DirectStoreDistributionServiceImpl.java:352
    - service/itemv2/MaintenanceDistributionServiceImpl.java:206
    - service/mongo/impl/DistributionServiceImpl.java:307
    - service/mongo/impl/ItemHierarchyServiceImpl.java:204
    - service/mongo/impl/ItemMongoServiceImpl.java:1727
    - service/mongo/impl/SellingAttributesServiceImpl.java:155
    - service/warehouse/impl/MaintenanceDistributionWareHouseServiceImpl.java:128
    - service/warehouse/impl/WarehouseDistributionServiceImpl.java:165
    co_located_with_transactional:
    - DistributionServiceImpl.saveDistribution
    - DirectStoreDistributionServiceImpl:351-352
    - MaintenanceDistributionServiceImpl:205-206
    - ItemHierarchyServiceImpl:203-204
    - MaintenanceDistributionWareHouseServiceImpl:127-128
    db2_retries: none
    evidence_refs:
    - EV-C-052
    - EV-C-053
    - EV-C-054
  read_semantics:
    read_preference_or_concern_in_code_or_config: 0
    secondary_database_reads: schema validations per request (secondary database name, not secondary replica members)
    read_after_write_patterns: save then findById/findByItemId in the same request on the same primary client (e.g. createItem -> UpdateItemOverview); no causal session
    evidence_refs:
    - EV-C-081
  change_streams:
    collection: attribute
    operations:
    - insert
    - update
    - replace
    full_document: UPDATE_LOOKUP
    resume_token_persistence: none
    executor: Executors.newSingleThreadExecutor
    auto_startup: true
    runs_in_every_instance: true
    evidence_refs:
    - EV-C-075
    - EV-C-076
    - EV-C-074
  gridfs: 0
  ttl_indexes: manual script only (indexes.txt); none created by code
  aggregation_usage: 62 aggregate call lines; Atlas Search $search in 9 lines
  operation_time_limits: maxTime only on GTIN search aggregations (default 3000 ms); no maxTimeMS elsewhere; no Db2 query timeout
```

## Atlas Global Cluster Contract Fields

```yaml
atlas_global_cluster_relevant_fields:
  approved_contract: 'application-context/designs/Atlas-design.md#contract (owningRegion field on every record-scoped document, shard key {owningRegion: 1, <record id>: 1}, w: majority, primary + majority reads, causal sessions for write-then-read)'
  owningRegion_or_region_or_zone_fields_in_repo: 0
  shard_key_annotations: 0
  queries_including_owningRegion: 0
  region_specific_connection_selection: 'absent: one MONGODB_HOST and one MONGODB_URL_PREFIX shared by all Mongo clients; no per-region URI keys'
  write_concern_majority_in_code_or_config: 0
  causal_consistency_sessions: 0
  atlas_search_usage: present (Atlas-specific $search stages)
  record_scoped_candidates_observed:
  - transientitem
  - itemoverview
  - corporate (GenericItemModel)
  - itemdistribution
  - transientdistribution
  - sellingattributes
  - transientsellingattributes
  - compliance collections
  - hierarchy collections
  - itemattribute
  - itemimagemetadata
  - workflow_history
  - notification_history
  - maintain_audit
  - item_initiator_audit
  non_record_scoped_candidates_observed:
  - counter
  - attribute
  - attributeform
  - brand
  - tooltipinfo
  - user_preferences
  - maintain_metadata
  - meitemserviceconfig
  - vendorrolloutconfig
  - vendorwhitelist
  - feature-toggle (secondary)
  - schema validations (secondary)
  classification_basis: collection names from repo @Document annotations and collection constants; record-scoped vs reference classification per Atlas-design Applying the Contract is provisional because most models are external (EG-C-001)
  evidence_refs:
  - EV-C-011
  - EV-C-077
  - EV-C-084
  - EV-C-086
```

## Liquibase

```yaml
liquibase:
  target_database: MongoDB via liquibase-mongodb 4.15.0 (not Db2)
  wiring: LiquibaseConfig @Bean liquibase + @Bean database (MongoLiquibaseDatabase); LiquibaseAutoConfiguration excluded; LiquibaseService holds update/rollback logic with GitHub workflow lookups
  runs_at_startup: connection is opened at bean creation; update/rollback does not run because the @PostConstruct annotation on liquibaseUpdate is commented out
  changelog: classpath:/config/liquibase/master.xml with all includes commented out (change1.xml testCollection sample, change2.xml cubicValueTest unique index sample)
  credential_keys:
  - liquibase.username (${LIQUIBASE_MONGODB_USER_NAME})
  - liquibase.password (${LIQUIBASE_MONGODB_PWD})
  host_and_db_keys:
  - mongodb.host (no YAML key)
  - mongodb.name (no YAML key)
  startup_coupling: a third Mongo connection with separate credentials is created during context startup
  evidence_refs:
  - EV-C-014
  - EV-C-015
  - EV-C-016
  - EV-C-017
  - EV-C-018
  - EV-C-029
```

## IBM Db2 Datasource

```yaml
db2_datasource:
  bean: db2DataSource (HikariDataSource) in Db2DatasourceConfig
  binding: '@Value on jdbc.datasource.* and jdbc.hikari.* (no @ConfigurationProperties)'
  settings_applied:
    driver_class: com.ibm.db2.jcc.DB2Driver
    jdbc_url: ${DB2_HOST}
    schema: ${DB2_SCHEMA}
    minimum_idle: ${CON_POOL_MIN_IDLE}
    maximum_pool_size: ${CON_POOL_MAX_SIZE}
    connection_timeout_ms: ${CON_POOL_TIME_OUT}
    keepalive_time_ms: ${CON_POOL_KEEP_ALIVE}
  left_to_defaults:
  - maxLifetime
  - idleTimeout
  - validationTimeout
  - initializationFailTimeout
  - leakDetectionThreshold
  - connectionTestQuery
  - driver loginTimeout/socket/query timeouts (unless in DB2_HOST URL)
  transaction_manager: db2TransactionManager (DataSourceTransactionManager)
  jdbc_template: NamedParameterJdbcTemplate from Boot JDBC auto-configuration (no spring.jdbc.template.* keys; query timeout unset)
  spring_datasource_keys: commented out in application.yml; no active spring.datasource.* key
  datasource_autoconfiguration: user DataSource bean present, so DataSourceAutoConfiguration is expected to back off (not jar-verified)
  jpa: spring-boot-starter-data-jpa on classpath; spring.jpa configured with DB2Dialect and ddl-auto none; no @Entity or JpaRepository in production code; an EntityManagerFactory is expected from HibernateJpaAutoConfiguration (UNC-C-003)
  h2: runtimeOnly dependency on production classpath; not referenced by configuration
  health: management.health.db.enabled false; DB2HealthCheck CommandLineRunner logs one startup connection attempt and swallows failure
  evidence_refs:
  - EV-C-019
  - EV-C-020
  - EV-C-021
  - EV-C-022
  - EV-C-023
  - EV-C-024
  - EV-C-025
  - EV-C-026
  - EV-C-027
  - EV-C-031
  - EV-C-032
```

## IBM Db2 Usage

Db2 is used by production code for both reads and writes. The repository-owned SQL in `itemv1.query.properties` contains INSERT statements into SIMS item tables (SSITMCDS, SSITMDSW, SSITMDSR, SSITMXRF, SSITMWDS) and an UPDATE of MEASMOPT; detail and cost SQL are SELECT-only. Additional Db2 writes (CIC generation and save, DC/ROG/POS/URX mappings, Prop65, MEFINWRN, discontinued-division deletes, STATUS_CORP updates, maintenance SIMS updates) are executed by external `ItemDB2ServiceV2/V3/V4`, `ItemRepository` and `MaintenanceService` classes from the meitem-common-module and meitem-core jars, whose SQL is not in this repository. `item.query.properties` is not referenced by repository code.

```yaml
db2_usage:
  used_by_production_code: true
  used_by_production_code_basis: NamedParameterJdbcTemplate update/batchUpdate/query calls in ItemDB2Repository and db2TransactionManager-annotated create, discontinued-division and maintenance flows
  role_observed: legacy SIMS item system written during item creation (CIC assignment and SIMS item/location/UPC rows) and maintenance; read for CIC range lookups and for item detail/cost when simsdatasource=true; MongoDB holds the application's draft and live item documents
  role_classification: unresolved between transactional system of record for corporate item identity (CIC) and downstream legacy synchronization target (UNC-C-004)
  sql_statement_files:
  - source/src/main/resources/itemv1.query.properties (loaded by ItemDB2Repository)
  - source/src/main/resources/sql/itemdetail.properties (loaded)
  - source/src/main/resources/sql/itemcost.query.properties (loaded)
  - source/src/main/resources/item.query.properties (not loaded by repository code)
  sql_counts_by_file:
    item.query.properties:
      INSERT: 5
      SELECT: 4
    itemv1.query.properties:
      INSERT: 5
      SELECT: 4
      UPDATE: 1
    sql/itemcost.query.properties:
      SELECT: 2
    sql/itemdetail.properties:
      SELECT: 3
  sql_write_tables_by_file:
    item.query.properties:
    - SSITMCDS
    - SSITMDSR
    - SSITMDSW
    - SSITMWDS
    - SSITMXRF
    itemv1.query.properties:
    - MEASMOPT
    - SSITMCDS
    - SSITMDSR
    - SSITMDSW
    - SSITMWDS
    - SSITMXRF
    sql/itemcost.query.properties: []
    sql/itemdetail.properties: []
  statements:
  - file: source/src/main/resources/item.query.properties
    key: insertItem1
    line: 1
    verb: INSERT
    tables:
    - SSITMCDS
  - file: source/src/main/resources/item.query.properties
    key: insertToDSW1
    line: 16
    verb: INSERT
    tables:
    - SSITMDSW
  - file: source/src/main/resources/item.query.properties
    key: insertToDSR1
    line: 19
    verb: INSERT
    tables:
    - SSITMDSR
  - file: source/src/main/resources/item.query.properties
    key: insertItemUpcLevelInfo1
    line: 22
    verb: INSERT
    tables:
    - SSITMXRF
  - file: source/src/main/resources/item.query.properties
    key: insertItemLocationLevelQuery1
    line: 25
    verb: INSERT
    tables:
    - SSITMWDS
  - file: source/src/main/resources/item.query.properties
    key: getMinCicQuery1
    line: 31
    verb: SELECT
    tables:
    - SSITMCDS
    - SSITMCHG
  - file: source/src/main/resources/item.query.properties
    key: getCicsBetweenRangeQuery1
    line: 41
    verb: SELECT
    tables:
    - SSITMCDS
  - file: source/src/main/resources/item.query.properties
    key: getRetailSectionQuery
    line: 45
    verb: SELECT
    tables:
    - MEPRDCLF
  - file: source/src/main/resources/item.query.properties
    key: getItemListOnfilter
    line: 49
    verb: SELECT
    tables:
    - APVMAS
    - MEPRDCLF
    - SSITMCDS
    - SSITMROG
    - SSITMURX
    - SSITMVPL
    - SSITMWDS
    - SSITMXRF
  - file: source/src/main/resources/itemv1.query.properties
    key: insertItemV1
    line: 1
    verb: INSERT
    tables:
    - SSITMCDS
  - file: source/src/main/resources/itemv1.query.properties
    key: insertToDSWV1
    line: 16
    verb: INSERT
    tables:
    - SSITMDSW
  - file: source/src/main/resources/itemv1.query.properties
    key: insertToDSRV1
    line: 19
    verb: INSERT
    tables:
    - SSITMDSR
  - file: source/src/main/resources/itemv1.query.properties
    key: insertItemUpcLevelInfoV1
    line: 22
    verb: INSERT
    tables:
    - SSITMXRF
  - file: source/src/main/resources/itemv1.query.properties
    key: insertItemLocationLevelQueryV1
    line: 25
    verb: INSERT
    tables:
    - SSITMWDS
  - file: source/src/main/resources/itemv1.query.properties
    key: getMinCicQueryV1
    line: 31
    verb: SELECT
    tables:
    - SSITMCDS
    - SSITMCHG
  - file: source/src/main/resources/itemv1.query.properties
    key: getCicsBetweenRangeQueryV1
    line: 40
    verb: SELECT
    tables:
    - SSITMCDS
  - file: source/src/main/resources/itemv1.query.properties
    key: getRetailSectionQueryV1
    line: 44
    verb: SELECT
    tables:
    - MEPRDCLF
  - file: source/src/main/resources/itemv1.query.properties
    key: getItemListOnfilterV1
    line: 48
    verb: SELECT
    tables:
    - APVMAS
    - MEPRDCLF
    - SSITMCDS
    - SSITMROG
    - SSITMURX
    - SSITMVPL
    - SSITMWDS
    - SSITMXRF
  - file: source/src/main/resources/itemv1.query.properties
    key: nationalIndUpdateQuery
    line: 107
    verb: UPDATE
    tables:
    - MEASMOPT
  - file: source/src/main/resources/sql/itemcost.query.properties
    key: itemDetailCostQueryForDSDSWithYandPromo
    line: 1
    verb: SELECT
    tables:
    - DSDCADSC
    - DSPENDCC
    - ssitmvcc
  - file: source/src/main/resources/sql/itemcost.query.properties
    key: itemDetailCostQueryForDSDSWithNotYandPromo
    line: 34
    verb: SELECT
    tables:
    - ssitmwds
    - sspenvcc
  - file: source/src/main/resources/sql/itemdetail.properties
    key: itemDetailQuery
    line: 1
    verb: SELECT
    tables:
    - APVMAS
    - CODSTTAB
    - DSDCADSC
    - DSDCASTR
    - DSDPAUTH
    - MEPRDCLF
    - SMBRNDCD
    - SSITMCDS
    - SSITMDSR
    - SSITMDSW
    - SSITMPOS
    - SSITMROG
  - file: source/src/main/resources/sql/itemdetail.properties
    key: itemDetailJurisdictionQuery
    line: 713
    verb: SELECT
    tables:
    - PSJURITM
  - file: source/src/main/resources/sql/itemdetail.properties
    key: itemDetailTareJurisdictionQuery
    line: 736
    verb: SELECT
    tables:
    - psjurtar
    - ssitmxrf
  repository_java_write_call_sites:
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:170 update insertItemV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:171 update insertToDSWV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:172 update insertToDSRV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:179 batchUpdate insertItemUpcLevelInfoV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:185 batchUpdate insertItemLocationLevelQueryV1
  - source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java:532 update nationalIndUpdateQuery
  external_write_entry_points_called:
  - ItemDB2ServiceV2.saveItemV1/generateAndSaveCIC/createCSC/deleteInvalidCics
  - ItemDB2ServiceV3.saveData/getSaveItemQuery and related query builders
  - ItemDB2ServiceV4.saveItemV1/generateAndSaveCIC/saveData/createCSC/deleteInvalidCics/updateAuthEndDate/deleteDiscontinuedDivisionDsdData/deleteDiscontinuedDivisionWhData/updateStatusCorpInSSITMCDS/updateSSITMCDSForItemInternalMaintenace
  - MaintenanceService.updateSimsForMaintenance
  read_paths:
  - CIC range queries (getMinCic, getCicsBetweenRange)
  - item detail and cost queries (ItemDB2ServiceImpl.getItemDetail when simsdatasource=true)
  - item list on filter
  - jurisdiction queries
  timeouts:
    setQueryTimeout_or_QueryHints: 0
    spring_jdbc_template_query_timeout_key: absent
  retries: none on Db2 paths
  read_source_switch: simsdatasource (${ITEM_DATA_SOURCE}) selects Mongo aggregation vs Db2 for getItemDetail
  evidence_refs:
  - EV-C-032
  - EV-C-033
  - EV-C-034
  - EV-C-035
  - EV-C-036
  - EV-C-037
  - EV-C-038
  - EV-C-040
  - EV-C-045
  - EV-C-046
  - EV-C-047
  - EV-C-048
  - EV-C-049
  - EV-C-050
  - EV-C-093
  - EV-C-094
```

## Kafka Scenario Data Inputs

Read-only run of `tools/validate_atlas_kafka_scenario.py` against the approved context returned `resolution_status: consistent`, `kafka_rule_id: KAFKA-SCENARIO-006`, scope bindings mongodb and confluent-kafka in_scope, `deployed_topology_verified: false`. The approved context does not mention Db2.

```yaml
kafka_scenario_inputs_topic_c:
  application_database:
    used_by_production_code: true
    evidence_basis:
    - MongoDB repositories, MongoTemplate and raw driver writes (420 write call sites)
    - Db2 JDBC writes and reads
    evidence_refs:
    - EV-C-003
    - EV-C-033
    - EV-C-056
  azure_sql:
    used_by_production_code: false
    role: not_applicable
    evidence:
    - 'os.walk scan for mssql|sqlserver|microsoft.sqlserver in main Java, main resources and build.gradle: 0 hits'
  cosmos_db:
    used_by_production_code: false
    api: unknown
    throughput_model: unknown
    throughput_model_resolution_ref: not_applicable (no confirmed Cosmos use)
    role: not_applicable
    multi_region_write_evidence:
      status: not_applicable
      indicators: []
    evidence:
    - 'scan for azure-cosmos|com.azure.cosmos|cosmos.azure.com|10255|mongocluster: 0 hits'
  other_databases:
  - database: IBM Db2 (SIMS)
    registry_key: none in dependency-standard-registry
    used_by_production_code: true
    role_observed: legacy item system written at CIC creation and maintenance; read for CIC ranges and optional item detail
    role_classification: unresolved (UNC-C-004)
    declared_in_approved_context: false
    evidence_refs:
    - EV-C-033
    - EV-C-035
    - EV-C-040
    - EV-C-045
    - EV-C-047
  mongodb_atlas:
    used_by_production_code: true
    provider_evidence:
    - approved context dependency_variants.mongodb source/target provider atlas
    - 'repository indicator: Atlas Search $search stages (EV-C-077)'
    - 'repository URI scheme/host: unresolved placeholders (EV-C-011)'
    source_deployment_model: replica_set
    target_deployment_model: global_cluster
    contract_policy: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
    contract_validation: consistent
    scope_binding_refs:
    - MDB-INT-001
    - MDB-INT-002
    - MDB-INT-003
```

## Direct State Stores and State Summary

```yaml
direct_state_stores:
- store: MongoDB primary database (${MONGODB_NAME})
  client: mongoClient / mongoTemplate / 102 repositories / raw MongoCollection
  binding_ref: MDB-INT-001
  role_observed: 'authoritative application state: item drafts, live item documents, distributions, workflow and audit history, reference data, counter and lock fields'
  access: read_write
  evidence_refs:
  - EV-C-003
  - EV-C-004
  - EV-C-056
  - EV-C-070
- store: MongoDB secondary database (${MONGODB_NAME_SECONDARY})
  client: mongoClientSecondary / mongoTemplateSecondary / togglz MongoStateRepository
  binding_ref: MDB-INT-002
  role_observed: schema validation documents, feature-toggle state, toggle audit log
  access: read_write
  evidence_refs:
  - EV-C-009
  - EV-C-012
  - EV-C-081
  - EV-C-083
- store: MongoDB via Liquibase connection (${mongodb.name})
  client: liquibase-mongodb MongoConnection
  binding_ref: MDB-INT-003
  role_observed: migration connection; no active changeSets
  access: connection_only
  evidence_refs:
  - EV-C-014
  - EV-C-016
- store: IBM Db2 SIMS (${DB2_HOST}, schema ${DB2_SCHEMA})
  client: db2DataSource (Hikari) / NamedParameterJdbcTemplate / external ItemDB2ServiceV2-V4
  binding_ref: none (no registry key)
  role_observed: legacy item system written at CIC creation and maintenance; CIC source; optional item detail read source
  access: read_write
  evidence_refs:
  - EV-C-020
  - EV-C-033
  - EV-C-035
  - EV-C-045
```

```yaml
state_and_consistency_summary:
  authoritative_state_observed: MongoDB primary database (matches approved authoritative_state.dependency mongodb); Db2 also receives item writes during create and maintenance
  approved_target: Atlas Global Cluster with owningRegion zones (approved context)
  repository_alignment_facts:
  - no owningRegion field or shard-key usage
  - no write/read concern or read preference set; driver/URI defaults
  - no causal sessions
  - no version fields or conditional replace predicates
  - no unique indexes created by code
  - no DuplicateKeyException handling
  - single global counter document for mock CIC
  - CIC derived from Db2 read-then-increment
  - cross-store Db2+Mongo writes without a shared transaction, with compensating deletes
  - attribute change stream without resume token in every instance
  transactions: 33 @Transactional annotations (27 default @Primary Mongo, 2 explicit Mongo, 4 Db2); no programmatic sessions
  retries: 9 @Retryable sites on MongoCommandException/UncategorizedMongoDbException (4 attempts, 50 ms)
  evidence_refs:
  - EV-C-004
  - EV-C-035
  - EV-C-039
  - EV-C-042
  - EV-C-052
  - EV-C-056
  - EV-C-075
  - EV-C-077
```

```yaml
data_loaded_local_state:
  static_or_startup_caches_of_mongo_data: 'none found: no @Cacheable/CacheManager (0 hits); static collections are constants; @PostConstruct methods only parse configuration strings'
  schema_validations: read from the secondary database on every validation call (no cache)
  maintain_metadata: read through MaintainMetadataRepository on demand (TabModel, collection maintain_metadata)
  schema_and_maintain_collection_keys: schema.collection and maintain.metadata.collection declared in application.yml but not read by repository code
  per_request_results_in_singleton_fields:
  - DistributionSpreadsheetService.listFilesResponse (EV-C-097)
  - IngredientAttributesFilesService.listFilesResponse (EV-C-098)
  evidence_refs:
  - EV-C-081
  - EV-C-084
  - EV-C-085
  - EV-C-097
  - EV-C-098
```

## Evidence

```yaml
evidence_C:
  - {id: EV-C-001, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "EnableMongoRepositories", start_line: 30, end_line: 32, observation: "Primary Mongo repositories: @EnableMongoRepositories scans com.albertsons.meitem.repository and the external package com.albertsons.meitem.commonlib.repository (excluding mongoSecondary and commonlib validation), bound to mongoTemplateRef mongoTemplate; configuration is @Profile(!test).", confidence: high, original_line_range: {start_line: 30, end_line: 32, status: exact}}
  - {id: EV-C-002, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "mongodb.primary.urlPrefix", start_line: 34, end_line: 47, observation: "Primary client inputs are five @Value keys mongodb.primary.host/name/username/password/urlPrefix; no other Mongo client option key is read.", confidence: high, original_line_range: {start_line: 34, end_line: 47, status: exact}}
  - {id: EV-C-003, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "mongoClient", start_line: 51, end_line: 56, observation: "@Primary MongoClient bean built by string concatenation urlPrefix + username + ':' + password + '@' + host and MongoClients.create(new ConnectionString(...)); no MongoClientSettings builder, so timeouts, pool sizes, retryWrites/retryReads, read preference, read concern, write concern, appName, compressors and TLS come only from the env-supplied URL prefix/host text or driver defaults.", confidence: high, original_line_range: {start_line: 51, end_line: 56, status: exact}}
  - {id: EV-C-004, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "SessionSynchronization.ALWAYS", start_line: 58, end_line: 69, observation: "@Primary mongoTemplate is created with new MongoTemplate(mongoClient(), mongoDbName) (its own internal database factory), sets SessionSynchronization.ALWAYS, map-key dot replacement and custom conversions; no WriteConcern, ReadPreference or WriteResultChecking is set on the template.", confidence: high, original_line_range: {start_line: 58, end_line: 69, status: exact}}
  - {id: EV-C-005, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "customConversions", start_line: 71, end_line: 80, observation: "Primary custom conversions register ZonedDateTime read/write, LocalDate-to-UTC Date, PreparationState and NutritionValueCode converters (customcodecs/ codec classes are not registered here).", confidence: high, original_line_range: {start_line: 71, end_line: 80, status: exact}}
  - {id: EV-C-006, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfig.java", symbol: "MongoTransactionManager", start_line: 82, end_line: 91, observation: "A separate MongoDatabaseFactory bean (SimpleMongoClientDatabaseFactory over the primary client) backs the @Primary bean mongoTransactionManager; this factory instance is not the one used inside the mongoTemplate bean.", confidence: high, original_line_range: {start_line: 82, end_line: 91, status: exact}}
  - {id: EV-C-007, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java", symbol: "mongoTemplateSecondary", start_line: 23, end_line: 25, observation: "Secondary Mongo repositories: package repository.mongoSecondary plus external commonlib.repository.validation bound to mongoTemplateSecondary; @Profile(!test).", confidence: high, original_line_range: {start_line: 23, end_line: 25, status: exact}}
  - {id: EV-C-008, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java", symbol: "mongodb.secondary.name", start_line: 28, end_line: 43, observation: "Secondary client inputs are mongodb.secondary.host/name/username/password/urlPrefix.", confidence: high, original_line_range: {start_line: 28, end_line: 43, status: exact}}
  - {id: EV-C-009, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java", symbol: "mongoClientSecondary", start_line: 48, end_line: 54, observation: "Second MongoClient bean mongoClientSecondary built by the same concatenation pattern (StringBuilder) and MongoClients.create(new ConnectionString(...)); no MongoClientSettings; separate connection pool from the primary client.", confidence: high, original_line_range: {start_line: 48, end_line: 54, status: exact}}
  - {id: EV-C-010, file: "source/src/main/java/com/albertsons/meitem/configuration/MongoConfigSecondary.java", symbol: "mongoTemplateSecondary", start_line: 56, end_line: 65, observation: "mongoTemplateSecondary over mongoClientSecondary and mongodb.secondary.name with SessionSynchronization.ALWAYS; no transaction manager bean is declared for the secondary database.", confidence: high, original_line_range: {start_line: 56, end_line: 65, status: exact}}
  - {id: EV-C-011, file: "source/src/main/resources/application.yml", symbol: "MONGODB_URL_PREFIX", start_line: 118, end_line: 130, observation: "Both mongodb.primary and mongodb.secondary use the same ${MONGODB_URL_PREFIX} and ${MONGODB_HOST}; only database name (MONGODB_NAME vs MONGODB_NAME_SECONDARY) and credentials differ. All values are unresolved environment placeholders.", confidence: high, original_line_range: {start_line: 118, end_line: 130, status: exact}}
  - {id: EV-C-012, file: "source/src/main/java/com/albertsons/meitem/configuration/ToggleConfig.java", symbol: "MongoStateRepository", start_line: 18, end_line: 33, observation: "Togglz feature state is stored through MongoStateRepository using the mongoClientSecondary client, the secondary database name and collection togglz.endpoint.collection.", confidence: high, original_line_range: {start_line: 18, end_line: 33, status: exact}}
  - {id: EV-C-013, file: "source/src/main/resources/application.yml", symbol: "TOGGLE_COLLECTION", start_line: 281, end_line: 281, observation: "Togglz collection name defaults to feature-toggle when TOGGLE_COLLECTION is unset.", confidence: high, original_line_range: {start_line: 281, end_line: 281, status: exact}}
  - {id: EV-C-014, file: "source/src/main/java/com/albertsons/meitem/configuration/LiquibaseConfig.java", symbol: "MongoLiquibaseDatabase", start_line: 24, end_line: 56, observation: "A third Mongo connection is opened at bean creation: Liquibase MongoConnection.open over urlPrefix + liquibase.username:password + '@' + ${mongodb.host} + '/' + ${mongodb.name}; mongodb.host and mongodb.name have no key in application.yml (resolution relies on environment variables MONGODB_HOST/MONGODB_NAME through relaxed property lookup).", confidence: medium, original_line_range: {start_line: 24, end_line: 56, status: exact}}
  - {id: EV-C-015, file: "source/src/main/java/com/albertsons/meitem/configuration/LiquibaseService.java", symbol: "liquibaseUpdate", start_line: 46, end_line: 48, observation: "The @PostConstruct trigger for liquibaseUpdate is commented out, so no changelog update or rollback runs at startup from this class.", confidence: high, original_line_range: {start_line: 46, end_line: 48, status: exact}}
  - {id: EV-C-016, file: "source/src/main/resources/config/liquibase/master.xml", symbol: "change1.xml", start_line: 4, end_line: 9, observation: "master.xml includes for emptyChangeSet, change1.xml and change2.xml are all commented out; the changelog has no active changeSets.", confidence: high, original_line_range: {start_line: 4, end_line: 9, status: exact}}
  - {id: EV-C-017, file: "source/src/main/resources/application.yml", symbol: "LIQUIBASE_MONGODB_USER_NAME", start_line: 332, end_line: 334, observation: "Liquibase Mongo credentials come from LIQUIBASE_MONGODB_USER_NAME / LIQUIBASE_MONGODB_PWD (unresolved).", confidence: high, original_line_range: {start_line: 332, end_line: 334, status: exact}}
  - {id: EV-C-018, file: "source/src/main/java/com/albertsons/meitem/MeitemApplication.java", symbol: "LiquibaseAutoConfiguration", start_line: 12, end_line: 18, observation: "LiquibaseAutoConfiguration is excluded; the application enables scheduling, async and spring-retry (@EnableRetry). Component scanning covers com.albertsons.meitem.* including packages delivered by the external meitem-core and meitem-common-module jars.", confidence: high, original_line_range: {start_line: 12, end_line: 18, status: exact}}
  - {id: EV-C-019, file: "source/src/main/java/com/albertsons/meitem/configuration/Db2DatasourceConfig.java", symbol: "jdbc.hikari.maximum-pool-size", start_line: 16, end_line: 41, observation: "Db2 datasource inputs bind jdbc.datasource.url/username/password/schema/driver-class-name and jdbc.hikari.minimum-idle/maximum-pool-size/connection-timeout/keepalive-time through @Value (no @ConfigurationProperties class).", confidence: high, original_line_range: {start_line: 16, end_line: 41, status: exact}}
  - {id: EV-C-020, file: "source/src/main/java/com/albertsons/meitem/configuration/Db2DatasourceConfig.java", symbol: "HikariDataSource", start_line: 43, end_line: 61, observation: "db2DataSource is a HikariDataSource with driver class, URL, credentials, minimumIdle, maximumPoolSize, connectionTimeout, keepaliveTime and schema set; maxLifetime, idleTimeout, validationTimeout, initializationFailTimeout and driver socket/query timeouts are left at defaults. db2TransactionManager is a DataSourceTransactionManager over it (not @Primary).", confidence: high, original_line_range: {start_line: 43, end_line: 61, status: exact}}
  - {id: EV-C-021, file: "source/src/main/resources/application.yml", symbol: "CON_POOL_MAX_SIZE", start_line: 380, end_line: 392, observation: "jdbc.datasource.* and jdbc.hikari.* values are all environment placeholders (DB2_HOST, DB2_USERNAME, DB2_PWD, DB2_SCHEMA, CON_POOL_MIN_IDLE, CON_POOL_MAX_SIZE, CON_POOL_TIME_OUT, CON_POOL_KEEP_ALIVE); driver class com.ibm.db2.jcc.DB2Driver.", confidence: high, original_line_range: {start_line: 380, end_line: 392, status: exact}}
  - {id: EV-C-022, file: "source/src/main/resources/application.yml", symbol: "datasource", start_line: 78, end_line: 88, observation: "spring.datasource.* and hikari keys are commented out; Boot datasource properties are not used for Db2.", confidence: high, original_line_range: {start_line: 78, end_line: 88, status: exact}}
  - {id: EV-C-023, file: "source/src/main/resources/application.yml", symbol: "DB2Dialect", start_line: 91, end_line: 101, observation: "spring.jpa configured with ddl-auto none, DB2 schema ${DB2_SCHEMA}, org.hibernate.dialect.DB2Dialect and show-sql true although no @Entity class exists in production code.", confidence: high, original_line_range: {start_line: 91, end_line: 101, status: exact}}
  - {id: EV-C-024, file: "source/src/main/resources/application.yml", symbol: "db", start_line: 17, end_line: 24, observation: "management.health.db.enabled is false, so no Boot datasource health indicator contributes Db2 state to health groups.", confidence: high, original_line_range: {start_line: 17, end_line: 24, status: exact}}
  - {id: EV-C-025, file: "source/src/main/java/com/albertsons/meitem/configuration/DB2HealthCheck.java", symbol: "CommandLineRunner", start_line: 12, end_line: 26, observation: "DB2HealthCheck is a CommandLineRunner that borrows one connection at startup and only logs success or failure; the failure is swallowed.", confidence: high, original_line_range: {start_line: 12, end_line: 26, status: exact}}
  - {id: EV-C-026, file: "source/build.gradle", symbol: "spring-boot-starter-data-jpa", start_line: 42, end_line: 43, observation: "Build declares spring-boot-starter-data-jpa and spring-boot-starter-data-mongodb.", confidence: high, original_line_range: {start_line: 42, end_line: 43, status: exact}}
  - {id: EV-C-027, file: "source/build.gradle", symbol: "db2jcc", start_line: 50, end_line: 50, observation: "Build declares the IBM Db2 JDBC driver (libs/db2jcc_license_cisuz.jar also present).", confidence: high, original_line_range: {start_line: 50, end_line: 50, status: exact}}
  - {id: EV-C-028, file: "source/build.gradle", symbol: "togglz-mongodb", start_line: 77, end_line: 77, observation: "Build declares togglz-mongodb 4.4.0.", confidence: high, original_line_range: {start_line: 77, end_line: 77, status: exact}}
  - {id: EV-C-029, file: "source/build.gradle", symbol: "liquibase-mongodb", start_line: 81, end_line: 82, observation: "Build declares liquibase-core 4.15.0 and liquibase-mongodb 4.15.0.", confidence: high, original_line_range: {start_line: 81, end_line: 82, status: exact}}
  - {id: EV-C-030, file: "source/build.gradle", symbol: "meitem-core", start_line: 98, end_line: 99, observation: "Build depends on external jars meitem-core 3.0.9.2 and meitem-common-module 1.5.3.8, which supply most Mongo document models, several repositories and the ItemDB2ServiceV2/V3/V4 Db2 services; their sources are not in the repository.", confidence: high, original_line_range: {start_line: 98, end_line: 99, status: exact}}
  - {id: EV-C-031, file: "source/build.gradle", symbol: "h2", start_line: 110, end_line: 110, observation: "H2 is runtimeOnly on the production classpath.", confidence: high, original_line_range: {start_line: 110, end_line: 110, status: exact}}
  - {id: EV-C-032, file: "source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java", symbol: "NamedParameterJdbcTemplate", start_line: 56, end_line: 71, observation: "ItemDB2Repository loads SQL from itemv1.query.properties, sql/itemdetail.properties and sql/itemcost.query.properties, extends external commonlib NativeRepository and uses the auto-configured NamedParameterJdbcTemplate.", confidence: high, original_line_range: {start_line: 56, end_line: 71, status: exact}}
  - {id: EV-C-033, file: "source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java", symbol: "batchUpdate", start_line: 168, end_line: 190, observation: "saveItem executes three INSERT updates (item, DSW, DSR) and two batchUpdate INSERTs (UPC level, location level) on Db2 with no explicit transaction annotation, no query timeout and no retry; any exception becomes ProductCreateException.", confidence: high, original_line_range: {start_line: 168, end_line: 190, status: exact}}
  - {id: EV-C-034, file: "source/src/main/java/com/albertsons/meitem/repository/db2/ItemDB2Repository.java", symbol: "nationalIndUpdateQuery", start_line: 526, end_line: 538, observation: "updateNationalInd executes the nationalIndUpdateQuery UPDATE on Db2 by group and category code.", confidence: high, original_line_range: {start_line: 526, end_line: 538, status: exact}}
  - {id: EV-C-035, file: "source/src/main/java/com/albertsons/meitem/service/db2/impl/CicGenerationService.java", symbol: "getMinCic", start_line: 36, end_line: 70, observation: "Corporate item code (CIC) generation reads the current minimum CIC in a group/category range from Db2 and returns minCic + 1 (or the first free slot); this is a read-then-compute sequence with no lock, sequence object or unique-violation retry in this class.", confidence: high, original_line_range: {start_line: 36, end_line: 70, status: exact}}
  - {id: EV-C-036, file: "source/src/main/java/com/albertsons/meitem/service/db2/impl/CicGenerationService.java", symbol: "ItemRepository", start_line: 8, end_line: 23, observation: "CIC range queries go through the external commonlib ItemRepository (source not in repository).", confidence: high, original_line_range: {start_line: 8, end_line: 23, status: exact}}
  - {id: EV-C-037, file: "source/src/main/java/com/albertsons/meitem/service/db2/impl/ItemDB2ServiceImpl.java", symbol: "saveItemV1", start_line: 96, end_line: 103, observation: "V1 Db2 save generates the CIC then inserts the item rows into Db2.", confidence: high, original_line_range: {start_line: 96, end_line: 103, status: exact}}
  - {id: EV-C-038, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionV3Service.java", symbol: "generateAndSaveCIC", start_line: 680, end_line: 688, observation: "V3 item create generates and saves the CIC in Db2 inside a db2TransactionManager REQUIRES_NEW transaction through external ItemDB2ServiceV4, unless toggle ENABLE_MOCK_CIC selects the Mongo counter.", confidence: high, original_line_range: {start_line: 680, end_line: 688, status: exact}}
  - {id: EV-C-039, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionV3Service.java", symbol: "findOneAndUpdate", start_line: 716, end_line: 722, observation: "Mock CIC path increments a single document {name: CIC} in collection counter with findOneAndUpdate $inc seq (global counter document, returns pre-increment document).", confidence: high, original_line_range: {start_line: 716, end_line: 722, status: exact}}
  - {id: EV-C-040, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionV3Service.java", symbol: "updateLiveCollections", start_line: 870, end_line: 879, observation: "saveItemDataV3 runs in a db2TransactionManager REQUIRES_NEW transaction: Db2 saveData (external ItemDB2ServiceV4) first, then Mongo live-collection updates; the two stores are not covered by one atomic transaction.", confidence: high, original_line_range: {start_line: 870, end_line: 879, status: exact}}
  - {id: EV-C-041, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemServiceV3Impl.java", symbol: "mongoTransactionManager", start_line: 402, end_line: 403, observation: "updateLiveCollections requests mongoTransactionManager with Propagation.NESTED while called from a db2TransactionManager transaction.", confidence: high, original_line_range: {start_line: 402, end_line: 403, status: exact}}
  - {id: EV-C-042, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemServiceImpl.java", symbol: "deleteInvalidCics", start_line: 664, end_line: 694, observation: "V2 create flow: CICs are generated in Db2 first, then Mongo create runs; on partial or total failure the code compensates by deleting created CICs from Db2 (deleteInvalidCics) and deleting Mongo corporate data.", confidence: high, original_line_range: {start_line: 664, end_line: 694, status: exact}}
  - {id: EV-C-043, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionService.java", symbol: "saveItemV1", start_line: 503, end_line: 540, observation: "corporateSave writes Db2 first (itemDb2ServiceV2.saveItemV1) and then Mongo overview, compliance, hierarchy, CSC/UPC and corporate item documents; the Mongo cleanup on failure is commented out.", confidence: high, original_line_range: {start_line: 503, end_line: 540, status: exact}}
  - {id: EV-C-044, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CreateItemTransactionService.java", symbol: "corporateSave", start_line: 189, end_line: 192, observation: "createDistributions runs under the default (@Primary Mongo) transaction manager with REQUIRES_NEW and calls corporateSave, so Db2 inserts execute inside a Mongo transaction scope but outside any Db2 transaction.", confidence: high, original_line_range: {start_line: 189, end_line: 192, status: exact}}
  - {id: EV-C-045, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/DiscontinuedDivisionService.java", symbol: "processDiscontinuedDivisionsForSims", start_line: 49, end_line: 67, observation: "Discontinued-division handling deletes DSD/warehouse rows and updates STATUS_CORP in Db2 (SSITMCDS) under db2TransactionManager REQUIRES_NEW via external ItemDB2ServiceV4.", confidence: high, original_line_range: {start_line: 49, end_line: 67, status: exact}}
  - {id: EV-C-046, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/MaintenanceSimsService.java", symbol: "updateSimsForMaintenance", start_line: 18, end_line: 20, observation: "Maintenance updates to SIMS Db2 run through external MaintenanceService under db2TransactionManager NESTED.", confidence: high, original_line_range: {start_line: 18, end_line: 20, status: exact}}
  - {id: EV-C-047, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/DistributionServiceImpl.java", symbol: "updateNationalInd", start_line: 2907, end_line: 2923, observation: "Vendor submit path reads SMIC master data from Mongo and updates the Db2 national indicator; any exception is logged and swallowed.", confidence: high, original_line_range: {start_line: 2907, end_line: 2923, status: exact}}
  - {id: EV-C-048, file: "source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java", symbol: "simsDataSource", start_line: 194, end_line: 195, observation: "Boolean simsdatasource switch selects the item-detail read source.", confidence: high, original_line_range: {start_line: 194, end_line: 195, status: exact}}
  - {id: EV-C-049, file: "source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java", symbol: "itemDb2Service", start_line: 215, end_line: 221, observation: "getItemDetail reads from the Mongo corporate aggregation when simsdatasource is false and from Db2 when true.", confidence: high, original_line_range: {start_line: 215, end_line: 221, status: exact}}
  - {id: EV-C-050, file: "source/src/main/resources/application.yml", symbol: "ITEM_DATA_SOURCE", start_line: 259, end_line: 259, observation: "simsdatasource value is ${ITEM_DATA_SOURCE} (unresolved).", confidence: high, original_line_range: {start_line: 259, end_line: 259, status: exact}}
  - {id: EV-C-051, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemMongoServiceImpl.java", symbol: "saveDraft", start_line: 342, end_line: 343, observation: "Draft save is @Transactional with no qualifier, which resolves to the @Primary mongoTransactionManager.", confidence: high, original_line_range: {start_line: 342, end_line: 343, status: exact}}
  - {id: EV-C-052, file: "source/src/main/java/com/albertsons/meitem/service/ItemServiceImpl.java", symbol: "Retryable", start_line: 350, end_line: 352, observation: "saveDraft retries on MongoCommandException and UncategorizedMongoDbException with maxAttempts ${saveDraft.retry.maxAttempts} and fixed delay ${saveDraft.retry.delay}; the same annotation appears on 9 production methods.", confidence: high, original_line_range: {start_line: 350, end_line: 352, status: exact}}
  - {id: EV-C-053, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/DistributionServiceImpl.java", symbol: "saveDistribution", start_line: 306, end_line: 309, observation: "saveDistribution combines @Transactional (Mongo) with @Retryable on Mongo exceptions.", confidence: high, original_line_range: {start_line: 306, end_line: 309, status: exact}}
  - {id: EV-C-054, file: "source/src/main/resources/application.yml", symbol: "SAVEDRAFT_RETRY_MAX_ATTEMPTS", start_line: 375, end_line: 378, observation: "Retry defaults: 4 attempts, 50 ms delay.", confidence: high, original_line_range: {start_line: 375, end_line: 378, status: exact}}
  - {id: EV-C-055, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/MaintenanceHierarchyServiceImpl.java", symbol: "getTransientDistributionWithIndependentTransaction", start_line: 832, end_line: 837, observation: "A read runs in its own REQUIRES_NEW Mongo transaction.", confidence: high, original_line_range: {start_line: 832, end_line: 837, status: exact}}
  - {id: EV-C-056, file: "source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java", symbol: "insertLockDetails", start_line: 37, end_line: 68, observation: "Item lock is an embedded lock sub-document {lockedBy, lockDate, authRole} on the transientitem (ItemTransientModel) or itemoverview (ItemOverviewModel) document; acquisition reads the document, checks lock == null in memory and then saves the whole document with repository.save (no conditional update, no version check).", confidence: high, original_line_range: {start_line: 37, end_line: 68, status: exact}}
  - {id: EV-C-057, file: "source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java", symbol: "removeStaleLock", start_line: 156, end_line: 177, observation: "Stale-lock cleanup (two @Scheduled methods on item.lock.cron-expression) queries lock.lockDate < now - item.lock.duration minutes and clears the lock by full-document save of each loaded document.", confidence: high, original_line_range: {start_line: 156, end_line: 177, status: exact}}
  - {id: EV-C-058, file: "source/src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java", symbol: "findStaleItems", start_line: 48, end_line: 49, observation: "Stale-lock query on transientitem by lock.lockDate.", confidence: high, original_line_range: {start_line: 48, end_line: 49, status: exact}}
  - {id: EV-C-059, file: "source/src/main/java/com/albertsons/meitem/repository/mongo/CreateItemOverviewRepository.java", symbol: "findStaleItems", start_line: 24, end_line: 25, observation: "Stale-lock query on the item overview collection by lock.lockDate.", confidence: high, original_line_range: {start_line: 24, end_line: 25, status: exact}}
  - {id: EV-C-060, file: "source/src/main/resources/application.yml", symbol: "ITEM_LOCK_TIMEOUT", start_line: 255, end_line: 257, observation: "item.lock.duration and item.lock.cron-expression are unresolved env placeholders.", confidence: high, original_line_range: {start_line: 255, end_line: 257, status: exact}}
  - {id: EV-C-061, file: "source/src/main/java/com/albertsons/meitem/service/ItemLockServiceImpl.java", symbol: "ItemLockModel", start_line: 3, end_line: 5, observation: "The lock and document models used for writes come from the external meitem-core jar (com.albertsons.meitem.core.model.mongo).", confidence: high, original_line_range: {start_line: 3, end_line: 5, status: exact}}
  - {id: EV-C-062, file: "source/src/main/java/com/albertsons/meitem/repository/mongo/ItemTransientRepository.java", symbol: "ItemTransientModel", start_line: 3, end_line: 17, observation: "ItemTransientRepository (MongoRepository) is typed on the external ItemTransientModel; @Document mapping, @Indexed and @Version annotations of that model are not visible in this repository.", confidence: high, original_line_range: {start_line: 3, end_line: 17, status: exact}}
  - {id: EV-C-063, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java", symbol: "findAndReplace", start_line: 207, end_line: 214, observation: "Attribute update uses findAndReplace (whole-document replace, returnNew, no upsert, no version predicate).", confidence: high, original_line_range: {start_line: 207, end_line: 214, status: exact}}
  - {id: EV-C-064, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemAttributeServiceImpl.java", symbol: "upsert", start_line: 30, end_line: 37, observation: "Common item attribute uses upsert keyed by itemId with $setOnInsert (idempotent create by business key; no unique index visible).", confidence: high, original_line_range: {start_line: 30, end_line: 37, status: exact}}
  - {id: EV-C-065, file: "source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkUploadCountServiceImpl.java", symbol: "updateOne", start_line: 28, end_line: 42, observation: "Bulk upload counter increments with a pipeline updateOne ($add + $ifNull) on the bulk upload process document by ObjectId; errors are logged and swallowed.", confidence: high, original_line_range: {start_line: 28, end_line: 42, status: exact}}
  - {id: EV-C-066, file: "source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkUploadCountServiceImpl.java", symbol: "updateFirst", start_line: 51, end_line: 77, observation: "Error count is computed from a findOne read and written back with updateFirst $set (read-modify-write without a condition on the read values).", confidence: high, original_line_range: {start_line: 51, end_line: 77, status: exact}}
  - {id: EV-C-067, file: "source/src/main/java/com/albertsons/meitem/service/mongo/orgmas/impl/BrandMasterDataServiceImpl.java", symbol: "findAndReplace", start_line: 317, end_line: 321, observation: "Brand update loads the document, modifies it in memory and replaces it by _id with findAndReplace (last writer wins).", confidence: high, original_line_range: {start_line: 317, end_line: 321, status: exact}}
  - {id: EV-C-068, file: "source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java", symbol: "upsert", start_line: 829, end_line: 829, observation: "IMT user-preference sync builds UpdateOneModel with upsert(true).", confidence: high, original_line_range: {start_line: 829, end_line: 829, status: exact}}
  - {id: EV-C-069, file: "source/src/main/java/com/albertsons/meitem/service/imt/impl/ImtServiceImpl.java", symbol: "bulkWrite", start_line: 852, end_line: 858, observation: "IMT bulk path issues mongoTemplate.getCollection(...).bulkWrite(updates) (default ordered bulk, driver write concern).", confidence: high, original_line_range: {start_line: 852, end_line: 858, status: exact}}
  - {id: EV-C-070, file: "source/src/main/java/com/albertsons/meitem/service/deletemodifygtin/impl/DeleteModifyGtinServiceImpl.java", symbol: "deleteMany", start_line: 372, end_line: 406, observation: "GTIN delete issues 16 sequential raw-driver deleteMany calls across 14 collections per matched item; the class has no @Transactional annotation.", confidence: high, original_line_range: {start_line: 372, end_line: 406, status: exact}}
  - {id: EV-C-071, file: "source/src/main/java/com/albertsons/meitem/service/eg/impl/EGInfoServiceImpl.java", symbol: "updateMulti", start_line: 1262, end_line: 1282, observation: "Enrichment Gateway pipeline patches transientitem with updateFirst and transientsellingattributes with updateMulti as two separate writes.", confidence: high, original_line_range: {start_line: 1262, end_line: 1282, status: exact}}
  - {id: EV-C-072, file: "source/src/main/java/com/albertsons/meitem/service/bulkitemupload/impl/BulkItemProcessingServiceImpl.java", symbol: "updateFirst", start_line: 204, end_line: 215, observation: "Bulk processing marks a transient item with cicCreationError via updateFirst $set; failures are logged and swallowed.", confidence: high, original_line_range: {start_line: 204, end_line: 215, status: exact}}
  - {id: EV-C-073, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/CommonItemServiceImpl.java", symbol: "deleteByItemId", start_line: 239, end_line: 258, observation: "Transient and corporate cleanup issue sequential repository deletes across compliance, hierarchy, hierarchy v2, selling attributes, transient item and overview collections.", confidence: high, original_line_range: {start_line: 239, end_line: 258, status: exact}}
  - {id: EV-C-074, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java", symbol: "updateMulti", start_line: 655, end_line: 678, observation: "Attribute status SCHD->ACTV is applied with updateMulti filtered on effectiveDate <= now and status SCHD (idempotent conditional update); a @Scheduled every-8-minutes job and the change-stream listener both call it.", confidence: high, original_line_range: {start_line: 655, end_line: 678, status: exact}}
  - {id: EV-C-075, file: "source/src/main/java/com/albertsons/meitem/service/streams/MongoConfigStream.java", symbol: "ChangeStreamRequest", start_line: 21, end_line: 38, observation: "A DefaultMessageListenerContainer (auto-startup, single-thread executor) opens a change stream on collection attribute for insert/update/replace with UPDATE_LOOKUP on the primary mongoTemplate; no resume token is stored or supplied, so every running instance receives every event and restarts resume from the current point.", confidence: high, original_line_range: {start_line: 21, end_line: 38, status: exact}}
  - {id: EV-C-076, file: "source/src/main/java/com/albertsons/meitem/service/streams/DocumnetMessageListener.java", symbol: "updateAttributeStatus", start_line: 28, end_line: 51, observation: "Change-stream listener calls attributeService.updateAttributeStatus(attributeId) for updates of attribute.effectiveDate and for replace events with status SCHD.", confidence: high, original_line_range: {start_line: 28, end_line: 51, status: exact}}
  - {id: EV-C-077, file: "source/src/main/java/com/albertsons/meitem/utils/query/GtinSearchQueryFormation.java", symbol: "OP_SEARCH", start_line: 39, end_line: 62, observation: "GTIN search builds $search stages with named search indexes and autocomplete operators (Atlas Search aggregation stage).", confidence: high, original_line_range: {start_line: 39, end_line: 62, status: exact}}
  - {id: EV-C-078, file: "source/src/main/java/com/albertsons/meitem/repository/mongo/GtinStoreRepository.java", symbol: "maxTime", start_line: 131, end_line: 144, observation: "GTIN search aggregations apply maxTime(maxExecutionMillis) when positive; this is the only server-side operation time limit found in production code.", confidence: high, original_line_range: {start_line: 131, end_line: 144, status: exact}}
  - {id: EV-C-079, file: "source/src/main/java/com/albertsons/meitem/configuration/GtinSearchProperties.java", symbol: "maxExecutionMillis", start_line: 44, end_line: 44, observation: "meitem.gtin-search.max-execution-millis defaults to 3000 ms.", confidence: high, original_line_range: {start_line: 44, end_line: 44, status: exact}}
  - {id: EV-C-080, file: "source/src/main/java/com/albertsons/meitem/service/itemcreate/impl/ExpenseItemCreate.java", symbol: "counter", start_line: 277, end_line: 284, observation: "Same mock-CIC counter pattern on collection counter (also present in IngredientsItemCreate, ResaleOtherItemCreate and CreateItemTransactionService).", confidence: high, original_line_range: {start_line: 277, end_line: 284, status: exact}}
  - {id: EV-C-081, file: "source/src/main/java/com/albertsons/meitem/service/mongo/ValidationService.java", symbol: "getJsonSchemaByNameAndVersion", start_line: 33, end_line: 44, observation: "JSON schema documents are read from the secondary database on every validation call (no in-memory cache in this class); a missing schema raises SchemaValidationsException.", confidence: high, original_line_range: {start_line: 33, end_line: 44, status: exact}}
  - {id: EV-C-082, file: "source/src/main/java/com/albertsons/meitem/repository/mongoSecondary/SchemaValidationSecondaryRepository.java", symbol: "SchemaValidationSecondaryRepository", start_line: 9, end_line: 9, observation: "Secondary-database repository for SchemaValidations (external model).", confidence: high, original_line_range: {start_line: 9, end_line: 9, status: exact}}
  - {id: EV-C-083, file: "source/src/main/java/com/albertsons/meitem/interceptor/JwtTogglzTokenFilter.java", symbol: "itemTogglzAuditlogSecondaryRepository", start_line: 180, end_line: 181, observation: "Togglz console edits write an ItemTogglzAuditlog document to the secondary database.", confidence: high, original_line_range: {start_line: 180, end_line: 181, status: exact}}
  - {id: EV-C-084, file: "source/src/main/java/com/albertsons/meitem/model/mongo/maintenance/TabModel.java", symbol: "maintain_metadata", start_line: 18, end_line: 18, observation: "TabModel maps collection maintain_metadata (primary database, read via MaintainMetadataRepository).", confidence: high, original_line_range: {start_line: 18, end_line: 18, status: exact}}
  - {id: EV-C-085, file: "source/src/main/resources/application.yml", symbol: "SCHEMA_VALIDATION_COLLECTION", start_line: 369, end_line: 373, observation: "schema.collection (default schema_validations) and maintain.metadata.collection (default maintain_metadata) are declared; no production class in this repository reads these keys (consumers, if any, are in external jars).", confidence: high, original_line_range: {start_line: 369, end_line: 373, status: exact}}
  - {id: EV-C-086, file: "source/src/main/resources/db/indexes.txt", symbol: "expireAfterSeconds", start_line: 17, end_line: 17, observation: "db/indexes.txt is a manual script (not loaded by code) listing non-unique secondary indexes and a TTL index on itemauditlog.created_date (90 days); it contains no unique index and no owningRegion key.", confidence: high, original_line_range: {start_line: 17, end_line: 17, status: exact}}
  - {id: EV-C-087, file: "source/src/main/resources/config/liquibase/change2.xml", symbol: "unique", start_line: 14, end_line: 19, observation: "The only unique index definition in the repository is a sample changeSet on cubicValueTest in change2.xml, which master.xml does not include.", confidence: high, original_line_range: {start_line: 14, end_line: 19, status: exact}}
  - {id: EV-C-088, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/ItemDetailServiceImpl.java", symbol: "mongoclient", start_line: 209, end_line: 210, observation: "A MongoClient field is autowired (resolves to the @Primary client) but item-detail reads go through mongoTemplate.", confidence: high, original_line_range: {start_line: 209, end_line: 210, status: exact}}
  - {id: EV-C-089, file: "source/src/main/java/com/albertsons/meitem/service/distribution/impl/DirectStoreDistributionServiceImplV1.java", symbol: "ObjectId", start_line: 453, end_line: 453, observation: "Distribution card identifiers are generated client-side as new ObjectId strings (other paths use UUID.randomUUID and Mongo-assigned _id).", confidence: high, original_line_range: {start_line: 453, end_line: 453, status: exact}}
  - {id: EV-C-090, file: "source/src/main/java/com/albertsons/meitem/service/mongo/impl/AttributeServiceImpl.java", symbol: "UUID", start_line: 112, end_line: 112, observation: "Attribute business identifier is a random UUID generated in the request path.", confidence: high, original_line_range: {start_line: 112, end_line: 112, status: exact}}
  - {id: EV-C-091, file: "source/src/main/java/com/albertsons/meitem/service/mongo/CreateItemProxy.java", symbol: "publishKafkaMessageForOptivaIntegration", start_line: 174, end_line: 183, observation: "After item create returns (Db2 + Mongo writes complete), the proxy publishes an Optiva Kafka message (toggle MSP_OPTIVA_INTEGRATION) and then calls the legacy SIMS HTTP service (toggle ENABLE_AUDIT_INFO_AND_SIMS_UPDATE); none of these are inside the Mongo or Db2 transactions.", confidence: high, original_line_range: {start_line: 174, end_line: 183, status: exact}}
  - {id: EV-C-092, file: "source/src/test/java/com/albertsons/meitem/configuration/TestMongoConfig.java", symbol: "CONNECTION_STRING", start_line: 25, end_line: 25, observation: "Test-only embedded Mongo configuration uses a mongodb:// URI (not production evidence).", confidence: high, original_line_range: {start_line: 25, end_line: 25, status: exact}}
  - {id: EV-C-093, file: "source/src/main/resources/itemv1.query.properties", symbol: "insertItemV1", start_line: 1, end_line: 1, observation: "insertItemV1 is an INSERT statement into the Db2 item table.", confidence: high, original_line_range: {start_line: 1, end_line: 1, status: exact}}
  - {id: EV-C-094, file: "source/src/main/resources/itemv1.query.properties", symbol: "nationalIndUpdateQuery", start_line: 107, end_line: 107, observation: "nationalIndUpdateQuery is an UPDATE statement.", confidence: high, original_line_range: {start_line: 107, end_line: 107, status: exact}}
  - {id: EV-C-095, file: "source/src/main/resources/application.yml", symbol: "MongoTemplate", start_line: 292, end_line: 292, observation: "MongoTemplate logging is set to DEBUG (query text logged).", confidence: high, original_line_range: {start_line: 292, end_line: 292, status: exact}}
  - {id: EV-C-096, file: "source/src/main/java/com/albertsons/meitem/utils/ItemSearchUtil.java", symbol: "getCodecRegistry", start_line: 62, end_line: 66, observation: "Custom codecs (DoubleBigDecimalCodec, IntegerDoubleCodec, StringDecimalCodec) are applied per collection via withCodecRegistry on item-detail reads, not on the client.", confidence: high, original_line_range: {start_line: 62, end_line: 66, status: exact}}
  - {id: EV-C-097, file: "source/src/main/java/com/albertsons/meitem/service/file/DistributionSpreadsheetService.java", symbol: "listFilesResponse", start_line: 71, end_line: 71, observation: "Instance-level list in a singleton service holds per-request upload results (cleared at the start of each upload call and returned to the caller); concurrent uploads share this list.", confidence: high, original_line_range: {start_line: 71, end_line: 71, status: exact}}
  - {id: EV-C-098, file: "source/src/main/java/com/albertsons/meitem/service/file/IngredientAttributesFilesService.java", symbol: "listFilesResponse", start_line: 80, end_line: 80, observation: "Same shared instance-level per-request result list pattern for ingredient attribute file metadata uploads.", confidence: high, original_line_range: {start_line: 80, end_line: 80, status: exact}}
```

## Evidence Gaps

```yaml
evidence_gaps_C:
- id: EG-C-001
  subject: External jars meitem-core 3.0.9.2 and meitem-common-module 1.5.3.8
  missing: sources for most Mongo document models (@Document, @Indexed, @Version, shard keys), repositories used for writes (TransientDistributionRepository, ItemWorkflowRepository, ItemCommunicationEventsRepository, EgAttributeSourceInfoRepository*, CommonItemConsumerUnitRepository), Db2 services ItemDB2ServiceV2/V3/V4, ItemRepository, MaintenanceService and any component-scanned configuration
  impact_on_inventory: unique indexes, version fields, Db2 SQL for CIC generation and SIMS writes are not observable; jars are not cached locally
  evidence_refs:
  - EV-C-030
  - EV-C-036
  - EV-C-061
  - EV-C-062
- id: EG-C-002
  subject: MongoDB connection URI
  missing: values of MONGODB_URL_PREFIX and MONGODB_HOST (scheme, replicaSet, retryWrites, w, readPreference, timeouts, maxPoolSize, appName, TLS)
  impact_on_inventory: effective driver options and observed provider remain unresolved
  evidence_refs:
  - EV-C-003
  - EV-C-011
- id: EG-C-003
  subject: Deployed Atlas topology and indexes
  missing: current replica set vs target Global Cluster, zones, shard keys, deployed unique and TTL indexes, Atlas Search index definitions
  impact_on_inventory: external evidence per Atlas-design External Validation
  evidence_refs:
  - EV-C-077
  - EV-C-086
- id: EG-C-004
  subject: Db2 deployment and constraints
  missing: Db2 HA/DR and regional topology, primary key/unique constraint on SSITMCDS.CORP_ITEM_CD, isolation level, JDBC URL properties in DB2_HOST
  impact_on_inventory: CIC uniqueness enforcement point and Db2 failure behavior across regions are unresolved
  evidence_refs:
  - EV-C-021
  - EV-C-035
- id: EG-C-005
  subject: Liquibase host/db keys
  missing: mongodb.host and mongodb.name have no configuration key; values depend on environment variables MONGODB_HOST/MONGODB_NAME
  impact_on_inventory: startup behavior of the Liquibase connection is unresolved
  evidence_refs:
  - EV-C-014
- id: EG-C-006
  subject: Unresolved operational values
  missing: ITEM_LOCK_TIMEOUT, ITEM_LOCK_SCHDLR_CRON, CON_POOL_* values, ITEM_DATA_SOURCE, SAVEDRAFT_RETRY_* overrides
  impact_on_inventory: lock expiry, pool sizes and read-source selection are unknown
  evidence_refs:
  - EV-C-021
  - EV-C-050
  - EV-C-054
  - EV-C-060
```

## Uncertainties

```yaml
uncertainties_C:
- id: UNC-C-001
  subject: Transaction participation of mongoTemplate
  detail: mongoTemplate is built with its own internal database factory while mongoTransactionManager binds sessions to the separate mongoDatabaseFactory bean; with SessionSynchronization.ALWAYS the template may start its own synchronized session instead of joining the manager session. Exact runtime behavior depends on Spring Data MongoDB resource-key equality and was not executed.
  confidence: low
  evidence_refs:
  - EV-C-004
  - EV-C-006
- id: UNC-C-002
  subject: NESTED propagation with MongoTransactionManager inside a Db2 transaction
  detail: updateLiveCollections requests NESTED on mongoTransactionManager; MongoTransactionManager does not provide savepoints, so the effective behavior (new Mongo transaction vs exception when a Mongo transaction is already active) depends on call context.
  confidence: medium
  evidence_refs:
  - EV-C-040
  - EV-C-041
- id: UNC-C-003
  subject: Boot auto-configuration back-off
  detail: Mongo and DataSource auto-configuration are expected to back off because user beans exist; HibernateJpaAutoConfiguration is expected to create an EntityManagerFactory over db2DataSource with no entities while JpaTransactionManager backs off. Not verified against the Boot 3.3.4 jar (not cached).
  confidence: medium
  evidence_refs:
  - EV-C-003
  - EV-C-020
  - EV-C-023
  - EV-C-026
- id: UNC-C-004
  subject: Role of Db2
  detail: Repository shows Db2 SIMS tables receiving inserts, updates and deletes during item creation, discontinued-division handling and maintenance, and CIC identity derived from Db2. The approved context declares MongoDB as authoritative state and does not list Db2. Whether Db2 is a transactional system of record for corporate item identity or a downstream legacy target needs architecture confirmation.
  confidence: medium
  evidence_refs:
  - EV-C-033
  - EV-C-035
  - EV-C-038
  - EV-C-045
- id: UNC-C-005
  subject: Write-site counts
  detail: Counts are a lower bound based on declared receiver types; writes inside external jars and through other receivers are not counted.
  confidence: medium
  evidence_refs:
  - EV-C-073
- id: UNC-C-006
  subject: Liquibase connection at startup
  detail: Whether MongoConnection.open blocks or fails startup when MongoDB is unreachable or when mongodb.host is unset depends on liquibase-mongodb and driver behavior.
  confidence: low
  evidence_refs:
  - EV-C-014
```

## Composer Notes

- Place `mongodb_client_inventory`, `mongodb_scope_bindings`, `transactions`, `concurrency_and_consistency`, `atlas_global_cluster_relevant_fields`, `direct_state_stores`, `state_and_consistency_summary` and `data_loaded_local_state` under `## State and Consistency`; merge `kafka_scenario_inputs_topic_c` into the composed `kafka_scenario_inputs` (topic D owns the Kafka fields).
- MongoDB is confirmed through `production_code_evidence` (client beans, 104 repositories, 420 write sites); scope bindings MDB-INT-001..003 resolve to service key `mongodb`, in_scope, `api_variant: native_mongodb` from approved context with `observed_variant: unknown`.
- IBM Db2 is used by production code but has no dependency-standard registry key; the composer decides the gap record (registry `entry_missing`) and whether the undeclared Db2 write path is an architecture-context observation (UNC-C-004). Topic A owns registry resolution.
- Scheduler semantics for stale-lock cleanup (two `@Scheduled` methods on `item.lock.cron-expression`) and the every-8-minutes attribute status job belong to topic F; this topic supplies the lock data model and write semantics (EV-C-056, EV-C-057, EV-C-074).
- Health: `management.health.db.enabled: false` and `DB2HealthCheck` swallow behavior are relevant to topic G; Mongo health contribution with two `MongoTemplate` beans is topic G's call (EV-C-024, EV-C-025).
- Atlas Search `$search` usage is a repository indicator consistent with the Atlas provider; keep it separate from approved-context provenance and do not treat it as deployed-topology proof.
- Approved-context validation by `tools/validate_atlas_kafka_scenario.py`: consistent (KAFKA-SCENARIO-006), deployed topology unverified.
