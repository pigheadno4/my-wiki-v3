"""Propose Stripe navigation only. None requires normal triage, identity errors block."""
import hashlib
import re

ROOT = "https://docs.stripe.com/stripe-apps"
NOTICE = ("This article has multiple variants. Fetch one of the following URLs "
          "to view specific content for your use case:")
AUTH = [("Platform key", "app-auth-type=platform"), ("OAuth 2.0", "app-auth-type=oauth"),
        ("Restricted API key (RAK)", "app-auth-type=rak")]
SDK = [("v8", "app-sdk-version=8"), ("v9", "app-sdk-version=9"),
       ("9Next", "app-sdk-version=9Next")]
EXAMPLES = {"front-end": "/build-ui", "back-end": "/build-backend", "full-stack": ""}
REVIEW = re.compile(
    r"\b(deprecat\w*|sunset|end of life|discontinu\w*|migrat\w*|eligib\w*|ineligible|"
    r"preview|beta|only|must not|cannot|never|no longer|require\w*|limited to|limits?|"
    r"unavailable|unsupported|restrict\w*|not supported|mandatory|prerequisite|permission\w*|"
    r"failure|state transition|except|unless|forbidden|before|after|at least|at most)\b", re.I)


def extract(job, raw, inventory, parents):
    """parents maps each proposed source slug to (frozen digest, complete page bytes)."""
    url = job["canonical_url"]
    lines = raw.splitlines()
    if (hashlib.sha256(raw.encode()).hexdigest() != job["raw_sha256"]
            or len(raw.encode()) != job["raw_bytes"] or len(lines) != job["raw_lines"]
            or url not in inventory or not lines or lines[0] != f"<!-- Source URL: {url} -->"):
        raise ValueError("Unverified Stripe capture")
    if (len(lines) not in (14, 15) or lines[1:4] != ["<!-- Fetched: 2026-11-07 -->",
            "<!-- Discovery: reconciled llms.txt,sitemap.xml -->", ""]
            or lines[5] or not lines[6].strip() or re.search(r"[#|<>\x60*\[\]]", lines[6])
            or REVIEW.search(lines[6]) or lines[7:12] != ["", "## Index", "", NOTICE, ""]):
        return None
    component = re.fullmatch(r"# ([A-Za-z]+) component for Stripe Apps", lines[4])
    example = re.fullmatch(r"# (Front-end|Back-end|Full-stack) app example", lines[4])
    if component and url == ROOT + "/components/" + component[1].lower():
        suffix, options = "/components", SDK[:len(lines)-12]
    elif example and url == ROOT + "/" + example[1].lower() + "-app-example":
        suffix, options = EXAMPLES[example[1].lower()], AUTH
    else:
        return None
    if len(options) != len(lines) - 12:
        return None
    variants = []
    for i, (label, query) in enumerate(options, 13):
        fetch, target = url + ".md?" + query, url + "?" + query
        if lines[i-1] != f"- [{label}]({fetch})" or target in inventory:
            return None
        variants.append(dict(label=label, fetch_url=fetch, url=target, line=i,
                             inventory="collection gap"))
    topic = "stripe-apps-ui" if suffix in ("/components", "/build-ui") else "stripe-apps"
    owner = "source-stripe-apps" + suffix.replace("/", "-")
    matched = []
    for slug, (digest, page) in parents.items():
        if hashlib.sha256(page).hexdigest() != digest:
            raise ValueError("Changed parent " + slug)
        text = page.decode()
        if f'canonical_url: "{ROOT}{suffix}"' in text.split("\n---\n", 1)[0].splitlines():
            if f"[[{topic}]]" not in text:
                return None
            matched.append(slug)
    if matched != [owner]:
        return None
    title, purpose = lines[4][2:], lines[6]
    labels = [{k: v[k] for k in ("label", "url", "inventory")} for v in variants]
    choices = ", ".join(f"{v['label']} (?{v['url'].split('?')[1]}, L{v['line']})" for v in variants)
    return dict(
        job_id=job["job_id"], raw_path=job["raw_path"], raw_sha256=job["raw_sha256"],
        canonical_url=url, complete_lines=[1, len(lines)], mode="deterministic",
        disposition="raw_reference", needs_summary=False, target=owner, concept=topic,
        quotes=[dict(text=lines[i-1], location=i) for i in (5, 7, 11, 13, len(lines))],
        q1=f"{title} (L5). “{purpose}” (L7) The index (L9–11) lists {choices}. "
           "All linked implementations are uncollected and remain unverified.",
        q2=f"raw_reference under {owner}. The purpose and options support navigation only. "
           "Keep each query distinct. The links establish no behavior, change or removal.",
        navigation_caption=f"{title} — {purpose}", scope_terms=[title],
        variants=variants, variant_labels=labels, parent_sha256=parents[owner][0])
