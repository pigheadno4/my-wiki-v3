"""Replay S43 routing and draft validation on pinned local historical inputs."""
from hashlib import sha256
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "scripts"))
import stripe_ingest_routing as routing
import validate_wiki as wiki

S43 = ROOT / "tracking/ingest/stripe/stripe-campaign-43"
GEN = S43 / "source-generation"
PROMOTION = GEN / "promotion"


def load(path):
    return json.loads(path.read_bytes())


def digest(text):
    return sha256(text.encode()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def replay():
    index = wiki.build_link_index()
    plan = load(PROMOTION / "plan.json")["changes"]
    start = time.monotonic()
    original = load(S43 / "attempts/sdks-android.json")["order"]
    raw = (ROOT / original["raw_path"]).read_text()
    require(digest(raw) == original["raw_sha256"], "Android raw changed")
    target = load(S43 / "android-route.json")["revised_target"]
    path = "wiki/sources/" + target + ".md"
    addition = load(PROMOTION / "dependencies.json")[path]["navigation"]["block"]
    page = (ROOT / path).read_text()
    require(page.count(addition) == 1, path)
    before = page.replace(addition + "\n\n", "", 1)
    require(digest(before) == plan[path]["before_sha256"], "Android baseline mismatch")
    url = wiki.parse_frontmatter(wiki.split_frontmatter(before)[0])["canonical_url"]
    found = routing.navigation_parents(original["canonical_url"], raw, {url: [(target, before)]})
    require(target not in original["sources"] and found == [target], "Missing early route")
    require("## Three UI Options" in before, "Missing UI choices")
    issues = {}
    final_issues = []
    entries = load(GEN / "promotion.proposed.json")["entries"]
    for item in entries:
        p = ROOT / item["reviewed_order"]
        require(sha256(p.read_bytes()).hexdigest() == item["reviewed_order_sha256"], p)
        record = load(p)
        text = record["attempts"][str(record["accepted"])]["receipt"]["source_page"]
        require(digest(text) == item["candidate_sha256"], item["job_id"])
        source = ROOT / item["target"]
        errors = []
        wiki.check_text(source, text, index, errors)
        if errors:
            issues[item["job_id"]] = errors
        reviewed = source.read_text()
        require(digest(reviewed) == plan[item["target"]]["after_sha256"], source)
        wiki.check_text(source, reviewed, index, final_issues)
    require(len(entries) == 95 and list(issues) == ["sdks-versioning"], issues)
    require([int(v.split(":")[1]) for v in issues["sdks-versioning"]] == [20, 29], issues)
    require(not final_issues, final_issues)
    return dict(round="S43", original_drafts=len(entries), early_findings=issues,
                final_drafts_clean=95, original_candidates=original["sources"],
                added_candidate=target, pre_round_parent_sha256=digest(before),
                replay_seconds_excluding_index=round(time.monotonic() - start, 4),
                model_calls=0, wiki_changes=0, mode="Historical checks only. No timing counterfactual.")


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
