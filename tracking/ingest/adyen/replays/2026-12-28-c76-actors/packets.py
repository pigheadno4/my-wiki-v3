"""Rebuild archived C76 request inputs. Both paths consume the same chronological events."""
from collections import Counter
from pathlib import Path
import re
import time
from adyen_routes import digest, resolve_routes, check_replacements
from adyen_preparation import Scope, Proposal, binding, prepare, encode


class Packets:
    def __init__(self, c, data, events, read, sha):
        self.data = data
        self.triggers = {f.parent.name:Path(read(f)["merge"]).parent.name for f in c.glob("superseded/*/binding.json")}
        self.approvals, self.orders = {}, {}
        self.scopes, self.routes, self.small = {}, {}, {}
        self.timeline = sorted((e for e in events if e["op"] in ("approved", "merge_ready", "reopen")),
                               key=lambda e: e["clock"])
        deps = digest(encode([sha(c / f) for f in ("manifest.json", "heading-pins.json", "destinations.json",
                                                   "historical-scan.json", "evidence.json", "contexts.json")]))
        self.scope_pin = sha(c / "destinations.json")
        for p, owners in data.destinations.items():
            self.scopes[p] = Scope(p, data.bases[p], tuple(owners), sha(c/"authorization.json"), deps)
            self.routes[p] = resolve_routes(p, data.prior[p], data.bases[p],
                                             [data.jobs[k]["source_target"] for k in owners])
            self.small[p] = len(owners) == 1 or sum(data.sizes[k] for k in owners) < 300000
        for e in self.timeline:
            k = e["job"]
            if e["op"] == "approved":
                key = k + "/" + str(e["attempt"])
                f = c / "attempts" / key
                dec = read(c / "decisions" / (k + ".json"))
                if dec["attempt"] != e["attempt"]:
                    dec = read(c / "superseded" / k / "decision.json")
                assert dec["attempt"] == e["attempt"] and dec["receipt_sha256"] == sha(f/"receipt.json")
                self.approvals[key] = (dec, read(f/"receipt.json"), read(f/"reviewer/answer.json"),
                                        read(f/"answers.json"), {x["target_path"]: x for x in data.drafts[key][3]})
            if e["op"] == "merge_ready":
                key = k + "/" + str(e["attempt"])
                f = c / "merge-review" / key
                conf = read(f / "proposal.json")
                assert e["proposal"] == sha(f/"proposal.json")
                self.orders[key] = conf, read(f/"input.json"), read(f/"context.json")["related"]
        assert len(self.approvals) == 106 and len(self.orders) == 37

    def part(self, p, k, key, full):
        dec, rec, rev, pair, edits = self.approvals[key]
        job = self.data.jobs[k]
        return prepare(self.scopes[p], job, dec, self.routes[p][job["source_target"]],
                       rec, rev, pair, edits[p], self.data.pairs[k], complete=full)

    def validate(self, key, conf, packet, order, deps):
        p, keys = order["target"], order["jobs"]
        assert conf["scope"] == self.scope_pin and conf["target"] == p and conf["baseline"] == self.data.bases[p]
        assert conf["attempt"] == order["attempt"] and conf["reason"] == order["reason"]
        assert [x["id"] for x in packet["evidence"]] == keys
        assert digest(encode(packet["evidence"])) == order["evidence"]
        assert packet["complete"] == order["complete"]
        assert digest(packet["supplement"]) == deps["supplement_sha256"]
        assert digest(encode(deps)) == order["dependencies"]
        updates = {self.data.jobs[k]["source_target"]: edit
                   for k, edit in zip(keys, packet["projections"], strict=True)}
        text = check_replacements(self.data.prior[p], self.routes[p], updates)
        # Only at the join use archived coordination decisions for the cross-guide prose.
        if conf["replace"]:
            assert text.count(conf["replace"]) == 1
            text = text.replace(conf["replace"], conf["text"], 1)
        elif conf["text"]:
            section = "## December 27, 2026 guide revisions\n"
            heading = next(h + "\n" for h in ("## Sources", "## Sources and related", "## Related")
                           if "\n" + h + "\n" in text)
            assert text.count(heading) == 1
            text = text.replace(heading, ("" if section in text else section + "\n") +
                                conf["text"] + "\n\n" + heading, 1)
        assert digest(text) == order["output"] and text == self.data.merges[key][4], key

    def run(self, early, verify=True):
        now = time.perf_counter_ns
        costs, counts = {}, Counter()
        waiting = {p: Proposal(sc) for p, sc in self.scopes.items()}
        active, at, results = {}, {}, {}
        for e in self.timeline:
            k = e["job"]
            if e["op"] == "reopen":
                assert k in active
                del active[k]
                if early:
                    t = now()
                    for p in self.data.jobs[k]["dependencies"]:
                        assert waiting[p].discard(k)
                        counts["invalidations"] += 1
                    costs["discard/" + k] = now()-t
                continue
            key = k + "/" + str(e["attempt"])
            if e["op"] == "approved":
                assert k not in active
                active[k], at[k] = key, e["clock"]
                if early:
                    t = now()
                    for p in self.data.jobs[k]["dependencies"]:
                        part = self.part(p, k, key, self.small[p])
                        waiting[p].stage(part)
                        note = waiting[p].preview(self.scopes[p], part.pin)
                        assert note["warnings"] == [self.data.drafts[key][0]["change"]]
                        assert note["row"].endswith(self.data.drafts[key][0]["caption"])
                        counts["built"] += 1
                        counts["before_last"] += int(any(x not in active for x in self.scopes[p].owners))
                    costs["approval/" + key] = now()-t
                continue
            conf, order, deps = self.orders[key]
            p = conf["target"]
            sc = self.scopes[p]
            assert set(sc.owners) <= active.keys()
            t = now()
            current = {x: binding(self.data.jobs[x], self.approvals[active[x]][0],
                                  self.routes[p][self.data.jobs[x]["source_target"]]) for x in sc.owners}
            assert {x: b.receipt for x,b in current.items()} == conf["receipts"] == order["sources"]
            # The original order may ask for additional pairs. Never preselect these from a later reason.
            requested = set(re.findall(r"\badyen-\d+\b", conf["reason"]))
            full = {x for x in sc.owners if self.small[p] or (x in requested and self.data.sizes[x] < 340000)}
            target = waiting[p] if early else Proposal(sc)
            if early:
                for x in full:
                    target.expand(x, self.data.pairs[x])
            else:
                for x in sc.owners:
                    target.stage(self.part(p, x, active[x], x in full))
                    counts["built"] += 1
            packet = target.finish(sc, current, require_complete=full)
            costs["join/" + key] = now()-t
            if verify:
                self.validate(key, conf, packet, order, deps)
            results[key] = dict(owners=len(current), complete=len(full),
                                evidence=digest(encode(packet["evidence"])), supplement=digest(packet["supplement"]),
                                links=digest(encode(packet["projections"])), output=order["output"],
                                first_to_last=round(max(at[x] for x in sc.owners)-min(at[x] for x in sc.owners), 6))
        assert len(results) == 37 and len(active) == 100
        if early:
            assert counts["invalidations"] == 6 and counts["built"] == 110
        return results, dict(counts), costs
