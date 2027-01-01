"""Read the pinned S59 receipts and reproduce every reviewed topic in memory."""
import difflib
import gzip
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from capture import CONTROL, HERE, ROOT, check, digest, encoded, read, sha

sys.path.insert(0, str(ROOT / "scripts"))
from stripe_decision_review import Evidence  # noqa: E402


def pin(value):
    return sha(encoded(value) + b"\n")


def reconstruct(before, change):
    """Require a byte-identical baseline, patch context and candidate."""
    check(sha(before.encode()) == change["before"], "topic baseline")
    original = before.splitlines()
    result = []
    pos = 0
    for line in change["patch"].splitlines()[2:]:
        if line.startswith("@@ "):
            header = re.fullmatch(r"@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@", line)
            check(header, line)
            start = max(0, int(header[1]) - 1)
            check(pos <= start <= len(original), "invalid hunk")
            result.extend(original[pos:start])
            pos = start
            check(len(result) == int(header[2]) - 1, "output offset")
        else:
            check(line and line[0] in " +-", "invalid diff")
            if line[0] != "+":
                check(pos < len(original) and original[pos] == line[1:], "context drift")
                pos += 1
            if line[0] != "-":
                result.append(line[1:])
    result.extend(original[pos:])
    for end in ("\n", ""):
        candidate = "\n".join(result) + end
        if sha(candidate.encode()) == change["after"]:
            delta = difflib.unified_diff(original, result, lineterm="", n=5)
            check("\n".join(delta) == change["patch"], "patch mismatch")
            return candidate
    raise ValueError("unverified topic revision")


def archived_files():
    pins = read(HERE / "control.json")
    actual = {str(p.relative_to(CONTROL)): digest(p) for p in CONTROL.rglob("*") if p.is_file()}
    check(actual == pins["inputs"] and len(actual) == 235, "control set changed")
    check(digest(HERE / "snapshot.json.gz") == pins["snapshot_sha256"], "snapshot drift")
    order = gzip.decompress((HERE / "stripe-before.md.gz").read_bytes())
    rules = read(CONTROL / "manifest.json")["rules"]
    check(sha(order) == pins["original_order"] == rules["rules/psp/stripe.md"], "original rules")
    return pins


class Corpus:
    def __init__(self):
        self.pins = archived_files()
        self.manifest = read(CONTROL / "manifest.json")
        self.plan = read(CONTROL / "close-plan.json")
        self.jobs = {j["id"]: j for j in self.manifest["jobs"]}
        self.archive = {k: read(CONTROL / "reviews" / (k + ".json")) for k in self.jobs}
        self.base = json.loads(gzip.decompress((HERE / "snapshot.json.gz").read_bytes()))
        self.events = [json.loads(line) for line in (CONTROL / "events.jsonl").read_text().splitlines()]
        self.groups = defaultdict(list)
        self.answers = {}
        self.docs = {}
        self.pages = {name: page for name, page in self.base.items() if not name.startswith("wiki/concepts/")}
        self.packets = {}
        check(len(self.jobs) == len(self.manifest["jobs"]) == 100, "S59 selection")
        check(digest(CONTROL.parent / "selection.csv") == self.manifest["selection_sha256"], "selection")
        check(digest(CONTROL.parent / "authorization.json") == self.manifest["authorization_sha256"], "scope")
        for k, job in self.jobs.items():
            self.groups[job["concept_path"]].append(k)
        for cp, members in self.groups.items():
            leader = members[0]
            for name, pkt in self.archive[leader].items():
                match = re.fullmatch(r"merge/(\d+)/packet\.json", name)
                if match:
                    check(list(pkt["contributors"]) == members, "unordered owners " + leader)
                    check(cp in pkt["changes"], cp)
                    self.packets[f"{leader}/{match[1]}"] = pkt
        check(len(self.packets) == 37 and len(self.groups) == 32, "incomplete review chains")

    def sources(self):
        audit = ["# S59 · answer and route audit", "",
                 "These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.", ""]
        check(not read(CONTROL / "scope.json")["unchanged_drafts"], "fresh S59 control")
        approval = {x["id"]: x for x in read(CONTROL / "approvals.json")}
        provenance = read(CONTROL / "provenance.json")
        sample = set(self.manifest["audit_job_ids"])
        check(len(sample) == 3 and len(approval) == 100, "audit/approval count")
        for k, job in self.jobs.items():
            record, result = self.archive[k], approval[k]
            a = record["source/approved.json"]
            n, body, receipt = a["attempt"], a["body"], a["receipt"]
            loc = f"source/{n}/"
            raw_file, src, cp = job["raw_path"], job["source_target"], job["concept_path"]
            for name, field in (("raw_path", "raw_sha256"), ("prior_raw", "prior_sha256"), ("diff_path", "diff_sha256")):
                check(digest(ROOT / job[name]) == job[field], f"{k} {name} drift")
            submitted = record[loc + "input.json"]
            check(all(submitted[field] == job[field] for field in
                      ("job_id", "source_target", "canonical_url", "raw_path", "raw_sha256", "concept")), k)
            check(submitted["source_baseline"] == a["baseline"] == self.plan[src]["before"] == job["source_sha256"]
                  and submitted["concept_baseline"] == (self.plan[cp]["before"] or sha(b""))
                  and self.plan[cp]["before"] == self.manifest["baselines"][cp], k)
            review = record[loc + "reviewer/answer.json"]
            worker_call, review_call = (record[loc + role + "/call.json"] for role in ("worker", "reviewer"))
            check(worker_call["thread_sha256"] != review_call["thread_sha256"], k + " independence")
            check(body == record[loc + "worker/answer.json"] and review == a["review"], k)
            check(pin(body) == worker_call["answer"] == result["worker"] == a["worker_sha256"], k)
            check(pin(review) == review_call["answer"] == result["review"] == a["review_sha256"], k)
            check(receipt == record[loc + "receipt.json"] and pin(receipt) == provenance[k]["receipt_sha256"], k)
            check(not record[loc + "validation.json"] and review["verdict"] == "approved"
                  and review["review_scope"] == "full" and not review["required_changes"]
                  and review["job_id"] == k == receipt["job_id"] and review["attempt"] == n == result["attempt"]
                  and result["answers"] == "2/2" and receipt["raw_sha256"] == job["raw_sha256"]
                  and receipt["raw_path"] == raw_file and len(job["questions"]) == len(body["answers"]) == 2, k)
            source = receipt["source_page"]
            chapter = source.split("\n---\n", 1)[1].strip().split("\n## ", 1)[0]
            check(sha(source.encode()) == self.plan[src]["after"] == provenance[k]["installed_source"]
                  and sha(chapter.encode()) == provenance[k]["chapter_sha256"], k)
            self.pages[src] = source
            raw = (ROOT / raw_file).read_text()
            self.docs[k] = Evidence(k, job["canonical_url"], raw_file, job["raw_sha256"], raw, src, chapter)
            lines = raw.splitlines()
            check(3 <= len(body["quotes"]) <= 5 and
                  [{"text": x["text"], "location": f'L{x["line"]}'} for x in body["quotes"]] == receipt["quotes"], k)
            for quote in body["quotes"]:
                check(1 <= quote["line"] <= len(lines) and quote["text"].strip()
                      and quote["text"] in lines[quote["line"]-1], k + " quotation")
            ar = record.get("route-audit/approved.json")
            check(bool(ar) == (k in sample), k + " sample selection")
            if ar:
                prefix = f'route-audit/{ar["attempt"]}/'
                check(pin(a) == ar["approval"] and pin(record[prefix + "route.json"]) == ar["route"]
                      and ar["result"] == record[prefix + "auditor/answer.json"]
                      and ar["result"]["verdict"] == "pass" and len(ar["result"]["checks"]) == 2
                      and not ar["result"]["changes"], k + " audit")
            audit.extend([f'## {k} · {job["title"]}', "",
                          f"Route through `wiki/index.md` → `wiki/stripe-index.md` → `{cp}` → `{src}` → `{raw_file}`.", ""])
            for i, (question, answer) in enumerate(zip(job["questions"], body["answers"]), 1):
                check(question.strip() and answer.strip(), k + " empty pair")
                grade = ("PASS · " + ar["result"]["checks"][i-1].strip() if ar
                         else "Approved in the independent source review.")
                audit.extend(["**" + question + "**", "", answer.strip(), "", grade, ""])
                self.answers[f"{k}/{i}"] = dict(question=sha(question.encode()), answer=sha(answer.encode()),
                                              review=pin(review), sampled=bool(ar), result="pass")
        check(len(self.answers) == 200 and "\n".join(audit).rstrip() + "\n" ==
              (CONTROL / "answers.md").read_text(), "question, answer or routing text changed")
        self.calls()

    def calls(self):
        sessions = {e["session"]: e for e in self.events if e["op"] == "result"}
        seen, packets, calls = set(), {}, {}
        for k, record in self.archive.items():
            for name, call in record.items():
                if name.startswith("merge/") and name.endswith("/packet.json"):
                    packets[k + "/" + name] = call["packet_sha256"]
                if not name.endswith("/call.json"):
                    continue
                calls[k + "/" + name] = pin(call)
                sid = call["thread_sha256"]
                check(sid not in seen and call["job"] == k and sid in sessions, k + " session")
                seen.add(sid)
                check(pin(record[name.removesuffix("call.json") + "answer.json"]) == call["answer"], name)
                check(all(sessions[sid][key] == call[key] for key in
                          ("prompt", "answer", "phase", "role", "attempt", "transport", "job")), name)
        check(len(seen) == len(sessions) == self.pins["verified_prompts"] == 303, "session coverage")
        check(len(packets) == self.pins["verified_packets"] == 37, "incomplete retained packets")
        for index, field in ((calls, "prompt_records"), (packets, "original_packets")):
            check(sha(encoded(dict(sorted(index.items())))) == self.pins[field], field)

    def contribution(self, k, stamp):
        # S2747 and S2748 changed during combined review. Select by receipt pin only.
        choices = [v for name,v in self.archive[k].items() if name in
                   ("source/approved.json", "source/before-merge-approval.json") and pin(v) == stamp]
        check(len(choices) == 1, k + " version")
        a = choices[0]
        src = self.archive[k]
        p = f"source/{a['attempt']}/"
        check(src[p+"worker/answer.json"] == a["body"] and src[p+"receipt.json"] == a["receipt"]
              and src[p+"reviewer/answer.json"] == a["review"] and a["review"]["verdict"] == "approved"
              and not a["review"]["required_changes"] and a["review"]["review_scope"] == "full", k)
        return a

    def versions(self):
        """Rebuild from baseline + patch only. Never inspect merge grades here."""
        for key, pkt in self.packets.items():
            group = {}
            for k, approval in pkt["contributors"].items():
                a = self.contribution(k, approval)
                check(pin(a) == approval and self.docs[k].source in pkt["outputs"], key)
                check(sha(a["receipt"]["source_page"].encode()) == pkt["outputs"][self.docs[k].source], key)
            for path, change in pkt["changes"].items():
                group[path] = reconstruct(self.base[path], change)
                check(change["after"] == pkt["outputs"][path] and change["before"] == (self.plan[path]["before"] or sha(b"")), path)
                for k in pkt["contributors"]:
                    receipt = self.contribution(k, pkt["contributors"][k])["receipt"]
                    for row in receipt["suggestions"]["concepts"]:
                        if row["target_path"] == path and row["update_kind"] == "reciprocal_source_link":
                            check(group[path].count(row["proposed_markdown"]) == 1, key + " reciprocal")
            yield key, group

    def finish(self, versions):
        for cp, members in self.groups.items():
            k = members[0]
            a = self.archive[k]["merge/approved.json"]
            key = f'{k}/{a["attempt"]}'
            pkt = self.packets[key]
            check(a["packet"] == pkt["packet_sha256"] and a["outputs"] == pkt["outputs"]
                  and a["result"]["verdict"] == "approved" and not a["result"]["required_changes"]
                  and a["result"] == self.archive[k][f'merge/{a["attempt"]}/reviewer/answer.json'], key)
            check(not self.pages.keys() & versions[key].keys(), key + " collision")
            self.pages.update(versions[key])
        check(len(self.pages) == 137 and {k: sha(v.encode()) for k, v in self.pages.items()}
              == {k: v["after"] for k, v in self.plan.items()}, "installed outputs")
        for k, j in self.jobs.items():
            page = self.pages[j["source_target"]]
            for rel in ("prior_raw", "raw_path"):
                check(j[rel][4:] in page.split("\n---\n", 1)[0], k)
            check(("[[" + j["raw_path"][:-3] + "|") in page.split("\n## Raw Sources\n", 1)[1], k)
            link = "- [[" + Path(j["source_target"]).stem + "]] — "
            cap = self.archive[k]["source/approved.json"]["body"]["caption"].strip()
            for f in ("wiki/stripe-index.md", "wiki/companies/stripe.md"):
                check(self.pages[f].count(link + cap + "\n") == 1, k + " caption")
        for f, content in self.pages.items():
            if f.startswith("wiki/concepts/"):
                for slug, anchor in re.findall(r"\[\[([^\]|#]+)#(December 29, 2026 · [^\]|]+)", content):
                    dest = "wiki/sources/" + slug + ".md"
                    if dest in self.pages:
                        check(self.pages[dest].count("## " + anchor + "\n") == 1, anchor)
        return dict(source_pairs=len(self.docs), approved_answer_pairs=len(self.answers),
                    audited_answers=sum(a["sampled"] for a in self.answers.values()),
                    quotes=sum(len(r["source/approved.json"]["body"]["quotes"]) for r in self.archive.values()),
                    groups=len(self.groups), revisions=len(versions), installed_hashes=len(self.pages))
