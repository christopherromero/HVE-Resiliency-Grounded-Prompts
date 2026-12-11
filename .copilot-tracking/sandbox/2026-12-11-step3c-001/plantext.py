"""Shared plan text helpers: change block location, bullet rendering and YAML block replacement."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ydump  # noqa: E402

FENCE = "```"


def change_spans(text):
    """Return {cid: (heading_start, yaml_start, yaml_end)} where yaml_start..yaml_end is the YAML content."""
    spans = {}
    for m in re.finditer(r"\n### (CHANGE-[A-Z]+-\d{3}):", text):
        ys = text.index(FENCE + "yaml\n", m.end()) + len(FENCE + "yaml\n")
        ye = text.index("\n" + FENCE, ys)
        spans[m.group(1)] = (m.start() + 1, ys, ye)
    return spans


def load_changes(text):
    return {cid: ydump.load(text[ys:ye])["change"] for cid, (_, ys, ye) in change_spans(text).items()}


def _ids(values):
    return ", ".join(values) if values else "none"


def bullets(c):
    fc = c["finding_classification"]["type"]
    pr = c["priority"]
    targets = c["proposed_implementations"]
    allowed = [t["target_id"] for t in targets if t["change_boundary"]["implementation_allowed"]]
    pending = [t["target_id"] for t in targets if t["change_boundary"]["approval_required"]
               and t["change_boundary"]["approval"]["status"] not in ("approved", "not_required")]
    design = [t["target_id"] for t in targets if t["change_boundary"]["approval"]["status"] == "approved"
              and str(t["change_boundary"]["approval"].get("decision_id", "")).startswith("ADR-")]
    sme = [t["target_id"] for t in targets if t["change_boundary"]["approval"]["status"] == "approved"
           and str(t["change_boundary"]["approval"].get("decision_id", "")).startswith("AMEND-")]
    disc = [t["target_id"] for t in targets if t["proposed_implementation"]["illustrative_code_status"] == "targeted_discovery_required"]
    lines = []
    disp = c.get("sme_disposition")
    if disp:
        lines.append(f"* Withdrawn by Human SME amendment `{disp['amendment_id']}` (disposition `{disp['disposition']}`); "
                     f"finding `{c['primary_finding_id']}` is absent from the final assessment report. No target of this change may be implemented; "
                     f"the record is kept as history (original priority **{disp['original_priority']}**, wave {disp['original_implementation_wave']}).")
    if pr.get("value") is None:
        prio = "priority **none (withdrawn)**"
    elif pr.get("override_applied"):
        prio = (f"priority **{pr['value']}** (Human SME override `{pr['override_decision_id']}`; calculated **{pr['calculated_priority']}** "
                f"under `{pr['rule_id']}`)")
    else:
        prio = f"priority **{pr['value']}** under `{pr['rule_id']}`"
    lines.append(f"* Finding `{c['primary_finding_id']}` ({fc}, severity {c['severity_from_step2']}), primary control `{c['primary_control_id']}`; "
                 f"{prio}; wave {c['implementation_wave']}; complexity {c['complexity']}; implementation_allowed `{str(c['implementation_allowed']).lower()}`.")
    second = f"* Allowed now: {_ids(allowed)}. Approval pending: {_ids(pending)}. Approved by an approved target design: {_ids(design)}."
    if sme:
        second += f" Approved by the Human SME final report: {_ids(sme)}."
    second += f" Targeted discovery: {_ids(disc)}."
    lines.append(second)
    lines.append(f"* Depends on: {_ids(c.get('depends_on_change_ids'))}. Required by: {_ids(c.get('required_by_change_ids'))}. "
                 f"Co-release partners: {_ids(c.get('co_release_partner_change_ids'))}.")
    return "\n".join(lines)


def replace_change(text, cid, change, heading=None):
    spans = change_spans(text)
    hs, ys, ye = spans[cid]
    heading_line_end = text.index("\n", hs)
    head = text[hs:heading_line_end]
    if heading is not None:
        head = f"### {cid}: {heading}"
    new = head + "\n\n" + bullets(change) + "\n\n" + FENCE + "yaml\n" + ydump.dump({"change": change}) + text[ye:ye + 1]
    # text[ys - len("```yaml\n")] begins the fence; replace from heading to end of YAML content
    return text[:hs] + new + text[ye + 1:]


def yaml_block_span(text, top_key):
    """Span (content_start, content_end) of the first YAML block whose first top-level key is top_key."""
    for m in re.finditer(FENCE + r"yaml\n(.*?)\n" + FENCE, text, re.S):
        if re.match(rf"{re.escape(top_key)}:", m.group(1)):
            return m.start(1), m.end(1)
    raise KeyError(top_key)


def replace_yaml_block(text, top_key, data):
    s, e = yaml_block_span(text, top_key)
    return text[:s] + ydump.dump(data) + text[e:]


def get_yaml_block(text, top_key):
    s, e = yaml_block_span(text, top_key)
    return ydump.load(text[s:e])


def section_span(text, heading):
    s = text.index("\n" + heading + "\n") + 1
    m = re.search(r"\n## ", text[s + len(heading):])
    e = s + len(heading) + m.start() + 1 if m else len(text)
    return s, e
