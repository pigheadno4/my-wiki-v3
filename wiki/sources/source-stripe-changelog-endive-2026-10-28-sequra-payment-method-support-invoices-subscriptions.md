---
title: "Stripe — Adds support for the SeQura payment method for invoices and subscriptions"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/sequra-payment-method-support-invoices-subscriptions"
raw_files:
  - "stripe-changelog-endive-2026-10-28-sequra-payment-method-support-invoices-subscriptions-2026-12-29.md"
---

## December 29, 2026 · Adds support for the SeQura payment method for invoices and subscriptions

Stripe API `2026-10-28.endive` adds `sequra` to `payment_settings.payment_method_types` for invoices and subscriptions using `send_invoice`. Customers in Spain can pay in installments and must authorize each invoice separately on the hosted invoice page.

- SeQura is single-use. You can’t save it for future payments or use it with `charge_automatically`.
- The REST API change covers Invoice and Subscription create and update requests and both object representations. The release lists no change to the Ruby or .NET SDKs.
- For the API upgrade, check your version in Workbench, upgrade to the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-sequra-payment-method-support-invoices-subscriptions-2026-12-29|Adds support for the SeQura payment method for invoices and subscriptions, December 29]] · What’s new and Impact, lines 9–15. Changes, lines 17–61. Upgrade, REST API, lines 65–74.

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-sequra-payment-method-support-invoices-subscriptions-2026-12-29|December 29, 2026 · Adds support for the SeQura payment method for invoices and subscriptions]]

