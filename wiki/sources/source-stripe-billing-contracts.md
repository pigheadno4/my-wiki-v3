---
title: "Stripe Billing Contracts"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/contracts"
raw_files:
  - "stripe-billing-contracts-2026-11-07.md"
tags: [stripe, billing, contracts, invoices, collections]
---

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

- [[raw/stripe-billing-contracts-2026-11-07|Stripe guide captured November 7, 2026]]
