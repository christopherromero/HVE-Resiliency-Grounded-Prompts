import hashlib, json, re, sys, yaml
from pathlib import Path

W = Path(r"c:\Users\CROM206\Documents\Phase 2\phase2-repos\meitem\Assessments\meitem-service-11122026")
INV = W / ".copilot-tracking/research/2026-11-12/meitem-service-research.md"
HO = W / ".copilot-tracking/research/handoffs/01-inventory-summary.yml"
OUT = W / ".copilot-tracking/research/subagents/2026-11-12/tools/spot_check_result.json"
res = {}
try:
    b = INV.read_bytes()
    res["inv_size"] = len(b)
    res["inv_sha256"] = hashlib.sha256(b).hexdigest()
    res["bom"] = b.startswith(b"\xef\xbb\xbf")
    res["crlf"] = b.count(b"\r\n")
    t = b.decode("utf-8")
    lines = t.split("\n")
    res["line1"] = lines[0]
    res["line2"] = lines[1]
    expected = ["Inventory Metadata", "Application Profile", "Confirmed Dependencies", "Declared-Only Dependencies",
                "Architecture-Activated Standards", "Resilience Mechanisms", "Health and Traffic Eligibility",
                "State and Consistency", "Lifecycle and Recovery", "Observability", "Test Coverage",
                "External Configuration Sources", "Historical PCF References", "Uncertainties",
                "Dependency Standards to Load", "Inventory Summary", "Evaluation Handoff Contract"]
    h2, h3, infence, blocks, cur, bstart = [], [], False, [], None, 0
    for i, ln in enumerate(lines, 1):
        if ln.startswith("```"):
            if not infence:
                infence, cur, bstart = True, (ln[3:].strip(), []), i
            else:
                infence = False
                blocks.append((cur[0], bstart, "\n".join(cur[1])))
            continue
        if infence:
            cur[1].append(ln)
        elif ln.startswith("## "):
            h2.append(ln[3:].strip())
        elif ln.startswith("### "):
            h3.append((i, ln[4:].strip()))
    res["h2_ok"] = h2 == expected
    res["h2"] = h2
    bad = []
    docs = []
    for lang, s, body in blocks:
        if lang == "yaml":
            try:
                docs.append(yaml.safe_load(body))
            except Exception as e:
                bad.append((s, str(e)[:120]))
    res["yaml_blocks"] = sum(1 for x in blocks if x[0] == "yaml")
    res["yaml_bad"] = bad
    res["health_h3"] = [x for x in h3 if "Health" in x[1]]

    def find(key):
        out = []
        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k == key:
                        out.append(v)
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        for d in docs:
            walk(d)
        return out
    sr = find("standard_resolution")
    res["standard_resolution_lists"] = [len(x) for x in sr if isinstance(x, list)]
    if sr:
        st = {}
        for r in sr[0]:
            st.setdefault(r.get("candidate_status"), []).append(r.get("id"))
        res["standard_status"] = st
    hp = find("health_probe_controls_for_step2")
    res["health_controls"] = [len(x) if isinstance(x, list) else type(x).__name__ for x in hp]
    kos = find("kafka_operating_scenario")
    if kos:
        k = kos[0]
        res["kafka"] = {"value": k.get("value"), "rule": (k.get("policy_validation") or {}).get("rule_id"),
                        "status": (k.get("policy_validation") or {}).get("status")}
    res["handoff_block"] = find("handoff")[-1] if find("handoff") else None
    evdef = set(re.findall(r"(?m)^\s*-?\s*id:\s*(EV-[A-G]-\d{3})\b", t))
    res["ev_defined"] = len(evdef)
    res["ev_per_topic"] = {k: sum(1 for e in evdef if e[3] == k) for k in "ABCDEFG"}
    vocab = re.compile(r"(?<![\w-])(finding|findings|non-compliant|compliant|violation|severity|recommend|recommendation|remediation|should)(?![\w-])", re.I)
    prose_hits = []
    infence = False
    for i, ln in enumerate(lines, 1):
        if ln.startswith("```"):
            infence = not infence
            continue
        if not infence and vocab.search(ln):
            prose_hits.append((i, ln[:160]))
    res["prose_vocab_hits"] = prose_hits[:20]
    res["pending_text"] = len(re.findall(r"pending_topic_confirmation|pending topic", t))
    hb = HO.read_bytes()
    res["ho_size"] = len(hb)
    res["ho_bom"] = hb.startswith(b"\xef\xbb\xbf")
    ho = yaml.safe_load(hb.decode("utf-8"))
    res["ho_keys"] = list(ho.keys())
    res["ho_meta"] = ho.get("phase_metadata")
    oa = ho.get("output_artifacts")
    res["ho_output_artifacts"] = oa
    res["ho_next_phase"] = ho.get("next_phase")
    res["ho_sha_match"] = res["inv_sha256"] in json.dumps(oa)
    sch = yaml.safe_load((W / "grounding/governance/phase-handoff-schema.yml").read_text(encoding="utf-8"))
    res["schema_version"] = sch.get("schema_version") if isinstance(sch, dict) else None
    res["status"] = "ok"
except Exception as e:
    import traceback
    res["status"] = "error"
    res["tb"] = traceback.format_exc()
OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
