import hashlib
import unittest
from pathlib import Path

from scripts.stripe_ingest_selectors import extract


class SelectorTests(unittest.TestCase):
    def candidate(self, slug, change=lambda s: s, **overrides):
        root = Path(__file__).resolve().parents[1]
        raw = change((root / "raw" / f"stripe-{slug}-2026-11-07.md").read_text())
        owner = {"front-end": "apps-build-ui", "back-end": "apps-build-backend",
                 "full-stack": "apps"}.get(slug.removeprefix("stripe-apps-").removesuffix("-app-example"),
                                          "apps-components")
        url = raw.splitlines()[0].removeprefix("<!-- Source URL: ").removesuffix(" -->")
        parent = "source-stripe-" + owner
        page = (root / "wiki/sources" / (parent + ".md")).read_bytes()
        digest = lambda b: hashlib.sha256(b).hexdigest()
        job = dict(canonical_url=url, raw_sha256=digest(raw.encode()), raw_lines=len(raw.splitlines()),
                   raw_bytes=len(raw.encode()), job_id=slug, raw_path=f"raw/stripe-{slug}-2026-11-07.md")
        args = dict(job=job, raw=raw, inventory={url}, parents={parent: (digest(page), page)})
        return extract(**(args | overrides))

    def test_both_app_examples(self):
        for kind, suffix in (("front-end", "-build-ui"), ("back-end", "-build-backend"), ("full-stack", "")):
            c = self.candidate(f"stripe-apps-{kind}-app-example")
            self.assertEqual(c["target"], "source-stripe-apps" + suffix)
            self.assertEqual(len(c["variant_labels"]), 3)
            self.assertIn("app-auth-type=rak", c["q1"])

    def test_component(self):
        self.assertEqual(len(self.candidate("stripe-apps-components-box")["variants"]), 2)

    def test_substantive_or_wrong_query(self):
        self.assertIsNone(self.candidate("stripe-js-elements-payment-request-button"))
        for word in (" in private preview", " only", " and must migrate"):
            self.assertIsNone(self.candidate("stripe-apps-front-end-app-example",
                                            lambda s: s.replace("interface.", "interface" + word + ".")))
        self.assertIsNone(self.candidate("stripe-apps-full-stack-app-example",
                                        lambda s: s.replace("=rak", "=oauth")))

    def test_missing_owner_and_drift(self):
        self.assertIsNone(self.candidate("stripe-apps-front-end-app-example", parents={}))
        with self.assertRaises(ValueError):
            self.candidate("stripe-apps-front-end-app-example", inventory=set())
        with self.assertRaises(ValueError):
            self.candidate("stripe-apps-front-end-app-example",
                           parents={"source-stripe-apps-build-ui": ("wrong", b"changed")})
