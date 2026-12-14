---
name: resiliency-assessment
description: 'Route resiliency assessments, Human SME plan amendments, and status checks to HVE agents - Brought to you by microsoft/hve-core'
user-invocable: true
compatibility: 'Requires Claude Opus 5.5 and the HVE Core agents declared by the workspace wrapper prompts'
---

# Resiliency Assessment Routing

## Overview

Resolve one next step and its invocation from repository artifacts.
The caller executes that step. This skill does not perform assessment work, launch agents, or write workflow artifacts.
Paths below are relative to the assessment workspace root, not the installed skill folder.
This branch executes through Claude Opus 5.5 as required by repository governance and the bound agents' model metadata. VS Code uses `Claude Opus 5.5 (copilot)`; the Copilot SDK task tool uses `claude-opus-5.5`. Routing never selects a fallback model.

## Prerequisites

Read `.github/copilot-instructions.md` before routing.
For the target step, read the wrapper and authoritative prompt listed below.
Stop with the exact expected path if a required file is missing.

Use each source for one purpose:

* Repository instructions govern boundaries, evidence, authority, and approvals.
* Authoritative step prompts govern work, prerequisites, completion, and handoffs.
* Wrapper frontmatter binds the HVE agent. Wrapper inputs bind argument names and caller-supplied paths.
* Completed authoritative artifacts establish run state. Handoff summaries are non-authoritative indexes only.
* The owning step applies the schemas and policies referenced by its authoritative prompt.

Do not load the orchestrator agent to resolve routing. It consumes this skill, not the reverse.
Do not duplicate assessment, priority, classification, report, or closure rules here.

## Quick start

* `Start a new assessment`: resolve new-run inputs and return Step 1.
* `Resume the assessment`: identify the existing run and return its next eligible step through Step 3B; if that chain is complete, report completion and stop.
* `Check assessment status`: validate existing artifacts and report state without running anything.
* `Apply the Human SME final report` or `Run Step 3C`: resolve the existing run and return `/03c-amendplan` only after validating its amendment prerequisites.
* A named step: resolve that step only, validate its prerequisites, and confirm any overwrite.

The default orchestrator run chains Step 1, Step 2, Step 3A, then Step 3B and stops. Do not collect implementation approval or resolve another target after Step 3B in that run.
A later explicit implementation request with approved scope may start the separate Step 4 and Step 5 chain.
Step 3C is an optional, standalone step requiring a separate explicit request and a Human SME final report that is not yet applied.
Never chain it automatically after Step 3B or continue from it into Step 4. After Step 3C, stop for explicit approval of the amended plan's implementation scope.
Manual execution uses a fresh chat for each step.

## Step map

Read the bound agent and argument contract from the wrapper rather than maintaining another agent/input map.

| Step   | Wrapper                                        | Authoritative prompt                                                                     |
| ------ | ---------------------------------------------- | ---------------------------------------------------------------------------------------- |
| 1      | `.github/prompts/01-inventory.prompt.md`       | `prompts/01-create-inventory-hve-task-researcher.prompt.md`                              |
| 2      | `.github/prompts/02-findings.prompt.md`        | `prompts/02-generate-findings-from-hve-research.prompt.md`                               |
| 3A     | `.github/prompts/03a-plan.prompt.md`           | `prompts/03A-create-authoritative-remediation-plan.prompt.md`                            |
| 3B     | `.github/prompts/03b-report.prompt.md`         | `prompts/03B-create-code-level-resiliency-assessment-report-schema-governed.prompt.md`   |
| 3C     | `.github/prompts/03c-amendplan.prompt.md`      | `prompts/03C-amend-remediation-plan.prompt.md`                                           |
| 4      | `.github/prompts/04-implement.prompt.md`       | `prompts/04-implement-approved-remediation-complete-priority-aware.prompt.md`            |
| 5      | `.github/prompts/05-review.prompt.md`          | `prompts/05-review-implemented-remediation-complete-priority-aware.prompt.md`            |

## Run identity

Resolve intent before assigning defaults. Ask when new versus resume is unclear.

For a new run:

1. Use user-supplied values first. Default `runDate` to the current date in `YYYY-MM-DD` format.
2. If application files are directly under `source/`, use `source` as `sourceRoot`. If the application is in one child folder, use that folder. Ask when several application roots are plausible; stop if no application source exists.
3. Default `taskSlug` to the final segment of `sourceRoot`, and `planSlug` to `<taskSlug>-remediation-plan` when a plan is needed.
4. Check for an existing run with the same date and task slug before creating anything. Do not overwrite it or silently merge two runs.

For a resumed run:

1. Inspect run-scoped artifacts under `.copilot-tracking/research/`, `reviews/`, `plans/`, and `changes/`.
2. Match the user's date, slug, or exact artifact path. If one run matches, state its identity and use it. If several match, ask the user to select one.
3. Recover values from that run's authoritative artifacts and declared paths. Ask for values that cannot be recovered uniquely. Do not apply today's date or new-run slug defaults to an existing run.
4. Keep an explicitly supplied implementation artifact tied to its own run and plan. Never choose an implementation record by newest timestamp alone.

For Steps 3B and 3C, derive `reportDate` from the resolved `runDate` as `MM-DD-YYYY`.
Derive `microserviceSlug` by lowercasing `taskSlug` and removing a trailing `-inventory` suffix.
The Human SME final report is the generated report path with `-final` inserted before `.md`.
These derived names never establish run identity.
Handoff paths are not run-scoped and cannot establish run identity either.

## Human SME amendment state

Resolve the original and `-final` report paths from the Step 3C wrapper for the selected run.
Validate the original report, final report, Step 2 review, and Step 3A plan using the Step 3C authority; a final report alone is not sufficient.
The Step 3C wrapper also binds the inventory, planning log, handoffs, optional report assembly, superseded directory, and validator. Preserve those bindings rather than inventing alternate paths.

Compute the final report's SHA256 and compare it with the plan's `plan_amendment.source_artifacts.final_report_sha256`:

* No final report: Step 3C is not applicable to automatic routing. For an explicit Step 3C request, report the exact missing path and stop.
* Final report exists; no recorded matching hash: the amendment is pending. Execute Step 3C only on an explicit amendment request. For an implementation request, stop and return the standalone Step 3C invocation without executing it, even when implementation selectors were supplied.
* Hash matches: the final report is already applied. Do not rerun Step 3C or request an overwrite; for an explicit Step 3C request, report that state and stop.

For an amended plan, validate completion against Step 3C as well as its retained Step 3A requirements.
Require the authority's amendment validator to report `PASSED` and its remaining completion checks to pass; a matching hash or regenerated handoff alone does not establish completion.
Use only the plan path and version named by `implementation_authority` for subsequent Step 4 routing, never a superseded copy or either report.

## Routing procedure

### 1. Classify existing artifacts

For each artifact needed to determine the current state:

1. Read its owning authoritative prompt and resolve its exact path using Artifact paths below.
2. Validate the artifact against that prompt's completion requirements, not file presence alone.
3. Classify it as absent, complete, or blocked/incomplete. Preserve the prompt's own statuses and reasons.

Stop on blocked, partial, invalid, or conflicting artifacts unless their authority explicitly permits continuation.
Do not treat unresolved findings as an incomplete artifact when the owning prompt permits them.
If downstream artifacts exist but a required upstream artifact is missing, report the inconsistency instead of regenerating the missing step.

### 2. Select one target

An explicit step request takes precedence over automatic routing but never bypasses prerequisites or approval.
For an explicit implementation request, target Step 4 after Step 3A and scope approval; a Step 3B report is not required.
For an explicit review request, target Step 5 using the exact implementation record.
Confirm before rerunning a step whose authoritative output already exists.
Step 3C amends existing Step 2 and Step 3A artifacts by design. Applying a different final-report hash is a new amendment, not a request to rerun those earlier steps; apply the Step 3C authority's stop conditions.

For automatic routing, apply the following rows from top to bottom within the selected run and implementation scope.
An absent next output is eligible only when its actual required prerequisites are complete.

| Validated state                                                                    | Next action                                |
| ---------------------------------------------------------------------------------- | ------------------------------------------ |
| Implementation record exists; its required Step 5 review is absent                 | Resolve Step 5                             |
| Implementation record and its Step 5 review are complete                           | Report remediation complete; stop          |
| Step 1 inventory is absent and no downstream artifact exists                       | Resolve Step 1                             |
| Step 1 is complete; Step 2 findings are absent                                     | Resolve Step 2                             |
| Step 2 is complete; Step 3A plan is absent                                         | Resolve Step 3A                            |
| Step 3A is complete; Step 3B report is absent; no implementation request was made  | Resolve Step 3B                            |
| Step 3A and Step 3B are complete; no implementation request was made               | Report assessment complete; stop           |

Do not start Step 4 merely because a plan or report exists.
An existing `-final` report never adds Step 3C to automatic assessment routing.
Do not resolve Step 4 while an unapplied `-final` report exists; stop and return the Step 3C invocation for a separate explicit amendment request.
Resolving Step 3C does not extend an active assessment or implementation chain. Return its standalone invocation, then require a separate Step 4 approval after amendment completion.
Do not regenerate Step 3B after Step 3C; the Human SME final report remains the presentation artifact.
Explicit user-supplied implementation selectors can establish an implementation request, but must still satisfy the approval gate.
For status or next-step requests, describe the selected action without executing it or requesting approval to execute it.
If no row applies, report the unresolved state and required input rather than guessing.

### 3. Resolve invocation and approval

1. Read the target wrapper's bound `agent`, input names, defaults, and path bindings.
2. Resolve only that step's required values from the request and validated run artifacts. Ask for missing values in one focused interaction.
3. Validate all prerequisites declared by the authoritative prompt. Step numbering alone does not create a prerequisite.
4. For Step 3C, pass supplied `smeName`, `smeRole`, and `smeRationale` unchanged. They are optional; leave missing values empty and let Step 3C record its governed approval metadata and open items.
5. Before Step 4, require explicit approved `priorities`, `waves`, or `changeIds` from the user and apply the current authoritative plan's approval conditions. All three cannot be empty. After Step 3C, present the amended plan's available selectors and obtain explicit scope approval rather than carrying pre-amendment selectors forward automatically.
6. Preserve selectors literally. Step 4, not the router, resolves and freezes change IDs according to its authoritative prompt. Use `commitMode=none` unless the user explicitly chooses the supported `per_change` mode.
7. Before Step 5, use `implementationArtifact` exactly as reported by Step 4 and validated against the selected run. Preserve its frozen change IDs; do not reselect scope.
8. Return the resolved invocation. The caller executes, validates the resulting artifact, then asks this skill to resolve again.

## Artifact paths

Resolve locations in this order:

1. Use a concrete path declared by the artifact's authoritative prompt.
2. If the authority makes the path caller-supplied, use the wrapper's Inputs binding with resolved run values.
3. For Steps 4 and 5 agent-authorized output locations, use the exact path reported by the owning agent. On resume, a handoff may locate candidates, but validate the actual artifact, run identity, and scope before using one.

If another step's prompt references a different location for the same input artifact, retain the wrapper's invocation binding, check both declared locations, and report both paths as a divergence.
Do not rename, copy, or choose an unrelated artifact to hide a conflict. Stop if the correct authoritative artifact cannot be established.
For non-path conflicts, apply repository governance precedence; stop when no declared rule resolves the conflict.

## Troubleshooting

* Missing required file: report the exact expected path and stop.
* Multiple matching runs, plans, or implementation records: present candidates and ask the user to select one.
* Handoff disagrees with its artifact: use the authoritative artifact and report the handoff exception.
* Unknown bound agent: report the wrapper's exact `agent` value; do not substitute another agent.
* Missing approval or unresolved plan condition: stop before Step 4 and request the specific decision.
* Final report already applied: report the matching hash and authoritative plan version; do not rerun Step 3C.
* Pending Human SME amendment: do not extend the assessment chain. For an implementation request, stop and return the standalone Step 3C invocation for a separate explicit amendment request.
* Incomplete output: report the failed completion requirement; do not advance or automatically overwrite it.

## Response format

Return intent, run identity, target step or stop reason, bound agent, wrapper and authority paths, validated prerequisite paths, expected output location when known, and the resolved slash command.
List unresolved inputs, approval requirements, path divergences, and blockers separately.
For Step 3C, also return the original and final report paths, amendment state, current plan version, expected amended review/plan/handoff/log paths, and the post-amendment Step 4 approval gate.
Leave no required placeholder unresolved in a runnable command. Optional empty selectors are allowed.
Do not claim execution or completion while routing, create a separate run index, or write assessment artifacts.

> Brought to you by microsoft/hve-core
