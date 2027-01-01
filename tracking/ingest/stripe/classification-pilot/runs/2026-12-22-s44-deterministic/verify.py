"""Recompute both controls, verify sessions and reproduce the one-reviewer pilot."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from extraction_comparison import reconstruct
from selector_replay import ROOT, load, pin, require


def verify():
    integrity = load(HERE / "verification.json")
    require(all(pin(ROOT / path) == value for path, value in integrity["evidence"].items()),
            "Changed pilot evidence")
    require(all(integrity["unchanged"].values()), "Isolation check failed during trial")
    m = reconstruct()
    require(m == load(HERE / "metrics.json"), "Comparison drift")
    challenges = m["challenges"]
    count = sum(c["grade"] in ("reviewer", "gate and reviewer") for c in challenges)
    print(f"Verified {len(m['pairs'])} paired pages and {m['variants']} variants. "
          f"Correct escalations {count}/{len(challenges)}. Peak {m['peak']} calls.")
    return m


if __name__ == "__main__":
    verify()
