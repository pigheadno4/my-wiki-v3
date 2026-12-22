"""Question-level evaluation for the second, pinned Stripe documentation sample."""
from hashlib import sha256

QUESTION_DIGEST = "fe5a77fbd9152906e0fd3c8bcadd45d4bd02f260ad9714a6008e7b4dad4c01de"


def load_checks(sheet, rubric):
    """Bind each check to the exact case, question position and unchanged question."""
    if sha256(sheet.read_bytes()).hexdigest() != QUESTION_DIGEST:
        raise ValueError("The question sheet changed. Review the bindings first.")
    text = rubric.read_text(encoding="utf-8")
    policy = text.split("## Grading rule\n", 1)[1].split("## Evaluation procedure", 1)[0].strip()
    if not policy:
        raise ValueError("Empty grading rule")
    rows = {}
    for line in text.split("## Checks\n", 1)[1].splitlines():
        if not line.startswith("| ") or line.startswith(("| Case ", "| --- ")):
            continue
        case, left, right = (s.strip() for s in line.strip("|").split("|"))
        if case in rows or not left or not right or left == right:
            raise ValueError("Missing, shared or duplicate check for " + case)
        rows[case] = left, right
    bindings = {}
    for line in sheet.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or line.startswith(("| Case ", "| --- ")):
            continue
        case, left, right, _ = (s.strip() for s in line.strip("|").split("|"))
        if case not in rows:
            raise ValueError("Missing checks for " + case)
        checks = rows.pop(case)
        for i, question in enumerate((left, right)):
            bindings[case + "_" + str(i + 1)] = (question, checks[i])
    if rows or len(bindings) != 48:
        raise ValueError("Expected the exact 48-question sample")
    return policy, bindings


def check_for(bindings, key, question):
    bound, check = bindings[key]
    if question != bound:
        raise ValueError("Wrong question for " + key)
    return check


def passed(rating, located_count, unmatched_count):
    """The evidence gate stays independent of the model's assessment."""
    return (all(rating[k] is True for k in ("correct", "qualified", "supported"))
            and rating["issue"] == "none" and located_count > 0 and unmatched_count == 0)
