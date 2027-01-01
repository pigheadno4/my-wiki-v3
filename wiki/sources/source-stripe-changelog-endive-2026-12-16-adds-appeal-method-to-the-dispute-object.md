---
title: "Stripe — Adds appeal method to the Dispute object"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-disputes]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-appeal-method-to-the-dispute-object"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-appeal-method-to-the-dispute-object-2026-12-29.md"
---

## December 29, 2026 · Adds appeal method to the Dispute object

Stripe API `2026-12-16.endive` adds `Dispute.evidence_details.appeal_method` to report whether a dispute has reached the appeal stage and how the appeal was submitted. Read `evidence_details.submission_method` separately for the original chargeback response.

The appeal field distinguishes manual submission, automatic submission through Smart Disputes and unsubmitted appeals. Preserve all four values, including the distinction between `not_submitted` and `not_applicable`.

Check the API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-12-16.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK instructions give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-appeal-method-to-the-dispute-object-2026-12-29|Adds appeal method to the Dispute object, December 29]] · What’s new, lines 7–11. Impact, lines 13–15. Changes, lines 17–65 for REST and SDK field names. Upgrade, lines 67–155 for version selection, SDK releases, testing and rollback.

## Related

[[stripe]] · [[stripe-disputes]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-appeal-method-to-the-dispute-object-2026-12-29|December 29, 2026 · Adds appeal method to the Dispute object]]

