---
title: "Stripe Subscription Invoices"
type: concept
category: framework
tags: [stripe, billing, subscriptions, invoices, payment-collection, draft-invoice, metadata]
---

## Overview

Stripe generates one invoice per subscription billing period. This page covers the invoice lifecycle, payment collection priority, draft window operations, void behavior, and metadata propagation rules.

- [[source-stripe-subscriptions-invoices#June 2026 Dahlia subscription invoice descriptions, footers and custom fields|June 2026 Dahlia subscription invoice descriptions, footers and custom fields]] — Subscription Create, Update and retrieval fields for generated invoice descriptions, footers and custom fields.

- [[source-stripe-invoicing-overview#November 2026 Stripe Invoicing lifecycle]] — Invoice lifecycle, open-state dependencies and collection scope.

## Invoice lifecycle — new subscription

| collection_method | Finalization timing | Draft window? |
|---|---|---|
| `charge_automatically` | Immediately | No |
| `send_invoice` | ~1h after creation | Yes (~1h) |

For a subscription that starts immediately when a Dashboard quote is converted, the initial invoice stays in draft for one hour before automatic finalization. See [[source-stripe-no-code-get-started]].

- First invoice unpaid → invoice `open`, `auto_advance=false`, subscription `incomplete`
- Upgrade/downgrade also creates new invoice with `auto_advance=false`
- **`billing_mode=flexible` + metered-only items**: no invoice at creation — sub goes active immediately. Invoice only generated if backdated (prior usage) or pending items exist.

- [[source-stripe-api-invoices-send]] — November 2026 API reference for manual invoice sending and test-mode `invoice.sent` without email delivery.

## Invoice lifecycle — renewals

1. Subscription renews → invoice created with `status=draft`
2. `invoice.created` webhook fires
3. ~1h draft window (editable, add items)
4. Finalized → payment attempted
5. Payment succeeds → `status=paid`

- [[source-stripe-api-invoice-payment]] — November 2026 API family for payment-to-invoice allocation, access routes, and the InvoicePayment-specific paid event.
- [[source-stripe-api-invoice-payment-list]] — November 2026 InvoicePayment reference for the initial included payment subset and the full paginated collection.
- [[source-stripe-api-invoice-payment-object]] — November 2026 InvoicePayment reference for allocations, default creation on finalization and its associated PaymentIntent restriction.

- [[source-stripe-api-invoices]] — November 2026 API family for Invoice routes, collection timing and invoice event triggers.
- [[source-stripe-api-invoices-attach-payment]] — November 2026 API reference for attaching payments, PaymentIntent credit timing and the separate Invoice and allocation statuses.
- [[source-stripe-api-invoices-object]] — November 2026 API object reference for Invoice states, retry counters and payment expansions.
- [[source-stripe-api-invoices-pay]] — November 2026 API reference for explicit payment attempts, out-of-band marking and the separate Managed Payments restriction.
- [[source-stripe-api-invoices-retrieve]] — November 2026 API reference for retrieving an Invoice by ID, reading line contributions and interpreting the next automatic attempt.

## Saved-default payment method fallback

For invoice collection, Stripe uses the first available saved default in this order; accepted payment method **types** are configured separately with `payment_settings.payment_method_types`:

| Priority | Saved default | API field |
|---|---|---|
| 1 | Invoice | `invoice.default_payment_method` |
| 2 | Subscription | `subscription.default_payment_method` |
| 3 | Customer or customer-configured Account | `customer.invoice_settings.default_payment_method` or `configuration.customer.billing.default_payment_method`, respectively |
| 4 | Legacy customer source | `customer.default_source` |

See [[source-stripe-subscriptions-invoices]] (2026-11-07 capture, lines 62–71) for the fallback and [[source-stripe-subscriptions-payment-methods-setting]] for accepted types.

The 2026-11-07 Customer Update API says supplying a new valid card through `source` can retry the latest open invoice with automatic collection enabled for each current automatically billed `past_due` subscription. Updating `default_source` does not trigger that retry. See [[source-stripe-api-customers-update#Legacy source changes and invoice retries]].

## Working with the draft window

After `invoice.created`, you have ~1h to modify the draft:

```js
// Add item to specific draft invoice
stripe.invoiceItems.create({ invoice: draftInvoiceId, pricing: { price: priceId }, customer: customerId })

// Without invoice param → pending item (applied to NEXT period)
stripe.invoiceItems.create({ customer: customerId, pricing: { price: priceId } })
```

**Pause for review**: set `auto_advance=false` within one hour of `invoice.created` to prevent automatic payment attempts and invoice emailing while reviewing. Resume automatic collection with `auto_advance=true`. The cited invoice-guide passage does not expressly establish a finalization outcome; see [[source-stripe-subscriptions-invoices]] (2026-05-13 lines 234–242; 2026-11-07 lines 263–271).

The November 7, 2026 [[source-stripe-subscriptions-invoices#Update an Invoice|Update Invoice API reference]] explicitly says `auto_advance=false` stops automatic finalization, payment reattempts, reminders and automatic reconciliation.

**Max 250 invoice items** per invoice.

- [[source-stripe-subscriptions-invoices#Bulk add invoice line items]] — November 2026 API reference for adding multiple lines to an existing draft invoice.
- [[source-stripe-api-invoice-line-item-invoices-remove-lines-bulk]] — November 2026 API reference for removing multiple draft invoice lines and the conflicting response fixture.
- [[source-stripe-subscriptions-invoices#Bulk update draft invoice line items]] — November 2026 API reference for bulk updates of existing draft invoice lines, including scoped metadata wording.
- [[source-stripe-subscriptions-invoices#Update a single draft invoice line item]] — November 2026 API reference for updating one line before finalization, shared Invoice Item fields and tax exclusions.

- [[source-stripe-api-invoices-create]] — November 2026 API reference for draft creation, advancement and pending item inclusion.
- [[source-stripe-subscriptions-invoices#Delete a draft invoice]] — November 2026 API reference for permanent deletion of one-off drafts and the separate void route.
- [[source-stripe-api-invoices-finalize]] — November 2026 API reference for manual draft finalization, advancement controls and the return-status fixture qualification.
- [[source-stripe-api-invoices-object#Finalization and customer snapshot]] — November 2026 Invoice reference for scheduled and actual finalization, customer details and hosted links.
- [[source-stripe-subscriptions-invoices#Update an Invoice]] — November 2026 API reference for ordinary edit limits and automatic advancement.

- [[source-stripe-api-invoices-object#November 2018 invoice automatic collection change|November 2018 Invoice change]] — dated migration from `closed=true` to `auto_advance=false` to prevent automatic collection.

- [[source-stripe-invoicing-integration#Create and finalize a manual invoice]] — Separate dated workflow for manual invoices, draft editing with automatic advancement disabled, and the Elements payment route.

## Getting a draft window on `charge_automatically` subscriptions

> [!warning] Contradiction
> The November 7 quote-conversion flow has different timing. If the subscription starts immediately, its initial invoice remains in draft for an hour before automatic finalization. See [[source-stripe-no-code-get-started]].


For subscriptions where the first invoice finalizes immediately, use one of these options.
- `trial_end` set a few seconds in future → $0 first invoice, then real invoice has ~1h draft
- Create via subscription schedule → initial status `active` with ~1h draft invoice

## Adding charges to invoices

| Method | When applied |
|---|---|
| `invoiceItems.create({ customer })` | Pending item for the next applicable scheduled subscription invoice. A standalone invoice includes it on creation only with `pending_invoice_items_behavior=include`. |
| `invoiceItems.create({ invoice: draftId })` | Specific draft invoice |
| `add_invoice_items` on `subscriptions.create` | First invoice only |
| `pending_invoice_item_interval` on subscription | Recurring one-off invoices on schedule |

- [[source-stripe-subscriptions-invoices#Retrieve all invoice line items]] — November 2026 reference for the invoice's embedded line subset and its full paginated collection.

- [[source-stripe-subscriptions-invoices#Create an Invoice Item]] — November 2026 API reference for draft attachment and pending items on subscription and standalone invoices.
- [[source-stripe-api-invoiceitems-list]] — November 2026 API reference for listing pending or attached Invoice Items.
- [[source-stripe-api-invoiceitems-object]] — November 2026 API reference for Invoice Item eligibility, frozen fields, amounts and decimal quantity.
- [[source-stripe-subscriptions-invoices#Update an Invoice Item]] — November 2026 API reference for changing an Invoice Item and clearing its invoicing rules.

- [[source-stripe-billing-scripts-customer-balance]] — Billing scripts customer balance.

- [[source-stripe-api-checkout-sessions-update#March 2026 preview Checkout pending invoice item interval update|March 2026 preview Checkout pending invoice item interval update]] — The March 25, 2026 preview also documents a Checkout Session Update input for setting the pending invoice item interval in subscription Checkout.

## Voiding invoices

- [[source-stripe-subscriptions-invoices#December 2019 applied customer balance on invoice void|December 2019 Invoice Void balance change]] — dated recovery of applied customer balance and the separate earlier-version settings.

### First invoice void

| Subscription was | After void |
|---|---|
| `incomplete` | → `incomplete_expired` |
| `past_due` | → `active` |
| `active` | No change |

### Most recent non-first invoice void

Stripe walks invoices newest → oldest until a condition matches:
- `paid` or `uncollectible` found → subscription → `active`
- `charge_automatically` + dunning exhausted → `canceled`/`unpaid`/`past_due`
- `send_invoice` + past due date → `past_due`
- No match found → subscription → `active`

- [[source-stripe-subscriptions-invoices#Void an invoice through the API]] — November 2026 API reference for the irreversible action on a finalized Invoice and its retained record.

## Metadata propagation

| Location | Value |
|---|---|
| `invoice.subscription_details.metadata` | Contains subscription metadata from invoice creation, even if subscription metadata changes later; see [[source-stripe-subscriptions-invoices]] (2026-05-13 line 280; 2026-11-07 line 309) |
| Line items `parent.type=subscription_item_details` | **Most recent** subscription metadata at retrieval time |
| Line items `parent.type=invoice_item_details` | No subscription metadata |

Updating line item metadata directly does NOT preserve inherited subscription metadata — must set explicitly.

Subscription item metadata is not propagated to any other objects automatically.

- [[source-stripe-subscriptions-invoices#Bulk update draft invoice line items]] — November 2026 bulk endpoint's separate `invoice_metadata` wording for subscription and invoice item lines.
- [[source-stripe-api-invoice-line-item-object]] — November 2026 Invoice Line Item reference for source metadata, discount order and decimal quantities.
- [[source-stripe-subscriptions-invoices#Update a single draft invoice line item]] — November 2026 single-line update reference for line-type-specific `metadata` behavior.

## Per-subscription payment method settings

`payment_settings.payment_method_types` limits allowed **types**, not the identity of a saved default method. An explicit subscription list overrides Invoice default type configuration for that subscription and passes to its SetupIntent and invoices. With `send_invoice`, customers choose eligible types on the Hosted Invoice Page; with `charge_automatically`, Stripe attempts payment without first showing a selector. Eligibility also depends on account activation, currency, amount, country, collection method, and product support. [[source-stripe-subscriptions-payment-methods-setting]]

**Pitfall**: when an applicable default payment method exists, include its **type** in an explicit `payment_method_types` list; otherwise that default method cannot pay the subscription's invoices. This type allowance is separate from the priority of an individual saved method. [[source-stripe-subscriptions-payment-methods-setting]]

**Save-default controls (dated captures)**: The 2026-05-13 payment-methods guide says either Dashboard Invoice **Save customer payment information** or Subscription `payment_settings.save_default_payment_method` can make a method used to pay an invoice “the new default,” without identifying the destination for each control. The 2026-11-07 payment-method-types guide is silent on saving. Separately, the 2026-11-07 subscription-invoices guide specifies that `payment_settings.save_default_payment_method=on_subscription` (default `off`) saves the method from a **successful subscription payment** as `subscription.default_payment_method`. This subscription setting is separate from the Dashboard control; these captures do not establish the Dashboard control's destination. See [[source-stripe-subscriptions-payment-methods-setting]] (May 2026) and [[source-stripe-subscriptions-invoices]] (2026-11-07 lines 73–77).

**Payment update links (May 2026 capture)**: the Dashboard guide described links for automatically billed `active`, `past_due`, or `trialing` subscriptions; card-only, one use, 30-day expiry. They update the associated subscription's method, not the customer's default. The November type-settings guide does not address link availability. [[source-stripe-subscriptions-payment-methods-setting]]

## payment_behavior options

| Value | Behavior |
|---|---|
| `allow_incomplete` | Immediately attempts payment on create; → `incomplete` if fails |
| `default_incomplete` | Always `incomplete` if invoice requires payment; confirm PaymentIntent separately |

Both: → `active` after first invoice paid. **23-hour rule**: first invoice unpaid after 23h → `incomplete_expired` (final, irreversible — voids open invoice, blocks future invoices).

## Failed payment status flows

- **`charge_automatically` recurring failure**: subscription → `past_due`; PaymentIntent → `requires_payment_method` or `requires_action`. After retries exhausted → `canceled` or `unpaid` per Dashboard settings.
- **`incomplete` restrictions**: can only update `metadata`, `save_default_payment_method`, `description` — no invoice-affecting changes.
- **`unpaid`**: future invoices still created but left as **drafts**. Can resend past_due invoice or leave closed.
- **Standalone invoice + `auto_advance=false`**: stays `open` indefinitely. With `auto_advance=true`: may → `uncollectible` after retries.

## Preview upcoming invoice

`stripe.invoices.createPreview()` — models changes (price swap, quantity, trial, coupon) before applying. Includes base price, pending items, discounts, customer credit balance.

- [[source-stripe-api-invoices-create-preview]] — November 2026 API reference for next-invoice previews, recurring estimates and preview-only behavior.

## Sources

- [[source-stripe-no-code-customer-portal]] — November 7, 2026 no-code customer portal guide covering self-service access to subscriptions and invoices, email matching and Connect restrictions.
- [[source-stripe-no-code-invoices]] — November 7, 2026 no-code Dashboard guide to invoice collection, first-time payment method defaults, invoice-specific restrictions and automatic reconciliation.


- [[source-stripe-subscriptions-invoices]] — Stripe docs: full subscription invoice guide (lifecycle, payment priority, draft window, void rules, metadata)
- [[source-stripe-billing-collection-method]] — Collection methods: charge_automatically vs send_invoice, payment_behavior options, 23h incomplete_expired rule, unpaid draft behavior
- [[source-stripe-subscriptions-payment-methods-setting]] — Allowed subscription payment method types and invoice eligibility (November 2026); save-default and payment update link details retained as May 2026 evidence

- [[source-stripe-api-credit-notes-create]] — 2026-11-07 Credit Note Create REST reference for finalized-invoice adjustments, pre- and post-payment allocation, and refund limits.
- [[source-stripe-api-credit-notes-line-item]] — 2026-11-07 Credit Note Line Item API object, with credited invoice-line identification and separate amount, discount, and tax fields.
- [[source-stripe-api-credit-notes-lines]] — 2026-11-07 REST reference for the full paginated line collection of an existing credit note.
- [[source-stripe-api-credit-notes-object]] — 2026-11-07 REST object reference for credit note status, pre- and post-payment amounts, type, and invoice references.
- [[source-stripe-api-credit-notes-preview]] — 2026-11-07 Credit Note Preview REST reference for previewing before issuance, with request and fixture qualifications.
- [[source-stripe-api-credit-notes-preview-lines]] — 2026-11-07 REST reference for the paginated line collection of a credit note preview, with request and response fixture qualifications.

- [[source-stripe-api-invoice-rendering-template-archive]] — November 2026 rendering template archive reference for existing assignments and new references.
- [[source-stripe-api-invoice-rendering-template-object]] — November 2026 object reference for template status, customer-hidden nickname and rendering revisions.

- [[source-stripe-api-invoices-pay#December 2017 declined Invoice payment behavior|December 2017 Invoice Pay change]] — dated `card_error` behavior when the charge is declined during an Invoice Pay attempt.

- [[source-stripe-api-invoices-object#April 2024 Invoice rendering field migration|April 2024 Invoice rendering field migration]] — Dated Invoice rendering field and representation change.

- [[source-stripe-api-credit-notes-object#October 2024 Acacia Credit Note pre-tax credits|October 2024 Acacia Credit Note pre-tax credits]] — 2024-10-28.acacia changelog for pre-tax credit reporting on Credit Notes and Credit Note Line Items.
- [[source-stripe-api-invoices-object#October 2024 Acacia pre-tax credit reporting|October 2024 Acacia pre-tax credit reporting]] — 2024-10-28.acacia changelog for invoice and invoice-line pre-tax credit reporting.
