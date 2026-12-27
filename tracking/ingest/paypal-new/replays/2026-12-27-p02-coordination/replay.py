"""Read-only P02 replay. Reuse saved judgments. Never dispatch, install or grant approval."""
import argparse
from collections import Counter, defaultdict
from contextlib import contextmanager
from difflib import unified_diff
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import statistics
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
PREVIOUS = HERE.with_name("2026-12-27-p02-review")
CAMPAIGN = HERE.parents[1] / "paypal-new-campaign-02"
PROFILE = "rules/psp/paypal-new-ingest.md"
HELPER = "scripts/paypal_review_preparation.py"
PRIOR = HERE / "control/paypal-new-ingest.before.md"
sys.path.insert(0, str(ROOT / "scripts"))
from paypal_review_preparation import Capture, CorrectionQueue, EvidencePairs, correction, unpack
from paypal_ingest_review import digest, fingerprint, require
from braintree_merge_order import ReviewOrder, next_review


def read(path):
    return json.loads(path.read_bytes())


def pin(path):
    return sha256(path.read_bytes()).hexdigest()


def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def size(text):
    return len(text.encode())


HISTORY = HERE / "control/history.json"
require(pin(HISTORY) == "338dd1d5d7e985921f2433f6f0b4ef569620702c9d99ac2f1cb3046ba3dd8f25", "history")
CONTROL = read(HISTORY)
POLICY = {k:pin(ROOT / k) for k in (PROFILE, HELPER, "scripts/paypal_merge_preflight.py")}


def guard():
    files = {str(p.relative_to(PREVIOUS)):pin(p) for p in PREVIOUS.rglob("*") if p.is_file()}
    require(files == CONTROL["replay"] and pin(PRIOR) == CONTROL["profile"], "previous replay drift")
    require(all(pin(ROOT / k) == h for k,h in POLICY.items()), "active policy drift")


@contextmanager
def historical():
    """Give the unmodified preceding replay its own pinned rule file, with all other inputs live."""
    guard()
    with tempfile.TemporaryDirectory() as tmp:
        view = Path(tmp)
        for name in ("scripts", "raw", "tests", "CLAUDE.md"):
            (view / name).symlink_to(ROOT / name)
        # The shared chronological log has newer unrelated entries. Verify the
        # original suffix only under the exact P02 installed digest.
        (view / "wiki").mkdir()
        for entry in (ROOT / "wiki").iterdir():
            if entry.name != "log.md":
                (view / "wiki" / entry.name).symlink_to(entry)
        log = (ROOT / "wiki/log.md").read_bytes()
        marker = b"## [2026-12-27] ingest | PayPal developer portal P02\n"
        require(log.startswith(b"# Wiki Log\n") and log.count(marker) == 1, "missing P02 log")
        restored = b"# Wiki Log\n\n" + log[log.index(marker):]
        require(sha256(restored).hexdigest() == read(PREVIOUS / "control/pins.json")["installed"]["wiki/log.md"],
                "changed historical log")
        (view / "wiki/log.md").write_bytes(restored)
        prior = view / PREVIOUS.relative_to(ROOT)
        prior.mkdir(parents=True)
        (view / CAMPAIGN.relative_to(ROOT)).symlink_to(CAMPAIGN)
        for path in read(PREVIOUS / "control/pins.json")["controls"]:
            if path.startswith("rules/"):
                (view / path).parent.mkdir(parents=True, exist_ok=True)
                (view / path).symlink_to(PRIOR if path == PROFILE else ROOT / path)
        (prior / "control").symlink_to(PREVIOUS / "control")
        script = prior / "replay.py"
        script.write_bytes((PREVIOUS / script.name).read_bytes())
        spec = importlib.util.spec_from_file_location("saved_p02_preflight", script)
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
        files, inputs = old.run()
        for name, value in files.items():
            require(encode(value) == (PREVIOUS / name).read_text(), "historical drift " + name)
        yield old, files, inputs
        old.guard()
    guard()


def diff(a, b, n):
    return "".join(unified_diff(a.splitlines(True), b.splitlines(True), n=n))


def framing(old, data, i, n, order):
    """Rebuild the original non-evidence text from pinned metadata and the contributions."""
    intro = CONTROL["intro"].replace("<ROLE>", (ROOT / "rules/ingest-roles.md").read_text())
    rows, scans, changes = {}, {}, {}
    topics = {k:data.body(i,k) for k in order["concepts"]}
    docs = {k:data.body(i,k) for k in order["sources"]}
    by_position = {p:k for k,positions in old.PLAN["groups"].items() for p in positions}
    approved = read(CAMPAIGN / "jobs.json")["approved"]
    index = data.body(i,"wiki/paypal-index.md").splitlines()
    for pos in order["jobs"]:
        job = old.JOBS[pos-1]
        path = job["source_target"]
        parent = (ROOT / approved[job["job_id"]]["receipt"]).parent
        approved_text = (parent / "candidate.md").read_text()
        if docs[path] != approved_text:
            changes[path] = diff(approved_text, docs[path], 2)
        line, = [s for s in index if s.startswith("- [[" + Path(path).stem + "]]")]
        rows[pos] = dict(url=job["canonical_url"], source=path, raw=job["raw_path"],
                         prior=job["previous_path"], caption=line, concept=by_position[pos])
        scan = CAMPAIGN / f"conflict-scan/{pos:02}.json"
        rec = read(scan)
        scans[pos] = dict(approval=rec["approval"], passages=pin(scan), candidate=rec["candidate"],
                          caption=rec["caption"], caveat=rec["reason"])
    delta = diff(data.old.get(n,""), topics[n], 3)
    require(digest(encode(rows)) == order["rows_sha256"] and digest(delta) == order["delta_sha256"]
            and digest(encode(scans)) == order["scans"], "framing " + n)
    context = ("\nCandidate concept page and materially linked concepts\n"
               + "".join("\n"+p+"\n"+s for p,s in topics.items()) + "\nProposed concept change\n" + delta
               + "\nSources with current captions and context. The same row is used in the provider index, company and primary concept.\n"
               + encode(rows) + "\nFull assembled sources and any factual edits since approval\n"
               + "".join("\n"+p+"\n"+s for p,s in docs.items())
               + "\nApproved to assembled differences\n" + encode(changes)
               + "\nEvidence and prior guides. Links alone have no factual authority. Dates and versions remain separate.\n")
    tail = ("\nRecurring scope checks across captions, draft bodies and full captures. Matches are questions and do not establish compatibility. Review unflagged claims too.\n"
            + encode(CONTROL["subjects"]) + encode(scans))
    return intro + encode(order) + context, tail


def separate(path, body):
    if path.startswith("raw/"):
        body = "\n".join(f"{i}\t{line}" for i,line in enumerate(body.splitlines(),1))
    return "\n" + path + "\n" + body + "\n"


def inventory(old):
    return {j["canonical_url"]:(Capture(j["canonical_url"],j["previous_path"],j["previous_sha256"]),
                                Capture(j["canonical_url"],j["raw_path"],j["raw_sha256"]))
            for j in old.JOBS}


def supplement(old, comparisons, prep, missing, texts, policy):
    return "\n" + old.compact(dict(policy=policy, comparisons=comparisons, citations=prep["citations"],
                                   attachments=texts, hashes=missing))


def material(old, files, inputs):
    stages, data, comparisons, packets = inputs
    orders = []
    for i,stage in enumerate(stages):
        group = {}
        for n in old.admitted(stages,i):
            f,o,_,call = stage[n]
            left, right = framing(old,data,i,n,o)
            base = {k:data.body(i,k) for k in o["related"]}
            rendered = "".join(separate(k,v) for k,v in base.items())
            original = left + rendered + right
            require(digest(original) == call["prompt_sha256"] and size(original) == call["bytes"], f)
            previous = files["preparation.json"][i]["orders"][n]
            missing = previous["attachments"]
            extras = {k:data.body(i,k) for k in sorted(missing)}
            require(not set(extras).intersection(base), "duplicate attachment")
            flags = [x for k in sorted(o["concepts"]) for x in comparisons[i][k]]
            prep = packets[i][n]
            appendix = supplement(old,flags,prep,missing,extras,old.POLICY)
            require(digest(appendix) == previous["appendix_sha256"] and size(appendix) == previous["appendix_bytes"], n)
            group[n] = dict(previous=previous, base=base, extras=extras, flags=flags, prep=prep,
                            left=left, right=right, original=digest(original), raw_order=o["related"])
        orders.append(group)
    return orders


def representation(old, order, pairs, merge):
    base, extras, prior = order["base"], order["extras"], order["previous"]
    required = order["raw_order"] | prior["attachments"]
    bodies = base | extras
    require({k:digest(v) for k,v in bodies.items()} == required, "changed input")
    shared, consumed, savings = {}, set(), []
    if merge:
        for a,b in pairs.inventory.values():
            if a.path not in bodies or b.path not in bodies:
                continue
            require(a.path not in consumed and b.path not in consumed, "ambiguous identity")
            display = pairs.render(a,b,bodies[a.path],bodies[b.path])
            if display is None:
                continue
            # Compare exact UTF-8 cost of existing numbered files or escaped extra bodies.
            paths = (a.path,b.path)
            old_size = sum(size(separate(k,base[k])) if k in base
                           else size(old.compact({k:extras[k]}))-2 for k in paths)
            if size(display) >= old_size:
                continue
            shared[a.path] = shared[b.path] = (a.path,display)
            consumed.update(paths)
            savings.append(a.path)
    shown, text, separate_extras = set(), [], {}
    for k,v in bodies.items():
        if k in shared:
            key, display = shared[k]
            if key not in shown:
                shown.add(key)
                text.append(display)
        elif k in base:
            text.append(separate(k,v))
        else:
            separate_extras[k] = v
    require(shown == set(savings) and set(bodies) == consumed | set(separate_extras) | set(base), "coverage")
    extra = supplement(old,order["flags"],order["prep"],prior["attachments"],separate_extras,
                       POLICY if merge else old.POLICY)
    prompt = order["left"] + "".join(text) + order["right"] + extra
    baseline = prior["original_bytes"] + prior["appendix_bytes"]
    if not merge:
        require(size(prompt) == baseline and digest(extra) == prior["appendix_sha256"], "unpaired order")
    return dict(bytes=size(prompt), prompt_sha256=digest(prompt), previous_bytes=baseline,
                paired=savings, input_files=len(required), inventory=fingerprint(required),
                attachments=len(prior["attachments"]), citations=prior["citation_edges"],
                comparisons=prior["comparisons"], original=order["original"])


def render(old, orders, merge=True):
    pairs = EvidencePairs(POLICY, inventory(old))
    passes = [{n:representation(old,obj,pairs,merge) for n,obj in stage.items()} for stage in orders]
    return passes, dict(rendered_pairs=len(pairs.cache), cache_hits=pairs.hits,
                        packed_occurrences=sum(len(r["paired"]) for m in passes for r in m.values()),
                        unique_packed=len({p for m in passes for r in m.values() for p in r["paired"]}))


def events(old, i):
    start = [e["time"] for e in old.EVENTS if e["op"] in ("merge_start","merge_correction_start")][i]
    end = [e["time"] for e in old.EVENTS if e["op"] in ("merge_end","merge_correction_end")][i]
    return start, end, [e for e in old.EVENTS if start <= e["time"] <= end]


def notifications(old, stages, i):
    """Read each validated decision in event order. No later answers or fixes select the work."""
    start, end, log = events(old,i)
    notes = {}
    for e in log:
        if e["op"] != "merge_decision":
            continue
        n = e["job"]
        f,o,a,c = stages[i][n]
        require(n not in notes and e["order"] == str(f.relative_to(old.LIVE)) and
                e["verdict"] == a["verdict"], "decision")
        release, = [v["time"] for v in log if v["op"] == "release" and v["order"] == e["order"]]
        at = e["time"]
        if a["required_changes"]:
            done, = [v for v in log if v["op"] == "proposal_end" and v["job"] == n]
            require(done["items"] == len(a["required_changes"]) and done["time"] >= at, "recording")
            at = done["time"]
        require(release <= e["time"] <= at <= end, n)
        tickets = []
        for j,request in enumerate(a["required_changes"],1):
            path = CAMPAIGN / "proposals" / f"{old.short(n)}-{f.name}-{j}.json"
            p = read(path)
            require(p["reported"] == e["time"] and p["request"] == request and
                    p["review"]["sha256"] == pin(f/"answer.json") and
                    p["order_pin"] == pin(f/"input.json") and p["rules"] == o["rules"] and
                    p["contributor_pins"] == o["receipts"] and p["claim_evidence"] == o["related"],path)
            tickets.append((path.name,p))
        notes[n] = dict(recorded=at-start, lag=at-release, tickets=tickets,
                        order_pin=pin(f/"input.json"), verdict=a["verdict"])
    require(set(notes) == set(old.admitted(stages,i)), "omitted group")
    return notes


def prepare(old, stages, data, i, notes):
    # Include the carried approvals in the barrier after historical validation.
    stage = stages[i]
    keys = {n:pin(f/"input.json") for n,(f,o,a,c) in stage.items()}
    queue = CorrectionQueue(keys)
    receipts, metadata, files = {}, {}, {}
    readers = defaultdict(set)
    for n,(f,o,a,c) in stage.items():
        for k in o["sources"].keys() | o["concepts"].keys():
            readers[k].add(n)
        if n not in notes:
            require(i and stages[i-1][n][0] == f and a["verdict"] == "approved", n)
            queue.receive(n, keys[n], a["verdict"], [])
            receipts[n] = fingerprint([])
    for n,event in notes.items():
        f,o,a,c = stage[n]
        supplied = o["related"] | o["sources"] | o["concepts"]
        rows = []
        for name,p in event["tickets"]:
            target = p["request"]["target"]
            links = readers[target] | {k for row in p["affected"].values() for k in row["dependents"]}
            entry = correction(p,data.body(i,target),supplied,links)
            # Resolve passages from the reporting order alone. Supplemental gaps stay open.
            entry["passages"] = old.evidence_lines(p["request"],o,{},data)
            require(n in links and entry["report"] not in files, "reader or report")
            files[entry["report"]] = name
            metadata[name] = dict(body=entry["baseline"], target=target, group=n, missing=entry["missing"],
                                  private_edit=entry["edit"], work_sha256=fingerprint(entry),
                                  passages=entry["passages"],
                                  readers=entry["readers"], ready_s=round(event["recorded"],6))
            rows.append(entry)
        require(len(rows) == len(a["required_changes"]), "missing entry")
        queue.receive(n, event["order_pin"], event["verdict"], rows)
        receipts[n] = fingerprint(rows)
    work = queue.reconcile(keys,data.trusted[i],receipts)
    for line in work.values():
        line["reports"] = [files[k] for k in line["reports"]]
    return dict(reports=metadata,pages=work)


def coverage(old, files, inputs, prepared, paired, unpaired):
    stages,data,comparisons,packets = inputs
    cases = files["report-checks.json"]
    index = {r["proposal"]:r for r in cases}
    require(len(index) == 48 and len(index) == sum(len(x["reports"]) for x in prepared), "reports")
    for i,batch in enumerate(paired):
        for n,order in batch.items():
            for field in ("input_files","inventory","attachments","citations","comparisons","original"):
                require(order[field] == unpaired[i][n][field], field)
        pending = prepared[i]
        for name,entry in pending["reports"].items():
            r = index[name]
            target,group = entry["target"], entry["group"]
            require(r["pass_number"] == i+1 and r["before"] == entry["body"] and
                    r["target"] == target and r["consumer"] == group and r["cited_passages"] == entry["passages"] and
                    name in pending["pages"][target]["reports"] and
                    set(r["approved_by"]) <= set(entry["readers"]), name)
            o = stages[i][group][1]
            present = o["related"] | files["preparation.json"][i]["orders"][group]["attachments"]
            for anchor in r["cited_passages"]:
                path = anchor["path"]
                require(present[path] == data.trusted[i][path], path)
            if "required" in r["control"]:
                required = r["control"]["required"]
                require(all(present[k] == data.trusted[i][k] for k in required), name)
            entry["case"] = r["report"]
            entry["method"] = r["method"]
    require(Counter(r["method"] for r in cases) == files["results.json"]["coverage"], "coverage")
    require([len(x["reports"]) for x in prepared] == [38,9,1,0], "pass counts")



def reschedule(old, orders, packed, skip):
    """Use the recorded per-group service durations, admission gaps and the actual eight slots."""
    phases = []
    observations = []
    for i,batch in enumerate(orders):
        control = {n:item["previous"] for n,item in batch.items()}
        observation = old.observed(i,control)
        observations.append(observation)
        # The saved scheduler accepts a signed change from the live size. Check
        # every ranking separately with the exact new bytes and prompt hash.
        sizes = {n:dict(appendix_bytes=v["bytes"]-control[n]["original_bytes"],
                        appendix_sha256=v["prompt_sha256"]) for n,v in packed[i].items()}
        ignored = skip if i == 2 else set()
        p = old.schedule(observation,sizes,ignored,True,False)
        ready = {n:ReviewOrder(n,observation[0][n].first_position,v["bytes"],v["prompt_sha256"])
                 for n,v in packed[i].items() if n not in ignored}
        for order in p["orders"]:
            expected = next_review(ready.values())
            require((order["target"],order["bytes"]) == (expected.target,expected.byte_count), "priority")
            ready.pop(expected.target)
        require(not ready,"unserved review")
        phases.append(p)
    return phases, observations


def windows(old, i, phase, obs, notices):
    """Exclude dispatch, cleanup and proposal recording from time available to the single writer."""
    start,end,_ = events(old,i)
    following = events(old,i+1)[0]
    settled, = [e["time"] for e in old.EVENTS if e["op"] == "reconciled" and end < e["time"] < following]
    require(settled > end, "invalid barrier")
    visible, protected, running = {}, [], []
    for rank,entry in enumerate(phase["orders"]):
        n = entry["target"]
        a,b = entry["start_s"],entry["end_s"]
        visible[n] = b + notices[n]["lag"]
        protected.extend([(a-obs[2][rank],a),(b,visible[n])])
        running.append((a,b))
    # Merge actual occupied intervals first. No overlap credit for a time
    # when all reviewers were inactive, even if the coordinator was free.
    free = []
    for a,b in running:
        if free and a <= free[-1][1]:
            free[-1] = (free[-1][0],max(free[-1][1],b))
        else:
            free.append((a,b))
    for a,b in protected:
        free = [(x,y) for l,r in free for x,y in ((l,min(a,r)),(max(b,l),r)) if y>x]
    return visible,free,settled-end,following-end


def overlap(old, i, phase, observation, notes, batch, fraction):
    """A declared sensitivity, never an attribution of the entire recorded interval."""
    arrival, free, reconcile, gap = windows(old,i,phase,observation,notes)
    pages = batch["pages"]
    work = reconcile * fraction / len(pages)
    queue = []
    seen = set()
    for n in sorted(arrival,key=lambda name:(arrival[name],name)):
        for name,p in notes[n]["tickets"]:
            target = p["request"]["target"]
            if target in seen:
                continue
            seen.add(target)
            if batch["reports"][name]["missing"]:
                continue
            # A later reporter is unknown at enqueue time. Charge work performed
            # on the first proposal, then discard the credit at reconciliation.
            queue.append((arrival[n],target))
    require(seen == set(pages), "unreported work")
    cursor = saved = lost = 0.
    timeline = []
    for release,target in queue:
        remaining = work
        begins = None
        for start,stop in free:
            left = max(cursor,release,start)
            if remaining <= 0 or left >= stop:
                continue
            used = min(remaining,stop-left)
            if begins is None:
                begins = left
            cursor = left + used
            remaining -= used
        processed = work-remaining
        # No credit for partial units or for two reviewers raising the same page.
        credit = processed if not pages[target]["needs_rebuild"] and remaining < 1e-8 else 0.
        saved += credit
        lost += processed-credit
        timeline.append(dict(target=target,arrival_s=round(release,4),
                             start_s=round(begins,4) if begins is not None else None,
                             spent_s=round(processed,4),credit_s=round(credit,4)))
    require(saved+lost <= sum(b-a for a,b in free)+1e-6 and saved <= reconcile+1e-6, "double count")
    return dict(gap_s=round(gap,5),until_reconciliation_s=round(reconcile,5),
                reserved_after_reconciliation_s=round(gap-reconcile,5),saved_s=round(saved,5),
                discarded_s=round(lost,5),work=timeline)


def estimate(old, base, phases, inputs, notes, prepared, fraction):
    overlaps = [overlap(old,i,phases[i],inputs[i],notes[i],prepared[i],fraction) for i in range(3)]
    shift = sum(p["elapsed_s"]-p["observed_s"] for p in phases)
    saving = sum(r["saved_s"] for r in overlaps)
    idle = sum(p["no_role_s"] for p in phases) - base["in_pass_no_role_s"]
    through = base["through_install_s"]+shift-saving
    return dict(movable_fraction=fraction,overlap=overlaps,overlap_s=round(saving,3),
                scheduling_change_s=round(shift,3),through_install_s=round(through,3),
                total_s=round(base["total_s"]+shift-saving,3),
                inputs_per_install_min=round(60*len(old.JOBS)/through,4),
                before_install_no_role_s=round(base["before_install_no_role_s"]+idle-saving,3),
                merge_no_role_s=round(base["merge_no_role_s"]+idle-saving,3),
                overall_no_role_s=round(base["overall_no_role_s"]+idle-saving,3),
                merge_through_install_s=round(base["merge_through_install_s"]+shift-saving,3),
                merge_slot_s=round(sum(p["slot_s"] for p in phases),3),
                prompt_bytes=sum(r["bytes"] for p in phases for r in p["orders"]),
                reviews=sum(len(p["orders"]) for p in phases))



def challenge(old, data):
    """One missing line and one changed payload per dated pair, including full-copy fallbacks."""
    pairs = EvidencePairs(POLICY,inventory(old))
    failures = Counter()
    for a,b in pairs.inventory.values():
        left,right = data.text[a.path],data.text[b.path]
        pairs.render(a,b,left,right)
        key, = [k for k in pairs.cache if k[1:] == (a,b)]
        rows = pairs.cache[key]
        require(rows is not None and unpack(rows) == (left,right), a.path)
        for label,invalid in (("missing",rows.split("\n",1)[1]),("changed",rows.replace("\n","!\n",1))):
            pairs.cache[key] = invalid
            try:
                pairs.render(a,b,left,right)
            except ValueError:
                failures[label] += 1
            else:
                raise ValueError("corrupt pair accepted " + a.path)
        pairs.cache[key] = rows
    require(failures == {"missing":48,"changed":48},"cache controls")
    return failures


def timing(old, orders, inputs, notices):
    """Matched coordinator preparation on the same warm data. No historical service rates inferred."""
    stages,data,comparisons,packets = inputs
    def measure(updated):
        start = time.perf_counter_ns()
        for i,batch in enumerate(orders):
            for n in batch:
                o = stages[i][n][1]
                for block in ("sources","concepts","related"):
                    for k,h in o[block].items():
                        require(digest(data.body(i,k)) == h,k)
                require(data.compare(n,o,i) == comparisons[i][n],n)
                if i:
                    edges,extra = data.expand(i,n,o)
                    require(edges == packets[i][n]["citations"] and
                            {p:digest(t) for p,t in extra.items()} == packets[i][n]["added"],n)
        render(old,orders,updated)
        mid = time.perf_counter_ns()
        if updated:
            for i,notes in enumerate(notices):
                prepare(old,stages,data,i,notes)
        end = time.perf_counter_ns()
        return (mid-start)/1e6,(end-mid)/1e6,(end-start)/1e6

    samples = defaultdict(list)
    for j in range(7):
        for updated in ((False,True) if j%2==0 else (True,False)):
            inputs_ms,board_ms,total_ms = measure(updated)
            samples["updated" if updated else "previous"].append(round(total_ms,3))
            if updated:
                samples["paired_with_common_checks"].append(round(inputs_ms,3))
                samples["correction_work"].append(round(board_ms,3))
    medians = {k:statistics.median(v) for k,v in samples.items()}
    return dict(samples_ms=samples,medians_ms=medians,
                incremental_ms=round(medians["updated"]-medians["previous"],3),
                scope="Seven alternating runs per variant. All 31 packets, warm input bodies. "
                      "Includes input verification, refreshed comparisons, references and complete serialization. "
                      "Revised runs also align, reconstruct, hash and prepare findings. Excludes inference and final edits.")


def run(record):
    start = time.perf_counter()
    with historical() as (old,files,inputs):
        stages,data,comparisons,packets = inputs
        previous = files["results.json"]
        orders = material(old,files,inputs)
        packed,stats = render(old,orders)
        plain,_ = render(old,orders,False)
        notices = [notifications(old,stages,i) for i in range(4)]
        prepared = [prepare(old,stages,data,i,notes) for i,notes in enumerate(notices)]
        coverage(old,files,inputs,prepared,packed,plain)
        problems = challenge(old,data)
        control = previous["scenarios"]
        forecasts = {}
        timelines = {}
        for label,source,omit,fractions in (
                ("earlier_only",plain,{},(0,.5)),
                ("combined",packed,{},(0,.25,.5,.75)),
                ("three_earlier_approvals",packed,previous["possible_earlier_clearance"],(.5,))):
            phases,obs = reschedule(old,orders,source,omit)
            timelines[label] = phases
            for share in fractions:
                key = f"{label}_{int(100*share)}"
                forecasts[key] = estimate(old,control["historical"],phases,obs,notices,prepared,share)
        baseline = forecasts["earlier_only_0"]
        require(all(control["full"][k] == baseline[k] for k in
                    ("through_install_s","prompt_bytes","reviews","merge_slot_s","before_install_no_role_s")),
                "prior replay scheduling drift")
        require(forecasts["combined_0"]["prompt_bytes"] < baseline["prompt_bytes"] and
                forecasts["combined_50"]["reviews"] == 31 and
                forecasts["combined_50"]["merge_slot_s"] == control["historical"]["merge_slot_s"],
                "reduced coverage")
        require(stats["rendered_pairs"] == len(old.JOBS) and
                sum(len(p["reports"]) for p in prepared) == 48,"coverage")
        detail = {"corrections.json":prepared,"orders.json":packed,"schedule.json":timelines}
        summary = dict(policy=POLICY,bindings={p.name:pin(p) for p in (
                           HERE / "replay.py",HISTORY,PRIOR,ROOT / "tests/test_paypal_review_preparation.py")},
                       archived_files=previous["control_files"],archived_tree=previous["control"],
                       inputs_sha256={k:digest(encode(v)) for k,v in detail.items()},
                       saved=previous["historical"],reports=previous["reports"],coverage=previous["coverage"],
                       edit_reversions=previous["edit_reversions"],rejected_inputs=previous["rejected_inputs"],
                       cited_ranges=sum(len(r["passages"]) for p in prepared for r in p["reports"].values()),
                       pair_coverage=stats,corrupt_pairs_rejected=problems,
                       baselines={k:{key:v for key,v in control[k].items() if key!="passes"}
                                  for k in ("historical","full","earlier_clearance")},
                       scenarios=forecasts,
                       model="Recorded durations per group, re-ranked exact prompt lengths, eight review slots. "
                             "Assume 0, 25, 50 or 75 percent of the time to recorded reconciliation can be split "
                             "equally across affected pages. Single coordinator. Only completed, uncontested work "
                             "before the last review release saves time. No assumed latency benefit per byte.")
        out = {"results.json":summary,**detail}
        elapsed = time.perf_counter() - start
        if record:
            out["local.json"] = timing(old,orders,inputs,notices)
            out["local.json"]["offline_verification_s"] = round(elapsed,3)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record",action="store_true",help="regenerate this replay's artifacts and timings")
    args = parser.parse_args()
    files = run(args.record)
    for name,obj in files.items():
        path = HERE / name
        if args.record:
            path.write_text(encode(obj))
        else:
            require(path.read_text() == encode(obj),"drift in "+name)
    v = files["results.json"]
    print("Verified 31 orders, 48 reports, 96 saved assisted answers and 63 P02 hashes.")
    print("Coverage",dict(v["coverage"]),v["pair_coverage"])
    for k,s in v["scenarios"].items():
        print(k, s["through_install_s"],"seconds through installation,",
              s["before_install_no_role_s"],"seconds without calls,",s["prompt_bytes"],"bytes")


if __name__ == "__main__":
    main()
