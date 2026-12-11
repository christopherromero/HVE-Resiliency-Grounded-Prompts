"""Write the Step 2 Human SME amendments (Appendix B, Finding Index, finding records, Assessment Summary) to a review working copy."""
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import consts as K  # noqa: E402
import ydump  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
WORK = HERE / "work-review.md"


def build_review():
    text = (ROOT / K.REVIEW_PATH).read_text(encoding="utf-8")
    assert "## Appendix B: Human SME Amendments" not in text
    final_sha = hashlib.sha256((ROOT / K.FINAL_REPORT).read_bytes()).hexdigest()
    records = []
    for cid, (fid, odisp) in sorted(K.WITHDRAWN.items(), key=lambda x: x[1][0]):
        # Finding Index row
        row = re.search(rf"(?m)^\| {fid} \|.*\| verified \|$", text)
        assert row, fid
        text = text.replace(row.group(0), row.group(0)[:-len("| verified |")] + f"| verified (amended: {K.A_DISP}, disposition rejected) |", 1)
        # finding record
        m = re.search(rf"finding:\n  finding_id: {fid}\n  title: .*\n  finding_status: verified\n", text)
        assert m, fid
        text = text[:m.end()] + f"  amendment_ids:\n  - {K.A_DISP}\n  finding_disposition: rejected\n" + text[m.end():]
        records.append({"amendment_id": K.A_DISP, "amendment_type": "finding_disposition", "source_phase": "step_3c_human_sme_review",
                        "final_report": K.FINAL_REPORT, "final_report_sha256": final_sha, "finding_id": fid, "change_id": cid,
                        "original_report_display_id": odisp, "final_report_display_id": None,
                        "original": {"finding_status": "verified", "classification": "resiliency"},
                        "revised": {"finding_disposition": "rejected"},
                        "rationale": f"The finding is absent from the Human SME final report, which states no deferral or accepted risk. Supplied rationale: '{K.SME_RATIONALE}'; no further reason is recorded.",
                        "approved_by": K.APPROVER, "approved_at": K.APPROVED_AT})
    summary_anchor = "### 4.2 Observations"
    note = (f"* Human SME amendments ({K.AMENDMENT_DATE}, Appendix B): the final assessment report withdrew F-007, F-009, F-010, F-012, F-013, F-014, F-016 and F-019 "
            f"(disposition rejected, {K.A_DISP}). 26 findings stay verified evidence-backed control violations; 18 remain active (12 resiliency, 6 non-resiliency). "
            "No classification, severity, control result or evidence record changed. Priority and content amendments are recorded in the Step 3A plan v1.1.\n\n")
    assert text.count(summary_anchor) == 1
    text = text.replace(summary_anchor, note + summary_anchor)
    appendix = ("\n## Appendix B: Human SME Amendments\n\n"
                f"Step 3C recorded these amendments from the Human SME final report `{K.FINAL_REPORT}` ({K.SME_NAME}, {K.SME_ROLE}). The original Step 2 records above stay unchanged except "
                "for the amendment markers; the plan v1.1 amendment record holds the priority and content amendments, which do not change Step 2 facts.\n\n"
                "```yaml\n" + ydump.dump({"step2_amendments": records}) + "\n```\n")
    text = text.rstrip("\n") + "\n" + appendix
    return text


if __name__ == "__main__":
    t = build_review()
    WORK.write_text(t, encoding="utf-8", newline="\n")
    print("review written", len(t))
