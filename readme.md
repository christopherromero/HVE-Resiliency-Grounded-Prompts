---
title: Assessment workspace setup
description: Set up the assessment workspace and run governed resiliency assessment steps.
---

## Here is the process for setting up your workstation

There is a repo that has the folder structure and the required files

/Assessment
 - .copilot
 - .copilot.tracking
    - research
        - handoffs
        - subagents
    - reviews
        - handoffs
    - plans
        - handoffs
        - logs
        - reports
    - details
    - changes
      - handoffs
 - .github
    - instructions
    - modernize
    - prompts (Wrapper prompts)
 - .vscode
 - application-context
    - templates
 - examples
 - grounding
    - dependencies
    - exclusions
    - governance
      - templates
    - master
    - registry
    - standards
 - prompts  (Actual prompts)
 - source/customer-app (repo source goes here)
 - tools
readme.md


1) Create a directory called assessment for example, this is the folder you will open in VSCode
2) Clone the HVE-Grouneded-Prompts repo on your machine
3) Go to the clone folder and copy all contents into \assessment
4) From VSCode, open the \assessment folder so it is the workspace root

Now you have the base folders and all of the files you need to run the assessment
---
#### We do not want the prompts and output to be stored in the customer repo, that should be external to the repo, that is why the repo is in a child folder source/customer-app and not at the root.
---

## Prep for the repo assessment

1) Copy, clone, the repository code into the customer-app folder
2) Open assessment-context/assessment-context.md and change the application name at the top to the name of the repo you are assessing.
3) Prepare the application-architecture-context files, See the guide in the examples folder 

### Setting the scope

refer to examples/assessment-scope-context-options-explanation.yml

You need to configure what options you want in the inventory (assessment scope) and in the assessment report (report preferences)

The assessment details will always include P0-P3 priority findings even if you specify in the report to only output P0-P1 findings.

assessment-context/assessment-scope-context.yml

This file is where you enable or disable the different options for the report

There are the type of content in the assessment report under assessment_scope
There are the scope_rules
There are the report preferences like what priority findings need to be included
There are the testing output 

note look in /examples for some example scope configurations

The following example has app code/configuration and CICD included in the inventory, blocks deployed infrastructure and PCF findings, only includes P0-P1 findings, and hides all test and validation infomation.

For details on allowed options for each setting look at examples/assessment-scope-context-options-explanation.yml 

```
schema_version: "1.0.0"
document_type: assessment_scope_context
lifecycle_status: active
context_id: default-assessment-scope
context_version: "1.0.0"
owner: Cloud Architecture Team

assessment_scope:
  application_code: {status: enabled}
  application_configuration: {status: enabled}
  container_build: {status: disabled}
  cicd_pipeline: {status: disabled}
  deployment_configuration: {status: disabled}
  infrastructure_as_code: {status: disabled}
  deployed_infrastructure: {status: disabled}
scope_rules:
  repository_owned_only: true
  externally_owned_assets: evidence_gap_only
  missing_context_behavior: use_governed_defaults
  unknown_ownership_behavior: not_assessed
  deployed_infrastructure_findings_allowed: false
  pcf_findings_allowed: false
report_preferences:
  finding_selection:
    mode: priority_filter
    include_priorities:
      - P0
      - P1
    include_conditional_findings: true
    include_verified_controls: false
    include_evidence_gaps: true
    excluded_priority_behavior: omit_from_filtered_report
  testing_output:
    mode: full
    show_test_findings: true
    show_test_code: true
    show_validation_commands: true
    show_acceptance_criteria: true
    show_validation_evidence: true
    include_consolidated_validation_strategy: true
```

## Optional - recommend to not the solution context unless the application is provided with all microservices in a single repository

### Setting the Solution Architecture Context

solution-architecture-context.md - this allows you to specify the overall application architecture context across all of the microservices

There is only one template for the solution architecture, so just copy it tot he application-context folder and rename it to solution-architecture-context.md and edit it.

### Setting the repo architecture context

refer to examples/application-architecture-context-v2-guide.yml for details

application-architecture-context.md - this allows you to specify the context of the repo you are assessing.

Under the \application-context\templates folder are sample templates for DB/Kafka scenarios

For the application-architecture-context, You take the sample template that would apply (Active-Active with Cosmos, Active-Standby with SQL, No DB but still Kafka) copy it to the \application-context folder and then rename it to application-architecture-context.md and the edit it

NOTE: There are simple form templates and then detailed form templates, use the simple for now.

#### Preview: progressive-disclosure layout

A reorganized sample in `application-context/Samples-v2/` groups settings by how often you need to edit them. It holds the same values as its original in `application-context/Samples/`, and only the order and comments differ. The layout is still being A/B tested, so keep using the existing samples for assessments.

| Tag    | Level         | What to do                                 | Where                       |
|--------|---------------|--------------------------------------------|-----------------------------|
| `[L1]` | Required      | Edit for every assessment                  | Top of file                 |
| `[L2]` | If applicable | Edit only for services the repo uses       | Middle of file              |
| `[L3]` | Advanced      | Architects only, shipped values are safe   | Bottom of each section      |
| `[L4]` | Framework     | Never edit                                 | Bottom of sections and file |

Most users edit only `[L1]` and `[L2]`. Each level is wrapped in `# region` markers, so you can fold the file in VS Code with `Ctrl+K Ctrl+0`. Inline `# options:` comments list the allowed values next to each field.

Available sample: [application-architecture-context-mongodb-atlas-global-kafka-active-active.yml](application-context/Samples-v2/application-architecture-context-mongodb-atlas-global-kafka-active-active.yml)

## Approved Libraies for use in the refactoring

There is a new file grounding\governance\approved-libraries.yml

This defines the libraries that should be used in the refactoring as the standard for different purposes 

New templates that describe the options

examples\approved-libraries-template-simplified.yml
examples\approved-libraries-template-complex.yml

## Instructions to run the assessment for a prepared repo

Note that each Step uses a HVE Agent that is different

1) To execute step one prompt
2) Set your agent to Task Reasearcher
3) Use Claude Opus 5.5. The VS Code agent frontmatter uses `model: 'Claude Opus 5.5 (copilot)'`; only the Copilot SDK task tool uses `claude-opus-5.5`. This branch pins the orchestrator and all phase-owning HVE agents to that model, including delegated execution and handoffs. Stop if the model is unavailable rather than substituting another.
4) If you are using MS EMU license, Enable Allow All so you do not have to approve anything (status bar under the agent selection)
5) Paste the following prompt into the chat window and modify it to todays date

/01-inventory runDate=2026-09-09 sourceRoot=source/customer-app taskSlug=springboot-active-active-inventory

6) The output files have the todays date in the name, you must ensure the instructions are updated with todays date in the paths. For example Step 1 produces the inventory file INVENTORY_ARTIFACT=.copilot-tracking/research/2026-09-02/springboot-active-active-inventory-research.md
7) When Step 1 Prompt is done, click the KEEP button, run /clear, keep Claude Opus 5.5 and your existing permissions, change agent to Task Reviewer, and run the step 2 prompt

/02-findings  runDate=2026-09-09  taskSlug=springboot-active-active-inventory

8) When Step 2 prompt is done, click the KEEP button, run /clear, keep Claude Opus 5.5 and your existing permissions, change agent to Task Planner, and run step 3A prompt

/03A-plan runDate=2026-09-09  taskSlug=springboot-active-active-inventory planSlug=springboot-active-active-remediation-plan

9) When Step 3A is done, click the KEEP button, run /clear, keep Claude Opus 5.5 and your existing permissions, leave the agent as Task Planner, and run step 3B prompt

/03B-report runDate=2026-09-09  taskSlug=springboot-active-active-inventory planSlug=springboot-active-active-remediation-plan

10) When step 3B is done, the assessment report should be created. Assessment report will be created under .copilot-tracking/plans/reports and be named `<MM-DD-YYYY>-<microservice-slug>-code-level-resiliency-assessment.md`, where the date is the run date and the slug is the assessed microservice, for example 09-09-2026-abc-microservice-code-level-resiliency-assessment.md

Summary of each step work will also be created and stored in the handoffs subfolder of each agent folder, but full details are in the normal locations

Run `py tools/validate_assessment_report.py <generated-report-path>` after Step 3B to validate the report matches the template, should get a PASSED

py tools/validate_assessment_report.py .copilot-tracking/plans/reports/09-09-2026-abc-microservice-code-level-resiliency-assessment.md

11) Optional Human SME review: when a reviewer changes the assessment report, save the revised copy in the same folder with `-final` appended to the name, for example 09-09-2026-abc-microservice-code-level-resiliency-assessment-final.md. Then run /clear, keep Claude Opus 5.5 and your existing permissions, leave the agent as Task Planner, and run step 3C. Step 3C writes the SME decisions as amendments into the Step 2 review and the Step 3A plan, saves the previous plan and handoff under `.copilot-tracking/plans/<runDate>/superseded/`, regenerates the Step 3A handoff, and appends to the planning log. It does not regenerate Step 3B.

/03c-amendplan runDate=2026-09-09  taskSlug=springboot-active-active-inventory planSlug=springboot-active-active-remediation-plan smeName= smeRole= smeRationale=

Run `py tools/validate_plan_amendment.py --plan <plan> --handoff .copilot-tracking/plans/handoffs/03A-planning-summary.yml --review <review>` after Step 3C, should get a PASSED. Step 4 then implements from the amended plan only.

## Prompt Approach/Assumptions

Approach
- minimum prompts
- maximize flexibility
- use guidance and rules/policy to direct the Model
- Assessment report is just a report, the details in output files drive the process
- Support assessment and refactor implementation in one package
- modularize the approach so it can be easily updated with minimal to no changes to the prompts themselves. For example adding a new shared service just requires a new grounding file and editing the registry so the prompts know it exists. P0-P3 definitions are outside the prompts and imported, refactoring can target priority (P0-P1), specific findings in a list, waves, or a combination.

This grounding approach provides direction and control on the assessment. There are clear instructions that this is a code only assessment, no CICD, no deployment, no infrastructure aspects will be assessed. There is a core assumption that the infra is alrady setup via some other proccess and it configured for multi-region Active-active resiliency per the designs of the shared services (except for SQL which is A-S and Kafka which can be either)

There is policy logic built in for Kafka for example following our agreed rules
- If Cosmos DB only exists in a repo, then Kafka is A-A
- if Azure SQL exists in a repo (regardless if CosmosDB also exists) the Kafka is A-S
- if no CosmosDB or Sql exists but Kafka is in use, assume A-S

This can be enforced using the application-architecture-context files

There is a master grounding file for assessment rules and then there are files for each shared service with rules. The grounding files define what we are looking for at a min

### Assessment inventory Options

Optional assessment domains

The new context controls:

application_code
application_configuration
container_build
cicd_pipeline
deployment_configuration
infrastructure_as_code
deployed_infrastructure

Controlled by

application-context/assessment-scope-context.yml
grounding/governance/assessment-scope-schema.yml

### Testing Options

Testing-output modes

The assessment report now supports the following modes for testing and validation data:

full
summary
roadmap_only
hidden

Recommended default

report_preferences:
  testing_output:
    mode: summary
    show_test_findings: true
    show_test_code: false
    show_validation_commands: false
    show_acceptance_criteria: true
    show_validation_evidence: false
    include_consolidated_validation_strategy: true
