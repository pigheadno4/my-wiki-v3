---
title: "Stripe Billing Contracts"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/contracts"
raw_files:
  - "stripe-billing-contracts-2026-12-29.md"
  - "stripe-billing-contracts-2026-11-07.md"
tags: [stripe, billing, contracts, invoices, collections]
---

## December 29, 2026 · Contracts

Use Stripe Billing Contracts to bill negotiated deals with fixed or open-ended service periods, pricing overrides, seat changes and scheduled fees. The December 29, 2026 guide describes public preview and warns that the API and Dashboard might change before general availability.

- Activate a draft with at least one `recurring_price` or `scheduled_fee` term to begin billing. Only drafts can be permanently deleted. An open-ended recurring term prevents automatic completion. Cancel an active contract to stop billing early, with unused-time credit proration enabled by default.
- Use licensed recurring prices from the v1 catalog and up to 30 terms. For overlapping pricing overrides, the lowest explicit `priority` number wins over higher numbers and unnumbered overrides. Use pricing overrides for reductions despite Dashboard discount labels. The guide excludes coupons and discounts.

November 7, 2026 described private preview and sandbox-only Dashboard creation and editing. December 29 describes public preview and omits that restriction without establishing live account access (November lines 11–29, December lines 9–22). The `2026-10-28.preview` examples nested the customer and collection settings and used `ad_hoc_product` with an integer amount and currency. The `2026-12-16.preview` examples use top-level `customer`, `billing_settings.collection_method`, `billing_settings.invoice_time_until_due` and `scheduled_fee` with a positive decimal unit price in contract-currency minor units (November lines 83–88, 140–154, 340–347, December lines 92–100, 149–157, 236–243). Both retain draft activation and protect billed installments (November lines 159–161, 499, December lines 289–291, 483).

Evidence — [[raw/stripe-billing-contracts-2026-12-29|Contracts, December 29]] · December 29, 2026 lines 41–47, 61–70, 162–179, 236–245, 310–312, 374–388, 483–518, 520–546 and 574–587.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes [[stripe-billing-contracts|Billing Contracts]] in private preview for negotiated prices, defined service periods and mid-term seat changes. A contract can coexist with subscriptions and reuse the same catalog Products and Prices. Terms can include recurring licensed prices, scheduled overrides or multipliers, quantity, billing settings and one-time fees. Dashboard creation and editing are preview features available only in sandboxes. The guide documents viewing Contracts in the live Dashboard. API examples use `2026-10-28.preview` (raw lines 7–52 and 81–88).

## Lifecycle and term changes

Create the Contract as `draft` with no billing, then activate it and create the first invoice when applicable. Lifecycle states are `draft`, `active`, `ended` and `canceled`. Once a recurring term starts, its start date and removal are locked. Change its end date to end the term. The API selects terms by ID or `lookup_key` (raw lines 54–67, 159–198 and 222–245).

A one-time fee references a catalog Product and can bill immediately or on a schedule. In the Dashboard, a one-time fee already billed on an active Contract cannot be updated or removed. The API allows replacing remaining unbilled installments, with billed installments immutable, and allows removing the fee only before the first bill date (raw lines 260–275, 340–349, 385–405, 440 and 478–499). Early cancellation can generate unused-time credit prorations. To list related invoices, use the `contract` filter on the Invoices API (raw lines 501–552).

## Collection status and limitations

`collection_status` tracks invoice collection separately from lifecycle `status`. For `send_invoice`, an outstanding invoice becomes `past_due` after its due date and `unpaid` 30 days after the due date. With `charge_automatically`, Stripe attempts payment using the default payment method when the invoice finalizes. Under either collection method, `unpaid` keeps new cycle invoices in draft, and existing invoice collection continues. The contract remains in effect according to its lifecycle. Service suspension is a merchant decision under its agreement (raw lines 247–258 and 560–561).

Contracts lack a trial status and use licensed prices. The limitations rule out coupons and discounts and direct users to pricing overrides, while the sandbox Dashboard steps label percentage adjustments **Discount** or **Markup**. The guide does not establish a separate Coupon path from those labels. For automatic collection, cards requiring mandates and the `time_until_due` payment term are unsupported (raw lines 69–79 and 554–562).

## Related Pages

- [[stripe-billing-contracts]] — Contract lifecycle and collection axes.
- [[source-stripe-billing-contracts-automatic-collection]] — Automatic collection setup, statuses and recovery.
- [[stripe-subscriptions]] — Separate subscription product and lifecycle.
- [[source-stripe-api-test-clocks]] — Test Clocks API reference.

## Raw Sources

- [[raw/stripe-billing-contracts-2026-12-29|December 29, 2026 · Contracts]]

- [[raw/stripe-billing-contracts-2026-11-07|Stripe guide captured November 7, 2026]]
