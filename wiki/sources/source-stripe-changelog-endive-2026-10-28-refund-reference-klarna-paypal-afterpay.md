---
title: "Stripe — Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-refunds]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/refund-reference-klarna-paypal-afterpay"
raw_files:
  - "stripe-changelog-endive-2026-10-28-refund-reference-klarna-paypal-afterpay-2026-12-29.md"
---

## December 29, 2026 · Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay

Stripe API `2026-10-28.endive` adds read-only provider refund references and their availability states to `Refund.destination_details` for Klarna, PayPal, and Afterpay Clearpay. Integrations can read these fields in Refund creation and retrieval responses and in `refund.created` and `refund.updated` events without contacting Stripe support.

- Read `reference` and `reference_status` under the applicable `klarna`, `paypal`, or `afterpay_clearpay` branch. The provider assigns the ID. Its status can be `pending`, `available`, or `unavailable` and describes reference availability, not refund completion.
- Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used.
- The language-specific SDK instructions describe a 72-hour rollback window after the Workbench upgrade. The December 29, 2026 capture carries no preview label.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-refund-reference-klarna-paypal-afterpay-2026-12-29|Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay, December 29]] · What’s new, lines 7–11. Impact, lines 13–15. Changes, lines 17–65, including REST API field paths at line 23. Upgrade, lines 67–155, including REST API steps at lines 71–76 and SDK-specific Workbench rollback instructions at lines 87–153.

## Related

[[stripe]] · [[stripe-refunds]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-refund-reference-klarna-paypal-afterpay-2026-12-29|December 29, 2026 · Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay]]

