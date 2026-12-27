"""Evidence and order construction for the isolated S44 selector experiment."""
from hashlib import sha256
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[3]
CONTROL = BASE.parent / "stripe-campaign-44"
RUN = BASE / "runs/2026-12-22-s44-selectors"
RULE = ROOT / "rules/psp/stripe-selector-pilot.md"
ROLES = ROOT / "rules/ingest-roles.md"
PREFIX = "https://docs.stripe.com/stripe-apps/"
NOTICE = ("This article has multiple variants. Fetch one of the following URLs "
          "to view specific content for your use case:")
SDK = [("v8", "app-sdk-version=8"), ("v9", "app-sdk-version=9"),
       ("9Next", "app-sdk-version=9Next")]
AUTH = [("Platform key", "app-auth-type=platform"), ("OAuth 2.0", "app-auth-type=oauth"),
        ("Restricted API key (RAK)", "app-auth-type=rak")]
CONSEQUENTIAL = re.compile(
    r"\b(?:deprecat\w*|sunset|end of life|discontinu\w*|migrat\w*|eligib\w*|ineligible|"
    r"preview|beta|only|must not|cannot|never|no longer|require\w*|limited to|limits?|unavailable|"
    r"unsupported|restrict\w*|not supported|mandatory|prerequisite|permission\w*|"
    r"failure|state transition|except|unless|forbidden|before|after|at least|at most)\b", re.I)


def load(p):
    return json.loads(p.read_bytes())


def digest(data):
    return sha256(data).hexdigest()


def pin(p):
    return digest(p.read_bytes())


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check_identity(order, raw):
    require(digest(raw.encode()) == order["raw_sha256"] and
            len(raw.encode()) == order["raw_bytes"] and
            len(raw.splitlines()) == order["raw_lines"] and
            raw.startswith("<!-- Source URL: " + order["canonical_url"] + " -->\n"),
            "Unverified identity")


def parse(raw, url, inventory):
    lines = raw.splitlines()
    require(len(lines) in (14, 15) and lines[:4] == [
        "<!-- Source URL: " + url + " -->", "<!-- Fetched: 2026-11-07 -->",
        "<!-- Discovery: reconciled llms.txt,sitemap.xml -->", ""], "Header or length")
    require(lines[5] == "" and lines[6].strip() and
            lines[7:12] == ["", "## Index", "", NOTICE, ""], "Index layout")
    require(not CONSEQUENTIAL.search(lines[6]) and
            not re.search(r"[#|<>\x60*\[\]]", lines[6]), "Semantic review required")
    if url == PREFIX + "back-end-app-example":
        require(lines[4] == "# Back-end app example", "Authentication selector heading")
        allowed = AUTH
    else:
        component = re.fullmatch(r"# ([A-Za-z]+) component for Stripe Apps", lines[4])
        require(component and url == PREFIX + "components/" + component[1].lower(),
                "Component identity")
        allowed = SDK[:len(lines) - 12]
    require(len(allowed) == len(lines) - 12, "Variant count")
    variants = []
    for i, (label, query) in enumerate(allowed, 13):
        fetch, target = url + ".md?" + query, url + "?" + query
        require(lines[i - 1] == f"- [{label}]({fetch})", "Unrecognized label or target")
        variants.append(dict(line=i, label=label, fetch_url=fetch, url=target,
                             inventory="captured" if target in inventory else "collection gap"))
    return variants


def parents(job, jobs):
    early = load(CONTROL / "early-routing" / (job["job_id"] + ".json"))
    require(early["job_id"] == job["job_id"] and early["raw_sha256"] == job["raw_sha256"],
            "Parent order drift")
    options = {}
    for slug, expected in sorted(early["parents"].items()):
        parent = jobs[slug.removeprefix("source-")]
        content = (ROOT / parent["raw_path"]).read_bytes().decode()
        check_identity(parent, content)
        require(expected == parent["raw_sha256"], "Parent evidence drift")
        lines = content.splitlines()
        n = [5, 7]
        n += [i for i, s in enumerate(lines, 1) if job["canonical_url"] + ".md)" in s]
        options[slug] = dict(url=parent["canonical_url"], raw_sha256=expected,
                             topic="stripe-apps-ui" if parent["canonical_url"].endswith("/components")
                             else "stripe-apps",
                             excerpt={str(i): lines[i-1] for i in n})
    return options


def valid_parent(order, selected):
    expected = PREFIX + ("components" if "/components/" in order["canonical_url"]
                         else "build-backend")
    matched = [k for k, v in order["parents"].items() if v["url"] == expected]
    return matched == [selected] and selected == "source-" + expected.split(".com/")[1].replace("/", "-")


def orders():
    manifest = load(CONTROL / "manifest.json")
    inventory = load(CONTROL / "variant-gaps.json")
    source = ROOT / inventory["evidence"]
    require(pin(source) == inventory["evidence_sha256"], "Changed collection")
    urls = {row["canonical_url"] for row in load(source)}
    jobs = {j["job_id"]: j for j in manifest["jobs"]}
    selected = {}
    for k, j in jobs.items():
        raw = (ROOT / j["raw_path"]).read_bytes().decode()
        check_identity(j, raw)
        if NOTICE not in raw:
            continue
        require(j["canonical_url"] in urls, "Parent missing from collection")
        fields = parse(raw, j["canonical_url"], urls)
        candidates = parents(j, jobs)
        intro = raw.splitlines()[6]
        flags = [intro] if re.search(r"\b(must|limited|should|may need)\b", intro, re.I) else []
        selected[k] = dict(**j, raw=raw, variants=fields, parents=candidates, scope_flags=flags,
                           questions=[x for x in manifest["required_questions"] if x])
        require(any(valid_parent(selected[k], slug) for slug in candidates), "No unique owner")
    require(len(selected) == 49 and set(selected) == set(inventory["variants"]), "Cohort drift")
    require(sum(len(x["variants"]) for x in selected.values()) == 104, "Variant drift")
    return selected


def quotes(raw, lines):
    raw_lines = raw.splitlines()
    require(isinstance(lines, list) and 3 <= len(lines) <= 5 and
            all(type(i) is int and 5 <= i <= len(raw_lines) and raw_lines[i-1].strip()
                for i in lines) and len({raw_lines[i-1] for i in lines}) == len(lines),
            "Need three to five distinct quoted raw lines")
    return [dict(text=raw_lines[i-1], location=i) for i in lines]


def caption(order):
    lines = order["raw"].splitlines()
    category = ("Stripe Apps authentication methods" if order["canonical_url"].endswith("example")
                else "SDK versions")
    labels = ", ".join(v["label"] for v in order["variants"])
    return f"{lines[4][2:]} ({category} {labels}). {lines[6].rstrip('.')}. Variant details unverified."


def assemble(order, response, attempt):
    require(set(response) == {"lines", "q1", "q2", "disposition", "owner"}, "Worker schema")
    proof = quotes(order["raw"], response["lines"])
    require(response["disposition"] == "raw_reference" and valid_parent(order, response["owner"]),
            "Return this decision to the coordinator")
    require(all(isinstance(response[k], str) and response[k].strip() for k in ("q1", "q2")),
            "Both answers required")
    owner = response["owner"]
    choices = ", ".join(f"{v['label']} (?{v['url'].split('?')[1]}, {v['inventory']}, L{v['line']})"
                        for v in order["variants"])
    return dict(job_id=order["job_id"], attempt=attempt, quotes=proof,
                canonical_url=order["canonical_url"], raw_path=order["raw_path"],
                raw_sha256=order["raw_sha256"], complete_lines=[1, order["raw_lines"]],
                disposition=response["disposition"], needs_summary=False, target=owner,
                concept=order["parents"][owner]["topic"], navigation_caption=caption(order),
                variants=order["variants"],
                q1=f"{response['q1']} (L5–7). The index (L9–11) lists {choices}. "
                   "The linked implementations remain unverified.",
                q2=f"raw_reference under {owner}. {response['q2']} "
                   "Preserve the ordered options and collection gaps as navigation only. "
                   "These links establish no implementation change or removal.")
