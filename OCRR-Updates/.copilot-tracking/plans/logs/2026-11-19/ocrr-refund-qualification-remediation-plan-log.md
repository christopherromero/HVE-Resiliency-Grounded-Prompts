<!-- markdownlint-disable-file -->
# Planning Log: ocrr-refund-qualification remediation plan (Step 3A)

Plan: .copilot-tracking/plans/2026-11-19/ocrr-refund-qualification-remediation-plan.instructions.md

Research inputs (authoritative): .copilot-tracking/research/2026-11-19/ocrr-refund-qualification-research.md and .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md. No separate research or details document was created; the Step 1 inventory and Step 2 review are the research basis, and the plan holds the implementation details per target.

## Discrepancy Log

### Unaddressed Research Items

* DR-01: Transient SQL error-code list (F-005 required behavior mentions documented error codes)
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (F-005 required_behavior)
  * Reason: Type-based classification over the cause chain satisfies the required behavior ('in addition to, or instead of, message text'); an error-code list would need an approved list of codes.
  * Impact: low
* DR-02: Readiness, liveness and probe-target controls APP-AA-007, APP-AA-008, SQL-006, AKS-ISTIO-001 and AKS-ISTIO-003
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (Health and Probe Coverage Summary)
  * Reason: not_assessed in Step 2 (EG-002, EG-004, AF-001); no remediation is planned for them. The explicit group declaration of TGT-001-04 is protective configuration of CHANGE-AA-001 and does not close these controls; readiness on Azure SQL is the gated TGT-001-05.
  * Impact: medium
* DR-03: Graceful-shutdown tests (F-008 required behavior lists graceful shutdown on the reactive stack)
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (F-008 required_behavior; APP-AA-017, JVM-016, AKS-ISTIO-012 not_assessed)
  * Reason: server.shutdown and spring.lifecycle.* are unresolved server-delivered keys (EG-003) and termination settings are external (EG-004); a test would pin unknown effective values.
  * Impact: medium
* DR-04: Bounded Config Server bootstrap retry (F-007 required behavior)
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (F-007)
  * Reason: Spring Retry is not an approved library; targets TGT-007-02 and TGT-007-03 are targeted discovery (DISC-3A-001).
  * Impact: medium
* DR-05: Rotation of the exposed dev database credentials (F-011 required behavior)
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (F-011)
  * Reason: External operational action; recorded as a release gate and OQ-3A-011.
  * Impact: high
* DR-06: JUnit 4 test classes without a vintage engine (OBS-005)
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (observations)
  * Reason: Observation, not a finding; no remediation scope.
  * Impact: low
* DR-07: ConnectionPool close at shutdown and background eviction (EG-013)
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (evidence gaps)
  * Reason: Runtime verification gap; JVM-018 not_assessed.
  * Impact: low
* DR-08: Production db.url listener use and TLS options (EG-005, AF-002)
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (evidence gaps)
  * Reason: Evidence gap on server-delivered configuration; no repository remediation possible without a mirror.
  * Impact: medium
* DR-09: Committed dev host with trustServerCertificate=true in application-local.yml (OBS-004)
  * Source: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (observations)
  * Reason: Observation scoped to the local profile, not a finding; CHANGE-AA-011 changes only the credential lines.
  * Impact: low

### Plan Deviations from Research

* DD-01: F-001 suggests a ReactiveHealthIndicator with a timeout or Boot's contributor with a validation query and timeout.
  * Research recommends: F-001 suggests a ReactiveHealthIndicator with a timeout or Boot's contributor with a validation query and timeout.
  * Plan implements: Custom DatabaseHealthIndicator (reactive, optional timeout) under the existing bean name r2dbcHealthIndicator.
  * Rationale: Boot's ConnectionFactoryHealthIndicator has no timeout of its own and Boot offers no general health timeout (FD-H-013); keeping the bean name preserves the component id r2dbc and the detail messages.
* DD-02: F-002 required behavior: propagate the database failure or return an explicitly marked degraded result.
  * Research recommends: F-002 required behavior: propagate the database failure or return an explicitly marked degraded result.
  * Plan implements: Counter ocrr.cohort.default.responses and a structured warning only; response unchanged.
  * Rationale: User decision UD-3A-001 (AF-003, 2026-11-19) keeps the silent default and forbids changing the eligibility decision or response shape.
* DD-03: F-006 validation expectation suggests a proxy-based integration test that breaks pooled connections.
  * Research recommends: F-006 validation expectation suggests a proxy-based integration test that breaks pooled connections.
  * Plan implements: Mocked-pool unit test (allowed) plus a container test that kills SQL Server sessions (approval APR-3A-003).
  * Rationale: No proxy library is approved; killing sessions on the server breaks pooled connections the same way without another dependency.
* DD-04: F-004 mentions statement, query or lock-wait timeouts.
  * Research recommends: F-004 mentions statement, query or lock-wait timeouts.
  * Plan implements: Overall operation deadlines (eligibility, configuration endpoints, warm-ups) that cancel acquisition, execution and retries together and bound the whole read (a read shared by concurrent misses is cancelled once every caller that joined it has given up, and later callers start a fresh read); the cohort-endpoint deadline is gated on APR-3A-004 because of UD-3A-001.
  * Rationale: Spring Data R2DBC repositories expose no statement timeout; driver options live in the unresolved server-delivered db.url (EG-001).
* DD-05: F-007 requires per-attempt timeouts.
  * Research recommends: F-007 requires per-attempt timeouts.
  * Plan implements: request-connect-timeout and request-read-timeout as deployment values whose fallbacks restate the Config client defaults (10000 ms, 185000 ms).
  * Rationale: The client binds these keys to int, so a blank fallback stops startup (verified at planning time); restating the verified defaults keeps today's behavior (PLAN-INTERP-002).
* DD-06: Priority rule for F-006.
  * Research recommends: Priority rule for F-006.
  * Plan implements: P1-RCV-005 primary, P1-RCV-001 secondary.
  * Rationale: The pool cannot evict failover-broken connections on its own; restoration depends on failing requests. P1-RCV-010 does not apply because the endpoint is not shown to bypass the listener (EG-005).
* DD-07: approved-libraries.yml lists resilience4j for retry and time limiting.
  * Research recommends: approved-libraries.yml lists resilience4j for retry and time limiting.
  * Plan implements: Reactor timeout and retryWhen kept (already used by the code).
  * Rationale: PLAN-INTERP-001: the existing reactive operators are the programming model, not a governed library selection; adding resilience4j would replace working retry code without a finding requiring it.

### Plan Validation Findings

* PV-RUN-1: failed (2 major, 5 minor). Plan sha256 7f82eb1c7cb844f88bd7ddc226f97fd8025ccd27b5d1ddf199931c6fbef16296. Verified without findings: 12 findings mapped one-to-one; priority rules, P0 evaluations and P2-ASSURE-001 for F-008 follow policy 1.3.0; non-resiliency changes use only P2 and P3; all 36 Step 2 evidence records are preserved verbatim (excerpt bytes, excerpt and file sha256, snapshot, line ranges recomputed against source/); no target is in a disabled domain and no mirror is edited; gated targets (TGT-001-05/08, TGT-003-03/05, TGT-008-01..04) have implementation_allowed false and a blocker; targeted discovery is limited to TGT-007-02/03 (DISC-3A-001); no wave or gated-dependency violation; composition of getPoliciesWithCache (TGT-004-04 -> TGT-003-01 -> TGT-010-03) and getChannelConfig (TGT-004-03 -> TGT-010-02) is consistent; liveness never includes r2dbc; the 38-row health table matches Step 2; the handoff matches the plan (sha, counts, indexes); the planner validator passes 60/60 on the on-disk plan.
  * PV1-01 (major) CHANGE-AA-010, TGT-010-01 (SingleFlight), with TGT-010-02/03; plan sections 4, 10 (RISK-3A-022) and log DD-04/IP-03.
    * Evidence: SingleFlight shares the load through `.cache()`. Reactor's cache() does not cancel its source when subscribers cancel. Probe %TEMP%\pv_ocrr_1\SfProbe.java runs the plan's class verbatim on reactor-core 3.7.8. Result: a caller that disposes leaves the stalled source subscribed (upstreamCancelled=0), where today's direct timeout cancels it (1). After 4 callers time out, 4 stalled loads are still subscribed, because each cancel removes the map entry and the next caller starts a new read. From wave 3 on, the eligibility deadline, the operation deadlines (TGT-004-07/08) and the warm-up deadlines (TGT-004-09/10) no longer cancel the R2DBC read on the channel and policy paths. During a database stall, abandoned reads then hold connections of the 10-connection pool; they are released only when the socket fails, because the pool has no statement timeout. This can exhaust the pool, so cohort lookups fall back to the default cohort and every read fails until the stuck sockets end. That defeats the change objective ("without creating a shared wait that could outlive a stuck query"). It also makes three statements false: RISK-3A-022 ("as it does today", "or the pool times it out"), DD-04 ("cancel acquisition, execution and retries together") and IP-03. SingleFlightTest.aCallerThatGivesUpLetsTheNextCallerStartAFreshLoad never checks whether the abandoned read is cancelled.
    * Recommended fix: Share the in-flight read with reference counting instead of cache(). For example, `Mono.defer(loader).doFinally(...).flux().publish().refCount(1).singleOrEmpty()`. The same probe shows this cancels the read when the last caller gives up (0 left open) and still delivers the value to a remaining caller. Keep the doOnCancel map removal. Add SingleFlightTest cases: the upstream is cancelled when the only caller cancels, and it is not cancelled while another caller still waits. Add a mutant that restores cache(). Correct RISK-3A-022 and the DD-04/IP-03 wording.
  * PV1-02 (major) CHANGE-AA-004, TGT-004-06 (CustomerCohortController.getCustomerCohort) and its test TGT-004-15 (cohortEndpointEndsAStalledLookupAtTheConfiguredDeadline); RISK-3A-008; user decision UD-3A-001 (AF-003).
    * Evidence: The allowed target applies the operation deadline outside CustomerCohortService's fallback. When OCRR_DATABASE_OPERATION_TIMEOUT is set, a database stall on GET /cohort/{uuid} ends in an error response (Spring's default 500 body until APR-3A-002 is approved) instead of a cohort response. The schedule check accepts any positive deadline when the retry max-attempts is 0. So a configured deadline can also be shorter than the pool acquisition bound (5 s). Then a database failure that today returns the default cohort fails the request instead. UD-3A-001 says no planned change may fail the request or change the response shape for F-002. The target is classified resiliency_mechanism, existing_business_behavior_preserved true, with no approval, and the plan does not reconcile it with UD-3A-001. Configuring a shorter eligibility deadline (TGT-004-05) has the same effect on the eligibility path, and its release gate does not mention UD-3A-001.
    * Recommended fix: Choose one of two options and record it against UD-3A-001.
      * Option (a): keep GET /cohort/{uuid} out of the operation deadline. Today's wait stays, and TGT-004-15 then asserts no deadline for the cohort endpoint.
      * Option (b): apply the deadline only in the cohort endpoint path, and turn its expiry into the counted default cohort (reason lookup_error, error TimeoutException). Do not touch the shared service method, so the eligibility path keeps today's behavior. Option (b) needs the application owner's confirmation because a stall that today hangs would then answer with the default cohort.
      * Either option: add UD-3A-001 to the CHANGE-AA-004 release gate for the eligibility and operation deadline values.
  * PV1-03 (minor) CHANGE-AA-003, TGT-003-03 (approval-gated, APR-3A-002) and TGT-003-05.
    * Evidence: handleDatabaseFailure and isDependencyFailure treat every R2dbcException in the cause chain as a dependency failure (503 'Database unavailable or did not respond in time'). That includes R2dbcBadGrammarException and R2dbcPermissionDeniedException. Spring's BadSqlGrammarException carries its R2dbcBadGrammarException as the cause, so on the policy and channel endpoints a grammar or permission failure would answer 503, a status that invites retries for a permanent defect. TGT-005-01 classifies the same failures as non-retryable.
    * Recommended fix: Before approval is sought, exclude the R2DBC non-transient family and its Spring equivalents (R2dbcNonTransientException subclasses, BadSqlGrammarException, PermissionDeniedDataAccessException) from the dependency-failure mapping, or reuse QualificationUtils.isTransientError. Add a TGT-003-05 case that keeps 500 for a grammar failure. Name the rule in the APR-3A-002 approval text.
  * PV1-04 (minor) Plan section 5 'Planning-Time Verification of the Illustrative Code'; harness %TEMP%\s3aocrr (mut.py, hz.py allowed).
    * Evidence: The authoritative plan says 'Mutation check: in progress for this revision', and the log's selected path cites mutation checks. mut_report.txt does not exist. mut_out.txt holds 11 of the 20 mutants, and one survived (policy_drops_cause on TGT-003-01). The survivor is a harness artifact: in allowed mode TGT-010-03 replaces getPoliciesWithCache after TGT-003-01 and keeps the cause itself (hz_allowed.txt merge lines 21 and 78). As a result, the wave-2 state of TGT-003-01 alone is never exercised.
    * Recommended fix: Finish the mutation run and record its result in section 5 instead of 'in progress'. Run the TGT-003-01 mutant in a scope without CHANGE-AA-010 (waves 1 and 2), or mutate the composed TGT-010-03 body as well. Add the PV1-01 cache() mutant.
  * PV1-05 (minor) CHANGE-AA-007, TGT-007-05 (BootstrapConfigurationTest.configServerAddressHasNoBuiltInDefault) and the CHANGE-AA-007 acceptance criterion 'spring.cloud.config.uri cannot be resolved (startup fails)'.
    * Evidence: The test proves only that the strict Environment.getProperty throws. Spring Boot's @ConfigurationProperties binding is what the Config client uses (the test's own bind() helper uses Binder.get), and it leaves an unresolvable `${CONFIG_SERVER_ENDPOINT}` as literal text. The real outcome of a missing variable is therefore a fail-fast error after the client tries the literal address. With CONFIG_SERVER_FAIL_FAST=false, the service starts without remote configuration. F-007's validation expectation ('a test without CONFIG_SERVER_ENDPOINT shows startup fails') is not met by an executed path.
    * Recommended fix: Add a case that binds through bind(environment(Map.of())), calls locator.locate(environment) and expects the fail-fast IllegalStateException. Reword the acceptance criterion to match. Add the CONFIG_SERVER_FAIL_FAST=false plus missing-endpoint combination to RISK-3A-016.
  * PV1-06 (minor) CHANGE-AA-004, TGT-004-01 (DatabaseResilienceProperties.withOperationTimeout(Flux)) as used by TGT-004-09 (ChannelCache.loadChannelConfigs).
    * Evidence: Flux.timeout(Duration) limits the time to the first element and between elements; it is not an overall deadline. The channel warm-up wraps the raw repository Flux (getAllActiveChannelConfiguration, which streams rows), so rows that arrive slowly never reach the configured deadline. The settings Javadoc, DD-04 and the CHANGE-AA-004 acceptance criterion describe it as a deadline on the whole read. The endpoint and policy paths are not affected because those services collect the list before they emit.
    * Recommended fix: Apply the deadline to the collected Mono (collectList() first, then withOperationTimeout(Mono)), or give the Flux variant an overall deadline (for example `timeout(Mono.delay(d), item -> Mono.never())`). Extend CacheWarmUpDeadlineTest with a slowly emitting source.
  * PV1-07 (minor) CHANGE-AA-004, TGT-004-01 (isScheduleConsistent) and TGT-004-12.
    * Evidence: Setting any single ocrr.database value turns on the check against today's unconfigured defaults. Setting only OCRR_DATABASE_OPERATION_TIMEOUT (for example 20s) fails startup, because the effective eligibility deadline (5 s) is shorter than the 14 s nominal backoff of the default retry schedule. The message ('every configured deadline must be longer ...') then points at a value the deployment did not configure. The narrative hints at this ('once someone configures it'), but no release gate, risk or test states it.
    * Recommended fix: Either check only the deadlines that are explicitly set, or keep the check and record the coupling. To record it: add a release-gate/RISK entry that setting any ocrr.database value requires an eligibility deadline above the nominal schedule or a shorter retry schedule, make the message name the effective eligibility deadline, and add a TGT-004-12 case for 'only operation-timeout set'.
  * Clarifying questions: (1) PV1-02: does UD-3A-001 cover a database stall on GET /cohort/{uuid}, which today never answers? If so, which option, (a) no deadline on the cohort endpoint or (b) default cohort at the deadline? (2) May the operation deadline values be configured shorter than today's pool acquisition bound, given UD-3A-001?

* PV-RUN-1 resolution (planner, before PV-RUN-2):
  * PV1-01: TGT-010-01 shares the in-flight read with `publish().refCount(1)`; the read is cancelled when the last waiting caller leaves. New SingleFlightTest cases cover cancel-on-last-leave and continue-while-waiting; mutant share_uncancellable restores `cache()`. RISK, IP-03 and DD-04 reworded.
  * PV1-02: TGT-004-06 (cohort endpoint deadline) is now gated on new application-owner approval APR-3A-004 (business_logic_change), with OQ-3A-012 asking whether UD-3A-001 covers a stalled cohort lookup and which outcome applies; its test moved to new gated TGT-004-18 CohortEndpointDeadlineTest. TGT-004-15 covers only the configuration endpoints. CHANGE-AA-004 release gate adds UD-3A-001 (eligibility deadline not below maxAcquireTimeSeconds) and a matching risk.
  * PV1-03: gated handler/isDependencyFailure map only TimeoutException, TransientDataAccessException, DataAccessResourceFailureException, R2dbcTransientException and R2dbcNonTransientResourceException; grammar and permission types anywhere in the chain keep 500. New TGT-003-05 cases grammarFailureIsNotADependencyFailure and rejectedLoginBehindAConnectionFailureIsNotADependencyFailure (permission failure under a connection failure); mutant grammar_is_503.
  * PV1-04: mutation run completed (25 of 25 single-behavior reverts killed) and recorded in plan section 5; policy_drops_cause runs without CHANGE-AA-010 (HZ_EXCLUDE) and is killed.
  * PV1-05: BootstrapConfigurationTest.missingConfigServerAddressStopsStartupThroughFailFast binds and calls locate(); acceptance and risk reworded (fail-fast off + no endpoint).
  * PV1-06: withOperationTimeout(Flux) collects the list and applies the deadline to the whole read; new slowlyStreamingReadStillEndsAtTheDeadline; mutant per_row_deadline.
  * PV1-07: isScheduleConsistent checks only configured deadlines (eligibility also when the retry schedule is configured); new case operationDeadlineAloneIsCheckedAgainstTheScheduleNotTheBuiltInEligibilityDeadline; mutant operation_checked_against_builtin.

* PV-RUN-2: failed (1 major, 2 minor). Plan sha256 950a5171c133d4e0d90b60b683c392e2bd81f7b44c78808cd32f69046d107ce9.
  * Checked without findings:
    * The plan-vs-run-1 diff (parsed target, change and register records) shows only the intended edits: TGT-003-03/05, TGT-004-01/06/12/15, new TGT-004-18, TGT-007-05, TGT-010-01/04 and the related change-level text.
    * Structure: 64 targets (52 allowed, 10 gated, 2 discovery). No wave violation, no allowed target depends on a gated one, and every gated target has a blocker.
    * Labels and commands: gated test commands carry 'After approval APR-3A-00N only'. Wave 1 decisions_required lists APR-3A-004.
    * IDs: OQ-3A-012 is appended by ID, and no OQ or APR ID changed.
    * Handoff: plan sha, log sha, counts, approval register and per-change allowed/pending lists match the plan.
    * Harness and validator: the planner validator passes 60/60 on the on-disk plan. hz_allowed passes 78/78 and hz_final 86/86. mut_report shows 25/25 KILLED.
  * Run-1 items verified as resolved in the plan:
    * PV1-01 (resolved as asked, but the fix introduced PV2-01): publish().refCount(1) now cancels an abandoned read when the last caller leaves. The probe in %TEMP%\pv_ocrr_2 confirms it.
    * PV1-02: TGT-004-06 and its test TGT-004-18 are gated:
      * classification business_logic_change, approval APR-3A-004 (application_owner), OQ-3A-012;
      * TGT-004-15 now covers only the configuration endpoints;
      * the CHANGE-AA-004 release gate and risk name UD-3A-001 and maxAcquireTimeSeconds.
    * PV1-03: grammar and permission failures anywhere in the chain keep 500 through isDependencyFailure, with two new TGT-003-05 cases and the mutant grammar_is_503 KILLED. The direct-handler gap is listed as PV2-03.
    * PV1-04: section 5 records 25/25. policy_drops_cause runs without CHANGE-AA-010 and is KILLED.
    * PV1-05: missingConfigServerAddressStopsStartupThroughFailFast binds through Binder and calls locate() (PASS in hz_final). The acceptance criterion and RISK-3A-018 are reworded.
    * PV1-06: withOperationTimeout(Flux) uses collectList().timeout(...) only when a value is set, and unset returns the Flux unchanged. slowlyStreamingReadStillEndsAtTheDeadline is present, and the mutant per_row_deadline is KILLED.
    * PV1-07: isScheduleConsistent checks only configured deadlines, plus the eligibility deadline when the retry schedule is configured. The new case is present, and the mutant is KILLED.
  * PV2-01 (major) CHANGE-AA-010, TGT-010-01 (SingleFlight.load), TGT-010-04, risk 'A caller that gives up while others still wait ...' (RISK-3A-024), objective and acceptance criteria.
    * Evidence: the PV1-01 fix removed the per-caller `doOnCancel(() -> inFlight.remove(key, shared))`. The map entry now lives as long as any subscriber holds the refCount, so every new caller for the key joins the in-flight read, including a stuck one.
    * With continuous traffic on a key, a stuck read is never cancelled: each caller's own deadline expires, but newer callers keep the reference count above zero. Every request for that key then fails until the socket itself ends, because the pool has no statement timeout.
    * Today, each request starts its own read. Only the request on the stuck connection times out, and later requests get other connections.
    * Probe %TEMP%\pv_ocrr_2\Sf2Probe.java runs the plan's class verbatim on reactor-core 3.7.6 and 3.7.8. Setup: the first read hangs and later reads answer in 10 ms; 100 callers arrive every 20 ms, each with a 100 ms deadline.

      | Variant | Callers OK | Database reads |
      |---|---|---|
      | Today | 99/100 | 100 |
      | Plan | 0/100 | 1 |
      | Plan plus forget-on-cancel | 96/100 | 97 |

    * Directed case: caller A waits on a stuck read and caller B gives up. A new caller C then times out with the plan code (1 read) but gets a fresh read with forget-on-cancel (2 reads).
    * Impact: policy key 'ALL' is shared by every eligibility request. After startup, eviction or a configured expiry (CHANGE-AA-009), one half-open connection during a failover turns into a full eligibility outage for as long as traffic continues. This contradicts the objective ('without creating a shared wait that could outlive a stuck query') and the claim 'Errors ... unchanged'.
    * Two statements are false: RISK-3A-024 ('bounded by that caller's own deadline') and the TGT-010-04 narrative ('does not trap later callers on a stuck read'). SingleFlightTest only checks sequential give-up, so it cannot detect this.
    * Recommended fix: keep publish().refCount(1) and restore the per-caller forget in load():
      * `Mono<V> shared = inFlight.computeIfAbsent(key, k -> newLoad(k, loader)); return shared.doOnCancel(() -> inFlight.remove(key, shared));`
      * The probe shows that with this change the plan's existing SingleFlightTest assertions still hold (sharing 1 read for 5 callers; cancel only after the last leaves; the waiting caller still gets the value).
      * Add a test: A waits on a stuck read, B cancels, C gets a fresh read and loads == 2, and A's read is cancelled only when A leaves. Add a mutant that removes the doOnCancel.
      * Reword RISK-3A-024: a stuck read is held only by callers that joined before the first cancel, bounded by their deadlines. Reword the TGT-010-04 narrative, IP-03 and DD-04 to match.
  * PV2-02 (minor) Plan section 10 risk_register and this log.
    * Evidence: the new CHANGE-AA-004 risk was inserted as RISK-3A-009, so the former RISK-3A-009..026 became RISK-3A-010..028 with different text.
    * The run-1 entries in this log cite RISK-3A-022 (now the container-schema risk) and RISK-3A-008 by the old numbering. The handoff and the plan carry no other RISK references.
    * Recommended fix: either restore the run-1 numbers and give the new risk the next free ID, or add a note to the run-1 resolution block mapping the old IDs to the new ones (RISK-3A-022 -> RISK-3A-024).
  * PV2-03 (minor) CHANGE-AA-003, TGT-003-03 (gated, APR-3A-002) handleDatabaseFailure, and the APR-3A-002 approval reason.
    * Evidence: the @ExceptionHandler for TransientDataAccessException/DataAccessResourceFailureException/R2dbcTransientException/R2dbcNonTransientResourceException answers 503 without applying isDependencyFailure. A top-level DataAccessResourceFailureException('Failed to obtain R2DBC Connection') whose cause is R2dbcPermissionDeniedException (rejected login) therefore answers 503. The same exception inside a NoChannelConfigException/NoPolicyConfigException keeps 500, which is the rule the narrative states.
    * Today's paths wrap or fall back before the advice (channel and policy wrap the error, cohort falls back, and handleError passes it through). The inconsistency is latent but global.
    * The APR-3A-002 approval reason still names only the status values, not the classification rule.
    * Recommended fix: return dependencyFailure only when isDependencyFailure(ex) holds, otherwise the existing 500 body. Add a TGT-003-05 case with an unwrapped DataAccessResourceFailureException caused by R2dbcPermissionDeniedException. Name the transient-only rule in APR-3A-002.
  * Clarifying questions: none. The PV2-01 fix keeps the user-approved scope, and CHANGE-AA-010 stays implementation-allowed.

* PV-RUN-2 resolution (planner, before PV-RUN-3):
  * PV2-01: SingleFlight.load keeps publish().refCount(1) and restores the per-caller forget: each caller's doOnCancel removes the shared entry (identity-checked remove), so callers arriving after a give-up start a fresh read, while the earlier read is cancelled when its last caller leaves. New SingleFlightTest case aCallerArrivingAfterAnotherGaveUpGetsAFreshReadInsteadOfTheStuckOne (loads == 2; the earlier read is cancelled only when its caller leaves). New mutant no_forget_on_cancel. Mutant stuck_load_reused is renamed cancel_delayed and now names theDatabaseReadIsCancelledWhenTheLastWaitingCallerLeaves, because with the forget the sequential give-up case passes even without cancellation. The CHANGE-AA-010 risk (RISK-3A-022 again, see PV2-02), the TGT-010-01 and TGT-010-04 narratives, the proposed behavior, a new acceptance criterion, DD-04 and IP-03 are reworded.
  * PV2-02: run-1 risk IDs are restored, so RISK-3A-001..026 keep their run-1 subjects (RISK-3A-008 cohort deadline, RISK-3A-022 shared read). The two risks added for the PV-RUN-1 fixes take the next free IDs: RISK-3A-027 (CHANGE-AA-004, eligibility deadline below the pool acquisition bound) and RISK-3A-028 (CHANGE-AA-007, fail-fast off without a Config Server address). The PV-RUN-2 block above uses run-2 numbering: run-2 RISK-3A-001..008 are unchanged, 009 -> 027, 010..017 -> 009..016, 018 -> 028, 019..023 -> 017..021, 024 -> 022, 025..028 -> 023..026.
  * PV2-03: handleDatabaseFailure answers 503 only when isDependencyFailure(ex) holds; otherwise it returns the error to the framework, which keeps today's default 500 response. New TGT-003-05 cases connectionFailureReportedDirectlyIsADependencyFailure and rejectedLoginReportedDirectlyAsAConnectionFailureKeepsTheDefault500; new mutant direct_handler_unconditional. The APR-3A-002 approval reason names the transient-only classification rule, and the CHANGE-AA-003 proposed behavior and acceptance criterion state it.

* PV-RUN-3: passed_with_minor (0 major, 1 minor). Plan sha256 d65080cf7bb981017f0c0179062b5382a2d1f466eee06ad6cd97d7e6a928cff1.
  * Checked without findings:
    * The plan-vs-run-2 diff (parsed target, change and register records) shows only the intended edits: TGT-003-03/05 (code, narrative, approval reason), TGT-010-01/04 (code, narrative), the CHANGE-AA-003 and CHANGE-AA-010 proposed behavior and acceptance criteria, the CHANGE-AA-010 risk, the risk-register renumbering and the APR-3A-002 reason. No change_boundary, dependency, wave, blocker or target count changed.
    * Structure: 64 targets (52 allowed, 10 gated, 2 discovery). No wave violation, no allowed target depends on a gated one, and every gated target has a blocker.
    * Provenance: all 27 generated new Java files that the harness compiles are byte-equal to the plan code (the two container files are not compiled, by design). The TGT-003-03 handleDatabaseFailure and isDependencyFailure members appear verbatim in the compiled handler.
    * Harness and validator: the planner validator passes 60/60 on the on-disk plan. hz_allowed passes 79/79 and hz_final 89/89, including the 7 SingleFlightTest and 8 GlobalExceptionHandlerDependencyFailureTest cases. mut_report shows 27/27 KILLED, including no_forget_on_cancel, cancel_delayed and direct_handler_unconditional.
    * Handoff: plan sha, target counts (64/52/2), approval register and per-change lists match the plan. generation_status partial and plan_validation (run 2 failed on 950a5171) are consistent until the planner records this run.
  * Run-2 items verified as resolved in the plan:
    * PV2-01: TGT-010-01 load() is FixSingleFlight from the run-2 probe, with the per-caller doOnCancel identity-checked removal. Probe %TEMP%\pv_ocrr_3\Sf3Probe.java runs the plan class verbatim on reactor-core 3.7.8 and 3.7.6, with the same setup as run 2:

      | Variant | Callers OK | Database reads | Stuck read still open |
      |---|---|---|---|
      | Today | 99/100 | 100 | 0 |
      | Plan run 3 | 96/100 | 97 | 0 |

      * Directed case: C gets a fresh read (2 reads), and the stuck read is cancelled only when A leaves.
      * Sharing still holds (5 callers, 1 read). A take(1) caller does not disturb the others, and the map is empty afterwards.
      * The new test, both mutants and the reworded risk, narratives, acceptance criterion, DD-04 and IP-03 are present.
    * PV2-02: RISK-3A-001..026 match run 1 by ID and text, except RISK-3A-008 and RISK-3A-022. Those two carry the intended PV1-02, PV1-01 and PV2-01 rewording on the same subjects. RISK-3A-027 and 028 are appended. No OQ, APR, ASM or DISC ID changed (APR-3A-002 changed its reason text only). The mapping note for the run-2 block is present.
    * PV2-03: handleDatabaseFailure returns Mono.error(ex) unless isDependencyFailure(ex). Probe %TEMP%\pv_ocrr_3\HProbe.java (hprobe.py) ran today's and the plan's GlobalExceptionHandler in a WebFlux context with a recording WebExceptionHandler, which takes the place of Boot's DefaultErrorWebExceptionHandler. For a DataAccessResourceFailureException caused by R2dbcPermissionDeniedException (returned or thrown), and for the same exception wrapped in another exception, both variants pass the same exception to the error handler and answer 500. A connection failure caused by R2dbcTransientResourceException answers 503 only with the plan. The two new tests pass, the mutant is KILLED, and APR-3A-002 and the CHANGE-AA-003 text name the rule.
  * PV3-01 (minor) CHANGE-AA-010, TGT-010-01 (SingleFlight), with TGT-010-02/03. Affected text: the class Javadoc, the CHANGE-AA-010 acceptance criteria 3 and 4, RISK-3A-022, plan section 5 ('publish().refCount(1) cancels it with the last subscriber'), and log DD-04 and IP-03.
    * Evidence: Reactor's refCount has a race between a new subscriber and the last subscriber's cancel. FluxRefCount.subscribe attaches the new inner to the current FluxPublish connection before it takes the monitor lock (reactor-core 3.7.6 sources). If the last counted caller cancels in that window:
      * FluxPublish.disconnectAction sends CancellationException('Disconnected') to the new caller.
      * refCount creates a fresh monitor whose subscriber is already terminated and still calls connect(). That subscribes the loader with no caller left to cancel it.
      * The new caller fails with a raw CancellationException, which is outside the services' onErrorMap and so is not mapped to NoPolicyConfigException or NoChannelConfigException. Today, that caller would run its own read.
      * The orphaned read stays subscribed until it ends by itself. During a stall that means until the socket fails, and meanwhile it holds one of the 10 pool connections.
    * Frequency: probes Sf3Leak2.java and Sf3Fix.java ran 20 rounds of 3,200 callers each: 8 threads, near-zero gaps, 3 keys, random 5-59 ms deadlines, and stuck, slow, fast or failing reads.

      | Variant | Rounds with an orphaned read | Spurious CancellationException errors |
      |---|---|---|
      | Plan run 3 | 7 of 20 (4 of 10 and 6 of 20 in repeat runs) | 5 |
      | Run-2 code | 2 of 20 | not counted |
      | Today | 0 of 20 | 0 |

      Probe Sf3Race.java ran a stall at realistic shapes: every read hangs, 4-16 threads, gaps of 0-5 ms, uniform 20-100 ms deadlines, and 2,000-8,000 callers. In 9 runs it showed no orphaned read and no spurious error. Every caller ended with its own TimeoutException, with 7-54 reads against 2,000-8,000 today.
    * Why minor: the window is microseconds wide and needs an empty cache (startup, failed warm-up, eviction or configured expiry), so the practical exposure is low and bounded. It still contradicts the absolute statements 'the read is cancelled when the last caller that joined it gives up' and 'a stuck read never holds later requests', and 'Errors ... unchanged' for the affected caller.
    * Recommended fix (one of two options):
      * Option (a): replace the publish().refCount(1) sharing with a registry in which joining, leaving and forgetting happen under one lock. Each flight has a Sinks.One result, a Disposable.Swap for the read and a waiting count. The first caller subscribes Mono.defer(loader).doFinally(forget) into the sink. Each caller's doOnCancel removes the flight from the map and disposes the read when the count reaches 0. Probe Sf3Fix.java (LockSingleFlight) showed 0 orphaned reads and 0 spurious errors in 20 rounds, and it kept every plan scenario: 96/100, the directed fresh read, 1 read for 5 callers, cancel on the last leave, the value for a caller still waiting, and a shared failure followed by a fresh read. The existing SingleFlightTest cases and mutants apply unchanged. Add a concurrent stress case that asserts no read stays subscribed after every caller has left.
      * Option (b): keep refCount and record the residual race in RISK-3A-022, soften the absolute wording listed above, and name the CancellationException('Disconnected') a joining caller can receive.
  * Clarifying questions: none. PV3-01 does not change approved scope or product behavior, and CHANGE-AA-010 stays implementation-allowed.

* PV-RUN-3 disposition (planner): validation passed with one minor item, so Step 3A is complete for plan sha256 d65080cf7bb981017f0c0179062b5382a2d1f466eee06ad6cd97d7e6a928cff1. The plan is not edited after this run, so the validated bytes stay the authoritative plan. PV3-01 stays open as WI-08 and as a remaining item in the handoff. When CHANGE-AA-010 is implemented, apply option (a), the lock-based registry: it keeps every planned test and mutant, and it removes the race. If the implementer keeps publish().refCount(1) instead, record the residual race as a deviation against RISK-3A-022.

## Implementation Paths Considered

### Selected: Behavior-preserving, configuration-driven remediation on the existing reactive stack

* Approach: keep Reactor, r2dbc-pool and Caffeine; add bounded, configurable behavior whose unset values keep today's behavior; gate every change of traffic eligibility, HTTP contract or third-party license on a named approval.
* Rationale: smallest change that satisfies every required behavior, verified by a planning-time compile-and-run harness with mutation checks.
* Evidence: .copilot-tracking/reviews/2026-11-19/ocrr-refund-qualification-research-review.md (findings F-001 to F-012)

### IP-01: resilience4j TimeLimiter and Retry around repository calls

* Approach: resilience4j TimeLimiter and Retry around repository calls
* Trade-offs: Approved library, uniform configuration; but adds a dependency, replaces working Reactor retry and changes error types callers see.
* Rejection rationale: Not required by any finding; higher risk than configuring the existing operators.

### IP-02: Fail the eligibility request (or mark it degraded) when the cohort lookup fails

* Approach: Fail the eligibility request (or mark it degraded) when the cohort lookup fails
* Trade-offs: Fixes APP-CORRECT-002 fully; changes the business outcome.
* Rejection rationale: Rejected by user decision UD-3A-001.

### IP-03: Caffeine AsyncCache or a loading cache for coalescing

* Approach: Caffeine AsyncCache or a loading cache for coalescing
* Trade-offs: Built-in coalescing; but a stuck future blocks the key until it completes, a shared future is not cancelled when its callers give up, and the cache bean types used by CacheController and the warm-ups would change.
* Rejection rationale: SingleFlight shares only the in-flight read through reference counting, so the read is cancelled when the last caller that joined it gives up (as an unshared read is today), and once any caller gives up, new callers start a fresh read instead of joining one that may be stuck.

### IP-04: refreshAfterWrite instead of expireAfterWrite

* Approach: refreshAfterWrite instead of expireAfterWrite
* Trade-offs: Serves stale rules during reload; requires a LoadingCache and changes cache types.
* Rejection rationale: Bigger change; the staleness trade-off is left to the owner (OQ-3A-010).

### IP-05: Put r2dbc into readiness now

* Approach: Put r2dbc into readiness now
* Trade-offs: Directly withdraws traffic on SQL loss.
* Rejection rationale: Architecture decision AF-001 is pending; generated as gated TGT-001-05.

### IP-06: Toxiproxy-based failure tests

* Approach: Toxiproxy-based failure tests
* Trade-offs: Precise network faults.
* Rejection rationale: Not an approved library; session KILL and container pause cover the required scenarios.

## Suggested Follow-On Work

* WI-01: Accepted-risk record for the default-cohort decision - Record UD-3A-001 as accepted risk for APP-REACT-003, APP-CORRECT-002 and AKS-ISTIO-015 with owner and review date (high).
  * Source: OQ-3A-003
  * Dependency: none
* WI-02: Config Server mirror - Supply a declared mirror of the ocrr-refund-qualification server configuration to resolve EG-001, EG-002, EG-003 and EG-005 (high).
  * Source: Step 2 evidence gaps
  * Dependency: Step 1 refresh
* WI-03: Probe and termination evidence - Supply Helm probe definitions, terminationGracePeriodSeconds and preStop (AF-004) so probe targets and shutdown budgets can be assessed (high).
  * Source: EG-004
  * Dependency: none
* WI-04: Rotate exposed credentials - Rotate the dev database credentials committed in application-local.yml (high).
  * Source: F-011
  * Dependency: CHANGE-AA-011
* WI-05: JUnit 4 tests - Add a vintage engine or migrate the two JUnit 4 classes so they run (medium).
  * Source: OBS-005
  * Dependency: none
* WI-06: ocrr-common-core artifact - Supply the internal library to verify health contributors, logging configuration and auto-configuration (medium).
  * Source: AF-005, EG-007
  * Dependency: none
* WI-07: Spring Retry decision - Platform governance decides on Spring Retry for Config client bootstrap retry and its values (medium).
  * Source: DISC-3A-001
  * Dependency: none
* WI-08: SingleFlight join/cancel race - When implementing CHANGE-AA-010, share the in-flight read through a lock-based registry (join, leave and forget under one lock), so a caller joining while the last caller cancels neither receives CancellationException('Disconnected') nor leaves an orphaned read; add a concurrent stress case (low).
  * Source: PV3-01 (Plan Validator run 3)
  * Dependency: CHANGE-AA-010 implementation

## Human SME Amendment Log (plan version 1.1, 2026-12-07)

The Human SME review that produced `.copilot-tracking/plans/reports/12-01-2026-ocrr-refund-qualification-code-level-resiliency-assessment-final.md` was applied to the authoritative plan as amendments AMEND-2026-12-01-001 to AMEND-2026-12-01-004 under `step3a-human-sme-amendment-instructions.md`. Version 1.0 of the plan and handoff are preserved unchanged in `.copilot-tracking/plans/2026-11-19/superseded/`.

| Amendment | Type | Subject | Before | After |
|---|---|---|---|---|
| AMEND-2026-12-01-001 | Priority override | F-007 / CHANGE-AA-007 | P1 (P1-RCV-006) | P0 (human SME; wave 1 unchanged) |
| AMEND-2026-12-01-002 | Priority override | F-006 / CHANGE-AA-006 | P1 (P1-RCV-005) | P2 (human SME; wave 1 unchanged) |
| AMEND-2026-12-01-003 | Disposition | F-008, F-009, F-010, F-012 | planned | rejected (user-confirmed; Step 2 findings unchanged) |
| AMEND-2026-12-01-004 | Implementation content | CHANGE-AA-001 to CHANGE-AA-007, CHANGE-AA-011 | version 1.0 targets | SME final-report code; 7 targets withdrawn, 3 added, DISC-3A-001 resolved, TGT-006-04 to targeted discovery |

Amendment decisions recorded by the planner (not SME decisions):

* Disposition of the four findings omitted from the final report: the report states none; the user confirmed `rejected` on 2026-12-07.
* Tests not rendered in the final report (testing_output_mode hidden) were revised to follow the SME code where the SME code broke them: TGT-001-06 (new R2dbcHealthContributorTest), TGT-002-03 (added registry for the existing CustomerCohortServiceTest), TGT-003-04, TGT-004-12, TGT-004-13, TGT-004-15, TGT-004-16, TGT-004-17, TGT-007-05. TGT-006-04 has no seam in the SME code and became targeted discovery (OQ-3A-014).
* Spring Retry approval from the SME is recorded as resolving DISC-3A-001 for Config client bootstrap retry only; a non-blocking governance record is requested (OQ-3A-015).
* No classification changed, so the Step 2 review was not amended.
* The amended illustrative code was not compiled (no repository source in this workspace); Step 4 compiles it.
* Suggested follow-on items WI-07 (closed by the SME decision) and WI-08 (CHANGE-AA-010 rejected) no longer apply.

Pre-Step-4 consistency validation (2026-12-07): every fenced YAML block parses with duplicate-key detection (44 blocks, 0 errors, no unexpected null fields); per-change amendment scopes equal the change-level implementation_allowed_scope; target-level pointers equal the amendment dispositions; counts reconcile (12 findings = 7 resiliency + 5 non-resiliency; 8 planned = P0 1 + P1 4 + P2 3 + P3 0 = wave 1 6 + wave 2 2; 4 rejected; 67 targets = 34 allowed + 8 gated + 1 discovery + 7 withdrawn + 17 rejected).
