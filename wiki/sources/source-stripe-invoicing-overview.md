---
title: "Stripe Invoicing Lifecycle Overview"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/overview"
raw_files:
  - "stripe-invoicing-overview-2026-12-29.md"
  - "stripe-invoicing-overview-2026-11-07.md"
tags: [stripe, invoicing, invoices, credit-notes]
---

## December 29, 2026 · How invoicing works

You can reopen a paid Stripe invoice by unapplying payments. Stripe finalizes a `draft` invoice as `open` and leaves it open if payment fails or the invoice is only partially paid.

- Only drafts outside a subscription can be deleted, and deletion is irreversible. For substantive changes to an open invoice, replace it and void the original only if it remains eligible for voiding. Check local rules before amending, canceling or voiding an invoice (How invoicing works, December 29, 2026, lines 40, 47–49, 76–78, 121–123). Accept partial payments for invoices prohibits editing or voiding an invoice with `open` or `paid` payments or after a payment is applied. Use a credit note to reduce the remaining balance after payment (December 29, 2026, lines 118–121, 134).
- `invoice.paid` reports a status change. Only a successful invoice-related PaymentIntent triggers `invoice.payment_succeeded`. A credit note that reduces an open invoice’s balance to zero also moves it to `paid`.

On November 7, 2026, Paid invoices called `paid` terminal even though the lifecycle and status table allowed reopening by unapplying payments (lines 29, 46–47, 88). On December 29, 2026, Paid invoices explicitly states that exception, resolving the inconsistency (lines 29, 41, 82). The table was reformatted and the payment example stayed the same.

Evidence — [[raw/stripe-invoicing-overview-2026-12-29|How invoicing works, December 29]] · Invoice lifecycle, lines 23–29. Invoice statuses, lines 39–49 and 70–82. Paid invoices, lines 90–115. Void invoices, lines 119–123. Credit notes, lines 169–184. Accept partial payments for invoices, December 29, 2026, lines 118–121 and 134.

Related December 29 guidance — [[source-stripe-invoicing-partial-payments#December 29, 2026 · Accept partial payments for invoices|Accept partial payments for invoices]]

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Invoicing lifecycle

The November 2026 [[stripe]] overview covers one-off and subscription-generated invoices. Use the Dashboard or Invoices API to manage them. The overview describes finalizing a `draft` invoice to `open`, then waiting for customer payment or automatically charging the default method. Payment failure or a partially paid invoice leaves it `open`. The guide also allows invoice emails at stages such as finalization and failed automatic payment.

### Invoice states and Dashboard actions

| State | Actions and effects in the overview |
| --- | --- |
| `draft` | Edit most details or finalize to `open`. Delete only when the draft is outside a subscription. Deletion is irreversible. An API deletion emits `invoice.deleted` for configured webhooks. |
| `open` | Await payment, send the invoice or edit limited fields such as memo and metadata. For substantive edits, the overview describes creating a replacement and voiding the old invoice. Finalized invoices cannot be deleted. |
| `paid` | The guide's lifecycle and status table describe reopening by unapplying payments. Its paid section gives different guidance, detailed below. |
| `void` | Void from `open` or `uncollectible`. The terminal, nonpayable invoice retains its paper trail, counts as zero for reporting and shows a void message on the hosted page. Configured webhooks receive `invoice.voided`. |
| `uncollectible` | Mark an open invoice uncollectible for tracking bad debt. It can later become `paid` or `void`. Configured webhooks receive `invoice.marked_uncollectible` when this state is entered. |

The guide qualifies these actions by jurisdiction. Local rules can govern whether and how an invoice may be amended, canceled or voided, and may require a new invoice or a credit note.

An `open` invoice may have a Dashboard badge such as **Past due** or **Retrying**. An open non-subscription invoice with a payment already initiated and still pending displays **Pending** in the invoice list and **Open** on its details page.

> [!warning] Contradiction
> The lifecycle and state table allow a paid invoice to reopen when payments are unapplied (overview raw lines 29 and 46–47). The Paid invoices section says `paid` is terminal (raw line 88). The separate [[source-stripe-api-invoices-object#January 2026 preview Invoice payment detachment|January 2026 preview change]] documents a scoped `2026-01-28.preview` detachment case. An invoice moves from `paid` to `open` if detachment creates an unpaid balance.

### Paid events, minimum charge and out-of-band payments

The overview says `invoice.paid` reports a transition to `paid`. It reserves `invoice.payment_succeeded` for a successful invoice-related PaymentIntent. Its examples of `invoice.paid` without `invoice.payment_succeeded` include trial or free subscription invoices, amounts covered by customer credit or below the minimum charge, and invoices marked paid out of band. The Dashboard can mark an open invoice paid after outside payment. The API path uses `paid_out_of_band` on Pay Invoice. See the separately scoped [[source-stripe-api-invoices#Invoice events|Invoices API event descriptions]].

The overview says a below-minimum amount due causes the open invoice to become `paid` and debits the customer's credit balance. The [[source-stripe-api-invoices#Collection and customer credit|Invoices API family capture]] instead describes adding the amount due to the balance for the next invoice. The [Customer Balance Transaction object reference](https://docs.stripe.com/api/customer_balance_transactions/object) specifies an `invoice_too_small` debit when the customer has no cash balance. The overview leaves that cash-balance condition unstated. A paid state in this case is not evidence of cash collection.

### Credit notes on finalized invoices

The overview includes `open`, `paid` and `uncollectible` invoices in its credit-note scope. The Dashboard can issue credit notes on open or paid invoices and explicitly excludes uncollectible invoices. Use the [[source-stripe-invoicing-integration-programmatic-credit-notes#Credit basis and invoice status|programmatic credit-note guide]] for the API workflow.

A credit note against an open invoice reduces its amount due and moves it to `paid` if the balance becomes zero. On a paid invoice, the credited amount can go to the original payment method, the customer's credit balance, or an out-of-band credit record. See the [[source-stripe-api-credit-notes-create#Credit allocation and existing refunds|Credit Note Create allocation reference]] for its own contract.

## Related Pages

- [[stripe-index#api/invoices|Invoices API index]]
- [[source-stripe-api-invoices-object#Finalization and customer snapshot|Invoice object finalization and customer snapshot]]
- [[source-stripe-invoicing-integration-workflow-transitions#Invoice actions, events and resulting states|Invoice workflow and event matrix]]
- [[source-stripe-subscriptions-invoices#Lifecycle — new subscription invoices|Subscription invoice lifecycle]]
- [[source-stripe-invoicing-apply-payments#November 2026 applying payments to a Stripe invoice|Applying and unapplying payments]]
- [[source-stripe-invoicing-hosted-invoice-page#November 2026 Stripe Hosted Invoice Page|Hosted Invoice Page]]

## Raw Sources

- [[raw/stripe-invoicing-overview-2026-12-29|December 29, 2026 · How invoicing works]]

- [[raw/stripe-invoicing-overview-2026-11-07|November 2026 Stripe Invoicing lifecycle overview]]
