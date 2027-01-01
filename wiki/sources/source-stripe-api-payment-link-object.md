---
title: "Stripe — Payment Link object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment-link/object"
raw_files:
  - "stripe-api-payment-link-object-2026-12-29.md"
  - "stripe-api-payment-link-object-2026-11-07.md"
tags: [stripe, api-v1, payment-links, checkout]
---

## December 29, 2026 · The Payment Link object

The Payment Link object describes the public URL customers can visit and the Checkout settings associated with it. If `active=false`, visitors see a deactivation page.

- Request `line_items` and nullable `optional_items` with `expand` because Stripe omits both by default.
- Treat `livemode=false` as non-live, including sandbox objects. A null `payment_method_types` lets Stripe dynamically show relevant enabled methods.

On 2026-11-07, `livemode=false` described test mode, the `payment_method_types` list omitted `vipps`, and `submit_type=pay` described a ‘Buy’ label (lines 145–146, 178–226, 252–253). On 2026-12-29, `false` explicitly covers all non-live objects including sandboxes, the list includes `vipps`, and the label reads ‘Pay’ with the same `buy.stripe.com` hostname (lines 145–146, 178–227, 253–254). Only the invoice documentation link changed for `customer_creation=if_required` (both captures, line 134).

Evidence — [[raw/stripe-api-payment-link-object-2026-12-29|The Payment Link object, December 29]] · Attributes, lines 85–86, 136–146, 160–161, 178–227, 241–257 and 268–269

Related — [[stripe]] · [[stripe-payment-links]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the [[stripe-payment-links|Payment Link]] object. `url` is the public URL to share. If `active=false`, visitors see a deactivated-link page. The nullable `inactive_message` supplies custom text for that state (raw lines 77–86, 136–137 and 267–268).

## Items and Checkout settings

- `line_items` and nullable `optional_items` are both omitted by default. Request them with `expand` (raw lines 142–143 and 160–161).
- `customer_creation=always` creates a Customer when Session confirmation is attempted. With `if_required`, the capture identifies subscription Sessions and payment Sessions with post-purchase invoicing enabled as requiring a Customer (raw lines 127–140).
- `payment_method_collection` defaults to `always`; `if_required` collects a payment method only when an amount is due. A null `payment_method_types` lets Stripe show relevant enabled methods dynamically (raw lines 166–179). See the separate Create API for when collection is configurable.
- `subscription_data` needs at least one line item with a recurring Price. The custom-field and custom-text descriptions cap custom fields at three and disallow those parameters when `ui_mode=elements` (raw lines 121–125 and 258–259).

The object describes Managed Payments settings on the link and resulting Sessions, PaymentIntents, Invoices and Subscriptions. Use the separate [[source-stripe-managed-payments-payment-links|Managed Payments guide]] for eligibility and unsupported fields (raw lines 148–149). The example shows an active non-live link with hosted confirmation and a test URL. Its values do not establish availability for a particular integration (raw lines 9–75).

- [[source-stripe-api-payment-link-create#September 2024 Acacia Payment Link payment methods]] — 2024-09-30.acacia reference. Acacia Multibanco, Twint and Zip Payment Link enum scope.

- [[source-stripe-checkout-collect-taxes#September 2024 Acacia required Tax IDs]] — Acacia conditional tax ID collection scope for Checkout and ordinary Payment Links.

- [[source-stripe-payment-links#March 2025 Basil Payment Link custom field defaults]] — 2025-03-31.basil reference. Text, numeric and dropdown custom field default_value on ordinary Payment Links.

- [[raw/stripe-changelog-clover-2025-10-29-payment-links-name-collection-2026-11-07]] — 2025-10-29.clover reference. Dated individual and business name collection on Payment Links.

## Related

- [[source-stripe-api-payment-link-create]] — Request contract and limits for creating a Payment Link.
- [[source-stripe-payment-links]] — General Payment Links usage and checkout behavior.

## Raw Sources

- [[raw/stripe-api-payment-link-object-2026-12-29|December 29, 2026 · The Payment Link object]]

- [[raw/stripe-api-payment-link-object-2026-11-07|Payment Link object API, captured 2026-11-07]]
