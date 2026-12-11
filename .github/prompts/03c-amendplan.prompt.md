---
name: 03c-amendplan
description: Amend the authoritative remediation plan from the Human SME final assessment report
argument-hint: "runDate=YYYY-MM-DD taskSlug=springboot-active-active-inventory planSlug=springboot-active-active-remediation-plan smeName= smeRole= smeRationale="
agent: Task Planner
---

# Step 3C: Amend the Remediation Plan

## Inputs

RUN_DATE=${input:runDate:Assessment run date used by Steps 1 through 3B}
TASK_SLUG=${input:taskSlug:Task slug used by Steps 1 and 2}
PLAN_SLUG=${input:planSlug:Plan slug used by Step 3A}
SME_NAME=${input:smeName:Human SME name; leave empty when not recorded}
SME_ROLE=${input:smeRole:Human SME role; leave empty when not recorded}
SME_RATIONALE=${input:smeRationale:Rationale supplied with the final report; leave empty when none}
AMENDMENT_DATE=current date in YYYY-MM-DD format
MICROSERVICE_SLUG=TASK_SLUG lowercased, with a trailing `-inventory` suffix removed
REPORT_DATE=RUN_DATE rewritten from YYYY-MM-DD to MM-DD-YYYY

AUTHORITATIVE_PROMPT=prompts/03C-amend-remediation-plan.prompt.md
INVENTORY_ARTIFACT=.copilot-tracking/research/${RUN_DATE}/${TASK_SLUG}-research.md
REVIEW_ARTIFACT=.copilot-tracking/reviews/${RUN_DATE}/${TASK_SLUG}-research-review.md
PLAN_ARTIFACT=.copilot-tracking/plans/${RUN_DATE}/${PLAN_SLUG}.instructions.md
PLAN_LOG=.copilot-tracking/plans/logs/${RUN_DATE}/${PLAN_SLUG}-log.md
PLAN_HANDOFF=.copilot-tracking/plans/handoffs/03A-planning-summary.yml
REPORT_HANDOFF=.copilot-tracking/plans/handoffs/03B-report-summary.yml
ORIGINAL_REPORT=.copilot-tracking/plans/reports/${REPORT_DATE}-${MICROSERVICE_SLUG}-code-level-resiliency-assessment.md
FINAL_REPORT=.copilot-tracking/plans/reports/${REPORT_DATE}-${MICROSERVICE_SLUG}-code-level-resiliency-assessment-final.md
REPORT_ASSEMBLY=.copilot-tracking/plans/reports/${REPORT_DATE}-${MICROSERVICE_SLUG}-code-level-resiliency-assessment.assembly.yml
SUPERSEDED_DIR=.copilot-tracking/plans/${RUN_DATE}/superseded/
VALIDATOR=tools/validate_plan_amendment.py
PHASE_HANDOFF_SCHEMA=grounding/governance/phase-handoff-schema.yml

## Execution

All paths are workspace-relative. Do not guess alternate artifact paths. If a required artifact does not exist, stop and report the exact missing path. `REPORT_ASSEMBLY` is optional. A handoff summary is non-authoritative and does not replace required artifacts.

Use the Task Planner behavior defined by `AUTHORITATIVE_PROMPT`. This prompt binds that agent through its `agent` frontmatter field. Before any other action, read `AUTHORITATIVE_PROMPT` in full and treat it as the governing specification for this phase; it overrides conflicting default agent behavior. If it cannot be read, stop and report the exact path.

`FINAL_REPORT` is the Human SME revision of `ORIGINAL_REPORT`. Compare them, apply every SME decision as a controlled amendment in one pass, and write:

- The Step 2 amendment records to `REVIEW_ARTIFACT`.
- The amended authoritative plan to `PLAN_ARTIFACT`, after copying the previous version into `SUPERSEDED_DIR`.
- The regenerated handoff to `PLAN_HANDOFF`, after copying the previous version into `SUPERSEDED_DIR`.
- The amendment entry appended to `PLAN_LOG`.

Do not modify source code, the Step 1 inventory, `ORIGINAL_REPORT` or `FINAL_REPORT`. Do not run or regenerate Step 3B.

`PLAN_ARTIFACT` is a binding output path. Do not substitute another filename or remove the `.instructions` suffix. If it cannot be written, stop and report the exact blocked path.

Run `uv run ${VALIDATOR} --plan ${PLAN_ARTIFACT} --handoff ${PLAN_HANDOFF} --review ${REVIEW_ARTIFACT}` before completion and do not claim completion unless it reports `PASSED`. Report the exact output paths.

## Next phase

End the response with the exact next command, substituting resolved values and leaving scope for the user to choose:

`/04-implement runDate=${RUN_DATE} taskSlug=${TASK_SLUG} planSlug=${PLAN_SLUG} priorities=<approved> waves= changeIds= commitMode=none`

Step 4 runs as `Task Implementor` in a new conversation. List the amended plan's available priorities, waves and change IDs. Do not select that scope on the user's behalf.

## Repository-agnostic snapshot rule

Preserve the repository-agnostic assessment snapshot and fingerprint. Missing Git is not targeted discovery.

## Resiliency and non-resiliency finding classification contract
Use `grounding/governance/resiliency-finding-qualification-policy.yml` version 1.1.0. Preserve every evidence-backed applicable control violation as either `resiliency` or `non_resiliency`. Classification changes enter only through a Step 2 amendment that records the original classification. Business-logic risk remains a separate implementation-approval dimension.
