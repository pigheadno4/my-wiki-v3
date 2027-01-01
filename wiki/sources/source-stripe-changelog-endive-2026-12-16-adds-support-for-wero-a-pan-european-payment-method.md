---
title: "Stripe — Adds support for Wero, a pan-European payment method"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-wero]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-wero-a-pan-european-payment-method"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-support-for-wero-a-pan-european-payment-method-2026-12-29.md"
---

## December 29, 2026 · Adds support for Wero, a pan-European payment method

Stripe’s `2026-12-16.endive` release adds `wero` for bank-redirect payments through Payment Intents, Checkout Sessions and payment links. The release note documents manual capture and limits Wero to customers in Belgium, France, Germany, Luxembourg and the Netherlands.

- Set `type` to `wero` when creating a `PaymentMethod`. The release note specifies `allowed_payment_method_types` when creating or updating a `PaymentIntent` or creating a Checkout Session, and `payment_method_types` when creating a payment link.
- Check the current API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-12-16.endive` with API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used.
- The language-specific SDK instructions also direct readers to perform the upgrade in Workbench and give a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-support-for-wero-a-pan-european-payment-method-2026-12-29|Adds support for Wero, a pan-European payment method, December 29]] · What’s new, lines 9–13. Impact, lines 17–19. Changes → REST API, lines 23–31. Upgrade → REST API, lines 97–104, and language-specific SDK instructions, lines 108–181.

## Related

[[stripe]] · [[stripe-wero]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-support-for-wero-a-pan-european-payment-method-2026-12-29|December 29, 2026 · Adds support for Wero, a pan-European payment method]]

