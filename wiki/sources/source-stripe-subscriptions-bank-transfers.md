---
title: "Stripe Subscriptions — Set Up Bank Transfer Subscription"
type: source
date_ingested: 2026-05-13
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/bank-transfer"
raw_files:
  - "stripe-billing-subscriptions-bank-transfer-2026-12-29.md"
  - "stripe-billing-subscriptions-bank-transfer-2026-11-07.md"
  - "stripe-subscriptions-bank-transfers-2026.md"
tags: [stripe, billing, subscriptions, bank-transfers, customer-balance, send-invoice]
---

## December 29, 2026 · Set up a subscription with bank transfers

For a customer-configured Accounts v2 `Account`, Stripe’s December 29 guide shows `/v1/customers/acct_xxxxx/cash_balance` for managing the customer’s cash balance. Use the Account ID on the Customers API when following this bank transfer subscription guide.

- Create a product and recurring price. Associate each subscription with a customer-configured Account or a Customers v1 `Customer` with a valid email address. Bank transfers fund that customer’s cash balance (lines 11–47).
- Create the subscription server-side with the price ID and either `customer_account` or `customer`. Set `collection_method=send_invoice` and configure the payment window with `days_until_due`. Both examples use 30 days and include `customer_balance` in `payment_settings[payment_method_types]` (lines 50–79).
- When the subscription is due, Stripe sends an invoice. Sufficient cash marks it paid. Otherwise, the invoice gives the customer bank transfer instructions and a Hosted Invoice Page link. Subsequent invoices use the original price (line 81).
- Optionally schedule changes with `from_subscription`. To test reconciliation, simulate an inbound transfer in the Dashboard or CLI. The guide describes automatic or manual reconciliation when funds arrive (lines 85–101).

On November 7, 2026, the guide showed `v1/customers/acct_xxxxx/cash_balances` for managing a customer-configured Account’s cash balance. On December 29, 2026, it showed `/v1/customers/acct_xxxxx/cash_balance`, adding a leading slash and changing the final segment to singular. Both retain the Account ID on the Customers API (November line 21, December line 21). The Accounts v2 creation example moved from `2026-10-28.preview` to `2026-12-16.preview` (November and December lines 23–36). December also quotes the curl arguments for `customer_account`, `customer` and `from_subscription` (both captures, lines 62, 74 and 94). The subscription settings and invoice flow stayed the same (both captures, lines 50–81). These edits establish revised examples without establishing endpoint retirement, a mandatory version upgrade or a change in account eligibility.

Evidence — [[raw/stripe-billing-subscriptions-bank-transfer-2026-12-29|Set up a subscription with bank transfers, December 29]] · December 29, 2026, lines 15–41 for customer identity, the Accounts v2 cash balance path and creation example, lines 50–81 for subscription creation and invoice payment, and lines 85–101 for scheduling and testing.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Short integration guide for bank transfer subscriptions. Key constraints: `send_invoice` only, `customer_balance` PM type, cash balance required, customer/account association mandatory.

## Required subscription parameters

```js
stripe.subscriptions.create({
  customer: customerId,       // or customer_account for Accounts v2
  items: [{ price: priceId }],
  collection_method: 'send_invoice',  // REQUIRED — charge_automatically not supported
  days_until_due: 30,                  // customer payment window
  payment_settings: {
    payment_method_types: ['customer_balance']  // REQUIRED
  }
})
```

## How it works

1. Subscription due → Stripe sends invoice to customer's email
2. If cash balance has sufficient funds → invoice auto-marked paid
3. Otherwise → invoice includes bank transfer instructions + Hosted Invoice Page link
4. Funds arrive → Stripe performs automatic or manual reconciliation
5. Subsequent invoices use the same price

## Accounts v2 cash balance note

To manage cash balance for customer-configured Accounts: use `v1/customers/acct_xxxxx/cash_balances` (Customer API with Account ID as path param, not a dedicated Accounts v2 endpoint).

## Subscription schedule

```js
stripe.subscriptionSchedules.create({ from_subscription: subscriptionId })
```

Create from existing subscription to schedule future changes.

## Testing

Use Stripe Dashboard or CLI to simulate inbound fund transfer. Stripe then runs automatic or manual reconciliation on the invoice.

## Related pages

- [[stripe-bank-transfers]] — concept page (updated with subscription facts)
- [[stripe-customer-balance]] — customer cash balance
- [[stripe-subscriptions]] — concept page
- [[stripe]] — company page

- [[raw/stripe-billing-subscriptions-bank-transfer-2026-11-07]] — November guide for subscription collection using bank transfer.

## Raw Sources

- [[raw/stripe-billing-subscriptions-bank-transfer-2026-12-29|December 29, 2026 · Set up a subscription with bank transfers]]

- [[raw/stripe-billing-subscriptions-bank-transfer-2026-11-07|Previous capture for comparison]]

- [[stripe-subscriptions-bank-transfers-2026]] — verbatim Stripe docs webpage
