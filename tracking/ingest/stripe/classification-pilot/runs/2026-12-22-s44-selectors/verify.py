"""Read-only verification of the S44 selector replay and recorded control."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from selector_checks import compare
from selector_replay import ROOT, load, pin, require


def main():
    integrity = load(HERE / "verification.json")
    require(all(pin(ROOT / name) == h for name, h in integrity["evidence"].items()), "Drift")
    result = compare()
    require(result == load(HERE / "metrics.json"), "Timing or classification changed")
    require(integrity["unchanged"] == ["S44", "wiki", "campaign progress"], "Isolation")
    print("S44 selectors verified", result["comparison"])


if __name__ == "__main__":
    main()
