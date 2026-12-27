"""First-call evidence for questions about PayPal developer portal qualifications."""
from dataclasses import dataclass
from datetime import date
from pathlib import PurePosixPath
import re

if __package__:
    from .paypal_ingest_review import digest, require
    from .validate_wiki import parse_frontmatter, split_frontmatter
else:
    from paypal_ingest_review import digest, require
    from validate_wiki import parse_frontmatter, split_frontmatter


@dataclass(frozen=True)
class Guide:
    """Source and dated capture from an accepted inventory, never from a link."""
    source: str
    source_hash: str
    raw: str
    raw_hash: str
    url: str
    day: str

    def read(self, read):
        path = self.url.removeprefix("https://developer.paypal.com/")
        require(self.url != path and re.fullmatch(r"[a-zA-Z0-9_./-]+", path)
                and all(piece not in ("", ".", "..") for piece in path.split("/"))
                and date.fromisoformat(self.day).isoformat() == self.day
                and self.raw == f"raw/paypal-new/{path}-{self.day}.md"
                and re.fullmatch(r"wiki/sources/paypal/source-paypal-portal-[a-z0-9-]+\.md",
                                 self.source), "unknown PayPal route")
        source, raw = read(self.source), read(self.raw)
        require(digest(source) == self.source_hash and digest(raw) == self.raw_hash, "evidence drift")
        meta = parse_frontmatter(split_frontmatter(source)[0] or "")
        require(meta.get("type") == "source" and meta.get("canonical_url") == self.url
                and meta.get("raw_files", []).count(self.raw[4:]) == 1
                and f"[[{self.raw[:-3]}|" in source.partition("## Raw Sources\n")[2]
                and raw.splitlines()[:2] == [f"<!-- Source URL: {self.url}.md -->",
                                             f"<!-- Fetched: {self.day} -->"], "wrong evidence owner")
        return source, raw


# A positive match proposes another read. It cannot prove that a claim is true.
QUALIFICATION = re.compile(
    r"\b(?:eligib\w*|ineligib\w*|availab\w*|prerequisites?|requir\w*|only|"
    r"restrict\w*|exclud\w*|limit\w*|permitted|supported|unsupported|except\w*|"
    r"currenc\w*|countries|country|regions?|markets?|merchants? must|onboard\w*|"
    r"conflict\w*|approv\w*|conditionally|conditions?|constraints?)\b", re.I)
LINK = re.compile(r"\[\[([^\]#|]+)(?:#([^\]|]+))?(?:\|[^\]]*)?\]\]")


def linked_guides(primary, questions, inventory, read, *, required=()):
    """Find dated one-hop evidence in factual prose, keeping every citation.

    Supply the trusted inventory for the chosen collection, language, variants
    and date. Explicit required source stems supplement the automatic checks.
    On ValueError, stop automatic routing and resolve through standard search.
    """
    source, _ = primary.read(read)
    candidates = {}
    for g in inventory:
        if g.day == primary.day:
            candidates.setdefault(PurePosixPath(g.source).stem, []).append(g)
    require(candidates.get(PurePosixPath(primary.source).stem) == [primary], "ambiguous primary")
    direct = bool(QUALIFICATION.search(" ".join(questions)))
    wanted = [(name, "", 0) for name in required]
    body = source.partition("## Raw Sources\n")[0]
    section = ""
    for n, line in enumerate(body.splitlines(), 1):
        if line.startswith("## "):
            section = line
        if section in ("## Related", "## Related raw API references"):
            continue
        if direct or QUALIFICATION.search(line):
            for ref, heading in LINK.findall(line):
                if ref.startswith(("source-paypal-portal-", "wiki/sources/paypal/source-paypal-portal-")):
                    wanted.append((ref, heading, n))
    files, citations = {}, []
    for ref, heading, line in wanted:
        matches = candidates.get(PurePosixPath(ref).name, ())
        require(len(matches) == 1, "unknown or ambiguous evidence " + ref)
        other = matches[0]
        require(ref in (PurePosixPath(other.source).stem, other.source[:-3]), "ambiguous path")
        if other == primary:
            continue
        if other.source not in files:
            page, raw = other.read(read)
            files[other.source], files[other.raw] = page, raw
        if heading:
            require(sum(1 for s in files[other.source].splitlines()
                        if re.match(r"^#{1,6} ", s) and s.lstrip("# ").strip() == heading) == 1,
                    "missing or ambiguous section")
        citations.append(dict(source=primary.source, line=line, owner=other.source,
                              raw=other.raw, heading=heading, day=other.day, url=other.url))
    return files, citations

