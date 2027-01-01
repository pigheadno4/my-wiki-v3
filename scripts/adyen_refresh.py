"""Adyen refresh checks for a coordinator. Never dispatch a role or edit a page."""
from __future__ import annotations

import argparse
import calendar
import hashlib
import json
import re
import shutil
import subprocess
from dataclasses import asdict
from pathlib import Path

if __package__:
    from .adyen_claims import ClaimChecks, shared_claims
    from .adyen_consistency import Consistency, body, merge_consistency
    from .adyen_ingest_checks import Evidence, check_draft, check_merge, plain, quote_errors
    from .adyen_qualifiers import MERGE, SOURCE
else:
    from adyen_claims import ClaimChecks, shared_claims
    from adyen_consistency import Consistency, body, merge_consistency
    from adyen_ingest_checks import Evidence, check_draft, check_merge, plain, quote_errors
    from adyen_qualifiers import MERGE, SOURCE


DISABLED = ("memories", "plugins", "apps")
FEATURES = [part for name in DISABLED for part in ("--disable", name)]
ROLE_ARGS = ["exec", "--ephemeral", *FEATURES, "--no-subagents", "--skip-git-repo-check",
             "--sandbox", "read-only", "--json"]


def check_startup(executable="codex"):
    """Local flag parsing only. Neither a prompt nor a service request is sent."""
    binary = shutil.which(executable)
    if not binary:
        raise RuntimeError("Unable to find the role CLI")

    def local(*args):
        p = subprocess.run([binary, *args], text=True, capture_output=True, timeout=10, check=True)
        if p.stderr.strip():
            # Some sandboxes cannot refresh CLI aliases. We use the absolute path.
            if not all(line.startswith("WARNING: proceeding, even though we could not create PATH aliases:")
                       for line in p.stderr.splitlines()):
                raise RuntimeError("Investigate unexpected local CLI startup diagnostics before dispatch")
        return p.stdout

    version = local("--version").strip()
    states = local(*FEATURES, "features", "list").splitlines()
    for name in DISABLED:
        if [s.split()[-1] for s in states if s.split()[:1] == [name]] != ["false"]:
            raise RuntimeError(f"Unverified role feature state for {name}")
    help_text = local(*ROLE_ARGS, "--help")
    if not version or any(s not in help_text for s in ("--no-subagents", "--sandbox", "read-only", "--json")):
        raise RuntimeError("Unsupported role options")
    return {"command": [binary, *ROLE_ARGS], "version": version, "disabled": list(DISABLED)}


def render_callout(change):
    """Generate only the coordinator's callout, before constructing a receipt."""
    if not change.strip() or any(line and line != line.rstrip() for line in change.splitlines()):
        raise ValueError("Check blank change or ambiguous whitespace before rendering")
    label = "[!warning] Contradiction" if change.lower().startswith("conflict") else "[!info] Documentation changes"
    return "> " + label + "\n" + "\n".join("> " + s if s else ">" for s in change.splitlines())


EXTRA = ("ireland only", "following go-live should", "a payment method type is the value",
         "any of the specified conditions", "grant paid in full webhook", "available when adding")
ANCHORS = frozenset([s.anchor for s in SOURCE] + [s.prior for s in SOURCE if s.prior]
                    + [a for m in MERGE for a in m.anchors] + list(EXTRA))


def locate_all(lines):
    """Fast prefilter for applicable rules. Preserve original 1-based line numbers."""
    normalized = [plain(s).replace("\\_", "_") for s in lines]
    text = "\n".join(normalized)
    return {a: text.count("\n", 0, pos) + 1 for a in sorted(ANCHORS) if (pos := text.find(a)) >= 0}


def fetched(lines):
    for n, line in enumerate(lines[:10], 1):
        match = re.search(r"Fetched: (\d{4}-(0[1-9]|1[0-2])-\d{2})", line)
        if match:
            return n, match[1], calendar.month_name[int(match[2])].casefold()
    return None


class RefreshEvidence(Evidence):
    def __init__(self, current, previous="", *, consistency=True, claims=True):
        super().__init__(current, previous)
        self.previous_lines = previous.splitlines()
        self.consistency = self.claims = None
        if consistency:
            normalized = body(self.lines), body(self.previous_lines)
            self.consistency = Consistency(self.lines, self.previous_lines, normalized=normalized)
            if claims:
                self.claims = ClaimChecks(*normalized)
        self.now = locate_all(self.lines)
        self.then = locate_all(self.previous_lines)
        self.dates = fetched(self.lines), fetched(self.previous_lines)
        self.guards = [g for g in SOURCE if g.anchor in self.now and (previous or g.fields != "answer_2")]

    def locator(self, anchor, prior=""):
        return dict(current_line=self.now[anchor], previous_line=self.then.get(prior or anchor))

    def hints(self, retained=""):
        hints = super().hints()
        for g in self.guards:
            hints[g.rule] = dict(question=g.question, **self.locator(g.anchor, g.prior))
        if self.consistency is not None:
            hints.update(self.consistency.hints())
        if self.claims is not None:
            hints.update(self.claims.hints(retained))
        return hints


def review_draft(ev, draft, page, concept):
    """All prompts are advisory. Mechanical mismatches block the handoff."""
    chapter, _, history = page.partition("## Historical snapshot")
    if (chapter.count(render_callout(draft["change"]) + "\n") != 1
            or any(draft[key] not in chapter for key in ("overview", "details"))):
        raise ValueError("Rendered chapter does not match structured submission")
    errors = quote_errors(ev, draft["quotes"])
    if errors:
        raise ValueError(errors)
    flags = [asdict(f) for f in check_draft(ev, draft)]
    a, b = draft["answers"]
    fields = {key: plain(draft[key]) for key in ("overview", "details", "caption", "change")}
    fields.update(answer_1=plain(a), answer_2=plain(b), history=plain(history), concept=plain(concept))
    fields["current"] = fields["overview"] + " " + fields["details"]
    now, then = ev.dates
    if now and then:
        for edition, date, pattern in [
            ("earlier", then, r"\b(?:previous|older|prior|before|original|earlier|both|unchanged|formerly)\b"),
            ("current", now, r"\b(?:current|now|updated|revised|later|both|unchanged)\b"),
        ]:
            if (date[1] not in fields["answer_2"] and not re.search(pattern, fields["answer_2"])
                    and (now[2] == then[2] or date[2] not in fields["answer_2"])):
                flags.append(dict(rule=edition+"_side", field="answer_2", text=b[:280],
                                  current_line=now[0], previous_line=then[0],
                                  question=f"Can this answer alone identify the {edition} guidance for {date[1]}?"))

    def flag(rule, field, anchor, question, prior="", match=None):
        start = max(0, match.start() - 65) if match else 0
        flags.append(dict(rule=rule, field=field, question=question, text=fields[field][start:start+280],
                          **ev.locator(anchor, prior)))

    for g in ev.guards:
        for field in g.fields.split():
            if field == "answer_2" and not ev.previous_lines:
                continue
            match = re.search(g.claim, fields[field])
            if match and not (g.unless and re.search(g.unless, fields[field])):
                flag(g.rule, field, g.anchor, g.question, g.prior, match)
    # A conflicting carried statement needs a visible correction. Repeating a
    # correct current instruction cannot by itself correct the dated reader.
    for anchor, problem, correction, rule, question in (
        ("ireland only", r"ireland.{0,175}examples", r"(?:histor|earlier|previous).{0,80}ireland.{0,64}example",
         "regional_duty", "Does the older chapter incorrectly treat mandatory wording as an example?"),
        ("following go-live should", r"post.go.live.{0,40}require", r"go.live.{0,32}should",
         "collateral_duty", "Compare the older obligation with the recommendation for later collateral."),
    ):
        if anchor in ev.now and anchor in ev.then and (m := re.search(problem, fields["history"])):
            if not re.search(correction, fields["change"]):
                flag(rule, "history", anchor, question, match=m)
    if ("any of the specified conditions" in ev.now and "all conditions" in fields["history"]):
        for field in ("answer_1", "current"):
            if "any" in fields[field] and "all conditions" not in fields[field]:
                flag("condition_join", field, "any of the specified conditions",
                     "Does the competing rule say all conditions must match? Leave any conflict visible.")
    if "grant paid in full webhook" in ev.now and "grants.updated" in fields["answer_1"]:
        if not re.search(r"paid.in.full|repaid|grant\.status", fields["answer_1"]):
            flag("event_payload", "answer_1", "grant paid in full webhook",
                 "Which payload evidence distinguishes full repayment from another update?")
    anchor = "a payment method type is the value"
    if anchor in ev.now and (m := re.search(r"management api table.{0,48}variants.{0,36}adding", fields["concept"])):
        flag("setup_type", "concept", anchor,
             "Does the definition still confuse the setup type with a returned variant? Require a separate concept repair.",
             "available when adding", m)
    if ev.consistency is not None:
        flags.extend(ev.consistency.inspect(fields, ev))
    if ev.claims is not None:
        flags.extend(ev.claims.inspect(fields))
    return flags


def numbered_digest(pairs):
    """Digest of the exact packet, including the dated file names in order."""
    chunks = []
    for path, lines in pairs:
        chunks.append(str(path) + "\n" + "\n".join(f"{n}\t{s}" for n, s in enumerate(lines, 1)))
    return hashlib.sha256("\n".join(chunks).encode()).hexdigest()


def review_merge(evidence, diff, prior, related, complete):
    """Inspect a whole group. 'complete' contains slugs with verified numbered inputs."""
    if not evidence or not set(complete) <= evidence.keys():
        raise ValueError("Check combined review contributors")
    hits = check_merge(evidence, diff)
    if len(evidence) == 1 and not complete:
        hits.append(dict(rule="complete_pair", field="packet", contributors=list(evidence),
                         question="Supply the complete numbered source evidence before review."))
    # Keep the retained definition under review too. Exclude reciprocal rows,
    # diff headers and link targets from checks on the combined factual prose.
    changed, removed = [], set()
    for n, line in enumerate(diff.splitlines(), 1):
        if line.startswith(("-", "+")) and not line.startswith(("---", "+++", "+- [[")):
            if line.startswith("-"):
                removed.add(line[1:])
            else:
                changed.append((f"diff:{n}", line[1:]))
    retained = [(f"prior:{n}", text) for n, text in enumerate(prior.split("## Sources\n")[0].splitlines(), 1)
                if text and text not in removed]
    prose = [(label, plain(re.sub(r"\[\[.*?\]\]", "", text))) for label, text in changed + retained]
    for g in MERGE:
        support = []
        for anchor in g.anchors:
            docs = [dict(contributor=k, **v.locator(anchor)) for k, v in evidence.items() if anchor in v.now]
            if not docs:
                break
            support.append(docs)
        if len(support) != len(g.anchors):
            continue
        owners = [{d["contributor"] for d in group} for group in support]
        if g.siblings and len(set.union(*owners)) < 2:
            continue
        if not g.siblings and not set.intersection(*owners):
            continue
        if g.rule == "sending_account" and not any("verified bank account" in plain(r["passage"]) for r in related):
            continue
        # For a missing warning look across the additions. For a qualification
        # check only its own paragraph, even when another paragraph is correct.
        omission = g.claim == "."
        candidates = [("combined", " ".join(t for k, t in prose if k.startswith("diff:")))] if omission else prose
        for label, text in candidates:
            if (omission or re.search(g.claim, text)) and not (g.unless and re.search(g.unless, text)):
                hits.append(dict(rule=g.rule, field=label, question=g.question, evidence=support, text=text[:320]))
                break
    hits.extend(merge_consistency(evidence, prose))
    hits.extend(shared_claims(evidence, diff, prose))
    return hits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current", type=Path, nargs="?")
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--retained", type=Path, help="Pinned earlier wiki chapter for pre-draft questions")
    parser.add_argument("--check-startup", action="store_true")
    parser.add_argument("--draft", type=Path)
    parser.add_argument("--page", type=Path)
    parser.add_argument("--concept", type=Path)
    args = parser.parse_args()
    if args.check_startup:
        print(json.dumps(check_startup(), indent=2))
        return
    if not args.current or (args.draft and not (args.page and args.concept)):
        parser.error("Provide a current capture and, for a draft, its rendered page and concept baseline")
    ev = RefreshEvidence(args.current.read_text(), args.previous.read_text() if args.previous else "")
    result = {"cues": ev.hints(args.retained.read_text() if args.retained else "")}
    if args.draft:
        result["review"] = review_draft(ev, json.loads(args.draft.read_bytes()),
                                        args.page.read_text(), args.concept.read_text())
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
