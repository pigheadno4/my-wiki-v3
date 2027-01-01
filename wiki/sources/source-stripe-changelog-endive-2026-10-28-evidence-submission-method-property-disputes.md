---
title: "Stripe — Adds the evidence submission method property to Disputes"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-disputes]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/evidence-submission-method-property-disputes"
raw_files:
  - "stripe-changelog-endive-2026-10-28-evidence-submission-method-property-disputes-2026-12-29.md"
---

## December 29, 2026 · Adds the evidence submission method property to Disputes

Stripe’s October 28, 2026 Endive release documents a read-only `evidence_details.submission_method` field on Dispute objects and in all `charge.dispute.*` webhook events. It reports how evidence was submitted for the original chargeback, even after an appeal.

- `manual` means evidence was submitted manually, `smart_disputes` means it was submitted through Smart Disputes and `not_submitted` means it hasn’t been submitted. The field is always present in `evidence_details` for API version `2026-10-28.endive`.
- Check your API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive` with API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.
- The language-specific SDK instructions include completing the upgrade in Workbench and allow 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-evidence-submission-method-property-disputes-2026-12-29|Adds the evidence submission method property to Disputes, December 29]] · What’s new, lines 9–17. Impact, line 21. Changes, lines 25–71. Upgrade, REST API lines 75–84 and SDK instructions lines 86–161.

## Related

[[stripe]] · [[stripe-disputes]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-evidence-submission-method-property-disputes-2026-12-29|December 29, 2026 · Adds the evidence submission method property to Disputes]]

