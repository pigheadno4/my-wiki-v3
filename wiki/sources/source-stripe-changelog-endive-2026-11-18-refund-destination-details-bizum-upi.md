---
title: "Stripe — Adds refund reference tracking for Bizum and UPI"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-refunds]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/refund-destination-details-bizum-upi"
raw_files:
  - "stripe-changelog-endive-2026-11-18-refund-destination-details-bizum-upi-2026-12-29.md"
---

## December 29, 2026 · Adds refund reference tracking for Bizum and UPI

Stripe’s `2026-11-18.endive` release documents read-only refund references under `Refund.destination_details.bizum` and `Refund.destination_details.upi`. Integrators can retrieve the provider’s reference through the API without contacting Stripe support and share it when available so customers can trace refunds with their banks, even after a refund fails.

- Refund creation and retrieval responses and the `refund.updated` and `refund.failed` events carry the method-specific fields. Check `reference_status` for `pending`, `available` or `unavailable` before sharing `reference`. These states describe the reference, not the refund outcome.
- Check the API version in Workbench. Upgrade to the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK instructions document a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-refund-destination-details-bizum-upi-2026-12-29|Adds refund reference tracking for Bizum and UPI, December 29]] · What’s new, lines 9–11. Impact, line 15. Changes, lines 19–65. Upgrade, REST API lines 69–78 and SDK-specific versions and rollback instructions lines 80–155.

## Related

[[stripe]] · [[stripe-refunds]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-refund-destination-details-bizum-upi-2026-12-29|December 29, 2026 · Adds refund reference tracking for Bizum and UPI]]

