#!/usr/bin/env python3
"""Read-only Stripe routing preflight. A match asks for review, never a merge."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit

if __package__:
    from .validate_wiki import parse_frontmatter, split_frontmatter
else:
    from validate_wiki import parse_frontmatter, split_frontmatter


def navigation_parents(url, raw, owners):
    """Suggest pinned (slug, text) owners for review, retaining all tied choices.

    Look up exact ancestors without collapsing the child's own query identity.
    Mobile SDK directories can describe UI choices under a separate URL tree.
    """
    parsed = urlsplit(url)
    origin = "https://docs.stripe.com"
    if parsed.scheme != "https" or parsed.netloc != "docs.stripe.com":
        return []
    path = parsed.path.rstrip("/")
    if path in ("/sdks/android", "/sdks/ios", "/sdks/react-native"):
        terms = [path.rsplit("/", 1)[1].replace("-", ""), "paymentsheet",
                 "flowcontroller", "paymentelement"]

        def covers_ui(text):
            compact = normalize(text.split("\n## Related raw API references\n")[0]).replace(" ", "")
            return all(term in compact for term in terms)

        if covers_ui(raw):
            matches = [slug for slug, page in owners.get(origin + "/payments/mobile", ())
                       if covers_ui(page)]
            if matches:
                return list(dict.fromkeys(matches))

    while "/" in path:
        path = path.rsplit("/", 1)[0]
        if path and (entries := owners.get(origin + path)):
            return list(dict.fromkeys(slug for slug, _ in entries))
    return []


def subject(url: str) -> str | None:
    """Only these provider families have an unambiguous dedicated route."""
    parsed = urlsplit(url)
    if parsed.hostname != "docs.stripe.com":
        return None
    family = parsed.path.strip("/").split("/", 1)[0]
    return {"keys": "stripe-api-keys", "keys-best-practices": "stripe-api-keys",
            "partners": "stripe-partners"}.get(family)


def retry_action(*, rejected_fields, evidence_changed=False):
    """Coordinator classifies the review findings against the actual order."""
    if evidence_changed:
        return "recheck_identity"
    if set(rejected_fields) & {"concept", "tag", "target", "anchor", "reciprocal_link"}:
        return "return_to_coordinator"
    return "correct_content"


def normalize(s):
    return " ".join(re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKC", s).casefold()))


def describe(data):
    text = data.decode("utf-8")
    url = re.search(r"<!-- Source URL: (\S+) -->", text)
    fetched = re.search(r"<!-- Fetched: (\d{4}-\d\d-\d\d)", text)
    heading = re.search(r"^#+\s+(.+)$", text, re.M)
    words = normalize(re.sub(r"^<!--.*$", "", text, flags=re.M)).split()
    return (url[1] if url else "", fetched[1] if fetched else "",
            normalize(heading[1]) if heading else "",
            set(zip(*(words[i:] for i in range(6)))))


def candidates(root, jobs, proposals):
    """Use the factual reverse index, never navigation links. Retain all owners."""
    if len({job["job_id"] for job in jobs}) != len(jobs):
        raise ValueError("duplicate job")
    if {job["job_id"] for job in jobs} != proposals.keys():
        raise ValueError("need exactly one proposal per pinned job")
    by_title, by_gram, by_url = (defaultdict(set) for _ in range(3))
    pending, results = {}, {}
    for job in jobs:
        key, url = job["job_id"], job["canonical_url"]
        proposal = proposals[key]
        if proposal["disposition"] == "raw_reference":
            continue
        if proposal["disposition"] != "source_required":
            raise ValueError(f"unresolved disposition for {key}")
        data = (root / job["raw_path"]).read_bytes()
        identity, date, title, grams = describe(data)
        if sha256(data).hexdigest() != job["raw_sha256"] or not date or url != identity:
            raise ValueError(f"capture identity or hash mismatch for {key}")
        preferred = subject(url)
        results[key] = {
            "proposed_concept": proposal["concept"], "topic_route": preferred,
            "check_concept": bool(preferred and (preferred != proposal["concept"] or
                not (root / "wiki/concepts" / (preferred + ".md")).is_file())),
            "matches": [],
        }
        if proposal["target"] != "new":
            continue
        pending[key] = (url, date, title, grams, job["raw_path"])
        by_url[url].add(key)
        if title:
            by_title[title].add(key)
        for gram in grams:
            by_gram[gram].add(key)

    owners = defaultdict(dict)
    for source in sorted((root / "wiki/sources").rglob("source-stripe-*.md")):
        content = source.read_bytes()
        front, _ = split_frontmatter(content.decode())
        if not front:
            raise ValueError(f"missing source metadata in {source}")
        metadata = parse_frontmatter(front)
        for leaf in metadata.get("raw_files", []):
            leaf = leaf.strip("'")
            if re.fullmatch(r"stripe-[^/]+\.md", leaf):
                owners["raw/" + leaf][source.relative_to(root).as_posix()] = sha256(content).hexdigest()

    for name, sources in sorted(owners.items()):
        data = (root / name).read_bytes()
        url, date, title, grams = describe(data)
        count = Counter(key for gram in grams for key in by_gram.get(gram, ()))
        for key in sorted(count.keys() | by_title.get(title, set()) | by_url.get(url, set())):
            current, asof, heading, new, path = pending[key]
            if name == path or date > asof:
                continue
            same_title = bool(title and title == heading)
            union = len(grams) + len(new) - count[key]
            score = count[key] / union if union else 0
            if url != current and not same_title and (count[key] < 40 or score < .60):
                continue
            results[key]["matches"].append({
                "prior_raw": name, "prior_sha256": sha256(data).hexdigest(),
                "prior_url": url, "canonical_url": current, "prior_date": date,
                "source_baselines": sources, "same_heading": same_title,
                "same_url": url == current, "similarity": round(score, 4),
                "query_variant": bool(urlsplit(url).query or urlsplit(current).query),
            })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Single round with jobs and pinned evidence")
    parser.add_argument("proposals", type=Path, help="Map of job IDs to disposition, concept and target (new or source slug)")
    args = parser.parse_args()
    result = candidates(Path(__file__).resolve().parents[1],
                        json.loads(args.manifest.read_bytes())["jobs"],
                        json.loads(args.proposals.read_bytes()))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
