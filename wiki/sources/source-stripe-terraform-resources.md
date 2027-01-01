---
title: "Stripe — Terraform provider supported resources"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terraform/resources"
raw_files:
  - "stripe-terraform-resources-2026-11-07.md"
tags: [stripe, terraform]
---

## Overview

The November 7, 2026 capture catalogued 11 Stripe Terraform provider resources, with HCL starting examples, field descriptions and links to API references. It covered billing, discounts, customers, entitlements, products, prices, shipping, tax and event delivery (L5–L13, L51–L53, L85–L87, L139–L141, L161–L163, L195–L197, L252–L254, L309–L311, L347–L349, L377–L379, L401–L403).

## Key takeaways and detail locators

- Billing meters aggregated events using `count`, `sum` or `last`. Every configured dimension key had to appear in the event payload, and customer mapping required `by_id` (L37–L49).
- Coupons required `amount_off` when `percent_off` was absent and vice versa. A fixed discount required a positive integer amount and a currency. A percentage had to be greater than zero and at most 100. Subscription discounts defaulted to `once`, with a positive `duration_in_months` required only for `repeating` (L69–L77).
- Customer invoice settings referenced a payment method attached to the customer. Entitlements features used a unique lookup key of up to 80 characters. Product statement descriptors applied only to subscription payments (L122–L127, L152–L159, L173–L184).
- Prices referenced a product ID and covered both one-time and recurring purchases. The monthly USD example illustrated that dependency. Prices used supported lowercase ISO currency codes, and `currency_options.tiers` required `billing_scheme` to be `tiered`. Recurring prices distinguished licensed from metered usage, with `recurring.meter` identifying the usage meter (L195–L212, L220–L233, L242–L250).
- Multiple promotion codes could share a promotion. Customers could redeem codes while updating subscriptions in the portal if the portal configuration enabled them. The coupon example referenced a coupon ID. Code restrictions covered customer or account eligibility, first transactions and currency-specific minimum purchases. A code’s redemption cap could not exceed the coupon’s cap when set (L252–L282, L290–L307).

> [!warning] Contradiction
> The coupon table named the redemption deadline `redeem_by`, while the promotion code table required `expires_at` to precede the coupon’s `redeems_by` when set. The catalogue did not resolve the spelling discrepancy (L78, L297).

- Shipping rates specified positive delivery estimate values and non-negative fixed amounts in cents. Tax rates applied to invoices, subscriptions and Checkout Sessions, with fields for inclusive treatment and jurisdiction (L327–L345, L347–L349, L361–L375).
- `stripe_webhook_endpoint` configured a URL and enabled events for notifications about the Stripe account or connected accounts. Its `api_version` overrode the account’s default version for event generation (L377–L399).
- `stripe_v2_core_event_destination` supported event filtering and routing from connected accounts. The `webhook_endpoint` type required `webhook_endpoint.url`. The `amazon_eventbridge` type required both `amazon_eventbridge.aws_account_id` and `amazon_eventbridge.aws_region`. For snapshot payloads, `snapshot_api_version` specified the rendering version (L401–L415, L420–L435).

## Related

- [[stripe]]
- [[stripe-terraform]]

## Raw Sources

- [[raw/stripe-terraform-resources-2026-11-07|terraform/resources · 2026-11-07]]
