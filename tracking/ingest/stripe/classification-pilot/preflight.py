"""Read-only checks for the proposed Stripe replay. No model calls or wiki writes."""

import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ARCHIVE = HERE.parent.relative_to(ROOT)
SPEC = json.loads((HERE / "manifest.proposed.json").read_text())
PIN = SPEC["baseline_commit"]


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked(path, digest):
    data = (ROOT / path).read_bytes()
    require(sha(data) == digest, f"Evidence drift in {path}")
    return data


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def archived(path, ref=PIN):
    return git("show", f"{ref}:{path}")


def records(path):
    return json.loads(archived(path))


def campaign(number):
    return ARCHIVE / f"stripe-campaign-{number:02d}"


def stripe_page(path):
    return path.startswith(("wiki/sources/source-stripe-", "wiki/sources/stripe/",
                            "wiki/sources/source-github-stripe-", "wiki/concepts/stripe-")) or (
        path in {"wiki/companies/stripe.md", "wiki/stripe-index.md", "wiki/stripe-log.md"}
    )


def context_pool():
    """Map exact historical page digests to Git blobs, without checking out any tree."""
    pool = {}
    tree = git("ls-tree", "-r", PIN, "--", "wiki", str(ARCHIVE))
    with subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as batch:
        for line in tree.decode().splitlines():
            meta, path = line.split("\t", 1)
            match = re.search(r"(?:^|/promotion/(?:before|after)/)(wiki/.*\.md)$", path)
            if not match or not stripe_page(match[1]):
                continue
            batch.stdin.write(meta.split()[2].encode() + b"\n")
            batch.stdin.flush()
            oid, kind, size = batch.stdout.readline().split()
            require(kind == b"blob", path)
            digest = sha(batch.stdout.read(int(size)))
            require(batch.stdout.read(1) == b"\n", path)
            pool[match[1], digest] = oid.decode()
        batch.stdin.close()
        require(batch.wait() == 0, "Git object read failed")
    return pool


def context(round_dir, before, pool):
    """Recover only hash-matched Stripe pages. Never fall back to today's wiki."""
    activation = records(round_dir / "activation-validation.json")
    head = activation.get("activation_head") or activation["current_head"]
    pages = {}
    for path, digest in before.items():
        if not stripe_page(path):
            continue
        if (path, digest) in pool:
            pages[path] = pool[path, digest]
            continue
        data = archived(path, head)
        if sha(data) != digest and path == "wiki/concepts/stripe-checkout.md":
            # S34/S35 include a Node SDK insertion on top of the S30 website edits.
            previous = archived(campaign(30) / "source-generation/promotion/after" / path)
            anchor = b"## Server SDK 23.0.0 Endive Boundary"
            start = data.index(b"## Server SDK 23.2.0:")
            data = previous.replace(anchor, data[start:data.index(anchor)] + anchor, 1)
        require(sha(data) == digest, f"No exact preimage for {round_dir}/{path}")
        pages[path] = data
    return pages


@lru_cache(maxsize=4)
def events(path):
    return [json.loads(line) for line in archived(path / "events.jsonl").splitlines()]


def interrupted(path):
    times = [datetime.fromisoformat(e["time"]) for e in events(path)]
    return any((b - a).total_seconds() > 600 for a, b in zip(times, times[1:]))


def role_seconds(path, selected):
    """Sum dispatch-to-accept intervals over both roles and all attempts."""
    starts, totals, completed = {}, Counter(), set()
    for event in events(path):
        job = event.get("job_id")
        if job not in selected:
            continue
        op, _, role = event["event"].partition("_")
        if op not in {"dispatch", "accept", "accepted"}:
            continue
        key = (job, event["attempt"], role)
        time = datetime.fromisoformat(event["time"])
        if op == "dispatch":
            require(key not in starts and key not in completed, key)
            starts[key] = time
        else:
            elapsed = (time - starts.pop(key)).total_seconds()
            require(elapsed >= 0, key)
            totals[job] += elapsed
            completed.add(key)
    require(not starts and set(totals) == selected, f"Incomplete timing in {path}")
    for job in selected:
        roles = {role for name, _, role in completed if name == job}
        require(roles == {"worker", "reviewer"}, f"Missing role for {job}")
    return sum(totals.values())


NOTICE = "This article has multiple variants. Fetch one of the following URLs to view specific content for your use case:"


def index_shape(body, url):
    """Structural candidate only. The title and introduction still need a meaning check."""
    lines = [line.strip() for line in body.splitlines() if line.strip()]
    headers = ("Source URL", "Fetched", "Discovery")
    return (len(lines) >= 8 and all(line.startswith(f"<!-- {key}: ") and line.endswith(" -->")
            for key, line in zip(headers, lines)) and lines[0] == f"<!-- Source URL: {url} -->"
            and lines[3].startswith("# ") and not lines[4].startswith(("#", "-", ">", "|"))
            and lines[5:7] == ["## Index", NOTICE]
            and all(re.fullmatch(r"- \[[^\]]+\]\(" + re.escape(url) + r"\.md\?[^)]+\)", line)
                    for line in lines[7:]))


def screen():
    totals = defaultdict(Counter)
    timed = Counter()
    collection = records("tracking/collections/stripe/recollection-2026-11-07-en/page-results.json")
    urls = {row["canonical_url"] for row in collection
            if row["status"] in {"new", "changed", "unchanged"}}
    variants, coverage = set(), Counter()
    for number in range(10, 40):
        folder = campaign(number)
        rows = records(folder / "reviewed-dispositions.json")
        candidates = set()
        for row in rows:
            url = row["canonical_url"]
            path = urlsplit(url).path
            body = checked(row["raw_path"], row["raw_sha256"]).decode()
            is_index = index_shape(body, url)
            if is_index:
                candidates.add(row["job_id"])
                targets = {link.replace(".md?", "?", 1) for link in
                           re.findall(r"(?m)^\s*- \[[^\]]+\]\((https://docs\.stripe\.com/[^)]+)\)", body)}
                require(targets, url)
                variants.update(targets)
                match = "all" if targets <= urls else "some" if targets & urls else "none"
                coverage[match] += 1
            for name, matched in [
                ("all", True), ("overview suffix", path.endswith("overview")),
                ("API", path.startswith("/api/")),
                ("API retrieve", path.startswith("/api/") and path.endswith("/retrieve")),
                ("variant notice", NOTICE in body), ("index shape", is_index),
            ]:
                if matched:
                    totals[name][row["recommended_disposition"]] += 1
        if not interrupted(folder) and not interrupted(folder / "source-generation"):
            timed.update(rounds=1, candidates=len(candidates),
                         seconds=role_seconds(folder, {r["job_id"] for r in rows}),
                         index_seconds=role_seconds(folder, candidates))
    for name, counts in totals.items():
        print(name, dict(counts))
    print(f'{timed["rounds"]} timed rounds, {timed["candidates"]} index candidates, '
          f'{timed["index_seconds"]/60:.2f} of {timed["seconds"]/60:.2f} triage role minutes '
          f'({timed["index_seconds"]/timed["seconds"]:.2%})')
    print("Matched variant URLs", len(variants & urls), "of", len(variants), "by directory", dict(coverage))
    print("API collection", dict(Counter(row["status"] for row in collection
          if urlsplit(row["canonical_url"]).path.startswith("/api/"))))


def main():
    approved = ARCHIVE / "remaining-ingestion"
    authority = records(approved / "authorization.json")
    require(authority["approved_workflow_sha256"] == SPEC["control_workflow_sha256"], "Workflow mismatch")
    checked(approved / "workflow.proposed.md", SPEC["control_workflow_sha256"])
    checked(approved / "manifest.proposed.json", authority["approved_manifest_sha256"])
    checked(ARCHIVE / "round-policy.json", SPEC["refresh_policy_sha256"])
    require(archived("wiki/index.md").count(b"[[stripe-index]]") == 1, "Missing root route")
    pool = context_pool()
    seen = {}
    first, refresh = Counter(), Counter()
    print("Round | Stripe preimages | captures | source jobs | triage role min | source role min")
    for group in SPEC["rounds"]:
        number = int(group["round"][1:])
        folder = campaign(number)
        before = json.loads(checked(folder / "wiki-before.json", group["wiki_before_sha256"]))
        pages = context(folder, before, pool)
        jobs = {r["job_id"]: r for r in records(folder / "jobs.json")}
        reviews = {r["job_id"]: r for r in records(folder / "reviewed-dispositions.json")}
        answers = defaultdict(set)
        for row in records(folder / "actual-query-answers.json"):
            answers[row["job_id"]].update(row["answers"] if number == 5 else [row["question_id"]])
        selected = set()
        for case in group["captures"]:
            job = case["job_id"]
            require(job not in seen and all(jobs[job][k] == v for k, v in case.items()), job)
            selected.add(job)
            seen[job] = len(checked(case["raw_path"], case["raw_sha256"]))
            require(answers[job] == {"Q1", "Q2"}, job)
            for key in ("receipt", "review"):
                checked(reviews[job][key + "_path"], reviews[job][key + "_sha256"])
            if number == 5:
                for key in ("prior_raw", "diff"):
                    checked(case[key + "_path"], case[key + "_sha256"])
                for path, digest in case["source_before_sha256"].items():
                    require(path in pages and before[path] == digest, job)
        stage = folder / ("updates" if number == 5 else "source-generation")
        if number == 5:
            source_jobs = set()
            for row in records(stage / "jobs.json"):
                if any(c["job_id"] in selected for c in row["contributions"]):
                    require(row["state"] == "approved" and len(row["contributions"]) == 1, row["job_id"])
                    require(row["source_before_sha256"] == before[row["source_target"]], row["job_id"])
                    for key in ("receipt", "review"):
                        checked(row[key + "_path"], row[key + "_sha256"])
                    source_jobs.add(row["job_id"])
            require(source_jobs == selected, "Changed S05 source groups")
        else:
            source_jobs = {j for j in selected if reviews[j]["recommended_disposition"] == "source_required"}
            targets = {r["job_id"]: r for r in records(stage / "promotion.proposed.json")["entries"]}
            require(source_jobs == targets.keys() & selected, folder)
            for job in source_jobs:
                entry = targets[job]
                require(before.get(entry["target"]) == entry["target_sha256"], job)
                for key in ("candidate", "review", "receipt"):
                    checked(entry[key + "_path"], entry[key + "_sha256"])
        triage = role_seconds(folder, selected)
        drafting = role_seconds(stage, source_jobs)
        summary = refresh if number == 5 else first
        summary.update(cases=len(selected), sources=len(source_jobs), triage=triage, drafting=drafting)
        print(group["round"], len(pages), len(selected), len(source_jobs),
              f"{triage / 60:.2f}", f"{drafting / 60:.2f}", sep=" | ")
    audit = SPEC["triage_audit"]
    require(len(seen) == 24 and len(set(audit.values()) & seen.keys()) == 3, "Invalid sample")
    require(max(seen, key=seen.get) == audit["largest"], "Largest sample changed")
    checks = (HERE / "retrieval-checks.md").read_text().splitlines()
    rows = [line.split("|")[1:4] for line in checks if line.startswith("| ")][2:]
    require(Counter(r[0].strip() for r in rows) == Counter(seen.keys()), "Query coverage changed")
    require(all(q.strip().endswith("?") for r in rows for q in r[1:]), "Incomplete query")
    for label, total in (("First captures", first), ("Refreshes", refresh)):
        print(label, total["cases"], total["sources"], f'{total["triage"] / 60:.2f}',
              f'{total["drafting"] / 60:.2f}', sep=" | ")
    screen()


if __name__ == "__main__":
    main()
