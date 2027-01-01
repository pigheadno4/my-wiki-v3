"""Local discovery in the Adyen, PayPal and Braintree catalogs. Results are navigation only.

Use from the wiki root, e.g. python3 scripts/wiki_catalog_search.py braintree
"Venmo client JavaScript v3" "Venmo client iOS v7". Build once per group.
"""
from __future__ import annotations

import argparse
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from .validate_wiki import parse_frontmatter, split_frontmatter
else:
    from validate_wiki import parse_frontmatter, split_frontmatter

ROOT = Path(__file__).resolve().parents[1]
PAIRED = ("braintree", "paypal")
PROVIDERS = (*PAIRED, "adyen")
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


def adyen_terms(label):
    # API identifiers can be written as a path, a camel-case name or plain language.
    label = re.sub(r"([a-z])([A-Z])", r"\1 \2", label)
    return [t for t in words(label) if t not in {"adyen", "docs", "2026"} | FILLER]


ADYEN_AXES = (
    PLATFORMS | {"web", "flutter", "native", "terminal", "online", "person"},
    {"component", "components", "drop", "hosted", "embedded"},
    {"platforms", "marketplaces", "capital", "issuing", "checkout", "management", "balances"},
    {"post", "get", "delete", "patch", "put"},
)


def adyen_axes(terms):
    return tuple(axis.intersection(terms) for axis in ADYEN_AXES)


FILLER = frozenset("""
    am as be been but can could did do does each has have how i if is it its
    me must my of our should so that their them then these they this was we
    were what when where which who why will would you
""".split())


def detail_terms(text):
    # Keep complete identifiers and SDK names. Also index camel-case components.
    components = re.findall(r"\b[a-z]+(?:[A-Z][a-z]+)+\b", text)
    if components:
        text += " " + re.sub(r"([a-z])([A-Z])", r"\1 \2", " ".join(components))
    for word in words(text):
        if word in FILLER:
            continue
        if len(word) > 4 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
            word = word[:-1]
        yield word


def build_index(docs):
    size = len(docs)
    avg = sum(sum(d.values()) for d in docs.values()) / size or 1
    freq = Counter(term for d in docs.values() for term in d)
    index = defaultdict(list)
    for slug, doc in docs.items():
        k = 1.2 * (0.25 + 0.75 * sum(doc.values()) / avg)
        for term, tf in doc.items():
            idf = math.log(1 + (size - freq[term] + 0.5) / (freq[term] + 0.5))
            index[term].append((slug, idf * tf * 2.2 / (tf + k)))
    return index


class Catalog:
    """BM25 over a provider's navigation rows with optional raw H1 and SDK signals."""

    def __init__(self, provider, root=ROOT, *, headings=True, multi=False):
        if provider not in PROVIDERS:
            raise ValueError("Unknown provider")
        names = defaultdict(list)
        wiki = root / "wiki"
        for path in (wiki / "sources").rglob("source-*.md"):
            names[path.stem].append(path)
        docs = {}
        details = {}
        self.captures = {}
        self.adyen = provider == "adyen"
        self.terms = adyen_terms if self.adyen else words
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
                path = raw_path(root, raw)
                if path is None:
                    raise ValueError(f"Check direct route for {slug}")
                self.paths[slug] = slug + ".md"
                captures = [raw]
                if multi:
                    body = path.read_text()
            else:
                if len(names[slug]) != 1:
                    raise ValueError(f"Check catalog owner for {slug}")
                path = names[slug][0]
                self.paths[slug] = str(path.relative_to(root))
                frontmatter, body = split_frontmatter(path.read_text())
                meta = parse_frontmatter(frontmatter or "")
                captures = meta.get("raw_files", [])
                raw = captures[0] if captures else ""
            # Repository capsules have their own evidence order and version selection.
            repository = slug.startswith("source-github-")
            self.captures[slug] = [] if repository else captures
            label = line
            if self.adyen and headings and not slug.startswith("raw/"):
                # Index the wiki title once per batch. Never use the probe's raw heading.
                label += " " + (meta.get("title") or "")
            elif headings and raw:
                label += " " + first_heading(root, raw)
            docs[slug] = Counter(self.terms(label))
            if multi:
                # Search prose for complementary evidence, without counting
                # outgoing catalog links and lists of captures as factual text.
                prose = "" if repository else re.split(
                    r"(?m)^## (?:Related|Raw Sources|Historical snapshot)\b", body, maxsplit=1)[0]
                details[slug] = Counter(detail_terms(label + "\n" + prose))
            # Use route tokens. Incidental versions in captions are not routing signals.
            self.routes[slug] = adyen_axes(self.terms(slug)) if self.adyen else variants(words(slug))
        if not docs:
            raise ValueError(f"Empty catalog for {provider}")
        self.index = build_index(docs)
        self.details = build_index(details) if multi else None
        self.root = root

    def _scores(self, terms, prefer_route):
        scores = defaultdict(float)
        for term in terms:
            for slug, weight in self.index.get(term, ()):
                scores[slug] += weight
        if prefer_route:
            # Boost explicit single variants. Never discard another edition or an overview.
            for axis, requested in enumerate(adyen_axes(terms) if self.adyen else variants(terms)):
                if len(requested) == 1:
                    token = next(iter(requested))
                    for slug in scores:
                        if token in self.routes[slug][axis]:
                            scores[slug] += 2.0
        return scores

    def rank(self, query, *, prefer_route=True):
        scores = self.scores(query, prefer_route=prefer_route)
        return sorted(scores, key=lambda s: (-scores[s], s))

    def rank_multi(self, query):
        """Combine route relevance with evidence terms for a whole question."""
        scores = self.scores(query, multi=True)
        return sorted(scores, key=lambda s: (-scores[s], s))

    def scores(self, query, *, multi=False, prefer_route=True):
        scores = self._scores(dict.fromkeys(self.terms(query)), prefer_route)
        if not multi:
            return scores
        if self.details is None:
            raise ValueError("Build the catalog with multi=True")
        # Favor specific details over route words, which occur in both fields.
        for term in dict.fromkeys(detail_terms(query)):
            for slug, weight in self.details.get(term, ()):
                scores[slug] += 2 * weight
        return scores

    def raw_candidates(self, slug):
        for capture in self.captures[slug]:
            path = raw_path(self.root, capture)
            if path is None:
                raise ValueError(f"Check capture for {slug}")
            yield str(path.relative_to(self.root.resolve()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=(*PROVIDERS, "both"))
    parser.add_argument("query", nargs="*")
    parser.add_argument("-k", type=int, default=5)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--catalog-only", action="store_true", help="Compare the plain catalog ranking")
    mode.add_argument("--multi", action="store_true", help="Search source prose as well as routes")
    parser.add_argument("--stdin", action="store_true", help="Read one question or phrase per line")
    parser.add_argument("--show-raw", action="store_true", help="Include local capture candidates")
    args = parser.parse_intermixed_args()
    if args.k < 1:
        parser.error("k must be positive")
    if args.stdin:
        args.query.extend(line.strip() for line in sys.stdin if line.strip())
    if not args.query:
        parser.error("provide a query or nonempty --stdin input")
    try:
        providers = PAIRED if args.provider == "both" else (args.provider,)
        catalogs = {p: Catalog(p, headings=not args.catalog_only, multi=args.multi) for p in providers}
        for query in dict.fromkeys(args.query):
            print(query)
            for provider, catalog in catalogs.items():
                if len(catalogs) > 1:
                    print(f"[{provider}]")
                hits = (catalog.rank_multi(query) if args.multi else
                        catalog.rank(query, prefer_route=not args.catalog_only))
                for rank, slug in enumerate(hits[:args.k], 1):
                    print(f"{rank}. {catalog.paths[slug]}")
                    if args.show_raw and not slug.startswith("raw/"):
                        try:
                            candidates = list(catalog.raw_candidates(slug))
                        except ValueError:
                            candidates = []
                        if not candidates:
                            print("   Check the source and its evidence route.")
                        for candidate in candidates:
                            print(f"   {candidate}")
                if not hits:
                    print("No match. Use the standard evidence search.")
    except (ValueError, OSError) as exc:
        parser.error(f"{exc}. Use the standard evidence search.")


if __name__ == "__main__":
    main()
