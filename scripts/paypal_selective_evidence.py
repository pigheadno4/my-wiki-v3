"""Plan supplementary evidence from reviewed dependencies. Never trim a raw file."""
from dataclasses import asdict, dataclass

if __package__:
    from .paypal_ingest_review import digest, fingerprint, require
    from .paypal_query_evidence import linked_guides
else:
    from paypal_ingest_review import digest, fingerprint, require
    from paypal_query_evidence import linked_guides


def lines(text, numbers):
    rows = text.splitlines()
    require(numbers and tuple(sorted(set(numbers))) == tuple(numbers)
            and all(type(n) is int and 0 < n <= len(rows) and rows[n-1].strip()
                    for n in numbers), "invalid coverage anchor")
    return tuple(rows[n-1] for n in numbers)


@dataclass(frozen=True)
class Coverage:
    """An explicit coordinator assessment, scoped to a question and a factual link.

    With no alternate, include the entire linked raw but omit its redundant
    summary. Otherwise require the same rule in a complete raw already present.
    """
    binding: str
    reason: str
    owner_lines: tuple
    alternate: str = ""
    alternate_lines: tuple = ()


def reviewed(primary, questions, citation, owner, reason, owner_lines, *,
             alternate=None, alternate_lines=()):
    """Pin a coordinator assessment after checking the full original contexts."""
    pin = fingerprint([asdict(primary), list(questions), citation, asdict(owner),
                       asdict(alternate) if alternate else None, reason, owner_lines, alternate_lines])
    return Coverage(pin, reason, tuple(owner_lines), alternate.source if alternate else "",
                    tuple(alternate_lines))


def select_links(primary, questions, inventory, read, base, assessments, *, required=()):
    """Resolve links, then select the minimum reviewed bodies for one question.

    inventory maps canonical source paths to accepted Guides. base is the
    original order's verified path-to-hash map. The caller must union needs
    across questions, keep every primary and explicit supplement, and verify
    original and selected bytes again before dispatch. An error blocks reuse.
    """
    require(base.get(primary.source) == primary.source_hash and base.get(primary.raw) == primary.raw_hash,
            "primary absent from order")
    files, citations = linked_guides(primary, questions, inventory.values(), read, required=required)
    needs, decisions, seen = {}, [], set()
    for citation in citations:
        owner = inventory[citation["owner"]]
        key = (citation["line"], owner.source, citation["heading"])
        assessment = assessments.get(key)
        mode = "full"
        locators = {}
        if assessment is not None:
            seen.add(key)
            require(assessment.reason.strip() and citation["line"] > 0
                    and not citation["heading"], "explicit authority or section")
            alternate = inventory.get(assessment.alternate)
            require(assessment == reviewed(primary, questions, citation, owner, assessment.reason,
                                           assessment.owner_lines, alternate=alternate,
                                           alternate_lines=assessment.alternate_lines),
                    "changed scope")
            rows = lines(files[owner.raw], assessment.owner_lines)
            locators = dict(owner_lines=assessment.owner_lines,
                            line_hashes=[digest(row) for row in rows],
                            reason=assessment.reason, binding=assessment.binding)
            if assessment.alternate:
                require(alternate and alternate != owner and alternate.day == owner.day
                        and base.get(alternate.raw) == alternate.raw_hash
                        and base.get(alternate.source) == alternate.source_hash,
                        "alternate absent from order")
                _, other = alternate.read(read)
                require(rows == lines(other, assessment.alternate_lines), "different rule")
                mode = "already_covered"
                locators.update(alternate=alternate.raw, alternate_lines=assessment.alternate_lines)
            else:
                require(not assessment.alternate_lines, "unbound coverage")
                mode = "full_raw"
        if mode == "full":
            needs[owner.source] = owner.source_hash
        if mode != "already_covered":
            needs[owner.raw] = owner.raw_hash
        decisions.append(dict(**citation, mode=mode, **locators))
    require(seen == set(assessments), "unused coverage assessment")
    return needs, decisions


def assemble(base, requirements, read):
    """Union all dependencies. Any stronger requirement wins across the order."""
    full = dict(base)
    for requested in requirements:
        for name, pin in requested.items():
            require(full.setdefault(name, pin) == pin, "version collision")
    for name, pin in full.items():
        require(digest(read(name)) == pin, "changed dispatch input")
    return {name:pin for name,pin in full.items() if name not in base}
