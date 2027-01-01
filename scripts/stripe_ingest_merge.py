"""Read-only Stripe coordinator helpers. No campaign, promotion or collection authority."""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
import re
from urllib.parse import urlsplit

NAV = "Related raw API references"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(text):
    return sha256(text.encode()).hexdigest()


def section(page, name):
    marker = "\n## " + name + "\n"
    require(page.count(marker) <= 1, "ambiguous heading " + name)
    if marker not in page:
        return ""
    return page.split(marker, 1)[1].split("\n## ", 1)[0]


def insert(page, name, lines):
    """Insert into one known section without reformatting historical material."""
    marker = "\n## " + name + "\n"
    require(page.count(marker) <= 1, "ambiguous heading " + name)
    if marker not in page:
        return page.rstrip() + "\n" + marker + "\n" + lines.strip() + "\n"
    prefix, tail = page.split(marker, 1)
    return prefix + marker + "\n" + lines.strip() + "\n\n" + tail.lstrip("\n")


@dataclass(frozen=True)
class Variant:
    label: str
    url: str
    captured: bool

    def line(self):
        status = "collected separately" if self.captured else "uncollected"
        return f"  - {self.label} `?{urlsplit(self.url).query}` ({status})"


@dataclass(frozen=True)
class Reference:
    job: str
    target: str
    raw_path: str
    link: str
    caption: str
    variants: tuple[Variant, ...]

    def markdown(self):
        head = "- " + self.link + (" — " + self.caption if self.caption else "")
        return "\n".join([head] + [v.line() for v in self.variants])


def reference(row, raw, inventory, variants, *, link, required_scope, caption=""):
    """Bind a reviewed route to the exact selector and a verified collection inventory.

    The coordinator supplies the approved display text separately. Only same-path
    selectors may abbreviate their targets to a query string.
    """
    job, url = row["job_id"], row["canonical_url"]
    require(row["approved_disposition"] == "raw_reference", job + " factual route")
    require(digest(raw) == row["raw_sha256"] and raw.startswith(f"<!-- Source URL: {url} -->\n"),
            job + " evidence drift")
    require(url in inventory and row["raw_path"].endswith(".md"), job + " missing identity")
    require(link.startswith("[[" + row["raw_path"][:-3] + "|") and link.endswith("]]")
            and link.count("]]") == 1 and "\n" not in link, job + " wrong link")
    require(isinstance(required_scope, (tuple, list)) and isinstance(caption, str)
            and "\n" not in caption and "[[" not in caption
            and all(term and term.casefold() in caption.casefold() for term in required_scope),
            job + " missing approved scope")
    require(bool(variants) == row["selector"], job + " selector classification")
    require(set(row["variant_gaps"]) == set(variants) - inventory, job + " gap mismatch")
    parsed = []
    if variants:
        for label, target in re.findall(r"\[([^\[\]\n]+)\]\((https://docs\.stripe\.com/[^)\s]+\?[^)\s]+)\)", raw):
            dest = target.replace(".md?", "?", 1)
            require(dest.split("?", 1)[0] == url.split("?", 1)[0] and not urlsplit(dest).fragment,
                    job + " ambiguous selector URL")
            captured = dest in inventory
            require(variants.get(dest) == ("captured" if captured else "collection gap"),
                    job + " incorrect inventory status " + dest)
            parsed.append(Variant(label, dest, captured))
        require([v.url for v in parsed] == list(variants), job + " incomplete or reordered selector")
    return Reference(job, row["target"], row["raw_path"], link, caption, tuple(parsed))


def navigation_findings(page, refs, note=""):
    """Check each parent locally. This check needs no approved output hash."""
    body = section(page, NAV)
    findings = []
    if note and body.count(note) != 1:
        findings.append("missing selector qualification")
    for ref in refs:
        raw = ref.raw_path[:-3]
        if ref.raw_path[4:] in page.split("\n---\n", 1)[0] or "[[" + raw + "|" in section(page, "Raw Sources"):
            findings.append(ref.job + " factual attachment")
        start = "- " + ref.link
        if body.count(start) != 1 or body.count("[[" + raw + "|") != 1:
            findings.append(ref.job + " missing or duplicate parent")
            continue
        part = body.split(start, 1)[1].split("\n- [[", 1)[0].rstrip("\n").split("\n")
        if part[0] != (" — " + ref.caption if ref.caption else ""):
            findings.append(ref.job + " scope caption")
        if part[1:] != [v.line() for v in ref.variants]:
            findings.append(ref.job + " variant labels, query or status")
    return findings


def prepare_references(page, refs, note=""):
    """Apply navigation suggestions to an in-memory page, retaining historical links."""
    require(len({x.target for x in refs}) == 1 and len({x.raw_path for x in refs}) == len(refs),
            "mixed destinations or duplicate reference")
    require(not any(r.variants for r in refs) or note, "selector qualification required")
    for ref in reversed(refs):
        if "[[" + ref.raw_path[:-3] + "|" not in page:
            page = insert(page, NAV, ref.markdown())
    if note and note not in section(page, NAV):
        page = insert(page, NAV, note)
    errors = navigation_findings(page, refs, note)
    require(not errors, errors)
    return page


def exact_insertion(before, after, heading, approved_block):
    """Prove that removing the one approved insertion leaves the entire pinned page."""
    marker = "\n## " + heading + "\n"
    if not approved_block or after.count(marker) != 1 or before.count(marker) > 1:
        return False
    prefix, tail = after.split(marker, 1)
    addition = "\n" + approved_block.strip() + "\n"
    if marker not in before:
        return prefix == before.rstrip() + "\n" and tail == addition
    if not tail.startswith(addition + "\n"):
        return False
    old_prefix, old_tail = before.split(marker, 1)
    return prefix == old_prefix and tail[len(addition) + 1:] == old_tail.lstrip("\n")


def approved_inputs(order, receipts):
    """Wait for every pinned contributor and yield in manifest order, never completion order."""
    require(order, "missing contributors")
    if any(key not in receipts for key in order):
        return None
    items = []
    for key, expected in order.items():
        value = receipts[key]
        require(value["job_id"] == key and value["verdict"] == "approved"
                and value["receipt_sha256"] == expected, key + " unapproved or stale receipt")
        items.append(value)
    return items


def dependency_key(*, baseline, evidence, rules, destination, facts, shared, navigation):
    """Partition reusable decisions. Always verify the final whole page separately."""
    require(all((baseline, evidence, rules, destination)), "incomplete merge pins")
    def pin(*items):
        return digest(json.dumps(items, sort_keys=True, ensure_ascii=False, separators=(",", ":")))
    base = pin(baseline, evidence, rules, destination)
    semantic = pin(base, facts, shared)
    return {"semantic": semantic, "navigation": pin(semantic, navigation)}


def merge_review(*, exact, combined_facts=False, new_prose=False, warnings=False, uncertain=False):
    """Classify only changes that have already passed source and route review."""
    if not exact:
        return "blocked"
    if combined_facts or new_prose or warnings or uncertain:
        return "independent"
    return "mechanical"
