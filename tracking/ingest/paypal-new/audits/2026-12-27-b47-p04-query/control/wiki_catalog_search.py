"""Local discovery in the PayPal and Braintree catalogs. Results are navigation only.

Use from the wiki root, e.g. python3 scripts/wiki_catalog_search.py braintree
"Venmo client JavaScript v3" "Venmo client iOS v7". Build once per group.
"""
from __future__ import annotations

import argparse
import math
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from .validate_wiki import parse_frontmatter, split_frontmatter
else:
    from validate_wiki import parse_frontmatter, split_frontmatter

ROOT = Path(__file__).resolve().parents[1]
PROVIDERS = ("braintree", "paypal")
ROW = re.compile(r"^- \[\[((?:source-|raw/)[^|\]]+)")
SKIP = frozenset("a about an and are at by for from in into of on or the to using with your source portal developer".split())
PLATFORMS = frozenset("node javascript ios android php python ruby java dotnet".split())


def words(label):
    value = unicodedata.normalize("NFKD", label.casefold()).encode("ascii", "ignore").decode()
    value = re.sub(r"\bnode[. -]js\b", "node", value)
    value = re.sub(r"\b3[\s-]?d[\s-]?secure\b", "3ds", value)
    value = re.sub(r"\bjs\b", "javascript", value)
    return [w for w in re.findall("[a-z0-9]+", value) if w not in SKIP]


def raw_path(root, raw):
    base = (root / "raw").resolve()
    path = (base / raw).resolve()
    if not path.is_relative_to(base) or path.suffix != ".md" or not path.is_file():
        return None
    return path


def first_heading(root, raw):
    """Read only a local Markdown heading. Never follow a URL or a path outside raw."""
    path = raw_path(root, raw)
    if path is None:
        return ""
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            if line.startswith("# "):
                return line[2:].strip()
    return ""


def variants(tokens):
    return (PLATFORMS.intersection(tokens), {w for w in tokens if re.fullmatch(r"v\d+", w)})


class Catalog:
    """BM25 over a provider's navigation rows with optional raw H1 and SDK signals."""

    def __init__(self, provider, root=ROOT, *, headings=True):
        if provider not in PROVIDERS:
            raise ValueError("Unknown provider")
        names = defaultdict(list)
        wiki = root / "wiki"
        for path in (wiki / "sources").rglob("source-*.md"):
            names[path.stem].append(path)
        docs = {}
        self.paths = {}
        self.routes = {}
        for line in (wiki / f"{provider}-index.md").read_text().splitlines():
            match = ROW.match(line)
            if not match:
                continue
            slug = match[1]
            if slug in docs:
                raise ValueError(f"Duplicate catalog entry for {slug}")
            if slug.startswith("raw/"):
                raw = slug[4:] + ".md"
                if raw_path(root, raw) is None:
                    raise ValueError(f"Check direct route for {slug}")
                self.paths[slug] = slug + ".md"
            else:
                if len(names[slug]) != 1:
                    raise ValueError(f"Check catalog owner for {slug}")
                path = names[slug][0]
                self.paths[slug] = str(path.relative_to(root))
                meta = parse_frontmatter(split_frontmatter(path.read_text())[0] or "")
                captures = meta.get("raw_files", [])
                raw = captures[0] if captures else ""
            label = line
            if headings and raw:
                label += " " + first_heading(root, raw)
            docs[slug] = Counter(words(label))
            # Use route tokens. Incidental versions in captions are not routing signals.
            self.routes[slug] = variants(words(slug))
        if not docs:
            raise ValueError(f"Empty catalog for {provider}")
        size = len(docs)
        avg = sum(sum(d.values()) for d in docs.values()) / size
        freq = Counter(term for d in docs.values() for term in d)
        self.index = defaultdict(list)
        for slug, doc in docs.items():
            k = 1.2 * (0.25 + 0.75 * sum(doc.values()) / avg)
            for term, tf in doc.items():
                idf = math.log(1 + (size - freq[term] + 0.5) / (freq[term] + 0.5))
                self.index[term].append((slug, idf * tf * 2.2 / (tf + k)))

    def rank(self, query, *, prefer_route=True):
        terms = dict.fromkeys(words(query))
        scores = defaultdict(float)
        for term in terms:
            for slug, weight in self.index.get(term, ()):
                scores[slug] += weight
        if prefer_route:
            # Boost explicit single variants. Never discard another edition or an overview.
            for axis, requested in enumerate(variants(terms)):
                if len(requested) == 1:
                    token = next(iter(requested))
                    for slug in scores:
                        if token in self.routes[slug][axis]:
                            scores[slug] += 2.0
        return sorted(scores, key=lambda s: (-scores[s], s))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=PROVIDERS)
    parser.add_argument("query", nargs="+")
    parser.add_argument("-k", type=int, default=5)
    parser.add_argument("--catalog-only", action="store_true", help="Compare the plain catalog ranking")
    args = parser.parse_args()
    if args.k < 1:
        parser.error("k must be positive")
    try:
        catalog = Catalog(args.provider, headings=not args.catalog_only)
    except (ValueError, OSError) as exc:
        parser.error(f"{exc}. Use the standard evidence search.")
    for query in args.query:
        print(query)
        hits = catalog.rank(query, prefer_route=not args.catalog_only)
        for rank, slug in enumerate(hits[:args.k], 1):
            print(f"{rank}. {catalog.paths[slug]}")
        if not hits:
            print("No match. Use the standard evidence search.")


if __name__ == "__main__":
    main()
