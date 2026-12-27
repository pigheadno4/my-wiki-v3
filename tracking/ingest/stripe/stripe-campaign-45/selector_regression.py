"""Replay live extraction against the pinned S44 controls. No inference or writes."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(HERE.parent / "classification-pilot"))
from selector_extraction import challenges, OUT
from selector_replay import load, orders, pin, require
from stripe_ingest_selectors import extract


def check():
    approval = load(HERE / "execution-authorization.json")
    require(pin(ROOT / approval["replay"]) == approval["replay_sha256"], "Changed control")
    require(pin(ROOT / "scripts/stripe_ingest_selectors.py") ==
            approval["rule_pins"]["scripts/stripe_ingest_selectors.py"], "Changed extractor")
    inventory = load(HERE.parent / "stripe-campaign-44/variant-gaps.json")
    require(pin(ROOT / inventory["evidence"]) == inventory["evidence_sha256"], "Changed inventory")
    urls = {r["canonical_url"] for r in load(ROOT / inventory["evidence"])}

    def candidate(order):
        owners = {}
        for slug in order["parents"]:
            page = ROOT / "wiki/sources" / (slug + ".md")
            owners[slug] = pin(page), page.read_bytes()
        return extract(order, order["raw"], urls, owners)

    cohort = orders()
    links = 0
    for key, order in cohort.items():
        old = load(OUT / "reviews" / (key + ".json"))
        proposal = candidate(order)
        require(old["reviewer"]["result"]["decision"] == "accept" and proposal and
                all(proposal[k] == old["candidate"][k]
                    for k in ("target", "concept", "variants", "quotes", "disposition", "raw_sha256")),
                "Changed candidate " + key)
        links += len(proposal["variants"])
    controls = challenges(cohort)
    blocked = 0
    for key, case in controls.items():
        old = load(OUT / "challenges" / (key + ".json"))
        result = candidate(case["input"])
        require((result is None) == case["gate_block"] == (old["candidate"] is None)
                and old["reviewer"]["result"]["decision"] == "escalate", "Wrong control " + key)
        blocked += result is None
    require((len(cohort), links, len(controls), blocked) == (49, 104, 14, 10), "Control counts")
    print("S44 regression passed. 49 candidates and 104 variants matched. "
          "10 counterexamples stopped at extraction and 4 required independent review.")


if __name__ == "__main__":
    check()
