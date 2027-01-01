---
title: "Stripe — Customer credit balance"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-customer-balance]
canonical_url: "https://docs.stripe.com/invoicing/customer/balance"
raw_files:
  - "stripe-invoicing-customer-balance-2026-12-29.md"
  - "stripe-invoicing-customer-balance-2026-11-07.md"
---

## December 29, 2026 · Customer credit balance

Stripe tracks customer invoice credit by currency and automatically applies it to the next finalized invoice in the same currency. When creating a Dashboard adjustment, you can select a currency only if the customer has no currency set.

- In **Customers**, select the customer and choose **Adjust balance** under **Credit balance**. Set the adjustment type, amount and internal note. Only Dashboard users can see the note (lines 65–73).
- A negative adjustment reduces what the customer owes. A positive adjustment increases it. Customers with a cash balance cannot carry a positive invoice balance. Only customers without a cash balance can carry an invoice amount below the minimum or above the maximum chargeable amount forward as a debit (lines 23, 32–36, 53–54).
- In the ordinary Dashboard and API flow described here, you create an `adjustment` and cannot select a specific invoice. You can edit only `description` and `metadata`. You cannot delete a transaction. To reverse an adjustment, create an equal and opposite transaction (lines 29–30, 40–50, 59–61).
- For a customer-configured Account, substitute its Account ID for the Customer ID when creating or listing invoice adjustments through `balance_transactions`. The cash transaction example uses `cash_balance_transactions` (lines 80–88, 99–107, 114–116).

On November 7, 2026, Stripe described credit as an adjustment for future invoices and said the balance was in the customer’s currency (lines 11, 31). On December 29, 2026, it explicitly equated customer credit balance with customer invoice balance, distinguished billing credit grants and bank-transfer cash, and explained that `balance` uses the default currency while `invoice_credit_balance` holds each currency’s balance. Only matching-currency invoices receive that balance (lines 11, 31). The customer-configured Account cash example changed from `balance_transactions` to `cash_balance_transactions` (November 7 and December 29, line 116). Both captures retain `balance_transactions` for invoice adjustments and history, the Dashboard currency restriction and the Dashboard-only visibility of internal notes (both dates, lines 69–73, 82–88, 101–107). These edits clarify the ledger and example paths without establishing a rollout date or a new Dashboard currency option.

Evidence — [[raw/stripe-invoicing-customer-balance-2026-12-29|Customer credit balance, December 29]] · Lines 9–36 cover balance types, currency matching and adjustment signs. Lines 38–61 cover transaction types and reversals. Lines 63–89 cover Dashboard and API adjustments, especially lines 71–73. Lines 91–108 cover history. Lines 110–123 cover cash balances and the Account example.

## Related

[[stripe]] · [[stripe-customer-balance]]

## Raw Sources

- [[raw/stripe-invoicing-customer-balance-2026-12-29|December 29, 2026 · Customer credit balance]]

- [[raw/stripe-invoicing-customer-balance-2026-11-07|Previous November 7 capture for comparison]]

