---
title: "Stripe: Pay with Stripe Balance"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/pay-with-balance"
raw_files:
  - "stripe-payments-pay-with-balance-2026-11-07.md"
  - "stripe-connect-saas-tasks-service-fee-2026-11-07.md"
  - "stripe-balance-pay-2025.md"
tags: [stripe, connect, stripe-balance, subscriptions, accounts-v2, billing]
---

## November 2026 · payments/pay-with-balance

The November 7, 2026 guide described an Accounts V2 preview for Connect platforms to collect subscription fees from connected accounts’ available Stripe balances. It specified eligible funds, account agreements, country and currency restrictions, settlement timing and transaction reporting.

- The platform had to provide payments functionality through Connect and control an active connected account that had accepted a `full` service agreement. Only payment processing earnings qualified. Top-ups and charges for other goods or services were excluded. The earlier guide and SaaS task documented active `card_payments` separately. This eligibility section did not state that requirement. (L11–26)
- Recurring payments required Billing and explicit selection of Stripe balance payments. Dynamic Payment Methods were unavailable. The platform had to obtain approval before collection. Stripe recommended offering an opt-out. Disputes and manual capture were unsupported, while successful payments allowed full or partial refunds. (L26, L50–73, L119–123, L180–182)

> [!warning] Contradiction
> The earlier summary and concept listed 12 presentment currencies. This guide listed 14, adding AUD and SGD. The concept also included EUR for Canada, while the guide listed only CAD and USD. Australia and Singapore appeared among the 34 connected-account countries but were absent from the 33-country platform list for local currency settlement. Liechtenstein appeared only on the platform list. The guide expressly limited Australian and Singaporean platforms to domestic collections without explaining their omission from the settlement list. (L32–40, L75–111, L135–148, L177–178)

- The connected account’s country determined its supported currencies. Australian accounts supported AUD only and Singaporean accounts SGD only. For a payment outside the platform’s default currency, the connected account had to include the payment currency. Stripe described automatic conversion to the platform’s default currency and instructed platforms to create a separate Price per product and currency. (L129–178)
- The guide distinguished immediate confirmation from availability in the platform balance. Domestic settlement was same-day (T+0) and eligible cross-border settlement was next-day (T+1). (L125–137)
- Insufficient available funds in the presentment currency caused `insufficient_funds` even when another currency had enough funds. The guide described `invoice.payment_failed`, a PaymentIntent in `requires_action`, an `incomplete` Subscription for the current invoice and subsequent invoices in `draft`. If enabled for recurring invoice shortfalls, retries occurred at least 24 hours after failure and, if needed, the Sunday following the first retry. (L184–186, L213–230)
- Manual recovery temporarily set payouts to `manual`, waited for incoming funds and checked the available balance before retrying the fully funded invoice with `stripe_balance`. The platform restored normal payouts after success or could use another payment method on the invoice. The guide also covered payout scheduling and minimum balances to reduce shortfalls. (L190–211, L232–241)
- The platform received a positive Charge and BalanceTransaction. The transaction used `reporting_category=charge`, the Charge ID as `source` and `type=payment`. The connected account received only a negative payment BalanceTransaction with `source=null`, `reporting_category=stripe_balance_payment_debit` and the PaymentIntent description prefixed by `Stripe balance payment - `. Its payment type was `stripe_balance_payment_debit` and the refund type was `stripe_balance_payment_debit_reversal`. (L243–260)

See [[stripe-balance-pay]].

- [[stripe]]

## Summary

Connect platform feature (Accounts V2 preview) to collect subscription payments directly from connected accounts' Stripe balances. Subscriptions only; 12 currencies; 34+ countries.

## Key Details

**Eligibility**: active connected account, platform-controlled, `card_payments` capability, Accounts V2 preview, cannot use Dynamic Payment Methods.

**Settlement**: domestic T+0, cross-border T+1.

**Failures**: `insufficient_funds` if balance in specified currency is insufficient. Automatic retries: 1st at ≥24h, 2nd on next Sunday.

**Avoidance**: tailor payout schedules; set minimum balance via Balance Settings API.

**Required consent**: must get connected account approval before first debit.

**BalanceTransaction types**: platform gets `type: payment`; connected account gets `type: stripe_balance_payment_debit`.

- [[source-stripe-api-balance-transactions-object#March 2025 Basil Pay with Stripe Balance transaction types]] — Basil scope for the negative connected-account payment debit and positive refund reversal.

- [[source-stripe-api-stripe-balance-debit-agreements]] — Dated Stripe Balance Debit Agreement resource and Intent handoff.

- [[source-stripe-api-stripe-balance-debit-agreements-create]] — Create an agreement through its separately scoped API.

- [[source-stripe-api-stripe-balance-debit-agreements-object]] — Agreement fields and lifecycle scope.

- [[source-stripe-api-stripe-balance-debit-agreements-revoke]] — Revoke an agreement through the separately documented operation.

- [[source-stripe-api-payment-methods-object#March 2026 preview Stripe Balance PaymentMethod source type]] — 2026-03-25.preview reference. Dated Stripe Balance PaymentMethod source-type semantics and separate January precedent.

- [[source-stripe-connect-integrate-billing-connect#November 2026 Billing with Connect]] — Dated connected-account and platform billing flows.

### November 2026 SaaS platform service fees with Balance Pay

The November 7, 2026 SaaS task creates a Product and recurring Price for the platform’s connected-account fee. Save the Price ID, and use a separate Price per currency for Balance Pay. The balance-funded subscription requires both Merchant and Customer configurations on the connected account, active Merchant `card_payments`, and enough available balance for the full payment. The source’s separately documented consent requirement still applies to its own scope above. See [[source-stripe-accounts-v2-use-accounts-as-customers#Overview|Accounts v2 customer representation]] for the broader Account role. [SaaS raw lines 5–45.](../../raw/stripe-connect-saas-tasks-service-fee-2026-11-07.md#L5-L45)

The custom flow illustrates `2025-04-30.preview` on the v1 SetupIntent and Subscription requests. The SetupIntent is confirmed with the v2 `customer_account`, `usage=off_session` and explicit `stripe_balance`. The Subscription supplies the same Account ID, the attached default PaymentMethod, the recurring Price and `stripe_balance` in payment settings. The response fixture shows successful setup and does not demonstrate an actual subscription debit. [SaaS raw lines 47–90.](../../raw/stripe-connect-saas-tasks-service-fee-2026-11-07.md#L47-L90)

Embedded Checkout is a separate subscription purchase path that cannot take payment directly from Stripe balances in this guide. Its `2025-04-30.preview` request uses `mode=subscription`, `ui_mode=embedded_page`, `customer_account`, the recurring Price and a return URL with `{CHECKOUT_SESSION_ID}`. The web and React branches use a server-created Session client secret. The customer can return regardless of payment outcome. The guide’s example displays success for Session status `complete` and remounts Checkout for `open`. It also requests `/session-status` in the client but registers `/session_status` on the server, leaving that sample route unresolved. See [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods|Checkout fulfillment]] for payment-status and asynchronous-event guidance. [SaaS raw lines 92–126](../../raw/stripe-connect-saas-tasks-service-fee-2026-11-07.md#L92-L126), [162–249](../../raw/stripe-connect-saas-tasks-service-fee-2026-11-07.md#L162-L249) and [251–300.](../../raw/stripe-connect-saas-tasks-service-fee-2026-11-07.md#L251-L300)

On insufficient available balance, the full payment fails. The task describes `invoice.payment_failed`, PaymentIntent `requires_action`, Subscription `incomplete` for the current invoice, and subsequent invoices in `draft`. If enabled for insufficient funds on recurring invoices, automatic retries run first at least 24 hours after failure and, if needed, again the following Sunday. A manual retry temporarily switches payouts to `manual`, waits for inflows and checks available funds. Retry the unpaid invoice with `stripe_balance` when fully funded, then restore the usual payout schedule after success. The guide also allows a different payment method on the invoice and describes payout scheduling or a minimum balance to reduce shortfalls. See [[stripe-balance-pay#Failure Handling|Balance Pay failure handling]]. The capture gives no observed retry or debit result. [SaaS raw lines 302–357.](../../raw/stripe-connect-saas-tasks-service-fee-2026-11-07.md#L302-L357)

## Raw Sources

- [[raw/stripe-payments-pay-with-balance-2026-11-07|payments/pay-with-balance · 2026-11-07]]

- [[stripe-balance-pay-2025]] — verbatim webpage content (eligibility, currency table, failure handling, reporting)
- [[raw/stripe-connect-saas-tasks-service-fee-2026-11-07|November 7, 2026 Connect SaaS service-fee subscription and Balance Pay task]]
