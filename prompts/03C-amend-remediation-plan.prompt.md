# Prompt 3C: Amend the Authoritative Remediation Plan from the Human SME Final Report

## Agent and phase

Run this prompt in a new VS Code Copilot Chat session with HVE `task-planner` selected.

Step 3C runs after a Human SME reviews the Step 3B assessment report and places a revised copy beside it with `-final` appended to the file name. Step 3C compares the two reports, turns every SME decision into a controlled amendment, and writes those amendments into the authoritative Step 2 review and the authoritative Step 3A plan. Step 4 then implements from the amended plan only.

Step 3C is a planning phase. Do not modify application source code, repository configuration, tests, pipelines, infrastructure, the Step 1 inventory, or either assessment report.

Step 3C applies all amendments in one pass. It does not stop for confirmation between the analysis and the edits. It stops without writing anything only for the stop conditions listed below.

## Required inputs

The execution wrapper supplies exact paths:

```text
RUN_DATE=<YYYY-MM-DD run date of Steps 1 through 3B>
AMENDMENT_DATE=<YYYY-MM-DD date of this amendment; defaults to the current date>
INVENTORY_ARTIFACT=<authoritative Step 1 inventory>
REVIEW_ARTIFACT=<authoritative Step 2 review>
PLAN_ARTIFACT=<authoritative Step 3A plan (.instructions.md)>
PLAN_LOG=<Step 3A planning log>
PLAN_HANDOFF=.copilot-tracking/plans/handoffs/03A-planning-summary.yml
REPORT_HANDOFF=.copilot-tracking/plans/handoffs/03B-report-summary.yml
ORIGINAL_REPORT=<generated Step 3B report>
FINAL_REPORT=<ORIGINAL_REPORT with -final inserted before .md>
REPORT_ASSEMBLY=<ORIGINAL_REPORT with .md replaced by .assembly.yml, when present>
SUPERSEDED_DIR=.copilot-tracking/plans/<RUN_DATE>/superseded/
SME_NAME=<optional Human SME name>
SME_ROLE=<optional Human SME role>
SME_RATIONALE=<optional free-text rationale supplied with the final report>
VALIDATOR=tools/validate_plan_amendment.py
```

Always read:

1. `prompts/03A-create-authoritative-remediation-plan.prompt.md`. Every change, target, test, index and handoff that Step 3C writes must satisfy the Step 3A rules, except where this prompt explicitly records a Human SME decision.
2. `prompts/02-generate-findings-from-hve-research.prompt.md` for the finding record format when a Step 2 amendment adds or changes a finding.
3. `grounding/governance/remediation-prioritization.md`.
4. `grounding/governance/resiliency-finding-qualification-policy.yml`.
5. `grounding/governance/phase-handoff-schema.yml`.
6. The approved architecture context and designs cited in the plan's `planning.operating_target`.
7. Only the grounding standards already loaded by Step 2, plus the standard of any control named by an SME-added finding.

## Stop conditions

Stop, write nothing, and report the exact reason when:

- `FINAL_REPORT`, `ORIGINAL_REPORT`, `PLAN_ARTIFACT` or `REVIEW_ARTIFACT` is missing.
- The plan already records an amendment whose `source_artifacts.final_report_sha256` equals the SHA256 of `FINAL_REPORT`. Report that the final report is already applied.
- A finding in `FINAL_REPORT` cannot be matched to an original finding and does not qualify as an SME-added finding under "SME-added findings".
- The final report changes a finding in a way that only Step 1 or Step 2 reassessment can establish, such as a different assessment snapshot, a different source revision, or a newly enabled assessment domain.

Missing SME name or rationale is not a stop condition. Record `approved_by` as `Human SME reviewer (final assessment report sign-off)`, the approval date as the final report's last-modified date, and add an open item asking for the name and rationale.

## Phase boundaries

Do not:

- Re-inventory the repository or reassess controls that the SME did not change.
- Regenerate or edit either Step 3B report. Step 3C does not run Step 3B.
- Rename any finding, change, target, test, evidence, control or amendment ID.
- Create revised IDs such as `F-024A`, `F-024-REVISED` or `CHANGE-AA-024-V2`.
- Rewrite Step 2 text that the plan preserves verbatim (`existing_behavior.evidence`, `observed_behavior_step2`, `risk_statement_step2`, `evidence_boundary_step2`, `implementation_boundary_step2`, preserved scenario records). Supersede it with amendment notes instead.
- Move a change to another implementation wave only because its priority changed.
- Treat the final report as implementation authority. It is the source of SME decisions; the amended plan is the authority.
- Resolve a conflict with approved architecture context or designs silently. Record it as an open item and continue.

## Phase A: Analyze the SME changes

### A.1 Identify findings

1. Read `REPORT_HANDOFF` and, when present, `REPORT_ASSEMBLY` to map each original report display ID (for example `P0-001`) to its Step 2 finding ID.
2. Split both reports into finding sections at `#### <display ID>: <title>` headings, and record the enclosing priority section (`## P0 ...`), category heading and top-level section (Resiliency or Non-Resiliency).
3. Match each final-report finding to an original finding by exact title, then by category plus normalized title, then by the original source excerpts it cites. Record the match basis.
4. Treat an original finding with no match as removed. Treat a final-report finding with no match as an SME-added finding candidate.

### A.2 Classify every difference

Compare matched findings after replacing display IDs with a placeholder so renumbering alone is not a difference. Classify each difference as exactly one of:

| Type | Detected from | Amendment |
|---|---|---|
| `priority` | Priority section or `**Priority:**` line changed | Priority override (Case 1) |
| `classification` | Finding moved between Resiliency-Focused and Non-Resiliency-Focused sections, or `**Resiliency Related:**` changed | Classification amendment (Case 2) |
| `finding_disposition` | Original finding absent from the final report | Withdrawal (rejected) unless the final report states deferred or accepted risk |
| `new_finding` | Final-report finding with no original | SME-added finding |
| `implementation_content` | Recommended Fix, Fix code, target lines, narrative or Notes changed | Content amendment |
| `architecture_target` | Report header, Assessment Overview, operating scenario, gap tables or per-finding wording change an architecture fact | Architecture correction |
| `presentation_only` | Wording, ordering or formatting with no planning effect | No amendment; list in the log |

A finding can carry several types; apply them in the order classification, priority, disposition, content.

Compare the summary table, finding matrix, gap tables and standards table as well. They confirm the per-finding analysis and reveal architecture corrections that no single finding states.

### A.3 Record the analysis

Write the analysis as the first part of the planning-log entry (Phase E): matched findings with match basis, every difference with its type, the original and final report display IDs, and the planned amendment IDs.

## Phase B: Create the amendment records

Assign one amendment ID per amendment type in the form `AMEND-<AMENDMENT_DATE>-NNN`, numbered after any amendment already in the plan. Every record carries `amendment_id`, `amendment_type`, `amendment_status: approved`, `approved_by`, `approved_at`, the affected finding and change IDs, the original and revised values, the original and final report display IDs, and the rationale. When the final report gives no rationale, say so in the record instead of inventing one.

### Case 1: Priority-only amendment

Use this when classification is unchanged but the SME changed P0, P1, P2 or P3.

1. Record the decision in the amendment record.
2. Update the finding-to-change mapping row and keep the IDs:

   ```yaml
   - finding_id: F-024
     change_id: CHANGE-AA-024
     priority: P3
     priority_rule_id: human_sme_override
     original_priority: P2
     original_priority_rule_id: observability_rules.P2.cannot_diagnose_root_cause
     priority_amendment_id: AMEND-2026-09-19-001
     implementation_wave: 3
     disposition: planned
     finding_classification: resiliency
   ```

3. Update the detailed change and preserve the calculated result:

   ```yaml
   priority:
     value: P3
     policy_id: AA-REMEDIATION-PRIORITY
     policy_version: "1.3.0"
     rule_id: <unchanged calculated rule>
     original_calculated_priority: P2
     original_rule_id: <unchanged calculated rule>
     calculated_priority: P2
     override_applied: true
     override_type: human_sme
     override_priority: P3
     override_reason: <SME rationale, or a statement that the final report records none>
     override_decision_id: AMEND-2026-09-19-001
     override_approved_by: <approver>
     override_approved_at: "2026-09-19"
   ```

   Also update the change heading bullet to show the amended priority, the amendment ID and the calculated priority.
4. Move the change in every priority index and count. Tests inherit the priority of the behavior they prove; update `priority_inherited` and every test table. When a test proves several behaviors, keep the highest applicable priority and document the exception.
5. Do not change the objective, targets, proposed implementation, acceptance criteria, approvals, business-logic risk, dependencies, wave or targeted-discovery obligations unless the SME decision explicitly changes them.
6. Non-resiliency changes stay at P2 or P3. If the SME assigns P0 or P1 to a non-resiliency finding, record the conflict as an open item and keep the governed P2 value.

### Case 2: Classification amendment

Use this when the SME moves a finding between `resiliency` and `non_resiliency`.

1. Record the decision:

   ```yaml
   classification_amendment:
     amendment_id: AMEND-2026-09-19-002
     finding_id: F-024
     original_classification:
       type: resiliency
       qualification_status: qualified
       resiliency_domains: [failure_observability]
     revised_classification:
       type: non_resiliency
       qualification_status: not_qualified
       non_resiliency_category: operational_visibility
       resiliency_domains: []
     policy_evaluation:
       policy_id: RESILIENCY-FINDING-QUALIFICATION
       policy_version: "1.1.0"
       credible_failure_scenario_present: false
       target_architecture_impact_present: false
       material_resiliency_impact_present: false
   ```

   A move to `resiliency` requires a complete impact chain: credible failure scenario, approved resiliency domain, target-architecture element, causal mechanism and material impact. When the final report does not support the chain, record the gap as an open item and keep the Step 2 classification.
2. Write the Step 2 amendment first (see "Step 2 amendments").
3. In the plan, set `planning.classification_amendment_applied: true`, list the amendment under `planning.classification_amendments`, and record that Step 3A preserved the amended Step 2 classification:

   ```yaml
   resiliency_qualification_policy:
     classification_preserved_without_reclassification: true
     human_sme_amendments_applied: true
     amendment_source: amended_step_2_review
   ```

4. Update the mapping row (`finding_classification`, `classification_amendment_id`) and the change (`finding_classification`, `resiliency_related`, `category`, `operating_scenario_impact`). Non-resiliency changes have a `non_resiliency_category` and empty `resiliency_domains`, and their scenario text makes no resiliency claim.
5. Reevaluate priority under the policy. A classification change does not automatically change priority; record a Case 1 override when the SME priority differs from the recalculated value.
6. Update every class count: executive strategy, mapping counts, `by_class`, class-by-priority distributions, handoffs and the completion summary.

### Case 3: Classification and priority both change

Apply the classification amendment first, then the priority amendment, then update every classification-derived and priority-derived value from Cases 1 and 2. The record may combine both types:

```yaml
amendment_type: [classification, priority]
original: {classification: resiliency, priority: P2}
revised: {classification: non_resiliency, non_resiliency_category: operational_visibility, priority: P3}
```

### Case 4: Finding disposition (withdrawn, deferred or accepted risk)

Do not remove a change only because it became non-resiliency; both classes remain implementation candidates. Change implementation scope only when the final report removes or explicitly defers a finding.

1. Write the Step 2 disposition amendment.
2. Keep the mapping row with `priority: null`, `original_priority`, `disposition: rejected` (or `deferred` or `accepted_risk`), `implementation_status: not_approved` and `disposition_amendment_id`.
3. In the change, add an `sme_disposition` block, set `implementation_status: withdrawn_by_human_sme`, `implementation_allowed: false` and `priority.value: null`, and keep every target as history with `implementation_allowed: false` and `withdrawn_by_amendment`.
4. Before withdrawing a target, check every active change for `depends_on_target_ids`, co-release partners, `cross_group_requires`, `depends_on_change_ids`, release gates and merge guidance that point to it.
   - When the final report keeps that capability under another finding, move the target record physically into that finding's change, keep its target ID, and add `original_change_id`, `owner_change_id` and `rehomed_by_amendment`. Move its test entries with it and give them the new owner's priority.
   - Otherwise rewrite the dependent release gate or merge guidance and record that it no longer applies.
5. Remove the change from every implementation index, wave list, parallel-start list, selector list and backlog priority column; keep the backlog row marked withdrawn.

### Case 5: Architecture correction

When the final report corrects an architecture fact, such as the database topology:

1. Record the original and revised facts, whether the Kafka scenario changed, and the effect on planning.
2. Update planner-authored text that directs implementation: `operating_scenario_impact`, `proposed_behavior`, release gates, risks, compatibility notes, discovery reasons, unresolved inputs, open questions, the executive strategy and section 2 coverage tables.
3. Leave preserved Step 2 and Step 1 text unchanged and state in the record that it remains history.
4. Record an open item for each approved context or design file that still states the original fact, and for each scenario policy that does not cover the revised target.

### Case 6: Implementation content

When the final report changes a fix:

1. Replace the affected target's `illustrative_code`, `narrative_explanation`, target symbol, path and line range with the final report's version. Keep the `// Illustrative proposal only.` label.
2. Add an `sme_amendment` block to the target with the amendment ID, the final report section, and a summary of the superseded proposal. The full superseded text stays in the superseded plan copy.
3. When the final report shows no test code, write tests that prove the SME mechanism and say so in the `sme_amendment` block.
4. Update the change's `proposed_behavior`, `affected_files`, `new_files`, acceptance criteria, validation commands, risks, compatibility, rollback, release gates, approval summary and open questions so they describe the new mechanism. Update every other target that depended on the replaced design, including verification-change tests and cross-change merge guidance for shared files.
5. When the SME mechanism contradicts a `planning.user_requirements` item or lesson, record the supersession in the `sme_amendment` block.
6. Targets prescribed literally by the final report record `approval.status: approved` with the content amendment as `decision_id`, unless they change business, partner-visible, security or privacy behavior, which keeps the existing approval gate.

### Case 7: SME-added findings

A Human SME may add a finding in the final report. Step 3C adds it to Step 2 and Step 3A when all of these hold:

1. The finding cites repository evidence: a repository path, symbol and original source excerpt in a `**File:**` block.
2. The cited file exists in the assessment snapshot, the excerpt matches the file's current bytes, and the assessment domain of the file is enabled. Compute the excerpt SHA256 as Step 2 does.
3. A control from a grounding standard that is active for this assessment, or newly activated by repository evidence of the dependency, describes the defect. Use the SME-named control when there is one; otherwise select the matching control and cite it.
4. The dependency's shared-service scope is `in_scope`.
5. No existing finding already covers the same root cause. When one does, record a Case 6 content amendment on that finding instead.

When conditions 1 to 5 hold:

- Add the finding to Step 2 with the next free `F-NNN` ID (see "Step 2 amendments"), `finding_status: verified`, severity from the control front matter, the classification that the qualification policy supports, and `finding_origin: human_sme_review` with the amendment ID.
- Update that control's Step 2 status record to `non_compliant`, preserving the previous status and reason in the amendment record.
- Add a change with the next free `CHANGE-AA-NNN` ID that follows the full Step 3A change specification, targets, tests, approvals, library resolution and illustrative-code contract. Use the final report's fix as the first proposal.
- Calculate priority under the policy. When the final report section differs, record a Case 1 override.
- Assign the wave from the change's dependencies: the earliest wave in which every prerequisite is in an earlier or the same wave.
- Add the change to every index, table, wave and handoff.

When the evidence exists but condition 2 cannot be verified (for example the source tree is not present), add the finding with `finding_status: conditional` and `evidence_verification: not_verified`, add its change with every target `implementation_allowed: false` and `blocked_by: evidence_verification_required`, and record an open item to verify the excerpt.

When condition 1, 3, 4 or 5 fails, do not create a finding. Record the SME item as an open item in the plan with the failed condition, and report it.

## Step 2 amendments

Step 2 is the finding and classification authority, so Step 3C writes classification, disposition and new-finding amendments into `REVIEW_ARTIFACT` before it edits the plan.

1. Append a section `## Appendix B: Human SME Amendments` (create it once; add later amendments to it) containing:

   ```yaml
   step2_amendments:
   - amendment_id: AMEND-2026-12-07-002
     amendment_type: finding_disposition
     source_phase: step_3c_human_sme_review
     final_report: <FINAL_REPORT>
     final_report_sha256: <sha256>
     finding_id: F-008
     original: {finding_status: verified, classification: resiliency}
     revised: {finding_disposition: rejected}
     rationale: <text>
     approved_by: <approver>
     approved_at: <date>
   ```

2. Update the Finding Index row: append `(amended: <amendment ID>)` to the Status cell, and change the Class cell for a classification amendment. Add a row for each SME-added finding.
3. In the finding's YAML record, add `amendment_ids`, and for a classification amendment replace `finding_classification` with the revised block plus `amendment_id`. The original block stays in the Appendix B record.
4. Add each SME-added finding as a complete `### F-NNN:` section in the Step 2 finding format, after the last finding.
5. Update the Assessment Summary counts that the amendment changes and note the amendment IDs. Do not change any other control result, evidence record or observation.

## Phase C: Apply the plan edits

Work on a copy of `PLAN_ARTIFACT` and write the result back only after Phase F passes.

- Change the plan with exact, count-checked replacements scoped to the change, target or section being edited. Fail on any replacement that matches zero or several times.
- Plans can exceed 50,000 lines. Use scripted edits for repetitive changes and keep a list of every edit for the log.
- YAML safety: do not insert `: ` into an unquoted scalar; quote any inserted text that contains a colon followed by a space, a `#` after a space, or starts with a YAML indicator. Keep list items at the indentation of their siblings and literal blocks at their block indentation.
- Keep every inserted narrative in the plan's writing style and free of region names, workflow IDs and credentials.

## Phase D: Re-derive every index, count and summary

1. Run `uv run tools/validate_plan_amendment.py --plan <working copy> --emit-index` and replace the stored `implementation_scope_index` fields with the emitted values. Do not hand-edit index lists.
2. Add to `implementation_scope_index`: `plan_version`, `amendment_ids`, `withdrawn_change_ids`, `withdrawn_target_ids` and `rehomed_targets`. Prefix `selection_rule` with the amendment summary.
3. Update from the same values: the planning `counts` block (keep a `counts_v<previous>` copy), the executive strategy paragraph, wave bullets and change table, the section 2 health and scenario coverage maps (`priority`, `rule_id`, aligned `change_ids` and `priorities` lists), the section 5 target table, the section 6 test table, the section 7 backlog, the section 8 waves (`change_ids`, `priorities`, prerequisites, intra-wave dependencies, parallel-start lists, target counts, decision owners, release gates), the section 9 per-wave commands and test lists, the section 10 registers (approval, design-contract approvals, targeted discovery, deployment variables, `priority_overrides`, open questions) and the section 12 selectors and completion summary.
4. Rename test filters in validation commands when a test class is replaced.

## Phase E: Version, authority and outputs

### Plan versioning

Increment `planning.plan_version` (1.0 becomes 1.1) and add:

```yaml
planning:
  plan_version: "1.1"
  supersedes_plan_version: "1.0"
  superseded_plan_copy: <SUPERSEDED_DIR>/<plan slug>.v1.0.md
  amended_at: <AMENDMENT_DATE>
  amendment_count: 4
  amendment_ids: [AMEND-...]
  human_sme_amendments_applied: true
  classification_amendment_applied: false
  classification_amendments: []
  findings_withdrawn_by_human_sme: []
  findings_added_by_human_sme: []
```

Add a bullet at the top of the plan naming the version and the superseded copy, and correct the title bullets that state counts or the target architecture.

### Amendment record

Insert `### Human SME Amendment Record` at the end of Section 1. It contains a markdown table of every finding-level change, a YAML block with `plan_amendment` (version, source artifacts with both report paths and `final_report_sha256`, every amendment record, v-previous and v-new distributions) and `implementation_authority`:

```yaml
implementation_authority:
  authoritative_plan_version: "1.1"
  superseded_plan_versions: ["1.0"]
  step_4_must_use:
    plan_path: <PLAN_ARTIFACT>
    plan_version: "1.1"
  step_4_must_not_use:
  - superseded plan copies
  - Step 3B report priorities (original or final report)
  - pre-amendment handoff summaries
  - SME review comments not incorporated into the authoritative plan
```

Follow it with an `amendment_validation` YAML block that records each Phase F check, its result and the open items.

Add the same version, amendment IDs, withdrawn change IDs and must-not-use list to the Section 12 Step 4 handoff. Label the original completion gate as history of the previous version.

### Output artifacts

1. Copy the previous plan to `SUPERSEDED_DIR/<plan slug>.v<previous>.md` and the previous handoff to `SUPERSEDED_DIR/03A-planning-summary.v<previous>.yml` before writing. Never give the copy an `.instructions.md` suffix.
2. Write the amended plan to `PLAN_ARTIFACT`.
3. Regenerate `PLAN_HANDOFF` from the amended plan: phase metadata (`generation_status: complete_amended`, `plan_version`, `original_generated_at`), output artifact SHA256, bytes and line count, `plan_amendments` (applied, version, superseded versions, each amendment, classification amendments, must-not-use list, open items), key decisions, `change_summary` (counts, change IDs, withdrawn change IDs, per-change priority, original priority, rule, amendment ID, allowed targets and dependencies), `priority_distribution` (by priority, frozen index, by priority and wave, `overrides`, `by_class_and_priority`), `wave_distribution`, mapping counts, illustrative-code summary, targeted-discovery and approval summaries, unresolved items and next phase. The handoff stays non-authoritative.
4. Append to `PLAN_LOG` a section `## Plan v<version> Human SME Amendment (<AMENDMENT_DATE>)` with the Phase A analysis, one bullet per amendment, the resulting counts, the validation result, and follow-up work items for every open item.
5. Write the Step 2 amendments to `REVIEW_ARTIFACT`.

## Phase F: Validation before completion

Run:

```text
uv run tools/validate_plan_amendment.py --plan <PLAN_ARTIFACT> --handoff <PLAN_HANDOFF> --review <REVIEW_ARTIFACT>
```

Fix every failure and rerun until it reports `PASSED`. Then confirm the checks the tool cannot perform:

Finding and change mapping:

- [ ] Every active finding maps to exactly one primary change, and every planned change maps to at least one finding.
- [ ] Finding, change, target and test IDs are unchanged; SME-added findings and changes use the next free IDs.
- [ ] No report-only decision is passed to Step 4.

Priority and classification:

- [ ] Calculated priorities and Human SME override history are both preserved.
- [ ] Backlog, test, executive, coverage and handoff priorities match the detailed change.
- [ ] `resiliency_related`, `non_resiliency_category`, `resiliency_domains` and scenario text match the amended classification; resiliency findings keep a complete impact chain.
- [ ] Step 3A did not reclassify any finding on its own; every classification change cites its Step 2 amendment.

Waves, dependencies and gates:

- [ ] Priority changes did not change waves; any deliberate wave change has a dependency rationale.
- [ ] Every prerequisite is in an earlier or the same wave, and nothing depends on a withdrawn target or change.
- [ ] Shared-file merge guidance, approval gates and discovery gates are still accurate.

Content and architecture:

- [ ] No active target's code references a superseded class, key or design.
- [ ] Every architecture correction and every unresolved conflict with approved context is recorded as an open item.

Outputs:

- [ ] Every YAML block parses; code fences balance.
- [ ] The superseded copies exist; the handoff names the amended version; the log entry exists; the Step 2 review carries every Step 2 amendment.

Report the exact plan, handoff, log, review and superseded paths, the amendment IDs, the new priority distribution, the open items and the validator result.

## Next phase

Step 3C does not regenerate Step 3B. The Human SME final report remains the presentation artifact.

End the response with the exact next command, substituting resolved values:

`/04-implement runDate=<RUN_DATE> taskSlug=<TASK_SLUG> planSlug=<PLAN_SLUG> priorities=<approved> waves= changeIds= commitMode=none`

List the amended plan's available priorities, waves and change IDs. Do not select Step 4 scope on the user's behalf.

## Resiliency and non-resiliency finding classification contract

Use `grounding/governance/resiliency-finding-qualification-policy.yml` version 1.1.0. Preserve every evidence-backed applicable control violation as either `resiliency` or `non_resiliency`. Classification changes enter only through a Step 2 amendment that records the original classification. Business-logic risk remains a separate implementation-approval dimension.
