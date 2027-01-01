---
title: "Stripe — Create a Subscription"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/subscriptions/create"
raw_files:
  - "stripe-api-subscriptions-create-2026-11-07.md"
tags: [stripe, api-v1, billing, subscriptions, invoices]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Create reference documents `POST /v1/subscriptions` to create a [[stripe-subscriptions|Subscription]] for an existing customer, with up to 500 active or scheduled subscriptions per customer. The required `items` array supports up to 20 items with attached Prices. `customer` and `customer_account` are listed separately as optional identifiers. The reference leaves their combined handling unspecified (raw lines 5–11, 28–34, 223–227 and 252–253). See [[source-stripe-billing-subscriptions-quantities#Choose one Subscription or several]] for the product guide’s separate flexible and classic Subscription item capacities. The Create request described above has its own limit.

- [[source-stripe-billing-subscriptions-quantities#August 2026 Dahlia flexible subscription item limits]] — The August Dahlia changelog describes up to 100 flexible-billing items on Create. Its versioned statement differs from the November Create reference above.

## First invoice and payment behavior

With `collection_method=charge_automatically`, Stripe finalizes the first invoice as part of the Create request. The reference directs callers to Subscription Schedules for a first invoice that starts in `draft` (Create API raw lines 9–11). The [[source-stripe-subscriptions-schedules#Core concepts|November 7 Schedule guide]] says the first invoice for a schedule-created Subscription with automatic collection starts in `draft`. In its `start_date=now` example the invoice can be edited for about one hour before it auto-advances to `open` or `paid`, depending on the asynchronous payment outcome (Schedule guide raw lines 235–237). The [[source-stripe-subscriptions-overview#Earlier First-Invoice Constraints|May 12 Overview]] called the schedule's first invoice always open and noneditable regardless of collection method (May Overview raw line 77). These dated descriptions do not establish an actual collection outcome.

When the first invoice requires payment with automatic collection (raw lines 264–277 and 312–314):

- `allow_incomplete`, the default since API version `2019-03-14`, creates an `incomplete` Subscription when payment fails, or an `active` one otherwise. It accommodates customer action such as 3DS.
- `default_incomplete` creates an `incomplete` Subscription without automatically attempting required payment. Explicitly confirm the invoice's PaymentIntent. The invoice has `auto_advance=false`. The Subscription is `active` if first-invoice payment is unnecessary.
- `error_if_incomplete` returns HTTP `402` on payment failure and creates no Subscription. It errors for payments requiring customer action instead of creating a `requires_action` PaymentIntent. It was the default before API version `2019-03-14`.
- `pending_if_incomplete` is reserved for updates.

The reference says `send_invoice` activates the Subscription regardless of first invoice status. The generic Returns statement about failing a charge and creating an `incomplete` Subscription is qualified by these payment modes and behaviors (raw lines 264–277 and 312–314).

- [[raw/stripe-changelog-2019-03-14-subscriptions-successfully-created-first-payment-fails-2026-11-07]] — 2019-03-14 archived Stripe API reference. Subscription creation on initial payment failure.

## Other Create constraints

`billing_cycle_anchor_config` applies only to monthly or yearly Price intervals and is mutually exclusive with `billing_cycle_anchor` (raw lines 184–188).

Set a `default_payment_method` or `default_source` owned by the Subscription's Customer. A Source must be chargeable, and `default_payment_method` takes precedence if both are set. If both are omitted, the invoice uses the Customer's `invoice_settings.default_payment_method` or `default_source` (raw lines 232–236).

`billing_schedules` for prebilling require flexible billing mode and API version `2026-05-27.dahlia` or later. Create defaults to `create_prorations` for anchor prorations, allows `none`, and lists `always_invoice` as unsupported here (raw lines 193–194 and 285–295).

The `2026-10-28.endive` fixture shows a non-live `active` result with a latest invoice ID. The prerequisite Price specifies `unit_amount=2000`, and the response's embedded Price shows `unit_amount=1000`. The specimen does not establish first-invoice payment or access (raw lines 21–34, 104–129 and 140–156).

- [[source-stripe-subscriptions-invoices#June 2026 Dahlia subscription invoice descriptions, footers and custom fields]] — 2026-06-24.dahlia reference. Dated Subscription settings for invoice presentation.

## Related Pages

- [[source-stripe-billing-collection-method]] — Collection method and invoice scope.
- [[source-stripe-subscriptions-schedules]] — Staged billing and schedule-first invoices.
- [[source-stripe-subscriptions-prebilling]] — Prebilling billing schedules.
- [[source-stripe-subscriptions-overview]] — Subscription lifecycle and payment outcomes.

## Raw Sources

- [[raw/stripe-api-subscriptions-create-2026-11-07|Create a Subscription API, captured 2026-11-07]]
