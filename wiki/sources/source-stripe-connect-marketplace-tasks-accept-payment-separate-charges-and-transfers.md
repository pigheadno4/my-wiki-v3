---
title: "November 2026 Marketplace separate charges and transfers"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/tasks/accept-payment/separate-charges-and-transfers"
raw_files:
  - "stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers-2026-12-29.md"
  - "stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers-2026-11-07.md"
tags: [stripe, connect, marketplace, transfers, checkout]
---

## December 29, 2026 · Accept a payment using separate charges and transfers

The customer pays through Stripe-hosted Checkout, and the marketplace creates the charge on its platform account. The platform can split funds among connected accounts or choose recipients later and, as merchant of record, bears Stripe fees, refunds and chargebacks.

Create the Checkout Session server-side on the platform account, omitting `Stripe-Account` for direct HTTP requests. Wait for payment success and any business-required delivery before creating transfers. Reuse the charge’s `transfer_group` for association only.

- The event table treats `checkout.session.completed` as authorization. For delayed payments, fulfill on `checkout.session.async_payment_succeeded` or email the customer to request a new order on `checkout.session.async_payment_failed`.
- Insufficient available balance causes a default transfer to fail without automatic retry. Automatic payouts can interfere with transfers lacking `source_transaction`. With the associated charge as `source_transaction`, the guide describes request acceptance before charge funds become available and execution once they are available.

On 2026-11-07, Stripe described server-side Checkout and grouped transfers without explicitly directing readers to omit the account header or wait for payment success and any required delivery before creating a transfer. It already described charge-backed execution timing (lines 23, 77, 103–109). On 2026-12-29, Stripe specifies platform-account Session creation, omission of `Stripe-Account` for direct HTTP requests and both applicable waits before transfer creation, while retaining the execution rule (lines 23, 77–79, 105–111). Funds segregation remains a private preview, with access requests redirected from an account manager to a Stripe representative or sales (both line 17). The other-region reference changed from Connect cross-border payouts to Global Payouts without changing the stated payments-balance regions or same-region fallback (November line 158, December line 160).

Evidence — [[raw/stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers-2026-12-29|Accept a payment using separate charges and transfers, December 29]] · 2026-12-29 lines 9–23, 37–41, 61–73, 75–111 and 113–162.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers-2026-12-29|December 29, 2026 · Accept a payment using separate charges and transfers]]

- [[raw/stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers-2026-11-07|Accept a payment using separate charges and transfers]]
