<!-- markdownlint-disable-file -->
# Topic E Research: HTTP Inbound and Outbound, SMTP Mail, Authentication, Ingress Indicators, and Test Inventory

## Research Scope and Method

Topic E inventories the inbound HTTP surface of meitem-golden-rec-stats (Spring Boot 3.4, Java 17, Spring MVC with FreeMarker views) under `source/`, every outbound HTTP client, the SMTP mail path, authentication flows, APIM/App Gateway/Akamai indicators, and the test inventory. Discovery only: this document records repository observations, library-default facts with their basis, evidence gaps, and uncertainties. Handler ranges come from brace matching on comment-stripped source; every evidence range was re-read from raw file lines by script, checked for its symbol tokens, and its first and last lines were dumped for review. Absence claims come from `os.walk` scans because the workspace search tools honor `source/.gitignore`.

```yaml
topic_e_metadata:
  topic: E
  topic_title: HTTP inbound and outbound, SMTP mail, authentication flows, APIM and ingress indicators, test inventory
  assessment_date: '2026-11-12'
  application: MSP Golden Record Dashboard
  repository_name: meitem-golden-rec-stats
  repository_root: source
  assessment_snapshot_type: workspace_snapshot
  framework: Spring Boot 3.4.13 (plugin), Java 17, Spring MVC + FreeMarker
  discovery_method:
  - os.walk over source/ excluding .git, build, .gradle, bin, out, target
  - comment- and string-stripped scans for mapping annotations, client construction, and call sites
  - brace-matched handler ranges; anchor-resolved evidence ranges verified against raw file lines by script (symbol tokens present, first and last lines dumped)
  - library defaults read from cached jar bytecode and POMs in the local Maven cache (no build executed)
  counts:
    main_java_files: 60
    controller_classes: 14
    rest_controllers: 12
    mvc_view_controllers: 2
    handler_methods: 73
    path_bindings: 76
    handlers_by_http_method:
      GET: 58
      POST: 9
      PUT: 1
      PATCH: 4
      DELETE: 1
    state_changing_handlers: 17
    handlers_with_catch_exception: 42
    controller_advice_classes: 0
    outbound_http_dependencies: 3
    outbound_http_client_instances: 3
    smtp_send_call_sites: 2
    test_java_files: 0
    test_resource_files: 1
    evidence_items: 131
  ownership_boundaries:
    mongo_db2_state_and_session_store_internals: topic C
    kafka_consumers_and_admin_client: topic D
    executors_async_and_lifecycle: topic F
    health_and_probes: topic G
    build_and_configuration_absence: topic B
    governance_registry_scope: topic A
  disabled_domain_handling: 'Dockerfile, Actionsfile, .github workflows, Scripts, run.sh: presence-only boolean scans; no values quoted'
```

## Inbound HTTP Surface

The application runs on embedded Tomcat at context path `/msp-golden-record` (port 8080). There are 14 controller classes (12 `@RestController`, 2 MVC `@Controller` serving FreeMarker views) with 73 handler methods bound to 76 paths. No `@ControllerAdvice` exists; 42 handlers catch `Exception` locally and return 500 (38 with the exception message in the body), the rest rely on Spring Boot default error handling. No Tomcat capacity, shutdown, async-timeout, header-size, or multipart keys exist in repository configuration. Four controller methods carry `@Cacheable` and cache whole `ResponseEntity` objects in the default in-process cache.

```yaml
inbound_server_configuration:
  servlet_container: embedded Tomcat via spring-boot-starter-web (EV-E-041)
  context_path: /msp-golden-record
  port: 8080
  tomcat_thread_connection_keys: not set in repository configuration
  server_shutdown_key: not set in repository configuration
  async_request_timeout_key: not set
  max_http_request_header_size_key: not set
  multipart_keys: not set
  async_return_types: none (no CompletableFuture, DeferredResult, Callable, SseEmitter, or StreamingResponseBody return types)
  exception_mapping: no @ControllerAdvice or @ExceptionHandler in source; 42 of 73 handlers catch Exception locally (38 put the exception message text in the 500 body, 4 return an empty 500 body); the other
    31 rely on Spring Boot default error handling
  request_filters:
  - SessionAuthenticationFilter (OncePerRequestFilter, every request, EV-E-023)
  - Spring Security filter chain (EV-E-022)
  - Spring Session repository filter (MongoDB store, EV-E-002; auto-configured, topic C)
  response_caching: '@EnableCaching with the default in-process cache; @Cacheable on four controller methods (grByUpc, combinedByUpc, odsDataByUpc, grOdsMappingPaths) caches ResponseEntity objects per instance
    with no TTL observed (EV-E-029)'
  server_rendered_views:
    template_files:
    - login.ftlh
    - golden-record-view.ftlh
    - golden-record-view.ftl
    - login.html
    view_handlers:
    - AuthenticationController.showLoginPage
    - AuthenticationController.handleLogin
    - GoldenItemRecordViewController.viewByUpc
    template_browser_calls:
      fetch_call_count: 54
      api_v1_path_mentions: 54
      note: frontend_application domain disabled; template JavaScript is counted only
  evidence_refs:
  - EV-E-001
  - EV-E-002
  - EV-E-022
  - EV-E-023
  - EV-E-029
```

### Framework-Provided Endpoints

These endpoints come from framework defaults or configuration rather than controller classes and are not counted in the handler totals.

```yaml
framework_provided_endpoints:
- id: FW-E-001
  paths: /msp-golden-record/management/{health,info,prometheus,metrics}
  source: Spring Boot Actuator exposure list in application.yml (topic G owns health detail)
  auth_requirement: permitAll (/management/**)
  evidence_refs:
  - EV-E-022
- id: FW-E-002
  paths: /msp-golden-record/v3/api-docs and /msp-golden-record/swagger-ui
  source: springdoc-openapi-starter-webmvc-ui 2.8.14 on the classpath with no springdoc keys (library default paths, not runtime-verified)
  auth_requirement: permitAll (anyRequest)
  evidence_refs:
  - EV-E-040
- id: FW-E-003
  paths: /msp-golden-record/error
  source: Spring Boot BasicErrorController (framework default)
  auth_requirement: permitAll (anyRequest)
  evidence_refs: []
```

### Inbound Security and Session

Spring Security authenticates only `/item-view` and `/item-view/**`. `/api/**`, `/auth/**`, `/management/**`, `/test`, and all other paths are `permitAll`, CSRF is disabled, and three handlers apply role checks themselves. Authentication state lives in the HTTP session, which is stored in MongoDB.

```yaml
inbound_security_and_session:
  filter_chain:
    authenticated_paths:
    - /item-view
    - /item-view/**
    permit_all_paths:
    - /auth/**
    - /api/**
    - /management/**
    - /test
    - anyRequest
    csrf: disabled
    login_mechanism: custom form POST /auth/login handled by AuthenticationController (no Spring Security formLogin or httpBasic)
    unauthenticated_entry_point: redirect to the absolute path /msp-golden-record/auth/login
    forwarded_header_handling: none configured (no ForwardedHeaderFilter, no server.forward-headers-strategy)
    evidence_refs:
    - EV-E-022
  in_handler_authorization:
  - handler: AuthenticationController.handleSignup
    rule: session user present and role maintainer
    evidence_refs:
    - EV-E-103
  - handler: GoldenItemRecordViewController.updateAttributeByUpc
    rule: session user present and role admin or maintainer
    evidence_refs:
    - EV-E-130
  - handler: MspOdsAttributesController.updateOdsData
    rule: session role admin or maintainer, else 403
    evidence_refs:
    - EV-E-170
  unauthenticated_state_changing_api_handlers:
  - IN-E-008
  - IN-E-009
  - IN-E-021
  - IN-E-022
  - IN-E-023
  - IN-E-024
  - IN-E-025
  - IN-E-026
  - IN-E-027
  - IN-E-064
  - IN-E-071
  session:
    store: MongoDB via Spring Session (spring-session-data-mongodb; store-type mongodb; collection user_sessions)
    timeout: 30m
    per_request_dependency: SessionAuthenticationFilter calls getSession(false) on every request, so requests that carry a session cookie read the session record from MongoDB before the handler runs (framework
      behavior; session repository wiring owned by topic C)
    session_payload: UserProfile object (Serializable, includes the password field) plus username, fullName, role, and one-time message attributes
    evidence_refs:
    - EV-E-002
    - EV-E-023
    - EV-E-028
```

### Controller Catalog

One record per handler method. `handler_line_range` is the brace-matched range from the mapping annotation to the method end; the cited evidence item may cover a shorter sub-range for long handlers.

```yaml
inbound_controller_catalog:
- id: IN-E-001
  http_method: GET
  paths:
  - /auth/login
  handler: AuthenticationController.showLoginPage
  handler_line_range:
    start_line: 27
    end_line: 34
  controller_stereotype: Controller
  response_type: login (FreeMarker template login.ftlh)
  produces: framework default (not declared)
  auth_requirement: permitAll (/auth/**)
  state_mutation: none
  data_dependencies: HTTP session read
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Redirects to /item-view when the session already holds a user.
  evidence_refs:
  - EV-E-101
- id: IN-E-002
  http_method: POST
  paths:
  - /auth/login
  handler: AuthenticationController.handleLogin
  handler_line_range:
    start_line: 36
    end_line: 65
  controller_stereotype: Controller
  response_type: redirect:/item-view or login
  produces: framework default (not declared)
  auth_requirement: permitAll (/auth/**)
  state_mutation: writes session attributes (user, username, fullName, role); may re-save the user profile with a BCrypt hash (EV-E-025)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) userprofiles; session repository
  idempotency_facts: repeatable; each success rewrites session attributes
  request_thread_work: BCrypt verification on the request thread
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Mongo errors inside authenticate() are swallowed and render the invalid-credentials view.
  evidence_refs:
  - EV-E-102
  - EV-E-025
- id: IN-E-003
  http_method: POST
  paths:
  - /auth/signup
  handler: AuthenticationController.handleSignup
  handler_line_range:
    start_line: 67
    end_line: 92
  controller_stereotype: Controller
  response_type: redirect:/item-view#signup or /auth/login
  produces: framework default (not declared)
  auth_requirement: permitAll (/auth/**)
  state_mutation: inserts a user profile (EV-E-026)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) userprofiles
  idempotency_facts: check-then-insert by username and email; no unique index declared in this repository
  request_thread_work: BCrypt encode on the request thread
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: 'In-handler gate: session user required and role maintainer; otherwise redirect with a session message.'
  evidence_refs:
  - EV-E-103
  - EV-E-026
- id: IN-E-004
  http_method: GET
  paths:
  - /auth/logout
  handler: AuthenticationController.logout
  handler_line_range:
    start_line: 94
    end_line: 98
  controller_stereotype: Controller
  response_type: redirect:/auth/login
  produces: framework default (not declared)
  auth_requirement: permitAll (/auth/**)
  state_mutation: session.invalidate() (deletes the session record)
  data_dependencies: session repository
  idempotency_facts: repeatable
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: State change on GET.
  evidence_refs:
  - EV-E-104
- id: IN-E-005
  http_method: GET
  paths:
  - /api/v1/data-compare/nutritionInfo
  handler: DataCompareController.compareNutritionInfo
  handler_line_range:
    start_line: 19
    end_line: 26
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) gr_legacyEG_comparison
  idempotency_facts: safe read
  request_thread_work: paged find (page, size from caller, size unbounded)
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: DataCompareService logs and rethrows; no handler catch.
  evidence_refs:
  - EV-E-105
- id: IN-E-006
  http_method: GET
  paths:
  - /api/v1/division-expansion/status
  handler: DivisionExpansionController.getStatus
  handler_line_range:
    start_line: 28
    end_line: 36
  controller_stereotype: RestController
  response_type: ResponseEntity<Map<String, Object>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: none (bean presence check)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-106
- id: IN-E-007
  http_method: GET
  paths:
  - /api/v1/division-expansion
  handler: DivisionExpansionController.getDivisionExpansions
  handler_line_range:
    start_line: 38
    end_line: 59
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: SIMS IBM DB2 via JdbcTemplate (EV-E-037)
  idempotency_facts: safe read
  request_thread_work: DB2 SQL on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body; IllegalStateException returns 503
  cacheable: false
  notes: IllegalStateException maps to 503 when DB2 is not configured.
  evidence_refs:
  - EV-E-107
  - EV-E-037
- id: IN-E-008
  http_method: POST
  paths:
  - /api/v1/reports/new-item-summary/send
  handler: EmailReportController.sendNewItemSummaryReport
  handler_line_range:
    start_line: 25
    end_line: 57
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: sends one SMTP email (external side effect SE-E-003)
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview reads; optional SIMS DB2
  idempotency_facts: no idempotency key or dedupe; a repeated request sends another email
  request_thread_work: Mongo reads, optional DB2 query, and synchronous SMTP send on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body; IllegalStateException returns 503
  cacheable: false
  notes: Recipients come from the request body field emails (comma list). IllegalStateException maps to 503.
  evidence_refs:
  - EV-E-108
  - EV-E-021
- id: IN-E-009
  http_method: POST
  paths:
  - /api/v1/reports/health-claims-csv/send
  handler: EmailReportController.sendHealthClaimsCsv
  handler_line_range:
    start_line: 59
    end_line: 98
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: sends one SMTP email per chunk, up to 1000 (external side effect SE-E-004)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) health-claims cursor reads
  idempotency_facts: no idempotency key; a retry after partial failure resends from part 1
  request_thread_work: chunk loop of Mongo reads plus SMTP sends on the request thread (EV-E-020)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body; IllegalStateException returns 400
  cacheable: false
  notes: Recipients from the request body (comma, semicolon, or whitespace separated); chunkSize caller-controlled with default 10000. IllegalStateException maps to 400.
  evidence_refs:
  - EV-E-109
  - EV-E-019
  - EV-E-020
- id: IN-E-010
  http_method: GET
  paths:
  - /api/v1/golden-records
  handler: GoldenItemRecordController.getAllRecords
  handler_line_range:
    start_line: 77
    end_line: 87
  controller_stereotype: RestController
  response_type: ResponseEntity<List<GoldenItemRecord>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) via GoldenItemRecordRepository.findAll()
  idempotency_facts: safe read
  request_thread_work: unbounded findAll of the collection into memory
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-110
- id: IN-E-011
  http_method: GET
  paths:
  - /api/v1/golden-records/{id}
  handler: GoldenItemRecordController.getRecordById
  handler_line_range:
    start_line: 92
    end_line: 107
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-111
- id: IN-E-012
  http_method: GET
  paths:
  - /api/v1/golden-records/upc/{upc}
  handler: GoldenItemRecordController.getRecordByUpc
  handler_line_range:
    start_line: 112
    end_line: 127
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: true
  notes: '@Cacheable grByUpc on the controller method caches the ResponseEntity, including 404 responses, in the default in-process cache (EV-E-029).'
  evidence_refs:
  - EV-E-112
  - EV-E-029
- id: IN-E-013
  http_method: GET
  paths:
  - /api/v1/golden-records/smic-groups
  handler: GoldenItemRecordController.getSmicGroups
  handler_line_range:
    start_line: 132
    end_line: 187
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) (collection name from the caller)
  idempotency_facts: safe read
  request_thread_work: aggregation over the whole collection named by the caller
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-113
- id: IN-E-014
  http_method: GET
  paths:
  - /api/v1/golden-records/combined/upc/{upc}
  handler: GoldenItemRecordController.getCombinedDataByUpc
  handler_line_range:
    start_line: 192
    end_line: 262
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: two CompletableFuture.supplyAsync calls on the common ForkJoinPool joined without timeout, then a per-request ForkJoinPool for ODS collections (EV-E-036)
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: true
  notes: '@Cacheable combinedByUpc caches the ResponseEntity, including 404 responses.'
  evidence_refs:
  - EV-E-114
  - EV-E-036
- id: IN-E-015
  http_method: GET
  paths:
  - /api/v1/golden-records/ods/upc/{upc}
  handler: GoldenItemRecordController.getOdsDataByUpc
  handler_line_range:
    start_line: 267
    end_line: 288
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: per-request ForkJoinPool fan-out with unbounded get() (EV-E-036)
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: true
  notes: '@Cacheable odsDataByUpc caches the ResponseEntity, including 404 responses.'
  evidence_refs:
  - EV-E-115
  - EV-E-036
- id: IN-E-016
  http_method: GET
  paths:
  - /api/v1/golden-records/mapping/gr-ods-paths
  handler: GoldenItemRecordController.getGrOdsMappingPaths
  handler_line_range:
    start_line: 293
    end_line: 309
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: in-memory mapping loaded by AttributeMappingService
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: true
  notes: '@Cacheable grOdsMappingPaths.'
  evidence_refs:
  - EV-E-116
- id: IN-E-017
  http_method: GET
  paths:
  - /api/v1/golden-records/mapping/unique-msp-goldenrecord-attributes
  handler: GoldenItemRecordController.getUniqueMspGoldenRecordAttributesByGroupCategory
  handler_line_range:
    start_line: 314
    end_line: 411
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) (collection name from the caller)
  idempotency_facts: safe read
  request_thread_work: find of every matching document with no limit, then per-path ODS name lookups
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: The only try block catches NumberFormatException; other exceptions propagate.
  evidence_refs:
  - EV-E-117
- id: IN-E-018
  http_method: GET
  paths:
  - /api/v1/golden-records/upc-all/{upc}
  handler: GoldenItemRecordController.getAllRecordsByUpc
  handler_line_range:
    start_line: 716
    end_line: 725
  controller_stereotype: RestController
  response_type: ResponseEntity<List<GoldenItemRecord>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-118
- id: IN-E-019
  http_method: GET
  paths:
  - /api/v1/golden-records/item/{itemId}
  handler: GoldenItemRecordController.getRecordByItemId
  handler_line_range:
    start_line: 730
    end_line: 744
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-119
- id: IN-E-020
  http_method: GET
  paths:
  - /api/v1/golden-records/item-all/{itemId}
  handler: GoldenItemRecordController.getAllRecordsByItemId
  handler_line_range:
    start_line: 749
    end_line: 758
  controller_stereotype: RestController
  response_type: ResponseEntity<List<GoldenItemRecord>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-120
- id: IN-E-021
  http_method: POST
  paths:
  - /api/v1/golden-records
  handler: GoldenItemRecordController.createRecord
  handler_line_range:
    start_line: 763
    end_line: 773
  controller_stereotype: RestController
  response_type: ResponseEntity<GoldenItemRecord>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: inserts or replaces a golden item record (repository.save, EV-E-030)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: not idempotent without a client-supplied id; with an id, save replaces the document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: No role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-121
  - EV-E-030
- id: IN-E-022
  http_method: PUT
  paths:
  - /api/v1/golden-records/{id}
  handler: GoldenItemRecordController.updateRecord
  handler_line_range:
    start_line: 778
    end_line: 795
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: full document replacement after findById (EV-E-030)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: same body yields the same end state; no version or precondition check
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: No role check and no audit entry.
  evidence_refs:
  - EV-E-122
  - EV-E-030
- id: IN-E-023
  http_method: PATCH
  paths:
  - /api/v1/golden-records/{id}/attribute
  handler: GoldenItemRecordController.updateRecordAttribute
  handler_line_range:
    start_line: 800
    end_line: 829
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on the golden item record, then an audit insert into gr_stats_audit with source api/id/attribute (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: repeated identical request yields the same field values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: HttpSession used only to read the username and role for the audit entry; no role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-123
  - EV-E-032
- id: IN-E-024
  http_method: PATCH
  paths:
  - /api/v1/golden-records/{id}/attributes
  handler: GoldenItemRecordController.updateRecordAttributes
  handler_line_range:
    start_line: 834
    end_line: 860
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on the golden item record, then an audit insert into gr_stats_audit with source api/id/attributes (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: repeated identical request yields the same field values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: HttpSession used only to read the username and role for the audit entry; no role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-124
  - EV-E-032
- id: IN-E-025
  http_method: PATCH
  paths:
  - /api/v1/golden-records/upc/{upc}/attribute
  handler: GoldenItemRecordController.updateRecordAttributeByUpc
  handler_line_range:
    start_line: 865
    end_line: 894
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on the golden item record, then an audit insert into gr_stats_audit with source api/upc/attribute (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: repeated identical request yields the same field values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: HttpSession used only to read the username and role for the audit entry; no role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-125
  - EV-E-031
  - EV-E-032
- id: IN-E-026
  http_method: PATCH
  paths:
  - /api/v1/golden-records/item/{itemId}/attribute
  handler: GoldenItemRecordController.updateRecordAttributeByItemId
  handler_line_range:
    start_line: 899
    end_line: 928
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on the golden item record, then an audit insert into gr_stats_audit with source api/item/attribute (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: repeated identical request yields the same field values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: HttpSession used only to read the username and role for the audit entry; no role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-126
  - EV-E-032
- id: IN-E-027
  http_method: DELETE
  paths:
  - /api/v1/golden-records/{id}
  handler: GoldenItemRecordController.deleteRecord
  handler_line_range:
    start_line: 933
    end_line: 947
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: deletes a golden item record (EV-E-033)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: second delete returns 404
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: No role check; /api/** is permitAll.
  evidence_refs:
  - EV-E-127
  - EV-E-033
- id: IN-E-028
  http_method: GET
  paths:
  - /api/v1/golden-records/health
  handler: GoldenItemRecordController.health
  handler_line_range:
    start_line: 988
    end_line: 997
  controller_stereotype: RestController
  response_type: ResponseEntity<Map<String, String>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: none
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Static UP response; no dependency check (health detail belongs to topic G).
  evidence_refs:
  - EV-E-128
- id: IN-E-029
  http_method: GET
  paths:
  - /item-view
  handler: GoldenItemRecordViewController.viewByUpc
  handler_line_range:
    start_line: 38
    end_line: 115
  controller_stereotype: Controller
  response_type: golden-record-view (FreeMarker template golden-record-view.ftlh) or redirect:/auth/login
  produces: framework default (not declared)
  auth_requirement: authenticated (SecurityConfig requestMatchers /item-view and /item-view/**; unauthenticated requests redirect to /msp-golden-record/auth/login)
  state_mutation: removes the one-time session attribute message
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate); session repository
  idempotency_facts: safe read apart from the session message removal
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Spring Security requires authentication; the handler also checks the session user.
  evidence_refs:
  - EV-E-129
- id: IN-E-030
  http_method: POST
  paths:
  - /item-view/update
  handler: GoldenItemRecordViewController.updateAttributeByUpc
  handler_line_range:
    start_line: 117
    end_line: 161
  controller_stereotype: Controller
  response_type: redirect:/item-view with message parameters
  produces: framework default (not declared)
  auth_requirement: authenticated (SecurityConfig requestMatchers /item-view and /item-view/**; unauthenticated requests redirect to /msp-golden-record/auth/login)
  state_mutation: updateFirst $set then audit insert with source item-view/add or item-view/update (EV-E-031, EV-E-032)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate); session repository
  idempotency_facts: repeated identical request yields the same values and one more audit document
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Authenticated plus in-handler admin or maintainer role check; CSRF protection disabled (EV-E-022).
  evidence_refs:
  - EV-E-130
  - EV-E-031
  - EV-E-032
- id: IN-E-031
  http_method: GET
  paths:
  - /api/v1/gr-stats
  handler: GoldenRecordStatisticsController.getStats
  handler_line_range:
    start_line: 33
    end_line: 65
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) gr_goldenrecordStatistics
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-131
- id: IN-E-032
  http_method: GET
  paths:
  - /api/v1/gr-stats/groups
  handler: GoldenRecordStatisticsController.getGroupStats
  handler_line_range:
    start_line: 67
    end_line: 92
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) gr_goldenrecordStatistics
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-132
- id: IN-E-033
  http_method: GET
  paths:
  - /api/v1/item-overview/upc/{upc}
  handler: ItemOverviewController.getByUpc
  handler_line_range:
    start_line: 45
    end_line: 70
  controller_stereotype: RestController
  response_type: ResponseEntity<ItemOverview>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with an empty body
  cacheable: false
  evidence_refs:
  - EV-E-133
- id: IN-E-034
  http_method: GET
  paths:
  - /api/v1/item-overview/item/{itemId}
  handler: ItemOverviewController.getByItemId
  handler_line_range:
    start_line: 72
    end_line: 97
  controller_stereotype: RestController
  response_type: ResponseEntity<ItemOverview>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with an empty body
  cacheable: false
  evidence_refs:
  - EV-E-134
- id: IN-E-035
  http_method: GET
  paths:
  - /api/v1/item-overview/count
  handler: ItemOverviewController.getCount
  handler_line_range:
    start_line: 99
    end_line: 113
  controller_stereotype: RestController
  response_type: ResponseEntity<Map<String, Object>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with an empty body
  cacheable: false
  evidence_refs:
  - EV-E-135
- id: IN-E-036
  http_method: GET
  paths:
  - /api/v1/item-overview/originator-source-stats
  handler: ItemOverviewController.getOriginatorSourceStats
  handler_line_range:
    start_line: 115
    end_line: 136
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-136
- id: IN-E-037
  http_method: GET
  paths:
  - /api/v1/item-overview/navigation-type-stats
  handler: ItemOverviewController.getNavigationTypeStats
  handler_line_range:
    start_line: 138
    end_line: 157
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-137
- id: IN-E-038
  http_method: GET
  paths:
  - /api/v1/item-overview/sims-new-item-stats
  handler: ItemOverviewController.getSimsNewItemStats
  handler_line_range:
    start_line: 159
    end_line: 182
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-138
- id: IN-E-039
  http_method: GET
  paths:
  - /api/v1/item-overview/sims-new-item-stats-summary
  handler: ItemOverviewController.getSimsNewItemStatsSummary
  handler_line_range:
    start_line: 184
    end_line: 199
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-139
- id: IN-E-040
  http_method: GET
  paths:
  - /api/v1/item-overview/msp-new-item-stats
  handler: ItemOverviewController.getMspNewItemStats
  handler_line_range:
    start_line: 201
    end_line: 226
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-140
- id: IN-E-041
  http_method: GET
  paths:
  - /api/v1/item-overview/msp-new-item-stats-summary
  handler: ItemOverviewController.getMspNewItemStatsSummary
  handler_line_range:
    start_line: 228
    end_line: 245
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-141
- id: IN-E-042
  http_method: GET
  paths:
  - /api/v1/item-overview/new-item-creation
  handler: ItemOverviewController.getNewItemCreation
  handler_line_range:
    start_line: 247
    end_line: 273
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-142
- id: IN-E-043
  http_method: GET
  paths:
  - /api/v1/item-overview/new-item-creation-summary
  handler: ItemOverviewController.getNewItemCreationSummary
  handler_line_range:
    start_line: 275
    end_line: 293
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: aggregation or query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-143
- id: IN-E-044
  http_method: GET
  paths:
  - /api/v1/item-overview/last-updated-category-stats
  handler: ItemOverviewController.getLastUpdatedCategoryStats
  handler_line_range:
    start_line: 295
    end_line: 310
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-144
- id: IN-E-045
  http_method: GET
  paths:
  - /api/v1/item-overview/nutrition-facts-stats
  handler: ItemOverviewController.getNutritionFactsStats
  handler_line_range:
    start_line: 312
    end_line: 332
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-145
- id: IN-E-046
  http_method: GET
  paths:
  - /api/v1/item-overview/nutrition-facts-category-stats
  handler: ItemOverviewController.getNutritionFactsCategoryStats
  handler_line_range:
    start_line: 334
    end_line: 352
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-146
- id: IN-E-047
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-stats
  handler: ItemOverviewController.getHealthClaimsStats
  handler_line_range:
    start_line: 354
    end_line: 374
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-147
- id: IN-E-048
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-count
  handler: ItemOverviewController.getHealthClaimsCount
  handler_line_range:
    start_line: 376
    end_line: 390
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-148
- id: IN-E-049
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-count-estimate
  handler: ItemOverviewController.getHealthClaimsCountEstimate
  handler_line_range:
    start_line: 392
    end_line: 408
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-149
- id: IN-E-050
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-group-codes
  handler: ItemOverviewController.getHealthClaimsGroupCodes
  handler_line_range:
    start_line: 410
    end_line: 425
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-150
- id: IN-E-051
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-diff-count
  handler: ItemOverviewController.getHealthClaimsDiffCount
  handler_line_range:
    start_line: 427
    end_line: 442
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none (in-process result cache)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate) via HealthClaimsComparisonService
  idempotency_facts: safe read
  request_thread_work: comparison work on a fixed worker pool owned by HealthClaimsComparisonService; request thread waits for the result (executor detail belongs to topic F)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-151
- id: IN-E-052
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-stats-diff-only
  handler: ItemOverviewController.getHealthClaimsStatsDiffOnly
  handler_line_range:
    start_line: 444
    end_line: 461
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none (in-process result cache)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate) via HealthClaimsComparisonService
  idempotency_facts: safe read
  request_thread_work: comparison work on a fixed worker pool owned by HealthClaimsComparisonService; request thread waits for the result (executor detail belongs to topic F)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-152
- id: IN-E-053
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-stats-norank-only
  handler: ItemOverviewController.getHealthClaimsStatsNoRankOnly
  handler_line_range:
    start_line: 463
    end_line: 480
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none (in-process result cache)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate) via HealthClaimsComparisonService
  idempotency_facts: safe read
  request_thread_work: comparison work on a fixed worker pool owned by HealthClaimsComparisonService; request thread waits for the result (executor detail belongs to topic F)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-153
- id: IN-E-054
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-stats-notingr-only
  handler: ItemOverviewController.getHealthClaimsStatsNotInGrOnly
  handler_line_range:
    start_line: 482
    end_line: 499
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none (in-process result cache)
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate) and MEITEM source database (meitemDevMongoTemplate) via HealthClaimsComparisonService
  idempotency_facts: safe read
  request_thread_work: comparison work on a fixed worker pool owned by HealthClaimsComparisonService; request thread waits for the result (executor detail belongs to topic F)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-154
- id: IN-E-055
  http_method: GET
  paths:
  - /api/v1/item-overview/ods-health-claims
  handler: ItemOverviewController.getOdsHealthClaims
  handler_line_range:
    start_line: 501
    end_line: 516
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: query on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-155
- id: IN-E-056
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-sources
  handler: ItemOverviewController.getHealthClaimsSources
  handler_line_range:
    start_line: 518
    end_line: 533
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: aggregation on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-156
- id: IN-E-057
  http_method: GET
  paths:
  - /api/v1/item-overview/health-claims-csv-chunk
  handler: ItemOverviewController.getHealthClaimsCsvChunk
  handler_line_range:
    start_line: 535
    end_line: 567
  controller_stereotype: RestController
  response_type: ResponseEntity<byte[]>
  produces: text/csv
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: safe read (cursor afterId)
  request_thread_work: builds a CSV of up to chunkSize UPCs in memory (caller-controlled, default 10000, no upper bound in the handler)
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  notes: Response headers X-Last-Id, X-Has-More, X-Upc-Count; produces text/csv.
  evidence_refs:
  - EV-E-157
- id: IN-E-058
  http_method: GET
  paths:
  - /api/v1/item-overview/all
  handler: ItemOverviewController.getAll
  handler_line_range:
    start_line: 569
    end_line: 585
  controller_stereotype: RestController
  response_type: ResponseEntity<List<ItemOverview>>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) item overview
  idempotency_facts: safe read
  request_thread_work: loads every document (findAll) then truncates to limit
  error_handling: try/catch(Exception) in the handler returns 500 with an empty body
  cacheable: false
  evidence_refs:
  - EV-E-158
- id: IN-E-059
  http_method: GET
  paths:
  - /api/v1/kafka/message-count
  handler: KafkaController.getMessageCount
  handler_line_range:
    start_line: 39
    end_line: 80
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: Kafka brokers via AdminClient (EV-E-038)
  idempotency_facts: safe read
  request_thread_work: AdminClient calls on the request thread, each bounded at 30 s
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body; IllegalArgumentException returns 404
  cacheable: false
  evidence_refs:
  - EV-E-159
  - EV-E-038
- id: IN-E-060
  http_method: GET
  paths:
  - /api/v1/kafka/image-change-count-24h
  handler: KafkaController.getImageChangeCount24Hours
  handler_line_range:
    start_line: 82
    end_line: 112
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: in-memory counters maintained by background Kafka consumers (topic D)
  idempotency_facts: safe read
  request_thread_work: none observed in the handler
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-160
- id: IN-E-061
  http_method: GET
  paths:
  - /api/v1/kafka/image-change-count-7d
  handler: KafkaController.getImageChangeCount7Days
  handler_line_range:
    start_line: 114
    end_line: 144
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: in-memory counters maintained by background Kafka consumers (topic D)
  idempotency_facts: safe read
  request_thread_work: none observed in the handler
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-161
- id: IN-E-062
  http_method: GET
  paths:
  - /api/v1/kafka/image-change-items-7d
  handler: KafkaController.getImageChangeItems7Days
  handler_line_range:
    start_line: 146
    end_line: 186
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: in-memory counters maintained by background Kafka consumers (topic D)
  idempotency_facts: safe read
  request_thread_work: none observed in the handler
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-162
- id: IN-E-063
  http_method: GET
  paths:
  - /api/v1/kafka/debug/image-change-item-messages
  handler: KafkaController.getDebugImageChangeItemMessages
  handler_line_range:
    start_line: 188
    end_line: 222
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: Kafka brokers via a per-request KafkaConsumer (EV-E-039)
  idempotency_facts: safe read
  request_thread_work: consumer creation and polling on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-163
  - EV-E-039
- id: IN-E-064
  http_method: POST
  paths:
  - /api/v1/enriched-attributes/legacy-eg
  handler: LegacyEgEnrichedAttributesController.loadFromLegacyEg
  handler_line_range:
    start_line: 39
    end_line: 74
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: triggers a downstream enriched-attributes load (external side effect SE-E-002)
  data_dependencies: remote GoldenRecord service plus EG OAuth token endpoint (OD-E-002, OD-E-003)
  idempotency_facts: no idempotency key; a repeated request resubmits
  request_thread_work: synchronous token fetch (when not cached) and downstream POST on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  notes: Requires groupCodes or upcs; catch(Exception) returns 500 with the exception message.
  evidence_refs:
  - EV-E-164
  - EV-E-014
  - EV-E-017
- id: IN-E-065
  http_method: GET
  paths:
  - /api/v1/enriched-attributes/config
  handler: LegacyEgEnrichedAttributesController.getConfig
  handler_line_range:
    start_line: 78
    end_line: 87
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: none
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Returns the resolved downstream base URL, context path, and endpoint.
  evidence_refs:
  - EV-E-165
- id: IN-E-066
  http_method: GET
  paths:
  - /api/v1/meitem-dev/collections
  handler: MeitemDevMetadataController.listCollections
  handler_line_range:
    start_line: 30
    end_line: 41
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-166
- id: IN-E-067
  http_method: GET
  paths:
  - /api/v1/meitem-dev/collections/{collection}/sample-fields
  handler: MeitemDevMetadataController.getSampleFields
  handler_line_range:
    start_line: 43
    end_line: 73
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) (collection from the path)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  evidence_refs:
  - EV-E-167
- id: IN-E-068
  http_method: GET
  paths:
  - /api/v1/ods-attributes/search
  - /api/v1/msp-ods/search
  handler: MspOdsAttributesController.searchMspOdsData
  handler_line_range:
    start_line: 51
    end_line: 110
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) (collection from the caller)
  idempotency_facts: safe read
  request_thread_work: findOne with case-insensitive regex criteria built from the caller id
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-168
- id: IN-E-069
  http_method: GET
  paths:
  - /api/v1/ods-attributes/collections
  - /api/v1/msp-ods/collections
  handler: MspOdsAttributesController.getAvailableCollections
  handler_line_range:
    start_line: 115
    end_line: 133
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: MEITEM source database (meitemDevMongoTemplate)
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  evidence_refs:
  - EV-E-169
- id: IN-E-070
  http_method: POST
  paths:
  - /api/v1/ods-attributes/update
  - /api/v1/msp-ods/update
  handler: MspOdsAttributesController.updateOdsData
  handler_line_range:
    start_line: 139
    end_line: 276
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: updateFirst $set on an ODS document plus audit inserts into ods_stats_audit (EV-E-034, EV-E-035)
  data_dependencies: MEITEM source database (meitemDevMongoTemplate) (collection from the caller); audit in golden record database (meitemGoldenrecordMongoTemplate)
  idempotency_facts: a repeated identical request modifies 0 documents and returns 500 Failed to update document
  request_thread_work: none
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  notes: In-handler admin or maintainer role check returns 403; /api/** is permitAll at the filter chain.
  evidence_refs:
  - EV-E-170
  - EV-E-034
  - EV-E-035
- id: IN-E-071
  http_method: POST
  paths:
  - /api/v1/publish
  handler: PublishGoldenRecordController.publish
  handler_line_range:
    start_line: 45
    end_line: 75
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: triggers a remote publish of golden records to the Kafka topics named in the request (external side effect SE-E-001)
  data_dependencies: remote GoldenRecord publish API (OD-E-001)
  idempotency_facts: no idempotency key or request identifier; a repeated request republishes
  request_thread_work: synchronous downstream POST on the request thread
  error_handling: try/catch(Exception) in the handler returns 500 with the exception message text in the body
  cacheable: false
  notes: Requires kafkaTopicName; catch(Exception) returns 500 with the exception message.
  evidence_refs:
  - EV-E-171
  - EV-E-011
- id: IN-E-072
  http_method: GET
  paths:
  - /api/v1/publish/config
  handler: PublishGoldenRecordController.getConfig
  handler_line_range:
    start_line: 79
    end_line: 88
  controller_stereotype: RestController
  response_type: ResponseEntity<?>
  produces: framework default (not declared)
  auth_requirement: permitAll (/api/**); no Spring Security authentication required
  state_mutation: none
  data_dependencies: none
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Returns the resolved downstream base URL, context path, and endpoint.
  evidence_refs:
  - EV-E-172
- id: IN-E-073
  http_method: GET
  paths:
  - /test
  handler: TestController.test
  handler_line_range:
    start_line: 9
    end_line: 12
  controller_stereotype: RestController
  response_type: String
  produces: framework default (not declared)
  auth_requirement: permitAll (/test)
  state_mutation: none
  data_dependencies: none
  idempotency_facts: safe read
  request_thread_work: none
  error_handling: no handler-level catch of Exception; exceptions propagate to Spring Boot default error handling (no @ControllerAdvice or @ExceptionHandler in source)
  cacheable: false
  notes: Fixed string; explicitly permitted.
  evidence_refs:
  - EV-E-173
  - EV-E-053
```

### Inbound Counts

```yaml
inbound_counts:
  controller_files: 14
  handler_methods: 73
  path_bindings: 76
  multi_path_handlers: MspOdsAttributesController class-level mapping lists /api/v1/ods-attributes and /api/v1/msp-ods, so 3 handlers bind 6 paths
  by_http_method:
    GET: 58
    POST: 9
    PUT: 1
    PATCH: 4
    DELETE: 1
  state_changing_handlers:
  - IN-E-002
  - IN-E-003
  - IN-E-004
  - IN-E-008
  - IN-E-009
  - IN-E-021
  - IN-E-022
  - IN-E-023
  - IN-E-024
  - IN-E-025
  - IN-E-026
  - IN-E-027
  - IN-E-029
  - IN-E-030
  - IN-E-064
  - IN-E-070
  - IN-E-071
  framework_provided_endpoints: 3
  reconciliation: 73 handler methods = 73 mapping annotations on methods; 76 path bindings = 73 + 3 extra class-level paths; counted by script from comment-stripped sources
```

## Outbound HTTP Clients

Three services each build their own `RestClient` with the static `RestClient.builder().build()`. None sets a request factory or timeout, none uses the Spring Boot `RestClient.Builder`, and no retry, circuit breaker, bulkhead, or idempotency header exists on any outbound call. The effective timeouts therefore depend on which HTTP library the classpath provides (UNC-E-001).

```yaml
outbound_http_client_construction:
- id: CL-E-001
  owner: PublishGoldenRecordService
  client: org.springframework.web.client.RestClient
  construction: RestClient.builder().build() in the constructor
  boot_builder_used: false
  explicit_timeouts: none
  request_factory_selection: 'Request factory is chosen at runtime by classpath detection in this order: Apache HttpClient 5, Jetty client, Reactor Netty, JDK HttpClient, SimpleClientHttpRequestFactory.
    build.gradle declares no Apache HttpClient 5 or Jetty client; azure-identity 1.+ depends on azure-core-http-netty, which depends on reactor-netty-http (cached POMs 1.16.3 and 1.15.7), so the expected
    factory is ReactorClientHttpRequestFactory.'
  effective_defaults:
    expected_request_factory: ReactorClientHttpRequestFactory
    response_timeout: 10 s (HttpClient.create().compress(true).responseTimeout(10s) default initializer)
    exchange_timeout: not set (null)
    connect_timeout: Reactor Netty default, documented as 30 s (not verified from bytecode in this run)
    connection_pool: Reactor Netty global default connection provider (documented default; not verified)
    alternative_if_reactor_netty_absent: 'JdkClientHttpRequestFactory with HttpClient.newHttpClient(): no connect timeout and no read timeout'
    basis: spring-web 6.2.14 bytecode (DefaultRestClientBuilder.initRequestFactory and static initializer; ReactorClientHttpRequestFactory default initializer) from the local Maven cache; Boot 3.4.13 resolves
      Spring Framework 6.2.x
  interceptors_or_default_headers: none
  evidence_refs:
  - EV-E-010
  - EV-E-041
  - EV-E-042
- id: CL-E-002
  owner: LegacyEgOAuthTokenService
  client: org.springframework.web.client.RestClient
  construction: RestClient.builder().build() in the constructor
  boot_builder_used: false
  explicit_timeouts: none
  request_factory_selection: same detection as CL-E-001
  effective_defaults: same as CL-E-001
  interceptors_or_default_headers: none
  evidence_refs:
  - EV-E-013
- id: CL-E-003
  owner: LegacyEgEnrichedAttributesService
  client: org.springframework.web.client.RestClient
  construction: RestClient.builder().build() in the constructor
  boot_builder_used: false
  explicit_timeouts: none
  request_factory_selection: same detection as CL-E-001
  effective_defaults: same as CL-E-001
  interceptors_or_default_headers: none (bearer header set per request)
  evidence_refs:
  - EV-E-017
absent_client_types: No RestTemplate, WebClient, HttpURLConnection, Apache HttpClient, OkHttp, Feign, or JDK HttpClient construction in Java source; no .block() calls; no RestClient.Builder bean or customizer;
  no spring.http.client.* keys (scan)
```

### Outbound Dependencies

ODS is not called over HTTP: ODS data is read from MongoDB collections in the MEITEM source database. Non-HTTP request-path dependencies are listed for cross-reference only.

```yaml
outbound_dependencies:
- id: OD-E-001
  name: GoldenRecord publish API
  kind: http
  method: POST
  path: '{base-url}{context-path}/v5/publishGoldenRecord'
  client_ref: CL-E-001
  endpoint_source: goldenrecord.publish.base-url (GOLDENRECORD_PUBLISH_BASE_URL, repository default names a development westus host) + goldenrecord.publish.context-path
  endpoint_alias_ref: UA-E-001
  caller_inbound: IN-E-071
  request_shape: no body; groupCodes, kafkaTopicName, category, upcs, startDate, endDate as query parameters
  auth: none sent
  timeouts: no explicit timeout; library defaults per CL-E-001
  retries: none
  circuit_breaker_or_bulkhead: none
  error_handling: RestClient default status handler raises on 4xx and 5xx; service logs and rethrows; controller returns 500 with the exception message
  operation_identity: no idempotency key, request ID, or correlation header
  mutating: true
  side_effect_ref: SE-E-001
  blocking: synchronous on the Tomcat request thread
  evidence_refs:
  - EV-E-006
  - EV-E-008
  - EV-E-010
  - EV-E-011
  - EV-E-012
- id: OD-E-002
  name: Legacy EG OAuth token endpoint
  kind: http
  method: POST
  path: eg.auth.egTokenGenerationUrl (full URL)
  client_ref: CL-E-002
  endpoint_source: EG_TOKEN_GENERATION_URL (empty default)
  endpoint_alias_ref: UA-E-002
  caller_inbound: IN-E-064
  request_shape: application/x-www-form-urlencoded client_id, client_secret, grant_type=client_credentials
  auth: client credentials in the form body
  token_caching: per-instance volatile cache; refresh when within 2 minutes of expiry; expiry from expires_on, expires_in, or a 55 minute fallback; no invalidation on downstream 401
  refresh_sequencing: 'whole resolve method is synchronized: one token request at a time per instance, and cache reads also take the lock'
  timeouts: no explicit timeout; library defaults per CL-E-001
  retries: none
  circuit_breaker_or_bulkhead: none
  error_handling: missing config or missing access_token raise IllegalStateException; HTTP errors raise RestClient exceptions; both surface as 500 at the caller handler
  operation_identity: not_applicable (token request)
  mutating: false
  blocking: synchronous on the request thread while holding the instance lock
  evidence_refs:
  - EV-E-007
  - EV-E-009
  - EV-E-013
  - EV-E-014
  - EV-E-015
  - EV-E-016
- id: OD-E-003
  name: GoldenRecord service enriched attributes from Legacy EG
  kind: http
  method: POST
  path: '{base-url}{context-path}/v1/enrichedAttributes/from-Legacy-EG'
  client_ref: CL-E-003
  endpoint_source: same base URL and context path as OD-E-001
  endpoint_alias_ref: UA-E-001
  caller_inbound: IN-E-064
  request_shape: JSON body LegacyEgEnrichedAttributesRequest (groupCodes or upcs)
  auth: Bearer token from OD-E-002
  timeouts: no explicit timeout; library defaults per CL-E-001
  retries: none
  circuit_breaker_or_bulkhead: none
  error_handling: RestClient exceptions propagate to the controller, which returns 500 with the exception message; downstream status and body are echoed on success
  operation_identity: no idempotency key, request ID, or correlation header
  mutating: true
  side_effect_ref: SE-E-002
  blocking: synchronous on the request thread
  evidence_refs:
  - EV-E-008
  - EV-E-017
- id: OD-E-004
  name: SMTP mail relay
  kind: smtp
  method: JavaMailSender.send(MimeMessage)
  path: spring.mail.host:port (MAIL_SMTP_HOST default corporate mail-router hostname, MAIL_SMTP_PORT default 25)
  client_ref: Spring Boot auto-configured JavaMailSenderImpl
  endpoint_alias_ref: UA-E-003
  caller_inbound:
  - IN-E-008
  - IN-E-009
  auth: MAIL_SMTP_AUTH default false; STARTTLS default false
  timeouts: connect 5000 ms and read 5000 ms explicit; write timeout not set
  retries: none
  circuit_breaker_or_bulkhead: none
  error_handling: MailException propagates to the controller, which returns 500 with the message
  operation_identity: none (no Message-ID override or dedupe)
  mutating: true
  side_effect_ref: SE-E-003, SE-E-004
  blocking: synchronous on the request thread
  evidence_refs:
  - EV-E-004
  - EV-E-018
  - EV-E-020
  - EV-E-021
request_path_non_http_dependencies:
- dependency: MongoDB golden record and MEITEM source databases
  note: most handlers; owned by topic C
  evidence_refs:
  - EV-E-036
- dependency: IBM DB2 SIMS (JdbcTemplate)
  note: GET /api/v1/division-expansion and the new item summary email; owned by topic C
  evidence_refs:
  - EV-E-037
- dependency: Kafka brokers (AdminClient, per-request KafkaConsumer)
  note: two /api/v1/kafka handlers; owned by topic D
  evidence_refs:
  - EV-E-038
  - EV-E-039
ods_access_observation: ODS data is read from MongoDB collections in the MEITEM source database; no HTTP ODS client exists in source (EV-E-036).
```

### Outbound Resilience Mechanism Summary

```yaml
outbound_resilience_mechanism_summary:
  explicit_http_timeouts: none on any RestClient; effective values come from the request factory chosen by classpath detection (UNC-E-001)
  smtp_timeouts: connect 5000 ms and read 5000 ms explicit; write timeout absent (JavaMail default is no write timeout)
  retries: none (no spring-retry, @Retryable, resilience4j, or manual retry loops around outbound calls)
  circuit_breakers_bulkheads_rate_limiters: none
  fallbacks: none; failures surface as 500 responses (503 or 400 only for IllegalStateException in the email and DB2 handlers)
  idempotency_or_operation_identity_headers: none on any outbound call
  auth_refresh: synchronized cached client-credentials token (OD-E-002); no 401-triggered refresh
  blocking_model: all outbound HTTP and SMTP calls are synchronous on Tomcat request threads; no async isolation
  library_default_basis: spring-web 6.2.14 bytecode (DefaultRestClientBuilder.initRequestFactory and static initializer; ReactorClientHttpRequestFactory default initializer) from the local Maven cache;
    Boot 3.4.13 resolves Spring Framework 6.2.x
```

## SMTP Mail

Mail is sent synchronously on the request thread by the auto-configured `JavaMailSender`, triggered only by two HTTP endpoints. Connect and read timeouts are explicit (5000 ms); the write timeout is not set. Recipients come from the request body. The registry has no mail entry.

```yaml
mail_smtp_inventory:
  sender: Spring Boot auto-configured JavaMailSender (spring-boot-starter-mail; no custom JavaMailSender bean)
  configuration_keys:
  - key: spring.mail.host
    env: MAIL_SMTP_HOST
    default: corporate mail-router hostname (repository default)
  - key: spring.mail.port
    env: MAIL_SMTP_PORT
    default: 25
  - key: spring.mail.username
    env: MAIL_SMTP_USERNAME
    default: literal sender address (not quoted)
  - key: spring.mail.password
    env: MAIL_SMTP_PASSWORD
    default: empty
  - key: spring.mail.properties.mail.smtp.auth
    env: MAIL_SMTP_AUTH
    default: false
  - key: spring.mail.properties.mail.smtp.starttls.enable
    env: MAIL_SMTP_STARTTLS
    default: false
  - key: spring.mail.properties.mail.smtp.connectiontimeout
    value_ms: 5000
    status: explicit
  - key: spring.mail.properties.mail.smtp.timeout
    value_ms: 5000
    status: explicit
  - key: spring.mail.properties.mail.smtp.writetimeout
    status: not set; Jakarta Mail default is no write timeout (library documentation basis, not jar-verified)
  - key: report.email.from
    env: REPORT_EMAIL_FROM
    default: literal sender address (not quoted)
  - key: report.email.enabled
    env: REPORT_EMAIL_ENABLED
    default: true
    reader: none in source (no feature switch is applied to sending)
  send_sites:
  - method: EmailReportService.sendNewItemSummaryReport
    messages_per_request: 1
    evidence_refs:
    - EV-E-021
  - method: EmailReportService.sendHealthClaimsCsvReport
    messages_per_request: 1 per chunk, up to 1000
    evidence_refs:
    - EV-E-019
    - EV-E-020
  triggers: 'HTTP only: POST /api/v1/reports/new-item-summary/send and POST /api/v1/reports/health-claims-csv/send; no @Scheduled, @EnableScheduling, @Async, or SchedulerLock usage exists in source (shedlock
    is declared only)'
  recipients: request-supplied recipient list from the JSON body field emails; no configured recipient list
  retries: none
  async_or_queue: none; sends run on the request thread
  health_contribution: Spring Boot actuator registers a mail health indicator when a JavaMailSenderImpl bean exists and management.health.mail.enabled is not false (framework behavior, not jar-verified
    here; topic G owns health detail)
  registry_coverage: no SMTP or mail entry in grounding/registry/dependency-standard-registry.yml (gap candidate GAP-E-001)
  evidence_refs:
  - EV-E-004
  - EV-E-005
  - EV-E-018
  - EV-E-019
  - EV-E-020
  - EV-E-021
  - EV-E-041
```

## Authentication Flows

```yaml
authentication_flows:
- id: AUTH-E-001
  flow: UI login
  steps:
  - POST /auth/login with username and password form fields
  - findOne userprofiles by username (golden record database)
  - BCrypt match, or plain-text equality for legacy stored values
  - on legacy plain-text match, re-encode with BCrypt and save the profile
  - store UserProfile and role attributes in the HTTP session (MongoDB store)
  - redirect to /item-view
  failure_behavior: any Mongo exception is caught in the service and renders the invalid-credentials view
  rate_limit_or_lockout: none observed
  evidence_refs:
  - EV-E-024
  - EV-E-025
  - EV-E-027
  - EV-E-102
- id: AUTH-E-002
  flow: per-request session authentication
  steps:
  - SessionAuthenticationFilter reads the session (getSession(false))
  - UserProfile in session becomes a SessionAuthenticationToken with no authorities
  - Spring Security authorizes /item-view/**; every other path is permitAll
  failure_behavior: session store unavailability affects every request that carries a session cookie (framework behavior; error path not exercised in source)
  evidence_refs:
  - EV-E-022
  - EV-E-023
  - EV-E-002
- id: AUTH-E-003
  flow: user signup
  steps:
  - POST /auth/signup by a session user with role maintainer
  - exists checks on username and email
  - BCrypt encode unless already a BCrypt hash
  - save to userprofiles
  failure_behavior: errors return a generic message in the session; no unique index declared in this repository
  evidence_refs:
  - EV-E-026
  - EV-E-103
- id: AUTH-E-004
  flow: logout
  steps:
  - GET /auth/logout
  - session.invalidate()
  failure_behavior: framework default
  evidence_refs:
  - EV-E-104
- id: AUTH-E-005
  flow: outbound OAuth client credentials to Legacy EG
  steps:
  - resolveBearerToken on each enriched-attributes request
  - cached token reused until 2 minutes before expiry
  - otherwise synchronized POST to EG_TOKEN_GENERATION_URL
  failure_behavior: IllegalStateException or RestClient exception surfaces as 500 at POST /api/v1/enriched-attributes/legacy-eg
  evidence_refs:
  - EV-E-014
  - EV-E-016
- id: AUTH-E-006
  flow: property-defined Spring Security user
  steps:
  - spring.security.user.name and password from SPRING_SECURITY_USER_NAME and SPRING_SECURITY_USER_PASSWORD with repository default literals
  failure_behavior: no formLogin or httpBasic entry point is configured, so no request path authenticates against this user (observation from EV-E-022; not runtime-verified)
  evidence_refs:
  - EV-E-003
  - EV-E-022
api_authentication_note: All /api/** handlers, including state-changing ones, are permitAll at the filter chain; only three handlers apply in-handler role checks.
```

## External Side-Effect Candidates

Factual idempotency and identity attributes of state-changing outbound operations. These are candidates for Step 2 evaluation, not conclusions.

```yaml
external_side_effect_candidates:
- id: SE-E-001
  operation: POST /v5/publishGoldenRecord on the remote GoldenRecord service (publishes golden records to Kafka topics named by the caller)
  outbound_ref: OD-E-001
  trigger: IN-E-071
  idempotency_key_present: false
  operation_identity: none
  duplicate_execution_behavior: a repeated or retried request triggers another publish; no dedupe evidence in this repository
  ambiguous_outcome_handling: a timeout or connection error returns 500 to the caller; no status lookup or reconciliation call exists
  evidence_refs:
  - EV-E-011
  - EV-E-012
- id: SE-E-002
  operation: POST /v1/enrichedAttributes/from-Legacy-EG on the remote GoldenRecord service (downstream load, response may say submitted)
  outbound_ref: OD-E-003
  trigger: IN-E-064
  idempotency_key_present: false
  operation_identity: none
  duplicate_execution_behavior: a repeated request resubmits the load
  ambiguous_outcome_handling: timeout or error returns 500; no status lookup
  evidence_refs:
  - EV-E-017
- id: SE-E-003
  operation: SMTP send of the new item summary report
  outbound_ref: OD-E-004
  trigger: IN-E-008
  idempotency_key_present: false
  operation_identity: none
  duplicate_execution_behavior: a repeated request sends another email
  ambiguous_outcome_handling: a read timeout after DATA returns 500 although the relay may have accepted the message
  evidence_refs:
  - EV-E-021
- id: SE-E-004
  operation: SMTP send of chunked health-claims CSV exports (up to 1000 messages per request)
  outbound_ref: OD-E-004
  trigger: IN-E-009
  idempotency_key_present: false
  operation_identity: none (part numbers only in subject and file name)
  duplicate_execution_behavior: a retry after a mid-loop failure resends earlier parts
  ambiguous_outcome_handling: partial completion returns 500 with no record of parts already sent
  evidence_refs:
  - EV-E-020
context_comparison: Approved context records external_side_effects present unknown with no types (EV-E-056) and describes publish proxying and SMTP reports (EV-E-055); repository evidence shows the four
  candidates above. Recorded as an observation for the composer, not an architecture conflict.
```

## Repository-Observed Interactions (Topic E Slice)

Topic E contributes `inbound_contracts`, `direct_outbound_dependencies`, `unresolved_endpoint_aliases`, and `direct_secret_sources`; topics C, D, and F supply state stores, events, and scheduled workloads.

```yaml
repository_observed_interactions:
  evidence_scope: repository_observed
  inbound_contracts:
  - contract_ref: IN-E-001
    method: GET
    paths:
    - /auth/login
    handler: AuthenticationController.showLoginPage
    state_mutation: none
    evidence_refs:
    - EV-E-101
  - contract_ref: IN-E-002
    method: POST
    paths:
    - /auth/login
    handler: AuthenticationController.handleLogin
    state_mutation: state_changing
    evidence_refs:
    - EV-E-102
  - contract_ref: IN-E-003
    method: POST
    paths:
    - /auth/signup
    handler: AuthenticationController.handleSignup
    state_mutation: state_changing
    evidence_refs:
    - EV-E-103
  - contract_ref: IN-E-004
    method: GET
    paths:
    - /auth/logout
    handler: AuthenticationController.logout
    state_mutation: state_changing
    evidence_refs:
    - EV-E-104
  - contract_ref: IN-E-005
    method: GET
    paths:
    - /api/v1/data-compare/nutritionInfo
    handler: DataCompareController.compareNutritionInfo
    state_mutation: none
    evidence_refs:
    - EV-E-105
  - contract_ref: IN-E-006
    method: GET
    paths:
    - /api/v1/division-expansion/status
    handler: DivisionExpansionController.getStatus
    state_mutation: none
    evidence_refs:
    - EV-E-106
  - contract_ref: IN-E-007
    method: GET
    paths:
    - /api/v1/division-expansion
    handler: DivisionExpansionController.getDivisionExpansions
    state_mutation: none
    evidence_refs:
    - EV-E-107
  - contract_ref: IN-E-008
    method: POST
    paths:
    - /api/v1/reports/new-item-summary/send
    handler: EmailReportController.sendNewItemSummaryReport
    state_mutation: state_changing
    evidence_refs:
    - EV-E-108
  - contract_ref: IN-E-009
    method: POST
    paths:
    - /api/v1/reports/health-claims-csv/send
    handler: EmailReportController.sendHealthClaimsCsv
    state_mutation: state_changing
    evidence_refs:
    - EV-E-109
  - contract_ref: IN-E-010
    method: GET
    paths:
    - /api/v1/golden-records
    handler: GoldenItemRecordController.getAllRecords
    state_mutation: none
    evidence_refs:
    - EV-E-110
  - contract_ref: IN-E-011
    method: GET
    paths:
    - /api/v1/golden-records/{id}
    handler: GoldenItemRecordController.getRecordById
    state_mutation: none
    evidence_refs:
    - EV-E-111
  - contract_ref: IN-E-012
    method: GET
    paths:
    - /api/v1/golden-records/upc/{upc}
    handler: GoldenItemRecordController.getRecordByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-112
  - contract_ref: IN-E-013
    method: GET
    paths:
    - /api/v1/golden-records/smic-groups
    handler: GoldenItemRecordController.getSmicGroups
    state_mutation: none
    evidence_refs:
    - EV-E-113
  - contract_ref: IN-E-014
    method: GET
    paths:
    - /api/v1/golden-records/combined/upc/{upc}
    handler: GoldenItemRecordController.getCombinedDataByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-114
  - contract_ref: IN-E-015
    method: GET
    paths:
    - /api/v1/golden-records/ods/upc/{upc}
    handler: GoldenItemRecordController.getOdsDataByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-115
  - contract_ref: IN-E-016
    method: GET
    paths:
    - /api/v1/golden-records/mapping/gr-ods-paths
    handler: GoldenItemRecordController.getGrOdsMappingPaths
    state_mutation: none
    evidence_refs:
    - EV-E-116
  - contract_ref: IN-E-017
    method: GET
    paths:
    - /api/v1/golden-records/mapping/unique-msp-goldenrecord-attributes
    handler: GoldenItemRecordController.getUniqueMspGoldenRecordAttributesByGroupCategory
    state_mutation: none
    evidence_refs:
    - EV-E-117
  - contract_ref: IN-E-018
    method: GET
    paths:
    - /api/v1/golden-records/upc-all/{upc}
    handler: GoldenItemRecordController.getAllRecordsByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-118
  - contract_ref: IN-E-019
    method: GET
    paths:
    - /api/v1/golden-records/item/{itemId}
    handler: GoldenItemRecordController.getRecordByItemId
    state_mutation: none
    evidence_refs:
    - EV-E-119
  - contract_ref: IN-E-020
    method: GET
    paths:
    - /api/v1/golden-records/item-all/{itemId}
    handler: GoldenItemRecordController.getAllRecordsByItemId
    state_mutation: none
    evidence_refs:
    - EV-E-120
  - contract_ref: IN-E-021
    method: POST
    paths:
    - /api/v1/golden-records
    handler: GoldenItemRecordController.createRecord
    state_mutation: state_changing
    evidence_refs:
    - EV-E-121
  - contract_ref: IN-E-022
    method: PUT
    paths:
    - /api/v1/golden-records/{id}
    handler: GoldenItemRecordController.updateRecord
    state_mutation: state_changing
    evidence_refs:
    - EV-E-122
  - contract_ref: IN-E-023
    method: PATCH
    paths:
    - /api/v1/golden-records/{id}/attribute
    handler: GoldenItemRecordController.updateRecordAttribute
    state_mutation: state_changing
    evidence_refs:
    - EV-E-123
  - contract_ref: IN-E-024
    method: PATCH
    paths:
    - /api/v1/golden-records/{id}/attributes
    handler: GoldenItemRecordController.updateRecordAttributes
    state_mutation: state_changing
    evidence_refs:
    - EV-E-124
  - contract_ref: IN-E-025
    method: PATCH
    paths:
    - /api/v1/golden-records/upc/{upc}/attribute
    handler: GoldenItemRecordController.updateRecordAttributeByUpc
    state_mutation: state_changing
    evidence_refs:
    - EV-E-125
  - contract_ref: IN-E-026
    method: PATCH
    paths:
    - /api/v1/golden-records/item/{itemId}/attribute
    handler: GoldenItemRecordController.updateRecordAttributeByItemId
    state_mutation: state_changing
    evidence_refs:
    - EV-E-126
  - contract_ref: IN-E-027
    method: DELETE
    paths:
    - /api/v1/golden-records/{id}
    handler: GoldenItemRecordController.deleteRecord
    state_mutation: state_changing
    evidence_refs:
    - EV-E-127
  - contract_ref: IN-E-028
    method: GET
    paths:
    - /api/v1/golden-records/health
    handler: GoldenItemRecordController.health
    state_mutation: none
    evidence_refs:
    - EV-E-128
  - contract_ref: IN-E-029
    method: GET
    paths:
    - /item-view
    handler: GoldenItemRecordViewController.viewByUpc
    state_mutation: state_changing
    evidence_refs:
    - EV-E-129
  - contract_ref: IN-E-030
    method: POST
    paths:
    - /item-view/update
    handler: GoldenItemRecordViewController.updateAttributeByUpc
    state_mutation: state_changing
    evidence_refs:
    - EV-E-130
  - contract_ref: IN-E-031
    method: GET
    paths:
    - /api/v1/gr-stats
    handler: GoldenRecordStatisticsController.getStats
    state_mutation: none
    evidence_refs:
    - EV-E-131
  - contract_ref: IN-E-032
    method: GET
    paths:
    - /api/v1/gr-stats/groups
    handler: GoldenRecordStatisticsController.getGroupStats
    state_mutation: none
    evidence_refs:
    - EV-E-132
  - contract_ref: IN-E-033
    method: GET
    paths:
    - /api/v1/item-overview/upc/{upc}
    handler: ItemOverviewController.getByUpc
    state_mutation: none
    evidence_refs:
    - EV-E-133
  - contract_ref: IN-E-034
    method: GET
    paths:
    - /api/v1/item-overview/item/{itemId}
    handler: ItemOverviewController.getByItemId
    state_mutation: none
    evidence_refs:
    - EV-E-134
  - contract_ref: IN-E-035
    method: GET
    paths:
    - /api/v1/item-overview/count
    handler: ItemOverviewController.getCount
    state_mutation: none
    evidence_refs:
    - EV-E-135
  - contract_ref: IN-E-036
    method: GET
    paths:
    - /api/v1/item-overview/originator-source-stats
    handler: ItemOverviewController.getOriginatorSourceStats
    state_mutation: none
    evidence_refs:
    - EV-E-136
  - contract_ref: IN-E-037
    method: GET
    paths:
    - /api/v1/item-overview/navigation-type-stats
    handler: ItemOverviewController.getNavigationTypeStats
    state_mutation: none
    evidence_refs:
    - EV-E-137
  - contract_ref: IN-E-038
    method: GET
    paths:
    - /api/v1/item-overview/sims-new-item-stats
    handler: ItemOverviewController.getSimsNewItemStats
    state_mutation: none
    evidence_refs:
    - EV-E-138
  - contract_ref: IN-E-039
    method: GET
    paths:
    - /api/v1/item-overview/sims-new-item-stats-summary
    handler: ItemOverviewController.getSimsNewItemStatsSummary
    state_mutation: none
    evidence_refs:
    - EV-E-139
  - contract_ref: IN-E-040
    method: GET
    paths:
    - /api/v1/item-overview/msp-new-item-stats
    handler: ItemOverviewController.getMspNewItemStats
    state_mutation: none
    evidence_refs:
    - EV-E-140
  - contract_ref: IN-E-041
    method: GET
    paths:
    - /api/v1/item-overview/msp-new-item-stats-summary
    handler: ItemOverviewController.getMspNewItemStatsSummary
    state_mutation: none
    evidence_refs:
    - EV-E-141
  - contract_ref: IN-E-042
    method: GET
    paths:
    - /api/v1/item-overview/new-item-creation
    handler: ItemOverviewController.getNewItemCreation
    state_mutation: none
    evidence_refs:
    - EV-E-142
  - contract_ref: IN-E-043
    method: GET
    paths:
    - /api/v1/item-overview/new-item-creation-summary
    handler: ItemOverviewController.getNewItemCreationSummary
    state_mutation: none
    evidence_refs:
    - EV-E-143
  - contract_ref: IN-E-044
    method: GET
    paths:
    - /api/v1/item-overview/last-updated-category-stats
    handler: ItemOverviewController.getLastUpdatedCategoryStats
    state_mutation: none
    evidence_refs:
    - EV-E-144
  - contract_ref: IN-E-045
    method: GET
    paths:
    - /api/v1/item-overview/nutrition-facts-stats
    handler: ItemOverviewController.getNutritionFactsStats
    state_mutation: none
    evidence_refs:
    - EV-E-145
  - contract_ref: IN-E-046
    method: GET
    paths:
    - /api/v1/item-overview/nutrition-facts-category-stats
    handler: ItemOverviewController.getNutritionFactsCategoryStats
    state_mutation: none
    evidence_refs:
    - EV-E-146
  - contract_ref: IN-E-047
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-stats
    handler: ItemOverviewController.getHealthClaimsStats
    state_mutation: none
    evidence_refs:
    - EV-E-147
  - contract_ref: IN-E-048
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-count
    handler: ItemOverviewController.getHealthClaimsCount
    state_mutation: none
    evidence_refs:
    - EV-E-148
  - contract_ref: IN-E-049
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-count-estimate
    handler: ItemOverviewController.getHealthClaimsCountEstimate
    state_mutation: none
    evidence_refs:
    - EV-E-149
  - contract_ref: IN-E-050
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-group-codes
    handler: ItemOverviewController.getHealthClaimsGroupCodes
    state_mutation: none
    evidence_refs:
    - EV-E-150
  - contract_ref: IN-E-051
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-diff-count
    handler: ItemOverviewController.getHealthClaimsDiffCount
    state_mutation: none
    evidence_refs:
    - EV-E-151
  - contract_ref: IN-E-052
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-stats-diff-only
    handler: ItemOverviewController.getHealthClaimsStatsDiffOnly
    state_mutation: none
    evidence_refs:
    - EV-E-152
  - contract_ref: IN-E-053
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-stats-norank-only
    handler: ItemOverviewController.getHealthClaimsStatsNoRankOnly
    state_mutation: none
    evidence_refs:
    - EV-E-153
  - contract_ref: IN-E-054
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-stats-notingr-only
    handler: ItemOverviewController.getHealthClaimsStatsNotInGrOnly
    state_mutation: none
    evidence_refs:
    - EV-E-154
  - contract_ref: IN-E-055
    method: GET
    paths:
    - /api/v1/item-overview/ods-health-claims
    handler: ItemOverviewController.getOdsHealthClaims
    state_mutation: none
    evidence_refs:
    - EV-E-155
  - contract_ref: IN-E-056
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-sources
    handler: ItemOverviewController.getHealthClaimsSources
    state_mutation: none
    evidence_refs:
    - EV-E-156
  - contract_ref: IN-E-057
    method: GET
    paths:
    - /api/v1/item-overview/health-claims-csv-chunk
    handler: ItemOverviewController.getHealthClaimsCsvChunk
    state_mutation: none
    evidence_refs:
    - EV-E-157
  - contract_ref: IN-E-058
    method: GET
    paths:
    - /api/v1/item-overview/all
    handler: ItemOverviewController.getAll
    state_mutation: none
    evidence_refs:
    - EV-E-158
  - contract_ref: IN-E-059
    method: GET
    paths:
    - /api/v1/kafka/message-count
    handler: KafkaController.getMessageCount
    state_mutation: none
    evidence_refs:
    - EV-E-159
  - contract_ref: IN-E-060
    method: GET
    paths:
    - /api/v1/kafka/image-change-count-24h
    handler: KafkaController.getImageChangeCount24Hours
    state_mutation: none
    evidence_refs:
    - EV-E-160
  - contract_ref: IN-E-061
    method: GET
    paths:
    - /api/v1/kafka/image-change-count-7d
    handler: KafkaController.getImageChangeCount7Days
    state_mutation: none
    evidence_refs:
    - EV-E-161
  - contract_ref: IN-E-062
    method: GET
    paths:
    - /api/v1/kafka/image-change-items-7d
    handler: KafkaController.getImageChangeItems7Days
    state_mutation: none
    evidence_refs:
    - EV-E-162
  - contract_ref: IN-E-063
    method: GET
    paths:
    - /api/v1/kafka/debug/image-change-item-messages
    handler: KafkaController.getDebugImageChangeItemMessages
    state_mutation: none
    evidence_refs:
    - EV-E-163
  - contract_ref: IN-E-064
    method: POST
    paths:
    - /api/v1/enriched-attributes/legacy-eg
    handler: LegacyEgEnrichedAttributesController.loadFromLegacyEg
    state_mutation: state_changing
    evidence_refs:
    - EV-E-164
  - contract_ref: IN-E-065
    method: GET
    paths:
    - /api/v1/enriched-attributes/config
    handler: LegacyEgEnrichedAttributesController.getConfig
    state_mutation: none
    evidence_refs:
    - EV-E-165
  - contract_ref: IN-E-066
    method: GET
    paths:
    - /api/v1/meitem-dev/collections
    handler: MeitemDevMetadataController.listCollections
    state_mutation: none
    evidence_refs:
    - EV-E-166
  - contract_ref: IN-E-067
    method: GET
    paths:
    - /api/v1/meitem-dev/collections/{collection}/sample-fields
    handler: MeitemDevMetadataController.getSampleFields
    state_mutation: none
    evidence_refs:
    - EV-E-167
  - contract_ref: IN-E-068
    method: GET
    paths:
    - /api/v1/ods-attributes/search
    - /api/v1/msp-ods/search
    handler: MspOdsAttributesController.searchMspOdsData
    state_mutation: none
    evidence_refs:
    - EV-E-168
  - contract_ref: IN-E-069
    method: GET
    paths:
    - /api/v1/ods-attributes/collections
    - /api/v1/msp-ods/collections
    handler: MspOdsAttributesController.getAvailableCollections
    state_mutation: none
    evidence_refs:
    - EV-E-169
  - contract_ref: IN-E-070
    method: POST
    paths:
    - /api/v1/ods-attributes/update
    - /api/v1/msp-ods/update
    handler: MspOdsAttributesController.updateOdsData
    state_mutation: state_changing
    evidence_refs:
    - EV-E-170
  - contract_ref: IN-E-071
    method: POST
    paths:
    - /api/v1/publish
    handler: PublishGoldenRecordController.publish
    state_mutation: state_changing
    evidence_refs:
    - EV-E-171
  - contract_ref: IN-E-072
    method: GET
    paths:
    - /api/v1/publish/config
    handler: PublishGoldenRecordController.getConfig
    state_mutation: none
    evidence_refs:
    - EV-E-172
  - contract_ref: IN-E-073
    method: GET
    paths:
    - /test
    handler: TestController.test
    state_mutation: none
    evidence_refs:
    - EV-E-173
  direct_outbound_dependencies:
  - dependency_ref: OD-E-001
    name: GoldenRecord publish API
    protocol: http
    method: POST
    endpoint_alias_ref: UA-E-001
    mutating: true
    evidence_refs:
    - EV-E-006
    - EV-E-008
    - EV-E-010
    - EV-E-011
    - EV-E-012
  - dependency_ref: OD-E-002
    name: Legacy EG OAuth token endpoint
    protocol: http
    method: POST
    endpoint_alias_ref: UA-E-002
    mutating: false
    evidence_refs:
    - EV-E-007
    - EV-E-009
    - EV-E-013
    - EV-E-014
    - EV-E-015
    - EV-E-016
  - dependency_ref: OD-E-003
    name: GoldenRecord service enriched attributes from Legacy EG
    protocol: http
    method: POST
    endpoint_alias_ref: UA-E-001
    mutating: true
    evidence_refs:
    - EV-E-008
    - EV-E-017
  - dependency_ref: OD-E-004
    name: SMTP mail relay
    protocol: smtp
    method: JavaMailSender.send(MimeMessage)
    endpoint_alias_ref: UA-E-003
    mutating: true
    evidence_refs:
    - EV-E-004
    - EV-E-018
    - EV-E-020
    - EV-E-021
  unresolved_endpoint_aliases:
  - id: UA-E-001
    alias: GOLDENRECORD_PUBLISH_BASE_URL (goldenrecord.publish.base-url) with GOLDENRECORD_PUBLISH_CONTEXT_PATH
    used_by:
    - OD-E-001
    - OD-E-003
    repository_default: 'present: a development westus AKS hostname'
    deployed_value: not in enabled scope (deployment configuration disabled)
    regional_selection: single value per deployment; no region-aware selection in code
    evidence_refs:
    - EV-E-006
  - id: UA-E-002
    alias: EG_TOKEN_GENERATION_URL (eg.auth.egTokenGenerationUrl)
    used_by:
    - OD-E-002
    repository_default: empty
    deployed_value: not in enabled scope
    regional_selection: none
    evidence_refs:
    - EV-E-007
  - id: UA-E-003
    alias: MAIL_SMTP_HOST and MAIL_SMTP_PORT (spring.mail.host, spring.mail.port)
    used_by:
    - OD-E-004
    repository_default: 'present: corporate mail-router hostname and port 25'
    deployed_value: not in enabled scope
    regional_selection: none
    evidence_refs:
    - EV-E-004
  direct_secret_sources:
  - id: SEC-E-001
    source: environment variable
    names:
    - EG_TOKEN_CLIENT_ID
    - EG_TOKEN_CLIENT_SECRET
    repository_default: empty
    consumer: OD-E-002
    evidence_refs:
    - EV-E-007
  - id: SEC-E-002
    source: environment variable
    names:
    - MAIL_SMTP_USERNAME
    - MAIL_SMTP_PASSWORD
    repository_default: username literal address; password empty
    consumer: OD-E-004
    evidence_refs:
    - EV-E-004
  - id: SEC-E-003
    source: environment variable
    names:
    - SPRING_SECURITY_USER_NAME
    - SPRING_SECURITY_USER_PASSWORD
    repository_default: literal defaults for both (values not quoted)
    consumer: property-defined Spring Security user (AUTH-E-006)
    evidence_refs:
    - EV-E-003
  secret_store_clients: none (no Key Vault or credential client in source)
  disabled_domain_env_name_presence:
    GOLDENRECORD_PUBLISH_BASE_URL: false
    GOLDENRECORD_PUBLISH_CONTEXT_PATH: false
    EG_TOKEN_GENERATION_URL: false
    EG_TOKEN_CLIENT_ID: false
    EG_TOKEN_CLIENT_SECRET: false
    MAIL_SMTP_HOST: false
    MAIL_SMTP_PORT: false
    MAIL_SMTP_USERNAME: false
    MAIL_SMTP_PASSWORD: false
    MAIL_SMTP_AUTH: false
    MAIL_SMTP_STARTTLS: false
    REPORT_EMAIL_FROM: false
    REPORT_EMAIL_ENABLED: false
    SPRING_SECURITY_USER_NAME: false
    SPRING_SECURITY_USER_PASSWORD: false
  disabled_domain_env_name_scan_basis: boolean presence of each name in 23 files under source/Actionsfile, source/.github, source/Scripts, source/Dockerfile, source/run.sh; no name is present there; values
    and paths not inventoried (disabled domains)
```

## APIM, App Gateway, and Akamai Indicators

No APIM, App Gateway, Akamai, or forwarded-header indicator exists in production code or configuration. The only APIM-like strings are a test-resource key from another application template and a disabled-domain CI path filter.

```yaml
apim_appgateway_akamai_indicators:
  production_code_and_configuration:
    Ocp-Apim-Subscription-Key: absent
    azure-api.net: absent
    X-Forwarded-* handling: absent
    server.forward-headers-strategy: absent
    ForwardedHeaderFilter: absent
    Akamai or True-Client-IP headers: absent
    request or correlation ID headers: absent
    actuator/health/readiness or liveness literals: absent
    WebClient.Builder or RestClient.Builder or FeignClient: absent (RestClient.builder() static factory only)
    scan_basis: os.walk regex scan of every text file under source/ excluding build output
  documentation_only:
    OpenAPI server URLs: three documentation server entries (local, api.dev, api.prod hosts under /msp-golden-record); not used by any client (EV-E-040)
  test_only:
    subscription-key.authorized-users: key present in application-test.yml line 69-70 (another application template; not read by production code)
  disabled_domain_presence:
    ci_workflow_path_filter_apim: true
    apim_directory_under_source: false
    note: CI domain disabled; presence only (EV-E-054)
  context: apim and appgateway-glb are out_of_scope and not_expected in approved context (EV-E-057, EV-E-058)
  registry_signal_summary:
  - registry_id: http-client
    matched_signal: repository_pattern_evidence and production_code_evidence
    matched: RestClient construction and calls (spring-web)
    evidence_refs:
    - EV-E-010
    - EV-E-013
    - EV-E-017
  - registry_id: apim
    matched_signal: none
    matched: no Ocp-Apim-Subscription-Key, azure-api.net, WebClient.Builder, RestClient.Builder, or FeignClient in production files
    evidence_refs: []
  - registry_id: appgateway-glb
    matched_signal: none
    matched: no server.forward-headers-strategy, ForwardedHeaderFilter, X-Forwarded-For, or actuator readiness/liveness literal in production files; context not_expected
    evidence_refs:
    - EV-E-058
```

## Test Coverage

The repository contains no Java test files. The only test resource is an `application-test.yml` whose keys belong to another application template and which no test loads. Resiliency test coverage (fault, timeout, retry, health, client stubs, SMTP) is absent.

```yaml
test_coverage:
  test_source_tree:
    root: source/src/test
    files:
    - source/src/test/resources/application-test.yml
    java_test_files: 0
    scan_basis: os.walk of source/src/test and of the whole source tree for *Test.java, *Tests.java, *IT.java
  test_resources:
    file: source/src/test/resources/application-test.yml
    top_level_keys:
    - logging
    - mongodb
    - mongo-collection
    - spring.mvc
    - server.servlet
    - togglz
    - management
    - partner-domain-service-host
    - ENV_PROFILES_ACTIVE
    - subscription-key
    - userReportAzureBlob*
    - sasToken
    - user.report
    - kafka
    - app
    - de.flapdoodle
    production_key_alignment: none of meitemgoldenrecord.*, meitemdev.*, spring.mail.*, goldenrecord.publish.*, eg.auth.*, kafka.connection.* appears; the file is never loaded because no test class exists
    credential_lines: mongodb.password (line 9), userReportAzureBlobConnectionString (line 72), sasToken (line 75), kafka.consumer.password (line 103) hold literal values; not reproduced
    evidence_refs:
    - EV-E-047
    - EV-E-048
    - EV-E-049
    - EV-E-050
  build_test_configuration:
    test_dependencies: EV-E-043
    test_task: JUnit Platform, no filters or timeouts (EV-E-046)
    coverage_exclusions: JaCoCo excludes the whole goldenrecord package; Sonar excludes all Java (EV-E-044, EV-E-045)
  resiliency_test_inventory:
    fault_injection_tests: absent
    timeout_tests: absent
    retry_tests: absent
    health_or_probe_tests: absent
    http_client_stub_tests: absent
    smtp_tests: absent
    basis: zero Java test files under source/ (os.walk); no WireMock, MockWebServer, GreenMail, Testcontainers, or Toxiproxy dependency
  test_named_production_artifacts:
  - artifact: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/TestController.java
    role: production controller serving GET /test
    evidence_refs:
    - EV-E-053
  - artifact: source/create_test_user.py
    role: standalone Python helper that inserts test users into userprofiles with hard-coded MongoDB credentials (not part of the build)
    evidence_refs:
    - EV-E-051
    - EV-E-052
  - artifact: source/src/main/java/com/albertsons/meitem/goldenrecord/service/test.code-workspace
    role: VS Code workspace file inside the main source tree; not compiled
    evidence_refs: []
```

## Registry Gap Candidates

```yaml
registry_gap_candidates_E:
- id: GAP-E-001
  dependency: SMTP mail (spring-boot-starter-mail, JavaMailSender)
  production_use: confirmed (two send sites, HTTP-triggered)
  registry_entry: none
  gap_reason: entry_missing
  downstream_action: not_assessed_until_governance_resolved
  evidence_refs:
  - EV-E-018
  - EV-E-020
  - EV-E-021
  - EV-E-041
- id: GAP-E-002
  dependency: microsoft-graph and azure-identity
  production_use: declared_only (no usage in source)
  registry_entry: not applicable (no matching registry key; declared-only activates nothing)
  gap_reason: none
  downstream_action: record as declared-only dependency
  evidence_refs:
  - EV-E-042
```

## Evidence

Evidence IDs EV-E-001 to EV-E-058 are authored items; EV-E-101 and later are generated one per handler method in catalog order. Items whose file is under `application-context/` are approved-context evidence, not repository evidence.

```yaml
evidence_E:
- id: EV-E-001
  file: source/src/main/resources/application.yml
  symbol: server.servlet.context-path
  start_line: 1
  end_line: 4
  observation: 'Embedded server block: context path /msp-golden-record and port 8080. No server.tomcat.*, server.shutdown, max-http-header-size, multipart, or spring.mvc.async keys exist in repository configuration
    (whole-source scan).'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 4
    status: exact
- id: EV-E-002
  file: source/src/main/resources/application.yml
  symbol: spring.session
  start_line: 10
  end_line: 14
  observation: HTTP sessions are configured for MongoDB storage (store-type mongodb, collection user_sessions) with a 30 minute timeout.
  confidence: high
  original_line_range:
    start_line: 10
    end_line: 14
    status: exact
- id: EV-E-003
  file: source/src/main/resources/application.yml
  symbol: spring.security.user
  start_line: 15
  end_line: 18
  observation: Property-defined Spring Security user from SPRING_SECURITY_USER_NAME and SPRING_SECURITY_USER_PASSWORD; both placeholders carry repository default literals (values not quoted).
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 18
    status: exact
  redaction: default literal credential on the password line; value not reproduced
- id: EV-E-004
  file: source/src/main/resources/application.yml
  symbol: spring.mail
  start_line: 19
  end_line: 28
  observation: 'SMTP settings: host MAIL_SMTP_HOST (default corporate mail-router hostname), port MAIL_SMTP_PORT (default 25), username MAIL_SMTP_USERNAME (default literal address, not quoted), password
    MAIL_SMTP_PASSWORD (empty default), mail.smtp.auth MAIL_SMTP_AUTH (default false), starttls MAIL_SMTP_STARTTLS (default false), mail.smtp.connectiontimeout 5000 and mail.smtp.timeout 5000 set explicitly.
    mail.smtp.writetimeout is not set.'
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 28
    status: exact
  redaction: default sender-address literal on the username line; value not reproduced
- id: EV-E-005
  file: source/src/main/resources/application.yml
  symbol: report.email
  start_line: 39
  end_line: 42
  observation: report.email.from (REPORT_EMAIL_FROM) and report.email.enabled (REPORT_EMAIL_ENABLED, default true). A whole-source scan finds no reader of report.email.enabled; only report.email.from is
    read (EmailReportService @Value).
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 42
    status: exact
  redaction: default sender-address literal; value not reproduced
- id: EV-E-006
  file: source/src/main/resources/application.yml
  symbol: goldenrecord.publish
  start_line: 58
  end_line: 64
  observation: Remote GoldenRecord service base URL GOLDENRECORD_PUBLISH_BASE_URL with a repository default that names a development westus AKS host, and context path GOLDENRECORD_PUBLISH_CONTEXT_PATH with
    a default path. No timeout, retry, or region keys accompany it.
  confidence: high
  original_line_range:
    start_line: 58
    end_line: 64
    status: exact
- id: EV-E-007
  file: source/src/main/resources/application.yml
  symbol: eg.auth
  start_line: 66
  end_line: 70
  observation: 'Legacy EG OAuth token settings: EG_TOKEN_GENERATION_URL, EG_TOKEN_CLIENT_ID, EG_TOKEN_CLIENT_SECRET, each with an empty default.'
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 70
    status: exact
- id: EV-E-008
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/GoldenRecordPublishConfig.java
  symbol: GoldenRecordPublishConfig.getPublishEndpoint
  start_line: 7
  end_line: 27
  observation: '@ConfigurationProperties(prefix goldenrecord.publish) builds two endpoints by string concatenation: baseUrl + contextPath + /v5/publishGoldenRecord and baseUrl + contextPath + /v1/enrichedAttributes/from-Legacy-EG.
    One base URL serves both outbound paths.'
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 27
    status: exact
- id: EV-E-009
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/LegacyEgAuthConfig.java
  symbol: LegacyEgAuthConfig
  start_line: 7
  end_line: 20
  observation: '@ConfigurationProperties(prefix eg.auth) with token URL, client ID, and client secret fields; no timeout or retry fields.'
  confidence: high
  original_line_range:
    start_line: 7
    end_line: 20
    status: exact
- id: EV-E-010
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: PublishGoldenRecordService.<init>
  start_line: 30
  end_line: 34
  observation: RestClient constructed per service with the static RestClient.builder().build(); no requestFactory, timeout, interceptor, or default header is configured, and the Spring Boot RestClient.Builder
    bean is not used.
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 34
    status: exact
- id: EV-E-011
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: PublishGoldenRecordService.publish
  start_line: 42
  end_line: 61
  observation: Synchronous POST to the publish endpoint with no request body (all inputs in the query string), retrieve().body(); any exception is logged and rethrown. No retry, idempotency key, request-ID
    header, or timeout override.
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 61
    status: exact
- id: EV-E-012
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/PublishGoldenRecordService.java
  symbol: PublishGoldenRecordService.buildUri
  start_line: 65
  end_line: 82
  observation: Query string carries groupCodes, kafkaTopicName, category, upcs (repeated params), startDate and endDate; UriComponentsBuilder.fromHttpUrl(publishConfig.getPublishEndpoint()).
  confidence: high
  original_line_range:
    start_line: 65
    end_line: 82
    status: exact
- id: EV-E-013
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: LegacyEgOAuthTokenService.<init>
  start_line: 25
  end_line: 36
  observation: Token cache held in two volatile fields (cachedAccessToken, cachedExpiresAt) per instance with a 2 minute expiry buffer; RestClient built with RestClient.builder().build() and no request
    factory.
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 36
    status: exact
- id: EV-E-014
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: LegacyEgOAuthTokenService.resolveDynamicBearerToken
  start_line: 42
  end_line: 76
  observation: 'synchronized method: cache check and token fetch both run under the instance lock, so concurrent callers wait for an in-flight token request. client_credentials form POST to EG_TOKEN_GENERATION_URL;
    null or blank access_token raises IllegalStateException. Logs the token URL and client ID, not the secret.'
  confidence: high
  original_line_range:
    start_line: 42
    end_line: 76
    status: exact
- id: EV-E-015
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: LegacyEgOAuthTokenService.validateDynamicTokenConfig
  start_line: 78
  end_line: 85
  observation: Missing token URL, client ID, or secret raises IllegalStateException at call time (not at startup).
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 85
    status: exact
- id: EV-E-016
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgOAuthTokenService.java
  symbol: LegacyEgOAuthTokenService.resolveExpiry
  start_line: 87
  end_line: 105
  observation: Token expiry from expires_on (epoch seconds), else expires_in, else a fixed 55 minute fallback. No path clears the cache on a downstream 401.
  confidence: high
  original_line_range:
    start_line: 87
    end_line: 105
    status: exact
- id: EV-E-017
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/LegacyEgEnrichedAttributesService.java
  symbol: LegacyEgEnrichedAttributesService.loadFromLegacyEg
  start_line: 24
  end_line: 43
  observation: Own RestClient (static builder, no request factory). Resolves a bearer token, then POSTs the JSON request to the enriched-attributes endpoint and returns toEntity(String); no try/catch, retry,
    idempotency key, or 401 re-token path.
  confidence: high
  original_line_range:
    start_line: 24
    end_line: 43
    status: exact
- id: EV-E-018
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: EmailReportService.<init>
  start_line: 23
  end_line: 39
  observation: JavaMailSender (Spring Boot auto-configured from spring.mail.*) injected by constructor; sender address from report.email.from with a default literal (not quoted).
  confidence: high
  original_line_range:
    start_line: 23
    end_line: 39
    status: exact
  redaction: default sender-address literal; value not reproduced
- id: EV-E-019
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: EmailReportService.sendHealthClaimsCsvReport
  start_line: 75
  end_line: 89
  observation: 'Health-claims email export: count query first; zero UPCs raises IllegalStateException; chunk size defaults to 10000 UPCs.'
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 89
    status: exact
- id: EV-E-020
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: EmailReportService.sendHealthClaimsCsvReport
  start_line: 100
  end_line: 141
  observation: 'Loop on the request thread: per chunk a cursor read from Mongo, CSV build, MimeMessage with attachment, and a synchronous mailSender.send; stops on hasMore false, null cursor, or 1000 parts.
    Messages already sent remain sent if a later chunk fails; no dedupe or resume token.'
  confidence: high
  original_line_range:
    start_line: 100
    end_line: 141
    status: exact
- id: EV-E-021
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/EmailReportService.java
  symbol: EmailReportService.sendNewItemSummaryReport
  start_line: 304
  end_line: 334
  observation: 'New item summary email: Mongo item-overview reads, optional SIMS DB2 query (failure logged and skipped), HTML build, one synchronous mailSender.send to the request-supplied recipient list.
    A literal filter address appears in the first service call (not quoted).'
  confidence: high
  original_line_range:
    start_line: 304
    end_line: 334
    status: exact
  redaction: literal filter address argument; value not reproduced
- id: EV-E-022
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/SecurityConfig.java
  symbol: SecurityConfig.securityFilterChain
  start_line: 15
  end_line: 41
  observation: 'Filter chain: SessionAuthenticationFilter before UsernamePasswordAuthenticationFilter; /item-view and /item-view/** authenticated; /auth/**, /api/**, /management/**, /test and anyRequest
    permitAll; unauthenticated entry point redirects to the absolute path /msp-golden-record/auth/login; CSRF disabled. No formLogin, httpBasic, oauth2, or forwarded-header configuration.'
  confidence: high
  original_line_range:
    start_line: 15
    end_line: 41
    status: exact
- id: EV-E-023
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/security/SessionAuthenticationFilter.java
  symbol: SessionAuthenticationFilter.doFilterInternal
  start_line: 21
  end_line: 49
  observation: 'Runs on every request: request.getSession(false) and, when a session holds a UserProfile under "user", sets a SessionAuthenticationToken with no authorities. Session lookup goes to the configured
    session repository (MongoDB per EV-E-002).'
  confidence: high
  original_line_range:
    start_line: 21
    end_line: 49
    status: exact
- id: EV-E-024
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  symbol: UserAuthenticationService.<init>
  start_line: 22
  end_line: 25
  observation: Uses the golden record MongoTemplate (meitemGoldenrecordMongoTemplate) and a BCryptPasswordEncoder with default strength.
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 25
    status: exact
- id: EV-E-025
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  symbol: UserAuthenticationService.authenticate
  start_line: 27
  end_line: 62
  observation: findOne on userprofiles by username; on success with a legacy plain-text stored password, re-encodes with BCrypt and saves the profile (write during login). Every exception is caught and
    logged and returns Optional.empty(), so a Mongo error presents as a failed login.
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 62
    status: exact
- id: EV-E-026
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  symbol: UserAuthenticationService.registerUser
  start_line: 75
  end_line: 122
  observation: 'Signup: exists() checks on username and email, then save() to userprofiles (check-then-write, two reads and one write, no transaction). Errors are caught and returned as a generic message.'
  confidence: high
  original_line_range:
    start_line: 75
    end_line: 122
    status: exact
- id: EV-E-027
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/UserAuthenticationService.java
  symbol: UserAuthenticationService.passwordMatches
  start_line: 136
  end_line: 148
  observation: BCrypt comparison for $2a/$2b/$2y hashes; otherwise plain-text equality (legacy fallback).
  confidence: high
  original_line_range:
    start_line: 136
    end_line: 148
    status: exact
- id: EV-E-028
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/document/UserProfile.java
  symbol: UserProfile
  start_line: 8
  end_line: 20
  observation: UserProfile is Serializable (serialVersionUID 1) and is stored whole in the HTTP session attribute "user", including the password field; no @Indexed or unique annotation on username or email
    (no index annotations or index creation calls exist in main source).
  confidence: high
  original_line_range:
    start_line: 8
    end_line: 20
    status: exact
- id: EV-E-029
  file: source/src/main/java/com/albertsons/meitem/MeitemGoldenRecStatsApplication.java
  symbol: MeitemGoldenRecStatsApplication
  start_line: 22
  end_line: 34
  observation: '@EnableCaching with no CacheManager bean or spring.cache keys in source: the cache is the framework default in-process cache, per instance, with no TTL or size bound observed. Mongo and
    DataSource auto-configuration are excluded.'
  confidence: high
  original_line_range:
    start_line: 22
    end_line: 34
    status: exact
- id: EV-E-030
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: GoldenItemRecordService.saveRecord
  start_line: 114
  end_line: 117
  observation: 'repository.save(record): insert when id is absent, full replacement when id is present; no version field check.'
  confidence: high
  original_line_range:
    start_line: 114
    end_line: 117
    status: exact
- id: EV-E-031
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: GoldenItemRecordService.updateRecordAttributeByUpc
  start_line: 190
  end_line: 221
  observation: Read latest record by UPC, then updateFirst $set on its _id (adds the path when absent); success is matchedCount > 0, so a repeated identical update succeeds again.
  confidence: high
  original_line_range:
    start_line: 190
    end_line: 221
    status: exact
- id: EV-E-032
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: GoldenItemRecordService.recordAuditEntry
  start_line: 223
  end_line: 251
  observation: Audit insertOne into gr_stats_audit after the update, in a separate non-transactional write; failures are logged at WARN and swallowed. A repeated request writes another audit document.
  confidence: high
  original_line_range:
    start_line: 223
    end_line: 251
    status: exact
- id: EV-E-033
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/GoldenItemRecordService.java
  symbol: GoldenItemRecordService.deleteRecord
  start_line: 1179
  end_line: 1187
  observation: existsById then deleteById; a second delete returns false (handler maps it to 404).
  confidence: high
  original_line_range:
    start_line: 1179
    end_line: 1187
    status: exact
- id: EV-E-034
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.updateOdsData
  start_line: 233
  end_line: 275
  observation: 'ODS update: $set of request fields with updateFirst on the MEITEM source database collection named by the caller; success needs modifiedCount > 0, so a repeated identical request returns
    500 "Failed to update document"; per-field audit inserts follow; catch(Exception) returns 500 with the message.'
  confidence: high
  original_line_range:
    start_line: 233
    end_line: 275
    status: exact
- id: EV-E-035
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.recordOdsAuditEntry
  start_line: 313
  end_line: 335
  observation: Audit insertOne into ods_stats_audit on the golden record database (a different database from the updated document); errors logged and swallowed.
  confidence: high
  original_line_range:
    start_line: 313
    end_line: 335
    status: exact
- id: EV-E-036
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/ODSRecordService.java
  symbol: ODSRecordService.findMappedOdsDataByUpcAndItemId
  start_line: 68
  end_line: 95
  observation: ODS data is read from MongoDB collections in the MEITEM source database (meitemDevMongoTemplate), not over HTTP. Each call creates a new ForkJoinPool (up to 8 threads), runs a parallelStream
    of per-collection findOne, waits with an unbounded get(), and shuts the pool down.
  confidence: high
  original_line_range:
    start_line: 68
    end_line: 95
    status: exact
- id: EV-E-037
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/DivisionExpansionService.java
  symbol: DivisionExpansionService.findDivisionExpansions
  start_line: 55
  end_line: 68
  observation: Optional SIMS DB2 JdbcTemplate; absent bean raises IllegalStateException (handlers map to 503); queryForList runs on the request thread with no query timeout set in this method.
  confidence: high
  original_line_range:
    start_line: 55
    end_line: 68
    status: exact
- id: EV-E-038
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: KafkaMessageCountService.getMessageCountForTimeRange
  start_line: 530
  end_line: 554
  observation: 'Kafka message-count endpoint path: AdminClient describeTopics and listOffsets on the request thread, each bounded by get(30, SECONDS).'
  confidence: high
  original_line_range:
    start_line: 530
    end_line: 554
    status: exact
- id: EV-E-039
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/service/KafkaMessageCountService.java
  symbol: KafkaMessageCountService.findItemMessagesFromKafkaLast7Days
  start_line: 451
  end_line: 458
  observation: 'Debug endpoint path: a new KafkaConsumer is created per HTTP request (try-with-resources) and polls the topic on the request thread.'
  confidence: high
  original_line_range:
    start_line: 451
    end_line: 458
    status: exact
- id: EV-E-040
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/config/OpenApiConfig.java
  symbol: OpenApiConfig.customOpenAPI
  start_line: 18
  end_line: 42
  observation: OpenAPI document metadata lists three server URLs (local, an api.dev host, an api.prod host) under the /msp-golden-record path. These are documentation strings only; no code routes through
    them.
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 42
    status: exact
- id: EV-E-041
  file: source/build.gradle
  symbol: dependencies
  start_line: 45
  end_line: 53
  observation: spring-boot-starter-mail and spring-boot-starter-web are declared; no spring-retry, resilience4j, httpclient5, jetty-client, okhttp, or openfeign declaration exists in build.gradle.
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 53
    status: exact
- id: EV-E-042
  file: source/build.gradle
  symbol: dependencies
  start_line: 73
  end_line: 74
  observation: microsoft-graph 5.+ and azure-identity 1.+ are declared with dynamic versions; no GraphServiceClient, credential, or com.azure usage exists in Java source (scan). azure-identity transitively
    brings reactor-netty-http (cached POM chain), which affects RestClient request-factory selection.
  confidence: high
  original_line_range:
    start_line: 73
    end_line: 74
    status: exact
- id: EV-E-043
  file: source/build.gradle
  symbol: dependencies (test)
  start_line: 76
  end_line: 83
  observation: 'Test dependencies: embedded Mongo (flapdoodle 4.21.0), spring-boot-starter-test, JUnit Jupiter api and engine, spring-security-test, mockito-inline 2.13.0 and 3.12.4 (two versions), JUnit
    4.12. No WireMock, MockWebServer, GreenMail, Testcontainers, or Toxiproxy.'
  confidence: high
  original_line_range:
    start_line: 76
    end_line: 83
    status: exact
- id: EV-E-044
  file: source/build.gradle
  symbol: jacocoTestReport
  start_line: 86
  end_line: 102
  observation: JaCoCo report excludes all classes under com/albertsons/meitem/goldenrecord/** from coverage.
  confidence: high
  original_line_range:
    start_line: 86
    end_line: 102
    status: exact
- id: EV-E-045
  file: source/build.gradle
  symbol: sonarqube
  start_line: 108
  end_line: 120
  observation: Sonar excludes all **/*.java from analysis and test analysis and excludes the goldenrecord package from coverage.
  confidence: high
  original_line_range:
    start_line: 108
    end_line: 120
    status: exact
- id: EV-E-046
  file: source/build.gradle
  symbol: test
  start_line: 122
  end_line: 124
  observation: Gradle test task uses the JUnit Platform; no test filtering, retries, or timeouts configured.
  confidence: high
  original_line_range:
    start_line: 122
    end_line: 124
    status: exact
- id: EV-E-047
  file: source/src/test/resources/application-test.yml
  symbol: application-test.yml mongodb
  start_line: 1
  end_line: 11
  observation: 'Test resource keys: logging.level.root, mongodb.urlPrefix/name/host/username/password, mongo-collection. Values are literals, including a credential on the password line (not reproduced).
    These keys do not match the production prefixes meitemgoldenrecord.mongodb and meitemdev.mongodb.'
  confidence: high
  original_line_range:
    start_line: 1
    end_line: 11
    status: exact
  redaction: literal credential on the mongodb.password line; value not reproduced
- id: EV-E-048
  file: source/src/test/resources/application-test.yml
  symbol: application-test.yml partner and blob keys
  start_line: 66
  end_line: 79
  observation: Test resource keys partner-domain-service-host, ENV_PROFILES_ACTIVE, subscription-key.authorized-users, userReportAzureBlobConnectionString, userReportAzureBlobContainerName, userReportAzureBlobFolderName,
    sasToken, user.report.cron, user.report.minutesToBackTrace. None is read by production code (scan); connection-string and token lines hold literal values (not reproduced).
  confidence: high
  original_line_range:
    start_line: 66
    end_line: 79
    status: exact
  redaction: literal connection string and token values; not reproduced
- id: EV-E-049
  file: source/src/test/resources/application-test.yml
  symbol: application-test.yml kafka
  start_line: 81
  end_line: 110
  observation: Test resource kafka.* keys (producer bootstrap, backoff, group, poll, session, heartbeat, request timeout, consumer username/password, security protocol/mechanism) do not match the production
    kafka.connection.* prefix; the consumer password line holds a literal (not reproduced).
  confidence: high
  original_line_range:
    start_line: 81
    end_line: 110
    status: exact
  redaction: literal credential on the kafka.consumer.password line; value not reproduced
- id: EV-E-050
  file: source/src/test/resources/application-test.yml
  symbol: application-test.yml app and embedded mongo
  start_line: 112
  end_line: 122
  observation: Test resource keys app.msp-userprofile.* and de.flapdoodle.mongodb.embedded.version. No spring.mail, goldenrecord.publish, or eg.auth key exists in the test resource.
  confidence: high
  original_line_range:
    start_line: 112
    end_line: 122
    status: exact
- id: EV-E-051
  file: source/create_test_user.py
  symbol: create_test_user.py constants
  start_line: 10
  end_line: 16
  observation: Standalone Python helper (not part of the Gradle build) with hard-coded MongoDB user, password, host, and database literals assembled into a mongodb+srv URI (values not reproduced).
  confidence: high
  original_line_range:
    start_line: 10
    end_line: 16
    status: exact
  redaction: hard-coded MongoDB credentials and host; values not reproduced
- id: EV-E-052
  file: source/create_test_user.py
  symbol: create_test_user
  start_line: 18
  end_line: 69
  observation: The helper inserts test user documents into userprofiles with plain-text passwords, which the application accepts through the legacy plain-text fallback (EV-E-027).
  confidence: high
  original_line_range:
    start_line: 18
    end_line: 69
    status: exact
  redaction: test user passwords; values not reproduced
- id: EV-E-053
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/TestController.java
  symbol: TestController.test
  start_line: 6
  end_line: 13
  observation: Production class TestController (not a test) maps GET /test returning a fixed string; SecurityConfig permits /test explicitly.
  confidence: high
  original_line_range:
    start_line: 6
    end_line: 13
    status: exact
- id: EV-E-054
  file: source/.github/workflows/build-on-commit.yml
  symbol: on.push.paths
  start_line: 13
  end_line: 13
  observation: 'Disabled-domain CI workflow (presence only): a path filter entry names apim/**. No apim directory exists under source/ (os.walk).'
  confidence: high
  original_line_range:
    start_line: 13
    end_line: 13
    status: exact
- id: EV-E-055
  file: application-context/application-architecture-context.yml
  symbol: architecture_context.metadata.description
  start_line: 19
  end_line: 30
  observation: 'Approved context (not repository evidence): proxies publish requests to the remote GoldenRecord publish API, optionally queries IBM DB2 (SIMS), and sends email reports over SMTP.'
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 30
    status: exact
  evidence_origin: approved_application_architecture_context
- id: EV-E-056
  file: application-context/application-architecture-context.yml
  symbol: architecture_context.external_side_effects
  start_line: 312
  end_line: 314
  observation: 'Approved context (not repository evidence): external_side_effects present unknown, types empty.'
  confidence: high
  original_line_range:
    start_line: 312
    end_line: 314
    status: exact
  evidence_origin: approved_application_architecture_context
- id: EV-E-057
  file: application-context/application-architecture-context.yml
  symbol: architecture_context.shared_service_assessment_scope.services.apim
  start_line: 230
  end_line: 237
  observation: 'Approved context (not repository evidence): apim and appgateway-glb assessment_scope out_of_scope with rationale "No production client, configuration, or deployment evidence found in repository
    source."'
  confidence: high
  original_line_range:
    start_line: 230
    end_line: 237
    status: exact
  evidence_origin: approved_application_architecture_context
- id: EV-E-058
  file: application-context/application-architecture-context.yml
  symbol: architecture_context.platform_capability_expectations
  start_line: 305
  end_line: 310
  observation: 'Approved context (not repository evidence): apim not_expected and appgateway-glb not_expected in platform capability expectations.'
  confidence: high
  original_line_range:
    start_line: 305
    end_line: 310
    status: exact
  evidence_origin: approved_application_architecture_context
- id: EV-E-101
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: AuthenticationController.showLoginPage
  start_line: 27
  end_line: 34
  observation: GET /auth/login handled by AuthenticationController.showLoginPage; read-only
  confidence: high
  original_line_range:
    start_line: 27
    end_line: 34
    status: exact
- id: EV-E-102
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: AuthenticationController.handleLogin
  start_line: 36
  end_line: 65
  observation: 'POST /auth/login handled by AuthenticationController.handleLogin; state change: writes session attributes (user, username, fullName, role); may re-save the user profile with a BCrypt hash
    (EV-E-025)'
  confidence: high
  original_line_range:
    start_line: 36
    end_line: 65
    status: exact
- id: EV-E-103
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: AuthenticationController.handleSignup
  start_line: 67
  end_line: 92
  observation: 'POST /auth/signup handled by AuthenticationController.handleSignup; state change: inserts a user profile (EV-E-026)'
  confidence: high
  original_line_range:
    start_line: 67
    end_line: 92
    status: exact
- id: EV-E-104
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/AuthenticationController.java
  symbol: AuthenticationController.logout
  start_line: 94
  end_line: 98
  observation: 'GET /auth/logout handled by AuthenticationController.logout; state change: session.invalidate() (deletes the session record)'
  confidence: high
  original_line_range:
    start_line: 94
    end_line: 98
    status: exact
- id: EV-E-105
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DataCompareController.java
  symbol: DataCompareController.compareNutritionInfo
  start_line: 19
  end_line: 26
  observation: GET /api/v1/data-compare/nutritionInfo handled by DataCompareController.compareNutritionInfo; read-only
  confidence: high
  original_line_range:
    start_line: 19
    end_line: 26
    status: exact
- id: EV-E-106
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DivisionExpansionController.java
  symbol: DivisionExpansionController.getStatus
  start_line: 28
  end_line: 36
  observation: GET /api/v1/division-expansion/status handled by DivisionExpansionController.getStatus; read-only
  confidence: high
  original_line_range:
    start_line: 28
    end_line: 36
    status: exact
- id: EV-E-107
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/DivisionExpansionController.java
  symbol: DivisionExpansionController.getDivisionExpansions
  start_line: 38
  end_line: 59
  observation: GET /api/v1/division-expansion handled by DivisionExpansionController.getDivisionExpansions; read-only
  confidence: high
  original_line_range:
    start_line: 38
    end_line: 59
    status: exact
- id: EV-E-108
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  symbol: EmailReportController.sendNewItemSummaryReport
  start_line: 25
  end_line: 57
  observation: 'POST /api/v1/reports/new-item-summary/send handled by EmailReportController.sendNewItemSummaryReport; state change: sends one SMTP email (external side effect SE-E-003)'
  confidence: high
  original_line_range:
    start_line: 25
    end_line: 57
    status: exact
- id: EV-E-109
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/EmailReportController.java
  symbol: EmailReportController.sendHealthClaimsCsv
  start_line: 59
  end_line: 98
  observation: 'POST /api/v1/reports/health-claims-csv/send handled by EmailReportController.sendHealthClaimsCsv; state change: sends one SMTP email per chunk, up to 1000 (external side effect SE-E-004)'
  confidence: high
  original_line_range:
    start_line: 59
    end_line: 98
    status: exact
- id: EV-E-110
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getAllRecords
  start_line: 77
  end_line: 87
  observation: GET /api/v1/golden-records handled by GoldenItemRecordController.getAllRecords; read-only
  confidence: high
  original_line_range:
    start_line: 77
    end_line: 87
    status: exact
- id: EV-E-111
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getRecordById
  start_line: 92
  end_line: 107
  observation: GET /api/v1/golden-records/{id} handled by GoldenItemRecordController.getRecordById; read-only
  confidence: high
  original_line_range:
    start_line: 92
    end_line: 107
    status: exact
- id: EV-E-112
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getRecordByUpc
  start_line: 112
  end_line: 127
  observation: GET /api/v1/golden-records/upc/{upc} handled by GoldenItemRecordController.getRecordByUpc; read-only
  confidence: high
  original_line_range:
    start_line: 112
    end_line: 127
    status: exact
- id: EV-E-113
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getSmicGroups
  start_line: 132
  end_line: 187
  observation: GET /api/v1/golden-records/smic-groups handled by GoldenItemRecordController.getSmicGroups; read-only
  confidence: high
  original_line_range:
    start_line: 132
    end_line: 187
    status: exact
- id: EV-E-114
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getCombinedDataByUpc
  start_line: 192
  end_line: 209
  observation: GET /api/v1/golden-records/combined/upc/{upc} handled by GoldenItemRecordController.getCombinedDataByUpc; read-only (range covers the mapping annotation through the cited statement; the method
    ends at line 262)
  confidence: high
  original_line_range:
    start_line: 192
    end_line: 209
    status: exact
- id: EV-E-115
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getOdsDataByUpc
  start_line: 267
  end_line: 288
  observation: GET /api/v1/golden-records/ods/upc/{upc} handled by GoldenItemRecordController.getOdsDataByUpc; read-only
  confidence: high
  original_line_range:
    start_line: 267
    end_line: 288
    status: exact
- id: EV-E-116
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getGrOdsMappingPaths
  start_line: 293
  end_line: 309
  observation: GET /api/v1/golden-records/mapping/gr-ods-paths handled by GoldenItemRecordController.getGrOdsMappingPaths; read-only
  confidence: high
  original_line_range:
    start_line: 293
    end_line: 309
    status: exact
- id: EV-E-117
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getUniqueMspGoldenRecordAttributesByGroupCategory
  start_line: 314
  end_line: 369
  observation: GET /api/v1/golden-records/mapping/unique-msp-goldenrecord-attributes handled by GoldenItemRecordController.getUniqueMspGoldenRecordAttributesByGroupCategory; read-only (range covers the
    mapping annotation through the cited statement; the method ends at line 411)
  confidence: high
  original_line_range:
    start_line: 314
    end_line: 369
    status: exact
- id: EV-E-118
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getAllRecordsByUpc
  start_line: 716
  end_line: 725
  observation: GET /api/v1/golden-records/upc-all/{upc} handled by GoldenItemRecordController.getAllRecordsByUpc; read-only
  confidence: high
  original_line_range:
    start_line: 716
    end_line: 725
    status: exact
- id: EV-E-119
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getRecordByItemId
  start_line: 730
  end_line: 744
  observation: GET /api/v1/golden-records/item/{itemId} handled by GoldenItemRecordController.getRecordByItemId; read-only
  confidence: high
  original_line_range:
    start_line: 730
    end_line: 744
    status: exact
- id: EV-E-120
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.getAllRecordsByItemId
  start_line: 749
  end_line: 758
  observation: GET /api/v1/golden-records/item-all/{itemId} handled by GoldenItemRecordController.getAllRecordsByItemId; read-only
  confidence: high
  original_line_range:
    start_line: 749
    end_line: 758
    status: exact
- id: EV-E-121
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.createRecord
  start_line: 763
  end_line: 773
  observation: 'POST /api/v1/golden-records handled by GoldenItemRecordController.createRecord; state change: inserts or replaces a golden item record (repository.save, EV-E-030)'
  confidence: high
  original_line_range:
    start_line: 763
    end_line: 773
    status: exact
- id: EV-E-122
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecord
  start_line: 778
  end_line: 795
  observation: 'PUT /api/v1/golden-records/{id} handled by GoldenItemRecordController.updateRecord; state change: full document replacement after findById (EV-E-030)'
  confidence: high
  original_line_range:
    start_line: 778
    end_line: 795
    status: exact
- id: EV-E-123
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecordAttribute
  start_line: 800
  end_line: 829
  observation: 'PATCH /api/v1/golden-records/{id}/attribute handled by GoldenItemRecordController.updateRecordAttribute; state change: updateFirst $set on the golden item record, then an audit insert into
    gr_stats_audit with source api/id/attribute (EV-E-031, EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 800
    end_line: 829
    status: exact
- id: EV-E-124
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecordAttributes
  start_line: 834
  end_line: 860
  observation: 'PATCH /api/v1/golden-records/{id}/attributes handled by GoldenItemRecordController.updateRecordAttributes; state change: updateFirst $set on the golden item record, then an audit insert
    into gr_stats_audit with source api/id/attributes (EV-E-031, EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 834
    end_line: 860
    status: exact
- id: EV-E-125
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecordAttributeByUpc
  start_line: 865
  end_line: 894
  observation: 'PATCH /api/v1/golden-records/upc/{upc}/attribute handled by GoldenItemRecordController.updateRecordAttributeByUpc; state change: updateFirst $set on the golden item record, then an audit
    insert into gr_stats_audit with source api/upc/attribute (EV-E-031, EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 865
    end_line: 894
    status: exact
- id: EV-E-126
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.updateRecordAttributeByItemId
  start_line: 899
  end_line: 928
  observation: 'PATCH /api/v1/golden-records/item/{itemId}/attribute handled by GoldenItemRecordController.updateRecordAttributeByItemId; state change: updateFirst $set on the golden item record, then an
    audit insert into gr_stats_audit with source api/item/attribute (EV-E-031, EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 899
    end_line: 928
    status: exact
- id: EV-E-127
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.deleteRecord
  start_line: 933
  end_line: 947
  observation: 'DELETE /api/v1/golden-records/{id} handled by GoldenItemRecordController.deleteRecord; state change: deletes a golden item record (EV-E-033)'
  confidence: high
  original_line_range:
    start_line: 933
    end_line: 947
    status: exact
- id: EV-E-128
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordController.java
  symbol: GoldenItemRecordController.health
  start_line: 988
  end_line: 997
  observation: GET /api/v1/golden-records/health handled by GoldenItemRecordController.health; read-only
  confidence: high
  original_line_range:
    start_line: 988
    end_line: 997
    status: exact
- id: EV-E-129
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordViewController.java
  symbol: GoldenItemRecordViewController.viewByUpc
  start_line: 38
  end_line: 86
  observation: 'GET /item-view handled by GoldenItemRecordViewController.viewByUpc; state change: removes the one-time session attribute message (range covers the mapping annotation through the cited statement;
    the method ends at line 115)'
  confidence: high
  original_line_range:
    start_line: 38
    end_line: 86
    status: exact
- id: EV-E-130
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenItemRecordViewController.java
  symbol: GoldenItemRecordViewController.updateAttributeByUpc
  start_line: 117
  end_line: 161
  observation: 'POST /item-view/update handled by GoldenItemRecordViewController.updateAttributeByUpc; state change: updateFirst $set then audit insert with source item-view/add or item-view/update (EV-E-031,
    EV-E-032)'
  confidence: high
  original_line_range:
    start_line: 117
    end_line: 161
    status: exact
- id: EV-E-131
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenRecordStatisticsController.java
  symbol: GoldenRecordStatisticsController.getStats
  start_line: 33
  end_line: 65
  observation: GET /api/v1/gr-stats handled by GoldenRecordStatisticsController.getStats; read-only
  confidence: high
  original_line_range:
    start_line: 33
    end_line: 65
    status: exact
- id: EV-E-132
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/GoldenRecordStatisticsController.java
  symbol: GoldenRecordStatisticsController.getGroupStats
  start_line: 67
  end_line: 92
  observation: GET /api/v1/gr-stats/groups handled by GoldenRecordStatisticsController.getGroupStats; read-only
  confidence: high
  original_line_range:
    start_line: 67
    end_line: 92
    status: exact
- id: EV-E-133
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getByUpc
  start_line: 45
  end_line: 70
  observation: GET /api/v1/item-overview/upc/{upc} handled by ItemOverviewController.getByUpc; read-only
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 70
    status: exact
- id: EV-E-134
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getByItemId
  start_line: 72
  end_line: 97
  observation: GET /api/v1/item-overview/item/{itemId} handled by ItemOverviewController.getByItemId; read-only
  confidence: high
  original_line_range:
    start_line: 72
    end_line: 97
    status: exact
- id: EV-E-135
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getCount
  start_line: 99
  end_line: 113
  observation: GET /api/v1/item-overview/count handled by ItemOverviewController.getCount; read-only
  confidence: high
  original_line_range:
    start_line: 99
    end_line: 113
    status: exact
- id: EV-E-136
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getOriginatorSourceStats
  start_line: 115
  end_line: 136
  observation: GET /api/v1/item-overview/originator-source-stats handled by ItemOverviewController.getOriginatorSourceStats; read-only
  confidence: high
  original_line_range:
    start_line: 115
    end_line: 136
    status: exact
- id: EV-E-137
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNavigationTypeStats
  start_line: 138
  end_line: 157
  observation: GET /api/v1/item-overview/navigation-type-stats handled by ItemOverviewController.getNavigationTypeStats; read-only
  confidence: high
  original_line_range:
    start_line: 138
    end_line: 157
    status: exact
- id: EV-E-138
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getSimsNewItemStats
  start_line: 159
  end_line: 182
  observation: GET /api/v1/item-overview/sims-new-item-stats handled by ItemOverviewController.getSimsNewItemStats; read-only
  confidence: high
  original_line_range:
    start_line: 159
    end_line: 182
    status: exact
- id: EV-E-139
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getSimsNewItemStatsSummary
  start_line: 184
  end_line: 199
  observation: GET /api/v1/item-overview/sims-new-item-stats-summary handled by ItemOverviewController.getSimsNewItemStatsSummary; read-only
  confidence: high
  original_line_range:
    start_line: 184
    end_line: 199
    status: exact
- id: EV-E-140
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getMspNewItemStats
  start_line: 201
  end_line: 226
  observation: GET /api/v1/item-overview/msp-new-item-stats handled by ItemOverviewController.getMspNewItemStats; read-only
  confidence: high
  original_line_range:
    start_line: 201
    end_line: 226
    status: exact
- id: EV-E-141
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getMspNewItemStatsSummary
  start_line: 228
  end_line: 245
  observation: GET /api/v1/item-overview/msp-new-item-stats-summary handled by ItemOverviewController.getMspNewItemStatsSummary; read-only
  confidence: high
  original_line_range:
    start_line: 228
    end_line: 245
    status: exact
- id: EV-E-142
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNewItemCreation
  start_line: 247
  end_line: 273
  observation: GET /api/v1/item-overview/new-item-creation handled by ItemOverviewController.getNewItemCreation; read-only
  confidence: high
  original_line_range:
    start_line: 247
    end_line: 273
    status: exact
- id: EV-E-143
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNewItemCreationSummary
  start_line: 275
  end_line: 293
  observation: GET /api/v1/item-overview/new-item-creation-summary handled by ItemOverviewController.getNewItemCreationSummary; read-only
  confidence: high
  original_line_range:
    start_line: 275
    end_line: 293
    status: exact
- id: EV-E-144
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getLastUpdatedCategoryStats
  start_line: 295
  end_line: 310
  observation: GET /api/v1/item-overview/last-updated-category-stats handled by ItemOverviewController.getLastUpdatedCategoryStats; read-only
  confidence: high
  original_line_range:
    start_line: 295
    end_line: 310
    status: exact
- id: EV-E-145
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNutritionFactsStats
  start_line: 312
  end_line: 332
  observation: GET /api/v1/item-overview/nutrition-facts-stats handled by ItemOverviewController.getNutritionFactsStats; read-only
  confidence: high
  original_line_range:
    start_line: 312
    end_line: 332
    status: exact
- id: EV-E-146
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getNutritionFactsCategoryStats
  start_line: 334
  end_line: 352
  observation: GET /api/v1/item-overview/nutrition-facts-category-stats handled by ItemOverviewController.getNutritionFactsCategoryStats; read-only
  confidence: high
  original_line_range:
    start_line: 334
    end_line: 352
    status: exact
- id: EV-E-147
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsStats
  start_line: 354
  end_line: 374
  observation: GET /api/v1/item-overview/health-claims-stats handled by ItemOverviewController.getHealthClaimsStats; read-only
  confidence: high
  original_line_range:
    start_line: 354
    end_line: 374
    status: exact
- id: EV-E-148
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsCount
  start_line: 376
  end_line: 390
  observation: GET /api/v1/item-overview/health-claims-count handled by ItemOverviewController.getHealthClaimsCount; read-only
  confidence: high
  original_line_range:
    start_line: 376
    end_line: 390
    status: exact
- id: EV-E-149
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsCountEstimate
  start_line: 392
  end_line: 408
  observation: GET /api/v1/item-overview/health-claims-count-estimate handled by ItemOverviewController.getHealthClaimsCountEstimate; read-only
  confidence: high
  original_line_range:
    start_line: 392
    end_line: 408
    status: exact
- id: EV-E-150
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsGroupCodes
  start_line: 410
  end_line: 425
  observation: GET /api/v1/item-overview/health-claims-group-codes handled by ItemOverviewController.getHealthClaimsGroupCodes; read-only
  confidence: high
  original_line_range:
    start_line: 410
    end_line: 425
    status: exact
- id: EV-E-151
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsDiffCount
  start_line: 427
  end_line: 442
  observation: 'GET /api/v1/item-overview/health-claims-diff-count handled by ItemOverviewController.getHealthClaimsDiffCount; state change: none (in-process result cache)'
  confidence: high
  original_line_range:
    start_line: 427
    end_line: 442
    status: exact
- id: EV-E-152
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsStatsDiffOnly
  start_line: 444
  end_line: 461
  observation: 'GET /api/v1/item-overview/health-claims-stats-diff-only handled by ItemOverviewController.getHealthClaimsStatsDiffOnly; state change: none (in-process result cache)'
  confidence: high
  original_line_range:
    start_line: 444
    end_line: 461
    status: exact
- id: EV-E-153
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsStatsNoRankOnly
  start_line: 463
  end_line: 480
  observation: 'GET /api/v1/item-overview/health-claims-stats-norank-only handled by ItemOverviewController.getHealthClaimsStatsNoRankOnly; state change: none (in-process result cache)'
  confidence: high
  original_line_range:
    start_line: 463
    end_line: 480
    status: exact
- id: EV-E-154
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsStatsNotInGrOnly
  start_line: 482
  end_line: 499
  observation: 'GET /api/v1/item-overview/health-claims-stats-notingr-only handled by ItemOverviewController.getHealthClaimsStatsNotInGrOnly; state change: none (in-process result cache)'
  confidence: high
  original_line_range:
    start_line: 482
    end_line: 499
    status: exact
- id: EV-E-155
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getOdsHealthClaims
  start_line: 501
  end_line: 516
  observation: GET /api/v1/item-overview/ods-health-claims handled by ItemOverviewController.getOdsHealthClaims; read-only
  confidence: high
  original_line_range:
    start_line: 501
    end_line: 516
    status: exact
- id: EV-E-156
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsSources
  start_line: 518
  end_line: 533
  observation: GET /api/v1/item-overview/health-claims-sources handled by ItemOverviewController.getHealthClaimsSources; read-only
  confidence: high
  original_line_range:
    start_line: 518
    end_line: 533
    status: exact
- id: EV-E-157
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getHealthClaimsCsvChunk
  start_line: 535
  end_line: 567
  observation: GET /api/v1/item-overview/health-claims-csv-chunk handled by ItemOverviewController.getHealthClaimsCsvChunk; read-only
  confidence: high
  original_line_range:
    start_line: 535
    end_line: 567
    status: exact
- id: EV-E-158
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/ItemOverviewController.java
  symbol: ItemOverviewController.getAll
  start_line: 569
  end_line: 585
  observation: GET /api/v1/item-overview/all handled by ItemOverviewController.getAll; read-only
  confidence: high
  original_line_range:
    start_line: 569
    end_line: 585
    status: exact
- id: EV-E-159
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getMessageCount
  start_line: 39
  end_line: 80
  observation: GET /api/v1/kafka/message-count handled by KafkaController.getMessageCount; read-only
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 80
    status: exact
- id: EV-E-160
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getImageChangeCount24Hours
  start_line: 82
  end_line: 112
  observation: GET /api/v1/kafka/image-change-count-24h handled by KafkaController.getImageChangeCount24Hours; read-only
  confidence: high
  original_line_range:
    start_line: 82
    end_line: 112
    status: exact
- id: EV-E-161
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getImageChangeCount7Days
  start_line: 114
  end_line: 144
  observation: GET /api/v1/kafka/image-change-count-7d handled by KafkaController.getImageChangeCount7Days; read-only
  confidence: high
  original_line_range:
    start_line: 114
    end_line: 144
    status: exact
- id: EV-E-162
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getImageChangeItems7Days
  start_line: 146
  end_line: 186
  observation: GET /api/v1/kafka/image-change-items-7d handled by KafkaController.getImageChangeItems7Days; read-only
  confidence: high
  original_line_range:
    start_line: 146
    end_line: 186
    status: exact
- id: EV-E-163
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/KafkaController.java
  symbol: KafkaController.getDebugImageChangeItemMessages
  start_line: 188
  end_line: 222
  observation: GET /api/v1/kafka/debug/image-change-item-messages handled by KafkaController.getDebugImageChangeItemMessages; read-only
  confidence: high
  original_line_range:
    start_line: 188
    end_line: 222
    status: exact
- id: EV-E-164
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/LegacyEgEnrichedAttributesController.java
  symbol: LegacyEgEnrichedAttributesController.loadFromLegacyEg
  start_line: 39
  end_line: 74
  observation: 'POST /api/v1/enriched-attributes/legacy-eg handled by LegacyEgEnrichedAttributesController.loadFromLegacyEg; state change: triggers a downstream enriched-attributes load (external side effect
    SE-E-002)'
  confidence: high
  original_line_range:
    start_line: 39
    end_line: 74
    status: exact
- id: EV-E-165
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/LegacyEgEnrichedAttributesController.java
  symbol: LegacyEgEnrichedAttributesController.getConfig
  start_line: 78
  end_line: 87
  observation: GET /api/v1/enriched-attributes/config handled by LegacyEgEnrichedAttributesController.getConfig; read-only
  confidence: high
  original_line_range:
    start_line: 78
    end_line: 87
    status: exact
- id: EV-E-166
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java
  symbol: MeitemDevMetadataController.listCollections
  start_line: 30
  end_line: 41
  observation: GET /api/v1/meitem-dev/collections handled by MeitemDevMetadataController.listCollections; read-only
  confidence: high
  original_line_range:
    start_line: 30
    end_line: 41
    status: exact
- id: EV-E-167
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MeitemDevMetadataController.java
  symbol: MeitemDevMetadataController.getSampleFields
  start_line: 43
  end_line: 73
  observation: GET /api/v1/meitem-dev/collections/{collection}/sample-fields handled by MeitemDevMetadataController.getSampleFields; read-only
  confidence: high
  original_line_range:
    start_line: 43
    end_line: 73
    status: exact
- id: EV-E-168
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.searchMspOdsData
  start_line: 51
  end_line: 110
  observation: GET /api/v1/ods-attributes/search, /api/v1/msp-ods/search handled by MspOdsAttributesController.searchMspOdsData; read-only
  confidence: high
  original_line_range:
    start_line: 51
    end_line: 110
    status: exact
- id: EV-E-169
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.getAvailableCollections
  start_line: 115
  end_line: 133
  observation: GET /api/v1/ods-attributes/collections, /api/v1/msp-ods/collections handled by MspOdsAttributesController.getAvailableCollections; read-only
  confidence: high
  original_line_range:
    start_line: 115
    end_line: 133
    status: exact
- id: EV-E-170
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/MspOdsAttributesController.java
  symbol: MspOdsAttributesController.updateOdsData
  start_line: 139
  end_line: 162
  observation: 'POST /api/v1/ods-attributes/update, /api/v1/msp-ods/update handled by MspOdsAttributesController.updateOdsData; state change: updateFirst $set on an ODS document plus audit inserts into
    ods_stats_audit (EV-E-034, EV-E-035) (range covers the mapping annotation through the cited statement; the method ends at line 276)'
  confidence: high
  original_line_range:
    start_line: 139
    end_line: 162
    status: exact
- id: EV-E-171
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/PublishGoldenRecordController.java
  symbol: PublishGoldenRecordController.publish
  start_line: 45
  end_line: 75
  observation: 'POST /api/v1/publish handled by PublishGoldenRecordController.publish; state change: triggers a remote publish of golden records to the Kafka topics named in the request (external side effect
    SE-E-001)'
  confidence: high
  original_line_range:
    start_line: 45
    end_line: 75
    status: exact
- id: EV-E-172
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/PublishGoldenRecordController.java
  symbol: PublishGoldenRecordController.getConfig
  start_line: 79
  end_line: 88
  observation: GET /api/v1/publish/config handled by PublishGoldenRecordController.getConfig; read-only
  confidence: high
  original_line_range:
    start_line: 79
    end_line: 88
    status: exact
- id: EV-E-173
  file: source/src/main/java/com/albertsons/meitem/goldenrecord/controller/TestController.java
  symbol: TestController.test
  start_line: 9
  end_line: 12
  observation: GET /test handled by TestController.test; read-only
  confidence: high
  original_line_range:
    start_line: 9
    end_line: 12
    status: exact
```

## Evidence Gaps

```yaml
evidence_gaps_E:
- id: EG-E-001
  topic: endpoint resolution
  gap: Deployed values of GOLDENRECORD_PUBLISH_BASE_URL, EG_TOKEN_GENERATION_URL, and MAIL_SMTP_HOST per environment and region are not in enabled scope; the repository default for the publish base URL
    names a development westus host.
  needed_from: deployment configuration owner
  related:
  - UA-E-001
  - UA-E-002
  - UA-E-003
- id: EG-E-002
  topic: remote publish idempotency
  gap: Whether the remote /v5/publishGoldenRecord and /v1/enrichedAttributes/from-Legacy-EG operations deduplicate repeated requests is defined in another repository.
  needed_from: GoldenRecord service owner
  related:
  - SE-E-001
  - SE-E-002
- id: EG-E-003
  topic: inbound topology
  gap: The ingress path in front of /msp-golden-record (Istio ingress, App Gateway, APIM, or other) and its forwarded-header behavior are external; the OpenAPI api.dev and api.prod hosts are documentation
    strings only.
  needed_from: platform team
  related:
  - EV-E-040
- id: EG-E-004
  topic: runtime classpath
  gap: The resolved versions of azure-identity 1.+ and microsoft-graph 5.+ (and therefore the presence of reactor-netty-http) are not computed without a build; the effective RestClient request factory depends
    on it.
  needed_from: build owner (dependency resolution report)
  related:
  - UNC-E-001
  - CL-E-001
- id: EG-E-005
  topic: SMTP relay behavior
  gap: Relay acceptance limits, attachment size limits, and regional relay availability are external.
  needed_from: messaging platform owner
  related:
  - OD-E-004
- id: EG-E-006
  topic: EG token endpoint
  gap: Token lifetime, rate limits, and the token response field set (expires_on or expires_in) are external.
  needed_from: Legacy EG identity owner
  related:
  - OD-E-002
```

## Uncertainties

```yaml
uncertainties_E:
- id: UNC-E-001
  item: effective RestClient request factory and timeouts
  detail: Expected ReactorClientHttpRequestFactory (10 s response timeout, Reactor Netty connect default) when reactor-netty-http resolves through azure-identity; JdkClientHttpRequestFactory (no connect
    or read timeout) otherwise. Dynamic versions were not resolved.
  evidence_refs:
  - EV-E-010
  - EV-E-042
  confidence: medium
- id: UNC-E-002
  item: Reactor Netty connect timeout and pool defaults
  detail: The 30 s connect timeout and the global connection provider limits are documented Reactor Netty defaults; they were not read from bytecode in this run.
  evidence_refs:
  - EV-E-010
  confidence: medium
- id: UNC-E-003
  item: Spring Session repository wiring
  detail: spring.session.store-type is not a Spring Boot 3.x binding; session repository selection is by classpath (spring-session-data-mongodb) and the @Primary golden record MongoTemplate. Not runtime-verified
    here; topic C owns.
  evidence_refs:
  - EV-E-002
  confidence: medium
- id: UNC-E-004
  item: property-defined Spring Security user reachability
  detail: With a custom SecurityFilterChain and no formLogin or httpBasic, no path authenticates with spring.security.user; inferred from EV-E-022, not runtime-verified.
  evidence_refs:
  - EV-E-003
  - EV-E-022
  confidence: medium
- id: UNC-E-005
  item: mail health indicator
  detail: Actuator mail health contribution is framework behavior that depends on management.health.mail.enabled (absent) and the auto-configured JavaMailSenderImpl; not jar-verified here.
  evidence_refs:
  - EV-E-004
  confidence: medium
- id: UNC-E-006
  item: springdoc default endpoints
  detail: springdoc 2.8.14 default paths /v3/api-docs and /swagger-ui are library defaults; springfox 2.9.2 and 3.0.0 artifacts are also declared, and their interaction on Boot 3.4 was not evaluated.
  evidence_refs:
  - EV-E-040
  confidence: low
```

## Composer Notes

* ID formats: evidence `EV-E-NNN` (EV-E-101 and later are generated handler items), inbound contracts `IN-E-NNN`, outbound dependencies `OD-E-NNN`, client constructions `CL-E-NNN`, endpoint aliases `UA-E-NNN`, side-effect candidates `SE-E-NNN`, secret sources `SEC-E-NNN`, authentication flows `AUTH-E-NNN`, framework endpoints `FW-E-NNN`, registry gap candidates `GAP-E-NNN`, gaps `EG-E-NNN`, uncertainties `UNC-E-NNN`.
* The tests inventory uses no `T-E-NNN` items because zero test classes exist; test-named production artifacts are listed under `test_coverage.test_named_production_artifacts`.
* Context comparison: approved context lists `external_side_effects.present: unknown` (EV-E-056) while the repository shows SMTP sends and two remote state-changing POSTs (SE-E-001 to SE-E-004). This is an observation, not an architecture conflict. The context description says the application calls ODS; the repository reads ODS data from MongoDB only (EV-E-036).
* Registry: `http-client` matches through RestClient production code; `apim` and `appgateway-glb` have no repository signal and are out_of_scope and not_expected in context. SMTP has no registry entry (GAP-E-001). microsoft-graph and azure-identity are declared-only (GAP-E-002), yet azure-identity likely decides the RestClient request factory (UNC-E-001).
* Redaction notice: `source/src/test/resources/application-test.yml` (lines 9, 72, 75, 103), `source/create_test_user.py` (lines 10-16 and the test user entries), and the `SPRING_SECURITY_USER_PASSWORD`, `MAIL_SMTP_USERNAME`, and `REPORT_EMAIL_FROM` defaults in `application.yml` contain credentials or addresses. No value from those lines appears in this document; do not quote them.
* Ownership: Mongo, DB2, and the session store internals belong to topic C; Kafka AdminClient and consumers to topic D; executors, ForkJoinPool usage, and lifecycle to topic F; actuator health and the mail health indicator to topic G; configuration absence beyond the keys cited here to topic B.
* `report.email.enabled` has no reader in source, so `REPORT_EMAIL_ENABLED` does not gate sending.
