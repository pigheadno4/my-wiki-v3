---
title: "PayPal Foreign Exchange as a Service (FXaaS)"
type: concept
category: technology
tags: [paypal, fxaas, foreign-exchange, currency-conversion, multi-currency, rate-locking, fx-risk]
---

## PayPal Foreign Exchange as a Service (FXaaS)

PayPal FXaaS is a contract-based currency conversion service that lets merchants display prices and accept payments in buyers' local currencies, with locked exchange rates applied at settlement.

## What it is

FXaaS sits between the merchant's pricing layer and PayPal's Orders v2 API. The merchant requests a rate, PayPal locks it, the buyer pays in their local currency, and PayPal settles in the merchant's base currency using the locked rate.

PayPal applies the locked rate at capture while it remains valid. Including the quoted rate ID when creating the order preserves the contractual grace period after a rate refresh. A market-moving event between quoting and order creation can suspend the lock and require repricing. See [[source-paypal-portal-v5-checkout-fx-integrate]].

## Key Numbers

- **100+** local currencies for display pricing
- **Holding funds.** The [[source-paypal-portal-v5-checkout-fx-overview|FXaaS overview]] specified 25 currencies on July 15, 2026 and described over 20 on December 26. The change in wording does not establish a reduction. The [[source-paypal-portal-v5-checkout-fx-currency-codes|settlement table]] serves a separate purpose.
- Rate refresh time and expiration interval defined by **contract** (varies by merchant)

## How It Works

```text
Merchant requests rate (base/quote pair)
→ PayPal locks rate + includes FX fee + optional merchant markup
→ Merchant caches locked rate
→ Buyer sees price in local currency
→ Buyer pays → Merchant submits to PayPal
→ PayPal verifies locked rate → converts → settles in merchant's base currency
```

## Eligibility

- **Not self-serve** — requires contract with PayPal
- New merchants: contact PayPal sales
- Existing merchants: contact Account Manager
- Contract defines: rate expiration interval, rate refresh time, FX fees

## Compatible Payment Methods

FXaaS supports payment methods that use the Orders v2 API for order capture. Examples follow.

- PayPal wallet
- Advanced credit/debit cards (Expanded Checkout)
- Apple Pay
- Google Pay

## Partner Considerations

Partners can implement **immediate or delayed disbursement** payout models with FXaaS.

## Relevant Companies

- [[paypal]] — PayPal company overview

## Sources

- [[source-paypal-portal-v5-checkout-fx-currency-codes]] - 2026-12-26 · FXaaS Currency Exchange v2 presentment and settlement codes, in-country account limits for BRL, CNY and MYR, MGA rounding and Bulgaria’s BGN replacement with EUR despite the table’s EURO entry
- [[source-paypal-portal-v5-checkout-fx-get-started]] - 2026-12-26 · FXaaS sandbox testing and production Business account setup, including eligible base and quote currencies and when payments outside holding currencies require manual approval
- [[source-paypal-portal-v5-checkout-fx-integrate]] - 2026-12-26 · FXaaS integration guide for eligible merchants with contract-based activation covering Currency Exchange v2 rate locking, Orders v2 capture within the quote validity window and repricing after a market-event 422
- [[source-paypal-portal-v5-checkout-fx-overview]] - 2026-12-26 · FXaaS overview for merchants and partners requiring Business account approval, API-only integration with Orders v2 capture and a partner choice of immediate or delayed disbursement

- [[source-paypal-fxaas-overview]] — FXaaS overview: workflow, eligibility, compatible payment methods
