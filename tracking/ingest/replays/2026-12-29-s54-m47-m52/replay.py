"""Replay the December pilot from the repository root. No remote or live writes."""
from collections import Counter, defaultdict
import csv
import gzip
import json
from pathlib import Path
from statistics import median
import sys
from time import perf_counter

from capture import HERE, ROUNDS, folder, read

sys.path.insert(0, str(HERE.parents[3] / "scripts"))
from refresh_pilot import (correction, evidence_pairs, expand, literal_checks, object_hash,
                           parameter_pairs, require, reviewer_literals, select_audit, sha,
                           verify_history, verify_quotes)


def lines(path):
    return list(map(json.loads, path.read_text().splitlines()))


def pinned(path, digest):
    data = Path(path).read_bytes()
    require(sha(data) == digest, str(path))
    return data


def write(name, obj):
    f = HERE / name
    content = json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if f.exists() and name != "metrics.json":
        require(f.read_text() == content, "frozen result drift: " + name)
    else:
        f.write_text(content)


class Archive:
    def __init__(self):
        lock = read(HERE / "inputs.json")
        for path, digest in lock["metadata"].items():
            pinned(path, digest)
        snapshot = json.loads(gzip.decompress(pinned(HERE / "paused.json.gz", lock["archive"])))
        self.old = snapshot["baselines"]
        for digest, text in self.old.items():
            require(sha(text) == digest, "stale snapshot")
        self.jobs, self.records, self.manifest, self.round = {}, {}, {}, {}
        self.provenance, self.approved, self.ev = {}, {}, []
        for rid in ROUNDS:
            d = folder(rid)
            m = self.manifest[rid] = read(d / "manifest.json")
            selection = pinned(d.parent / "selection.csv", m["selection_sha256"])
            auth = json.loads(pinned(d.parent / "authorization.json", m["authorization_sha256"]))
            require(auth["selection_sha256"] == m["selection_sha256"], "selection")
            selected = {r["id"]: r for r in csv.DictReader(selection.decode("utf-8-sig").splitlines())}
            ids = [j["id"] for j in m["jobs"]]
            require(m["round_id"] == rid and len(set(m["audit_job_ids"])) == 3
                    and set(m["audit_job_ids"]) <= set(ids), rid + " sample")
            if rid == "M48":
                extra = set(ids)
                self.ev.extend(snapshot["events"])
            else:
                extra = set()
                if rid == "M50":
                    scope = read(d / "installation-scope.json")
                    pinned(d / "manifest.json", scope["manifest_sha256"])
                    extra = set(scope["held"])
                    for k in sorted(extra):
                        pinned(d / "held" / (k + ".json"), scope["evidence_checks"][k])
                        self.ev.extend(lines(d / "held" / (k + "-events.jsonl")))
                self.ev.extend(lines(d / "events.jsonl"))
                pv = read(d / "provenance.json")
                approvals = {a["id"]: a for a in read(d / "approvals.json")}
                valid = read(d / "validation.json")
                require(set(pv) == set(approvals) == set(ids) - extra
                        and valid["approved"] == len(pv) and valid["answer_checks"] == len(pv)*2
                        and valid["source_and_topic_checks"] == "passed", rid + " installed")
                self.provenance.update(pv)
                self.approved.update(approvals)
            for raw, digest in m["baselines"].items():
                if raw.startswith("raw/"):
                    pinned(raw, digest)
            for job in m["jobs"]:
                k = job["id"]
                require(k not in self.jobs and all(job[p] == selected[k][p] for p in (
                    "provider", "canonical_url", "raw_sha256", "raw_path", "prior_sha256",
                    "prior_raw", "source_sha256", "diff_sha256", "diff_path")), k + " manifest")
                require((m["baselines"][job["source_target"]] or "") == job["source_sha256"],
                        k + " source baseline")
                if job["older_evidence_sha256"]:
                    require(job["older_evidence_sha256"] in m["baselines"].values(), k + " older")
                if job["diff_sha256"]:
                    pinned(job["diff_path"], job["diff_sha256"])
                self.round[k] = rid
                self.jobs[k] = job
                if rid == "M48":
                    self.records[k] = snapshot["M48"][k]
                else:
                    self.records[k] = read(d / ("held" if k in extra else "reviews") / (k + ".json"))
        self.held = set(self.jobs) - self.provenance.keys()
        require(len(self.jobs) == 169 and len(self.held) == 11, "scope")
        self.calls = self.read_calls()
        # A companion pinned separately from the source and selected by operation.
        auth = read(folder("M47").parent / "authorization.json")
        inventory = pinned(auth["collection"], auth["collection_sha256"])
        self.schema, = (v for v in map(json.loads, inventory.splitlines())
                        if v["canonical_url"] == "https://docs.metronome.com/api-reference/contracts/create-a-contract")
        self.contract = pinned(self.schema["raw_path"], self.schema["raw_sha256"]).decode().splitlines()

    def read_calls(self):
        active, sessions, calls = {}, set(), []
        for e in sorted(self.ev, key=lambda x: x["clock"]):
            key = tuple(e[p] for p in ("job", "phase", "attempt", "role", "transport"))
            k, phase, n, role, version = key
            stem = f"{phase}/{n}/{role}/"
            if e["op"] == "dispatch":
                require(key not in active, "double dispatch")
                active[key] = dict(e, stem=stem, rid=self.round[k], held=k in self.held)
            elif e["op"] == "result":
                a = self.records[k]
                meta = a[stem + "call.json"]
                require(e["session"] not in sessions and meta["thread_sha256"] == e["session"]
                        and meta["answer"] == e["answer"] == object_hash(a[stem + "answer.json"])
                        and meta["prompt"] == e["prompt"] == active[key]["prompt"]
                        and all(meta[p] == e[p] for p in ("job", "phase", "attempt", "role",
                                                          "transport", "model", "effort")), stem + k)
                active[key]["ok"] = True
                sessions.add(e["session"])
            elif e["op"] == "fallback":
                active[key].update(ok=False, failure=e["reason"])
            elif e["op"] == "release":
                call = active.pop(key)
                dt = e["clock"] - call["clock"]
                require("ok" in call and dt > 0, key)
                call.update(dt=dt, end=e["clock"])
                calls.append(call)
            else:
                raise ValueError(e["op"])
        require(not active and len(sessions) == sum(f.endswith("/call.json")
                for a in self.records.values() for f in a), "incomplete events")
        return calls

    def ids(self, rid):
        return [k for k in self.jobs if self.round[k] == rid]

    def inputs(self, ids):
        return {k: (pinned(j["raw_path"], j["raw_sha256"]).decode().splitlines(),
                    pinned(j["prior_raw"], j["prior_sha256"]).decode().splitlines()
                    if j["prior_raw"] else []) for k in ids for j in [self.jobs[k]]}

    def initial(self, ids):
        # Use events through first audit dispatch, never its outcome or later attempts.
        first = {}
        for c in self.calls:
            if c["phase"] == "route-audit":
                first[c["job"]] = min(first.get(c["job"], float("inf")), c["clock"])
        attempts = Counter(c["job"] for c in self.calls if c["role"] == "worker" and c["ok"]
                           and c["phase"] == "source" and c["end"] <= first.get(c["job"], float("inf")))
        return {k: select_audit(self.jobs[k], self.manifest[self.round[k]]["audit_job_ids"],
                                attempts[k], k in self.held) for k in ids}

    def preflight(self, ids, pilot):
        """Control rechecks identities, literal quotes and history on all saved submissions."""
        raw = self.inputs(ids)
        by_topic = defaultdict(dict)
        for k in ids:
            by_topic[self.round[k], self.jobs[k]["concept"]][k] = raw[k][0]
        output, count = {}, Counter()
        for k in ids:
            j, a, rid = self.jobs[k], self.records[k], self.round[k]
            current, prior = raw[k]
            baseline = self.manifest[rid]["baselines"][j["concept_path"]]
            topic = self.old[baseline].splitlines() if baseline else []
            prev = self.old.get(j["source_sha256"])
            params = parameter_pairs(prior, current) if pilot else {}
            prepared = dict(steps={}, raw=j["raw_sha256"], prior=j["prior_sha256"],
                            concept=baseline, parameters=params)
            if pilot:
                prepared["pairs"] = evidence_pairs(j, topic, current, by_topic[rid, j["concept"]],
                                                   self.contract)
            n = 0
            while f"source/{n+1}/worker/answer.json" in a:
                n += 1
                prefix = f"source/{n}/"
                job = a[prefix + "input.json"]
                worker, receipt = a[prefix + "worker/answer.json"], a[prefix + "receipt.json"]
                require(job["attempt"] == receipt["attempt"] == n
                        and all(job[prop] == j[prop] for prop in ("job_id", "raw_path", "raw_sha256",
                                "canonical_url", "source_target", "concept"))
                        and (job["concept_baseline"] or sha("")) == (baseline or sha(""))
                        and job["source_baseline"] == (j["source_sha256"] or sha("")), k + " order")
                require(len(worker["answers"]) == len(j["questions"]) == 2 and all(worker["answers"]),
                        k + " questions")
                issues = verify_history(j, prev, receipt)
                quotes = verify_quotes(worker, receipt, current)
                count.update(drafts=1, quotes=len(quotes), prior_bodies=int(bool(prev)))
                step = dict(quotes=quotes, links=issues, draft=object_hash(worker))
                if pilot:
                    step["prompts"] = literal_checks(worker, prior, current, params)
                prepared["steps"][str(n)] = step
            require(n > 0 and n == sum(t.endswith("/worker/answer.json") for t in a), k + " chain")
            output[k] = prepared
        return output, count


    def prepare(self):
        data, counts = self.preflight(self.jobs, True)
        sample = self.initial(self.jobs)
        links = {}
        for k, archive in self.records.items():
            # Only the initial proposals enter this check. Do not read a merge
            # verdict to decide which headings to inspect.
            packet = archive.get("merge/1/packet.json")
            if not packet:
                continue
            for src in packet["contributors"]:
                rec = self.records[src]
                job = self.jobs[src]
                accepted = next((a for f, a in rec.items() if f.startswith("source/")
                                 and f.count("/") == 1 and isinstance(a, dict)
                                 and "receipt" in a and object_hash(a) == packet["contributors"][src]), None)
                require(accepted, src + " prior merge receipt")
                for target, update in packet["changes"].items():
                    if target != job["concept_path"]:
                        continue
                    page = accepted["receipt"]["source_page"]
                    heading, = [s[3:] for s in page.splitlines() if s.startswith("## December 29, 2026 · ")]
                    anchor = "[[" + Path(job["source_target"]).stem + "#" + heading + "|"
                    found = [n for n, s in enumerate(update["patch"].splitlines(), 1)
                             if s.startswith("+") and anchor in s]
                    links[src] = dict(owner=k, anchor=anchor, lines=found,
                                      receipt=packet["contributors"][src], patch=sha(update["patch"]))
        frozen = dict(inputs=sha((HERE / "inputs.json").read_bytes()),
                      rules=sha(Path("rules/psp/stripe-metronome-pilot.md").read_bytes()),
                      checks=sha(Path("scripts/refresh_pilot.py").read_bytes()),
                      schema={k: self.schema[k] for k in ("canonical_url", "raw_path", "raw_sha256")},
                      counts=counts, audit=sample, claims=data, first_merge_links=links)
        return frozen

    def verify_installed(self, frozen):
        merged, audits, evidence = set(), set(), {}
        for owner, a in self.records.items():
            if "merge/approved.json" not in a:
                continue
            m = a["merge/approved.json"]
            path = f"merge/{m['attempt']}/"
            p = a[path + "packet.json"]
            require(m["result"] == a[path + "reviewer/answer.json"]
                    and m["result"]["verdict"] == "approved" and m["packet"] == p["packet_sha256"]
                    and m["outputs"] == p["outputs"], owner + " merge")
            for k, digest in p["contributors"].items():
                require(k not in merged and k in self.provenance
                        and digest == object_hash(self.records[k]["source/approved.json"])
                        and p["outputs"][self.jobs[k]["source_target"]] == self.provenance[k]["installed_source"],
                        k + " merge contributor")
                merged.add(k)
        require(merged == set(self.provenance), "merge coverage")
        for k, proof in self.provenance.items():
            j, a, entry = self.jobs[k], self.records[k], self.approved[k]
            ap = a["source/approved.json"]
            n = ap["attempt"]
            src = f"source/{n}/"
            review = f"{proof['source_phase']}/{n}/reviewer/"
            rec = ap["receipt"]
            require(entry["worker"] == ap["worker_sha256"] == object_hash(ap["body"])
                    and ap["body"] == a[src + "worker/answer.json"]
                    and entry["review"] == proof["review_sha256"] == object_hash(ap["review"])
                    and ap["review"] == a[review + "answer.json"] and ap["review"]["verdict"] == "approved"
                    and ap["review"]["review_scope"] == "full" and ap["review"]["attempt"] == n
                    and entry["attempt"] == proof["approved_attempt"] == n
                    and not frozen["claims"][k]["steps"][str(n)]["links"], k + " decision")
            require(rec == a[src + "receipt.json"] and object_hash(rec) == proof["receipt_sha256"]
                    and proof["evidence_sha256"] == j["raw_sha256"] and proof["evidence"] == j["raw_path"]
                    and proof["candidate_sha256"] == proof["installed_source"] == sha(rec["source_page"])
                    and proof["source"] == j["source_target"] and proof["topic"] == j["concept_path"]
                    and proof["answer_count"] == 2 and entry["answers"] == "2/2",
                    k + " source and answers")
            require(pinned(proof["source"], proof["installed_source"]).decode() == rec["source_page"],
                    k + " installed source")
            if proof["final_route_check"]:
                route = a["route-audit/approved.json"]
                stem = f"route-audit/{route['attempt']}/"
                q = a[stem + "route.json"]
                context = q["context"]
                require(q["approval"] == route["approval"] == object_hash(ap)
                        and object_hash(q) == route["route"]
                        and j["questions"] == context["questions"]
                        and context["answers"] == ap["body"]["answers"]
                        and context["destination"] == j["source_target"]
                        and context["concept"] == j["concept_path"]
                        and route["result"] == a[stem + "auditor/answer.json"]
                        and len(route["result"]["checks"]) == 2
                        and route["result"]["verdict"] == "pass", k + " final audit")
                audits.add(k)
            evidence[k] = dict(source=proof["installed_source"], review=proof["review_sha256"],
                               questions=object_hash(j["questions"]), answers=object_hash(ap["body"]["answers"]),
                               route=proof["final_route_check"])
        return evidence, audits

    def audit_policy(self, frozen, strict):
        rules, skipped = {}, set()
        for rid in ROUNDS:
            fixed = self.manifest[rid]["audit_job_ids"]
            selected = [k for k in self.ids(rid) if frozen["audit"][k]]
            require(set(fixed) <= set(selected), rid + " lost fixed sample")
            outcomes, cleared = {}, []
            for k in selected:
                a = self.records[k]
                first = a.get("route-audit/1/auditor/answer.json")
                outcomes[k] = first["verdict"] if first else "missing"
                if strict or not first or outcomes[k] == "pass":
                    continue
                # An unchanged, independently cleared quote dispute is narrow.
                # A mixed finding, different answers, missing proof, or open
                # source never earns the narrower treatment.
                if k not in self.provenance:
                    continue
                final = a["route-audit/approved.json"]
                comparison = a.get("route-audit/comparison.json", {})
                q = a["route-audit/1/route.json"]
                if not (q == a[f"route-audit/{final['attempt']}/route.json"] and
                        comparison.get("unchanged") == q["approval"] and
                        comparison.get("review") == object_hash(first) and
                        comparison.get("authority") == self.jobs[k]["raw_sha256"] and
                        len(first["changes"]) == 1 and first["changes"][0].startswith("Replace the first quote")
                        and final["result"]["verdict"] == "pass"):
                    continue
                first_quote = q["context"]["quotes"][0]
                current = self.inputs([k])[k][0]
                if first_quote["text"] in current[int(first_quote["location"][1:])-1]:
                    cleared.append(k)
            expanded = rid.startswith("M") and expand(selected, outcomes, cleared)
            omitted = [] if expanded or rid == "S54" else [k for k in self.ids(rid) if k not in selected]
            skipped.update(omitted)
            rules[rid] = dict(fixed=fixed, initial=selected, nonpasses={k: v for k, v in outcomes.items()
                              if v != "pass"}, cleared=cleared, expand=expanded, omitted=omitted)
        return rules, skipped

    def decisions(self, skipped):
        reports, patches = [], {}
        for k, a in self.records.items():
            j = self.jobs[k]
            current, _ = self.inputs([k])[k]
            require(a["source/1/reviewer/answer.json"]["review_scope"] == "full", k + " first review")
            for f, body in sorted(a.items()):
                if not f.endswith("/answer.json"):
                    continue
                phase, version, role, _ = f.split("/")
                n = int(version)
                if role == "worker":
                    if n > 1:
                        old = f"source/{n-1}/"
                        prev = a[old + "worker/answer.json"]
                        downstream = a.get(old + "downstream.json")
                        pr = a[old + "reviewer/answer.json"]
                        same = all(a[old + "input.json"][field] == a[f"source/{n}/input.json"][field]
                                   for field in ("raw_sha256", "source_baseline", "concept_baseline",
                                                 "canonical_url", "source_target"))
                        patches[f"{k}/{n}"] = correction(prev, body, pr,
                            same and not (downstream or {}).get("linked_current_evidence"), bool(downstream))
                    continue
                if body["verdict"] in ("approved", "pass"):
                    continue
                retained = not (phase == "route-audit" and k in skipped)
                reports.append(dict(job=k, round=self.round[k], held=k in self.held, phase=phase,
                                    attempt=n, response=object_hash(body), verdict=body["verdict"],
                                    kept=retained, repeated=reviewer_literals(body, current)))
        return reports, patches

    def escalations(self):
        matches = []
        for c in self.calls:
            k, n = c["job"], c["attempt"]
            if k[0] != "M" or "astra" not in c["model"]:
                continue
            a = self.records[k]
            is_route = c["phase"] == "route-audit"
            sol_phase, ordinal = ("route-audit", 1) if is_route else ("source", n)
            earlier, = [t for t in self.calls if t["job"] == k and t["role"] == c["role"]
                        and t["phase"] == sol_phase and t["attempt"] == ordinal and t["ok"]]
            require("sol" in earlier["model"] and earlier["end"] < c["clock"], k + " chronology")
            if is_route:
                payload = a[f"route-audit/{n}/route.json"]
                require(payload == a["route-audit/1/route.json"], k + " changed route")
            else:
                payload = a[f"source/{n}/receipt.json"]
                for t in (c, earlier):
                    r = a[t["stem"] + "answer.json"]
                    require(r["job_id"] == k and r["attempt"] == n and r["review_scope"] == "full",
                            k + " changed source order")
            def result(t):
                return dict(model=t["model"], effort=t["effort"], seconds=round(t["dt"], 3),
                            prompt=t["prompt"], verdict=a[t["stem"]+"answer.json"]["verdict"])
            matches.append(dict(job=k, role=c["role"], attempt=n, held=k in self.held,
                                candidate=object_hash(payload), same_prompt=c["prompt"] == earlier["prompt"],
                                sol=result(earlier), astra=result(c)))
        return matches



def union(spans):
    result = end = 0
    for start, stop in sorted(spans):
        result += max(0, stop - max(start, end))
        end = max(end, stop)
    return result


def costs(calls):
    spans = [(c["clock"], c["end"]) for c in calls]
    busy = union(spans)
    window = max(r for _, r in spans) - min(l for l, _ in spans)
    return dict(dispatches=len(calls), completed=sum(c["ok"] for c in calls),
                service=round(sum(c["dt"] for c in calls), 3),
                window=round(window, 3), occupied=round(busy, 3), gaps=round(window - busy, 3))


def schedule(batch, skipped):
    """Only reuse the round's own observed slots. No model speed assumptions.

    Fixed dispatch order, per-job chains and full source/audit-to-merge barrier.
    Preserve retry lags and merge preparation intervals. No preemption.
    Microsecond endpoints ensure touching intervals stay distinct.
    """
    rows = sorted(batch, key=lambda c: c["clock"])
    require({c["rid"] for c in rows} in ({"M51"}, {"M52"}), "schedule scope")
    t0 = rows[0]["clock"]
    def micros(t):
        return round((t-t0)*1e6)
    def slot(c):
        return micros(c["clock"]), micros(c["end"])
    original = [slot(c) for c in rows]
    live = Counter()
    for start, end in original:
        live[start] += 1
        live[end] -= 1
    require(max(sum(d for t, d in live.items() if t <= p) for p in live) <= 3, "cap")
    last_start = 0
    before, after, placed = {}, {}, []
    last_pre, last_new = 0, 0
    for c, (start, end) in zip(rows, original):
        k, phase = c["job"], c["phase"]
        if k in skipped and phase == "route-audit":
            continue
        duration = end - start
        ready = max(last_start, after.get(k, 0))
        if phase == "merge":
            require(start >= last_pre, "early merge")
            ready = max(ready, last_new + start - last_pre)
        if (c["attempt"] > 1 or c["transport"] > 1) and k in before:
            ready = max(ready, after[k] + start - before[k])
        # The slot must remain available until the whole call finishes.
        # Cancel any tentative earlier start when a gap intervenes.
        available, earliest = 0, None
        for mark, delta in sorted(live.items()):
            if earliest is not None and earliest + duration <= mark:
                break
            available += delta
            if available <= 0:
                earliest = None
            elif earliest is None:
                earliest = max(mark, ready)
        require(earliest is not None and ready <= earliest <= start, k + " backfill")
        stop = earliest + duration
        live[earliest] -= 1
        live[stop] += 1
        require(all(sum(d for t, d in live.items() if t <= p) >= 0 for p in live), k + " capacity")
        last_start, before[k], after[k] = earliest, end, stop
        if phase != "merge":
            last_pre, last_new = max(last_pre, end), max(last_new, stop)
        placed.append((earliest, stop))
    if not skipped:
        require(placed == original, "schedule does not reproduce the control")
    return dict(window=round(max(e for _, e in placed)/1e6, 3),
                occupied=round(union(placed)/1e6, 3), calls=len(placed))


def projection(x, omit):
    out = {}
    for label in (*ROUNDS, "Metronome", "installed", "open", "all"):
        if label in ROUNDS:
            calls = [c for c in x.calls if c["rid"] == label]
        elif label == "Metronome":
            calls = [c for c in x.calls if c["job"][0] == "M" and not c["held"]]
        else:
            calls = [c for c in x.calls if label == "all" or c["held"] == (label == "open")]
        keys = {c["job"] for c in calls}
        retained = [c for c in calls if c["phase"] != "route-audit" or c["job"] not in omit]
        control, reduced = costs(calls), costs(retained)
        require({c["job"] for c in retained} == keys, "lost source")
        row = out[label] = dict(pages=len(keys), installed=len(keys-x.held),
                                control=control, without_backfill=reduced,
                                removed_calls=len(calls)-len(retained),
                                freed=round(control["service"]-reduced["service"], 3),
                                saving_pct=round(100*(1-reduced["service"]/control["service"]), 2))
        if label in ("M51", "M52"):
            row["fixed_capacity_control"] = schedule(calls, set())
            row["fixed_capacity_estimate"] = schedule(calls, omit)
    return out


def benchmark(x, repeat=7):
    """Time real local work on alternating arms with a warm file cache."""
    result = {}
    for label in ("S54", "Metronome", "open", "all"):
        keys = [k for k in x.jobs if label == "all" or (k in x.held if label == "open"
                else k not in x.held and (label == "S54") == (k[0] == "S"))]
        timings = defaultdict(list)
        for i in range(repeat + 1):
            for mode in (("control", "pilot") if i % 2 == 0 else ("pilot", "control")):
                start = perf_counter()
                output, counts = x.preflight(keys, mode == "pilot")
                if mode == "pilot":
                    x.initial(keys)
                duration = 1000 * (perf_counter() - start)
                if i:
                    timings[mode].append(round(duration, 3))
                del output
        result[label] = dict(pages=len(keys), counts=counts, samples_ms=timings,
                             median_ms={k: median(v) for k, v in timings.items()})
    return result



def regression(x, frozen, reports):
    """Consult original reviews only after serializing the independent preflight."""
    candidates = frozen["claims"]
    targeted = {
        "M0018/2": ("repeated_spelling", "preview"),
        "M0079/4": ("same_limit_schema", "type: integer"),
        "M0079/5": ("same_name", "next_page"),
        "M0256/2": ("repeated_spelling", "aws-marketplace:BatchMeterUsage"),
        "M0258/4": ("same_warning_fields", "direct_to_billing_provider"),
        "M0214/4": ("repeated_spelling", "Adaptive Pricing"),
    }
    located = {}
    for ref, (kind, term) in targeted.items():
        k, n = ref.split("/")
        checks = candidates[k]["steps"][n]["prompts"]
        witness, = [p for p in checks if p["kind"] == kind and term in p["evidence"]]
        before, now = witness["evidence"][term]
        require((before and now) if kind != "repeated_spelling" else len(now) >= 1, ref)
        located[ref] = dict(kind=kind, term=term, lines=[before, now])
    require({105, 599} <= set(located["M0214/4"]["lines"][1]), "local currency sections")
    require({269, 319} <= set(located["M0079/5"]["lines"][0]) and
            {292, 342} <= set(located["M0079/5"]["lines"][1]), "cursor in both directions")
    bounds = candidates["M0079"]["parameters"]["limit"]
    require(bounds["same"] and bounds["before"]["values"] ==
            dict(type="integer", minimum="1", maximum="100", **{"in": "query"}), "limit")
    require(any(item["job"] == "M0256" and item["attempt"] == 4 and
                23 in item["repeated"].get("AWS Marketplace Concurrent Agreements", [])
                for item in reports), "AWS review dispute")
    for k in ("M0018", "M0256", "M0258"):
        require(not candidates[k]["steps"][str(len(candidates[k]["steps"]))]["prompts"],
                k + " warning should clear")
    for k, proof in x.provenance.items():
        require(not candidates[k]["steps"][str(proof["approved_attempt"])]["prompts"],
                k + " check final candidate")
    requirements = {
        "S3014": ["event permissions", "session versions", "app ID change"],
        "S4916": ["minimum versus zero total"], "S4663": ["device ordering", "serverless access"],
        "S4287": ["cancellation window"], "S4166": ["notice trigger", "mandate revocation"],
        "S4681": ["reload discrepancy"], "S4060": ["retry period"],
        "S4187": ["mandate authority", "descriptor"], "S4875": ["refund and observer"],
        "S4786": ["payments balance"], "S2632": ["release versus disable"],
        "M0080": ["preview operation"], "M0133": ["minimum interval"],
        "M0143": ["access channel", "contract field counts_as_discounted", "contract field payment_fraction"],
        "M0156": ["alert spelling"], "M0195": ["rollover order", "tie breakers"],
        "M0155": ["enablement and scope"], "M0170": ["filter requirements"],
        "M0004": ["credit type"], "M0056": ["entity names"], "M0228": ["staging anchor"],
    }
    owners = {v["job"] for v in reports if v["phase"] == "merge"}
    require(set(requirements) == owners, "merge list changed")
    for owner, expected in requirements.items():
        packet = x.records[owner]["merge/1/packet.json"]
        contributors = set(packet["contributors"])
        topics = {p["subject"] for k in contributors for p in candidates[k]["pairs"]}
        if owner == "M0228":
            require(len(frozen["first_merge_links"]["M0242"]["lines"]) == 2
                    and packet["outputs"] == x.records[owner]["merge/2/packet.json"]["outputs"],
                    "staging link comparison")
            topics.add("staging anchor")
        require(set(expected) <= topics, owner + " missing evidence pair")
    related = x.records["M0143"]["source/related.json"]
    require(related["path"] == frozen["schema"]["raw_path"]
            and related["digest"] == frozen["schema"]["raw_sha256"], "contract authority")
    linked = []
    for k, a in x.records.items():
        for path, d in a.items():
            if not path.endswith("/downstream.json"):
                continue
            for other, side in d.get("linked_current_evidence", {}).items():
                ref = x.jobs[other]
                require(side["url"] == ref["canonical_url"] and side["path"] == ref["raw_path"]
                        and side["sha"] == ref["raw_sha256"] and side["owner"] == ref["source_target"],
                        k + " companion identity")
                rows = x.inputs([other])[other][0]
                require(all(rows[int(n)-1] == s for n, s in side["lines"].items()), k + " companion lines")
                require(any({p["left"], p["right"]} == {k, other}
                            for i in (k, other) for p in candidates[i]["pairs"]), k + " missing authority")
                linked.append([k, other])
    require(len(linked) == 6, "companion edges")
    require(any(p["right"] == "S4558" and {82, 90} <= set(p["lines"][1])
                for p in candidates["S4544"]["pairs"]), "plugin thresholds")
    require(any(p["right"] == "M0201" and 444 in p["lines"][0] and 31 in p["lines"][1]
                for p in candidates["M0195"]["pairs"]), "rollover exception")
    require(any(p["right"] == "M0201" and 227 in p["lines"][0] and 66 in p["lines"][1]
                for p in candidates["M0195"]["pairs"]), "fiat and precedence")
    return dict(literal_examples=located, merge_evidence=requirements, later_companions=linked,
                prior_link_gaps=[f"{k}/{n}" for k, v in candidates.items()
                                 for n, s in v["steps"].items() if s["links"]])


def main():
    x = Archive()
    frozen = x.prepare()
    write("preflight.json", frozen)
    evidence, audited = x.verify_installed(frozen)
    for k in x.held:
        pinned(x.jobs[k]["source_target"], x.jobs[k]["source_sha256"])
    for rid in ROUNDS:
        if rid == "M48":
            continue
        book = (folder(rid) / "answers.md").read_text()
        for k in x.ids(rid):
            if k not in x.held:
                source = x.jobs[k]
                require(all(s in book for s in source["questions"] +
                            x.records[k]["source/approved.json"]["body"]["answers"]), k + " answer book")
                require(frozen["first_merge_links"][k]["anchor"] in Path(source["concept_path"]).read_text(),
                        k + " current route")
    rules, omit = x.audit_policy(frozen, strict=False)
    fallback, strict = x.audit_policy(frozen, strict=True)
    require(strict <= omit <= audited and not (x.held & omit), "bad omissions")
    reports, corrections = x.decisions(omit)
    require(all(r["kept"] for r in reports), "missed a report")
    require(len(reports) == len({r["response"] for r in reports}) == 128, "report coverage")
    for k in omit:
        require(x.provenance[k]["final_route_check"] == 1 and
                x.records[k]["route-audit/1/auditor/answer.json"]["verdict"] == "pass",
                k + " omitted a correction")
    require(all(v["scope"] == "full" for v in corrections.values()), "unexpected targeted order")
    workload = projection(x, omit)
    stricter = projection(x, strict)
    qa = dict(installed=evidence, open=sorted(x.held), reports=reports, corrections=corrections,
              candidates=regression(x, frozen, reports), escalations=x.escalations(),
              decisions=rules, expand_on_any_nonpass=fallback, saved_routes=sorted(audited))
    write("verification.json", qa)
    results = dict(scenarios={"verified_quote": workload, "all_nonpasses": stricter},
                   scope=sha((HERE / "inputs.json").read_bytes()),
                   preflight=sha((HERE / "preflight.json").read_bytes()),
                   verification=sha((HERE / "verification.json").read_bytes()),
                   script=sha(Path(__file__).read_bytes()))
    write("comparison.json", results)
    if "--bench" in sys.argv:
        write("metrics.json", benchmark(x))
    print("Validated", len(evidence), "installed,", len(x.held), "held,",
          len(reports), "retained reports,", len(audited) * 2, "additional answer checks.")
    print("Avoidable route calls", len(omit), "or", len(strict), "with unconditional expansion.")
    print("Projected freed seconds", workload["all"]["freed"], "or", stricter["all"]["freed"])


if __name__ == "__main__":
    main()
