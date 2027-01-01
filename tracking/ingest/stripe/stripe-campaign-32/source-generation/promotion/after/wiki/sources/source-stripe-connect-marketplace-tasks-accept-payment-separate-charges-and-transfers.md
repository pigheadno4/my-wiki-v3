---
title: "November 2026 Marketplace separate charges and transfers"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/tasks/accept-payment/separate-charges-and-transfers"
raw_files:
  - "stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers-2026-11-07.md"
tags: [stripe, connect, marketplace, transfers, checkout]
---

## November 2026 Marketplace separate charges and transfers

This [[stripe|Stripe]] Connect marketplace task illustrates a charge on the platform and separate transfers to one or more connected accounts. The guide identifies the platform as merchant of record for this flow, with Stripe fees, refunds and chargebacks debited to its balance. See the charge-types guide for the separately scoped `on_behalf_of` route. Funds segregation is a distinct private preview.

### Checkout and group correlation

The server creates a hosted Checkout Session with `mode=payment`, line items, `payment_intent_data.transfer_group` and a success URL with the Checkout Session ID placeholder, then redirects to the returned URL. The Charge inherits the group from the PaymentIntent. The Transfer examples reuse the same `transfer_group` with different amounts and connected destinations. A group identifies related objects for a single business action and does not change funding or execution. A transfer can also be created without a group or associated charge.

The task recommends webhooks because customers can exit the client and some payment methods confirm later. Its prose uses broad completion language but its event table says `checkout.session.completed` records authorization and to wait for success or failure. It routes fulfillment to `checkout.session.async_payment_succeeded` and a customer retry request to `checkout.session.async_payment_failed`. The separate [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods|Checkout fulfillment route]] distinguishes immediately successful sessions from delayed attempts after completion.

- [[raw/stripe-connect-separate-charges-and-transfers-2026-11-07]] — Seven Connect separate charges and transfers integration selectors.

### Transfer acceptance and funds availability

Without a charge source, a transfer above the platform's available balance fails and the guide says Stripe does not automatically retry it. Automatic payouts can consume the funds that would otherwise cover that transfer. When the associated Charge is supplied as `source_transaction`, the task describes request acceptance before those funds are available and says Stripe waits until the charge funds become available to execute the transfer.

The separate [[source-stripe-api-transfers-create#Transfer creation and funds availability|Transfer Create reference]] describes a pending balance moving immediately and the transferred funds becoming available with the original charge. The two descriptions leave the exact mapping of execution, pending transfer and spendable funds unresolved. The marketplace transfer fixtures use `transfer_group` and do not demonstrate `source_transaction` or an observed transfer.

### Geography and liability

The November guide lists availability by country and describes cross-border transfers on the payments balance among the US, Canada, UK, EEA and Switzerland. Otherwise it describes requiring the same region and returning an error for unsupported borders or balances. It requires permitted charge, top-up and fee uses and recommends that the platform be responsible for connected-account negative balances. These are dated scope statements without account-specific approval or a returned error code.

## Related Pages

- [[stripe-connect-transfers#Transfers]]
- [[source-stripe-connect-charges#Direct and indirect charges]]
- [[source-stripe-connect-charges#Settlement and payment methods]]
- [[source-stripe-connect-funds-segregation#November 2026 Connect funds segregation]]
- [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods]]

## Raw Sources

- [[raw/stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers-2026-11-07|Accept a payment using separate charges and transfers]]
