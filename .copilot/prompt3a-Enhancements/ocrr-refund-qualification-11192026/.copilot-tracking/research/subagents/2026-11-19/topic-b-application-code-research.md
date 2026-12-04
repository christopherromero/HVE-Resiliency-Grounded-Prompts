<!-- markdownlint-disable-file -->
# Topic B: Application Code Behavior Research (ocrr-refund-qualification)

## Research Scope

* Step 1 (inventory) research subagent, topic B: application code behavior.
* Discovery only. This document holds no compliance statuses, severities, priorities, or proposed changes.
* Source root: `source/`. Every Java file under `source/src/main/java` (39 files) and `source/src/test/java` (6 files) was read in full from a line-numbered dump.
* Stack observed: Spring Boot 3.5.3 WebFlux, Spring Data R2DBC, r2dbc-mssql 1.0.0.RELEASE, r2dbc-pool 1.0.0.RELEASE, Caffeine, spring-cloud-starter-config 4.1.1 (bootstrap).
* Assessment snapshot: workspace snapshot (no Git metadata used). Line numbers come from the files on disk. All EV excerpts were machine-extracted and re-verified byte-equal against the source lines.
* Library defaults cited below were checked by `javap` on the cached jars `~/.m2/.../r2dbc-mssql-1.0.0.RELEASE.jar` and `r2dbc-pool-1.0.0.RELEASE.jar`. They are labelled "library default (javap)". They describe library behavior, not repository evidence.

## Research Questions

1. Modules, packages and class roles.
2. Inbound contracts and whether any of them mutate state.
3. R2DBC / Azure SQL client construction, pool, timeouts, lifecycle, transactions, read intent.
4. Repositories, SQL, presence of any write path.
5. Data-access call paths and reactive operators.
6. Caching (Caffeine), warm-up, behavior on DB failure, eviction endpoints.
7. Error handling and status mapping.
8. Concurrency and in-memory state.
9. Outbound network calls, messaging, side effects.
10. Idempotency, identifiers, headers.
11. Lifecycle hooks.
12. Observability (logging, sampling, MDC, metrics, tracing, identity).
13. Regional configuration in src/main.
14. Tests: frameworks, coverage of fault/timeout/retry/health/shutdown paths.
15. Historical PCF references.

## 1. Modules, Packages and Class Roles

Single Maven module `com.safeway.ocrr:ocrr-refund-qualification`, one deployable Spring Boot application (EV-B-001). Root package `com.safeway.ocrr`.

| Package | Class | Role | Evidence |
|---|---|---|---|
| (root) | RefundQualificationApplication | Boot entry point | EV-B-001 |
| cache | ChannelCache | Startup warm-up of channel config cache (@PostConstruct) | EV-B-010 |
| cache | PolicyCache | Startup warm-up of policy config cache (@PostConstruct) | EV-B-011 |
| config | AppConfig | OpenAPI bean + `GET /` redirect route | EV-B-012 |
| config | CacheConfig | Two Caffeine `Cache` beans | EV-B-009 |
| config | R2dbcConfig | ConnectionFactory/ConnectionPool bean + custom R2DBC HealthIndicator | EV-B-003, EV-B-004, EV-B-005 |
| constants | QualificationConstants | Timeout/retry constants, table names, cache keys, log patterns | EV-B-006, EV-B-007, EV-B-008 |
| controller | CacheController | Cache eviction and cache dump endpoints | EV-B-013, EV-B-014 |
| controller | ChannelConfigController | Channel config read endpoint | EV-B-015 |
| controller | CustomerCohortController | Cohort read endpoint | EV-B-016 |
| controller | PolicyConfigController | Policy config read endpoint | EV-B-017 |
| controller | RefundQualificationController | Refund eligibility decision endpoint | EV-B-018 |
| entity | CohortEntity | R2DBC entity `dbo.household_profile_summary` | EV-B-019 |
| enums | Decision, RefundOriginType | Decision values; origin lookup (static immutable map) | EV-B-041 |
| exception | GlobalExceptionHandler | @RestControllerAdvice | EV-B-043, EV-B-044, EV-B-045 |
| exception | DBException, NoCohortFoundException, NoChannelConfigException, NoPolicyConfigException, InvalidRuleExpresionException | Custom runtime exceptions | EV-B-042, EV-B-046, EV-B-047, EV-B-048, EV-B-049 |
| modal | Customer, CustomerCohortResponse, Item, Metric, RefundQualificationRequest, RefundQualificationResponse | DTOs (Lombok) | EV-B-054, EV-B-053, EV-B-051, EV-B-050, EV-B-052 |
| properties | DbProperties | `db.*` binding | EV-B-055 |
| properties | QualificationProperties | `refund-qualification.*` binding, @RefreshScope | EV-B-056 |
| repository | CohortRepository, ChannelConfigRepository, PolicyConfigRepository | ReactiveCrudRepository interfaces (derived read queries) | EV-B-020, EV-B-021, EV-B-022 |
| service | ChannelConfigService | Channel config cache-aside + retry | EV-B-023, EV-B-024 |
| service | CustomerCohortService | Cohort lookup with default fallback | EV-B-025, EV-B-026, EV-B-027 |
| service | PolicyConfigService | Policy config cache-aside + retry + SpEL parse | EV-B-028, EV-B-029 |
| service | RefundQualificationService | Orchestration: zip of 3 lookups + timeout + decision | EV-B-030, EV-B-031 |
| utils | DecisionHelper | In-memory rule evaluation (SpEL) | EV-B-032, EV-B-033, EV-B-034, EV-B-035 |
| utils | PolicyApprovedReasonCodesCache | @RefreshScope config-sourced reason-code map | EV-B-036 |
| utils | QualificationUtils | Retry policy, transient classification, error mapping, SpEL helpers | EV-B-037, EV-B-038, EV-B-039, EV-B-040 |

The domain types `com.safeway.ocrr.domain.ChannelConfig`/`PolicyConfig` and the entity types `com.safeway.ocrr.entity.ChannelConfigEntity`/`PolicyConfigEntity` are imported but have no source in the repository. They presumably come from the external `ocrr-common-core` artifact (EV-B-002). That artifact is not cached locally, so the table mappings of the channel and policy entities cannot be verified from repository evidence.

## 2. Inbound Contracts

| Method | Path | Handler | Request | Response | Validation | Mutates state | Evidence |
|---|---|---|---|---|---|---|---|
| POST | /refund/eligibility | RefundQualificationController#checkRefundEligibility | RefundQualificationRequest (JSON body) | Mono<RefundQualificationResponse> | `@Valid`, but the request class has no constraint annotations; service-level checks (null request, refund category with empty items) | No (computes decision only) | EV-B-018, EV-B-050, EV-B-030 |
| GET | /cohort/{uuid} | CustomerCohortController#getCustomerCohort | headers `requestId`, `source` (required); path `uuid` | Mono<CustomerCohortResponse> | Service checks non-blank requestId/source/uuid | No | EV-B-016, EV-B-025 |
| GET | /channel-config/{channel} | ChannelConfigController#getChannelConfig | path `channel` | Flux<ChannelConfig> | none | Only lazily populates in-process cache on miss | EV-B-015, EV-B-023 |
| GET | /policy-config/all | PolicyConfigController#getPolicyGroupt | none | Flux<PolicyConfig> | none | Only lazily populates in-process cache on miss | EV-B-017, EV-B-028 |
| DELETE | /cache/clear/channel-config/{cacheName} | CacheController#evictChannelCache | path `cacheName` (`ALL_CHANNEL` = all keys) | 200 text | none | Yes: invalidates in-process Caffeine entries (no DB) | EV-B-013, EV-B-008 |
| DELETE | /cache/clear/policy-config/{cacheName} | CacheController#evictPolicyCache | path `cacheName` | 200 text | none | Yes: invalidates one in-process entry | EV-B-014 |
| GET | /cache/show/channel-config | CacheController#showChannelConfigCache | none | full cache map | none | No | EV-B-014 |
| GET | /cache/show/policy-config | CacheController#showPolicyConfigCache | none | full cache map | none | No | EV-B-014 |
| GET | / | AppConfig#routerFunction | none | redirect to swagger-ui.html | none | No | EV-B-012 |

* Base path: `spring.webflux.base-path: ${APP_CONTEXT_PATH:/}` (EV-B-059).
* No endpoint writes to the database. Cache eviction is per instance (in-process Caffeine). Clearing the cache on one replica does not affect other replicas.
* No refresh or reload endpoint exists. After eviction the next request reloads lazily from the DB (EV-B-014, EV-B-023).
* Actuator endpoints are not declared in code. Only the custom `r2dbcHealthIndicator` bean contributes to health (EV-B-005). Exposure and probe configuration belong to topic H and the configuration topic.

## 3. R2DBC / Azure SQL Client Construction

* `R2dbcConfig extends AbstractR2dbcConfiguration` (EV-B-003). Its `@Bean connectionFactory()` replaces Boot's R2DBC auto-configured ConnectionFactory.
* URL source: `ConnectionFactoryOptions.parse(dbProperties.getUrl())`, from `db.url` (EV-B-004, EV-B-055). USER and PASSWORD come from `db.username` and `db.password`. No `db.*` value is in the repository-owned `application.yml` (these come from the config server or the environment).
* Driver options set in code: `tcpKeepAlive=true`, `sendStringParametersAsUnicode=false` (EV-B-004).
* Pool settings (EV-B-004, EV-B-003, EV-B-058):

| Setting | Code source | Repo value / default |
|---|---|---|
| initialSize | `${poolInitialSize}` | 1 (application.yml) |
| maxSize | `${poolMaxSize}` | 10 (application.yml) |
| maxIdleTime | `${maxIdleTime}` minutes | 20 (application.yml) |
| maxLifeTime | `${maxLifeTimeMinutes:30}` minutes | 30 (@Value default) |
| maxAcquireTime | `${maxAcquireTimeSeconds:5}` seconds | 5 (@Value default) |
| maxCreateConnectionTime | `${maxCreateConnectionTimeSeconds:10}` seconds | 10 (@Value default) |
| acquireRetry | literal | 2 |
| validationQuery / validationDepth | not set | library default (javap): validationDepth LOCAL, no validation query |
| maxValidationTime | not set | library default (javap): NO_TIMEOUT |
| backgroundEvictionInterval | not set | library default (javap): NO_TIMEOUT (applyDefault at build) |
| connectTimeout (driver) | not set in code | library default (javap): `MssqlConnectionConfiguration.DEFAULT_CONNECT_TIMEOUT = Duration.ofSeconds(30)`, unless `db.url` carries `connectTimeout` |
| lockWaitTimeout (driver) | not set in code | library default (javap): field not initialized (null) |
| statement / query timeout | not set | no `timeout()` on repository calls; one 5s `timeout()` on the refund orchestration only (EV-B-030) |
| preferCursoredExecution | not set | library default (javap): predicate initialized in builder |
| applicationIntent=ReadOnly | not set in code (search count 0) | only possible via the external `db.url` |

* Connection lifecycle: `new ConnectionPool(configuration)` is returned with declared type `ConnectionFactory` and no explicit `destroyMethod` (EV-B-004). `ConnectionPool` implements `reactor.core.Disposable` and `io.r2dbc.spi.Closeable` and has public `close()`/`dispose()` (javap). The pool would be closed at context shutdown only through Spring's inferred `close` destroy method. That is framework behavior, not visible in the repository (inference, medium confidence). The code has no `@PreDestroy`, `DisposableBean` or `SmartLifecycle` (count 0).
* Transactions: no `@Transactional`, `TransactionalOperator`, `R2dbcTransactionManager` or `DatabaseClient` usage in src/main (counts 0). All data access is single-statement derived reads.
* Read intent: no `ApplicationIntent` or `readOnly` token in src/main (count 0).
* Health: the custom `r2dbcHealthIndicator` acquires through the pool and runs `SELECT 1` with an unbounded `block()` (EV-B-005). The bean name `r2dbcHealthIndicator` likely suppresses Boot's own `ConnectionFactoryHealthIndicator` (Boot uses a conditional-on-missing-bean by that name). Inference, not verified against the Boot jar. For topic H.

## 4. Repositories and Writes

* Three `ReactiveCrudRepository` interfaces with derived read queries only (EV-B-020, EV-B-021, EV-B-022). `@Query` count 0; `@Modifying` count 0; `DatabaseClient` and `R2dbcEntityTemplate` count 0.
* Write search in src/main: `.save(`/`saveAll(` 0, `insert`/`INSERT` 0, `update`/`UPDATE` 0, `.delete`/`DELETE` 0. The only `.execute(` is the health-check `SELECT 1` (EV-B-005). The inherited `ReactiveCrudRepository` write methods exist but have no caller in src/main.
* Entity mapping: `CohortEntity` maps to `dbo.household_profile_summary` with `@Id household_id` (Long), while `CohortRepository` declares ID type `String` (EV-B-019, EV-B-020, EV-B-007). Channel and policy entities live in the external artifact (EV-B-002). Constants name tables `channel_config` and `policy_config` (EV-B-007).
* Observed behavior: the service is read-only against Azure SQL. The approved context names Azure SQL as authoritative state; the repository holds no write path to it.

## 5. Data-Access Call Paths and Reactive Operators

| Service method | DB call | Operators | Evidence |
|---|---|---|---|
| CustomerCohortService#getCustomerCohort | CohortRepository.findByCustomerUuid | map, doOnNext, switchIfEmpty(default), onErrorResume(any -> default), doFinally (duration log). No timeout, no retry | EV-B-025 |
| ChannelConfigService#getChannelConfigurationByChannel -> getChannelConfig | ChannelConfigRepository.findByChannelAndIsActiveTrueOrderByRuleOrderAsc (on cache miss) | cache check, collectList, doOnNext(cache put if non-empty), flatMapMany(empty -> NoChannelConfigException), retryWhen(Retry.backoff(3, 2s).filter(isTransientError)), onErrorMap(-> NoChannelConfigException with cause). No timeout | EV-B-023, EV-B-024, EV-B-038 |
| ChannelConfigService#getAllActiveChannelConfiguration | ChannelConfigRepository.findByIsActiveTrueOrderByRuleOrderAsc | map only (no retry, timeout or error handling). Used by startup warm-up | EV-B-024, EV-B-010 |
| PolicyConfigService#getAllPolicy -> getPoliciesWithCache | PolicyConfigRepository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc (on cache miss) | cache check, collectList, doOnNext(cache put if non-empty), flatMapMany(empty -> NoPolicyConfigException), retryWhen(default retry), onErrorResume(-> NoPolicyConfigException without cause). No timeout | EV-B-028, EV-B-029 |
| RefundQualificationService#getRefundQualification | the three above, via Mono.zip | Mono.zip, map, timeout(5s), onErrorResume(log + handleError re-emit) | EV-B-030, EV-B-039, EV-B-006 |
| R2dbcConfig#r2dbcHealthIndicator | connectionFactory.create() + SELECT 1 | Mono.usingWhen, block() with no timeout | EV-B-005 |

* Blocking calls in src/main: one `.block()`, in the health indicator (EV-B-005). `subscribe()` is called twice, in the startup warm-ups (EV-B-010, EV-B-011). `toFuture`, `blockOptional` and `blockFirst` count 0.
* `publishOn`, `subscribeOn` and `Schedulers` count 0. Reactor `.cache()` count 0.
* Retry interplay: the channel and policy retries (up to 3 attempts, 2s minimum exponential backoff) apply only to transient-classified errors and run inside the 5s orchestration timeout (EV-B-030, EV-B-038, EV-B-006).
* The cohort path never errors on DB failure. Any DB error becomes a default cohort (`Low`, zero metrics) with a successful response (EV-B-025, EV-B-027). Inside `/refund/eligibility`, a cohort DB failure therefore still yields a decision computed with the default cohort and the `Standard` policy group (EV-B-031).
* Pre-chain validation errors in getCustomerCohort (blank refundId, refundOrigin or customeruuid in the refund request) are returned as `Mono.error(IllegalArgumentException)` before `onErrorResume`. They are not converted to a default (EV-B-025, EV-B-030).

## 6. Caching

* Caffeine configuration: two `Cache<String, List<...>>` beans with `maximumSize(10)` and no time-based expiry, refresh or stats (EV-B-009). `@EnableCaching` is present but has no `@Cacheable` users and no CacheManager (counts 0).
* What is cached: materialized `List<ChannelConfig>` / `List<PolicyConfig>` values, not Mono/Flux objects (EV-B-023, EV-B-028). Only non-empty lists are stored.
* Keys: policy cache uses `ALL_POLICY`. Channel cache uses the raw channel value from the warm-up grouping (EV-B-010) and the normalized channel (`VPOS` -> `DTILL`) for on-demand loads (EV-B-024).
* Warm-up: `@PostConstruct` in ChannelCache and PolicyCache with fire-and-forget `subscribe()`. Startup does not wait for the DB, and a DB failure during warm-up is only logged (EV-B-010, EV-B-011). The channel warm-up has no retry. The policy warm-up goes through `getAllPolicy()` and inherits its retry. No `ApplicationReadyEvent`, `CommandLineRunner`, `ApplicationRunner` or `@EventListener` (count 0).
* Behavior on DB failure:
  * Key already cached: served from memory with no DB call. Entries never expire, so stale data is served indefinitely until evicted (EV-B-023, EV-B-028, EV-B-009).
  * Key not cached (warm-up failed, or evicted): DB call; transient errors retried; terminal error -> NoChannelConfigException / NoPolicyConfigException -> HTTP 500 via handler (EV-B-044, EV-B-045). The code has no stale-on-error fallback, because there is no prior value once evicted.
  * An empty DB result is not cached and maps to the same exceptions (500).
* Eviction endpoints: DELETE per key, or `ALL_CHANNEL` for every channel key. There is no `ALL` keyword for the policy cache; callers must name `ALL_POLICY` (EV-B-013, EV-B-014, EV-B-008).
* `PolicyApprovedReasonCodesCache` is a separate config-sourced map under `@RefreshScope`, not a DB cache (EV-B-036, EV-B-056).

## 7. Error Handling

| Exception | HTTP status | Where raised | Evidence |
|---|---|---|---|
| NoCohortFoundException | 404 | never raised in src/main | EV-B-043, EV-B-046 |
| DBException | 500 (`Bad SQL grammar...`) | handleError for BadSqlGrammarException | EV-B-043, EV-B-039, EV-B-042 |
| IncorrectResultSizeDataAccessException | 500 | re-emitted by handleError | EV-B-044 |
| NoChannelConfigException | 500 | ChannelConfigService (empty, or wraps any terminal error incl. connection/retry-exhausted) | EV-B-044, EV-B-023 |
| NoPolicyConfigException | 500 | PolicyConfigService (empty, or replaces any terminal error, cause dropped) | EV-B-045, EV-B-028 |
| InvalidRuleExpresionException | 500 | SpEL parse failure (normally wrapped into NoPolicy/NoChannel by service error mapping) | EV-B-045, EV-B-040 |
| java.util.concurrent.TimeoutException (5s orchestration timeout) | no handler -> framework default (inference: 500) | RefundQualificationService timeout | EV-B-030, EV-B-045 |
| IllegalArgumentException (validation) | no handler -> framework default (inference: 500) | RefundQualificationService, CustomerCohortService | EV-B-030, EV-B-025 |
| Missing `requestId`/`source` header | framework (inference: 400) | CustomerCohortController | EV-B-016 |

* DB and connection errors on the channel and policy paths are mapped to 500 with a "No ... config found in db" message. The message does not distinguish an outage from missing data (EV-B-044, EV-B-045). On the cohort path they are absorbed into a default 200 response (EV-B-025).
* `evaluateRule` swallows SpEL evaluation errors and treats them as no-match (EV-B-040).

## 8. Concurrency and In-Memory State

* Static state: only `static final` immutable or thread-safe objects (ObjectMapper, DateTimeFormatter, unmodifiable enum lookup map) (EV-B-037, EV-B-041). Non-final static fields count 0; `ThreadLocal` count 0 (`ThreadLocalRandom` is used for sampling only, EV-B-035).
* Singleton mutable state: the two Caffeine caches (thread-safe, process-local) (EV-B-009). `PolicyApprovedReasonCodesCache.policyApprovedReasonCodes` is assigned at @PostConstruct, and the bean is recreated by @RefreshScope (EV-B-036). No session state.
* Parallelism: `Mono.zip` subscribes to three lookups concurrently (EV-B-030). `@Async`, `@Scheduled`, `@EnableScheduling`, `@EnableAsync`, `Executor`, `CompletableFuture`, `parallelStream` and `new Thread` all count 0.
* Per-request objects: `StandardEvaluationContext` is created per call (EV-B-032).

## 9. Outbound Calls, Messaging, Side Effects

* HTTP clients in src/main: `WebClient`, `RestTemplate`, `RestClient`, `HttpClient`, `Feign`, `OkHttp`, `java.net.http` and `HttpURLConnection` all count 0.
* Messaging: `kafka`, `jms`, `rabbit`, `amqp`, `servicebus`, `eventhub` and `StreamBridge` count 0. No Kafka, which matches the expectation.
* Other stores and services: `mongo`, `redis`, `blob` and `mail` count 0.
* The only direct network dependency in code is Azure SQL via R2DBC (EV-B-004). The Spring Cloud Config server is used at bootstrap (EV-B-059); it is a configuration source, not an application call.
* External side effects: none observed. The service returns decisions and performs no writes, publishes or partner calls.

## 10. Idempotency and Identifiers

* All business endpoints are read-only computations. Repeating a request yields the same result for the same data and config, except for time-derived fields (`slaDueDate`, `updatedDate` on default cohort) (EV-B-033, EV-B-027).
* Headers read: only `requestId` and `source` on `GET /cohort/{uuid}` (EV-B-016). No `X-Request-Id`, `traceparent` or correlation header is read anywhere (count 0).
* For `/refund/eligibility`, `refundId` is passed as the cohort `requestId` and `refundOrigin` as `source` (EV-B-030). Log lines carry orderId, refundId, customer uuid and source (EV-B-030, EV-B-025, EV-B-039).
* No idempotency key, dedup store or operation ID exists (not applicable to read-only decisions).

## 11. Lifecycle

* Startup hooks: three `@PostConstruct` methods (ChannelCache, PolicyCache, PolicyApprovedReasonCodesCache) (EV-B-010, EV-B-011, EV-B-036). The two DB warm-ups are non-blocking.
* No `ApplicationRunner`, `CommandLineRunner`, `ApplicationListener`, `@EventListener`, `ContextClosedEvent` or availability-state publishing (count 0).
* Shutdown hooks: `@PreDestroy`, `DisposableBean`, `SmartLifecycle` and explicit `destroyMethod`/`dispose()` count 0. Pool close depends on the inferred destroy method (see section 3, inference).
* `@RefreshScope` on QualificationProperties and PolicyApprovedReasonCodesCache (EV-B-056, EV-B-036).

## 12. Observability

* Logging: Lombok `@Slf4j` on 13 classes. Identifiers appear in message patterns (requestId/uuid/source, orderId/refundId) (EV-B-025, EV-B-030, EV-B-039).
* Log sampling: `refund-qualification.log-sampling-enabled` (default false) and `log-sample-rate` (default 0.1) (EV-B-056, EV-B-057). They are used only by `DecisionHelper.isLogSampled()` for matched-rule INFO lines (EV-B-035).
* Duration: the cohort lookup logs elapsed ms in `doFinally` (EV-B-025). No other timing.
* MDC count 0. Micrometer API (`MeterRegistry`, `Counter`, `Timer`, `@Timed`, `@Observed`, `ObservationRegistry`) count 0 in src/main. Tracing API usage count 0. The pom declares micrometer-tracing, the OTel bridge and the Prometheus registry; usage is framework auto-instrumentation only (configuration belongs to other topics).
* Region and instance identity in logs or metrics: none in code (count 0).
* Cache dump endpoints expose full cache contents (EV-B-014).

## 13. Regional Configuration

* No region-aware Java code (`westus`, `eastus`, `region`, `instance id` and `HOSTNAME` count 0 in Java).
* The only region literal in src/main resources is the default config server URI (`...dev.westus...`) in bootstrap.yml, overridable by `CONFIG_SERVER_ENDPOINT` (EV-B-059).

## 14. Tests

| Test class | Framework | Tests | What is tested | Evidence |
|---|---|---|---|---|
| controller/CustomerCohortControllerTest | JUnit 4 (`MockitoJUnitRunner`) + `@WebFluxTest` + WebTestClient | 2 | Cohort GET 200; expects 404 on empty Mono | EV-B-061, EV-B-062 |
| service/CustomerCohortServiceTest | JUnit 4 + Mockito + StepVerifier | 4 | found, empty -> default, TimeoutException -> default, RuntimeException -> default | EV-B-063 |
| service/RefundQualificationServiceTest | JUnit 5 + MockitoExtension + StepVerifier | 3 | null request, zip success, zip error propagation | EV-B-064, EV-B-065 |
| utils/DecisionHelperTest | JUnit 5 + openMocks | 65 | rule evaluation, item flags, bypass paths | EV-B-066 |
| utils/PolicyApprovedReasonCodesCacheTest | JUnit 5 + openMocks | 5 | init, simulated refresh, lookup fallback | EV-B-067 |
| utils/QualificationUtilsTest | JUnit 5 | 10 | transient classification, retry non-null, SLA date, SpEL parse | EV-B-068 |

* Total `@Test` count: 89. JUnit 4 classes: 2; JUnit 5 classes: 4. `junit:junit` is declared and no `junit-vintage-engine` is declared (EV-B-060). Whether the JUnit 4 classes execute under the JUnit Platform is unverified (no build was run).
* `@SpringBootTest`, `@DataR2dbcTest`, `@MockBean`/`@MockitoBean` and Testcontainers count 0. `@WebFluxTest` appears once (EV-B-061).
* Fault-path tests (mock-level): 2 cohort DB-error tests (timeout, generic) (EV-B-063) and 1 zip error propagation test (EV-B-065). Transient classification tests: 3 (EV-B-068).
* No tests exist for: the 5s orchestration timeout, retry execution, ChannelConfigService/PolicyConfigService cache-aside and DB failure, CacheController eviction, Caffeine cache behavior, R2dbcConfig pool construction, the health indicator, actuator/health/probes (count 0), shutdown (count 0), or GlobalExceptionHandler mappings.

## 15. Historical PCF References

* Search across all 72 files under `source/` (Java, pom, resources, Dockerfile, workflows, Actionsfile, README) for `pcf`, `cloudfoundry`, `cloud foundry`, `cf push`, `manifest.yml`, `VCAP` and `bluemix`: 0 hits. No PCF residue (informational only).

## Search Count Summary (src/main/java, 39 files)

| Token class | Count |
|---|---|
| save/insert/update/delete | 0 / 0 / 0 / 0 |
| `.execute(` | 1 (health SELECT 1) |
| @Query / @Modifying / DatabaseClient / R2dbcEntityTemplate | 0 / 0 / 0 / 0 |
| @Transactional / TransactionManager / ApplicationIntent | 0 / 0 / 0 |
| `.timeout(` | 1 |
| `.retry(` / `.retryWhen(` | 2 (retryWhen) |
| onErrorResume / onErrorMap / onErrorReturn | 3 / 1 / 0 |
| switchIfEmpty | 1 |
| `.block(` / `.subscribe(` | 1 / 2 |
| publishOn / subscribeOn / Schedulers / `.cache(` | 0 |
| @Cacheable/@CacheEvict/@CachePut / CacheManager / expireAfter/refreshAfter/recordStats | 0 / 0 / 0 |
| @PostConstruct | 3 |
| @PreDestroy / DisposableBean / SmartLifecycle / destroyMethod | 0 |
| @Async / @Scheduled / executors / CompletableFuture | 0 |
| ThreadLocal / non-final static fields | 0 / 0 |
| WebClient / RestTemplate / RestClient / HttpClient / Feign | 0 |
| Kafka / JMS / AMQP / Service Bus / Event Hubs | 0 |
| MDC / Micrometer API / tracing API | 0 / 0 / 0 |
| region literals in Java | 0 |
| @Slf4j | 13 |

## Evidence

<!-- EV-START -->
```yaml
- id: EV-B-001
  file: "source/src/main/java/com/safeway/ocrr/RefundQualificationApplication.java"
  symbol: "@SpringBootApplication"
  start_line: 6
  end_line: 11
  line_status: exact
  observation: "Single Spring Boot entry point (SpringApplication.run). No custom startup runners, listeners, or shutdown hooks in the main class."
  excerpt: |2
    @SpringBootApplication
    public class RefundQualificationApplication {
        public static void main(String[] args) {
            SpringApplication.run(RefundQualificationApplication.class, args);
        }
    }
  confidence: high
- id: EV-B-002
  file: "source/pom.xml"
  symbol: "ocrr-common-core"
  start_line: 28
  end_line: 32
  line_status: exact
  observation: "Types imported by src/main (com.safeway.ocrr.domain.ChannelConfig, com.safeway.ocrr.domain.PolicyConfig, com.safeway.ocrr.entity.ChannelConfigEntity, com.safeway.ocrr.entity.PolicyConfigEntity) have no source file in the repository. The only non-framework com.safeway.ocrr dependency is ocrr-common-core rc-1.1-20261012-12. The artifact is not in the local Maven cache, so its contents (entity table mapping, builders) are unverified."
  excerpt: |2
            <dependency>
                <groupId>com.safeway.ocrr</groupId>
                <artifactId>ocrr-common-core</artifactId>
                <version>rc-1.1-20261012-12</version>
            </dependency>
  confidence: medium
- id: EV-B-003
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "AbstractR2dbcConfiguration"
  start_line: 25
  end_line: 48
  line_status: exact
  observation: "R2dbcConfig extends AbstractR2dbcConfiguration. Pool settings come from @Value: poolInitialSize, poolMaxSize, maxIdleTime (no default; startup fails if absent), maxAcquireTimeSeconds (default 5), maxCreateConnectionTimeSeconds (default 10), maxLifeTimeMinutes (default 30)."
  excerpt: |2
    @Configuration
    @Slf4j
    public class R2dbcConfig extends AbstractR2dbcConfiguration {

        @Autowired
        protected DbProperties dbProperties;

        @Value("${poolInitialSize}")
        private int poolInitialSize;

        @Value("${poolMaxSize}")
        private int poolMaxSize;

        @Value("${maxIdleTime}")
        private int maxIdleTime;

        @Value("${maxAcquireTimeSeconds:5}")
        private int maxAcquireTimeSeconds;

        @Value("${maxCreateConnectionTimeSeconds:10}")
        private int maxCreateConnectionTimeSeconds;

        @Value("${maxLifeTimeMinutes:30}")
        private int maxLifeTimeMinutes;
  confidence: high
- id: EV-B-004
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "ConnectionPoolConfiguration"
  start_line: 50
  end_line: 81
  line_status: exact
  observation: "connectionFactory bean: ConnectionFactoryOptions.parse(db.url) mutated with USER and PASSWORD from DbProperties, tcpKeepAlive=true, sendStringParametersAsUnicode=false; ConnectionFactories.get(options) is wrapped in an r2dbc-pool ConnectionPool with initialSize, maxSize, maxIdleTime (minutes), maxLifeTime (minutes), maxAcquireTime (seconds), maxCreateConnectionTime (seconds) and acquireRetry(2). The code sets no connectTimeout, lockWaitTimeout, statement or query timeout, validationQuery, maxValidationTime, backgroundEvictionInterval, preferCursoredExecution or applicationIntent option. Any such option could only come from the externally supplied db.url. The bean's declared return type is ConnectionFactory and the code sets no explicit destroyMethod."
  excerpt: |2
        @Bean
        public ConnectionFactory connectionFactory() {
            ConnectionFactoryOptions options = ConnectionFactoryOptions.parse(dbProperties.getUrl())
                    .mutate()
                    .option(ConnectionFactoryOptions.USER, dbProperties.getUsername())
                    .option(ConnectionFactoryOptions.PASSWORD, dbProperties.getPassword())
                    .option(Option.valueOf("tcpKeepAlive"), true)
                    .option(Option.valueOf("sendStringParametersAsUnicode"), false)
                    .build();
            ConnectionFactory connectionFactory = ConnectionFactories.get(options);

            log.info(
                    "poolInitialSize={}, poolMaxSize={}, maxIdleTime={}m, maxAcquireTime={}s, maxCreateConnectionTime={}s, maxLifeTime={}m, sendStringParametersAsUnicode=false",
                    poolInitialSize,
                    poolMaxSize,
                    maxIdleTime,
                    maxAcquireTimeSeconds,
                    maxCreateConnectionTimeSeconds,
                    maxLifeTimeMinutes
            );

            ConnectionPoolConfiguration configuration = ConnectionPoolConfiguration.builder(connectionFactory)
                    .initialSize(poolInitialSize)
                    .maxSize(poolMaxSize)
                    .maxIdleTime(Duration.ofMinutes(maxIdleTime))
                    .maxLifeTime(Duration.ofMinutes(maxLifeTimeMinutes)) //Recycle connections after 30 minutes to avoid stale connections.
                    .maxAcquireTime(Duration.ofSeconds(maxAcquireTimeSeconds))
                    .maxCreateConnectionTime(Duration.ofSeconds(maxCreateConnectionTimeSeconds))
                    .acquireRetry(2)
                    .build();
            return new ConnectionPool(configuration);
        }
  confidence: high
- id: EV-B-005
  file: "source/src/main/java/com/safeway/ocrr/config/R2dbcConfig.java"
  symbol: "r2dbcHealthIndicator"
  start_line: 83
  end_line: 99
  line_status: exact
  observation: "Custom imperative HealthIndicator bean named r2dbcHealthIndicator. It acquires a connection from the ConnectionFactory bean (the pool), runs SELECT 1, closes the connection, and calls block() with no timeout argument. Any exception returns Health.down(e) with detail r2dbc=Validation query failed. No ReactiveHealthIndicator exists in the code."
  excerpt: |2
        // Enable R2DBC health check for /actuator/health
        @Bean
        public HealthIndicator r2dbcHealthIndicator(ConnectionFactory connectionFactory) {
            return () -> {
                try {
                    Mono.usingWhen(
                            connectionFactory.create(),
                            conn -> Mono.from(conn.createStatement("SELECT 1").execute())
                                    .flatMap(result -> Mono.from(result.map((row, meta) -> row.get(0)))),
                            Connection::close
                    ).block();
                    return Health.up().withDetail(R2DBC, QUERY_OK).build();
                } catch (Exception e) {
                    return Health.down(e).withDetail(R2DBC, QUERY_FAILED).build();
                }
            };
        }
  confidence: high
- id: EV-B-006
  file: "source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java"
  symbol: "TIMEOUT_SECONDS"
  start_line: 3
  end_line: 6
  line_status: exact
  observation: "Resilience constants: TIMEOUT_SECONDS=5, MAX_RETRY_ATTEMPTS=3, RETRY_BACKOFF_SECONDS=2 (hard-coded, not externalized)."
  excerpt: |2
    public class QualificationConstants {
        public static final int TIMEOUT_SECONDS = 5;
        public static final int MAX_RETRY_ATTEMPTS = 3;
        public static final int RETRY_BACKOFF_SECONDS = 2;
  confidence: high
- id: EV-B-007
  file: "source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java"
  symbol: "COHORT_TABLE"
  start_line: 19
  end_line: 22
  line_status: exact
  observation: "Data mapping constants: schema dbo; tables household_profile_summary (cohort), channel_config and policy_config."
  excerpt: |2
        public static final String DB_SCHEMA = "dbo";
        public static final String COHORT_TABLE = "household_profile_summary";
        public static final String CHANNEL_CONFIG_TABLE = "channel_config";
        public static final String POLICY_CONFIG_TABLE = "policy_config";
  confidence: high
- id: EV-B-008
  file: "source/src/main/java/com/safeway/ocrr/constants/QualificationConstants.java"
  symbol: "ALL_POLICY"
  start_line: 27
  end_line: 28
  line_status: exact
  observation: "Cache key constants: ALL_POLICY (policy cache key) and ALL_CHANNEL (keyword that evicts every channel cache key)."
  excerpt: |2
        public static final String ALL_POLICY = "ALL_POLICY";
        public static final String ALL_CHANNEL = "ALL_CHANNEL";
  confidence: high
- id: EV-B-009
  file: "source/src/main/java/com/safeway/ocrr/config/CacheConfig.java"
  symbol: "maximumSize"
  start_line: 13
  end_line: 30
  line_status: exact
  observation: "@EnableCaching plus two programmatic Caffeine Cache beans (policyConfigCache, channelConfigCache), each built with maximumSize(10) only. No expireAfterWrite, expireAfterAccess, refreshAfterWrite or recordStats appear anywhere in src/main (count 0). No CacheManager and no @Cacheable/@CacheEvict/@CachePut (count 0)."
  excerpt: |2
    @Configuration
    @EnableCaching
    public class CacheConfig {


        @Bean
        public Cache<String, List<PolicyConfig>> policyConfigCache() {
            return Caffeine.newBuilder()
                    .maximumSize(10)
                    .build();
        }

        @Bean
        public Cache<String, List<ChannelConfig>> channelConfigCache() {
            return Caffeine.newBuilder()
                    .maximumSize(10)
                    .build();
        }
  confidence: high
- id: EV-B-010
  file: "source/src/main/java/com/safeway/ocrr/cache/ChannelCache.java"
  symbol: "loadChannelConfigs"
  start_line: 15
  end_line: 39
  line_status: exact
  observation: "@PostConstruct startup warm-up calls getAllActiveChannelConfiguration(), groups by ChannelConfig::getChannel (the raw channel value), and puts each group into channelConfigCache. The pipeline ends in subscribe() (fire-and-forget), so bean initialization does not wait for the DB. On error, doOnError only logs and the cache stays empty. This path has no retry or timeout."
  excerpt: |2
    @Component
    @Slf4j
    public class ChannelCache {
        @Autowired
        Cache<String, List<ChannelConfig>> channelConfigCache;

        @Autowired
        private ChannelConfigService channelConfigService;

        @PostConstruct
        public void loadChannelConfigs() {
            channelConfigService.getAllActiveChannelConfiguration()
                    .collectList()
                    .doOnNext(channelConfigs -> {
                        if (channelConfigs != null) {
                            channelConfigs.stream()
                                    .filter(config -> config.getChannel() != null)
                                    .collect(groupingBy(ChannelConfig::getChannel))
                                    .forEach((channel, configs) -> channelConfigCache.put(channel, configs));
                        }
                    })
                    .doOnError(e -> log.error("Error loading channel configs from DB: {}", e.getMessage(), e))
                    .doFinally(signalType -> log.info("Channel cache loading finished with signal: {}", signalType))
                    .subscribe();
        }
  confidence: high
- id: EV-B-011
  file: "source/src/main/java/com/safeway/ocrr/cache/PolicyCache.java"
  symbol: "loadAllPolicies"
  start_line: 15
  end_line: 36
  line_status: exact
  observation: "@PostConstruct startup warm-up subscribes (fire-and-forget) to policyConfigService.getAllPolicy(), which already includes cache-aside, retryWhen and error mapping, then puts the list under ALL_POLICY. Errors are only logged and startup does not block."
  excerpt: |2
    @Component
    @Slf4j
    public class PolicyCache {
        @Autowired
        Cache<String, List<PolicyConfig>> policyConfigCache;

        @Autowired
        private PolicyConfigService policyConfigService;

        @PostConstruct
        public void loadAllPolicies() {
            policyConfigService.getAllPolicy()
                    .collectList()
                    .doOnNext(allPolicies -> {
                        if (allPolicies != null) {
                            policyConfigCache.put(ALL_POLICY, allPolicies);
                        }
                    })
                    .doOnError(e -> log.error("Error loading policy configs from DB: {}", e.getMessage(), e))
                    .doFinally(signalType -> log.info("Policy cache loading finished with signal: {}", signalType))
                    .subscribe();
        }
  confidence: high
- id: EV-B-012
  file: "source/src/main/java/com/safeway/ocrr/config/AppConfig.java"
  symbol: "routerFunction"
  start_line: 32
  end_line: 36
  line_status: exact
  observation: "Functional route GET / returns a temporary redirect to swagger-ui.html."
  excerpt: |2
        @Bean
        RouterFunction<ServerResponse> routerFunction() {
            return route(GET("/"), req ->
                    ServerResponse.temporaryRedirect(URI.create("swagger-ui.html")).build());
        }
  confidence: high
- id: EV-B-013
  file: "source/src/main/java/com/safeway/ocrr/controller/CacheController.java"
  symbol: "evictChannelCache"
  start_line: 19
  end_line: 41
  line_status: exact
  observation: "DELETE /cache/clear/channel-config/{cacheName}: when cacheName equals ALL_CHANNEL (case-insensitive) it invalidates every channel cache key; otherwise it invalidates the single key. Returns 200 with text. Mutates in-process cache state only (no DB write). No security annotation appears on the controller."
  excerpt: |2
    @RestController
    @Slf4j
    public class CacheController {

        @Autowired
        private Cache<String, List<ChannelConfig>> channelConfigCache;

        @Autowired
        private Cache<String, List<PolicyConfig>> policyConfigCache;

        @DeleteMapping("/cache/clear/channel-config/{cacheName}")
        public ResponseEntity<String> evictChannelCache(@PathVariable String cacheName) {
            if (equalsIgnoreCase(cacheName, ALL_CHANNEL)) {
                channelConfigCache.asMap().keySet().forEach(key -> {
                    channelConfigCache.invalidate(key);
                    log.info("Channel config cache evicted for key: {}", key);
                });
                String response = "All channel config cache entries evicted";
                log.info(response);
                return ResponseEntity.ok(response);
            }
            return evictCache(channelConfigCache, cacheName);
        }
  confidence: high
- id: EV-B-014
  file: "source/src/main/java/com/safeway/ocrr/controller/CacheController.java"
  symbol: "evictCache"
  start_line: 43
  end_line: 63
  line_status: exact
  observation: "DELETE /cache/clear/policy-config/{cacheName} invalidates one policy cache key. GET /cache/show/channel-config and GET /cache/show/policy-config return the full cache maps. evictCache always returns 200 '<name> cache eviction requested', even when the key is absent. No refresh or reload endpoint exists; after eviction the next request reloads lazily from the DB. Eviction affects only the instance that receives the request."
  excerpt: |2
        @DeleteMapping("/cache/clear/policy-config/{cacheName}")
        public ResponseEntity<String> evictPolicyCache(@PathVariable String cacheName) {
            return evictCache(policyConfigCache, cacheName);
        }

        @GetMapping("/cache/show/channel-config")
        public ResponseEntity<?> showChannelConfigCache() {
            return ResponseEntity.ok(channelConfigCache.asMap());
        }

        @GetMapping("/cache/show/policy-config")
        public ResponseEntity<?> showPolicyConfigCache() {
            return ResponseEntity.ok(policyConfigCache.asMap());
        }

        private ResponseEntity<String> evictCache(Cache<String, ?> cache, String cacheName) {
            cache.invalidate(cacheName);
            String response = cacheName + " cache eviction requested";
            log.info(response);
            return ResponseEntity.ok(response);
        }
  confidence: high
- id: EV-B-015
  file: "source/src/main/java/com/safeway/ocrr/controller/ChannelConfigController.java"
  symbol: "getChannelConfig"
  start_line: 11
  end_line: 20
  line_status: exact
  observation: "GET /channel-config/{channel} returns Flux<ChannelConfig> via ChannelConfigService.getChannelConfigurationByChannel. Read-only."
  excerpt: |2
    @RestController
    public class ChannelConfigController {

        @Autowired
        ChannelConfigService service;

        @GetMapping("/channel-config/{channel}")
        public Flux<ChannelConfig> getChannelConfig(@PathVariable("channel") String channel) {
            return service.getChannelConfigurationByChannel(channel);
        }
  confidence: high
- id: EV-B-016
  file: "source/src/main/java/com/safeway/ocrr/controller/CustomerCohortController.java"
  symbol: "@RequestHeader"
  start_line: 12
  end_line: 23
  line_status: exact
  observation: "GET /cohort/{uuid} requires headers requestId and source (@RequestHeader is required by default) and returns Mono<CustomerCohortResponse>. Read-only."
  excerpt: |2
    @RestController
    public class CustomerCohortController {

        @Autowired
        CustomerCohortService customerCohortService;

        @GetMapping("/cohort/{uuid}")
        public Mono<CustomerCohortResponse> getCustomerCohort(@RequestHeader String requestId,
                                                              @RequestHeader String source,
                                                              @PathVariable("uuid") String uuid) {
            return customerCohortService.getCustomerCohort(requestId, source, uuid);
        }
  confidence: high
- id: EV-B-017
  file: "source/src/main/java/com/safeway/ocrr/controller/PolicyConfigController.java"
  symbol: "getPolicyGroupt"
  start_line: 10
  end_line: 19
  line_status: exact
  observation: "GET /policy-config/all returns Flux<PolicyConfig> via PolicyConfigService.getAllPolicy (cache-aside). Read-only."
  excerpt: |2
    @RestController
    public class PolicyConfigController {

        @Autowired
        PolicyConfigService service;

        @GetMapping("/policy-config/all")
        public Flux<PolicyConfig> getPolicyGroupt() {
            return service.getAllPolicy();
        }
  confidence: high
- id: EV-B-018
  file: "source/src/main/java/com/safeway/ocrr/controller/RefundQualificationController.java"
  symbol: "checkRefundEligibility"
  start_line: 13
  end_line: 22
  line_status: exact
  observation: "POST /refund/eligibility takes @RequestBody @Valid RefundQualificationRequest and returns Mono<RefundQualificationResponse>. It computes a decision only; src/main contains no write calls (save/insert/update/delete counts 0)."
  excerpt: |2
    @RestController
    public class RefundQualificationController {

        @Autowired
        RefundQualificationService refundQualificationService;

        @PostMapping("/refund/eligibility")
        public Mono<RefundQualificationResponse> checkRefundEligibility(@RequestBody @Valid RefundQualificationRequest refundQualificationRequest) {
            return refundQualificationService.getRefundQualification(refundQualificationRequest);
        }
  confidence: high
- id: EV-B-019
  file: "source/src/main/java/com/safeway/ocrr/entity/CohortEntity.java"
  symbol: "@Table"
  start_line: 14
  end_line: 44
  line_status: exact
  observation: "Spring Data R2DBC entity mapped to dbo.household_profile_summary; @Id is household_id (Long). Read columns: customer_uuid, policy_group, loyalty_tier, risk_tier, total_spend_2yr, refund_rate_2yr, request_rate_2yr, dw_last_update_ts."
  excerpt: |2
    @Data
    @Table(name = COHORT_TABLE, schema = DB_SCHEMA)
    public class CohortEntity {
        @Id
        @Column("household_id")
        private Long householdId;

        @Column("customer_uuid")
        private String customerUuid;

        @Column("policy_group")
        private String policyGroup;

        @Column("loyalty_tier")
        private String loyaltyTier;

        @Column("risk_tier")
        private String riskTier;

        @Column("total_spend_2yr")
        private BigDecimal totalSpend2yr;

        @Column("refund_rate_2yr")
        private BigDecimal refundRate2yr;

        @Column("request_rate_2yr")
        private BigDecimal requestRate2yr;

        @Column("dw_last_update_ts")
        private LocalDateTime dwLastUpdateTs;
    }
  confidence: high
- id: EV-B-020
  file: "source/src/main/java/com/safeway/ocrr/repository/CohortRepository.java"
  symbol: "findByCustomerUuid"
  start_line: 8
  end_line: 11
  line_status: exact
  observation: "ReactiveCrudRepository<CohortEntity, String> with derived query findByCustomerUuid returning Mono. The declared ID type is String while CohortEntity @Id is Long."
  excerpt: |2
    @Repository
    public interface CohortRepository extends ReactiveCrudRepository<CohortEntity, String> {
        Mono<CohortEntity> findByCustomerUuid(String customerUuid);
    }
  confidence: high
- id: EV-B-021
  file: "source/src/main/java/com/safeway/ocrr/repository/ChannelConfigRepository.java"
  symbol: "findByChannelAndIsActiveTrueOrderByRuleOrderAsc"
  start_line: 8
  end_line: 15
  line_status: exact
  observation: "ReactiveCrudRepository<ChannelConfigEntity, String> with derived read queries only (all active ordered by ruleOrder; by channel and active). No @Query or @Modifying anywhere in src/main (count 0)."
  excerpt: |2
    @Repository
    public interface ChannelConfigRepository extends ReactiveCrudRepository<ChannelConfigEntity, String> {

        // Find all active, sorted by ruleOrder ascending
        Flux<ChannelConfigEntity> findByIsActiveTrueOrderByRuleOrderAsc();

        // Find by channel, only active, sorted by ruleOrder ascending
        Flux<ChannelConfigEntity> findByChannelAndIsActiveTrueOrderByRuleOrderAsc(String channel);
  confidence: high
- id: EV-B-022
  file: "source/src/main/java/com/safeway/ocrr/repository/PolicyConfigRepository.java"
  symbol: "findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc"
  start_line: 8
  end_line: 12
  line_status: exact
  observation: "ReactiveCrudRepository<PolicyConfigEntity, String> with one derived read query (active, ordered by policyGroup and ruleOrder)."
  excerpt: |2
    @Repository
    public interface PolicyConfigRepository extends ReactiveCrudRepository<PolicyConfigEntity, String> {

        Flux<PolicyConfigEntity> findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc();
    }
  confidence: high
- id: EV-B-023
  file: "source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java"
  symbol: "retryWhen"
  start_line: 30
  end_line: 47
  line_status: exact
  observation: "Channel config cache-aside. A cached non-empty list is returned with no DB call. Otherwise the DB supplier runs, collectList puts the result in the cache only when non-empty, an empty result raises NoChannelConfigException, retryWhen(getDefaultRetry()) retries, and onErrorMap wraps any terminal error in NoChannelConfigException (cause kept). No timeout() on this path. Entries never expire, so a cached key keeps being served without DB access. A cache miss during a DB failure surfaces as an error."
  excerpt: |2
        private Flux<ChannelConfig> getChannelConfig(String cacheKey, Supplier<Flux<ChannelConfig>> dbSupplier) {
            List<ChannelConfig> cached = channelConfigCache.getIfPresent(cacheKey);
            if (cached != null && !cached.isEmpty()) {
                log.info("Cache hit for the key: {}", cacheKey);
                return Flux.fromIterable(cached);
            }
            log.warn("channel-config: fetching from db for the key: {}", cacheKey);
            return dbSupplier.get()
                    .collectList()
                    .doOnNext(list -> {
                        if (list != null && !list.isEmpty()) {
                            channelConfigCache.put(cacheKey, list);
                        }
                    })
                    .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND)) : Flux.fromIterable(list))
                    .retryWhen(getDefaultRetry())
                    .onErrorMap(throwable -> new NoChannelConfigException(cacheKey, NO_CHANNEL_CONFIG_FOUND, throwable));
        }
  confidence: high
- id: EV-B-024
  file: "source/src/main/java/com/safeway/ocrr/service/ChannelConfigService.java"
  symbol: "normalizeChannel"
  start_line: 49
  end_line: 57
  line_status: exact
  observation: "getAllActiveChannelConfiguration (used only by the startup warm-up) is a bare repository call plus mapping, with no retry, timeout or error handling. getChannelConfigurationByChannel normalizes the channel (VPOS -> DTILL) and uses the cache-aside path keyed by the normalized channel."
  excerpt: |2
        public Flux<ChannelConfig> getAllActiveChannelConfiguration() {
            return channelConfigRepository.findByIsActiveTrueOrderByRuleOrderAsc().map(QualificationUtils::toChannelConfig);
        }

        public Flux<ChannelConfig> getChannelConfigurationByChannel(String channel) {
            String normalizedChannel = normalizeChannel(channel);
            return getChannelConfig(normalizedChannel, () ->
                    channelConfigRepository.findByChannelAndIsActiveTrueOrderByRuleOrderAsc(normalizedChannel).map(QualificationUtils::toChannelConfig));
        }
  confidence: high
- id: EV-B-025
  file: "source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java"
  symbol: "onErrorResume"
  start_line: 45
  end_line: 67
  line_status: exact
  observation: "getCustomerCohort first checks that requestId, source and uuid are non-blank; otherwise it returns Mono.error(IllegalArgumentException) before the reactive chain. Then findByCustomerUuid -> map -> switchIfEmpty(default cohort) -> onErrorResume (ANY error -> default cohort response) -> doFinally logs the duration. No timeout() or retry on this call. A DB failure produces a successful default response (cohort Low, zero metrics)."
  excerpt: |2
        public Mono<CustomerCohortResponse> getCustomerCohort(String requestId, String source, String uuid) {
            if (isBlank(requestId) || isBlank(source) || isBlank(uuid)) {
                log.error("Cohort validation failed for " + SUFFIX, requestId, uuid, source);
                return Mono.error(new IllegalArgumentException("Invalid cohort request parameters"));
            }

            log.info(FETCHING_COHORT_MSG, requestId, uuid, source);
            Instant startTime = Instant.now();

            return cohortRepository.findByCustomerUuid(uuid)
                    .map(entity -> toCohortResponse(requestId, entity))
                    .doOnNext(resp -> log.info(SUCCESS_COHORT_MSG, requestId, uuid, source))
                    .switchIfEmpty(Mono.fromCallable(() -> defaultCohortResponse(requestId, uuid, source))
                            .doOnNext(resp -> log.warn(NO_COHORT_FOUND_MSG, requestId, uuid, source)))
                    .onErrorResume(throwable -> {
                        log.error(ERROR_COHORT_MSG, requestId, uuid, source, throwable.getMessage());
                        return Mono.just(defaultCohortResponse(requestId, uuid, source));
                    })
                    .doFinally(signalType -> {
                        long duration = Instant.now().toEpochMilli() - startTime.toEpochMilli();
                        log.info(COHORT_DURATION_MSG, duration, signalType, requestId, uuid, source);
                    });
        }
  confidence: high
- id: EV-B-026
  file: "source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java"
  symbol: "getDwLastUpdateTs"
  start_line: 69
  end_line: 76
  line_status: exact
  observation: "toCohortResponse calls entity.getDwLastUpdateTs().toString() with no null check. A null column would throw inside map, and onErrorResume would turn it into the default response."
  excerpt: |2
        private CustomerCohortResponse toCohortResponse(String requestId, CohortEntity entity) {
            return CustomerCohortResponse.builder()
                    .requestId(requestId)
                    .updatedDate(entity.getDwLastUpdateTs().toString())
                    .customer(toCustomer(entity))
                    .metrics(toMetrics(entity))
                    .build();
        }
  confidence: high
- id: EV-B-027
  file: "source/src/main/java/com/safeway/ocrr/service/CustomerCohortService.java"
  symbol: "defaultCohortResponse"
  start_line: 102
  end_line: 117
  line_status: exact
  observation: "Default cohort response: requestId echoed, updatedDate = now (UTC), cohort Low, metrics all BigDecimal.ZERO."
  excerpt: |2
        private CustomerCohortResponse defaultCohortResponse(String requestId, String uuid, String source) {
            log.info(RETURNING_DEFAULT_COHORT_MSG, requestId, uuid, source);
            return CustomerCohortResponse.builder()
                    .requestId(requestId)
                    .updatedDate(now(UTC).toString())
                    .customer(Customer.builder()
                            .customeruuid(uuid)
                            .customerCohort(DEFAULT_COHORT)
                            .build())
                    .metrics(Metric.builder()
                            .totalSales(BigDecimal.ZERO)
                            .totalOrdersRefundedPercent(BigDecimal.ZERO)
                            .totalAmountRefundedPercent(BigDecimal.ZERO)
                            .build())
                    .build();
        }
  confidence: high
- id: EV-B-028
  file: "source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java"
  symbol: "getPoliciesWithCache"
  start_line: 32
  end_line: 49
  line_status: exact
  observation: "Policy cache-aside with the same shape as channel. Differences: onErrorResume replaces any terminal error with a new NoPolicyConfigException WITHOUT the original cause, and no timeout() is applied."
  excerpt: |2
        private Flux<PolicyConfig> getPoliciesWithCache(String cacheKey, Supplier<Flux<PolicyConfig>> dbSupplier, String errorKey) {
            List<PolicyConfig> cached = policyConfigCache.getIfPresent(cacheKey);
            if (cached != null && !cached.isEmpty()) {
                log.info("Cache hit for the key {}", cacheKey);
                return Flux.fromIterable(cached);
            }
            log.warn("policy-config: fetching from db for the key: {}", cacheKey);
            return dbSupplier.get()
                    .collectList()
                    .doOnNext(list -> {
                        if (!CollectionUtils.isEmpty(list)) {
                            policyConfigCache.put(cacheKey, list);
                        }
                    })
                    .flatMapMany(list -> list.isEmpty() ? Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)) : Flux.fromIterable(list))
                    .retryWhen(getDefaultRetry())
                    .onErrorResume(throwable -> Flux.error(new NoPolicyConfigException(errorKey, NO_POLICY_GROUP_FOUND)));
        }
  confidence: high
- id: EV-B-029
  file: "source/src/main/java/com/safeway/ocrr/service/PolicyConfigService.java"
  symbol: "toParsedSpelExpression"
  start_line: 51
  end_line: 77
  line_status: exact
  observation: "getAllPolicy uses cache key ALL_POLICY. toPolicyConfig parses rule_expression with toParsedSpelExpression at load time. A parse failure throws InvalidRuleExpresionException inside map, and getPoliciesWithCache converts it to NoPolicyConfigException."
  excerpt: |2
        public Flux<PolicyConfig> getAllPolicy() {
            return getPoliciesWithCache(ALL_POLICY, () -> repository.findAllByIsActiveTrueOrderByPolicyGroupAscRuleOrderAsc().map(this::toPolicyConfig), "ALL");
        }

        private PolicyConfig toPolicyConfig(PolicyConfigEntity entity) {
            return PolicyConfig.builder()
                    .id(entity.getId())
                    .policyGroup(entity.getPolicyGroup())
                    .ruleType(entity.getRuleType())
                    .refundPct(entity.getRefundPct())
                    .refundAmt(entity.getRefundAmt())
                    .refundItems(entity.getRefundItems())
                    .lastUpdatedTs(entity.getLastUpdatedTs())
                    .lastUpdatedUser(entity.getLastUpdatedUser())
                    .ruleExpression(entity.getRuleExpression())
                    .largeOrderThreshold(entity.getLargeOrderThreshold())
                    .largeOrderAmountThreshold(entity.getLargeOrderAmountThreshold())
                    .isActive(entity.getIsActive())
                    .ruleOrder(entity.getRuleOrder())
                    .reason(entity.getReason())
                    .ruleName(entity.getRuleName())
                    .parsedRuleExpression(
                            toParsedSpelExpression(entity.getRuleExpression(),
                                    "policy config id: " + entity.getId() + ", policy-group: " + entity.getPolicyGroup() + ", rule-type: " + entity.getRuleType()
                            )
                    )
                    .build();
  confidence: high
- id: EV-B-030
  file: "source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java"
  symbol: "timeout"
  start_line: 52
  end_line: 78
  line_status: exact
  observation: "getRefundQualification: null request, or refund category with empty items -> Mono.error(IllegalArgumentException). Otherwise Mono.zip subscribes to three sources concurrently: cohort (refundId passed as requestId, refundOrigin as source), channel configs (collectList) and all policies (collectList). Then map(buildQualificationResponse), timeout(5s) over the whole zip, and onErrorResume, which logs and delegates to handleError (the error is re-emitted). No retry at this level. Retries inside the channel and policy services (3 attempts, 2s minimum backoff) run within this 5s timeout."
  excerpt: |2
        public Mono<RefundQualificationResponse> getRefundQualification(RefundQualificationRequest request) {
            if (request == null) {
                log.warn("Validation failed: RefundQualificationRequest is null");
                return Mono.error(new IllegalArgumentException("RefundQualificationRequest cannot be null"));
            }
            if (equalsIgnoreCase(request.getRefundCategory(), REFUND_CATEGORY) && CollectionUtils.isEmpty(request.getItems())) {
                log.warn("Validation failed: Items empty for refund category");
                return Mono.error(new IllegalArgumentException("Invalid payload - items cannot be empty for refund category"));
            }
            String orderId = request.getOrderId();
            String refundId = request.getRefundId();
            String refundOrigin = request.getRefundOrigin();
            String customerUuid = request.getCustomeruuid();
            log.info(FETCHING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin);

            return Mono.zip(
                            cohortService.getCustomerCohort(refundId, refundOrigin, customerUuid),
                            channelConfigService.getChannelConfigurationByChannel(refundOrigin).collectList(),
                            policyConfigService.getAllPolicy().collectList()
                    )
                    .map(tuple -> buildQualificationResponse(request, tuple))
                    .timeout(ofSeconds(TIMEOUT_SECONDS))
                    .onErrorResume(throwable -> {
                        log.error(ERROR_PROCESSING_REFUND_QUALIFICATION_MSG, orderId, refundId, customerUuid, refundOrigin, throwable);
                        return handleError(refundId, refundOrigin, customerUuid, throwable);
                    });
        }
  confidence: high
- id: EV-B-031
  file: "source/src/main/java/com/safeway/ocrr/service/RefundQualificationService.java"
  symbol: "toPolicyGroup"
  start_line: 84
  end_line: 112
  line_status: exact
  observation: "In-memory policy filtering by the cohort policyGroup (defaults to Standard), then DecisionHelper.decide. No I/O."
  excerpt: |2
        private RefundQualificationResponse buildQualificationResponse(
                RefundQualificationRequest request, Tuple3<CustomerCohortResponse, List<ChannelConfig>, List<PolicyConfig>> tuple) {
            CustomerCohortResponse cohort = tuple.getT1();
            List<ChannelConfig> channelConfigs = tuple.getT2();
            List<PolicyConfig> allPolicies = tuple.getT3();

            String policyGroup = toPolicyGroup(cohort);
            List<PolicyConfig> filteredPolicies = toFilteredPolicies(allPolicies, policyGroup);

            return helper.decide(request, cohort, filteredPolicies, channelConfigs);
        }

        /**
         * Filters policies by policy group with case-insensitive matching.     *
         */
        private List<PolicyConfig> toFilteredPolicies(List<PolicyConfig> allPolicies, String policyGroup) {
            return allPolicies.stream()
                    .filter(pc -> policyGroup.equalsIgnoreCase(pc.getPolicyGroup()))
                    .toList();
        }

        /**
         * Extracts policy group from cohort with safe null-handling.
         */
        private String toPolicyGroup(CustomerCohortResponse cohort) {
            return cohort != null && cohort.getCustomer() != null && cohort.getCustomer().getPolicyGroup() != null
                    ? cohort.getCustomer().getPolicyGroup()
                    : STANDARD_POLICY_GROUP;
        }
  confidence: high
- id: EV-B-032
  file: "source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java"
  symbol: "StandardEvaluationContext"
  start_line: 41
  end_line: 74
  line_status: exact
  observation: "decide is in-memory rule evaluation: appeasement bypass, policy-approved reason-code bypass, then SpEL evaluation with a new StandardEvaluationContext per call (no shared mutable state)."
  excerpt: |2
        public RefundQualificationResponse decide(RefundQualificationRequest request, CustomerCohortResponse cohort,
                                                  List<PolicyConfig> policyConfigs, List<ChannelConfig> channelConfigs) {
            RefundQualificationResponse response = toDefaultRefundQualificationResponse(request, cohort);
            if (canSkipEvaluation(request)) {
                String policyRuleName = BYPASS + APPEASEMENT_CATEGORY;
                String channelRuleName = normalizeChannel(request.getRefundOrigin()) + PASSTHROUGH;
                response.setRefundQualificationDecision(Decision.APPROVED.value());
                response.setRefundStatusDecision(Decision.APPROVED.value());
                response.setMatchedCohortPolicyRule(policyRuleName);
                response.setMatchedChannelRule(channelRuleName);
                log.info(SKIP_EVALUATION_MSG, request.getOrderId(), request.getRefundId(), request.getCustomeruuid(), request.getRefundOrigin(), policyRuleName, channelRuleName);
                return response;
            }

            if (canSkipPolicyEvaluation(request)) {
                String policyRuleName = BYPASS + toPolicyApprovedReason(request);
                response.setRefundQualificationDecision(Decision.APPROVED.value());
                response.setMatchedCohortPolicyRule(policyRuleName);
                log.info(SKIP_POLICY_EVALUATION_MSG, request.getOrderId(), request.getRefundId(), request.getCustomeruuid(), request.getRefundOrigin(), policyRuleName);
                return addChannelBasedDecision(request, response, channelConfigs);
            }

            final int fulfilledItemQuantity = request.getFulfilledItemQuantity() != null ? request.getFulfilledItemQuantity() : ZERO;
            final BigDecimal refundPct = coalesce(request.getTotalRefundPercent());
            final BigDecimal refundAmt = coalesce(request.getTotalRefundAmount());
            final BigDecimal totalAmount = coalesce(request.getTotalAmount());
            final int refundItems = request.getTotalItemsForRefund() != null ? request.getTotalItemsForRefund() : ZERO;
            final boolean isLargeOrder = isLargeOrder(fulfilledItemQuantity, totalAmount, policyConfigs);

            final StandardEvaluationContext context = new StandardEvaluationContext();
            context.setVariable("isLargeOrder", isLargeOrder);
            context.setVariable("refundPct", refundPct);
            context.setVariable("refundAmt", refundAmt);
            context.setVariable("refundItems", refundItems);
  confidence: high
- id: EV-B-033
  file: "source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java"
  symbol: "toDefaultRefundQualificationResponse"
  start_line: 212
  end_line: 234
  line_status: exact
  observation: "Builds the base response. Dereferences cohort.getCustomer() and cohort.getMetrics() with no null checks and computes slaDueDate from properties.getSlaDays()."
  excerpt: |2
        public RefundQualificationResponse toDefaultRefundQualificationResponse(RefundQualificationRequest request, CustomerCohortResponse cohort) {
            String createdAt = OffsetDateTime.now(ZoneOffset.UTC).format(DateTimeFormatter.ISO_OFFSET_DATE_TIME);
            RefundQualificationResponse response = new RefundQualificationResponse();
            response.setRefundId(request.getRefundId());
            response.setTotalRefundAmount(request.getTotalRefundAmount());
            response.setOrderId(request.getOrderId());
            response.setTotalItemsForRefund(request.getTotalItemsForRefund());
            response.setFulfilledItemQuantity(request.getFulfilledItemQuantity());
            response.setRefundOrigin(request.getRefundOrigin());
            response.setCustomeruuid(request.getCustomeruuid());
            response.setFullOrderRefund(request.isFullOrderRefund());
            response.setItems(request.getItems());
            response.setSlaDueDate(calculateSlaDueDate(createdAt, properties.getSlaDays()));
            response.setHouseholdId(toHouseHoldId(cohort));
            response.setCustomerCohort(cohort.getCustomer().getCustomerCohort());
            response.setTotalSales(cohort.getMetrics().getTotalSales());
            response.setTotalOrdersRefundedPercent(cohort.getMetrics().getTotalOrdersRefundedPercent());
            response.setTotalAmountRefundedPercent(cohort.getMetrics().getTotalAmountRefundedPercent());
            response.setTotalAmount(request.getTotalAmount());
            response.setTotalRefundPercent(request.getTotalRefundPercent());
            response.setRefundCategory(request.getRefundCategory());
            return response;
        }
  confidence: high
- id: EV-B-034
  file: "source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java"
  symbol: "NO_MATCHING_CHANNEL_RULE"
  start_line: 280
  end_line: 293
  line_status: exact
  observation: "When no channel rule matches, or the channel config list is empty, the status decision defaults to PENDING, escalated to 'SD Review'."
  excerpt: |2
            if (matchedConfig != null) {
                response.setRefundStatusDecision(resolveChannelDecision(matchedConfig.getDecision(), response));
                response.setRefundEscalatedTo(resolveChannelEscalatedTo(matchedConfig.getEscalationSystem(), response));
                response.setRefundStatusDecisionReason(resolveChannelReason(matchedConfig.getReason(), response));
                response.setMatchedChannelRule(matchedConfig.getRuleName());
            } else {
                log.info(NO_MATCHING_CHANNEL_MSG,
                        request.getOrderId(), request.getRefundId(), request.getCustomeruuid(), request.getRefundOrigin());
                response.setRefundStatusDecision(Decision.PENDING.value());
                response.setRefundEscalatedTo(DEFAULT_ESCALATED_TO);
                response.setRefundStatusDecisionReason("Defaulted to PENDING as no channel rule matched");
                response.setMatchedChannelRule(NO_MATCHING_CHANNEL_RULE);
            }
            return response;
  confidence: high
- id: EV-B-035
  file: "source/src/main/java/com/safeway/ocrr/utils/DecisionHelper.java"
  symbol: "isLogSampled"
  start_line: 400
  end_line: 403
  line_status: exact
  observation: "Log sampling: when logSamplingEnabled is false, matched-rule details are always logged; otherwise logged when ThreadLocalRandom < logSampleRate. Applies only to the matched-rule INFO logs (DecisionHelper lines 76, 87 and 268)."
  excerpt: |2
        private boolean isLogSampled() {
            if (!properties.isLogSamplingEnabled()) return true;
            return ThreadLocalRandom.current().nextDouble() < properties.getLogSampleRate();
        }
  confidence: high
- id: EV-B-036
  file: "source/src/main/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCache.java"
  symbol: "@RefreshScope"
  start_line: 15
  end_line: 39
  line_status: exact
  observation: "@RefreshScope component that copies properties.getPolciyApprovedReasonCodes() into an instance field at @PostConstruct. containsKey and getValue fall back to DEFAULT_REASON. In-memory and configuration-sourced, with no DB access."
  excerpt: |2
    @Slf4j
    @Component
    @RefreshScope
    public class PolicyApprovedReasonCodesCache {

        @Autowired
        private QualificationProperties properties;

        @Getter
        private Map<String, String> policyApprovedReasonCodes;

        @PostConstruct
        public void init() {
            this.policyApprovedReasonCodes = properties.getPolciyApprovedReasonCodes();
        }

        public boolean containsKey(String reasonCode) {
            return policyApprovedReasonCodes != null && policyApprovedReasonCodes.containsKey(reasonCode);
        }

        public String getValue(String reasonCode) {
            if (policyApprovedReasonCodes == null) return DEFAULT_REASON;
            String value = policyApprovedReasonCodes.get(reasonCode);
            return value != null ? value : DEFAULT_REASON;
        }
  confidence: high
- id: EV-B-037
  file: "source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java"
  symbol: "objectMapper"
  start_line: 35
  end_line: 40
  line_status: exact
  observation: "Static final ObjectMapper and DateTimeFormatter. src/main has no non-final static fields (count 0) and no ThreadLocal (count 0)."
  excerpt: |2
    @Slf4j
    public class QualificationUtils {

        private static final ObjectMapper objectMapper = new ObjectMapper();
        private static final DateTimeFormatter UTC_FORMATTER = DateTimeFormatter.ofPattern("yyyy-MM-dd'T'HH:mm:ss'Z'")
                .withZone(ZoneId.of("UTC"));
  confidence: high
- id: EV-B-038
  file: "source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java"
  symbol: "getDefaultRetry"
  start_line: 42
  end_line: 74
  line_status: exact
  observation: "isTransientError returns false for BadSqlGrammarException and for messages containing 'login failed', 'authentication failed', 'password' or 'invalid credentials'. It returns true only for java.net.SocketException or messages containing 'connection reset', 'connection unexpectedly closed', 'connection has been closed by peer' or 'connection closed'. getDefaultRetry = Retry.backoff(3, 2s) filtered by isTransientError, with a WARN log before each retry. Timeout types (pool acquire or connect timeouts) are not listed by type; they are retried only if their message contains one of the listed substrings."
  excerpt: |2
        /**
         * Determines if an error is transient and worth retrying.
         * Returns false for SQL grammar errors and authentication failures.
         * Returns true for network-related errors.
         */
        public static boolean isTransientError(Throwable throwable) {
            // Do not retry for bad SQL grammar
            if (throwable instanceof BadSqlGrammarException) {
                return false;
            }
            String message = Optional.ofNullable(throwable.getMessage()).orElse(EMPTY).toLowerCase();
            // Do not retry for authentication failures
            if (message.contains("login failed") ||
                    message.contains("authentication failed") ||
                    message.contains("password") ||
                    message.contains("invalid credentials")) {
                return false;
            }
            // Retry for network-related errors
            return throwable instanceof java.net.SocketException
                    || message.contains("connection reset")
                    || message.contains("connection unexpectedly closed")
                    || message.contains("connection has been closed by peer")
                    || message.contains("connection closed");
        }

        public static Retry getDefaultRetry() {
            return Retry.backoff(MAX_RETRY_ATTEMPTS, Duration.ofSeconds(RETRY_BACKOFF_SECONDS))
                    .doBeforeRetry(retrySignal ->
                            log.warn("Retrying DB operation, attempt {} due to error: {}", retrySignal.totalRetries() + 1, retrySignal.failure().toString())
                    )
                    .filter(QualificationUtils::isTransientError);
        }
  confidence: high
- id: EV-B-039
  file: "source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java"
  symbol: "handleError"
  start_line: 83
  end_line: 109
  line_status: exact
  observation: "handleError: BadSqlGrammarException -> DBException (500 via handler); TimeoutException, IncorrectResultSizeDataAccessException and every other error are logged and re-emitted unchanged."
  excerpt: |2
        /**
         * Handles errors and logs them appropriately.
         * Returns a Mono error with the correct exception type.
         */
        public static <T> Mono<T> handleError(String requestId, String source, String uuid, Throwable throwable) {
            if (throwable instanceof BadSqlGrammarException) {
                logError(requestId, source, uuid, throwable, BAD_SQL_GRAMMAR);
                return Mono.error(new DBException(requestId, BAD_SQL_GRAMMAR));
            }
            if (throwable instanceof TimeoutException) {
                logError(requestId, source, uuid, throwable, TIMEOUT_EXCEPTION);
                return Mono.error(throwable);
            }
            if (throwable instanceof IncorrectResultSizeDataAccessException) {
                logError(requestId, source, uuid, throwable, NON_UNIQUE_RESULT_EXCEPTION);
                return Mono.error(throwable);
            }
            logError(requestId, source, uuid, throwable, UNEXPECTED_EXCEPTION);
            return Mono.error(throwable);
        }

        /**
         * Centralized error logging for DB operations.
         */
        public static void logError(String requestId, String source, String uuid, Throwable throwable, String message) {
            log.error(ERROR_LOG_PATTERN, requestId, source, uuid, message, throwable != null ? throwable.getMessage() : EMPTY);
        }
  confidence: high
- id: EV-B-040
  file: "source/src/main/java/com/safeway/ocrr/utils/QualificationUtils.java"
  symbol: "evaluateRule"
  start_line: 124
  end_line: 163
  line_status: exact
  observation: "toParsedSpelExpression wraps parse failures in InvalidRuleExpresionException. toChannelConfig parses the channel rule at mapping time. evaluateRule catches evaluation exceptions, logs them and returns false (no match)."
  excerpt: |2
        public static Expression toParsedSpelExpression(String ruleExpression, String contextInfo) {
            try {
                return new SpelExpressionParser().parseExpression(ruleExpression);
            } catch (Exception e) {
                throw new InvalidRuleExpresionException("Failed to parse rule expression: " + ruleExpression + " context: " + contextInfo, e);
            }
        }

        public static ChannelConfig toChannelConfig(ChannelConfigEntity entity) {
            return ChannelConfig.builder()
                    .id(entity.getId())
                    .channel(entity.getChannel())
                    .ruleExpression(entity.getRuleExpression())
                    .decision(entity.getDecision())
                    .escalationSystem(entity.getEscalationSystem())
                    .reason(entity.getReason())
                    .ruleOrder(entity.getRuleOrder())
                    .isActive(entity.getIsActive())
                    .c1Threshold(entity.getC1Threshold())
                    .c2Threshold(entity.getC2Threshold())
                    .c3Threshold(entity.getC3Threshold())
                    .c4Threshold(entity.getC4Threshold())
                    .parsedRuleExpression(
                            toParsedSpelExpression(entity.getRuleExpression(),
                                    "channel config id: " + entity.getId() + ", channel: " + entity.getChannel()
                            )
                    )
                    .ruleName(entity.getRuleName())
                    .build();
        }

        public static <T> boolean evaluateRule(T config, StandardEvaluationContext context, Function<T, Expression> parsedExpression) {
            Expression expr = parsedExpression.apply(config);
            try {
                return Boolean.TRUE.equals(expr.getValue(context, Boolean.class));
            } catch (Exception e) {
                log.error("SpEL evaluation failed for config: {} with error: {}", config, e.getMessage());
                return false;
            }
        }
  confidence: high
- id: EV-B-041
  file: "source/src/main/java/com/safeway/ocrr/enums/RefundOriginType.java"
  symbol: "ORIGIN_LOOKUP"
  start_line: 25
  end_line: 33
  line_status: exact
  observation: "Static unmodifiable lookup map built once in a static initializer (immutable)."
  excerpt: |2
        private static final Map<String, RefundOriginType> ORIGIN_LOOKUP;

        static {
            Map<String, RefundOriginType> map = new HashMap<>();
            for (RefundOriginType t : RefundOriginType.values()) {
                map.put(t.value, t);
            }
            ORIGIN_LOOKUP = Collections.unmodifiableMap(map);
        }
  confidence: high
- id: EV-B-042
  file: "source/src/main/java/com/safeway/ocrr/exception/DBException.java"
  symbol: "DBException"
  start_line: 5
  end_line: 12
  line_status: exact
  observation: "RuntimeException carrying requestId. Created only in QualificationUtils.handleError for BadSqlGrammarException (search: 1 construction site)."
  excerpt: |2
    @Getter
    public class DBException extends RuntimeException {
        private final String requestId;

        public DBException(String requestId, String message) {
            super(message);
            this.requestId = requestId;
        }
  confidence: high
- id: EV-B-043
  file: "source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java"
  symbol: "handleDBException"
  start_line: 18
  end_line: 44
  line_status: exact
  observation: "@RestControllerAdvice. NoCohortFoundException -> 404 body (timestamp, path, status, error, requestId, uuid). DBException -> 500 with error text BAD_SQL_GRAMMAR and requestId."
  excerpt: |2
    @RestControllerAdvice
    @Slf4j
    public class GlobalExceptionHandler {

        @ExceptionHandler(NoCohortFoundException.class)
        public ResponseEntity<Map<String, Object>> handleNoCohortFound(NoCohortFoundException ex, ServerHttpRequest request) {
            Map<String, Object> body = new LinkedHashMap<>();
            body.put("timestamp", Instant.now().toString());
            body.put("path", request.getPath().value());
            body.put("status", HttpStatus.NOT_FOUND.value());
            body.put("error", ex.getMessage());
            body.put("requestId", ex.getRequestId());
            body.put("uuid", ex.getUuid());
            return new ResponseEntity<>(body, HttpStatus.NOT_FOUND);
        }

        @ExceptionHandler(DBException.class)
        public ResponseEntity<Map<String, Object>> handleDBException(DBException ex, ServerHttpRequest request) {
            log.error("GlobalExceptionHandler: Handling DBException for requestId: {}, message: {}", ex.getRequestId(), ex.getMessage());
            Map<String, Object> body = new LinkedHashMap<>();
            body.put("timestamp", java.time.OffsetDateTime.now().toString());
            body.put("path", request.getPath().value());
            body.put("status", 500);
            body.put("error", BAD_SQL_GRAMMAR);
            body.put("requestId", ex.getRequestId());
            return ResponseEntity.status(500).body(body);
        }
  confidence: high
- id: EV-B-044
  file: "source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java"
  symbol: "handleNoChannelConfig"
  start_line: 46
  end_line: 68
  line_status: exact
  observation: "IncorrectResultSizeDataAccessException -> 500 'Non-unique result returned from database query' with details. NoChannelConfigException -> 500 'No channel config found in db' with details = exception message."
  excerpt: |2
        @ExceptionHandler(IncorrectResultSizeDataAccessException.class)
        public ResponseEntity<Map<String, Object>> handleIncorrectResultSize(IncorrectResultSizeDataAccessException ex, ServerHttpRequest request) {
            log.error("GlobalExceptionHandler: Handling IncorrectResultSizeDataAccessException for path: {}, message: {}", request.getPath().value(), ex.getMessage());
            Map<String, Object> body = new LinkedHashMap<>();
            body.put("timestamp", OffsetDateTime.now().toString());
            body.put("path", request.getPath().value());
            body.put("status", 500);
            body.put("error", "Non-unique result returned from database query");
            body.put("details", ex.getMessage());
            return ResponseEntity.status(500).body(body);
        }

        @ExceptionHandler(NoChannelConfigException.class)
        public ResponseEntity<Map<String, Object>> handleNoChannelConfig(NoChannelConfigException ex, ServerHttpRequest request) {
            log.error("GlobalExceptionHandler: Handling NoChannelConfigException for path: {}, message: {}", request.getPath().value(), ex.getMessage());
            Map<String, Object> body = new LinkedHashMap<>();
            body.put("timestamp", OffsetDateTime.now().toString());
            body.put("path", request.getPath().value());
            body.put("status", 500);
            body.put("error", "No channel config found in db");
            body.put("details", ex.getMessage());
            return ResponseEntity.status(500).body(body);
        }
  confidence: high
- id: EV-B-045
  file: "source/src/main/java/com/safeway/ocrr/exception/GlobalExceptionHandler.java"
  symbol: "handleInvalidRuleExpression"
  start_line: 70
  end_line: 92
  line_status: exact
  observation: "NoPolicyConfigException -> 500; InvalidRuleExpresionException -> 500. The class has no handler for java.util.concurrent.TimeoutException, IllegalArgumentException, R2DBC or connection exceptions, retry-exhausted errors, or generic Exception/Throwable. Those fall through to the framework default WebFlux error handling."
  excerpt: |2
        @ExceptionHandler(NoPolicyConfigException.class)
        public ResponseEntity<Map<String, Object>> handleNoPolicyConfig(NoPolicyConfigException ex, ServerHttpRequest request) {
            log.error("GlobalExceptionHandler: Handling NoPolicyConfigException for path: {}, message: {}", request.getPath().value(), ex.getMessage());
            Map<String, Object> body = new LinkedHashMap<>();
            body.put("timestamp", OffsetDateTime.now().toString());
            body.put("path", request.getPath().value());
            body.put("status", 500);
            body.put("error", "No policy config found in db");
            body.put("details", ex.getMessage());
            return ResponseEntity.status(500).body(body);
        }

        @ExceptionHandler(InvalidRuleExpresionException.class)
        public ResponseEntity<Map<String, Object>> handleInvalidRuleExpression(InvalidRuleExpresionException ex, ServerHttpRequest request) {
            log.error("GlobalExceptionHandler: Handling InvalidRuleExpressionException for path: {}, message: {}", request.getPath().value(), ex.getMessage());
            Map<String, Object> body = new LinkedHashMap<>();
            body.put("timestamp", OffsetDateTime.now().toString());
            body.put("path", request.getPath().value());
            body.put("status", 500);
            body.put("error", "Invalid rule expression in configuration");
            body.put("details", ex.getMessage());
            return ResponseEntity.status(500).body(body);
        }
  confidence: high
- id: EV-B-046
  file: "source/src/main/java/com/safeway/ocrr/exception/NoCohortFoundException.java"
  symbol: "NoCohortFoundException"
  start_line: 6
  end_line: 15
  line_status: exact
  observation: "Defined and mapped to 404 by the handler, but never instantiated in src/main ('new NoCohortFoundException' count 0)."
  excerpt: |2
    @Getter
    public class NoCohortFoundException extends RuntimeException {
        private final String requestId;
        private final String uuid;

        public NoCohortFoundException(String requestId, String uuid, String message) {
            super(message);
            this.requestId = requestId;
            this.uuid = uuid;
        }
  confidence: high
- id: EV-B-047
  file: "source/src/main/java/com/safeway/ocrr/exception/NoChannelConfigException.java"
  symbol: "NoChannelConfigException"
  start_line: 5
  end_line: 17
  line_status: exact
  observation: "RuntimeException carrying policyGroup (callers pass the channel cache key); one constructor keeps the cause."
  excerpt: |2
    @Getter
    public class NoChannelConfigException extends RuntimeException {
        private final String policyGroup;

        public NoChannelConfigException(String policyGroup, String message) {
            super(message);
            this.policyGroup = policyGroup;
        }

        public NoChannelConfigException(String policyGroup, String message, Throwable cause) {
            super(message, cause);
            this.policyGroup = policyGroup;
        }
  confidence: high
- id: EV-B-048
  file: "source/src/main/java/com/safeway/ocrr/exception/NoPolicyConfigException.java"
  symbol: "NoPolicyConfigException"
  start_line: 5
  end_line: 17
  line_status: exact
  observation: "RuntimeException carrying policyGroup; one constructor keeps the cause, but PolicyConfigService uses the cause-less constructor."
  excerpt: |2
    @Getter
    public class NoPolicyConfigException extends RuntimeException {
        private final String policyGroup;

        public NoPolicyConfigException(String policyGroup, String message) {
            super(message);
            this.policyGroup = policyGroup;
        }

        public NoPolicyConfigException(String policyGroup, String message, Throwable cause) {
            super(message, cause);
            this.policyGroup = policyGroup;
        }
  confidence: high
- id: EV-B-049
  file: "source/src/main/java/com/safeway/ocrr/exception/InvalidRuleExpresionException.java"
  symbol: "InvalidRuleExpresionException"
  start_line: 5
  end_line: 9
  line_status: exact
  observation: "RuntimeException for SpEL parse failures."
  excerpt: |2
    @Getter
    public class InvalidRuleExpresionException extends RuntimeException {
        public InvalidRuleExpresionException(String message, Throwable cause) {
            super(message, cause);
        }
  confidence: high
- id: EV-B-050
  file: "source/src/main/java/com/safeway/ocrr/modal/RefundQualificationRequest.java"
  symbol: "RefundQualificationRequest"
  start_line: 11
  end_line: 28
  line_status: exact
  observation: "Request model (Lombok @Data). No jakarta.validation constraint annotations on any field, so @Valid on the controller enforces no field constraints. Business identifiers: orderId, refundId, customeruuid. No idempotency key or request ID field."
  excerpt: |2
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    public class RefundQualificationRequest {
        private String orderId;
        private String refundId;
        private Integer fulfilledItemQuantity;   // total items in the order that are fulfilled
        private Integer totalItemsForRefund;     // (current + history) number of items for refund
        private BigDecimal totalRefundAmount;    // (current + history) refund amount
        private BigDecimal totalRefundPercent;   //(total_refund_amount (current+history) / orderTotal *100
        private String customeruuid;
        private String refundOrigin;             // for channel based rule
        @JsonProperty("isFullOrderRefund")
        private boolean isFullOrderRefund;
        private List<Item> items;
        private BigDecimal totalAmount;
        private String refundCategory;           //  "refund"/"appeasement"
    }
  confidence: high
- id: EV-B-051
  file: "source/src/main/java/com/safeway/ocrr/modal/Item.java"
  symbol: "Item"
  start_line: 11
  end_line: 27
  line_status: exact
  observation: "Line item model used in the request and response (reasonCode, imageAIStatus, isRestrictedItem, amount)."
  excerpt: |2
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public class Item {
        private String itemCode;
        private String entryId;
        private int quantity;
        private BigDecimal amount;
        private String imageUrl;
        private double relevancyScore;
        private boolean refundEligible;
        @JsonProperty("isRestrictedItem")
        private boolean isRestrictedItem;
        private String imageAIStatus;
        private String reasonCode;
    }
  confidence: high
- id: EV-B-052
  file: "source/src/main/java/com/safeway/ocrr/modal/RefundQualificationResponse.java"
  symbol: "RefundQualificationResponse"
  start_line: 12
  end_line: 48
  line_status: exact
  observation: "Response model echoing request data plus cohort data and decision fields (refundQualificationDecision, refundStatusDecision, refundEscalatedTo, slaDueDate, matched rules)."
  excerpt: |2
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public class RefundQualificationResponse {
        private String orderId;
        private String refundId;
        private Integer fulfilledItemQuantity;

        private BigDecimal refundAmount;
        private Integer totalItemsForRefund;
        private BigDecimal totalRefundAmount;
        private BigDecimal totalRefundPercent;
        private String customeruuid;
        private String refundOrigin;
        @JsonProperty("isFullOrderRefund")
        private boolean isFullOrderRefund;
        private List<Item> items;

        //cohort data
        private Long householdId;
        private String customerCohort;
        private BigDecimal totalSales;
        private BigDecimal totalOrdersRefundedPercent;
        private BigDecimal totalAmountRefundedPercent;

        //qualification data
        private String refundQualificationDecision;
        private String refundQualificationDecisionReason;
        private String refundStatusDecision;
        private String refundStatusDecisionReason;
        private String refundEscalatedTo;
        private String slaDueDate;
        private BigDecimal totalAmount;
        private String refundCategory;
        private String matchedChannelRule;
        private String matchedCohortPolicyRule;
  confidence: high
- id: EV-B-053
  file: "source/src/main/java/com/safeway/ocrr/modal/CustomerCohortResponse.java"
  symbol: "CustomerCohortResponse"
  start_line: 9
  end_line: 19
  line_status: exact
  observation: "Cohort response model: requestId, updatedDate, customer, metrics."
  excerpt: |2
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    @Builder
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public class CustomerCohortResponse {
        private String requestId;
        private String updatedDate;
        private Customer customer;
        private Metric metrics;
    }
  confidence: high
- id: EV-B-054
  file: "source/src/main/java/com/safeway/ocrr/modal/Customer.java"
  symbol: "@JsonIgnore"
  start_line: 10
  end_line: 25
  line_status: exact
  observation: "Customer model; policyGroup, loyaltyTier and riskTier are @JsonIgnore (internal only)."
  excerpt: |2
    @Data
    @AllArgsConstructor
    @NoArgsConstructor
    @Builder
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public class Customer {
        private String customeruuid;
        private Long householdId;
        private String customerCohort;
        @JsonIgnore
        private String policyGroup;
        @JsonIgnore
        private String loyaltyTier;
        @JsonIgnore
        private String riskTier;
    }
  confidence: high
- id: EV-B-055
  file: "source/src/main/java/com/safeway/ocrr/properties/DbProperties.java"
  symbol: "@ConfigurationProperties(\"db\")"
  start_line: 7
  end_line: 17
  line_status: exact
  observation: "Binds db.* (username, password, host, dbname, driver, url). R2dbcConfig reads only url, username and password. The values are external (not in application.yml)."
  excerpt: |2
    @ConfigurationProperties("db")
    @Data
    @Configuration
    public class DbProperties {
        private String username;
        private String password;
        private String host;
        private String dbname;
        private String driver;
        private String url;
    }
  confidence: high
- id: EV-B-056
  file: "source/src/main/java/com/safeway/ocrr/properties/QualificationProperties.java"
  symbol: "@RefreshScope"
  start_line: 11
  end_line: 21
  line_status: exact
  observation: "Binds refund-qualification.* under @RefreshScope: slaDays, cohortMapping, logSamplingEnabled (default false), logSampleRate (default 0.1), polciyApprovedReasonCodes."
  excerpt: |2
    @Configuration
    @RefreshScope
    @ConfigurationProperties(prefix = "refund-qualification")
    @Data
    public class QualificationProperties {
        private int slaDays;
        private Map<String, String> cohortMapping = new HashMap<>();
        private boolean logSamplingEnabled = false;
        private double logSampleRate = 0.1;
        private Map<String, String> polciyApprovedReasonCodes;
    }
  confidence: high
- id: EV-B-057
  file: "source/src/main/resources/application.yml"
  symbol: "log-sample-rate"
  start_line: 11
  end_line: 18
  line_status: exact
  observation: "Repository-local refund-qualification values: sla-days 2, cohort-mapping Standard/Moderate/Restricted -> Low/Medium/High, log-sampling-enabled false, log-sample-rate 0.1."
  excerpt: |2
    refund-qualification:
      sla-days: 2
      cohort-mapping:
        Standard: Low
        Moderate: Medium
        Restricted: High
      log-sampling-enabled: false
      log-sample-rate: 0.1
  confidence: high
- id: EV-B-058
  file: "source/src/main/resources/application.yml"
  symbol: "poolMaxSize"
  start_line: 25
  end_line: 27
  line_status: exact
  observation: "Repository-local pool values: poolInitialSize 1, poolMaxSize 10, maxIdleTime 20 (minutes per R2dbcConfig). maxAcquireTimeSeconds, maxCreateConnectionTimeSeconds and maxLifeTimeMinutes are not set in the repository, so the @Value defaults 5/10/30 apply unless the config server supplies them."
  excerpt: |2
    poolInitialSize: 1
    poolMaxSize: 10
    maxIdleTime: 20
  confidence: high
- id: EV-B-059
  file: "source/src/main/resources/bootstrap.yml"
  symbol: "westus"
  start_line: 4
  end_line: 9
  line_status: exact
  observation: "The only region-like literal in src/main is the default Spring Cloud Config URI host, which contains 'westus' (overridable by CONFIG_SERVER_ENDPOINT). spring.webflux.base-path = ${APP_CONTEXT_PATH:/}. No region-aware Java code (count 0)."
  excerpt: |2
      cloud:
        config:
          enabled: true
          uri: ${CONFIG_SERVER_ENDPOINT:https://ocrr.dev.westus.aks.az.albertsons.com/ocrr-configserver/}
      webflux:
        base-path: ${APP_CONTEXT_PATH:/}
  confidence: high
- id: EV-B-060
  file: "source/pom.xml"
  symbol: "junit"
  start_line: 109
  end_line: 113
  line_status: exact
  observation: "junit:junit (JUnit 4) is a test dependency alongside spring-boot-starter-test (JUnit 5). The pom declares no junit-vintage-engine ('vintage' count 0)."
  excerpt: |2
            <dependency>
                <groupId>junit</groupId>
                <artifactId>junit</artifactId>
                <scope>test</scope>
            </dependency>
  confidence: high
- id: EV-B-061
  file: "source/src/test/java/com/safeway/ocrr/controller/CustomerCohortControllerTest.java"
  symbol: "@WebFluxTest"
  start_line: 17
  end_line: 27
  line_status: exact
  observation: "JUnit 4 @RunWith(MockitoJUnitRunner.class) combined with @WebFluxTest(CustomerCohortController.class). WebTestClient is @Autowired while the service is a Mockito @Mock/@InjectMocks, not @MockBean."
  excerpt: |2
    @WebFluxTest(CustomerCohortController.class)
    @RunWith(MockitoJUnitRunner.class)
    public class CustomerCohortControllerTest {
        @Autowired
        private WebTestClient webTestClient;

        @Mock
        private CustomerCohortService customerCohortService;

        @InjectMocks
        private CustomerCohortController customerCohortController;
  confidence: high
- id: EV-B-062
  file: "source/src/test/java/com/safeway/ocrr/controller/CustomerCohortControllerTest.java"
  symbol: "isNotFound"
  start_line: 55
  end_line: 69
  line_status: exact
  observation: "Expects 404 when the service returns Mono.empty(). src/main has no empty-to-404 mapping for this endpoint."
  excerpt: |2
        @Test
        public void testGetCustomerCohort_NotFound() {
            String requestId = "req123";
            String source = "testSource";
            String uuid = "uuidNotFound";
            Mockito.when(customerCohortService.getCustomerCohort(requestId, source, uuid))
                    .thenReturn(Mono.empty());

            webTestClient.get()
                    .uri("/cohort/{uuid}", uuid)
                    .header("requestId", requestId)
                    .header("source", source)
                    .exchange()
                    .expectStatus().isNotFound(); // or .is4xxClientError() if you expect any 4xx
        }
  confidence: high
- id: EV-B-063
  file: "source/src/test/java/com/safeway/ocrr/service/CustomerCohortServiceTest.java"
  symbol: "TimeoutException"
  start_line: 59
  end_line: 84
  line_status: exact
  observation: "JUnit 4 + Mockito + StepVerifier. A repository Mono.error(TimeoutException) and a RuntimeException('DB error') are both expected to produce the default 'Low' cohort. Mock-level fault-path tests, with no real DB or virtual-time timing."
  excerpt: |2
        @Test
        public void testGetCustomerCohort_Timeout() {
            String requestId = "req123";
            String source = "testSource";
            String uuid = "uuidTimeout";
            Mockito.when(cohortRepository.findByCustomerUuid(uuid))
                    .thenReturn(Mono.error(new TimeoutException("Timeout")));
            StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))
                    .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && "Low".equals(resp.getCustomer().getCustomerCohort()))
                    .expectComplete()
                    .verify();
        }

        @Test
        public void testGetCustomerCohort_OtherError() {
            String requestId = "req123";
            String source = "testSource";
            String uuid = "uuidError";
            RuntimeException runtimeException = new RuntimeException("DB error");
            Mockito.when(cohortRepository.findByCustomerUuid(uuid))
                    .thenReturn(Mono.error(runtimeException));
            StepVerifier.create(customerCohortService.getCustomerCohort(requestId, source, uuid))
                    .expectNextMatches(resp -> resp != null && resp.getRequestId().equals(requestId) && "Low".equals(resp.getCustomer().getCustomerCohort()))
                    .expectComplete()
                    .verify();
        }
  confidence: high
- id: EV-B-064
  file: "source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java"
  symbol: "MockitoExtension"
  start_line: 23
  end_line: 34
  line_status: exact
  observation: "JUnit 5 + MockitoExtension unit test of RefundQualificationService with all collaborators mocked."
  excerpt: |2
    @ExtendWith(MockitoExtension.class)
    class RefundQualificationServiceTest {
        @Mock
        DecisionHelper helper;
        @Mock
        CustomerCohortService cohortService;
        @Mock
        PolicyConfigService policyConfigService;
        @Mock
        ChannelConfigService channelConfigService;
        @InjectMocks
        RefundQualificationService service;
  confidence: high
- id: EV-B-065
  file: "source/src/test/java/com/safeway/ocrr/service/RefundQualificationServiceTest.java"
  symbol: "testMonoZipError"
  start_line: 80
  end_line: 89
  line_status: exact
  observation: "Error propagation test: a cohort error is propagated as an error. No test exercises timeout(5s) (no virtual time, no delayed publisher)."
  excerpt: |2
        @Test
        void testMonoZipError() {
            when(cohortService.getCustomerCohort(anyString(), anyString(), anyString())).thenReturn(Mono.error(new RuntimeException("fail")));
            when(channelConfigService.getChannelConfigurationByChannel(anyString())).thenReturn(reactor.core.publisher.Flux.fromIterable(channels));
            when(policyConfigService.getAllPolicy()).thenReturn(reactor.core.publisher.Flux.fromIterable(policies));

            StepVerifier.create(service.getRefundQualification(request))
                    .expectErrorMatches(e -> e instanceof RuntimeException && e.getMessage().contains("fail"))
                    .verify();
        }
  confidence: high
- id: EV-B-066
  file: "source/src/test/java/com/safeway/ocrr/utils/DecisionHelperTest.java"
  symbol: "openMocks"
  start_line: 22
  end_line: 39
  line_status: exact
  observation: "JUnit 5 with manual MockitoAnnotations.openMocks. Business-rule tests of DecisionHelper (pure logic)."
  excerpt: |2
    class DecisionHelperTest {
        @Mock
        private QualificationProperties properties;

        @Mock
        private PolicyApprovedReasonCodesCache policyApprovedReasonCodesCache;

        @InjectMocks
        private DecisionHelper helper;

        private RefundQualificationRequest request;
        private CustomerCohortResponse cohort;
        private PolicyConfig policyConfig;
        private ChannelConfig channelConfig;

        @BeforeEach
        void setUp() {
            MockitoAnnotations.openMocks(this);
  confidence: high
- id: EV-B-067
  file: "source/src/test/java/com/safeway/ocrr/utils/PolicyApprovedReasonCodesCacheTest.java"
  symbol: "testOnRefreshReloadsReasonCodes"
  start_line: 35
  end_line: 45
  line_status: exact
  observation: "JUnit 5. Simulates a refresh by calling init() twice; no Spring RefreshScope context."
  excerpt: |2
        @Test
        void testOnRefreshReloadsReasonCodes() {
            Map<String, String> map1 = Map.of("RC1", "desc1");
            Map<String, String> map2 = Map.of("RC2", "desc2");
            when(properties.getPolciyApprovedReasonCodes()).thenReturn(map1).thenReturn(map2);
            cache.init();
            assertEquals(map1, cache.getPolicyApprovedReasonCodes());
            // Simulate refresh by calling init() again (since @PostConstruct is called on refresh)
            cache.init();
            assertEquals(map2, cache.getPolicyApprovedReasonCodes());
        }
  confidence: high
- id: EV-B-068
  file: "source/src/test/java/com/safeway/ocrr/utils/QualificationUtilsTest.java"
  symbol: "testGetDefaultRetry"
  start_line: 13
  end_line: 37
  line_status: exact
  observation: "JUnit 5. Tests isTransientError classification (socket, login failed, other) and only asserts that getDefaultRetry() is non-null. No test executes a retry sequence."
  excerpt: |2
    class QualificationUtilsTest {

        @Test
        void testIsTransientError_socketException() {
            Throwable t = new java.net.SocketException("Connection reset");
            assertTrue(QualificationUtils.isTransientError(t));
        }

        @Test
        void testIsTransientError_authenticationFailure() {
            Throwable t = new RuntimeException("login failed");
            assertFalse(QualificationUtils.isTransientError(t));
        }

        @Test
        void testIsTransientError_otherError() {
            Throwable t = new RuntimeException("some other error");
            assertFalse(QualificationUtils.isTransientError(t));
        }

        @Test
        void testGetDefaultRetry() {
            Retry retry = QualificationUtils.getDefaultRetry();
            assertNotNull(retry);
        }
  confidence: high
```

## repository_observed_interactions

```yaml
repository_observed_interactions:
  inbound_contracts:
    - id: IN-B-001
      method: POST
      path: /refund/eligibility
      handler: RefundQualificationController#checkRefundEligibility
      mutates_state: false
      evidence_refs: [EV-B-018, EV-B-030, EV-B-050]
    - id: IN-B-002
      method: GET
      path: /cohort/{uuid}
      handler: CustomerCohortController#getCustomerCohort
      required_headers: [requestId, source]
      mutates_state: false
      evidence_refs: [EV-B-016, EV-B-025]
    - id: IN-B-003
      method: GET
      path: /channel-config/{channel}
      handler: ChannelConfigController#getChannelConfig
      mutates_state: false
      note: "Populates in-process cache on miss only."
      evidence_refs: [EV-B-015, EV-B-023]
    - id: IN-B-004
      method: GET
      path: /policy-config/all
      handler: PolicyConfigController#getPolicyGroupt
      mutates_state: false
      note: "Populates in-process cache on miss only."
      evidence_refs: [EV-B-017, EV-B-028]
    - id: IN-B-005
      method: DELETE
      path: /cache/clear/channel-config/{cacheName}
      handler: CacheController#evictChannelCache
      mutates_state: true
      state_scope: "in-process Caffeine cache of the receiving instance only"
      evidence_refs: [EV-B-013]
    - id: IN-B-006
      method: DELETE
      path: /cache/clear/policy-config/{cacheName}
      handler: CacheController#evictPolicyCache
      mutates_state: true
      state_scope: "in-process Caffeine cache of the receiving instance only"
      evidence_refs: [EV-B-014]
    - id: IN-B-007
      method: GET
      path: /cache/show/channel-config
      handler: CacheController#showChannelConfigCache
      mutates_state: false
      evidence_refs: [EV-B-014]
    - id: IN-B-008
      method: GET
      path: /cache/show/policy-config
      handler: CacheController#showPolicyConfigCache
      mutates_state: false
      evidence_refs: [EV-B-014]
    - id: IN-B-009
      method: GET
      path: /
      handler: AppConfig#routerFunction
      mutates_state: false
      evidence_refs: [EV-B-012]
  direct_outbound_dependencies:
    - id: OUT-B-001
      target: azure-sql
      protocol: "R2DBC (r2dbc-mssql 1.0.0) via r2dbc-pool ConnectionPool"
      operations: read_only
      timeouts_in_code: "pool maxAcquireTime 5s, maxCreateConnectionTime 10s; orchestration timeout 5s on /refund/eligibility only; driver connectTimeout not set in code"
      retry_in_code: "Retry.backoff(3, 2s) filtered by isTransientError on channel and policy paths"
      evidence_refs: [EV-B-004, EV-B-003, EV-B-030, EV-B-038, EV-B-058]
    - id: OUT-B-002
      target: spring-cloud-config-server
      protocol: "HTTP at bootstrap (configuration source)"
      operations: configuration_fetch
      evidence_refs: [EV-B-059]
  produced_events: []
  consumed_events: []
  scheduled_workloads: []
  direct_state_stores:
    - id: STATE-B-001
      store: azure-sql
      tables: ["dbo.household_profile_summary", "channel_config (via external entity, unverified)", "policy_config (via external entity, unverified)"]
      access: read_only
      evidence_refs: [EV-B-019, EV-B-007, EV-B-020, EV-B-021, EV-B-022, EV-B-002]
    - id: STATE-B-002
      store: in-process Caffeine caches (policyConfigCache, channelConfigCache)
      access: read_write_in_memory
      durability: none (per instance, no expiry)
      evidence_refs: [EV-B-009, EV-B-010, EV-B-011, EV-B-023, EV-B-028]
  direct_secret_sources:
    - id: SEC-B-001
      secret: "db.username / db.password"
      source: "external properties (config server or environment); bound by DbProperties"
      evidence_refs: [EV-B-055, EV-B-004]
  unresolved_endpoint_aliases:
    - id: UNR-B-001
      alias: "db.url"
      note: "Azure SQL R2DBC URL not present in repository-owned application.yml; host, options and failover settings unresolved."
      evidence_refs: [EV-B-004, EV-B-055]
```

## Gaps and Unverified Items

* `ocrr-common-core` (rc-1.1-20261012-12) supplies `ChannelConfig`, `PolicyConfig`, `ChannelConfigEntity` and `PolicyConfigEntity`. It is not in the repository or the local Maven cache, so the channel and policy entity table mapping (`@Table`), ID types and builders are unverified (EV-B-002).
* `db.url` and credentials are external (config server or environment). Whether the URL carries `connectTimeout`, `lockWaitTimeout`, `applicationIntent`, failover partner or similar options is unknown.
* The pool close at shutdown relies on Spring's inferred destroy method (inference). No runtime verification was done.
* Framework default status codes for unhandled `TimeoutException` and `IllegalArgumentException` are inferred (500), not tested.
* Whether `r2dbcHealthIndicator` replaces Boot's own R2DBC health contributor was inferred from the bean name, not verified against the Boot 3.5.3 jar (topic H).
* Whether the JUnit 4 tests run at all under the JUnit Platform without a vintage engine was not verified (no build executed).
* `CohortRepository` ID type `String` vs `CohortEntity` `@Id Long`: impact unverified (only derived finder methods are called).

## Clarifying Questions

* Is `ocrr-common-core` (entity/domain types) available for inspection, to confirm `channel_config`/`policy_config` mappings?
* Does the production `db.url` (config server) set `connectTimeout`, `lockWaitTimeout`, `applicationIntent=ReadOnly`, or a failover option?
* Are the `/cache/clear/*` and `/cache/show/*` endpoints exposed through the ingress/APIM, or restricted to internal use?
