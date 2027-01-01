"""Wall-time reconstruction, separate from the local paired measurements."""
from collections import Counter
import re
from statistics import median
from time import perf_counter
from dataclasses import replace
from evidence import CONTROL, Corpus, read, check, pin, sha
from scan import inputs, guides, source_scan, topic_scan
from score import bind_reports, reports
from stripe_decision_review import related_statements, decision_findings


def previous_checks(c, versions):
    """Repeat the S58-style topic check with the contributor at each revision."""
    total = count = 0
    for key, packet in c.packets.items():
        d = packet["decision_checks"]
        cp = c.jobs[key.split("/")[0]]["concept_path"]
        chapters = []
        for k, stamp in packet["contributors"].items():
            source = c.contribution(k, stamp)["receipt"]["source_page"]
            chapter = source.split("\n---\n", 1)[1].strip().split("\n## ", 1)[0]
            chapters.append(replace(c.docs[k], chapter=chapter))
        for path, page in versions[key].items():
            prev = c.base[path]
            control = d if path == cp else d["linked_topic"][path]
            aliases = control["aliases"]
            current = related_statements(prev, page, aliases=aliases)
            old = related_statements(page, prev, aliases=aliases) if prev else {}
            check(control["candidate"] == sha(page.encode()) and control["baseline"] == sha(prev.encode())
                  and pin(current) == pin(control["locations"]) and pin(old) == pin(control["previous_locations"])
                  and not decision_findings(page, chapters) and not control["advisories"], [key, path])
            count += 1
            total += sum(len(v) for v in current.values())
    check(count == 40 and total == 2582, "control coverage")
    return dict(page_versions=count, locations=total, pattern_advisories=0)


def timeline(intervals):
    seq = sorted(intervals)
    start, stop = seq[0][0], max(b for a, b in seq)
    events = sorted([(a, 1) for a,b in seq] + [(b, -1) for a,b in seq])
    peak = used = 0
    active = 0.0
    prev = start
    gaps = []
    for t, op in events:
        if used:
            active += t - prev
        elif prev < t:
            gaps.append((prev, t))
        used += op
        check(0 <= used <= 10, "concurrency")
        peak = max(used, peak)
        prev = t
    check(used == 0, "orphan")
    return dict(calls=len(seq), elapsed=round(stop-start, 6), any_active=round(active, 6),
                no_active=round(stop-start-active, 6), call_seconds=round(sum(b-a for a,b in seq), 6),
                peak=peak, pages_per_hour=round(360000/(stop-start), 3)), gaps


def subsequent_work(runs):
    """Measure only the immediate next attempt. Different cohorts can overlap."""
    returns = read(CONTROL / "returns.json")
    groups = {}
    for kind, phase, expected in (("source", "source", 29), ("mentions_answer", "source", 21),
                                  ("merge", "merge", 5)):
        targets = {(r["owner"], phase, r["attempt"]+1) for r in returns if r["phase"] == phase and
                   (kind != "mentions_answer" or re.search(r"\banswers?\b", str(r["changes"]), re.I))}
        roles = ("worker", "reviewer") if phase == "source" else ("reviewer",)
        times = [runs[target + (role, 1)] for target in sorted(targets) for role in roles]
        check(len(targets) == expected, kind)
        groups[kind] = dict(reports=len(targets), calls=len(times),
                            call_seconds=round(sum(b-a for a,b in times), 6))
    return groups


def schedule(c, charge):
    state = {}
    for e in c.events:
        key = tuple(e[x] for x in ("job", "phase", "attempt", "role", "transport"))
        bucket = state.setdefault(key, {})
        check(e["op"] not in bucket and e["transport"] == 1, key)
        bucket[e["op"]] = e["clock"]
    check(len(state) == 303 and all(v["dispatch"] < v["result"] <= v["release"] for v in state.values()),
          "incomplete session log")
    runs = {k: (e["dispatch"], e["release"]) for k,e in state.items()}
    control, gaps = timeline(runs.values())
    origin = min(a for a,b in runs.values())
    orig = read(CONTROL / "timing.json")
    for k, name in (("elapsed", "role_window_seconds"), ("any_active", "any_role_active_seconds"),
                    ("no_active", "no_active_role_seconds"), ("peak", "peak_within_provider_round")):
        check(round(control[k], 3) == orig[name], k)
    co = read(CONTROL / "coordination.json")
    fix = co["log_reconciliation"]
    check(len(fix["results"]) == 6 and fix["restaged_log"] == c.plan["wiki/log.md"]["after"]
          and fix["change"]["current"] == c.plan["wiki/log.md"]["before"]
          and fix["change"]["insertion"].strip() in c.pages["wiki/log.md"], "shared log drift")
    for k, result in fix["results"].items():
        n = result["stopped"]["attempt"]
        pkt = c.packets[f"{k}/{n}"]
        check(pkt["packet_sha256"] == result["same_packet"] and pkt["outputs"] == result["exact_rebuilt_outputs"]
              and pin(c.archive[k][f"merge/{n}/reviewer/answer.json"]) == result["unchanged_review"], k)
    # Only count fully unoccupied tail segments after the shared-log recovery
    # and final source release. Never remove verification, dispatch or call time.
    lower = max(fix["change"]["at"], max(b for k, (a,b) in runs.items() if k[1] != "merge"))
    history, eligible = [], []
    check(len(co["queue"]) == 5, "corrected groups")
    for row in sorted(co["queue"], key=lambda r: r["clock"]["dispatched"]):
        t = row["clock"]
        k, n = row["group"], row["attempt"]
        key = (k, "merge", n, "reviewer", 1)
        prior = (k, "merge", n-1, "reviewer", 1)
        check(list(t.values()) == sorted(t.values()) and runs[key] == (t["dispatched"], t["released"])
              and runs[prior][1] <= t["returned"] and
              c.archive[k][f"merge/{n-1}/reviewer/answer.json"]["verdict"] == "changes_requested", key)
        segment = 0.
        for a, b in gaps:
            if b == t["dispatched"] and t["correction_recorded"] > max(lower, a, t["returned"]):
                start = max(lower, a, t["returned"])
                segment = t["correction_recorded"] - start
                eligible.append((start, t["correction_recorded"]))
        history.append(dict(revision=f"{k}/{n}", return_to_verified=t["verified"]-t["returned"],
                            verified_to_dispatch=t["dispatched"]-t["verified"],
                            correction_to_verified=t["verified"]-t["correction_recorded"],
                            returned_at=t["returned"]-origin, edited_at=t["correction_recorded"]-origin,
                            eligible=segment))
    check(len(eligible) == 3 and all(a[1] < b[0] for a, b in zip(eligible, eligible[1:])), "overlap")
    stats = {}
    for metric in ("return_to_verified", "verified_to_dispatch", "correction_to_verified"):
        vals = [row[metric] for row in history]
        stats[metric] = dict(median=round(median(vals), 4), maximum=round(max(vals), 4))
        if metric in co["seconds"]:
            check(stats[metric] == co["seconds"][metric], metric)
    pool = sum(b-a for a,b in eligible)
    scenarios = []
    for fraction in (0.0, 0.1, 0.25, 0.5):
        def shift(t):
            return t - fraction*sum(b-a for a,b in eligible if b <= t)
        # All 303 durations and their order are fixed. Charge preparation
        # entirely to idle wall time, even though the live rule permits overlap.
        simulated, _ = timeline([(shift(a), shift(b)) for a,b in runs.values()])
        check(all(simulated[k] == control[k] for k in ("calls", "peak", "call_seconds", "any_active")),
              "unexpected scheduling change")
        elapsed = simulated["elapsed"] + charge
        scenarios.append(dict(assumed_fraction=fraction, elapsed=round(elapsed, 6),
                              no_active=round(simulated["no_active"]+charge, 6),
                              pages_per_hour=round(360000/elapsed, 3),
                              seconds_saved=round(control["elapsed"]-elapsed, 6)))
    return dict(control=control, phase_calls=dict(Counter(f"{k[1]}/{k[3]}" for k in runs)),
                immediately_following_return=subsequent_work(runs),
                preserved_log_reviews=len(fix["results"]), seconds=stats, corrections=history,
                unoccupied_before_recording=round(pool, 6), additional_seconds=charge,
                break_even_share=charge/pool, sensitivity_only=scenarios)


def common():
    c = Corpus()
    c.sources()
    versions = dict(c.versions())
    unchanged = c.finish(versions)
    old = previous_checks(c, versions)
    returned = reports(c, "merge", versions)
    return c, versions, unchanged, old, returned


def trial(expanded):
    start = perf_counter()
    c, versions, _, _, returned = common()
    base = perf_counter()
    if not expanded:
        return dict(total=base-start)
    docs = guides(c)
    src = source_scan(c, docs)
    sources = perf_counter()
    topics = topic_scan(c, docs, versions)
    prepared = perf_counter()
    bound = bind_reports(c, docs, versions, topics, returned)
    end = perf_counter()
    check(len(src) == 131 and len(topics) == 37 and len(bound) == 5, "missing trial data")
    # Same new code, preparing only at return for an isolated placement comparison.
    # Fresh guides avoid reusing cached raw lookups from the expanded run.
    fresh = guides(c)
    delayed = perf_counter()
    lazy = topic_scan(c, fresh, {k: versions[k] for k in returned})
    late = bind_reports(c, fresh, versions, lazy, returned)
    finish = perf_counter()
    check(late == bound, "on-demand and prepared results differ")
    return dict(total=end-start, source=sources-base, prepare_all=prepared-sources, attach_five=end-prepared,
                additional=end-base, on_demand_five=finish-delayed)


def summarize(samples):
    check(len(samples) == 11 and all(list(s) == (["expanded", "control"] if i % 2 else ["control", "expanded"])
                                     for i,s in enumerate(samples)), "pair order")
    return {group: {metric: round(median(s[group][metric] for s in samples), 6)
                    for metric in samples[0][group]} for group in ("control", "expanded")}


def measure():
    samples = []
    for i in range(11):
        order = ["expanded", "control"] if i % 2 else ["control", "expanded"]
        samples.append({k: trial(k == "expanded") for k in order})
    return dict(seconds=samples, median=summarize(samples))

