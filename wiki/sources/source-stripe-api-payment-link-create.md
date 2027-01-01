---
title: "Stripe — Create a Payment Link"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment-link/create"
raw_files:
  - "stripe-api-payment-link-create-2026-12-29.md"
  - "stripe-changelog-acacia-2024-09-30-payment-links-new-payment-methods-2026-11-07.md"
  - "stripe-api-payment-link-create-2026-11-07.md"
tags: [stripe, api-v1, payment-links, checkout, subscriptions]
---

## December 29, 2026 · Create a payment link

`POST /v1/payment_links` creates and returns a Payment Link. The December 29, 2026 reference lists `vipps` in `payment_method_types` and describes a ‘Pay’ button for `submit_type=pay`.

- Supply `line_items`. The combined limit is 20 items, including up to 10 optional items. The monthly Price setup is specific to the request example.
- If you omit `payment_method_types`, Stripe dynamically displays relevant methods from your payment method settings. The enum alone does not establish checkout eligibility.

On November 7, 2026, `payment_method_types` omitted `vipps` and `submit_type=pay` described a ‘Buy’ button (lines 188–236 and 264–265). On December 29, 2026, the list includes `vipps` and the label reads ‘Pay’, with the same `buy.stripe.com` hostname (lines 188–237 and 265–266). The example header changed from `2026-10-28.endive` to `2026-12-16.endive` (both captures, line 21). These edits do not establish a rollout date.

Evidence — [[raw/stripe-api-payment-link-create-2026-12-29|Create a payment link, December 29]] · Prerequisites and Request, lines 9–24. Parameters, lines 98–99, 166–167, 188–237 and 253–269. Returns, lines 280–282.

Related — [[stripe]] · [[stripe-payment-links]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/payment_links`. It requires `line_items` and returns the created [[stripe-payment-links|Payment Link]]. The `2026-10-28.endive` example creates a monthly Price first and uses its ID with quantity one. The response is non-live (raw lines 9–24, 67–94, 96–99 and 279–281).

## Line items, currency and fees

- Use up to 20 required line items. Up to 10 optional one-time or recurring items are supported within a combined limit of 20. If specified, the lowercase currency must be supported by Stripe and every line-item Price (raw lines 98–99, 128–129 and 166–167).
- A fixed `application_fee_amount` requires no recurring line items. An `application_fee_percent` applies to the subscription invoice total and requires at least one recurring line item. The percentage must be between 0 and 100 with at most two decimal places (raw lines 107–111).
- `subscription_data` requires at least one recurring line item. `payment_intent_data` passes creation settings to PaymentIntents for payment-mode Sessions, and `invoice_creation` can generate post-purchase invoices for one-time payments (raw lines 151–152, 169–170 and 270–271).

- [[raw/stripe-changelog-basil-2025-07-30-ad-hoc-prices-for-payment-links-2026-11-07]] — 2025-07-30.basil reference. Payment Link Create inline price_data and optional price selector.

- [[source-stripe-checkout-receipts#July 2025 Basil post-payment invoice rendering templates]] — 2025-07-30.basil reference. Checkout and Payment Link invoice rendering template selection.

## Resulting Checkout Sessions

Link metadata is copied to Checkout Sessions created by the link (raw lines 157–158). `customer_creation=always` creates a Customer on Session confirmation attempts. With `if_required`, a Customer is created only when required for confirmation. The capture identifies subscription Sessions and payment Sessions using post-purchase invoicing as requiring one (raw lines 137–144).

`payment_method_collection` can be set only in subscription mode. It defaults to `always`. With `if_required`, Checkout skips collection when the amount due is zero. When `payment_method_types` is omitted, Stripe dynamically selects relevant methods from the payment method settings (raw lines 172–189).

- [[source-stripe-checkout-collect-taxes#September 2024 Acacia required Tax IDs]] — 2024-09-30.acacia reference. Acacia Checkout and ordinary Payment Link tax ID requirement.

### September 2024 Acacia Payment Link payment methods

The `2024-09-30.acacia` changelog adds Multibanco, Twint and Zip to Payment Links. The REST change table adds `multibanco`, `twint` and `zip` to the `payment_method_types[]` enum on Create and Update requests and the [[source-stripe-api-payment-link-object#Items and Checkout settings|Payment Link object response]]. The change concerns Payment Links and does not establish transaction eligibility or the separate Managed Payments rules (Changelog raw lines 5–21 and 63–70).

The binding tables distinguish the surfaces covered: Python and Node.js list request and object changes, Java lists request changes, and PHP and Go list object changes. Ruby and .NET list no binding change. Package upgrade instructions appear separately (Changelog raw lines 23–59 and 74–147).

## Managed Payments scope

The Create reference lists `managed_payments` for the link and resulting Sessions, PaymentIntents, Invoices and Subscriptions (raw lines 154–155). See [[source-stripe-managed-payments-payment-links]] for the separate variant's dynamic selection, creation-time setting and unsupported fields, including the ordinary Connect fee parameters.

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-support-for-managed-payments-on-payment-links-2026-11-07]] — 2026-03-25.preview reference. Dated preview Managed Payments activation on Payment Links.

## Related

- [[source-stripe-payment-links]] — Creation guidance for fixed, recurring and customer-defined pricing.
- [[source-stripe-checkout-sessions]] — Checkout Session integration and lifecycle.

## Raw Sources

- [[raw/stripe-api-payment-link-create-2026-12-29|December 29, 2026 · Create a payment link]]

- [[raw/stripe-changelog-acacia-2024-09-30-payment-links-new-payment-methods-2026-11-07|Payment Link Multibanco, Twint and Zip support, API 2024-09-30.acacia]]
- [[raw/stripe-api-payment-link-create-2026-11-07|Create a Payment Link API, captured 2026-11-07]]
