---
title: "Stripe Subscription Invoices"
type: concept
category: framework
tags: [stripe, billing, subscriptions, invoices, payment-collection, draft-invoice, metadata]
---

## Overview

**December 29 invoicing guidance.** On manual `send_invoice` invoices, set `days_until_due` or `due_date` for past-due tracking. Bank transfer requires `send_invoice` and can be set as a default only for USD and GBP invoices. WeChat Pay requires `send_invoice`. See [[source-stripe-invoicing-integration#December 29, 2026 · Integrate with the Invoicing API|due dates]] and [[source-stripe-invoicing-payment-methods#December 29, 2026 · Payment methods|payment method limits]].

An ungrouped subscription normally produces an invoice per billing period. In the [[source-stripe-billing-subscriptions-consolidate-subscription-invoices#December 29, 2026 · Consolidate subscription invoices|Billing Groups private preview]], eligible flexible subscriptions can share a group invoice schedule while keeping their individual service periods. Direct creation can still produce separate initial invoices.

- [[source-stripe-subscriptions-invoices#June 2026 Dahlia subscription invoice descriptions, footers and custom fields|June 2026 Dahlia subscription invoice descriptions, footers and custom fields]] — Subscription Create, Update and retrieval fields for generated invoice descriptions, footers and custom fields.

- [[source-stripe-invoicing-overview#November 2026 Stripe Invoicing lifecycle]] — Invoice lifecycle, open-state dependencies and collection scope.

## Invoice lifecycle — new subscription

| collection_method | Finalization timing | Draft window? |
|---|---|---|
| `charge_automatically` | Immediately for ordinary direct creation. Subscription schedules and immediately starting Dashboard quote conversions allow an hour in draft. | No for ordinary direct creation. Yes during those one-hour drafts. |
| `send_invoice` | ~1h after creation | Yes (~1h) |

For a subscription that starts immediately when a Dashboard quote is converted, the initial invoice stays in draft for one hour before automatic finalization. See [[source-stripe-no-code-get-started]].

- In ordinary direct creation with automatic collection, while the finalized first invoice awaits payment it remains `open` with `auto_advance=false` and the subscription is `incomplete`. A schedule starts with a draft invoice and an `active` subscription. Depending on the payment outcome, that subscription stays `active` or becomes `past_due`.
- Some upgrades or downgrades generate a new invoice. Stripe turns off `auto_advance` for those invoices. See [[source-stripe-subscriptions-invoices#December 29, 2026 · Subscription invoices|December 29 guide]].
- **`billing_mode=flexible` + metered-only items**: no invoice at creation — sub goes active immediately. Invoice only generated if backdated (prior usage) or pending items exist.

- [[source-stripe-api-invoices-send]] — November 2026 API reference for manual invoice sending and test-mode `invoice.sent` without email delivery.

## Invoice lifecycle — renewals

1. An ungrouped renewal creates a draft invoice. A grouped renewal can accrue until the next group invoice.
2. `invoice.created` webhook fires
3. ~1h draft window (editable, add items)
4. Stripe finalizes the renewal invoice and attempts automatic collection or emails the invoice, according to the collection method. See [[source-stripe-subscriptions-invoices#December 29, 2026 · Subscription invoices|December 29 guide]].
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

In the Billing Groups private preview the group default payment method takes precedence, followed by the customer default. Omit subscription-level payment overrides. For ungrouped invoice collection, Stripe uses the first available saved default in the order below. Configure accepted types separately with `payment_settings.payment_method_types`.

| Priority | Saved default | API field |
|---|---|---|
| 1 | Invoice | `invoice.default_payment_method` |
| 2 | Subscription | `subscription.default_payment_method` |
| 3 | Customer or customer-configured Account | `customer.invoice_settings.default_payment_method` or `configuration.customer.billing.default_payment_method`, respectively |
| 4 | Legacy customer source | `customer.default_source` |

See [[source-stripe-subscriptions-invoices]] (2026-11-07 capture, lines 62–71) for the fallback and [[source-stripe-subscriptions-payment-methods-setting]] for accepted types.

The 2026-11-07 Customer Update API says supplying a new valid card through `source` can retry the latest open invoice with automatic collection enabled for each current automatically billed `past_due` subscription. Updating `default_source` does not trigger that retry. See [[source-stripe-api-customers-update#Legacy source changes and invoice retries]].

## Working with the draft window

On renewal, the draft is normally editable for about an hour after `invoice.created`. For ordinary direct subscription creation with `charge_automatically`, the initial invoice finalizes immediately. When a subscription schedule starts, or when a Dashboard quote converts into an immediately starting subscription, the first invoice stays in draft for an hour. See [[source-stripe-no-code-get-started]] for the Dashboard case. See [[source-stripe-subscriptions-invoices#December 29, 2026 · Subscription invoices|December 29 guide]].

```js
// Add item to specific draft invoice
stripe.invoiceItems.create({ invoice: draftInvoiceId, pricing: { price: priceId }, customer: customerId })

// Without an invoice ID, the item stays pending for the next applicable invoice once all invoicing rules are met.
stripe.invoiceItems.create({ customer: customerId, pricing: { price: priceId } })
```

**Pause for review**: set `auto_advance=false` within one hour of `invoice.created` to prevent automatic payment attempts and invoice emailing while reviewing. Resume automatic collection with `auto_advance=true`. The cited invoice-guide passage does not expressly establish a finalization outcome; see [[source-stripe-subscriptions-invoices]] (2026-05-13 lines 234–242; 2026-11-07 lines 263–271).

The November 7, 2026 [[source-stripe-subscriptions-invoices#Update an Invoice|Update Invoice API reference]] explicitly says `auto_advance=false` stops automatic finalization, payment reattempts, reminders and automatic reconciliation.

For a consolidated invoice, the default maximum is 250 invoice line items, including prorations and other invoice items. The group can contain up to 200 subscription items across its subscriptions. These are separate limits.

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
- Create via subscription schedule → initial status `active` with ~1h draft invoice (unavailable to grouped subscriptions in the private preview)

## Adding charges to invoices

| Method | When applied |
|---|---|
| `invoiceItems.create({ customer })` | Pending item for the next applicable scheduled subscription invoice. A standalone invoice includes it on creation only with `pending_invoice_items_behavior=include`. |
| `invoiceItems.create({ invoice: draftId })` | Specific draft invoice |
| `add_invoice_items` on `subscriptions.create` | First invoice only |
| `pending_invoice_item_interval` on subscription | Recurring one-off invoices on schedule. Omit this parameter in the Billing Groups private preview. |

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

When you void the most recent invoice of an active subscription and it is not the first invoice, Stripe examines invoices from newest to oldest until the first match. See [[source-stripe-subscriptions-invoices#December 29, 2026 · Subscription invoices|December 29 guide]].
- `paid` or `uncollectible` found → subscription → `active`
- If `charge_automatically` applies and Stripe stopped dunning because it reached the retry limit, your automatic collection settings determine whether the subscription becomes `canceled`, `unpaid` or `past_due`.
- `send_invoice` + past due date → `past_due`
- No match found → subscription → `active`

- [[source-stripe-subscriptions-invoices#Void an invoice through the API]] — November 2026 API reference for the irreversible action on a finalized Invoice and its retained record.

## Metadata propagation

| Location | Value |
|---|---|
| `invoice.subscription_details.metadata` | Contains subscription metadata from invoice creation, even if subscription metadata changes later; see [[source-stripe-subscriptions-invoices]] (2026-05-13 line 280; 2026-11-07 line 309) |
| Line items with `parent.type=subscription_item_details` and `parent.subscription_item_details.invoice_item` null | Current subscription metadata unless the line was directly updated with different metadata after creation. See [[source-stripe-api-invoice-line-item-object#December 29, 2026 · The Invoice Line Item object|Invoice Line Item metadata]]. |
| Line items `parent.type=invoice_item_details` | No subscription metadata |

Updating line item metadata directly does NOT preserve inherited subscription metadata — must set explicitly.

Subscription item metadata is not propagated to any other objects automatically.

- [[source-stripe-subscriptions-invoices#Bulk update draft invoice line items]] — November 2026 bulk endpoint's separate `invoice_metadata` wording for subscription and invoice item lines.
- [[source-stripe-api-invoice-line-item-object]] — November 2026 Invoice Line Item reference for source metadata, discount order and decimal quantities.
- [[source-stripe-subscriptions-invoices#Update a single draft invoice line item]] — November 2026 single-line update reference for line-type-specific `metadata` behavior.

## Per-subscription payment method settings

For grouped subscriptions in the [[source-stripe-billing-subscriptions-consolidate-subscription-invoices#December 29, 2026 · Consolidate subscription invoices|Billing Groups private preview]], use supported group `billing_settings` properties. Subscription create, update and attachment requests reject `payment_settings`. The following override and default-type advice applies to **ungrouped subscriptions**.

`payment_settings.payment_method_types` limits allowed **types**, not the identity of a saved default method. An explicit subscription list overrides Invoice default type configuration for that subscription and passes to its SetupIntent and invoices. With `send_invoice`, customers choose eligible types on the Hosted Invoice Page; with `charge_automatically`, Stripe attempts payment without first showing a selector. Eligibility also depends on account activation, currency, amount, country, collection method, and product support. [[source-stripe-subscriptions-payment-methods-setting]]

**Pitfall**: when an applicable default payment method exists, include its **type** in an explicit `payment_method_types` list; otherwise that default method cannot pay the subscription's invoices. This type allowance is separate from the priority of an individual saved method. [[source-stripe-subscriptions-payment-methods-setting]]

**Save-default controls (dated captures)**: The 2026-05-13 payment-methods guide says either Dashboard Invoice **Save customer payment information** or Subscription `payment_settings.save_default_payment_method` can make a method used to pay an invoice “the new default,” without identifying the destination for each control. The 2026-11-07 payment-method-types guide is silent on saving. Separately, the 2026-11-07 subscription-invoices guide specifies that `payment_settings.save_default_payment_method=on_subscription` (default `off`) saves the method from a **successful subscription payment** as `subscription.default_payment_method`. This subscription setting is separate from the Dashboard control; these captures do not establish the Dashboard control's destination. See [[source-stripe-subscriptions-payment-methods-setting]] (May 2026) and [[source-stripe-subscriptions-invoices]] (2026-11-07 lines 73–77).

**Payment update links (May 2026 capture)**: the Dashboard guide described links for automatically billed `active`, `past_due`, or `trialing` subscriptions; card-only, one use, 30-day expiry. They update the associated subscription's method, not the customer's default. The November type-settings guide does not address link availability. [[source-stripe-subscriptions-payment-methods-setting]]

## payment_behavior options

| Value | Behavior |
|---|---|
| `allow_incomplete` | Immediately attempts payment on create; → `incomplete` if fails |
| `default_incomplete` | Always `incomplete` if invoice requires payment; confirm PaymentIntent separately |

In both cases, paying the first invoice activates the subscription. **23-hour rule.** If a subscription in `incomplete` status is still awaiting first payment after 23 hours, it becomes `incomplete_expired`. This final state voids the open invoice and prevents future invoices.

## Failed payment status flows

- **`charge_automatically` recurring failure**: subscription → `past_due`; PaymentIntent → `requires_payment_method` or `requires_action`. After retries exhausted → `canceled` or `unpaid` per Dashboard settings.
- For `incomplete` subscriptions, restrict updates to `metadata` and `description`, plus `payment_settings.save_default_payment_method` for ungrouped subscriptions only. Grouped subscriptions reject `payment_settings`. Configure supported payment settings on the group. Avoid invoice-affecting changes.
- **`unpaid`**: future invoices still created but left as **drafts**. Can resend past_due invoice or leave closed.
- **Standalone invoices.** Finalization normally returns `open`. It returns `paid` if nothing is due after applying customer credit or the amount due is below the minimum charge. With `auto_advance=false` the invoice requires explicit action to advance. With `auto_advance=true` it may become `uncollectible` after retries. See [[source-stripe-api-invoices-finalize#December 29, 2026 · Finalize an invoice|invoice finalization]].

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

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-subscription-invoice-revisions#December 29, 2026 · Adds support for revising subscription invoices|Adds support for revising subscription invoices]] — December 16, 2026 Endive release note on the public preview for revising finalized subscription invoices in the Stripe Dashboard and Invoices API.

- [[source-stripe-subscriptions-invoices#December 29, 2026 · Bulk update invoice line items|Bulk update invoice line items]] — Stripe Bulk Update Invoice Line Items REST reference for draft invoices, revised `invoice_metadata` wording and the `2026-12-16.endive` response example.
- [[source-stripe-subscriptions-invoices#December 29, 2026 · Update an invoice's line item|Update an invoice's line item]] — December 29, 2026 Stripe REST reference for updating one invoice line before finalization and determining metadata assignment or merging from its parent fields.
- [[source-stripe-subscriptions-invoices#December 29, 2026 · Create an invoice item|Create an invoice item]] — December 29, 2026 Stripe Create an invoice item REST reference for subscription ownership, customer identifiers and draft or pending invoice items.

- [[source-stripe-billing-subscriptions-consolidate-subscription-invoices#December 29, 2026 · Consolidate subscription invoices|Consolidate subscription invoices]] — Stripe Billing Groups private preview guide (`2026-12-16.preview`) for consolidating one customer’s same-currency renewals on a group schedule and using Billing Intent for a shared initial invoice.

- [[source-stripe-subscriptions-invoices#December 29, 2026 · Subscription invoices|Subscription invoices]] — Stripe subscription invoice guide for deciding when to invoice or delete pending items on immediate or period-end cancellation.

- [[source-stripe-api-invoices-create-preview#December 29, 2026 · Create a preview invoice|Create a preview invoice]] — Create a preview invoice API reference for subscription and schedule previews, recurring estimates and the `2026-12-16.endive` subscription example
- [[source-stripe-api-invoiceitems-object#December 29, 2026 · The Invoice Item object|The Invoice Item object]] — December 29, 2026 Invoice Item object reference for amount interpretation, sandbox `livemode`, invoicing eligibility and frozen fields.
- [[source-stripe-api-customers-update#December 29, 2026 · Update a customer|Update a customer]] — Customers v1 Update API — one-time advertising attribution input, default source replacement and past-due subscription invoice retries.
- [[source-stripe-api-credit-notes-create#December 29, 2026 · Create a credit note|Create a credit note]] — Stripe Credit Note Create REST reference for finalized invoices, credit allocation and refund limits, with a `2026-12-16.endive` line-item example.
- [[source-stripe-api-invoice-line-item-object#December 29, 2026 · The Invoice Line Item object|The Invoice Line Item object]] — December 2026 Invoice Line Item object reference for subscription metadata inheritance, direct overrides and sandbox `livemode` values.
- [[source-stripe-api-credit-notes-preview#December 29, 2026 · Preview a credit note|Preview a credit note]] — Credit Note Preview REST reference for `GET /v1/credit_notes/preview` and the `2026-12-16.endive` invoice line example.
- [[source-stripe-api-invoices-retrieve#December 29, 2026 · Retrieve an invoice|Retrieve an invoice]] — December 29, 2026 API reference for retrieving an invoice by ID and interpreting line amounts, discounts, taxes and the next automatic payment attempt.
- [[source-stripe-api-invoices-finalize#December 29, 2026 · Finalize an invoice|Finalize an invoice]] — December 2026 API reference for manual draft invoice finalization and when Stripe returns `paid` instead of `open`.

- [[source-stripe-no-code-customer-portal#December 29, 2026 · Set up the customer portal|Set up the customer portal]] — December 29, 2026 Stripe no-code customer portal guide covering setup, subscription permissions, email matching and Connect restrictions.

- [[source-stripe-invoicing-integration#December 29, 2026 · Integrate with the Invoicing API|Integrate with the Invoicing API]] — December 2026 Stripe Invoicing API guide for manual invoices, due-date options, Elements payments and fulfillment webhooks.
- [[source-stripe-invoicing-payment-methods#December 29, 2026 · Payment methods|Payment methods]] — December 2026 Stripe Invoicing guide to payment method eligibility, bank transfer defaults and collection restrictions.
