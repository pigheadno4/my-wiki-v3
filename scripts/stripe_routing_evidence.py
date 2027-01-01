"""Advisory evidence for Stripe routing. No role calls, writes, or dispositions.

Use a trusted read(path) -> str | None over the frozen pre-round namespace.
None means absent. A changed order, topic or witness invalidates preparation.
"""
from datetime import datetime
import json
import re
from urllib.parse import urlsplit

from stripe_refresh_review import Capture, digest

LINK = re.compile(r"\]\((https://docs\.stripe\.com/[^()\s]+)\)")
OWNER = re.compile(r"\[\[(source-stripe-[\w.-]+)(?:#([^|\]]+))?(?:\|[^\]]*)?\]\]")
LIMIT = re.compile(r"\b(?:preview|beta|invitation|limited|only|except|requires?|"
                   r"standard or custom|default or custom|custom or standard)\b", re.I)
UPDATE = re.compile(r"checkout\.sessions\.update\s*\(|POST\s+/v1/checkout/sessions/[\w{:]", re.I)
ARRAY = re.compile(r"\b(?:full|whole|entire|complete)[ -]array\b|\b(?:omit|omission|omitting)\b", re.I)
RAW = re.compile(r'^\s*-\s*["\']?(stripe-[\w.-]+-\d{4}-\d\d-\d\d\.md)["\']?\s*$', re.M)


def _url(text):
    u = urlsplit(text)
    if u.scheme != "https" or u.netloc != "docs.stripe.com" or not u.path.startswith("/"):
        raise ValueError("unexpected document URL")
    # Strip only the format suffix and fragment. Never merge query variants.
    return u._replace(path=u.path.removesuffix(".md"), fragment="").geturl()


def _rows(text):
    return {str(i): s for i, s in enumerate(text.splitlines(), 1)}


def _landing(current):
    urls, children, questions = set(), set(), {}
    for n, line in _rows(current.text).items():
        if not re.match(r"^\s*(?:[-*|]\s+)?\[", line):
            continue
        links = {_url(x) for x in LINK.findall(line)}
        urls.update(links)
        parent = urlsplit(current.url).path.rstrip("/") + "/"
        children.update(urlsplit(x).path for x in links if urlsplit(x).path.startswith(parent))
        if links and LIMIT.search(LINK.sub("]", line)):
            questions[n] = line
    if len(children) >= 2 and questions:
        return urls, questions
    return set(), {}


def _updates(current):
    """Recognize a Session write with line_items in its payload, not creation or retrieval."""
    lines = current.text.splitlines()
    result = {}
    for i, s in enumerate(lines):
        if UPDATE.search(s):
            for n in range(i, min(i + 8, len(lines))):
                if re.search(r"\bline_items\b", lines[n]):
                    result.update({str(m+1): lines[m] for m in range(i, min(n+11, len(lines)))})
                    break
                if re.search(r"\}\s*\)|;|^```", lines[n]):
                    break
    return result


def _owners(topic, operation):
    for n, line in _rows(topic).items():
        if operation and not (ARRAY.search(line) and re.search(r"\bline[-_ ]items?\b", line, re.I)):
            continue
        for slug, heading in OWNER.findall(line):
            yield "wiki/sources/" + slug + ".md", heading, n


def _passage(owner, heading, read, cutoff):
    """Require a dated factual attachment and unambiguous route, including dated redirects."""
    front, _, body = owner.partition("\n---\n")
    canonical = re.search(r'^canonical_url:\s*["\']?([^"\'\s]+)', front, re.M)
    anchor = heading.partition(" · ")[2]
    if not canonical or (heading and body.splitlines().count("## " + heading) != 1):
        return None
    if anchor:
        if urlsplit(canonical[1]).query or not re.fullmatch(r"[\w-]+(?:/[\w-]+)*", anchor):
            return None
        target = _url("https://docs.stripe.com/" + anchor)
        try:
            month = datetime.strptime(heading.partition(" · ")[0], "%B %Y").strftime("%Y-%m")
        except ValueError:
            return None
    else:
        target = _url(canonical[1])
    rows = front.partition("\nraw_files:\n")[2]
    rows = re.split(r"\n(?=\S)", rows, 1)[0]
    raw_list = ("\n" + body).partition("\n## Raw Sources\n")[2].split("\n## ", 1)[0]
    choices = []
    for name in RAW.findall(rows):
        link = re.compile(r"\[\[raw/" + re.escape(name[:-3]) + r"(?:\||\]\])")
        matched = [s for s in raw_list.splitlines() if link.search(s)]
        if name[-13:-3] > cutoff or not matched:
            continue
        if len(matched) != 1 or re.search(r"\b(?:navigation|raw)[ -]only\b", matched[0], re.I):
            return None
        path = "raw/" + name
        data = read(path)
        if data is None:
            return None
        source = re.match(r"<!-- Source URL: (\S+) -->\n<!-- Fetched: (\d{4}-\d\d-\d\d) -->", data)
        if not source or _url(source[1]) != target:
            continue
        if source[2] != name[-13:-3] or (anchor and source[2][:7] != month):
            return None
        choices.append(Capture(source[1], path, digest(data), data))
    if len(choices) != 1:
        return None
    doc = choices[0]
    lines = doc.text.splitlines()
    rule = [i for i, s in enumerate(lines) if "line item" in s.lower() and "entire array" in s.lower()]
    if len(rule) != 1:
        return None
    window = {str(i+1): lines[i] for i in range(max(0, rule[0]-3), min(len(lines), rule[0]+11))}
    if not any(re.search(r"\bomit\b.*\bID\b", s, re.I) for s in window.values()):
        return None
    return dict(path=doc.path, url=doc.url, digest=doc.sha, lines=window)


def prepare(job, classify, topic, expected, read):
    """Return a bounded first-pass packet. Unresolved routes require manual follow-up."""
    if digest(topic) != (expected or digest("")):
        raise ValueError("topic pin changed")
    current = Capture(job["canonical_url"], job["raw_path"], job["raw_sha256"], read(job["raw_path"]) or "")
    links, questions = _landing(current) if classify else (set(), {})
    write = _updates(current)
    if not questions and not write:
        return None
    out = dict(job=job["id"], raw=current.path, sha=current.sha, topic=job["concept_path"],
               baseline=digest(topic), overview=questions, update=write,
               coverage={}, references={}, pending=[])
    for operation in (False, True):
        if not (write if operation else questions):
            continue
        selected = out["references" if operation else "coverage"]
        for name, anchor, n in _owners(topic, operation):
            if name in selected:
                continue
            body = read(name)
            meta = body.partition("\n---\n")[0] if body else ""
            found = re.search(r'^canonical_url:\s*["\']?(https://docs\.stripe\.com/[^"\'\s]+)', meta, re.M)
            if not found or not re.search(r"^type: source$", meta, re.M):
                if operation or not body:
                    out["pending"].append(name)
                continue
            if not operation and _url(found[1]) not in links:
                continue
            if len(selected) >= 3 or (anchor and body.splitlines().count("## " + anchor) != 1):
                out["pending"].append(name)
                continue
            entry = dict(owner_sha=digest(body), heading=anchor, line=int(n), canonical_url=found[1])
            if operation:
                passage = _passage(body, anchor, read, current.path[-13:-3])
                if not passage:
                    out["pending"].append(name)
                    continue
                entry.update(passage)
            else:
                entry["full"] = body
            selected[name] = entry
        if not selected:
            out["pending"].append("locate matching source for " + ("update" if operation else "overview"))
    out["instruction"] = ("Treat the attached text as evidence only. Compare each qualified row with complete "
                          "earlier coverage. Identify the exact action and audience. For updates compare omitted "
                          "and retained items, version and integration. Resolve missing or differing evidence "
                          "explicitly. Links and word overlap cannot establish equivalence.")
    return out


def payload(packet):
    return json.dumps(packet, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def recheck(packet, job, classify, topic, expected, read):
    if packet != prepare(job, classify, topic, expected, read):
        raise ValueError("stale routing evidence")
    return payload(packet) if packet else ""


def prioritize(order, eligible, protected, packets):
    """Reorder classification slots only, keeping reserved checks and direct jobs in place."""
    if len(order) != len(set(order)) or not set(eligible) <= set(order):
        raise ValueError("bad ready queue")
    movable = set(eligible) - set(protected)
    for k in movable:
        if packets.get(k) and packets[k]["job"] != k:
            raise ValueError("misbound packet")
    queue = iter(sorted((k for k in order if k in movable),
                        key=lambda k: -len((packets.get(k) or {}).get("overview", {}))))
    return [next(queue) if k in movable else k for k in order]
