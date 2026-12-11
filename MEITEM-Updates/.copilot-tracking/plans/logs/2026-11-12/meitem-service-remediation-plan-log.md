<!-- markdownlint-disable-file -->
# Planning Log: meitem-service Step 3A remediation plan (Atlas Global Cluster + independent regional active-active Kafka target)

* Plan: .copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md (consolidated authoritative artifact; implementation details are in the plan, no separate details file)
* Research inputs: .copilot-tracking/research/2026-11-12/meitem-service-research.md (Step 1 inventory, sha256 45a8fc9dfee50ea441a34d7322e6563926a49d2f4ea4b7ea544d7e68ef6888fd) and .copilot-tracking/reviews/2026-11-12/meitem-service-research-review.md (Step 2 review, sha256 25fae178680638535ae874144585d6e6223aad0c84b61d5761bf8c8a14da4638)
* Handoff: .copilot-tracking/plans/handoffs/03A-planning-summary.yml
* Engine: TEMP staging pipeline (parallel data modules per finding group, cross-group link resolution, build, render, validate, finalize); the plan is validated before it is written.
* Auto-derived entries: DR-01..DR-38 and WI-01..WI-03 are derived from the plan model; later entries are lead-authored.

## Discrepancy Log

Gaps and differences identified between research findings and the implementation plan.

### Unaddressed Research Items

* DR-01: ARCH-CONFLICT-001: Is IBM Db2 (SIMS) the system of record for corporate item identity (CIC), or a downstream legacy synchronization target?
  * Source: .copilot-tracking/reviews/2026-11-12/meitem-service-research-review.md (Appendix A.5 architecture_conflict; follow-up S2-FU-001)
  * Reason: Stays open by user decision and is routed to architecture governance review; the plan preserves the conflict and its not_assessed Db2 sub-evaluations (APP-AA-004: Db2 query timeouts; APP-AA-011: CIC allocation and SIMS writes on retry; APP-DB-003: Db2 and MongoDB item-create writes; MONGO-008: CIC identity; MONGO-009: Db2 plus MongoDB create flows; MONGO-011: cross-region uniqueness of CIC) and creates no Db2 remediation.
  * Impact: high (item-create, CIC and SIMS paths keep their Db2 behavior until the role is decided)
* DR-02: External health and probe evidence: EG-G-001 deployed liveness, readiness and startup probes, terminationGracePeriodSeconds and preStop per region; EG-G-002 VALIDATION_EXCLUSION_URLS value (JwtTokenFilter and Togglz lookup on probe paths); EG-G-004 gateway and APIM health probe targets; EG-G-005 SECURITY_ENABLED per environment; EG-G-007 MongoDB driver timeouts bounding the mongo contributor; EG-G-008 Db2 pool timeout bounding /health/jdbc
  * Source: .copilot-tracking/reviews/2026-11-12/meitem-service-research-review.md (Effective Probe and Shutdown Behavior, effective_probe_behavior external_evidence_required)
  * Reason: Externally owned (deployment_configuration and deployed_infrastructure disabled); the plan records the probe paths, the drain budget and the exclusion value as release gates, not repository changes.
  * Impact: medium (readiness and drain remediation take effect only when the deployment aligns)
* DR-03: Unresolved regional Kafka and Atlas infrastructure facts: deployed regional Kafka cluster topology; Cluster Linking or approved topic mirroring state; consumer offset translation and checkpoint state; regional bootstrap server values (BOOTSTRAP_SERVER per deployment); deployed Atlas zones, shards, electable nodes and quorum
  * Source: .copilot-tracking/reviews/2026-11-12/meitem-service-research-review.md (Appendix A.6 kafka_operating_scenario unresolved_infrastructure_facts)
  * Reason: Deployed topology is not verifiable from the repository; joint failure cases list them as external evidence.
  * Impact: medium
* DR-04: Approval-gated targets of CHANGE-AA-001 (F-001): TGT-001-05, TGT-001-07
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: A response deadline on these calls turns a slow dependency into an error at call sites that today swallow the error (workflow updates logged and skipped, vendor and IMT lookups returning empty, the partner email and spreadsheet-info calls) or that post a non-idempotent request whose outcome becomes unknown when the wait is cut (the bulk create-item self-call, the batch uploads, the APIM token request). Which outcome a cut wait must produce is a product decision that is not approved. Required approvers: Application owner, Product owner.
  * Impact: high (P1 P1-RCV-002; targets stay blocked until an approval record exists)
* DR-05: Approval-gated targets of CHANGE-AA-002 (F-002): TGT-002-01, TGT-002-02, TGT-002-03, TGT-002-04, TGT-002-05, TGT-002-06
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Caching issuer signing keys and using a last-known-good key set during an issuer outage change how quickly a rotated or revoked key stops being accepted and whether authentication fails closed during an issuer outage. Cache lifetime, stale window, refresh interval and issuer cap are security decisions that are not approved (EG-E-007). Reusing the APIM access token across DCAT pushes keeps a credential in memory and reduces the number of token requests sent to the APIM token endpoint (an externally observable operation count); the token lifetime contract and refresh margin are external (EG-E-007). Required approvers: APIM platform owner, Application owner, Security owner.
  * Impact: high (P1 P1-RCV-003; targets stay blocked until an approval record exists)
* DR-06: Approval-gated targets of CHANGE-AA-003 (F-003): TGT-003-04, TGT-003-05, TGT-003-06, TGT-003-07, TGT-003-08, TGT-003-09, TGT-003-10, TGT-003-11
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: A dedicated connection pool, a concurrency limit and an open circuit breaker reject calls that today would wait: enrichment-gateway lookups during item and enrichment requests would fail fast with a new error instead of queueing. Which requests may be rejected, and the limits themselves, need capacity data and a product decision that are not available. Required approvers: Application owner, Product owner.
  * Impact: high (P1 P1-RCV-003; targets stay blocked until an approval record exists)
* DR-07: Approval-gated targets of CHANGE-AA-004 (F-004): TGT-004-12, TGT-004-13, TGT-004-14
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: A configured wait limit turns a slow GTIN search into the SEARCH_UNAVAILABLE result instead of a late answer: a new failure outcome under dependency latency. A slow store makes the search answer SEARCH_UNAVAILABLE instead of a late result. Enables the new SEARCH_UNAVAILABLE outcome on slow lookups when a value is set. Required approvers: application owner, product owner (item search).
  * Impact: high (P1 P1-RCV-009; targets stay blocked until an approval record exists)
* DR-08: Approval-gated targets of CHANGE-AA-006 (F-006): TGT-006-08, TGT-006-09
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Adds fields to a document that another service creates and possibly reads, and adds one write per progress interval; the collection's record-scoped classification under the global cluster is not recorded. Automatic resume needs credentials and an ownership decision for a run the caller is no longer present for. Required approvers: application owner, architecture owner, database owner, owner of the service that creates bulkuploadProcess documents, product owner (bulk upload), security owner.
  * Impact: high (P1 P1-RCV-007; targets stay blocked until an approval record exists)
* DR-09: Approval-gated targets of CHANGE-AA-007 (F-007): TGT-007-11, TGT-007-12, TGT-007-13, TGT-007-14
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: A durable change-stream resume-token store is not selected, and whether the token is kept per instance or shared depends on the undecided change-stream ownership. Selects the scheduler lease store (a coordination collection that, under the approved Atlas rule that scheduler locks are coordination data, stays unsharded on the database primary shard) and decides that whichever instance of either region wins the lease runs each job. While that shard's primary is unreachable no instance runs the guarded jobs. Neither the lease product nor the job-to-region assignment is approved (Step 2 implementation boundary; Atlas design 'Applying the Contract'). Required approvers: Architecture owners, Database owners, Platform owners.
  * Impact: high (P0 P0-AA-006; targets stay blocked until an approval record exists)
* DR-10: Approval-gated targets of CHANGE-AA-008 (F-008): TGT-008-05, TGT-008-06, TGT-008-07
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Adding the owner predicate to record queries depends on the external model property and the backfill; before both, the predicate would hide existing documents that have no owner. The backfill of owningRegion for existing documents and the list of record-scoped collections where evidence is unclear are not decided. The record models live in the external meitem-core library; adding a persisted owningRegion property there is outside this repository. Required approvers: Application owners, Architecture owners, Database owners, meitem-core library owners.
  * Impact: high (P0 P0-AA-003; targets stay blocked until an approval record exists)
* DR-11: Approval-gated targets of CHANGE-AA-010 (F-010): TGT-010-04, TGT-010-07, TGT-010-10, TGT-010-11, TGT-010-12
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Changes the section-purge result: a partial purge returns deleteStatus false with the failed files, and a section without metadata no longer deletes its files before failing. Changes the stored blob name and therefore the URL returned to API clients and stored for DCAT; the naming scheme itself is not decided. Changes which store keeps the change when a digital-asset delete fails part-way: the metadata is marked deleted even if the file delete then fails, and getDigitalAsset reads the file by name, so a failed delete can leave a file that is still returned. A delete request whose metadata record is missing no longer removes the file. Deleting unreferenced files is a data-retention decision; the register, the job or lifecycle policy, the grace age and which region runs the job are not decided. Required approvers: API consumer owners, Application owner, DCAT integration owner, Product owner, Product owner (digital assets), Storage platform owner.
  * Impact: high (P0 P0-DUR-003; targets stay blocked until an approval record exists)
* DR-12: Approval-gated targets of CHANGE-AA-011 (F-011): TGT-011-03, TGT-011-04, TGT-011-05, TGT-011-06, TGT-011-07
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Accepting a client-supplied identity changes the create-attribute API contract. Accepting a client-supplied identity changes the duplicate-distribution API contract. Changes which create failures are retried: ambiguous failures stop being retried and become item errors. Defines a new request header contract on the create-item endpoints; identity handling for HTTP-initiated effects is outside the approved event-triggered processing design. Duplicate handling for HTTP-initiated creates needs a separately approved processing design (receipt store, retention, response for a repeat). Required approvers: application owner, architecture owner, database owner, owners of the API consumers, product owner, product owner (bulk upload).
  * Impact: high (P1 P1-RCV-004; targets stay blocked until an approval record exists)
* DR-13: Approval-gated targets of CHANGE-AA-012 (F-012): TGT-012-04, TGT-012-05, TGT-012-06, TGT-012-07
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: An application-level resend republishes an Optiva event, which changes the number of externally observable events and relies on consumer duplicate handling that is external (EG-D-006); it is part of the unapproved completion design for additional effects (ADR-PROCESSING-001). Recording unacknowledged Optiva events for later resend is a completion and reconciliation design for an outbound event. The approved processing design (ADR-PROCESSING-001, contract row Additional effects) requires a separately approved design for outbound events; none is approved. Required approvers: Application owner, Database owner, Optiva topic consumer owners, Product owner.
  * Impact: high (P1 P1-DUR-001; targets stay blocked until an approval record exists)
* DR-14: Approval-gated targets of CHANGE-AA-013 (F-013): TGT-013-03, TGT-013-04
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: An application-level resend republishes an Optiva event, which changes the number of externally observable events and relies on consumer duplicate handling that is external (EG-D-006); it is part of the unapproved completion design for additional effects (ADR-PROCESSING-001). Recording unacknowledged Optiva events for later resend is a completion and reconciliation design for an outbound event. The approved processing design (ADR-PROCESSING-001, contract row Additional effects) requires a separately approved design for outbound events; none is approved. Required approvers: Application owner, Database owner, Optiva topic consumer owners, Product owner.
  * Impact: high (P1 P1-RCV-004; targets stay blocked until an approval record exists)
* DR-15: Approval-gated targets of CHANGE-AA-014 (F-014): TGT-014-09, TGT-014-10, TGT-014-11, TGT-014-12, TGT-014-13, TGT-014-14, TGT-014-15, TGT-014-16, TGT-014-17, TGT-014-18, TGT-014-22
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Changing whether an item operation succeeds when a workflow mutation fails, or recording failed mutations for replay, changes the business outcome and the number of calls to the workflow service; the approved processing design leaves completion of additional effects to a separate decision (ADR-PROCESSING-001 contract row Additional effects). Completing the spreadsheet-info update inside the duplicate-distribution request makes that request wait for meitem-api (bounded by the configured deadline); the response content does not change, but its latency now depends on another service. Returning an error instead of an empty, false or null result changes success and failure classification and the customer-visible result: a GTIN modification fails instead of taking the 'GTIN not present' branch, a next-item request fails instead of returning nothing, vendor names and vendor email lookups fail instead of returning empty values, and the IMT preference job reports an IMT failure instead of 'no active merchant found'. The HTTP status the existing exception handling produces for the new exception is part of the decision. Required approvers: Application owner, Product owner, Workflow service owner.
  * Impact: high (P1 P1-RCV-001; targets stay blocked until an approval record exists)
* DR-16: Approval-gated targets of CHANGE-AA-016 (F-016): TGT-016-06, TGT-016-07
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Adds a new header to every outbound partner request, which changes the request contract seen by partner services. Required approvers: Partner API owners (DCAT/APIM, workflow, vendor, partner pod, enrichment gateway, batch service), Security owner.
  * Impact: medium (P2 P2-OBS-001; targets stay blocked until an approval record exists)
* DR-17: Approval-gated targets of CHANGE-AA-018 (F-018): TGT-018-02, TGT-018-03, TGT-018-07, TGT-018-08, TGT-018-12
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Failure outcome changes from an error status to an aborted 200 transfer: a storage failure after the first bytes of the invalid-GTIN download no longer reaches the error handler, and Range requests receive the whole file instead of partial content. Size limits decide which uploads, request bodies and inline assets are accepted; values depend on product file-size requirements. Required approvers: Application owner, Product owner.
  * Impact: high (P1 P1-RCV-009; targets stay blocked until an approval record exists)
* DR-18: Approval-gated targets of CHANGE-AA-019 (F-019): TGT-019-01, TGT-019-02, TGT-019-03, TGT-019-04, TGT-019-05, TGT-019-06
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: A brand update that races with another update of the same brand no longer reports 'Successfully created the brand' while overwriting the other update; the caller now receives the existing empty error result. The conflict outcome is a product decision. An attribute update that races with another update of the same attribute now replaces nothing and returns the existing empty result instead of silently overwriting the other update; the conflict outcome seen by the caller is a product decision. The error count of a bulk upload is a stored business value. It is now computed by the server from the counts stored at that moment, so under concurrent count updates the stored value differs from today's (the lost update no longer happens), and malformed stored counts (a long outside the int range, a numeric string) are handled differently from today's Number cast. When two editors request the lock at the same moment, the later request now receives the existing 'Lock already created' error instead of an apparent success that silently replaces the first editor's lock and rewrites the draft; this changes who wins a concurrent lock request and what the losing caller sees. Required approvers: Application owners, Product owner for attribute master data, Product owner for brand master data, Product owner for bulk item upload, Product owner for item drafts.
  * Impact: medium (P2 P2-NR-001; targets stay blocked until an approval record exists)
* DR-19: Approval-gated targets of CHANGE-AA-020 (F-020): TGT-020-09
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Each notification email will carry only its own request's item name, CIC, hierarchy, initiator and vendor values. Emails that today show a CIC, group or category left over from an earlier request (for example a draft item after an item-overview item) will show those fields empty instead, which changes recipient-visible content. Required approvers: Privacy owner, Product owner (item action notifications).
  * Impact: medium (P2 P2-NR-001; targets stay blocked until an approval record exists)
* DR-20: Approval-gated targets of CHANGE-AA-021 (F-021): TGT-021-02, TGT-021-03, TGT-021-04, TGT-021-05, TGT-021-06, TGT-021-07, TGT-021-08, TGT-021-09
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Logging sanitization: credential header values, request bodies, method argument and return values and message content stop appearing in logs. The security owner approves the redaction rules; operations confirms that no search, dashboard or alert depends on the removed text. Redaction: the APIM credential maps are excluded from the generated toString of the configuration object. The failure body of the diagnostic /health/jdbc endpoint changes from text that includes the database error message to a fixed message; the status code stays 500. The persisted item audit record stops storing credential-bearing request headers (subscription keys, secondary authorization tokens, cookies) in addition to the authorization header it already drops. Required approvers: API owner (meitem-service), Application security owner, Item audit record owner, Operations owner (log consumers).
  * Impact: medium (P2 P2-NR-001; targets stay blocked until an approval record exists)
* DR-21: Approval-gated targets of CHANGE-AA-022 (F-022): TGT-022-04, TGT-022-05, TGT-022-08, TGT-022-09, TGT-022-10
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Changes how image URLs returned to API callers and sent to the DCAT partner are signed: one shared static read token becomes a per-blob, read-only, short-lived signature. Links stop working after the approved lifetime, partners and clients must fetch within it, and the signing credential and its lifetime are security decisions. Required approvers: API owner (meitem-service), Application security owner, DCAT partner integration owner.
  * Impact: medium (P2 P2-NR-001; targets stay blocked until an approval record exists)
* DR-22: Approval-gated targets of CHANGE-AA-023 (F-023): TGT-023-03, TGT-023-04, TGT-023-08
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Changes the HTTP status meaning of every health response: DOWN becomes 500 instead of 503 and UNKNOWN becomes 400 instead of 200 for probes, gateways and monitors. Introduces a new startup failure outcome: the application refuses to start when the APIM settings are empty, where today it starts and fails later on the DCAT and APIM token paths. show-details always would expose component details (MongoDB server information, error class names) on the unauthenticated /item/management/health paths. Required approvers: Application owner, Platform owner, Platform owner (AKS probes, global load balancer and API gateway health checks), Security owner.
  * Impact: medium (P2 P2-NR-001; targets stay blocked until an approval record exists)
* DR-23: Approval-gated targets of CHANGE-AA-024 (F-024): TGT-024-04
  * Source: Plan Section 10 approval_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Choosing one Spring Security release line replaces the authentication and token-validation library versions the service runs today; 6.4.1 core may have been pinned for a security fix. Required approvers: Application owner, Application security owner.
  * Impact: medium (P2 P2-NR-001; targets stay blocked until an approval record exists)
* DR-24: Targeted discovery TGT-006-09 (CHANGE-AA-006, BulkUploadRunRecovery): How a resumed run authenticates the create-item calls (security decision); Which pod and region claims a stale run (lease or ownership mechanism not approved); Stale-heartbeat threshold for declaring a run interrupted
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: An automatic resume cannot be illustrated responsibly: the create-item self-calls of a run use the original caller's tokens, which exist only in the memory of the pod that accepted the upload, and persisting or minting tokens for a later run is a security decision; no lease or ownership mechanism is approved to decide which pod and region claims a stale run; and the stale-heartbeat threshold is not decided.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-25: Targeted discovery TGT-007-14 (CHANGE-AA-007, Durable ChangeStreamResumePoint adapter): Approved resume-token store; Change-stream ownership (every instance, one instance per region, or one owner overall); Fallback when a stored token is older than the oplog window (resume fails with history lost)
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The durable store for change-stream resume tokens is not selected, and whether the token is per instance or shared depends on the undecided change-stream ownership (every instance today).
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-26: Targeted discovery TGT-008-05 (CHANGE-AA-008, owningRegion property on the meitem-core record models): meitem-core version that adds a persisted owningRegion property to every record-scoped model; List of record-scoped models and collections (architecture governance)
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The record models (ItemTransientModel, ItemOverviewModel and the other record-scoped models) are generated or owned outside this repository in the meitem-core library, whose members are not visible here.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-27: Targeted discovery TGT-008-06 (CHANGE-AA-008, owningRegion backfill for existing documents): Approved backfill rule and runbook; Record-scoped collection list; Index and shard-key creation (external, database team); Creation paths that write record-scoped collections without the insert listener and therefore need the backfill (or assignOnUpsert) for every document they create: replace upserts with an application-assigned id, update upserts (MongoTemplate.upsert in CommonItemAttributeServiceImpl.java, the UpdateOneModel upserts sent through bulkWrite in ImtServiceImpl.java) and raw-driver writes through MongoTemplate.getCollection(...)
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The backfill rule (how the owner of an existing record is determined), its execution mechanism, the list of record-scoped collections where evidence is unclear, and the creation paths that bypass the insert listener are not decided.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-28: Targeted discovery TGT-008-07 (CHANGE-AA-008, fixItemTypeAfterEgProcessing (query criteria)): owningRegion getter on ItemTransientModel (meitem-core); Completed backfill for transientitem and transientsellingattributes
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The owner of the loaded ItemTransientModel can be read only through a model property that does not exist yet in the external meitem-core library, and before the backfill an owner predicate would match no existing document.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-29: Targeted discovery TGT-010-12 (CHANGE-AA-010, BlobOrphanReconciliation): Durable register for orphan candidates (store and owner); Cleanup job or storage lifecycle policy; Grace age before an unreferenced file is removed; Which region runs the job and how single ownership is enforced; Storage soft-delete and lifecycle settings (EG-F-001)
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The reconciliation design is not decided: no durable register store, cleanup job versus storage lifecycle policy, grace age or job ownership region is approved, and scheduler lease ownership is undecided for this service.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-30: Targeted discovery TGT-011-05 (CHANGE-AA-011, CreateItemOperationDeduplication): Receipt store and retention for create-item operation identities; Placement of receipts on the global cluster (owningRegion or global collection); Response contract for a repeated create (first result, conflict or accepted)
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The receipt store for create-item operation identities, its retention, its placement on the global cluster (region-owned or global document) and the response returned for a repeated create are not decided, and the approved processing design covers event-triggered flows only; HTTP-initiated effects need a separately approved design.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-31: Targeted discovery TGT-011-06 (CHANGE-AA-011, AttributeServiceImpl.createAttribute): Whether and how clients supply an idempotency key or attribute id for creates; Interaction with the existing attribute-name duplicate check
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: A client-supplied attribute identity or idempotency key changes the create-attribute request contract; AttributeData comes from an external library, and whether clients send a key, how it maps to attributeId and how the existing name-duplicate check interacts with it are product and API decisions.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-32: Targeted discovery TGT-011-07 (CHANGE-AA-011, DirectStoreDistributionServiceImplV1.prepareDistributionForDuplication): Request field or header carrying the operation identity for duplicate-card creation; Detection rule for a repeated duplicate-card request
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Making a repeated duplicate-card request return the first card needs a client-supplied operation identity in the request contract (models in an external library) and a decision on how a repeat is detected; neither is decided.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-33: Targeted discovery TGT-012-06 (CHANGE-AA-012, OptivaPublishFailureRecorder store implementation): Store product and collection for unacknowledged Optiva events; Whether the failure record is record-scoped (owningRegion + item id shard key) under ADR-ATLAS-001; Retention and cleanup of resolved failure records; Uniqueness rule (one record per eventId or per item and ingredient)
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The completion and reconciliation design for outbound events (ADR-PROCESSING-001 contract row Additional effects) is not approved, so the store that holds unacknowledged Optiva events, its owningRegion assignment and shard key under the Atlas Global Cluster design, its uniqueness rule and its retention are undecided. Inventing a collection would invent an outbox or failure store.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-34: Targeted discovery TGT-014-18 (CHANGE-AA-014, WorkflowServiceClient mutations (draft, start, progress, updateItemLifecycleStatus, addBulkLocations, updateWorkflow, removeCsdDistribution)): Which workflow mutation failures must fail the caller and with which HTTP status; Durable record and replay owner for failed workflow mutations, if any (store, owningRegion, retention); Workflow service idempotency for repeated draft, start, progress and lifecycle calls (EG-D-007); Ordering rule for the asynchronous lifecycle status updates from four call sites
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The completion and reconciliation design for HTTP-initiated workflow mutations is not approved (ADR-PROCESSING-001 contract row Additional effects names it as a separate decision), the workflow service's idempotency for repeated draft, start and lifecycle calls is external (EG-D-007), and the product has not decided which mutation failures may fail the item operation. Writing either a failing variant or a repair record would invent that design.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-35: Targeted discovery TGT-017-09 (CHANGE-AA-017, GlobalClusterZoneFailoverTest): Approved environment for zone-sharded failover tests (Atlas test project with zones, or a local sharded cluster with zone ranges); Connection settings and credentials handling for that environment; Which record-scoped collections and owningRegion values the test seeds (follows the approved shard-key rule)
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: No approved environment exists for a zone-sharded cluster test. The candidates are an Atlas test project with zones, or a local sharded cluster with config servers, a router and zone ranges on {owningRegion, record identifier}. A single replica set or one container cannot show the per-zone primary behavior.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-36: Targeted discovery TGT-018-04 (CHANGE-AA-018, FileValidation.createWorkbook): Rewrite the Workbook consumers on the POI event API, or approve a streaming reader library; Whether xls uploads must stay supported
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: POI 5.2.3 has no streaming reader that returns a Workbook: the only streaming path for xlsx is the SAX event API (XSSFReader with a sheet handler), which cannot feed validateExcelFile, headerColumsCheckingDSD, validateRowCount and DsdUploadService.uploadBulkDsdDistribution, all of which take a Workbook; xls has no streaming equivalent in use. Choosing between rewriting those consumers on the event API and adopting a third-party streaming reader that is not on the approved library list needs an application-owner and library-governance decision.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-37: Targeted discovery TGT-018-09 (CHANGE-AA-018, ItemController.generateTodoReport): What the audit log records for file-download responses; Whether ItemReport may carry its bytes instead of a ByteArrayInputStream
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: The controller must keep returning a byte-array resource: the item audit aspect serializes ItemController return values into the audit log, and a stream-backed body failed that serialization before (the STAB-806 code comment at this line). Removing the copy needs a decision on what the audit log records for file downloads, or a report type that exposes its bytes, which the cited evidence does not cover.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-38: Targeted discovery TGT-024-04 (CHANGE-AA-024, dependencies: spring-boot-actuator-autoconfigure:3.3.11, spring-security-core:6.4.1 (with spring-security-web/oauth2-resource-server 6.3.4, spring-security-crypto 6.3.8)): Spring Boot 3.3 patch release for the plugin (>= 3.3.11) and its managed versions; Single Spring Security release line for core, web, config, crypto and oauth2-resource-server (security owner); Whether the other patch-level pins in the same block (spring-webmvc/webflux 6.1.14, tomcat-embed-core 10.1.42, netty-handler 4.1.118.Final, spring-security-crypto 6.3.8) are security pins that must stay above the chosen Boot patch release
  * Source: Plan Section 10 targeted_discovery_register (.copilot-tracking/plans/2026-11-12/meitem-service-remediation-plan.instructions.md)
  * Reason: Removing either pin would downgrade it. Dropping the actuator-autoconfigure 3.3.11 pin falls back to 3.3.4, and the 3.3 dependency management manages Spring Security 6.3.x, below the 6.4.1 core. Aligning them needs two decisions this plan cannot make. First, the Spring Boot 3.3 patch release for the plugin (at least 3.3.11; no 3.3.11+ dependency POM is cached to verify its managed versions). Second, one Spring Security line: 6.3.x at or above 6.3.8 downgrades core from 6.4.1, while 6.4.x is built for Spring Framework 6.2, newer than the 6.1 line this build runs.
  * Impact: medium (only this target is blocked; the rest of the change stays implementable)
* DR-39: IBM Db2 sub-evaluations (APP-AA-004 Db2 query timeouts, APP-AA-011 CIC/SIMS on retry, APP-DB-003 Db2+MongoDB create, MONGO-008 CIC identity, MONGO-009 Db2+MongoDB create, MONGO-011 CIC uniqueness)
  * Source: .copilot-tracking/reviews/2026-11-12/meitem-service-research-review.md (Architecture Conflict Handling; Appendix A.5 architecture_conflict)
  * Reason: ARCH-CONFLICT-001 stays open by user decision; the sub-criteria are not_assessed, so no remediation may be planned for them.
  * Impact: high (item-create flows that write Db2 keep their current timeout, retry and identity behavior until governance resolves the Db2 role)
* DR-40: Dormant bulk-upload Kafka consumer and bulk producer (S2-OBS-001, S2-OBS-002)
  * Source: .copilot-tracking/reviews/2026-11-12/meitem-service-research-review.md section 4.2 Observations
  * Reason: Their controls are not_assessed (DORMANT); planning them would remediate controls without a finding.
  * Impact: medium (enabling the consumer later needs the Kafka and Processing consumer contract first)
* DR-41: Code paths with the same defect pattern but no Step 2 evidence (CommonItemServiceV3Impl delete methods, FileServiceImplV4.downloadInvalidGtinDataAsExcel, IngredientAttributesFilesService shared result list, the other parallel-stream sites on the common pool)
  * Source: group authoring notes in the open questions of CHANGE-AA-004, CHANGE-AA-009, CHANGE-AA-018 and CHANGE-AA-020
  * Reason: Step 3A may inspect only cited files and symbols and may not create findings.
  * Impact: medium (the same failure modes remain on the uncited paths)
* DR-42: The token issuer URL is taken from the inbound token itself (dynamic issuer trust)
  * Source: source/src/main/java/com/albertsons/meitem/interceptor/DynamicJwtTokenValidator.java (observed while planning CHANGE-AA-002)
  * Reason: Not part of any Step 2 finding; issuer trust is security behavior that the plan must preserve exactly.
  * Impact: high if confirmed (security owner review, outside this plan)

### Plan Deviations from Research

* DD-01: CHANGE-AA-012 (Optiva publish) is P1-DUR-001, not P0-DUR-003
  * Research recommends: Brief: evaluate P0-DUR-003 / P0-DUR-002 versus P1-DUR-001
  * Plan implements: P1-DUR-001 with an explicit P0 evaluation and an open question to the product owner
  * Rationale: P0-DUR-003 needs a critical business transaction; the publish is toggle-gated, external side effects are unknown and consumers are external, so criticality is not established. P0-DUR-002 does not apply because the 201 reports item creation, which is already durable in MongoDB.
* DD-02: CHANGE-AA-006 (termination) stays P1-RCV-007
  * Research recommends: Brief: evaluate P0-DUR-001 for 202-accepted bulk uploads
  * Plan implements: P1-RCV-007; P0-DUR-001 evaluated and rejected
  * Rationale: Pending bulk items stay durable: failed items are marked, completed creates remove their transient data and a rerun of the same upload id selects only pending items, so accepted work is recoverable.
* DD-03: CHANGE-AA-009 does not realign mongoTemplate onto the transaction manager's database factory
  * Research recommends: Brief: align the template and the transaction manager on one factory
  * Plan implements: A private transaction manager built on the template's own factory, opt-in per environment; existing @Transactional boundaries unchanged
  * Rationale: Realigning changes the commit path and exception types of every @Transactional flow, including the Db2 plus MongoDB create flows held under ARCH-CONFLICT-001; recorded as an open question.
* DD-04: CHANGE-AA-016 puts the region into the log pattern instead of a new MDC servlet filter
  * Research recommends: Brief: region in log MDC through a new servlet filter
  * Plan implements: logging.pattern.console carries the region from the region identity property
  * Rationale: Covers scheduled, async and change-stream threads too and needs no edit of LoggingInterceptor; a release gate checks one log line after deployment.
* DD-05: CHANGE-AA-006 keeps the default @Async executor outside the framework-managed executor lifecycle and adds a bounded drain step
  * Research recommends: Brief: make the default @Async executor a managed bean with waitForTasksToCompleteOnShutdown
  * Plan implements: AsyncExecutorDrain runs one lifecycle phase below the web server's graceful drain and waits with a bound; both settings or neither
  * Rationale: Framework-managed executor beans stop before the request drain, which would reject work from requests that are still draining.
* DD-06: CHANGE-AA-023 states today's effective health behavior under the real keys and gates the declared intent
  * Research recommends: Brief/user emphasis: fix the unbound health keys under management.endpoint.health.*
  * Plan implements: Allowed: remove the unbound keys and state show-details never and the default status mapping; gated: show-details always (security) and the declared 400/500 mapping (platform)
  * Rationale: Making the declared intent effective exposes component details on unauthenticated paths and changes probe HTTP status meaning, both of which need approval.
* DD-07: No startup probe group is planned
  * Research recommends: User emphasis: include a startup probe group
  * Plan implements: Recorded under not_planned_health_items in the Health and Probe Coverage section
  * Rationale: APP-AA-013 and JVM-014 are not_assessed and AKS-ISTIO-002 is compliant, so a startup group has no approved finding; the deployed startup probe (EG-G-001) is external and should target the liveness path.
* DD-08: MongoReadinessRecoveryTest (TGT-017-10) became generated during integration
  * Research recommends: The assurance group marked it targeted discovery because the readiness contributor was authored in parallel
  * Plan implements: Generated container test in the readiness check's package using its package-private client factory
  * Rationale: The readiness change fixed the class and factory, so the blocking fact no longer exists; a targeted-discovery reason that only waits for parallel work is not valid.
* DD-09: The generic @Scheduled run counter does not count a trigger skipped by an ownership guard
  * Research recommends: Scheduling group cross-group requirement on CHANGE-AA-015
  * Plan implements: ScheduledJobSignalsAspect.markCurrentRunSkipped (wave 1) and the gated lease guard calls it on both skip paths
  * Rationale: Without it, non-owner instances would report successful runs while the owner fails; the marker keeps the wave order (wave 1 provides, wave 2 consumes).
* DD-10: Image URL signing keys live under azure.storage.image-url-signing, not a new meitem.* sub-block
  * Research recommends: Brief: new keys under meitem.<group>
  * Plan implements: azure.storage.image-url-signing (the non-resiliency credentials group owns azure.storage)
  * Rationale: Keeps the signing settings next to the storage account settings they depend on; the block is new, so no scalar key collides.

Plan Validator run 1 (2026-11-13, plan sha256 bfbb3f78...b373a9). Status: failed, with 7 major and 13 minor findings. Kit: %TEMP%\pv_ms12_1 (parse/show/dumpcode/graph/s2cmp/dropped/overlap/fields/vcmd/cmds/counts/scan/misc/grp scripts, plus reviewer folders rev_001, rev_hc2, rev_ex, rev_hl, rev_rg, rev_dt, rev_kfns, rev_as). These checks came back clean: the dependency, co-release, blocked_by and wave graph (0 issues); the evidence IDs and excerpts, which are byte-equal to Step 2 (24 changes); the mapping of all 24 findings, one primary change each; the priority rule IDs, all present in policy 1.3.0; P0/P1 holding resiliency changes only; and the absence of workflow IDs in code comments and narratives, of hardcoded regions, and of Db2 remediation.

* DD-11 (major): CHANGE-AA-001 / TGT-001-27. The allowed test `OutboundClientConfigTest.workflowRestTemplateKeepsItsHeadersAndBaseUrl` always fails.
  * Research recommends: Tests that prove the RestTemplate keeps today's headers and base URL (F-001 behavior preservation).
  * Plan implements: `assertThat(acceptHeader.get()).isEqualTo("*/*")` on a GET through the workflow RestTemplate.
  * Rationale: A harness (rev_001\h\AcceptProbe.java, spring-web 6.1.1 + Boot 3.2.0) showed that RestTemplate's AcceptHeaderRequestCallback overwrites the builder's default Accept header, so the server receives `text/plain, application/json, application/*+json, */*`. The result is the same with and without the change, so the first CHANGE-AA-001 validation command fails in the allowed scope. Required correction for TGT-001-27: capture and assert `Content-Type == application/json` (from defaultHeader) and the request path `/workflow/item`; drop the Accept equality or change it to `contains("*/*")`; and update the narrative.
* DD-12 (major): CHANGE-AA-004 / TGT-004-02 (affects allowed TGT-004-03, -04, -05, -06, -15 and acceptance criterion 1). The unconfigured fan-out executor is not today's executor.
  * Research recommends: Move the fan-out off the shared default executor and keep today's behavior while the setting is unset.
  * Plan implements: `FanOutExecutors` returns `ForkJoinPool.commonPool()` for unconfigured pools and for `COMMON_POOL`.
  * Rationale: `CompletableFuture.supplyAsync(supplier)` without an executor uses the common pool only when common-pool parallelism is greater than 1; otherwise it uses a new thread per task. A JRE 21 probe (rev_ex\Cpu.java) gave `Thread-0` (ThreadPerTaskExecutor) with ActiveProcessorCount 1 and 2, and the JDK 17 logic is the same. On pods with 2 or fewer CPUs, the allowed set therefore serializes the 6 GTIN store lookups, the warehouse lookups and the to-do lookups onto one shared common-pool worker. That creates a starvation risk before any per-call deadline exists, and JVM-002 (CPU count) is not assessed. Required correction:
    * In TGT-004-02, add `private static final Executor DEFAULT_ASYNC = new CompletableFuture<Void>().defaultExecutor();` and return it for unconfigured pools and for the unmanaged instance.
    * In TGT-004-15, assert `isSameAs(new CompletableFuture<Void>().defaultExecutor())`.
    * Update the narratives of TGT-004-02..06, the yml comment in TGT-004-03, the proposed_behavior and acceptance criterion 1 to read "CompletableFuture's default async executor (common pool when its parallelism > 1, otherwise a thread per task)".
* DD-13 (major): CHANGE-AA-014 / TGT-014-03 (same pattern in TGT-014-01, -02, -04 and in gated TGT-014-10, -12, -13). Allowed targets add new log content that contains a user identifier.
  * Research recommends: Signal swallowed dependency failures without changing results, logging sanitization or privacy behavior.
  * Plan implements: `log.error("Vendor name lookup failed; returning an empty vendor name: {}", e.toString())` in `CommonDistributionServiceImpl.getVendorName`, which logs nothing today.
  * Rationale: The URI carries `addParameter("email", email)` (CommonDistributionServiceImpl.java lines 1244-1254). The `toString()` of a WebClientResponseException or WebClientRequestException includes the full request URI, so every vendor-service failure would write the user's email into an ERROR log. Under the governing prompt, logging and PII handling are approval-required. Required correction: in TGT-014-01, -02, -03 and -04 (and gated -10, -12, -13), log a sanitized descriptor instead of `e.toString()`: the exception simple class name, plus the status code for a WebClientResponseException. Never log the URI or the message. Alternatively, set TGT-014-03's log line to implementation_allowed false and approval_required true (approvers: application owner and security owner) and keep only the signal call allowed.
* DD-14 (major): CHANGE-AA-014 / TGT-014-19 (allowed) versus gated TGT-014-10 to TGT-014-17. The approved release cannot pass its own tests.
  * Research recommends: Keep the tests that prove a behavior in the same change. Surfacing failures is approval-gated.
  * Plan implements: TGT-014-19 `DependencyFailureSignalsTest` pins today's swallowed results: `getNextItem` returns null; vendor name and `getVendorEmails` return empty; gtin `/broken` returns false; `fetchDataFromImt` returns null. No gated target edits that test or the existing tests that pin the same results.
  * Rationale: Once TGT-014-10..17 are approved, these calls throw. The following tests then fail, and the change's "after product approval" commands (`*DependencyFailureSignalsTest`) and the full suite fail with them:
    * `DependencyFailureSignalsTest`
    * `WorkflowServiceClientTest.testGetNextItem_returnsNullOnError` (lines 845-858)
    * Three `getVendorName` tests in `CommonDistributionServiceImplTest` (lines 5074-5091)
    * `VendorUtilTest` (lines 102-115; the NPE stops being caught after the catch narrows)
    
    Step 4 would need test edits outside the frozen scope. Required correction: add a gated test target to CHANGE-AA-014 (approval_required true, co_release_all with TGT-014-10..17, depends_on TGT-014-19). It flips or removes the result assertions in DependencyFailureSignalsTest, keeping the signal assertions through catchThrowable, and updates the listed existing tests. Then make the after-approval command name those tests.
* DD-15 (major): CHANGE-AA-018 / TGT-018-03 and TGT-018-12. An allowed streaming download changes the failure outcome.
  * Research recommends: Bound memory use without changing HTTP or failure semantics; gate anything else.
  * Plan implements: `downloadInvalidGtinDataAsExcel` returns an anonymous `InputStreamResource` subclass over `blob.openInputStream()`, with `approval_required: false` and `existing_business_behavior_preserved: true`.
  * Rationale: The target's own narrative and the change risks state that a storage failure after the first bytes "ends the transfer early instead of returning an error status". Today the whole blob is read before the response, so failures reach GlobalExceptionHandler (FileServiceImplV3.java lines 83-98). After the change, the client gets a 200 with a truncated body. In addition, Spring 6 excludes only the exact `InputStreamResource` class from Range handling, so the subclass gets multi-range support that calls `getInputStream()` twice and throws after the headers are sent. Required correction:
    * Set TGT-018-03 and TGT-018-12 to implementation_allowed false, approval_required true, with the reason "failure outcome changes from error status to an aborted 200 transfer" and the TGT-018-02/-07 approvers.
    * Move `*FileServiceImplV3Test` into an after-approval command.
    * Update the approval_summary.
    * If streaming is approved, return a plain `InputStreamResource` with an explicit Content-Length.
* DD-16 (major): CHANGE-AA-020 / TGT-020-05 (allowed, wave 4) versus CHANGE-AA-010 / TGT-010-21 (allowed, wave 3). The allowed set breaks an allowed test.
  * Research recommends: Remove the shared response list without changing results.
  * Plan implements: TGT-020-05 adds a sixth parameter to the private `processFileUpload` (and to `addFailedFileResponse`). TGT-010-21 calls `ReflectionTestUtils.invokeMethod(service, "processFileUpload", <5 args>)` (code TGT-010-21 line 67).
  * Rationale: invokeMethod matches by name and argument count, so once both changes are present `DistributionSpreadsheetServiceTest` fails, in either selection order. CHANGE-AA-020's compatibility text ("no DistributionSpreadsheetService test exists today") is stale. Required correction (preferred): keep the 5-argument signature and make `processFileUpload` return the built `DistributionSpreadsheetFileUploadResponse`, which the caller adds to its local list. Alternative: add an allowed test target to CHANGE-AA-020 that passes `new ArrayList<>()` as the sixth argument (co_release_all with TGT-020-05, depends_on TGT-010-21). In either case, add `DistributionSpreadsheetServiceTest` to the CHANGE-AA-020 affected_files and validation_commands and fix the compatibility sentence.
* DD-17 (major): CHANGE-AA-017 / TGT-017-08 versus CHANGE-AA-013 / TGT-013-01 and -02. An allowed container test cannot pass against a correct implementation.
  * Research recommends: Assurance tests on the production publish path, covering event identity under Kafka Rule 006.
  * Plan implements: `KafkaRegionalClusterRecoveryTest` publishes with `sendMessage(...)` and asserts the `eventId` and `originRegion` headers.
  * Rationale: In TGT-013-01, only `sendEvent(key, eventId, message)` adds those headers. `sendMessage` stays unkeyed without headers, and production moves to `sendEvent` in TGT-013-02. The containerTest command and the release gate "KafkaRegionalClusterRecoveryTest executed and passed" therefore cannot succeed, and the production path is never tested. Required correction:
    * In TGT-017-08, both tests use `kafkaPublishService.sendEvent("assurance-item", eventId, payload)` and assert the key, the eventId header value and originRegion.
    * Add TGT-013-01 to depends_on and validates_target_ids.
    * Reword the CHANGE-AA-013 cross-group requirement to "records sent through sendEvent carry eventId and originRegion; sendMessage stays unkeyed".
* DD-18 (minor): CHANGE-AA-001 graph and hygiene. TGT-001-10, -11 and -28 use `OutboundClients` constants and the timeouts that the TGT-001-02 constructor publishes, but they depend only on TGT-001-03. TGT-001-09 re-lists the existing `Autowired` import as new. Correction: add depends_on TGT-001-02 to TGT-001-10, -11 and -28, and drop the duplicate import.
* DD-19 (minor): CHANGE-AA-003 / TGT-003-05 (gated) and TGT-003-01.
  * TGT-003-05: `computeIfAbsent` keys `dependency` and `dependency#connect-only` each build a ConnectionProvider named `meitem-<dependency>`. The enrichment gateway uses both, so its effective cap is 2 × max-connections. Correction: keep one provider per dependency and reuse it for both connectors; TGT-003-14 asserts one provider.
  * TGT-003-01: does not restate the `builder()`/`connectBoundedBuilder()` comments of TGT-001-02, which become stale after TGT-003-01 ("plain builder when neither is set"). Correction: restate the comments in TGT-003-01.
* DD-20 (minor): Validation-command labels.
  * In CHANGE-AA-002, -003 and -012, command 2 is labeled "After ... approval only" but names only allowed tests (`*APIMUtilTest`, `*OutboundClientsReuseTest`, `*KafkaPublishServiceTest`).
  * CHANGE-AA-010 commands 2 and 4 overlap, with a double comment.
  * CHANGE-AA-020 command 2 runs `*NotifyItemActionsServiceImplTest` without the after-approval label for TGT-020-09/-10.
  * validation_strategy.per_wave_commands '2' contains five "After approval ... only" commands, and '3' contains "# after the gated targets are approved". Both contradict the principle that per_wave_commands holds only today's allowed scope.
  
  Correction: drop or relabel these commands, and keep labeled commands only in per_wave_commands_after_approval.
* DD-21 (minor): CHANGE-AA-006 and CHANGE-AA-004 shutdown details.
  * TGT-006-03 `awaitIdle()` (activeCount == 0 and empty queue) misses a task between dequeue and start, so the drain can return early and TGT-006-11 can be flaky. Correction: loop while `getTaskCount() - getCompletedTaskCount() > 0`.
  * The `Duration` properties without `@DurationUnit` (TGT-004-01 Report.awaitTermination, TGT-006-01 async-drain-timeout) bind a bare `600` as 600 ms, while the yml comments invite bare seconds. Correction: add `@DurationUnit(ChronoUnit.SECONDS)` or require units in the comments.
  * Correction: add a CHANGE-AA-006 release gate confirming that no deployment sets only one of SERVER_SHUTDOWN or SPRING_LIFECYCLE_TIMEOUT_PER_SHUTDOWN_PHASE, because GracefulShutdownSettings would refuse startup.
* DD-22 (minor): CHANGE-AA-004 and CHANGE-AA-011 text and test gaps.
  * TGT-004-06's whole-method `getItems` drops 5 existing comment lines (current lines 108, 128-130, 137) while its narrative says the comments stay. Correction: use a focused snippet.
  * The compatibility text "classes stay Spring-proxied" is inaccurate for ItemEventServiceImpl and ViewListServiceImpl. Correction: reword it.
  * TGT-011-09 does not test the acceptance criterion "every retry log line contains the operation id". Correction: add a ListAppender assertion or reword the criterion.
* DD-23 (minor): CHANGE-AA-005 and CHANGE-AA-023 health block consistency.
  * TGT-023-01's `management.health` block and its first acceptance criterion drop `probes.enabled`, which TGT-005-02 owns. Selecting CHANGE-AA-023 alone (wave 1, P2) would remove the probes switch outside Kubernetes. TGT-005-02 likewise drops TGT-023-01's lines without saying so. Correction: show the other target's keys as kept, or add depends_on TGT-005-02.
  * Allowed TGT-023-09 asserts show-details `never`, which fails after gated TGT-023-03 (`always`). Correction: add a gated test edit.
  * The TGT-005-01 bound "server-selection + connect + read" understates the first check after a restore (connect plus about 5 × read for the handshake and authentication). Correction: reword the acceptance criterion and release gate.
  * Health and Probe Coverage (plan line 1628) says CHANGE-AA-023 "moves them under management.endpoint.health.*", which contradicts DD-06; AKS-ISTIO-013 omits TGT-016-03/-04/-05/-09/-10. Correction: fix both.
* DD-24 (minor): CHANGE-AA-015 and CHANGE-AA-016 risk text.
  * The new `mongodb.driver.commands` timer inherits `percentiles-histogram.all: true` and `percentiles.all` (application.yml lines 47-54), a cardinality risk. Correction: extend the risk, and optionally add per-meter overrides.
  * TGT-016-02 adds `"region":""` to every line when the region is unset, and no risk records this. Correction: add the risk, or omit the field when blank.
  * The TGT-016-04 narrative and merge guidance (plan lines 35781 and 36619) claim MongoConfig is shared with CHANGE-AA-009, which is untrue. Correction: say that no other target edits MongoConfig.
  * Through TGT-015-03, manual `/lock/removeScheduleLock` calls count as job runs until CHANGE-AA-007 ships. Correction: add a risk note.
* DD-25 (minor): CHANGE-AA-007 tests.
  * Gated TGT-007-20 changes `scheduledJobGuard` to 5 parameters (TGT-007-12), but the allowed `unknownModeFailsStartup` (TGT-007-15) still calls the 1-argument form, so after approval it does not compile. Correction: add the 5-argument `unknownModeFailsStartup` and the imports to TGT-007-20.
  * TGT-007-18 does not test the error-handler wiring of TGT-007-09. Correction: extract `attributeChangeStreamErrorHandler(Supplier<Subscription>)` and verify `cancel()` and the failure signal.
* DD-26 (minor): CHANGE-AA-019 and CHANGE-AA-008 text.
  * TGT-019-06's pipeline `$toInt($subtract(total, created))` truncates after subtracting, but today's code truncates each operand, so the risk "truncates like intValue()" is inaccurate. Correction: use `$subtract` of two `$toInt` values.
  * TGT-019-06 is labeled resiliency_mechanism for a non-resiliency change. Correction: relabel it.
  * The CHANGE-AA-008 / TGT-008-04 risks name only replace upserts. Update upserts (`mongoTemplate.upsert` in CommonItemAttributeServiceImpl line 37, the `bulkWrite` UpdateOneModel upserts in ImtServiceImpl lines 829-854) and raw-driver inserts are never stamped either. Correction: extend the risk and the TGT-008-06 discovery inputs.
* DD-27 (minor): CHANGE-AA-020 and CHANGE-AA-013 text.
  * TGT-020-05's whole `processFileUpload` body re-shows the delete-then-insert metadata block that allowed TGT-010-09 (earlier wave) replaces, so a literal application undoes it. Correction: use a focused snippet, which the DD-16 return-value design also resolves.
  * TGT-020-08 can pass on today's code when no race occurs. Correction: add the one-directional note.
  * RISK-013-04 says the existing sendMessage verifications "pass vacuously". In fact the two `times(1)` tests (OptivaIntegrationServiceImplTest lines 55 and 209) fail and only the six `times(0)` tests pass vacuously. Correction: reword the risk.
* DD-28 (minor): CHANGE-AA-017 and CHANGE-AA-024 claims.
  * TGT-017-08: Testcontainers 1.19.8 `KafkaContainer` needs a confluentinc/cp-kafka image. Correction: record this in its unresolved inputs.
  * TGT-017-07 uses a single-node replica set, so it cannot show failover to another member. Correction: reword JC-01 and the release gate.
  * TGT-017-03, -04 and -05 are characterization tests that do not fail when the fixes are removed. JC-04 claims the "unset" proof that GracefulShutdownSettingsTest provides. TGT-017-05 passes an unbound lifecycle argument. Correction: reword these claims.
  * validates_target_ids point at the Gradle wiring target (TGT-017-02) or the jacoco target (TGT-017-01) instead of the behavior. Correction: TGT-017-06 → TGT-012-02, TGT-017-08 → TGT-013-01 + TGT-012-02, TGT-017-10 → TGT-005-01/-02.
  * TGT-024-01's risk says existing-test incompatibilities are "fixed within this change", but no target authorizes edits to existing tests. Correction: roll back alone and re-plan; add a dependencyInsight before/after step.
* DD-29 (minor): CHANGE-AA-009, CHANGE-AA-010 and CHANGE-AA-018 text and graph.
  * The TGT-009-01 / proposed_behavior claim that a failed commit surfaces "the same exception type a failed single write produces" holds only for raw driver calls; repository and template writes surface a raw MongoException instead of a translated DataAccessException. Correction: reword it, or translate the exception.
  * Gated TGT-010-04 uses the `blobOrphanCandidates` field that TGT-010-03 declares, but depends only on TGT-010-02. Correction: add depends_on TGT-010-03.
  * TGT-018-12 calls `downloadFileFromBlob` a "removed helper", but TGT-018-03 does not show the removal. Correction: align the two.
* DD-30 (minor): Authoring-group names and stale summary counts.
  * Internal group names leak into compatibility text at plan lines 8505 ("owned by this group"), 23939-23941 (rg/dt/hc-owned), 26717-26722 (hc/ns-owned) and 40427-40429 (ns/hc-owned). Correction: replace them with the owning CHANGE-AA IDs.
  * The executive summary (line 1465) and the risk at line 50986 say "188 allowed; 82 wait for an approval record and 15 for targeted discovery". That double-counts the 12 discovery targets that also need approval and omits the 46 generated targets blocked only by a dependency or co-release (188 + 70 own-approval generated + 46 dependency-blocked generated + 15 discovery = 319). Correction: state the breakdown as 188 / 116 approval-gated generated (70 needing their own approval, 46 dependency-blocked) / 15 discovery, and align WI-01.

Plan revision after Plan Validator run 1 (lead, 2026-11-13; revised plan sha256 88a97e0a6bac177f58499435524fe124171958e3280860b00f3152789803a3cf). Every run-1 item was addressed in the engine data and the plan was regenerated and re-validated (58 completion checks, 0 failed; one new check rejects internal authoring-group labels). Finding identity, priorities, rule IDs and waves are unchanged; no governance error was found. Target totals moved from 319 to 322 (new targets TGT-014-21, TGT-014-22, TGT-023-11).

* DD-11 resolved: TGT-001-27 asserts Content-Type application/json and the /workflow/item path; the Accept equality is gone.
* DD-12 resolved: unconfigured fan-out pools and the unmanaged instance return CompletableFuture's default async executor (verified public since JDK 9); TGT-004-15 asserts isSameAs; narratives, yml comment, proposed_behavior and acceptance criterion 1 updated.
* DD-13 resolved: new allowed helper TGT-014-21 (FailureDescriptions.describe: exception class, HTTP status, innermost cause class; never URI or message); TGT-014-01..04 and gated -10/-12/-13 log only that descriptor and depend on TGT-014-21.
* DD-14 resolved: new gated test target TGT-014-22 (product owner and application owner) co-released with TGT-014-10..16 updates DependencyFailureSignalsTest and the existing tests pinned to swallowed results (WorkflowServiceClientTest, CommonDistributionServiceImplTest, VendorUtilTest, VendorServiceClientTest, DeleteModifyGtinServiceImplTest); the after-approval command names them. TGT-014-17 is not co-released because no test pins its behavior.
* DD-15 resolved: TGT-018-03 and TGT-018-12 are approval-gated (failure outcome changes from an error status to an aborted 200 transfer; Range requests are answered with the whole file); the gated code returns a plain InputStreamResource with an explicit Content-Length; *FileServiceImplV3Test runs only after approval; a new open question defaults to keeping the byte-array download.
* DD-16 resolved: processFileUpload and addFailedFileResponse keep five parameters and return the response that the caller adds to a local list; TGT-010-21's reflective call stays valid; DistributionSpreadsheetServiceTest is in CHANGE-AA-020 affected_files and command 1; the stale compatibility sentence is replaced.
* DD-17 resolved: TGT-017-08 publishes through sendEvent and asserts key, eventId and originRegion; it validates TGT-013-01 and TGT-012-02 and links only TGT-013-01.
* DD-18 resolved: TGT-001-10, -11 and -28 depend on TGT-001-02; the duplicate import is gone.
* DD-19 resolved: TGT-003-05 keeps one ConnectionProvider per dependency for both connectors; TGT-003-14 asserts it; TGT-003-01 restates the builder comments.
* DD-20 resolved: the engine strips author "After ... approval ... only:" prefixes and labels a command post-approval only when a filter names a test class created or edited by a gated test target of the same change; per_wave_commands now hold only commands runnable in today's allowed scope (validated).
* DD-21 resolved: race-free awaitIdle (unfinished task count, two consecutive idle checks); Report.awaitTermination binds bare numbers as seconds (@DurationUnit) with a binding test; the async drain timeout keeps millisecond parsing to match the phase timeout and the yml comment requires a unit; new CHANGE-AA-006 release gate against setting only one shutdown variable.
* DD-22 resolved: TGT-004-06 is a focused snippet that keeps the existing comments; the proxy wording is accurate per class; TGT-011-09 asserts the operation id on every retry log line with a ListAppender.
* DD-23 resolved: TGT-005-02 and TGT-023-01 each keep the other's health keys; new gated test TGT-023-11 (HealthDetailsExposureTest) co-releases with TGT-023-03 and allowed TGT-023-09 stays green in both states; the readiness time bound and release gate name connect plus several read timeouts; the AKS-ISTIO-013 mapping lists TGT-016-03/-04/-05/-09/-10; the Health and Probe Coverage and executive summary sentences no longer claim the keys move under management.endpoint.health.
* DD-24 resolved: CHANGE-AA-016 risks cover the inherited percentile/histogram settings of the new command timer and the empty region field; MongoConfig wording corrected (no other target edits it); TGT-015-03 notes that manual /lock/removeScheduleLock calls count as job runs until CHANGE-AA-007 ships.
* DD-25 resolved: TGT-007-20 carries the five-argument unknownModeFailsStartup and imports; TGT-007-09 extracts attributeChangeStreamErrorHandler(Supplier<Subscription>) and TGT-007-18 verifies cancel() and the failure signal.
* DD-26 resolved: TGT-019-06 subtracts two $toInt values; it is relabeled business_logic_change, so it and its test TGT-019-10 are approval-gated (product owner) and CHANGE-AA-019 has no implementation-allowed target until that approval; the CHANGE-AA-008 risk and TGT-008-06 discovery inputs list the unstamped update upserts, bulkWrite upserts and raw-driver writes.
* DD-27 resolved: TGT-020-05 no longer re-shows the metadata block; TGT-020-08 states it is one-directional; RISK-013-04 states that the two times(1) tests fail and TGT-013-06 co-releases with TGT-013-02.
* DD-28 resolved: TGT-017-08 records the cp-kafka image input; JC-01 and TGT-017-07 describe a single-member replica set; characterization claims for TGT-017-03/-04/-05 reworded and JC-04 credits GracefulShutdownSettingsTest; validates_target_ids corrected; TGT-024-01 rolls back alone and adds dependencyInsight before/after commands.
* DD-29 resolved: the commit-failure exception wording names the driver MongoException; TGT-010-04 depends on TGT-010-03; the removed-helper text matches TGT-018-03.
* DD-30 resolved: authoring-group names replaced by change IDs and guarded by the new no_authoring_group_labels check; the executive summary, plan risk and WI-01 state the target breakdown (allowed / approval-gated generated with own approval or dependency-only / targeted discovery).

Plan Validator run 2 (2026-11-13, plan sha256 88a97e0a...803a3cf, 322 targets; run-1 copy bfbb3f78...b373a9 used for diffing). Status: failed, with 1 major and 1 minor finding. Kit: %TEMP%\pv_ms12_2 (p2 parses both plans; diff/diffcode/prose.diff hold the record, change-level, summary-block and prose diffs; the stale, logscan, vcmd2 and dropA_diff scripts; graph, s2cmp, counts, scan, grp, fields and overlap re-run on the revised plan). I diffed 42 targets (39 with changed code plus 3 new), all 24 changes, 11 summary blocks and the prose, and checked them against the current sources. The following checks came back clean on the revised plan:

* The dependency, co-release, blocked_by and wave graph has 0 issues.
* Step 2 evidence is byte-equal (24 findings; review sha 25fae178).
* Counts: 185 allowed, 122 approval-gated targets with generated code (74 with their own approval and 48 released through a dependency), and 15 discovery. The executive summary, the plan risk, WI-01, the scope index and the wave counts all agree.
* No workflow IDs appear in code comments or narratives, and there is no hardcoded region or Db2 remediation.
* No run-1 stale phrase remains (scan for 14 phrase families). Of the 38 authoring-label hits, all are the code identifiers ex and as.
* Every per_wave_commands entry runs in today's allowed scope. Every command presented as runnable filters only on existing test classes or classes created by allowed targets. Every CHANGE-AA-019 command is post-approval.

Per run-1 item:

* DD-11 verified: the run-1 harness (rev_001\h\AcceptProbe) already recorded that the server receives Content-Type application/json and the path /workflow/item, which are what TGT-001-27 now asserts.
* DD-12 verified: FanOutExecutors returns `new CompletableFuture<Void>().defaultExecutor()` for unconfigured pools and for the renamed UNMANAGED instance. TGT-004-15 asserts isSameAs. No COMMON_POOL or "stays on the common pool" text remains, except the unrelated parallel-stream rule.
* DD-13 verified: FailureDescriptions (TGT-014-21) logs only the type, the HTTP status and the innermost cause type. TGT-014-01..04 and gated -10/-12/-13 use it. MicrometerFailureSignals tags only the exception simple name. No new allowed log line carries a request URI or an exception message from WebClient.
* DD-14 partially resolved: TGT-014-22 covers the tests run 1 listed plus VendorServiceClientTest and DeleteModifyGtinServiceImplTest.fetchExternalApiData_returnsTrue... Its edits compile against the current test sources: imports, fields, mocks and replaced method names were checked. Four further existing tests still pin the swallowed results; see DD-31.
* DD-15 verified: TGT-018-03 and TGT-018-12 are approval-gated and co-released. No allowed target depends on them or uses downloadFileFromBlob. The gated code returns a plain InputStreamResource with an explicit Content-Length. *FileServiceImplV3Test is post-approval only.
* DD-16 verified: processFileUpload and addFailedFileResponse keep five parameters and return the response. TGT-010-21's reflective five-argument call stays valid, and TGT-020-06 is consistent. DistributionSpreadsheetServiceTest is in the CHANGE-AA-020 affected_files and command 1.
* DD-17 verified: TGT-017-08 publishes through `sendEvent(...).get(...)`, which returns a CompletableFuture in TGT-013-01. It asserts the key, eventId and originRegion, and it depends on TGT-013-01 (wave 2).
* DD-18 verified: TGT-001-10, -11 and -28 depend on TGT-001-02, and the duplicate import is gone.
* DD-19 verified: there is one ConnectionProvider per dependency (keyed map). TGT-003-14 asserts both connector keys and a single provider key, and TGT-003-01 restates the comments.
* DD-20 verified: the prefixes are gone, and the labels follow the gated-test rule. The CHANGE-AA-010 overlap and the CHANGE-AA-020 label are fixed. The cosmetic label defects are in DD-32.
* DD-21 verified: awaitIdle uses the unfinished count with two consecutive idle checks. Report.awaitTermination has @DurationUnit(SECONDS). The TGT-006-13 Binder test works: JavaBeanBinder passes field annotations, so "20" binds as 20 s. The async drain timeout requires a unit. The CHANGE-AA-006 release gate is added.
* DD-22 verified: TGT-004-06 is a focused snippet that keeps the comments. The proxy wording is corrected. The TGT-011-09 ListAppender assertion matches the two "Retryable failure" lines and the one "failed after" line that TGT-011-02 emits, and no logback configuration in the repository lowers the level.
* DD-23 verified: TGT-005-02 and TGT-023-01 hold each other's keys in either order. TGT-023-09's ClassUtils.isPresent switch still discriminates: never is enforced without HealthDetailsExposureTest, and always only with it, which is co-released with TGT-023-03. The probes check accepts the alias or the endpoint key. The bound text, the AKS-ISTIO-013 row and the summaries are corrected.
* DD-24, DD-25, DD-27, DD-28 and DD-29 verified: risks, narratives, release gates, validates_target_ids and depends_on are as stated. TGT-007-20 matches the TGT-007-12 message, and TGT-007-18's spy verify is valid because self-invocation goes through the spy. TGT-017-05's @ImportAutoConfiguration on the source class is processed as a lite configuration import.
* DD-26 verified: TGT-019-06 is business_logic_change with its own approval (product owner for bulk item upload), and TGT-019-10 is co-released and dependency-blocked. CHANGE-AA-019 has implementation_allowed false and basis none. It is listed in changes_without_allowed_targets, and the wave-3 allowed count dropped from 43 to 39. Priority P2-NR-001 and wave 3 are unchanged. Gating is consistent with the stated stored-value change for malformed counts.
* DD-30 verified: see the counts and label scan above.

* DD-31 (major): CHANGE-AA-014 / TGT-014-22, gated test edits co-released with TGT-014-10..16. The approved release still cannot pass its own after-approval command.
  * Research recommends: Keep the tests that prove a behavior in the same change. Surfacing swallowed failures is approval-gated.
  * Plan implements: TGT-014-22 replaces the pinned tests that run 1 named. It does not touch four other existing tests that reach the changed methods against unresolvable hosts and depend on today's swallowed result. Both classes are named in the CHANGE-AA-014 after-approval command (command 3 and per_wave_commands_after_approval '2'):
    * DeleteModifyGtinServiceImplTest has three tests that call `modifyGtin` (DeleteModifyGtinServiceImpl.java lines 111-147, with no catch around `fetchExternalApiData` at line 135): testModifyGtin_MerchantDataServices_SuccessfulExternalApiPath (about lines 433-466), testModifyGtin_ExternalApiReturnsFalse_TriggersUpdateGtin (about 470-526) and testModifyGtin_TriggersUpdateTransientHierarchy_Success (about 528-591).
    * CommonDistributionServiceImplTest.testGetVendorDetailsForMultiVendor (lines 5346-5352) calls `getVendorDetailsForMultiVendor`, which calls `getVendorName` (CommonDistributionServiceImpl.java line 1276) with vendorBaseUrl "http://dummy-url".
  * Rationale: In the DeleteModifyGtin tests, the anonymous subclasses declare a private `fetchExternalApiData`, which does not override the private production method. The real method therefore calls `egInfoServiceImpl.buildUri` → "http://mock". Today the DNS failure becomes false through onErrorReturn (line 446), and the update branch runs. The test passes because the @BeforeEach stubs cover that branch. After TGT-014-10, any non-404 failure raises DependencyUnavailableException out of modifyGtin. In the vendor test, today the unresolvable host yields "", so the test gets a VendorInfo for vendor1. After TGT-014-12, it throws. Step 4 would need test edits outside the frozen scope. Required correction:
    * Extend TGT-014-22 (symbol, narrative, additional_repository_paths are already present) with replacements for these four tests. Each test points its URL at a local `HttpServer` answering 404, which keeps today's executed branch and assertions: buildUri → local `/gtin` for the three modifyGtin tests, and vendorBaseUrl → local base for testGetVendorDetailsForMultiVendor.
    * Remove the dead private fetchExternalApiData overrides or state that they are inert.
    * Before regenerating, scan every test that reaches getNextItem, getVendorName, getVendorDetailsForMultiVendor, getVendorEmails, fetchExternalApiData/modifyGtin, fetchDataFromImt and fetchAndSaveSmicDetails with a non-local host. Candidate URLs are http://mock, http://dummy-url, http://mock-url.com/, http://localhost and http://example.com. Record in the narrative that no other pinned test remains.
* DD-32 (minor): Validation-command labels.
  * The CHANGE-AA-014 command 3 and per_wave_commands_after_approval '2' are labeled "after approval of CHANGE-AA-014 (TGT-014-20, TGT-014-22, TGT-014-22, TGT-014-22, TGT-014-22, TGT-014-22, TGT-014-22)", with one ID per filter.
  * The CHANGE-AA-010 after-approval command names *FileValidationTest, which gated TGT-010-23 edits, but its label lists only TGT-010-22.
  * Correction: deduplicate the IDs in the engine's label builder and list every gated test target whose class a filter names.

Plan revision after Plan Validator run 2 (lead, 2026-11-13; revised plan sha256 16e6522ceb8d39445f533cf6dc2535a5a1ebcc479a15bdc51469e1179bc414b5; 58 completion checks, 0 failed). Priorities, rule IDs, waves and change IDs are unchanged.

* DD-31 resolved: gated TGT-014-22 also replaces DeleteModifyGtinServiceImplTest testModifyGtin_MerchantDataServices_SuccessfulExternalApiPath, testModifyGtin_ExternalApiReturnsFalse_TriggersUpdateGtin and testModifyGtin_TriggersUpdateTransientHierarchy_Success (lines 432-593) and CommonDistributionServiceImplTest.testGetVendorDetailsForMultiVendor (lines 5346-5353) with local HTTP servers answering 404. A probe (Java 21, spring-web 6.1.1, reactor-netty 1.1.13) showed that a 404 gives GTIN-present false and an empty vendor name under today's code, allowed TGT-014-02 and gated TGT-014-10/-12 alike, so the tests keep today's asserted branch; a 500 control case throws only under the gated code. The dead private fetchExternalApiData overrides are removed in the replaced tests. A scan of the other callers of the changed methods found no further test that pins a swallowed result.
* DD-32 resolved: the engine's post-approval label lists every gated test target that creates or edits a filtered class, each once (CHANGE-AA-014: TGT-014-20, TGT-014-22; CHANGE-AA-010: TGT-010-22, TGT-010-23).

Plan Validator run 3 (2026-11-13, scoped re-validation, plan sha256 16e6522c...bc414b5, 322 targets; run-2 copy 88a97e0a...803a3cf used for diffing). Status: passed, with no new findings. Kit: %TEMP%\pv_ms12_3 (run-2 scripts re-pointed; p2/diff for the record, change, summary-block and prose diffs; lab3 for the label check; callscan and fieldscan for the pinned-test scan). The diff covers one target record (TGT-014-22, narrative and code), the CHANGE-AA-014 compatibility text, proposed_tests description and command 3, the post-approval labels of CHANGE-AA-007, -010 and -011, per_wave_commands_after_approval '2' and '3', and completion_validation.plan_validator (run 2 recorded as failed 1/1, findings_total 22). There are no target, change, priority, wave or prose changes beyond those, and every changed record was reviewed.

* DD-31 verified:
  * The replacements match the current DeleteModifyGtinServiceImplTest lines 432-467, 469-526 and 528-593 and CommonDistributionServiceImplTest lines 5346-5353. Each keeps the fields it injects, its stubs and its assertions. Both classes are LENIENT, so no unnecessary-stubbing failure can occur.
  * The dropped anonymous subclasses only forwarded modifyGtin to super, so the plain instance behaves the same.
  * Every type used is imported today or added by TGT-014-22 (HttpServer, InetSocketAddress, IOException and the others). The new helper names (gatewayAnsweringNotFound, gtinUri, vendorServiceAnswering, baseUrl) collide with nothing in the files, and no other target edits these test methods. Allowed TGT-009-09 edits only removeGtin tests.
  * Today's fetchExternalApiData (lines 435-449) turns the 404 into false through onErrorReturn. Allowed TGT-014-02 skips the signal for NotFound and still returns false. Gated TGT-014-10 resumes NotFound with Mono.just(false). Today's getVendorName (lines 1244-1265) gives "", and gated TGT-014-12 resumes NotFound with Mono.empty(), which also gives "".
  * The lead's probe (s3ams12\hc2_probe\Probe2.java, run3.txt) matches these chains for a 404 with and without a body, with a null Authorization header (the multi-vendor test does not stub it) and with a null email. TGT-001-22/-13 and TGT-014-02/-03 add only defaulted fields (OutboundClients.DEFAULTS, FailureSignals.NOOP), so `new DeleteModifyGtinServiceImpl()` works.
  * A scan of intra-class caller closures plus cross-class callers found no other test that reaches a changed lookup through a real instance with a usable non-local host. The closures checked were modifyGtin, getVendorDetailsForMultiVendor and VendorUtil getVendorDetailsForMultiVendor/EG and reCalculateIsNational. The cross-class callers were ItemServiceImpl, AbstractDistributionService, Direct/Warehouse/DistributionServiceImpl, WarehouseDistributionService, EGInfoServiceImpl, ImtServiceImpl and CreateItemServiceImpl/V3.
  * VendorUtil, NationalItemUtility and WorkflowServiceClient are mocks in every other test class. The real CommonDistributionServiceImpl instances in WarehouseDistributionServiceImplTest, DistributionServiceImplTest, DirectStoreDistributionServiceImplTest and ItemErrorServiceImplTest never set vendorBaseUrl. With no base URL, URIBuilder throws before any request, and today's code and TGT-014-12/-13 both return "".
  * The VendorUtilTest tests without a base URL behave the same way. testGetNextItem_Exception asserts only inside its catch. The NationalItemUtilityTest error tests assert nothing. The narrative claim holds, and DD-14 is now fully resolved.
* DD-32 verified:
  * Every labeled command was recomputed (42 in total). The CHANGE-AA-014 label is "(TGT-014-20, TGT-014-22)", CHANGE-AA-010 adds TGT-010-23 (FileValidationTest), CHANGE-AA-007 adds TGT-007-20 (gated edit of SchedulingOwnershipConfigTest) and CHANGE-AA-011 adds TGT-011-10 (BulkItemProcessingServiceImplTest). No ID repeats.
  * The per-wave copies match the change-level commands.
  * Two remaining patterns follow the convention and are not defects. First, the fully gated CHANGE-AA-019 and CHANGE-AA-021 (0 allowed targets) are labeled by change only. Second, the CHANGE-AA-012-only scenario command omits TGT-013-07/-08, which edit the same test files only once CHANGE-AA-013 is also approved; its companion command names both changes.
* Re-run checks on the revised plan:
  * The dependency, co-release, blocked_by and wave graph has 0 issues.
  * Step 2 evidence is unchanged (review sha 25fae178, 24 findings).
  * The counts, scan, fields and overlap outputs are identical to run 2.
  * The grp and misc outputs match run 2 apart from line-number shifts.
  * No stale run-1 or run-2 phrase was reintroduced.
  * The vcmd and vcmd2 command checks match run 2 except the corrected labels.
  * The dropped-member scan shows only the six intended TGT-014-22 test and helper methods.
* New items: none. Open critical: 0. Open major: 0. Open minor: 0.

Final Plan Validator status (lead, 2026-11-13): passed after 3 runs; 0 critical, 0 major and 0 minor items open (DD-11..DD-32 resolved). After run 3 only the plan's completion_validation.plan_validator record was updated (runs 3, final_status passed); final plan sha256 cac7ca3883e798ea9e7bbd26adacb38f7508f8db63eb505b6835b6facf5cfdf4.

## Implementation Paths Considered

### Selected: One root-cause change per finding with target-level gating against the approved Rule 006 target

* Approach: Each of the 24 verified findings maps to exactly one CHANGE-AA-0NN. Each change is split into independently expressible targets (source, configuration, build, test). Behavior-preserving resiliency targets ship when the change is selected; targets that change business outcomes, partner contracts, security or privacy behavior wait for the named approval; only targets blocked by an undecided fact are targeted discovery. Shared contracts (RegionIdentity, FailureSignals) are produced once and consumed by the other changes through target dependencies; unset settings keep today's behavior so nothing numeric is invented.
* Rationale: Keeps finding traceability one-to-one, lets Step 4 select by priority, wave or change ID, and lets Step 4 ship 185 of 322 targets without new approvals while every approval-required behavior stays isolated.
* Evidence: prompts/03A-create-authoritative-remediation-plan.prompt.md (Root-cause planning rule, Partial proposal requirement, Business-Logic and Security Preservation Boundary); grounding/governance/remediation-prioritization.md sections 2-15; .copilot-tracking/reviews/2026-11-12/meitem-service-research-review.md section 2 (24 findings) and Appendix A.5-A.8

### IP-01: One change per control

* Approach: Create a change for each of the 93 non_compliant controls
* Trade-offs: Finer traceability, but many controls share one root cause, so code proposals and backlog items would duplicate
* Rejection rationale: The governing prompt requires one change per root-cause remediation.

### IP-02: Adopt resilience4j for every timeout, retry, bulkhead and breaker now

* Approach: Add the approved library and decorate every outbound call
* Trade-offs: One consistent mechanism, but the library is not on the classpath, the version source is not specified, and every decorator changes failure outcomes
* Rejection rationale: Plain client timeouts keep today's outcomes and ship now; the breaker on the enrichment gateway is the only resilience4j target and it is approval-gated with its dependency change.

### IP-03: Surface every swallowed dependency failure immediately

* Approach: Replace onErrorReturn/empty/null results with exceptions as allowed targets
* Trade-offs: Faster correctness, but changes HTTP outcomes and business flows for callers
* Rejection rationale: Success, failure and empty classifications need product approval; the plan ships signals now and gates the surfacing.

### IP-04: Reuse the business MongoClient for readiness with shorter timeouts

* Approach: Shorten serverSelection/socket timeouts on the shared URI so the aggregate mongo contributor answers fast
* Trade-offs: No new client, but long business queries would fail
* Rejection rationale: A dedicated, non-bean health client bounds the check without touching business timeouts or Spring Boot's MongoDB auto-configuration.

### IP-05: Add an outbox for the Optiva publish now

* Approach: Persist the event with the item and relay it
* Trade-offs: Closes the loss window, but chooses a store, a relay and a completion contract
* Rejection rationale: ADR-PROCESSING-001 leaves additional effects to a separately approved design; the failure record and resend are approval-gated and the store is targeted discovery.

## Suggested Follow-On Work

Items identified during planning that fall outside current scope.

* WI-01: Owner decision packet for approval-gated targets — Collect approval records for the 86 targets that need their own approval (74 with generated code, 12 also in targeted discovery) in CHANGE-AA-001, CHANGE-AA-002, CHANGE-AA-003, CHANGE-AA-004, CHANGE-AA-006, CHANGE-AA-007, CHANGE-AA-008, CHANGE-AA-010, CHANGE-AA-011, CHANGE-AA-012, CHANGE-AA-013, CHANGE-AA-014, CHANGE-AA-016, CHANGE-AA-018, CHANGE-AA-019, CHANGE-AA-020, CHANGE-AA-021, CHANGE-AA-022, CHANGE-AA-023, CHANGE-AA-024; 48 further generated targets are released by those approvals through dependencies or co-release. Then refresh this plan. (high)
  * Source: Plan Section 10 approval_register
  * Dependency: none
* WI-02: Targeted discovery inputs — Supply the unresolved inputs of TGT-006-09, TGT-007-14, TGT-008-05, TGT-008-06, TGT-008-07, TGT-010-12, TGT-011-05, TGT-011-06, TGT-011-07, TGT-012-06, TGT-014-18, TGT-017-09, TGT-018-04, TGT-018-09, TGT-024-04, then refresh this plan. (medium)
  * Source: Plan Section 10 targeted_discovery_register
  * Dependency: none
* WI-03: Architecture governance decision on ARCH-CONFLICT-001 — Decide whether IBM Db2 (SIMS) is the system of record for corporate item identity or a downstream synchronization target; plan Db2 remediation only afterwards. (high)
  * Source: ARCH-CONFLICT-001 architecture_conflict; plan Section 2 architecture_conflict_handling
  * Dependency: none
* WI-04: Resolve ARCH-CONFLICT-001 and re-plan the Db2 sub-criteria — Architecture governance decides the IBM Db2 role (system of record for CIC or legacy synchronization target); then assess and plan Db2 timeouts, retry identity and cross-store create behavior. (high)
  * Source: ARCH-CONFLICT-001; Step 2 S2-FU-001
  * Dependency: Architecture governance decision
* WI-05: Security review of dynamic issuer trust — Confirm whether accepting the issuer URL from the inbound token is intended and which issuers are trusted. (high)
  * Source: Planning of CHANGE-AA-002
  * Dependency: none
* WI-06: Assess uncited duplicates of planned defect patterns — Run a scoped assessment of CommonItemServiceV3Impl, FileServiceImplV4, IngredientAttributesFilesService and the remaining parallel-stream sites so they can receive the same remediation. (medium)
  * Source: Open questions of CHANGE-AA-004, CHANGE-AA-009, CHANGE-AA-018, CHANGE-AA-020
  * Dependency: A new Step 1/Step 2 pass or an assessment addendum
* WI-07: Registry entries for the dependency standard gaps — Add or decide registry standards for ibm-db2, togglz-mongodb-feature-flags, liquibase-mongodb and graphql so their controls can be assessed. (medium)
  * Source: Step 2 S2-FU-002
  * Dependency: Governance registry owner
* WI-08: Startup and deployed probe verification — With the deployed probe definitions (EG-G-001), verify the startup budget and decide whether a startup health group is needed. (low)
  * Source: Health and Probe Coverage not_planned_health_items
  * Dependency: Deployed Helm/AKS probe evidence

## Plan v1.1 Human SME Amendment (2026-12-07)

Amended the authoritative plan under `step3a-human-sme-amendment-instructions.md` to match the SME-approved final report (`.copilot-tracking/plans/reports/11-12-2026-meitem-service-code-level-resiliency-assessment-final.md`). v1.0 plan and handoff are preserved under `.copilot-tracking/plans/2026-11-12/superseded/`.

* AMEND-2026-12-07-001 (priority): F-001 P1->P0; F-007 P0->P1; F-010 P0->P1; F-002, F-004, F-013, F-015, F-018 P1->P2. Calculated priorities and rules preserved; waves unchanged.
* AMEND-2026-12-07-002 (disposition): F-008 / CHANGE-AA-008 withdrawn (rejected). TGT-008-01, TGT-008-02 (region id only) and TGT-008-08 re-homed into CHANGE-AA-007; TGT-008-03..07 and TGT-008-09 withdrawn. CHANGE-AA-013, -016, -017 now depend on CHANGE-AA-007.
* AMEND-2026-12-07-003 (architecture): MongoDB target corrected from Atlas Global Cluster to one multi-region Atlas replica set. Step 2 preserved text still cites the Global Cluster.
* AMEND-2026-12-07-004 (content): CHANGE-AA-005 readiness rewritten (built-in mongo/mongoTemplate, bounded primary client; TGT-005-01..04, TGT-017-10); CHANGE-AA-007 lease ($$NOW, lease_overrun), change-stream ownership, schedule comment; notes in CHANGE-AA-001, -003, -009, -011, -012, -017, -019.
* No classification changes. Result: P0 3, P1 7, P2 13 (17 resiliency, 6 non-resiliency); 316 active targets, 182 implementation-allowed, 12 targeted discovery.
* Validation: all YAML blocks parse; indexes re-derived from the change specifications (algorithm reproduced v1.0 exactly); mapping, test, backlog and executive priorities consistent; no dependency on withdrawn targets; dependencies in earlier or equal waves.

### Follow-up from the amendment

* WI-09: Update or supersede ADR-ATLAS-001 (Atlas-design.md still declares the Global Cluster) and confirm the replica-set target against the Atlas/Kafka scenario policy. (high)
* WI-10: Record the F-008 withdrawal in the Step 2 review (finding disposition amendment). (medium)
* WI-11: Record the SME name and written override rationales in the plan amendment record. (low)
