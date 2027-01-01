"""Delete one matched field at a time in memory. Every deletion must fail grading."""
from collections import Counter
import csv
import io
from pathlib import Path

from replay import ROOT, load_inputs, scan, verify_archive, verify_pins


def main():
    if not __debug__ or Path.cwd() != ROOT:
        raise SystemExit("Use Python without -O from the repository root")
    inputs = load_inputs(verify_pins())
    old, new = scan(inputs, False), scan(inputs, True)
    reviews, final, _ = verify_archive(inputs, old, new)
    from score import grade
    _, _, ledger = grade(inputs, new, reviews, final)
    removed = Counter()
    for row in csv.DictReader(io.StringIO(ledger)):
        stage, key = row["stage"], row["attempt"]
        rule, fields = row["cue"].split(".")
        original = new[stage][key]
        for field in fields.split(","):
            new[stage][key] = [v for v in original if (v["rule"], v["field"]) != (rule, field)]
            try:
                grade(inputs, new, reviews, final)
            except AssertionError as error:
                assert error.args[0][:3] == (key, int(row["item"]), row["cue"])
            else:
                raise AssertionError((key, rule, field))
            finally:
                new[stage][key] = original
        removed[stage] += 1
    assert removed == {"sources": 86, "merges": 16}
    print("Every required prompt deletion invalidated its corresponding item.", dict(removed))


if __name__ == "__main__":
    main()
