import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.wiki_catalog_search import Catalog, first_heading, main, words


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.raw = self.root / "raw/braintree"
        self.sources = self.root / "wiki/sources/braintree"
        self.raw.mkdir(parents=True)
        self.sources.mkdir(parents=True)
        self.index = self.root / "wiki/braintree-index.md"
        self.index.write_text(
            "- [[source-fx-ios-v7]] - Rates\n"
            "- [[source-fx-android-v5]] - Rates\n"
            "- [[raw/braintree/pinless|PINless debit search]]\n"
        )
        (self.raw / "pinless.md").write_text("## GraphQL example\n")
        for sdk in ("ios-v7", "android-v5"):
            (self.sources / f"source-fx-{sdk}.md").write_text(
                "---\ntype: source\nraw_files:\n"
                f'  - "braintree/{sdk}.md"\n  - "braintree/older.md"\n---\n'
            )
            (self.raw / f"{sdk}.md").write_text("<!-- dated -->\n# Currency exchange\n")
        (self.raw / "older.md").write_text("# Superseded\n")

    def test_primary_only_and_plain_fallback(self):
        index = Catalog("braintree", self.root)
        self.assertEqual(len(index.rank("exchange")), 2)
        self.assertEqual(index.rank("superseded"), [])
        self.assertEqual(Catalog("braintree", self.root, headings=False).rank("exchange"), [])

    def test_undated_navigation_without_heading(self):
        index = Catalog("braintree", self.root)
        self.assertEqual(index.rank("PINless search"), ["raw/braintree/pinless"])
        self.assertEqual(index.paths["raw/braintree/pinless"], "raw/braintree/pinless.md")
        (self.raw / "pinless.md").unlink()
        with self.assertRaisesRegex(ValueError, "direct route"):
            Catalog("braintree", self.root)

    def test_route_preference_preserves_competing_variants(self):
        index = Catalog("braintree", self.root)
        self.assertEqual(index.rank("exchange iOS v7"), ["source-fx-ios-v7", "source-fx-android-v5"])
        query = "exchange iOS v7 and Android v5"
        self.assertEqual(index.rank(query), index.rank(query, prefer_route=False))
        self.assertEqual(words("Node.js 3-D Secure JS"), ["node", "3ds", "javascript"])

    def test_path_escape(self):
        (self.root / "outside.md").write_text("# Other\n")
        self.assertEqual(first_heading(self.root, "../outside.md"), "")
        (self.raw / "bad.md").symlink_to(self.root / "outside.md")
        self.assertEqual(first_heading(self.root, "braintree/bad.md"), "")

    def test_duplicate_catalog_or_owner(self):
        (self.sources.parent / "source-fx-ios-v7.md").write_text("duplicate")
        with self.assertRaisesRegex(ValueError, "owner"):
            Catalog("braintree", self.root)
        (self.sources.parent / "source-fx-ios-v7.md").unlink()
        self.index.write_text(self.index.read_text() * 2)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            Catalog("braintree", self.root)

    def test_unknown_provider(self):
        with self.assertRaisesRegex(ValueError, "provider"):
            Catalog("../other", self.root)

    def test_multi_finds_complementary_prose_without_changing_title_ranking(self):
        a = self.sources / "source-fx-ios-v7.md"
        b = self.sources / "source-fx-android-v5.md"
        a.write_text(a.read_text() + "## Details\nKeep the exchangeRateQuoteId.\n")
        b.write_text(b.read_text() + "## Usage\nQuotes expire at midnight.\n## Related\nNorway")
        plain = Catalog("braintree", self.root)
        index = Catalog("braintree", self.root, multi=True)
        self.assertEqual(plain.rank("exchange iOS v7"), index.rank("exchange iOS v7"))
        self.assertEqual(plain.rank("midnight"), [])
        self.assertEqual(index.rank_multi("midnight"), [b.stem])
        self.assertEqual(index.rank_multi("exchangeRateQuoteId")[0], a.stem)
        self.assertEqual(set(index.rank_multi("quote")), {a.stem, b.stem})
        self.assertEqual(index.rank_multi("Norway"), [])
        self.assertEqual(index.rank_multi("Superseded"), [])
        with self.assertRaisesRegex(ValueError, "multi=True"):
            plain.rank_multi("midnight")

    def test_direct_page_search_and_capture_identity(self):
        index = Catalog("braintree", self.root, multi=True)
        self.assertEqual(index.rank_multi("GraphQL"), ["raw/braintree/pinless"])
        self.assertEqual(list(index.raw_candidates("source-fx-ios-v7")),
                         ["raw/braintree/ios-v7.md", "raw/braintree/older.md"])
        (self.raw / "older.md").unlink()
        (self.raw / "older.md").symlink_to(self.sources / "source-fx-ios-v7.md")
        with self.assertRaisesRegex(ValueError, "Check capture"):
            list(index.raw_candidates("source-fx-ios-v7"))

    def test_batch_keeps_provider_limits_and_deduplicates_queries(self):
        (self.root / "wiki/paypal-index.md").write_text("- [[source-fx-android-v5]] - Rates\n")
        args = ["search", "both", "--multi", "--stdin", "-k", "1", "--show-raw"]
        def create(provider, **kwargs):
            return Catalog(provider, self.root, **kwargs)
        with patch("scripts.wiki_catalog_search.Catalog", side_effect=create) as build, \
             patch("sys.argv", args), patch("sys.stdin", io.StringIO("iOS v7 rates\n\niOS v7 rates\nGraphQL\n")), \
             contextlib.redirect_stdout(io.StringIO()) as stream:
            main()
        result = stream.getvalue()
        self.assertEqual(build.call_count, 2)
        self.assertEqual(result.count("iOS v7 rates"), 1)
        self.assertEqual(result.count("[paypal]"), 2)
        self.assertIn("[braintree]\n1. wiki/sources/braintree/source-fx-ios-v7.md", result)
        self.assertIn("[paypal]\n1. wiki/sources/braintree/source-fx-android-v5.md", result)
        self.assertIn("raw/braintree/ios-v7.md", result)
        self.assertIn("[paypal]\nNo match.", result)

    def test_cli_requires_nonempty_input_and_one_mode(self):
        for flags in (["--stdin"], ["--multi", "--catalog-only", "Rates"]):
            with patch("sys.argv", ["search", "both", *flags]), \
                 patch("sys.stdin", io.StringIO("\n")), contextlib.redirect_stderr(io.StringIO()), \
                 self.assertRaises(SystemExit) as error:
                main()
            self.assertEqual(error.exception.code, 2)

    def test_repository_capsules_require_separate_routing(self):
        repo = self.sources / "source-github-example.md"
        repo.write_text("---\nraw_files:\n  - braintree/older.md\n---\nBoxedChocolate\n")
        self.index.write_text("- [[source-github-example]] - Rates\n")
        index = Catalog("braintree", self.root, multi=True)
        self.assertEqual(index.rank_multi("BoxedChocolate"), [])
        self.assertEqual(list(index.raw_candidates(repo.stem)), [])
