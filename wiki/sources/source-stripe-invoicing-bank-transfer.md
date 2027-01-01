---
title: "November 2026 bank transfer payments for invoices"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/bank-transfer"
raw_files:
  - "stripe-invoicing-bank-transfer-2026-12-29.md"
  - "stripe-invoicing-bank-transfer-2026-11-07.md"
tags: [stripe, invoicing, bank-transfers, reconciliation]
---

## December 29, 2026 · Bank transfer

Stripe’s December 29, 2026 guide explains how to accept invoice bank transfers and correct payments applied to the wrong invoice. Connect invoices require enough customer cash balance to cover the full remaining amount.

- Enable bank transfers by default for USD and GBP invoices in the Dashboard or add them individually for other eligible currencies. In the API, include `customer_balance` in `payment_settings[payment_method_types]` at invoice creation. Use `customer_account` for customer-configured Account objects (lines 19–49).
- Check invoice eligibility and integration support before unapplying a payment, which reopens the invoice. Reapply the whole payment to another open invoice for the same customer only if it fits the remaining balance. To allocate across invoices, switch the customer to manual reconciliation before refunding to their cash balance. Use **Charge customer** and **Cash Balance** on each invoice, then restore automatic reconciliation. Each invoice must accept bank transfers and the customer must have cash balance in its currency (lines 282–299).
- Automatic partial reconciliation requires the setting to be enabled and the customer to include an invoice number in the incoming transfer memo. It applies to open or past-due invoices, excludes Connect invoices and does not partially apply existing cash balance at finalization. The separate underpayment threshold governs whether existing funds suffice at finalization (lines 315–329).

On November 7, 2026, the guide linked to manual payment application without giving a correction procedure and described incoming partial reconciliation without a Connect qualification (lines 278–288 and 310–316). On December 29, 2026, it documents how to correct a misapplied transfer, distinguishes whole-payment reassignment from allocation through a cash balance refund, and expressly requires full remaining coverage for Connect invoices (lines 282–299 and 323–329). The revised API instruction names the creation parameter already shown in both captures’ examples (both dates, lines 47 and 55–64). These documentation changes establish no rollout date.

Evidence — [[raw/stripe-invoicing-bank-transfer-2026-12-29|Bank transfer, December 29]] · December 29, 2026, Receive a bank transfer, lines 15–49, Fix a reconciliation mistake, lines 282–293, and Partial payments, lines 323–329.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 bank transfer payments for invoices

The November 7, 2026 guide describes bank transfers to a customer-specific virtual account shown on invoice PDFs and the hosted invoice page. Funding details are consistent across that customer's invoices, currency-appropriate and displayed using their preferred language. Turn on bank transfer as a Dashboard default for USD or GBP invoices. In other eligible currencies, add it per invoice (raw lines 5–28 and 318–329).

The API examples set `customer_balance` in `payment_settings.payment_method_types` and use `collection_method=send_invoice`. Use `customer_account` for a customer-configured Account and `customer` for a classic Customer. The EUR example selects `funding_type=bank_transfer`, `eu_bank_transfer` and country `NL`. Add invoice items and finalize to expose the payment instructions at `hosted_invoice_url` (raw lines 30–222).

### Automatic invoice matching

1. Try the invoice number in the transfer memo. The invoice guide says a direct reference match bypasses the 365-day overdue limit.
2. Without a reference match, look for the oldest open invoice whose amount matches available cash balance exactly.
3. Try exact combinations of up to five invoices. Prefer the smallest group, then the group with the oldest invoice. The guide limits amount and group matching to open or past-due invoices less than 365 days overdue.
4. If balance remains, apply it to payable open invoices in due-date order. Funds unmatched to invoices or PaymentIntents stay in cash balance with the `cash_balance.funds_available` signal. A per-customer manual reconciliation override disables automatic matching (raw lines 250–288).

The separate [[raw/stripe-payments-customer-balance-reconciliation-2026-11-07|cash-balance guide]] describes mixed Invoice and PaymentIntent matching. In its US, UK, EU and MX branch, it considers an intent reference and resolves same-size exact groups by invoice count and then PaymentIntent age. Its JPY branch starts with exact groups and orders the remaining invoices by finalization time. Its general invoice eligibility text gives a 365-day window, while the invoice guide explicitly states the direct-reference bypass. These captures leave JPY reference support and a common order of precedence across invoice-only and mixed-object flows unestablished (primary raw lines 250–276 and companion raw lines 16–46).

### Underpayment, partial payments and remaining balance

The general underpayment section describes partially funding an open PaymentIntent while leaving the invoice open, and retaining excess funds in cash balance on overpayment. The later **Automatically reconcile partial bank transfer payments** setting changes the incoming-transfer path for an open or past-due invoice when the memo includes its number. Under **Adjustments and reconciliation**, the separate **Automatically write-off invoices** switch sets an underpayment threshold that can close the invoice and credit the shortfall. At finalization, existing cash balance applies only if it covers the total after accounting for that threshold. The incoming partial reconciliation setting does not partially apply existing balance at finalization (raw lines 224–248 and 302–316).

Stripe attempts to return the aged portion of unreconciled cash balance at 75 days. If still held at 90 days, that portion moves to the Stripe account balance. Later funds have their own timeline. Completed payments can be refunded to a bank account or to cash balance, where automatic reconciliation can attempt to match the funds again (raw lines 290–296 and 333–335).

The underpayment and overpayment diagrams show example webhook signals without establishing their delivery order or a real payment outcome (raw lines 224–248).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[stripe-bank-transfers#Product Support|Bank transfer product support]] and [[source-stripe-customer-balance-reconciliation#Automatic reconciliation|Cash balance and mixed-object matching]]
- [[source-stripe-invoicing-apply-payments#November 2026 applying payments to a Stripe invoice|Manual payment application]]
- [Account ownership letters](https://docs.stripe.com/payments/customer-balance/funding-instructions/account-ownership-letter.md) and [inbound transfer testing](https://docs.stripe.com/payments/bank-transfers/accept-a-payment.md?payment-ui=direct-api#test-your-integration)

## Raw Sources

- [[raw/stripe-invoicing-bank-transfer-2026-12-29|December 29, 2026 · Bank transfer]]

- [[raw/stripe-invoicing-bank-transfer-2026-11-07|November 2026 bank transfer invoicing guide]]
