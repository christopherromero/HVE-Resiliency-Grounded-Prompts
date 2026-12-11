"""Step 3C amendment constants shared by every amendment module."""

AMENDMENT_DATE = "2026-12-11"
A_PRI = "AMEND-2026-12-11-001"
A_DISP = "AMEND-2026-12-11-002"
A_CONT = "AMEND-2026-12-11-003"
AMENDMENT_IDS = [A_PRI, A_DISP, A_CONT]
APPROVER = "Venkat (SMEReviewer)"
SME_NAME = "Venkat"
SME_ROLE = "SMEReviewer"
SME_RATIONALE = "Update"
APPROVED_AT = "2026-12-11"
RUN_DATE = "2026-11-12"

PLAN_PATH = ".copilot-tracking/plans/2026-11-12/meitem-golden-rec-stats-remediation-plan.instructions.md"
REVIEW_PATH = ".copilot-tracking/reviews/2026-11-12/meitem-golden-rec-stats-research-review.md"
INVENTORY_PATH = ".copilot-tracking/research/2026-11-12/meitem-golden-rec-stats-research.md"
PLAN_LOG = ".copilot-tracking/plans/logs/2026-11-12/meitem-golden-rec-stats-remediation-plan-log.md"
PLAN_HANDOFF = ".copilot-tracking/plans/handoffs/03A-planning-summary.yml"
REPORT_HANDOFF = ".copilot-tracking/plans/handoffs/03B-report-summary.yml"
ORIGINAL_REPORT = ".copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment.md"
FINAL_REPORT = ".copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment-final.md"
REPORT_ASSEMBLY = ".copilot-tracking/plans/reports/11-12-2026-meitem-golden-rec-stats-code-level-resiliency-assessment.assembly.yml"
SUPERSEDED_DIR = ".copilot-tracking/plans/2026-11-12/superseded/"
SUPERSEDED_PLAN = SUPERSEDED_DIR + "meitem-golden-rec-stats-remediation-plan.v1.0.md"
SUPERSEDED_HANDOFF = SUPERSEDED_DIR + "03A-planning-summary.v1.0.yml"

WITHDRAWN = {  # change -> (finding, original display id)
    "CHANGE-AA-009": ("F-009", "P0-002"),
    "CHANGE-AA-010": ("F-010", "P0-003"),
    "CHANGE-AA-013": ("F-013", "P0-004"),
    "CHANGE-AA-019": ("F-019", "P0-005"),
    "CHANGE-AA-007": ("F-007", "P1-004"),
    "CHANGE-AA-012": ("F-012", "P1-008"),
    "CHANGE-AA-014": ("F-014", "P1-010"),
    "CHANGE-AA-016": ("F-016", "P1-012"),
}
REPRIORITIZED = {  # change -> (finding, original display, final display, original priority, final priority)
    "CHANGE-AA-004": ("F-004", "P1-001", "P2-001", "P1", "P2"),
    "CHANGE-AA-005": ("F-005", "P1-002", "P2-002", "P1", "P2"),
    "CHANGE-AA-011": ("F-011", "P1-007", "P2-003", "P1", "P2"),
    "CHANGE-AA-003": ("F-003", "P1-009", "P2-004", "P1", "P2"),
}
CONTENT = {  # change -> (finding, original display, final display, changed targets)
    "CHANGE-AA-001": ("F-001", "P0-001", "P0-001", ["TGT-001-05"]),
    "CHANGE-AA-002": ("F-002", "P1-005", "P1-002", ["TGT-002-03"]),
    "CHANGE-AA-015": ("F-015", "P1-011", "P1-004", ["TGT-015-03"]),
    "CHANGE-AA-017": ("F-017", "P1-013", "P1-005", ["TGT-017-08", "TGT-017-09"]),
    "CHANGE-AA-018": ("F-018", "P2-001", "P2-005", ["TGT-018-03", "TGT-018-04"]),
    "CHANGE-AA-021": ("F-021", "P2-003", "P2-007", ["TGT-021-01"]),
}
DISPLAY_MAP = [  # original display, final display, finding, change
    ("P0-001", "P0-001", "F-001", "CHANGE-AA-001"),
    ("P0-002", None, "F-009", "CHANGE-AA-009"),
    ("P0-003", None, "F-010", "CHANGE-AA-010"),
    ("P0-004", None, "F-013", "CHANGE-AA-013"),
    ("P0-005", None, "F-019", "CHANGE-AA-019"),
    ("P1-001", "P2-001", "F-004", "CHANGE-AA-004"),
    ("P1-002", "P2-002", "F-005", "CHANGE-AA-005"),
    ("P1-003", "P1-001", "F-006", "CHANGE-AA-006"),
    ("P1-004", None, "F-007", "CHANGE-AA-007"),
    ("P1-005", "P1-002", "F-002", "CHANGE-AA-002"),
    ("P1-006", "P1-003", "F-008", "CHANGE-AA-008"),
    ("P1-007", "P2-003", "F-011", "CHANGE-AA-011"),
    ("P1-008", None, "F-012", "CHANGE-AA-012"),
    ("P1-009", "P2-004", "F-003", "CHANGE-AA-003"),
    ("P1-010", None, "F-014", "CHANGE-AA-014"),
    ("P1-011", "P1-004", "F-015", "CHANGE-AA-015"),
    ("P1-012", None, "F-016", "CHANGE-AA-016"),
    ("P1-013", "P1-005", "F-017", "CHANGE-AA-017"),
    ("P2-001", "P2-005", "F-018", "CHANGE-AA-018"),
    ("P2-002", "P2-006", "F-020", "CHANGE-AA-020"),
    ("P2-003", "P2-007", "F-021", "CHANGE-AA-021"),
    ("P2-004", "P2-008", "F-022", "CHANGE-AA-022"),
    ("P2-005", "P2-009", "F-023", "CHANGE-AA-023"),
    ("P2-006", "P2-010", "F-024", "CHANGE-AA-024"),
    ("P2-007", "P2-011", "F-025", "CHANGE-AA-025"),
    ("P2-008", "P2-012", "F-026", "CHANGE-AA-026"),
]
# Targets of active changes that the amendments take out of implementation scope.
TARGET_WITHDRAWALS = {
    "TGT-020-09": (A_DISP, "Proves the two-origin-topic binding of the withdrawn topic-binding change (F-013) across two regional clusters; the capability it verifies is no longer planned."),
    "TGT-020-10": (A_DISP, "Proves the replay-safe counting and bounded listener stop of the withdrawn statistics change (F-012); the capability it verifies is no longer planned."),
    "TGT-020-11": (A_DISP, "Seeds zone-owned records keyed by owningRegion, the record-ownership contract of the withdrawn F-009 change, and checks the dedicated primaryPreferred ping that the F-001 content amendment superseded; no planned application behavior remains for it to verify."),
}
TARGET_SUPERSESSIONS = {
    "TGT-001-01": "Settings class of the dedicated readiness client; the Human SME final report replaces the dedicated client with Spring Boot's built-in mongo and db contributors.",
    "TGT-001-02": "Dedicated goldenRecordDatabase health indicator; superseded by the built-in mongo and db contributors in the readiness group.",
    "TGT-001-03": "Dedicated readiness MongoClient ping; superseded because the built-in mongo contributor runs its check through the business templates.",
    "TGT-001-04": "Registration of the dedicated indicator; no custom contributor is registered under the Human SME design.",
    "TGT-001-06": "Unit test of the superseded dedicated indicator; the rewritten ProbeGroupsConfigurationTest (TGT-001-07) proves the Human SME design.",
}
FINAL_REPORT_SHA256 = None  # filled at run time
