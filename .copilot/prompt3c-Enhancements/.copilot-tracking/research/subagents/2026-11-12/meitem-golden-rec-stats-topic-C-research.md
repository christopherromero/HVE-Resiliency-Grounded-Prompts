<!-- markdownlint-disable-file -->
# Topic C Research: Data Stores (MongoDB Atlas, IBM DB2 SIMS, Spring Session)

Step 1 inventory topic subagent C for meitem-golden-rec-stats (assessment workspace meitem-golden-rec-stats-11122026). Discovery only. Repository root is `source/` (Spring Boot plugin 3.4.13, Java 17, 60 main Java files, 0 test Java files). Every evidence range was resolved by script against raw file lines (brace-matched method ranges, anchor ranges) and re-verified when this document was generated. Counts and absence statements come from `os.walk` scans of `source/` (126 text files scanned, gitignore not honored; `.git`, `build`, `.gradle`, `target`, `out`, `bin` and binary files excluded). Credential values present in some repository files are never reproduced here.

## Research Questions

1. How are the MongoDB clients, factories, templates and repositories built, which settings are explicit, and which come from driver defaults?
2. Which `mongodb_scope_bindings` apply per production integration, and what provider evidence exists?
3. Which collections are read and written, by which template, and with which identity, upsert, conflict and transaction behavior?
4. How is the Spring Session store configured and what does the application keep in the session?
5. How is IBM DB2 (SIMS) wired, when is it enabled, and does production code only read from it?
6. Which collections hold state this application owns, and which state is written by other systems?
7. Which Atlas Global Cluster contract facts (region fields, uniqueness, write and read semantics, operation identity) appear in the repository?
8. Which data facts feed `kafka_scenario_inputs`, and which data-side side effects and uncertainties remain?

## Topic Metadata

```yaml
topic_c_metadata:
  topic: C
  title: 'Data stores: MongoDB Atlas (golden record and MEITEM source), IBM DB2 (SIMS), Spring Session store'
  assessment_workspace: meitem-golden-rec-stats-11122026
  repository_root: source
  phase: inventory
  id_prefixes:
    evidence: EV-C-
    evidence_gap: EG-C-
    uncertainty: UNC-C-
    mongodb_integration: MDB-INT-
    write_site: WS-C-
    side_effect: SE-C-
    context_match_observation: CMO-C-
  governing_inputs_read:
  - .github/copilot-instructions.md
  - prompts/01-create-inventory-hve-task-researcher.prompt.md
  - application-context/application-architecture-context.yml
  - application-context/designs/Atlas-design.md
  - application-context/designs/Processing-design.md
  - grounding/governance/shared-service-assessment-scope-schema.yml
  - grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
  - grounding/governance/cosmos-mongodb-variant-policy.yml
  - grounding/dependencies/springboot-mongodb.md
  - grounding/registry/dependency-standard-registry.yml
  framework_verification_sources:
  - '~/.m2 spring-boot-dependencies 3.4.12 BOM (nearest cached to plugin 3.4.13): mongodb.version 5.2.1, spring-session.version 3.4.6, db2-jdbc.version 11.5.9.0'
  - '~/.m2 spring-boot-autoconfigure 3.4.12 jar: configuration metadata and session auto-configuration class constants'
  - '~/.m2 mongodb-driver-core 5.2.1 and bson 5.2.1 jars: MongoClientSettings defaults printed by a Java 21 source-launcher program'
  scan_method: os.walk filesystem scans plus comment-stripped Java token scans and script-verified evidence ranges
  scanned_text_files: 126
  main_java_files: 60
  test_java_files: 0
  disabled_domain_files_used: none (Dockerfile, Actionsfile and Scripts were not inspected for this topic)
```

## MongoDB Client Construction

Two production MongoDB clients exist, both built in `MongoDbConfiguration` (EV-C-002 to EV-C-008). Each `MongoDatabaseFactory` bean creates its `MongoClient` inline with `MongoClients.create(new ConnectionString(...))`, so neither client is a Spring bean and no `MongoClientSettings` builder or customizer exists (token scan: 0). The URI builder keeps only the scheme from the prefix variable, drops anything after the first `/` of the host variable, and appends exactly `authSource=admin&ssl=true` (EV-C-006 to EV-C-008). The effective client options are therefore those two options plus MongoDB Java driver 5.2.1 defaults, apart from options a `mongodb+srv` DNS TXT record may contribute (external). Boot Mongo auto-configuration (sync and reactive) is excluded explicitly (EV-C-001), and no `spring.data.mongodb.*` key exists in production configuration (application.yml `data:` key scan: 0; spring.data.mongodb.uri whole-tree scan: 0).

```yaml
mongodb_client_inventory:
  clients:
  - client_id: MDB-CLIENT-001
    integration_ref: MDB-INT-001
    database_role: golden record database
    factory_bean: meitemGoldenrecordFactory (@Primary MongoDatabaseFactory, SimpleMongoClientDatabaseFactory)
    template_bean: meitemGoldenrecordMongoTemplate (@Primary MongoTemplate)
    mongo_client_bean: none (client created inline inside the factory bean method)
    construction: MongoClients.create(new ConnectionString(scheme + '://' + encoded user:password@ + host + '/?authSource=admin&ssl=true'))
    config_prefix: meitemgoldenrecord.mongodb
    env_placeholders:
    - MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX
    - MEITEM_GOLDENRECORD_MONGODB_DBNAME
    - MEITEM_GOLDENRECORD_MONGODB_HOST
    - MEITEM_GOLDENRECORD_MONGODB_USER_NAME
    - MEITEM_GOLDENRECORD_MONGODB_PWD
    placeholder_defaults: none
    converter: MappingMongoConverter with GoldenItemRecordReadConverter (reading only) and DefaultMongoTypeMapper(null)
    repositories_bound: com.albertsons.meitem.goldenrecord.repository (GoldenItemRecordRepository, UserProfileRepository)
    startup_work: ApplicationRunners create gr_stats_audit and ods_stats_audit when absent; a daemon thread warms health-claims caches; AttributeMappingService reads gr_attributeMapping during bean construction
    evidence_refs:
    - EV-C-001
    - EV-C-002
    - EV-C-003
    - EV-C-006
    - EV-C-007
    - EV-C-008
    - EV-C-009
    - EV-C-010
    - EV-C-011
    - EV-C-012
    - EV-C-014
    - EV-C-016
    - EV-C-085
  - client_id: MDB-CLIENT-002
    integration_ref: MDB-INT-002
    database_role: MEITEM source database (ODS collections)
    factory_bean: meitemDevFactory (MongoDatabaseFactory, not @Primary)
    template_bean: meitemDevMongoTemplate (not @Primary)
    mongo_client_bean: none (client created inline inside the factory bean method)
    construction: same URI builder as MDB-CLIENT-001 with meitemdev.mongodb values
    config_prefix: meitemdev.mongodb
    env_placeholders:
    - MEITEM_SOURCE_MONGODB_URL_PREFIX
    - MEITEM_SOURCE_MONGODB_DBNAME
    - MEITEM_SOURCE_MONGODB_HOST
    - MEITEM_SOURCE_MONGODB_USER_NAME
    - MEITEM_SOURCE_MONGODB_PWD
    placeholder_defaults: none
    converter: MappingMongoConverter with DefaultMongoTypeMapper(null); no custom conversions
    repositories_bound: none
    evidence_refs:
    - EV-C-004
    - EV-C-005
    - EV-C-006
    - EV-C-007
    - EV-C-008
    - EV-C-013
    - EV-C-015
  settings_applied_in_code:
    uri_options_added:
    - authSource=admin
    - ssl=true
    connect_timeout: not set
    socket_read_timeout: not set
    server_selection_timeout: not set
    operation_timeout_ms: not set
    max_pool_size: not set
    min_pool_size: not set
    max_wait_time: not set
    max_connection_idle_time: not set
    retry_writes: not set
    retry_reads: not set
    read_preference: not set
    read_concern: not set
    write_concern: not set (no WriteConcern, WriteConcernResolver or WriteResultChecking on either template)
    app_name: not set
    query_max_time: 'not set (token scan maxTime/maxTimeMS/timeoutMS: 0)'
    env_option_passthrough: 'none: normalizeMongoScheme keeps only the scheme and normalizeHost drops text after the first ''/'''
  driver_default_settings_verified:
    driver_version_basis: mongodb.version 5.2.1 in spring-boot-dependencies 3.4.12 (3.4.13 BOM not cached)
    verification_method: MongoClientSettings.builder().applyConnectionString(...) printed with mongodb-driver-core 5.2.1 for mongodb:// and mongodb+srv:// URIs carrying authSource=admin&ssl=true
    connect_timeout_ms: 10000
    socket_read_timeout_ms: 0
    server_selection_timeout_ms: 30000
    timeout_ms: null (CSOT not enabled)
    pool_max_size: 100
    pool_min_size: 0
    pool_max_wait_ms: 120000
    pool_max_connecting: 2
    max_connection_idle_ms: 0
    max_connection_life_ms: 0
    heartbeat_frequency_ms: 10000
    local_threshold_ms: 15
    retry_writes: true
    retry_reads: true
    read_preference: primary
    read_concern: server default (level null)
    write_concern: server default (w null, wtimeout null, journal null)
    app_name: 'null'
    tls_enabled: true
    srv_txt_note: with mongodb+srv the DNS TXT record of the deployed host can add options; this is outside the repository
  spring_boot_autoconfiguration:
    MongoAutoConfiguration: excluded explicitly (EV-C-001)
    MongoDataAutoConfiguration: excluded explicitly (EV-C-001)
    MongoReactiveAutoConfiguration_and_MongoReactiveDataAutoConfiguration: excluded explicitly (EV-C-001); mongodb-driver-reactivestreams is declared but unused (EV-C-018)
    auto_index_creation: not enabled (MongoMappingContext created without setAutoIndexCreation; no @Indexed annotations, token scan 0)
    type_mapping: DefaultMongoTypeMapper(null) on both templates, so no _class field is written
  build_facts:
    boot_plugin: 3.4.13 with dependency-management 1.1.4 (EV-C-021)
    embedded_mongo: test-only flapdoodle 4.21.0; no Java tests exist (EV-C-022)
  template_injection_sites:
    golden_record_template:
    - GoldenItemRecordService (EV-C-033)
    - GoldenItemRecordController (EV-C-048)
    - UserAuthenticationService (EV-C-065)
    - AttributeMappingService (EV-C-085)
    - KafkaMessageCountService (EV-C-098)
    - MspOdsAttributesController goldenRecordMongoTemplate (EV-C-075)
    - GoldenRecordStatisticsService and DataCompareService (EV-C-083, EV-C-084)
    meitem_source_template:
    - GoldenItemRecordController (EV-C-048)
    - MspOdsAttributesController mongoTemplate (EV-C-075)
    - ItemOverviewService (EV-C-087)
    - ODSRecordService (EV-C-092)
    - OdsHealthClaimsService (EV-C-095)
    - MeitemDevMetadataController (EV-C-097)
  non_production_configuration_artifacts:
  - 'application-local.yml.example: Atlas-style hosts for both databases on two cluster hosts; not loaded under this name (EV-C-111)'
  - 'application-test.yml: keys of another application, not bound by this code (EV-C-112)'
  - 'additional-spring-configuration-metadata.json: declares spring.mongodb.* and spring.data.mongodb.database keys that no code binds (EV-C-113)'
  - 'application.yml mongo-collection key: not read by main code (EV-C-117)'
  connection_failure_behavior_at_startup: factory beans throw IllegalArgumentException only for a missing or empty host/prefix; MongoClients.create starts background server monitoring without blocking bean creation, but AttributeMappingService (constructor read, errors swallowed), two collection runners (errors swallowed) and the warm-up thread issue golden record operations during startup
```

## MongoDB Scope Bindings

Provider resolution follows `provider_aware_scope_binding`. Approved context declares `dependency_variants.mongodb` source `{provider: atlas, deployment_model: replica_set}` and target `{provider: atlas, deployment_model: global_cluster}`, and `shared_service_assessment_scope.services.mongodb` is `in_scope`. Production code contains the native MongoDB detect patterns of the behavior standard (`authSource=admin` and `mongodb+srv`/`mongodb` scheme handling, EV-C-006, EV-C-008), and the whole-tree Cosmos scan returned 0 hits. Atlas host names (`*.mongodb.net`) appear only in non-production files (14 hits in 9 files: example profile, documentation, a utility script and a foreign test resource; EV-C-111, EV-C-114, EV-C-115). The schema rule says a URI scheme alone does not establish Atlas, so the observed provider stays `unknown` while the observed API variant is `native_mongodb`. The Spring Session store is not a separate client; it uses a `MongoOperations` bean (EV-C-071, see Spring Session Store).

```yaml
mongodb_scope_bindings:
- integration_id: MDB-INT-001
  standard_id: SPRINGBOOT-MONGODB
  client_ref: MDB-CLIENT-001
  client_bean: meitemGoldenrecordFactory / meitemGoldenrecordMongoTemplate (@Primary)
  database_name_key: meitemgoldenrecord.mongodb.database (${MEITEM_GOLDENRECORD_MONGODB_DBNAME})
  api_variant: native_mongodb
  api_variant_source: approved_context dependency_variants.mongodb.target.provider atlas
  observed_variant: native_mongodb
  observed_variant_basis: standard detect_patterns authSource=admin and mongodb+srv scheme literal in production URI builder; zero Cosmos indicators in the tree
  observed_provider: unknown
  observed_provider_basis: Atlas host names only in non-production files; production host is an environment placeholder
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: golden item records (read, attribute edits, create, replace, delete), user accounts, edit audit logs, statistics and mapping reads; also the session store database (MDB-INT-001 session use)
  evidence_refs:
  - EV-C-002
  - EV-C-003
  - EV-C-006
  - EV-C-008
  - EV-C-012
  - EV-C-023
  - EV-C-036
  - EV-C-040
  - EV-C-067
  - EV-C-071
- integration_id: MDB-INT-002
  standard_id: SPRINGBOOT-MONGODB
  client_ref: MDB-CLIENT-002
  client_bean: meitemDevFactory / meitemDevMongoTemplate
  database_name_key: meitemdev.mongodb.database (${MEITEM_SOURCE_MONGODB_DBNAME})
  api_variant: native_mongodb
  api_variant_source: 'approved_context (description names two MongoDB Atlas databases: golden record and MEITEM source)'
  observed_variant: native_mongodb
  observed_variant_basis: same URI builder as MDB-INT-001
  observed_provider: unknown
  observed_provider_basis: production host is an environment placeholder; the example profile places this database on a different cluster host than MDB-INT-001
  service_key: mongodb
  assessment_scope: in_scope
  scope_source: approved_context shared_service_assessment_scope.services.mongodb
  role_observed: MEITEM source (ODS) collections read for dashboards and comparison; one write path updates caller-selected collections (WS-C-010)
  evidence_refs:
  - EV-C-004
  - EV-C-005
  - EV-C-013
  - EV-C-075
  - EV-C-079
  - EV-C-087
  - EV-C-092
  - EV-C-095
  - EV-C-097
```

```yaml
cosmos_mongodb_variant_resolution:
  throughput_model: unknown
  resolution_source: unresolved
  default_applied: false
  resolution_status: not_applicable
  selected_assessment_state: target
  observed_throughput_model: unknown
  deployed_variant_verified: false
  policy_id: COSMOS-MONGODB-VARIANT
  policy_version: 1.0.0
  policy_path: grounding/governance/cosmos-mongodb-variant-policy.yml
  policy_case: native_mongodb_not_eligible
  evidence: []
  exception_reference: not_available
  basis: both integrations resolve to native MongoDB (approved Atlas provider); Cosmos DB production use is absent (whole-tree Cosmos scan 0 hits)
```

## Repositories, Documents and Collections

```yaml
mongodb_repositories:
- repository: GoldenItemRecordRepository
  extends: MongoRepository<GoldenItemRecord, String>
  template: meitemGoldenrecordMongoTemplate (mongoTemplateRef)
  collection: gr_goldenitemrecord
  methods:
  - findByUpc
  - findByItemId
  - findAllByUpc
  - findAllByItemId
  - inherited save/findById/findAll/existsById/deleteById
  custom_queries: none (@Query absent)
  evidence_refs:
  - EV-C-001
  - EV-C-023
- repository: UserProfileRepository
  extends: MongoRepository<UserProfile, String>
  template: meitemGoldenrecordMongoTemplate (mongoTemplateRef)
  collection: userprofiles
  methods:
  - findByUsername
  custom_queries: none
  production_injection: none (UserAuthenticationService uses MongoTemplate)
  evidence_refs:
  - EV-C-024
  - EV-C-065
```

```yaml
mongodb_document_classes:
- class: GoldenItemRecord
  collection: gr_goldenitemrecord
  id: String @Id (ObjectId when generated)
  fields: upc, itemId, rawDocument (org.bson.Document)
  version_field: none
  index_annotations: none
  region_field: none
  evidence_refs:
  - EV-C-025
  - EV-C-026
  - EV-C-016
- class: UserProfile
  collection: userprofiles
  id: String @Id (ObjectId when generated)
  fields: username, password (BCrypt hash or legacy plain text), email, fullName, role, active
  serializable: yes (serialVersionUID 1L, stored in HTTP session)
  version_field: none
  index_annotations: none
  region_field: none
  evidence_refs:
  - EV-C-027
- class: GrStatsAudit
  collection: gr_stats_audit
  used_by_main_code: no (inserts use raw Document)
  evidence_refs:
  - EV-C-028
  - EV-C-040
- class: OdsStatsAudit
  collection: ods_stats_audit
  used_by_main_code: no (inserts use raw Document)
  evidence_refs:
  - EV-C-029
  - EV-C-081
- class: GoldenRecordStatisticsDoc
  collection: gr_goldenrecordStatistics
  used_by_main_code: read only
  evidence_refs:
  - EV-C-030
  - EV-C-083
- class: ItemOverview
  collection: itemOverview (MEITEM source)
  used_by_main_code: read only
  evidence_refs:
  - EV-C-031
  - EV-C-087
- class: ODSRecord
  collection: itemOverview (MEITEM source)
  used_by_main_code: read model
  evidence_refs:
  - EV-C-032
```

```yaml
collection_inventory:
  golden_record_database:
  - collection: gr_goldenitemrecord
    access: read and write
    writers_in_repo:
    - WS-C-001
    - WS-C-002
    - WS-C-003
    - WS-C-004
    - WS-C-005
    - WS-C-006
    other_writers: yes (metaData.goldenRecordUpdatedOn and metaData.lastUpdatedCategory are read but never set by this code)
    evidence_refs:
    - EV-C-025
    - EV-C-047
  - collection: gr_stats_audit
    access: insert only (plus create at startup)
    writers_in_repo:
    - WS-C-007
    - WS-C-012
    evidence_refs:
    - EV-C-009
    - EV-C-040
  - collection: ods_stats_audit
    access: insert only (plus create at startup)
    writers_in_repo:
    - WS-C-011
    - WS-C-013
    evidence_refs:
    - EV-C-010
    - EV-C-081
  - collection: userprofiles
    access: read and write
    writers_in_repo:
    - WS-C-008
    - WS-C-009
    evidence_refs:
    - EV-C-066
    - EV-C-067
  - collection: user_sessions
    access: read and write through Spring Session
    writers_in_repo:
    - WS-C-014
    evidence_refs:
    - EV-C-071
  - collection: gr_goldenrecordStatistics
    access: read only
    evidence_refs:
    - EV-C-083
  - collection: gr_attributeMapping
    access: read only (once at startup)
    evidence_refs:
    - EV-C-085
    - EV-C-086
  - collection: gr_legacyEG_comparison
    access: read only
    evidence_refs:
    - EV-C-084
  - collection: caller-supplied golden record collection
    access: read only (smic-groups, unique attribute endpoints)
    evidence_refs:
    - EV-C-053
    - EV-C-054
  meitem_source_database:
  - collection: itemOverview and itemoverview (both name variants)
    access: read
    evidence_refs:
    - EV-C-031
    - EV-C-088
    - EV-C-089
    - EV-C-091
  - collection: maintain_audit (with $lookup into itemoverview)
    access: read
    evidence_refs:
    - EV-C-090
  - collection: itemoverview_extended (with $lookup into egattributesourceinfo, sellingattributes, healthclaimsmasterdata, healthclaimmasterranking)
    access: read
    evidence_refs:
    - EV-C-096
  - collection: mapped ODS collections (gr_attributeMapping SourceCollection values plus itemoverview, three name variants each)
    access: read
    evidence_refs:
    - EV-C-093
    - EV-C-094
  - collection: caller-supplied collection (search, collection list, sample fields, ODS update, combined ODS lookups)
    access: read and write (WS-C-010)
    evidence_refs:
    - EV-C-055
    - EV-C-076
    - EV-C-077
    - EV-C-079
    - EV-C-097
```

## Data Access Catalog

Generated by script from comment-stripped Java: every call on a `MongoTemplate`, `MongoRepository`, raw `MongoCollection` or `JdbcTemplate` variable, with the enclosing method (brace-matched), template, database and collection. Totals: 88 call sites, 75 reads, 13 writes; by database {"golden_record": 49, "meitem_source": 38, "sims_db2": 1}; writes by database {"golden_record": 12, "meitem_source": 1, "sims_db2": 0}. Raw-driver writes through `getCollection(...).insertOne` are counted as writes.

```yaml
data_access_catalog:
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", line: 144, method: ensureGrStatsAuditCollection, template: mongoTemplate, access: template, database: golden_record, operation: collectionExists, rw: read, collections: [gr_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", line: 145, method: ensureGrStatsAuditCollection, template: mongoTemplate, access: template, database: golden_record, operation: createCollection, rw: write, collections: [gr_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", line: 160, method: ensureOdsStatsAuditCollection, template: mongoTemplate, access: template, database: golden_record, operation: collectionExists, rw: read, collections: [ods_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", line: 161, method: ensureOdsStatsAuditCollection, template: mongoTemplate, access: template, database: golden_record, operation: createCollection, rw: write, collections: [ods_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 166, method: getSmicGroups, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 369, method: getUniqueMspGoldenRecordAttributesByGroupCategory, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 520, method: findOneInOdsCollection, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 527, method: findOneInOdsCollection, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", line: 535, method: findOneInOdsCollection, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", line: 32, method: listCollections, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: getCollectionNames, rw: read, collections: [database_metadata]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", line: 37, method: listCollections, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: getDb, rw: read, collections: [database_metadata]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", line: 45, method: getSampleFields, template: meitemDevMongoTemplate, access: template, database: meitem_source, operation: getCollection, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", line: 46, method: getSampleFields, template: coll, access: driver_collection, database: meitem_source, operation: find, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 92, method: searchMspOdsData, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 122, method: getAvailableCollections, template: mongoTemplate, access: template, database: meitem_source, operation: getCollectionNames, rw: read, collections: [database_metadata]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 214, method: updateOdsData, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 243, method: updateOdsData, template: mongoTemplate, access: template, database: meitem_source, operation: updateFirst, rw: write, collections: [caller_supplied_collection]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", line: 329, method: recordOdsAuditEntry, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: getCollection.insertOne, rw: write, collections: [ods_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java", line: 69, method: loadMappingsFromMongo, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: findAll, rw: read, collections: [gr_attributeMapping]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DataCompareService.java", line: 38, method: findNutritionInfoComparisonForUpcs, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_legacyEG_comparison]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java", line: 68, method: findDivisionExpansions, template: simsJdbcTemplate, access: jdbc, database: sims_db2, operation: queryForList, rw: read, collections: [SQLDAT3 tables]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 62, method: findByUpc, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 75, method: findByItemId, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 84, method: findAllByUpc, template: repository, access: repository, database: golden_record, operation: findAllByUpc, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 92, method: findAllByItemId, template: repository, access: repository, database: golden_record, operation: findAllByItemId, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 100, method: findById, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 108, method: getAllRecords, template: repository, access: repository, database: golden_record, operation: findAll, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 116, method: saveRecord, template: repository, access: repository, database: golden_record, operation: save, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 125, method: updateRecordAttribute, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 138, method: updateRecordAttribute, template: mongoTemplate, access: template, database: golden_record, operation: updateFirst, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 141, method: updateRecordAttribute, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 154, method: updateRecordAttributes, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 161, method: updateRecordAttributes, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 178, method: updateRecordAttributes, template: mongoTemplate, access: template, database: golden_record, operation: updateFirst, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 180, method: updateRecordAttributes, template: repository, access: repository, database: golden_record, operation: findById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 213, method: updateRecordAttributeByUpc, template: mongoTemplate, access: template, database: golden_record, operation: updateFirst, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 246, method: recordAuditEntry, template: mongoTemplate, access: template, database: golden_record, operation: getCollection.insertOne, rw: write, collections: [gr_stats_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 281, method: updateRecordAttributeByItemId, template: mongoTemplate, access: template, database: golden_record, operation: updateFirst, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 321, method: findLastUpdatedCategoryStats, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 382, method: findNutritionFactsStats, template: mongoTemplate, access: template, database: golden_record, operation: count, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 402, method: findNutritionFactsStats, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 484, method: findNutritionFactsCategoryStats, template: mongoTemplate, access: template, database: golden_record, operation: count, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 548, method: aggregateMissingNutritionFactsByCategory, template: mongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 634, method: findHealthClaimsStats, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 800, method: getHealthClaimsGroupCodes, template: mongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 846, method: getHealthClaimsSources, template: mongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 944, method: getHealthClaimsBatch, template: mongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1084, method: getHealthClaimsEstimatedCount, template: mongoTemplate, access: template, database: golden_record, operation: getCollection.estimatedDocumentCount, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1094, method: getHealthClaimsEstimatedCount, template: mongoTemplate, access: template, database: golden_record, operation: aggregate, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1120, method: computeAndCacheCount, template: mongoTemplate, access: template, database: golden_record, operation: count, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1181, method: deleteRecord, template: repository, access: repository, database: golden_record, operation: existsById, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", line: 1182, method: deleteRecord, template: repository, access: repository, database: golden_record, operation: deleteById, rw: write, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenRecordStatisticsService.java", line: 30, method: getLatestStats, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [gr_goldenrecordStatistics]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenRecordStatisticsService.java", line: 47, method: getRawStats, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [gr_goldenrecordStatistics]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 77, method: findAll, template: mongoTemplate, access: template, database: meitem_source, operation: findAll, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 79, method: findAll, template: mongoTemplate, access: template, database: meitem_source, operation: findAll, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 86, method: count, template: mongoTemplate, access: template, database: meitem_source, operation: count, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 88, method: count, template: mongoTemplate, access: template, database: meitem_source, operation: count, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 113, method: countByOriginatorSource, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 155, method: countByNavigationType, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 198, method: countByInitiatorPersona, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 265, method: findSimsNewItemStats, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 324, method: findSimsNewItemStatsSummary, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 406, method: findSimsNewItemStatsPaged, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 479, method: findMspNewItemStats, template: mongoTemplate, access: template, database: meitem_source, operation: aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 547, method: findMspNewItemStatsSummary, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 645, method: findMspNewItemStatsPaged, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemOverview, itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 732, method: findNewItemCreations, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [maintain_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 798, method: findNewItemCreationSummary, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [maintain_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 876, method: findNewItemCreationsPaged, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [maintain_audit]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 938, method: countAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: count, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 939, method: countAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: count, rw: read, collections: [itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 944, method: findOneAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", line: 946, method: findOneAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java", line: 761, method: enrichItemsWithGoldenDb, template: goldenRecordMongoTemplate, access: template, database: golden_record, operation: find, rw: read, collections: [gr_goldenitemrecord]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 113, method: findOneInCollection, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [mapped_ods_collections]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 117, method: findOneInCollection, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [mapped_ods_collections]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 122, method: findOneInCollection, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [mapped_ods_collections]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 128, method: findOneInCollection, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [mapped_ods_collections]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 203, method: findOneAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [itemOverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", line: 206, method: findOneAcrossCollections, template: mongoTemplate, access: template, database: meitem_source, operation: findOne, rw: read, collections: [itemoverview]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java", line: 63, method: findHealthClaims, template: mongoTemplate, access: template, database: meitem_source, operation: getCollection.aggregate, rw: read, collections: [itemoverview_extended]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 35, method: authenticate, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 44, method: authenticate, template: mongoTemplate, access: template, database: golden_record, operation: save, rw: write, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 67, method: findUserByUsername, template: mongoTemplate, access: template, database: golden_record, operation: findOne, rw: read, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 94, method: registerUser, template: mongoTemplate, access: template, database: golden_record, operation: exists, rw: read, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 99, method: registerUser, template: mongoTemplate, access: template, database: golden_record, operation: exists, rw: read, collections: [userprofiles]}
  - {file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", line: 115, method: registerUser, template: mongoTemplate, access: template, database: golden_record, operation: save, rw: write, collections: [userprofiles]}
```

## Write-Site Catalog

No write in main code uses a transaction, `@Version`, a conditional update on a prior value, `findAndModify`, an upsert flag or bulk operations (token scans: @Transactional 0, ClientSession/withTransaction 0, @Version 0, findAndModify/upsert 0, bulk 0). Every update is a read followed by a separate `updateFirst` or `save`.

```yaml
mongodb_write_site_catalog:
- id: WS-C-001
  operation: repository.save (insert when id null, otherwise full-document replace by _id with upsert semantics)
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - POST /msp-golden-record/api/v1/golden-records (createRecord)
  - PUT /msp-golden-record/api/v1/golden-records/{id} (updateRecord, after findById)
  id_strategy: generated ObjectId when the request omits id; caller-supplied id otherwise (public setter)
  idempotency_facts: a repeated POST without id creates another document; no unique index on upc or itemId is declared in code and finders expect duplicates
  conflict_handling: none (no @Version, PUT replaces the whole document read earlier by another request)
  transaction: none
  audit: no audit entry for POST or PUT
  concurrent_writer_facts: other systems also write this collection (metaData fields); a PUT replaces fields written by them since the read
  mapping_note: GoldenItemRecord maps rawDocument as a stored field (UNC-C-003)
  evidence_refs:
  - EV-C-025
  - EV-C-026
  - EV-C-036
  - EV-C-056
  - EV-C-057
- id: WS-C-002
  operation: updateFirst $set one attribute by _id
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - PATCH /api/v1/golden-records/{id}/attribute
  id_strategy: existing _id (ObjectId or string)
  idempotency_facts: $set of the same value is repeat-safe; the audit insert that follows is not
  conflict_handling: path-exists check on a separate prior read; no prior-value condition
  transaction: none
  audit: WS-C-007 after the update
  concurrent_writer_facts: last writer wins per field
  evidence_refs:
  - EV-C-037
  - EV-C-043
  - EV-C-058
- id: WS-C-003
  operation: updateFirst with several $set by _id
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - PATCH /api/v1/golden-records/{id}/attributes
  id_strategy: existing _id
  idempotency_facts: $set repeat-safe; one audit insert per attribute follows
  conflict_handling: path checks on a prior read; no prior-value condition
  transaction: none
  audit: WS-C-007 per attribute in a loop
  concurrent_writer_facts: last writer wins per field
  evidence_refs:
  - EV-C-038
  - EV-C-059
- id: WS-C-004
  operation: updateFirst $set by the _id of the newest document for a UPC (adds the path when absent)
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - PATCH /api/v1/golden-records/upc/{upc}/attribute
  - POST /item-view/update (FreeMarker UI, admin or maintainer)
  id_strategy: _id resolved by findByUpc (sort metaData.goldenRecordUpdatedOn DESC, limit 1)
  idempotency_facts: $set repeat-safe; audit insert follows
  conflict_handling: none beyond the prior read; target _id chosen from a read that can change if another writer inserts a newer document for the UPC
  transaction: none
  audit: WS-C-007
  cache_interaction: grByUpc and combinedByUpc cache entries are not evicted after the update
  evidence_refs:
  - EV-C-034
  - EV-C-039
  - EV-C-049
  - EV-C-060
  - EV-C-064
- id: WS-C-005
  operation: updateFirst $set by the _id of the newest document for an itemId
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - PATCH /api/v1/golden-records/item/{itemId}/attribute
  id_strategy: _id resolved by findByItemId
  idempotency_facts: $set repeat-safe; audit insert follows
  conflict_handling: path-exists check on prior read
  transaction: none
  audit: WS-C-007
  evidence_refs:
  - EV-C-035
  - EV-C-041
  - EV-C-061
- id: WS-C-006
  operation: repository.existsById then deleteById
  database: golden_record
  collection: gr_goldenitemrecord
  entry_points:
  - DELETE /api/v1/golden-records/{id}
  id_strategy: existing _id
  idempotency_facts: a repeated delete returns 404 (existsById false)
  conflict_handling: none
  transaction: none
  audit: none
  evidence_refs:
  - EV-C-042
  - EV-C-062
- id: WS-C-007
  operation: getCollection('gr_stats_audit').insertOne(raw Document)
  database: golden_record
  collection: gr_stats_audit
  entry_points:
  - after WS-C-002, WS-C-003, WS-C-004, WS-C-005
  id_strategy: driver-generated ObjectId per insert
  idempotency_facts: no business operation identity; a client retry of the HTTP request after a lost response writes another audit row
  conflict_handling: not applicable (append only)
  transaction: none; separate from the attribute update
  error_handling: exception logged at WARN and swallowed; the HTTP response still reports success
  fields: upc, itemId, attributePath, previousValue, updatedValue, updatedBy, updatedRole, updatedAt, source
  evidence_refs:
  - EV-C-040
  - EV-C-058
  - EV-C-059
  - EV-C-064
- id: WS-C-008
  operation: mongoTemplate.save(user, 'userprofiles') full replace after a legacy plain-text password match
  database: golden_record
  collection: userprofiles
  entry_points:
  - POST /auth/login
  id_strategy: existing _id
  idempotency_facts: repeat-safe after the first upgrade (hash no longer equals the raw password)
  conflict_handling: none (full replace of the document read in the same call)
  transaction: none
  error_handling: errors logged; login returns failure
  evidence_refs:
  - EV-C-066
  - EV-C-068
- id: WS-C-009
  operation: exists(username), exists(email), then save(new UserProfile)
  database: golden_record
  collection: userprofiles
  entry_points:
  - POST /auth/signup (maintainer session)
  id_strategy: generated ObjectId
  idempotency_facts: a repeated signup is rejected by the exists checks when the first insert is visible
  conflict_handling: uniqueness of username and email relies on two reads before the insert; no unique index is declared in code (index token scan 0)
  transaction: none
  concurrent_writer_facts: two concurrent signups for the same username can both pass the exists reads
  evidence_refs:
  - EV-C-067
  - EV-C-069
- id: WS-C-010
  operation: findOne then updateFirst $set on a caller-supplied collection
  database: meitem_source
  collection: caller-supplied MEITEM source collection
  entry_points:
  - POST /api/v1/ods-attributes/update and /api/v1/msp-ods/update (admin or maintainer session)
  id_strategy: first document matching an $or of exact and case-insensitive regex criteria on upc, itemId, itemID, _id, id
  idempotency_facts: a repeat with the same values matches but modifies nothing and returns HTTP 500 (getModifiedCount check)
  conflict_handling: none; _id, itemLifecycleStatus, updateInfo, auditInfo keys are stripped from the update map
  transaction: none; the audit (WS-C-011) is written to another database with another client
  ownership_fact: the MEITEM source database is read by this application for ODS data and is populated by other systems
  evidence_refs:
  - EV-C-075
  - EV-C-078
  - EV-C-079
  - EV-C-080
- id: WS-C-011
  operation: getCollection('ods_stats_audit').insertOne(raw Document) per updated field
  database: golden_record
  collection: ods_stats_audit
  entry_points:
  - after a modifying WS-C-010
  id_strategy: driver-generated ObjectId
  idempotency_facts: no operation identity
  transaction: none (cross-database relative to WS-C-010)
  error_handling: exception logged at ERROR and swallowed
  evidence_refs:
  - EV-C-081
- id: WS-C-012
  operation: collectionExists then createCollection('gr_stats_audit')
  database: golden_record
  collection: gr_stats_audit
  entry_points:
  - ApplicationRunner at startup on every instance
  idempotency_facts: check-then-create; a concurrent create by another instance raises an error that is logged at WARN and swallowed
  evidence_refs:
  - EV-C-009
- id: WS-C-013
  operation: collectionExists then createCollection('ods_stats_audit')
  database: golden_record
  collection: ods_stats_audit
  entry_points:
  - ApplicationRunner at startup on every instance
  idempotency_facts: same check-then-create pattern as WS-C-012
  evidence_refs:
  - EV-C-010
- id: WS-C-014
  operation: Spring Session MongoIndexedSessionRepository saves, updates and deletes session documents
  database: golden_record (expected, UNC-C-002)
  collection: user_sessions
  entry_points:
  - POST /auth/login (setAttribute user, username, fullName, role)
  - POST /auth/signup and UI flows (message attribute)
  - GET /auth/logout (invalidate)
  - session last-access updates on requests with a session
  id_strategy: session id generated by Spring Session
  conflict_handling: framework default (no application-level control)
  transaction: none
  evidence_refs:
  - EV-C-068
  - EV-C-069
  - EV-C-070
  - EV-C-071
  - EV-C-072
```

## Transactions, Identity and Concurrency

```yaml
transactions_and_concurrency:
  transactions:
    mongo_transaction_manager: none
    transactional_annotations: 0
    client_sessions: 0
    db2_transaction_manager: none (DataSourceTransactionManagerAutoConfiguration excluded, EV-C-001)
    multi_write_sequences_without_transaction:
    - WS-C-002..WS-C-005 followed by WS-C-007
    - WS-C-010 (MEITEM source) followed by WS-C-011 (golden record database)
  optimistic_concurrency:
    version_fields: 0
    conditional_updates_on_prior_value: 0
    pattern: read, check, then updateFirst or save in separate operations
  uniqueness:
    index_declarations_in_code: 0
    unique_rules_enforced_in_code: userprofiles username and email by exists() reads (WS-C-009)
    duplicates_expected_by_code: gr_goldenitemrecord per UPC and itemId (finders sort and take the newest)
  identity:
    golden_record_id: ObjectId _id generated on insert or supplied by caller
    audit_ids: driver-generated ObjectId
    operation_or_event_id_fields: 0
    duplicate_key_handling: 0
  retry:
    application_retry: 0
    driver_retry_writes_default: true
    driver_retry_reads_default: true
  read_after_write:
  - PATCH flows re-read the record by _id, UPC or itemId right after updateFirst (EV-C-037, EV-C-039, EV-C-041); read preference is the driver default primary
  - GET /upc/{upc}, /combined/upc/{upc} and /ods/upc/{upc} responses are cached per instance without eviction, so a later GET on any instance can return the pre-update value (EV-C-049, EV-C-050, EV-C-051)
  parallel_data_access: ODSRecordService creates a ForkJoinPool (up to 8 threads) per request for parallel ODS reads (EV-C-093); HealthClaimsComparisonService uses a fixed 8-thread pool (EV-C-100)
```

## Spring Session Store

Spring Session for MongoDB is on the classpath (EV-C-017). In Boot 3.4 the servlet session auto-configuration imports `MongoSessionConfiguration`, which is conditional on the class `MongoIndexedSessionRepository` and on a `MongoOperations` bean; both conditions hold because the two template beans are user-defined even though `MongoDataAutoConfiguration` is excluded (class constants read from spring-boot-autoconfigure 3.4.12). The key `spring.session.store-type` is not bound in Boot 3.4 metadata; `spring.session.timeout` and `spring.session.mongodb.collection-name` are bound (EV-C-071).

```yaml
spring_session_store:
  dependency: org.springframework.session:spring-session-data-mongodb (BOM spring-session 3.4.6)
  activation: Boot SessionAutoConfiguration -> MongoSessionConfiguration (@ConditionalOnClass MongoIndexedSessionRepository, @ConditionalOnBean MongoOperations); no @EnableMongoHttpSession in code (scan 0)
  store_type_key: spring.session.store-type mongodb is present but unbound in Boot 3.4 (no effect)
  collection: user_sessions
  timeout: 30m (spring.session.timeout)
  mongo_operations_bean: expected meitemGoldenrecordMongoTemplate (@Primary among two MongoOperations beans); not verified from spring-session bytecode (UNC-C-002)
  serializer: no AbstractMongoSessionConverter bean in code, so the framework default converter applies (JDK serialization in Spring Session MongoDB; jar not cached, EG-C-007)
  session_attributes:
  - name: user
    type: UserProfile (Serializable; includes the password hash, role and active flag)
    set_by: AuthenticationController.handleLogin
  - name: username
    type: String
    set_by: handleLogin
  - name: fullName
    type: String
    set_by: handleLogin
  - name: role
    type: String
    set_by: handleLogin
  - name: message
    type: String
    set_by: handleSignup and UI flows
  readers:
  - SessionAuthenticationFilter on every request with an existing session
  - role checks in AuthenticationController, GoldenItemRecordViewController, MspOdsAttributesController
  - audit user resolution in GoldenItemRecordController
  multi_instance_fact: sessions are stored in the shared golden record database, so any instance can read a session created by another; session documents carry no region field
  evidence_refs:
  - EV-C-017
  - EV-C-027
  - EV-C-063
  - EV-C-068
  - EV-C-069
  - EV-C-070
  - EV-C-071
  - EV-C-072
  - EV-C-073
  - EV-C-074
  - EV-C-082
```

## Atlas Global Cluster Contract Fields

The approved Atlas design (ADR-ATLAS-001 v2.1.0) requires `owningRegion` on record-scoped collections, shard keys prefixed by it, majority write and read concern, causal sessions for read-your-writes, and bounded server selection. The facts below are repository-only; they make no claim about deployed zones or shards.

```yaml
atlas_global_cluster_relevant_fields:
  owning_region_or_region_or_zone_tokens_in_main_code: 0
  shard_key_fields_in_documents: none declared (no owningRegion field in GoldenItemRecord, UserProfile or audit documents)
  record_identifier_fields:
    gr_goldenitemrecord: _id, upc, itemId
    gr_stats_audit: upc, itemId
    ods_stats_audit: upc, itemId, collection
    userprofiles: _id, username, email
    user_sessions: session id
  global_uniqueness_mechanisms: none in code (no unique index declarations; userprofiles uses exists() reads)
  write_concern: not set; driver 5.2.1 default (server default write concern)
  read_preference: not set; driver default primary
  read_concern: not set; server default
  causal_consistency_sessions: 0
  read_your_writes_patterns: write then immediate re-read by _id/UPC/itemId on the same client (WS-C-002..WS-C-005)
  server_selection_timeout: driver default 30000 ms (not set)
  operation_identity_or_dedup_fields: 0
  processing_receipt_collection: absent
  cross_zone_lookups_by_secondary_identifier: 'yes: findByUpc and findByItemId read without a region filter (EV-C-034, EV-C-035)'
  multi_database_note: the example profile places the two databases on two different cluster hosts (EV-C-111); whether both belong to the approved Global Cluster target is unresolved (EG-C-009)
  evidence_refs:
  - EV-C-002
  - EV-C-006
  - EV-C-025
  - EV-C-027
  - EV-C-034
  - EV-C-035
  - EV-C-111
```

## IBM DB2 (SIMS) Datasource and Usage

DB2 is wired by `SimsDb2DataSourceConfig` only when `simsdb2.enabled=true`; the default from `${SIMS_DB2_ENABLED:false}` is disabled (EV-C-101 to EV-C-104). Production code holds exactly one DB2 statement, a read-only `WITH ... SELECT` (EV-C-105), executed by one `queryForList` call site (JDBC call scan: 1; SQL write statements in main code: 0).

```yaml
ibm_db2_sims:
  driver_dependency: com.ibm.db2:jcc:11.5.9.0 (build.gradle; equal to the Boot BOM db2-jdbc.version); source/libs/db2jcc_license_cisuz.jar is present but not referenced by build.gradle (libs reference scan 0)
  enablement:
    property: simsdb2.enabled
    default: false
    mechanism: '@ConditionalOnProperty(name simsdb2.enabled, havingValue true) on both beans'
    per_environment_value: unresolved (SIMS_DB2_ENABLED)
  datasource:
    bean: simsDb2DataSource
    type: org.springframework.jdbc.datasource.DriverManagerDataSource
    pooling: none (new physical connection per getConnection)
    driver_class: com.ibm.db2.jcc.DB2Driver
    url_key: simsdb2.url (${SIMS_DB2_URL:})
    credentials: simsdb2.username/password as connection properties (values not reproduced)
    login_timeout: not set
    socket_or_query_timeout: not set
    boot_datasource_autoconfiguration: excluded
  jdbc_template:
    bean: simsDb2JdbcTemplate
    query_timeout: not set (JdbcTemplate default -1, driver default applies)
    max_rows: not set
    fetch_size: not set
  transaction_manager: none
  statements:
  - location: DivisionExpansionService.SQL
    type: read (WITH ... SELECT)
    tables:
    - SQLDAT3.SSITMWDS
    - SQLDAT3.SSITMCDS
    - SQLDAT3.SSITMXRF
    - SQLDAT3.ARPMAS
    - SQLDAT3.MEPRDCLF
    parameters: 2
    row_limit: none
  reads: 1
  writes: 0
  insert_update_delete_merge_statements: 0
  usage_sites:
  - entry_point: GET /msp-golden-record/api/v1/division-expansion
    path: DivisionExpansionController -> DivisionExpansionService.findDivisionExpansions
    disabled_behavior: HTTP 503
    error_behavior: HTTP 500
  - entry_point: GET /msp-golden-record/api/v1/division-expansion/status
    path: DivisionExpansionService.isAvailable (bean presence only, no DB2 call)
  - entry_point: POST /new-item-summary/send (EmailReportController)
    path: EmailReportService.sendNewItemSummaryReport -> findDivisionExpansions when available
    error_behavior: WARN log, report sent without the DB2 section
  not_db2: SIMS new-item statistics endpoints (/sims-new-item-stats*) read the MEITEM source Mongo itemoverview collection, not DB2 (EV-C-089, EV-C-110)
  registry_entry: none (no db2 key under standards or assessment_domain_standards)
  evidence_refs:
  - EV-C-001
  - EV-C-020
  - EV-C-101
  - EV-C-102
  - EV-C-103
  - EV-C-104
  - EV-C-105
  - EV-C-106
  - EV-C-107
  - EV-C-108
  - EV-C-109
  - EV-C-110
  - EV-C-116
  - EV-C-118
```

## Authoritative State and Collection Ownership

```yaml
authoritative_state_facts:
  approved_context_declaration: authoritative_state.dependency mongodb, role authoritative_business_state (source active_standby, target active_active)
  state_written_by_this_application:
  - collection: gr_goldenitemrecord
    nature: shared golden record documents; this app creates, replaces, edits attributes and deletes through REST and UI
    write_sites:
    - WS-C-001
    - WS-C-002
    - WS-C-003
    - WS-C-004
    - WS-C-005
    - WS-C-006
  - collection: userprofiles
    nature: application user accounts and roles
    write_sites:
    - WS-C-008
    - WS-C-009
  - collection: gr_stats_audit and ods_stats_audit
    nature: edit audit trails
    write_sites:
    - WS-C-007
    - WS-C-011
    - WS-C-012
    - WS-C-013
  - collection: user_sessions
    nature: HTTP session state
    write_sites:
    - WS-C-014
  - collection: caller-supplied MEITEM source collections
    nature: ODS documents of the MEITEM source database
    write_sites:
    - WS-C-010
  state_read_from_other_writers:
  - 'gr_goldenitemrecord metaData.goldenRecordUpdatedOn and metaData.lastUpdatedCategory (set-scan in main code: 0)'
  - gr_goldenrecordStatistics, gr_attributeMapping, gr_legacyEG_comparison (read only)
  - MEITEM source itemOverview/itemoverview, maintain_audit, itemoverview_extended and mapped ODS collections
  - SIMS DB2 SQLDAT3 tables (optional, read only)
  kafka_path_data_writes: none (the Kafka consumer path only reads gr_goldenitemrecord for enrichment, EV-C-099)
  evidence_refs:
  - EV-C-036
  - EV-C-047
  - EV-C-067
  - EV-C-079
  - EV-C-083
  - EV-C-086
  - EV-C-099
```

```yaml
direct_state_stores:
- store: mongodb
  integration: MDB-INT-001
  database: golden record (${MEITEM_GOLDENRECORD_MONGODB_DBNAME})
  access: read_write
  evidence_refs:
  - EV-C-002
  - EV-C-003
- store: mongodb
  integration: MDB-INT-002
  database: MEITEM source (${MEITEM_SOURCE_MONGODB_DBNAME})
  access: read_write (one write path)
  evidence_refs:
  - EV-C-004
  - EV-C-005
  - EV-C-079
- store: ibm-db2
  integration: simsDb2DataSource
  database: SIMS (SQLDAT3 schema)
  access: read_only_conditional
  evidence_refs:
  - EV-C-101
  - EV-C-105
```

## Kafka Scenario Data Inputs

```yaml
kafka_scenario_inputs_topic_c:
  application_database:
    used_by_production_code: true
    evidence_basis:
    - EV-C-002
    - EV-C-003
    - EV-C-023
    - EV-C-036
    - EV-C-040
    - EV-C-067
  azure_sql:
    used_by_production_code: false
    role: not_applicable
    evidence: []
    scan_basis: 'jdbc:sqlserver, mssql-jdbc, database.windows.net, SQLServerDataSource: 0 hits; spring.datasource.url key: 0 hits'
  cosmos_db:
    used_by_production_code: false
    api: unknown
    throughput_model: unknown
    throughput_model_resolution_ref: cosmos_mongodb_variant_resolution
    role: not_applicable
    multi_region_write_evidence:
      status: not_applicable
      indicators: []
    evidence: []
    scan_basis: 'cosmos.azure.com, documents.azure.com, mongocluster.cosmos, 10255, azure-cosmos, CosmosClient, retrywrites=false, cosmos: 0 hits'
  other_databases:
  - dependency: ibm-db2
    used_by_production_code: true
    enablement: conditional on simsdb2.enabled (default false)
    observed_role: read-only reporting source (division expansion query)
    role_classification: optional
    evidence:
    - EV-C-101
    - EV-C-104
    - EV-C-105
    - EV-C-106
  mongodb_atlas:
    used_by_production_code: true
    provider_evidence:
    - approved context dependency_variants.mongodb source and target provider atlas (context, not repository)
    - non-production *.mongodb.net hosts and Atlas replica-set naming (EV-C-111, EV-C-114, EV-C-115)
    - production URI builder with native detect patterns (EV-C-006, EV-C-008)
    source_deployment_model: replica_set
    target_deployment_model: global_cluster
    deployment_model_source: approved application context
    contract_policy: grounding/governance/mongodb-atlas-kafka-operating-scenario-policy.yml
    contract_validation_owner: topic A (tools/validate_atlas_kafka_scenario.py)
    scope_binding_refs:
    - MDB-INT-001
    - MDB-INT-002
  kafka_path_database_writes: none (EV-C-099)
```

## Data-Side External Side Effects

```yaml
data_side_effects:
- id: SE-C-001
  type: cross_system_data_mutation
  description: Admin or maintainer users update fields of caller-selected collections in the MEITEM source database (populated by other systems) through /api/v1/ods-attributes/update; the audit goes to another database.
  write_sites:
  - WS-C-010
  - WS-C-011
  evidence_refs:
  - EV-C-078
  - EV-C-079
  - EV-C-081
- id: SE-C-002
  type: shared_state_mutation
  description: REST and UI writes create, replace, edit and delete gr_goldenitemrecord documents that other writers also maintain.
  write_sites:
  - WS-C-001
  - WS-C-002
  - WS-C-003
  - WS-C-004
  - WS-C-005
  - WS-C-006
  evidence_refs:
  - EV-C-047
  - EV-C-056
  - EV-C-057
  - EV-C-062
- id: SE-C-003
  type: report_with_optional_db2_read
  description: The new-item summary report combines MEITEM source Mongo reads and the optional DB2 query, then sends email (SMTP send is inventoried by topic E).
  evidence_refs:
  - EV-C-108
  - EV-C-109
```

## Instance-Local Data State

```yaml
data_loaded_local_state:
- state: '@Cacheable grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths'
  scope: per instance
  expiry: none configured (no spring.cache keys, no cache provider dependency; Boot falls back to the simple in-memory cache manager)
  eviction: none (@CacheEvict/@CachePut scan 0)
  evidence_refs:
  - EV-C-001
  - EV-C-049
  - EV-C-050
  - EV-C-051
  - EV-C-052
- state: health-claims count, estimate, group-code and source caches
  scope: per instance
  expiry: 5 minutes
  evidence_refs:
  - EV-C-044
  - EV-C-045
  - EV-C-046
- state: health-claims comparison results
  scope: per instance
  expiry: 10 minutes
  evidence_refs:
  - EV-C-100
- state: ODS collection-name variant cache
  scope: per instance
  expiry: none (unbounded)
  evidence_refs:
  - EV-C-092
- state: GR-to-ODS attribute mappings from gr_attributeMapping
  scope: per instance
  expiry: loaded once at bean construction; not reloaded
  evidence_refs:
  - EV-C-085
  - EV-C-086
```

## Context Match Observations

Observations for the composer. Topic C makes no conflict decision.

```yaml
context_match_observations:
- id: CMO-C-001
  context_statement: uses two MongoDB Atlas databases (golden record and MEITEM source)
  repository_fact: two clients with separate environment variable sets (MDB-INT-001, MDB-INT-002); Atlas identity is not visible in production configuration
  observation: consistent for two databases; provider identity relies on approved context
  evidence_refs:
  - EV-C-003
  - EV-C-005
  - EV-C-012
  - EV-C-013
- id: CMO-C-002
  context_statement: saves golden item records and user profiles
  repository_fact: WS-C-001..WS-C-009
  observation: consistent
  evidence_refs:
  - EV-C-036
  - EV-C-067
- id: CMO-C-003
  context_statement: stores HTTP sessions in MongoDB
  repository_fact: spring-session-data-mongodb with collection user_sessions and timeout 30m; auto-configuration conditions hold
  observation: consistent
  evidence_refs:
  - EV-C-017
  - EV-C-071
- id: CMO-C-004
  context_statement: optionally queries IBM DB2 (SIMS)
  repository_fact: conditional datasource (default disabled) and one read-only SELECT; zero DB2 writes
  observation: consistent with the description
  evidence_refs:
  - EV-C-101
  - EV-C-104
  - EV-C-105
- id: CMO-C-005
  context_statement: description lists golden item records and user profiles as saved data
  repository_fact: the application also updates caller-selected MEITEM source collections (WS-C-010), deletes and replaces golden records, and inserts audit rows
  observation: repository writes not named in the context description; composer decides whether this is a dependency_relationship observation or an architecture conflict
  evidence_refs:
  - EV-C-079
  - EV-C-062
  - EV-C-040
- id: CMO-C-006
  context_statement: authoritative_state mongodb (authoritative_business_state)
  repository_fact: golden record metadata is written by other systems; app-owned state is user accounts, audits, sessions and manual attribute edits
  observation: consistent with MongoDB as the state store; ownership of gr_goldenitemrecord is shared
  evidence_refs:
  - EV-C-047
  - EV-C-099
- id: CMO-C-007
  context_statement: dependency_expectations list no DB2 key
  repository_fact: IBM DB2 JCC driver and a conditional production client exist; the registry has no DB2 entry
  observation: dependency_standard_gaps candidate ibm-db2 with gap_reason entry_missing
  evidence_refs:
  - EV-C-020
  - EV-C-101
```

## Registry and Standard Candidates

```yaml
registry_candidates_topic_c:
- id: mongodb
  candidate_status: activated
  activation_route: production_dependency
  activation_signal: production_code_evidence
  matched: MongoTemplate beans, MongoRepository, org.springframework.data.mongodb, spring-boot-starter-data-mongodb
  shared_service_effective_scope: in_scope
  evaluation_mode: full
  evidence_refs:
  - EV-C-002
  - EV-C-003
  - EV-C-017
  - EV-C-023
- id: cosmosdb
  candidate_status: not_activated
  activation_route: none
  exclusion_reason: no_signal_matched
  rationale: no azure-cosmos dependency and no CosmosClientBuilder/CosmosAsyncClient/ChangeFeedProcessor/spring.cloud.azure.cosmos pattern (whole-tree Cosmos scan 0); Mongo driver use resolves to native_mongodb
- id: azure-sql
  candidate_status: not_activated
  activation_route: none
  exclusion_reason: no_signal_matched
  rationale: no mssql-jdbc, jdbc:sqlserver, SQLServerDataSource or spring.datasource.url (scans 0); DB2 uses simsdb2.url
- id: postgresql
  candidate_status: not_activated
  activation_route: none
  exclusion_reason: no_signal_matched
  rationale: no PostgreSQL driver, URL or PGHOST (scan 0)
- id: ibm-db2
  registry_entry: absent
  dependency_standard_gap_candidate:
    id: ibm-db2
    gap_reason: entry_missing
    registry_path: grounding/registry/dependency-standard-registry.yml
    downstream_action: not_assessed_until_governance_resolved
  evidence_refs:
  - EV-C-020
  - EV-C-101
  - EV-C-105
- id: spring-session-mongodb
  registry_entry: none of its own; covered as a use of the mongodb integration MDB-INT-001
  evidence_refs:
  - EV-C-017
  - EV-C-071
- id: shedlock-provider-mongo
  classification: declared_only (no lock usage)
  evidence_refs:
  - EV-C-019
- id: mongodb-driver-reactivestreams
  classification: declared_only (reactive auto-configuration excluded, no reactive usage)
  evidence_refs:
  - EV-C-018
```

## Evidence

```yaml
evidence_C:
  - {id: EV-C-001, file: "source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java", symbol: "MongoAutoConfiguration", start_line: 22, end_line: 34, observation: "@SpringBootApplication excludes MongoAutoConfiguration, MongoDataAutoConfiguration, MongoReactiveAutoConfiguration, MongoReactiveDataAutoConfiguration, DataSourceAutoConfiguration and DataSourceTransactionManagerAutoConfiguration; @EnableCaching is on; @EnableMongoRepositories scans com.albertsons.meitem.goldenrecord.repository with mongoTemplateRef meitemGoldenrecordMongoTemplate; @EnableConfigurationProperties registers MeitemGoldenRecordPropertiesConfig, MeitemDevPropertiesConfig and SimsDb2PropertiesConfig.", confidence: high, original_line_range: {start_line: 22, end_line: 34, status: exact}}
  - {id: EV-C-002, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "meitemGoldenrecordMongoTemplate", start_line: 40, end_line: 70, observation: "@Primary bean meitemGoldenrecordMongoTemplate: new MongoTemplate(factory, converter) over meitemGoldenrecordFactory with a MappingMongoConverter (new MongoMappingContext, DefaultDbRefResolver, custom conversion GoldenItemRecordReadConverter, DefaultMongoTypeMapper(null) so no _class field is written). No WriteConcern, WriteConcernResolver, ReadPreference or WriteResultChecking is set on the template; auto-index creation is not enabled on the mapping context.", confidence: high, original_line_range: {start_line: 40, end_line: 70, status: exact}}
  - {id: EV-C-003, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "meitemGoldenrecordFactory", start_line: 72, end_line: 91, observation: "@Primary MongoDatabaseFactory bean: SimpleMongoClientDatabaseFactory(MongoClients.create(new ConnectionString(connectionString)), database). The MongoClient is created inline (not a Spring bean) with no MongoClientSettings builder; it throws IllegalArgumentException at bean creation when the host property is null or empty.", confidence: high, original_line_range: {start_line: 72, end_line: 91, status: exact}}
  - {id: EV-C-004, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "meitemDevMongoTemplate", start_line: 93, end_line: 117, observation: "Bean meitemDevMongoTemplate (not @Primary) over meitemDevFactory with its own MappingMongoConverter and DefaultMongoTypeMapper(null); no custom conversions, no WriteConcern or ReadPreference set.", confidence: high, original_line_range: {start_line: 93, end_line: 117, status: exact}}
  - {id: EV-C-005, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "meitemDevFactory", start_line: 119, end_line: 138, observation: "MongoDatabaseFactory bean meitemDevFactory: a second inline MongoClients.create(new ConnectionString(...)) client (separate connection pool and monitor threads) for the MEITEM source database; same validation and URI builder as the golden record client.", confidence: high, original_line_range: {start_line: 119, end_line: 138, status: exact}}
  - {id: EV-C-006, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "buildMongoConnectionString", start_line: 204, end_line: 225, observation: "Connection string = normalized scheme + '://' + URL-encoded username:password@ + normalized host + '/?authSource=admin&ssl=true'. These two options are the only URI options the application adds; no retryWrites, w, readPreference, appName, timeout or pool option is appended.", confidence: high, original_line_range: {start_line: 204, end_line: 225, status: exact}}
  - {id: EV-C-007, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "normalizeHost", start_line: 227, end_line: 253, observation: "normalizeHost strips any scheme prefix, any credentials before the last '@', and everything from the first '/' of the host property, so URI path or option text placed after a '/' in the host environment variable is discarded.", confidence: high, original_line_range: {start_line: 227, end_line: 253, status: exact}}
  - {id: EV-C-008, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "normalizeMongoScheme", start_line: 255, end_line: 276, observation: "normalizeMongoScheme reduces the urlPrefix property to the bare scheme 'mongodb+srv' or 'mongodb' and rejects other values, so any option text in the prefix environment variable is not carried into the connection string.", confidence: high, original_line_range: {start_line: 255, end_line: 276, status: exact}}
  - {id: EV-C-009, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "ensureGrStatsAuditCollection", start_line: 140, end_line: 154, observation: "ApplicationRunner on meitemGoldenrecordMongoTemplate: collectionExists('gr_stats_audit') then createCollection('gr_stats_audit') when absent; any exception is logged at WARN and swallowed. Runs on every instance at startup.", confidence: high, original_line_range: {start_line: 140, end_line: 154, status: exact}}
  - {id: EV-C-010, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "ensureOdsStatsAuditCollection", start_line: 156, end_line: 170, observation: "ApplicationRunner on meitemGoldenrecordMongoTemplate: collectionExists('ods_stats_audit') then createCollection('ods_stats_audit') when absent; exceptions logged at WARN and swallowed. Check-then-create runs on every instance at startup.", confidence: high, original_line_range: {start_line: 156, end_line: 170, status: exact}}
  - {id: EV-C-011, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MongoDbConfiguration.java", symbol: "warmHealthClaimsCaches", start_line: 172, end_line: 202, observation: "ApplicationRunner starts a daemon thread 'warm-health-claims' that runs three golden record aggregations (group codes, sources, estimated count) at startup to fill in-memory caches; failures are logged at WARN.", confidence: high, original_line_range: {start_line: 172, end_line: 202, status: exact}}
  - {id: EV-C-012, file: "source/src/main/resources/application.yml", symbol: "MEITEM_GOLDENRECORD_MONGODB_HOST", start_line: 30, end_line: 37, observation: "meitemgoldenrecord.mongodb.urlPrefix/database/host/username/password are environment placeholders without defaults (MEITEM_GOLDENRECORD_MONGODB_URL_PREFIX, _DBNAME, _HOST, _USER_NAME, _PWD); mongo-collection is set to gr_goldenitemrecord.", confidence: high, original_line_range: {start_line: 30, end_line: 37, status: exact}}
  - {id: EV-C-013, file: "source/src/main/resources/application.yml", symbol: "MEITEM_SOURCE_MONGODB_HOST", start_line: 50, end_line: 56, observation: "meitemdev.mongodb.* are environment placeholders without defaults (MEITEM_SOURCE_MONGODB_URL_PREFIX, _DBNAME, _HOST, _USER_NAME, _PWD); host and prefix variables are distinct from the golden record client.", confidence: high, original_line_range: {start_line: 50, end_line: 56, status: exact}}
  - {id: EV-C-014, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemGoldenRecordPropertiesConfig.java", symbol: "meitemgoldenrecord.mongodb", start_line: 9, end_line: 18, observation: "@ConfigurationProperties(prefix meitemgoldenrecord.mongodb) binds only urlPrefix, database, host, username, password.", confidence: high, original_line_range: {start_line: 9, end_line: 18, status: exact}}
  - {id: EV-C-015, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/MeitemDevPropertiesConfig.java", symbol: "meitemdev.mongodb", start_line: 9, end_line: 18, observation: "@ConfigurationProperties(prefix meitemdev.mongodb) binds only urlPrefix, database, host, username, password.", confidence: high, original_line_range: {start_line: 9, end_line: 18, status: exact}}
  - {id: EV-C-016, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/converter/GoldenItemRecordReadConverter.java", symbol: "ReadingConverter", start_line: 12, end_line: 38, observation: "@ReadingConverter Document -> GoldenItemRecord: copies _id (toString), upc, itemId and stores the whole source document as rawDocument; no matching writing converter exists.", confidence: high, original_line_range: {start_line: 12, end_line: 38, status: exact}}
  - {id: EV-C-017, file: "source/build.gradle", symbol: "spring-boot-starter-data-mongodb", start_line: 69, end_line: 71, observation: "build.gradle declares jakarta.persistence-api, spring-boot-starter-data-mongodb and spring-session-data-mongodb (versions from the Boot BOM).", confidence: high, original_line_range: {start_line: 69, end_line: 71, status: exact}}
  - {id: EV-C-018, file: "source/build.gradle", symbol: "mongodb-driver-reactivestreams", start_line: 61, end_line: 61, observation: "mongodb-driver-reactivestreams is declared; reactive Mongo auto-configuration is excluded and no ReactiveMongoTemplate or reactive client is used in main code (scan).", confidence: high, original_line_range: {start_line: 61, end_line: 61, status: exact}}
  - {id: EV-C-019, file: "source/build.gradle", symbol: "shedlock-provider-mongo", start_line: 50, end_line: 51, observation: "shedlock-spring and shedlock-provider-mongo 5.12.0 are declared; no SchedulerLock, LockProvider or MongoLockProvider usage exists in main code (scan).", confidence: high, original_line_range: {start_line: 50, end_line: 51, status: exact}}
  - {id: EV-C-020, file: "source/build.gradle", symbol: "com.ibm.db2:jcc", start_line: 46, end_line: 47, observation: "spring-boot-starter-jdbc and the IBM DB2 JCC driver com.ibm.db2:jcc:11.5.9.0 are declared as implementation dependencies.", confidence: high, original_line_range: {start_line: 46, end_line: 47, status: exact}}
  - {id: EV-C-021, file: "source/build.gradle", symbol: "org.springframework.boot", start_line: 3, end_line: 4, observation: "Spring Boot Gradle plugin 3.4.13 with io.spring.dependency-management 1.1.4; managed versions come from the Boot 3.4.13 BOM.", confidence: high, original_line_range: {start_line: 3, end_line: 4, status: exact}}
  - {id: EV-C-022, file: "source/build.gradle", symbol: "de.flapdoodle.embed.mongo", start_line: 76, end_line: 76, observation: "Embedded Mongo (flapdoodle 4.21.0) is a test-only dependency; the repository contains no Java test sources (filesystem walk).", confidence: high, original_line_range: {start_line: 76, end_line: 76, status: exact}}
  - {id: EV-C-023, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/repository/GoldenItemRecordRepository.java", symbol: "MongoRepository", start_line: 13, end_line: 34, observation: "GoldenItemRecordRepository extends MongoRepository<GoldenItemRecord, String> with derived finders findByUpc, findByItemId, findAllByUpc, findAllByItemId; comments state that duplicates per UPC or Item ID can exist.", confidence: high, original_line_range: {start_line: 13, end_line: 34, status: exact}}
  - {id: EV-C-024, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/repository/UserProfileRepository.java", symbol: "findByUsername", start_line: 9, end_line: 11, observation: "UserProfileRepository extends MongoRepository<UserProfile, String> with findByUsername; production code does not inject it (UserAuthenticationService uses MongoTemplate).", confidence: high, original_line_range: {start_line: 9, end_line: 11, status: exact}}
  - {id: EV-C-025, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenItemRecord.java", symbol: "gr_goldenitemrecord", start_line: 15, end_line: 29, observation: "GoldenItemRecord maps collection gr_goldenitemrecord with String @Id, upc and itemId fields and a raw org.bson.Document field rawDocument; no @Version, @Indexed, @CompoundIndex, shard-key or owningRegion field.", confidence: high, original_line_range: {start_line: 15, end_line: 29, status: exact}}
  - {id: EV-C-026, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenItemRecord.java", symbol: "setData", start_line: 88, end_line: 96, observation: "setData(Map) wraps the incoming map as rawDocument; the class has no @Transient on rawDocument, so a save() of this entity maps id, upc, itemId and rawDocument as stored fields.", confidence: medium, original_line_range: {start_line: 88, end_line: 96, status: exact}}
  - {id: EV-C-027, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java", symbol: "Serializable", start_line: 8, end_line: 20, observation: "UserProfile (collection userprofiles) implements Serializable (serialVersionUID 1L) with String @Id and username, password (hash), email, fullName, role, active; no @Indexed(unique) and no @Version.", confidence: high, original_line_range: {start_line: 8, end_line: 20, status: exact}}
  - {id: EV-C-028, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/GrStatsAudit.java", symbol: "gr_stats_audit", start_line: 8, end_line: 22, observation: "GrStatsAudit maps gr_stats_audit (upc, itemId, attributePath, previous/updated value, updatedBy, updatedRole, updatedAt, source); the class is not referenced by other main code (writes use raw Document inserts).", confidence: high, original_line_range: {start_line: 8, end_line: 22, status: exact}}
  - {id: EV-C-029, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/OdsStatsAudit.java", symbol: "ods_stats_audit", start_line: 8, end_line: 23, observation: "OdsStatsAudit maps ods_stats_audit (adds collection field); not referenced by other main code (writes use raw Document inserts).", confidence: high, original_line_range: {start_line: 8, end_line: 23, status: exact}}
  - {id: EV-C-030, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/document/GoldenRecordStatisticsDoc.java", symbol: "gr_goldenrecordStatistics", start_line: 6, end_line: 17, observation: "GoldenRecordStatisticsDoc maps gr_goldenrecordStatistics (coreItemCount, simsupccount, gritemCount, inActiveItemCount, coreandGrItemCountDifference, updatedAt); main code only reads it.", confidence: high, original_line_range: {start_line: 6, end_line: 17, status: exact}}
  - {id: EV-C-031, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/model/ItemOverview.java", symbol: "itemOverview", start_line: 10, end_line: 21, observation: "ItemOverview maps collection itemOverview (id, upc, itemId, data) and is read through meitemDevMongoTemplate.", confidence: high, original_line_range: {start_line: 10, end_line: 21, status: exact}}
  - {id: EV-C-032, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/model/ODSRecord.java", symbol: "itemOverview", start_line: 9, end_line: 19, observation: "ODSRecord also maps collection itemOverview; it is a read model for the MEITEM source database.", confidence: high, original_line_range: {start_line: 9, end_line: 19, status: exact}}
  - {id: EV-C-033, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "meitemGoldenrecordMongoTemplate", start_line: 46, end_line: 51, observation: "GoldenItemRecordService injects GoldenItemRecordRepository and the meitemGoldenrecordMongoTemplate.", confidence: high, original_line_range: {start_line: 46, end_line: 51, status: exact}}
  - {id: EV-C-034, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "findByUpc", start_line: 57, end_line: 64, observation: "findByUpc reads the newest gr_goldenitemrecord document for a UPC: filter upc, sort metaData.goldenRecordUpdatedOn DESC, limit 1 (more than one document per UPC is expected).", confidence: high, original_line_range: {start_line: 57, end_line: 64, status: exact}}
  - {id: EV-C-035, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "findByItemId", start_line: 70, end_line: 77, observation: "findByItemId reads the newest document for an itemId sorted by metaData.goldenRecordUpdatedOn DESC, limit 1.", confidence: high, original_line_range: {start_line: 70, end_line: 77, status: exact}}
  - {id: EV-C-036, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "saveRecord", start_line: 114, end_line: 117, observation: "saveRecord calls repository.save(record): insert when id is null (generated ObjectId), otherwise a full-document replace-by-_id with upsert semantics; no version check.", confidence: high, original_line_range: {start_line: 114, end_line: 117, status: exact}}
  - {id: EV-C-037, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "updateRecordAttribute", start_line: 122, end_line: 146, observation: "updateRecordAttribute: repository.findById, pathExists check on the read copy, then mongoTemplate.updateFirst(_id query, $set attribute) and a re-read by id; the check and the update are separate operations with no condition on the prior value.", confidence: high, original_line_range: {start_line: 122, end_line: 146, status: exact}}
  - {id: EV-C-038, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "updateRecordAttributes", start_line: 151, end_line: 184, observation: "updateRecordAttributes: findById, path checks for every key, then one updateFirst with several $set operations by _id and a re-read; no version or prior-value condition.", confidence: high, original_line_range: {start_line: 151, end_line: 184, status: exact}}
  - {id: EV-C-039, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "updateRecordAttributeByUpc", start_line: 190, end_line: 221, observation: "updateRecordAttributeByUpc: findByUpc (newest document), converts array notation to dot notation, updateFirst $set by that document's _id (adds the path when absent), then re-reads by UPC.", confidence: high, original_line_range: {start_line: 190, end_line: 221, status: exact}}
  - {id: EV-C-040, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "recordAuditEntry", start_line: 223, end_line: 251, observation: "recordAuditEntry inserts a raw Document into gr_stats_audit with getCollection(...).insertOne (driver-generated ObjectId _id; fields upc, itemId, attributePath, previousValue, updatedValue, updatedBy, updatedRole, updatedAt, source); exceptions are logged at WARN and swallowed. It runs after the attribute update, outside any transaction.", confidence: high, original_line_range: {start_line: 223, end_line: 251, status: exact}}
  - {id: EV-C-041, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "updateRecordAttributeByItemId", start_line: 260, end_line: 289, observation: "updateRecordAttributeByItemId: findByItemId, pathExists check, updateFirst $set by _id, re-read by itemId.", confidence: high, original_line_range: {start_line: 260, end_line: 289, status: exact}}
  - {id: EV-C-042, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "deleteRecord", start_line: 1179, end_line: 1187, observation: "deleteRecord: repository.existsById then repository.deleteById (two operations); returns false when the first read finds nothing.", confidence: high, original_line_range: {start_line: 1179, end_line: 1187, status: exact}}
  - {id: EV-C-043, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "buildIdQuery", start_line: 1189, end_line: 1194, observation: "buildIdQuery matches _id as ObjectId when the string is a valid hex ObjectId, otherwise as a string.", confidence: high, original_line_range: {start_line: 1189, end_line: 1194, status: exact}}
  - {id: EV-C-044, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "getHealthClaimsEstimatedCount", start_line: 1073, end_line: 1116, observation: "getHealthClaimsEstimatedCount: estimatedDocumentCount on gr_goldenitemrecord plus a $sample/$match/$count aggregation; result cached per filter key in an instance-local ConcurrentHashMap for HEALTH_CLAIMS_COUNT_TTL_MS (5 minutes).", confidence: high, original_line_range: {start_line: 1073, end_line: 1116, status: exact}}
  - {id: EV-C-045, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "healthClaimsCountCache", start_line: 581, end_line: 586, observation: "Instance-local caches for health-claims counts and in-flight count futures (ConcurrentHashMap) with a 5-minute TTL constant.", confidence: high, original_line_range: {start_line: 581, end_line: 586, status: exact}}
  - {id: EV-C-046, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "getHealthClaimsGroupCodes", start_line: 782, end_line: 819, observation: "getHealthClaimsGroupCodes: aggregation on gr_goldenitemrecord ($match healthClaims.claims, $group by tradeItemClassification.smicGroupCode) cached in volatile instance fields for the same TTL.", confidence: high, original_line_range: {start_line: 782, end_line: 819, status: exact}}
  - {id: EV-C-047, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java", symbol: "goldenRecordUpdatedOn", start_line: 297, end_line: 321, observation: "Dashboard reads filter gr_goldenitemrecord on metaData.lastUpdatedCategory and metaData.goldenRecordUpdatedOn; main code reads these metaData fields but never sets them (scan), so they are populated by another writer.", confidence: high, original_line_range: {start_line: 297, end_line: 321, status: exact}}
  - {id: EV-C-048, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "meitemDevMongoTemplate", start_line: 66, end_line: 72, observation: "GoldenItemRecordController injects both templates directly (goldenRecordMongoTemplate and meitemDevMongoTemplate) in addition to services.", confidence: high, original_line_range: {start_line: 66, end_line: 72, status: exact}}
  - {id: EV-C-049, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "getRecordByUpc", start_line: 112, end_line: 127, observation: "GET /api/v1/golden-records/upc/{upc} is @Cacheable(grByUpc, key #upc); main code has no @CacheEvict or @CachePut (scan) and application.yml configures no cache provider or TTL.", confidence: high, original_line_range: {start_line: 112, end_line: 127, status: exact}}
  - {id: EV-C-050, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "combinedByUpc", start_line: 192, end_line: 193, observation: "GET /combined/upc/{upc} is @Cacheable(combinedByUpc, key #upc).", confidence: high, original_line_range: {start_line: 192, end_line: 193, status: exact}}
  - {id: EV-C-051, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "odsDataByUpc", start_line: 273, end_line: 281, observation: "GET /ods/upc/{upc} is @Cacheable(odsDataByUpc, key #upc): reads the golden record by UPC, then parallel ODS reads in the MEITEM source database.", confidence: high, original_line_range: {start_line: 273, end_line: 281, status: exact}}
  - {id: EV-C-052, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "grOdsMappingPaths", start_line: 298, end_line: 299, observation: "GET /mapping/gr-ods-paths is @Cacheable(grOdsMappingPaths) with no key (one cached entry per instance).", confidence: high, original_line_range: {start_line: 298, end_line: 299, status: exact}}
  - {id: EV-C-053, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "getSmicGroups", start_line: 132, end_line: 187, observation: "GET /smic-groups runs an aggregation on goldenRecordMongoTemplate against a caller-supplied collection name (request parameter).", confidence: high, original_line_range: {start_line: 132, end_line: 187, status: exact}}
  - {id: EV-C-054, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "goldenRecordMongoTemplate.find", start_line: 314, end_line: 369, observation: "GET /mapping/unique-msp-goldenrecord-attributes runs an unbounded find (no limit) on a caller-supplied golden record collection (default gr_goldenitemrecord); the criteria also match rawDocument.tradeItemClassification, which indicates documents stored with a nested rawDocument field.", confidence: high, original_line_range: {start_line: 314, end_line: 369, status: exact}}
  - {id: EV-C-055, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "findOneInOdsCollection", start_line: 519, end_line: 538, observation: "findOneInOdsCollection tries up to three collection-name variants (as given, camelCase, lowercase) with meitemDevMongoTemplate.findOne.", confidence: high, original_line_range: {start_line: 519, end_line: 538, status: exact}}
  - {id: EV-C-056, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "createRecord", start_line: 763, end_line: 773, observation: "POST /api/v1/golden-records saves the request body through service.saveRecord; the request body can carry an id (GoldenItemRecord has a public id setter).", confidence: high, original_line_range: {start_line: 763, end_line: 773, status: exact}}
  - {id: EV-C-057, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecord", start_line: 778, end_line: 795, observation: "PUT /api/v1/golden-records/{id}: findById then saveRecord(record with id set) as a full replace; no audit entry and no version check.", confidence: high, original_line_range: {start_line: 778, end_line: 795, status: exact}}
  - {id: EV-C-058, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecordAttribute", start_line: 800, end_line: 829, observation: "PATCH /{id}/attribute: reads the previous value, calls service.updateRecordAttribute, then service.recordAuditEntry with session-derived user and role.", confidence: high, original_line_range: {start_line: 800, end_line: 829, status: exact}}
  - {id: EV-C-059, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecordAttributes", start_line: 834, end_line: 860, observation: "PATCH /{id}/attributes: one updateFirst for all attributes, then one gr_stats_audit insert per attribute in a loop.", confidence: high, original_line_range: {start_line: 834, end_line: 860, status: exact}}
  - {id: EV-C-060, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecordAttributeByUpc", start_line: 865, end_line: 894, observation: "PATCH /upc/{upc}/attribute: updateRecordAttributeByUpc then recordAuditEntry; the grByUpc cache entry is not evicted.", confidence: high, original_line_range: {start_line: 865, end_line: 894, status: exact}}
  - {id: EV-C-061, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "updateRecordAttributeByItemId", start_line: 899, end_line: 928, observation: "PATCH /item/{itemId}/attribute: updateRecordAttributeByItemId then recordAuditEntry.", confidence: high, original_line_range: {start_line: 899, end_line: 928, status: exact}}
  - {id: EV-C-062, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "deleteRecord", start_line: 933, end_line: 947, observation: "DELETE /api/v1/golden-records/{id}: service.deleteRecord; no audit entry is written for deletes.", confidence: high, original_line_range: {start_line: 933, end_line: 947, status: exact}}
  - {id: EV-C-063, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java", symbol: "resolveUsername", start_line: 949, end_line: 965, observation: "resolveUsername reads username or user (UserProfile) from the HTTP session (stored in the Spring Session Mongo collection) for audit fields.", confidence: high, original_line_range: {start_line: 949, end_line: 965, status: exact}}
  - {id: EV-C-064, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordViewController.java", symbol: "updateAttributeByUpc", start_line: 117, end_line: 161, observation: "POST /item-view/update (FreeMarker UI): requires session user and admin or maintainer role, reads the previous value, calls updateRecordAttributeByUpc, then recordAuditEntry with source item-view/add or item-view/update.", confidence: high, original_line_range: {start_line: 117, end_line: 161, status: exact}}
  - {id: EV-C-065, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", symbol: "meitemGoldenrecordMongoTemplate", start_line: 22, end_line: 25, observation: "UserAuthenticationService uses meitemGoldenrecordMongoTemplate and a BCryptPasswordEncoder.", confidence: high, original_line_range: {start_line: 22, end_line: 25, status: exact}}
  - {id: EV-C-066, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", symbol: "authenticate", start_line: 27, end_line: 62, observation: "authenticate: findOne userprofiles by username; on a successful plain-text match it re-encodes the password and calls mongoTemplate.save(user, 'userprofiles') (full replace); errors are logged and return empty.", confidence: high, original_line_range: {start_line: 27, end_line: 62, status: exact}}
  - {id: EV-C-067, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java", symbol: "registerUser", start_line: 75, end_line: 122, observation: "registerUser: exists(username) and exists(email) reads on userprofiles, then save(new UserProfile) with a generated id; uniqueness of username and email relies on these two reads (no unique index is declared in code).", confidence: high, original_line_range: {start_line: 75, end_line: 122, status: exact}}
  - {id: EV-C-068, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java", symbol: "handleLogin", start_line: 36, end_line: 65, observation: "POST /auth/login stores attributes user (UserProfile object), username, fullName and role in the HttpSession after authentication.", confidence: high, original_line_range: {start_line: 36, end_line: 65, status: exact}}
  - {id: EV-C-069, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java", symbol: "handleSignup", start_line: 67, end_line: 92, observation: "POST /auth/signup requires a maintainer session, calls registerUser and stores a message attribute in the session.", confidence: high, original_line_range: {start_line: 67, end_line: 92, status: exact}}
  - {id: EV-C-070, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java", symbol: "logout", start_line: 94, end_line: 98, observation: "GET /auth/logout calls session.invalidate().", confidence: high, original_line_range: {start_line: 94, end_line: 98, status: exact}}
  - {id: EV-C-071, file: "source/src/main/resources/application.yml", symbol: "user_sessions", start_line: 10, end_line: 14, observation: "spring.session.store-type mongodb, spring.session.timeout 30m and spring.session.mongodb.collection-name user_sessions; store-type is not a bound key in Boot 3.4 metadata (verified in spring-boot-autoconfigure 3.4.12), timeout and collection-name are bound.", confidence: high, original_line_range: {start_line: 10, end_line: 14, status: exact}}
  - {id: EV-C-072, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationFilter.java", symbol: "doFilterInternal", start_line: 21, end_line: 49, observation: "SessionAuthenticationFilter reads the 'user' session attribute (UserProfile) on every request with getSession(false) and builds a SessionAuthenticationToken; each request with a session cookie triggers a session lookup in the session store.", confidence: high, original_line_range: {start_line: 21, end_line: 49, status: exact}}
  - {id: EV-C-073, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java", symbol: "securityFilterChain", start_line: 15, end_line: 41, observation: "SecurityFilterChain adds SessionAuthenticationFilter, protects /item-view/** and permits /api/**, /auth/**, /management/** and all other requests; CSRF is disabled.", confidence: high, original_line_range: {start_line: 15, end_line: 41, status: exact}}
  - {id: EV-C-074, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationToken.java", symbol: "userProfile", start_line: 13, end_line: 23, observation: "SessionAuthenticationToken holds the UserProfile as principal and the session id as credentials; it is placed in the SecurityContext per request.", confidence: high, original_line_range: {start_line: 13, end_line: 23, status: exact}}
  - {id: EV-C-075, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "meitemDevMongoTemplate", start_line: 39, end_line: 45, observation: "MspOdsAttributesController field mongoTemplate is meitemDevMongoTemplate (MEITEM source database) and goldenRecordMongoTemplate is the golden record template.", confidence: high, original_line_range: {start_line: 39, end_line: 45, status: exact}}
  - {id: EV-C-076, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "mongoTemplate.findOne", start_line: 76, end_line: 92, observation: "GET /search: findOne on a caller-supplied MEITEM source collection with an $or of exact and case-insensitive regex matches on upc, itemId, itemID, _id and id.", confidence: high, original_line_range: {start_line: 76, end_line: 92, status: exact}}
  - {id: EV-C-077, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "getCollectionNames", start_line: 117, end_line: 122, observation: "GET /collections lists collection names of the MEITEM source database.", confidence: high, original_line_range: {start_line: 117, end_line: 122, status: exact}}
  - {id: EV-C-078, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "updateOdsData", start_line: 139, end_line: 161, observation: "POST /api/v1/ods-attributes/update (alias /api/v1/msp-ods/update) takes a collection name, an id and a field map; requires an admin or maintainer role from the session.", confidence: high, original_line_range: {start_line: 139, end_line: 161, status: exact}}
  - {id: EV-C-079, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "updateFirst", start_line: 198, end_line: 243, observation: "The ODS update reads the first matching document (same $or exact/regex criteria), captures previous values, then updateFirst $set on the caller-supplied collection in the MEITEM source database; _id, itemLifecycleStatus, updateInfo and auditInfo keys are removed from the update map first.", confidence: high, original_line_range: {start_line: 198, end_line: 243, status: exact}}
  - {id: EV-C-080, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "getModifiedCount", start_line: 245, end_line: 268, observation: "Success requires getModifiedCount() > 0; a write that matches but changes nothing (same values) returns HTTP 500 'Failed to update document'. Audit entries are written per field only after a modifying update.", confidence: high, original_line_range: {start_line: 245, end_line: 268, status: exact}}
  - {id: EV-C-081, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "recordOdsAuditEntry", start_line: 313, end_line: 335, observation: "recordOdsAuditEntry inserts a raw Document into ods_stats_audit in the golden record database (insertOne, driver-generated _id, updatedAt Instant); exceptions are logged at ERROR and swallowed. The ODS update and this audit insert target two different databases and clients.", confidence: high, original_line_range: {start_line: 313, end_line: 335, status: exact}}
  - {id: EV-C-082, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java", symbol: "isAdmin", start_line: 281, end_line: 304, observation: "isAdmin reads role or user from the HTTP session (admin or maintainer).", confidence: high, original_line_range: {start_line: 281, end_line: 304, status: exact}}
  - {id: EV-C-083, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenRecordStatisticsService.java", symbol: "getLatestStats", start_line: 25, end_line: 39, observation: "getLatestStats: findOne GoldenRecordStatisticsDoc (gr_goldenrecordStatistics) sorted by _id DESC, limit 1; read only.", confidence: high, original_line_range: {start_line: 25, end_line: 39, status: exact}}
  - {id: EV-C-084, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DataCompareService.java", symbol: "findNutritionInfoComparisonForUpcs", start_line: 25, end_line: 43, observation: "findNutritionInfoComparisonForUpcs: paged find on gr_legacyEG_comparison in the golden record database; read only.", confidence: high, original_line_range: {start_line: 25, end_line: 43, status: exact}}
  - {id: EV-C-085, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java", symbol: "loadMappingsFromMongo", start_line: 62, end_line: 65, observation: "AttributeMappingService loads gr_attributeMapping in its constructor (bean creation), so a golden record database read happens during context startup.", confidence: high, original_line_range: {start_line: 62, end_line: 65, status: exact}}
  - {id: EV-C-086, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/AttributeMappingService.java", symbol: "loadMappingsFromMongo", start_line: 67, end_line: 99, observation: "loadMappingsFromMongo: findAll on gr_attributeMapping into instance maps; any Throwable is logged and the service starts with no mappings (not reloaded later).", confidence: high, original_line_range: {start_line: 67, end_line: 99, status: exact}}
  - {id: EV-C-087, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "meitemDevMongoTemplate", start_line: 32, end_line: 38, observation: "ItemOverviewService uses meitemDevMongoTemplate (MEITEM source database).", confidence: high, original_line_range: {start_line: 32, end_line: 38, status: exact}}
  - {id: EV-C-088, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "countByOriginatorSource", start_line: 100, end_line: 136, observation: "countByOriginatorSource aggregates over both itemOverview and itemoverview collection names and merges counts.", confidence: high, original_line_range: {start_line: 100, end_line: 136, status: exact}}
  - {id: EV-C-089, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "findSimsNewItemStats", start_line: 228, end_line: 286, observation: "SIMS new item statistics come from the MEITEM source Mongo itemoverview collection (auditInfo.originatorSource = SIMS), not from DB2.", confidence: high, original_line_range: {start_line: 228, end_line: 286, status: exact}}
  - {id: EV-C-090, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "maintain_audit", start_line: 685, end_line: 733, observation: "findNewItemCreations aggregates maintain_audit with a $lookup into itemoverview using the raw driver collection and allowDiskUse(true); read only.", confidence: high, original_line_range: {start_line: 685, end_line: 733, status: exact}}
  - {id: EV-C-091, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ItemOverviewService.java", symbol: "findOneAcrossCollections", start_line: 943, end_line: 954, observation: "findOneAcrossCollections reads itemOverview, then itemoverview when the first returns nothing.", confidence: high, original_line_range: {start_line: 943, end_line: 954, status: exact}}
  - {id: EV-C-092, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", symbol: "collectionNameCache", start_line: 23, end_line: 32, observation: "ODSRecordService uses meitemDevMongoTemplate and an unbounded instance-local cache of resolved collection-name variants.", confidence: high, original_line_range: {start_line: 23, end_line: 32, status: exact}}
  - {id: EV-C-093, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", symbol: "findMappedOdsDataByUpcAndItemId", start_line: 68, end_line: 104, observation: "findMappedOdsDataByUpcAndItemId creates a new ForkJoinPool (up to 8 threads) per call and runs parallel findOne reads across mapped MEITEM source collections; errors are logged at WARN and partial results returned.", confidence: high, original_line_range: {start_line: 68, end_line: 104, status: exact}}
  - {id: EV-C-094, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java", symbol: "findOneInCollection", start_line: 106, end_line: 132, observation: "findOneInCollection tries up to three collection-name variants per collection with findOne(limit 1) and caches the winning name.", confidence: high, original_line_range: {start_line: 106, end_line: 132, status: exact}}
  - {id: EV-C-095, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java", symbol: "meitemDevMongoTemplate", start_line: 48, end_line: 50, observation: "OdsHealthClaimsService is backed by meitemDevMongoTemplate.", confidence: high, original_line_range: {start_line: 48, end_line: 50, status: exact}}
  - {id: EV-C-096, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/OdsHealthClaimsService.java", symbol: "findHealthClaims", start_line: 52, end_line: 83, observation: "findHealthClaims runs an aggregation on itemoverview_extended (raw driver collection, allowDiskUse) with $lookup stages; failures return an empty list after a WARN log.", confidence: high, original_line_range: {start_line: 52, end_line: 83, status: exact}}
  - {id: EV-C-097, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java", symbol: "getCollectionNames", start_line: 27, end_line: 46, observation: "MeitemDevMetadataController lists MEITEM source collections, returns the database name, and reads the first document of a caller-supplied collection.", confidence: high, original_line_range: {start_line: 27, end_line: 46, status: exact}}
  - {id: EV-C-098, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java", symbol: "meitemGoldenrecordMongoTemplate", start_line: 71, end_line: 73, observation: "KafkaMessageCountService injects meitemGoldenrecordMongoTemplate for enrichment reads.", confidence: high, original_line_range: {start_line: 71, end_line: 73, status: exact}}
  - {id: EV-C-099, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java", symbol: "goldenRecordMongoTemplate.find", start_line: 755, end_line: 761, observation: "Kafka enrichment reads gr_goldenitemrecord by itemId/core.itemId and upc/core.upc sorted by metaData.goldenRecordUpdatedOn; no Mongo write is made from the Kafka path.", confidence: high, original_line_range: {start_line: 755, end_line: 761, status: exact}}
  - {id: EV-C-100, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/HealthClaimsComparisonService.java", symbol: "goldenItemRecordService", start_line: 39, end_line: 58, observation: "HealthClaimsComparisonService compares golden record and ODS health claims on a fixed 8-thread daemon pool with a 10-minute instance-local result cache.", confidence: high, original_line_range: {start_line: 39, end_line: 58, status: exact}}
  - {id: EV-C-101, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java", symbol: "simsDb2DataSource", start_line: 21, end_line: 35, observation: "simsDb2DataSource is created only when simsdb2.enabled=true (@ConditionalOnProperty): a Spring DriverManagerDataSource (new physical connection per getConnection, no pool) with driver com.ibm.db2.jcc.DB2Driver, URL from simsdb2.url and user/password connection properties; no login, socket or query timeout property is set. A local string that concatenates URL and credentials is built but not used.", confidence: high, original_line_range: {start_line: 21, end_line: 35, status: exact}}
  - {id: EV-C-102, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2DataSourceConfig.java", symbol: "simsDb2JdbcTemplate", start_line: 37, end_line: 41, observation: "simsDb2JdbcTemplate is a plain JdbcTemplate over simsDb2DataSource (same condition); no setQueryTimeout, fetch size or max rows is configured.", confidence: high, original_line_range: {start_line: 37, end_line: 41, status: exact}}
  - {id: EV-C-103, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/config/SimsDb2PropertiesConfig.java", symbol: "simsdb2", start_line: 7, end_line: 14, observation: "SimsDb2PropertiesConfig binds simsdb2.enabled (default false), url, username, password.", confidence: high, original_line_range: {start_line: 7, end_line: 14, status: exact}}
  - {id: EV-C-104, file: "source/src/main/resources/application.yml", symbol: "SIMS_DB2_ENABLED", start_line: 44, end_line: 48, observation: "simsdb2.enabled defaults to false through ${SIMS_DB2_ENABLED:false}; url, username and password default to empty strings.", confidence: high, original_line_range: {start_line: 44, end_line: 48, status: exact}}
  - {id: EV-C-105, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java", symbol: "SQLDAT3.SSITMWDS", start_line: 17, end_line: 53, observation: "The only SQL statement in main code is a read-only WITH ... SELECT over SQLDAT3 tables (SSITMWDS, SSITMCDS, SSITMXRF, ARPMAS, MEPRDCLF) with two date bind parameters.", confidence: high, original_line_range: {start_line: 17, end_line: 53, status: exact}}
  - {id: EV-C-106, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java", symbol: "queryForList", start_line: 55, end_line: 75, observation: "DivisionExpansionService injects simsDb2JdbcTemplate optionally; isAvailable() reports whether the bean exists; findDivisionExpansions throws IllegalStateException when DB2 is disabled, otherwise queryForList(SQL, startDate, endDate) with all rows loaded in memory (no row limit).", confidence: high, original_line_range: {start_line: 55, end_line: 75, status: exact}}
  - {id: EV-C-107, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DivisionExpansionController.java", symbol: "divisionExpansionService", start_line: 20, end_line: 53, observation: "GET /api/v1/division-expansion/status reports availability from bean presence only (no connection probe); GET /api/v1/division-expansion returns 503 when DB2 is disabled and 500 on query errors.", confidence: high, original_line_range: {start_line: 20, end_line: 53, status: exact}}
  - {id: EV-C-108, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java", symbol: "divisionExpansionService.findDivisionExpansions", start_line: 304, end_line: 318, observation: "The new-item summary email report reads MSP and SIMS statistics from MEITEM source Mongo and, when DB2 is available, the division expansion query; a DB2 error is logged at WARN and the report continues without that section.", confidence: high, original_line_range: {start_line: 304, end_line: 318, status: exact}}
  - {id: EV-C-109, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java", symbol: "sendNewItemSummaryReport", start_line: 25, end_line: 45, observation: "POST /new-item-summary/send triggers the report (and therefore the optional DB2 read and an SMTP send).", confidence: high, original_line_range: {start_line: 25, end_line: 45, status: exact}}
  - {id: EV-C-110, file: "source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java", symbol: "findSimsNewItemStatsPaged", start_line: 159, end_line: 167, observation: "The SIMS new-item endpoints call ItemOverviewService (MEITEM source Mongo), not the DB2 datasource.", confidence: high, original_line_range: {start_line: 159, end_line: 167, status: exact}}
  - {id: EV-C-111, file: "source/src/main/resources/application-local.yml.example", symbol: "mongodb.net", start_line: 16, end_line: 29, observation: "Example local profile (not loaded by Spring under this file name; application-local.yml is git-ignored) uses urlPrefix mongodb+srv and *.mongodb.net hosts for both databases on two different clusters (meitemgolden-dev-westus and meitem-merch-dev-westus); the file also holds credential values (not reproduced here).", confidence: medium, original_line_range: {start_line: 16, end_line: 29, status: exact}}
  - {id: EV-C-112, file: "source/src/test/resources/application-test.yml", symbol: "mongodb+srv", start_line: 4, end_line: 11, observation: "Test resource uses keys of another application (mongodb.*, memsp-toggles, togglz, mevend context path) that this code does not bind; it holds credential values (not reproduced here).", confidence: high, original_line_range: {start_line: 4, end_line: 11, status: exact}}
  - {id: EV-C-113, file: "source/src/main/resources/META-INF/additional-spring-configuration-metadata.json", symbol: "spring.mongodb.urlPrefix", start_line: 1, end_line: 28, observation: "Additional configuration metadata declares spring.mongodb.* and spring.data.mongodb.database keys that no main code binds.", confidence: high, original_line_range: {start_line: 1, end_line: 28, status: exact}}
  - {id: EV-C-114, file: "source/GOLDEN_RECORD_SETUP.md", symbol: "replicaSet", start_line: 49, end_line: 49, observation: "Documentation connection string (credentials not reproduced here) names an Atlas replica set (atlas-*-shard-0) with authSource=admin and readPreference=primary; documentation only.", confidence: medium, original_line_range: {start_line: 49, end_line: 49, status: exact}}
  - {id: EV-C-115, file: "source/create_test_user.py", symbol: "retryWrites", start_line: 12, end_line: 16, observation: "Utility script (not part of the Spring application) connects to a *.mongodb.net host with retryWrites=true, w=majority and appName meitemgolden.", confidence: medium, original_line_range: {start_line: 12, end_line: 16, status: exact}}
  - {id: EV-C-116, file: "source/.gitignore", symbol: "db2jcc_license_cisuz.jar", start_line: 8, end_line: 8, observation: "source/libs/db2jcc_license_cisuz.jar is kept in the repository; build.gradle does not reference the libs directory (scan).", confidence: high, original_line_range: {start_line: 8, end_line: 8, status: exact}}
  - {id: EV-C-117, file: "source/src/main/resources/application.yml", symbol: "mongo-collection", start_line: 37, end_line: 37, observation: "Key mongo-collection is not read by any main Java code (scan); collection names are literals in code.", confidence: high, original_line_range: {start_line: 37, end_line: 37, status: exact}}
  - {id: EV-C-118, file: "source/README.md", symbol: "jdbc:db2", start_line: 111, end_line: 115, observation: "README documents a DB2 JDBC URL on port 447 with currentSchema sqldat3 and placeholder credentials; documentation only.", confidence: medium, original_line_range: {start_line: 111, end_line: 115, status: exact}}
```

## Evidence Gaps

```yaml
evidence_gaps_C:
- id: EG-C-001
  subject: Deployed MongoDB hosts, database names and provider
  detail: All meitemgoldenrecord.mongodb and meitemdev.mongodb values are environment placeholders without defaults; the deployed provider (Atlas) and topology cannot be read from production configuration.
  evidence_refs:
  - EV-C-012
  - EV-C-013
- id: EG-C-002
  subject: SRV TXT options and server-side defaults
  detail: mongodb+srv TXT records and cluster default read and write concerns are external; the application sets neither.
  evidence_refs:
  - EV-C-006
- id: EG-C-003
  subject: Deployed indexes
  detail: Unique, TTL and shard-key indexes on gr_goldenitemrecord, userprofiles, audit collections and user_sessions are not defined in the repository.
  evidence_refs:
  - EV-C-025
  - EV-C-027
- id: EG-C-004
  subject: Global Cluster zones and owningRegion routing
  detail: Zone-to-shard mapping, electable nodes and failover behavior are external per the Atlas design.
  evidence_refs: []
- id: EG-C-005
  subject: Other writers of shared collections
  detail: The services that write gr_goldenitemrecord metadata, gr_goldenrecordStatistics, gr_attributeMapping, gr_legacyEG_comparison and the MEITEM source collections are outside this repository.
  evidence_refs:
  - EV-C-047
  - EV-C-083
- id: EG-C-006
  subject: DB2 runtime settings
  detail: SIMS_DB2_ENABLED and SIMS_DB2_URL per environment and the JCC driver login and socket timeout defaults are not in the repository.
  evidence_refs:
  - EV-C-101
  - EV-C-104
- id: EG-C-007
  subject: Spring Session MongoDB bytecode
  detail: spring-session-data-mongodb 3.4.6 is not cached locally, so its converter, index creation and MongoOperations injection were not verified from the jar.
  evidence_refs:
  - EV-C-017
- id: EG-C-008
  subject: Boot 3.4.13 BOM
  detail: Only the 3.4.12 BOM is cached; the driver version 5.2.1 and spring-session 3.4.6 come from it.
  evidence_refs:
  - EV-C-021
- id: EG-C-009
  subject: MEITEM source cluster membership
  detail: Whether the MEITEM source database belongs to the approved Atlas Global Cluster target (the example profile shows a different cluster host) is not stated in approved context.
  evidence_refs:
  - EV-C-111
```

## Uncertainties

```yaml
uncertainties_C:
- ref: UNC-C-001
  subject: Observed variant versus observed provider
  detail: Production code matches native MongoDB detect patterns, but Atlas identity appears only in non-production files; recorded as observed_variant native_mongodb and observed_provider unknown.
  evidence_refs:
  - EV-C-006
  - EV-C-008
  - EV-C-111
- ref: UNC-C-002
  subject: Session store template
  detail: With two MongoOperations beans, the session repository is expected to receive the @Primary golden record template; not verified from spring-session bytecode.
  evidence_refs:
  - EV-C-002
  - EV-C-071
- ref: UNC-C-003
  subject: Stored shape of POST and PUT golden records
  detail: GoldenItemRecord has no writing converter and a non-transient rawDocument field, so saved documents are expected to nest data under rawDocument; the rawDocument criteria in a read endpoint corroborate this. Medium confidence.
  evidence_refs:
  - EV-C-026
  - EV-C-054
- ref: UNC-C-004
  subject: Record-scoped classification
  detail: Which collections are record-scoped under the Atlas design (gr_goldenitemrecord and audit rows carry record identifiers; userprofiles and user_sessions are user data) is a governance decision.
  evidence_refs:
  - EV-C-025
  - EV-C-028
  - EV-C-027
- ref: UNC-C-005
  subject: DB2 enablement in each environment
  detail: simsdb2.enabled defaults to false; whether production enables it is unknown, which decides whether the DB2 client and DataSource-based framework beans exist at runtime.
  evidence_refs:
  - EV-C-104
```

## Composer Notes

```yaml
composer_notes_C:
- 'Bindings: MDB-INT-001 (golden record) and MDB-INT-002 (MEITEM source), both native_mongodb, service key mongodb, in_scope. The session store is a use of MDB-INT-001, not a third integration.'
- observed_variant native_mongodb comes from production detect patterns; keep observed_provider unknown unless the composer accepts the non-production *.mongodb.net files as provider evidence (UNC-C-001).
- 'Driver defaults are verified for driver 5.2.1: retryWrites and retryReads true, read preference primary, server-default write and read concern, connect 10 s, socket read timeout none, server selection 30 s, pool 100/0 with 120 s wait.'
- Boot Mongo auto-configuration (sync and reactive) and DataSource auto-configuration are excluded explicitly; health contributor beans are for topic G (two MongoTemplate beans; a DataSource bean only when simsdb2.enabled=true).
- 'DB2: conditional, read-only, single SELECT, DriverManagerDataSource without pool or timeouts; registry gap candidate ibm-db2 entry_missing (CMO-C-007).'
- CMO-C-005 (writes into MEITEM source collections and golden record deletes not named in the context description) needs a composer decision.
- Instance-local caches without eviction (grByUpc and others) affect read-after-write across instances; topic F may record the same state.
- Credential values exist in application-local.yml.example, application-test.yml, several documentation files and create_test_user.py; they are not reproduced here (topic B owns the configuration-security inventory).
```
