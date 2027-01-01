"""Inspect coordinator inputs separately from the saved source and merge verdicts."""
import json
import re
from dataclasses import asdict

from capture import ROOT, check, pin, sha
from stripe_draft_preflight import (Placement, companion, direct_windows, fingerprint,
                                     place, shared_block, verify_pair)


def windows(manifest, base, matches, linked, plan):
    def get(name):
        return base[name] if name.startswith("wiki/") else (ROOT/name).read_text()
    return direct_windows(manifest, plan, matches, linked, base["wiki/stripe-index.md"], get)


def placements(jobs, base, records, routes):
    """Reconstruct proposals from pre-draft classification wording, never from source returns.

    Historical orders lacked structured anchors. These patterns are for
    retrospective inspection only. Live input is an explicit coordinator decision.
    """
    results = {}
    for k, j in jobs.items():
        if routes[k]["disposition"] != "source_required":
            continue
        scope = j["concept_path"]
        page = base[scope]
        evidence = [routes[k]["reason"]]
        if "triage/approved.json" in records[k]:
            n = records[k]["triage/approved.json"]["attempt"]
            evidence.append(records[k][f"triage/{n}/reviewer/answer.json"]["reason"])
        named = {}
        for heading in re.findall(r"^## (.+)$", page, re.M):
            tag = re.escape(heading)
            signal = (rf"\b{tag} section of {re.escape(j['concept'])}\b"
                      rf"|\bbelongs under {tag} in\b"
                      rf"|\bconcept under {tag} (?:is|are) (?:an? |the )?appropriate\b"
                      rf"|\b{tag} is the (?:correct|appropriate) route\b")
            for i, text in enumerate(evidence):
                for sentence in re.split(r"(?<=\.)\s+", text):
                    if re.search(signal, sentence, re.I):
                        named.setdefault(heading, []).append(dict(role=("order","reviewer")[i], wording=sentence))
        check(len(named) <= 1, "ambiguous heading "+k)
        selected = next(iter(named), "December 2026 documentation")
        route = Placement(k, scope, sha(page.encode()), selected, "append")
        check(page.count("\n## "+selected+"\n")==1, "missing heading "+k)
        results[k] = dict(expected=asdict(route), evidence=named.get(selected,[]))
    return results


def deliveries(text, job):
    """Read legacy witness objects embedded in verified original prompt bytes."""
    bodies = []
    for m in re.finditer(r'"'+re.escape(job)+r'"\s*:\s*(?=\{)', text):
        try:
            obj, _ = json.JSONDecoder().raw_decode(text, m.end())
        except ValueError:
            continue
        data = obj.get("passages",obj.get("witnesses"))
        if data:
            bodies.append((obj["path"],obj.get("sha",obj.get("sha256")),obj["approval"],data))
    return bodies


def bounded_lines(raw, loc):
    """Keep whole numbered field definitions. Include a multi-paragraph command's setup."""
    first, last = min(loc), max(loc)
    if last-first < 2:
        return list(range(first,last+1))
    rows = raw.splitlines()
    # For the CLI sample include the introductory scope before Subcommands.
    h2 = max(i for i,line in enumerate(rows,1) if i < first and line.startswith("## "))
    end = next((i for i,line in enumerate(rows,1) if i > last and re.match(r"^#{1,3} ",line)),len(rows)+1)
    start = next(i for i in range(h2+1,first+1) if rows[i-1].strip())
    return list(range(start,end))


def inspect(jobs, records, snapshot, orders):
    base, prompts = snapshot["base"], snapshot["supplements"]
    mismatches, findings, blocks, used = {}, {}, {}, set()
    for k,spec in orders.items():
        r, j = records[k], jobs[k]
        route = Placement(**spec["expected"])
        page = base[route.target]
        needed = {}
        for n in range(1, r["source/approved.json"]["attempt"]+1):
            p, key = f"source/{n}/", f"{k}/{n}"
            order = r[p+"input.json"]
            link = r[p+"receipt.json"]["suggestions"]["concepts"][0]
            expected = "## "+route.heading
            if link["anchor"] != expected:
                try:
                    place(route,j,page,link)
                except ValueError:
                    mismatches[key] = dict(old=link["anchor"],proposed=expected,job=k,
                                           final=n==r["source/approved.json"]["attempt"])
                else:
                    raise ValueError(key+" accepted a mismatched destination")
            rendered = place(route,j,page,dict(link,anchor=expected))
            check(rendered.count(link["proposed_markdown"])==1,key+" staged placement")
            downstream = r.get(f"source/{n-1}/downstream.json",{})
            needed.update(downstream.get("linked_current_evidence",{}))
            material = []
            if needed:
                roles = {}
                for role in ("worker","reviewer"):
                    name = key+"/"+role
                    prompt = prompts[name]
                    check(sha(prompt.encode())==r[p+role+"/call.json"]["prompt"],name+" prompt")
                    used.add(name)
                    roles[role]=prompt
                for other, meta in needed.items():
                    s, a = jobs[other],records[other]["source/approved.json"]
                    raw = (ROOT/s["raw_path"]).read_text()
                    fields = (s["raw_path"], s["raw_sha256"],pin(a))
                    loc = {int(i) for i in meta["passages"]}
                    minimum = companion(s,a,meta["approval"],sorted(loc),raw)
                    check(fields==(meta["path"],meta["sha"],meta["approval"]) and
                          minimum["heading"]==meta["dated_heading"] and minimum["owner"]==meta["owner"]
                          and minimum["lines"]==meta["passages"],key+" witness")
                    delivered = {}
                    for role,prompt in roles.items():
                        received = deliveries(prompt,other)
                        delivered[role]=[]
                        for path,stamp,approval,lines in received:
                            nums = sorted(map(int,lines))
                            check((path,stamp,approval)==fields and
                                  companion(s,a,approval,nums,raw)["lines"]==lines,key+" altered lines")
                            delivered[role].append(nums)
                    both = [nums for nums in delivered["reviewer"]
                            if nums in delivered["worker"] and set(bounded_lines(raw,loc)) <= set(nums)]
                    full = bounded_lines(raw,loc)
                    packet = companion(s,a,meta["approval"],full,raw)
                    material.append(packet)
                    findings[key] = dict(owner=other,delivered=delivered,original_parity=bool(both),
                                         duplicate=any(len(v)>1 for v in delivered.values()),
                                         replayed_lines=full,proof=fingerprint(packet))
            required = {v["job"]:fingerprint(v) for v in material}
            block = shared_block(route,order,material,required)
            # Dry render only, with the unmodified source and reviewer-specific
            # inputs kept outside this common block. No generation or approval.
            seal = verify_pair(block,shared_block(route,order,material,required),
                               "Draft"+block,"Review"+block)
            blocks[key]=dict(sha256=seal,bytes=len(block.encode()),header=route.heading,
                             proposed_page=sha(rendered.encode()))
    check(used==prompts.keys(),"unaccounted correction pairs")
    return dict(placements=mismatches,evidence=findings,blocks=blocks)


def evaluate(flags, returns):
    # Keep the comparison separate from the mapping of legacy placement instructions.
    alerts = set(flags["placements"]) | {k for k,r in flags["evidence"].items() if not r["original_parity"]}
    reports = {k.replace("/source/","/") for k in returns["rows"] if "/source/" in k}
    return dict(reports_with_mechanical_signal=sorted(reports & alerts),
                reports_without_signal=sorted(reports-alerts),
                additional_placement_checks=sorted(k for k,m in flags["placements"].items() if m["final"]),
                review_pairs_with_missing_evidence=sorted(k for k,m in flags["evidence"].items() if not m["original_parity"]),
                duplicate_delivery=sorted(k for k,m in flags["evidence"].items() if m["duplicate"]))
