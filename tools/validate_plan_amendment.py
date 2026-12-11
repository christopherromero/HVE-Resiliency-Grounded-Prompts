#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML>=6.0.2,<7"]
# ///
"""Validate an amended Step 3A remediation plan before Step 4.

Run with ``uv run tools/validate_plan_amendment.py --plan <plan>.instructions.md``.
Optional ``--handoff`` reconciles the Step 3A handoff summary and ``--review``
confirms that the Step 2 review carries the classification, disposition and
new-finding amendment records. ``--emit-index`` prints the
``implementation_scope_index`` re-derived from the change specifications so
Step 3C can replace the stored index with derived values instead of hand edits.
The tool reads files only; it never modifies the plan.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

EXIT_SUCCESS = 0
EXIT_FAILURE = 1
EXIT_ERROR = 2
FENCE = "`" * 3
PRIORITIES = ("P0", "P1", "P2", "P3")
INACTIVE_DISPOSITIONS = {"rejected", "deferred", "accepted_risk", "withdrawn"}
INACTIVE_STATUSES = {"not_approved", "withdrawn_by_human_sme"}
STEP2_AMENDMENT_TYPES = {"classification", "finding_disposition", "new_finding"}


class UniqueKeyLoader(yaml.SafeLoader):
    """Reject duplicate keys within one mapping."""


def _construct_mapping(loader: UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    seen: set[Any] = set()
    for key_node, _ in node.value:
        if key_node.tag == "tag:yaml.org,2002:merge":
            continue
        key = loader.construct_object(key_node, deep=deep)
        if key in seen:
            raise yaml.constructor.ConstructorError(None, None, f"duplicate key {key!r}", key_node.start_mark)
        seen.add(key)
    loader.flatten_mapping(node)
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def load(text: str) -> Any:
    return yaml.load(text, Loader=UniqueKeyLoader)  # noqa: S506 - UniqueKeyLoader derives from SafeLoader


def yaml_blocks(text: str) -> list[str]:
    return re.findall(FENCE + r"yaml\n(.*?)\n" + FENCE, text, re.S)


def first_block_with(text: str, key: str) -> dict | None:
    for block in yaml_blocks(text):
        if re.search(rf"(?m)^{re.escape(key)}:", block):
            return load(block)
    return None


def load_changes(text: str) -> dict[str, dict]:
    changes: dict[str, dict] = {}
    for match in re.finditer(r"\n### (CHANGE-[A-Z]+-\d{3}):", text):
        start = text.index(FENCE + "yaml\n", match.end()) + len(FENCE + "yaml\n")
        end = text.index("\n" + FENCE, start)
        changes[match.group(1)] = load(text[start:end])["change"]
    return changes


def is_active(change: dict) -> bool:
    disposition = (change.get("sme_disposition") or {}).get("disposition")
    return disposition not in INACTIVE_DISPOSITIONS and change.get("implementation_status") not in INACTIVE_STATUSES


def derive_index(changes: dict[str, dict]) -> dict:
    """Re-derive implementation_scope_index from active change specifications."""
    active = {cid: c for cid, c in changes.items() if is_active(c)}
    prio = {cid: c["priority"]["value"] for cid, c in active.items()}
    wave = {cid: str(c["implementation_wave"]) for cid, c in active.items()}
    waves = sorted({w for w in wave.values()}, key=int)
    targets = [(cid, t) for cid, c in active.items() for t in c["proposed_implementations"]]
    tinfo = {t["target_id"]: (cid, t) for cid, t in targets}

    def ids(pred) -> list[str]:
        return sorted(t["target_id"] for _, t in targets if pred(t))

    edges = []
    for cid, t in targets:
        rels = [("depends_on", d) for d in t.get("depends_on_target_ids") or []]
        rels += [("co_release", d) for d in (t.get("release_condition") or {}).get("partner_target_ids") or []]
        seen = set()
        for rel, dep in rels:
            if dep not in tinfo or (t["target_id"], dep) in seen:
                continue
            pcid, pt = tinfo[dep]
            if pcid == cid or prio[pcid] == prio[cid]:
                continue
            seen.add((t["target_id"], dep))
            edges.append({
                "target_id": t["target_id"], "change_id": cid, "priority": prio[cid], "relation": rel,
                "prerequisite_target_id": dep, "prerequisite_change_id": pcid,
                "prerequisite_priority": prio[pcid], "prerequisite_kind": pt["target_kind"],
                "prerequisite_implementation_allowed": pt["change_boundary"]["implementation_allowed"],
            })
    links = [{"target_id": t["target_id"], "change_id": cid, "required_change_id": r["change_id"], "kind": r["kind"],
              "resolved_target_ids": r["resolved_target_ids"], "need": r["need"]}
             for cid, t in targets for r in t.get("cross_group_requires") or []]
    allowed_changes = sorted({cid for cid, t in targets if t["change_boundary"]["implementation_allowed"]})
    return {
        "by_priority": {p: sorted(c for c, v in prio.items() if v == p) for p in PRIORITIES},
        "by_wave": {w: sorted(c for c, v in wave.items() if v == w) for w in waves},
        "by_priority_and_wave": {p: {w: sorted(c for c in active if prio[c] == p and wave[c] == w) for w in waves} for p in PRIORITIES},
        "by_class": {k: sorted(c for c, ch in active.items() if ch["finding_classification"]["type"] == k)
                     for k in ("resiliency", "non_resiliency")},
        "implementation_allowed_change_ids": allowed_changes,
        "changes_without_allowed_targets": sorted(set(active) - set(allowed_changes)),
        "implementation_allowed_target_ids": ids(lambda t: t["change_boundary"]["implementation_allowed"]),
        "approval_required_target_ids": ids(lambda t: t["change_boundary"]["approval_required"]),
        "approval_pending_target_ids": ids(lambda t: t["change_boundary"]["approval_required"]
                                           and t["change_boundary"]["approval"]["status"] not in ("approved", "not_required")),
        "targeted_discovery_target_ids": ids(lambda t: t["proposed_implementation"]["illustrative_code_status"] == "targeted_discovery_required"),
        "cross_group_links": links,
        "cross_priority_prerequisites": edges,
    }


def validate(plan_text: str, handoff: Path | None, review: Path | None) -> list[str]:
    errors: list[str] = []
    if plan_text.count(FENCE) % 2:
        errors.append("unbalanced code fences")
    for i, block in enumerate(yaml_blocks(plan_text)):
        try:
            load(block)
        except yaml.YAMLError as exc:
            errors.append(f"yaml block {i} does not parse: {str(exc).splitlines()[0]}")
    if errors:
        return errors

    changes = load_changes(plan_text)
    active = {cid: c for cid, c in changes.items() if is_active(c)}
    inactive_targets = {t["target_id"] for cid, c in changes.items() if cid not in active for t in c["proposed_implementations"]}
    all_targets = [t["target_id"] for c in changes.values() for t in c["proposed_implementations"]]
    if len(all_targets) != len(set(all_targets)):
        errors.append("a target ID appears in more than one change")

    for cid, change in active.items():
        prio = change["priority"]["value"]
        if prio not in PRIORITIES:
            errors.append(f"{cid}: active change without a P0-P3 priority")
        if change["finding_classification"]["type"] == "non_resiliency" and prio in ("P0", "P1"):
            errors.append(f"{cid}: non_resiliency change at {prio}")
        if bool(change.get("resiliency_related")) != (change["finding_classification"]["type"] == "resiliency"):
            errors.append(f"{cid}: resiliency_related disagrees with finding_classification")
        if change["finding_classification"]["type"] == "non_resiliency" and change["finding_classification"].get("resiliency_domains"):
            errors.append(f"{cid}: non_resiliency change lists resiliency domains")
        pr = change["priority"]
        if pr.get("override_applied") and not pr.get("override_decision_id"):
            errors.append(f"{cid}: priority override without override_decision_id")
        for test in change.get("proposed_tests") or []:
            if test.get("priority_inherited") != prio:
                errors.append(f"{cid} {test['test_target_id']}: priority_inherited {test.get('priority_inherited')} != {prio}")
        for dep in change.get("depends_on_change_ids") or []:
            if dep not in active:
                errors.append(f"{cid}: depends on inactive change {dep}")
            elif int(active[dep]["implementation_wave"]) > int(change["implementation_wave"]):
                errors.append(f"{cid}: depends on later-wave change {dep}")
        for t in change["proposed_implementations"]:
            for dep in (t.get("depends_on_target_ids") or []) + ((t.get("release_condition") or {}).get("partner_target_ids") or []):
                if dep in inactive_targets:
                    errors.append(f"{t['target_id']}: depends on withdrawn target {dep}")

    mapping = (first_block_with(plan_text, "mapping") or {}).get("mapping") or []
    mapped = {}
    for row in mapping:
        cid = row["change_id"]
        mapped.setdefault(row["finding_id"], []).append(cid)
        if cid in active:
            if row.get("priority") != active[cid]["priority"]["value"]:
                errors.append(f"mapping {row['finding_id']}: priority {row.get('priority')} != {active[cid]['priority']['value']}")
            if row.get("finding_classification") != active[cid]["finding_classification"]["type"]:
                errors.append(f"mapping {row['finding_id']}: classification differs from {cid}")
        elif row.get("disposition") == "planned":
            errors.append(f"mapping {row['finding_id']}: inactive {cid} still planned")
    for fid, cids in mapped.items():
        if len(cids) != 1:
            errors.append(f"{fid} maps to {len(cids)} primary changes")
    for cid, change in active.items():
        if not any(cid in v for v in mapped.values()):
            errors.append(f"{cid}: no finding maps to this change")

    stored = (first_block_with(plan_text, "implementation_scope_index") or {}).get("implementation_scope_index") or {}
    derived = derive_index(changes)
    for key, value in derived.items():
        if stored.get(key) != value:
            errors.append(f"implementation_scope_index.{key} differs from the change specifications (use --emit-index)")
    if sum(len(v) for v in derived["by_priority"].values()) != len(active) or sum(len(v) for v in derived["by_wave"].values()) != len(active):
        errors.append("priority or wave totals do not equal the active change count")

    planning = (first_block_with(plan_text, "planning") or {}).get("planning") or {}
    amendment = first_block_with(plan_text, "plan_amendment")
    amendment_ids = set(planning.get("amendment_ids") or [])
    if planning.get("plan_version") not in (None, "1.0"):
        if not amendment:
            errors.append("amended plan lacks a plan_amendment record")
        if "implementation_authority:" not in plan_text:
            errors.append("amended plan lacks an implementation_authority block")
        for cid, change in active.items():
            decision = change["priority"].get("override_decision_id")
            if decision and decision not in amendment_ids:
                errors.append(f"{cid}: override decision {decision} not listed in planning.amendment_ids")

    if handoff:
        h = load(handoff.read_text(encoding="utf-8"))
        hp = {p: v.get("change_ids", v) if isinstance(v, dict) else v for p, v in (h.get("priority_distribution") or {}).get("by_priority", {}).items()}
        if hp and hp != derived["by_priority"]:
            errors.append("handoff priority_distribution.by_priority does not reconcile with the plan")
        if (h.get("change_summary") or {}).get("change_count") != len(active):
            errors.append("handoff change_summary.change_count does not reconcile with the plan")
        if planning.get("plan_version") and (h.get("plan_amendments") or {}).get("authoritative_plan_version") != planning.get("plan_version"):
            errors.append("handoff plan_amendments.authoritative_plan_version does not name the plan version")

    if review and amendment:
        review_text = review.read_text(encoding="utf-8")
        for record in amendment.get("plan_amendment", {}).get("amendments", []):
            types = record.get("amendment_type")
            types = set(types if isinstance(types, list) else [types])
            if types & STEP2_AMENDMENT_TYPES and record["amendment_id"] not in review_text:
                errors.append(f"{record['amendment_id']}: Step 2 review lacks the amendment record")
    return errors


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate an amended Step 3A remediation plan")
    parser.add_argument("--plan", type=Path, required=True, help="Step 3A plan (.instructions.md)")
    parser.add_argument("--handoff", type=Path, help="03A-planning-summary.yml to reconcile")
    parser.add_argument("--review", type=Path, help="Step 2 review that must carry Step 2 amendment records")
    parser.add_argument("--emit-index", action="store_true", help="print the derived implementation_scope_index and exit")
    return parser


def main() -> int:
    args = create_parser().parse_args()
    for path in (args.plan, args.handoff, args.review):
        if path and not path.is_file():
            print(f"ERROR: file not found: {path}", file=sys.stderr)
            return EXIT_ERROR
    text = args.plan.read_text(encoding="utf-8")
    try:
        if args.emit_index:
            print(yaml.dump({"implementation_scope_index": derive_index(load_changes(text))},
                            sort_keys=False, default_flow_style=False, width=200, allow_unicode=True), end="")
            return EXIT_SUCCESS
        errors = validate(text, args.handoff, args.review)
    except (KeyError, TypeError, ValueError, yaml.YAMLError) as exc:
        print(f"ERROR: plan structure not recognized: {exc}", file=sys.stderr)
        return EXIT_ERROR
    for error in errors:
        print(f"FAIL: {error}")
    print("PASSED" if not errors else f"FAILED ({len(errors)} issue(s))")
    return EXIT_SUCCESS if not errors else EXIT_FAILURE


if __name__ == "__main__":
    sys.exit(main())
