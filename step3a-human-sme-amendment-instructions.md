# Human SME Amendments to the Authoritative Step 3A Remediation Plan

## Purpose

Use this procedure when a Human SME reviews an assessment and decides that:

1. A finding has the wrong remediation priority.
2. A finding has the wrong resiliency classification.
3. Both the priority and classification must change.

The Step 3A remediation plan is the authoritative input to Step 4 implementation. Step 4 must not infer an SME decision from the Step 3B report, review comments, email, chat, or an obsolete handoff summary. The approved SME decision must be incorporated into the authoritative Step 3A plan and its handoff before implementation begins.

---

## Core Governance Rules

1. Treat the SME decision as a controlled amendment, not an informal edit.
2. Preserve the original calculated priority and classification in amendment history.
3. Keep finding IDs, change IDs, test IDs, evidence IDs, and control IDs stable.
4. Update every derived index, count, summary, and handoff affected by the amendment.
5. Do not move an implementation wave merely because priority changed.
6. Reevaluate priority independently when classification changes.
7. Preserve approval, business-logic, security, privacy, and targeted-discovery gates unless the SME decision explicitly changes them.
8. Regenerate the Step 3B report from the amended Step 3A plan.
9. Run consistency validation before allowing Step 4 to execute.
10. Step 4 must use only the amended authoritative plan version.

---

# Amendment Workflow Overview

```text
Human SME decision
    ↓
Documented amendment record
    ↓
Amend Step 2 if classification changed
    ↓
Update authoritative Step 3A plan
    ↓
Update all indexes, counts, tests, and handoffs
    ↓
Regenerate Step 3B report
    ↓
Validate amended plan
    ↓
Run Step 4 using only the amended plan version
```

---

# Case 1: Priority-Only Amendment

Use this procedure when classification remains unchanged but the SME changes P0, P1, P2, or P3.

## Step 1: Record the SME Decision

Add an amendment record immediately after the Step 3A Planning Metadata section.

```yaml
plan_amendment:
  amendment_id: AMEND-2026-09-19-001
  amendment_version: "1.0"
  amendment_status: approved
  amendment_type: priority_override
  amended_at: "2026-09-19T00:00:00Z"
  amended_by: "Human SME name"
  reviewer_role: "Application or resiliency SME"

  source_artifact:
    path: .copilot-tracking/plans/2026-09-19/inventory-service-remediation-plan.instructions.md
    original_assessment_run_id: inventory-service-2026-09-19-001

  affected_findings:
    - finding_id: F-024
      change_id: CHANGE-AA-024
      original_priority: P2
      revised_priority: P3
      original_rule_id: observability_rules.P2.cannot_diagnose_root_cause
      override_type: human_sme_priority_override
      rationale: >-
        The missing correlation identifier reduces diagnostic efficiency but does
        not prevent failure detection, recovery verification, regional operation,
        or restoration of service. The residual impact is operational visibility.
      approved_by: "Human SME name"
      approved_at: "2026-09-19"
```

## Step 2: Update the Finding-to-Change Mapping

Update the affected mapping row while preserving the same finding and change IDs.

```yaml
- finding_id: F-024
  primary_control_id: APP-OBS-003
  change_id: CHANGE-AA-024
  priority: P3
  priority_rule_id: human_sme_override
  implementation_wave: 3
  disposition: planned
  classification: resiliency
```

## Step 3: Update the Detailed Change Specification

Preserve the policy-calculated result and populate the override fields.

```yaml
priority:
  value: P3
  policy_id: AA-REMEDIATION-PRIORITY
  policy_version: "1.1.0"

  original_calculated_priority: P2
  original_rule_id: observability_rules.P2.cannot_diagnose_root_cause
  calculated_priority: P2

  override_applied: true
  override_type: human_sme
  override_priority: P3
  override_reason: >-
    The SME determined that the finding reduces operational visibility but does
    not prevent failure detection, recovery verification, or regional operation.
  override_decision_id: AMEND-2026-09-19-001
  override_approved_by: "Human SME name"
  override_approved_at: "2026-09-19"
```

## Step 4: Update the Priority Index

Remove the change from its original priority and add it once to the revised priority.

```yaml
implementation_scope_index:
  by_priority:
    P2:
      # CHANGE-AA-024 removed

    P3:
      - CHANGE-AA-024
```

Do not automatically change `implementation_wave`. Priority represents remediation urgency; wave represents dependency-aware execution order.

## Step 5: Recalculate Priority Counts

Update every priority distribution, executive summary, final report count, and handoff count.

```yaml
priority_distribution:
  P0: 12
  P1: 8
  P2: 3
  P3: 3
```

## Step 6: Update Test Priorities

Tests normally inherit the priority of the behavior they prove.

```yaml
proposed_tests:
  - id: TEST-AA-024-01
    priority: P3
```

Update test totals and test indexes. If a test proves multiple behaviors, retain the highest applicable priority and document that exception.

## Step 7: Preserve Unchanged Implementation Content

A priority-only amendment does not automatically modify:

- Objective
- Repository targets
- Proposed implementation
- Acceptance criteria
- Approval requirements
- Business-logic risk
- Dependencies
- Implementation wave
- Targeted-discovery obligations

Change these only when the SME decision explicitly changes implementation scope.

---

# Case 2: Resiliency Classification Amendment

Use this procedure when the SME changes a finding from `resiliency` to `non_resiliency`, or from `non_resiliency` to `resiliency`.

## Step 1: Record the Classification Decision

```yaml
classification_amendment:
  amendment_id: CLASS-2026-09-19-001
  status: approved
  finding_id: F-024

  original_classification:
    type: resiliency
    qualification_status: qualified
    resiliency_domains:
      - failure_observability
      - recoverability

  revised_classification:
    type: non_resiliency
    qualification_status: not_qualified
    non_resiliency_category: operational_visibility
    resiliency_domains: []

  rationale: >-
    The missing correlation identifier increases diagnostic effort but does not
    prevent detection, traffic withdrawal, failover, service recovery, durable
    completion, or verification of recovery. No material resiliency impact chain
    is established.

  policy_evaluation:
    policy_id: RESILIENCY-FINDING-QUALIFICATION
    policy_version: "1.0.0"
    credible_failure_scenario_present: false
    target_architecture_impact_present: false
    material_resiliency_impact_present: false

  approved_by: "Human SME name"
  approved_at: "2026-09-19"
```

## Step 2: Amend the Authoritative Step 2 Finding

Classification authority originates in Step 2. Update the authoritative Step 2 review artifact before updating Step 3A.

```yaml
finding_classification:
  type: non_resiliency
  qualification_status: not_qualified
  policy_id: RESILIENCY-FINDING-QUALIFICATION
  policy_version: "1.0.0"
  resiliency_domains: []
  failure_scenario: not_applicable
  target_architecture_element: not_applicable
  causal_mechanism: not_applicable
  material_impact: not_applicable
  non_resiliency_category: operational_visibility
  classification_rationale: >-
    The issue affects root-cause correlation and diagnostic efficiency but does
    not establish a material availability, recovery, failover, durability, or
    traffic-eligibility failure.
  amendment_id: CLASS-2026-09-19-001
```

Preserve the original classification in the amendment history. Do not erase it.

## Step 3: Update Step 3A Planning Metadata

```yaml
planning:
  controls_reassessed: false
  new_findings_created: false
  classification_amendment_applied: true

  classification_amendments:
    - amendment_id: CLASS-2026-09-19-001
      finding_id: F-024
      source_phase: step_2_human_sme_review
      original_type: resiliency
      revised_type: non_resiliency
```

Update the qualification-policy metadata so Step 3A records that it preserved the amended Step 2 classification rather than independently reclassifying the finding.

```yaml
resiliency_qualification_policy:
  classification_preserved_without_reclassification: true
  human_sme_amendments_applied: true
  amendment_source: amended_step_2_review
```

## Step 4: Update the Finding-to-Change Mapping

```yaml
- finding_id: F-024
  change_id: CHANGE-AA-024
  classification: non_resiliency
  classification_amendment_id: CLASS-2026-09-19-001
```

## Step 5: Update the Detailed Change Classification

```yaml
resiliency_related: false

finding_classification_preserved:
  type: non_resiliency
  qualification_status: not_qualified
  non_resiliency_category: operational_visibility
  resiliency_domains: []
  classification_rationale_preserved: >-
    The issue affects diagnostic efficiency but does not establish a material
    availability, recovery, failover, durability, traffic-eligibility, or
    regional-operation impact.
  amendment_id: CLASS-2026-09-19-001
  reclassification_performed_by_step_3a: false
  source_classification_amended_by_human_sme: true
```

## Step 6: Update Category and Scenario Language

Use a category consistent with the revised classification.

```yaml
category: operational_observability
```

Replace unsupported resiliency claims.

```yaml
operating_scenario_impact: >-
  This change improves diagnostic correlation during regional incidents but is
  not required for application availability, traffic withdrawal, failover,
  recovery, durable completion, or restoration of service.
```

## Step 7: Reevaluate Priority Separately

A classification change does not automatically change priority. Valid outcomes include:

```yaml
classification: non_resiliency
priority: P2
```

or:

```yaml
classification: non_resiliency
priority: P3
```

Run the revised prioritization policy and record a Human SME override if the approved priority differs from the policy-calculated value.

## Step 8: Update Classification Counts

If one finding moves from resiliency to non-resiliency:

```yaml
classification_preservation_required:
  resiliency_findings: 22
  non_resiliency_findings: 4
```

Update all class counts in:

- Executive strategy
- Finding-to-change mapping validation
- Step 3B handoff
- Step 4 handoff
- Completion validation
- Final report summary
- Compact planning handoff
- Class-by-priority distributions

## Step 9: Move the Finding to the Correct Report Section

Move the finding from:

```text
Resiliency-Focused Recommendations
```

to:

```text
Non-Resiliency-Focused Recommendations
```

Preserve its final P0-P3 priority within the new section.

---

# Case 3: Classification and Priority Both Change

Apply the classification amendment first, then the priority amendment.

```yaml
plan_amendment:
  amendment_id: AMEND-2026-09-19-002
  amendment_type:
    - classification
    - priority

  finding_id: F-024
  change_id: CHANGE-AA-024

  original:
    classification: resiliency
    priority: P2

  revised:
    classification: non_resiliency
    non_resiliency_category: operational_visibility
    priority: P3

  classification_rationale: >-
    The issue affects diagnostic efficiency but does not establish a material
    resiliency impact chain.

  priority_rationale: >-
    The impact is limited to operational visibility and does not prevent failure
    detection, recovery verification, or regional operation.

  approved_by: "Human SME name"
  approved_at: "2026-09-19"
```

Then update all classification-derived and priority-derived content described in Cases 1 and 2.

---

# Stable Identifier Rules

Do not change these IDs solely because an SME amended classification or priority:

```text
F-024
CHANGE-AA-024
TEST-AA-024-01
```

Do not create revised IDs such as:

```text
F-024A
F-024-REVISED
CHANGE-AA-024-V2
```

Create new IDs only if the SME splits one finding into multiple independent root causes or merges findings under an explicitly governed consolidation decision.

---

# When to Remove or Defer a Change

Do not remove a change merely because it becomes non-resiliency. Both finding classes remain implementation candidates.

Change implementation scope only when the SME explicitly approves a disposition such as:

```yaml
disposition: deferred
```

```yaml
disposition: accepted_risk
```

```yaml
disposition: rejected
```

or:

```yaml
implementation_status: not_approved
```

If the finding remains valid and planned, retain it in:

- Finding-to-change mapping
- Priority index
- Wave index
- Engineering backlog
- Validation strategy
- Step 4 selector resolution
- Step 5 closure criteria

---

# Plan Versioning

Add or update plan version metadata.

```yaml
planning:
  plan_version: "1.1"
  supersedes_plan_version: "1.0"
  amendment_count: 2
  amendment_ids:
    - AMEND-2026-09-19-001
    - CLASS-2026-09-19-001
```

Add an explicit implementation authority block.

```yaml
implementation_authority:
  authoritative_plan_version: "1.1"

  superseded_plan_versions:
    - "1.0"

  step_4_must_use:
    plan_path: .copilot-tracking/plans/2026-09-19/inventory-service-remediation-plan.instructions.md
    plan_version: "1.1"

  step_4_must_not_use:
    - superseded plan copies
    - Step 3B report priorities
    - pre-amendment handoff summaries
    - SME review comments not incorporated into the authoritative plan
```

---

# Regenerate the Step 3A Handoff

Update:

```text
.copilot-tracking/plans/handoffs/03A-planning-summary.yml
```

Example:

```yaml
plan_amendments:
  applied: true
  authoritative_plan_version: "1.1"

  amendments:
    - amendment_id: AMEND-2026-09-19-001
      finding_id: F-024
      change_id: CHANGE-AA-024
      amendment_type: priority
      original_priority: P2
      revised_priority: P3

    - amendment_id: CLASS-2026-09-19-001
      finding_id: F-024
      change_id: CHANGE-AA-024
      amendment_type: classification
      original_classification: resiliency
      revised_classification: non_resiliency
```

The handoff summary remains non-authoritative. Step 4 must read the complete authoritative plan.

---

# Regenerate the Step 3B Report

After amending Step 3A:

1. Rerun Step 3B against the amended Step 3A plan.
2. Preserve the final classification and priority.
3. Render resiliency findings first.
4. Render non-resiliency findings second.
5. Within each section, render P0, P1, P2, and P3 order.
6. Update summary counts, matrix rows, roadmap mappings, and Appendix A traceability.
7. Confirm report counts reconcile with the amended Step 3A plan.
8. Do not use the report as Step 4 implementation authority.

---

# Required Pre-Step-4 Consistency Validation

## Finding and Change Mapping

- [ ] Every finding maps to exactly one primary change.
- [ ] Every planned change maps to at least one approved finding.
- [ ] Finding IDs and change IDs remain stable.
- [ ] No report-only decision is being passed to Step 4.

## Priority Consistency

- [ ] Mapping priority matches detailed change priority.
- [ ] Priority index contains each change exactly once.
- [ ] Priority distributions reconcile to the total change count.
- [ ] Backlog priority matches detailed change priority.
- [ ] Associated test priorities are updated where required.
- [ ] Final report priority counts reconcile.
- [ ] Calculated priority and Human SME override history are both preserved.

## Classification Consistency

- [ ] Mapping classification matches detailed change classification.
- [ ] `resiliency_related` matches the authoritative classification.
- [ ] Non-resiliency category is populated for non-resiliency findings.
- [ ] Resiliency domains are empty for non-resiliency findings.
- [ ] Resiliency findings retain a complete impact chain.
- [ ] Operating-scenario text does not make an unsupported resiliency claim.
- [ ] Classification counts reconcile.
- [ ] Step 3B section placement matches final classification.
- [ ] Step 3A did not independently reclassify the finding.

## Wave and Dependency Consistency

- [ ] Priority changes did not automatically change implementation wave.
- [ ] Any deliberate wave change has dependency-based rationale.
- [ ] Every prerequisite is in an earlier or equal wave.
- [ ] Shared-file coordination remains accurate.
- [ ] Approval and discovery gates remain valid.

## Step 4 Handoff Consistency

- [ ] `implementation_scope_index.by_priority` is current.
- [ ] `implementation_scope_index.by_wave` is current.
- [ ] Approval-gated changes remain gated.
- [ ] Classification totals are current.
- [ ] Amendment IDs are included in the handoff.
- [ ] The handoff names the amended authoritative plan version.
- [ ] Superseded plan versions are prohibited inputs.
- [ ] Step 4 is instructed not to use the Step 3B report as implementation authority.

## Count and Index Reconciliation

- [ ] Total findings equals resiliency plus non-resiliency findings.
- [ ] Total changes equals P0 plus P1 plus P2 plus P3 changes.
- [ ] Total changes equals the sum of wave membership.
- [ ] Each change appears once by priority.
- [ ] Each change appears once by wave.
- [ ] Test totals reconcile after inherited priority changes.
- [ ] Report totals match the authoritative Step 3A plan.

---

# Final Operating Procedures

## Priority-Only Disagreement

```text
1. Record SME decision and rationale.
2. Add the plan amendment.
3. Populate priority override fields.
4. Update finding-to-change mapping.
5. Update priority index.
6. Update distributions, backlog, tests, and handoffs.
7. Regenerate Step 3B.
8. Validate the amended plan.
9. Run Step 4 with the amended plan version.
```

## Classification Disagreement

```text
1. Record the SME classification decision.
2. Amend the authoritative Step 2 finding.
3. Preserve original and revised classifications.
4. Regenerate or amend Step 3A from amended Step 2.
5. Update mapping and detailed change classification.
6. Update category, impact language, counts, and report placement.
7. Reevaluate priority independently.
8. Regenerate Step 3B and the Step 3A handoff.
9. Validate the amended plan.
10. Run Step 4 with the amended plan version.
```

## Classification and Priority Disagreement

```text
1. Apply the classification amendment first.
2. Apply the priority override second.
3. Update every derived index, count, test, and handoff.
4. Regenerate downstream artifacts.
5. Validate before implementation.
```

---

# Final Rule

> Step 4 must never infer an approved Human SME decision from the assessment report or review comments. The decision must be incorporated into the authoritative Step 2 finding when classification changes, the authoritative Step 3A remediation plan, and the Step 3A handoff before implementation begins.
