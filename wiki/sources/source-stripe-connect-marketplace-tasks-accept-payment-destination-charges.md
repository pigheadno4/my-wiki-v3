---
title: "November 2026 Marketplace destination charges"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/tasks/accept-payment/destination-charges"
raw_files:
  - "stripe-connect-marketplace-tasks-accept-payment-destination-charges-2026-12-29.md"
  - "stripe-connect-marketplace-tasks-accept-payment-destination-charges-2026-11-07.md"
tags: [stripe, connect, marketplace, checkout]
---

## December 29, 2026 · Accept a payment using destination charges

The marketplace platform creates a destination charge through Stripe-hosted Checkout and directs funds to a connected account. The guide now marks `payment_intent_data[application_fee_amount]` as optional.

The platform is the default merchant of record and bears Stripe fees, refunds and chargebacks. Subject to the stated exceptions, cross-region payments require the platform to designate the connected account as settlement merchant using PaymentIntent `on_behalf_of`. Using it requires both `recipient` and `merchant` configurations on the connected account. The example omits `on_behalf_of`.

Create the Session server-side in `payment` mode with up to 100 line items, a transfer destination and a `success_url`, then redirect the customer to the returned URL. In the illustrated fee flow, the full charge transfers to the connected account’s pending balance after capture, the application fee returns to the platform and Stripe deducts its fee from the platform’s amount.

> [!warning] Contradiction
> The prose describes `checkout.session.completed` as payment completion, but the event table identifies customer authorization and says to wait for the outcome. The final sentence also allows a failure status under an after-success lead-in. Use server-side webhooks for payment outcomes. For delayed payments, fulfill on `checkout.session.async_payment_succeeded` and email the customer to request a new order on `checkout.session.async_payment_failed`.

On 2026-11-07, the table marked `payment_intent_data[application_fee_amount]` as `Required for Connect` and described an embedded form despite introducing hosted Checkout (lines 19, 43–45). On 2026-12-29, it marks the fee optional and identifies the Stripe-hosted checkout page (lines 19, 43–45). Both captures require a destination, up to 100 line items and a success URL. The example alone changes `{{CONNECTEDACCOUNT_ID}}` to `{{CONNECTED_ACCOUNT_ID}}` while retaining the same destination field and sample fee (both dates, lines 34–37, 42–45).

Evidence — [[raw/stripe-connect-marketplace-tasks-accept-payment-destination-charges-2026-12-29|Accept a payment using destination charges, December 29]] · Lines 9–19 cover platform liability and settlement exceptions, lines 21–45 cover hosted Checkout and fee optionality, and lines 63–77 cover webhook outcomes.

Related — [[stripe]] · [[stripe-connect-payments]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Marketplace destination charges

This [[stripe|Stripe]] Connect task illustrates accepting a marketplace payment through a Stripe-hosted Checkout Session. The platform creates the charge and controls how much to route to the connected account. The baseline branch names the platform as merchant of record and debits its balance for Stripe fees, refunds and chargebacks.

### Settlement and Account configuration

Subject to the stated cross-region exceptions, a platform and connected account in different regions must designate the connected account as settlement merchant with PaymentIntent `on_behalf_of`. The guide requires both Accounts v2 Recipient to receive transfers and Merchant to enable merchant-of-record status in that branch. The shown Checkout request omits `on_behalf_of`.

### Hosted Checkout request and funds flow

Create the Session on the server with `mode=payment`, line items, `payment_intent_data.transfer_data.destination` and a `success_url` carrying the Session ID placeholder, then redirect to the returned URL. The guide calls this a hosted Session. Its line-items table nevertheless describes an embedded form and labels `payment_intent_data.application_fee_amount` **Required for Connect** in this workflow.

In the illustrated application-fee flow, after capture the full amount transfers to the connected account’s pending balance, then the application fee transfers back to the platform. Stripe fees come from the platform’s amount. The illustrated USD 10 charge, USD 1.23 application fee and USD 0.59 Stripe fee are sample values.

### Payment events

The prose describes `checkout.session.completed` broadly as payment completion. The event table describes it as customer authorization and instructs waiting for success or failure. It assigns fulfillment to `checkout.session.async_payment_succeeded` and a request to place a new order to `checkout.session.async_payment_failed`. The guide recommends webhooks because the client may exit and some methods confirm later. Its final sentence describes a move from `processing` to either `succeeded` or a failure status under an after-success lead-in. These statements document the captured guidance and no observed payment or settlement outcome.

The separate [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods|Checkout fulfillment discussion]] distinguishes an immediately successful Checkout Session, which can complete with `payment_status=paid`, from a delayed payment, which can complete `unpaid` and later report `checkout.session.async_payment_succeeded` if the payment succeeds. Keep that distinction alongside the marketplace table’s wait instruction.

## Related Pages

- [[source-stripe-connect-charges#Direct and indirect charges]]
- [[source-stripe-connect-charges#Settlement and payment methods]]
- [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods]]
- [[source-stripe-connect-marketplace-quickstart#November 2026 Connect Marketplace quickstart]]

## Raw Sources

- [[raw/stripe-connect-marketplace-tasks-accept-payment-destination-charges-2026-12-29|December 29, 2026 · Accept a payment using destination charges]]

- [[raw/stripe-connect-marketplace-tasks-accept-payment-destination-charges-2026-11-07|Accept a payment using destination charges]]
