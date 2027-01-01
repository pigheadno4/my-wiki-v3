---
title: "Stripe Invoice Partial Payments"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/partial-payments"
raw_files:
  - "stripe-invoicing-partial-payments-2026-12-29.md"
  - "stripe-invoicing-partial-payments-2026-11-07.md"
tags: [stripe, invoicing, invoices, invoice-payments]
---

## December 29, 2026 · Accept partial payments for invoices

You can collect multiple payments against an invoice through the Dashboard or API. A successful partial payment updates the paid and remaining amounts without changing the invoice or subscription status, while full payment moves the invoice to `paid`.

- In the Dashboard, choose an `open` invoice and charge a customer with a saved payment method up to the remaining balance. Through the API, create a separate PaymentIntent up to `amount_remaining`, matching the invoice’s `currency` and `customer_account` for Accounts v2 or `customer` for Customers v1. Attach and confirm it. Stripe credits it on success or immediately if it already succeeded. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview version in their code.
- For active subscriptions, use invoices Stripe sends after finalization with `send_invoice`. Partial payments on automatically charged subscription invoices (`charge_automatically`) are unsupported outside a private preview for which you can request access. After a payment is applied, use a credit note to reduce the balance. You can’t edit or void the invoice. Allocate any excess to refunds, customer balance credit, credit outside Stripe, or a combination.

On November 7, 2026, the guide ruled out direct edits to the default PaymentIntent, described subscription invoice status as unchanged after any payment, suggested limited edits or replacement and voiding after partial payment, and required refunding excess credit (lines 25, 121, 134, 159–161). On December 29, 2026, it allows certain nonmonetary updates, distinguishes partial from full payment, directs readers to credit notes and prohibits editing or voiding after payment, and allows several ways to allocate excess credit (lines 25, 121, 134, 159–161). Accounts v2 general availability wording adds Global Payouts alongside Connect (both captures, line 31).

Evidence — [[raw/stripe-invoicing-partial-payments-2026-12-29|Accept partial payments for invoices, December 29]] · December 29, 2026, lines 15–27, 31–56, 67–90, 94–110, 118–139, 143–155, 159–167 and 175–176.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe invoice partial payments

The November 2026 [[stripe]] guide describes taking more than one payment against an invoice. In the Dashboard, open an `open` invoice, select **Charge customer** and enter an amount up to the remaining balance. The customer needs a saved payment method.

### Attach a separate PaymentIntent

The guide says finalization creates a default payment for paying the invoice in full. Its associated PaymentIntent cannot be edited directly. For a partial payment through the API:

1. Create a separate PaymentIntent in the invoice's currency for an amount up to `amount_remaining`. Match `customer_account` for Accounts v2 or `customer` for Customers v1. The guide passes the PaymentIntent's `client_secret` to the frontend for payment completion.
2. Attach the PaymentIntent using `payment_intent` on `POST /v1/invoices/{invoice_id}/attach_payment`. The attachment adds an `InvoicePayment`. Expand the invoice's `payments` to inspect the linked payments and their statuses.
3. Confirm the PaymentIntent. On success, Stripe updates `amount_paid` and `amount_remaining`. Attaching an already `succeeded` PaymentIntent updates the invoice immediately. The guide's general lifecycle sets the invoice to `paid` once fully paid.

The capture says Accounts v2 is generally available to Connect users and in public preview for other Stripe users, where participants specify a preview version. For existing contract terminology and examples, see [[source-stripe-api-invoices-attach-payment#When a PaymentIntent is credited|Attach Payment credit timing]] and [[source-stripe-api-invoice-payment-object#Default InvoicePayment|Default InvoicePayment]].

### Subscription eligibility and payment state

The guide supports partial payments on active subscriptions whose invoices use `send_invoice` after finalization. It excludes `charge_automatically` from ordinary support and offers a separate private preview with an access request. In the subscription section it says fully paid requires `amount_remaining=0` and `status=paid`.

You can inspect a payment's status from the invoice's expanded `payments` list. The guide says `open` or `paid` payments block invoice voiding and editing, and an `open` payment also blocks marking the invoice uncollectible. Cancel the associated non-default PaymentIntent to change an open InvoicePayment to `canceled`.

> [!warning] Contradiction
> The guide says full payment makes the invoice `paid` (raw lines 87–88 and 110), then says the status for subscription invoices does not change after a payment is applied (raw line 121). Its partial-payment tracking section lists limited edit and status actions (raw lines 129–139), while the payment-status section restricts them when payments are `open` or `paid` (raw lines 114–123). The guide does not reconcile these statements.

The Dashboard can display an **Amount remaining** column. The Customer Portal shows a partially paid display status and the remaining amount. The guide gives overdue display precedence for payments past their due date. For API inspection, it points to `amount_due` and `payments`.

### Overpayment and credit notes

Multiple open payments risk overpaying the invoice. Cancel unneeded payments. Stripe credits excess to the customer's credit balance as `invoice_overpaid`. The guide's custom refund example listens for `invoice.overpaid`, reads `amount_overpaid`, and checks the customer's current `invoice_credit_balance`. Skip the refund if the balance is smaller than the proposed refund since the credit might already have been applied. Otherwise the example removes the overpayment credit and creates the refund.

Credit Note Preview splits the amount applied to the outstanding balance (`pre_payment_amount`) from the post-payment amount (`post_payment_amount`). The guide describes refunding excess when the Credit Note exceeds the invoice's remaining amount. Its `refund_amount` example attempts to refund the most recent payment. If that payment was already refunded or the request exceeds its amount, create refunds separately and reference them with `refunds`. The [[source-stripe-api-credit-notes-create#Credit allocation and existing refunds|Credit Note Create reference]] covers the wider post-payment allocation choices.

The captured guide says the Stripe Connector for NetSuite does not support partial payments. Enable the partial-payment option in Dashboard **Invoice settings** for the Hosted Invoice Page.

## Related Pages

- [[stripe-index#api/invoices|Invoices API index]]
- [[source-stripe-api-invoices-attach-payment#When a PaymentIntent is credited|Invoice Attach Payment]]
- [[source-stripe-api-invoice-payment-object#Requested and paid amounts|InvoicePayment amounts]]
- [[source-stripe-api-credit-notes-create#Credit allocation and existing refunds|Credit Note allocation and refunds]]
- [[source-stripe-invoicing-hosted-invoice-page#November 2026 Stripe Hosted Invoice Page|Hosted Invoice Page]]

## Raw Sources

- [[raw/stripe-invoicing-partial-payments-2026-12-29|December 29, 2026 · Accept partial payments for invoices]]

- [[raw/stripe-invoicing-partial-payments-2026-11-07|November 2026 Stripe invoice partial payments guide]]
