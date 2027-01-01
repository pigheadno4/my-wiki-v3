---
title: "Stripe Multi-Currency Invoicing"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/multi-currency-customers"
raw_files:
  - "stripe-invoicing-multi-currency-customers-2026-12-29.md"
  - "stripe-invoicing-multi-currency-customers-2026-11-07.md"
tags: [stripe, invoicing, invoices, customers, currencies]
---

## December 29, 2026 · Multi-currency customers

You can use Stripe’s Invoicing API to bill the same customer in a currency different from their default. Set `currency` explicitly to select matching invoice items.

- Create items for one customer at a time using their ID, `amount` and `currency`. In the guide’s pending-item workflow, an invoice includes up to 250 items and the remainder goes to the next invoice. A CAD invoice excludes non-CAD invoice balance adjustments and amount-off coupons. Invoice balance adjustments are separate from billing credit grants.
- Changing prices cannot change an existing subscription’s currency. Cancel existing subscriptions before creating one in another currency because the customer cannot have active subscriptions in different currencies.

On November 7, 2026, the guide described Customer objects and excluded non-CAD customer credit balances from CAD invoices. On December 29, 2026, it also identified some v2 Account objects as customers and clarified that customer credit balance means invoice balance adjustments, separate from billing credit grants (both captures, lines 11 and 23). The currency selection and subscription rules stayed the same (both, lines 13 and 45). The Accounts v2 placeholder spelling and credit note argument quoting changed only in examples (both, lines 30, 52 and 78).

Evidence — [[raw/stripe-invoicing-multi-currency-customers-2026-12-29|Multi-currency customers, December 29]] · Lines 9–15 cover customer and subscription scope. Create an invoice, lines 19–68, covers pending items, currency restrictions and both API examples. Create a credit note and Inspect the credit balance, lines 73–94, cover CAD credit allocation, Customers v1 balance retrieval and subsequent use.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 multi-currency invoicing

The November 2026 [[stripe]] guide describes issuing an invoice in a currency different from a customer's default. It distinguishes this workflow from [multi-currency Prices](https://docs.stripe.com/products-prices/how-products-and-prices-work.md#multiple-currencies) for sales where each customer uses a single currency.

### Pending items and currency selection

Create pending invoice items with the individual customer ID, amount and currency. The guide recommends adding items for one customer at a time. An invoice can include up to 250 pending items, and the remainder goes to the next invoice in the described workflow. Review pending items on **Customer details** or list invoice items with `pending=true`.

Set `currency` explicitly on a multi-currency invoice. It selects pending items in that currency. The CAD examples set `pending_invoice_items_behavior=include`, `collection_method=send_invoice` and `days_until_due=30`, using `customer_account` for Accounts v2 or `customer` for Customers v1. A CAD invoice pulls CAD items and skips USD items. It also excludes credit balances and amount-off coupons in other currencies. See the separate [[source-stripe-api-invoices-create#Pending items and Connect|Invoice Create pending-item contract]] for general request behavior.

### Subscription currency changes

The guide says a price change cannot change an existing subscription's currency. To create a subscription in a different currency for the same customer, it directs you to cancel existing subscriptions first because the customer cannot have two active subscriptions with different currencies.

### Credit notes and same-currency credit

When a credit note allocates the credit to the customer's credit balance, the CAD example puts it in the CAD-specific balance. The example uses `invoice` and `credit_amount` on Credit Note creation. A later CAD invoice for that customer uses the credit. Invoices in other currencies leave that CAD balance untouched.

The only balance readback example is Customers v1. It retrieves the Customer with `expand[]=invoice_credit_balance` to inspect credit by currency. The separate [[source-stripe-accounts-v2-use-accounts-as-customers#Interoperability and events|Accounts v2 interoperability guide]] covers its own invoice balance route.

## Related Pages

- [[stripe-index#api/invoices|Invoices API index]]
- [[source-stripe-api-invoices-create#Pending items and Connect|Invoice Create pending-item settings]]
- [[source-stripe-customer-balance#Balance types and permitted uses|Customer credit and cash balances]]
- [[source-stripe-api-credit-notes-create#Credit allocation and existing refunds|Credit Note allocation]]
- [[source-stripe-api-customers-object#Invoice balance representations|Customer invoice balance fields]]

## Raw Sources

- [[raw/stripe-invoicing-multi-currency-customers-2026-12-29|December 29, 2026 · Multi-currency customers]]

- [[raw/stripe-invoicing-multi-currency-customers-2026-11-07|November 2026 multi-currency customers guide]]
