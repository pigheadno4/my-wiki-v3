---
title: "November 2026 applying payments to a Stripe invoice"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/apply-payments"
raw_files:
  - "stripe-invoicing-apply-payments-2026-11-07.md"
tags: [stripe, invoicing, reconciliation, invoice-payments]
---

## November 2026 applying payments to a Stripe invoice

The November 7, 2026 guide uses payment application to reconcile open invoices, including payments collected separately. The payment and invoice must belong to the same customer. Apply the full payment to a single open invoice and keep the payment amount at or below the unpaid balance. An application that covers the full remaining amount moves the invoice to `paid`. The Dashboard accepts a payment ID, while the API example sends `payment_intent` to `attach_payment` (raw lines 5–36).

For a Bank Transfer payment whose funds need to cover separate invoices, the guide points to disabling automatic reconciliation before [refunding the payment to the cash balance](https://docs.stripe.com/payments/customer-balance/refunding.md#refund-customer-balance-payment-customer-balance), then allocating the available funds across invoice amounts. That involves reallocating the balance after a refund (raw lines 38–40).

### Unapply and reopen

Only `send_invoice` invoices support unapplying in the guide. Dashboard **Manage application** can leave the payment unapplied or apply it to another open invoice. The `detach_payment` example uses the composite header `Stripe-Version: 2026-10-28.preview; 2026-04-22.preview`. The guide says an invoice moves back to Open and lists Open, Past Due, Partially Paid and Failed as Dashboard labels (raw lines 11–16 and 42–61).

The separate January preview [[raw/stripe-changelog-clover-2026-01-28-detach-payment-from-invoice-2026-11-07|detachment changelog]] says a paid invoice reopens if detachment creates an unpaid balance, with a new default PaymentIntent for the remaining amount. The original detached intent is then available for other uses. The January REST upgrade pins `2026-01-28.preview`. The two captures leave compatibility and availability across versions unresolved (companion raw lines 5–17 and 97–106).

Automatic collection is off by default when an invoice reopens. For one-off invoices there are no reminders. For subscription invoices the guide shows no retries or subscription status change while auto-advance is off. Re-enabling it can apply configured dunning based on the original overdue date. Stripe sends no direct reopen notification, while the hosted invoice page and Customer Portal show the changed status. The NetSuite Connector does not reopen the downstream invoice, and the guide suggests checking accounting integrations that assume paid invoices stay closed (raw lines 11–16 and 63–103).

### Track unapplied payments

List recent `invoice_payment.detached` events through the Events API for the last 30 days, or look up unapplied payments in Sigma or Stripe Data Pipeline. The webhook example stamps the detached PaymentIntent with `unapplied` and `unapplied_from` metadata, clears those markers after reapplication and uses PaymentIntent Search to find flagged records. The capture shows the tracking design without a demonstrated event-delivery sequence (raw lines 105–187).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-api-invoices-attach-payment#Related|Invoice Attach Payment reference]]
- [[source-stripe-api-invoices-object#January 2026 preview Invoice payment detachment|January 2026 preview detachment]]
- [Automatic collection](https://docs.stripe.com/invoicing/automatic-collection.md), [cash-balance reconciliation controls](https://docs.stripe.com/payments/customer-balance/reconciliation.md#cash-override-reconciliation-behavior) and [revenue recognition for cash application](https://docs.stripe.com/revenue-recognition/methodology/subscriptions-and-invoicing.md#cash-application)

## Raw Sources

- [[raw/stripe-invoicing-apply-payments-2026-11-07|November 2026 Stripe Invoicing payment application guide]]
