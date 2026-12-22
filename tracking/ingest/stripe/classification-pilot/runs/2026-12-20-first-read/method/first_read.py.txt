"""First-call evidence selection for the isolated Stripe lookup pilot."""
from hashlib import sha256
from urllib.parse import urlsplit

from overview_checks import overview_candidate, verify_formal_actor


def verified_overview(base, heading, question, captures, date):
    """Match the public title in a dated inventory before checking its accepted pin.

    Return no evidence on an ambiguous or unverifiable match. The caller still
    owns the standard retrieval path. The pilot is single-provider and English.
    """
    if not verify_formal_actor(question):
        return {}
    choices = []
    for path in sorted((base / "raw").glob("*.md")):
        if not path.name.endswith("-" + date + ".md"):
            continue
        if path.is_symlink() or not path.is_file():
            continue
        body = path.read_bytes()
        lines = body.decode("utf-8").splitlines()
        title = next((s[2:].strip() for s in lines if s.startswith("# ")), None)
        if title and title.casefold() == heading.strip().casefold():
            choices.append((path.relative_to(base).as_posix(), body, lines))
    if len(choices) != 1:
        return {}
    name, body, lines = choices[0]
    matches = [v for v in captures if v["group"] == base.name and v["raw_path"] == name]
    if len(matches) != 1:
        return {}
    pin = matches[0]
    url = pin["canonical_url"]
    parsed = urlsplit(url)
    if (parsed.scheme != "https" or parsed.netloc != "docs.stripe.com" or
            parsed.fragment or not overview_candidate(url) or
            lines[:2] != [f"<!-- Source URL: {url} -->", f"<!-- Fetched: {date} -->"] or
            sha256(body).hexdigest() != pin["raw_sha256"]):
        return {}
    return {name: body.decode("utf-8")}


def can_finish_first_read(answer, overview):
    """An answer must cite the selected overview, with every citation located."""
    found = answer.get("located", [])
    return (len(overview) == 1 and answer.get("need_raw") is False
            and bool(answer.get("answer", "").strip())
            and len(found) == len(answer.get("citations", []))
            and any(ref["path"] in overview and ref["quote"].strip()
                    and ref["quote"] in overview[ref["path"]] for ref in found))
