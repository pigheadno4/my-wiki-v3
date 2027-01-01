"""Fail closed on an Adyen role packet that differs from its pre-render evidence order."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from hashlib import sha256
import json
from pathlib import PurePosixPath
import re


def digest(data):
    return sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def require(condition, context):
    if not condition:
        raise ValueError(context)


def numbered(text):
    return "\n".join(f"{n}\t{line}" for n, line in enumerate(text.splitlines(), 1))


@dataclass(frozen=True)
class Capture:
    owner: str
    version: str
    path: str
    url: str
    date: str
    raw_sha: str
    rendered_sha: str
    length: int

    @classmethod
    def bind(cls, job, version, raw):
        path, url = job[version + "_path"], job["canonical_url"]
        pin = job[version + "_sha256"]
        require(digest(raw) == pin, "Changed raw bytes " + path)
        day = PurePosixPath(path).stem
        origin = "https://docs.adyen.com/"
        require(url.startswith(origin) and job["url"] == url + ".md", "Capture URL " + url)
        relative = url[len(origin):].rstrip("/") or "index"
        if not relative.startswith("api-explorer/"):
            relative = "docs/" + relative
        require(path == f"raw/adyen/{relative}/{day}.md" and ".." not in PurePosixPath(path).parts
                and date.fromisoformat(day).isoformat() == day, "Capture path or date " + path)
        require(raw.splitlines()[:2] == [f"<!-- Source URL: {job['url']} -->",
                                         f"<!-- Fetched: {day} -->"], "Capture headers " + path)
        text = numbered(raw)
        return cls(job["job_id"], version, path, url, day, pin, digest(text), len(text))

    def token(self):
        return [self.owner, self.path, self.raw_sha, self.rendered_sha]


@dataclass(frozen=True)
class Dispatch:
    order: str
    prompt_sha256: str
    contract_sha256: str
    files: tuple[tuple[str, str], ...]


HEADER = re.compile(r"^1\t<!-- Source URL: (\S+) -->\n2\t<!-- Fetched: (\S+) -->$", re.M)


@dataclass(frozen=True)
class EvidenceOrder:
    """Freeze complete owner pairs and named, independently prepared passages before rendering."""
    order: str
    captures: tuple[Capture, ...]
    required: tuple[tuple[str, str], ...]
    scope: str

    def __post_init__(self):
        paths = [c.path for c in self.captures]
        labels = [name for name, _ in self.required]
        require(self.order and self.scope and (paths or labels), "Empty evidence order")
        require(len(paths) == len(set(paths)) and len(labels) == len(set(labels))
                and all(name and text for name, text in self.required), "Duplicate or empty evidence")

    def fingerprint(self):
        return digest(json.dumps([self.order, self.scope, [c.token() for c in self.captures],
                                  [(name, digest(t)) for name, t in self.required]]))

    def verify(self, prompt):
        """Pass this exact string to the role. A rejected packet never acquires a slot."""
        seen = list(HEADER.finditer(prompt))
        require(len(seen) == len(self.captures) == prompt.count("\n1\t<!-- Source URL: "),
                "Missing, malformed or unexpected complete capture")
        for match, cap in zip(seen, self.captures, strict=True):
            start = match.start()
            end = start + cap.length
            label = prompt[prompt.rfind("\n", 0, start - 1) + 1:start - 1]
            version = "earlier" if cap.version == "previous" else "current"
            require(label in (cap.path, cap.url, f"Complete {version} capture " + cap.path)
                    and match.groups() == (cap.url + ".md", cap.date),
                    "Wrong owner, operation, date or position " + cap.path)
            require(prompt[end:end + 1] in ("", "\n") and not re.match(r"\n\d+\t", prompt[end:end+32])
                    and digest(prompt[start:end]) == cap.rendered_sha, "Changed numbered body " + cap.path)
        for label, expected in self.required:
            require(expected in prompt, "Missing or changed passage " + label)
        return Dispatch(self.order, digest(prompt), self.fingerprint(),
                        tuple((c.path, c.raw_sha) for c in self.captures))


class EvidenceIndex:
    """One immutable campaign snapshot. Rebuild on any changed capture, scope or chapter."""

    def __init__(self, jobs, raw, history):
        self.jobs, self.raw, self.history = jobs, raw, history
        self.pairs, self.priors = {}, {}
        paths = set()
        for owner, j in jobs.items():
            require(owner == j["job_id"], "Owner mismatch")
            versions = ("previous", "raw") if j.get("previous_path") else ("raw",)
            require(set(raw[owner]) == set(versions), "Incomplete or extra date " + owner)
            pair = tuple(Capture.bind(j, v, raw[owner][v]) for v in versions)
            require(len(pair) == 1 or pair[0].date < pair[1].date, "Capture chronology " + owner)
            for c in pair:
                require(c.path not in paths, "Ambiguous capture " + c.path)
                paths.add(c.path)
            if j.get("source_sha256"):
                require(digest(history[owner]) == j["source_sha256"], "Historical drift " + owner)
                self.priors[owner] = numbered(history[owner])
            else:
                require(owner not in history, "Unexpected chapter " + owner)
            self.pairs[owner] = pair

    def source(self, order, owner, scope, *, related=(), required=()):
        """Use the authorized dependency list, independent of the rendered attachments."""
        captures = tuple(c for key in (owner, *related) for c in self.pairs[key])
        sections = tuple(required)
        if owner in self.priors:
            sections += (("earlier wiki chapter", self.priors[owner]),)
        return EvidenceOrder(order, captures, sections, scope)

    def combined(self, order, scope, owners, complete, supplement, *, required):
        """Verify exact full/excerpt selection against the approved prepared contributions."""
        require(owners and len(set(owners)) == len(owners) and set(complete) <= set(owners),
                "Unknown or duplicate contributors")
        require(all(k in complete for k in owners if len(owners) == 1 or len(self.pairs[k]) == 1),
                "A singleton or new contributor needs its full evidence")
        files = tuple(c for k in owners if k in complete for c in self.pairs[k])
        return EvidenceOrder(order, files, (*required, ("combined supplement", supplement)), scope)
