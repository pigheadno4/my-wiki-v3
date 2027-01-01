"""Verify the local S40 checkpoint. Read-only. Run before advancing the campaign."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

CAMPAIGN = Path(__file__).resolve().parent
ROOT = CAMPAIGN.parents[3]
GENERATION = CAMPAIGN / "source-generation"
PROMOTION = GENERATION / "promotion"
STANDING = CAMPAIGN.parent / "remaining-ingestion"
sys.path.insert(0, str(ROOT / "scripts"))
from validate_wiki import parse_frontmatter, split_frontmatter


def load(path):
    return json.loads(path.read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def record_sha(value):
    data = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    return sha256(data.encode()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def receipt(entry, pilot, raw):
    job = entry["job_id"]
    records = pilot[job] if entry["record"].endswith(".jsonl") else load(ROOT / entry["record"])
    accepted = records[entry["receipt_path"]]
    review = records[entry["review_path"]]
    require(record_sha(accepted) == entry["receipt_sha256"] and
            record_sha(review) == entry["review_sha256"], "Receipt changed " + job)
    require(review["job_id"] == job == accepted["job_id"] and
            review["attempt"] == accepted["attempt"] and review["verdict"] == "approved" and
            review["review_scope"] == "full" and not review["required_changes"], "Unapproved " + job)
    quotes = {q["text"] for q in accepted["quotes"]}
    require(len(quotes) == len(accepted["quotes"]) and 3 <= len(quotes) <= 5 and
            all(q and q in raw for q in quotes), "Quote mismatch " + job)
    if "source_page" in accepted:
        require(job in review["shared_update_decisions"] and
                sha256(accepted["source_page"].encode()).hexdigest() == entry["candidate_sha256"] and
                accepted["raw_sha256"] == entry["raw_sha256"], "Source review mismatch " + job)
    else:
        require(accepted["q1"] and accepted["q2"] and
                accepted["disposition"] == entry["approved_disposition"], "Triage mismatch " + job)


def verify(overlay=None):
    def page(name):
        if overlay and (overlay / name).exists():
            return (overlay / name).read_text()
        return (ROOT / name).read_text()

    activation = load(CAMPAIGN / "activation-validation.json")
    evidence = ROOT / activation["origin"]
    for path, pin in activation["origin_digests"].items():
        require(digest(evidence / path) == pin, "Pilot changed " + path)
    pilot = {row["job_id"]: row["records"] for row in map(json.loads, (evidence / "tasks.jsonl").read_bytes().splitlines())}
    frozen = load(STANDING / "manifest.proposed.json")["rounds"][30]
    require(frozen["round_id"] == "S40" and frozen["jobs"] == load(CAMPAIGN / "manifest.json")["jobs"]
            == load(evidence / "manifest.json")["rounds"][0]["captures"], "Scope mismatch")
    route = load(CAMPAIGN / "routing.approved.json")
    require(route["standing_authorization_sha256"] == digest(STANDING / "authorization.json")
            and route["screen_sha256"] == digest(CAMPAIGN / "matches.json")
            and route["manifest_sha256"] == digest(CAMPAIGN / "manifest.json"), "Routing pins")
    generation = load(GENERATION / "manifest.json")
    proposal = load(GENERATION / "promotion.proposed.json")
    require(generation["routing_approval_sha256"] == digest(CAMPAIGN / "routing.approved.json") and
            proposal["generation_manifest_sha256"] == digest(GENERATION / "manifest.json"), "Generation pins")
    for sample, data in [(activation["triage_sample"].values(), load(evidence / "audits/triage.json")),
                         (generation["audit_job_ids"], load(GENERATION / "coordinator-audits.json"))]:
        require(len(data) == 3 and set(data) == set(sample) and
                all(d["verdict"] == "pass" for d in data.values()), "Audit coverage")
    plan = load(PROMOTION / "plan.json")
    require(plan["proposal_sha256"] == digest(GENERATION / "promotion.proposed.json"), "Plan pins")
    require(all(sha256(page(p).encode()).hexdigest() == value["after_sha256"]
                for p, value in plan["changes"].items()), "Page drift")
    idx, co = page("wiki/stripe-index.md"), page("wiki/companies/stripe.md")
    factual = {e["job_id"]: e for e in proposal["entries"]}
    expected = {}
    urls, refs, variants = set(), set(), set()
    require(len(factual) == len(proposal["entries"]) == 91 and len(route["entries"]) == 100, "Totals")
    for job, row in zip(frozen["jobs"], route["entries"], strict=True):
        key, url, name = job["job_id"], job["canonical_url"], job["raw_path"]
        raw = (ROOT / name).read_text()
        require(all(row[k] == job[k] for k in ("job_id", "canonical_url", "raw_path", "raw_sha256")) and
                url in raw.splitlines()[0] and digest(ROOT / name) == job["raw_sha256"] and url not in urls, key)
        urls.add(url)
        receipt(row, pilot, raw)
        target = row["target"]
        text, slug = page(target), Path(target).stem
        for catalog in (co, idx):
            require(catalog.count("- [[" + slug + "]]") == 1, "Missing or duplicate route " + slug)
        header = parse_frontmatter(split_frontmatter(text)[0])
        link = "[[" + name[:-3] + "|"
        if row["approved_disposition"] == "source_required":
            entry = factual[key]
            require(entry["target"] == target and entry["raw_sha256"] == row["raw_sha256"], key)
            receipt(entry, pilot, raw)
            expected[name[4:]] = {target}
            require(header["raw_files"][0] == name[4:], "Evidence order " + key)
            topic = row["concept"]
            require("[[" + Path(topic).stem + "]]" in text and
                    re.search(r"\[\[" + re.escape(slug) + r"(?=[|#\]])", page(topic)), "Reciprocity " + key)
            if entry["action"] == "create":
                require(header["canonical_url"] == url, "New identity " + key)
            if key.startswith("payments-accept-a-payment-variant-"):
                require("?" in url and header["canonical_url"] == url, "Variant " + key)
                variants.add(target)
            heading = "Raw Sources"
        else:
            require(key not in factual, "Unexpected source " + key)
            refs.add(name[4:])
            heading = "Related raw API references"
        require(text.count(link) == 1 and text.split(link)[0].rsplit("\n## ", 1)[1].splitlines()[0] == heading,
                "Wrong raw section " + key)
    paths = {str(p.relative_to(ROOT)) for p in (ROOT / "wiki/sources").rglob("*.md")}
    paths.update(p for p in plan["changes"] if p.startswith("wiki/sources/"))
    seen, count = defaultdict(set), 0
    for name in paths:
        front, _ = split_frontmatter(page(name))
        fields = parse_frontmatter(front or "")
        if fields.get("type") != "source":
            continue
        if (name.startswith(("wiki/sources/source-stripe-", "wiki/sources/stripe/")) or
                name == "wiki/sources/source-github-stripe-postman.md"):
            count += 1
        for f in fields.get("raw_files", []):
            if f in expected or f in refs:
                require(name not in seen[f], "Duplicate raw " + f)
                seen[f].add(name)
    require(expected == seen and len(refs) == 9 and len(variants) == 5, "Factual or variant ownership")
    require(count == 1720 and f"source_count: {count}\n" in co, "Stripe source count")
    decisions = Counter(e.get("overlap_resolution") for e in route["entries"])
    require(decisions["dated_update"] == decisions["separate"] == 8, "Overlap decisions")
    if not overlay:
        result = load(PROMOTION / "results.json")
        progress = load(STANDING / "progress.json")
        audit = load(PROMOTION / "independent-merge-audit.json")
        require(result["status"] == "PASS" and not result["new_global_findings"] and not result["commit_push_authorized"]
                and audit["verdict"] == "approved" and not audit["required_changes"]
                and digest(PROMOTION / "plan.json") == audit["plan_sha256"]
                and result["merge_audit_sha256"] == digest(PROMOTION / "independent-merge-audit.json")
                and result["paths"] == plan["changes"], "Promotion gates")
        require(progress["rounds"][30]["promotion_results_sha256"] == digest(PROMOTION / "results.json")
                and progress["rounds"][30]["state"] == "round_closed" and
                progress["unsettled_after_s09"] == 865 and progress["pause_checkpoint"]["next_round"] == "S41",
                "Progress pins")
    print(f"S40 OK. {len(urls)} identities, {len(factual)} factual, {len(refs)} navigation, "
          f"{len(variants)} exact variants, {count} Stripe sources.")


if __name__ == "__main__":
    verify()
