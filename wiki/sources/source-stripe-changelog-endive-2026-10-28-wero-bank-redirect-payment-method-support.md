---
title: "Stripe — Adds support for the Wero bank redirect payment method"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-wero]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/wero-bank-redirect-payment-method-support"
raw_files:
  - "stripe-changelog-endive-2026-10-28-wero-bank-redirect-payment-method-support-2026-12-29.md"
---

## December 29, 2026 · Adds support for the Wero bank redirect payment method

Stripe’s October 28, 2026 API preview documents how to offer Wero bank redirects by including `wero` in `payment_method_types` when creating or updating a Payment Intent, Checkout Session or Payment Link. The release note limits this offer to customers in Belgium, France and Germany.

- Set `type` to `wero` when creating a Payment Method. Use Payment Method Configurations to control Wero display preferences.
- Check the API version in Workbench. For `2026-10-28.preview`, upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-10-28.preview` on API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used.
- The language-specific instructions direct SDK users to install the latest SDK, then perform the API upgrade in Workbench after testing. They give a 72-hour window to roll back the API version.
- The three-country customer limit belongs to the October preview note captured December 29, 2026. The later Wero overview summarized in the wiki also lists Luxembourg and the Netherlands. The capture date does not establish a rollout date or account eligibility.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-wero-bank-redirect-payment-method-support-2026-12-29|Adds support for the Wero bank redirect payment method, December 29]] · What’s new and Impact, lines 7–15. Changes, lines 17–89, lists REST API and SDK additions. Upgrade, lines 91–179, separates REST API instructions from the seven SDK procedures.

## Related

[[stripe]] · [[stripe-wero]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-wero-bank-redirect-payment-method-support-2026-12-29|December 29, 2026 · Adds support for the Wero bank redirect payment method]]

