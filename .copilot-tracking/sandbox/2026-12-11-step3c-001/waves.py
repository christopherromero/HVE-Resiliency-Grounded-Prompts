"""Derive Section 8 implementation waves from change specifications."""


def derive_waves(changes, themes):
    active = {cid: c for cid, c in changes.items() if not c.get("sme_disposition")}
    waves = sorted({c["implementation_wave"] for c in active.values()})
    out = []
    for w in waves:
        ids = sorted(cid for cid, c in active.items() if c["implementation_wave"] == w)
        prio = {p: [cid for cid in ids if active[cid]["priority"]["value"] == p] for p in ("P0", "P1", "P2", "P3")}
        prereq = sorted({d for cid in ids for d in active[cid].get("depends_on_change_ids") or [] if active[d]["implementation_wave"] < w})
        intra = [f"{cid} depends on {d}" for cid in ids for d in sorted(active[cid].get("depends_on_change_ids") or []) if active[d]["implementation_wave"] == w]
        dependent = {s.split(" depends on ")[0] for s in intra}
        targets = [t for cid in ids for t in active[cid]["proposed_implementations"]]
        decisions = sorted({a for cid in ids for a in active[cid]["approval_summary"].get("required_approvers") or []})
        gates = [f"{cid}: {g}" for cid in ids for g in active[cid].get("release_gates") or []]
        out.append({"wave": w, "theme": themes[w], "change_ids": ids, "priorities": prio,
                    "prerequisite_change_ids_from_earlier_waves": prereq, "intra_wave_dependencies": intra,
                    "can_start_in_parallel": [cid for cid in ids if cid not in dependent],
                    "implementation_allowed_target_count": sum(1 for t in targets if t["change_boundary"]["implementation_allowed"]),
                    "total_target_count": len(targets), "decisions_required_from": decisions, "release_gates": gates})
    return out
